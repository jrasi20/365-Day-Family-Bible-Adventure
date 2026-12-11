// Views part 2: the daily quest (Read, Discover, Talk, Do, Pray, Complete), the weekly family
// huddle with its Story Order game, and the Day 365 year-end celebration.

import { app } from "./context.js?v=2";
import { audio, reader } from "./audio.js?v=2";
import { confetti, flyStar, sparkle, fireworks } from "./fx.js?v=2";
import { $, $$, esc, icon, dialog, toast, announce, confirmDialog } from "./ui.js?v=2";
import { scene, avatar, celebrateDay, celebrateBadges } from "./views.js?v=2";
import { uid } from "./storage.js?v=2";
import { localDateKey } from "./progress.js?v=2";
import { cardUnlocked } from "./quiz.js?v=2";
import { scard, cardDialog } from "./views-quiz.js?v=2";

const STEPS = [
  { id: "read", label: "Read", icon: "book", heading: "Read together" },
  { id: "discover", label: "Discover", icon: "discover", heading: "Discover" },
  { id: "talk", label: "Talk", icon: "talk", heading: "Talk together" },
  { id: "do", label: "Do", icon: "do", heading: "Do it together" },
  { id: "pray", label: "Pray", icon: "pray", heading: "Pray together" },
  { id: "done", label: "Star", icon: "star", heading: "Mark the journey" }
];

const bibleLink = ref => `https://www.biblegateway.com/passage/?search=${encodeURIComponent(ref)}`;

/** Original, age-flexible reading tips (not tied to any translation). Rotates so it stays fresh. */
const READ_TIPS = [
  ["Little listeners", "Listen for one word that repeats, and clap when you hear it."],
  ["Readers", "Take turns reading a few verses each."],
  ["Big thinkers", "Notice who is speaking and what changes by the end."],
  ["Little listeners", "Close your eyes and picture the scene while it's read."],
  ["Readers", "Read it once quietly, then once aloud with feeling."],
  ["Big thinkers", "Find the verse that feels like the heart of the passage."],
  ["Little listeners", "Hold up a finger every time someone new appears in the story."]
];

// ---------------- the quest ----------------
let qs = null;   // per-visit quest state
const peeked = new Set();   // future days the family chose to open early this session
const quest = {
  title: r => `Day ${r.args[0] || ""}`,
  tab: "journey",
  music: "quest",
  render(r) {
    const n = Number(r.args[0]);
    const d = app.repo.getDay(n);
    if (!d) return `<section class="card empty"><h1>That day doesn't exist</h1><a class="btn primary" href="#/">Go home</a></section>`;
    const done = app.completed().has(n);
    if (app.settings.lockFuture && !done && n > app.currentDay() && !peeked.has(n)) {
      qs = null;
      return `<section class="card parchment locked-day"><span class="lock-ic">${icon("lock")}</span><p class="eyebrow">Day ${n} · ${esc(d.scripture)}</p>
        <h1 class="h-display">${esc(d.title)} is coming up</h1><p>Your family is on Day ${app.currentDay()}. Families can still jump ahead anytime.</p>
        <div class="dlg-actions"><a class="btn primary" href="#/day/${app.currentDay()}">Go to Day ${app.currentDay()}</a>
        <button class="btn ghost" type="button" onclick="this.dispatchEvent(new CustomEvent('peek',{bubbles:true}))">Open Day ${n} anyway</button></div></section>`;
    }
    const saved = app.S.progress.steps?.[n] ?? 0;
    qs = { n, d, step: done ? 0 : Math.min(saved, 5), max: done ? 5 : saved, members: new Set(app.S.household.members.map(m => m.id)) };
    const realm = app.repo.realmOf(n);
    return `
    <div class="quest">
      <header class="quest-top">
        <a class="icon-btn" href="#/" aria-label="Close and go home">${icon("x")}</a>
        <div class="qt-text"><p class="eyebrow">Day ${n} · Week ${d.week <= 52 ? d.week : "Finale"}</p><p class="qt-title">${esc(d.title)}</p></div>
        <span class="qt-star ${done ? "done" : ""}" aria-label="${done ? "Day complete" : "Not complete yet"}">${icon(done ? "star" : "star-o")}</span>
      </header>
      <ol class="rail" role="tablist" aria-label="Steps of today's adventure">${STEPS.map((s, i) => `<li><button role="tab" class="rail-step" data-step="${i}" id="tab-${s.id}" aria-controls="panel" type="button">
        <span class="rs-ic">${icon(s.icon)}</span><span class="rs-l">${s.label}</span></button></li>`).join("")}<li class="rail-line" aria-hidden="true"><i></i></li></ol>
      <section class="quest-stage">
        ${scene(realm.id, { week: d.week, cls: "quest-scene" })}
        <div class="step-panel card parchment" id="panel" role="tabpanel" tabindex="-1" aria-live="polite"></div>
      </section>
      <footer class="quest-nav">
        <button class="btn ghost" type="button" data-move="-1">${icon("back")} <span>Back</span></button>
        <button class="btn primary" type="button" data-move="1"><span>Next</span> ${icon("next")}</button>
      </footer>
    </div>`;
  },
  mount(el, r) {
    if (!qs) { el.addEventListener("peek", () => { peeked.add(Number(r.args[0])); app.refresh(); }); return; }
    document.body.classList.add("immersive");
    paintStep(el, false);
    el.addEventListener("click", e => onQuestClick(e, el));
    el.addEventListener("input", e => onQuestInput(e));
    // swipe between steps
    let sx = 0, sy = 0, st = 0;
    const stage = $(".quest-stage", el);
    stage.addEventListener("touchstart", e => { const t = e.touches[0]; sx = t.clientX; sy = t.clientY; st = Date.now(); }, { passive: true });
    stage.addEventListener("touchend", e => {
      const t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
      if (Date.now() - st < 600 && Math.abs(dx) > 70 && Math.abs(dx) > Math.abs(dy) * 1.6 && !e.target.closest("textarea,input")) move(el, dx < 0 ? 1 : -1);
    }, { passive: true });
    this._key = e => {
      if (e.target.closest("textarea,input,[role=dialog]") || document.body.classList.contains("has-dialog")) return;
      if (e.key === "ArrowRight") move(el, 1); if (e.key === "ArrowLeft") move(el, -1);
    };
    addEventListener("keydown", this._key);
  },
  unmount() { document.body.classList.remove("immersive"); reader.stop(); removeEventListener("keydown", this._key); qs = null; }
};

function move(el, dir) {
  const to = qs.step + dir;
  if (to < 0) return;
  if (to > 5) return;
  goStep(el, to);
}
function goStep(el, i) {
  reader.stop();
  const dir = i > qs.step ? 1 : -1;
  qs.step = i; qs.max = Math.max(qs.max, i);
  if (!app.completed().has(qs.n)) app.store.update("progress", p => ({ ...p, steps: { ...(p.steps || {}), [qs.n]: Math.max(p.steps?.[qs.n] || 0, i) } }));
  audio.step();
  paintStep(el, true, dir);
}

function paintStep(el, animate, dir = 1) {
  const s = STEPS[qs.step], d = qs.d, n = qs.n;
  $$(".rail-step", el).forEach((b, i) => {
    b.classList.toggle("on", i === qs.step); b.classList.toggle("seen", i <= qs.max);
    b.setAttribute("aria-selected", String(i === qs.step)); b.tabIndex = i === qs.step ? 0 : -1;
  });
  $(".rail-line i", el).style.width = `${(qs.max / 5) * 100}%`;
  const panel = $("#panel", el);
  panel.setAttribute("aria-labelledby", `tab-${s.id}`);
  const speak = text => app.settings.readAloud && reader.supported ? `<button class="btn chip-btn" type="button" data-speak="${esc(text)}">${icon("speaker")} Read aloud</button>` : "";
  const note = app.S.notes[n]?.text || "";
  let body = "";
  if (s.id === "read") {
    const tip = READ_TIPS[(n - 1) % READ_TIPS.length];
    body = `<p class="step-kicker">${icon("book")} ${s.heading}</p>
      <h2 class="scripture-big">${esc(d.scripture)}</h2>
      <p class="step-text">Open your Bible to <b>${esc(d.scripture)}</b> and read it together. Today's story: <b>${esc(d.title)}</b>.</p>
      <div class="tip"><b>${esc(tip[0])}:</b> ${esc(tip[1])}</div>
      <div class="step-actions"><a class="btn ghost" href="${bibleLink(d.scripture)}" target="_blank" rel="noopener noreferrer">${icon("book")} Open the passage online <span class="ext">(BibleGateway, new tab)</span></a></div>
      <p class="fine">Use any translation your family loves. This app shares references and original prompts, never copyrighted Bible text.</p>`;
  } else if (s.id === "discover") {
    body = `<p class="step-kicker">${icon("discover")} ${s.heading}</p><p class="step-big">${esc(d.discover)}</p>
      <div class="step-actions">${speak(d.discover)}</div><p class="theme-line">${icon("sparkle")} This week: <b>${esc(d.theme)}</b></p>`;
  } else if (s.id === "talk") {
    const members = app.S.household.members;
    body = `<p class="step-kicker">${icon("talk")} ${s.heading}</p><p class="step-big">${esc(d.familyPrompt)}</p>
      <div class="step-actions">${speak(d.familyPrompt)}${members.length >= 2 ? `<button class="btn chip-btn" type="button" data-spin>${icon("shuffle")} Who answers first?</button>` : ""}</div>
      <div class="spinner" id="spinner" aria-live="polite"></div>
      <label class="field note"><span>What does your family want to remember? <small>(private, saved on this device)</small></span>
        <textarea id="day-note" rows="3" maxlength="2000" placeholder="Write a short family note…">${esc(note)}</textarea><small class="saved" id="note-saved" aria-live="polite"></small></label>`;
  } else if (s.id === "do") {
    body = `<p class="step-kicker">${icon("do")} ${s.heading}</p><p class="step-big">${esc(d.do)}</p>
      <div class="step-actions">${speak(d.do)}</div>
      <p class="fine">Most activities use things you already have at home. Adapt it for your family's ages.</p>`;
  } else if (s.id === "pray") {
    body = `<p class="step-kicker">${icon("pray")} ${s.heading}</p><p class="step-big prayer">${esc(d.pray)}</p>
      <div class="step-actions">${speak(d.pray)}<button class="btn chip-btn" type="button" data-add-prayer>${icon("plus")} Add a prayer request</button></div>
      <p class="fine">A prayer starter, not a script. Add your own words, or let each person pray one sentence.</p>`;
  } else {
    const done = app.completed().has(n), members = app.S.household.members;
    body = `<p class="step-kicker">${icon("star")} ${s.heading}</p>
      <h2 class="h-display center">${done ? "You've completed this adventure" : "Ready to add today's star?"}</h2>
      <div class="star-row">${members.length ? `<fieldset class="who"><legend>Who joined today?</legend><div class="who-chips">${members.map(m => `<label class="who-chip">
        <input type="checkbox" value="${m.id}" ${qs.members.has(m.id) ? "checked" : ""}>${avatar(m, "sm")}<span>${esc(m.name)}</span></label>`).join("")}</div></fieldset>` : ""}
      <button class="seal ${done ? "done" : ""}" type="button" data-complete aria-label="${done ? `Day ${n} is complete. Tap to celebrate again` : `Mark Day ${n} complete`}">
        <span class="seal-wax">${icon(done ? "check" : "star")}</span><span class="seal-text">${done ? "Completed" : `Mark Day ${n} complete`}</span></button></div>
      ${done ? `<p class="fine center">Completed on ${new Date(app.S.progress.completions[n].date + "T12:00").toLocaleDateString()}. <button class="link-btn" type="button" data-undo>Undo</button></p>` : `<p class="fine center">One star for your family's journey map.</p>`}`;
  }
  const cls = animate ? (dir > 0 ? "enter-right" : "enter-left") : "";
  panel.innerHTML = `<div class="step-inner ${cls}">${body}</div>`;
  const nav = $(".quest-nav", el);
  $('[data-move="-1"]', nav).disabled = qs.step === 0;
  const nextBtn = $('[data-move="1"]', nav);
  nextBtn.hidden = qs.step === 5;
  $("span", nextBtn).textContent = qs.step === 4 ? "Finish" : "Next";
  if (animate) panel.focus({ preventScroll: true });
  panel.scrollTop = 0;
}

async function onQuestClick(e, el) {
  const t = e.target;
  const stepBtn = t.closest(".rail-step"); if (stepBtn) return goStep(el, Number(stepBtn.dataset.step));
  const mv = t.closest("[data-move]"); if (mv) return move(el, Number(mv.dataset.move));
  const sp = t.closest("[data-speak]");
  if (sp) {
    if (reader.speaking) { reader.stop(); sp.innerHTML = `${icon("speaker")} Read aloud`; return; }
    sp.innerHTML = `${icon("stop")} Stop`; reader.speak(sp.dataset.speak, { onend: () => { sp.innerHTML = `${icon("speaker")} Read aloud`; } });
    return;
  }
  if (t.closest("[data-spin]")) return spin(el);
  if (t.closest("[data-add-prayer]")) return quickPrayer();
  if (t.closest(".who-chip input")) { const i = t.closest("input"); i.checked ? qs.members.add(i.value) : qs.members.delete(i.value); audio.tap(); return; }
  if (t.closest("[data-undo]")) {
    if (await confirmDialog({ title: `Undo Day ${qs.n}?`, body: "<p>This removes the star for this day. Notes and journal entries stay.</p>", confirm: "Remove star" })) {
      app.store.update("progress", p => { const c = { ...p.completions }; delete c[qs.n]; return { ...p, completions: c }; });
      app.updateHeader(); paintStep(el, false); $(".qt-star", el).classList.remove("done"); toast(`Day ${qs.n} unmarked`);
    }
    return;
  }
  const seal = t.closest("[data-complete]");
  if (seal) {
    const wasDone = app.completed().has(qs.n);
    const members = [...qs.members].filter(id => app.member(id));
    const { isNew, next } = app.complete(qs.n, members);
    seal.classList.add("pressing");
    const n = qs.n;
    const target = $("#star-pill")?.offsetParent ? $("#star-pill") : $(".qt-star", el);
    flyStar($(".seal-wax", seal), target, { onArrive: () => { app.updateHeader(); $("#star-pill")?.classList.add("bump"); setTimeout(() => $("#star-pill")?.classList.remove("bump"), 600); } });
    announce(`Day ${n} complete. ${app.completed().size} stars.`);
    setTimeout(async () => {
      if (!qs) return;
      paintStep(el, false); $(".qt-star", el).classList.add("done"); $(".qt-star", el).innerHTML = icon("star");
      await celebrateDay({ day: n, isNew: isNew && !wasDone, next, members });
      const fresh = app.checkBadges();
      if (fresh.length) await celebrateBadges(fresh);
    }, 700);
  }
}

let noteTimer;
function onQuestInput(e) {
  if (e.target.id !== "day-note") return;
  const text = e.target.value, n = qs.n;
  const s = $("#note-saved"); if (s) s.textContent = "Saving…";
  clearTimeout(noteTimer);
  noteTimer = setTimeout(() => {
    app.store.update("notes", notes => { const o = { ...notes }; if (text.trim()) o[n] = { text, updatedAt: new Date().toISOString() }; else delete o[n]; return o; });
    if (s) s.textContent = "Saved on this device";
  }, 500);
}

function spin(el) {
  const ms = app.S.household.members, box = $("#spinner", el);
  if (!ms.length || !box) return;
  let i = 0, steps = 14 + Math.floor(Math.random() * ms.length), delay = 60;
  const winner = (Math.floor(Math.random() * ms.length) + (app.S.progress.spinSeed || 0)) % ms.length;
  steps += (winner - steps % ms.length + ms.length) % ms.length;
  const tick = () => {
    const m = ms[i % ms.length];
    box.innerHTML = `<span class="spin-pick ${i >= steps ? "win" : ""}">${avatar(m)}<b>${esc(m.name)}</b>${i >= steps ? " answers first!" : ""}</span>`;
    audio.play(i >= steps ? "reveal" : "click", { vol: i >= steps ? 0.8 : 0.35, rate: 1 + (i % 3) * 0.05 });
    if (i >= steps) { const r = box.getBoundingClientRect(); sparkle(r.left + r.width / 2, r.top + r.height / 2, 20); return; }
    i++; delay *= 1.12; setTimeout(tick, delay);
  };
  tick();
}

function quickPrayer() {
  const d = dialog(`<h2 class="dlg-title">${icon("heart")} Add a prayer request</h2>
    <form id="qp" class="stack"><label class="field"><span>Prayer or praise</span><input name="title" maxlength="120" required autofocus autocomplete="off" placeholder="e.g. Grandma's surgery on Friday"></label>
    <label class="field"><span>Details <small>(optional)</small></span><textarea name="details" rows="2" maxlength="1000"></textarea></label>
    <div class="dlg-actions"><button class="btn ghost" type="button" data-x>Cancel</button><button class="btn primary" type="submit">Save prayer</button></div></form>`, { label: "Add a prayer request" });
  d.el.addEventListener("click", e => { if (e.target.closest("[data-x]")) d.close(); });
  $("#qp", d.el).addEventListener("submit", async e => {
    e.preventDefault();
    const f = e.target, title = f.title.value.trim(); if (!title) return;
    app.store.update("prayers", list => [{ id: uid(), title, details: f.details.value.trim(), added: localDateKey(), tag: "", status: "praying", answeredDate: "", praise: "", day: qs?.n || null, updatedAt: new Date().toISOString() }, ...list]);
    d.close(); audio.play("chime", { vol: 0.6 }); toast("Added to your prayer journal");
    const fresh = app.checkBadges(); if (fresh.length) celebrateBadges(fresh);
  });
}

// ---------------- weekly huddle ----------------
const FIELDS = [
  ["discovery", "Our favorite discovery this week", "What surprised or encouraged us?"],
  ["learned", "What we learned about God", "God is…"],
  ["truth", "A truth to remember", ""],
  ["challenge", "Our family action or service challenge", "This week we will…"],
  ["prayer", "Our prayer together", "Thank You, God, for…"]
];
const huddle = {
  title: r => (Number(r.args[0]) === 53 ? "Year-end celebration" : `Week ${r.args[0]} huddle`),
  tab: "journey",
  music: "huddle",
  render(r) {
    const n = Number(r.args[0]), w = app.repo.getWeek(n);
    if (!w) return `<section class="card empty"><h1>That week doesn't exist</h1><a class="btn primary" href="#/journey">Journey map</a></section>`;
    if (w.finale) return finaleRender(w);
    const h = app.S.huddles[n] || {}, completed = app.completed();
    const done = w.days.filter(d => completed.has(d)).length;
    return `
    <header class="huddle-head">${scene(w.realm, { week: n, cls: "tall campfire-scene" })}
      <div class="realm-title"><p class="eyebrow">Week ${n} · Family Huddle</p><h1 class="h-display">${esc(w.theme)}</h1>
      <p class="chip gold">${done} of 7 adventures complete</p></div></header>
    ${done < 7 ? `<p class="card soft grace">${icon("heart")} Huddle whenever you're ready. You don't need all seven stars first.</p>` : ""}

    ${quizBanner(n)}

    <section class="card" aria-labelledby="fav-h">
      <h2 id="fav-h" class="h-card">${icon("star")} Our favorite story this week</h2>
      <div class="story-picks" role="radiogroup" aria-label="Favorite story">${w.days.map(dn => { const d = app.repo.getDay(dn);
        return `<label class="story-pick"><input type="radio" name="fav" value="${dn}" ${Number(h.favorite) === dn ? "checked" : ""}>
        <span><b>${esc(d.title)}</b><small>Day ${dn} · ${esc(d.scripture)}</small>${completed.has(dn) ? icon("star", "pick-star") : ""}</span></label>`; }).join("")}</div>
    </section>

    <section class="card game-card" aria-labelledby="order-h">
      <h2 id="order-h" class="h-card">${icon("shuffle")} Story Order Challenge</h2>
      <p>Work together: tap this week's stories <b>in the order they happen</b>. Pass the device around!</p>
      <div class="order-game" id="order-game"></div>
    </section>

    <section class="card parchment" aria-labelledby="ref-h">
      <h2 id="ref-h" class="h-card">${icon("campfire")} Talk it over</h2>
      ${FIELDS.map(([k, label, ph]) => `<label class="field"><span>${label}</span>
        <textarea data-h="${k}" rows="2" maxlength="1500" placeholder="${esc(k === "truth" ? w.truth : ph)}">${esc(h[k] || "")}</textarea></label>`).join("")}
      <small class="saved" id="h-saved" aria-live="polite"></small>
    </section>

    <div class="huddle-done">
      <button class="btn primary big shine" type="button" data-finish>${icon("campfire")} ${h.completedAt ? "Huddle complete! Celebrate again" : "We finished our huddle!"}</button>
      ${n < 52 ? `<a class="btn ghost" href="#/day/${w.last + 1}">On to Week ${n + 1} ${icon("next")}</a>` : `<a class="btn ghost" href="#/day/365">On to the finale ${icon("next")}</a>`}
    </div>`;
  },
  mount(el, r) {
    const n = Number(r.args[0]), w = app.repo.getWeek(n);
    if (!w) return;
    if (w.finale) return finaleMount(el);
    orderGame($("#order-game", el), w);
    let t;
    el.addEventListener("input", e => {
      const k = e.target.dataset.h; if (!k) return;
      $("#h-saved", el).textContent = "Saving…";
      clearTimeout(t);
      t = setTimeout(() => { saveHuddle(n, { [k]: e.target.value }); $("#h-saved", el).textContent = "Saved on this device"; }, 450);
    });
    el.addEventListener("change", e => { if (e.target.name === "fav") { saveHuddle(n, { favorite: Number(e.target.value) }); audio.tap(); } });
    el.addEventListener("click", async e => {
      const cb = e.target.closest("[data-card]"); if (cb) { cardDialog(Number(cb.dataset.card)); return; }
      if (!e.target.closest("[data-finish]")) return;
      saveHuddle(n, { completedAt: app.S.huddles[n]?.completedAt || new Date().toISOString() });
      audio.fanfare(); confetti(160); audio.voice("vo-huddle");
      toast(`Week ${n} huddle complete!`);
      const fresh = app.checkBadges(); if (fresh.length) await celebrateBadges(fresh);
      e.target.closest("[data-finish]").innerHTML = `${icon("campfire")} Huddle complete! Celebrate again`;
    });
  }
};
/** Quiz + Scripture-card call to action on the huddle page. */
function quizBanner(n) {
  const q = app.quizzes.get(n), qd = app.S.huddles[n]?.quiz, open = cardUnlocked(app.S.huddles, n);
  if (!q) return `<section class="card soft quiz-banner pending">${icon("quiz", "qb-ic")}<div><h2 class="h-card">Weekly quiz</h2>
    <p>${app.quizzes.isStale(n) ? "This week's readings were just updated, so its quiz is being refreshed." : "This week's quiz and Scripture card arrive once its pages are final."}</p></div></section>`;
  return `<section class="quiz-banner" aria-labelledby="qb-h">
    <div class="qb-text"><p class="eyebrow">${qd?.completedAt ? `Best: ${qd.best} of ${q.questions.length}` : `${q.questions.length} questions · no timer`}</p>
      <h2 id="qb-h" class="qb-title">${qd?.completedAt ? "Play the quiz again" : "Take the family quiz"}</h2>
      <p>${open ? "Your Scripture card is unlocked." : "Finish it to unlock this week's Scripture card."}</p>
      <div class="qb-actions"><a class="btn primary shine" href="#/quiz/${n}">${icon("quiz")} ${qd?.completedAt ? "Play again" : "Start quiz"}</a>
      ${open ? `<button class="btn ghost" type="button" data-card="${n}">${icon("card")} Our card</button>` : ""}</div></div>
    <div class="qb-card">${scard(n, { locked: !open })}</div></section>`;
}
function saveHuddle(n, patch) {
  app.store.update("huddles", hs => ({ ...hs, [n]: { ...(hs[n] || {}), ...patch, updatedAt: new Date().toISOString() } }));
}

/** Cooperative, unscored: tap the stories in reading order. Wrong taps just wiggle. */
function orderGame(box, w) {
  const order = w.days.slice();
  const shuffled = order.slice();
  for (let i = shuffled.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]]; }
  if (shuffled.every((d, i) => d === order[i])) shuffled.reverse();
  let next = 0, misses = 0;
  const paint = () => {
    box.innerHTML = `<ol class="order-list">${shuffled.map(dn => { const placed = order.indexOf(dn) < next;
      return `<li><button type="button" class="order-item ${placed ? "placed" : ""}" data-d="${dn}" ${placed ? `aria-disabled="true"` : ""}>
        <span class="oi-num">${placed ? order.indexOf(dn) + 1 : ""}</span><span>${esc(app.repo.getDay(dn).title)}</span></button></li>`; }).join("")}</ol>
      <p class="order-status" aria-live="polite">${next === order.length ? `${icon("sparkle")} Perfect! You put the whole week in order.` : `Tap story #${next + 1}${misses >= 2 ? ` · Hint: it's Day ${order[next]} (${esc(app.repo.getDay(order[next]).scripture)})` : ""}`}</p>
      ${next === order.length ? `<button class="btn ghost" type="button" data-again>${icon("shuffle")} Play again</button>` : ""}`;
  };
  box.addEventListener("click", e => {
    if (e.target.closest("[data-again]")) { orderGame(box, w); return; }
    const b = e.target.closest(".order-item"); if (!b || b.classList.contains("placed")) return;
    const dn = Number(b.dataset.d);
    if (dn === order[next]) {
      next++; misses = 0; audio.play("coin", { vol: 0.6, rate: 1 + next * 0.04 });
      const r = b.getBoundingClientRect(); sparkle(r.left + 24, r.top + r.height / 2, 10);
      paint();
      if (next === order.length) { audio.play("levelup"); confetti(90); saveHuddle(w.week, { orderSolved: true }); }
    } else {
      misses++; audio.play("pop", { vol: 0.5 });
      b.classList.remove("wiggle"); void b.offsetWidth; b.classList.add("wiggle");
      paint();
    }
  }, { once: false });
  paint();
}

// ---------------- Day 365 finale ----------------
function finaleRender(w) {
  const S = app.S, st = app.streaks(), count = app.completed().size;
  const favs = Object.entries(S.huddles).filter(([, h]) => h.favorite).map(([wk, h]) => ({ wk: Number(wk), d: app.repo.getDay(Number(h.favorite)) })).filter(x => x.d).sort((a, b) => a.wk - b.wk);
  const answered = S.prayers.filter(p => p.status === "answered").length;
  const h = S.huddles[53] || {};
  return `
  <header class="huddle-head finale-head">${scene(4, { cls: "tall" })}
    <div class="realm-title"><p class="eyebrow">Day 365 · Year-End Celebration</p><h1 class="h-display">Celebrate the story</h1>
    <p>${esc(w.truth)}</p></div></header>
  <section class="year-stats" aria-label="Your year in numbers">
    <div class="stat"><span class="stat-ic">${icon("star")}</span><b>${count}</b><span>adventures</span></div>
    <div class="stat"><span class="stat-ic flame lit">${icon("flame")}</span><b>${st.longest}</b><span>longest streak</span></div>
    <div class="stat"><span class="stat-ic">${icon("heart")}</span><b>${answered}</b><span>answered prayers</span></div>
    <div class="stat"><span class="stat-ic">${icon("scroll")}</span><b>${S.journal.length}</b><span>journal entries</span></div>
    <div class="stat"><span class="stat-ic">${icon("campfire")}</span><b>${Object.values(S.huddles).filter(x => x.completedAt).length}</b><span>family huddles</span></div>
    <div class="stat"><span class="stat-ic">${icon("medal")}</span><b>${Object.keys(S.badges).length}</b><span>badges</span></div>
  </section>
  ${favs.length ? `<section class="card"><h2 class="h-card">${icon("star")} Our favorite stories of the year</h2><ol class="fav-year">${favs.map(f => `<li><span class="chip">Week ${f.wk}</span> <b>${esc(f.d.title)}</b> <small>${esc(f.d.scripture)}</small></li>`).join("")}</ol></section>` : ""}
  <section class="card parchment"><h2 class="h-card">${icon("campfire")} Look back together</h2>
    ${[["memory", "Our favorite memory from this year"], ["habit", "A habit we want to keep"], ["truth", "The truth we most want to carry forward"], ["nextGoal", "Our next reading goal"]].map(([k, l]) =>
      `<label class="field"><span>${l}</span><textarea data-f="${k}" rows="2" maxlength="1500">${esc(h[k] || "")}</textarea></label>`).join("")}
    <small class="saved" id="f-saved" aria-live="polite"></small></section>
  <div class="huddle-done">
    ${app.completed().has(365) ? `<a class="btn primary big shine" href="#/certificate">${icon("crown")} Open your certificate</a>` : `<a class="btn primary big" href="#/day/365">${icon("star")} Complete Day 365 to unlock the certificate</a>`}
    <button class="btn ghost" type="button" data-fireworks>${icon("sparkle")} Fireworks!</button>
  </div>`;
}
function finaleMount(el) {
  if (app.completed().has(365)) setTimeout(() => { fireworks(4); audio.fanfare(); }, 400);
  let t;
  el.addEventListener("input", e => {
    const k = e.target.dataset.f; if (!k) return;
    clearTimeout(t); $("#f-saved", el).textContent = "Saving…";
    t = setTimeout(() => { saveHuddle(53, { [k]: e.target.value }); $("#f-saved", el).textContent = "Saved on this device"; }, 450);
  });
  el.addEventListener("click", e => { if (e.target.closest("[data-fireworks]")) { fireworks(4); audio.play("victory"); } });
}

export const dayViews = { day: quest, week: huddle };
