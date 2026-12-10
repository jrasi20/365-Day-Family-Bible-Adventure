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
| Reusable study tools | 4–8 | Family and child SOAP, prayer, praise and gratitude templates; buyers reprint only what they need |
| Print bonuses | 8–15 | A curated set of bookmarks, Scripture cards, trackers, reading lists and certificate |

Expected final size: approximately **495–510 printable pages**. Files should be divided by month or quarter so families can print only the section they are using.

## Interactive-first extras

These features belong in the interactive companion instead of being repeated 52 times in the printable core:

- 52 passage-aligned weekly quizzes with instant feedback
- Ongoing prayer, praise and answered-prayer journal
- Repeatable SOAP journal with searchable saved entries
- Progress dashboard, streaks, badges and family milestones
- Weekly digital Scripture cards and bookmark rewards
- Optional download-on-demand bonus pages for families that want extra printing

One finished quiz page and one prayer-and-praise page may be included as printable samples. They should not be multiplied across all 52 weeks in the core PDF.

## Sequence

1. Opening pages and year map
2. Week 1 devotional
3. Days 1–7
4. Week 1 huddle
5. Repeat the devotional → seven days → huddle rhythm through Week 52
6. Day 365 year-end celebration
7. Monthly check-ins and reusable tools
8. Curated bookmark and Scripture-card bonus pack
9. Final certificate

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

