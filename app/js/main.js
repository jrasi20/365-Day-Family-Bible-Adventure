// Boot, access gate, onboarding, app shell and hash router.

import { loadContent } from "./content.js?v=2";
import { createStore, uid } from "./storage.js?v=2";
import { app } from "./context.js?v=2";
import { audio } from "./audio.js?v=2";
import { sky, setMotion, confetti } from "./fx.js?v=2";
import { $, $$, esc, icon, toast, announce } from "./ui.js?v=2";
import { localDateKey } from "./progress.js?v=2";
import { views, celebrateBadges } from "./views.js?v=2";
import { loadQuizzes } from "./quiz.js?v=2";

const VERSION = "1.0.0";
// Only a one-way fingerprint of the buyer code lives in this public file (code: _etsy_delivery/ACCESS_CODE.txt).
const ACCESS_HASH = "d68791537bd76f69a03aeccabcf3e31dbc8b90b19dac197d765032270781ca11";
const ACCESS_KEY = "fba365:access";

const root = $("#root");

async function codeHash(code) {
  const n = String(code || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode("fba1:" + n));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join("");
}
const isUnlocked = () => { try { return localStorage.getItem(ACCESS_KEY) === ACCESS_HASH; } catch { return false; } };
const setUnlocked = () => { try { localStorage.setItem(ACCESS_KEY, ACCESS_HASH); } catch {} };

// ---------------- boot ----------------
async function boot() {
  // first gesture anywhere unlocks audio (iOS/Android autoplay rules)
  const unlockAudio = () => { audio.unlock(); applySound(); };
  addEventListener("pointerdown", unlockAudio, { once: true, capture: true });
  addEventListener("keydown", unlockAudio, { once: true, capture: true });

  sky.start(0);
  root.innerHTML = `<div class="boot"><div class="boot-star">${icon("star")}</div><p>Opening the adventure…</p></div>`;

  // ?k=CODE from a future buyer QR/link unlocks this device, then is removed from the address bar
  const params = new URLSearchParams(location.search);
  if (params.get("k")) {
    try { if (await codeHash(params.get("k")) === ACCESS_HASH) setUnlocked(); } catch {}
    params.delete("k");
    history.replaceState(null, "", location.pathname + (params.toString() ? "?" + params : "") + location.hash);
  }

  try {
    [app.repo, app.store] = await Promise.all([loadContent(), createStore()]);
    app.quizzes = await loadQuizzes(app.repo);
  } catch (e) {
    root.innerHTML = `<section class="fatal card"><h1>We couldn't open the adventure</h1><p>${esc(e.message)}</p>
      <button class="btn primary" type="button" onclick="location.reload()">Try again</button></section>`;
    return;
  }
  applySettings();
  try { navigator.storage?.persist?.(); } catch {}
  app.go = go; app.refresh = () => route(true); app.celebrate = celebrateBadges;
  app.install = install; app.updateHeader = updateHeader; app.version = VERSION;
  app.store.subscribe(c => { if (c === "household" || c === "*") applySettings(); if (c === "progress" || c === "*") updateHeader(); });

  if (!isUnlocked()) return showGate();
  if (!app.S.household.onboarded) return views.onboarding.show(finishOnboarding);
  startShell();
}

function applySettings() {
  const s = app.settings;
  setMotion(s.motion);
  document.documentElement.dataset.text = s.textSize;
  document.documentElement.classList.toggle("privacy", !!s.privacy);
  applySound();
  sky.setDawn(app.completed().size / 365);
}
function applySound() {
  if (!app.store) return;
  audio.setSfx(app.settings.sfx);
  audio.setMusic(app.settings.music);
}

// ---------------- access gate ----------------
function showGate(msg = "") {
  document.body.dataset.screen = "gate";
  root.innerHTML = `
  <section class="gate" aria-labelledby="gate-title">
    <div class="gate-art">
      <img class="gate-hero" src="assets/img/hero-family.webp" alt="" decoding="async">
      <div class="gate-shade"></div>
    </div>
    <div class="gate-panel">
      <h1 id="gate-title" class="visually-hidden">365-Day Family Bible Adventure</h1>
      <img class="title-art" src="assets/img/title-art.webp" alt="365-Day Family Bible Adventure" decoding="async">
      <p class="rhythm" aria-label="Read, Discover, Talk, Do, Pray">
        <span>${icon("book")}Read</span><span>${icon("discover")}Discover</span><span>${icon("talk")}Talk</span><span>${icon("do")}Do</span><span>${icon("pray")}Pray</span>
      </p>
      <form class="gate-form card glass" autocomplete="off" novalidate>
        <label for="code">Enter your adventure access code</label>
        <div class="code-row">
          <span class="code-key">${icon("key")}</span>
          <input id="code" name="code" inputmode="text" autocapitalize="characters" spellcheck="false" maxlength="24"
            placeholder="LIGHT-XXXXX" aria-describedby="code-help code-err" required>
        </div>
        <p id="code-err" class="form-err" role="alert">${esc(msg)}</p>
        <button class="btn primary big shine" type="submit">${icon("sparkle")} Unlock the adventure</button>
        <p id="code-help" class="hint">Your code is in the <strong>Start Here</strong> guide that came with your download.</p>
      </form>
    </div>
  </section>`;
  const form = $(".gate-form", root);
  form.addEventListener("submit", async e => {
    e.preventDefault();
    const val = form.code.value;
    if (!val.trim()) { $("#code-err").textContent = "Type the code from your Start Here guide."; form.code.focus(); return; }
    if (await codeHash(val) === ACCESS_HASH) {
      setUnlocked(); audio.play("magic"); confetti(80, { x: 0.5, y: 0.55 });
      setTimeout(() => app.S.household.onboarded ? startShell() : views.onboarding.show(finishOnboarding), 500);
    } else {
      audio.any(["pop"]);
      $("#code-err").textContent = "That code doesn't match. Check the letters and try again.";
      form.classList.remove("shake"); void form.offsetWidth; form.classList.add("shake");
      form.code.select();
    }
  });
}

function finishOnboarding({ familyName, members, startDate }) {
  app.store.update("household", h => ({ ...h, familyName, members, startDate, onboarded: true }));
  app.store.update("progress", p => ({ ...p, lastVisit: localDateKey(), currentDay: 1 }));
  audio.voice("vo-welcome");
  location.hash = "#/";
  startShell();
}

// ---------------- shell ----------------
const TABS = [
  { id: "home", label: "Home", icon: "home", href: "#/" },
  { id: "journey", label: "Journey", icon: "map", href: "#/journey" },
  { id: "journal", label: "Journal", icon: "journal", href: "#/journal" },
  { id: "prayers", label: "Prayers", icon: "heart", href: "#/prayers" },
  { id: "badges", label: "Badges", icon: "medal", href: "#/badges" }
];

function startShell() {
  document.body.dataset.screen = "app";
  root.innerHTML = `
    <a class="skip-link" href="#view">Skip to content</a>
    <header class="topbar">
      <a class="brand" href="#/" aria-label="Home: ${esc(app.familyName())}">
        <span class="brand-seal">${icon("sun")}</span>
        <span class="brand-text"><strong>Family Bible Adventure</strong><small id="brand-family">${esc(app.familyName())}</small></span>
      </a>
      <div class="top-stats">
        <span id="offline-pill" class="pill offline" hidden>${icon("offline")} Offline</span>
        <a class="pill streak" href="#/badges" id="streak-pill" aria-label="Streak">${icon("flame")}<b>0</b></a>
        <a class="pill stars" href="#/journey" id="star-pill" aria-label="Stars">${icon("star")}<b>0</b></a>
        <button class="icon-btn" id="sound-btn" type="button" aria-label="Sound on" aria-pressed="true">${icon("speaker")}</button>
        <a class="icon-btn" href="#/settings" aria-label="Settings">${icon("gear")}</a>
      </div>
    </header>
    <main id="view" class="view" tabindex="-1"></main>
    <nav class="tabbar" aria-label="Main">
      ${TABS.map(t => `<a class="tab" href="${t.href}" data-tab="${t.id}">${icon(t.icon)}<span>${t.label}</span></a>`).join("")}
    </nav>`;
  $("#sound-btn").addEventListener("click", () => {
    const on = !(app.settings.sfx || app.settings.music);
    app.store.update("household", h => ({ ...h, settings: { ...h.settings, sfx: on, music: on } }));
    audio.unlock(); applySound(); if (on) audio.tap();
    updateHeader(); toast(on ? "Sound on" : "Sound off");
  });
  const online = () => { $("#offline-pill").hidden = navigator.onLine; };
  addEventListener("online", online); addEventListener("offline", online); online();
  updateHeader();
  if (!location.hash || location.hash === "#") location.hash = "#/";
  route();
  registerSW();
}

export function updateHeader() {
  if (!$(".topbar")) return;
  const count = app.completed().size, st = app.streaks();
  $("#star-pill b").textContent = count;
  $("#star-pill").setAttribute("aria-label", `${count} stars: days completed`);
  $("#streak-pill b").textContent = st.current;
  $("#streak-pill").setAttribute("aria-label", `${st.current} day streak`);
  $("#streak-pill").classList.toggle("lit", st.current > 0);
  $("#brand-family").textContent = app.familyName();
  const on = app.settings.sfx || app.settings.music;
  const sb = $("#sound-btn");
  sb.innerHTML = icon(on ? "speaker" : "mute"); sb.setAttribute("aria-pressed", String(on)); sb.setAttribute("aria-label", on ? "Sound on" : "Sound off");
  sky.setDawn(count / 365);
}

// ---------------- router ----------------
let current = null;
function parse() {
  const h = (location.hash || "#/").replace(/^#\/?/, "");
  const [path, query = ""] = h.split("?");
  const parts = path.split("/").filter(Boolean);
  return { name: parts[0] || "home", args: parts.slice(1), query: new URLSearchParams(query) };
}
export function go(hash) { if (location.hash === hash) route(true); else location.hash = hash; }

function route(force = false) {
  if (document.body.dataset.screen !== "app") return;
  const r = parse();
  const view = views[r.name] || views.home;
  const key = r.name + "/" + r.args.join("/") + "?" + r.query;
  if (!force && current?.key === key) return;
  current?.view.unmount?.();
  const old = $("#view");
  const fresh = old.cloneNode(false);
  fresh.className = `view view-${r.name}`;
  old.replaceWith(fresh);
  document.body.dataset.view = r.name;
  $$(".tab").forEach(t => { const on = t.dataset.tab === (view.tab || r.name); t.classList.toggle("active", on); on ? t.setAttribute("aria-current", "page") : t.removeAttribute("aria-current"); });
  current = { key, view };
  fresh.innerHTML = view.render(r);
  view.mount?.(fresh, r);
  document.title = `${view.title?.(r) || "Home"} · 365-Day Family Bible Adventure`;
  if (!force) { scrollTo({ top: 0, behavior: "instant" }); fresh.focus({ preventScroll: true }); announce(document.title); }
  audio.music(view.music || "home");
}
addEventListener("hashchange", () => route());

// ---------------- PWA ----------------
let installEvent = null;
addEventListener("beforeinstallprompt", e => { e.preventDefault(); installEvent = e; });
export const install = {
  get available() { return !!installEvent; },
  async prompt() { if (!installEvent) return false; installEvent.prompt(); const r = await installEvent.userChoice; installEvent = null; return r.outcome === "accepted"; },
  get isStandalone() { return matchMedia("(display-mode: standalone)").matches || navigator.standalone === true; },
  get isIOS() { return /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1); },
  version: VERSION
};
function registerSW() {
  if (!("serviceWorker" in navigator) || location.protocol === "file:") return;
  navigator.serviceWorker.register("sw.js").then(reg => {
    reg.addEventListener("updatefound", () => {
      const w = reg.installing;
      w?.addEventListener("statechange", () => {
        if (w.state === "installed" && navigator.serviceWorker.controller) toast("A fresh update is ready. It will load next time you open the app.", { ms: 5000 });
      });
    });
  }).catch(() => {});
}

export { uid };
boot();
