// quizRepository + Scripture-card rewards.
// data/quizzes.json holds one cooperative quiz and one public-domain (KJV) memory verse per curated week.
// A quiz is only served while its 'source' fingerprint still matches the canonical week (same FNV-1a hash as
// scripts/quizzes.py), so families never get questions about readings the print team has since changed.

export const QUIZ_SIZE_MIN = 3;

/** FNV-1a 32-bit over UTF-8, hex. Must match scripts/quizzes.py fingerprint(). */
export function fnv1a(text) {
  let h = 0x811c9dc5;
  for (const b of new TextEncoder().encode(text)) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; }
  return h.toString(16).padStart(8, "0");
}
export function weekFingerprint(repo, week) {
  const w = repo.getWeek(week); if (!w) return "";
  return fnv1a(w.days.map(n => { const d = repo.getDay(n); return `${d.day}|${d.title}|${d.scripture}`; }).join("\n"));
}

export function createQuizRepo(data, repo) {
  const ok = new Map(), stale = new Set();
  for (const w of data?.weeks || []) {
    const qs = (w.questions || []).filter(q => q && q.q && Array.isArray(q.options) && q.options.length >= 2 && repo.getWeek(w.week)?.days.includes(q.day));
    if (qs.length < QUIZ_SIZE_MIN || !w.memory?.text) continue;
    if (w.source !== weekFingerprint(repo, w.week)) { stale.add(w.week); continue; }
    ok.set(w.week, Object.freeze({ week: w.week, memory: w.memory, questions: qs }));
  }
  return {
    get: week => ok.get(Number(week)) || null,
    isStale: week => stale.has(Number(week)),
    weeks: () => [...ok.keys()].sort((a, b) => a - b),
    count: () => ok.size
  };
}

export const emptyQuizRepo = { get: () => null, isStale: () => false, weeks: () => [], count: () => 0 };

export async function loadQuizzes(repo, { fetchImpl = fetch } = {}) {
  for (const base of ["data/", "../data/"]) {
    try {
      const res = await fetchImpl(base + "quizzes.json", { cache: "no-cache" });
      if (res.ok) return createQuizRepo(await res.json(), repo);
    } catch { /* try the next location */ }
  }
  return emptyQuizRepo;   // quizzes are an extra: the daily plan works without them
}

/** Shuffle questions and each question's options. Options are stored correct-first. */
export function deal(quiz, rnd = Math.random) {
  const mix = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
  return quiz.questions.map(q => {
    const opts = mix(q.options.map((text, i) => ({ text, right: i === 0 })));
    return { ...q, opts, answer: opts.findIndex(o => o.right) };
  }).sort((a, b) => a.day - b.day);
}

/** Weekly cards: earned by finishing that week's quiz (any score) or its huddle, for weeks with a reviewed card. */
export function cardUnlocked(huddles, week) {
  const h = huddles?.[week];
  return !!(h && (h.quiz?.completedAt || h.completedAt));
}
export function cardsEarned(huddles, quizRepo) {
  return quizRepo.weeks().filter(w => cardUnlocked(huddles, w));
}

// ---------------- card artwork (canvas, made on demand, never stored) ----------------
const REALM_SKY = {
  1: ["#0b2a78", "#2a62d8", "#ffcf8a"],
  2: ["#1d0f52", "#7a3fb8", "#ff9e7a"],
  3: ["#062f63", "#1f86c4", "#ffe2a8"],
  4: ["#2b1060", "#c05a9a", "#ffe3a1"]
};

function wrap(ctx, text, maxW) {
  const words = String(text).split(/\s+/), lines = [];
  let line = "";
  for (const w of words) {
    const t = line ? line + " " + w : w;
    if (ctx.measureText(t).width > maxW && line) { lines.push(line); line = w; } else line = t;
  }
  if (line) lines.push(line);
  return lines;
}
function fitText(ctx, text, font, maxW, maxH, start, min, lh = 1.3) {
  for (let size = start; size >= min; size -= 2) {
    ctx.font = font(size);
    const lines = wrap(ctx, text, maxW);
    if (lines.length * size * lh <= maxH) return { size, lines };
  }
  ctx.font = font(min);
  return { size: min, lines: wrap(ctx, text, maxW) };
}
function star(ctx, x, y, r, a = 1) {
  ctx.save(); ctx.globalAlpha = a; ctx.beginPath();
  for (let i = 0; i < 10; i++) { const rr = i % 2 ? r * 0.42 : r, t = -Math.PI / 2 + i * Math.PI / 5; ctx.lineTo(x + Math.cos(t) * rr, y + Math.sin(t) * rr); }
  ctx.closePath(); ctx.fill(); ctx.restore();
}
function rounded(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.roundRect ? ctx.roundRect(x, y, w, h, r) : ctx.rect(x, y, w, h); }

/**
 * Draw a Scripture card or bookmark. kind: "card" (1080x1350) | "bookmark" (600x1800).
 * info: { week, theme, truth, realm, ref, text, family }
 */
export async function drawCard(kind, info) {
  try { await Promise.all(["700 40px Cinzel", "italic 500 40px Lora", "800 20px Nunito"].map(f => document.fonts?.load?.(f))); } catch {}
  const W = kind === "bookmark" ? 600 : 1080, H = kind === "bookmark" ? 1800 : 1350;
  const c = document.createElement("canvas"); c.width = W; c.height = H;
  const ctx = c.getContext("2d");
  const [top, mid, low] = REALM_SKY[info.realm] || REALM_SKY[1];
  const serif = s => `italic 500 ${s}px Lora, Georgia, serif`, display = s => `700 ${s}px Cinzel, Georgia, serif`, body = s => `800 ${s}px Nunito, Arial, sans-serif`;

  // sky
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(0.62, mid); g.addColorStop(1, low);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const glow = ctx.createRadialGradient(W / 2, H * 0.36, 10, W / 2, H * 0.36, W * 0.85);
  glow.addColorStop(0, "rgba(255,240,200,.55)"); glow.addColorStop(0.45, "rgba(255,220,150,.12)"); glow.addColorStop(1, "rgba(0,0,0,0)");
  ctx.fillStyle = glow; ctx.fillRect(0, 0, W, H);
  // light rays
  ctx.save(); ctx.translate(W / 2, H * 0.36); ctx.globalAlpha = 0.07; ctx.fillStyle = "#fff6d6";
  for (let i = 0; i < 18; i++) { ctx.rotate(Math.PI / 9); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(W, -40); ctx.lineTo(W, 40); ctx.fill(); }
  ctx.restore();
  // stars (deterministic per week)
  let seed = info.week * 9301 + 49297; const rnd = () => ((seed = (seed * 9301 + 49297) % 233280) / 233280);
  ctx.fillStyle = "#fff8e0";
  for (let i = 0; i < (kind === "bookmark" ? 40 : 60); i++) star(ctx, rnd() * W, rnd() * H * 0.55, 1.5 + rnd() * 4, 0.35 + rnd() * 0.5);
  // glass panel + double gold frame
  const m = kind === "bookmark" ? 34 : 48;
  const gold = ctx.createLinearGradient(0, 0, W, H); gold.addColorStop(0, "#fff2bf"); gold.addColorStop(0.35, "#f6c453"); gold.addColorStop(0.7, "#b8801c"); gold.addColorStop(1, "#ffe7a3");
  const pg = ctx.createLinearGradient(0, m, 0, H - m); pg.addColorStop(0, "rgba(5,15,51,.38)"); pg.addColorStop(0.55, "rgba(5,15,51,.42)"); pg.addColorStop(1, "rgba(8,14,48,.82)");
  rounded(ctx, m, m, W - 2 * m, H - 2 * m, 36); ctx.fillStyle = pg; ctx.fill();
  ctx.lineWidth = 8; ctx.strokeStyle = gold; ctx.stroke();
  rounded(ctx, m + 18, m + 18, W - 2 * m - 36, H - 2 * m - 36, 26); ctx.lineWidth = 2.5; ctx.stroke();
  // corner stars
  ctx.fillStyle = gold;
  for (const [x, y] of [[m + 18, m + 18], [W - m - 18, m + 18], [m + 18, H - m - 18], [W - m - 18, H - m - 18]]) star(ctx, x, y, 16);

  ctx.textAlign = "center"; ctx.textBaseline = "alphabetic";
  const cx = W / 2, inner = W - 2 * m - (kind === "bookmark" ? 70 : 150);
  // header
  let y = m + (kind === "bookmark" ? 110 : 120);
  ctx.fillStyle = "#ffe7a3"; ctx.font = body(kind === "bookmark" ? 24 : 30); ctx.letterSpacing = "6px";
  ctx.fillText(`WEEK ${info.week}`, cx, y); ctx.letterSpacing = "0px";
  y += kind === "bookmark" ? 62 : 72;
  const th = fitText(ctx, info.theme.toUpperCase(), display, inner, kind === "bookmark" ? 150 : 130, kind === "bookmark" ? 44 : 58, 26, 1.15);
  ctx.fillStyle = gold; ctx.shadowColor = "rgba(0,0,0,.45)"; ctx.shadowBlur = 12; ctx.shadowOffsetY = 3;
  th.lines.forEach((l, i) => ctx.fillText(l, cx, y + i * th.size * 1.15));
  ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
  y += th.lines.length * th.size * 1.15 + (kind === "bookmark" ? 30 : 34);
  // divider
  ctx.strokeStyle = gold; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(cx - 140, y); ctx.lineTo(cx - 24, y); ctx.moveTo(cx + 24, y); ctx.lineTo(cx + 140, y); ctx.stroke();
  ctx.fillStyle = gold; star(ctx, cx, y, 13);
  y += kind === "bookmark" ? 70 : 60;
  const bk = kind === "bookmark";
  // lay out the bottom first (footer, truth ribbon, reference) so the verse can never overlap them
  const footY = H - m - (bk ? 70 : 64);
  let refY = footY - (bk ? 120 : 110);
  if (info.truth) {
    const t = fitText(ctx, info.truth, body, inner - 40, 90, bk ? 28 : 32, 18, 1.25);
    const rh = t.lines.length * t.size * 1.25 + 40, rTop = footY - (bk ? 60 : 56) - rh;
    rounded(ctx, cx - inner / 2, rTop, inner, rh, rh / 2); ctx.fillStyle = gold; ctx.fill();
    ctx.fillStyle = "#3a2508"; t.lines.forEach((l, i) => ctx.fillText(l, cx, rTop + 20 + t.size * 0.95 + i * t.size * 1.25));
    refY = rTop - (bk ? 70 : 64);
  }
  ctx.fillStyle = "#ffe7a3"; ctx.font = display(bk ? 34 : 42); ctx.fillText(info.ref, cx, refY);
  ctx.font = body(bk ? 18 : 20); ctx.fillStyle = "rgba(255,240,210,.8)"; ctx.fillText("King James Version", cx, refY + (bk ? 32 : 36));
  // verse fills the space between the divider and the reference, centred
  const vh = refY - (bk ? 70 : 76) - y;
  const v = fitText(ctx, `\u201C${info.text}\u201D`, serif, inner, vh, bk ? 50 : 66, 24, 1.38);
  ctx.fillStyle = "#fffaf0"; ctx.shadowColor = "rgba(0,0,0,.5)"; ctx.shadowBlur = 14;
  const vy = y + v.size + Math.max(0, (vh - v.lines.length * v.size * 1.38) / 2);
  v.lines.forEach((l, i) => ctx.fillText(l, cx, vy + i * v.size * 1.38));
  ctx.shadowBlur = 0;
  // footer
  ctx.fillStyle = "rgba(255,246,220,.85)"; ctx.font = body(bk ? 20 : 24);
  ctx.fillText(info.family ? `${info.family} · 365-Day Family Bible Adventure` : "365-Day Family Bible Adventure", cx, footY, W - 2 * m - 60);
  return c;
}

export function canvasToBlob(c) {
  return new Promise(res => c.toBlob(b => res(b), "image/png"));
}
