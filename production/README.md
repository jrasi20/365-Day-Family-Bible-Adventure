# AI Raster Production

This directory contains the approved visual anchors and final raster exports for the 2027 365-Day Family Bible Adventure.

## Locked visual system

- Sapphire, antique gold, parchment ivory, emerald and coral palette
- Painterly storybook realism with illuminated-manuscript borders
- Modern families in present-day clothing
- US Letter portrait printable pages
- Minimum 0.40-inch safe area on every side
- Global footer on interior pages
- No programmatic or vector page artwork

## Current approved anchors

- `pages/001-thank-you-cover.png`
- `pages/day-001-light-breaks-in.png`
- `pages/week-01-devotional.png`
- `pages/week-01-huddle.png`
- `listing-images/01-etsy-hero.png`
- `listing-images/02-whats-included.png`

All future page generations should use the cover and Day 1 images as visual references to prevent style drift.

## Print-safe normalization

Original AI renders are retained in `source-ai/`. Customer-ready page files in `pages/` are placed, without redrawing or rebuilding their contents, inside a 2550 × 3300 pixel US Letter canvas with a true 120-pixel (0.40-inch at 300 DPI) minimum safe area.

