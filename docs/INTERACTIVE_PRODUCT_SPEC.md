# 365-Day Family Bible Adventure - Interactive Product Specification

## Product promise

The interactive product is a focused digital companion to the 365-day printable bundle. It helps a household consistently read, discuss, act on, and pray through Scripture together for one full year.

It is not a generic planner. Every primary screen and feature must support the daily Bible-adventure rhythm:

1. Read
2. Discover
3. Do
4. Pray
5. Mark the day complete

The experience should feel joyful, achievable, family-centered, and premium without becoming visually or cognitively crowded.

## Product editions

### Included interactive companion

The mega bundle includes the complete interactive companion:

- Days 1-365 aligned with the print edition
- 52 expanded weekly huddles plus a final celebration, aligned with the condensed huddle section on each printed weekly devotional page
- 52 cooperative, passage-aligned weekly quizzes with gentle feedback
- Household profiles and shared progress
- Daily stars, streaks, milestones, and badges
- Family discussion prompts and practical actions
- SOAP journaling
- Prayer and praise tracking
- Completion certificate
- Backup and export tools
- Weekly digital Scripture-card and bookmark rewards, with optional download-on-demand printing

### Future premium faith planner

A reusable digital faith planner may be offered later as an upgrade or separate listing. It may include calendars, scheduling, habit planning, sermon notes, goal pages, and undated reusable templates. Those features must not delay or dilute the first companion release.

## Source of truth and alignment contract

The canonical content source is `data/year-plan.json`.

Each daily record must have a stable numeric `day` identifier and the content needed by both print and interactive renderers. The printed Day 147 and interactive Day 147 must always share the same:

- Title
- Scripture reference
- Theme
- Discover prompt
- Family activity
- Prayer prompt
- Family discussion prompt

Interactive-only enhancements may add a quiz, animation, badge, audio cue, or celebration, but they may never replace or contradict the canonical daily content.

Content changes require:

1. Editing the canonical record.
2. Regenerating affected printable pages.
3. Updating interactive assets or indexes.
4. Running alignment validation.
5. Recording the change in the changelog.

## Core user journeys

### First visit

1. Enter the buyer access code.
2. Read a short privacy and progress-storage explanation.
3. Enter a household or family name.
4. Optionally add family member display names and age bands.
5. Choose a start date or begin immediately.
6. See the year dashboard and start Day 1.

### Returning visit

1. Open directly to the household dashboard.
2. See the current day, completed days, streak, week progress, and next milestone.
3. Select **Continue today**.
4. Complete the five-step daily flow.
5. Return to the dashboard with the star and progress updated.

### Daily adventure

The daily experience is a guided sequence, not a single overloaded screen.

#### Read

- Display the Scripture reference prominently.
- Provide a short original orientation or summary.
- Do not reproduce copyrighted Bible translations without a license.
- If external Bible links are used, label them clearly and open them safely.
- A public-domain translation may be included only after documented verification.

#### Discover

- Present one concise truth about God, people, faith, or the biblical story.
- Offer an optional age-adapted explanation for younger children.
- Avoid doctrinal claims that are not supported by the selected passage.

#### Do

- Give one realistic family action, creative response, service idea, or conversation activity.
- Activities should normally require common household materials or no materials.
- Clearly identify the rare activities that need preparation.

#### Pray

- Supply a short prayer direction, not a required scripted performance.
- Allow the family to add a private prayer note.
- Allow prayer items to be added to the household prayer tracker.

#### Mark complete

- Require an intentional completion action.
- Award one daily star.
- Update streaks, weekly progress, year progress, badges, and milestone messaging.
- Offer a brief celebration that does not block navigation.

## Household and profiles

The household is the primary progress owner. Profiles personalize participation without forcing separate accounts.

### Household fields

- Household ID generated locally
- Family display name
- Start date
- Current day
- Completed-day set
- Earned badges
- Current and longest streak
- Settings and accessibility preferences

### Optional member fields

- Display name or nickname
- Color/avatar choice
- Age band: young child, older child, teen, adult
- Participation stars or turn tracker

Avoid collecting legal names, birth dates, email addresses, precise locations, or information not needed for the experience.

## Year dashboard

The dashboard must answer four questions immediately:

1. Where are we?
2. What should we do next?
3. How far have we come?
4. What are we celebrating?

Required elements:

- Continue-today button
- Current day and week
- Year progress ring or bar
- Completed-days count out of 365
- Current streak and longest streak
- Weekly six- or seven-day progress strip, based on canonical content structure
- Next badge or milestone
- Quick links to journal, prayers, badges, huddles, and settings
- Calendar or journey-map view for selecting available days

Do not punish families for missed days. Use grace-oriented language and provide a clear **Continue where you left off** option.

## Weekly huddles

Each weekly huddle occurs after the associated daily sequence and must match the printed huddle.

The printable edition places a concise mini-huddle on the same page as that week's family devotional. The interactive companion provides the elaborate version with saved responses, quiz feedback, celebrations and reward unlocks.

Every huddle should include:

- Favorite story or discovery
- What the family learned about God
- A truth to remember
- A family action or service challenge
- Prayer together
- Optional cooperative quiz or matching activity
- Week-complete celebration and badge progress

Huddles must not introduce a conflicting reading order. Their week/day ranges must be calculated from canonical data rather than typed independently in multiple places.

## Quests and interactive activities

Interactive activities should reinforce the passage instead of testing obscure recall.

Supported patterns:

- Multiple-choice comprehension question
- Put story moments in order
- Match a character, promise, action, or theme
- Choose a faithful response scenario
- Family discussion spinner
- Memory-verse phrase reveal when licensing permits
- Cooperative family challenge

Rules:

- Questions must correspond to the same printed day.
- Supply a gentle explanation after each answer.
- Never shame incorrect answers.
- Do not gate daily completion behind perfect quiz performance.
- Avoid time pressure for young readers.

The weekly quiz is interactive-first. The core printable may include one sample quiz, but the production app owns all 52 quizzes so buyers receive feedback without adding 52 more required print pages.

## SOAP journal

SOAP entries are private household data.

Fields:

- Date and linked adventure day
- Scripture
- Observation
- Application
- Prayer
- Optional family insight
- Optional tags or favorite marker

Capabilities:

- Create, edit, search, and delete entries
- Filter by family member, tag, week, or month
- Export selected or all entries
- Print a clean journal view

Autosave drafts locally and visibly indicate when an entry is saved.

The SOAP journal is interactive-first. The printable bundle provides a small number of reusable SOAP templates rather than 52 near-duplicate weekly sheets.

## Prayer and praise tracker

Prayer records include:

- Request title
- Optional details
- Date added
- Person or topic tag
- Status: praying, answered, paused, archived
- Answered date
- Praise/reflection note

The interface should celebrate answered prayers without exposing private details on public or shared screens. Provide filters and a printable/exportable view.

Prayer and praise tracking is interactive-first. The printable bundle provides reusable templates and one polished sample instead of repeating the same worksheet every week.

## Badges and celebrations

Badges should encourage consistency and meaningful participation, not competition.

Initial badge set:

- First Step - complete Day 1
- One Week Together - complete the first week
- Huddle Hero - complete a weekly huddle
- Prayer Partner - record the first prayer
- SOAP Explorer - complete the first SOAP entry
- Steady Steps - seven-day streak
- Faithful Month - complete 30 days
- Quarter Journey - complete 90 days
- Halfway Celebration - complete Day 183
- New Testament Explorer and Old Testament Explorer - milestone-based
- Year of Faith - complete all 365 days

Celebrations must respect reduced-motion preferences and have a non-animated fallback.

## Certificate

After all required days are complete, generate a certificate preview with:

- Family name
- Completion date
- Product title
- Optional member names
- Signature lines

The certificate must support print and PDF export. Buyer-entered names must remain editable before export. A family should be able to regenerate its certificate without resetting progress.

## Progress rules

- Store completion as a set of stable day IDs.
- Calculate percent complete from unique completed IDs divided by 365.
- A streak is based on consecutive completion dates, with an optional grace setting.
- Repeating a day never creates duplicate progress.
- Future days may be available or gently locked based on a household setting.
- Users may revisit completed days and edit journal content.
- Resetting progress requires a deliberate confirmation and must not silently erase journals or prayers.

## Access model

Initial release may use a buyer access code as a low-friction gate. The code is not a substitute for strong security and should not protect sensitive server data.

Recommended initial model:

- Validate a product code in the client or through a minimal verification endpoint.
- Create no mandatory personal account.
- Store household data locally by default.
- Provide backup/export and restore so progress can move between devices.
- Explain that clearing browser data can remove local progress.

If cloud sync is added later, it requires a documented identity, encryption, deletion, retention, and privacy design before implementation.

## Offline and installable experience

The target is a progressive web application.

Requirements:

- Responsive mobile-first interface
- Installable manifest
- Service worker for application shell and canonical content
- Offline access to previously loaded daily content
- Clear offline status
- Deferred syncing only when cloud features exist
- No critical dependency on third-party scripts
- Fast initial load on typical mobile connections

## Backup, restore, and export

### Backup format

Export a versioned JSON file containing:

- Schema version
- Export date
- Household settings
- Profile data
- Completion records
- Badges
- SOAP entries
- Prayer and praise records
- User-created notes

Never export the buyer access code.

### Restore

- Validate schema before importing.
- Show a summary of the backup.
- Let the user merge or replace when technically safe.
- Require confirmation immediately before replacing current data.
- Preserve the original backup file unchanged.

### Human-readable exports

Support printable or PDF views for:

- SOAP entries
- Prayer and praise journal
- Progress summary
- Certificate

## Accessibility

Minimum target: WCAG 2.2 AA for core flows.

Requirements:

- Semantic headings, landmarks, buttons, and forms
- Full keyboard operation
- Visible focus states
- 4.5:1 contrast for ordinary text
- Minimum 16px body text
- Descriptive labels and validation messages
- No meaning conveyed by color alone
- Screen-reader announcements for progress and completion
- Reduced-motion support
- No autoplay audio
- Touch targets of at least 44 by 44 CSS pixels
- Captions/transcripts for future audio or video
- Plain-language instructions suitable for families

Test at 200% zoom and with common mobile screen sizes.

## Privacy and child safety

The product is used by families but should be operated by an adult household purchaser.

Non-negotiable rules:

- Collect the minimum possible data.
- Do not request a child's email address, birth date, school, location, photograph, or legal name.
- Do not include advertising, behavioral tracking, public profiles, or public chat.
- Do not transmit local journal or prayer content without explicit adult action.
- Provide clear local-data deletion and backup tools.
- Keep analytics privacy-preserving and optional if analytics are introduced.
- Document every network request.

## Content and licensing

- Scripture references may be used freely.
- Bible translation text must be public domain, licensed, or used within documented quotation limits.
- Prefer original summaries and prompts.
- Record the source and license for every audio track, font, illustration, photograph, icon set, and translation excerpt.
- Do not use generated content without theological and editorial review.
- Do not imply denominational endorsement.
- Include a content disclaimer appropriate for family devotional material.

## Technical architecture

### Initial static release

- Semantic HTML
- Modular CSS with design tokens
- Vanilla JavaScript modules or a documented lightweight framework
- Canonical JSON content loaded at runtime
- IndexedDB for journal-scale data, with localStorage permitted for small settings
- Web App Manifest and service worker
- No mandatory backend

### Suggested modules

- `contentRepository` - loads and validates canonical days and weeks
- `progressStore` - completion, streaks, milestones
- `householdStore` - household and member settings
- `journalStore` - SOAP entries and notes
- `prayerStore` - prayer and praise records
- `badgeEngine` - deterministic badge evaluation
- `backupService` - versioned export and validated restore
- `certificateService` - certificate data and print view
- `router` - accessible view navigation and history

Storage modules should expose interfaces so local storage can later be replaced with encrypted cloud sync.

## Visual system

Use the established premium family-adventure identity:

- Royal and midnight blues
- Warm gold highlights
- Sunrise gradients
- Cream writing surfaces
- Red only for meaningful emphasis
- Modern families and contemporary clothing
- Clear, generous spacing
- Decorative elements that never reduce readability

Avoid tiny text, excessive ornamental borders inside application controls, generic dashboard styling, and ancient-costume lifestyle imagery.

## Performance targets

- First meaningful screen within 2.5 seconds on a mid-range mobile device and average connection
- Core interaction response under 100ms when local
- Avoid loading all high-resolution artwork on first visit
- Lazy-load noncritical images
- Keep daily content text available even if decorative media fails

## Analytics events, if enabled

Analytics are optional and must not include journal text, prayer text, member names, or access codes.

Permitted aggregate events include:

- App opened
- Day started
- Day completed
- Huddle completed
- Badge earned
- Backup exported
- Restore succeeded or failed

Provide a documented opt-out when analytics are introduced.

## Quality assurance

### Automated checks

- Canonical JSON schema validation
- Exactly 365 unique day IDs
- Valid week/day relationships
- Required fields present and nonempty
- No duplicate daily titles unless intentional and documented
- Print/interactive alignment snapshot test
- Storage migrations and backup round-trip tests
- Badge-engine tests
- Progress and streak edge-case tests
- Accessibility linting
- Link checking

### Manual checks

- Complete representative days on phone, tablet, and desktop
- Test first day, week boundary, month/quarter milestone, Day 183, and Day 365
- Test reload and browser restart persistence
- Test offline startup and navigation
- Test backup, clear, and restore
- Test keyboard-only navigation and screen reader labels
- Test reduced motion
- Verify no buyer-facing reference to unfinished features
- Review every daily activity for age suitability, theological clarity, and materials required

## Release phases

### Phase 1 - Foundation

- Canonical 365-day data model
- Seven-day working sample
- Household onboarding
- Dashboard and daily flow
- Local progress and completion stars
- Initial documentation and repository automation

### Phase 2 - Complete year

- Load all 365 days
- Weekly huddles
- Full badges and milestone engine
- SOAP and prayer stores
- Search and filters
- Backup and restore

### Phase 3 - Production readiness

- PWA/offline support
- Certificate export
- Accessibility audit
- Content and alignment audit
- Buyer access workflow
- Cross-browser QA
- Deployment and recovery documentation

### Phase 4 - Optional expansion

- Adult-controlled cloud sync
- Multiple household devices
- Optional audio narration with licensing
- Seasonal bonus quests
- Separate premium digital faith planner

## Definition of done

The interactive companion is release-ready when:

- Exactly 365 canonical days load without validation errors.
- Every interactive day matches its printed counterpart.
- All primary flows work on current mobile and desktop browsers.
- Progress survives restart and restores from a backup.
- SOAP and prayer content remain private by default.
- Weekly huddles and badges calculate correctly.
- Day 365 unlocks the certificate.
- Core flows pass keyboard, contrast, zoom, and reduced-motion checks.
- No unlicensed content or unfinished feature claims remain.
- A production deployment and rollback process is documented and tested.
