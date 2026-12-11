// Views part 4: badges, certificate, family profiles and settings (backup/restore, install, reset).

import { app } from "./context.js?v=2";
import { audio } from "./audio.js?v=2";
import { confetti, fireworks } from "./fx.js?v=2";
import { $, $$, esc, icon, dialog, toast, confirmDialog, download, fmtDate } from "./ui.js?v=2";
import { avatar, AVATARS, COLORS, AGES } from "./views.js?v=2";
import { BADGES } from "./badges.js?v=2";
import { buildBackup, backupFileName, readBackup, mergeStates, summarize } from "./backup.js?v=2";
import { printView } from "./views-journal.js?v=2";
import { uid } from "./storage.js?v=2";
import { localDateKey } from "./progress.js?v=2";

/** A badge medallion: Jane's badge art if present, otherwise the painted CSS medal. */
export function medal(b, earned = true, size = "") {
  return `<span class="medal ${b.tier} ${earned ? "earned" : "locked"} ${size}" aria-hidden="true">
    <span class="medal-ribbon"></span><span class="medal-face">${icon(b.icon)}</span>
    <img class="medal-img" src="assets/img/badges/${b.key}.webp" alt="" loading="lazy" onerror="this.remove()"></span>`;
}

// ---------------- badges ----------------
const badges = {
  title: () => "Badges",
  render() {
    const earned = app.S.badges, n = Object.keys(earned).length, goal = app.nextGoal();
    return `<header class="page-head"><p class="eyebrow">Milestones worth celebrating</p><h1 class="h-display">Badges</h1>
      <p><b>${n}</b> of ${BADGES.length} earned. Badges celebrate your family together, never one person against another.</p></header>
    <section class="badge-grid">${BADGES.map(b => `<button type="button" class="badge-tile ${earned[b.key] ? "earned" : ""}" data-b="${b.key}"
        aria-label="${esc(b.title)}: ${earned[b.key] ? "earned " + fmtDate(earned[b.key]) : "not yet earned"}">
        ${medal(b, !!earned[b.key])}<b>${esc(b.title)}</b><small>${earned[b.key] ? fmtDate(earned[b.key]) : esc(b.desc)}</small></button>`).join("")}</section>
    ${goal ? `<p class="card soft center">${icon("sparkle")} Next up: <b>${esc(goal.badge.title)}</b> · ${Math.round(goal.progress * 100)}% there</p>` : ""}
    <a class="card cert-teaser" href="#/certificate">${icon("crown", "big-ic")}<div><h2 class="h-card">Certificate of completion</h2><p>Unlocks when your family completes Day 365.</p></div>${icon("next")}</a>`;
  },
  mount(el) {
    el.addEventListener("click", e => {
      const t = e.target.closest("[data-b]"); if (!t) return;
      const b = BADGES.find(x => x.key === t.dataset.b), when = app.S.badges[b.key];
      audio.tap();
      const d = dialog(`<div class="reveal">${when ? `<div class="rays" aria-hidden="true"></div>` : ""}${medal(b, !!when, "xl")}
        <h2 class="dlg-title">${esc(b.title)}</h2><p>${esc(b.desc)}</p><p class="eyebrow">${when ? `Earned ${fmtDate(when)}` : "Not yet earned"}</p>
        <button class="btn primary" type="button" data-x autofocus>Close</button></div>`, { label: b.title, className: when ? "celebrate" : "" });
      d.el.addEventListener("click", ev => { if (ev.target.closest("[data-x]")) d.close(); });
      if (when) audio.play("star", { vol: 0.6 });
    });
  }
};

// ---------------- certificate ----------------
const certificate = {
  title: () => "Certificate",
  tab: "badges",
  music: "celebrate",
  render() {
    const ready = app.completed().has(365);
    const c = app.S.household.certificate || {};
    const name = c.name ?? app.familyName();
    const members = c.members ?? app.S.household.members.map(m => m.name).join(", ");
    const date = c.date || app.S.progress.completions[365]?.date || localDateKey();
    return `<header class="page-head"><p class="eyebrow">${ready ? "You did it!" : "Your goal for the year"}</p><h1 class="h-display">Certificate of Completion</h1>
      ${ready ? "<p>Edit the names, then print it or save it as a PDF.</p>" : `<p>Complete Day 365 to unlock your family's certificate. You're on ${app.completed().size} of 365.</p>`}</header>
    <div class="cert-wrap ${ready ? "" : "locked"}">
      <article class="certificate" id="cert" aria-label="Certificate preview">
        <div class="cert-border"><div class="cert-inner">
          <p class="cert-kicker">Certificate of Completion</p>
          <p class="cert-small">This joyfully celebrates</p>
          <h2 class="cert-name" id="c-name">${esc(name)}</h2>
          ${members ? `<p class="cert-members" id="c-members">${esc(members)}</p>` : `<p class="cert-members" id="c-members"></p>`}
          <p class="cert-body">for reading, discovering, talking, doing and praying through God's Word together, all 365 days of the</p>
          <p class="cert-title">365-Day Family Bible Adventure</p>
          <p class="cert-verse">&ldquo;Thy word is a lamp unto my feet, and a light unto my path.&rdquo; Psalm 119:105 (KJV)</p>
          <div class="cert-sign"><span><i></i>Parent / guardian</span><span class="cert-seal">${icon("star")}</span><span><i></i><b id="c-date">${fmtDate(date, { month: "long", day: "numeric", year: "numeric" })}</b></span></div>
        </div></div>
      </article>
      ${ready ? "" : `<div class="cert-lock">${icon("lock")}<b>Unlocks at Day 365</b></div>`}
    </div>
    ${ready ? `<form class="card glass cert-form" id="cert-form" autocomplete="off">
      <label class="field"><span>Family name</span><input name="name" maxlength="50" value="${esc(name)}"></label>
      <label class="field"><span>Names (optional)</span><input name="members" maxlength="160" value="${esc(members)}"></label>
      <label class="field"><span>Completion date</span><input type="date" name="date" value="${esc(date)}"></label>
      <div class="dlg-actions"><button class="btn primary big shine" type="button" data-print>${icon("print")} Print or save as PDF</button></div>
      <p class="hint">In the print window choose <b>Landscape</b>. To make a PDF, choose <b>Save as PDF</b> as the printer.</p></form>` : `<a class="btn primary" href="#/day/${app.currentDay()}">Continue Day ${app.currentDay()}</a>`}`;
  },
  mount(el) {
    if (app.completed().has(365)) setTimeout(() => { fireworks(3); audio.play("victory", { vol: 0.7 }); }, 300);
    const f = $("#cert-form", el); if (!f) return;
    f.addEventListener("input", () => {
      $("#c-name", el).textContent = f.name.value; $("#c-members", el).textContent = f.members.value;
      $("#c-date", el).textContent = fmtDate(f.date.value, { month: "long", day: "numeric", year: "numeric" });
      app.store.update("household", h => ({ ...h, certificate: { name: f.name.value, members: f.members.value, date: f.date.value } }));
    });
    el.addEventListener("click", e => { if (e.target.closest("[data-print]")) printView("Certificate", $("#cert", el).outerHTML); });
  }
};

// ---------------- family ----------------
const family = {
  title: () => "Our family",
  tab: "home",
  render() {
    const ms = app.S.household.members, comps = Object.values(app.S.progress.completions);
    return `<header class="page-head"><p class="eyebrow">The adventurers</p><h1 class="h-display">${esc(app.familyName())}</h1>
      <p>Names stay on this device. Use first names or nicknames only.</p></header>
    <section class="members">${ms.map(m => { const n = comps.filter(c => (c.members || []).includes(m.id)).length;
      return `<article class="card member-card" style="--c:${esc(m.color)}">${avatar(m, "lg")}<div><h2 class="h-card">${esc(m.name)}</h2>
        <p class="muted">${esc(AGES.find(a => a[0] === m.age)?.[1] || "")}</p><p class="m-stars">${icon("star")} <b>${n}</b> adventure${n === 1 ? "" : "s"} joined</p></div>
        <button class="icon-btn" type="button" data-edit="${m.id}" aria-label="Edit ${esc(m.name)}">${icon("edit")}</button></article>`; }).join("") || `<p class="card soft center">No adventurers added yet.</p>`}</section>
    <button class="btn primary" type="button" data-add>${icon("plus")} Add an adventurer</button>`;
  },
  mount(el) {
    el.addEventListener("click", e => {
      if (e.target.closest("[data-add]")) memberDialog(null);
      const ed = e.target.closest("[data-edit]"); if (ed) memberDialog(app.member(ed.dataset.edit));
    });
  }
};
function memberDialog(m) {
  const cur = m || { name: "", age: "older", icon: AVATARS[app.S.household.members.length % AVATARS.length], color: COLORS[app.S.household.members.length % COLORS.length] };
  const d = dialog(`<h2 class="dlg-title">${m ? "Edit adventurer" : "Add an adventurer"}</h2>
    <form id="mf" class="stack" autocomplete="off"><label class="field"><span>Name or nickname</span><input name="name" maxlength="24" required value="${esc(cur.name)}" autofocus></label>
    <fieldset class="field"><legend>Age group</legend><div class="seg">${AGES.map(([v, l]) => `<label><input type="radio" name="age" value="${v}" ${cur.age === v ? "checked" : ""}><span>${l}</span></label>`).join("")}</div></fieldset>
    <fieldset class="field"><legend>Symbol</legend><div class="avatar-pick">${AVATARS.map(a => `<label><input type="radio" name="icon" value="${a}" ${cur.icon === a ? "checked" : ""}><span class="avatar" style="--c:${esc(cur.color)}">${icon(a)}</span><span class="visually-hidden">${a}</span></label>`).join("")}</div></fieldset>
    <fieldset class="field"><legend>Color</legend><div class="color-pick">${COLORS.map((c, i) => `<label><input type="radio" name="color" value="${c}" ${cur.color === c ? "checked" : ""}><span style="--c:${c}"></span><span class="visually-hidden">Color ${i + 1}</span></label>`).join("")}</div></fieldset>
    <div class="dlg-actions">${m ? `<button class="btn danger ghost" type="button" data-del>${icon("trash")} Remove</button>` : ""}<button class="btn ghost" type="button" data-x>Cancel</button><button class="btn primary" type="submit">Save</button></div></form>`, { label: "Adventurer" });
  const f = $("#mf", d.el);
  f.addEventListener("change", e => { if (e.target.name === "color") $$(".avatar-pick .avatar", f).forEach(a => a.style.setProperty("--c", e.target.value)); });
  f.addEventListener("submit", e => {
    e.preventDefault();
    const v = { name: f.name.value.trim(), age: f.age.value, icon: f.icon.value, color: f.color.value };
    if (!v.name) return;
    app.store.update("household", h => ({ ...h, members: m ? h.members.map(x => (x.id === m.id ? { ...x, ...v } : x)) : [...h.members, { id: uid(), ...v }] }));
    d.close(); audio.play("pop"); app.refresh();
  });
  d.el.addEventListener("click", async e => {
    if (e.target.closest("[data-x]")) d.close();
    if (e.target.closest("[data-del]") && await confirmDialog({ title: `Remove ${m.name}?`, body: "<p>Their past stars stay with the family. Journal entries they wrote stay too.</p>", confirm: "Remove" })) {
      app.store.update("household", h => ({ ...h, members: h.members.filter(x => x.id !== m.id) })); d.close(); app.refresh();
    }
  });
}

// ---------------- settings ----------------
const settings = {
  title: () => "Settings",
  tab: "home",
  render() {
    const s = app.settings, h = app.S.household, inst = app.install;
    const tog = (k, label, hint = "") => `<label class="toggle-row"><span><b>${label}</b>${hint ? `<small>${hint}</small>` : ""}</span><input type="checkbox" data-set="${k}" ${s[k] ? "checked" : ""}><i class="switch" aria-hidden="true"></i></label>`;
    return `<header class="page-head"><p class="eyebrow">Make it yours</p><h1 class="h-display">Settings</h1></header>
    <section class="card settings" aria-labelledby="s-fam"><h2 id="s-fam" class="h-card">${icon("family")} Family</h2>
      <label class="field"><span>Family name</span><input id="s-name" maxlength="40" value="${esc(h.familyName)}"></label>
      <label class="field"><span>Planned start date <small>(optional, only suggests a day)</small></span><input type="date" id="s-start" value="${esc(h.startDate || "")}"></label>
      <a class="btn ghost" href="#/family">${icon("family")} Manage adventurers (${h.members.length})</a></section>

    <section class="card settings" aria-labelledby="s-exp"><h2 id="s-exp" class="h-card">${icon("sparkle")} Experience</h2>
      ${tog("sfx", "Sound effects", "Chimes, stars and celebrations")}
      ${tog("music", "Background music", "Plays only when music files are installed")}
      ${tog("readAloud", "Read Aloud buttons", "Uses your device's own voice")}
      ${tog("streakGrace", "Grace day for streaks", "One missed day won't break your streak")}
      ${tog("lockFuture", "Gently lock future days", "Shows a reminder before jumping ahead")}
      ${tog("privacy", "Hide prayer details on screen", "Helpful when the screen is shared")}
      <fieldset class="field"><legend>Animation</legend><div class="seg">${[["system", "Match my device"], ["full", "Full"], ["reduce", "Reduced"]].map(([v, l]) => `<label><input type="radio" name="motion" value="${v}" ${s.motion === v ? "checked" : ""}><span>${l}</span></label>`).join("")}</div></fieldset>
      <fieldset class="field"><legend>Text size</legend><div class="seg">${[["normal", "Standard"], ["large", "Large"], ["xl", "Extra large"]].map(([v, l]) => `<label><input type="radio" name="textSize" value="${v}" ${s.textSize === v ? "checked" : ""}><span>${l}</span></label>`).join("")}</div></fieldset>
    </section>

    <section class="card settings" aria-labelledby="s-bk"><h2 id="s-bk" class="h-card">${icon("download")} Backup & move devices</h2>
      <p>Your progress lives only on this device${app.store.kind === "memory" ? " (temporarily: this browser is blocking storage, so <b>make a backup before closing</b>)" : ""}. Clearing browser data can erase it, so save a backup now and then.</p>
      <div class="btn-row"><button class="btn primary" type="button" data-backup>${icon("download")} Save a backup file</button>
        <label class="btn ghost file-btn">${icon("upload")} Restore from a backup<input type="file" accept="application/json,.json" id="restore" hidden></label>
        <button class="btn ghost" type="button" data-summary>${icon("print")} Print progress summary</button></div></section>

    <section class="card settings" aria-labelledby="s-inst"><h2 id="s-inst" class="h-card">${icon("home")} Add to your home screen</h2>
      ${inst.isStandalone ? `<p>${icon("check")} Installed. The adventure opens like an app and works offline.</p>`
        : inst.available ? `<p>Install the adventure so it opens like an app and works offline.</p><button class="btn primary" type="button" data-install>${icon("download")} Install the app</button>`
        : inst.isIOS ? `<p>On iPhone or iPad, open this page in <b>Safari</b>, tap the <b>Share</b> button, then <b>Add to Home Screen</b>. Installed apps keep your progress safer on iOS.</p>`
        : `<p>In your browser menu, choose <b>Install app</b> or <b>Add to Home screen</b>.</p>`}</section>

    <section class="card settings danger-zone" aria-labelledby="s-reset"><h2 id="s-reset" class="h-card">${icon("trash")} Start over</h2>
      <p><b>Reset progress</b> clears stars, streaks, huddles and badges but keeps your journal, prayers and notes.</p>
      <button class="btn ghost" type="button" data-reset>Reset progress…</button>
      <p><b>Erase everything</b> removes all family data from this device.</p>
      <button class="btn danger" type="button" data-erase>Erase everything…</button></section>

    <section class="card settings about" aria-labelledby="s-about"><h2 id="s-about" class="h-card">${icon("book")} About</h2>
      <p>This companion shares Bible <b>references</b>, original prompts and original prayers. Read each passage in the Bible translation your family prefers. Devotional content is for family encouragement and is not affiliated with or endorsed by any denomination.</p>
      <p><b>Privacy:</b> no account, no ads, no tracking. Journals, prayers and names never leave this device unless you save a backup file. The app downloads only its own files plus web fonts from Google Fonts. "Open the passage online" opens BibleGateway in a new tab.</p>
      <p class="muted">Version ${esc(app.version)} · storage: ${esc(app.store.kind)}</p></section>`;
  },
  mount(el) {
    const set = (k, v) => app.store.update("household", h => ({ ...h, settings: { ...h.settings, [k]: v } }));
    el.addEventListener("change", async e => {
      const t = e.target;
      if (t.dataset.set) { set(t.dataset.set, t.checked); audio.tap(); app.updateHeader(); if (t.dataset.set === "music" && t.checked) audio.music("home"); }
      if (t.name === "motion" || t.name === "textSize") set(t.name, t.value);
      if (t.id === "s-name") { app.store.update("household", h => ({ ...h, familyName: t.value.trim() || h.familyName })); app.updateHeader(); toast("Family name saved"); }
      if (t.id === "s-start") { app.store.update("household", h => ({ ...h, startDate: t.value })); toast("Start date saved"); }
      if (t.id === "restore" && t.files[0]) { await restore(t.files[0]); t.value = ""; }
    });
    el.addEventListener("click", async e => {
      const t = e.target;
      if (t.closest("[data-backup]")) {
        await app.store.flush();
        download(backupFileName(app.S), JSON.stringify(buildBackup(app.S), null, 1));
        app.store.update("meta", m => ({ ...m, lastBackup: new Date().toISOString() }));
        toast("Backup saved. Keep it somewhere safe!");
      }
      if (t.closest("[data-summary]")) printSummary();
      if (t.closest("[data-install]")) { if (await app.install.prompt()) toast("Installed!"); app.refresh(); }
      if (t.closest("[data-reset]")) {
        if (await confirmDialog({ title: "Reset progress?", danger: true, confirm: "Reset progress",
          body: `<p>This clears all <b>${app.completed().size} stars</b>, streaks, huddle answers and badges on this device. Your journal, prayers and notes stay.</p><p><b>Tip:</b> save a backup file first so you can undo this.</p>` })) {
          await app.store.reset({ keepJournals: true });
          app.updateHeader(); toast("Progress reset. Day 1 is ready!"); app.go("#/");
        }
      }
      if (t.closest("[data-erase]")) {
        const ok = await confirmDialog({ title: "Erase everything?", danger: true, confirm: "Continue",
          body: `<p>This permanently removes your family name, adventurers, progress, journal (${app.S.journal.length}) and prayers (${app.S.prayers.length}) from this device. It cannot be undone without a backup file.</p>` });
        if (ok && await confirmDialog({ title: "Are you completely sure?", danger: true, confirm: "Erase everything", body: "<p>Last chance: there is no undo.</p>" })) {
          await app.store.eraseEverything(); location.hash = ""; location.reload();
        }
      }
    });
  }
};

async function restore(file) {
  let parsed;
  try { parsed = JSON.parse(await file.text()); } catch { toast("That file couldn't be read. Choose a .json backup file."); return; }
  const r = readBackup(parsed);
  if (!r.ok) {
    const fd = dialog(`<h2 class="dlg-title">Can't restore this file</h2><p>${esc(r.error)}</p><div class="dlg-actions"><button class="btn primary" data-x type="button" autofocus>OK</button></div>`, { label: "Restore failed" });
    fd.el.addEventListener("click", e => { if (e.target.closest("[data-x]")) fd.close(); });
    return;
  }
  const s = r.summary, cur = summarize(app.S);
  const row = (l, a, b) => `<tr><th scope="row">${l}</th><td>${a}</td><td>${b}</td></tr>`;
  const d = dialog(`<h2 class="dlg-title">${icon("upload")} Restore backup</h2>
    <p>Backup of <b>${esc(s.familyName)}</b>${s.exportedAt ? `, saved ${fmtDate(s.exportedAt.slice(0, 10))}` : ""}.</p>
    <table class="cmp"><thead><tr><th></th><th>This device</th><th>Backup</th></tr></thead><tbody>
    ${row("Days complete", cur.days, s.days)}${row("Adventurers", cur.members, s.members)}${row("Journal entries", cur.journal, s.journal)}${row("Prayers", cur.prayers, s.prayers)}${row("Huddles", cur.huddles, s.huddles)}${row("Badges", cur.badges, s.badges)}</tbody></table>
    <p><b>Merge</b> keeps everything from both. <b>Replace</b> makes this device match the backup exactly. Your backup file is never changed.</p>
    <div class="dlg-actions"><button class="btn ghost" type="button" data-c="cancel">Cancel</button><button class="btn ghost" type="button" data-c="replace">Replace</button><button class="btn primary" type="button" data-c="merge" autofocus>Merge</button></div>`, { label: "Restore backup" });
  d.el.addEventListener("click", async e => {
    const c = e.target.closest("[data-c]")?.dataset.c; if (!c) return;
    if (c === "cancel") return d.close();
    if (c === "replace" && !(await confirmDialog({ title: "Replace everything on this device?", danger: true, confirm: "Replace", body: "<p>Everything on this device will be replaced with the backup. Anything not in the backup will be lost.</p>" }))) return;
    d.close();
    const next = c === "merge" ? mergeStates(app.S, r.state) : r.state;
    next.household.onboarded = true;
    await app.store.replaceAll(next);
    app.checkBadges(); app.updateHeader(); confetti(60); toast(c === "merge" ? "Backup merged!" : "Backup restored!"); app.go("#/");
  });
}

function printSummary() {
  const completed = app.completed(), st = app.streaks();
  const weeks = app.repo.weeks().map(w => `<tr><td>${w.finale ? "Finale" : "Week " + w.week}</td><td>${esc(w.theme)}</td><td>${w.days.filter(d => completed.has(d)).length}/${w.days.length}</td><td>${app.S.huddles[w.week]?.completedAt ? "Yes" : ""}</td></tr>`).join("");
  printView("Progress Summary", `<p><b>${completed.size}</b> of 365 days complete · current streak ${st.current} · longest streak ${st.longest} · ${Object.keys(app.S.badges).length} badges</p>
    <table class="p-table"><thead><tr><th>Week</th><th>Theme</th><th>Days</th><th>Huddle</th></tr></thead><tbody>${weeks}</tbody></table>`);
}

export const moreViews = { badges, certificate, family, settings };
