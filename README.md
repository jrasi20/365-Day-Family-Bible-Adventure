# 365-Day Family Bible Adventure

A yearlong family Bible reading experience delivered in two coordinated formats:

1. A premium 365-day printable mega bundle.
2. A mobile-first interactive companion with progress, journals, weekly huddles, badges, and a completion certificate.

The printable and interactive editions must use the same canonical day numbers, titles, Scripture references, themes, activities, prayers, and weekly groupings.

## Repository map

- `data/` - canonical yearlong content shared by print and interactive products.
- `app/` - static interactive companion suitable for GitHub Pages.
- `print/` - print-production manifest, visual direction, prompts, and production tooling.
- `docs/` - product specifications, content architecture, QA rules, and Claude handoff.
- `.github/workflows/` - GitHub Pages deployment.

## Product promise

Make daily family Bible time achievable through a repeatable rhythm:

**Read - Discover - Discuss - Do - Pray - Mark the Journey**

## Current status

This initial repository establishes the content system, print scope, interactive foundation, and collaboration plan. The 365-day data file is the source of truth. Production artwork and finished monthly print PDFs will be added in controlled batches after content QA.

## Non-negotiables

- Exactly 365 numbered days.
- Print and interactive days must match exactly.
- Original summaries and prompts; do not reproduce copyrighted Bible translation text.
- Scripture references must be reviewed for accuracy.
- Mobile-first, accessible interactive experience.
- Progress saved locally before any optional account or cloud feature.
- Printable product mockups must clearly say digital download and no physical item.

## Local preview

From the repository root run `py -m http.server 8365` and open `http://localhost:8365/app/`. See `app/README.md` for checks, deployment and architecture, and `ASSET_REQUESTS.md` for the art and audio wish list.

## GitHub Pages

The included workflow packages `app/` and `data/` into a static Pages artifact. Enable GitHub Pages with **GitHub Actions** as the source after the repository is created.

## Collaboration

Read `docs/CLAUDE_HANDOFF.md` before making changes. Keep work scoped, preserve the data contract, and update relevant QA documentation with every feature.

## Production assets

Approved AI-generated raster pages and Etsy gallery images live in `production/`. See `docs/AI_VISUAL_PRODUCTION_PLAN.md` for the approximately 190-page modular print plan and `docs/ETSY_LISTING_DRAFT.md` for the listing copy and gallery sequence.

