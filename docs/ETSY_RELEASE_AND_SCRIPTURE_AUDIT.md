# Etsy Release and Scripture-Observation Audit

Date: 2026-12-15

## Release recommendation

Do **not** publish the current files as a print-only listing. Fifty-two weekly devotional pages promise **Go Deeper Online**, while the buyer receives no access page, URL, QR code, clickable link, or access code.

Finish and release the **Print + Interactive** product first. After that release, derive a separate print-only edition by replacing every online panel with a self-contained print activity. This avoids advertising a feature that is not delivered and avoids maintaining two unfinished editions at once.

The affected weekly devotional pages are:

7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37, 40, 43, 46, 49, 52, 55, 58, 61, 64, 67, 70, 73, 76, 79, 82, 85, 88, 91, 94, 97, 100, 103, 106, 109, 112, 115, 118, 121, 124, 127, 130, 133, 136, 139, 142, 145, 148, 151, 154, 157 and 160.

## Page-number audit

**Pass.** The final manifest contains exactly 190 unique pages. All final pages carry their global position as **Page X of 190**, and that numbering remains unchanged across split PDFs. The five Etsy or external-download parts must continue using global numbering rather than restarting at Page 1.

## Interactive readiness

The companion is a substantial working PWA, not an empty placeholder. It includes onboarding, all 365 canonical days, progress, weekly huddles, SOAP and prayer journals, backups, badges, cards, certificate flow, offline scaffolding and automated tests.

All 52 weekly quizzes are now present and pass the strict alignment check: 52 quiz weeks and 260 questions. It is still not ready to satisfy every printed promise:

- The local buyer access-code file is absent from the current workspace.
- The print package has no buyer-facing access page, fallback URL, QR code, clickable link or instructions.
- Real-device keyboard, screen-reader, Safari and Firefox release checks remain open in the handoff documentation.

## Etsy file-size and 300-DPI audit

Etsy currently permits up to five instant-download files, with a maximum of 20 MB per file. A final direct-delivery export now passes that limit while preserving every page at **2550 × 3300 pixels (300 DPI at US Letter size)**:

| Customer file | Global pages | Pages | Size |
| --- | ---: | ---: | ---: |
| Part 1 | 1–42 | 42 | 15.65 MB |
| Part 2 | 43–78 | 36 | 16.87 MB |
| Part 3 | 79–111 | 33 | 16.09 MB |
| Part 4 | 112–150 | 39 | 17.52 MB |
| Part 5 | 151–190 | 40 | 16.09 MB |

The split points keep complete weekly units together. All 190 compressed pages were re-rendered and reviewed as contact sheets; representative dense pages were also inspected at 300 DPI. The original larger PDFs remain the archival masters. A physical actual-size print test of the dense-page packet is still recommended before commercial release because pixel dimensions alone do not guarantee that small rasterized text will print comfortably.

Weeks 1–15 intentionally retain their established, more family-centered visual treatment. They share the same border system, premium palette, footer and global numbering as the rest of the book, and the gradual shift into more varied symbolic and object-based scenes gives the year visual progression. Regenerating all fifteen weeks would add avoidable AI text and Scripture-reference risk without a proportionate usability benefit.

## Print-legibility preflight

A 12-page, actual-size 300-DPI print-test packet was assembled from these global pages:

- Page 53 — Week 16, Days 106–109
- Page 68 — Week 21, Days 141–144
- Page 74 — Week 23, Days 155–158
- Page 80 — Week 25, Days 169–172
- Page 95 — Week 30, Days 204–207
- Page 104 — Week 33, Days 225–228
- Page 116 — Week 37, Days 253–256
- Page 128 — Week 41, Days 281–284
- Page 137 — Week 44, Days 302–305
- Page 149 — Week 48, Days 330–333
- Page 161 — Week 52, Days 358–361
- Page 162 — Week 52, Days 362–364

Visual preflight confirms that Pages 53, 68, 74, 80, 95, 104, 116, 128, 137, 149, 161 and 162 are materially denser than the opening weeks. Because the pages are flattened AI raster artwork, their original point sizes cannot be recovered reliably from PDF metadata. Several supporting-copy panels appear likely to fall below the requested 8.5–9-point body-text target and must not be certified without a physical actual-size print.

Print the QA packet at **Actual Size / 100%**, portrait, with no Fit or Shrink setting. Read it at normal distance under ordinary room light. Any supporting copy that requires magnification fails the release gate and must be regenerated with less copy or larger type.

## Scripture-observation standard

### Overall result

**The current print and interactive copy does not adhere to the newly supplied strict standard.** The original product was written as a family devotional with interpretation and application. The new standard requires a passage-observation workbook that clearly separates Bible facts, observation, Christian interpretation, modern application and suggested prayer. This is a content-model change, not a small disclaimer edit.

### Rule-by-rule findings

| Rule | Result | Evidence and affected pages |
| --- | --- | --- |
| Bible facts only from cited verses | Fail | There is no dedicated Bible Fact field. Many Discover prompts state or invite conclusions beyond explicit wording; examples include God's “imagination and care” on Page 8, Day 2, and implied rescue theology on Page 11, Day 9. |
| Observation asks who/what/where/when/what was said/what happened | Fail | Of 365 Discover prompts, 330 begin with **How**, 20 with **Why**, 14 with **What**, none with **Who**, **Where** or **When**, and one uses another form. The system is interpretive rather than observational. |
| No inferred motives | Not certifiable | The canonical prompts and weekly summaries were not authored sentence-by-sentence against a motive rule, and no verse-level support map exists. They require manual review before this can pass. |
| Prophecy/typology labeled Christian interpretation | Fail | Page 11, Day 9 frames Genesis 3 as a rescue promise without an interpretation label. Page 83, Day 176 asks about “messianic hope” without a **Christian interpretation** label. Similar weekly theological summaries require review. |
| No claims about God's personal direction | Fail | Page 17, Day 22 asks where God may be guiding the family. Page 33, Day 62 asks where God may be asking the family to pause or move. |
| No fictional exercises | Fail | Page 38, Day 74 uses a pretend supply list. Page 53, Day 107 asks the family to review a pretend case. Negative safeguards such as “do not reenact” are not violations. |
| Application separately labeled | Fail | All 365 **Do** fields and many family prompts are applications, but none use the required label **Modern Application—Not stated in the passage**. |
| Prayer separately identified as suggested response | Partial | Prayer is visually separated under **Pray**, but neither the page nor the opening material says that these are suggested responses rather than Scripture quotations. |
| Illustration disclaimer | Fail | Pages 1–6 contain no statement that artwork is illustrative and may include details not specified in Scripture. |
| Every factual teaching sentence traceable to a specific verse | Fail | Pages provide passage ranges, not sentence-level verse support. Weekly devotional paragraphs and Big Truth statements have no verse map and cannot be certified under this rule. |

## Required content model before regeneration

Each canonical day should separate:

1. **Bible Fact** — one or more statements directly supported by listed verses.
2. **Observe the Passage** — who, what, where, when, what was said and what happened.
3. **Christian Interpretation** — optional and clearly labeled; include supporting references.
4. **Modern Application—Not stated in the passage** — optional family response.
5. **Suggested Prayer—Not a Scripture quotation** — optional response.
6. **Verse Support** — specific verse or verses for each factual teaching statement.

Every illustrated reading page also needs this product-level statement:

> Artwork is illustrative. Clothing, settings, objects, expressions and other visual details may not be specified in Scripture.

Because the existing text is flattened into AI-generated raster pages, passing this standard requires canonical copy revision followed by regeneration and visual QA of the affected print pages. Updating only the app would break print/interactive alignment.

## Release gates

The Print + Interactive listing is ready only after all of the following pass:

- canonical copy complies with the new Scripture-observation structure;
- all affected print pages are regenerated with global page numbers preserved;
- dense-page physical print test passes at actual size;
- all 52 weekly quizzes remain reviewed and aligned after the canonical-copy revision;
- interactive URL, QR code, clickable link, fallback URL and manual access code are buyer-ready;
- keyboard, screen-reader, Safari, Firefox, offline and backup/restore checks pass;
- one final buyer-access PDF clearly explains the five 300-DPI downloads and the interactive companion.

The later print-only listing should be derived only after this release, with every **Go Deeper Online** panel replaced by a self-contained print activity and no interactive claims in its title, images, description or files.
