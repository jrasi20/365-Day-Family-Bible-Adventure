# AI Visual Production Plan

## Production principle

Every customer-facing printable page is generated as finished raster artwork. Code may validate, order and package approved images, but it must not draw the page artwork or replace the AI-rendered typography and illustrations.

## Page families

| Page family | Quantity | Notes |
| --- | ---: | --- |
| Opening and instructions | 6 | Thank-you cover, how it works, covenant, goals, year map and printing guide |
| Grouped daily reading pages | 105 | Two pages per full week: Days 1–4 and Days 5–7, plus a dedicated Day 365 finale; never cross a weekly boundary |
| Weekly family devotional pages | 52 | One multipurpose page per week combining devotional, discussion, mini-huddle, activity, prayer focus and SOAP prompt |
| Monthly check-ins | 12 | Prayer, praise, growth and next-month intention |
| Reusable study tools | 8 | Family and child SOAP, prayer, praise, gratitude, quiz-response and sermon-note templates; buyers reprint only what they need |
| Print bonuses | 6 | A curated set of bookmarks, Scripture cards, trackers and reading lists |
| Final certificate | 1 | Completion certificate is always the final global page |

Expected final size: **190 printable pages**. Files should be divided by month or quarter so families can print only the section they are using.

## Grouped daily reading pages

Each full week uses exactly two daily-reading pages:

- **Page A:** the first four days of the week
- **Page B:** the final three days of the week

Every day block includes the day number, title, Scripture reference, one concise Discover insight, one Do action and one Pray direction. Longer explanations, the full family prompt, saved responses and enrichment live in the interactive companion.

Never allow a grouped page to cross a week boundary. This prevents the usability problem where a family must use part of a page, complete a weekly activity, and return to the same page later.

## Weekly family devotional page

Each of the 52 weekly pages must provide several useful components without feeling crowded:

1. Week number, theme and the seven-day Scripture journey
2. A concise original family devotional
3. One memorable **Big Truth**
4. Two family discussion questions
5. One realistic family activity or service challenge
6. A short mini-huddle: celebrate, remember and choose a next step
7. Prayer and praise focus
8. One compact SOAP prompt
9. A clear invitation to open the expanded interactive quiz and journal

Use short copy, strong visual hierarchy and generous writing space. The page should be a usable weekly anchor—not eight tiny worksheets squeezed together.

## Interactive-first extras

These features belong in the interactive companion instead of being repeated 52 times in the printable core:

- 52 expanded passage-aligned weekly quizzes with instant feedback
- Ongoing prayer, praise and answered-prayer journal
- Repeatable SOAP journal with searchable saved entries
- Progress dashboard, streaks, badges and family milestones
- Weekly digital Scripture cards and bookmark rewards
- Optional download-on-demand bonus pages for families that want extra printing

One finished quiz page and one prayer-and-praise page may be included as printable samples. Reusable SOAP, prayer and quiz-response sheets should be supplied once and may be reprinted. None should be multiplied across all 52 weeks in the core PDF.

## Sequence

1. Opening pages and year map
2. Week 1 multipurpose family devotional page
3. Week 1 grouped page A: Days 1–4
4. Week 1 grouped page B: Days 5–7
5. Repeat the same three-page weekly rhythm through Week 52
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

