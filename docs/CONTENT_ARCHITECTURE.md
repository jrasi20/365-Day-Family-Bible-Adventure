# 365-Day Family Bible Adventure - Content Architecture

## Product promise

The 365-Day Family Bible Adventure gives families one clear, manageable Bible experience for every day of the year. The printable mega bundle and interactive companion use the same canonical day records, so a family can move between paper and screen without encountering different stories, numbering, prompts, or weekly boundaries.

The experience is designed around a simple daily rhythm:

1. **Read** the referenced Bible passage.
2. **Discover** one truth about God, people, or faithful living.
3. **Do** one short creative, relational, or service activity.
4. **Pray** one original prayer prompt.
5. **Discuss** one family question.
6. **Mark progress** on the yearlong journey.

No copyrighted Bible translation is reproduced in the content source. The product provides references, original summaries, and original prompts. Buyers read the passages in their preferred Bible translation.

## Canonical content source

`data/year-plan.json` is the single source of truth for both editions. It contains exactly 365 sequential records.

Each record contains:

- `day`: integer from 1 through 365
- `week`: weekly grouping number
- `title`: short buyer-facing day title
- `scripture`: Bible reference, not copied Bible text
- `theme`: weekly theme label
- `discover`: original observation prompt
- `do`: short family action
- `pray`: original prayer prompt
- `familyPrompt`: discussion question

Days 1-364 form 52 complete seven-day weeks. Day 365 is a special year-end celebration stored as Week 53 for unambiguous print and interactive grouping, but presented to families as the finale rather than as an incomplete ordinary week.

## Year structure

### Quarter 1 - Beginnings, Promise, and Rescue

**Weeks 1-13** move from creation through David's early life.

- Creation and human purpose
- Brokenness and God's rescue promise
- Abraham, Isaac, Jacob, and Joseph
- Moses, the exodus, and the wilderness
- Covenant, worship, Joshua, judges, Ruth, Samuel, Saul, and David

The quarter establishes God's character, the shape of covenant faith, and the family's place inside the larger Bible story.

### Quarter 2 - Kingdom, Wisdom, Prophets, and Hope

**Weeks 14-26** move from David's reign to the expectation of the Messiah.

- David as king and the Psalms
- Solomon, wisdom, and the divided kingdom
- Elijah, Elisha, Isaiah, and Jeremiah
- Daniel and Esther in exile
- Ezra, Nehemiah, and prophetic calls to justice and mercy
- Promises that prepare the way for Jesus

The quarter balances narrative, poetry, wisdom, prophecy, exile, restoration, and messianic hope.

### Quarter 3 - Jesus, the Kingdom, the Cross, and Resurrection

**Weeks 27-39** follow Jesus from His birth through the ascension and Pentecost.

- Birth and preparation
- Kingdom teaching and signs
- Discipleship, compassion, parables, prayer, and worship
- Jesus' identity and journey to Jerusalem
- The cross, resurrection, restoration, and Great Commission
- The Spirit's arrival and the church's first witness

The quarter keeps the Gospels central and presents Jesus' mission as the climax of the story begun in Genesis.

### Quarter 4 - Church, Grace, Faithful Living, and New Creation

**Weeks 40-52** trace the expanding church and the New Testament's teaching for daily life.

- Life in the early church
- Paul's conversion and mission
- Grace, unity, spiritual gifts, identity, joy, and leadership
- Hebrews, James, Peter, and John's practical discipleship
- Revelation's hope and a final whole-Bible review

**Day 365** becomes a family celebration, testimony, certificate moment, and bridge into the next reading goal.

## Weekly rhythm

Every seven-day block remains intact in print and interactive navigation.

| Day in week | Primary emphasis | Suggested interaction |
| --- | --- | --- |
| 1 | Meet the week's theme | Notice and illustrate |
| 2 | Character choice | Act out and compare responses |
| 3 | God's character | Choose an obedience step |
| 4 | Problem and provision | Create a memory symbol |
| 5 | Promise, warning, or invitation | Encourage someone |
| 6 | Faith in action | Complete a family service step |
| 7 | Weekly synthesis | Add to the memory page and hold a huddle |

The seventh day can display the standard daily record followed by the weekly huddle. The huddle should never require families to jump backward or forward to finish a partial reading page.

## Printable mega-bundle architecture

The recommended production structure is modular rather than one enormous upload file.

### Core volumes

1. **Start Here and Year Map**
   - Welcome and purchase note
   - Printing instructions
   - How the adventure works
   - Family covenant and goals
   - 365-day journey tracker
   - Quarterly maps and index

2. **Quarter 1: Days 1-91**
3. **Quarter 2: Days 92-182**
4. **Quarter 3: Days 183-273**
5. **Quarter 4: Days 274-365**

### Printable companion pages

- 52 all-in-one weekly family devotionals with mini-huddles
- 105 grouped daily-reading pages: two per full week plus Day 365
- 12 monthly reflection pages
- 8 reusable SOAP, prayer, praise, gratitude, quiz-response and sermon-note tools
- 6 curated Scripture-card, bookmark, tracker and reading-list bonus pages
- Final certificate

The approved printable contains exactly 190 pages. Each full week uses three core pages: one all-in-one family devotional, one grouped reading page for the first four days and one grouped reading page for the final three days. Grouped pages never cross weekly boundaries.

## Interactive companion architecture

The interactive version reads the same `year-plan.json` records and must not maintain a second handwritten sequence.

Each day should provide:

- Day number, week, theme, title, and Bible reference
- Read, Discover, Do, Pray, and Discuss steps
- A completion star
- Optional private note or SOAP response
- A visible route back to the weekly huddle
- Previous-day and next-day navigation

Year-level features should include:

- Family name and optional child profiles
- Continue-where-you-left-off behavior
- 365-day journey map
- Weekly and quarterly progress
- Streaks that encourage without punishing missed days
- 52 family huddles
- Prayer and praise tracker
- Answered-prayer celebrations
- Favorite verses and family notes
- Achievement badges for weeks, quarters, and the year
- Personalized completion certificate
- Local progress saving without mandatory account creation
- Export, backup, reset, and print controls
- Mobile-first responsive design and accessible keyboard navigation

The initial interactive product should be a focused Bible-adventure companion, not a general digital planner. A broader faith planner can later be sold as a premium expansion without weakening the core promise.

## Print and interactive alignment contract

The following values must always come from the canonical JSON record:

- Day number
- Week number
- Daily title
- Scripture reference
- Weekly theme
- Discover prompt
- Do activity
- Prayer prompt
- Family discussion question

Build-time validation should fail if:

- There are not exactly 365 records.
- Day numbers are missing, duplicated, or out of order.
- Weeks 1-52 do not each contain seven standard days.
- A required field is missing or blank.
- The print index and interactive navigation reference different day titles or passages.

The special Day 365 record is intentionally outside the 52 complete seven-day blocks. Its technical week value is 53, and it should be labeled as the year-end celebration in both formats.

## Editorial and theological quality controls

### Editorial review

- Check spelling, punctuation, and age-appropriate wording.
- Keep daily instructions short enough for mobile screens and printable cards.
- Confirm every activity can be completed with ordinary household materials.
- Remove duplicated titles and unnecessarily repeated prompts.
- Reject banned copy scaffolds, exact prompt duplicates, and any six-word opening stem used more than 28 times.
- Read each prompt beside its Bible reference to catch category matches that are structurally valid but semantically weak.
- Confirm references use consistent book names and verse formatting.

### Bible-reference review

- Verify every reference exists and matches the day's title.
- Check surrounding context before summarizing a passage.
- Avoid presenting disputed interpretations as the only faithful view.
- Use original explanatory language rather than copied study-Bible notes.
- Do not reproduce copyrighted translation text without a license.

### Family-safety review

- Flag passages involving violence, sexuality, death, or abuse for an age-aware parent note.
- Avoid activities that require children to disclose private experiences.
- Keep journals private by default.
- Do not collect child names, prayer requests, or notes on a server in the initial version.

### Representation review

- Use modern, diverse families in lifestyle marketing.
- Avoid making every biblical setting or character look culturally identical.
- Keep marketing mockups clearly labeled as printable digital products.

## Release checkpoints

1. Validate all 365 JSON records.
2. Review the 52-week table for narrative flow and balanced coverage.
3. Produce and test one complete quarter before mass-generating all print layouts.
4. Verify the interactive app against the same quarter.
5. Conduct reference, age-sensitivity, and copyediting reviews.
6. Generate remaining quarters from the approved templates.
7. Render every final PDF page and inspect contact sheets.
8. Test progress saving, reset, export, and offline behavior.
9. Confirm digital-product disclaimers in Etsy marketing.
10. Tag the release only after print and interactive day checksums match.

## Current validation result

The canonical plan contains:

- 365 sequential day records
- 52 complete seven-day weeks (364 standard days)
- 1 distinct Day 365 celebration
- 9 required fields on every record
- 365 unique Discover, Do, Pray, and family discussion prompts
- Daily prompts anchored to the specific Scripture reference, weekly truth, and an age-inclusive response
- Automated checks for banned templates, duplicate prompts, and overused opening stems

