# Locked Image-Generation Prompt System

Use the built-in image-generation workflow. Each new printable must reference:

1. `source-ai/001-thank-you-cover.png` for the brand palette and border language.
2. `source-ai/week-01-family-devotional-combined.png` for weekly anchor hierarchy.
3. `source-ai/week-01-days-01-04.png` and `source-ai/week-01-days-05-07.png` for grouped daily-reading hierarchy.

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
- Week 1 all-in-one devotional: Creation & Wonder with devotional, Big Truth, discussion, challenge, mini-huddle, prayer, SOAP and interactive invitation.
- Week 1 Days 1–4 grouped page: four readable daily cards with Discover, Do, Pray and checkboxes.
- Week 1 Days 5–7 grouped page: three readable daily cards with Discover, Do, Pray and checkboxes.
- Etsy image 1: spiral journal + interactive tablet hero with 190 pages, 365 days and 52-week benefits.
- Etsy image 2: complete bundle contents overview.
