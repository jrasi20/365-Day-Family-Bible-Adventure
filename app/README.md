# Interactive companion

A buildless, offline-capable web app (PWA). Vanilla JavaScript modules, no package install, no backend.
It reads the canonical `data/year-plan.json` and `data/weeks.json` at runtime, so printed Day N and
interactive Day N are always the same record.

## Run locally

From the repository root:

```powershell
py -m http.server 8365
```

Open `http://localhost:8365/app/`. The buyer access code is in `_etsy_delivery/ACCESS_CODE.txt`
(gitignored; only its SHA-256 fingerprint is in `js/main.js`). `?k=CODE` in the URL unlocks a device and
is removed from the address bar, ready for a future Etsy QR link.

## Checks

```powershell
py scripts/validate_year_plan.py        # canonical content contract
py -m unittest discover tests           # validator tests
py qa/run_qa.py                         # browser unit tests + full family journey + 7-size layout sweep
```

`qa/run_qa.py` needs Playwright once: `py -m pip install playwright` then `py -m playwright install chromium`.
Screenshots land in `qa/out/`. Unit tests can also be opened directly at `/tests/unit.html`.

## Deploy

1. `py scripts/bump_version.py` (busts browser and service-worker caches for returning families)
2. Commit and push to `main`. `.github/workflows/pages.yml` validates the plan, copies `app/` plus
   `data/*.json` into the site and publishes to GitHub Pages.

Rollback: revert the commit and push; the workflow republishes the previous version. Family data lives on
their devices, so a rollback never touches progress (schema migrations only move forward; see `storage.js`).

## Architecture

| Module | Job |
| --- | --- |
| `js/content.js` | contentRepository: load + validate the plan, `getDay`, `getWeek`, `getNextDay`, `getProgressMetadata`, realms, OT/NT |
| `js/storage.js` | Versioned storage adapter (IndexedDB, localStorage fallback, memory last resort), migrations, legacy import |
| `js/progress.js` | Completion set, streaks with optional grace day, planned-day suggestion, welcome mood |
| `js/badges.js` | Deterministic badge engine and next-goal hint |
| `js/backup.js` | Versioned JSON backup, validation, summary, merge or replace |
| `js/context.js` | Joins repository, store and rules for the views |
| `js/audio.js` | Web Audio sound effects, optional music/narration, Read Aloud (device speech) |
| `js/fx.js` | Dawning night sky, shooting stars, confetti, fireworks, flying star |
| `js/ui.js` | Escaping, icons, toasts, live announcements, accessible dialogs |
| `js/views*.js` | Screens: onboarding, home, journey map, daily quest, huddle, finale, journal, prayers, badges, certificate, family, settings |
| `js/main.js` | Boot, access gate, shell, hash router, service-worker registration |
| `sw.js` | Offline cache: code network-first, art/audio cache-first |

Routes: `#/`, `#/journey?realm=N`, `#/day/N`, `#/week/N` (huddle; `53` = year-end celebration), `#/journal`,
`#/prayers`, `#/badges`, `#/certificate`, `#/family`, `#/settings`.

## Art and sound

Every image and sound slot has a fallback, so the app is complete without new assets. Drop generated files
into `_incoming/` and run `py scripts/import_assets.py`; see `ASSET_REQUESTS.md` for the list and prompts.
Sources and licences are recorded in `ASSET_LEDGER.md`.

## Network requests (complete list)

- The app's own files from the same site (HTML, CSS, JS, `data/*.json`, `assets/`).
- Google Fonts CSS and font files (`fonts.googleapis.com`, `fonts.gstatic.com`). Text still renders with system fonts if blocked.
- Only when a family taps **Open the passage online**: BibleGateway in a new tab (no data is sent).

No analytics, no ads, no accounts. Journals, prayers and names never leave the device unless an adult saves a backup file.

## Access-code limits

The code is a low-friction buyer gate, not security: anyone who reads the code (or edits the page) can get in,
and the content plan itself is public in the repository. It protects nothing private, because all private data
stays on each family's device. A stronger model (signed purchase tokens) can replace `codeHash()` later.
