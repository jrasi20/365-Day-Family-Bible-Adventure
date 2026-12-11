// Shared application context: one place that joins content (repo), saved data (store) and the rules.
// Views read through these helpers instead of poking at storage directly.

import { completedSet, computeStreaks, localDateKey, markComplete } from "./progress.js?v=2";
import { badgeContext, evaluate, nextGoal } from "./badges.js?v=2";

import { emptyQuizRepo, cardsEarned } from "./quiz.js?v=2";

export const app = {
  repo: null,
  quizzes: emptyQuizRepo,
  store: null,
  get S() { return this.store.state; },
  get settings() { return this.store.state.household.settings; },
  completed() { return completedSet(this.S.progress); },
  meta() { return this.repo.getProgressMetadata(this.completed()); },
  streaks() { return computeStreaks(this.S.progress, { grace: this.settings.streakGrace }); },
  badgeCtx() {
    return badgeContext({ completed: this.completed(), meta: this.meta(), huddles: this.S.huddles, prayers: this.S.prayers,
      journal: this.S.journal, longestStreak: this.streaks().longest,
      quizzesDone: Object.values(this.S.huddles).filter(h => h?.quiz?.completedAt).length, cards: cardsEarned(this.S.huddles, this.quizzes).length });
  },
  nextGoal() { return nextGoal(this.badgeCtx(), this.S.badges); },
  /** award any newly earned badges; returns them so the caller can celebrate */
  checkBadges() {
    const { earned, fresh } = evaluate(this.badgeCtx(), this.S.badges);
    if (fresh.length) this.store.update("badges", () => earned);
    return fresh;
  },
  currentDay() {
    const d = Number(this.S.progress.currentDay) || 1;
    return Math.min(365, Math.max(1, d));
  },
  complete(day, members = []) {
    const completed = this.completed();
    completed.add(day);
    const next = this.repo.getNextDay(day, completed) ?? day;
    let isNew = false;
    this.store.update("progress", p => { const r = markComplete(p, day, { members, next, date: localDateKey() }); isNew = r.isNew; return r.progress; });
    return { isNew, next };
  },
  member(id) { return this.S.household.members.find(m => m.id === id); },
  familyName() { return this.S.household.familyName || "Our Family"; },
  // set by main.js
  go: () => {}, refresh: () => {}, celebrate: () => {}
};
