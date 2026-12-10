import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "year-plan.json"


WEEKS = [
    ("Creation and Wonder", "God creates with wisdom and love", [
        ("Light Breaks In", "Genesis 1:1-5"), ("A World Full of Life", "Genesis 1:6-25"),
        ("Made in God's Image", "Genesis 1:26-31"), ("The Gift of Rest", "Genesis 2:1-3"),
        ("A Garden Home", "Genesis 2:4-17"), ("Made for Relationship", "Genesis 2:18-25"),
        ("Wonder at the Creator", "Psalm 8"),
    ]),
    ("Brokenness and Promise", "God seeks, judges, and promises rescue", [
        ("The First Wrong Choice", "Genesis 3:1-13"), ("A Promise of Rescue", "Genesis 3:14-24"),
        ("Guarding the Heart", "Genesis 4:1-16"), ("Walking with God", "Genesis 5:21-24"),
        ("Noah Listens", "Genesis 6:9-22"), ("Safe Through the Storm", "Genesis 7:1-24"),
        ("The Rainbow Promise", "Genesis 8:15-9:17"),
    ]),
    ("Abraham Trusts God", "Faith follows God's call and promise", [
        ("Go to a New Land", "Genesis 12:1-9"), ("God's Promise Under the Stars", "Genesis 15:1-6"),
        ("A New Name and Calling", "Genesis 17:1-8"), ("Welcome at the Tent", "Genesis 18:1-15"),
        ("Praying for Others", "Genesis 18:16-33"), ("The Long-Awaited Son", "Genesis 21:1-7"),
        ("Trust on the Mountain", "Genesis 22:1-19"),
    ]),
    ("Isaac and Jacob", "God remains faithful through imperfect families", [
        ("A Bride for Isaac", "Genesis 24:1-27"), ("Two Very Different Brothers", "Genesis 25:19-34"),
        ("A Stolen Blessing", "Genesis 27:1-29"), ("A Stairway Dream", "Genesis 28:10-22"),
        ("God Meets Jacob Again", "Genesis 32:22-32"), ("Brothers Reunited", "Genesis 33:1-17"),
        ("Returning to Bethel", "Genesis 35:1-15"),
    ]),
    ("Joseph and Providence", "God works through hardship for good", [
        ("Dreams and Jealous Brothers", "Genesis 37:1-11"), ("Sold but Not Forgotten", "Genesis 37:12-36"),
        ("Faithful in a Hard Place", "Genesis 39:1-23"), ("Dreams in Prison", "Genesis 40:1-23"),
        ("Wisdom Before Pharaoh", "Genesis 41:1-40"), ("The Brothers Return", "Genesis 42:1-24"),
        ("Forgiveness and Reunion", "Genesis 45:1-15"),
    ]),
    ("Moses Is Called", "God sees suffering and equips ordinary people", [
        ("A Baby in a Basket", "Exodus 1:22-2:10"), ("Moses Runs Away", "Exodus 2:11-25"),
        ("The Burning Bush", "Exodus 3:1-15"), ("What Is in Your Hand?", "Exodus 4:1-17"),
        ("Return to Egypt", "Exodus 4:18-31"), ("When Obedience Feels Hard", "Exodus 5:1-23"),
        ("God Remembers His Promise", "Exodus 6:1-13"),
    ]),
    ("Freedom from Egypt", "God rescues and makes a way", [
        ("God Confronts Pharaoh", "Exodus 7:1-13"), ("Signs of God's Power", "Exodus 8:1-19"),
        ("A Night of Rescue", "Exodus 12:1-28"), ("Leaving Slavery Behind", "Exodus 12:29-42"),
        ("Trapped by the Sea", "Exodus 14:1-14"), ("A Path Through the Water", "Exodus 14:15-31"),
        ("A Song of Freedom", "Exodus 15:1-21"),
    ]),
    ("Learning to Trust", "God provides in the wilderness", [
        ("Bitter Water Made Sweet", "Exodus 15:22-27"), ("Bread from Heaven", "Exodus 16:1-21"),
        ("Water from the Rock", "Exodus 17:1-7"), ("Friends Hold Up Moses' Hands", "Exodus 17:8-16"),
        ("Wise Help from Jethro", "Exodus 18:13-27"), ("Meeting God at Sinai", "Exodus 19:1-20"),
        ("Remembering the Journey", "Deuteronomy 8:1-18"),
    ]),
    ("Covenant and Worship", "God teaches His people how to live near Him", [
        ("Love God First", "Exodus 20:1-11"), ("Love Your Neighbor", "Exodus 20:12-21"),
        ("A Place for God's Presence", "Exodus 25:1-9"), ("Gifts for the Tabernacle", "Exodus 35:20-29"),
        ("Skilled Hands at Work", "Exodus 36:1-7"), ("God's Glory Fills the Tent", "Exodus 40:34-38"),
        ("A Blessing for God's People", "Numbers 6:22-27"),
    ]),
    ("Courage to Enter", "God leads His people into a new season", [
        ("Twelve Spies", "Numbers 13:17-33"), ("Joshua and Caleb Believe", "Numbers 14:1-9"),
        ("Moses Passes the Torch", "Deuteronomy 31:1-8"), ("Be Strong and Courageous", "Joshua 1:1-9"),
        ("Rahab Chooses Faith", "Joshua 2:1-21"), ("Crossing the Jordan", "Joshua 3:1-17"),
        ("Remembering with Stones", "Joshua 4:1-24"),
    ]),
    ("Joshua, Judges, and Ruth", "Faithful choices matter in unsettled times", [
        ("Jericho's Walls Fall", "Joshua 6:1-20"), ("Choose Whom You Will Serve", "Joshua 24:14-28"),
        ("Deborah Leads with Courage", "Judges 4:4-16"), ("Gideon's Small Army", "Judges 7:1-22"),
        ("Samson's Strength and Weakness", "Judges 16:15-31"), ("Ruth Stays with Naomi", "Ruth 1:6-18"),
        ("Kindness in Boaz's Field", "Ruth 2:1-13"),
    ]),
    ("Samuel and Saul", "Listening and obedience are better than appearances", [
        ("Hannah Prays", "1 Samuel 1:9-20"), ("Samuel Hears God's Voice", "1 Samuel 3:1-21"),
        ("Israel Asks for a King", "1 Samuel 8:1-22"), ("Saul Is Chosen", "1 Samuel 10:17-27"),
        ("A Costly Impatient Choice", "1 Samuel 13:5-14"), ("Jonathan Acts in Faith", "1 Samuel 14:1-15"),
        ("Obedience from the Heart", "1 Samuel 15:17-29"),
    ]),
    ("David's Brave Beginning", "God looks at the heart", [
        ("The Shepherd Is Chosen", "1 Samuel 16:1-13"), ("David Serves Saul", "1 Samuel 16:14-23"),
        ("Facing a Giant", "1 Samuel 17:1-26"), ("Faith Before the Battle", "1 Samuel 17:32-49"),
        ("Jonathan's Loyal Friendship", "1 Samuel 18:1-9"), ("David Spares Saul", "1 Samuel 24:1-22"),
        ("Waiting for God's Timing", "Psalm 27"),
    ]),
    ("David the King", "Leadership requires courage, humility, and repentance", [
        ("A King Who Seeks God", "2 Samuel 5:1-12"), ("Celebrating Before the Lord", "2 Samuel 6:12-23"),
        ("God's Promise to David", "2 Samuel 7:1-17"), ("Kindness to Mephibosheth", "2 Samuel 9:1-13"),
        ("David's Serious Sin", "2 Samuel 11:1-27"), ("A Prophet Tells the Truth", "2 Samuel 12:1-14"),
        ("A Prayer of Repentance", "Psalm 51:1-17"),
    ]),
    ("Songs for Every Season", "God welcomes honest worship", [
        ("The Lord Our Shepherd", "Psalm 23"), ("Safe in God's Care", "Psalm 46"),
        ("Thirsting for God", "Psalm 42"), ("When Fear Comes", "Psalm 56"),
        ("A Clean Heart", "Psalm 51"), ("Counting God's Blessings", "Psalm 103"),
        ("Let Everything Praise", "Psalm 150"),
    ]),
    ("Solomon and Wisdom", "Wisdom begins with listening to God", [
        ("Solomon Asks for Wisdom", "1 Kings 3:3-15"), ("A Wise Decision", "1 Kings 3:16-28"),
        ("Building the Temple", "1 Kings 6:1-14"), ("A Prayer of Dedication", "1 Kings 8:22-30"),
        ("The Queen of Sheba Visits", "1 Kings 10:1-13"), ("A Heart Pulled Away", "1 Kings 11:1-13"),
        ("Trust God with Your Path", "Proverbs 3:1-12"),
    ]),
    ("A Divided Kingdom", "Pride divides, but God continues to call", [
        ("A Harsh Answer Divides", "1 Kings 12:1-20"), ("Golden Calves and False Worship", "1 Kings 12:25-33"),
        ("A Prophet Speaks Up", "1 Kings 13:1-10"), ("Asa Seeks the Lord", "2 Chronicles 14:1-15"),
        ("Jehoshaphat Faces a Crisis", "2 Chronicles 20:1-19"), ("The Battle Belongs to God", "2 Chronicles 20:20-30"),
        ("A Heart Fully Committed", "2 Chronicles 16:7-9"),
    ]),
    ("Elijah and Bold Faith", "God is present in power and in quietness", [
        ("Fed by Ravens", "1 Kings 17:1-7"), ("A Widow Shares Her Last Meal", "1 Kings 17:8-16"),
        ("Life Restored", "1 Kings 17:17-24"), ("Fire on Mount Carmel", "1 Kings 18:20-39"),
        ("Running from Fear", "1 Kings 19:1-8"), ("God's Gentle Whisper", "1 Kings 19:9-18"),
        ("Elisha Answers the Call", "1 Kings 19:19-21"),
    ]),
    ("Elisha and Compassion", "God's power serves people in practical need", [
        ("The River Parts", "2 Kings 2:1-14"), ("Oil That Does Not Run Out", "2 Kings 4:1-7"),
        ("A Room for the Prophet", "2 Kings 4:8-17"), ("A Child Restored", "2 Kings 4:18-37"),
        ("Naaman Is Healed", "2 Kings 5:1-15"), ("An Axe Head Floats", "2 Kings 6:1-7"),
        ("Eyes Opened to God's Army", "2 Kings 6:8-23"),
    ]),
    ("Isaiah's Vision of Hope", "The holy God promises comfort and a coming King", [
        ("Holy, Holy, Holy", "Isaiah 6:1-8"), ("A Sign of Immanuel", "Isaiah 7:10-16"),
        ("A Child Who Brings Light", "Isaiah 9:1-7"), ("A Peaceful Kingdom", "Isaiah 11:1-10"),
        ("Strength for the Weary", "Isaiah 40:27-31"), ("The Servant Who Suffers", "Isaiah 52:13-53:12"),
        ("Good News for the Brokenhearted", "Isaiah 61:1-4"),
    ]),
    ("Jeremiah and Faithfulness", "God stays faithful when His people wander", [
        ("Called Before Birth", "Jeremiah 1:4-10"), ("The Broken Cistern", "Jeremiah 2:9-13"),
        ("The Potter and the Clay", "Jeremiah 18:1-12"), ("A Fire in the Bones", "Jeremiah 20:7-13"),
        ("Seek the Good of the City", "Jeremiah 29:1-14"), ("A New Covenant", "Jeremiah 31:31-34"),
        ("Great Is Your Faithfulness", "Lamentations 3:19-33"),
    ]),
    ("Daniel in Exile", "Faithfulness can flourish in a foreign place", [
        ("A Different Kind of Diet", "Daniel 1:1-21"), ("A Dream Revealed", "Daniel 2:14-30"),
        ("A Kingdom That Will Last", "Daniel 2:31-49"), ("The Fiery Furnace", "Daniel 3:8-30"),
        ("Writing on the Wall", "Daniel 5:13-31"), ("Prayer Despite the Law", "Daniel 6:1-17"),
        ("Safe in the Lions' Den", "Daniel 6:18-28"),
    ]),
    ("Esther for Such a Time", "Courage uses influence to protect others", [
        ("A New Queen", "Esther 2:1-18"), ("Mordecai Uncovers a Plot", "Esther 2:19-23"),
        ("A Dangerous Decree", "Esther 3:1-15"), ("For Such a Time as This", "Esther 4:1-17"),
        ("Esther Approaches the King", "Esther 5:1-8"), ("The Tables Turn", "Esther 7:1-10"),
        ("A Celebration of Rescue", "Esther 9:20-32"),
    ]),
    ("Returning and Rebuilding", "God restores worship, community, and purpose", [
        ("A Door Opens to Return", "Ezra 1:1-11"), ("The Altar Is Rebuilt", "Ezra 3:1-6"),
        ("Joy and Tears at the Foundation", "Ezra 3:7-13"), ("Nehemiah Hears the News", "Nehemiah 1:1-11"),
        ("Permission to Rebuild", "Nehemiah 2:1-10"), ("Building Side by Side", "Nehemiah 3:1-12"),
        ("The Word Read Aloud", "Nehemiah 8:1-12"),
    ]),
    ("Voices of the Prophets", "God desires justice, mercy, and wholehearted worship", [
        ("Let Justice Roll", "Amos 5:18-24"), ("What Does God Require?", "Micah 6:6-8"),
        ("Jonah Runs Away", "Jonah 1:1-17"), ("A Second Chance", "Jonah 3:1-10"),
        ("God's Compassion for a City", "Jonah 4:1-11"), ("Rejoice Even in Trouble", "Habakkuk 3:17-19"),
        ("God Rejoices Over His People", "Zephaniah 3:14-20"),
    ]),
    ("Waiting for the Messiah", "God's promises prepare the way for Jesus", [
        ("A Ruler from Bethlehem", "Micah 5:1-5"), ("The King Comes Humbly", "Zechariah 9:9-12"),
        ("The Messenger Prepares the Way", "Malachi 3:1-4"), ("A Sunrise of Hope", "Malachi 4:1-6"),
        ("Remembering God's Promise", "Psalm 89:1-4,19-29"), ("Longing for Rescue", "Psalm 130"),
        ("The Story Is Ready", "Luke 1:1-4"),
    ]),
    ("Jesus Is Born", "God comes near in humility and joy", [
        ("An Angel Visits Zechariah", "Luke 1:5-25"), ("Mary Says Yes to God", "Luke 1:26-38"),
        ("Mary's Song of Praise", "Luke 1:39-56"), ("John Is Born", "Luke 1:57-80"),
        ("The Savior in a Manger", "Luke 2:1-20"), ("Simeon and Anna Rejoice", "Luke 2:21-38"),
        ("Visitors from the East", "Matthew 2:1-12"),
    ]),
    ("Preparing the Way", "Jesus begins His mission in the Father's love", [
        ("Jesus Grows in Wisdom", "Luke 2:41-52"), ("John Calls People to Change", "Matthew 3:1-12"),
        ("Jesus Is Baptized", "Matthew 3:13-17"), ("Jesus Resists Temptation", "Matthew 4:1-11"),
        ("Good News in Nazareth", "Luke 4:14-30"), ("The First Disciples Follow", "John 1:35-51"),
        ("Water Becomes Wine", "John 2:1-12"),
    ]),
    ("The Kingdom Comes Near", "Jesus announces God's reign in words and actions", [
        ("Fishers of People", "Matthew 4:18-25"), ("Blessed in God's Kingdom", "Matthew 5:1-12"),
        ("Salt and Light", "Matthew 5:13-16"), ("Love Your Enemies", "Matthew 5:38-48"),
        ("Treasure That Lasts", "Matthew 6:19-34"), ("A Strong Foundation", "Matthew 7:24-29"),
        ("A Centurion's Faith", "Matthew 8:5-13"),
    ]),
    ("Signs and Wonders", "Jesus has authority over sickness, storms, and fear", [
        ("A Man Lowered Through the Roof", "Mark 2:1-12"), ("Peace in the Storm", "Mark 4:35-41"),
        ("Freedom for a Tormented Man", "Mark 5:1-20"), ("A Desperate Father's Faith", "Mark 5:21-43"),
        ("Five Thousand Are Fed", "John 6:1-15"), ("Walking on the Water", "Matthew 14:22-33"),
        ("Eyes Opened", "John 9:1-12,35-41"),
    ]),
    ("Following Jesus", "Disciples learn trust, surrender, and service", [
        ("Matthew Leaves His Table", "Matthew 9:9-13"), ("Sent Out Together", "Luke 9:1-6"),
        ("Who Do You Say I Am?", "Matthew 16:13-20"), ("Take Up Your Cross", "Mark 8:31-38"),
        ("The Greatest Serves", "Mark 9:33-37"), ("A Rich Young Man's Choice", "Mark 10:17-31"),
        ("Leaving Everything to Follow", "Luke 18:28-30"),
    ]),
    ("Jesus Welcomes People", "Compassion crosses barriers and restores dignity", [
        ("A Leper Is Welcomed", "Mark 1:40-45"), ("Dinner with Outsiders", "Luke 5:27-32"),
        ("The Widow's Son", "Luke 7:11-17"), ("A Woman Finds Forgiveness", "Luke 7:36-50"),
        ("Children Come to Jesus", "Mark 10:13-16"), ("Zacchaeus Comes Down", "Luke 19:1-10"),
        ("A Samaritan Gives Thanks", "Luke 17:11-19"),
    ]),
    ("Stories of the Kingdom", "Jesus' parables invite changed hearts", [
        ("Four Kinds of Soil", "Matthew 13:1-23"), ("A Tiny Seed Grows", "Matthew 13:31-35"),
        ("Treasure Worth Everything", "Matthew 13:44-46"), ("The Neighbor Who Stopped", "Luke 10:25-37"),
        ("The Lost Sheep", "Luke 15:1-7"), ("The Lost Son Comes Home", "Luke 15:11-32"),
        ("Two Builders and One Choice", "Luke 14:25-35"),
    ]),
    ("Prayer and Worship", "Jesus teaches closeness with the Father", [
        ("Teach Us to Pray", "Matthew 6:5-15"), ("A Friend Who Keeps Asking", "Luke 11:5-13"),
        ("The Pharisee and the Tax Collector", "Luke 18:9-14"), ("Mary Sits and Listens", "Luke 10:38-42"),
        ("Worship in Spirit and Truth", "John 4:19-26"), ("Jesus Gives Thanks", "John 6:8-13"),
        ("A Quiet Place to Pray", "Mark 1:32-39"),
    ]),
    ("The Son of God Revealed", "Jesus reveals His glory and life-giving power", [
        ("Glory on the Mountain", "Matthew 17:1-13"), ("Living Water", "John 7:37-39"),
        ("The Good Shepherd", "John 10:1-18"), ("Lazarus Is Called Out", "John 11:1-44"),
        ("The Resurrection and the Life", "John 11:17-27"), ("A Costly Gift of Worship", "John 12:1-8"),
        ("Believe in the Light", "John 12:35-50"),
    ]),
    ("The Road to Jerusalem", "Jesus chooses the way of humble, saving love", [
        ("Setting His Face toward Jerusalem", "Luke 9:51-62"), ("The Narrow Door", "Luke 13:22-30"),
        ("Counting the Cost", "Luke 14:25-35"), ("A Persistent Widow", "Luke 18:1-8"),
        ("A Blind Man Calls Out", "Luke 18:35-43"), ("A King on a Donkey", "Luke 19:28-44"),
        ("A House of Prayer", "Luke 19:45-48"),
    ]),
    ("The Cross and Sacrificial Love", "Jesus gives Himself for the world", [
        ("A Servant Washes Feet", "John 13:1-17"), ("A New Command", "John 13:31-35"),
        ("The Last Supper", "Luke 22:7-23"), ("Prayer in the Garden", "Luke 22:39-53"),
        ("Peter Denies Jesus", "Luke 22:54-62"), ("Jesus Is Crucified", "Luke 23:32-49"),
        ("The Tomb Is Sealed", "Matthew 27:57-66"),
    ]),
    ("Jesus Is Alive", "The risen Jesus replaces fear with hope", [
        ("The Empty Tomb", "Luke 24:1-12"), ("Walking to Emmaus", "Luke 24:13-35"),
        ("Peace in the Locked Room", "John 20:19-23"), ("Thomas Sees and Believes", "John 20:24-31"),
        ("Breakfast by the Sea", "John 21:1-14"), ("Peter Is Restored", "John 21:15-19"),
        ("Sent to Make Disciples", "Matthew 28:16-20"),
    ]),
    ("The Ascended King", "Jesus reigns and sends His people with power", [
        ("Wait for the Promise", "Acts 1:1-11"), ("United in Prayer", "Acts 1:12-26"),
        ("The Spirit Comes", "Acts 2:1-21"), ("Peter Shares the Good News", "Acts 2:22-41"),
        ("A New Kind of Community", "Acts 2:42-47"), ("Healing at the Temple Gate", "Acts 3:1-16"),
        ("Courage Before the Council", "Acts 4:1-22"),
    ]),
    ("Life in the Early Church", "The Spirit forms a generous and courageous community", [
        ("Sharing with Open Hands", "Acts 4:32-37"), ("Truth Matters", "Acts 5:1-11"),
        ("Choosing Seven Servants", "Acts 6:1-7"), ("Stephen Sees God's Glory", "Acts 6:8-7:60"),
        ("Good News in Samaria", "Acts 8:4-25"), ("An Ethiopian Finds Understanding", "Acts 8:26-40"),
        ("Tabitha Serves with Love", "Acts 9:36-43"),
    ]),
    ("Paul Meets Jesus", "Grace transforms opponents into witnesses", [
        ("A Light on the Road", "Acts 9:1-9"), ("Ananias Says Yes", "Acts 9:10-19"),
        ("Saul Begins to Preach", "Acts 9:20-31"), ("Peter's Vision", "Acts 10:1-23"),
        ("Good News for Cornelius", "Acts 10:24-48"), ("The Church Prays for Peter", "Acts 12:1-19"),
        ("Sent on Mission", "Acts 13:1-12"),
    ]),
    ("Mission Across the World", "The gospel crosses cultures and overcomes obstacles", [
        ("Lydia Opens Her Home", "Acts 16:11-15"), ("Songs in Prison", "Acts 16:16-34"),
        ("Searching the Scriptures", "Acts 17:10-15"), ("Paul in Athens", "Acts 17:16-34"),
        ("Encouraged in Corinth", "Acts 18:1-17"), ("A Riot in Ephesus", "Acts 19:23-41"),
        ("Shipwreck and Safe Arrival", "Acts 27:21-28:10"),
    ]),
    ("Grace in Romans", "God's grace creates a new way of life", [
        ("The Gospel Is God's Power", "Romans 1:8-17"), ("All Need Grace", "Romans 3:21-31"),
        ("Peace with God", "Romans 5:1-11"), ("Alive to God", "Romans 6:1-14"),
        ("No Condemnation", "Romans 8:1-17"), ("Nothing Can Separate Us", "Romans 8:31-39"),
        ("A Living Sacrifice", "Romans 12:1-21"),
    ]),
    ("A Loving Church", "Spiritual gifts build a united community", [
        ("One Body, Many Parts", "1 Corinthians 12:12-27"), ("The Most Excellent Way", "1 Corinthians 13"),
        ("Build Others Up", "1 Corinthians 14:1-12"), ("The Hope of Resurrection", "1 Corinthians 15:1-28"),
        ("Comfort for the Hurting", "2 Corinthians 1:3-11"), ("Treasure in Jars of Clay", "2 Corinthians 4:7-18"),
        ("Cheerful Generosity", "2 Corinthians 9:6-15"),
    ]),
    ("Freedom and New Identity", "Jesus forms a Spirit-led people", [
        ("Grace, Not Earning", "Galatians 2:15-21"), ("Children of Promise", "Galatians 3:23-29"),
        ("Freedom That Serves", "Galatians 5:1-15"), ("Fruit of the Spirit", "Galatians 5:16-26"),
        ("Chosen and Adopted", "Ephesians 1:3-14"), ("Saved for Good Works", "Ephesians 2:1-10"),
        ("Strong in God's Armor", "Ephesians 6:10-20"),
    ]),
    ("Joy and Christlike Character", "Jesus shapes joy, humility, and endurance", [
        ("Joy in Every Circumstance", "Philippians 1:12-26"), ("The Mind of Christ", "Philippians 2:1-11"),
        ("Shine Like Stars", "Philippians 2:12-18"), ("Pressing toward the Goal", "Philippians 3:7-16"),
        ("Peace for Anxious Hearts", "Philippians 4:4-9"), ("Jesus Holds All Things Together", "Colossians 1:15-23"),
        ("Clothed with Compassion", "Colossians 3:12-17"),
    ]),
    ("Faithful Leadership", "Every generation can model truth and love", [
        ("Encourage One Another", "1 Thessalonians 5:11-24"), ("A Sincere Faith", "2 Timothy 1:1-14"),
        ("Pass the Truth Along", "2 Timothy 2:1-13"), ("Scripture Equips Us", "2 Timothy 3:14-17"),
        ("Finish the Race", "2 Timothy 4:1-8"), ("An Example in Speech and Life", "1 Timothy 4:6-16"),
        ("Grace Teaches Us", "Titus 2:1-14"),
    ]),
    ("Jesus Our Better Hope", "Jesus is the faithful center of God's story", [
        ("God Speaks through the Son", "Hebrews 1:1-4"), ("Jesus Understands Our Weakness", "Hebrews 4:14-16"),
        ("An Anchor for the Soul", "Hebrews 6:13-20"), ("A New and Living Way", "Hebrews 10:19-25"),
        ("Faith That Keeps Going", "Hebrews 11:1-16"), ("Surrounded by Witnesses", "Hebrews 12:1-13"),
        ("A Kingdom That Cannot Be Shaken", "Hebrews 12:18-29"),
    ]),
    ("Faith in Everyday Life", "Living faith becomes visible in words and actions", [
        ("Joy in Trials", "James 1:2-18"), ("Doers of the Word", "James 1:19-27"),
        ("No Favoritism", "James 2:1-13"), ("Faith That Acts", "James 2:14-26"),
        ("Words That Bring Life", "James 3:1-12"), ("Wisdom from Above", "James 3:13-18"),
        ("Cast Your Cares on God", "1 Peter 5:6-11"),
    ]),
    ("Love, Truth, and Assurance", "God's love gives confidence and shapes community", [
        ("Walking in the Light", "1 John 1:1-10"), ("Known and Forgiven", "1 John 2:1-14"),
        ("Children of God", "1 John 3:1-10"), ("Love in Action", "1 John 3:11-24"),
        ("Test What You Hear", "1 John 4:1-6"), ("Perfect Love Drives Out Fear", "1 John 4:7-21"),
        ("Walking in Truth", "3 John 1:1-12"),
    ]),
    ("Hope in Revelation", "Jesus reigns and will make all things new", [
        ("A Vision of the Risen Jesus", "Revelation 1:9-20"), ("Return to Your First Love", "Revelation 2:1-7"),
        ("A Door Open in Heaven", "Revelation 4:1-11"), ("The Lamb Is Worthy", "Revelation 5:1-14"),
        ("A Multitude from Every Nation", "Revelation 7:9-17"), ("The Defeat of Evil", "Revelation 19:11-21"),
        ("All Things Made New", "Revelation 21:1-8"),
    ]),
    ("The Whole Story", "Creation, rescue, and new creation form one story", [
        ("The Creator's Good Beginning", "Genesis 1:26-31"), ("The Promise Begins", "Genesis 12:1-3"),
        ("A People Set Free", "Exodus 14:21-31"), ("A King from David's Line", "2 Samuel 7:8-16"),
        ("God Comes Near in Jesus", "John 1:1-18"), ("The Cross and Empty Tomb", "1 Corinthians 15:1-8"),
        ("A City Filled with God's Light", "Revelation 21:22-27"),
    ]),
]


DISCOVER = [
    "Notice what this passage reveals about God as {title} unfolds.",
    "Look for a choice or response that shapes the story of {theme}.",
    "Find one detail that shows God's character or care.",
    "Identify a problem in the passage and how God meets it.",
    "Watch for a promise, warning, or invitation worth remembering.",
    "Consider what changes for the people after this encounter.",
    "Name the main truth your family can carry into the week.",
]

DO = [
    "Draw one memorable detail and label what it teaches about God.",
    "Act out the key moment, then describe one wise response.",
    "Choose one small obedience step your family can practice today.",
    "Make a simple symbol or object that helps you remember the passage.",
    "Encourage someone with the truth your family discovered.",
    "Serve together in one practical way connected to today's theme.",
    "Add one word or picture to your weekly family memory page.",
]

PRAY = [
    "God, open our eyes to know You and trust You today.",
    "God, give our family courage to respond to You with faith.",
    "God, shape our choices so they reflect Your goodness.",
    "God, meet us in our needs and help us notice Your care.",
    "God, help us remember Your promises when life feels uncertain.",
    "God, use our family to bring kindness and hope to someone else.",
    "God, thank You for what You taught us; help us live it this week.",
]

PROMPTS = [
    "What surprised you most, and why?",
    "Which person's response would you copy or change?",
    "What does this passage help us believe about God?",
    "Where might our family need this truth right now?",
    "What promise or warning should we remember?",
    "Who could be encouraged by what we learned?",
    "How did this week's passages connect into one bigger message?",
]


def make_plan():
    if len(WEEKS) != 52:
        raise ValueError(f"Expected 52 weeks, found {len(WEEKS)}")

    days = []
    day_number = 1
    for week_number, (week_title, theme, readings) in enumerate(WEEKS, 1):
        if len(readings) != 7:
            raise ValueError(f"Week {week_number} must contain 7 readings")
        for position, (title, scripture) in enumerate(readings):
            days.append({
                "day": day_number,
                "week": week_number,
                "title": title,
                "scripture": scripture,
                "theme": week_title,
                "discover": DISCOVER[position].format(title=title.lower(), theme=theme.lower()),
                "do": DO[position],
                "pray": PRAY[position],
                "familyPrompt": PROMPTS[position],
            })
            day_number += 1

    days.append({
        "day": 365,
        "week": 53,
        "title": "Celebrate the Story and Begin Again",
        "scripture": "Psalm 145:1-13",
        "theme": "Year-End Celebration",
        "discover": "Trace the ways God's faithfulness has appeared across the whole Bible story and your family's year.",
        "do": "Hold a family celebration, complete the certificate, and choose the next reading goal together.",
        "pray": "God, thank You for meeting our family in Your Word; lead us into another year of faithful growth.",
        "familyPrompt": "What truth, habit, and memory from this year do we most want to carry forward?",
    })
    return days


def main():
    plan = make_plan()
    if len(plan) != 365:
        raise ValueError(f"Expected 365 days, found {len(plan)}")
    if [item["day"] for item in plan] != list(range(1, 366)):
        raise ValueError("Day sequence is not continuous")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(plan, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print(f"Created {OUTPUT} with {len(plan)} days across {len(WEEKS)} weeks plus the finale")


if __name__ == "__main__":
    main()
