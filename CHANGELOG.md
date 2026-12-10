# Changelog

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
