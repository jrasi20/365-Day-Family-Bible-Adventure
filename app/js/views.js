// Views part 1: onboarding, home dashboard, journey map, shared scenery and celebrations.
// Each view: { title(r), tab?, music?, render(r) -> html, mount(el, r) }.

import { app } from "./context.js?v=2";
import { REALMS } from "./content.js?v=2";
import { audio } from "./audio.js?v=2";
import { confetti, fireworks, sparkle } from "./fx.js?v=2";
import { $, $$, esc, icon, dialog, optImg, toast } from "./ui.js?v=2";
import { plannedDay, welcomeMood, weekStatus, localDateKey } from "./progress.js?v=2";
import { BADGES } from "./badges.js?v=2";
import { dayViews } from "./views-day.js?v=2";
import { journalViews } from "./views-journal.js?v=2";
import { moreViews, medal } from "./views-more.js?v=2";
import { quizViews } from "./views-quiz.js?v=2";
import { uid } from "./storage.js?v=2";
import { cardUnlocked, cardsEarned } from "./quiz.js?v=2";
import { scard } from "./views-quiz.js?v=2";

// ---------------- shared pieces ----------------
export const AVATARS = ["star", "sun", "heart", "leaf", "fish", "crown", "dove", "drop", "flame", "moon"];
export const COLORS = ["#f6c453", "#ff8a65", "#2fb37a", "#5aa2ff", "#b57bff", "#e5484d", "#22c3c3", "#ff7eb6"];
export const AGES = [["young", "Young child"], ["older", "Older child"], ["teen", "Teen"], ["adult", "Adult"]];

export function avatar(m, size = "") {
  return `<span class="avatar ${size}" style="--c:${esc(m.color || COLORS[0])}" aria-hidden="true">${icon(m.icon || "star")}</span>`;
}

const SCENES = {
  1: `<circle class="sun" cx="300" cy="78" r="34"/><path class="far" d="M0 120 C60 92 110 98 160 110 S260 88 320 100 400 96 400 96 V160 H0z"/>
      <path class="near" d="M0 140 C70 118 140 124 210 136 S330 120 400 130 V160 H0z"/>
      <path class="tree" d="M70 136 v-24 M70 112 c-16 0-22-10-14-20 -6-12 10-20 16-12 6-10 24-4 20 8 12 4 6 22-8 24z"/>`,
  2: `<circle class="sun" cx="90" cy="70" r="28"/><path class="far" d="M0 120 L60 70 L100 100 L150 52 L210 108 L260 74 L320 112 L360 84 L400 104 V160 H0z"/>
      <path class="castle" d="M262 132 v-34 h8 v-8 h6 v8 h8 v-14 h10 v14 h8 v-8 h6 v8 h8 v34z"/>
      <path class="near" d="M0 140 C80 126 160 130 240 136 S360 128 400 134 V160 H0z"/>`,
  3: `<circle class="sun" cx="210" cy="96" r="30"/><path class="far" d="M0 104 C50 84 100 90 140 100 L200 106 L260 98 C310 88 360 92 400 100 V160 H0z"/>
      <path class="sea" d="M0 118 H400 V160 H0z"/><path class="wave" d="M0 126 q12-5 24 0 t24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0"/>
      <path class="boat" d="M118 124 h40 l-6 8 h-28z M138 124 V96 l16 24z"/>`,
  4: `<circle class="sun" cx="200" cy="64" r="40"/><path class="cloud" d="M30 92 c8-14 28-14 34-4 10-8 28-2 26 10 H24 c-2-4 0-6 6-6z M300 74 c8-14 28-14 34-4 10-8 28-2 26 10 h-66 c-2-4 0-6 6-6z"/>
      <path class="city" d="M120 132 v-28 h10 v-16 h8 v-10 l6-8 6 8 v10 h8 v16 h10 v-30 l8-10 8 10 v30 h10 v-20 h8 v-12 l6-8 6 8 v12 h8 v20 h10 v28z"/>
      <path class="near" d="M0 140 C80 128 160 132 240 136 S360 130 400 136 V160 H0z"/>`
};
/** Scenic banner: Jane's art if present (week art, then realm art), always over a painted CSS/SVG fallback. */
export function scene(realm, { week = null, cls = "" } = {}) {
  const w = week ? optImg(`assets/img/weeks/week-${String(week).padStart(2, "0")}.webp`, "", "scene-img week-img") : "";
  return `<div class="scene r${realm} ${cls}" aria-hidden="true">
    <svg class="scene-svg" viewBox="0 0 400 160" preserveAspectRatio="xMidYMax slice">${SCENES[realm]}</svg>
    ${optImg(`assets/img/realm-${realm}.webp`, "", "scene-img")}${w}<div class="scene-fade"></div></div>`;
}

/** Year ring split into the four realms; each arc fills with that realm's completed days. */
function realmRing(completed) {
  const R = 82, C = 2 * Math.PI * R, gap = 0.012;
  let start = 0;
  const arcs = REALMS.map(x => {
    const days = app.repo.weeksInRealm(x.id).flatMap(w => w.days), share = days.length / 365;
    const len = (share - gap) * C, fill = len * (days.filter(dd => completed.has(dd)).length / days.length);
    const off = -(start + gap / 2) * C; start += share;
    return `<circle class="rr-track r${x.id}" cx="100" cy="100" r="${R}" stroke-dasharray="${len.toFixed(1)} ${C.toFixed(1)}" stroke-dashoffset="${off.toFixed(1)}"/>
      ${fill > 0 ? `<circle class="rr-fill" stroke="url(#rr-g${x.id})" cx="100" cy="100" r="${R}" stroke-dasharray="${fill.toFixed(1)} ${C.toFixed(1)}" stroke-dashoffset="${off.toFixed(1)}"/>` : ""}`;
  }).join("");
  return `<svg class="realm-ring" viewBox="0 0 200 200" aria-hidden="true"><defs>
    <linearGradient id="rr-g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b8ffda"/><stop offset="1" stop-color="#22b07a"/></linearGradient>
    <linearGradient id="rr-g2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e3c4ff"/><stop offset="1" stop-color="#8a4fe0"/></linearGradient>
    <linearGradient id="rr-g3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bff0ff"/><stop offset="1" stop-color="#2a8fe0"/></linearGradient>
    <linearGradient id="rr-g4" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe7a3"/><stop offset="1" stop-color="#ff7e9e"/></linearGradient></defs>
    <circle class="rr-glass" cx="100" cy="100" r="64"/><g transform="rotate(-90 100 100)">${arcs}</g></svg>`;
}

const MOODS = {
  first: "Your family's yearlong adventure begins with one small step.",
  today: "You've already met with God's Word today. Well done!",
  yesterday: "Welcome back! A new discovery is waiting.",
  back: "Welcome back! There's grace for every day. Pick up right where you left off.",
  longaway: "We're so glad you're here. No catching up needed: just continue together."
};

// ---------------- onboarding ----------------
const onboarding = {
  show(done) {
    document.body.dataset.screen = "onboarding";
    const root = $("#root");
    const data = { familyName: "", members: [], startDate: "" };
    let step = 0;
    const steps = [
      () => `<div class="ob-hero">${optImg("assets/img/title-art.webp", "365-Day Family Bible Adventure", "title-art")}</div>
        <h2 class="ob-title">Welcome, adventurers!</h2>
        <p class="ob-lead">Every day your family will <b>Read</b>, <b>Discover</b>, <b>Talk</b>, <b>Do</b> and <b>Pray</b> through one Bible adventure, the same one on your printable page.</p>
        <ul class="ob-points">
          <li>${icon("lock")}<span><b>Private by design.</b> Everything you write stays on this device. No account, no email, no tracking.</span></li>
          <li>${icon("download")}<span><b>Keep a backup.</b> Settings can save your progress to a file and move it to another device.</span></li>
          <li>${icon("heart")}<span><b>Grace, not guilt.</b> Missed a day? Just continue. Every day counts.</span></li>
        </ul>`,
      () => `<h2 class="ob-title">What's your family called?</h2>
        <label class="field big"><span>Family name</span>
          <input id="ob-name" maxlength="40" placeholder="The Carter Family" value="${esc(data.familyName)}" autocomplete="off" autofocus></label>
        <p class="hint">This appears on your dashboard and your end-of-year certificate.</p>`,
      () => `<h2 class="ob-title">Who's on the adventure?</h2>
        <p class="ob-lead">Optional. Add first names or nicknames so everyone can take turns and collect stars.</p>
        <div class="ob-members">${data.members.map(m => `<div class="member-chip">${avatar(m)}<span>${esc(m.name)}</span>
          <button class="icon-btn sm" type="button" data-rm="${m.id}" aria-label="Remove ${esc(m.name)}">${icon("x")}</button></div>`).join("") || `<p class="muted">No one added yet.</p>`}</div>
        <form class="ob-add card glass" id="ob-add">
          <label class="field"><span>Name or nickname</span><input name="name" maxlength="24" autocomplete="off" placeholder="e.g. Ellie"></label>
          <fieldset class="field"><legend>Age group</legend><div class="seg">${AGES.map(([v, l], i) => `<label><input type="radio" name="age" value="${v}" ${i === 3 ? "checked" : ""}><span>${l}</span></label>`).join("")}</div></fieldset>
          <fieldset class="field"><legend>Pick a symbol</legend><div class="avatar-pick">${AVATARS.slice(0, 8).map((a, i) => `<label><input type="radio" name="icon" value="${a}" ${i === data.members.length % 8 ? "checked" : ""}><span class="avatar" style="--c:${COLORS[i]}">${icon(a)}</span><span class="visually-hidden">${a}</span></label>`).join("")}</div></fieldset>
          <button class="btn ghost" type="submit">${icon("plus")} Add adventurer</button>
        </form>`,
      () => `<h2 class="ob-title">When does your adventure begin?</h2>
        <div class="choice-cards">
          <label class="choice"><input type="radio" name="start" value="now" ${!data.startDate ? "checked" : ""}><span>${icon("sparkle")}<b>Start today</b><small>Day 1 is ready right now.</small></span></label>
          <label class="choice"><input type="radio" name="start" value="date" ${data.startDate ? "checked" : ""}><span>${icon("calendar")}<b>Pick a start date</b><small>We'll suggest which day matches the calendar.</small></span></label>
        </div>
        <label class="field" id="ob-date-wrap" ${data.startDate ? "" : "hidden"}><span>Start date</span><input type="date" id="ob-date" value="${esc(data.startDate || "2027-01-01")}"></label>
        <p class="hint">Read at your own pace. The calendar never locks a day or takes away progress.</p>`
    ];
    const paint = () => {
      root.innerHTML = `<section class="onboarding" aria-labelledby="ob-h">
        <div class="ob-card card parchment">
          <p class="ob-progress" id="ob-h">Step ${step + 1} of ${steps.length}</p>
          <div class="ob-dots" aria-hidden="true">${steps.map((_, i) => `<i class="${i <= step ? "on" : ""}"></i>`).join("")}</div>
          <div class="ob-body">${steps[step]()}</div>
          <p class="form-err" role="alert" id="ob-err"></p>
          <div class="ob-actions">
            ${step ? `<button class="btn ghost" type="button" data-nav="-1">${icon("back")} Back</button>` : "<span></span>"}
            <button class="btn primary shine" type="button" data-nav="1">${step === steps.length - 1 ? `${icon("sparkle")} Begin our adventure` : `Next ${icon("next")}`}</button>
          </div>
        </div></section>`;
      const first = root.querySelector("[autofocus]") || root.querySelector(".ob-title");
      first?.setAttribute("tabindex", first.matches("input") ? "0" : "-1"); first?.focus({ preventScroll: true });
    };
    const collect = () => {
      if (step === 1) data.familyName = $("#ob-name").value.trim();
      if (step === 3) data.startDate = root.querySelector('[name="start"]:checked')?.value === "date" ? $("#ob-date").value : "";
    };
    root.onclick = e => {
      const nav = e.target.closest("[data-nav]"), rm = e.target.closest("[data-rm]");
      if (rm) { data.members = data.members.filter(m => m.id !== rm.dataset.rm); paint(); return; }
      if (!nav) return;
      audio.tap(); collect();
      const dir = Number(nav.dataset.nav);
      if (dir > 0 && step === 1 && !data.familyName) { $("#ob-err").textContent = "Please type a family name (you can change it later)."; $("#ob-name").focus(); return; }
      if (dir > 0 && step === 2) { const f = $("#ob-add"); if (f.name.value.trim()) addMember(f); }
      if (dir > 0 && step === steps.length - 1) { root.onclick = root.onchange = root.onsubmit = null; launch(data, done); return; }
      step = Math.max(0, Math.min(steps.length - 1, step + dir)); paint();
    };
    const addMember = f => {
      const name = f.name.value.trim(); if (!name) return false;
      const iconName = f.icon.value || "star";
      data.members.push({ id: uid(), name, age: f.age.value, icon: iconName, color: COLORS[AVATARS.indexOf(iconName) % COLORS.length] });
      return true;
    };
    root.onsubmit = e => { if (e.target.id !== "ob-add") return; e.preventDefault(); if (addMember(e.target)) { audio.play("pop"); paint(); $("#ob-add input[name=name]")?.focus(); } };
    root.onchange = e => { if (e.target.name === "start") $("#ob-date-wrap").hidden = e.target.value !== "date"; };
    root.onkeydown = e => { if (e.key === "Enter" && e.target.id === "ob-name") { e.preventDefault(); root.querySelector('[data-nav="1"]').click(); } };
    paint();
  }
};
/** the cinematic "Light Breaks In" opening */
function launch(data, done) {
  const root = $("#root");
  root.innerHTML = `<section class="launch" aria-live="polite"><div class="launch-sun"></div><div class="launch-rays"></div>
    <div class="launch-text"><p class="eyebrow">Day 1 · Genesis 1</p><h2>Let there be light.</h2><p>The ${esc(data.familyName.replace(/^the\s+/i, "").replace(/\s+family$/i, ""))} Family Bible Adventure begins.</p></div></section>`;
  audio.play("transition", { vol: 0.8 }); setTimeout(() => audio.play("magic", { vol: 0.8 }), 900);
  setTimeout(() => { confetti(90, { x: 0.5, y: 0.45 }); audio.play("chime"); }, 1900);
  setTimeout(() => done(data), 3600);
}

// ---------------- home ----------------
let greeted = false;   // welcome-back narration plays once per visit
const home = {
  title: () => "Home",
  music: "home",
  render() {
    const day = app.currentDay(), d = app.repo.getDay(day), wk = app.repo.getWeek(d.week), realm = app.repo.realmOf(day);
    const completed = app.completed(), count = completed.size, st = app.streaks(), meta = app.meta();
    const doneToday = Object.values(app.S.progress.completions).some(c => c.date === localDateKey());
    const mood = MOODS[welcomeMood(app.S.progress)];
    const plan = plannedDay(app.S.household.startDate);
    const goal = app.nextGoal();
    const status = weekStatus(wk, completed);
    const huddle = app.S.huddles[d.week];
    const allDone = count >= 365;
    const fam = app.familyName(), members = app.S.household.members;
    const q = app.quizzes.get(d.week), qd = huddle?.quiz, cardOpen = cardUnlocked(app.S.huddles, d.week);
    const cards = cardsEarned(app.S.huddles, app.quizzes).length, badgeCount = Object.keys(app.S.badges).length;
    const weekDone = status.filter(s => s.done).length;
    const cta = allDone ? `${icon("crown")} See your certificate` : completed.has(day) ? `Revisit Day ${day}` : count ? `${icon("sparkle")} Continue: Day ${day}` : `${icon("sparkle")} Begin Day 1`;
    const hour = new Date().getHours(), hello = hour < 12 ? "Good morning" : hour < 17 ? "Good afternoon" : "Good evening";
    const tiles = [
      ["#/journal", "scroll", "Journal", "emerald"], ["#/prayers", "heart", "Prayers", "ruby"], ["#/cards", "card", "Cards", "sapphire"],
      ["#/family", "family", "Family", "amber"], ["#/badges", "medal", "Badges", "plum"], ["#/certificate", "crown", "Certificate", "gold"]];
    return `
    <section class="hero r${realm.id}" aria-labelledby="q-title">
      ${scene(realm.id, { week: d.week, cls: "hero-scene" })}<div class="hero-shade" aria-hidden="true"></div><div class="hero-sheen" aria-hidden="true"></div>
      <div class="hero-top">
        <div><p class="eyebrow">${hello}, ${esc(fam)}</p><p class="mood">${esc(mood)}</p></div>
        ${members.length ? `<div class="avatar-stack" aria-label="${esc(members.map(m => m.name).join(", "))}">${members.slice(0, 5).map(m => avatar(m, "sm")).join("")}</div>` : ""}
      </div>
      <div class="hero-main">
        <div class="day-plate ${completed.has(day) ? "done" : ""}" aria-hidden="true"><span>Day</span><b>${day}</b>${completed.has(day) ? `<i>${icon("check")}</i>` : ""}</div>
        <div class="hero-copy">
          <p class="hero-meta"><span class="chip gold">Week ${d.week <= 52 ? d.week : "53 · Finale"}</span><span class="chip glassy">${esc(d.theme)}</span>${doneToday ? `<span class="chip done-chip">${icon("check")} Done today</span>` : ""}</p>
          <h1 id="q-title" class="quest-title"><span class="visually-hidden">Day ${day}: </span>${esc(d.title)}</h1>
          <p class="ribbon">${icon("book")}<span>${esc(d.scripture)}</span></p>
        </div>
      </div>
      <div class="hero-actions">
        <a class="btn primary big shine cta" href="${allDone ? "#/certificate" : `#/day/${day}`}">${cta}</a>
        ${plan ? `<p class="plan-note">${icon("calendar")} ${plan.startsIn ? `Your plan starts in ${plan.startsIn} day${plan.startsIn > 1 ? "s" : ""}. You can begin early anytime.` : `Your calendar suggests Day ${plan.day} today. Read at your own pace.`}</p>` : ""}
      </div>
    </section>

    <section class="orbit gloss" aria-label="Your year so far">
      <div class="orbit-ring">${realmRing(completed)}<div class="orbit-center"><b>${count}</b><span>of 365 days</span><small>${meta.percent}%</small></div></div>
      <ul class="gems">
        <li class="gem-stat"><span class="gem flame ${st.current ? "lit" : ""}">${icon("flame")}</span><b>${st.current}</b><span>day streak</span><small>Best ${st.longest}</small></li>
        <li class="gem-stat"><span class="gem gold">${icon("star")}</span><b>${count}</b><span>stars</span><small>${weekDone}/7 this week</small></li>
        <li class="gem-stat"><span class="gem sapphire">${icon("card")}</span><b>${cards}</b><span>cards</span><small>of 52</small></li>
        <li class="gem-stat"><span class="gem plum">${icon("medal")}</span><b>${badgeCount}</b><span>badges</span><small>of ${BADGES.length}</small></li>
      </ul>
      <ol class="realm-key" aria-hidden="true">${REALMS.map(x => `<li class="rk r${x.id}"><i></i>${esc(x.short)}</li>`).join("")}</ol>
    </section>

    <section class="trail-panel gloss" aria-labelledby="wk-h">
      <div class="tp-head"><div><p class="eyebrow">Week ${Math.min(d.week, 53)} trail · ${weekDone} of 7</p><h2 id="wk-h" class="tp-title">${esc(d.theme)}</h2></div>
        <a class="btn ghost sm-btn" href="#/journey?week=${d.week}">${icon("map")} Map</a></div>
      <div class="path" style="--p:${weekDone / 7}">
        <ol class="orbs">${status.map(s => `<li><a class="orb ${s.done ? "done" : ""} ${s.day === day ? "here" : ""}" href="#/day/${s.day}" aria-label="Day ${s.day}: ${esc(app.repo.getDay(s.day).title)}${s.done ? ", complete" : ""}">
            ${s.done ? icon("star") : `<span>${s.day}</span>`}</a></li>`).join("")}
          ${wk.finale ? "" : `<li><a class="orb quiz ${qd?.completedAt ? "done" : ""}" href="#/quiz/${d.week}" aria-label="Week ${d.week} quiz${qd?.completedAt ? ", played" : ""}">${icon("quiz")}</a></li>`}
          <li><a class="orb huddle ${huddle?.completedAt ? "done" : ""}" href="#/week/${d.week}" aria-label="${wk.finale ? "Year-end celebration" : "Family huddle"}${huddle?.completedAt ? ", complete" : ""}">${icon(wk.finale ? "crown" : "campfire")}</a></li></ol>
      </div>
      ${wk.truth ? `<p class="truth">${icon("sparkle")} <span>${esc(wk.truth)}</span></p>` : ""}
    </section>

    <section class="board" aria-label="This week">
      ${wk.finale ? "" : `<a class="board-tile quiz-tile" href="#/quiz/${d.week}">
        <div class="bt-copy"><p class="eyebrow">${q ? (qd?.completedAt ? `Best ${qd.best} of ${q.questions.length}` : `${q.questions.length} questions · no timer`) : "Coming soon"}</p>
          <h2 class="bt-title">Week ${d.week} quiz</h2><p>${q ? (cardOpen ? "Card unlocked! Play again anytime." : "Play together to unlock this week's Scripture card.") : "Arrives when this week's pages are final."}</p>
          <span class="bt-go">${icon("quiz")} ${q ? (qd?.completedAt ? "Play again" : "Play now") : "Open"}</span></div>
        <div class="bt-card">${q ? scard(d.week, { locked: !cardOpen }) : scard(d.week, { soon: true })}</div></a>`}
      <a class="board-tile huddle-tile" href="#/week/${d.week}">
        <span class="bt-ic">${icon(wk.finale ? "crown" : "campfire")}</span>
        <div class="bt-copy"><p class="eyebrow">${huddle?.completedAt ? "Huddle complete" : "Family time"}</p><h2 class="bt-title">${wk.finale ? "Year-end celebration" : "Weekly huddle"}</h2>
        <p>${wk.finale ? "Look back on your whole year together." : "Favorite story, Story Order game and a family prayer."}</p></div></a>
      ${goal ? `<a class="board-tile goal-tile" href="#/badges">${medal(goal.badge, false, "sm")}
        <div class="bt-copy"><p class="eyebrow">Next badge</p><h2 class="bt-title">${esc(goal.badge.title)}</h2><p>${esc(goal.badge.desc)}</p>
        <div class="bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${Math.round(goal.progress * 100)}" aria-label="Progress toward ${esc(goal.badge.title)}"><i style="width:${Math.round(goal.progress * 100)}%"></i></div></div></a>` : ""}
    </section>

    <nav class="app-icons" aria-label="Quick links">${tiles.map(([h, ic, label, jewel]) => `<a class="app-icon" href="${h}"><span class="squircle ${jewel}">${icon(ic)}</span><span>${label}</span></a>`).join("")}</nav>`;
  },
  mount(el) {
    const mood = welcomeMood(app.S.progress);
    if (!greeted && (mood === "back" || mood === "longaway")) greeted = audio.voice("vo-welcome-back");
    $$(".rr-fill", el).forEach((c, i) => {
      const final = c.getAttribute("stroke-dasharray"); c.setAttribute("stroke-dasharray", `0 999`);
      setTimeout(() => c.setAttribute("stroke-dasharray", final), 150 + i * 220);
    });
  }
};


// ---------------- journey map ----------------
const journey = {
  title: () => "Journey map",
  music: "home",
  render(r) {
    const completed = app.completed();
    const focusWeek = Number(r.query.get("week")) || app.repo.getDay(app.currentDay()).week;
    const realmId = Number(r.query.get("realm")) || app.repo.weeks().find(w => w.week === focusWeek)?.realm || 1;
    const realm = REALMS.find(x => x.id === realmId);
    const weeks = app.repo.weeksInRealm(realmId);
    const here = app.repo.getDay(app.currentDay()).week;
    const realmDays = weeks.flatMap(w => w.days), realmDone = realmDays.filter(d => completed.has(d)).length;
    const rows = weeks.length, X = i => 50 + Math.sin(i * 1.15) * 30;
    const pts = weeks.map((_, i) => [X(i), i * 100 + 34]);   // 34% = medallion centre in each row
    const path = pts.map((p, i) => (i ? "L" : "M") + p[0].toFixed(1) + " " + p[1]).join(" ");
    return `
    <section class="realm-tabs" role="tablist" aria-label="Realms of the year">
      ${REALMS.map(x => { const ds = app.repo.weeksInRealm(x.id).flatMap(w => w.days); const n = ds.filter(d => completed.has(d)).length;
        return `<a role="tab" aria-selected="${x.id === realmId}" class="realm-tab ${x.id === realmId ? "on" : ""}" href="#/journey?realm=${x.id}"><b>${x.id}</b><span>${esc(x.short)}</span><i style="--p:${n / ds.length}"></i></a>`; }).join("")}
    </section>
    <header class="realm-head">${scene(realmId, { cls: "tall" })}
      <div class="realm-title"><p class="eyebrow">Realm ${realmId} of 4 · Weeks ${realm.weeks[0]}–${Math.min(realm.weeks[1], 53)}</p><h1 class="h-display">${esc(realm.name)}</h1><p>${esc(realm.tagline)}</p>
      <p class="chip gold">${realmDone} / ${realmDays.length} adventures</p></div></header>
    <section class="trail" style="--rows:${rows}" aria-label="Weeks in ${esc(realm.name)}">
      <svg class="trail-path" viewBox="0 0 100 ${rows * 100}" preserveAspectRatio="none" aria-hidden="true"><path d="${path}"/></svg>
      <ol>${weeks.map((w, i) => {
        const n = w.days.filter(d => completed.has(d)).length, full = n === w.days.length, hud = app.S.huddles[w.week]?.completedAt;
        const dots = w.days.map(d => `<i class="${completed.has(d) ? "on" : ""}"></i>`).join("");
        return `<li class="waypoint ${full ? "full" : ""} ${w.week === here ? "here" : ""}" style="--x:${X(i)}%">
          <button class="medallion" type="button" data-week="${w.week}" aria-label="Week ${w.week}: ${esc(w.theme)}. ${n} of ${w.days.length} days complete${hud ? ", huddle done" : ""}">
            <span class="m-num">${w.finale ? icon("crown") : w.week}</span><span class="m-dots" aria-hidden="true">${dots}</span>${hud ? `<span class="m-fire">${icon("campfire")}</span>` : ""}
          </button>
          <span class="wp-label">${esc(w.theme)}</span>${w.week === here ? `<span class="you-here">${icon("sparkle")} You are here</span>` : ""}</li>`;
      }).join("")}</ol>
    </section>
    <nav class="realm-nav">${realmId > 1 ? `<a class="btn ghost" href="#/journey?realm=${realmId - 1}">${icon("back")} Realm ${realmId - 1}</a>` : "<span></span>"}
      ${realmId < 4 ? `<a class="btn ghost" href="#/journey?realm=${realmId + 1}">Realm ${realmId + 1} ${icon("next")}</a>` : ""}</nav>`;
  },
  mount(el, r) {
    el.addEventListener("click", e => { const b = e.target.closest("[data-week]"); if (b) { audio.tap(); weekSheet(Number(b.dataset.week)); } });
    const here = $(".waypoint.here", el);
    if (here) setTimeout(() => here.scrollIntoView({ block: "center", behavior: "smooth" }), 250);
    if (r.query.get("week")) weekSheet(Number(r.query.get("week")));
  }
};

function weekSheet(n) {
  const w = app.repo.getWeek(n); if (!w) return;
  const completed = app.completed(), lock = app.settings.lockFuture, cur = app.currentDay();
  const h = app.S.huddles[n];
  const d = dialog(`<div class="sheet-head"><p class="eyebrow">Week ${w.finale ? "53 · Finale" : w.week}</p><h2 class="dlg-title">${esc(w.theme)}</h2>${w.truth ? `<p class="truth">${icon("sparkle")} ${esc(w.truth)}</p>` : ""}</div>
    <ol class="day-list">${w.days.map(dn => { const day = app.repo.getDay(dn), done = completed.has(dn), locked = lock && !done && dn > cur;
      return `<li><a class="day-row ${done ? "done" : ""} ${locked ? "locked" : ""}" href="#/day/${dn}" data-close>
        <span class="dr-star">${done ? icon("star") : locked ? icon("lock") : `<b>${dn}</b>`}</span>
        <span class="dr-text"><b>${esc(day.title)}</b><small>Day ${dn} · ${esc(day.scripture)}</small></span>${icon("next", "dr-go")}</a></li>`; }).join("")}</ol>
    <div class="dlg-actions"><a class="btn primary" href="#/week/${n}" data-close>${icon(w.finale ? "crown" : "campfire")} ${w.finale ? "Year-end celebration" : h?.completedAt ? "Revisit family huddle" : "Family huddle"}</a>
    <button class="btn ghost" type="button" data-close>Close</button></div>`, { label: `Week ${n}: ${w.theme}`, className: "sheet" });
  d.el.addEventListener("click", e => { if (e.target.closest("[data-close]")) d.close(); });
}

// ---------------- celebrations ----------------
/** Show newly earned badges one after another. Returns a promise that resolves when the last is dismissed. */
export async function celebrateBadges(list) {
  for (const b of list) {
    await new Promise(resolve => {
      audio.badge(); audio.voice("vo-badge");
      setTimeout(() => confetti(120, { x: 0.5, y: 0.4 }), 350);
      const d = dialog(`<div class="reveal badge-reveal"><div class="rays" aria-hidden="true"></div>${medal(b, true, "xl")}
        <p class="eyebrow">Badge unlocked</p><h2 class="dlg-title">${esc(b.title)}</h2><p>${esc(b.desc)}</p>
        <button class="btn primary big" type="button" data-ok autofocus>Hooray!</button></div>`, { label: `Badge unlocked: ${b.title}`, className: "celebrate", onClose: resolve });
      d.el.addEventListener("click", e => { if (e.target.closest("[data-ok]")) d.close(); });
    });
  }
}

export function celebrateDay({ day, isNew, next, members }) {
  const d0 = app.repo.getDay(day), wk = app.repo.getWeek(d0.week);
  const st = app.streaks(), count = app.completed().size;
  const weekDone = wk.days.every(x => app.completed().has(x));
  const finale = day === 365 || count === 365;
  audio.star(); audio.voice(finale ? "vo-finale" : day === 183 && isNew ? "vo-halfway" : weekDone ? "vo-week-complete" : "vo-day-complete");
  if (finale) { fireworks(6); audio.fanfare(); } else confetti(weekDone ? 200 : 130, { x: 0.5, y: 0.35 });
  const joined = members.map(id => app.member(id)).filter(Boolean);
  return new Promise(resolve => {
    const nextDay = next && next !== day ? app.repo.getDay(next) : null;
    const d = dialog(`<div class="reveal day-reveal ${finale ? "finale" : ""}"><div class="rays" aria-hidden="true"></div>
      <div class="big-star" aria-hidden="true">${icon("star")}</div>
      <p class="eyebrow">${finale ? "The whole year!" : `Day ${day} · ${esc(d0.title)}`}</p>
      <h2 class="dlg-title">${finale ? "You finished the adventure!" : weekDone ? "Week complete!" : isNew ? "Adventure complete!" : "Adventure revisited!"}</h2>
      <div class="reveal-stats"><span>${icon("star")}<b>${count}</b> star${count === 1 ? "" : "s"}</span><span class="${st.current ? "lit" : ""}">${icon("flame")}<b>${st.current}</b> day streak</span></div>
      ${joined.length ? `<div class="joined">${joined.map(m => `<span class="member-chip">${avatar(m, "sm")}${esc(m.name)}</span>`).join("")}</div>` : ""}
      ${weekDone && !finale && wk.truth ? `<p class="truth">${icon("sparkle")} ${esc(wk.truth)}</p>` : ""}
      <div class="dlg-actions col">
        ${finale ? `<a class="btn primary big shine" href="#/week/53" data-close>${icon("crown")} Celebrate the year</a>`
          : weekDone ? `<a class="btn primary big shine" href="#/week/${wk.week}" data-close>${icon("campfire")} Gather for the family huddle</a>`
          : nextDay ? `<a class="btn primary big" href="#/" data-close>${icon("home")} Back home</a>` : ""}
        ${nextDay && !finale ? `<a class="btn ghost" href="#/day/${next}" data-close>Peek at Day ${next}: ${esc(nextDay.title)}</a>` : ""}
        ${weekDone || finale ? `<a class="btn ghost" href="#/" data-close>Back home</a>` : ""}
      </div></div>`, { label: "Adventure complete", className: "celebrate", onClose: resolve });
    d.el.addEventListener("click", e => { if (e.target.closest("[data-close]")) d.close(); });
    const s = $(".big-star", d.el); if (s) setTimeout(() => { const r = s.getBoundingClientRect(); sparkle(r.left + r.width / 2, r.top + r.height / 2, 30); }, 600);
  });
}

export const views = { onboarding, home, journey, ...dayViews, ...journalViews, ...moreViews, ...quizViews };
export { BADGES, toast, $$ };
