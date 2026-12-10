// Visual effects: the living night sky (stars fade as the family's year "dawns"),
// shooting stars, star bursts that fly to the counter, confetti and fireworks.
// Every effect respects reduced motion and pauses when the tab is hidden.

const IOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
const DPR = IOS ? 1 : Math.min(2, window.devicePixelRatio || 1);
const sysReduce = matchMedia("(prefers-reduced-motion: reduce)");
let motionPref = "system";
export const reduced = () => motionPref === "reduce" || (motionPref === "system" && sysReduce.matches);
export function setMotion(pref) {
  motionPref = pref || "system";
  document.documentElement.classList.toggle("reduce-motion", reduced());
  sky.redraw?.();
}

const COLORS = ["#f6c453", "#ffe7a3", "#ff8a65", "#2fb37a", "#5aa2ff", "#ffffff", "#e5484d"];

function canvas(cls, parent = document.body) {
  const c = document.createElement("canvas");
  c.className = cls; c.setAttribute("aria-hidden", "true");
  parent.appendChild(c);
  const fit = () => { c.width = Math.round(innerWidth * DPR); c.height = Math.round(innerHeight * DPR); };
  fit(); addEventListener("resize", fit);
  return c;
}

// ---------------- the sky ----------------
export const sky = {
  start(dawn = 0) {
    if (this.c) return;
    this.dawn = dawn;
    const c = this.c = canvas("sky-canvas", document.getElementById("sky") || document.body), g = c.getContext("2d");
    const n = Math.round(Math.min(IOS ? 90 : 160, (innerWidth * innerHeight) / 9000));
    const stars = Array.from({ length: n }, () => ({ x: Math.random(), y: Math.random() * 0.8, r: Math.random() * 1.3 + 0.3, p: Math.random() * 6.28, s: Math.random() * 0.02 + 0.006 }));
    let shoot = null, nextShoot = performance.now() + 4000;
    const draw = (now, animate) => {
      g.clearRect(0, 0, c.width, c.height);
      const fade = 1 - Math.min(0.85, this.dawn * 0.9);
      for (const s of stars) {
        if (animate) s.p += s.s;
        const a = (0.45 + Math.sin(s.p) * 0.4) * fade * (1 - s.y * 0.6);
        if (a <= 0.02) continue;
        g.globalAlpha = a; g.fillStyle = "#fff";
        g.beginPath(); g.arc(s.x * c.width, s.y * c.height, s.r * DPR, 0, 6.283); g.fill();
      }
      if (animate) {
        if (!shoot && now > nextShoot) {
          shoot = { x: Math.random() * 0.7 + 0.1, y: Math.random() * 0.3, t: 0 };
          nextShoot = now + 6000 + Math.random() * 9000;
        }
        if (shoot) {
          shoot.t += 0.018;
          const x = (shoot.x + shoot.t * 0.35) * c.width, y = (shoot.y + shoot.t * 0.16) * c.height;
          const grad = g.createLinearGradient(x, y, x - 120 * DPR, y - 55 * DPR);
          grad.addColorStop(0, `rgba(255,240,200,${0.9 * fade * (1 - shoot.t)})`); grad.addColorStop(1, "rgba(255,240,200,0)");
          g.globalAlpha = 1; g.strokeStyle = grad; g.lineWidth = 2 * DPR;
          g.beginPath(); g.moveTo(x, y); g.lineTo(x - 120 * DPR, y - 55 * DPR); g.stroke();
          if (shoot.t >= 1) shoot = null;
        }
      }
      g.globalAlpha = 1;
    };
    this.redraw = () => draw(performance.now(), false);
    let last = 0;
    const frame = now => {
      if (!document.hidden && !reduced() && now - last > (IOS ? 50 : 33)) { draw(now, true); last = now; }
      requestAnimationFrame(frame);
    };
    draw(0, false);
    requestAnimationFrame(frame);
  },
  setDawn(v) {
    this.dawn = Math.max(0, Math.min(1, v));
    document.documentElement.style.setProperty("--dawn", this.dawn.toFixed(3));
    this.redraw?.();
  }
};

// ---------------- particles (confetti, bursts, fireworks) ----------------
let pc = null, pg = null, parts = [], running = false;
function ensure() { if (!pc) { pc = canvas("fx-canvas"); pg = pc.getContext("2d"); } }
function run() {
  if (running) return; running = true;
  const tick = () => {
    pg.clearRect(0, 0, pc.width, pc.height);
    parts = parts.filter(p => p.life > 0 && p.y < pc.height + 60);
    for (const p of parts) {
      p.vy += p.grav; p.vx *= p.drag; p.vy *= p.drag; p.x += p.vx; p.y += p.vy; p.rot += p.vr; p.life -= p.decay;
      pg.save(); pg.translate(p.x, p.y); pg.rotate(p.rot); pg.globalAlpha = Math.max(0, Math.min(1, p.life * 1.6));
      pg.fillStyle = p.color;
      if (p.shape === "star") starPath(pg, p.size); else if (p.shape === "dot") { pg.beginPath(); pg.arc(0, 0, p.size, 0, 6.283); pg.fill(); }
      else pg.fillRect(-p.size / 2, -p.size / 4, p.size, (p.size / 2) * Math.abs(Math.cos(p.rot * 2)) + 1);
      pg.restore();
    }
    if (parts.length) requestAnimationFrame(tick); else { running = false; pg.clearRect(0, 0, pc.width, pc.height); }
  };
  requestAnimationFrame(tick);
}
function starPath(g, r) {
  g.beginPath();
  for (let i = 0; i < 10; i++) { const rr = i % 2 ? r * 0.45 : r, a = (i * Math.PI) / 5 - Math.PI / 2; g.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); }
  g.closePath(); g.fill();
}

export function confetti(amount = 120, origin = { x: 0.5, y: 0.4 }) {
  if (reduced()) amount = Math.min(18, amount);
  ensure();
  const ox = origin.x * pc.width, oy = origin.y * pc.height;
  for (let i = 0; i < amount; i++) {
    const a = Math.random() * Math.PI * 2, sp = (Math.random() * 9 + 3) * DPR;
    parts.push({ x: ox, y: oy, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp - 6 * DPR, grav: 0.26 * DPR, drag: 0.985, rot: Math.random() * 6, vr: (Math.random() - 0.5) * 0.4,
      size: (Math.random() * 7 + 6) * DPR, color: COLORS[i % COLORS.length], life: 1, decay: 0.006, shape: Math.random() < 0.3 ? "star" : "rect" });
  }
  run();
}
export function sparkle(x, y, amount = 18) {
  ensure();
  if (reduced()) amount = 6;
  for (let i = 0; i < amount; i++) {
    const a = Math.random() * Math.PI * 2, sp = (Math.random() * 3 + 1) * DPR;
    parts.push({ x: x * DPR, y: y * DPR, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, grav: 0.02 * DPR, drag: 0.96, rot: 0, vr: 0.1,
      size: (Math.random() * 3 + 2) * DPR, color: i % 3 ? "#ffe7a3" : "#ffffff", life: 1, decay: 0.03, shape: i % 2 ? "star" : "dot" });
  }
  run();
}
export function fireworks(seconds = 4) {
  if (reduced()) { confetti(30); return; }
  ensure();
  const end = performance.now() + seconds * 1000;
  const boom = () => {
    const x = (Math.random() * 0.7 + 0.15) * pc.width, y = (Math.random() * 0.35 + 0.1) * pc.height, col = COLORS[(Math.random() * COLORS.length) | 0];
    for (let i = 0; i < 70; i++) {
      const a = (i / 70) * Math.PI * 2, sp = (Math.random() * 1.5 + 3.5) * DPR;
      parts.push({ x, y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, grav: 0.05 * DPR, drag: 0.975, rot: 0, vr: 0, size: 2.4 * DPR, color: i % 4 ? col : "#fff", life: 1, decay: 0.012, shape: "dot" });
    }
    run();
    if (performance.now() < end) setTimeout(boom, 380 + Math.random() * 420);
  };
  boom();
}

/** A star flies from one element to another (e.g. Complete button -> header star counter). */
export function flyStar(fromEl, toEl, { onArrive } = {}) {
  const a = fromEl?.getBoundingClientRect(), b = toEl?.getBoundingClientRect();
  if (!a || !b || reduced()) { onArrive?.(); return; }
  const s = document.createElement("div");
  s.className = "flying-star"; s.setAttribute("aria-hidden", "true");
  s.innerHTML = `<svg viewBox="0 0 24 24"><use href="#i-star"/></svg>`;
  document.body.appendChild(s);
  const x0 = a.left + a.width / 2 - 24, y0 = a.top + a.height / 2 - 24, x1 = b.left + b.width / 2 - 24, y1 = b.top + b.height / 2 - 24;
  const mid = { x: (x0 + x1) / 2 + (Math.random() > 0.5 ? 80 : -80), y: Math.min(y0, y1) - 140 };
  const anim = s.animate([
    { transform: `translate(${x0}px,${y0}px) scale(0.4) rotate(0deg)`, opacity: 0 },
    { transform: `translate(${x0}px,${y0 - 40}px) scale(1.6) rotate(40deg)`, opacity: 1, offset: 0.18 },
    { transform: `translate(${mid.x}px,${mid.y}px) scale(1.2) rotate(200deg)`, opacity: 1, offset: 0.6 },
    { transform: `translate(${x1}px,${y1}px) scale(0.5) rotate(360deg)`, opacity: 0.9 }
  ], { duration: 1150, easing: "cubic-bezier(.5,0,.3,1)" });
  anim.onfinish = () => { s.remove(); sparkle(b.left + b.width / 2, b.top + b.height / 2, 22); onArrive?.(); };
}
