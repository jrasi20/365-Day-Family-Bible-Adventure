// badgeEngine: deterministic. Given the same state it always returns the same badges.
// Badges reward consistency and participation, never competition between family members.

export const BADGES = [
  { key: "first-step", title: "First Step", desc: "Complete Day 1", icon: "footstep", tier: "bronze",
    test: c => c.completed.has(1) },
  { key: "one-week", title: "One Week Together", desc: "Complete all seven days of Week 1", icon: "seven", tier: "bronze",
    test: c => c.weeksComplete.includes(1) },
  { key: "huddle-hero", title: "Huddle Hero", desc: "Finish a weekly family huddle", icon: "campfire", tier: "bronze",
    test: c => c.huddlesDone >= 1 },
  { key: "prayer-partner", title: "Prayer Partner", desc: "Record your first prayer", icon: "hands", tier: "bronze",
    test: c => c.prayers >= 1 },
  { key: "soap-explorer", title: "SOAP Explorer", desc: "Write your first SOAP journal entry", icon: "scroll", tier: "bronze",
    test: c => c.soap >= 1 },
  { key: "quiz-explorer", title: "Quiz Explorer", desc: "Play your first weekly family quiz", icon: "quiz", tier: "bronze",
    test: c => c.quizzesDone >= 1 },
  { key: "steady-steps", title: "Steady Steps", desc: "Reach a seven-day streak", icon: "flame", tier: "silver",
    test: c => c.longestStreak >= 7 },
  { key: "answered", title: "God Answers", desc: "Celebrate an answered prayer", icon: "sunrise", tier: "silver",
    test: c => c.answered >= 1 },
  { key: "faithful-month", title: "Faithful Month", desc: "Complete 30 days", icon: "moon", tier: "silver",
    test: c => c.count >= 30 },
  { key: "card-collector", title: "Card Collector", desc: "Collect ten weekly Scripture cards", icon: "card", tier: "silver",
    test: c => c.cards >= 10 },
  { key: "quarter-journey", title: "Quarter Journey", desc: "Complete 90 days", icon: "compass", tier: "gold",
    test: c => c.count >= 90 },
  { key: "ot-explorer", title: "Old Testament Explorer", desc: "Complete 120 Old Testament adventures", icon: "tablets", tier: "gold",
    test: c => c.otDays >= 120 },
  { key: "halfway", title: "Halfway Celebration", desc: "Complete Day 183", icon: "mountain", tier: "gold",
    test: c => c.completed.has(183) },
  { key: "nt-explorer", title: "New Testament Explorer", desc: "Complete 120 New Testament adventures", icon: "dove", tier: "gold",
    test: c => c.ntDays >= 120 },
  { key: "year-of-faith", title: "Year of Faith", desc: "Complete all 365 days", icon: "crown", tier: "radiant",
    test: c => c.count >= 365 }
];

/** Build the evaluation context from plain data. */
export function badgeContext({ completed, meta, huddles = {}, prayers = [], journal = [], longestStreak = 0, quizzesDone = 0, cards = 0 }) {
  return {
    completed,
    count: completed.size,
    weeksComplete: meta.weeksComplete,
    otDays: meta.otDays,
    ntDays: meta.ntDays,
    huddlesDone: Object.values(huddles).filter(h => h && h.completedAt).length,
    prayers: prayers.length,
    answered: prayers.filter(p => p.status === "answered").length,
    soap: journal.filter(j => (j.observation || j.application || j.prayer || j.scriptureNote || "").trim()).length,
    longestStreak,
    quizzesDone,
    cards
  };
}

/** Badges whose test passes. Earned badges are never taken away, even if a day is un-marked later. */
export function evaluate(ctx, earned = {}) {
  const now = new Date().toISOString();
  const fresh = [];
  const next = { ...earned };
  for (const b of BADGES) {
    if (!next[b.key] && b.test(ctx)) { next[b.key] = now; fresh.push(b); }
  }
  return { earned: next, fresh };
}

/** The next badge to aim for, with a 0..1 progress hint where one makes sense. */
export function nextGoal(ctx, earned = {}) {
  const goals = [
    ["first-step", () => (ctx.completed.has(1) ? 1 : 0)],
    ["one-week", () => [1, 2, 3, 4, 5, 6, 7].filter(d => ctx.completed.has(d)).length / 7],
    ["steady-steps", () => Math.min(1, ctx.longestStreak / 7)],
    ["faithful-month", () => ctx.count / 30],
    ["quarter-journey", () => ctx.count / 90],
    ["ot-explorer", () => ctx.otDays / 120],
    ["halfway", () => (ctx.completed.has(183) ? 1 : ctx.count / 183)],
    ["nt-explorer", () => ctx.ntDays / 120],
    ["year-of-faith", () => ctx.count / 365]
  ];
  for (const [key, fn] of goals) {
    if (!earned[key]) return { badge: BADGES.find(b => b.key === key), progress: Math.max(0, Math.min(1, fn())) };
  }
  return null;
}
