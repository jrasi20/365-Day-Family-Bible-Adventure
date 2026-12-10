// contentRepository: loads and validates the canonical year plan (data/year-plan.json + data/weeks.json).
// It never stores progress and never renders. Every day the app shows comes from these records,
// so printed Day N and interactive Day N cannot drift apart.

export const TOTAL_DAYS = 365;
export const STANDARD_WEEKS = 52;
export const FINALE_WEEK = 53;
export const REQUIRED_FIELDS = ["day", "week", "title", "scripture", "theme", "discover", "do", "pray", "familyPrompt"];

// The four realms of the year (docs/CONTENT_ARCHITECTURE.md). Day ranges come from week numbers, not typed day lists.
export const REALMS = [
  { id: 1, name: "Beginnings & Promise", short: "Beginnings", weeks: [1, 13], tagline: "Creation, covenant, rescue and a shepherd boy" },
  { id: 2, name: "Kingdom & Prophets", short: "Kingdom", weeks: [14, 26], tagline: "Kings, wisdom, exile and hope" },
  { id: 3, name: "Jesus Comes Near", short: "Jesus", weeks: [27, 39], tagline: "The King arrives, the cross, the empty tomb" },
  { id: 4, name: "Church & New Creation", short: "New Creation", weeks: [40, 53], tagline: "The Spirit, the mission and the hope ahead" }
];

const OT_BOOKS = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings",
  "1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalm","Psalms","Proverbs","Ecclesiastes","Song of Songs","Song of Solomon",
  "Isaiah","Jeremiah","Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk","Zephaniah",
  "Haggai","Zechariah","Malachi"];

/** "1 Samuel 17:1-50" -> "1 Samuel" */
export function bookOf(reference) {
  const m = String(reference || "").trim().match(/^((?:[1-3] )?[A-Za-z]+(?: (?:of )?[A-Z][a-z]+)*)/);
  return m ? m[1] : "";
}
export function testamentOf(reference) {
  return OT_BOOKS.includes(bookOf(reference)) ? "OT" : "NT";
}

/** Returns a list of problems (empty = valid). Mirrors scripts/validate_year_plan.py's structural rules. */
export function validateRecords(records) {
  const problems = [];
  if (!Array.isArray(records)) return ["Content is not a list of days."];
  if (records.length !== TOTAL_DAYS) problems.push(`Expected ${TOTAL_DAYS} days, found ${records.length}.`);
  const seen = new Set();
  records.forEach((r, i) => {
    if (!r || typeof r !== "object") { problems.push(`Record ${i + 1} is not an object.`); return; }
    if (r.day !== i + 1) problems.push(`Record ${i + 1} has day ${r.day}.`);
    if (seen.has(r.day)) problems.push(`Day ${r.day} is duplicated.`);
    seen.add(r.day);
    for (const f of REQUIRED_FIELDS) {
      const v = r[f];
      if (v === undefined || v === null || (typeof v === "string" && !v.trim())) problems.push(`Day ${r.day ?? i + 1} is missing ${f}.`);
    }
    if (!Number.isInteger(r.week) || r.week < 1 || r.week > FINALE_WEEK) problems.push(`Day ${r.day} has an invalid week.`);
  });
  return problems;
}

export function buildIndex(records, weekMeta = []) {
  const days = new Map(records.map(r => [r.day, Object.freeze({ ...r, testament: testamentOf(r.scripture) })]));
  const weeks = new Map();
  for (const d of days.values()) {
    if (!weeks.has(d.week)) weeks.set(d.week, { week: d.week, theme: d.theme, truth: "", days: [] });
    weeks.get(d.week).days.push(d.day);
  }
  for (const w of weekMeta || []) if (weeks.has(w.week) && w.truth) weeks.get(w.week).truth = w.truth;
  for (const w of weeks.values()) {
    w.days.sort((a, b) => a - b);
    w.first = w.days[0]; w.last = w.days[w.days.length - 1];
    w.finale = w.week === FINALE_WEEK;
    w.realm = realmOfWeek(w.week).id;
    Object.freeze(w.days); Object.freeze(w);
  }
  return { days, weeks };
}

export function realmOfWeek(week) {
  return REALMS.find(r => week >= r.weeks[0] && week <= r.weeks[1]) || REALMS[REALMS.length - 1];
}

/** The repository object the rest of the app talks to. */
export function createRepository(records, weekMeta) {
  const { days, weeks } = buildIndex(records, weekMeta);
  const repo = {
    total: days.size,
    getDay: n => days.get(Number(n)) || null,
    getWeek: n => weeks.get(Number(n)) || null,
    weeks: () => [...weeks.values()],
    allDays: () => [...days.values()],
    realmOf: dayNumber => realmOfWeek(days.get(dayNumber)?.week || 1),
    weeksInRealm: realmId => [...weeks.values()].filter(w => w.realm === realmId),
    /** next uncompleted day after `from` (wrapping to the earliest unfinished day); null when everything is done */
    getNextDay(from, completed = new Set()) {
      for (let d = from + 1; d <= days.size; d++) if (!completed.has(d)) return d;
      for (let d = 1; d <= from && d <= days.size; d++) if (!completed.has(d)) return d;
      return null;
    },
    getProgressMetadata(completed = new Set()) {
      const done = [...completed].filter(d => days.has(d));
      const weeksComplete = [...weeks.values()].filter(w => w.days.every(d => completed.has(d))).map(w => w.week);
      const ot = done.filter(d => days.get(d).testament === "OT").length;
      return {
        completed: done.length,
        total: days.size,
        percent: Math.round((done.length / days.size) * 1000) / 10,
        weeksComplete,
        realmsComplete: REALMS.filter(r => repo.weeksInRealm(r.id).every(w => weeksComplete.includes(w.week))).map(r => r.id),
        otDays: ot,
        ntDays: done.length - ot
      };
    }
  };
  return repo;
}

// ---- loading ----
// Deployed (GitHub Pages) the app sits beside data/; served from the repository it sits in app/.
const CANDIDATES = ["data/", "../data/"];

export class ContentError extends Error {}

export async function loadContent({ fetchImpl = fetch } = {}) {
  let lastError = null;
  for (const base of CANDIDATES) {
    try {
      const res = await fetchImpl(base + "year-plan.json", { cache: "no-cache" });
      if (!res.ok) { lastError = new ContentError(`HTTP ${res.status}`); continue; }
      const records = await res.json();
      const problems = validateRecords(records);
      if (problems.length) throw new ContentError("The reading plan did not pass its checks: " + problems.slice(0, 3).join(" "));
      let weekMeta = [];
      try {
        const w = await fetchImpl(base + "weeks.json", { cache: "no-cache" });
        if (w.ok) weekMeta = await w.json();
      } catch { /* weekly truths are optional extras */ }
      return createRepository(records, weekMeta);
    } catch (e) {
      lastError = e;
      if (e instanceof ContentError && !/HTTP/.test(e.message)) throw e;
    }
  }
  throw new ContentError("We couldn't load the reading plan. Check your connection and try again." + (lastError ? ` (${lastError.message})` : ""));
}
