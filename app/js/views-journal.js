// Views part 3: SOAP journal (create, autosave, search, filter, export, print) and the
// prayer & praise tracker. Both are private household data that never leave the device.

import { app } from "./context.js?v=1";
import { audio } from "./audio.js?v=1";
import { confetti } from "./fx.js?v=1";
import { $, $$, esc, icon, dialog, toast, confirmDialog, download, fmtDate } from "./ui.js?v=1";
import { avatar, celebrateBadges } from "./views.js?v=1";
import { uid } from "./storage.js?v=1";
import { localDateKey } from "./progress.js?v=1";

// ---------------- SOAP journal ----------------
const SOAP = [
  ["scriptureNote", "S", "Scripture", "Write the verse or phrase that stood out, in your own Bible's words."],
  ["observation", "O", "Observation", "What is happening? What does it show about God and people?"],
  ["application", "A", "Application", "How can our family live this out this week?"],
  ["prayer", "P", "Prayer", "Talk to God about what you read."]
];
const filt = { q: "", member: "", week: "", month: "", fav: false };

function matches(j) {
  const q = filt.q.trim().toLowerCase();
  if (q && ![j.scripture, j.scriptureNote, j.observation, j.application, j.prayer, j.insight, (j.tags || []).join(" ")].join(" ").toLowerCase().includes(q)) return false;
  if (filt.member && j.member !== filt.member) return false;
  if (filt.week && String(app.repo.getDay(j.day)?.week || "") !== filt.week) return false;
  if (filt.month && String(j.date || "").slice(0, 7) !== filt.month) return false;
  if (filt.fav && !j.favorite) return false;
  return true;
}
const sorted = () => app.S.journal.slice().sort((a, b) => String(b.date + b.createdAt).localeCompare(String(a.date + a.createdAt)));

const journal = {
  title: () => "SOAP journal",
  music: "home",
  render(r) {
    const all = app.S.journal, members = app.S.household.members;
    const months = [...new Set(all.map(j => String(j.date || "").slice(0, 7)).filter(Boolean))].sort().reverse();
    const weeks = [...new Set(all.map(j => app.repo.getDay(j.day)?.week).filter(Boolean))].sort((a, b) => a - b);
    return `
    <header class="page-head"><p class="eyebrow">Scripture · Observation · Application · Prayer</p><h1 class="h-display">SOAP Journal</h1>
      <p>Slow down with one passage and write what God is showing your family.</p>
      <button class="btn primary shine" type="button" data-new>${icon("plus")} New SOAP entry</button></header>
    ${all.length ? `
    <section class="filters card glass" aria-label="Search and filter">
      <label class="field search"><span class="visually-hidden">Search journal</span>${icon("search")}<input type="search" id="j-q" placeholder="Search your journal" value="${esc(filt.q)}"></label>
      <div class="filter-row">
        ${members.length ? `<label class="field sm"><span>Person</span><select id="j-member"><option value="">Everyone</option>${members.map(m => `<option value="${m.id}" ${filt.member === m.id ? "selected" : ""}>${esc(m.name)}</option>`).join("")}</select></label>` : ""}
        <label class="field sm"><span>Week</span><select id="j-week"><option value="">All weeks</option>${weeks.map(w => `<option ${filt.week === String(w) ? "selected" : ""}>${w}</option>`).join("")}</select></label>
        <label class="field sm"><span>Month</span><select id="j-month"><option value="">All months</option>${months.map(m => `<option value="${m}" ${filt.month === m ? "selected" : ""}>${fmtDate(m + "-01", { month: "long", year: "numeric" })}</option>`).join("")}</select></label>
        <label class="toggle sm"><input type="checkbox" id="j-fav" ${filt.fav ? "checked" : ""}><span>Favorites</span></label>
      </div>
      <div class="filter-row end"><button class="btn ghost sm" type="button" data-export>${icon("download")} Export</button><button class="btn ghost sm" type="button" data-print>${icon("print")} Print</button></div>
    </section>
    <section class="entries" id="j-list" aria-live="polite"></section>` : `
    <section class="card empty-state">${icon("scroll", "big-ic")}<h2 class="h-card">Your journal is waiting</h2><p>Try it with today's passage. Even one sentence counts.</p></section>`}`;
  },
  mount(el, r) {
    const list = () => {
      const box = $("#j-list", el); if (!box) return;
      const items = sorted().filter(matches);
      box.innerHTML = items.length ? items.map(card).join("") : `<p class="muted center">No entries match. <button class="link-btn" type="button" data-clear>Clear filters</button></p>`;
    };
    list();
    el.addEventListener("input", e => {
      if (e.target.id === "j-q") { filt.q = e.target.value; list(); }
    });
    el.addEventListener("change", e => {
      if (e.target.id === "j-member") filt.member = e.target.value;
      if (e.target.id === "j-week") filt.week = e.target.value;
      if (e.target.id === "j-month") filt.month = e.target.value;
      if (e.target.id === "j-fav") filt.fav = e.target.checked;
      list();
    });
    el.addEventListener("click", async e => {
      const t = e.target;
      if (t.closest("[data-new]")) return editor(null, { day: app.currentDay() }, () => app.refresh());
      if (t.closest("[data-clear]")) { Object.assign(filt, { q: "", member: "", week: "", month: "", fav: false }); app.refresh(); return; }
      const ed = t.closest("[data-edit]"); if (ed) return editor(app.S.journal.find(j => j.id === ed.dataset.edit), {}, () => app.refresh());
      const fv = t.closest("[data-fav]");
      if (fv) { app.store.update("journal", js => js.map(j => j.id === fv.dataset.fav ? { ...j, favorite: !j.favorite, updatedAt: new Date().toISOString() } : j)); audio.tap(); list(); return; }
      if (t.closest("[data-export]")) return exportJournal(sorted().filter(matches));
      if (t.closest("[data-print]")) return printView("SOAP Journal", sorted().filter(matches).map(printEntry).join(""));
    });
    if (r.query.get("new")) editor(null, { day: Number(r.query.get("new")) || app.currentDay() }, () => { history.replaceState(null, "", "#/journal"); app.refresh(); });
  }
};

function card(j) {
  const d = app.repo.getDay(j.day), m = app.member(j.member);
  const preview = [j.observation, j.application, j.prayer, j.scriptureNote].find(x => (x || "").trim()) || "";
  return `<article class="entry card">
    <div class="entry-top"><p class="eyebrow">${fmtDate(j.date)}${d ? ` · Day ${d.day}` : ""}</p>
      <button class="icon-btn sm fav ${j.favorite ? "on" : ""}" type="button" data-fav="${j.id}" aria-pressed="${!!j.favorite}" aria-label="Favorite">${icon(j.favorite ? "star" : "star-o")}</button></div>
    <h3 class="h-card">${esc(j.scripture || d?.scripture || "SOAP entry")}</h3>
    <p class="entry-preview private">${esc(preview.slice(0, 180))}${preview.length > 180 ? "…" : ""}</p>
    <div class="entry-foot">${m ? `<span class="member-chip sm">${avatar(m, "sm")}${esc(m.name)}</span>` : ""}${(j.tags || []).map(t => `<span class="chip ghost">#${esc(t)}</span>`).join("")}
      <button class="btn ghost sm" type="button" data-edit="${j.id}">${icon("edit")} Open</button></div></article>`;
}

/** Full-screen editor with autosave. A brand new entry is created on first keystroke, not before. */
function editor(entry, { day } = {}, onDone) {
  let e = entry ? { ...entry } : null;
  const d0 = app.repo.getDay(entry?.day ?? day);
  const members = app.S.household.members;
  const draft = e || { day: d0?.day || null, date: localDateKey(), scripture: d0?.scripture || "", scriptureNote: "", observation: "", application: "", prayer: "", insight: "", member: "", tags: [], favorite: false };
  const dlg = dialog(`<form class="soap-form" id="soap" autocomplete="off">
    <div class="dlg-head"><h2 class="dlg-title">${icon("scroll")} ${e ? "SOAP entry" : "New SOAP entry"}</h2><button class="icon-btn" type="button" data-x aria-label="Close">${icon("x")}</button></div>
    <div class="grid2">
      <label class="field"><span>Bible passage</span><input name="scripture" maxlength="80" value="${esc(draft.scripture)}" placeholder="e.g. Genesis 1:1-5"></label>
      <label class="field"><span>Date</span><input type="date" name="date" value="${esc(draft.date)}"></label>
      <label class="field"><span>Linked adventure day</span><input type="number" name="day" min="1" max="365" value="${draft.day || ""}" inputmode="numeric"></label>
      ${members.length ? `<label class="field"><span>Written by</span><select name="member"><option value="">The family</option>${members.map(m => `<option value="${m.id}" ${draft.member === m.id ? "selected" : ""}>${esc(m.name)}</option>`).join("")}</select></label>` : ""}
    </div>
    ${SOAP.map(([k, L, label, ph]) => `<label class="field soap-field"><span><b class="soap-letter">${L}</b> ${label}</span><textarea name="${k}" rows="3" maxlength="4000" placeholder="${esc(ph)}">${esc(draft[k])}</textarea></label>`).join("")}
    <label class="field"><span>Family insight <small>(optional)</small></span><textarea name="insight" rows="2" maxlength="2000">${esc(draft.insight)}</textarea></label>
    <label class="field"><span>Tags <small>(comma separated)</small></span><input name="tags" maxlength="120" value="${esc((draft.tags || []).join(", "))}" placeholder="courage, thankful"></label>
    <div class="dlg-actions"><span class="saved" id="soap-saved" aria-live="polite">${e ? "Saved on this device" : "Starts saving as you type"}</span>
      ${e ? `<button class="btn danger ghost" type="button" data-del>${icon("trash")} Delete</button>` : ""}
      <button class="btn primary" type="button" data-x>Done</button></div></form>`, { label: "SOAP journal entry", className: "full", onClose: () => { save(true); onDone?.(); } });
  const f = $("#soap", dlg.el);
  let t, wasEmpty = !e, deleted = false;
  const read = () => ({
    scripture: f.scripture.value.trim(), date: f.date.value || localDateKey(), day: Number(f.day.value) || null,
    member: f.member?.value || "", scriptureNote: f.scriptureNote.value, observation: f.observation.value, application: f.application.value,
    prayer: f.prayer.value, insight: f.insight.value, tags: f.tags.value.split(",").map(s => s.trim()).filter(Boolean).slice(0, 8)
  });
  function save(final = false) {
    clearTimeout(t);
    if (deleted) return;
    const v = read();
    const hasText = [v.scriptureNote, v.observation, v.application, v.prayer, v.insight].some(x => x.trim());
    if (!e && !hasText) return;
    const now = new Date().toISOString();
    if (!e) { e = { id: uid(), favorite: false, createdAt: now, ...v, updatedAt: now }; app.store.update("journal", js => [e, ...js]); }
    else { e = { ...e, ...v, updatedAt: now }; app.store.update("journal", js => js.map(j => (j.id === e.id ? e : j))); }
    const s = $("#soap-saved", dlg.el); if (s) s.textContent = "Saved on this device";
    if (final && wasEmpty) { wasEmpty = false; const fresh = app.checkBadges(); if (fresh.length) setTimeout(() => celebrateBadges(fresh), 250); else toast("Journal entry saved"); }
  }
  f.addEventListener("input", () => { const s = $("#soap-saved", dlg.el); if (s) s.textContent = "Saving…"; clearTimeout(t); t = setTimeout(() => save(), 600); });
  f.addEventListener("submit", ev => ev.preventDefault());
  dlg.el.addEventListener("click", async ev => {
    if (ev.target.closest("[data-x]")) { dlg.close(); return; }
    if (ev.target.closest("[data-del]")) {
      if (await confirmDialog({ title: "Delete this entry?", body: "<p>This removes the entry from this device. It can't be undone unless you have a backup.</p>", confirm: "Delete", danger: true })) {
        clearTimeout(t); deleted = true; app.store.update("journal", js => js.filter(j => j.id !== e.id));
        dlg.close(); toast("Entry deleted");
      }
    }
  });
}

function exportJournal(items) {
  if (!items.length) return toast("Nothing to export yet");
  const fam = app.familyName();
  const text = [`${fam}: SOAP Journal`, `Exported ${new Date().toLocaleDateString()}`, ""].concat(items.map(j => {
    const d = app.repo.getDay(j.day), m = app.member(j.member);
    return [`== ${fmtDate(j.date)} · ${j.scripture || d?.scripture || ""}${d ? ` (Day ${d.day})` : ""}${m ? ` · ${m.name}` : ""}`,
      ...SOAP.map(([k, L, label]) => (j[k] || "").trim() ? `${L} · ${label}: ${j[k].trim()}` : ""), j.insight?.trim() ? `Family insight: ${j.insight.trim()}` : "",
      j.tags?.length ? `Tags: ${j.tags.join(", ")}` : "", ""].filter(Boolean).join("\n");
  })).join("\n");
  download(`soap-journal-${localDateKey()}.txt`, text, "text/plain");
  toast(`Exported ${items.length} entr${items.length === 1 ? "y" : "ies"}`);
}
function printEntry(j) {
  const d = app.repo.getDay(j.day), m = app.member(j.member);
  return `<article class="p-entry"><h2>${esc(j.scripture || d?.scripture || "")}</h2><p class="p-meta">${fmtDate(j.date)}${d ? ` · Day ${d.day}: ${esc(d.title)}` : ""}${m ? ` · ${esc(m.name)}` : ""}</p>
    ${SOAP.map(([k, L, label]) => (j[k] || "").trim() ? `<h3>${L} · ${label}</h3><p>${esc(j[k]).replace(/\n/g, "<br>")}</p>` : "").join("")}
    ${j.insight?.trim() ? `<h3>Family insight</h3><p>${esc(j.insight)}</p>` : ""}</article>`;
}

/** Print-only overlay; the print stylesheet hides everything else. */
export function printView(title, html) {
  const old = $("#print-area"); old?.remove();
  const p = document.createElement("section");
  p.id = "print-area"; p.className = "print-area";
  p.innerHTML = `<header><h1>${esc(app.familyName())}: ${esc(title)}</h1><p>365-Day Family Bible Adventure · printed ${new Date().toLocaleDateString()}</p></header>${html || "<p>Nothing to print yet.</p>"}`;
  document.body.appendChild(p);
  document.body.classList.add("printing");
  const done = () => { document.body.classList.remove("printing"); p.remove(); removeEventListener("afterprint", done); };
  addEventListener("afterprint", done);
  setTimeout(() => { print(); setTimeout(() => { if (document.body.classList.contains("printing")) done(); }, 1500); }, 80);
}

// ---------------- prayer & praise ----------------
const STATUS = [["praying", "Praying"], ["answered", "Answered"], ["paused", "Paused"], ["archived", "Archived"]];
let pfilter = "praying";
const prayers = {
  title: () => "Prayer & praise",
  music: "home",
  render() {
    const all = app.S.prayers, priv = app.settings.privacy;
    const counts = Object.fromEntries(STATUS.map(([k]) => [k, all.filter(p => p.status === k).length]));
    return `
    <header class="page-head"><p class="eyebrow">Prayer & praise journal</p><h1 class="h-display">Watch God answer</h1>
      <p>Write down what you're praying for, and celebrate every answer together.</p></header>
    <form class="card glass add-prayer" id="add-prayer" autocomplete="off">
      <label class="field"><span>New prayer request or praise</span><input name="title" maxlength="120" required placeholder="What would you like to pray about?"></label>
      <div class="grid2"><label class="field"><span>Details <small>(optional)</small></span><input name="details" maxlength="1000"></label>
      <label class="field"><span>For or about <small>(optional)</small></span><input name="tag" maxlength="40" placeholder="e.g. Grandpa, school, church"></label></div>
      <button class="btn primary" type="submit">${icon("plus")} Add to our prayer journal</button>
    </form>
    <div class="seg tabs" role="tablist" aria-label="Filter prayers">${STATUS.map(([k, l]) => `<button role="tab" type="button" class="seg-btn ${pfilter === k ? "on" : ""}" aria-selected="${pfilter === k}" data-f="${k}">${l} <b>${counts[k]}</b></button>`).join("")}
      <button role="tab" type="button" class="seg-btn ${pfilter === "all" ? "on" : ""}" aria-selected="${pfilter === "all"}" data-f="all">All <b>${all.length}</b></button></div>
    <div class="row-tools"><label class="toggle sm"><input type="checkbox" id="privacy" ${priv ? "checked" : ""}><span>${icon("eye-off")} Hide details on screen</span></label>
      <button class="btn ghost sm" type="button" data-print>${icon("print")} Print</button></div>
    <section class="prayer-list" id="p-list" aria-live="polite"></section>`;
  },
  mount(el) {
    const list = () => {
      const items = app.S.prayers.filter(p => pfilter === "all" || p.status === pfilter);
      $("#p-list", el).innerHTML = items.length ? items.map(prayerCard).join("") :
        `<div class="card empty-state">${icon(pfilter === "answered" ? "sunrise" : "heart", "big-ic")}<p>${pfilter === "answered" ? "Answered prayers will shine here." : "Nothing here yet."}</p></div>`;
    };
    list();
    $("#add-prayer", el).addEventListener("submit", e => {
      e.preventDefault();
      const f = e.target, title = f.title.value.trim(); if (!title) return;
      app.store.update("prayers", ps => [{ id: uid(), title, details: f.details.value.trim(), tag: f.tag.value.trim(), added: localDateKey(), status: "praying", answeredDate: "", praise: "", updatedAt: new Date().toISOString() }, ...ps]);
      f.reset(); audio.play("chime", { vol: 0.6 }); pfilter = "praying"; app.refresh(); toast("Prayer added");
      const fresh = app.checkBadges(); if (fresh.length) celebrateBadges(fresh);
    });
    el.addEventListener("change", e => {
      if (e.target.id === "privacy") { app.store.update("household", h => ({ ...h, settings: { ...h.settings, privacy: e.target.checked } })); }
    });
    el.addEventListener("click", async e => {
      const t = e.target;
      const fb = t.closest("[data-f]"); if (fb) { pfilter = fb.dataset.f; audio.tap(); app.refresh(); return; }
      if (t.closest("[data-print]")) {
        const items = app.S.prayers.filter(p => pfilter === "all" || p.status === pfilter);
        return printView("Prayer & Praise Journal", `<table class="p-table"><thead><tr><th>Added</th><th>Prayer</th><th>Status</th><th>Praise note</th></tr></thead><tbody>${items.map(p => `<tr><td>${fmtDate(p.added)}</td><td><b>${esc(p.title)}</b>${p.details ? `<br>${esc(p.details)}` : ""}${p.tag ? `<br><i>${esc(p.tag)}</i>` : ""}</td><td>${esc(STATUS.find(s => s[0] === p.status)?.[1] || "")}${p.answeredDate ? `<br>${fmtDate(p.answeredDate)}` : ""}</td><td>${esc(p.praise || "")}</td></tr>`).join("")}</tbody></table>`);
      }
      const act = t.closest("[data-act]"); if (!act) return;
      const id = act.dataset.id, p = app.S.prayers.find(x => x.id === id); if (!p) return;
      const set = patch => app.store.update("prayers", ps => ps.map(x => (x.id === id ? { ...x, ...patch, updatedAt: new Date().toISOString() } : x)));
      const a = act.dataset.act;
      if (a === "answer") return answerDialog(p, set, list);
      if (a === "edit") return editPrayer(p, set, list);
      if (a === "delete") {
        if (await confirmDialog({ title: "Delete this prayer?", body: "<p>Archive keeps it in your history. Delete removes it from this device for good.</p>", confirm: "Delete", danger: true })) {
          app.store.update("prayers", ps => ps.filter(x => x.id !== id)); list(); toast("Prayer deleted");
        }
        return;
      }
      set({ status: a, ...(a === "praying" ? { answeredDate: "" } : {}) }); audio.tap(); list();
      toast(a === "archived" ? "Archived" : a === "paused" ? "Paused" : "Back on the prayer list");
    });
  }
};

function prayerCard(p) {
  const answered = p.status === "answered";
  return `<article class="prayer card ${p.status}">
    <div class="prayer-main"><span class="prayer-ic">${icon(answered ? "sunrise" : "heart")}</span>
      <div><h3 class="h-card private">${esc(p.title)}</h3>${p.details ? `<p class="private">${esc(p.details)}</p>` : ""}
      <p class="meta">${p.tag ? `<span class="chip ghost private">${esc(p.tag)}</span>` : ""} Added ${fmtDate(p.added)}${answered && p.answeredDate ? ` · <b>Answered ${fmtDate(p.answeredDate)}</b>` : ""}</p>
      ${p.praise ? `<p class="praise private">${icon("sparkle")} ${esc(p.praise)}</p>` : ""}</div></div>
    <div class="prayer-acts">
      ${p.status !== "answered" ? `<button class="btn primary sm" type="button" data-act="answer" data-id="${p.id}">${icon("sunrise")} God answered!</button>` : `<button class="btn ghost sm" type="button" data-act="answer" data-id="${p.id}">${icon("edit")} Praise note</button>`}
      ${p.status === "praying" ? `<button class="btn ghost sm" type="button" data-act="paused" data-id="${p.id}">Pause</button>` : p.status !== "answered" ? `<button class="btn ghost sm" type="button" data-act="praying" data-id="${p.id}">Pray again</button>` : ""}
      ${p.status !== "archived" ? `<button class="btn ghost sm" type="button" data-act="archived" data-id="${p.id}">Archive</button>` : ""}
      <button class="icon-btn sm" type="button" data-act="edit" data-id="${p.id}" aria-label="Edit ${esc(p.title)}">${icon("edit")}</button>
      <button class="icon-btn sm" type="button" data-act="delete" data-id="${p.id}" aria-label="Delete ${esc(p.title)}">${icon("trash")}</button></div></article>`;
}

function answerDialog(p, set, list) {
  const d = dialog(`<h2 class="dlg-title">${icon("sunrise")} Praise God!</h2><p class="private">${esc(p.title)}</p>
    <form id="ans" class="stack"><label class="field"><span>Answered on</span><input type="date" name="date" value="${esc(p.answeredDate || localDateKey())}"></label>
    <label class="field"><span>How did God answer? <small>(optional)</small></span><textarea name="praise" rows="3" maxlength="1500" autofocus>${esc(p.praise || "")}</textarea></label>
    <div class="dlg-actions"><button class="btn ghost" type="button" data-x>Cancel</button><button class="btn primary" type="submit">Celebrate</button></div></form>`, { label: "Answered prayer" });
  d.el.addEventListener("click", e => { if (e.target.closest("[data-x]")) d.close(); });
  $("#ans", d.el).addEventListener("submit", async e => {
    e.preventDefault();
    const first = p.status !== "answered";
    set({ status: "answered", answeredDate: e.target.date.value || localDateKey(), praise: e.target.praise.value.trim() });
    d.close(); list();
    if (first) { audio.fanfare(); confetti(140); toast("An answered prayer! Praise God!"); }
    const fresh = app.checkBadges(); if (fresh.length) await celebrateBadges(fresh);
  });
}
function editPrayer(p, set, list) {
  const d = dialog(`<h2 class="dlg-title">${icon("edit")} Edit prayer</h2><form id="ep" class="stack">
    <label class="field"><span>Prayer</span><input name="title" maxlength="120" required value="${esc(p.title)}" autofocus></label>
    <label class="field"><span>Details</span><textarea name="details" rows="3" maxlength="1000">${esc(p.details || "")}</textarea></label>
    <label class="field"><span>For or about</span><input name="tag" maxlength="40" value="${esc(p.tag || "")}"></label>
    <div class="dlg-actions"><button class="btn ghost" type="button" data-x>Cancel</button><button class="btn primary" type="submit">Save</button></div></form>`, { label: "Edit prayer" });
  d.el.addEventListener("click", e => { if (e.target.closest("[data-x]")) d.close(); });
  $("#ep", d.el).addEventListener("submit", e => {
    e.preventDefault(); const f = e.target; if (!f.title.value.trim()) return;
    set({ title: f.title.value.trim(), details: f.details.value.trim(), tag: f.tag.value.trim() }); d.close(); list(); toast("Saved");
  });
}

export const journalViews = { journal, prayers };
