# Asset requests for the interactive companion

Jane, these are the images and sounds that will take the app from "great" to "epic".
**The app already works without any of them**: every slot below has a painted fallback, and each file
appears automatically the moment it exists. Generate in the order listed (highest impact first).

**How to deliver:** drop everything into a folder called `_incoming` at the top of the repository
(`365-Day-Family-Bible-Adventure\_incoming\`), any file format (PNG/JPG/WAV/MP3), and tell me. I resize,
convert to small web files, loudness-match the audio and wire them in. `_incoming` is never published.

Please note the **source and licence** for every music track and sound (e.g. "Epidemic Sound, my subscription",
"Suno, paid plan", "ElevenLabs, my voice"). I record them in `ASSET_LEDGER.md` as the product spec requires.

---

## Locked visual style (paste this into every image prompt)

> Vibrant painterly storybook realism, premium illuminated-manuscript feeling, cinematic golden-hour light,
> sapphire and midnight blue skies, antique gold highlights, parchment ivory, emerald and coral accents,
> rich detail, joyful and reverent mood, matching the approved 365-Day Family Bible Adventure cover
> (attach `production/source-ai/001-thank-you-cover.png` and `production/source-ai/day-001-light-breaks-in.png`
> as style references). **No text, no letters, no logos, no borders, no watermark, no frame.**
> Bible-story figures may wear historically inspired clothing; any modern family wears present-day clothing.

---

## 1. App icon (top priority, 1 image)

- **File:** `icon.png`, 1024 Ã— 1024, square
- **Prompt:** "App icon for a family Bible adventure: a radiant golden sunrise breaking over an open Bible on a
  midnight-blue starry background, a single bright star above it, bold simple shapes that read clearly at
  48 pixels, centred subject with generous padding, [locked style], no text."
- I make the 192/512/maskable/Apple sizes from it. (The current icon is a temporary crop of the cover.)

## 2. Realm landscapes (4 images: the biggest visual upgrade)

These fill the dashboard quest card, the journey map header and the daily-quest banner.
- **Files:** `realm-1.png` â€¦ `realm-4.png`, **2400 Ã— 1200** (2:1 landscape)
- Keep the main subject in the **centre 60%** and the **bottom 30% calm** (titles sit there).

| File | Prompt (add the locked style) |
| --- | --- |
| `realm-1` | "Epic panoramic dawn over the garden of creation: waterfalls, a winding river, lion resting beside a lamb, deer, lush emerald valleys, a rainbow and Noah's ark far on a distant hill, sunrise rays fanning across the sky." |
| `realm-2` | "Epic panoramic sunset over the kingdom of Israel: a golden walled city of Jerusalem with a temple on a hill, a shepherd's field with sheep in the foreground, purple mountains, a prophet's silhouette on a far ridge, warm coral sky." |
| `realm-3` | "Epic panoramic sunrise over the Sea of Galilee: a small wooden fishing boat with a sail on shimmering water, green hills, a distant hilltop with three crosses in soft silhouette, an empty garden tomb glowing with light at the edge, hopeful morning sky." |
| `realm-4` | "Epic panoramic vision of new creation: a radiant golden heavenly city above luminous clouds, a crystal river flowing from it, trees with fruit along the banks, doves, sunrise colours of gold, rose and violet, sense of joyful hope." |

## 3. Gate / welcome hero (1â€“2 images)

- **Files:** `gate-wide.png` 2400 Ã— 1350 and (optional) `gate-tall.png` 1350 Ã— 2400
- **Prompt:** "A joyful modern family (mother, father, three children of different ages, present-day casual
  clothing) leaning together over a glowing open Bible outdoors at golden hour, Bible-story landmarks
  softly visible in the dreamy background (Noah's ark, a shepherd's hill, a sea with a boat, a golden city),
  [locked style], faces turned toward the Bible, room above their heads for a title, no text."

## 4. Badge medallions (13 images)

- **Files:** `badge-<key>.png`, 1024 Ã— 1024, **transparent background** (or plain white and I'll cut it out)
- **Shared prompt:** "A single ornate circular medallion badge for a children's Bible adventure app,
  embossed metal with an enamel centre, a short ribbon hanging below, centred, [metal] finish, symbol:
  [symbol], glossy, collectible game-achievement style, no text, transparent background."

| File | Metal | Symbol |
| --- | --- | --- |
| `badge-first-step.png` | bronze | a small glowing footprint on a path |
| `badge-one-week.png` | bronze | seven small stars in a circle |
| `badge-huddle-hero.png` | bronze | a cosy campfire with sparks |
| `badge-prayer-partner.png` | bronze | two hands folded in prayer |
| `badge-soap-explorer.png` | bronze | an unrolled scroll and quill |
| `badge-steady-steps.png` | silver | a bright flame |
| `badge-answered.png` | silver | a sunrise over hills |
| `badge-faithful-month.png` | silver | a crescent moon with stars |
| `badge-quarter-journey.png` | gold | a compass rose |
| `badge-ot-explorer.png` | gold | two stone tablets |
| `badge-halfway.png` | gold | a mountain with a flag at the summit |
| `badge-nt-explorer.png` | gold | a dove with an olive branch |
| `badge-year-of-faith.png` | radiant rainbow-gold | a jewelled crown with light rays |

## 5. Week banners (52 images, in 4 batches by realm)

Each week's huddle and daily quest uses its own banner (falls back to the realm landscape).
- **Files:** `week-01.png` â€¦ `week-52.png`, **2000 Ã— 1000** (2:1), subject centred, calm bottom third
- **Prompt:** "Cinematic storybook illustration of [ONE HERO MOMENT from the stories below], [locked style],
  wide landscape composition, no text."
- Pick the most visual moment of the week. Avoid frightening violence (for example, show David
  facing Goliath, not the defeat; show the empty tomb rather than the crucifixion itself).

#### Realm 1 · Beginnings & Promise (weeks 1–13)

| File | Week theme | Stories that week (pick one hero moment) |
| --- | --- | --- |
| `week-01.webp` | Creation and Wonder | Light Breaks In; A World Full of Life; Made in God's Image; The Gift of Rest; A Garden Home; Made for Relationship; Wonder at the Creator |
| `week-02.webp` | Brokenness and Promise | The First Wrong Choice; A Promise of Rescue; Guarding the Heart; Walking with God; Noah Listens; Safe Through the Storm; The Rainbow Promise |
| `week-03.webp` | Abraham Trusts God | Go to a New Land; God's Promise Under the Stars; A New Name and Calling; Welcome at the Tent; Praying for Others; The Long-Awaited Son; Trust on the Mountain |
| `week-04.webp` | Isaac and Jacob | A Bride for Isaac; Two Very Different Brothers; A Stolen Blessing; A Stairway Dream; God Meets Jacob Again; Brothers Reunited; Returning to Bethel |
| `week-05.webp` | Joseph and Providence | Dreams and Jealous Brothers; Sold but Not Forgotten; Faithful in a Hard Place; Dreams in Prison; Wisdom Before Pharaoh; The Brothers Return; Forgiveness and Reunion |
| `week-06.webp` | Moses Is Called | A Baby in a Basket; Moses Runs Away; The Burning Bush; What Is in Your Hand?; Return to Egypt; When Obedience Feels Hard; God Remembers His Promise |
| `week-07.webp` | Freedom from Egypt | God Confronts Pharaoh; Signs of God's Power; A Night of Rescue; Leaving Slavery Behind; Trapped by the Sea; A Path Through the Water; A Song of Freedom |
| `week-08.webp` | Learning to Trust | Bitter Water Made Sweet; Bread from Heaven; Water from the Rock; Friends Hold Up Moses' Hands; Wise Help from Jethro; Meeting God at Sinai; Remembering the Journey |
| `week-09.webp` | Covenant and Worship | Love God First; Love Your Neighbor; A Place for God's Presence; Gifts for the Tabernacle; Skilled Hands at Work; God's Glory Fills the Tent; A Blessing for God's People |
| `week-10.webp` | Courage to Enter | Twelve Spies; Joshua and Caleb Believe; Moses Passes the Torch; Be Strong and Courageous; Rahab Chooses Faith; Crossing the Jordan; Remembering with Stones |
| `week-11.webp` | Joshua, Judges, and Ruth | Jericho's Walls Fall; Choose Whom You Will Serve; Deborah Leads with Courage; Gideon's Small Army; Samson's Strength and Weakness; Ruth Stays with Naomi; Kindness in Boaz's Field |
| `week-12.webp` | Samuel and Saul | Hannah Prays; Samuel Hears God's Voice; Israel Asks for a King; Saul Is Chosen; A Costly Impatient Choice; Jonathan Acts in Faith; Obedience from the Heart |
| `week-13.webp` | David's Brave Beginning | The Shepherd Is Chosen; David Serves Saul; Facing a Giant; Faith Before the Battle; Jonathan's Loyal Friendship; David Spares Saul; Waiting for God's Timing |

#### Realm 2 · Kingdom & Prophets (weeks 14–26)

| File | Week theme | Stories that week (pick one hero moment) |
| --- | --- | --- |
| `week-14.webp` | David the King | A King Who Seeks God; Celebrating Before the Lord; God's Promise to David; Kindness to Mephibosheth; David's Serious Sin; A Prophet Tells the Truth; A Prayer of Repentance |
| `week-15.webp` | Songs for Every Season | The Lord Our Shepherd; Safe in God's Care; Thirsting for God; When Fear Comes; A Clean Heart; Counting God's Blessings; Let Everything Praise |
| `week-16.webp` | Solomon and Wisdom | Solomon Asks for Wisdom; A Wise Decision; Building the Temple; A Prayer of Dedication; The Queen of Sheba Visits; A Heart Pulled Away; Trust God with Your Path |
| `week-17.webp` | A Divided Kingdom | A Harsh Answer Divides; Golden Calves and False Worship; A Prophet Speaks Up; Asa Seeks the Lord; Jehoshaphat Faces a Crisis; The Battle Belongs to God; A Heart Fully Committed |
| `week-18.webp` | Elijah and Bold Faith | Fed by Ravens; A Widow Shares Her Last Meal; Life Restored; Fire on Mount Carmel; Running from Fear; God's Gentle Whisper; Elisha Answers the Call |
| `week-19.webp` | Elisha and Compassion | The River Parts; Oil That Does Not Run Out; A Room for the Prophet; A Child Restored; Naaman Is Healed; An Axe Head Floats; Eyes Opened to God's Army |
| `week-20.webp` | Isaiah's Vision of Hope | Holy, Holy, Holy; A Sign of Immanuel; A Child Who Brings Light; A Peaceful Kingdom; Strength for the Weary; The Servant Who Suffers; Good News for the Brokenhearted |
| `week-21.webp` | Jeremiah and Faithfulness | Called Before Birth; The Broken Cistern; The Potter and the Clay; A Fire in the Bones; Seek the Good of the City; A New Covenant; Great Is Your Faithfulness |
| `week-22.webp` | Daniel in Exile | A Different Kind of Diet; A Dream Revealed; A Kingdom That Will Last; The Fiery Furnace; Writing on the Wall; Prayer Despite the Law; Safe in the Lions' Den |
| `week-23.webp` | Esther for Such a Time | A New Queen; Mordecai Uncovers a Plot; A Dangerous Decree; For Such a Time as This; Esther Approaches the King; The Tables Turn; A Celebration of Rescue |
| `week-24.webp` | Returning and Rebuilding | A Door Opens to Return; The Altar Is Rebuilt; Joy and Tears at the Foundation; Nehemiah Hears the News; Permission to Rebuild; Building Side by Side; The Word Read Aloud |
| `week-25.webp` | Voices of the Prophets | Let Justice Roll; What Does God Require?; Jonah Runs Away; A Second Chance; God's Compassion for a City; Rejoice Even in Trouble; God Rejoices Over His People |
| `week-26.webp` | Waiting for the Messiah | A Ruler from Bethlehem; The King Comes Humbly; The Messenger Prepares the Way; A Sunrise of Hope; Remembering God's Promise; Longing for Rescue; The Story Is Ready |

#### Realm 3 · Jesus Comes Near (weeks 27–39)

| File | Week theme | Stories that week (pick one hero moment) |
| --- | --- | --- |
| `week-27.webp` | Jesus Is Born | An Angel Visits Zechariah; Mary Says Yes to God; Mary's Song of Praise; John Is Born; The Savior in a Manger; Simeon and Anna Rejoice; Visitors from the East |
| `week-28.webp` | Preparing the Way | Jesus Grows in Wisdom; John Calls People to Change; Jesus Is Baptized; Jesus Resists Temptation; Good News in Nazareth; The First Disciples Follow; Water Becomes Wine |
| `week-29.webp` | The Kingdom Comes Near | Fishers of People; Blessed in God's Kingdom; Salt and Light; Love Your Enemies; Treasure That Lasts; A Strong Foundation; A Centurion's Faith |
| `week-30.webp` | Signs and Wonders | A Man Lowered Through the Roof; Peace in the Storm; Freedom for a Tormented Man; A Desperate Father's Faith; Five Thousand Are Fed; Walking on the Water; Eyes Opened |
| `week-31.webp` | Following Jesus | Matthew Leaves His Table; Sent Out Together; Who Do You Say I Am?; Take Up Your Cross; The Greatest Serves; A Rich Young Man's Choice; Leaving Everything to Follow |
| `week-32.webp` | Jesus Welcomes People | A Leper Is Welcomed; Dinner with Outsiders; The Widow's Son; A Woman Finds Forgiveness; Children Come to Jesus; Zacchaeus Comes Down; A Samaritan Gives Thanks |
| `week-33.webp` | Stories of the Kingdom | Four Kinds of Soil; A Tiny Seed Grows; Treasure Worth Everything; The Neighbor Who Stopped; The Lost Sheep; The Lost Son Comes Home; Two Builders and One Choice |
| `week-34.webp` | Prayer and Worship | Teach Us to Pray; A Friend Who Keeps Asking; The Pharisee and the Tax Collector; Mary Sits and Listens; Worship in Spirit and Truth; Jesus Gives Thanks; A Quiet Place to Pray |
| `week-35.webp` | The Son of God Revealed | Glory on the Mountain; Living Water; The Good Shepherd; Lazarus Is Called Out; The Resurrection and the Life; A Costly Gift of Worship; Believe in the Light |
| `week-36.webp` | The Road to Jerusalem | Setting His Face toward Jerusalem; The Narrow Door; Counting the Cost; A Persistent Widow; A Blind Man Calls Out; A King on a Donkey; A House of Prayer |
| `week-37.webp` | The Cross and Sacrificial Love | A Servant Washes Feet; A New Command; The Last Supper; Prayer in the Garden; Peter Denies Jesus; Jesus Is Crucified; The Tomb Is Sealed |
| `week-38.webp` | Jesus Is Alive | The Empty Tomb; Walking to Emmaus; Peace in the Locked Room; Thomas Sees and Believes; Breakfast by the Sea; Peter Is Restored; Sent to Make Disciples |
| `week-39.webp` | The Ascended King | Wait for the Promise; United in Prayer; The Spirit Comes; Peter Shares the Good News; A New Kind of Community; Healing at the Temple Gate; Courage Before the Council |

#### Realm 4 · Church & New Creation (weeks 40–52)

| File | Week theme | Stories that week (pick one hero moment) |
| --- | --- | --- |
| `week-40.webp` | Life in the Early Church | Sharing with Open Hands; Truth Matters; Choosing Seven Servants; Stephen Sees God's Glory; Good News in Samaria; An Ethiopian Finds Understanding; Tabitha Serves with Love |
| `week-41.webp` | Paul Meets Jesus | A Light on the Road; Ananias Says Yes; Saul Begins to Preach; Peter's Vision; Good News for Cornelius; The Church Prays for Peter; Sent on Mission |
| `week-42.webp` | Mission Across the World | Lydia Opens Her Home; Songs in Prison; Searching the Scriptures; Paul in Athens; Encouraged in Corinth; A Riot in Ephesus; Shipwreck and Safe Arrival |
| `week-43.webp` | Grace in Romans | The Gospel Is God's Power; All Need Grace; Peace with God; Alive to God; No Condemnation; Nothing Can Separate Us; A Living Sacrifice |
| `week-44.webp` | A Loving Church | One Body, Many Parts; The Most Excellent Way; Build Others Up; The Hope of Resurrection; Comfort for the Hurting; Treasure in Jars of Clay; Cheerful Generosity |
| `week-45.webp` | Freedom and New Identity | Grace, Not Earning; Children of Promise; Freedom That Serves; Fruit of the Spirit; Chosen and Adopted; Saved for Good Works; Strong in God's Armor |
| `week-46.webp` | Joy and Christlike Character | Joy in Every Circumstance; The Mind of Christ; Shine Like Stars; Pressing toward the Goal; Peace for Anxious Hearts; Jesus Holds All Things Together; Clothed with Compassion |
| `week-47.webp` | Faithful Leadership | Encourage One Another; A Sincere Faith; Pass the Truth Along; Scripture Equips Us; Finish the Race; An Example in Speech and Life; Grace Teaches Us |
| `week-48.webp` | Jesus Our Better Hope | God Speaks through the Son; Jesus Understands Our Weakness; An Anchor for the Soul; A New and Living Way; Faith That Keeps Going; Surrounded by Witnesses; A Kingdom That Cannot Be Shaken |
| `week-49.webp` | Faith in Everyday Life | Joy in Trials; Doers of the Word; No Favoritism; Faith That Acts; Words That Bring Life; Wisdom from Above; Cast Your Cares on God |
| `week-50.webp` | Love, Truth, and Assurance | Walking in the Light; Known and Forgiven; Children of God; Love in Action; Test What You Hear; Perfect Love Drives Out Fear; Walking in Truth |
| `week-51.webp` | Hope in Revelation | A Vision of the Risen Jesus; Return to Your First Love; A Door Open in Heaven; The Lamb Is Worthy; A Multitude from Every Nation; The Defeat of Evil; All Things Made New |
| `week-52.webp` | The Whole Story | The Creator's Good Beginning; The Promise Begins; A People Set Free; A King from David's Line; God Comes Near in Jesus; The Cross and Empty Tomb; A City Filled with God's Light |

---

## 6. Music (4 loops)

Gentle, family-friendly, instrumental only (no lyrics). Seamless loops are best; I can trim loop points.
MP3 or WAV, 2â€“3 minutes each. I loudness-match them so nothing blares.

| File | Where it plays | Brief |
| --- | --- | --- |
| `home.mp3` | Dashboard, journey map, journal | "Warm, wonder-filled orchestral ambient: soft strings, harp and piano, hopeful sunrise feeling, slow, 70 BPM, no drums." |
| `quest.mp3` | During the daily Read/Discover/Talk/Do/Pray steps | "Very soft reflective underscore for reading aloud: sustained pads and gentle piano, no melody that competes with voices, calm, 60 BPM." |
| `huddle.mp3` | Weekly family huddle | "Cosy campfire acoustic guitar and light hand percussion, warm and joyful, family gathering, 90 BPM." |
| `celebrate.mp3` | Certificate and year-end finale | "Triumphant cinematic orchestral fanfare and celebration: brass, choir 'ahh', timpani, joyful, 30â€“60 seconds." |

## 7. Sound effects (optional upgrades, 4 files)

The app already uses your sounds from the Moses game and Survey Showdown. These would make key moments signature:

| File | Moment | Brief |
| --- | --- | --- |
| `seal.mp3` | Pressing "Mark Day complete" | "A satisfying wax-seal stamp thump followed by a magical golden shimmer, under 1.5 s." |
| `step.mp3` | Moving between steps | "Soft parchment page-turn with a tiny sparkle, under 0.6 s." |
| `unlock.mp3` | Badge unlocked | "Bright achievement unlock: rising harp gliss into a chime burst, about 2 s." |
| `whoosh.mp3` | Opening the journey map | "Gentle airy whoosh, under 0.8 s." |

## 8. Narration (optional, 8 short lines)

Warm, friendly adult narrator (your own voice is perfect). One file per line.

| File | Script |
| --- | --- |
| `vo-welcome.mp3` | "Welcome, adventurers! Your family's journey through the whole Bible story begins today." |
| `vo-welcome-back.mp3` | "Welcome back, family! Let's pick up right where you left off." |
| `vo-day-complete.mp3` | "Wonderful! Another star for your family's journey." |
| `vo-week-complete.mp3` | "You finished the whole week! Gather around for your family huddle." |
| `vo-huddle.mp3` | "Great huddle, family. What a week together in God's Word!" |
| `vo-badge.mp3` | "You've unlocked a brand-new badge!" |
| `vo-halfway.mp3` | "Halfway there! One hundred eighty-three days in God's Word together. Keep going!" |
| `vo-finale.mp3` | "You did it! Three hundred sixty-five days in God's Word together. Let's celebrate!" |
