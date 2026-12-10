// progressStore rules: pure functions over the progress collection. No DOM, no storage.
// Completion is a set of stable day IDs; repeating a day never adds progress.

/** Local calendar date as YYYY-MM-DD (not UTC, so an evening reading counts for today). */
export function localDateKey(d = new Date()) {
  const z = n => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`;
}
export function daysBetween(a, b) {
  const [y1, m1, d1] = a.split("-").map(Number), [y2, m2, d2] = b.split("-").map(Number);
  return Math.round((Date.UTC(y2, m2 - 1, d2) - Date.UTC(y1, m1 - 1, d1)) / 86400000);
}

export function completedSet(progress) {
  return new Set(Object.keys(progress?.completions || {}).map(Number).filter(n => n >= 1 && n <= 365));
}

/**
 * Mark a day complete. Returns { progress, isNew }. Re-completing keeps the original date
 * (so streaks and history stay honest) but may add members who joined this time.
 */
export function markComplete(progress, day, { date = localDateKey(), members = [], next = null } = {}) {
  const completions = { ...progress.completions };
  const existing = completions[day];
  const isNew = !existing;
  completions[day] = existing
    ? { ...existing, members: [...new Set([...(existing.members || []), ...members])] }
    : { date, at: new Date().toISOString(), members: [...new Set(members)] };
  return { progress: { ...progress, completions, currentDay: next ?? progress.currentDay, lastVisit: date }, isNew };
}
export function unmarkComplete(progress, day) {
  const completions = { ...progress.completions };
  delete completions[day];
  return { ...progress, completions };
}

/**
 * Streak = consecutive calendar dates with at least one completed adventure.
 * With grace on, one missed date between two reading dates does not break the streak.
 * A streak is "current" if its last date is today or yesterday (or the day before, with grace).
 */
export function computeStreaks(progress, { grace = false, today = localDateKey() } = {}) {
  const dates = [...new Set(Object.values(progress?.completions || {}).map(c => c.date).filter(Boolean))].sort();
  if (!dates.length) return { current: 0, longest: 0, lastDate: "" };
  const maxGap = grace ? 2 : 1;
  let longest = 1, run = 1;
  for (let i = 1; i < dates.length; i++) {
    const gap = daysBetween(dates[i - 1], dates[i]);
    run = gap <= maxGap ? run + 1 : 1;
    longest = Math.max(longest, run);
  }
  const last = dates[dates.length - 1];
  const sinceLast = daysBetween(last, today);
  const current = sinceLast <= maxGap ? run : 0;
  return { current, longest, lastDate: last };
}

/** Days completed per week, e.g. for the seven-stone strip. */
export function weekStatus(week, completed) {
  return week.days.map(d => ({ day: d, done: completed.has(d) }));
}

/** Calendar suggestion when the family chose a start date (never used to lock or punish). */
export function plannedDay(startDate, today = localDateKey()) {
  if (!startDate) return null;
  const n = daysBetween(startDate, today) + 1;
  if (n < 1) return { day: 0, startsIn: 1 - n };
  return { day: Math.min(365, n), startsIn: 0 };
}

/** Returns a grace-oriented message key for the dashboard. */
export function welcomeMood(progress, today = localDateKey()) {
  const last = progress?.lastVisit;
  const count = Object.keys(progress?.completions || {}).length;
  if (!count) return "first";
  if (!last) return "back";
  const gap = daysBetween(last, today);
  if (gap <= 0) return "today";
  if (gap === 1) return "yesterday";
  return gap > 6 ? "longaway" : "back";
}
