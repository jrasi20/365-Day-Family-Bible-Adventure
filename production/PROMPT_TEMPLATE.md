# Locked Image-Generation Prompt System

Use the built-in image-generation workflow. Each new printable must reference:

1. `source-ai/001-thank-you-cover.png` for the brand palette and border language.
2. `source-ai/day-001-light-breaks-in.png` for daily-page hierarchy and typography.
3. The relevant approved devotional or huddle anchor when generating those page families.

## Shared printable prompt

```text
Use case: scientific-educational
Asset type: full US Letter portrait printable page
Primary request: Create the finished [PAGE TYPE] for the 2027 365-Day Family Bible Adventure.
Scene/backdrop: a passage-specific cinematic Bible-story or creation scene integrated around readable parchment panels.
Style/medium: vibrant painterly storybook realism; fully AI-generated raster artwork and typography; premium illuminated-manuscript border; sapphire, antique gold, parchment ivory, emerald and coral.
Composition/framing: vertical US Letter; all meaningful content safely inset; large readable hierarchy; global footer.
Text (verbatim): [INSERT APPROVED COPY]
Constraints: render quoted text exactly once and correctly spelled; modern present-day clothing in family lifestyle scenes; no QR code until the production URL is final; no watermark; no clipped text; finished printable page, not a mockup.
```

After approval, retain the untouched render in `source-ai/` and run `scripts/normalize_print_safe_area.py` to place it inside the true 0.40-inch, 300-DPI customer-ready canvas in `pages/`.

## Shared Etsy prompt

```text
Use case: ads-marketing
Asset type: Etsy listing gallery image, square
Primary request: Explain one major benefit of the 2027 365-Day Family Bible Adventure at thumbnail size.
Subject: realistic spiral-bound journal mockup using the approved cover and interior references, plus the interactive companion when relevant.
Style/medium: luxurious campaign art blending photorealistic product mockups with the locked painterly storybook landscape.
Composition/framing: square, bold headline, simple benefit hierarchy, safe padding.
Constraints: exact quoted copy; modern families only; no ancient clothing; no watermark; no price unless confirmed; include DIGITAL DOWNLOAD; do not imply physical delivery.
```

## Approved generated anchors

- Opening thank-you cover: exact 2027 product title, shop thank-you and Etsy review request.
- Day 1: Genesis 1:1–5 with Read, Discover, Do, Pray, family question, truth and global footer.
- Week 1 devotional: Creation & Wonder with devotional, discussion, action, prayer and weekly truth.
- Week 1 huddle: five writable reflection areas, family challenge, prayer and footer.
- Etsy image 1: spiral journal + interactive tablet hero with 500+, 365 and 52-count benefits.
- Etsy image 2: complete bundle contents overview.
