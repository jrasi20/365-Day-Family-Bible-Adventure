// Audio: Web Audio for sound effects (low latency, iOS-safe after the first tap),
// optional music loops and narration that play only if the file exists, and Read Aloud
// through the device's own speech voices. Nothing autoplays before a tap.

const SFX = ["chime", "star", "magic", "levelup", "page", "click", "pop", "press", "hover", "transition", "applause", "cheer", "victory", "reveal", "coin"];
// Optional files Jane can add later (see ASSET_REQUESTS.md). Missing files are simply skipped.
const OPTIONAL = ["seal", "step", "unlock", "whoosh",
  "vo-welcome", "vo-day-complete", "vo-week-complete", "vo-badge", "vo-huddle", "vo-halfway", "vo-finale", "vo-welcome-back"];
const MUSIC = { home: 0.32, quest: 0.22, huddle: 0.28, celebrate: 0.42, finale: 0.42 };

let ctx = null, sfxBus, musicBus;
const buffers = {};
let sfxOn = true, musicOn = true;
let music = { name: null, src: null, gain: null, gen: 0 };
let voiceEnd = 0;

async function load(url) {
  try {
    const r = await fetch(url);
    if (!r.ok) return null;
    const ab = await r.arrayBuffer();
    return await new Promise(res => ctx.decodeAudioData(ab, res, () => res(null)));
  } catch { return null; }
}
const vibrate = p => { try { navigator.vibrate?.(p); } catch {} };

export const audio = {
  get ready() { return !!ctx; },
  setSfx(v) { sfxOn = !!v; },
  setMusic(v) {
    musicOn = !!v;
    if (!v) stopMusic(); else if (music.name) { const n = music.name; music.name = null; this.music(n); }
  },
  /** call from the first tap/keypress (iOS needs a user gesture) */
  unlock() {
    if (!ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      ctx = new AC();
      try { if (navigator.audioSession) navigator.audioSession.type = "playback"; } catch {}
      sfxBus = ctx.createGain(); sfxBus.gain.value = 0.8; sfxBus.connect(ctx.destination);
      musicBus = ctx.createGain(); musicBus.gain.value = 1; musicBus.connect(ctx.destination);
      [...SFX, ...OPTIONAL].forEach(n => load(`assets/audio/${n}.mp3`).then(b => { if (b) buffers[n] = b; }));
      document.addEventListener("visibilitychange", () => { if (!ctx) return; document.hidden ? ctx.suspend() : ctx.resume(); });
    }
    if (ctx.state !== "running") ctx.resume();
    const s = ctx.createBufferSource(); s.buffer = ctx.createBuffer(1, 1, 22050); s.connect(ctx.destination); s.start(0);
  },
  has: name => !!buffers[name],
  play(name, { vol = 1, rate = 1, delay = 0 } = {}) {
    if (!ctx || !sfxOn) return false;
    const b = buffers[name];
    if (!b) return false;
    const src = ctx.createBufferSource(), g = ctx.createGain();
    src.buffer = b; src.playbackRate.value = rate; g.gain.value = vol;
    src.connect(g).connect(sfxBus); src.start(ctx.currentTime + delay);
    return true;
  },
  /** first available of several names (lets new custom sounds replace the stock ones) */
  any(names, opts) { for (const n of names) if (this.play(n, opts)) return n; return null; },
  /** narration: never talks over itself; ducks the music */
  voice(name, { maxWait = 4 } = {}) {
    if (!ctx || !sfxOn || !buffers[name]) return false;
    const now = ctx.currentTime, b = buffers[name], start = Math.max(now, voiceEnd + 0.1);
    if (start - now > maxWait) return false;
    voiceEnd = start + b.duration;
    duck(voiceEnd - now);
    const src = ctx.createBufferSource(); src.buffer = b; src.connect(sfxBus); src.start(start);
    return true;
  },
  tap() { this.any(["press", "click"], { vol: 0.5 }); vibrate(8); },
  step() { this.any(["step", "page"], { vol: 0.7 }); vibrate(12); },
  star() { this.any(["seal", "star"], { vol: 0.9 }); setTimeout(() => this.play("chime", { vol: 0.6 }), 260); vibrate([20, 40, 30]); },
  badge() { this.any(["unlock", "levelup"], { vol: 0.9 }); setTimeout(() => this.play("magic", { vol: 0.7 }), 400); vibrate([30, 50, 60]); },
  fanfare() { this.play("victory", { vol: 0.85 }); setTimeout(() => this.play("applause", { vol: 0.5 }), 900); vibrate([40, 60, 40, 60, 80]); },

  /** looping music bed; only plays if assets/music/<name>.mp3 exists */
  async music(name) {
    if (music.name === name) return;
    const gen = ++music.gen;
    stopMusic(true);
    music.name = name;
    if (!ctx || !musicOn || !name) return;
    if (!(name in buffers)) buffers[name] = await load(`assets/music/${name}.mp3`);
    const b = buffers[name];
    if (!b || gen !== music.gen || !musicOn) return;
    const src = ctx.createBufferSource(), g = ctx.createGain();
    src.buffer = b; src.loop = true;
    g.gain.setValueAtTime(0.0001, ctx.currentTime);
    g.gain.linearRampToValueAtTime(MUSIC[name] ?? 0.3, ctx.currentTime + 1.6);
    src.connect(g).connect(musicBus); src.start();
    music.src = src; music.gain = g;
  }
};

function stopMusic(keepName = false) {
  if (music.src && ctx) {
    const { src, gain } = music;
    try { gain.gain.cancelScheduledValues(ctx.currentTime); gain.gain.setTargetAtTime(0.0001, ctx.currentTime, 0.35); src.stop(ctx.currentTime + 1.5); } catch {}
  }
  music.src = null; music.gain = null;
  if (!keepName) music.name = null;
}
function duck(seconds) {
  if (!ctx) return;
  const g = musicBus.gain, t = ctx.currentTime;
  g.cancelScheduledValues(t); g.setValueAtTime(g.value, t);
  g.linearRampToValueAtTime(0.3, t + 0.2); g.setValueAtTime(0.3, t + seconds); g.linearRampToValueAtTime(1, t + seconds + 0.6);
}

// ---------- Read Aloud (device voices; works offline on most phones) ----------
let speaking = null;
export const reader = {
  get supported() { return "speechSynthesis" in window; },
  get speaking() { return !!speaking; },
  speak(text, { onend } = {}) {
    if (!this.supported) return false;
    this.stop();
    const u = new SpeechSynthesisUtterance(text);
    const voices = speechSynthesis.getVoices();
    const pick = voices.find(v => /en[-_]US/i.test(v.lang) && /natural|samantha|aria|jenny|google us/i.test(v.name))
      || voices.find(v => /^en/i.test(v.lang));
    if (pick) u.voice = pick;
    u.rate = 0.92; u.pitch = 1.02;
    u.onend = u.onerror = () => { speaking = null; onend?.(); };
    speaking = u;
    if (ctx) duck(Math.min(30, text.length / 12));
    speechSynthesis.speak(u);
    return true;
  },
  stop() { if (this.supported) speechSynthesis.cancel(); speaking = null; }
};
