// backupService: versioned JSON export, validation, preview and merge/replace restore.
// The access code (and its fingerprint) is never part of a backup.

import { COLLECTIONS, SCHEMA_VERSION, migrate } from "./storage.js?v=1";

export const BACKUP_FORMAT = "family-bible-adventure-365-backup";

export function buildBackup(state, now = new Date()) {
  const data = {};
  for (const c of COLLECTIONS) data[c] = structuredClone(state[c]);
  return { format: BACKUP_FORMAT, schema: SCHEMA_VERSION, exportedAt: now.toISOString(), app: "365-Day Family Bible Adventure", data };
}

export function backupFileName(state, now = new Date()) {
  const fam = (state.household.familyName || "family").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "family";
  return `bible-adventure-${fam}-${now.toISOString().slice(0, 10)}.json`;
}

/** Validate an already-parsed object. Returns { ok, error, state, summary }. Never mutates the input. */
export function readBackup(obj) {
  if (!obj || typeof obj !== "object") return { ok: false, error: "This file isn't a Bible Adventure backup." };
  if (obj.format !== BACKUP_FORMAT) return { ok: false, error: "This file isn't a Bible Adventure backup." };
  if (!Number.isInteger(obj.schema) || obj.schema < 0) return { ok: false, error: "The backup's version is missing or damaged." };
  if (obj.schema > SCHEMA_VERSION) return { ok: false, error: "This backup came from a newer version of the app. Refresh the app, then try again." };
  const d = obj.data;
  if (!d || typeof d !== "object") return { ok: false, error: "The backup has no saved data inside." };
  const comp = d.progress?.completions;
  if (comp && (typeof comp !== "object" || Object.keys(comp).some(k => !(Number(k) >= 1 && Number(k) <= 365)))) return { ok: false, error: "The backup's progress list is damaged." };
  if (d.journal && !Array.isArray(d.journal)) return { ok: false, error: "The backup's journal is damaged." };
  if (d.prayers && !Array.isArray(d.prayers)) return { ok: false, error: "The backup's prayer list is damaged." };
  let state;
  try { state = migrate(structuredClone({ ...d, meta: { ...(d.meta || {}), schema: obj.schema } })); }
  catch (e) { return { ok: false, error: e.message }; }
  return { ok: true, state, summary: summarize(state, obj.exportedAt) };
}

export function summarize(state, exportedAt = "") {
  return {
    familyName: state.household.familyName || "(no family name)",
    exportedAt,
    days: Object.keys(state.progress.completions).length,
    members: state.household.members.length,
    journal: state.journal.length,
    prayers: state.prayers.length,
    huddles: Object.values(state.huddles).filter(h => h?.completedAt).length,
    badges: Object.keys(state.badges).length
  };
}

const newer = (a, b) => (String(a?.updatedAt || "") >= String(b?.updatedAt || "") ? a : b);
function mergeById(a = [], b = []) {
  const m = new Map(a.map(x => [x.id, x]));
  for (const x of b) m.set(x.id, m.has(x.id) ? newer(m.get(x.id), x) : x);
  return [...m.values()];
}
function mergeMap(a = {}, b = {}) {
  const out = { ...a };
  for (const [k, v] of Object.entries(b)) out[k] = out[k] ? newer(out[k], v) : v;
  return out;
}

/** Merge keeps everything from both: union of completed days (earliest date wins), newest copy of each entry. */
export function mergeStates(current, incoming) {
  const completions = { ...current.progress.completions };
  for (const [day, c] of Object.entries(incoming.progress.completions)) {
    const mine = completions[day];
    completions[day] = !mine ? c : {
      ...(String(mine.date) <= String(c.date) ? mine : c),
      members: [...new Set([...(mine.members || []), ...(c.members || [])])]
    };
  }
  const members = mergeById(current.household.members, incoming.household.members);
  const badges = { ...incoming.badges, ...current.badges };
  return migrate({
    ...current,
    household: { ...current.household, familyName: current.household.familyName || incoming.household.familyName, members },
    progress: { ...current.progress, completions, currentDay: Math.max(current.progress.currentDay || 1, incoming.progress.currentDay || 1) },
    badges,
    huddles: mergeMap(current.huddles, incoming.huddles),
    notes: mergeMap(current.notes, incoming.notes),
    journal: mergeById(current.journal, incoming.journal),
    prayers: mergeById(current.prayers, incoming.prayers)
  });
}
