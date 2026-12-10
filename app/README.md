# Interactive Family Bible Adventure

This directory contains the buildless, mobile-first foundation for the 365-Day Family Bible Adventure companion. Open `index.html` through a local web server; no package installation or build step is required.

## Demo

- Access code: `ADVENTURE-365`
- Content: the complete `data/year-plan.json` dataset when served from the repository; seven-day fallback for direct file previews
- Storage: browser `localStorage` under `familyBibleAdventure365.v1`

## Included foundation

- Buyer access-code welcome screen and family-name setup
- Responsive dashboard with progress ring, stars and streak
- Read / Discover / Do / Pray daily flow
- Seven-day journey map and completion tracking
- Weekly family huddle with saved answers
- Prayer-and-praise journal with answered-prayer state
- SOAP journal
- Achievement badges and certificate preview
- Settings and on-device reset
- Keyboard-visible focus states, semantic controls and reduced-motion support

## Run locally

From the repository root:

```powershell
python -m http.server 8080
```

Then visit `http://localhost:8080/app/`.

## Connect the production dataset

`app.js` loads the canonical `data/year-plan.json` dataset from either the local repository layout or the packaged GitHub Pages layout. `SAMPLE_DAYS` remains only as a safe fallback when the app is opened directly from the filesystem or the data request fails.

The daily renderer expects at least these fields:

```json
{
  "day": 1,
  "week": 1,
  "title": "God Creates",
  "scripture": "Genesis 1:1-31",
  "theme": "A concise family truth.",
  "read": "Reading guidance.",
  "discover": "Original devotional insight.",
  "do": "A practical family activity.",
  "pray": "A short family prayer."
}
```

The year-plan generator may use `familyPrompt` instead of `read`. During integration, map `familyPrompt` to the reading/talk-together prompt and keep the remaining production fields intact.

## Production decisions still required

1. Confirm the permanent access-code model: universal buyer code, signed purchase token, or account login.
2. Choose local-only storage or optional cloud sync. Local-only is simpler and more private, but does not move between devices.
3. Decide whether Bible passages are linked externally or supplied from a licensed/public-domain translation. Do not copy copyrighted Bible translations without permission.
4. Add data export/import before launch so families can back up a year of journal entries.
5. Add printable certificate generation and a privacy statement.
6. Complete editorial review of the 365-day dataset for reading order, references, theology, age appropriateness and exact print alignment.

## File map

- `index.html` — application structure and accessible views
- `styles.css` — responsive royal-blue, gold and sunrise visual system
- `app.js` — state, rendering, sample content and local persistence

