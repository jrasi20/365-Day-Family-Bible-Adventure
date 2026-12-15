# Changelog

## 2026-12-14 · Quizzes and Scripture cards for all 52 weeks (Claude)

- Weeks 24–52 quizzes written against the final print plan: 145 new questions (260 total) and a KJV memory
  verse for every Scripture card. All 52 quizzes are stamped and pass `quizzes.py check --strict`.
- QA now checks that Weeks 40 and 52 open playable quizzes; the card-unlock unit test no longer depends on
  which weeks have quizzes. App cache bumped to v3 so installed copies fetch the new quizzes.

## 2026-12-11 · Weekly quizzes, Scripture cards, glossy dashboard (Claude)

- **Weekly family quiz** (`#/quiz/N`): cooperative, no timer, pass-the-device turns, instant gentle
  explanations, saved best score, never gates progress. 115 questions for curated Weeks 1–23 in `data/quizzes.json`.
- **Alignment guard**: each quiz is fingerprinted to its canonical week (`scripts/quizzes.py`, same FNV-1a hash in
  `app/js/quiz.js`). A changed week hides its quiz until re-reviewed; CI warns, `--strict` is the release gate.
- **Scripture cards** (`#/cards`): one KJV memory-verse card per week, unlocked by finishing that week's quiz or
  huddle. Cards and bookmarks are drawn on demand as PNGs (1080×1350 card, 600×1800 bookmark) with alt text.
- **New badges**: Quiz Explorer, Card Collector (15 total).
- **Dashboard redesign**: cinematic hero portal with Day plate and light sheen, year ring split into the four
  realms, jewel stat gems, glowing week trail (days + quiz + huddle), glossy "this week" board, app-icon tiles.
- Quiz and card checks added to unit tests, Python tests and the Playwright journey; `qa/showcase.py` renders
  full-page review screenshots with realistic progress.

## 2026-12-10 · Interactive companion v1 (Claude)

Continued from Codex's foundation (commits bac3083–6bc49e7). The single-file prototype (`app/app.js`,
`app/styles.css`) was replaced by a modular PWA.

**Content**
- Added `scripts/validate_year_plan.py` (+ 14 unit tests in `tests/`), run by the Pages workflow before every deploy.
- Added `data/weeks.json` (week, theme, weekly truth) exported by `scripts/export_weeks.py` from the same
  `WEEKS` table that generated the plan. Daily records in `data/year-plan.json` are unchanged.

**App**
- Access gate (hash-only code, `?k=` link unlock), 4-step onboarding with optional adventurers and start date,
  "Let there be light" opening cinematic.
- Home: quest card with realm art, progress ring, streak, stars, 7-stone week trail + huddle stone, next badge, quick links.
- Journey map: 4 realms, winding trail of week medallions with day dots, week sheet with all days.
- Daily quest: Read, Discover, Talk, Do, Pray, Star; swipe/arrow keys; Read Aloud; Who-answers-first spinner;
  private family note; quick prayer add; wax-seal completion with flying star, celebration and badge reveals.
- Weekly huddle: favorite story, Story Order Challenge, five reflection prompts, completion celebration.
- Day 365 year-end celebration with year statistics and favorite stories; certificate unlocks at Day 365.
- SOAP journal (autosave, search, filters, export .txt, print), prayer & praise tracker (statuses, answered
  celebrations, privacy blur, print), 13 deterministic badges, family profiles, settings.
- Versioned IndexedDB storage with localStorage/memory fallbacks and migration from the Codex prototype.
- Versioned backup with preview, merge or replace; reset keeps journals; double-confirmed erase.
- PWA manifest, offline service worker, install guidance (iOS and Android).
- Accessibility: landmarks, focus-trapped dialogs, live announcements, 44px targets, reduced motion, text size.
- QA: 43 in-browser unit tests, Playwright family journey (33 checks) and 7-size layout sweep (`qa/run_qa.py`).
