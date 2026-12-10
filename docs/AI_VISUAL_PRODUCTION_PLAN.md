# AI Visual Production Plan

## Production principle

Every customer-facing printable page is generated as finished raster artwork. Code may validate, order and package approved images, but it must not draw the page artwork or replace the AI-rendered typography and illustrations.

## Page families

| Page family | Quantity | Notes |
| --- | ---: | --- |
| Opening and instructions | 6–10 | Thank-you cover, how it works, covenant, goals, year map and printing guide |
| Daily adventures | 365 | One day per page; Read, Discover, Do, Pray, family question, truth and global footer |
| Weekly devotionals | 52 | One before each seven-day sequence |
| Weekly family huddles | 52 | One after each seven-day sequence |
| Monthly check-ins | 12 | Prayer, praise, growth and next-month intention |
| SOAP and prayer tools | 15–25 | Adult, family and child variations plus reusable journal pages |
| Bonuses | 20–35 | Bookmarks, cards, trackers, calendars, reading lists and certificate |

Expected final size: approximately **525–550 printable pages**.

## Sequence

1. Opening pages and year map
2. Week 1 devotional
3. Days 1–7
4. Week 1 huddle
5. Repeat the devotional → seven days → huddle rhythm through Week 52
6. Day 365 year-end celebration
7. Monthly and reusable tools
8. Final certificate

## Quality gates

- Exact scripture reference and day number match `data/year-plan.json`
- Text is readable and correctly spelled
- Artwork is meaningfully related to the passage
- Modern family clothing in contemporary lifestyle scenes
- No global content outside the 0.40-inch safe area
- Interior footer identifies product, global day/page and week or section
- No QR code or access instructions until the final interactive URL is stable
- Each page is visually inspected before PDF assembly

## Batch strategy

Generate in small themed batches, using the approved cover and Day 1 images as references. Review each batch for theology, typography, safe margins and visual consistency before generating the next batch.

