# Claude Handoff - 365-Day Family Bible Adventure

## Purpose of this document

This file gives Claude or another contributor enough context to make useful changes without redefining the product, breaking print/interactive alignment, or duplicating completed work.

Read `INTERACTIVE_PRODUCT_SPEC.md` and `CONTENT_ARCHITECTURE.md` before changing features or content.

## Repository and current baseline

- Public repository: `https://github.com/jrasi20/365-Day-Family-Bible-Adventure`
- Current production baseline is the latest `main`; run `git pull --ff-only` and `git log -1` before branching.
- Default branch: `main`
- Deployment target: GitHub Pages through `.github/workflows/pages.yml`
- Demo access code: `ADVENTURE-365`
- Canonical production content: `data/year-plan.json`

The repository is no longer an empty scaffold. The browser prototype has been manually exercised with the complete 365-day data set, including the Day 365 finale. Do not replace the app wholesale or reintroduce a competing content array.

### Working now

- Buyer-code and family-name onboarding
- Runtime loading and basic validation of all 365 canonical records
- Dashboard with current day, completion count, progress ring and streak
- Full 365-day journey map and day revisiting
- Read, Discover, Do and Pray guided daily flow
- Intentional completion, stars and local progress persistence
- Week-derived family huddle form with saved local responses
- Prayer/praise entry, answered-prayer status and local persistence
- Basic SOAP entry creation and display
- Basic milestone badges and certificate preview
- Responsive navigation and reduced-motion CSS
- GitHub Pages packaging workflow

### Prototype limitations Claude should address

- `SAMPLE_DAYS` remains only as an offline/failure fallback; production normally loads the canonical JSON.
- State is a single localStorage object; journal-scale storage has not moved to IndexedDB.
- SOAP and prayer tools lack full edit, delete, search, filtering and robust validation.
- Badges are count-threshold prototypes without comprehensive tests.
- Huddles use a shared interaction shell and need richer week-specific content.
- Backup/restore, PWA manifest, service worker, offline UI and certificate export are not implemented.
- The access code is a low-security client-side gate and must not be presented as strong account security.
- There is no automated browser test suite yet.

### Print coordination now in the repository

The print edition is actively being produced in `production/`. Approved raster anchors, untouched AI renders, 300-DPI print-safe files and the continuation prompt system are versioned there. Claude should treat `data/year-plan.json` as the alignment contract and must not alter canonical daily content without flagging which print pages require regeneration.

## Current vision

The project is a 365-day family Bible mega bundle with two coordinated products:

1. A premium printable yearlong Bible adventure.
2. A mobile-first interactive companion included with the mega bundle.

The interactive companion is the primary software product. It guides families through the same daily sequence as the print bundle: Read, Discover, Do, Pray, and Mark Complete.

The first release is intentionally not a broad digital planner. A reusable faith planner is a future premium expansion.

### Confirmed print/interactive split

Do not expand the core printable to 700+ pages. The approved strategy is a modular, approximately 190-page print product plus a richer interactive companion:

- Print contains all 365 guided days on 105 grouped reading pages, 52 multipurpose weekly family devotional pages, 12 monthly check-ins and a small reusable bonus pack.
- Each full week uses exactly three core print pages: one weekly family devotional, one grouped page for the first four days and one grouped page for the final three days.
- Grouped pages must never cross weekly boundaries.
- Each weekly page combines the devotional, Big Truth, discussion, activity, mini-huddle, prayer focus and compact SOAP prompt. Do not create a separate printed huddle page for every week.
- The 52 weekly quizzes live primarily in the interactive companion with instant, gentle feedback.
- Prayer/praise and SOAP are ongoing interactive journals with full CRUD, search, filters, backup and export.
- Weekly digital Scripture cards and bookmark rewards may unlock in the app; only a curated sample set belongs in the core print files.
- One printable quiz and prayer/praise sample may be retained to demonstrate the bonus system.
- The product must be delivered in monthly or quarterly files so buyers can print only what they need.

### Parallel-work rule

Interactive engineering does not need to wait for all print artwork. Claude may build the data loader, storage, progress, quiz engine, journal, prayer tracker, accessibility and offline foundation now. The print team remains the editorial owner of daily and weekly content.

- Weeks marked **curated** in `CONTENT_QA_STATUS.md` are safe for finished interactive copy and quiz authoring.
- Weeks not yet curated may be used to test data plumbing and layout only; do not treat their generated prompts as release-ready.
- Claude must not change titles, Scripture references, themes, day numbers or week boundaries without flagging the affected print pages.
- Print production and interactive development should work in different files and merge through the canonical JSON contract.
- Run alignment validation after each curated weekly print batch is committed.

## Product principles

- One canonical content source powers print and interactive outputs.
- A buyer should never encounter a conflicting day number, story, Scripture reference, week boundary, or huddle.
- The app should make family Bible time easier, not add administrative work.
- Missed days receive grace-oriented guidance, not punishment.
- Private prayers and journals stay on the buyer's device unless an adult explicitly exports or enables a future sync feature.
- Children are participants, not account holders or data sources.
- Modern family imagery is required for lifestyle presentation.
- Every feature must work well on a phone.

## Repository map

The expected repository structure is:

```text
365-day-family-bible-adventure/
  app/                         Interactive static/PWA application
    index.html
    styles.css
    app.js
    README.md
  data/
    year-plan.json             Canonical Days 1-365 content source
  docs/
    CONTENT_ARCHITECTURE.md    Year, quarter, week, and content model
    INTERACTIVE_PRODUCT_SPEC.md
    CLAUDE_HANDOFF.md
  print/                       Print-generation source and outputs
  README.md                    Project setup and product overview
```

Do not create a second copy of the 365-day content inside application code. A short embedded sample may exist during initial prototyping, but production must load `data/year-plan.json`.

## Canonical data expectations

Each record in `data/year-plan.json` should include at least:

```json
{
  "day": 1,
  "week": 1,
  "title": "God Creates",
  "scripture": "Genesis 1:1-31",
  "theme": "Creation",
  "discover": "Original concise insight",
  "do": "Practical family response",
  "pray": "Prayer direction",
  "familyPrompt": "Discussion prompt"
}
```

Requirements:

- Exactly 365 records
- Unique sequential `day` values from 1 through 365
- Stable IDs once released
- Scripture references rather than unlicensed translation text
- Original prompts and summaries
- Consistent week assignments
- Age-appropriate activities

## Coding conventions

### General

- Prefer readable, dependency-light code.
- Use UTF-8 files and consistent formatting.
- Keep functions focused and name them by behavior.
- Avoid hidden global state.
- Write comments for decisions and invariants, not obvious syntax.
- Do not commit secrets, buyer access keys, generated credentials, or personal test data.

### HTML

- Use semantic landmarks and heading order.
- Use real buttons for actions and links for navigation.
- Associate every form control with a visible label.
- Keep dialog focus management accessible.

### CSS

- Define design tokens for color, spacing, type, radius, and shadow.
- Use responsive layout rather than device-specific copies.
- Maintain at least 4.5:1 contrast for ordinary text.
- Support `prefers-reduced-motion`.
- Do not use type smaller than 14px for normal interface labels or 16px for body text.

### JavaScript

- Separate content loading, storage, business rules, and rendering.
- Use stable day IDs rather than array positions.
- Validate imported content and backups before use.
- Store journal-scale data in IndexedDB when the prototype graduates beyond the sample.
- Keep storage schema versioned and migratable.
- Never log prayer or journal content.

### Content

- Do not quote copyrighted Bible translations without documented permission.
- Keep wording original, concise, and family-friendly.
- Flag theological uncertainty instead of inventing certainty.
- Do not change canonical content solely in a rendered page or UI component.

## Non-negotiables

Changes must preserve all of the following:

1. Print and interactive Day N always describe the same content.
2. Exactly 365 day records exist in production.
3. Day 365 is the end of the guided year and unlocks the final certificate.
4. The app remains usable without a mandatory personal account.
5. Prayer, SOAP, and family notes remain local/private by default.
6. No public chat, child accounts, advertising, or behavioral profiling.
7. No claim that a physical journal ships with the digital Etsy product.
8. No QR code or access instructions are added to the print listing until the interactive release is ready and verified.
9. No generated content ships without human editorial and theological review.
10. No destructive data reset occurs without a clear confirmation and backup warning.

## Prioritized backlog

### P0 - Required foundation

- [x] Validate all 365 records during deterministic content generation.
- [x] Load production content from canonical `year-plan.json`.
- [x] Build the first accessible household onboarding flow.
- [x] Implement deterministic local progress for completed day IDs.
- [x] Implement the guided daily experience and completion action.
- [x] Implement start/continue navigation and day revisiting.
- [x] Add responsive phone, tablet and desktop layouts.
- [x] Add automated generation checks for 365 unique sequential days.
- [x] Extract validation into a focused command/test that CI can run without regenerating content.
- [x] Remove fallback duplication risk by generating the fallback from canonical data or replacing it with a clear error-state strategy.

### P1 - Core mega-bundle experience

- [x] Derive basic weekly huddles from canonical week boundaries.
- [x] Build the year journey map and dashboard progress ring.
- [x] Implement badges and milestones with unit tests.
- [x] Complete SOAP journal CRUD, search and IndexedDB migration.
- [x] Complete prayer and praise CRUD, filters and IndexedDB migration.
- [x] Add 52 canonical week-aligned cooperative quizzes with explanations and no perfect-score gate. *(All 52 weeks authored and stamped, 260 questions. If a week's readings change, re-review its quiz and run `py scripts/quizzes.py stamp N`.)*
- [x] Add weekly digital Scripture-card/bookmark rewards with accessible download-on-demand output.
- [x] Implement versioned JSON backup and restore.
- [x] Add printable progress and journal views.
- [x] Build the Day 365 certificate preview and print export.

### P2 - Production readiness

- [x] Add application manifest and offline service worker.
- [ ] Add content caching and explicit offline state.
- [ ] Run keyboard, contrast, zoom, and reduced-motion audits.
- [x] Test storage migration and backup round trips.
- [ ] Add error boundaries and friendly recovery states.
- [ ] Add cross-browser and responsive test coverage.
- [x] Document buyer access-code validation and threat limits.
- [x] Document deployment, rollback, and recovery.

### Status (2026-12-10, Claude)

Interactive companion v1 is built: see `CHANGELOG.md` and `app/README.md` (architecture, checks, deploy,
network requests, access-code limits). Still open in P2: per-view error boundaries, a manual keyboard and
screen-reader audit on real devices, and Safari/Firefox coverage (automation is Chromium only).

**Alignment blocker found:** the approved print page `production/pages/day-001-light-breaks-in.png` uses
different Discover / Do / Pray / Family Question wording than Day 1 in `data/year-plan.json`. One of them
must change before release, and print pages should be generated from the canonical record.

### P3 - Post-launch options

- [ ] Adult-controlled encrypted cloud sync design.
- [ ] Optional licensed narration.
- [ ] Seasonal bonus quests.
- [ ] Separate premium digital faith planner.

## Suggested tasks for Claude

Claude can contribute safely by taking one bounded issue at a time.

### Task A - Canonical data validator

Create a script that fails when:

- Record count is not 365.
- Day numbers are missing, duplicated, or out of sequence.
- Required fields are missing or blank.
- Week values are invalid.
- Scripture references are empty.
- Daily text contains obvious placeholders.

Add a documented command and tests. Do not rewrite the content during validation.

### Task B - Content repository module

Replace the prototype's embedded sample array with a module that:

- Loads `data/year-plan.json`.
- Validates the basic shape.
- Exposes `getDay`, `getWeek`, `getNextDay`, and `getProgressMetadata`.
- Produces a friendly error if content cannot load.

Keep storage and rendering outside this module.

### Task C - Storage abstraction

Define versioned interfaces for household, progress, SOAP, and prayer stores. Implement a browser-local adapter and unit tests. Do not add cloud sync yet.

### Task D - Backup round trip

Implement export, validation, preview, and restore for a versioned JSON backup. Ensure export never contains the access code. Add tests for corrupt, older, and future schema versions.

### Task E - Accessibility pass

Audit onboarding, dashboard, daily flow, and dialogs for:

- Heading order
- Keyboard navigation
- Focus restoration
- Screen-reader labels
- Contrast
- Reduced motion
- Touch target size

Make focused fixes and document remaining issues.

### Task F - Weekly huddle engine

Derive huddles from canonical day/week data instead of hard-coded ranges. Add tests around week boundaries and Day 365.

### Quiz alignment workflow (built)

`data/quizzes.json` holds each curated week's quiz and its KJV (public-domain) memory verse. Every week is
stamped with a fingerprint of its `day|title|scripture` lines. If print work changes a quizzed week, the app
hides that quiz automatically and `py scripts/quizzes.py check` (run in CI) prints a warning naming the week;
it never blocks a deploy. Re-review the questions, then `py scripts/quizzes.py stamp <week>`.
Release gate: `py scripts/quizzes.py check --strict`.

### Task G - Weekly quiz engine

Create a data-driven quiz module with one cooperative quiz per canonical week. Questions must align with that week's printed readings, provide gentle explanations, save completion without requiring a perfect score, and include tests for week boundaries and repeat attempts.

## Work process

Before coding:

1. Read the product spec and content architecture.
2. Inspect current files and tests.
3. State the bounded task and files to change.
4. Confirm whether another contributor is touching the same files.

While coding:

1. Keep the change limited to the selected task.
2. Preserve existing buyer-facing behavior unless the issue requires a change.
3. Add or update tests with the implementation.
4. Do not silently alter canonical daily content.

Before committing:

1. Run the content validator.
2. Run applicable syntax, unit, and browser checks.
3. Test one phone-sized and one desktop-sized layout for UI work.
4. Review the diff for secrets, generated clutter, and unrelated edits.
5. Update documentation when interfaces or workflows change.

## Definition of done for a contribution

A contribution is done when:

- The requested behavior is implemented, not merely scaffolded.
- Relevant automated checks pass.
- The core path was manually exercised.
- Accessibility is not degraded.
- Print/interactive alignment is preserved.
- Storage changes include migration or compatibility handling.
- No private data, secrets, or unlicensed text were added.
- Documentation explains any new command, interface, or user-visible behavior.
- The commit is focused and has a descriptive message.

## Recommended commit style

Use short imperative messages, for example:

- `Add canonical year-plan validator`
- `Load daily content from shared JSON`
- `Implement versioned progress storage`
- `Add accessible weekly huddle flow`

Avoid combining content rewrites, visual redesign, and storage migrations in one commit.

## Questions to raise before changing direction

Ask the product owner before:

- Changing the daily or weekly rhythm
- Adding accounts or cloud storage
- Choosing a copyrighted Bible translation
- Collecting any child-related personal information
- Adding ads, analytics, social sharing, or public features
- Merging the product with a general digital planner
- Changing the access-code or Etsy delivery strategy
- Publishing interactive access details before release readiness

## Immediate recommended next move

Start with a focused interactive hardening branch:

1. Extract a non-mutating canonical content validator and add it to CI.
2. Split `app/app.js` into content, storage, progress and rendering modules without changing buyer-facing behavior.
3. Add unit tests for content loading, week boundaries, Day 365 and duplicate completion.
4. Add a versioned IndexedDB storage adapter plus migration from the existing localStorage state.
5. Keep the existing visual identity and verify one phone and one desktop viewport after every UI change.

Before coding, record the exact files you will touch so print production and interactive development can proceed in parallel without merge collisions.
