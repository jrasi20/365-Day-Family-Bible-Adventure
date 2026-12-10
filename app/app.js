"use strict";

const ACCESS_CODE = "ADVENTURE-365";
const STORAGE_KEY = "familyBibleAdventure365.v1";

// Seven-day fallback for direct file previews or temporary network failures.
const SAMPLE_DAYS = [
  { day: 1, week: 1, title: "God Creates", scripture: "Genesis 1:1–31", theme: "God made a good world and made people in His image.", read: "Read Genesis 1 together. Notice the repeated words and everything God calls good.", discover: "Creation shows God’s power, order and generosity. Every person carries special dignity because people are made in God’s image.", do: "Choose one created thing outside. Draw it or describe three details you might normally miss.", pray: "Creator God, thank You for making a beautiful world. Help us care for it and treat every person with dignity." },
  { day: 2, week: 1, title: "The Fall and the Promise", scripture: "Genesis 3:1–24", theme: "Sin breaks trust, but God begins His rescue plan.", read: "Read Genesis 3. Listen for the choices people make and how God responds.", discover: "Hiding cannot repair what sin breaks. God seeks people, tells the truth and gives hope even while consequences remain.", do: "Practice a family apology: name what happened, take responsibility and ask how you can make it right.", pray: "Merciful God, thank You for seeking us. Help us tell the truth, receive forgiveness and choose what is right." },
  { day: 3, week: 1, title: "Noah Trusts God", scripture: "Genesis 6:9–22; 8:20–22", theme: "Faithfulness means obeying God even when the work is long.", read: "Read about Noah’s calling and his worship after the flood. What actions show trust?", discover: "Noah’s obedience was not one dramatic moment. It was steady faithfulness through a long assignment.", do: "Finish one small task your family has been postponing. Encourage one another while you work.", pray: "Faithful God, give us patient courage to obey You in small steps and long assignments." },
  { day: 4, week: 1, title: "God Calls Abraham", scripture: "Genesis 12:1–9", theme: "God invites ordinary people into His bigger story.", read: "Read Genesis 12:1–9. Find God’s invitation, Abraham’s response and God’s promises.", discover: "Abraham did not receive every detail before he began. Trust often starts with the next faithful step.", do: "Make a family ‘next step’ card. Write one loving action you can take today.", pray: "Guiding God, help us listen and take the next faithful step, even when we cannot see the whole path." },
  { day: 5, week: 1, title: "God Keeps His Promise", scripture: "Genesis 21:1–7", theme: "God remembers His promises, even when waiting feels long.", read: "Read the story of Isaac’s birth. Imagine how Abraham and Sarah felt after years of waiting.", discover: "Waiting can make a promise feel impossible. God’s timing formed a story their family would remember for generations.", do: "Create a promise jar. Add a Scripture promise or one example of God’s past faithfulness.", pray: "Promise-keeping God, help us trust Your character while we wait. Keep hope alive in our family." },
  { day: 6, week: 1, title: "Joseph Forgives", scripture: "Genesis 45:1–15", theme: "God can bring healing through courageous forgiveness.", read: "Read Joseph’s words to his brothers. What could he have done, and what did he choose instead?", discover: "Forgiveness does not pretend harm was good. Joseph named God’s greater work and opened a path toward restored relationship.", do: "Think of one small resentment you can release. Choose a kind action that moves your family toward peace.", pray: "Healing God, soften our hearts. Give us wisdom, healthy boundaries and courage to forgive." },
  { day: 7, week: 1, title: "A Family of Promise", scripture: "Genesis 50:15–21", theme: "God remains at work through imperfect families.", read: "Read Joseph’s final reassurance. Notice the difference between human intentions and God’s purposes.", discover: "The Bible does not hide family pain. It shows that God can redeem what people meant for harm and form a blessing from a broken story.", do: "Hold your first family huddle. Each person shares one discovery and one hope for the next week.", pray: "Redeeming God, work through our imperfect family. Make us people who bring life, courage and blessing." }
];

let DAYS = SAMPLE_DAYS;

const STEP_ORDER = ["read", "discover", "do", "pray"];
const STEP_META = {
  read: { icon: "📖", title: "Read together" },
  discover: { icon: "🔎", title: "Discover" },
  do: { icon: "✨", title: "Do it together" },
  pray: { icon: "🙏", title: "Pray together" }
};

const BADGES = [
  { key: "first", icon: "★", title: "First Step", description: "Complete your first adventure", threshold: 1 },
  { key: "week", icon: "7", title: "Week Together", description: "Complete seven days", threshold: 7 },
  { key: "month", icon: "30", title: "Faithful Month", description: "Complete thirty days", threshold: 30 },
  { key: "quarter", icon: "90", title: "Deep Roots", description: "Complete ninety days", threshold: 90 },
  { key: "half", icon: "½", title: "Halfway Joy", description: "Complete 183 days", threshold: 183 },
  { key: "year", icon: "🏆", title: "Year in the Word", description: "Complete all 365 days", threshold: 365 }
];

const DEFAULT_STATE = {
  familyName: "",
  unlocked: false,
  completedDays: [],
  dayNotes: {},
  currentDay: 1,
  streak: 0,
  lastCompletedDate: null,
  prayers: [],
  soapEntries: [],
  huddles: {},
  reminder: false
};

let state = loadState();
let activeDay = 1;
let activeStep = 0;
let activeHuddleWeek = 1;
let toastTimer;

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

function loadState() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
    return { ...DEFAULT_STATE, ...(saved || {}) };
  } catch {
    return { ...DEFAULT_STATE };
  }
}

function saveState() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
}

function todayKey() {
  return new Date().toISOString().slice(0, 10);
}

function getDay(dayNumber) {
  return DAYS.find(item => item.day === dayNumber) || DAYS[0];
}

async function loadProductionDays() {
  const candidates = ["data/year-plan.json", "../data/year-plan.json"];
  for (const path of candidates) {
    try {
      const response = await fetch(path, { cache: "no-store" });
      if (!response.ok) continue;
      const records = await response.json();
      if (!Array.isArray(records) || records.length !== 365) continue;
      DAYS = records.map(record => ({
        ...record,
        read: `Read ${record.scripture} together. ${record.familyPrompt}`
      }));
      return;
    } catch {
      // Try the next deployment-relative path, then retain the safe fallback.
    }
  }
}

function showToast(message) {
  const toast = $("#toast");
  toast.textContent = message;
  toast.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.hidden = true; }, 2600);
}

function showView(name, focus = true) {
  $$(".view").forEach(view => view.classList.toggle("active-view", view.id === `${name}-view`));
  $$(".nav-button").forEach(button => button.classList.toggle("active", button.dataset.view === name));
  $("#mobile-nav").classList.remove("open");
  $("#menu-button").setAttribute("aria-expanded", "false");
  if (name === "dashboard") renderDashboard();
  if (name === "journey") renderJourney();
  if (name === "journal") renderJournal();
  if (name === "badges") renderBadges();
  if (name === "settings") renderSettings();
  if (focus) {
    window.scrollTo({ top: 0, behavior: "smooth" });
    $("#main").focus({ preventScroll: true });
  }
}

function renderAll() {
  $("#family-display").textContent = state.familyName || "Your Family";
  $("#certificate-family").textContent = state.familyName || "Your Family";
  $("#settings-family").value = state.familyName;
  renderDashboard();
  renderJourney();
  renderJournal();
  renderBadges();
}

function renderDashboard() {
  const count = state.completedDays.length;
  const nextDay = Math.min(365, Math.max(1, state.currentDay));
  const day = getDay(nextDay);
  const degrees = Math.min(360, (count / 365) * 360);
  $("#progress-number").textContent = count;
  $("#progress-ring").style.setProperty("--progress", `${degrees}deg`);
  $("#progress-ring").setAttribute("aria-label", `${count} of 365 days complete`);
  $("#today-title").textContent = `Day ${nextDay}: ${day.title}`;
  $("#today-week").textContent = `Week ${day.week}`;
  $("#today-scripture").textContent = day.scripture;
  $("#today-theme").textContent = day.theme;
  $("#huddle-title").textContent = `Week ${day.week} Family Huddle`;
  $("#continue-button").textContent = count ? "Continue the adventure" : "Start today’s adventure";
  $("#star-count").textContent = count;
  $("#streak-count").textContent = state.streak;
  $("#streak-pill").textContent = `🔥 ${state.streak}`;
  $("#prayer-summary").textContent = state.prayers.length
    ? `${state.prayers.length} journal ${state.prayers.length === 1 ? "entry" : "entries"} saved. ${state.prayers.filter(item => item.answered).length} marked answered.`
    : "Add a prayer request and watch how God answers through the year.";
}

function renderJourney() {
  const grid = $("#day-grid");
  grid.innerHTML = "";
  DAYS.forEach(day => {
    const complete = state.completedDays.includes(day.day);
    const button = document.createElement("button");
    button.type = "button";
    button.className = `day-button${complete ? " complete" : ""}${state.currentDay === day.day ? " current" : ""}`;
    button.dataset.day = day.day;
    button.innerHTML = `<strong>Day ${day.day}</strong><span>${escapeHtml(day.title)}</span>${complete ? '<span class="day-check" aria-label="Complete">★</span>' : ""}`;
    button.addEventListener("click", () => openDay(day.day));
    grid.appendChild(button);
  });
  $("#journey-complete").textContent = state.completedDays.length;
}

function openDay(dayNumber) {
  activeDay = dayNumber;
  activeStep = 0;
  const day = getDay(dayNumber);
  $("#daily-week").textContent = `Week ${day.week} • Day ${day.day}`;
  $("#daily-title").textContent = day.title;
  $("#daily-reference").textContent = day.scripture;
  $("#daily-note").value = state.dayNotes[day.day] || "";
  renderDailyStep();
  showView("daily");
}

function renderDailyStep() {
  const day = getDay(activeDay);
  const key = STEP_ORDER[activeStep];
  const meta = STEP_META[key];
  $$(".step-tab").forEach((tab, index) => {
    const selected = index === activeStep;
    tab.classList.toggle("active", selected);
    tab.setAttribute("aria-selected", String(selected));
  });
  $("#step-content").innerHTML = `<div class="step-symbol" aria-hidden="true">${meta.icon}</div><h3>${meta.title}</h3><p>${escapeHtml(day[key])}</p>`;
  $("#previous-step").disabled = activeStep === 0;
  $("#next-step").hidden = activeStep === STEP_ORDER.length - 1;
  $("#complete-day").hidden = activeStep !== STEP_ORDER.length - 1;
  const complete = state.completedDays.includes(activeDay);
  $("#daily-star").textContent = complete ? "★" : "☆";
  $("#daily-star").setAttribute("aria-label", complete ? "Day complete" : "Day not complete");
  $("#complete-day").textContent = complete ? "Day completed ★" : "Complete day ★";
}

function completeDay() {
  const alreadyComplete = state.completedDays.includes(activeDay);
  state.dayNotes[activeDay] = $("#daily-note").value.trim();
  if (!alreadyComplete) {
    state.completedDays.push(activeDay);
    state.completedDays.sort((a, b) => a - b);
    const today = todayKey();
    if (state.lastCompletedDate !== today) state.streak += 1;
    state.lastCompletedDate = today;
    state.currentDay = Math.min(365, activeDay + 1);
    showToast("A new star has been added to your journey!");
  } else {
    showToast("Your family note has been saved.");
  }
  saveState();
  renderAll();
  renderDailyStep();
}

function renderJournal() {
  const prayerList = $("#prayer-list");
  prayerList.innerHTML = state.prayers.length ? "" : '<div class="empty-state">No entries yet. Begin with one prayer or praise.</div>';
  [...state.prayers].reverse().forEach(entry => {
    const article = document.createElement("article");
    article.className = "journal-entry";
    article.innerHTML = `<header><strong>${entry.answered ? "Answered prayer" : "Prayer & praise"}</strong><time>${formatDate(entry.date)}</time></header><p>${escapeHtml(entry.text)}</p><button class="text-button" type="button">${entry.answered ? "Marked answered ✓" : "Mark answered"}</button>`;
    article.querySelector("button").addEventListener("click", () => {
      entry.answered = !entry.answered;
      saveState();
      renderJournal();
    });
    prayerList.appendChild(article);
  });

  const soapList = $("#soap-list");
  soapList.innerHTML = state.soapEntries.length ? "" : '<div class="empty-state">No SOAP studies saved yet.</div>';
  [...state.soapEntries].reverse().forEach(entry => {
    const article = document.createElement("article");
    article.className = "journal-entry";
    article.innerHTML = `<header><strong>${escapeHtml(entry.reference)}</strong><time>${formatDate(entry.date)}</time></header><p><b>S:</b> ${escapeHtml(entry.scripture)}</p><p><b>O:</b> ${escapeHtml(entry.observation)}</p><p><b>A:</b> ${escapeHtml(entry.application)}</p><p><b>P:</b> ${escapeHtml(entry.prayer)}</p>`;
    soapList.appendChild(article);
  });
}

function renderBadges() {
  const count = state.completedDays.length;
  const grid = $("#badge-grid");
  grid.innerHTML = "";
  BADGES.forEach(badge => {
    const earned = count >= badge.threshold;
    const card = document.createElement("article");
    card.className = `badge${earned ? "" : " locked"}`;
    card.innerHTML = `<div class="badge-icon">${badge.icon}</div><h3>${badge.title}</h3><p>${earned ? "Earned!" : badge.description}</p>`;
    grid.appendChild(card);
  });
  $("#certificate-family").textContent = state.familyName || "Your Family";
}

function renderSettings() {
  $("#settings-family").value = state.familyName;
  $("#reminder-toggle").checked = state.reminder;
}

function openJournal(tab) {
  showView("journal");
  selectJournalTab(tab);
}

function selectJournalTab(tab) {
  $$(".journal-tab").forEach(button => button.classList.toggle("active", button.dataset.journal === tab));
  $("#prayer-panel").hidden = tab !== "prayer";
  $("#soap-panel").hidden = tab !== "soap";
}

function formatDate(value) {
  return new Intl.DateTimeFormat(undefined, { month: "short", day: "numeric", year: "numeric" }).format(new Date(value));
}

function escapeHtml(value = "") {
  return String(value).replace(/[&<>"]/g, character => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[character]));
}

function wireEvents() {
  $("#access-form").addEventListener("submit", event => {
    event.preventDefault();
    const familyName = $("#family-name").value.trim();
    const accessCode = $("#access-code").value.trim().toUpperCase();
    if (accessCode !== ACCESS_CODE) {
      $("#access-error").textContent = "That code was not recognized. Try ADVENTURE-365 for this demo.";
      $("#access-error").hidden = false;
      return;
    }
    state.familyName = familyName;
    state.unlocked = true;
    saveState();
    startApp();
  });

  $("#menu-button").addEventListener("click", () => {
    const open = $("#mobile-nav").classList.toggle("open");
    $("#menu-button").setAttribute("aria-expanded", String(open));
  });
  $("#home-button").addEventListener("click", () => showView("dashboard"));
  $$("[data-view]").forEach(button => button.addEventListener("click", () => showView(button.dataset.view)));
  $$("[data-open-journal]").forEach(button => button.addEventListener("click", () => openJournal(button.dataset.openJournal)));
  $$(".journal-tab").forEach(button => button.addEventListener("click", () => selectJournalTab(button.dataset.journal)));
  $("#continue-button").addEventListener("click", () => openDay(state.currentDay));
  $("#huddle-button").addEventListener("click", () => {
    activeHuddleWeek = getDay(state.currentDay).week;
    $("#huddle-view-title").textContent = `Week ${activeHuddleWeek} Family Huddle`;
    const huddle = state.huddles[activeHuddleWeek] || {};
    $$('[data-huddle-field]').forEach(field => { field.value = huddle[field.dataset.huddleField] || ""; });
    showView("huddle");
  });
  $("#back-to-journey").addEventListener("click", () => showView("journey"));
  $$(".step-tab").forEach((tab, index) => tab.addEventListener("click", () => { activeStep = index; renderDailyStep(); }));
  $("#previous-step").addEventListener("click", () => { activeStep = Math.max(0, activeStep - 1); renderDailyStep(); });
  $("#next-step").addEventListener("click", () => { activeStep = Math.min(STEP_ORDER.length - 1, activeStep + 1); renderDailyStep(); });
  $("#complete-day").addEventListener("click", completeDay);
  $("#daily-note").addEventListener("change", event => {
    state.dayNotes[activeDay] = event.target.value.trim();
    saveState();
  });

  $("#save-huddle").addEventListener("click", () => {
    const values = {};
    $$('[data-huddle-field]').forEach(field => { values[field.dataset.huddleField] = field.value.trim(); });
    state.huddles[activeHuddleWeek] = values;
    saveState();
    showToast("Family huddle saved!");
  });

  $("#prayer-form").addEventListener("submit", event => {
    event.preventDefault();
    const text = $("#prayer-text").value.trim();
    if (!text) return;
    state.prayers.push({ id: Date.now(), text, date: new Date().toISOString(), answered: false });
    $("#prayer-form").reset();
    saveState();
    renderJournal();
    renderDashboard();
    showToast("Prayer journal entry saved.");
  });

  $("#soap-form").addEventListener("submit", event => {
    event.preventDefault();
    const entry = {
      id: Date.now(),
      date: new Date().toISOString(),
      reference: $("#soap-reference").value.trim(),
      scripture: $("#soap-scripture").value.trim(),
      observation: $("#soap-observation").value.trim(),
      application: $("#soap-application").value.trim(),
      prayer: $("#soap-prayer").value.trim()
    };
    if (!entry.reference) return;
    state.soapEntries.push(entry);
    $("#soap-form").reset();
    saveState();
    renderJournal();
    showToast("SOAP study saved.");
  });

  $("#settings-form").addEventListener("submit", event => {
    event.preventDefault();
    state.familyName = $("#settings-family").value.trim() || "Our Family";
    state.reminder = $("#reminder-toggle").checked;
    saveState();
    renderAll();
    showToast("Settings saved.");
  });

  $("#reset-button").addEventListener("click", () => {
    if (!window.confirm("Reset all saved family progress and journal entries on this device?")) return;
    localStorage.removeItem(STORAGE_KEY);
    state = { ...DEFAULT_STATE, completedDays: [], dayNotes: {}, prayers: [], soapEntries: [], huddles: {} };
    location.reload();
  });
}

function startApp() {
  $("#welcome").hidden = true;
  $("#app").hidden = false;
  renderAll();
  showView("dashboard", false);
}

async function initialize() {
  await loadProductionDays();
  wireEvents();
  if (state.unlocked) startApp();
}

initialize();
