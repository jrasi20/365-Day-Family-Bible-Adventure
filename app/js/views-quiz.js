// Views part 5: the weekly family quiz (#/quiz/N) and the Scripture-card collection (#/cards).
// Quizzes are cooperative: no timer, no perfect-score gate, every answer comes with a short explanation.

import { app } from "./context.js?v=2";
import { audio } from "./audio.js?v=2";
import { confetti, sparkle } from "./fx.js?v=2";
import { $, esc, icon, dialog, toast, download } from "./ui.js?v=2";
import { avatar, scene } from "./views.js?v=2";
import { deal, cardUnlocked, cardsEarned, drawCard, canvasToBlob } from "./quiz.js?v=2";

const LETTERS = ["A", "B", "C", "D"];

function saveQuiz(week, patch) {
  app.store.update("huddles", hs => {
    const h = hs[week] || {};
    return { ...hs, [week]: { ...h, quiz: { ...(h.quiz || {}), ...patch }, updatedAt: new Date().toISOString() } };
  });
}

/** CSS-rendered Scripture card (gallery, reveal). The downloadable PNG is drawn separately on demand. */
export function scard(week, { locked = false, soon = false, big = false } = {}) {
  const w = app.repo.getWeek(week), q = app.quizzes.get(week);
  const cls = `scard r${w?.realm || 1} ${locked ? "locked" : ""} ${soon ? "soon" : ""} ${big ? "big" : ""}`;
  if (soon || !q) return `<span class="${cls}" aria-hidden="true"><span class="sc-week">Week ${week}</span><span class="sc-lock">${icon("sparkle")}</span><span class="sc-theme">Coming soon</span></span>`;
  if (locked) return `<span class="${cls}" aria-hidden="true"><span class="sc-week">Week ${week}</span><span class="sc-lock">${icon("lock")}</span><span class="sc-theme">${esc(w.theme)}</span></span>`;
  return `<span class="${cls}" aria-hidden="true"><span class="sc-shine"></span><span class="sc-week">Week ${week}</span><span class="sc-theme">${esc(w.theme)}</span>
    <span class="sc-verse">“${esc(q.memory.text)}”</span><span class="sc-ref">${esc(q.memory.ref)}</span></span>`;
}

// ---------------- quiz ----------------
let run = null;   // { week, deck, i, picked, right, members }
const quiz = {
  title: r => `Week ${r.args[0]} quiz`,
  tab: "journey",
  music: "huddle",
  render(r) {
    const n = Number(r.args[0]), w = app.repo.getWeek(n), q = app.quizzes.get(n);
    if (!w || w.finale) return `<section class="card empty"><h1 class="h-card">There's no quiz for that week</h1><a class="btn primary" href="#/journey">Journey map</a></section>`;
    const head = `<header class="huddle-head quiz-head">${scene(w.realm, { week: n, cls: "tall" })}
      <div class="realm-title"><p class="eyebrow">Week ${n} · Family Quiz</p><h1 class="h-display">${esc(w.theme)}</h1></div></header>`;
    if (!q) return `${head}<section class="card soft center quiz-soon">${icon("sparkle", "big-ic")}
      <h2 class="h-card">${app.quizzes.isStale(n) ? "This quiz is being refreshed" : "This quiz is on its way"}</h2>
      <p>${app.quizzes.isStale(n) ? "Week " + n + "'s readings were just updated, so its questions are being checked to match." : "Week " + n + "'s quiz arrives once its printable pages are final."} Your huddle is ready anytime.</p>
      <a class="btn primary" href="#/week/${n}">${icon("campfire")} Go to the huddle</a></section>`;
    return `${head}<section class="quiz-stage" id="quiz-box" aria-live="polite"></section>`;
  },
  mount(el, r) {
    const n = Number(r.args[0]), q = app.quizzes.get(n);
    if (!q) return;
    const box = $("#quiz-box", el);
    const members = app.S.household.members;
    const start = () => { run = { week: n, deck: deal(q), i: 0, picked: null, right: 0, members }; paintQ(box); };
    paintIntro(box, n, q, members);
    box.addEventListener("click", e => {
      const t = e.target.closest("button"); if (!t) return;
      if (t.dataset.start !== undefined || t.dataset.again !== undefined) { audio.play("transition", { vol: 0.6 }); start(); return; }
      if (t.dataset.opt !== undefined && run && run.picked === null) return answer(box, Number(t.dataset.opt), t);
      if (t.dataset.next !== undefined) { run.i++; run.picked = null; audio.tap(); run.i >= run.deck.length ? finish(box) : paintQ(box); }
      if (t.dataset.card !== undefined) cardDialog(n);
    });
  },
  unmount() { run = null; }
};

function paintIntro(box, n, q, members) {
  const h = app.S.huddles[n]?.quiz;
  box.innerHTML = `<div class="quiz-card intro">
    <div class="quiz-orb" aria-hidden="true">${icon("quiz")}</div>
    <h2 class="quiz-title">Ready, adventurers?</h2>
    <ul class="quiz-rules"><li>${icon("star")}<span>${q.questions.length} questions from this week's stories</span></li>
      <li>${icon("family")}<span>${members.length > 1 ? "Pass the device: everyone takes a turn" : "Work together and talk it over"}</span></li>
      <li>${icon("heart")}<span>No timer and no wrong way to play. Every answer teaches something.</span></li></ul>
    ${members.length ? `<div class="quiz-team" aria-label="Your team">${members.map(m => `<span class="team-chip">${avatar(m, "sm")}${esc(m.name)}</span>`).join("")}</div>` : ""}
    <button class="btn primary big shine" type="button" data-start>${icon("sparkle")} ${h?.completedAt ? "Play again" : "Start the quiz"}</button>
    ${h?.completedAt ? `<p class="fine center">Best so far: ${h.best} of ${q.questions.length} ${icon("star")}</p>` : ""}
  </div>`;
}

function paintQ(box) {
  const q = run.deck[run.i], d = app.repo.getDay(q.day), m = run.members.length ? run.members[run.i % run.members.length] : null;
  box.innerHTML = `<div class="quiz-card">
    <div class="quiz-top"><ol class="pips" aria-label="Question ${run.i + 1} of ${run.deck.length}">${run.deck.map((_, i) => `<li class="${i < run.i ? "done" : i === run.i ? "now" : ""}"></li>`).join("")}</ol>
      ${m ? `<span class="turn">${avatar(m, "sm")}<b>${esc(m.name)}'s turn</b></span>` : ""}</div>
    <p class="quiz-ref">${icon("book")} Day ${d.day} · ${esc(d.title)} · ${esc(d.scripture)}</p>
    <h2 class="quiz-q" tabindex="-1">${esc(q.q)}</h2>
    <div class="q-opts">${q.opts.map((o, i) => `<button class="q-opt" type="button" data-opt="${i}"><span class="q-letter">${LETTERS[i]}</span><span>${esc(o.text)}</span></button>`).join("")}</div>
    <div class="q-feedback" id="q-fb"></div>
  </div>`;
  $(".quiz-q", box).focus({ preventScroll: true });
}

function answer(box, i, btn) {
  const q = run.deck[run.i], ok = i === q.answer;
  run.picked = i; if (ok) run.right++;
  box.querySelectorAll(".q-opt").forEach((b, k) => { b.disabled = true; b.classList.toggle("right", k === q.answer); b.classList.toggle("miss", k === i && !ok); });
  const r = btn.getBoundingClientRect();
  if (ok) { audio.play("coin", { vol: 0.7, rate: 1 + run.right * 0.05 }); sparkle(r.left + r.width / 2, r.top + r.height / 2, 18); }
  else { audio.play("pop", { vol: 0.5 }); btn.classList.add("wiggle"); }
  const last = run.i + 1 >= run.deck.length;
  $("#q-fb", box).innerHTML = `<div class="fb ${ok ? "yes" : "no"}"><b>${ok ? `${icon("check")} Yes!` : `${icon("heart")} Good try!`}</b>
    <p>${ok ? "" : `The answer is <b>${esc(q.opts[q.answer].text)}</b>. `}${esc(q.explain)}</p>
    <button class="btn primary" type="button" data-next>${last ? `${icon("star")} See how we did` : `Next question ${icon("next")}`}</button></div>`;
  const nb = $("[data-next]", box); nb.focus({ preventScroll: true });
  requestAnimationFrame(() => $("#q-fb", box).scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }));
}

async function finish(box) {
  const n = run.week, total = run.deck.length, score = run.right;
  const before = app.S.huddles[n]?.quiz || {}, firstCard = !cardUnlocked(app.S.huddles, n);
  saveQuiz(n, { completedAt: before.completedAt || new Date().toISOString(), best: Math.max(before.best || 0, score), last: score, plays: (before.plays || 0) + 1 });
  const msg = score === total ? "Perfect teamwork!" : score >= Math.ceil(total * 0.6) ? "Wonderful work, team!" : "Great learning together!";
  box.innerHTML = `<div class="quiz-card end">
    <div class="score-orb" aria-hidden="true"><b>${score}</b><span>of ${total}</span></div>
    <div class="score-stars" aria-label="${score} of ${total} correct">${Array.from({ length: total }, (_, i) => `<span class="${i < score ? "lit" : ""}" style="--i:${i}">${icon("star")}</span>`).join("")}</div>
    <h2 class="quiz-title">${msg}</h2>
    <p class="center">${score === total ? "You knew every story this week." : "Every question is a story worth remembering. Play again anytime!"}</p>
    ${firstCard ? `<div class="card-reveal"><p class="eyebrow">New Scripture card unlocked!</p>${scard(n, { big: true })}</div>` : ""}
    <div class="end-actions">
      <button class="btn primary big shine" type="button" data-card>${icon("card")} ${firstCard ? "Open your card" : "View this week's card"}</button>
      <button class="btn ghost" type="button" data-again>${icon("shuffle")} Play again</button>
      <a class="btn ghost" href="#/week/${n}">${icon("campfire")} Huddle</a>
    </div></div>`;
  if (score === total) { audio.fanfare(); confetti(160); } else { audio.play("levelup"); confetti(70); }
  if (firstCard) setTimeout(() => audio.play("magic", { vol: 0.7 }), 700);
  const fresh = app.checkBadges(); if (fresh.length) setTimeout(() => app.celebrate(fresh), 1200);
}

// ---------------- card dialog: preview + downloads ----------------
export async function cardDialog(week) {
  const w = app.repo.getWeek(week), q = app.quizzes.get(week);
  if (!w || !q) return;
  const info = { week, theme: w.theme, truth: w.truth, realm: w.realm, ref: q.memory.ref, text: q.memory.text, family: app.familyName() };
  const alt = `Week ${week} Scripture card: ${q.memory.text} ${q.memory.ref}`;
  const d = dialog(`<div class="card-dlg"><h2 class="dlg-title">${icon("card")} Week ${week} Scripture card</h2>
    <div class="card-preview" id="cprev">${scard(week, { big: true })}</div>
    <p class="fine center">Save it to your device to print, frame or share with family.</p>
    <div class="dlg-actions wrap"><button class="btn primary" type="button" data-save="card">${icon("download")} Save card</button>
      <button class="btn ghost" type="button" data-save="bookmark">${icon("download")} Save bookmark</button>
      <button class="btn ghost" type="button" data-x>Close</button></div></div>`, { label: `Week ${week} Scripture card`, className: "celebrate" });
  audio.play("reveal", { vol: 0.6 });
  drawCard("card", info).then(c => {
    const box = $("#cprev", d.el); if (!box) return;
    box.innerHTML = `<img class="card-img" src="${c.toDataURL("image/png")}" alt="${esc(alt)}">`;
  }).catch(() => {});
  d.el.addEventListener("click", async e => {
    if (e.target.closest("[data-x]")) return d.close();
    const b = e.target.closest("[data-save]"); if (!b) return;
    b.disabled = true;
    try {
      const kind = b.dataset.save, blob = await canvasToBlob(await drawCard(kind, info));
      download(`week-${String(week).padStart(2, "0")}-scripture-${kind}.png`, blob, "image/png");
      toast(kind === "card" ? "Card saved" : "Bookmark saved"); audio.play("chime", { vol: 0.6 });
    } catch { toast("Sorry, this device couldn't save the image."); }
    b.disabled = false;
  });
}

// ---------------- card collection ----------------
const cards = {
  title: () => "Scripture cards",
  tab: "badges",
  render() {
    const avail = app.quizzes.weeks(), got = cardsEarned(app.S.huddles, app.quizzes);
    const weeks = app.repo.weeks().filter(w => !w.finale);
    return `<header class="page-head"><p class="eyebrow">Collect all 52</p><h1 class="h-display">Scripture Cards</h1>
      <p>Finish a week's quiz or family huddle to unlock its memory-verse card. Save any card or bookmark to print.</p>
      <div class="collect-bar"><div class="bar" role="progressbar" aria-valuemin="0" aria-valuemax="52" aria-valuenow="${got.length}" aria-label="${got.length} of 52 cards collected"><i style="width:${(got.length / 52) * 100}%"></i></div>
        <b>${got.length}</b><span>of 52</span></div>
      ${avail.length < 52 ? `<p class="fine">${avail.length} cards are ready now. More arrive as each week's pages are finalized.</p>` : ""}</header>
    <section class="card-grid">${weeks.map(w => {
      const has = avail.includes(w.week), open = has && got.includes(w.week);
      const label = !has ? `Week ${w.week} card coming soon` : open ? `Week ${w.week}: ${w.theme}. Open card` : `Week ${w.week} card locked. Play the quiz to unlock`;
      return has ? `<a class="card-slot" href="${open ? "#/cards?w=" + w.week : "#/quiz/" + w.week}" data-w="${open ? w.week : ""}" aria-label="${esc(label)}">${scard(w.week, { locked: !open })}</a>`
        : `<span class="card-slot" role="img" aria-label="${esc(label)}">${scard(w.week, { soon: true })}</span>`;
    }).join("")}</section>`;
  },
  mount(el, r) {
    el.addEventListener("click", e => { const a = e.target.closest("[data-w]"); if (a && a.dataset.w) { e.preventDefault(); cardDialog(Number(a.dataset.w)); } });
    const w = Number(r.query.get("w")); if (w && cardUnlocked(app.S.huddles, w)) cardDialog(w);
  }
};

export const quizViews = { quiz, cards };
