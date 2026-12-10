// Versioned on-device storage. One adapter interface ({get, set, del, keys}) so a future encrypted
// cloud adapter can replace it. IndexedDB is the primary store (journal-scale data); localStorage
// is the fallback (e.g. some private-browsing modes); memory is the last resort so the app still runs.
// Nothing here ever leaves the device.

export const SCHEMA_VERSION = 1;
const DB_NAME = "family-bible-adventure-365";
const STORE = "kv";
const PREFIX = "fba365:";
const LEGACY_KEY = "familyBibleAdventure365.v1";   // Codex prototype (localStorage)

export const COLLECTIONS = ["meta", "household", "progress", "badges", "huddles", "notes", "journal", "prayers"];

export function emptyState() {
  return {
    meta: { schema: SCHEMA_VERSION, createdAt: new Date().toISOString() },
    household: {
      id: "", familyName: "", startDate: "", onboarded: false,
      members: [],
      settings: { music: true, sfx: true, readAloud: true, lockFuture: false, streakGrace: true, motion: "system", textSize: "normal", privacy: false }
    },
    progress: { completions: {}, currentDay: 1, lastVisit: "", steps: {} },
    badges: {},
    huddles: {},
    notes: {},
    journal: [],
    prayers: []
  };
}

// ---------- adapters ----------
function idbAdapter() {
  return new Promise((resolve, reject) => {
    if (!("indexedDB" in self)) return reject(new Error("no indexedDB"));
    const open = indexedDB.open(DB_NAME, 1);
    open.onupgradeneeded = () => open.result.createObjectStore(STORE);
    open.onerror = () => reject(open.error);
    open.onsuccess = () => {
      const db = open.result;
      const tx = (mode, fn) => new Promise((res, rej) => {
        const t = db.transaction(STORE, mode), s = t.objectStore(STORE);
        const req = fn(s);
        t.oncomplete = () => res(req?.result);
        t.onerror = () => rej(t.error);
        t.onabort = () => rej(t.error);
      });
      resolve({
        kind: "indexeddb",
        get: k => tx("readonly", s => s.get(k)),
        set: (k, v) => tx("readwrite", s => s.put(v, k)),
        del: k => tx("readwrite", s => s.delete(k)),
        keys: () => tx("readonly", s => s.getAllKeys())
      });
    };
  });
}
function localAdapter() {
  localStorage.setItem(PREFIX + "probe", "1"); localStorage.removeItem(PREFIX + "probe");
  return {
    kind: "localstorage",
    get: async k => { const v = localStorage.getItem(PREFIX + k); return v == null ? undefined : JSON.parse(v); },
    set: async (k, v) => localStorage.setItem(PREFIX + k, JSON.stringify(v)),
    del: async k => localStorage.removeItem(PREFIX + k),
    keys: async () => Object.keys(localStorage).filter(k => k.startsWith(PREFIX)).map(k => k.slice(PREFIX.length))
  };
}
export function memoryAdapter(seed = {}) {
  const m = new Map(Object.entries(seed));
  return {
    kind: "memory",
    get: async k => (m.has(k) ? structuredClone(m.get(k)) : undefined),
    set: async (k, v) => { m.set(k, structuredClone(v)); },
    del: async k => { m.delete(k); },
    keys: async () => [...m.keys()]
  };
}
export async function openAdapter() {
  try { const a = await idbAdapter(); await a.get("meta"); return a; } catch { /* fall through */ }
  try { return localAdapter(); } catch { /* fall through */ }
  return memoryAdapter();
}

// ---------- migrations ----------
/** Bring any stored/backup state up to SCHEMA_VERSION. Unknown future versions are refused, never guessed. */
export function migrate(state) {
  const base = emptyState();
  const v = state?.meta?.schema ?? 0;
  if (v > SCHEMA_VERSION) throw new Error(`This data was made by a newer version (schema ${v}). Update the app first.`);
  const out = {};
  for (const c of COLLECTIONS) out[c] = state?.[c] ?? base[c];
  out.household = { ...base.household, ...out.household, settings: { ...base.household.settings, ...(out.household?.settings || {}) } };
  out.household.members = Array.isArray(out.household.members) ? out.household.members : [];
  out.progress = { ...base.progress, ...out.progress };
  if (!Array.isArray(out.journal)) out.journal = [];
  if (!Array.isArray(out.prayers)) out.prayers = [];
  out.meta = { ...base.meta, ...out.meta, schema: SCHEMA_VERSION };
  return out;
}

/** Codex prototype stored everything in one localStorage blob; convert it once. */
export function fromLegacy(old) {
  const s = emptyState();
  if (!old || typeof old !== "object") return s;
  s.household.familyName = old.familyName || "";
  s.household.onboarded = !!old.familyName;
  const date = (old.lastCompletedDate || new Date().toISOString()).slice(0, 10);
  for (const d of old.completedDays || []) s.progress.completions[d] = { date, at: date + "T12:00:00.000Z", members: [] };
  s.progress.currentDay = old.currentDay || 1;
  for (const [day, text] of Object.entries(old.dayNotes || {})) if (text) s.notes[day] = { text, updatedAt: new Date().toISOString() };
  s.prayers = (old.prayers || []).map(p => ({ id: p.id || uid(), title: p.text || "", details: "", added: (p.createdAt || date).slice(0, 10),
    tag: "", status: p.answered ? "answered" : "praying", answeredDate: p.answered ? date : "", praise: "", updatedAt: new Date().toISOString() }));
  s.journal = (old.soapEntries || []).map(e => ({ id: e.id || uid(), day: null, date: (e.createdAt || date).slice(0, 10), scripture: e.reference || "",
    scriptureNote: e.scripture || "", observation: e.observation || "", application: e.application || "", prayer: e.prayer || "",
    insight: "", member: "", tags: [], favorite: false, createdAt: e.createdAt || new Date().toISOString(), updatedAt: new Date().toISOString() }));
  for (const [week, h] of Object.entries(old.huddles || {})) s.huddles[week] = { ...h, updatedAt: new Date().toISOString() };
  return s;
}

export function uid() {
  const b = new Uint8Array(8); crypto.getRandomValues(b);
  return [...b].map(x => x.toString(16).padStart(2, "0")).join("");
}

// ---------- the store ----------
/** Holds state in memory, writes changed collections in the background, tells subscribers. */
export async function createStore(adapter) {
  adapter = adapter || await openAdapter();
  let raw = {};
  for (const c of COLLECTIONS) { const v = await adapter.get(c); if (v !== undefined) raw[c] = v; }
  if (!raw.meta) {
    try {
      const legacy = typeof localStorage !== "undefined" && localStorage.getItem(LEGACY_KEY);
      if (legacy) raw = fromLegacy(JSON.parse(legacy));
    } catch { /* ignore a broken prototype blob */ }
  }
  let state = migrate(raw.meta ? raw : (Object.keys(raw).length ? raw : emptyState()));
  if (!state.household.id) state.household.id = uid();
  const dirty = new Set(COLLECTIONS);
  const subs = new Set();
  let timer = null, saving = Promise.resolve(), lastError = null;

  async function flush() {
    clearTimeout(timer); timer = null;
    const list = [...dirty]; dirty.clear();
    saving = saving.then(async () => {
      for (const c of list) {
        try { await adapter.set(c, state[c]); lastError = null; }
        catch (e) { lastError = e; dirty.add(c); }
      }
    });
    return saving;
  }
  const schedule = () => { if (!timer) timer = setTimeout(flush, 250); };
  addEventListener?.("pagehide", () => { flush(); });

  const store = {
    kind: adapter.kind,
    get state() { return state; },
    get lastError() { return lastError; },
    /** mutate one or more collections: store.update("progress", p => {...}) */
    update(collection, fn) {
      const r = fn(state[collection]);
      if (r !== undefined) state[collection] = r;
      dirty.add(collection); schedule();
      subs.forEach(s => s(collection));
      return state[collection];
    },
    replaceAll(next) {
      state = migrate(next);
      COLLECTIONS.forEach(c => dirty.add(c));
      subs.forEach(s => s("*"));
      return flush();
    },
    async reset({ keepJournals = true } = {}) {
      const fresh = emptyState();
      if (keepJournals) { fresh.journal = state.journal; fresh.prayers = state.prayers; fresh.notes = state.notes; fresh.household = state.household; }
      return store.replaceAll(fresh);
    },
    async eraseEverything() {
      for (const c of COLLECTIONS) await adapter.del(c);
      try { localStorage.removeItem(LEGACY_KEY); } catch {}
      state = emptyState(); state.household.id = uid();
      subs.forEach(s => s("*"));
    },
    subscribe(fn) { subs.add(fn); return () => subs.delete(fn); },
    flush
  };
  if (raw.meta === undefined) flush();   // persist the migrated/new state straight away
  return store;
}
