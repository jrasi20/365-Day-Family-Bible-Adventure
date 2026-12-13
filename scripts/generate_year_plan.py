import json
import re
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
        ("Count the Cost of Discipleship", "Luke 14:25-35"),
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


TEACHING_BOOKS = (
    "Psalm", "Proverbs", "Ecclesiastes", "Isaiah", "Jeremiah", "Lamentations",
    "Romans", "1 Corinthians", "2 Corinthians", "Galatians", "Ephesians",
    "Philippians", "Colossians", "1 Thessalonians", "2 Thessalonians",
    "1 Timothy", "2 Timothy", "Titus", "Hebrews", "James", "1 Peter",
    "2 Peter", "1 John", "2 John", "3 John", "Jude", "Revelation",
)


def is_teaching_passage(scripture):
    return scripture.startswith(TEACHING_BOOKS)


def response_trait(title, truth):
    groups = [
        (("repent", "sin", "wrong", "deny", "false", "pulled away"), "honest repentance"),
        (("courage", "giant", "battle", "fear", "brave", "strong", "bold", "calls out"), "courage"),
        (("promise", "faith", "believe", "hope", "wait", "anchor"), "trust"),
        (("called", "answers the call", "follow", "listen", "obey", "sent", "choose"), "obedience"),
        (("serve", "servant", "humble", "wash", "least"), "humility"),
        (("mercy", "compassion", "kind", "welcome", "neighbor", "forgive"), "compassion"),
        (("thank", "praise", "worship", "rejoice", "celebrate", "blessing"), "gratitude"),
        (("wisdom", "truth", "word", "teach", "scripture"), "wisdom"),
        (("trial", "hard", "prison", "suffer", "endure", "race"), "perseverance"),
        (("share", "gift", "generous", "open hands", "giving"), "generosity"),
        (("peace", "rest", "safe", "care", "anxious"), "peace"),
        (("love", "friend", "community", "church", "together"), "faithful love"),
    ]
    def matches(text, keyword):
        if " " in keyword:
            return keyword in text
        return re.search(rf"\b{re.escape(keyword)}\b", text) is not None

    for text in (title.lower(), truth.lower()):
        for words, trait in groups:
            if any(matches(text, word) for word in words):
                return trait
    return "faithfulness"


def prayer_gift(truth):
    text = truth.lower()
    gifts = [
        (("grace", "forgive"), "Your undeserved grace"),
        (("jesus", "son", "messiah"), "Jesus and the life He gives"),
        (("spirit",), "the presence and help of Your Spirit"),
        (("rescue", "free", "saving"), "Your power to rescue"),
        (("promise", "covenant"), "Your dependable promises"),
        (("provide", "need"), "Your daily provision"),
        (("wisdom", "teach"), "the wisdom You give"),
        (("hope", "new creation"), "the hope You keep before us"),
        (("community", "church", "people"), "the people You gather and shape"),
        (("love", "compassion"), "Your faithful love"),
        (("create", "creator"), "the life and beauty You create"),
    ]
    for words, gift in gifts:
        if any(word in text for word in words):
            return gift
    return "Your faithfulness in every generation"


CURATED_COPY = {
    1: (
        "Why does the Bible begin with God bringing light into darkness, and what does that show about His authority?",
        "Turn off the room lights, switch on one lamp, and name something good God brought into creation.",
        "Creator God, thank You for bringing light and order. Help our family reflect Your goodness today.",
        "Where do we need God's light, clarity, or hope in our family right now?",
    ),
    2: (
        "How do the variety and abundance of living things display God's imagination and care?",
        "List or sketch seven living things your family is grateful God made.",
        "Creator God, thank You for filling the world with life. Teach us to care for what You have made.",
        "Which part of creation fills you with wonder, and what does it teach you about God?",
    ),
    3: (
        "What dignity and responsibility come from every person being made in God's image?",
        "Make simple family portraits and write one God-given strength beside each person.",
        "God, thank You for giving every person value. Help us treat one another with honor and care.",
        "How can we show that every person matters to God today?",
    ),
    4: (
        "Why does God's completed work include rest, and what makes rest different from laziness?",
        "Plan a ten-minute family pause with no screens, chores, or rushing.",
        "God, thank You for the gift of rest. Teach us to stop, receive Your peace, and trust Your care.",
        "What keeps our family from resting well, and what small change could help?",
    ),
    5: (
        "What do the garden, the work, and the boundary show about God's good design for people?",
        "Draw a garden with three labels: gift, responsibility, and boundary.",
        "God, thank You for giving people purpose and provision. Help us care for what You entrust to us.",
        "What responsibility has God given our family that we can handle more faithfully?",
    ),
    6: (
        "What does the first human partnership teach about companionship, mutual help, and belonging?",
        "Let each person name one way another family member helps them.",
        "God, thank You that we are not meant to live alone. Make our home a place of faithful help and belonging.",
        "How can we help someone in our family feel seen and supported this week?",
    ),
    7: (
        "How does the vastness of creation make God's attention to human beings even more remarkable?",
        "Find three signs of creation outdoors or through a window, and offer one sentence of praise for each.",
        "Majestic God, thank You for knowing and caring for us. Fill our family with humble wonder.",
        "What makes you feel small in a good way, and how does that deepen your trust in God?",
    ),
    8: (
        "How do temptation, blame, and hiding break trust with God and one another?",
        "Use two paper speech bubbles labeled 'excuse' and 'truth.' Practice replacing one excuse with an honest sentence.",
        "Merciful God, bring our wrong choices into Your light. Give us courage to confess, receive mercy, and repair harm.",
        "When are we tempted to hide or blame, and what would honest repentance sound like?",
    ),
    9: (
        "Even as God names the consequences of sin, where do you see signs that evil will not have the final word?",
        "Create a small promise card with a sunrise and the words 'God is still at work.'",
        "Promise-keeping God, thank You that brokenness is not the end of Your story. Teach us to hope in Your rescue.",
        "Where does our family need to remember that God is still at work?",
    ),
    10: (
        "What warning does God give Cain about anger, and what happens when Cain refuses to master it?",
        "Make a family pause plan: stop, name the feeling, ask for help, and choose a safe response.",
        "God, guard our hearts when jealousy or anger grows. Help us tell the truth, seek help, and choose what is right.",
        "What early warning tells us anger is growing, and how can we help one another respond wisely?",
    ),
    11: (
        "How does Enoch's brief story describe a life of walking closely and consistently with God?",
        "Take a short walk together and let each person name one habit that helps them stay close to God.",
        "Faithful God, teach our family to walk with You in ordinary moments, one trusting step at a time.",
        "Which small daily habit could help our family pay attention to God?",
    ),
    12: (
        "How does Noah show faithful obedience before he can see the outcome?",
        "Build a simple paper boat and write one faithful next step on it.",
        "God, give us courage to obey when Your way takes patience and trust.",
        "What right action can we take even when we cannot see the result?",
    ),
    13: (
        "How do the flood and the ark show both the seriousness of sin and God's provision to preserve life?",
        "Draw a storm cloud and an ark. Under the cloud write a fear; inside the ark write a truth about God's care.",
        "Lord, when life feels overwhelming, help us trust Your presence and follow wise, faithful steps.",
        "What helps our family remember God's care when we feel afraid?",
    ),
    14: (
        "How do God's covenant and the rainbow reveal His faithful commitment after the flood?",
        "Create a seven-color praise list with one thank-you for each color of the rainbow.",
        "Faithful God, thank You for keeping Your promises. Help us respond with gratitude and faithful living.",
        "Which sign or memory helps you remember God's faithfulness?",
    ),
    15: (
        "What does Abram leave behind, and what promise gives him courage to follow God's call?",
        "Draw a simple path and write one faithful next step your family can take this week.",
        "Guiding God, give us courage to follow You when the whole path is not visible.",
        "What next step can our family take with trust and wisdom?",
    ),
    16: (
        "How does God use the stars to help Abram trust a promise that still seems impossible?",
        "Look at the night sky or draw stars; place one word of hope inside each star.",
        "Promise-keeping God, steady us while we wait and help us trust Your faithful character.",
        "Which promise or truth about God helps us wait with hope?",
    ),
    17: (
        "How do Abram's new name and God's covenant give him identity, purpose, and hope?",
        "Choose three words that describe the kind of faithful family you want to become.",
        "Faithful God, shape our identity through Your love and lead us into the purposes You give.",
        "Which family value can we practice more intentionally this week?",
    ),
    18: (
        "What do Abraham's welcome and Sarah's laughter reveal about hospitality, doubt, and God's power?",
        "Share a simple snack and plan one practical way to make someone feel welcome.",
        "God of the impossible, make us generous in welcome and honest about our doubts.",
        "Who could experience God's welcome through our family?",
    ),
    19: (
        "How does Abraham speak to God with both bold concern for others and humble respect?",
        "Make a prayer map with the names of people, neighborhoods, or situations needing mercy.",
        "Listening God, teach us to pray persistently for others with humility and compassion.",
        "Whose needs can our family bring faithfully before God?",
    ),
    20: (
        "How does Isaac's birth turn long waiting into joy and show that God keeps His word?",
        "Create a family joy list and celebrate one long-awaited answer or unexpected gift.",
        "Joy-giving God, thank You for remembering Your promises and meeting us in seasons of waiting.",
        "What past answer helps us trust God during today's waiting?",
    ),
    21: (
        "What does Abraham learn about trusting God's character and receiving God's provision?",
        "Draw a mountain path; write one fear near the bottom and one sign of God's provision near the top.",
        "Provider God, help us trust Your goodness, listen wisely, and notice the provision You give.",
        "What is difficult to surrender, and how can we seek God with trust, safety, and wisdom?",
    ),
    22: (
        "How do prayer, patient guidance, and Rebekah's generous service shape this unfolding story?",
        "Do one helpful task before being asked and notice how ordinary service can bless someone.",
        "Guiding God, direct our choices and make us generous in the ordinary opportunities You provide.",
        "Where might God be guiding us through prayer, wisdom, and practical service?",
    ),
    23: (
        "How does Esau trade something lasting for immediate satisfaction, and what warning does that give us?",
        "Make two columns labeled 'Now' and 'Later' for one decision; consider both before choosing.",
        "Wise God, slow us down when strong feelings tempt us to trade lasting good for quick relief.",
        "Which decision needs patience because its consequences will last?",
    ),
    24: (
        "How do favoritism, deception, and hurried desire fracture trust within Isaac's family?",
        "Practice a repair sentence: 'I told the truth about ____. I am sorry. How can I make it right?'",
        "God of truth, expose deception in us and give our family courage to confess, repair, and change.",
        "How can we build a home where truth is safer than pretending?",
    ),
    25: (
        "How does God meet Jacob when he is alone and assure him of presence, promise, and purpose?",
        "Draw a stairway of paper steps and write one truth about God's presence on each step.",
        "God who is near, meet us in uncertain places and help us remember that we are not alone.",
        "Where do we most need to remember God's presence today?",
    ),
    26: (
        "How does Jacob's night of struggle change his name, his walk, and the way he faces the future?",
        "Write one honest question for God and one dependable truth you can hold while you wait.",
        "God who meets us in struggle, transform our fear and teach us to cling to Your grace.",
        "How can a difficult struggle shape us without defining us?",
    ),
    27: (
        "How do humility, courage, and unexpected welcome open a path toward reconciliation?",
        "Practice both parts of repair: a sincere apology and a gracious, safe response.",
        "God of reconciliation, soften our hearts and guide us toward truthful, wise, and peaceful repair.",
        "Which relationship needs a careful next step toward peace?",
    ),
    28: (
        "Why does Jacob call his household to remove false gods and return together to worship at Bethel?",
        "Choose one distraction to set aside for a day and replace it with a family reminder of God.",
        "Faithful God, clear away what competes for our trust and lead our household back to You.",
        "What distraction most often pulls our family's attention away from God?",
    ),
    29: (
        "How do favoritism, Joseph's dreams, and his brothers' jealousy create tension in the family?",
        "Name one strength in each person and practice celebrating it without comparison.",
        "God, free our family from jealousy and teach us to use every gift with humility.",
        "When does comparison make it difficult to celebrate someone else?",
    ),
    30: (
        "How do the brothers' harmful choices change Joseph's life, and where might hope still remain?",
        "Write a safe-help plan naming a trusted adult and one action to take when someone is harmed.",
        "God who sees, stay near people who are hurt and give us courage to seek safe and truthful help.",
        "How can our family respond safely when someone is treated unfairly?",
    ),
    31: (
        "How does Joseph choose integrity, leave an unsafe situation, and remain faithful through false accusation?",
        "Practice one clear boundary sentence: 'No. I need to leave and tell a trusted adult.'",
        "God of truth, give us courage to choose integrity, honor wise boundaries, and seek help when needed.",
        "Which trusted adults can help us when a situation feels unsafe or dishonest?",
    ),
    32: (
        "How does Joseph faithfully help others even while he waits and feels forgotten?",
        "Encourage someone whose quiet work or kindness may be overlooked.",
        "Faithful God, help us serve well while waiting and remember people who feel forgotten.",
        "How can we notice and encourage someone whose contribution is easily missed?",
    ),
    33: (
        "How does God give Joseph wisdom to understand the warning and prepare Egypt for famine?",
        "Make a simple prepare-and-share plan for one household resource.",
        "Wise God, guide our planning so that preparation makes us calm, responsible, and generous.",
        "What can our family prepare wisely without becoming fearful?",
    ),
    34: (
        "How does meeting Joseph again awaken the brothers' memory, guilt, and need for truthful change?",
        "Write one sentence that takes responsibility without blaming someone else.",
        "God of mercy, bring hidden wrongs into truth and lead us toward honest repair.",
        "What is the difference between feeling sorry and taking responsibility?",
    ),
    35: (
        "How can Joseph offer mercy while still naming the harm, and how does he recognize God's larger work?",
        "Draw two arrows: one for a harmful choice and one for a wise, safe step toward healing.",
        "God of restoration, help us forgive wisely, keep healthy boundaries, and trust You to bring good from harm.",
        "What can forgiveness look like when trust and safety still need time?",
    ),
    36: (
        "How do Moses' mother, sister, and Pharaoh's daughter each act courageously to protect a vulnerable child?",
        "Draw a circle of helpers and add one way each person can protect or encourage someone vulnerable.",
        "God who protects, make us courageous, attentive, and ready to care for people at risk.",
        "Who needs safe, practical care, and which trusted adults can help provide it?",
    ),
    37: (
        "What do Moses' violent reaction, escape, and God's attention to suffering teach about anger and justice?",
        "Practice a safe anger plan: pause, move away, tell the truth, and ask a trusted person for help.",
        "God of justice, keep anger from becoming harm and teach us to seek help in wise and peaceful ways.",
        "How can we respond to wrongdoing without adding more harm?",
    ),
    38: (
        "How does God reveal His holiness, His name, and His concern for people who are suffering?",
        "Create a 'God sees, God hears, God sends' card and name one need your family can notice.",
        "Holy God, thank You for seeing suffering. Help us listen and respond when You call.",
        "Which need might God be asking our family to notice?",
    ),
    39: (
        "How does God respond to Moses' fears by providing signs, abilities, and help from Aaron?",
        "Make a gifts inventory: list what is in your hands, what you can learn, and who can help.",
        "Patient God, use what we have, grow what we lack, and teach us to accept trustworthy help.",
        "Which task feels too large until we remember God's help and the people beside us?",
    ),
    40: (
        "How do Moses' return, family support, and the elders' response turn a private call into shared mission?",
        "Choose one next step and name the person who can encourage you while you take it.",
        "Guiding God, give us courage to return, speak truth, and receive support from faithful people.",
        "Who can walk beside us in the next faithful step?",
    ),
    41: (
        "Why does obedience seem to make life harder at first, and how do Moses and the people bring pain to God?",
        "Write an honest lament with three lines: 'This is hard,' 'This is what we need,' and 'God, stay near.'",
        "God who hears, meet us when faithful action is difficult and keep discouragement from becoming despair.",
        "How can our family support someone whose situation became harder after doing the right thing?",
    ),
    42: (
        "How does God answer discouragement by repeating His identity, covenant, and promise to rescue?",
        "Make an 'I will remember' card with one dependable truth about God's character.",
        "Promise-keeping God, speak hope into exhaustion and help us trust Your faithful presence.",
        "Which truth about God can we repeat when discouragement makes hope difficult to hear?",
    ),
    43: (
        "How does God confront Pharaoh's oppressive power and show that imitation cannot equal His authority?",
        "Draw two columns labeled 'Looks powerful' and 'Is trustworthy' and discuss the difference.",
        "God of justice, expose false power and help us trust Your truth and authority.",
        "How can our family recognize power that looks impressive but is not trustworthy?",
    ),
    44: (
        "How do repeated signs reveal the consequences of stubborn refusal and the limits of Egypt's magicians?",
        "Practice changing direction: name one warning, one wise response, and one person who can help.",
        "Merciful God, soften our hearts so we respond to truth before harm grows.",
        "Which warning should we take seriously instead of making excuses?",
    ),
    45: (
        "How do God's instructions, the shared meal, and the sign at each home prepare His people for rescue?",
        "Set a simple remembrance table with one item for protection, one for readiness, and one for hope.",
        "Delivering God, thank You for making a way of rescue. Teach us to listen and respond faithfully.",
        "What family practice helps us remember God's care during a serious or uncertain time?",
    ),
    46: (
        "How does Israel's hurried departure mark a real break from oppression and a first step into freedom?",
        "Pack a paper 'freedom bag' with words for what to leave behind and what to carry forward.",
        "God of freedom, lead us away from what enslaves and toward wise, faithful new habits.",
        "What harmful pattern should we leave behind as we practice freedom?",
    ),
    47: (
        "How do fear and blame grow when the people feel trapped, and how does Moses direct attention back to God?",
        "Practice a fear pause: breathe slowly, name the danger, remember truth, and choose the next safe step.",
        "God who is near, steady us when we feel trapped and guide us toward wise action.",
        "What helps our family move from panic toward trust and a safe next step?",
    ),
    48: (
        "How does God create a path where none was visible and bring His people out of danger?",
        "Draw two walls of water with a path between them; write one hopeful next step on the path.",
        "Delivering God, make a way through what overwhelms us and help us walk forward with courage.",
        "Where do we need God-given courage to take the next step?",
    ),
    49: (
        "How does singing help Moses, Miriam, and the people remember God's rescue after fear and danger?",
        "Write a four-line family freedom song or spoken praise using your own words.",
        "God our rescuer, turn remembered fear into grateful worship and compassionate courage.",
        "Which rescue, help, or new beginning gives our family a reason to praise?",
    ),
    50: (
        "How do thirst, disappointment, God's provision, and the oasis reveal both human limits and patient care?",
        "Taste plain water, name one disappointment honestly, and then name one provision you can still see.",
        "Patient God, hear our real needs and teach us to notice the help and refreshment You provide.",
        "How can we express disappointment honestly without forgetting gratitude?",
    ),
    51: (
        "How does daily manna teach the people to gather enough, avoid fearful hoarding, and trust tomorrow to God?",
        "Share a simple snack and list five ordinary provisions your family received today.",
        "Provider God, give us daily trust, contentment, and generosity with what we receive.",
        "What is enough for today, and what worry about tomorrow can we release?",
    ),
    52: (
        "How does the people's quarrel reveal real thirst but also a struggle to ask for help without accusation?",
        "Practice a clear request: 'We need ____. Can you help us find a wise solution?'",
        "God who provides, help us name needs honestly and seek solutions without blame.",
        "How can our family turn complaining into a respectful request?",
    ),
    53: (
        "How do Aaron and Hur show that faithful leaders need practical support from others?",
        "Choose one tiring task and share it so no one has to carry the whole load alone.",
        "Strength-giving God, teach us to notice tired people and support them faithfully.",
        "Who is carrying too much, and what practical support could we offer?",
    ),
    54: (
        "How does Jethro's honest advice help Moses replace overload with shared, trustworthy leadership?",
        "Make a family teamwork chart that gives each person one realistic responsibility.",
        "Wise God, help us receive advice, share responsibility, and choose trustworthy helpers.",
        "Which responsibility could be shared more wisely in our home?",
    ),
    55: (
        "How do preparation and boundaries at Sinai teach the people to approach God's holiness with respect?",
        "Prepare a quiet space, silence distractions for two minutes, and practice attentive listening.",
        "Holy God, fill us with reverence and help us respect wise boundaries.",
        "What helps our family become quiet, attentive, and ready to listen to God?",
    ),
    56: (
        "Why does Moses tell the people to remember wilderness lessons when comfort and success arrive?",
        "Create a provision timeline with three moments when help, strength, or guidance arrived.",
        "Faithful God, keep success from making us proud or forgetful; teach us grateful remembrance.",
        "Which past provision should our family remember before taking credit for success?",
    ),
    57: (
        "How does God begin His commands by reminding the people of rescue, then call them to worship Him alone and receive holy rest?",
        "Turn off one distraction, name what competes for your attention, and share ten quiet minutes of worship and rest.",
        "Rescuing God, be first in our love, words, time, and worship; teach our family to receive Your gift of rest.",
        "What competes for first place in our family, and how can we make room for God and restorative rest?",
    ),
    58: (
        "How do these commands protect family honor, life, faithfulness, property, truth, and contentment in a community?",
        "Choose one neighbor-honoring action: speak truth, return something, encourage a parent, or celebrate another person's good.",
        "Holy God, shape our relationships with honor, truth, faithfulness, contentment, and practical love.",
        "Which command helps our family see that loving a neighbor includes both actions and desires?",
    ),
    59: (
        "Why does God invite willing gifts for a sanctuary where He will dwell among His people?",
        "Set aside a small gift of time, material, or money for a place or project that helps people worship and serve.",
        "God who dwells with Your people, make our giving willing and our shared spaces welcoming to Your presence.",
        "What can we willingly offer so a community space becomes more useful, beautiful, or welcoming?",
    ),
    60: (
        "What do the many willing gifts from women and men reveal about worship as a whole-community response?",
        "Make a family offering inventory: one possession, skill, and hour you could gladly share for good.",
        "Generous God, give us willing hearts and show us how every family member can contribute.",
        "Which gift, skill, or resource can each person bring without comparison or pressure?",
    ),
    61: (
        "How do Spirit-given skill and overflowing generosity work together until the builders have more than enough?",
        "Use one skill to make or repair something helpful, then decide what 'enough' looks like before gathering more.",
        "Creator God, develop our skills for service and make our generosity joyful, wise, and free from excess.",
        "How can we offer excellent work and also recognize when a project has enough?",
    ),
    62: (
        "How does God's glory fill the completed tabernacle, and how does the cloud guide Israel's stopping and traveling?",
        "Use a lamp and a paper cloud as stop-and-go signals; name one time to wait and one next step to take.",
        "Glorious God, dwell among us and guide our family in both patient waiting and faithful movement.",
        "Where might God be asking us to pause, and where are we ready to move faithfully?",
    ),
    63: (
        "What do God's words of blessing reveal about His desire to keep, favor, attend to, and give peace to His people?",
        "Take turns speaking a short blessing over each family member, using their name and one prayer for peace.",
        "Blessing God, keep us, show us grace, turn Your attention toward us, and give us peace.",
        "Who needs to hear a sincere blessing today, and how can our words carry God's peace rather than pressure?",
    ),
    64: (
        "How can the spies see the same fruitful land yet tell stories shaped either by possibility or by overpowering fear?",
        "Make two columns labeled FACTS and FEARS; place each concern honestly, then circle one faithful next step.",
        "Truthful God, help us face real challenges without exaggeration and remember that fear does not tell the whole story.",
        "When has fear made a challenge seem larger than every sign of hope?",
    ),
    65: (
        "Why do Joshua and Caleb refuse the crowd's panic and ground their courage in God's faithful presence?",
        "Turn one fearful sentence into a trust-filled sentence that is honest, wise, and hopeful.",
        "Faithful God, quiet panic, strengthen wise courage, and help us trust Your presence together.",
        "Whose courageous voice can help our family resist fear-driven choices?",
    ),
    66: (
        "How does Moses prepare Joshua and the people for change by reminding them that God goes ahead and will not abandon them?",
        "Pass a flashlight from one person to another; name one lesson, responsibility, or encouragement worth passing on.",
        "God who goes before us, steady us through change and help us encourage the next person to lead faithfully.",
        "What wisdom or responsibility should one generation intentionally pass to the next?",
    ),
    67: (
        "How are courage, God's presence, careful obedience, and regular meditation joined in Joshua's new calling?",
        "Write one manageable challenge and one wise action on a courage card; place it beside your Bible.",
        "Present God, make us strong and courageous as we listen to Your word and take the next faithful step.",
        "Which brave but wise step becomes possible when we remember that God is with us?",
    ),
    68: (
        "How does Rahab act on her growing faith by protecting others, seeking mercy, and trusting Israel's God?",
        "Tie a red ribbon around a card labeled COURAGE; write one safe action that protects or welcomes someone.",
        "Merciful God, grow courageous faith in us and show us how to use our choices to protect and welcome others.",
        "What does Rahab teach us about faith becoming a brave, concrete action?",
    ),
    69: (
        "Why must the priests step into the Jordan before the people can walk through, and what does the ark show about God's presence?",
        "Lay blue paper strips as a river; take one step across while naming a faithful action you can begin before seeing the whole path.",
        "Way-making God, go before us and give us courage for the first obedient step.",
        "Where do we need to prepare carefully and then step forward in trust?",
    ),
    70: (
        "Why does God tell one person from each tribe to carry a stone so future children can ask about the crossing?",
        "Choose a stone, write one word of remembrance on a paper label, and tell the story behind it.",
        "Remembering God, help us preserve stories of Your faithfulness and pass them to the next generation.",
        "Which story of God's help should our family make easier for children to remember and retell?",
    ),
    71: (
        "How do the repeated days of marching, silence, worship, and listening require patience before Jericho's wall falls?",
        "Build a small block wall, label it with a difficult obstacle, and walk around it quietly while praying for a wise next step.",
        "Patient God, help us listen, wait, and obey without using this story to celebrate harm.",
        "When might faithful patience matter more than a quick or forceful solution?",
    ),
    72: (
        "Why does Joshua retell God's faithfulness before asking the people to choose whom they will serve?",
        "Write WE WILL SERVE THE LORD on a family commitment card and add one action that makes the choice visible.",
        "Faithful God, free us from divided loyalties and make our daily choices match our worship.",
        "What repeated family habit could show that serving God is more than a sentence on a card?",
    ),
    73: (
        "How do Deborah's wisdom, calling, and courage strengthen Barak to move from hesitation toward faithful action?",
        "Name one wise person whose encouragement helps others act; write them a thank-you note.",
        "God of wisdom, raise up courageous leaders and make us willing to receive and give faithful encouragement.",
        "Who helps our family combine wise counsel with brave action?",
    ),
    74: (
        "Why does God reduce Gideon's army so the people cannot claim that their own numbers produced the rescue?",
        "Remove extra items from a pretend supply list until only three essentials remain; discuss the difference between preparation and pride.",
        "God our strength, keep us from boasting and teach us to use simple resources with humble trust.",
        "When are we tempted to trust impressive numbers, possessions, or popularity more than God?",
    ),
    75: (
        "How do secrecy, manipulation, repeated poor choices, and misused strength lead Samson toward loss and painful consequences?",
        "Make a paper choice-chain; on each link write one healthy boundary, trusted helper, or honest decision that protects strength.",
        "Merciful God, forgive harmful choices, teach us self-control, and help us seek trusted help before consequences grow.",
        "Why is real strength incomplete without honesty, wisdom, boundaries, and self-control?",
    ),
    76: (
        "What does Ruth's promise to Naomi cost her, and how does loyal love give companionship in grief and uncertainty?",
        "Pack a small comfort bag or write a steadying note for someone facing grief, change, or a lonely transition.",
        "Steadfast God, make us loyal companions who stay present with people through grief and change.",
        "Who might need dependable presence rather than quick advice?",
    ),
    77: (
        "How does Boaz notice Ruth's vulnerability as a foreign widow and offer protection, access, food, and dignity?",
        "Create a generosity margin by setting aside one snack, seat, or portion of time for someone who may be overlooked.",
        "Kind God, help us notice vulnerable people and offer practical care that protects dignity.",
        "How can our family make safety, welcome, and provision easier to access for someone new or overlooked?",
    ),
    78: (
        "How does Hannah bring deep grief honestly to God, remain dignified when misunderstood, and leave with renewed hope before circumstances change?",
        "Hold a one-minute prayer circle; each person may speak one honest sentence, sit silently, or pass without pressure.",
        "Listening God, receive our honest grief, protect our dignity, and give hope while we wait.",
        "How can our family make room for honest prayer without rushing, judging, or promising easy answers?",
    ),
    79: (
        "How do Samuel's attentive response and Eli's guidance help him recognize God's call and speak a difficult message faithfully?",
        "Practice three rounds of quiet listening, then thank a trusted mentor who helps you recognize wisdom and truth.",
        "Speaking God, make us attentive, teachable, and faithful with both comforting and difficult truth.",
        "Who helps us listen wisely, test what we hear, and respond with integrity?",
    ),
    80: (
        "Why does Israel demand a king like other nations even after Samuel explains the costs and dangers of concentrated power?",
        "Make a WANT, WARNING, and WISE RESPONSE chart for one choice your family is considering.",
        "True King, free us from copying others without wisdom and teach us to consider consequences before deciding.",
        "When can wanting what everyone else has keep us from hearing wise warnings?",
    ),
    81: (
        "What do Saul hiding among the supplies, the public selection, and the people's mixed reactions reveal about insecurity and leadership?",
        "Hide a paper crown in a bag, find it, and name one quiet strength that can grow through faithful practice.",
        "God who sees us, meet insecurity with humility, courage, and willingness to grow in responsibility.",
        "How can we support a hesitant leader without pretending that calling removes the need for character and growth?",
    ),
    82: (
        "How do pressure, fear, scattering people, and impatience lead Saul to seize control instead of waiting for Samuel?",
        "Use a two-minute timer before a low-stakes decision; name what patient waiting protects.",
        "Patient God, slow our fear-driven choices and help us obey when waiting feels costly.",
        "Which pressures tempt our family to rush, control, or ignore wise instructions?",
    ),
    83: (
        "How do Jonathan and his armor-bearer combine trust, companionship, observation, and a careful signal before acting?",
        "Choose a safe challenge, invite a trusted partner, and make a simple plan with a stop signal before beginning.",
        "Courageous God, keep bravery from becoming recklessness and give us faithful partners and wise plans.",
        "What is the difference between courageous faith and taking an unsafe risk?",
    ),
    84: (
        "How do Saul's partial obedience, excuses, blame, and concern for appearance reveal a heart resisting honest accountability?",
        "Finish one instruction completely, then practice saying, 'I was responsible; I will repair what I can.'",
        "Truthful God, expose our excuses and form wholehearted obedience, honest confession, and repair.",
        "Where might we be calling partial obedience 'good enough' because full honesty feels uncomfortable?",
    ),
    85: (
        "Why does God redirect Samuel from impressive appearance toward the heart when choosing an unexpected young shepherd?",
        "Make an INSIDE MATTERS card; name one unseen quality you appreciate in each family member.",
        "Heart-seeing God, free us from shallow judgments and form faithful character when no one is watching.",
        "Which inner qualities matter more than appearance, popularity, age, or first impressions?",
    ),
    86: (
        "How do David's practiced musical skill, calm presence, and humble service bring Saul moments of relief in a troubling season?",
        "Create a calm-care playlist or quiet routine, while remembering that serious distress may also need trusted adult or professional help.",
        "God of comfort, use our skills to serve gently and give us wisdom to seek appropriate help when suffering is serious.",
        "Which skill can we offer as comfort without pretending we can fix every pain?",
    ),
    87: (
        "How do Goliath's taunts spread fear through the camp, and why does David refuse to treat intimidation as the final word?",
        "Write one intimidating message on scrap paper, then answer it with a truthful statement, a safe plan, and a request for help.",
        "God of truth, keep intimidating voices from ruling us and lead us toward brave, wise responses.",
        "How can we answer intimidation without becoming boastful, reckless, or cruel ourselves?",
    ),
    88: (
        "How do remembered care, practiced skill, and trust in God shape David's courage more than borrowed armor or outward size?",
        "Name one past preparation and one familiar tool that can help with a current challenge; do not reenact the battle.",
        "Faithful God, help us remember past care, use practiced gifts wisely, and reject violence as entertainment.",
        "What preparation has God already used to equip us for a brave but responsible next step?",
    ),
    89: (
        "How do Jonathan's loyal generosity and Saul's jealous comparison create opposite responses to David's success?",
        "Celebrate one friend's strength with a sincere note, then name one comparison you want to release.",
        "God of friendship, make us loyal, generous, and able to celebrate another person's good without envy.",
        "How can friendship protect us from comparison and help another person flourish?",
    ),
    90: (
        "Why does David refuse an opportunity to harm Saul, listen to his conscience, and choose truthful restraint instead of revenge?",
        "Make a safe conflict plan: pause, step away, tell the truth, involve a trusted adult, and choose repair without unsafe contact.",
        "God of justice and mercy, restrain revenge, protect vulnerable people, and guide us toward truthful and safe peacemaking.",
        "How can we refuse revenge while still using boundaries, protection, and appropriate accountability?",
    ),
    91: (
        "How does Psalm 27 hold confidence, fear, longing, worship, seeking, and patient waiting together?",
        "Make a WAIT WITH COURAGE card with one fear, one truth, one safe action, and one person who can support you.",
        "God our light, meet us in fear and teach us to seek You, act wisely, and wait with courage.",
        "What can we do faithfully while an answer, change, or rescue is still taking time?",
    ),
    92: (
        "How do shared recognition, covenant responsibility, patient timing, and God's presence shape David's beginning as king?",
        "Make a SERVANT LEADER card with three responsibilities: listen, protect, and use influence for the good of others.",
        "God of justice, make every leader accountable, patient, protective, and ready to serve rather than control.",
        "How can we recognize leadership gifts while still expecting character, responsibility, and accountability?",
    ),
    93: (
        "How do David's wholehearted celebration, shared food, and Michal's contempt show very different responses to worship?",
        "Create a five-line praise list and share a simple snack so celebration includes gratitude and generosity.",
        "Worthy God, receive sincere joy and keep us from mocking another person's heartfelt worship.",
        "How can our worship be joyful, generous, and respectful rather than performative or contemptuous?",
    ),
    94: (
        "How does God respond to David's building plan by promising to establish a lasting house and future beyond David's achievement?",
        "Build a paper house labeled GOD'S GRACE, then add one promise that does not depend on impressing others.",
        "Promise-keeping God, ground our hope in Your grace and teach us to receive before trying to prove ourselves.",
        "When do we need to remember that God's faithfulness is larger than our plans and accomplishments?",
    ),
    95: (
        "How does David honor covenant loyalty by restoring land and giving Mephibosheth a permanent place at the royal table?",
        "Set an extra place card at a meal and plan one accessible, dignity-honoring way to include someone often excluded.",
        "Welcoming God, teach us covenant kindness that restores belonging, access, provision, and dignity without pity.",
        "What practical change could make our table, activity, or community more accessible and welcoming?",
    ),
    96: (
        "How does David misuse royal power, take what is not his, hide wrongdoing, and cause escalating harm to others?",
        "Make a safety-and-accountability card: misuse of power is wrong, harm is never the victim's fault, and trusted help should be sought.",
        "God of truth and protection, expose abuse of power, protect vulnerable people, and lead responsible adults to act justly.",
        "Which trusted adults and safeguarding steps help people report harm without blame or secrecy?",
    ),
    97: (
        "How does Nathan's story help David recognize injustice before the prophet courageously names the king's responsibility?",
        "Practice a safe truth-telling pathway: notice harm, document what is known, tell a trusted adult, and seek appropriate protection.",
        "God of justice, give truth-tellers wisdom and courage, hold powerful people accountable, and protect those who are harmed.",
        "Why should children seek trusted adult help rather than confront a dangerous or powerful person alone?",
    ),
    98: (
        "How does Psalm 51 move beyond excuses toward mercy, inward truth, a renewed heart, and a willing spirit?",
        "Privately name one wrong, one truthful confession, and one repair step; never require public disclosure of sensitive harm.",
        "Merciful God, create truth within us and lead us into confession, changed behavior, repair, and respect for consequences.",
        "How is repentance more than feeling sorry, and why does forgiveness never erase needed safety boundaries?",
    ),
    99: (
        "How do shepherd, path, valley, table, oil, and home images describe God's provision and presence without promising a hardship-free life?",
        "Draw a path through green pasture, dark valley, prepared table, and home; add one need or hope at each landmark.",
        "Shepherd God, guide our steps, provide what we need, stay near in dark valleys, and lead us toward faithful rest.",
        "Which image from this psalm speaks to our present season, and what does it invite us to trust or do?",
    ),
    100: (
        "How does Psalm 46 name collapsing ground, conflict, and fear while locating refuge in God's presence rather than denial?",
        "Make a REFUGE PLAN with a calm space, emergency contact, grounding practice, and one verse-shaped truth.",
        "God our refuge, steady us in upheaval and help us combine prayerful trust with wise safety plans.",
        "How can stillness before God work alongside practical preparation and help from others?",
    ),
    101: (
        "How do thirst, tears, memory, questions, and repeated hope show a faithful person speaking honestly through deep sadness?",
        "Create an emotion-weather map and add two hope anchors: a trusted person and a healthy next step.",
        "God of living water, meet us in sadness, receive our questions, and connect us with wise support and renewed hope.",
        "What helps us treat sadness honestly rather than shame it, hide it, or carry it alone?",
    ),
    102: (
        "How can fear and trust appear in the same prayer, and what comfort comes from believing that tears and suffering matter to God?",
        "Make a FEAR-TO-SUPPORT card: name the fear, choose a safe action, and identify someone to contact.",
        "Attentive God, receive our fear, remember our tears, protect us from harm, and guide our next wise step.",
        "What safe action can we take while we are still afraid rather than waiting to feel fearless?",
    ),
    103: (
        "Why does the psalmist ask not only for forgiveness but also for inward truth, a clean heart, a steady spirit, and restored willingness?",
        "Wash a reusable heart-shaped stone, then privately write one honest change and one repair step.",
        "Merciful God, create a clean heart, renew a steady spirit, and make our changed actions match our confession.",
        "What is the difference between wanting consequences to disappear and wanting our heart and behavior to change?",
    ),
    104: (
        "How does Psalm 103 remember forgiveness, healing, justice, compassion, human frailty, and enduring covenant love together?",
        "Create a blessing wheel with four sections: mercy received, help noticed, justice sought, and compassion shared.",
        "Compassionate God, keep us from forgetting Your mercy and move gratitude toward justice and kindness.",
        "How can gratitude remember real pain while also noticing mercy, help, and reasons for hope?",
    ),
    105: (
        "How do place, mighty acts, instruments, movement, and breath expand praise into a many-sounded response from all creation?",
        "Build a praise soundscape with claps, taps, hums, instruments, movement, or silent visual rhythm so everyone can participate.",
        "Worthy God, receive every sincere form of praise and unite our different gifts in joyful worship.",
        "How can we make shared worship energetic, accessible, and welcoming to different bodies and abilities?",
    ),
    106: (
        "Why does Solomon ask for a listening, discerning heart to govern people well instead of asking for status, wealth, or a long life?",
        "Make a WISDOM LENS with three questions: Have I listened? Who is affected? What serves the good?",
        "Generous God, give us listening hearts, moral discernment, humility about our limits, and concern for people affected by our choices.",
        "Which upcoming decision needs careful listening and concern for others more than a quick answer?",
    ),
    107: (
        "How does Solomon's startling test reveal which claimant is willing to surrender her claim so the vulnerable child can live?",
        "Do not reenact the threat; instead, review a pretend case by listing facts, needs, risks, and the safest just outcome.",
        "God of justice, help decision-makers listen carefully, protect vulnerable people, and seek truth without causing new harm.",
        "Why must wise justice protect people rather than merely prove who can win an argument?",
    ),
    108: (
        "How do careful design, skilled work, long preparation, and God's call to covenant faithfulness shape the temple project?",
        "Draw a simple blueprint and label four foundations for shared worship: truth, care, beauty, and faithful practice.",
        "God our foundation, make our work careful and beautiful while keeping faithful relationship more important than impressive buildings.",
        "How can a beautiful project serve worship without becoming more important than the people or the God it is meant to honor?",
    ),
    109: (
        "How does Solomon admit that even heaven cannot contain God while asking Him to hear prayers directed toward the temple?",
        "Create a prayer window with four directions: praise, confession, request, and listening.",
        "Uncontainable God, meet us with covenant mercy and teach us to pray with humility, honesty, and attention.",
        "How can a special place focus prayer without making us think God is limited to one building?",
    ),
    110: (
        "How does the Queen of Sheba bring hard questions, observe evidence, and test reports before offering praise and exchanging gifts?",
        "Write three hard-question cards, then name a reliable source or observation that could help investigate each one.",
        "God of truth, welcome our sincere questions and teach us to test claims, recognize wisdom, and exchange gifts with respect.",
        "What question deserves patient investigation instead of a shallow or defensive answer?",
    ),
    111: (
        "How do Solomon's repeated compromises and divided worship gradually pull his heart away, despite the wisdom he had received?",
        "Make an INFLUENCE COMPASS: people, habits, media, and desires; mark what draws you toward or away from faithfulness.",
        "Faithful God, expose divided loyalties and help us choose relationships and habits that strengthen wholehearted worship.",
        "Which repeated influence is shaping our heart, and what boundary or better habit might redirect us?",
    ),
    112: (
        "How do loyal teaching, whole-heart trust, humility, generosity, and loving correction describe a path that acknowledges God?",
        "Draw a path map with TRUST, LISTEN, SHARE, and LEARN markers; star the next faithful step.",
        "Guiding God, keep us from self-reliance and lead us in trust, humility, generosity, and teachability.",
        "How can we receive loving correction without assuming that every hardship is punishment?",
    ),
    113: (
        "How does Rehoboam reject the elders' call to lighten the people's burden, follow harsher advice, and answer in a way that deepens division?",
        "Build a COUNSEL CHECK with four boxes: Who is affected? What experience supports the advice? Does it reduce harm? Does it serve rather than control?",
        "God of wisdom, make us teachable, slow to threaten, willing to listen across generations, and ready to use influence in service.",
        "What makes advice trustworthy, and how can a harsh answer turn a disagreement into a deeper fracture?",
    ),
    114: (
        "How does Jeroboam's fear of losing power lead him to manufacture rival worship centers, convenient substitutes, and a new religious system?",
        "Make a SUBSTITUTE TEST: name one good desire, one shortcut that could distort it, and one faithful way to pursue it.",
        "Faithful God, expose the fears behind our shortcuts and keep our worship centered on You rather than convenience, control, or image.",
        "When can convenience quietly become a substitute for obedience, truth, or wholehearted worship?",
    ),
    115: (
        "How do the prophet's message, the split altar, Jeroboam's powerless command, and the healing of his hand show both warning and mercy?",
        "Create a COURAGE SCRIPT: truth to say, respectful tone, boundary to keep, and merciful help to offer.",
        "God of truth and mercy, give us courage to speak clearly without cruelty, obey our assignment, and respond to need with compassion.",
        "How can we oppose a harmful action while still seeking the good of the person responsible for it?",
    ),
    116: (
        "How do Asa's reforms, years of rest, preparation, and prayer before an overwhelming army join responsible action with dependence on God?",
        "Draw a two-part shield labeled PREPARE and PRAY; add one wise action and one honest request for a current challenge.",
        "Lord our help, teach us to remove what pulls us away, prepare responsibly, and rely on You when our strength feels small.",
        "Why are preparation and prayer partners rather than opposites?",
    ),
    117: (
        "How do Jehoshaphat and the people respond to a terrifying threat by seeking God together, remembering His character, naming their need, and waiting?",
        "Make a CRISIS PRAYER with four movements: REMEMBER, NAME, ASK, WATCH.",
        "God who rules over every power, meet us when we do not know what to do and turn our eyes toward You with honest, shared prayer.",
        "What changes when a family names both its fear and its dependence instead of pretending to have control?",
    ),
    118: (
        "How do trust, worship, and careful obedience shape Judah's response before God brings an unexpected victory and surrounding rest?",
        "Create a BRAVE PRAISE playlist or spoken refrain for a hard day, then choose one wise next step that agrees with that trust.",
        "Mighty God, ground our courage in Your character, help us worship before outcomes are visible, and lead us in wise obedience.",
        "How can praise strengthen courage without becoming a way to deny danger or avoid responsible action?",
    ),
    119: (
        "Why does Hanani rebuke Asa for relying on a political alliance instead of the Lord, and what does God's searching support reveal about wholehearted trust?",
        "Make a RELIANCE MAP: list HELPERS, RESOURCES, and GOD; draw healthy connections without treating any human tool as ultimate.",
        "All-seeing God, make our hearts fully Yours, help us use human support wisely, and keep us from trusting strategies more than You.",
        "How can we accept practical help while still remembering that no person, plan, or resource is our ultimate security?",
    ),
    120: (
        "How do the hidden brook, daily food brought by ravens, and the brook eventually drying up show both God's provision and Elijah's need to follow changing instructions?",
        "Make a DAILY BREAD inventory: water, food, shelter, people, skills; circle one gift to notice and one to share.",
        "Provider God, thank You for ordinary gifts; help us receive today's provision, adapt when circumstances change, and share without fear.",
        "How can gratitude for today's provision coexist with honest concern and wise planning for tomorrow?",
    ),
    121: (
        "How do the widow's scarcity, Elijah's difficult request, her courageous hospitality, and the continuing flour and oil reveal dependence without promising an easy life?",
        "Use three small containers labeled HAVE, NEED, and SHARE; name one realistic act of generosity that does not ignore safety or responsibility.",
        "God of enough, see people facing scarcity, guide generous choices, protect the vulnerable, and teach communities to share burdens together.",
        "What makes generosity courageous, and why should people in need never be pressured or shamed into giving?",
    ),
    122: (
        "How do the widow's grief, Elijah's honest cry, persistent prayer, and the child's restored life show that Scripture makes room for anguish and compassion?",
        "Create a CARE CARD with four options: listen, bring practical help, pray with permission, and connect to trusted support.",
        "Compassionate God, receive honest grief, surround hurting families with wise care, and bring the restoration You know is needed.",
        "How can we stay present with grief without offering shallow explanations or treating prayer like a formula?",
    ),
    123: (
        "How do Elijah's call to choose, the repaired twelve-stone altar, abundant water, simple prayer, and God's answer expose divided loyalty?",
        "Do not imitate the fire scene; build a paper LOYALTY ALTAR with twelve stones naming truths, practices, and people that support faithful worship.",
        "Living God, turn divided hearts toward You, expose false loyalties, and make our worship sincere rather than performative.",
        "Which competing loyalty most often asks for the attention, identity, or trust that belongs to God?",
    ),
    124: (
        "How does God meet an exhausted, frightened Elijah with sleep, food, water, and gentle care before sending him onward?",
        "Make a REST-AND-HELP plan: sleep, nourishment, safe person, honest words, and professional help when needed.",
        "Tender God, meet exhausted and fearful people with practical care, safe support, and courage for the next manageable step.",
        "Why is receiving rest and help an act of wisdom rather than a failure of faith?",
    ),
    125: (
        "How do wind, earthquake, fire, a quiet voice, God's repeated question, a renewed mission, and news of faithful others reshape Elijah's isolation?",
        "Try a QUIET LISTEN practice: one minute of silence, one honest feeling, one truth from the passage, one wise next step.",
        "God who speaks, quiet our noise, meet us honestly, correct our distorted perspective, and reconnect us to purpose and community.",
        "How can quiet attention help us notice truth without assuming every inner thought is God's voice?",
    ),
    126: (
        "How does Elisha pause his work, respond to Elijah's call, provide a farewell meal, and deliberately enter a new season of service?",
        "Make a CALLING BRIDGE: gifts behind me, people to honor, responsibilities to finish, and the next faithful step ahead.",
        "Calling God, help us respond thoughtfully, honor people affected by change, release what must end, and serve with humility.",
        "What is the difference between an impulsive escape and a carefully confirmed next step?",
    ),
    127: (
        "How do Elijah's final journey, the parted Jordan, Elisha's request for an heir's share, grief at separation, and the returning mantle mark both loss and calling?",
        "Make a LEGACY MANTLE from paper: write one gift received, one lesson to carry, and one responsibility to practice humbly.",
        "God across generations, comfort us in change, help us honor faithful mentors, and make us humble stewards of what we receive.",
        "How can we continue someone's faithful influence without trying to copy their personality or claim their status?",
    ),
    128: (
        "How do the widow's debt crisis, borrowed jars from neighbors, poured oil, paid debts, and remaining provision join divine help with community participation and practical action?",
        "Create a JARS OF SUPPORT map: need, trusted people, available resources, action, and follow-through.",
        "God of provision and justice, protect families under financial pressure, connect them to trustworthy help, and guide practical next steps with dignity.",
        "Why is asking a safe community for help sometimes part of courage rather than evidence of failure?",
    ),
    129: (
        "How do the Shunammite woman's attentive hospitality, a simple furnished room, and Elisha's desire to bless her show mutual care without turning generosity into a transaction?",
        "Design a WELCOME SPACE on paper with four labels: safety, rest, privacy, and thoughtful care.",
        "Welcoming God, make our hospitality observant, safe, noncontrolling, and free from demands for repayment.",
        "How can we welcome someone in a way that respects privacy, boundaries, and what they actually need?",
    ),
    130: (
        "How do the mother's grief, determined journey, refusal of shallow reassurance, Elisha's sustained presence, and the child's restoration portray urgent compassion?",
        "Make a STAY-PRESENT plan: believe the concern, seek urgent help, remain nearby, pray with permission, and avoid easy explanations.",
        "Compassionate God, hear anguished families, guide helpers to respond urgently, and surround suffering people with steady presence and wise care.",
        "What does faithful presence sound like when someone is grieving and does not need a quick explanation?",
    ),
    131: (
        "How do a servant girl's courageous suggestion, Naaman's expectations and anger, wise servants, simple washing, and healing reveal humility across differences of status and nationality?",
        "Build a HUMILITY LADDER: listen to overlooked voices, release pride, follow wise guidance, give thanks; add 'use appropriate medical care.'",
        "Healing God, free us from stigma and pride, help us listen across differences, and guide us toward wise spiritual, relational, and medical care.",
        "Whose trustworthy voice might be easy to dismiss because of age, status, background, or role?",
    ),
    132: (
        "Why does Elisha pause for one worker's borrowed axe head, ask where it fell, and respond to a practical loss that might seem small to others?",
        "Make a BORROWED-CARE checklist: ask permission, use carefully, report problems honestly, repair or replace when possible, return promptly.",
        "God who notices small losses, make us responsible with what belongs to others and compassionate when an accident creates fear or cost.",
        "How does taking responsibility for borrowed things build trust even when an accident was unintentional?",
    ),
    133: (
        "How do opened eyes, protection without panic, restrained power, a shared meal for captured enemies, and release turn a dangerous confrontation toward de-escalation?",
        "Create a PEACE TABLE with steps: see clearly, reduce danger, refuse revenge, meet basic needs, choose a safe path forward.",
        "God of peace, open our eyes beyond fear, restrain revenge, protect people in danger, and guide courageous de-escalation with wise boundaries.",
        "How can mercy interrupt hostility without pretending danger is harmless or abandoning appropriate protection?",
    ),
    134: (
        "How do the radiant throne, repeated 'holy,' Isaiah's confession, cleansing, and God's call move him from awe to honest readiness?",
        "Create an AWE-TO-ACTION window with four panes: SEE God's greatness, TELL the truth, RECEIVE grace, RESPOND faithfully.",
        "Holy God, awaken wonder without terror, lead us into honest confession, assure us of grace, and make us ready to serve.",
        "Why should a vision of God's holiness produce humility and willing service rather than pride or shame?",
    ),
    135: (
        "How does God offer frightened King Ahaz a sign of His presence while Ahaz hides resistance behind religious-sounding words?",
        "Make an IMMANUEL reminder card: FEAR I can name, PRESENCE I can remember, WISE HELP I can receive, NEXT STEP I can take.",
        "God with us, uncover false excuses, meet us in fear, and help us receive trustworthy guidance and take faithful action.",
        "How can humble-sounding words sometimes hide our refusal to trust, ask for help, or face a decision?",
    ),
    136: (
        "How do deep darkness, dawning light, broken oppression, a promised child, and a kingdom of justice and peace create durable hope?",
        "Build a LIGHT-IN-DARKNESS lantern from paper; write one burden to name, one just action to take, and one promise to remember.",
        "Prince of Peace, shine in places of fear and oppression, guide just action, and make our hope active, patient, and truthful.",
        "What is the difference between hope that ignores darkness and hope that brings light into it?",
    ),
    137: (
        "How do the shoot from Jesse, Spirit-given wisdom, justice for people with little power, and reconciled creation redefine strong leadership?",
        "Design a PEACEABLE KINGDOM mosaic with tiles labeled wisdom, understanding, counsel, courage, knowledge, justice, and peace.",
        "Righteous King, give leaders wisdom, defend people with little power, restrain harm, and grow peace rooted in justice.",
        "Why is peace more than quiet, and how does fair protection help genuine peace grow?",
    ),
    138: (
        "How does the everlasting Creator's unfailing strength answer people who feel unseen, exhausted, or unable to continue?",
        "Make an ENERGY AND HOPE gauge: what drains me, what restores me, who can help, what can wait, and today's next step.",
        "Everlasting God, see the weary, renew strength in Your timing, and guide us toward rest, support, patience, and faithful movement.",
        "How can waiting on God include rest, medical care, shared burdens, and patient action rather than passive denial?",
    ),
    139: (
        "How do the Servant's rejection, undeserved suffering, sin-bearing, vindication, and promised fruit reveal costly rescue in Christian reading?",
        "Create a RESCUE-NOT-ABUSE card: Jesus bears sin; victims may seek safety; suffering is never permission for abuse; love confronts harm.",
        "Suffering Servant, thank You for costly love; protect people from harm, bring truth and justice, and help us receive grace without glorifying abuse.",
        "Why must Jesus' willing sacrifice never be used to pressure someone to remain in abuse or accept preventable harm?",
    ),
    140: (
        "How do the Spirit's anointing, good news for the poor, binding of broken hearts, liberty, comfort, and rebuilding join proclamation with restoration?",
        "Make a GOOD-NEWS MAP: listen to a community need, ask permission, partner with local helpers, choose one useful action, follow up.",
        "Spirit of the Lord, make good news visible through humble listening, freedom, comfort, repair, and long-term partnership.",
        "How can we serve with people rather than treating them as projects or assuming we know what they need?",
    ),
    141: (
        "How do God's prior knowledge, Jeremiah's youth and uncertainty, God's promised presence, and the touch on his mouth frame calling as grace and responsibility?",
        "Make a CALLING PROFILE: gifts growing, limits to admit, trusted mentors, people to serve, one skill to practice next.",
        "Calling God, free us from pride and self-rejection, give us wise mentors, and equip us to serve faithfully within safe, age-appropriate responsibility.",
        "How can we take a calling seriously without pretending we are fully ready or using 'God told me' to avoid wise counsel?",
    ),
    142: (
        "How does the contrast between a spring of living water and cracked, self-made cisterns expose misplaced trust that cannot hold what it promises?",
        "Draw a SOURCE CHECK: what promise attracts me, what it actually supplies, what it costs, and whether it leads toward truth and life.",
        "Living God, expose substitutes that cannot sustain us and redirect our desires toward truth, healthy community, and Your faithful presence.",
        "Which habits or promises look satisfying at first but leave us thirstier, more anxious, or less free?",
    ),
    143: (
        "How does the potter reworking spoiled clay illustrate God's responsive dealings with a nation, including warning, repentance, and changed outcomes?",
        "Shape clay or dough, then make a RESHAPING PLAN: notice what is not working, soften, seek guidance, change one practice, review the result.",
        "Patient Potter, keep us teachable and responsive; reshape harmful patterns without letting anyone use this image to justify control or abuse.",
        "Why is being teachable different from letting another person control, demean, or erase us?",
    ),
    144: (
        "How do Jeremiah's anguish, public ridicule, desire to stop speaking, inner fire, and renewed praise show costly faithfulness without hiding emotional pain?",
        "Create a TRUTH-WITH-SUPPORT plan: message, motive, safe setting, trusted ally, respectful words, and boundary if harm escalates.",
        "God who hears lament, receive our anger and exhaustion, protect truth-tellers, and give courage joined to wisdom, support, and safe boundaries.",
        "When does courageous truth-telling need a trusted ally, a safer setting, or professional support?",
    ),
    145: (
        "How does God's letter tell exiles to build, plant, form households, seek the city's welfare, reject false shortcuts, and trust through a long wait?",
        "Make a CITY GOOD plan: listen locally, choose one shared need, partner with existing helpers, contribute a skill, and keep showing up.",
        "God of every place, make us faithful during long waits, protect us from false promises, and help us seek our neighbors' good with humility.",
        "How does Jeremiah 29 challenge the idea that hope always means quick success or escape from difficult circumstances?",
    ),
    146: (
        "What is new about God's covenant promise to write instruction on hearts, form a knowing community, and forgive sin rather than merely demand external compliance?",
        "Create a HEART-AND-HABIT card: truth to internalize, practice that reinforces it, person who can encourage me, grace when I fail.",
        "Covenant God, write Your ways deeply in us, forgive our sin, grow genuine knowledge of You, and align our habits with transformed hearts.",
        "How can outward habits support inner change without becoming a performance that hides the heart?",
    ),
    147: (
        "How does the poet remember bitterness and displacement yet deliberately recall steadfast love, new mercies, patient hope, and God's reluctance to cause grief?",
        "Make a MORNING MERCIES page: grief I will not minimize, help I need, mercy I noticed, hope I can hold, next gentle step.",
        "Faithful God, meet people in trauma and grief, renew mercy each morning, connect us to support, and sustain hope without rushing sorrow.",
        "How can we remember mercy without denying loss, silencing lament, or demanding that healing happen quickly?",
    ),
    148: (
        "How do forced exile, renamed identities, foreign education, a respectfully negotiated food test, and God-given wisdom show faithful adaptation without total assimilation?",
        "Make an IDENTITY PASSPORT: pressures around me, convictions I will keep, customs I can learn, respectful request, trusted support.",
        "God with us in unfamiliar places, guard our identity, give us respectful courage, and help us learn wisely without surrendering conviction.",
        "How can we participate respectfully in a new culture while keeping convictions, and when should a health decision include qualified advice?",
    ),
    149: (
        "How do Daniel's calm request for time, shared prayer with friends, revealed mystery, and public credit to God turn a deadly crisis toward preservation?",
        "Create a CRISIS RESPONSE constellation: pause, gather facts, ask time, pray together, seek wisdom, give credit, protect people.",
        "Revealing God, slow our panic, connect us to wise community, and help us use insight humbly for the protection of others.",
        "Why is Daniel's first response neither panic nor pretending to know what he has not yet received?",
    ),
    150: (
        "How does the fragile multi-metal statue contrast temporary empires with the stone and lasting kingdom established by God?",
        "Build a POWER SCALE: impressive appearance, hidden weakness, people affected, accountability, what lasts.",
        "Eternal King, expose fragile pride, hold every power accountable, and teach us to use influence in ways shaped by Your lasting justice.",
        "What kinds of power look permanent but contain weaknesses that truth, time, or accountability will reveal?",
    ),
    151: (
        "How do coercive worship, the friends' 'even if not' trust, the furnace, God's presence, and rescue display allegiance without promising every faithful person immediate escape?",
        "Do not recreate fire or danger; make an EVEN-IF shield: conviction, respectful words, safe support, wise boundary, trust beyond outcome.",
        "God present in trial, protect people under coercion, strengthen faithful boundaries, and sustain trust whether rescue is immediate or delayed.",
        "Why is 'God can rescue us' different from assuming faithful people will always avoid suffering?",
    ),
    152: (
        "How do Belshazzar's misuse of sacred vessels, proud feast, ignored history, mysterious writing, Daniel's refusal of reward, and sudden judgment expose arrogant power?",
        "Create a WALL OF ACCOUNTABILITY: privilege received, warning ignored, people dishonored, truth spoken, repair still possible.",
        "Holy Judge, keep us from treating people or sacred things as props, make us receptive to warning, and give us courage to speak truth without bribery.",
        "How can celebration become destructive when it humiliates others, ignores history, or treats power as exemption from accountability?",
    ),
    153: (
        "How do Daniel's public integrity, jealous officials, manipulated law, established prayer rhythm, and open window show steady faith rather than sudden performance?",
        "Design a STEADY PRAYER WINDOW: regular time, honest words, safe practice, wise counsel, courage under pressure.",
        "Listening God, form quiet integrity before crises arrive and guide believers facing unjust rules with courage, wisdom, and appropriate support.",
        "How can consistent spiritual practice prepare us for pressure without turning courage into reckless performance?",
    ),
    154: (
        "How do the sealed den, the king's sleepless concern, God's protection, Daniel's innocence, and the final decree testify to deliverance amid an unjust system?",
        "Make a RESCUE-AND-JUSTICE path: protect the threatened, verify truth, release the innocent, stop abuse of power, reject revenge and collective punishment.",
        "Rescuing God, protect people trapped by unjust systems, expose false accusations, free the innocent, and lead justice away from revenge.",
        "Why should Daniel's rescue inspire protection of the innocent without making the story's harsh retaliation a model for us?",
    ),
    155: (
        "How do Esther's orphaned background, Mordecai's care, limited choices inside royal power, concealed identity, and unexpected favor place her within a complicated system?",
        "Create an AGENCY MAP: choices I have, pressures I face, safe people, information to protect, help I can request, next wise action.",
        "God who sees hidden people, protect those with limited choices, provide trustworthy advocates, and open wise paths without romanticizing coercion.",
        "How can we honor Esther's courage while acknowledging that the royal search involved unequal power and constrained choices?",
    ),
    156: (
        "How do Mordecai's attention, report through Esther, verification, written record, and temporarily unrewarded service show quiet integrity?",
        "Make a SAFE REPORT chain: notice, write facts, tell a trusted person, verify, protect privacy, follow up.",
        "God of truth, make us attentive to danger, careful with facts, wise about reporting, and faithful even when good work is not immediately recognized.",
        "Why should a serious concern be reported through safe, trustworthy channels instead of spread as rumor?",
    ),
    157: (
        "How do wounded pride, prejudice against an entire people, bribed authority, sealed bureaucracy, and public confusion turn one conflict into organized mass harm?",
        "Create a PREJUDICE ALERT: dehumanizing label, group blame, unchecked power, secret incentive, people at risk, intervention point.",
        "God of justice, expose hatred before it becomes policy, protect targeted communities, and give leaders courage to interrupt dehumanization.",
        "What warning signs show that frustration with one person is being turned into blame or danger for an entire group?",
    ),
    158: (
        "How do public lament, Mordecai's challenge, Esther's fear, shared fasting, communal solidarity, and her decision to act create a turning point?",
        "Build a COURAGE CIRCLE: people at risk, voices to hear, support to gather, cost to name, wise action, backup plan.",
        "God of courage, connect brave action to community support, protect people at risk, and help us count the cost without surrendering to fear.",
        "Why is Esther's courage a communal story rather than a lone-hero story?",
    ),
    159: (
        "How do Esther's preparation, respectful approach, first request, two banquets, and deliberate timing show strategic courage rather than impulsive confrontation?",
        "Design a WISE APPROACH plan: goal, audience, timing, first request, allies, evidence, safety, next meeting.",
        "Wise God, give advocates courage joined to patience, good timing, clear requests, trustworthy allies, and protection from retaliation.",
        "When can careful pacing make truth-telling more effective without becoming avoidance?",
    ),
    160: (
        "How do Esther identify herself with the threatened people, name the harm, expose Haman, and appeal for protection while hidden violence becomes visible?",
        "Create a TRUTH-AT-THE-TABLE card: identity, harm, evidence, person responsible, protection requested, accountable next step.",
        "God of justice, give threatened people voice, expose concealed harm, guide authorities toward protection, and keep us from celebrating another person's death.",
        "How can we seek strong accountability and protection without turning justice into delight in humiliation or death?",
    ),
    161: (
        "How do written remembrance, shared meals, gifts to one another, care for people in poverty, and annual practice turn rescue into communal memory?",
        "Plan a RESCUE REMEMBRANCE: story to preserve, gratitude meal, mutual gift, generosity partner, safety lesson, yearly date.",
        "Delivering God, help communities remember rescue truthfully, celebrate without exclusion, share resources, and protect future generations.",
        "Why should a rescue celebration include generosity and memory rather than only entertainment?",
    ),
    162: (
        "How do Cyrus's decree, returned temple vessels, voluntary travelers, and neighbors' contributions open a path home through both public policy and personal participation?",
        "Make a RETURN ROUTE: door opened, resources restored, choice to discern, companions, contribution, first faithful step.",
        "God who opens paths, guide displaced people toward safety and belonging, move leaders toward justice, and make communities generous partners.",
        "Why might faithful people make different decisions about returning, remaining, or supporting others who go?",
    ),
    163: (
        "Why does the returned community rebuild the altar before the temple, gather in unity, follow the teaching, and worship even while fear remains?",
        "Build a FIRST-THINGS foundation with cards labeled safety, worship, truth, community, daily faithfulness; place them in thoughtful order.",
        "God our center, meet communities rebuilding after loss, steady them amid fear, and help them begin with faithful, life-giving foundations.",
        "How can worship accompany fear honestly rather than pretending danger or trauma has disappeared?",
    ),
    164: (
        "How do music, shouting, older people's weeping, younger people's joy, and the blended sound at the foundation honor different memories of the same moment?",
        "Create a JOY-AND-TEARS soundboard: what feels hopeful, what has been lost, what each generation remembers, how we can listen without correction.",
        "God of every generation, receive celebration and grief together, help us listen across memories, and keep hope from silencing sorrow.",
        "Why can the same change feel like joyful progress to one person and painful loss to another?",
    ),
    165: (
        "How do Nehemiah's careful questions, grief over real conditions, fasting, confession, covenant memory, and specific request turn news into responsible concern?",
        "Use a NEWS-TO-CARE filter: verify, listen to affected people, lament, confess shared failures, learn, plan, ask what help is wanted.",
        "God who hears, keep us from consuming suffering as spectacle; turn verified news into humility, prayer, learning, and responsible partnership.",
        "What helps concern become informed care rather than panic, gossip, or a desire to be the hero?",
    ),
    166: (
        "How do months of prayer, the king's question, Nehemiah's brief prayer, concrete timeline, letters, resources, and awareness of opposition form a wise request?",
        "Draft a PERMISSION-AND-PLAN page: need, decision-maker, clear request, timing, resources, safety, accountability, follow-up.",
        "Wise God, help advocates prepare thoroughly, speak clearly, use authority responsibly, and anticipate both support and resistance.",
        "Why does careful planning strengthen prayerful courage rather than compete with trust in God?",
    ),
    167: (
        "What do priests, craftspeople, officials, families, daughters, nearby residents, and reluctant nobles reveal about shared work and unequal participation?",
        "Build a SIDE-BY-SIDE wall chart: task, skill needed, accessible role, owner, support, handoff, appreciation; leave room for different abilities.",
        "Builder God, honor every useful skill, make work accessible, confront status-based refusal, and help teams share responsibility without exploitation.",
        "How can a project value different abilities without overloading the willing or shaming people who need accommodation?",
    ),
    168: (
        "How do public reading, careful explanation, understanding, tears, reassurance, celebration, and sharing food show that God's word forms an accessible community?",
        "Create a READ-UNDERSTAND-RESPOND card: hear, ask questions, explain plainly, name emotion, choose action, share with someone unprepared.",
        "God of truth and joy, make Your word understandable, welcome questions and emotion, and lead us toward generous, shared celebration.",
        "Why is explanation essential, and how does sharing with people who lack food complete the community's response?",
    ),
    169: (
        "Why does Amos warn that the day people expect, reject worship music, and demand justice and righteousness like an ever-flowing stream?",
        "Make a WORSHIP-AND-JUSTICE audit: song we sing, value we claim, person affected, unfair pattern, repair step, accountability partner.",
        "God of justice, align our worship with fair treatment, expose comfortable hypocrisy, and guide repair led by the needs and voices of affected people.",
        "How can worship become noise when our daily choices protect unfairness or ignore people who are harmed?",
    ),
    170: (
        "How does Micah move from escalating religious offerings to God's clear call to do justice, love mercy, and walk humbly?",
        "Build a THREE-STEP PATH: JUSTICE—make something fair; MERCY—offer loyal kindness; HUMILITY—listen, learn, and share power.",
        "God of covenant love, make our faith practical through fair action, durable mercy, teachability, and humility about our own power.",
        "Why are impressive religious gestures never a substitute for just, merciful, humble relationships?",
    ),
    171: (
        "How do Jonah's flight, the violent storm, the sailors' questions and prayers, Jonah's admission, and the great fish reveal resistance, consequence, and mercy?",
        "Do not imitate danger; make a RESPONSIBILITY COMPASS: call avoided, people affected, truth to admit, safe repair, help to receive, next obedience.",
        "Pursuing God, meet us when we run, protect people affected by our choices, and lead confession toward safe responsibility and repair.",
        "How can admitting responsibility help others without turning self-punishment or reckless danger into a solution?",
    ),
    172: (
        "How do God's renewed call, Jonah's warning, citywide response, changed behavior, and God's relenting show that judgment is meant to awaken repentance?",
        "Create a TURNAROUND MAP: hear truth, name harm, stop the pattern, repair what can be repaired, accept accountability, practice change.",
        "Merciful God, give people and communities courage to face harm honestly, change direction, repair damage, and receive mercy without entitlement.",
        "What evidence shows that repentance is more than feeling afraid or saying sorry?",
    ),
    173: (
        "How do Jonah's anger at mercy, God's questions, the plant, worm, scorching wind, and concern for Nineveh's people and animals expose narrow compassion?",
        "Make a COMPASSION EXPANDER: person I avoid, harm that must be named, shared humanity, safe boundary, good I can seek, justice I can support.",
        "Compassionate God, confront our prejudice, keep mercy joined to truth and accountability, and enlarge our concern for people and creation.",
        "How can we seek an opponent's good without excusing wrongdoing, abandoning boundaries, or denying the need for justice?",
    ),
    174: (
        "How does Habakkuk name agricultural collapse without denial, yet choose joy in God and describe strength for difficult terrain?",
        "Design a RESILIENT JOY pack: loss to name, practical need, person to contact, truth about God, small gratitude, next sure-footed step.",
        "God our strength, receive honest lament, provide practical help, and grow resilient joy that faces scarcity without pretending it away.",
        "Why is faithful joy compatible with grief, economic hardship, practical help, and urgent action?",
    ),
    175: (
        "How do God's presence, removal of judgment, rejoicing love, quieting care, gathering of the vulnerable, and restoration of shame form communal hope?",
        "Compose a BELONGING SONG with lines for presence, safety, quiet care, gathered outsiders, restored dignity, and shared celebration.",
        "Rejoicing God, draw near to fearful people, gather those pushed aside, restore dignity, and make our communities places of safe belonging.",
        "What would change if celebration centered people who are often excluded rather than treating them as an afterthought?",
    ),
    176: (
        "How do besieged weakness, little Bethlehem, a ruler with ancient roots, shepherd-like strength, worldwide security, and peace shape messianic hope?",
        "Build a SMALL-PLACE HOPE map: overlooked place, hidden strength, people needing safety, shepherd action, horizon of peace.",
        "God of Bethlehem, work through overlooked places, raise leaders who shepherd rather than dominate, and bring secure peace through Your Messiah.",
        "Why does God's promised ruler come from a small place, and how does shepherding redefine greatness?",
    ),
    177: (
        "How do a humble king on a donkey, removed war equipment, peace to nations, and freed prisoners of hope overturn triumph built on domination?",
        "Create a HUMBLE-KING contrast: spectacle versus presence, control versus service, weapons versus peace, captivity versus restored hope.",
        "King of peace, disarm our love of spectacle and control, free people trapped by fear, and teach leaders to serve with humble strength.",
        "What makes humility powerful rather than passive, and how can authority reduce fear instead of producing it?",
    ),
    178: (
        "How do the preparing messenger, unexpected arrival, refiner's fire, launderer's soap, purified service, and restored offering join welcome with needed change?",
        "Make a PREPARE-THE-WAY workshop: clear obstacle, test motive, clean practice, repair relationship, strengthen service, invite accountability.",
        "Purifying God, prepare us for Your presence, remove corruption without crushing dignity, and make our service honest, safe, and just.",
        "How is healthy refinement different from humiliation, harsh control, or perfectionism?",
    ),
    179: (
        "How do the day of accountability, sunrise of righteousness, healing, remembered instruction, and turned hearts hold justice and reconciliation together?",
        "Design a SUNRISE REPAIR wheel: truth, accountability, healing, remembered wisdom, listening across generations, safe reconciliation.",
        "God of healing light, expose destructive pride, protect vulnerable people, and turn generations toward one another with truth and safe boundaries.",
        "Why must reconciliation include truth, accountability, consent, and safety rather than forced closeness?",
    ),
    180: (
        "How do steadfast love, covenant promise, chosen service, enduring line, fatherly relationship, and worldwide purpose anchor the psalmist's song?",
        "Make a PROMISE-AND-LAMENT timeline: promise remembered, present tension, honest question, evidence of faithfulness, support while waiting.",
        "Promise-keeping God, help us remember Your covenant while speaking honestly about delay, disappointment, and the support we need.",
        "How can remembering a promise strengthen us without requiring us to deny present contradiction or pain?",
    ),
    181: (
        "How do the cry from the depths, honest guilt, abundant forgiveness, attentive waiting, watchmen's hope, and promised redemption form patient rescue?",
        "Create a WATCHMAN WAIT plan: cry honestly, receive forgiveness, name the long wait, seek support, watch for light, take today's faithful step.",
        "Redeeming God, hear people in the depths, assure forgiveness, provide wise support, and sustain hope through nights that do not end quickly.",
        "Why is waiting with hope different from pretending pain is small or refusing practical help?",
    ),
    182: (
        "How do many prior accounts, eyewitness testimony, careful investigation, orderly writing, and a reader's informed certainty describe responsible storytelling?",
        "Build a TRUSTED STORY desk: source, proximity, corroboration, sequence, purpose, uncertainty to name, conclusion supported.",
        "God of truth, make us careful listeners and honest storytellers who investigate, organize, credit sources, and avoid claiming more than evidence supports.",
        "How can careful source-checking strengthen faith and protect us from confidently repeating misinformation?",
    ),
    183: (
        "How do Zechariah's priestly service, fear, honest question, temporary silence, Elizabeth's pregnancy, and private gratitude hold long disappointment beside surprising promise?",
        "Make a WAITING-WITH-CARE timeline: grief to honor, work still possible, question to ask, promise not to force, support to offer, gratitude to notice.",
        "God who remembers, meet people carrying long disappointment, welcome honest questions, protect them from blame, and surround waiting with patient care.",
        "How can we support someone who is waiting without blaming them, predicting an outcome, or offering promises God has not given us?",
    ),
    184: (
        "How do Gabriel's greeting, Mary's fear, her thoughtful question, God's call, the sign of Elizabeth, and Mary's willing response show courageous trust?",
        "Build a COURAGEOUS-YES card: surprise, fear to name, question to ask, truth to hold, safe support, faithful next step.",
        "God who comes near, welcome our questions, steady us when obedience feels costly, and provide wise people who help us respond freely and faithfully.",
        "Why can genuine faith include fear, careful questions, trusted support, and a willing—not pressured—response?",
    ),
    185: (
        "How does Mary's song praise God's holiness, mercy, strength, reversal of pride and oppression, care for the hungry, and faithfulness to covenant promise?",
        "Compose a MAGNIFICAT JUSTICE SONG: praise God, name proud power, lift an overlooked voice, share food or resources, remember mercy, choose one repair.",
        "Mighty and merciful God, topple pride in us, lift people pushed down, fill the hungry, and make our worship visible through generous justice.",
        "How does Mary's praise challenge worship that celebrates God while ignoring hunger, unequal power, or people treated as insignificant?",
    ),
    186: (
        "How do Elizabeth's clear answer, Zechariah's written agreement, John's name, restored speech, communal wonder, prophecy, and dawn imagery reveal identity and calling?",
        "Create a NAME-AND-CALLING lantern: identity received, crowd pressure resisted, truth confirmed, voice restored, mercy proclaimed, path of peace prepared.",
        "God of tender mercy, free us from crowd pressure, restore truthful voices, and help every generation prepare paths of forgiveness, justice, and peace.",
        "How can a community honor a person's God-given identity and calling instead of forcing familiar expectations onto them?",
    ),
    187: (
        "How do imperial registration, difficult travel, limited lodging, a feeding trough, angelic good news, and shepherd witnesses reveal a Savior who enters ordinary vulnerability?",
        "Set a HUMBLE-WELCOME table: space to share, overlooked person to hear, practical need, resource to offer, good news to receive, peace to practice.",
        "Jesus, born in humility, make room in us for overlooked people, turn good news into practical welcome, and teach us peace that does not depend on status.",
        "How does God's arrival among ordinary and displaced people challenge the way our world assigns importance, comfort, and attention?",
    ),
    188: (
        "How do faithful practice, Spirit-led waiting, Simeon's blessing and warning, Anna's worship, lifelong witness, and public hope join joy with costly truth?",
        "Make an INTERGENERATIONAL WITNESS lamp: child to welcome, elder to hear, hope to name, hard truth to hold, grief to respect, story to pass on.",
        "Faithful God, help children and elders receive one another, hold joy and sorrow honestly, and speak hope without silencing hard truth.",
        "What can generations learn from one another when elders do not dismiss younger voices and younger people do not overlook faithful elders?",
    ),
    189: (
        "How do the star, long journey, Scripture, Herod's fear and deception, worship, costly gifts, divine warning, and a different road home contrast wise seeking with threatened power?",
        "Map a WISE-WORSHIP ROUTE: observe carefully, ask questions, consult Scripture, test motives, honor Jesus, protect the vulnerable, change route when warned.",
        "King Jesus, give us wisdom to seek truth, discern manipulative power, worship with costly love, protect vulnerable people, and choose safer paths when needed.",
        "What helps us recognize deceptive authority and change course without confusing politeness, loyalty, or tradition with obedience to God?",
    ),
    190: (
        "How do the festival journey, three-day search, Jesus among teachers, His parents' distress, honest conversation, return home, and continued growth hold curiosity, relationship, and responsibility together?",
        "Build a WISDOM-GROWTH bench: question to study, adult to consult, responsibility to practice, safety plan, skill to grow, reflection to treasure.",
        "God of wisdom, protect families in frightening separations and help children grow through curiosity, safe guidance, respectful conversation, and responsible freedom.",
        "How can children grow in wisdom and independence while families keep clear communication, age-appropriate boundaries, and safety plans?",
    ),
    191: (
        "How do John's wilderness call, repentance, baptism, warning against inherited status, visible fruit, coming judgment, and promise of the stronger One demand more than religious appearance?",
        "Grow a TURNAROUND-FRUIT tree: harmful pattern, truth to admit, behavior to stop, repair to begin, good fruit to practice, accountability to welcome.",
        "God of truth, move repentance beyond words, expose borrowed confidence, help us repair harm, and grow visible fruit through the power of Your Messiah.",
        "What evidence distinguishes genuine repentance from image management, fear of consequences, or an apology with no changed behavior?",
    ),
    192: (
        "How do Jesus' willing baptism, John's hesitation, shared obedience, opened heavens, descending Spirit, and the Father's delight reveal beloved identity before public ministry?",
        "Arrange BELOVED-BEFORE-BUILDING river stones: beloved, belonging, Spirit, obedience, mission, community support; place achievement after identity.",
        "Father, ground us in Your love, keep achievement from becoming our identity, and empower obedient service through Your Spirit and supportive community.",
        "How does receiving love before achievement change the way we face work, failure, competition, and service?",
    ),
    193: (
        "How do hunger, isolation, distorted Scripture, demands for proof, shortcuts to power, Jesus' truthful replies, and faithful endurance expose manipulative temptation?",
        "Chart a TEST-THE-SHORTCUT trail: real need, attractive offer, truth distorted, hidden cost, Scripture in context, wise support, faithful next step.",
        "Faithful Jesus, meet real needs, expose manipulative shortcuts, teach us to use Scripture honestly, and lead us toward wise support and faithful choices.",
        "Why is seeking food, medical care, rest, or trusted help not spiritual failure—and how can support strengthen resistance to temptation?",
    ),
    194: (
        "How do the Spirit's anointing, good news for poor and oppressed people, Jubilee freedom, hometown approval, grace toward outsiders, rising rage, and Jesus' safe departure reveal mission and resistance?",
        "Map a MISSION-AND-RESISTANCE route: good news, affected people, outsider included, privilege challenged, risk assessed, allies contacted, safe exit planned.",
        "Spirit of the Lord, make good news practical for oppressed people, confront exclusion, give courage with discernment, and provide allies and safe exits when resistance turns dangerous.",
        "Why can grace for outsiders provoke anger, and how can faithful courage include risk assessment, community support, and leaving danger?",
    ),
    195: (
        "How do John's witness, the disciples' questions, Jesus' invitation to come and see, Andrew's testimony, Simon's new name, Philip's invitation, Nathanael's doubt, and Jesus' insight form relational witness?",
        "Make an INVITATION CHAIN: witness honestly, welcome a question, invite exploration, name hope, allow doubt, see the person, leave room for response.",
        "Jesus, make our witness honest and hospitable, help us listen to doubt without ridicule, see people rather than projects, and invite without pressure.",
        "What makes an invitation respectful and trustworthy instead of manipulative, argumentative, or focused only on getting a quick response?",
    ),
    196: (
        "How do a wedding shortage, Mary's attention, Jesus' timing, servants' work, purification jars, abundant provision, revealed glory, and growing belief join quiet compassion to a larger sign?",
        "Build a QUIET-COMPASSION workshop: need noticed, dignity protected, request made, role assigned, resource used, action completed, gratitude offered.",
        "Jesus of abundant grace, help us notice ordinary needs, protect dignity, serve without spectacle, and recognize signs that deepen trust in You.",
        "How can we honor Cana's sign without pressuring anyone to consume alcohol, minimizing addiction, or confusing abundance with excess?",
    ),
    197: (
        "How do Jesus' call beside working nets, the brothers' response, His teaching and kingdom proclamation, widespread healing, and growing crowds connect discipleship with shared mission and compassionate action?",
        "Weave a CALL-AND-COST net: invitation heard, gift to offer, current responsibility, people affected, wise transition, partner for support, next faithful step.",
        "Jesus our caller, guide willing responses without coercion, help us honor responsibilities and affected people, and join proclamation to practical compassion.",
        "What distinguishes a faithful response to Jesus from impulsive pressure, avoidable harm, or a leader demanding control over someone's life?",
    ),
    198: (
        "How do poverty of spirit, mourning, meekness, hunger for justice, mercy, purity, peacemaking, persecution, and Jesus' promises redefine who is seen and blessed?",
        "Build a BEATITUDE MOUNTAIN: present reality, kingdom promise, person to honor, support to offer, justice to pursue, hope to practice.",
        "God of the overlooked, meet people in grief and hardship, grow mercy and peacemaking, satisfy hunger for justice, and keep us from romanticizing suffering.",
        "How can a community bless and support people who grieve, lack resources, or face persecution without praising the harm itself?",
    ),
    199: (
        "How do useful salt, a visible hill city, an uncovered lamp, good works, public witness, and praise directed to the Father describe influence with purpose?",
        "Light a PUBLIC-GOOD lantern: useful contribution, neighbor served, work made visible, motive checked, shared credit, praise redirected to God.",
        "Father of light, make our influence useful, our service visible without self-promotion, our teamwork generous, and our witness honest.",
        "How can good work be visible enough to help others while resisting performance, personal branding, or taking credit from a team?",
    ),
    200: (
        "How do Jesus' teaching on retaliation, costly generosity, enemy-love, prayer, the Father's common grace, and mature completeness interrupt cycles of hatred?",
        "Draw an ENEMY-LOVE boundary circle: harm named, distance needed, support contacted, retaliation refused, truth and justice pursued, prayer from safety, safe good considered.",
        "Jesus of courageous love, free us from revenge, protect people facing abuse, strengthen truthful boundaries, and guide justice, prayer, and safe acts of good.",
        "Why does loving an enemy never require staying in abuse, removing boundaries, avoiding authorities, or restoring unsafe contact?",
    ),
    201: (
        "How do vulnerable treasure, divided loyalty, birds and lilies, the Father's knowledge, daily needs, kingdom priorities, and today's trouble address both trust and anxiety?",
        "Open a DAILY-CARE ledger: need named, facts checked, resource available, help requested, action today, rest planned, tomorrow parked.",
        "Caring Father, meet material needs, calm us without shaming anxiety, provide wise budgeting, treatment and community support, and center today's faithful action.",
        "How can trust in God's care work alongside budgeting, medical or mental-health treatment, emergency help, rest, and realistic planning?",
    ),
    202: (
        "How do hearing, practicing, rock, sand, rain, floods, wind, survival, collapse, and Jesus' authority reveal the difference between admiration and embodied obedience?",
        "Run a FOUNDATION INSPECTION: teaching heard, practice observed, pressure test, weak spot, repair needed, skilled support, storm plan.",
        "God our foundation, move truth from admiration into practice, reveal weak places without shame, and help us repair with wise support before pressure comes.",
        "Why should this parable prompt preparation and repair rather than blaming people harmed by literal disasters or circumstances beyond their control?",
    ),
    203: (
        "How do a suffering servant, an officer's appeal, Jesus' willingness, the centurion's understanding of authority, remarkable trust, and promised inclusion reveal power used for care?",
        "Map AUTHORITY-FOR-CARE: person suffering, dignity and voice, power you hold, access to use, expert help, urgent action, follow-up.",
        "Jesus of compassionate authority, center people who suffer, make leaders humble, mobilize medical and practical help, and use power to serve rather than control.",
        "How can someone use position, money, knowledge, or access for another person's care while honoring dignity, consent, and expert help?",
    ),
    204: (
        "How do an inaccessible crowd, determined friends, an opened roof, Jesus' forgiveness, skeptical teachers, visible healing, a carried mat, and communal amazement reveal authority and barrier-breaking care?",
        "Draft an ACCESS-AND-CARE roof plan: person's voice and goal, barrier identified, safe alternative, team roles, owner consent and repair, professional care, follow-up.",
        "Jesus of forgiveness and healing, teach communities to remove barriers, honor disabled people's voice, seek skilled care, repair disruption, and never assign blame.",
        "How can we pursue access and care without assuming every disabled person wants cure, equating disability with personal sin, or speaking over the person?",
    ),
    205: (
        "How do Jesus' invitation to cross, His exhausted sleep, sudden storm, frightened disciples, urgent cry, commanding word, great calm, and searching questions hold vulnerability beside authority?",
        "Set a STORM-RESPONSE station: hazard alert, life jacket, skilled help, fear named, grounding practice, prayer, aftercare and debrief.",
        "Lord of wind and sea, meet us in panic, protect rescuers and travelers, provide skilled help, calm what You will, and steady us through what continues.",
        "Why does trust in Jesus strengthen—not replace—life jackets, weather warnings, emergency plans, trained help, and honest fear?",
    ),
    206: (
        "How do isolation among tombs, self-harm, failed restraint, Jesus' restoring authority, community fear, the man's clothed calm, his request, and his own testimony trace dignity and reintegration?",
        "Build a DIGNITY-AND-FREEDOM care map: immediate safety, person not label, medical and mental-health care, spiritual support, protective boundaries, community return, story owned by person.",
        "Liberating Jesus, protect people in crisis, restore dignity, provide medical, mental-health and spiritual support, and make communities safer for return and belonging.",
        "Why must this passage never become a shortcut for labeling mental illness as demonic or replacing qualified care with fear, force, or shame?",
    ),
    207: (
        "How do Jairus's urgent plea, a woman's long-hidden suffering, courageous touch, Jesus' attentive pause, public dignity, devastating news, protected privacy, and restored life hold two needs together?",
        "Make a TWO-STORY CARE CLOCK: urgent need, hidden need, each person's voice, consent and privacy, medical help, grief support, hope without guarantees.",
        "Jesus of attentive compassion, see urgent and hidden suffering, protect privacy and dignity, provide medical care and grief support, and sustain hope without false promises.",
        "How can faith communities pray boldly while refusing to blame people, delay medical care, or promise a particular healing outcome?",
    ),
    208: (
        "How do a hungry crowd, Jesus' testing question, a child's small meal, organized seating, thanksgiving, shared distribution, abundance, leftovers, and rejected celebrity power shape provision?",
        "Plan a SHARE-WITH-DIGNITY pantry: need counted, gift received, fair distribution, dietary and access needs, no shame, leftovers stewarded, spotlight avoided.",
        "Provider Jesus, receive small gifts, organize us for fair sharing, honor dietary and access needs, remove shame, and keep generosity from becoming self-promotion.",
        "What turns food sharing from a charity performance into dignified, well-organized provision shaped by the people receiving it?",
    ),
    209: (
        "How do Jesus' prayerful solitude, difficult wind, frightened disciples, His reassuring identity, Peter's request, risky steps, rising panic, urgent cry, immediate rescue, and worship form a fear-to-rescue story?",
        "Chart a FEAR-TO-RESCUE sequence: danger assessed, safety gear used, presence recognized, fear named, help requested, rescue accepted, incident debriefed.",
        "Jesus who comes near, keep us from reckless tests, hear frightened cries, strengthen rescue and safety, and turn honest debriefing toward deeper trust.",
        "Why does faith never require copying a dangerous stunt, refusing safety equipment, hiding panic, or feeling ashamed for needing rescue?",
    ),
    210: (
        "How do the disciples' blame question, Jesus' rejection of that frame, the man's own testimony, repeated investigation, parental fear, exclusion by leaders, Jesus' search, and exposed arrogance reveal healing and harmful power?",
        "Use a SEE-WITH-DIGNITY lens: reject blame, ask the person, improve access, examine evidence, notice power pressure, support after exclusion, confront your own bias.",
        "Jesus who sees, reject blame and ableism in us, honor disabled people's testimony, strengthen access and support, and expose pride that refuses truthful evidence.",
        "How can we celebrate this healing without treating disabled lives as inferior or using blindness and disability as careless moral insults?",
    ),
    211: (
        "How do Jesus' direct call, Matthew's changed direction, a table shared with excluded people, religious criticism, physician imagery, mercy over performance, and a call for sinners join welcome to transformation?",
        "Set a MERCY-TABLE reset: unfair role to examine, excluded person to welcome, story to hear, accountability to accept, repair to make, boundary to respect, meal to share.",
        "Merciful Jesus, call us from harmful patterns, open tables without contempt, make accountability honest, and lead welcome toward repair and changed life.",
        "How can a community offer real belonging without pretending exploitation never happened or treating welcome as freedom from accountability?",
    ),
    212: (
        "How do shared authority, kingdom proclamation, healing, light packing, dependence on hospitality, household welcome, refusal, and a clear departure shape mission without control?",
        "Pack a SAFE-MISSION kit: clear purpose, partner or team, host consent, safe lodging, health needs and medication, local accountability, exit plan.",
        "Sending Jesus, make our mission humble and accountable, protect travelers and hosts, honor consent, provide for health needs, and teach us when to leave peacefully.",
        "Why should modern mission never use this passage to forbid medicine, identification, safety planning, financial transparency, or freedom to leave?",
    ),
    213: (
        "How do public opinions, Jesus' personal question, Peter's confession, the Father's revelation, rock and keys imagery, entrusted authority, and timing-sensitive silence connect truth to responsibility?",
        "Make a CONFESSION-AND-POWER compass: who Jesus is, source of truth, community testing, authority entrusted, people affected, accountability, wise timing.",
        "Messiah Jesus, deepen true confession, keep spiritual authority accountable, protect people affected by decisions, and give wisdom about speech and timing.",
        "How should confessing Jesus as Messiah change the way leaders use influence, make decisions, share information, and receive accountability?",
    ),
    214: (
        "How do Jesus' willing prediction of rejection, death and resurrection, Peter's resistance, a public call to discipleship, self-denial, cross-bearing, the value of one's life, and lasting hope define costly allegiance?",
        "Use a COSTLY-LOVE discernment card: Jesus' call, freely chosen response, people protected, healthy boundary, wise counsel, repair rather than harm, resurrection hope.",
        "Jesus of self-giving love, free us from selfish control, make sacrifice voluntary and wise, protect people from abuse, and anchor costly faithfulness in resurrection hope.",
        "Why must cross-bearing never be used by a leader or partner to demand abuse, silence boundaries, neglect health, or control another person's choices?",
    ),
    215: (
        "How do the disciples' status argument, Jesus' seated teaching, first becoming last and servant, a child placed at the center, welcome in Jesus' name, and welcome of the Sender overturn greatness?",
        "Open a STATUS-TO-SERVICE toolbox: status desire named, overlooked voice heard, task identified, safe role, consent, shared credit, follow-through.",
        "Serving Jesus, expose status competition, center overlooked voices without using them as props, protect children, and make our service practical and accountable.",
        "How can adults welcome and learn from children while maintaining safeguarding, consent, age-appropriate roles, and freedom from tokenization?",
    ),
    216: (
        "How do the man's sincere question, commandment-keeping, Jesus' loving gaze, invitation to release wealth and give to poor people, grief, warnings about riches, and God's possibility expose attachment?",
        "Complete a POSSESSIONS-AND-PEOPLE inventory: essentials, excess, attachment, person affected, generous option, systemic fairness, trusted financial counsel.",
        "Jesus who loves before challenging, loosen wealth's grip, protect dependents and vulnerable givers, guide wise generosity, and make economic choices fairer for poor people.",
        "How can generosity become just and freeing without giving away essentials, destabilizing dependents, or enriching coercive leaders?",
    ),
    217: (
        "How do Peter's statement of what disciples left, Jesus' promise of kingdom community, provision in the present, acknowledged sacrifice, and life in the age to come frame surrender within belonging?",
        "Map a SURRENDER-AND-SUPPORT route: what may be released, people affected, responsibility retained, grief honored, community support, provision plan, next faithful step.",
        "Faithful Jesus, guide surrender without coercion, help us honor people affected, build communities that share provision, and sustain hope through real loss.",
        "How should a church support people who sacrifice for mission rather than praising their loss while leaving them isolated, underfunded, or exploited?",
    ),
    218: (
        "How do the man's request, Jesus' willingness and touch, cleansing, instructions for priestly confirmation, restored public access, requested privacy, and Jesus' own movement to lonely places connect compassion and community?",
        "Open a DIGNITY-AND-HEALTH doorway: ask the person, seek consent, follow current medical guidance, offer practical care, reduce stigma, protect privacy, support community return.",
        "Compassionate Jesus, make us willing to cross stigma without ignoring health guidance, honor each person's consent and privacy, and build safe paths back to community.",
        "How can we follow Jesus' compassion while respecting infection safety, professional care, consent, privacy, and the difference between biblical skin disease and modern diagnoses?",
    ),
    219: (
        "How do Levi's call, changed direction, a large shared meal, many socially rejected guests, religious criticism, physician imagery, and a call to repentance join hospitality to transformation?",
        "Set an ACCOUNTABLE-HOSPITALITY table: guest voice, access need, power imbalance, story heard, change invited, repair supported, boundary respected, relationship continued.",
        "Welcoming Jesus, open tables without making people projects, expose unequal power, support honest change and repair, and keep hospitality respectful beyond one event.",
        "What makes hospitality genuinely mutual instead of using outsiders as ministry projects, publicity, or proof of the host's goodness?",
    ),
    220: (
        "How do a bereaved widow, her only son's death, a community procession, Jesus' seeing compassion, a specific word of comfort, restored life, returned relationship, and public praise reveal attentive mercy?",
        "Form a WIDOW-SUPPORT circle: loss named, presence offered, meals and finances, legal or economic advocacy, grief care, no forced timeline, hope without promises.",
        "Jesus of compassion, see people facing grief and economic vulnerability, surround them with practical support, protect their time to mourn, and sustain hope without guarantees.",
        "Why must Jesus' words in this unique miracle never become a rule that grieving people should stop crying or expect every loss to be reversed now?",
    ),
    221: (
        "How do a woman's costly welcome, Simon's silent judgment, Jesus' defense, the two-debtors story, acknowledged forgiveness, visible love, restored dignity, faith, and peace expose contempt and mercy?",
        "Fill a MERCY-WITH-TRUTH jar: story not stereotype, wrong named, forgiveness received, repair begun, dignity defended, comparison refused, peace practiced.",
        "Merciful Jesus, forgive honestly, defend people from contempt, stop us from inventing degrading stories, lead repentance toward repair, and send people in peace.",
        "Why should we refuse the common but unsupported assumption that this woman was a prostitute—and how does that protect truthful reading and dignity?",
    ),
    222: (
        "How do caregivers bringing children, disciples blocking access, Jesus' indignation, kingdom welcome, receiving like a child, safe embrace, and blessing reveal children's value?",
        "Build a CHILD-WELCOME gate: child voice, caregiver consent, two-adult safeguarding, accessible setting, age-appropriate role, no favoritism, clear reporting route.",
        "Jesus who welcomes children, make communities accessible and joyful, strengthen caregiver partnership, enforce safeguarding, and give children voice without adult manipulation.",
        "How can a church warmly welcome children while maintaining caregiver consent, visible supervision, reporting procedures, and age-appropriate boundaries?",
    ),
    223: (
        "How do Zacchaeus's powerful tax role and wealth, determined search, Jesus' public invitation, crowd complaint, joyful welcome, large-scale generosity, fourfold repayment, and declared salvation connect belonging to restitution?",
        "Write a WELCOME-TO-REPAIR receipt: harm or unfair benefit, people affected, restitution owed, generosity beyond minimum, evidence of payment, changed practice, community accountability.",
        "Seeking Jesus, welcome people toward truth, move unfair gain into restitution, center those harmed, and make changed financial practice visible and accountable.",
        "Why is welcome not a substitute for restitution—and how can repair prioritize affected people rather than the reputation of the person who caused harm?",
    ),
    224: (
        "How do ten excluded people calling from a distance, Jesus' instruction, their obedient journey, healing along the way, one Samaritan's return, embodied thanks, and restored relationship join access and gratitude?",
        "Trace a GRATITUDE-AND-ACCESS path: need voiced, safe distance honored, instruction checked, access step taken, care received, thanks expressed, inclusion continued.",
        "Jesus of mercy, hear excluded people, guide safe access to care, welcome gratitude without shame, and help communities continue inclusion after a crisis passes.",
        "How can gratitude deepen healing without shaming people who respond differently, replacing medical follow-up, or making care conditional on thanks?",
    ),
    225: (
        "How do the path, shallow rock, choking thorns, receptive soil, differing fruit, Jesus' call to hear, the disciples' questions, and the need for understanding reveal obstacles and growth?",
        "Run a LISTENING-SOIL lab: distraction on the path, shallow roots under pressure, worries and wealth among thorns, understanding and fruit in tended soil.",
        "Patient Teacher, help us listen deeply, adapt teaching accessibly, grow roots through pressure, loosen anxiety and greed, and bear fruit without shaming learners.",
        "How can families cultivate attention and understanding without blaming trauma, disability, neurodivergence, language difference, or a person's learning pace?",
    ),
    226: (
        "How do a tiny mustard seed becoming shelter and a small amount of yeast quietly permeating dough reveal hidden, expansive kingdom growth?",
        "Build a SMALL-START growth cabinet: tiny beginning, hidden process, patient time, hospitable result, people sheltered, influence spreading, growth evaluated.",
        "God of hidden growth, receive small faithful beginnings, work patiently beneath the surface, and make our influence spacious and hospitable for others.",
        "Why does kingdom growth value patient, life-giving influence rather than hype, forced scale, constant visibility, or growth at any cost?",
    ),
    227: (
        "How do hidden treasure, joyful discovery, a merchant's searching, one pearl of exceptional value, and decisive reordering portray the incomparable worth of God's kingdom?",
        "Open a VALUE-AND-COST ledger: treasure recognized, reason it matters, cost counted, dependents protected, legal and ethical means, wise counsel, joyful priority.",
        "God of incomparable worth, reorder our loves, protect us from reckless or dishonest choices, and make kingdom priorities joyful, wise, and responsible.",
        "Why are these parables about value rather than permission to hide property, gamble family security, break agreements, or obey financial pressure?",
    ),
    228: (
        "How do the lawyer's test, self-justifying question, a wounded traveler, respected passersby, a despised Samaritan's compassion, first aid, transport, payment, and follow-up redefine neighbor-love?",
        "Post a SAFE-NEIGHBOR response card: check scene safety, call emergency services, seek consent, use trained first aid, protect privacy, offer resources, arrange follow-up, confront bias.",
        "Compassionate Jesus, interrupt prejudice and indifference, give us courage with safety, connect wounded people to trained help, and sustain care beyond the first moment.",
        "How can we act like a neighbor without creating more danger, moving an injured person unsafely, ignoring consent, or replacing trained emergency care?",
    ),
    229: (
        "How do excluded listeners, religious complaint, one missing sheep, active searching, careful carrying, communal joy, and heaven's delight in repentance reveal God's pursuing welcome?",
        "Draft a SEARCH-WITH-SAFETY plan: missing-person details, remaining group supervised, emergency services contacted, team and route, communication, reunification, aftercare.",
        "Seeking God, pursue people with compassion, protect everyone still in our care, guide safe searches and reunions, and make restored relationship a source of shared joy.",
        "Why is this shepherd story a picture of God's pursuit—not permission to abandon children, dependents, or a group without supervision?",
    ),
    230: (
        "How do the younger son's demand, waste, famine, hunger, honest return, the father's compassion and feast, the older son's anger, and the father's pursuit of both sons hold welcome beside unresolved relationship?",
        "Create a HOME-WITH-TRUTH plan: harm named, safe contact, consent, accountability and repair, welcome offered, older sibling heard, no forced closeness, ongoing support.",
        "Reconciling Father, welcome honest return, protect people harmed, make room for accountability and grief, hear resentful family members, and guide safe relationship over time.",
        "How can a family celebrate repentance without forcing reconciliation, minimizing harm, silencing the older sibling, or ignoring the need for repair?",
    ),
    231: (
        "How do Jesus' shocking priority language, cross-bearing, a tower budget, a king's strategic calculation, renouncing possessions, and salt's usefulness insist on thoughtful, whole-life allegiance?",
        "Draw a COST-COUNTING blueprint: Jesus' claim, commitment freely chosen, responsibilities retained, risks understood, dependents protected, wise counsel, support plan.",
        "Jesus our Lord, make commitment wholehearted and freely chosen, help us count costs honestly, protect dependents, and reject leaders who weaponize sacrifice or family conflict.",
        "Why must Jesus' deliberate hyperbole never be used to command family neglect, isolation, coerced giving, unsafe loyalty, or hatred as a virtue?",
    ),
    232: (
        "How do Jesus' warnings against performance, the quiet address 'Our Father,' God's name and kingdom, daily bread, forgiven debts, and rescue from temptation reshape prayer?",
        "Build a LORD'S PRAYER lantern: honest presence, God's honor, kingdom hope, daily provision, forgiveness with repair, wise boundaries, rescue from evil.",
        "Our Father, meet us in honest prayer, provide what is needed, make us eager to repair the harm we cause, and deliver us from temptation and evil.",
        "How can forgiveness release revenge while still allowing truth, consequences, protective boundaries, and safe distance when harm continues?",
    ),
    233: (
        "How do a midnight request, the demands of hospitality, persistent asking, and Jesus' ask-seek-knock promise point beyond a reluctant neighbor to the Father's generous gift of the Holy Spirit?",
        "Make an ASK-SEEK-KNOCK signal board: name the need, ask God, seek wise help, knock on a safe door, accept support, review the next step, release control of the outcome.",
        "Generous Father, receive our persistent prayers, give us Your Spirit, lead us toward wise helpers, and keep persistence from becoming pressure or manipulation.",
        "Why does persistent prayer invite trust and faithful action rather than guarantee our preferred result or justify badgering another person?",
    ),
    234: (
        "How do the Pharisee's comparison, the tax collector's distance and plea for mercy, and Jesus' verdict expose self-exaltation and welcome humble repentance?",
        "Use a MERCY-MIRROR prayer card: no comparison, harm named, mercy requested, change chosen, repair begun, dignity protected, gratitude offered.",
        "Merciful God, free us from contempt and spiritual pride, give us honest repentance, protect every person's dignity, and lead us into changed action.",
        "How can humility tell the truth about our need without accepting humiliation, abuse, false blame, or another person's contempt?",
    ),
    235: (
        "How do Martha's welcome and anxious distraction, Mary's place as a listening disciple, and Jesus' focus on the one necessary thing honor attention without despising service?",
        "Arrange a LISTEN-AND-SERVE table: pause for Scripture, name the needed work, share tasks fairly, protect learning time, ask for help, release perfection, receive rest.",
        "Attentive Jesus, quiet our anxious striving, welcome every learner near You, help us share necessary work fairly, and unite listening with loving service.",
        "How can a household protect time to learn from Jesus without shaming caregivers, neglecting necessary work, or assigning service by gender?",
    ),
    236: (
        "How do the Samaritan woman's contested worship locations, Jesus' promise of worship in Spirit and truth, and His self-revelation move worship beyond guarded places and inherited exclusion?",
        "Create a SPIRIT-AND-TRUTH compass: God at the center, truth spoken, Spirit welcomed, culture honored, exclusion challenged, whole life offered, community tested by love.",
        "God who seeks worshipers, make our worship truthful, Spirit-led, culturally humble, and open to people whom prejudice or religious gatekeeping has pushed aside.",
        "What would worship look like if location, ethnicity, gender, disability, language, or social history could never be used to deny someone's dignity before God?",
    ),
    237: (
        "How do a child's modest food, Jesus' thanksgiving, organized seating, shared abundance, and gathered leftovers join gratitude with participation, fairness, and care against waste?",
        "Set a THANKFUL-PROVISION table: ask consent, check allergies, give thanks, share fairly, include overlooked people, protect dignity, gather leftovers safely, reduce waste.",
        "Providing Jesus, make us grateful for small gifts, careful with people's consent and health, generous without spectacle, fair in distribution, and responsible with what remains.",
        "How can we share food or resources without exploiting a child's generosity, embarrassing recipients, ignoring dietary safety, or promising that every shortage will disappear?",
    ),
    238: (
        "How do the evening crowd, Jesus' compassionate work, His early-morning solitude, the disciples' search, and His decision to continue the mission hold prayer, limits, and purpose together?",
        "Design a QUIET-PLACE rhythm: accessible location, realistic time, emergency exception, shared caregiver coverage, notifications paused, honest prayer, next faithful priority.",
        "Jesus, meet us in quiet places, sustain caregivers and people seeking healing, guide our limits and priorities, and keep prayer joined to compassionate action and appropriate care.",
        "How can we make room for prayer and rest without abandoning dependents, delaying urgent help, shaming illness, or pretending spiritual practice replaces medical care?",
    ),
    239: (
        "How do Jesus' changed appearance, Moses and Elijah, Peter's shelters, the bright cloud, the Father's command to listen, Jesus' reassuring touch, and the descent reveal His unique glory?",
        "Build a GLORY-MOUNTAIN viewer: ordinary path, unveiled glory, 'Listen to Him,' fear met by care, vision tested by truth, return downhill, faithful service.",
        "Glorious Jesus, center our attention on You, meet fear with mercy, give us discernment, and lead us from wonder into grounded, loving obedience.",
        "Why must a dramatic spiritual experience never create rank, override Scripture and wise counsel, excuse unsafe behavior, or pressure others to accept a private claim?",
    ),
    240: (
        "How do the feast's water imagery, Jesus' invitation to anyone thirsty, the promise of living-water rivers, and John's explanation about the Spirit reveal generous, overflowing life?",
        "Trace a LIVING-WATER channel: thirst named, invitation open, come freely, receive the Spirit, roots nourished, gifts shared, neighbors served, practical needs honored.",
        "Jesus, meet our deepest thirst, fill us with Your Spirit, and let Your life overflow in truthful worship, generous service, and care for real human needs.",
        "How can spiritual thirst point us to Jesus without minimizing dehydration, illness, trauma, or the need for clean water, medical care, and practical support?",
    ),
    241: (
        "How do the true gate, a known voice, thieves and strangers, the hired hand, the shepherd's self-giving protection, other sheep, and one flock reveal Jesus' trustworthy care?",
        "Post a GOOD-SHEPHERD discernment gate: Jesus' character, truth checked, child safety, leaders accountable, questions welcomed, no secret access, emergency help, freedom from coercion.",
        "Good Shepherd, teach us to recognize Your character, protect vulnerable people, test every leader's fruit, welcome questions, and build communities of accountable care.",
        "Why is following Jesus never the same as blind obedience to a human leader who demands secrecy, isolation, unquestioned access, money, or control?",
    ),
    242: (
        "How do the sisters' messages and grief, Jesus' delay and tears, the sealed tomb, the removed stone, His prayer and call, and the community's unbinding hold sorrow beside divine authority?",
        "Lay out a GRIEF-AND-HOPE pathway: loss named, lament welcomed, presence offered, medical and practical care, no forced timetable, hope remembered, community unbinds, next breath taken.",
        "Jesus who wept, stay near grieving people, receive honest questions, strengthen caregivers, and let resurrection hope grow without denying pain or forcing a timetable.",
        "How can we proclaim Jesus' power without blaming grieving people, guaranteeing immediate healing, discouraging treatment, or demanding that sorrow disappear?",
    ),
    243: (
        "How do Martha's disappointment and trust, Jesus' promise of resurrection, His claim to be the Resurrection and the Life, and His personal question invite faith within grief?",
        "Make a RESURRECTION-HOPE anchor: grief spoken, disappointment allowed, future promise, Jesus present, honest questions, belief invited not forced, supportive companion, hope held gently.",
        "Resurrection and Life, receive our grief and unfinished questions, anchor us in Your presence and promise, and help us hold hope gently for one another.",
        "How can a family invite faith without demanding certainty, silencing lament, treating doubt as failure, or using resurrection hope to rush someone's grief?",
    ),
    244: (
        "How do Mary's costly perfume and embodied devotion, Judas's criticism and hidden theft, Jesus' defense of Mary, the coming burial, and continuing responsibility toward the poor expose true and false motives?",
        "Use a FREE-GIFT discernment tray: giver chooses freely, dependents protected, no public pressure, purpose understood, finances transparent, alternative service honored, vulnerable people remembered.",
        "Worthy Jesus, receive freely chosen worship, expose exploitation and false concern, protect households from pressure, and keep devotion joined to generous care for people in need.",
        "Why do Mary's agency and Jesus' words never authorize coerced giving, financial secrecy, neglect of dependents, leader enrichment, or indifference toward poverty?",
    ),
    245: (
        "How do Jesus' urgent call to walk in the light, persistent unbelief, fear of religious leaders, hidden belief, His mission from the Father, and His life-giving word reveal a decisive invitation?",
        "Mark a BELIEVE-IN-THE-LIGHT path: truth heard, source checked, fear named, safe counsel, risk assessed, private or public next step, vulnerable people protected, action aligned with Jesus.",
        "Light of the world, expose deception without endangering vulnerable people, strengthen honest faith, guide wise timing, and align our next action with Your life-giving truth.",
        "How can courage move toward truth while respecting safety, confidentiality, unequal power, and the fact that public disclosure is not always the wisest first step?",
    ),
    246: (
        "How do Jesus' determined journey, Samaritan rejection, His rebuke of retaliation, and three difficult conversations about following reveal purposeful, non-coercive discipleship?",
        "Set a STEADFAST-ROAD compass: purpose clear, rejection without revenge, hospitality never forced, commitment freely chosen, dependents considered, grief honored, wise counsel, next faithful step.",
        "Resolute Jesus, turn us from retaliation, teach us to respect refusal, count responsibilities honestly, honor grief, and follow You without coercion or neglect.",
        "Why must Jesus' urgent sayings never be used to rush bereavement, abandon dependents, deny housing needs, or pressure someone into an unsafe commitment?",
    ),
    247: (
        "How do Jesus' call to enter, the closed door, claims of familiarity, accountability for wrongdoing, people arriving from every direction, and the great reversal challenge insider confidence?",
        "Build a NARROW-DOOR response: receive Jesus now, practice justice, release status, reject entitlement, welcome every nation, ask honest questions, refuse fear manipulation, walk humbly.",
        "Lord of the open table, free us from entitlement, turn us toward justice and humble trust, welcome people from every direction, and keep urgency from becoming fear-based control.",
        "How can we take Jesus' warning seriously without using it to terrorize children, rank cultures, exclude outsiders, or claim that religious familiarity guarantees faithfulness?",
    ),
    248: (
        "How do Jesus' shocking family language, cross-bearing, tower budget, king's calculation, possessions, and salt press hearers toward deliberate rather than impulsive allegiance?",
        "Plan a WHOLE-LIFE itinerary: Jesus' claim, choice freely made, costs named, responsibilities retained, dependents protected, resources reviewed, wise counsel, support and exit safety.",
        "Jesus our Lord, make our commitment thoughtful and free, protect those who depend on us, expose manipulative demands, and give us wise support for the road ahead.",
        "What distinguishes costly discipleship from coercive control that isolates people, seizes money, breaks families, hides risk, or punishes anyone who leaves?",
    ),
    249: (
        "How do a vulnerable widow, an unjust judge, repeated appeals, reluctant action, Jesus' contrast with God's justice, apparent delay, and the question about faith shape persistent prayer?",
        "Open a JUSTICE-PERSISTENCE file: survivor directs, harm documented safely, trusted advocate, legal or professional help, no forced confrontation, deadlines tracked, rest protected, prayer sustained.",
        "God of justice, hear people ignored by power, strengthen safe advocates, guide courts and professionals, protect survivors' choices, and sustain prayer without exhausting the vulnerable.",
        "How can persistence seek justice without blaming survivors, demanding repeated disclosure, forcing direct confrontation, encouraging vigilantism, or replacing qualified legal help?",
    ),
    250: (
        "How do the blind man's questions, informed recognition, repeated call despite silencing, Jesus' pause and direct question, his stated desire, restored sight, and public praise center voice and agency?",
        "Make a LISTEN-AND-ASK access card: person speaks first, ask what helps, believe reported needs, offer accessible choices, gain consent, remove barriers, include medical care, honor every outcome.",
        "Jesus who stopped and listened, teach us to honor disabled people's voices, ask rather than assume, remove barriers, support appropriate care, and reject shame or spectacle.",
        "Why must this healing never imply that disability reduces human worth, results from weak faith, or will always change if someone prays hard enough?",
    ),
    251: (
        "How do the borrowed colt, humble entry, disciples' praise, Pharisees' protest, stones ready to cry out, Jesus' tears, and warning over Jerusalem reveal a peaceful King who tells the truth?",
        "Trace a PEACEFUL-KING route: property used with consent, humility over display, praise tested by truth, nonviolence, grief for harm, peace pursued, civic neighbors protected, power used to serve.",
        "Humble King, make our praise truthful, our use of resources consensual, our influence peaceful, our grief compassionate, and our public choices protective of neighbors.",
        "How does Jesus' humble kingship challenge triumphalism, commandeering property, political domination, mob excitement, and indifference to a city's suffering?",
    ),
    252: (
        "How do Jesus' disruption of Temple commerce, the house-of-prayer vocation, the charge of robbery, His daily teaching, leaders' deadly opposition, and people's attention expose corrupted worship?",
        "Run a HOUSE-OF-PRAYER integrity audit: access protected, finances transparent, no price exploitation, leaders accountable, complaints safe, prayer central, teaching truthful, security non-retaliatory.",
        "God of justice and prayer, expose exploitation in every religious institution, protect worshipers, make finances transparent, welcome correction, and keep teaching faithful and safe.",
        "Why must this internal Jewish prophetic confrontation never fuel antisemitism, collective blame, attacks on Jewish people, or the false claim that all commerce or security is corrupt?",
    ),
    253: (
        "How do Jesus' awareness of His hour, love to the end, the basin and towel, Peter's resistance, cleansing language, and command to follow His example redefine authority through humble service?",
        "Prepare a CONSENT-AND-SERVICE basin: ask before touching, choose a hygienic alternative, identify a real need, rotate roles, keep boundaries, avoid public display, finish the task, receive service too.",
        "Servant Jesus, make our authority humble, our service consensual and practical, our boundaries wise, and our care faithful after the visible moment ends.",
        "Why does Jesus' example never require forced foot washing, unwanted touch, degrading tasks, unsafe hygiene, boundaryless access, or service performed for applause?",
    ),
    254: (
        "How do Jesus' words after Judas leaves, His coming glorification, the command to love as He loved, and the community's public witness make self-giving love the mark of discipleship?",
        "Stitch a LOVE-WITH-TRUTH standard: dignity honored, needs noticed, consent respected, truth spoken, boundaries kept, harm interrupted, repair pursued, costly help shared, no favoritism.",
        "Jesus of faithful love, form a community whose care is truthful, consent-aware, protective, repairing, generous, and recognizable by the dignity it gives others.",
        "How can Christlike love remain self-giving without becoming compliance with abuse, secrecy, favoritism, manipulation, or demands to stay close to an unsafe person?",
    ),
    255: (
        "How do Passover preparation, Jesus' desire to eat with His friends, the bread and cup, kingdom promise, covenant meaning, thanksgiving, and betrayal at the table join remembrance with costly love?",
        "Set a REMEMBRANCE table: read the Passover setting, follow your church's guidance, offer allergy-safe and nonalcoholic choices, give thanks, invite but never force, examine relationships, plan repair.",
        "Covenant Jesus, keep Your saving love before us, make our table grateful and safe, guide our traditions wisely, and lead us from remembrance into honest repair.",
        "How can families honor the Last Supper while respecting church traditions, food allergies, addiction recovery, children's participation, consent, and the difference between a lesson and a sacrament?",
    ),
    256: (
        "How do Jesus' honest anguish, prayer about the cup, willing trust, strengthening help, the disciples' exhausted sorrow, Judas's betrayal, attempted violence, and Jesus' healing reveal courageous, nonviolent surrender?",
        "Create an ANGUISH-TO-SUPPORT plan: name distress, ask trusted people to stay, pray honestly, seek professional or emergency help, protect sleep, refuse violence, reject coercion, take the next safe step.",
        "Jesus in anguish, meet overwhelmed people, send trustworthy support, guide professional care, turn us from violence, and keep willing trust from being twisted into coerced suffering.",
        "Why must 'not my will' never be used to keep someone in abuse, deny mental-health care, forbid emergency help, silence distress, or demand dangerous compliance?",
    ),
    257: (
        "How do Peter's distance, the courtyard fire, three recognitions, escalating denials, the rooster, Jesus' look, and Peter's tears expose fear, failure, and the beginning of repentance?",
        "Draft a PRESSURE-AND-REPAIR plan: notice fear cues, pause, choose truthful safe words, leave danger, seek counsel, name harm privately, apologize without excuses, accept consequences, rebuild trust slowly.",
        "Merciful Jesus, meet us after fearful failure, give us safe courage, honest repentance, patient repair, and humility to accept consequences without drowning in shame.",
        "How can we tell truth and repair harm without forcing public disclosure that creates danger, humiliating someone, minimizing betrayal, or demanding instant restored trust?",
    ),
    258: (
        "How do Jesus' crucifixion among criminals, prayer for forgiveness, public mockery, a dying man's appeal, the promise of paradise, darkness, torn curtain, final trust, and the centurion's response reveal suffering love?",
        "Build a CROSS-AND-CURTAIN memorial: injustice named, Jesus' innocence, forgiveness without denial, repentant hope, access to God, grief honored, power restrained, safe love practiced.",
        "Crucified Jesus, thank You for Your self-giving love; help us name injustice, receive mercy, protect people from harm, forgive without denying truth, and serve without destroying ourselves.",
        "Why does Jesus' unique sacrifice never authorize abuse, self-harm, suicidal sacrifice, revenge, erased accountability, or pressure to forgive before a harmed person is safe?",
    ),
    259: (
        "How do Joseph's request, dignified linen burial, the new tomb and stone, the women's watch, leaders' request, Pilate's guard, and an official seal show grief, witness, and human attempts to secure the ending?",
        "Arrange a WITNESS-AND-WAIT seal: care given with dignity, grief rituals honored, facts recorded, women witnesses remembered, authorities distinguished, uncertainty admitted, support maintained, hope held quietly.",
        "God of the silent Saturday, stay near mourners, honor careful witnesses, protect grieving communities from blame, and sustain quiet hope when no change can yet be seen.",
        "Why must this burial account never become collective blame against Jewish people, when Roman power executed Jesus and Jewish followers cared for His body and kept witness?",
    ),
    260: (
        "How do the women's prepared spices, rolled stone, missing body, angelic reminder, remembered words, reported testimony, apostles' dismissal, and Peter's inspection build the first resurrection witness?",
        "Plant a WITNESS-EVIDENCE garden: grief honored, women credited by name, observations recorded, memory checked, report preserved, fact and interpretation separated, questions welcomed, hope shared truthfully.",
        "Risen Jesus, honor faithful witnesses, correct our prejudices, help us examine truth carefully, remember Your words, and share resurrection hope without exaggeration.",
        "Why does the resurrection story require us to credit women's testimony, resist dismissive bias, distinguish observation from inference, and welcome careful investigation?",
    ),
    261: (
        "How do two grieving travelers, Jesus' patient questions, their disappointed hope, Scripture interpreted around the Messiah, offered hospitality, recognition at the table, and immediate return reveal resurrection presence?",
        "Unfold an EMMAUS listening road: walk alongside, ask before correcting, hear the whole grief, read the larger story, offer hospitality safely, test new insight, rest as needed, share verified hope.",
        "Companion Jesus, meet us in disappointment, teach us to listen before explaining, open Scripture faithfully, make hospitality wise, and turn recognition into truthful witness.",
        "How can we accompany confused or grieving people without lecturing too quickly, blaming their understanding, forcing hospitality, or claiming every strong feeling proves God's guidance?",
    ),
    262: (
        "How do locked doors, Jesus' greeting of peace, shown wounds, the disciples' joy, His sending, the gift of the Spirit, and responsibility around forgiveness form a restored community?",
        "Build a PEACE-AND-SENDING doorway: fear acknowledged, safe boundaries retained, Jesus centered, evidence seen, peace received, Spirit welcomed, mission accountable, forgiveness joined to truth and protection.",
        "Risen Jesus, enter our fear with peace, respect needed boundaries, give Your Spirit, and send us with truthful mercy, wise safeguarding, and accountable care.",
        "Why does resurrection peace never require unlocking unsafe doors, contacting an abuser, suppressing trauma responses, or treating forgiveness as freedom from consequences?",
    ),
    263: (
        "How do Thomas's absence, the community's report, his specific questions, eight days of waiting, Jesus' gracious invitation, Thomas's confession, and the Gospel's written signs welcome evidence-seeking faith?",
        "Focus a FAITH-AND-EVIDENCE lens: question voiced, belonging maintained, claim examined, sources checked, time allowed, ridicule refused, Jesus centered, honest response invited.",
        "Patient Jesus, meet our honest questions, keep communities hospitable during uncertainty, guide careful examination, and lead us toward a truthful response to You.",
        "How can families welcome doubt and evidence-seeking without ridicule, panic, pressure, false certainty, or pretending every question has a quick answer?",
    ),
    264: (
        "How do a fruitless night, the stranger's direction, a full net, recognition, Peter's eager response, a charcoal fire, prepared breakfast, and the disciples' contribution reveal patient provision and presence?",
        "Set a SHORELINE-PROVISION table: effort acknowledged, rest allowed, guidance tested, food handled safely, allergies checked, contributions welcomed, no productivity shame, gratitude shared.",
        "Risen Jesus, meet tired workers, guide us without shaming failure, provide through shared effort, make our tables safe and grateful, and teach us to rest in Your presence.",
        "Why is this abundant catch a sign of Jesus' presence rather than a promise that every faithful effort will produce profit, food, health, or visible success?",
    ),
    265: (
        "How do Jesus' three questions, Peter's grief and answers, repeated care for sheep, sober words about future cost, and renewed call connect love, repair, responsibility, and accountable vocation?",
        "Turn a RESTORATION-AND-CARE wheel: harm named, love tested by care, conversation paced wisely, affected voices heard, safeguards retained, responsibility proportional, oversight active, trust rebuilt slowly.",
        "Restoring Jesus, lead us into honest repair, protect people harmed, test love through patient care, make leadership accountable, and rebuild trust only at a safe pace.",
        "Why does Peter's restoration never mean that apology alone restores leadership, removes safeguards, silences harmed people, or requires immediate trust and access?",
    ),
    266: (
        "How do the eleven disciples' obedience, worship mixed with doubt, Jesus' universal authority, making disciples among all nations, baptism, comprehensive teaching, and promised presence define the mission?",
        "Open an ALL-NATIONS mission atlas: Jesus holds authority, go humbly, listen first, cultures dignified, no coercion, local leaders honored, church guidance for baptism, children safeguarded, whole teaching practiced.",
        "Lord of every nation, send us humbly, protect people from coercion and cultural erasure, raise local leaders, safeguard children, and keep our teaching joined to Your living presence.",
        "How can Christians make disciples without colonialism, manipulation, pressured conversion, cultural contempt, unsafe child access, or confusing loyalty to Jesus with loyalty to one culture?",
    ),
    267: (
        "How do Jesus' post-resurrection teaching, command to wait, promise of the Spirit, widening witness, ascension, cloud, and the messengers' question turn upward wonder into Spirit-empowered mission?",
        "Set a PROMISE-AND-MISSION launch board: resurrection evidence, wait together, no date guessing, receive the Spirit's power, begin locally, cross barriers humbly, return from sky-gazing, serve faithfully.",
        "Ascended Jesus, steady our waiting, free us from speculation, fill us with Your Spirit, and turn wonder into humble witness from our neighborhood outward.",
        "Why should Jesus' ascension produce patient mission rather than date-setting, endless prediction, neglect of ordinary duties, or claims that someone knows the hidden timetable?",
    ),
    268: (
        "How do the gathered apostles, women, Mary and Jesus' brothers, sustained prayer, remembered Scripture, named qualifications, two candidates, communal petition, and selection of Matthias model discernment?",
        "Arrange a LEADERSHIP-DISCERNMENT table: diverse voices present, role defined, qualifications public, safeguarding checks, multiple candidates, conflicts disclosed, prayer shared, process documented, leader accountable.",
        "God of wisdom, gather diverse voices, expose hidden conflicts, protect communities through careful checks, and give leaders who remain transparent, teachable, and accountable.",
        "Why is the casting of lots descriptive rather than permission to bypass qualifications, background checks, affected voices, written process, or ongoing accountability?",
    ),
    269: (
        "How do the gathered community, wind-like sound, fire-like signs, Spirit-given languages, Jewish pilgrims from many regions, astonishment, mockery, and Joel's inclusive promise reveal accessible witness?",
        "Raise a MANY-LANGUAGES welcome signal: use interpreters, translate key words, honor migrants, avoid accents as jokes, include disability access, hear women and men, young and old, test claims, practice fire safety.",
        "Holy Spirit, make our witness understandable, honor every language and generation, widen access, expose stereotypes, and give courage that can be tested by truth and love.",
        "How does Pentecost celebrate intelligible languages and diverse voices without reducing cultures to costumes, mocking accents, performing spirituality, or imitating literal fire unsafely?",
    ),
    270: (
        "How do Peter's appeal to Israel's story, Jesus' attested ministry, crucifixion under lawless power, resurrection, David's witness, Jesus' exaltation, the Spirit's outpouring, pierced hearts, and promised welcome proclaim good news?",
        "Print a GOOD-NEWS response sheet: Jesus centered, Jewish context honored, Roman execution named, collective blame rejected, questions welcomed, response voluntary, baptism under church guidance, children safeguarded, follow-up community ready.",
        "Risen and exalted Jesus, keep our message truthful and free of prejudice, draw people without manipulation, guide baptism wisely, safeguard children, and form communities that follow through.",
        "Why must Peter's Jewish sermon never become collective blame against Jewish people, when Jesus, Peter, the first believers, and the festival crowd are Jewish and Rome carried out crucifixion?",
    ),
    271: (
        "How do teaching, fellowship, shared meals, prayers, signs, generous redistribution, Temple worship, home gatherings, gladness, sincerity, praise, and growing favor portray a learning and caring community?",
        "Set a SHARED-LIFE care table: teaching tested, prayer practiced, meals food-safe, homes safeguarded, needs assessed privately, giving voluntary and transparent, professional services included, no one controlled by aid.",
        "Generous Spirit, make our communities devoted, joyful, transparent, and safe; protect dignity, guide voluntary sharing, and connect people with skilled help as well as friendship.",
        "How can shared life meet needs without coerced giving, financial secrecy, unsafe home access, food risks, dependency control, lost privacy, or replacing professional support?",
    ),
    272: (
        "How do the man carried daily, his request for money, Peter and John's attention, the command in Jesus' name, a helping hand, restored movement, public praise, amazement, and Peter's refusal of personal credit reveal power and dignity?",
        "Post a DIGNITY-AND-ACCESS response: person speaks first, ask what is wanted, consent before touch, remove barriers, offer practical aid, include medical care, avoid promises, protect privacy, reject healer celebrity.",
        "Jesus of compassionate power, honor disabled people, make us ask rather than assume, remove barriers, support appropriate care, protect privacy, and keep attention from becoming exploitation.",
        "Why must this sign never imply disability is shameful or caused by weak faith, justify grabbing someone without consent, replace medical care, or turn a person into publicity?",
    ),
    273: (
        "How do arrest, overnight custody, interrogation about authority, Peter's Spirit-given answer, an undeniable sign, leaders' private deliberation, threats, public pressure, release, and continued witness display courageous truth?",
        "Prepare a WISE-COURAGE brief: truth concise, legal counsel sought, events documented, nonviolence maintained, rights understood, vulnerable people protected, risk assessed, support ready, no bribery or falsehood.",
        "Spirit of courage, give us truthful words before power, wise legal and communal support, nonviolent resolve, protection for vulnerable people, and humility without silence or hatred.",
        "How can believers resist unjust pressure without reckless exposure, contempt for authorities, collective blame against Jewish people, violence, legal isolation, or sacrificing vulnerable companions?",
    ),
    274: (
        "How do shared heart and testimony, absence of unmet need, voluntary property sales, accountable distribution, and Barnabas's gift connect resurrection witness with economic care?",
        "Open an OPEN-HANDS finance board: needs assessed privately, gifts voluntary, dependents protected, legal and tax duties checked, two-person counting, records transparent, distribution criteria fair, no donor privilege.",
        "Generous Lord, loosen greed without coercion, protect households and recipients, make finances transparent, and turn resurrection faith into dignified provision.",
        "How can generous sharing remain voluntary, lawful, private, fairly distributed, and free from pressure, donor control, leader enrichment, or neglect of dependents?",
    ),
    275: (
        "How do a voluntary property sale, a secretly withheld portion, a falsely claimed total, Peter's questions, separate testimony, sudden deaths, and communal fear warn against spiritual performance and deception?",
        "Complete a TRUTH-AND-FINANCE record: gift freely chosen, amount stated accurately, partners speak without pressure, receipts preserved, conflicts disclosed, funds independently reviewed, errors corrected, no threats.",
        "Spirit of truth, free us from image management and financial deceit, protect people from pressure, make our records honest, and guide correction without terror or manipulation.",
        "Why must this sobering story never be used to threaten donors, demand all possessions, claim every tragedy is divine punishment, silence questions, or frighten children into giving?",
    ),
    276: (
        "How do the Greek-speaking widows' complaint, daily-distribution inequity, the Twelve's public response, shared role design, community-chosen qualified servants, prayer, and growing witness model structural repair?",
        "Build an EQUITABLE-CARE board: complaint welcomed, affected group heard, data checked, criteria public, culturally informed servants, workload divided, safeguarding active, decisions reviewed, outcomes measured.",
        "God of justice, help communities hear overlooked people, repair unequal systems, choose wise and trusted servants, safeguard recipients, and review whether care is truly reaching everyone.",
        "How can leaders respond to inequity without dismissing complaints, blaming cultural minorities, making token appointments, hiding data, or expecting one group to repair the system alone?",
    ),
    277: (
        "How do Stephen's Spirit-filled service, disputed teaching, false witnesses, Israel-shaped testimony, confrontation, hostile rage, heavenly vision, mob violence, final prayer, and Saul's presence reveal courageous witness amid injustice?",
        "Prepare a TRUTH-UNDER-PRESSURE protocol: charges verified, legal counsel, testimony concise, nonviolence, safe exit and emergency help, threats documented, companions protected, lament supported, no collective blame.",
        "Jesus who received Stephen, strengthen truthful witnesses, expose false charges, restrain violence, provide legal and emergency help, comfort mourners, and turn enemies toward repentance.",
        "Why must this intra-Jewish conflict never justify antisemitism, reckless pursuit of martyrdom, refusing legal protection, glorifying mob violence, or pressuring endangered people to remain exposed?",
    ),
    278: (
        "How do scattered believers, Philip's proclamation in Samaria, signs and joy, Simon's prior influence, belief and baptism, apostolic prayer, his offer of money, sharp correction, and request for prayer expose corrupted motives?",
        "Apply a GIFT-NOT-FOR-SALE test: grace never priced, donations transparent, claims examined, spectacle refused, leaders accountable, culture treated with dignity, correction specific, repentance and repair open.",
        "Holy Spirit, keep Your gifts free from purchase and performance, expose exploitation, make correction truthful and safe, honor local people, and lead mixed motives toward real change.",
        "How can churches confront spiritual profiteering without stereotyping cultures, confusing spectacle with truth, publicly humiliating people, or letting money purchase access and authority?",
    ),
    279: (
        "How do a Spirit-guided road, a powerful Ethiopian court official reading Isaiah, Philip's respectful question, an invitation into the chariot, learner-led inquiry, good news about Jesus, available water, and joyful baptism show responsive teaching?",
        "Map a LEARNER-LED understanding road: approach respectfully, ask permission, hear the question, honor identity and expertise, explain the text in context, allow response freely, follow church baptism guidance, practice water safety.",
        "Jesus the good news, make us respectful listeners and careful teachers, honor every learner's dignity, protect free response, and guide baptism with wisdom, community, and safety.",
        "How can we share Scripture without racial exoticism, assumptions about gender or body, talking down to educated learners, pressured conversion, or unsafe and isolated baptism?",
    ),
    280: (
        "How do Tabitha's identity as a disciple, sustained good works, sudden illness and death, widows' displayed garments, communal grief, Peter's private prayer, restored life, and public witness reveal tangible love and remembered legacy?",
        "Design a SERVICE-WITH-LEGACY wardrobe: skills offered sustainably, recipient voices lead, materials safe, labor fair, privacy protected, no savior publicity, continuity plan ready, medical and grief support included.",
        "God of life, thank You for Tabitha's skilled love; strengthen caregivers and artisans, honor mourners, support medical care, and help communities continue good work without exploiting anyone's story.",
        "Why does Tabitha's restoration never guarantee every death will be reversed now, replace medical care, reduce her to a miracle, or permit charities to display recipients for publicity?",
    ),
    281: (
        "How do Saul's violent intent and official letters, sudden light, Jesus' identification with persecuted people, interrupted control, dependent guidance into the city, and three silent days begin a perpetrator's transformation?",
        "Mark a HARM-TO-HALT route: threats named, access to power interrupted, victims protected first, wrongdoing confronted, control surrendered, movement supervised, immediate needs met, evidence preserved, repair still ahead.",
        "Jesus who confronted Saul, interrupt people causing harm, protect their targets, bring truth without spectacle, provide accountable care, and lead repentance toward long-term repair.",
        "Why does Saul's conversion never erase victims, prove instant trustworthiness, excuse prior violence, or make temporary blindness a symbol that devalues blind people?",
    ),
    282: (
        "How do Ananias's clear knowledge of Saul's violence, honest objection, God's specific direction, Saul's prayer, a named address, Ananias's visit, restored sight, the Spirit, baptism, food, and strength hold courage beside care?",
        "Plan a COURAGE-WITH-BOUNDARIES visit: danger assessed, information independently confirmed, safe companion or check-in, location known, exit and emergency plan, consent before touch, practical care, no forced reconciliation.",
        "God who called Ananias, honor wise fear, provide reliable guidance and support, protect people from pressure, and make courageous care bounded, consensual, and accountable.",
        "Why is Ananias's unique call not a rule that victims must meet offenders, ignore danger, accept private revelation alone, allow touch, or offer instant reconciliation?",
    ),
    283: (
        "How do Saul's immediate proclamation, public surprise, growing argument, murder plots, basket escape, Jerusalem fear, Barnabas's advocacy, apostolic contact, further danger, relocation, and church peace show testimony tested in community?",
        "Build a TESTIMONY-AND-TRUST pathway: Jesus centered, facts checked, mentors assigned, affected communities heard, access limited wisely, training continued, risk plan ready, safe relocation, authority earned over time.",
        "Jesus who changes lives, make testimony truthful, protect communities from rushed access, give wise mentors, preserve safety, and let trustworthy service grow through time and accountability.",
        "Why should a dramatic conversion story never bypass vetting, survivor concerns, training, limited access, financial controls, child safeguarding, or the slow rebuilding of trust?",
    ),
    284: (
        "How do Cornelius's prayer and generosity, angelic instruction, Peter's repeated food vision, his perplexity, the arriving messengers, the Spirit's direction, offered hospitality, and accountable companions begin the crossing of a deep social boundary?",
        "Focus a PREJUDICE-TO-HOSPITALITY lens: bias noticed, people never called impure, invitation verified, companions included, guests hosted safely, dietary needs respected, culture not erased, questions asked before conclusions.",
        "God who shows no partiality, expose prejudice, protect cultural and dietary dignity, guide accountable encounters, and teach us to receive people without labeling them unclean.",
        "Why is Peter's vision about God's welcome of people—not permission to mock Jewish practice, ignore dietary conscience, erase culture, travel unsafely, or treat a person like an object lesson?",
    ),
    285: (
        "How do Cornelius's gathered household, his attempt to honor Peter, Peter's refusal of human worship, mutual explanation, the declaration that no person is impure, Jesus-centered testimony, the Spirit's arrival, astonished Jewish believers, and baptism reveal impartial grace?",
        "Set an EQUAL-WELCOME table: human worship refused, power differences named, host heard fully, no person dehumanized, Jesus centered, Spirit's fruit recognized, culture dignified, baptism guided by church, accountability shared.",
        "Impartial God, remove superiority, help people across unequal power listen to one another, center Jesus, recognize Your work, and form communities of dignified, accountable welcome.",
        "How can cross-cultural ministry welcome the Spirit's work without paternalism, military or social intimidation, cultural superiority, pressured baptism, or treating one group as the default?",
    ),
    286: (
        "How do James's death, Peter's imprisonment, constant church prayer, angelic rescue, opened barriers, Rhoda's recognized voice and dismissed report, astonished welcome, confidential departure, and guards' danger hold grief beside deliverance?",
        "Form a PRAYER-AND-PRACTICAL support network: unequal outcomes named, losses grieved, prayer sustained, legal counsel, prisoner and family support, safe contact confirmed, location confidential, trauma care, no rescue guarantee.",
        "God of grief and rescue, remember prisoners and families, honor witnesses like Rhoda, provide legal and practical help, protect confidential refuge, and sustain faith when outcomes differ.",
        "Why must Peter's rescue never imply James lacked faith, guarantee release, ignore guards harmed by Herod, replace legal advocacy, expose a safe location, or dismiss a young woman's report?",
    ),
    287: (
        "How do Antioch's diverse prophets and teachers, worship and fasting, the Spirit's call, communal commissioning, team travel, synagogue witness, a leader's invitation, Elymas's opposition, Paul's rebuke, and the proconsul's response launch mission?",
        "Prepare a MISSION-TEAM commission: diverse leaders discern, call tested communally, roles and funding clear, safeguarding and travel plan, local invitation honored, culture learned, opposition handled proportionally, debrief and oversight scheduled.",
        "Sending Spirit, form diverse teams, test our plans in community, protect travelers and local people, keep witness free from bribery and spectacle, and make correction proportionate and accountable.",
        "Why must this conflict never fuel antisemitism or disability stigma, justify coercive miracles, glamorize danger, bypass local invitation, or let a charismatic missionary escape team oversight?",
    ),
    288: (
        "How do Paul's changed route, the riverside prayer gathering, Lydia's attentive listening, opened heart, household baptism, and freely offered hospitality show mission beginning through God's guidance and a local woman's agency?",
        "Open a LYDIA WELCOME TABLE: listen before speaking, learn a guest's needs, offer food or practical help without pressure, protect privacy, share responsibility, and let the person receiving care freely accept or decline.",
        "God who opened Lydia's heart, guide our listening, honor women's leadership, make our hospitality generous and unforced, and help our homes become places of wise and dignified welcome.",
        "Why should Lydia's story never be used to pressure conversion, assume an entire household lacked agency, demand access to a home, romanticize wealth, or treat hospitality as unpaid obligation?",
    ),
    289: (
        "How do exploitation of a vulnerable girl, loss of profit, public violence, unlawful imprisonment, midnight prayer and song, an earthquake, Paul's prevention of suicide, the jailer's care, and public accountability hold worship beside justice?",
        "Build a CRISIS-CARE card: immediate danger checked, emergency help contacted, person not left alone, harmful means reduced when safe, injuries treated, trusted adults involved, rights documented, and follow-up support arranged.",
        "God present in the prison, protect exploited and despairing people, interrupt violence, give helpers calm wisdom, bring practical care, and lead authorities toward truth and repair.",
        "Why must this story never glorify abuse, promise miraculous escape, turn suicide risk into a conversion prop, replace emergency care with prayer alone, or excuse authorities from public accountability?",
    ),
    290: (
        "How do the Bereans receive Paul's message eagerly, examine the Scriptures daily, and reach conclusions through sustained attention rather than personality, rumor, or crowd pressure?",
        "Try a BEREAN CHECK: read the whole passage, note speaker and setting, compare nearby verses, ask what is observation versus interpretation, consult trustworthy help, and remain willing to revise.",
        "God of truth, make us eager and careful readers, protect us from manipulation, give us humble teachers, and help our convictions grow through Scripture, community, and honest examination.",
        "Why does testing teaching require more than a search snippet, isolated verse, confident influencer, family tradition, private impression, or assumption that every disagreement is rebellion?",
    ),
    291: (
        "How does Paul observe Athens carefully, grieve its idols, reason in public, quote familiar poets, proclaim the Creator and resurrection, and allow hearers to respond differently without coercion?",
        "Map a RESPECTFUL CONVERSATION: observe before judging, ask a sincere question, find shared language, explain your belief plainly, avoid mockery, welcome questions, and leave the other person free to respond.",
        "Creator of every nation, free us from contempt, teach us to listen across difference, keep our witness centered on Jesus, and make our speech truthful, respectful, and unforced.",
        "How can Christians speak about another worldview without caricature, cultural superiority, argument for sport, plagiarism, harassment, pressure, or confusing respectful dialogue with agreement?",
    ),
    292: (
        "How do shared work with Priscilla and Aquila, repeated teaching, opposition, a clear change of venue, God's night vision, Gallio's legal boundary, and a long season of presence show courage supported by community and prudent limits?",
        "Create a SUSTAINABLE-MISSION plan: work and rest rhythm, co-laborers named, finances transparent, conflict boundary clear, legal advice available, children and vulnerable people safeguarded, encouragement scheduled, exit plan ready.",
        "Jesus who encouraged Paul, give workers faithful companions, honest provision, wise limits, lawful protection, and courage that lasts because it rests in Your presence rather than constant crisis.",
        "Why must 'do not be afraid' never shame anxiety, demand solo ministry, ignore burnout, bypass labor law, trap someone in abuse, or promise that faithful workers will never be harmed?",
    ),
    293: (
        "How do threatened profits, religious identity, civic pride, rumor, a swelling crowd, confused participants, protective friends, a measured city clerk, and lawful channels reveal how quickly public fear can become a dangerous mob?",
        "Draft a CROWD-SAFETY response: verify facts, move away from crush points, keep children close, do not amplify rumors, follow safe exits, contact emergency help, document later from safety, and use lawful complaint channels.",
        "God of peace and truth, restrain greed and mob violence, protect bystanders, give civic leaders wisdom, expose rumor, and help communities pursue justice without dehumanizing opponents.",
        "Why should this scene never fuel contempt for ancient worshipers, justify disrupting safe gatherings, glorify confrontation, encourage filming instead of helping, or treat crowd confusion as consent?",
    ),
    294: (
        "How do ignored warnings, a violent storm, lost control and cargo, exhausted passengers, Paul's received promise, practical food, sailors' expertise, prevented escape, a hard swim, island hospitality, and healing show hope working through ordinary action?",
        "Pack a STORM-READY plan: alerts checked, route changed when advised, emergency contacts, medicines and water, flotation or shelter needs, children assigned to adults, official instructions followed, neighbors checked, recovery care planned.",
        "God with us in the storm, give leaders humility, rescuers skill, frightened people courage, displaced families shelter, and communities generous care before, during, and long after disaster.",
        "Why must Paul's survival never excuse reckless travel, ignoring forecasts, refusing evacuation, spiritualizing trauma, attempting untrained rescue, or claiming that faith guarantees everyone the same outcome?",
    ),
    295: (
        "How do Paul's gratitude, longing for mutual encouragement, sense of obligation across cultures, eagerness, refusal of shame, and declaration that the gospel is God's saving power frame a humble mission?",
        "Make a GOOD-NEWS WINDOW: write what God has done in Jesus, name one reason it brings hope, identify a listener's real context, ask permission to share, and leave room for questions or refusal.",
        "God of saving grace, keep us grateful and unashamed, free us from superiority, help us listen across cultures, and make our witness truthful, humble, patient, and unforced.",
        "Why does confidence in the gospel never justify cultural contempt, aggressive debate, manipulation, fear tactics, forced disclosure, or treating another person like a mission target?",
    ),
    296: (
        "How do God's righteousness, universal human need, grace as a gift, redemption in Christ, faith, patient justice, and the exclusion of boasting place every person on level ground before God?",
        "Assemble a GRACE MOSAIC: each person adds a different broken paper piece, then joins it to one shared gold center labeled GIFT; name something no one can earn and no one may boast over.",
        "Just and merciful God, thank You for grace we cannot earn; expose our boasting, protect people from shame, and help our family practice humble gratitude and equal dignity.",
        "Why must 'all have sinned' never become public humiliation, abuse equivalence, victim blame, antisemitism, denial of consequences, or a reason to keep wrongdoing secret?",
    ),
    297: (
        "How do justification, peace with God, access to grace, hope in God's glory, endurance through hardship, the Spirit's poured-out love, and Christ's reconciling death describe secure hope rather than easy circumstances?",
        "Build a PEACE-AND-HOPE bridge: name one pressure, one safe support, one next action, one truth about God's love, and one rest point; seek qualified help when a burden is too heavy.",
        "God of peace, anchor us in Christ, meet us in hardship, surround us with wise support, and grow hope without asking anyone to pretend pain is good or easy.",
        "Why should this passage never romanticize suffering, demand endurance of abuse, promise quick emotional progress, shame treatment or medication, or suggest hardship proves spiritual failure?",
    ),
    298: (
        "How do baptism into Christ's death, burial and new life, freedom from sin's rule, grace, and the call to offer ourselves to God distinguish a new identity from sinless perfection?",
        "Draw a NEW-LIFE PATH with two columns: OLD PATTERN and LIFE-GIVING NEXT STEP; choose one small, measurable change, name support, plan repair after setbacks, and review without shame.",
        "Risen Jesus, unite us to Your life, loosen destructive patterns, give us honest support, and help us practice freedom with patience, responsibility, and grace after setbacks.",
        "Why does new life never mean instant perfection, coerced baptism, body shame, hiding relapse, rejecting professional care, or using grace to avoid restitution and accountability?",
    ),
    299: (
        "How do no condemnation in Christ, the Spirit's life and guidance, freedom from fear, adoption, belonging, prayerful closeness, and shared inheritance replace a courtroom of shame with a secure family identity?",
        "Seal an ADOPTION LETTER: write 'In Christ, condemnation is not my name'; add one true identity, one safe person to contact when shame rises, and one compassionate action toward another person.",
        "Abba Father, quiet condemning shame, assure us of Your welcome in Christ, guide us by Your Spirit, and make our home a place of truth, belonging, and compassionate help.",
        "Why must 'no condemnation' never erase healthy conviction, legal consequences, safeguarding, restitution, trauma care, or the difference between a person's body and destructive self-centered patterns?",
    ),
    300: (
        "How do God's giving love, Jesus' death, resurrection and intercession, the full list of danger and loss, and the repeated claim that nothing can separate believers from Christ's love create resilient assurance?",
        "Weave a LOVE-HOLDS cord: label strands CHANGE, FEAR, LOSS, PRESSURE and HELP; tie them around a center marked CHRIST'S LOVE, then name practical support needed in each circumstance.",
        "Faithful God, hold us through fear, loss, change, and opposition; send practical helpers, protect people in danger, and root our courage in Christ's love rather than denial.",
        "Why does inseparable love never promise safety from every harm, guaranteed wealth or healing, immunity from grief, refusal to leave danger, or permission to minimize another person's pain?",
    ),
    301: (
        "How do mercy, embodied worship, renewed thinking, humble self-assessment, diverse gifts, sincere love, patient hope, hospitality, peacemaking, and overcoming evil with good describe a transformed community?",
        "Set a LIVING-WORSHIP loom: choose one strand each for body care, renewed thinking, humble gift, practical service, safe hospitality, truthful peace, and good that resists evil without imitation.",
        "Merciful God, renew our minds, help us honor our bodies, use gifts humbly, practice sincere love, protect those at risk, and overcome evil through courageous, accountable good.",
        "Why is a 'living sacrifice' never permission for self-harm, abuse, exhaustion, coerced service, unsafe hospitality, fake peace, silenced anger, or surrendering lawful protection and boundaries?",
    ),
    302: (
        "How do one Spirit, many body parts, different functions, mutual dependence, special honor for parts treated as weaker, shared suffering, shared joy, and Christ's body confront both superiority and exclusion?",
        "Arrange a ONE-BODY ORCHESTRA: give each household object a different sound or silent support role; perform one rhythm, then name an access change that would help every person participate with dignity.",
        "Jesus, Head of the church, free us from comparison, honor overlooked gifts, make access and care practical, and teach us to suffer and rejoice with one another.",
        "Why must the body metaphor never shame disability, force public participation, demand unpaid labor, erase individuality, excuse harmful leaders, or call anyone useless because their contribution is quiet?",
    ),
    303: (
        "How do patience, kindness, refusal to envy or boast, protection from dishonor and self-seeking, delight in truth, perseverance, and love's lasting value evaluate even impressive speech, knowledge, faith, and sacrifice?",
        "Use a LOVE TUNER on one relationship: KIND and TRUE, not boastful, not self-seeking, respects boundaries, repairs harm, seeks wise help, and protects people at risk; choose one observable action.",
        "God of love, tune our words and actions to kindness and truth, expose selfishness, strengthen boundaries and repair, and keep impressive gifts from becoming more important than people.",
        "Why can 'love is patient' never require tolerating abuse, hiding truth, endless access, instant forgiveness, unsafe reconciliation, emotional suppression, or sacrificing a child's protection?",
    ),
    304: (
        "How do the pursuit of love, desire for gifts that build others, understandable communication, interpretation, meaningful sound, and concern for the gathered church make edification—not display—the measure?",
        "Design a BUILD-OTHERS-UP message: purpose clear, words understandable, language access or interpretation planned, volume and sensory needs considered, questions welcomed, and benefit to listeners checked.",
        "Spirit of wisdom, make our worship loving and understandable, help every learner participate, give interpreters skill, and turn our gifts away from display and toward the good of others.",
        "Why must this passage never mock languages or spiritual gifts, shame non-speaking people, reject AAC or sign language, demand sensory overload, rank cultures, or let a platform replace accountability?",
    ),
    305: (
        "How do the received gospel, Christ's death for sins, burial, resurrection, named witnesses, Paul's testimony, the defeat of death, and the final handing of the kingdom to God ground hope in an announced event?",
        "Compose a RESURRECTION SCORE: GOOD NEWS received, CROSS named without graphic detail, TOMB, RISEN JESUS, WITNESSES, FUTURE HOPE; add one grief that needs patient companionship now.",
        "Risen Jesus, anchor our hope in Your victory, meet people who grieve, strengthen truthful witness, and help us offer presence and practical care while we await resurrection.",
        "Why does resurrection hope never cancel grief, guarantee immediate healing, replace medicine or funeral care, pressure testimony, invite antisemitism, or make Christians careless with mortal life?",
    ),
    306: (
        "How do the Father of compassion, comfort received in affliction, comfort shared, severe pressure, honest despair, reliance on God, rescue, prayer, and communal thanksgiving hold suffering and support together?",
        "Create a COMFORT RELAY: ASK what helps, LISTEN without fixing, CONNECT to safe support, OFFER one practical task, CHECK BACK, and protect confidential details unless safety requires help.",
        "Father of compassion, meet overwhelmed people, send skilled and trustworthy support, teach us to listen, and make comfort practical without explanations that minimize pain.",
        "Why must this passage never claim suffering is deserved, require traumatized people to counsel others, replace crisis or clinical care, promise rescue on schedule, or make private pain public?",
    ),
    307: (
        "How do fragile clay jars, God's surpassing power, pressure without abandonment, Jesus' life revealed in mortal bodies, faithful speech, resurrection hope, inward renewal, and unseen eternal glory hold weakness without despair?",
        "Prepare a CLAY-JAR CARE PLAN: name a limit, one source of God's strength, a person to contact, a task to pause, professional help if needed, and one gentle practice that supports body and mind.",
        "God of surpassing power, meet us in fragile bodies, protect exhausted workers, provide medical and emotional care, renew hope, and let Your strength be seen without pretending we are unbreakable.",
        "Why can treasure in clay jars never glorify burnout, deny disability or illness, excuse unsafe conditions, shame limits, spiritualize depression, or make endurance a substitute for leaving harm?",
    ),
    308: (
        "How do willing intention, thoughtful planning, proportionate generosity, freedom from reluctance or compulsion, God's provision, thanksgiving, shared need, and accountable service describe cheerful giving?",
        "Set a GENEROSITY SCORE: essential household needs protected, amount chosen freely, recipient or project verified, fees and stewardship checked, privacy respected, no reward promised, and impact reviewed.",
        "Generous God, provide daily needs, free giving from pressure and pride, protect vulnerable donors, make stewardship transparent, and turn shared resources toward dignified care and thanksgiving.",
        "Why must cheerful giving never become prosperity promises, public shaming, manipulation, debt, neglect of dependents, leader enrichment, donor control, or proof that a person has enough faith?",
    ),
    309: (
        "How do Paul's confrontation of hypocrisy, shared need for justification, faith in Christ, death to law as a way of earning, union with Christ, and life by faith expose both performance and exclusion?",
        "Cancel an EARNING LEDGER: cross out columns labeled IMPRESS, COMPARE and DESERVE; replace them with GIFT RECEIVED, TRUTH PRACTICED and PEOPLE WELCOMED, then choose one action free from image management.",
        "Jesus, thank You for grace we cannot earn; expose hypocrisy, free us from comparison, keep our welcome consistent, and let faith reshape how we treat people across every boundary.",
        "Why must justification by faith never fuel contempt for Judaism, erase the value of God's law, excuse hypocrisy, demand self-erasure, glorify suffering, or remove accountability for harm?",
    ),
    310: (
        "How do faith, baptismal belonging, being clothed with Christ, the refusal of status-based superiority, unity across Jew and Greek, enslaved and free, male and female, and Abraham's promise form a new family?",
        "Build a BELONGING HALL: place distinct name cards around one center marked IN CHRIST; preserve each story and culture, remove a status barrier, add an access path, and make room for a missing voice.",
        "Promise-keeping God, clothe us with Christ, dismantle superiority, honor distinct stories, protect people under unequal power, and make our community genuinely accessible and welcoming.",
        "Why does oneness in Christ never erase ethnicity, sex, culture, disability, history, or unequal power; silence injustice; defend slavery; force baptism; or require identical roles and experiences?",
    ),
    311: (
        "How do standing firm in Christ's freedom, resisting a new yoke, faith working through love, refusing manipulative pressure, serving one another, loving a neighbor, and stopping mutual harm define freedom relationally?",
        "Open a FREEDOM-TO-SERVE gate: identify one coercive pressure to refuse, one boundary to protect, one freely chosen service, the recipient's stated need, shared workload, and a stop or rest point.",
        "Liberating Jesus, keep us free from coercion and pride, teach us to serve by love without exploitation, protect wise boundaries, and stop words and systems that consume people.",
        "Why is Christian freedom never permission to dominate, ignore consent, exploit volunteers, demand unlimited availability, neglect dependents, abandon healthy commitments, or call abuse loving service?",
    ),
    312: (
        "How do walking by the Spirit, naming destructive relational patterns, belonging to Christ, putting harmful desires to death, the Spirit's ninefold fruit, humility, and mutual care describe patient formation?",
        "Tend a FRUIT CONSERVATORY: choose one fruit, name a small practice, a realistic barrier, a helper, a repair plan after failure, and a way to notice growth without comparison or public scoring.",
        "Holy Spirit, grow love, joy, peace, patience, kindness, goodness, faithfulness, gentleness, and self-control in us through honest practice, support, repair, and grace.",
        "Why must 'flesh' never mean the body is evil, and why must fruit language never shame mental illness, neurodivergence, disability, emotion, slow growth, treatment, or people escaping harm?",
    ),
    313: (
        "How do blessing in Christ, God's gracious choosing, adoption, redemption, forgiveness, revealed purpose, inheritance, hope, hearing the gospel, believing, and the Spirit's seal create a secure identity of praise?",
        "Seal an IDENTITY DEED: IN CHRIST, LOVED, ADOPTED, REDEEMED, FORGIVEN, GIVEN HOPE and SEALED BY THE SPIRIT; add one truth that counters performance or rejection.",
        "Father, ground our identity in Your grace, comfort people whose family stories are painful, help adoptive families honor truth and first families, and make belonging safe rather than possessive.",
        "Why must spiritual adoption never trivialize complex earthly adoption, erase first families or culture, pressure gratitude, excuse secrecy, create replacement theology, or make belonging depend on emotional certainty?",
    ),
    314: (
        "How do former death in sin, God's rich mercy and love, life with Christ, salvation by grace through faith rather than works, and creation in Christ for prepared good works order gift before vocation?",
        "Open a GOOD-WORKS STUDIO: receive the GIFT first, then match one ability or resource to a verified need, ask what helps, choose an accessible role, share credit, and review whether the work served well.",
        "Merciful God, thank You for saving grace; free service from earning and comparison, reveal accessible good work for each person, and help our efforts follow real needs with humility.",
        "Why do good works never purchase salvation, measure human worth, exclude disabled or ill people, justify overwork, turn recipients into projects, replace systemic repair, or make leaders own volunteers?",
    ),
    315: (
        "How do strength in the Lord, truth, righteousness, readiness for the gospel of peace, faith, salvation, God's word, alert prayer, perseverance, and Paul's request for courageous speech frame spiritual resistance?",
        "Equip a PEACEFUL ARMOR station: truth checked, integrity practiced, peace route chosen, trust supported, identity secured, Scripture read in context, prayer sustained, allies contacted, and de-escalation planned.",
        "Mighty God, strengthen us in truth and peace, protect our minds from fear, give courage without aggression, help us recognize real human dignity, and keep prayer joined to wise support.",
        "Why must spiritual warfare never demonize people, cultures, mental illness, disability, or disagreement; glorify weapons; frighten children; bypass safeguarding; or replace medical, legal, and crisis care?",
    ),
    316: (
        "How do imprisonment, unexpected gospel progress, mixed motives, Christ-centered hope, courageous witness, Paul's honest tension about life and death, and his choice of fruitful presence hold joy inside—not outside—hard circumstances?",
        "Build a JOY-WITH-TRUTH lantern: name the hard fact, one evidence of God's work, one practical support, one meaningful task for today, and one reason to remain connected to life and community.",
        "Jesus, meet people in confinement, illness, grief, and uncertainty; expose harmful motives, provide practical support, and grow honest joy that does not deny pain.",
        "Why must 'to die is gain' never romanticize death, shame survival, discourage suicide intervention or treatment, glorify imprisonment, silence lament, or pressure a suffering person to appear joyful?",
    ),
    317: (
        "How do encouragement in Christ, shared love, unity without selfish ambition, attention to others, Jesus' divine status, self-giving descent, servant form, costly obedience, and God's exaltation define power through humility?",
        "Balance a CHRISTLIKE-MIND mobile: TRUTH and LOVE, SELF and OTHERS, SPEAK and LISTEN, SERVE and REST, HUMILITY and BOUNDARIES; adjust one imbalance with a concrete action.",
        "Jesus, form humility without self-erasure, teach leaders to use power for others, protect people from exploitation, and help our family unite around truth, love, service, and rest.",
        "Why can Jesus' self-emptying never be used to demand abuse compliance, silence victims, erase identity, glorify exhaustion, force unpaid service, or protect powerful people from accountability?",
    ),
    318: (
        "How do continuing obedience, salvation worked out with reverent seriousness, God actively working within, refusal of corrosive grumbling and harmful dispute, blameless witness, holding to the word of life, and shared joy create visible faithfulness?",
        "Make a SHINE-WITHOUT-PERFORMING star: one faithful choice, one complaint to express constructively, one question to ask safely, one person who helps, and one way God is already at work.",
        "God at work within us, replace corrosive speech with honest and constructive words, welcome sincere questions, keep us from performance, and make ordinary faithfulness shine.",
        "Why must 'without grumbling' never ban lament, questions, whistleblowing, disagreement, reporting harm, disability accommodation, or a child's honest emotion; and why is salvation not earned by effort?",
    ),
    319: (
        "How do former status and achievement counted as loss, knowing Christ, received righteousness, resurrection power, shared suffering, admitted incompleteness, releasing what lies behind, and pressing toward God's call frame mature pursuit?",
        "Lay a GRACE-PACED GOAL TRACK: what to release, truth to remember, reachable next step, needed support, rest station, repair after setback, and a finish defined by faithfulness rather than comparison.",
        "Jesus, become our deepest treasure, free us from status and perfectionism, give patient courage for the next step, and provide support, rest, and grace when progress is uneven.",
        "Why must pressing forward never erase trauma or history, shame disability, demand unsafe persistence, reject rest, glorify suffering, compare timelines, or treat human achievement as worthless in every sense?",
    ),
    320: (
        "How do joy in the Lord, repeated gentleness, God's nearness, specific prayer, petition, thanksgiving, guarding peace, disciplined attention, learned practice, and community example address anxiety with spiritual and practical habits?",
        "Prepare a PEACE PRACTICE box: name the worry, breathe slowly, pray specifically, list one gratitude without denying pain, choose a helpful thought, contact support, and follow a care plan or clinician's guidance.",
        "God of peace, meet anxious hearts with Your nearness, guard minds and bodies, provide skilled care and trusted support, and help us practice truth without pretending fear is simple.",
        "Why must 'do not be anxious' never become blame, diagnosis, forced calm, toxic positivity, treatment or medication shame, a ban on safety planning, or proof that distress means weak faith?",
    ),
    321: (
        "How do Jesus as God's image, firstborn over creation, creator and sustainer, head of the church, firstborn from the dead, bearer of divine fullness, reconciler through the cross, and presenter of a restored people center all things in Him?",
        "Assemble a CHRIST-HOLDS-ALL orrery: CREATION, CHURCH, BODY, WORK, RELATIONSHIPS and HOPE orbit Christ; name one area needing truthful reconciliation and one responsible action.",
        "Lord Jesus, hold our scattered lives together, reconcile what sin has fractured, teach us to care for creation and community, and keep every leader beneath Your authority.",
        "Why can Christ's supremacy never justify authoritarian leadership, Christian nationalism, environmental neglect, cultural domination, antisemitism, coerced belief, or claims that a human institution is beyond correction?",
    ),
    322: (
        "How do chosen and beloved identity, compassion, kindness, humility, gentleness, patience, bearing with one another, forgiveness, love, peace, gratitude, Christ's word, teaching, song, and Jesus' name form a shared wardrobe of character?",
        "Fill a COMPASSION WARDROBE: choose one garment-word to practice, ask what care is wanted, add a boundary, repair any harm, forgive without forcing access, and let gratitude become a specific action.",
        "Beloved Jesus, clothe us with compassion and truth, make peace wise rather than false, guide forgiveness with safety and accountability, and fill our words and actions with grateful love.",
        "Why must compassion never become rescuing without consent, patience never tolerate abuse, forgiveness never force reconciliation, peace never silence truth, and family or church unity never outrank safety?",
    ),
    323: (
        "How do mutual encouragement, respect without unquestioning deference, peace, patient responses tailored to different needs, refusal of revenge, persistent goodness, joy, prayer, gratitude, openness, testing, and God's sanctifying faithfulness form a healthy community?",
        "Create an ENCOURAGEMENT DESK: affirm one specific good, ask what support helps, match response to need, test a claim, record a boundary, plan follow-up, and escalate danger or misconduct to qualified help.",
        "Faithful God, make encouragement specific and patient, give leaders humility, help communities test every claim, protect people at risk, and complete Your good work in us.",
        "Why must respect for leaders never block questions, reporting, safeguarding, financial review, or removal from authority; and why may 'help the weak' never become disability stigma or control?",
    ),
    324: (
        "How do Paul's affection, Timothy's tears, sincere faith across generations, remembered gift, power-love-self-control rather than fearful shrinking, faithful testimony, costly endurance, and a guarded gospel trust shape vocation?",
        "Bind a SINCERE-FAITH folio: gifts received from mentors, beliefs tested personally, one fear named without shame, one wise support, one gift to practice, and one truth to guard with accountable community.",
        "God of power, love, and self-control, honor faithful mentors, heal painful family stories, meet fear with support, rekindle gifts without pressure, and keep testimony truthful and safe.",
        "Why must inherited faith never be assumed or forced, women's mentoring never be minimized as invisible labor, fear never be shamed, and suffering for the gospel never excuse preventable harm or abuse?",
    ),
    325: (
        "How do strength in Christ's grace, trustworthy teaching entrusted through reliable people, focused service, disciplined effort, patient labor, careful reflection, remembering risen Jesus, endurance, and God's continuing faithfulness describe a truth relay?",
        "Prepare a TRUTH-RELAY packet: source cited, whole context checked, teacher vetted, learner questions welcomed, practice supervised, safeguarding complete, credit shared, correction route clear, and handoff reviewed.",
        "Risen Jesus, keep teaching rooted in grace, make mentors trustworthy and accountable, give learners freedom to question, and help truth pass forward without distortion or control.",
        "Why must soldier, athlete, and farmer metaphors never glorify militarism, hazing, overwork, blind obedience, gatekeeping, plagiarism, or training without child protection and competent oversight?",
    ),
    326: (
        "How do Timothy's long learning history, known teachers, Scripture's wisdom toward salvation in Christ, divine inspiration, and usefulness for teaching, correction and training equip God's servant for every good work?",
        "Open a SCRIPTURE TOOLKIT: read the whole passage, identify genre and audience, observe before interpreting, center Christ, compare Scripture, consult trustworthy scholarship, include community wisdom, and apply without harm.",
        "God who speaks through Scripture, make us careful readers, humble interpreters, and truthful teachers; protect children and communities from verses used to control, shame, or conceal harm.",
        "Why does 'God-breathed' never authorize isolated proof-texts, antisemitism, anti-intellectualism, leader infallibility, corporal abuse, child secrecy, or ignoring genre, history, translation, and context?",
    ),
    327: (
        "How do accountable witness before God, patient teaching, resistance to convenient falsehood, sober endurance, Paul's poured-out life, completed course, kept faith, and the Lord's righteous welcome frame finishing with integrity?",
        "Mark a FAITHFUL-FINISH route: calling clarified, truth taught patiently, feedback heard, health and dependents protected, succession prepared, records transferred, misconduct addressed, rest honored, and hope centered on Jesus.",
        "Righteous Lord, give teachers patience and courage, protect them from burnout and pride, help communities hear truth, prepare wise succession, and keep final hope in Your grace.",
        "Why must finishing the race never demand dying at one's post, conceal illness, neglect family, reject retirement, silence feedback, glamorize martyrdom, or assume one leader alone represents truth?",
    ),
    328: (
        "How do nourishment in good teaching, rejection of harmful myths, training in godliness, hope in the living God, public Scripture reading, exhortation, teaching, practiced gifts, visible progress, self-watch and doctrinal care shape credible example?",
        "Light an EXAMPLE LANTERN with five panes: SPEECH, CONDUCT, LOVE, FAITH and PURITY; add supervision, feedback, rest, financial and relational boundaries, and a response plan when example and reality diverge.",
        "Living God, make leaders teachable and consistent, protect young leaders from ageism and exploitation, keep gifts accountable, and let progress be honest rather than performed.",
        "Why must 'set an example' never create surveillance, purity shame, charisma-based access, impossible perfection, unpaid overwork, hidden mistakes, or a reason to bypass experience, vetting, and safeguards?",
    ),
    329: (
        "How do teaching fitted to different life stages, integrity, sound speech, grace appearing for salvation, grace actively training people to reject harm and practice self-control, justice and devotion, blessed hope, redemption, and eager good form a grace curriculum?",
        "Turn a GRACE-TEACHES wheel: WELCOME, DISCERN, SAY NO TO HARM, PRACTICE GOOD, REPAIR, WAIT WITH HOPE and SERVE FREELY; adapt the practice to age, ability, culture and actual responsibility.",
        "Saving God, let grace—not shame—teach us, give every generation dignity and agency, free households from domination, and make good works voluntary, wise, just, and hopeful.",
        "Why must Titus 2 never freeze cultures into rigid gender roles, defend slavery or household domination, deny education or leadership, burden older women with unpaid control work, or replace grace with respectability?",
    ),
    330: (
        "How do God's earlier speech through the prophets, climactic speech in the Son, Jesus' inheritance, creation, radiant glory, exact divine imprint, sustaining word, purification of sins, and enthronement reveal His unique authority?",
        "Build a SON-AT-THE-CENTER prism: PROPHETS HONORED, GOD REVEALED, CREATION SUSTAINED, SINS PURIFIED and JESUS EXALTED; place every teacher and institution outside the center.",
        "God who has spoken, thank You for the prophets and for Your Son; keep Jesus at the center, make us careful listeners, and place every human claim beneath His truth and character.",
        "Why must Jesus' supremacy never demean the Hebrew Scriptures or Jewish people, create supersessionist contempt, authorize authoritarian leaders, dismiss creation care, or let private revelation outrank Christ?",
    ),
    331: (
        "How do Jesus as great high priest, His passage through the heavens, firm confession, genuine sympathy with weakness, testing without sin, and an open throne of grace invite confident help at the right time?",
        "Open a MERCY DOORWAY card: weakness named without shame, need specified, safe person contacted, prayer offered, professional help included when needed, boundary protected, and next check-in scheduled.",
        "Compassionate Jesus, meet us in weakness without shame, give mercy and timely help, provide trustworthy people and skilled care, and teach us to approach You honestly.",
        "Why does Jesus' sympathy never mean every temptation is chosen, weakness is sin, prayer replaces medical or mental-health care, disclosure must be public, or a person must approach an unsafe leader?",
    ),
    332: (
        "How do God's promise and oath, Abraham's patient reception, God's unchangeable purpose, refuge, strong encouragement, hope as a secure anchor beyond the curtain, and Jesus the forerunner ground waiting?",
        "Rig a HOPE-ANCHOR line: promise read in context, what is certain, what remains unknown, present safety need, practical support, patient next step, and a false guarantee to release.",
        "Promise-keeping God, anchor us in Jesus, give strong encouragement while answers are incomplete, provide present safety and support, and free us from false certainty.",
        "Why must biblical promise never become a personal guarantee of timing, marriage, fertility, wealth, healing or rescue; and why must patient waiting never require remaining in danger or delaying care?",
    ),
    333: (
        "How do confidence through Jesus, a new and living way, cleansed conscience, sincere approach, firm hope, God's faithfulness, thoughtful provocation toward love and good, gathering, encouragement, and approaching Day shape community?",
        "Map a LIVING-WAY community: access through Jesus, truthful heart, hope held, love prompted, good planned, gathering made safe and accessible, absent people contacted without pressure, and encouragement exchanged.",
        "Faithful Jesus, draw us near, cleanse shame, steady hope, and form communities where gathering is accessible, questions are safe, love becomes action, and people can report harm.",
        "Why must 'do not give up meeting' never force attendance during illness, disability, caregiving, danger or abuse; shame home participation; protect harmful churches; or replace online and alternate safe community?",
    ),
    334: (
        "How do faith's orientation toward hoped-for realities, trust in God's unseen work, worship, walking with God, reverent preparation, Abraham and Sarah's imperfect journey, promised descendants, admitted foreignness, and longing for God's city sustain pilgrimage?",
        "Stitch a FAITH-PILGRIM tapestry: promise, evidence already received, uncertainty honestly named, faithful action, wise preparation, hospitality needed, ancestor to remember, and better-city hope.",
        "God of every generation, strengthen trust without denying evidence or uncertainty, protect travelers and displaced people, honor imperfect witnesses, and keep our hope in Your prepared city.",
        "Why must faith never reject evidence, shame doubt or infertility, guarantee outcomes, romanticize displacement, justify colonization or land seizure, force unsafe migration, or present biblical witnesses as flawless?",
    ),
    335: (
        "How do the surrounding witnesses, laid-aside weight and sin, an endurance course, eyes fixed on Jesus, His endured shame and present joy, God's formative correction, shared holiness, strengthened hands and knees, and level paths frame supported perseverance?",
        "Prepare an ENDURANCE PATH: unnecessary weight released, sin addressed with repair, Jesus in view, injury assessed, support team named, pace adapted, rest and treatment included, path made accessible, finish redefined faithfully.",
        "Jesus, pioneer and perfecter of faith, strengthen weary people, heal injuries, provide patient support, correct us without cruelty, and make every path safer and more accessible.",
        "Why must endurance and discipline never justify corporal punishment, spiritual abuse, hazing, ableism, pain denial, untreated injury, shame, inaccessible expectations, or pressure to stay in danger?",
    ),
    336: (
        "How do the contrast between Sinai's fearful scene and joyful heavenly Zion, Jesus the covenant mediator, a warning to listen, created things shaken, an unshakable kingdom received, gratitude, reverent worship, and holy fire reveal grace with seriousness?",
        "Test an UNSHAKABLE FOUNDATION: JESUS, GRACE, TRUTH, JUSTICE, MERCY and WORSHIP; identify one shakable institution, tradition or plan that must remain open to correction.",
        "Holy God, thank You for an unshakable kingdom; keep our worship grateful, our institutions correctable, our justice merciful, and our hope centered on Jesus rather than national or religious power.",
        "Why must this contrast never fuel antisemitism or contempt for Sinai, fear-based control, disaster blame, Christian nationalism, dominion over others, or claims that a church or nation is God's unshakable kingdom?",
    ),
    337: (
        "How do trials distinguished from temptation, perseverance moving toward maturity, wisdom requested from generous God, economic reversal, desire's dangerous growth, God's unchanging goodness, and the word of truth frame resilient faith without blaming God?",
        "Run a TRIAL-WITH-SUPPORT test: name the hardship, reject victim blame, ask God for wisdom, assess safety, contact support, choose one manageable action, allow lament, and refuse a harmful shortcut.",
        "Generous God, give wisdom in hardship, protect people from shame and unsafe advice, provide material and professional support, and grow perseverance without asking anyone to call evil good.",
        "Why must 'count it joy' never demand cheerful trauma, claim God sent abuse, romanticize poverty, shame doubt or distress, delay escape or treatment, or call a person's suffering proof of spiritual maturity?",
    ),
    338: (
        "How do quick listening, slow speech, restrained anger, receiving the implanted word, doing rather than forgetting, a truthful mirror, bridled speech, care for people under pressure, and resistance to corrupt values describe integrated practice?",
        "Use an ACTION MIRROR: what I heard, what I felt, whose voice is missing, what the text asks, one practical action, speech to restrain, anger to channel constructively, and care to offer with consent.",
        "God of truth, make us attentive listeners and faithful doers, direct anger toward repair rather than harm, and turn worship into dignified care for people society overlooks.",
        "Why must slow anger never silence protest or reporting, 'pure religion' never become purity culture, and care for widows or children never become paternalism, publicity, unsafe access, or substitute for systemic justice?",
    ),
    339: (
        "How do unequal seating, admiration of wealth, humiliation of poverty, God's honoring of the poor, the royal law of neighbor-love, whole-law accountability, judgment without mercy, and mercy's triumph expose favoritism?",
        "Audit an EQUAL-SEAT table: cost barrier, disability access, language, race or caste bias, dress and wealth signals, child welcome, decision power, confidential feedback, and one structural correction.",
        "Impartial God, expose favoritism in us and our systems, protect people treated as less important, make access practical, and let mercy and justice reshape how decisions are made.",
        "Why must this passage never romanticize poverty, shame every wealthy person, tokenize excluded guests, offer symbolic seats without power, ignore intersectional barriers, or replace policy change with friendliness?",
    ),
    340: (
        "How do warm words without clothing or food, faith demonstrated through action, Abraham's costly trust, Rahab's protected messengers, embodied faith, and living breath insist that genuine trust becomes concrete without being purchased by works?",
        "Engage FAITH-TO-ACTION gears: need verified, person asked, immediate material help, safety assessed, skilled partner included, dignity and privacy protected, systemic cause named, follow-up scheduled, no rescue publicity.",
        "God of living faith, move belief into practical love, provide food and clothing, keep helpers humble and safe, and join immediate relief to long-term justice and accountable partnership.",
        "Why must faith that acts never teach salvation by works, saviorism, reckless rescue, pressured testimony, illegal danger without counsel, recipient publicity, or blaming people when help is insufficient?",
    ),
    341: (
        "How do stricter accountability for teachers, a small bit and rudder, a spark becoming a fire, the tongue's far reach, inconsistent blessing and cursing, and every person's likeness to God reveal speech's power?",
        "Set a SPEECH CONTROL console: true, necessary, kind, correctly timed, right audience, consent and privacy checked, power difference named, online permanence considered, correction and apology ready.",
        "God who made every person in Your likeness, guard our speech, make teachers accountable, stop dehumanizing words, and give courage for truthful reports, correction, apology, and repair.",
        "Why must warnings about the tongue never silence whistleblowing, survivor testimony, lament, advocacy, or necessary conflict; and why may 'kindness' never require secrecy about harm?",
    ),
    342: (
        "How do wise conduct with meekness, envy and selfish ambition exposed, disorder and harmful practice, and wisdom that is pure, peaceable, gentle, open to reason, merciful, fruitful, impartial, sincere, and peace-making distinguish true wisdom?",
        "Pass a decision through the WISDOM FILTER: motive, truth, power impact, openness to reason, mercy, good fruit, impartiality, sincerity, safety, and whether peace grows from justice rather than avoidance.",
        "God of wisdom, expose envy and ambition, make us open to reason, protect people under unequal power, and grow peace through truth, mercy, impartiality, and good fruit.",
        "Why must peaceable wisdom never become appeasement, false neutrality, tone policing, rushed reconciliation, silence about injustice, or pressure on harmed people to be gentle with unsafe power?",
    ),
    343: (
        "How do humility under God, cares deliberately cast on Him, alertness, a resisted adversary, shared suffering, and the God of all grace who restores, confirms, strengthens and establishes hold vulnerability beside communal resilience?",
        "Use a CARE-RELEASE pulley: name the care, pray, contact one trusted person, identify professional or emergency support, reduce immediate risk, choose next action, rest, and schedule a follow-up check.",
        "God of all grace, receive our cares, protect isolated and anxious people, expose real danger, provide skilled support, strengthen community, and restore us without shame or false promises.",
        "Why must casting cares never shame anxiety, replace therapy, medication or crisis care, spiritualize abuse, demonize a person or diagnosis, encourage isolation, or promise that restoration will be immediate?",
    ),
    344: (
        "How do eyewitness testimony about the Word of life, shared fellowship, God as light, honest walking, refusal of false sinlessness, truthful confession, Jesus' cleansing, and God's faithful forgiveness join assurance to openness?",
        "Lay a WALK-IN-LIGHT path: fact witnessed, truth told, sin named privately and safely, affected person protected, confession offered without pressure, repair planned, accountability accepted, fellowship bounded wisely.",
        "God of light, expose what harms without humiliating people, protect those affected, lead us into honest confession and repair, and make fellowship truthful, safe, and centered on Jesus.",
        "Why must walking in light never require public confession, disclosure to an unsafe leader, loss of privacy, black-and-white labeling of people, denial of abuse dynamics, or instant restored access after apology?",
    ),
    345: (
        "How do the call not to sin, Jesus the righteous advocate when anyone does, His atoning work for the whole world, knowing Him through obedient love, an old-yet-new command, forgiven identity, and stages of growth hold mercy beside changed life?",
        "Seal a KNOWN-AND-FORGIVEN file: wrong named, Jesus the advocate, mercy received, affected people heard, consequence accepted, restitution planned, repeated pattern addressed, support and review scheduled.",
        "Righteous Jesus, advocate for us, forgive and transform us, protect people we have harmed, keep mercy from becoming excuse, and lead repentance into sustained repair.",
        "Why must forgiveness never erase consequences, bypass victims, restore leadership automatically, hide repeated harm, replace restitution, or turn obedience into anxious perfectionism and salvation by performance?",
    ),
    346: (
        "How do the Father's astonishing love, present identity as God's children, future likeness to Christ, hope-shaped purification, sin as lawlessness, Jesus appearing to remove sin, and practiced righteousness describe belonging that changes direction?",
        "Grow a CHILD-OF-GOD identity tree: LOVED NOW, GROWING, HOPEFUL, TRUTHFUL, REPAIRING and BECOMING LIKE JESUS; add one root of support and one branch of practical righteousness.",
        "Father, assure us of Your love now, give patient growth toward Christ, comfort painful family stories, and make belonging visible through truth, justice, repair, and love.",
        "Why must this passage never teach sinless perfection, shame children or adoptees, equate struggle with rejection, demonize mental illness, deny gradual growth, or label an entire person by one harmful act?",
    ),
    347: (
        "How do the command to love, Cain's warning, the world's hostility, Jesus' self-giving life, material goods opened to need, love in truth and action, a reassured conscience, belief in Jesus, mutual love, and the Spirit define embodied assurance?",
        "Cross a LOVE-IN-ACTION bridge: need verified, recipient asked, resources shared freely, dependents protected, privacy honored, risk assessed, advocacy included, self-sacrifice bounded, impact and repair reviewed.",
        "Jesus who laid down Your life, make our love practical and truthful, protect vulnerable people and helpers, free giving from guilt, and reassure condemning hearts through Your greater knowledge.",
        "Why must self-giving love never demand self-harm, abuse endurance, coerced money, neglect of dependents, unsafe rescue, public charity, guilt manipulation, or unlimited access to a harmful person?",
    ),
    348: (
        "How do the command to test spirits, confession of Jesus Christ come in the flesh, many false prophets, God's Spirit in believers, victory rooted in God, worldly appeal, apostolic witness, and listening that discerns truth and error frame communal testing?",
        "Use a TRUTH-TEST lens set: Jesus centered, incarnation affirmed, Scripture in context, claim documented, teacher accountable, fruit examined, affected people heard, independent expertise consulted, pressure refused, correction possible.",
        "Spirit of truth, center us on the embodied Jesus, protect communities from manipulation, give wise and communal discernment, and make every teacher and spiritual claim open to testing.",
        "Why must testing spirits never become paranoia, witch-hunts, cultural contempt, mental-illness stigma, accusation without evidence, private revelation above Scripture, or loyalty tests controlled by one leader?",
    ),
    349: (
        "How do love originating in God, Jesus sent as atoning sacrifice, God's prior love, love for one another, abiding, the Spirit's gift, apostolic testimony, confident judgment, love maturing beyond punishment-fear, and visible sibling-love ground assurance?",
        "Build a LOVE-OVER-FEAR shield: God's prior love, fear named, punishment story tested, immediate safety checked, trusted support, professional care, boundary honored, one freely chosen act of love.",
        "God of perfect love, meet fear with Your prior love, protect anxious and traumatized people, provide skilled care, honor safety and boundaries, and grow free rather than coerced love.",
        "Why must 'perfect love drives out fear' never shame anxiety or trauma, cancel danger signals, force contact with an abuser, replace treatment, demand emotional certainty, or make a frightened person prove faith?",
    ),
    350: (
        "How do Gaius's faithful walk, material support for traveling workers, partnership in truth, Diotrephes's craving for first place, malicious speech, blocked hospitality, expelled members, the call not to imitate evil, and Demetrius's good testimony contrast accountable hospitality with controlling leadership?",
        "Open a TRUTH-AND-HOSPITALITY ledger: worker vetted, purpose verified, references checked, funds transparent, host consent and privacy, child safeguarding, complaint path, power limits, no retaliation, independent review.",
        "God of truth, bless trustworthy hospitality, protect hosts and guests, expose leaders who crave control, defend people facing retaliation, and make partnership transparent and accountable.",
        "Why must hospitality never require unvetted access, unsafe housing, hidden money, child exposure, silence about misconduct, loyalty to a dominant leader, retaliation, or automatic trust in a ministry worker?",
    ),
    351: (
        "How do John's exile, the Spirit-given vision, seven lampstands, Jesus' blazing symbolic appearance, His touch, and His claim to be the Living One who holds the keys of death turn terror toward resilient hope?",
        "Build a RISEN-JESUS signal tower: EXILE named, FEAR acknowledged, JESUS PRESENT, DEATH DEFEATED, CHURCHES HELD, HOPE SENT; add one safe support for a frightening season.",
        "Risen Jesus, meet isolated and frightened people, hold Your churches accountable and close, and turn fear toward truthful, supported hope.",
        "Why must Revelation's symbols never fuel date-setting, fear campaigns, leader mystique, demonizing groups, vision-chasing, or shame people who remain afraid and need skilled care?",
    ),
    352: (
        "How does Jesus commend work, endurance and resistance to false teaching while naming abandoned first love, calling for remembrance, repentance and renewed first works, and promising life?",
        "Tend a FIRST-LOVE lamp: remember received love, name cooled compassion, repent without spectacle, restore one life-giving practice, repair one neglected relationship safely, review workload and rest.",
        "Jesus among the lampstands, rekindle truthful love, protect weary people from performance pressure, and join sound teaching to patient compassion and repair.",
        "Why must returning to first love never mean forced reconciliation, restored access for an unsafe person, burnout disguised as devotion, nostalgia, surveillance, or measuring faith by emotional intensity?",
    ),
    353: (
        "How do the open door, throne, rainbow, gathered elders, living creatures, thunder and unceasing worship place the Creator—not empire, chaos or any earthly ruler—at the center of reality?",
        "Map a CREATOR-CENTERED observatory: wonder, power, covenant mercy, diverse praise, creation's voice, humble leadership, and one act of care for the world God made.",
        "Holy Creator, center our imagination on You, humble every human power, receive accessible praise, and teach us to care for creation with reverence.",
        "Why should this symbolic throne-room vision inspire worship and faithful living rather than speculative diagrams, secret-status claims, political worship, or contempt for the created world?",
    ),
    354: (
        "How do the sealed scroll, universal tears, the Lion announced as a Lamb standing as slain, His costly redemption, a kingdom of servants, and creation-wide praise redefine victory through Jesus' faithful self-giving?",
        "Seal a WORTHY-LAMB scroll: grief named, false domination refused, Jesus' costly love remembered, every people honored, service chosen, power made accountable, praise released.",
        "Worthy Lamb, receive our worship, expose domination, honor every people and language, and shape our use of power through Your truthful, self-giving love.",
        "Why must the Lamb's victory never authorize Christian violence, coercive conversion, antisemitism, nationalism, cultural erasure, leader worship, or pressure on harmed people to imitate suffering?",
    ),
    355: (
        "How do the countless multitude from every nation, tribe, people and language, shared worship, remembered suffering, the Lamb's shepherding, living water, shelter and wiped tears portray belonging without erased difference?",
        "Create an EVERY-NATION welcome tapestry: languages heard, cultures honored, access provided, displaced people protected, suffering remembered, basic needs met, no group used as decoration, shared leadership practiced.",
        "Shepherding Lamb, gather people without erasing them, shelter those facing violence or displacement, provide living water, and help communities honor grief, language and dignity.",
        "Why must this vision never excuse tokenism, colonial mission, forced assimilation, romanticized persecution, anti-refugee fear, inaccessible worship, or pretending present tears do not matter?",
    ),
    356: (
        "How does Revelation's symbolic judgment announce that violent, deceptive and exploitative powers do not endure, while the faithful and true rider judges with justice rather than private revenge?",
        "Use a JUSTICE-WITHOUT-VENGEANCE chart: harm documented, vulnerable people protected, lawful help contacted, evidence preserved, dehumanizing speech refused, leaders reviewed, repair pursued, retaliation prevented.",
        "Faithful and true Jesus, end violent and deceptive power, protect those at risk, guide just accountability, and keep us from hatred, revenge and triumphal cruelty.",
        "Why must this passage never become a children's battle game, a license for human violence, a label for political enemies, a revenge fantasy, antisemitic propaganda, or an excuse to ignore due process?",
    ),
    357: (
        "How do new heaven and new earth, God's dwelling with humanity, tears wiped away, death and pain ended, trustworthy words, living water, courageous endurance and final truth gather the Bible's hope of restored creation?",
        "Design an ALL-THINGS-NEW window: grief honored, presence welcomed, water shared, death resisted, creation tended, justice practiced, courage supported, one repair begun now without pretending we can build the final kingdom ourselves.",
        "God who makes all things new, dwell with hurting people, receive our tears, sustain courageous faithfulness, and let future hope energize present care and repair.",
        "Why must new-creation hope never silence grief, minimize death, neglect medical or environmental care, abandon justice, threaten doubters, set dates, or promise that every present loss will quickly disappear?",
    ),
    358: (
        "How do God's deliberate creation of humanity in the divine image, shared blessing, embodied difference, provision, entrusted care and the declaration of very good give every person dignity and responsibility within creation?",
        "Open a CREATION atlas: name one person's equal dignity, one gift to cultivate, one creature or habitat to protect, one resource to share, and one way power must serve life rather than exploit it.",
        "Creator God, teach us to honor Your image in every person, receive embodied life as gift, share provision, and care for the world without domination.",
        "Why must image-of-God and dominion language never justify racism, sexism, ableism, body shame, human hierarchy, environmental abuse, or treating productivity as the measure of worth?",
    ),
    359: (
        "How do God's call, land-and-descendants promise, great-name reversal, protection, and purpose to bless all families begin a covenant journey whose gift is meant to move outward?",
        "Plot a PROMISE route: call heard, losses named, risks assessed, dependents protected, hospitality received, blessing shared across difference, and no destination claimed by harming present neighbors.",
        "Promise-keeping God, guide uncertain journeys, protect displaced people, and make every gift entrusted to us a source of blessing rather than control.",
        "Why must Abraham's call never be used to pressure migration, promise wealth, glorify unsafe risk, erase Indigenous neighbors, excuse colonialism, or claim that one family exists only to serve another?",
    ),
    360: (
        "How do the divided sea, fearful people, dry path, pursuing empire stopped, and Israel's awe portray liberation as God's rescue from enslaving power rather than the achievement of a fearless crowd?",
        "Chart a FREEDOM crossing: danger named, exit route checked, children and vulnerable people supported, emergency help contacted, coercive power resisted, survivors believed, and safe community rebuilt.",
        "Delivering God, make a way from oppression, protect people in danger, strengthen wise helpers, and lead freed communities toward safety, dignity and healing.",
        "Why must the Exodus never become a reckless reenactment, racial or national superiority story, antisemitic caricature, promise of instant rescue, excuse for violence, or reason to blame people who cannot leave danger?",
    ),
    361: (
        "How do God's reminder of David's shepherd origins, promised rest, enduring house and future royal descendant place kingship under covenant gift, correction and service rather than self-made greatness?",
        "Compare two CROWNS: domination, image and immunity versus shepherding, truth, accountability, protection and service; choose one way to make influence answerable this week.",
        "Covenant God, keep every leader under truth and accountability, protect people from abusive power, and form us in the servant way of Jesus the promised King.",
        "Why must this promise never support divine-right rulers, nationalism, unaccountable pastors, inherited entitlement, silencing critics, or treating every action of David's dynasty as God's ideal?",
    ),
    362: (
        "How do the eternal Word, creation through Him, light in darkness, rejected and received witness, becoming flesh, dwelling among us, and grace and truth reveal God coming near in Jesus?",
        "Build an INCARNATION lightbox: WORD, CREATION, WITNESS, FLESH, DWELLING, GRACE and TRUTH; add one embodied act of presence that honors consent, culture and real material need.",
        "Jesus, eternal Word made flesh, shine in darkness, dignify embodied life, make us truthful witnesses, and teach us to draw near with grace, consent and practical care.",
        "Why must this passage never fuel antisemitism, contempt for bodies, coercive conversion, Christian superiority, spiritualized neglect, or claims that one leader uniquely controls God's light?",
    ),
    363: (
        "How do the received and passed-on gospel, Jesus' death for sins, burial, resurrection, Scriptures and many named witnesses present Christian hope as public testimony centered on grace?",
        "Assemble a RESURRECTION evidence table: message received, sources checked, witnesses named, grief respected, questions welcomed, hope shared without pressure, and one life-giving implication practiced.",
        "Risen Jesus, meet us in grief and questions, ground hope in Your resurrection, make our witness humble and truthful, and turn good news toward courageous love.",
        "Why must resurrection witness never shame doubt, coerce belief, erase grief, promise immediate healing, replace medical care, exaggerate evidence, or treat respectful questions as disloyalty?",
    ),
    364: (
        "How do the city's direct light from God's glory and the Lamb, walking nations, honored cultural treasures, open gates, healed security and exclusion of destructive falsehood picture diverse peoples welcomed into holy light?",
        "Illuminate a CITY-OF-LIGHT map: open welcome, truthful records, cultures honored, access designed, exploitation refused, safety maintained, gifts shared freely, and no nation confused with God's kingdom.",
        "God of radiant welcome, expose falsehood, heal what harms, receive the gifts of every people, and teach communities to keep doors open with wise justice and care.",
        "Why must this city never justify cultural erasure, ethnic hierarchy, nationalism, surveillance, exclusion by powerful gatekeepers, fear of outsiders, or pretending present injustice is already gone?",
    ),
}


def copy_category(title):
    text = title.lower()
    categories = [
        (("resurrection", "empty tomb", "risen", "alive again"), "resurrection"),
        (("cross", "crucified", "calvary", "sacrifice"), "cross"),
        (("spirit", "pentecost", "wind and fire"), "spirit"),
        (("prayer", "pray"), "prayer"),
        (("promise", "covenant", "rainbow", "anchor"), "promise"),
        (("wisdom", "truth", "word", "scripture", "teaching"), "wisdom"),
        (("courage", "giant", "battle", "fear", "brave"), "courage"),
        (("rescue", "freedom", "deliver", "sea opens", "exodus"), "rescue"),
        (("serve", "kind", "welcome", "neighbor", "compassion", "generous", "sharing", "love your"), "service"),
        (("heal", "restored", "made well", "cleansed", "blind", "leper", "lame"), "healing"),
        (("bread", "meal", "supper", "feast", "fed", "food"), "provision"),
        (("worship", "praise", "song", "rejoice", "celebrat"), "worship"),
        (("sin", "repent", "forgive", "mercy", "confess", "wrong choice"), "repentance"),
        (("mission", "sent", "gospel", "good news", "witness"), "mission"),
        (("king", "kingdom", "throne", "crown"), "kingdom"),
        (("dream", "vision"), "vision"),
        (("storm", "sea", "river", "water", "flood"), "water"),
        (("journey", "road", "path", "return", "leaving", "crossing", "new land"), "journey"),
        (("temple", "tabernacle", "wall", "foundation", "build"), "building"),
    ]
    for words, category in categories:
        if any(word in text for word in words):
            return category
    return "general"


DISCOVER_BY_CATEGORY = {
    "resurrection": "How does Jesus' victory over death transform the fear and grief in this passage?",
    "cross": "What does Jesus' willing sacrifice reveal about both God's holiness and His love?",
    "spirit": "How does the Holy Spirit equip ordinary people to speak, serve, or endure faithfully?",
    "prayer": "What changes when God's people bring this need honestly to Him?",
    "promise": "What makes God's promise dependable even when people or circumstances are not?",
    "wisdom": "What is presented as true and trustworthy, and how should it shape a person's choices?",
    "courage": "Does courage here grow from ability, favorable circumstances, or trust in God?",
    "rescue": "How does God make a way when His people cannot rescue themselves?",
    "service": "Who receives practical care, and what barrier must be crossed to offer it?",
    "healing": "What kind of restoration occurs, and what does it reveal about God's compassion?",
    "provision": "How does God meet physical need while also teaching a deeper spiritual truth?",
    "worship": "What specific truth about God gives the people a reason to worship?",
    "repentance": "What does honest repentance require, and where does mercy appear?",
    "mission": "Who is being sent, to whom, and what enables that mission?",
    "kingdom": "How does God's way of ruling challenge ordinary ideas about power and greatness?",
    "vision": "What does the central image communicate about God's purpose or future?",
    "water": "How does the water scene expose human limits and God's authority?",
    "journey": "Which turning point on this journey requires the greatest trust in God?",
    "building": "What does this building project reveal about worship, obedience, or community?",
}


def discover_for(title, scripture, truth, position, day_number):
    category = copy_category(title)
    if category in DISCOVER_BY_CATEGORY:
        question = DISCOVER_BY_CATEGORY[category]
        return f"In {scripture}, {question[0].lower()}{question[1:]}"
    if is_teaching_passage(scripture):
        templates = [
            "Which instruction is clearest here, and what reason does the writer give for obeying it?",
            "What mistaken way of thinking does this passage correct?",
            "Which promise supports the command given here?",
            "What picture of faithful living emerges from these verses?",
            "Which phrase deserves slow attention because it could reshape an ordinary choice?",
            "How does this teaching connect belief about God with everyday conduct?",
            "What hope or warning gathers the main ideas of this passage?",
        ]
    else:
        templates = [
            "Which decision changes the direction of this story, and what does it reveal about trust in God?",
            "Where is God active even when the people cannot yet see the outcome?",
            "What tension drives this scene, and how is faith tested?",
            "Which consequence grows from a faithful or unfaithful choice?",
            "What does the weakest or most overlooked person contribute to the story?",
            "How does God's response differ from what the people expect?",
            "Which detail best displays God's faithfulness from beginning to end?",
        ]
    question = templates[(position + day_number) % len(templates)]
    return f"While reading {scripture}, {question[0].lower()}{question[1:]}"


def do_for(title, scripture, truth, position, day_number):
    category = copy_category(title)
    trait = response_trait(title, truth)
    activities = {
        "resurrection": "Fold a paper 'tomb' closed and open; inside, write one reason Jesus' resurrection gives hope.",
        "cross": "Form a small cross from paper strips and name one way Jesus' self-giving love changes how you treat others.",
        "spirit": "Move a paper scrap with your breath, then name one task for which you need the Spirit's help.",
        "prayer": "Hold a one-minute family prayer circle; let each person offer one honest sentence to God.",
        "promise": "Make a promise card with a symbol of God's faithfulness and place it where everyone will see it.",
        "wisdom": "Write one wise sentence in your own words and post it near a common family decision spot.",
        "courage": f"Name one manageable challenge each person faces, then choose a concrete way to practice {trait}.",
        "rescue": "Draw a before-and-after scene showing the danger, God's intervention, and the new freedom that follows.",
        "service": "Choose one unnoticed household need and meet it quietly for someone else today.",
        "healing": "Create a before-and-after picture of restoration, including changes that cannot be seen from the outside.",
        "provision": "Share a simple snack and let each person name one daily provision they often overlook.",
        "worship": "Make a five-line family praise list, with each line naming something true about God.",
        "repentance": "Use a washable mark and clean water as an object lesson; name the difference between hiding wrong and seeking mercy.",
        "mission": "Mark one person or place on a simple map and choose a specific way to share God's love there.",
        "kingdom": "Draw two crowns: label one with worldly power and the other with Jesus' way of serving.",
        "vision": "Illustrate the passage's central image and add labels explaining what its parts communicate.",
        "water": "Sketch the water scene in three panels: danger, God's action, and the people's response.",
        "journey": "Map the route in the passage and place a star where trust changes the direction.",
        "building": "Build a quick model with blocks or paper and explain what each important part represents.",
    }
    if category in activities:
        activity = activities[category]
        return f"Make {scripture} memorable: {activity[0].lower()}{activity[1:]}"
    if is_teaching_passage(scripture):
        defaults = [
            "Turn the central instruction into a short family commitment that can be practiced before bedtime.",
            "List two ordinary situations where this teaching could guide a wiser response.",
            "Create a simple symbol for the main idea and explain it to the youngest person present.",
            "Write an encouraging note shaped by this passage and give it to someone who may need it.",
            "Act out a common family dilemma twice: first unwisely, then in a way that honors God.",
            "Choose one sentence to paraphrase together, using words a child could understand.",
            "Add one practical response to the weekly memory page and schedule when you will do it.",
        ]
    else:
        defaults = [
            f"Draw the story's turning point and add one word that names {trait}.",
            "Retell the scene in three snapshots: the problem, God's action, and the response.",
            f"Choose one small family action that practices {trait} before the day ends.",
            "Make a simple object or gesture that represents the most important change in the story.",
            "Write one encouraging sentence drawn from the story's hope and share it with someone.",
            f"Practice {trait} together during one ordinary chore or conversation.",
            "Place three objects in order to retell the beginning, turning point, and ending.",
        ]
    activity = defaults[(position + day_number) % len(defaults)]
    return f"Respond to {scripture}: {activity[0].lower()}{activity[1:]}"


def pray_for(title, scripture, truth, position, day_number):
    trait = response_trait(title, truth)
    gift = prayer_gift(truth)
    category_prayers = {
        "resurrection": "Risen Jesus, replace our fear with living hope and help us carry Your good news with joy.",
        "cross": "Jesus, thank You for giving Yourself in love. Teach us to forgive, serve, and surrender our pride.",
        "spirit": "Holy Spirit, fill our family with courage, wisdom, and power to live as faithful witnesses.",
        "prayer": "Listening God, receive our honest words and quiet needs; align our desires with Your will.",
        "promise": "Promise-keeping God, steady us while we wait and help us trust what You have spoken.",
        "courage": "Mighty God, meet us in our fear and give us courage rooted in Your presence.",
        "rescue": "Delivering God, thank You for making a way to freedom; teach us to trust and obey You.",
        "service": "Compassionate Jesus, open our eyes to overlooked people and make our care practical and sincere.",
        "healing": "Merciful Lord, bring the restoration You know we need and make us gentle with hurting people.",
        "provision": "Provider God, thank You for daily bread; free us from worry and make us generous.",
        "worship": "Worthy God, turn our attention from distractions to Your goodness and receive our praise.",
        "repentance": "Merciful God, show us what we need to confess, and lead us into honest change.",
        "mission": "Lord Jesus, send us with humility and courage to make Your good news visible.",
        "kingdom": "King Jesus, rule our choices and teach us to use every strength in service of others.",
        "vision": "God of hope, keep Your promised future before us and make us faithful in the present.",
        "water": "Lord over creation, calm our fear and teach us to trust Your authority in every storm.",
        "journey": "Guiding God, show us the next faithful step and keep us close when the road is uncertain.",
        "building": "God our foundation, shape our work and our home into places that honor Your presence.",
    }
    category = copy_category(title)
    closings = [
        "Guide our conversations today.",
        "Shape the choices we make at home.",
        "Help us notice one person who needs care.",
        "Keep us faithful in small responsibilities.",
        "Give us patience with one another.",
        "Lead us when plans change.",
        "Make our words truthful and kind.",
        "Teach us to listen before we answer.",
        "Help us repair what we have damaged.",
        "Give us joy in serving together.",
        "Keep our attention fixed on You.",
        "Show us how to act on this truth.",
        "Let Your peace govern our reactions.",
    ]
    if category in category_prayers:
        return f"{category_prayers[category]} Let {scripture} deepen our trust in You. {closings[day_number % len(closings)]}"
    templates = [
        "Faithful God, thank You for {gift}. Form {trait} in our family when choices are difficult.",
        "Lord, we receive {gift} with gratitude. Teach us to practice {trait} in our words and actions.",
        "God of every generation, thank You for {gift}. Make our home a place where {trait} grows.",
        "Merciful God, we praise You for {gift}. Show us one honest step of {trait} to take today.",
        "Our God, thank You for {gift}. When we feel hurried or unsure, lead us in {trait}.",
        "Loving Father, we are grateful for {gift}. Help children and adults alike choose {trait}.",
        "Holy God, thank You for {gift}. Correct what is false in us and strengthen {trait}.",
        "Gracious God, we depend on {gift}. Give our family the courage to live with {trait}.",
        "Lord of hope, thank You for {gift}. Let {trait} shape the way we face this day.",
        "God who is near, thank You for {gift}. Meet our needs and teach us {trait} together.",
        "Wise God, we praise You for {gift}. Guide our decisions and deepen {trait} in us.",
        "Steadfast Lord, thank You for {gift}. Keep our family rooted in {trait} through change.",
        "Compassionate God, we celebrate {gift}. Help us extend {trait} to someone who needs care.",
        "Mighty God, thank You for {gift}. Replace our fear with trust and active {trait}.",
    ]
    prayer = templates[(day_number + position) % len(templates)].format(gift=gift, trait=trait)
    return f"{prayer} Let {scripture} shape our response. {closings[day_number % len(closings)]}"


def family_prompt_for(title, scripture, truth, position, day_number):
    trait = response_trait(title, truth)
    category_questions = {
        "resurrection": "Where does our family need resurrection hope to replace fear or discouragement?",
        "cross": "What would self-giving love look like in one relationship this week?",
        "spirit": "Which task feels too difficult without the Holy Spirit's help?",
        "prayer": "What can we tell God honestly today instead of carrying it alone?",
        "promise": "Which of God's promises helps us wait when an answer is slow?",
        "wisdom": "What upcoming choice needs wisdom rather than impulse?",
        "courage": "Where could trusting God help us take a brave but wise next step?",
        "rescue": "When have we experienced help we could not have provided for ourselves?",
        "service": "Who is easy for us to overlook, and how could we offer practical care?",
        "healing": "What kind of healing or restoration should our family ask God to bring?",
        "provision": "Which daily gift from God do we tend to notice only when it is missing?",
        "worship": "What truth about God gives our family a reason to praise Him today?",
        "repentance": "Is there a wrong we need to admit, repair, and bring to God's mercy?",
        "mission": "Who in our community could experience God's love through one action from us?",
        "kingdom": "How can our family use influence to serve rather than control?",
        "vision": "Which part of God's promised future gives you the most hope, and why?",
        "water": "What situation feels beyond our control, and how can we trust God's authority within it?",
        "journey": "What next step is God inviting our family to take faithfully?",
        "building": "What foundation does a strong family life with God require?",
    }
    category = copy_category(title)
    if category in category_questions:
        question = category_questions[category]
        return f"Thinking about {scripture}, {question[0].lower()}{question[1:]}"
    if is_teaching_passage(scripture):
        questions = [
            "Which instruction is easiest to admire but hardest for us to practice?",
            "How would you explain the main truth here to a younger child?",
            "What family habit might change if we took this teaching seriously?",
            "When are we most likely to need this passage's hope or warning?",
            f"What real situation gives us an opportunity to practice {trait}?",
            "Which part of this teaching raises a question we want to explore further?",
            "What is one choice we can make today because this truth is dependable?",
        ]
    else:
        questions = [
            f"Where does our family most need {trait} right now?",
            "Which moment would you most want to witness, and what would you ask the people there?",
            "Whose response in the story helps you understand God more clearly?",
            "What would change if we trusted God in a similar situation?",
            "Who might need the same kind of hope found in this passage?",
            f"How could we practice {trait} in one specific relationship?",
            "Which choice in the story would have been hardest for you, and why?",
        ]
    question = questions[(position + day_number) % len(questions)]
    return f"As a family considering {scripture}, {question[0].lower()}{question[1:]}"


def validate_copy(days):
    fields = ("discover", "do", "pray", "familyPrompt")
    banned = (
        'what does "',
        'after reading "',
        "as we remember today's passage",
        "reveals about this week's truth",
        "complete this week's picture",
        "the lesson of \"",
        "use a lamp or paper star as a reminder of",
    )
    seen = {field: set() for field in fields}
    stems = {field: {} for field in fields}
    for item in days:
        for field in fields:
            value = item[field].strip()
            if not value:
                raise ValueError(f"Day {item['day']} has blank {field}")
            lowered = value.lower()
            for fragment in banned:
                if fragment in lowered:
                    raise ValueError(f"Day {item['day']} {field} uses banned copy: {fragment}")
            if value in seen[field]:
                raise ValueError(f"Duplicate {field} copy on day {item['day']}: {value}")
            seen[field].add(value)
            words = re.findall(r"[a-z']+", lowered)[:6]
            stem = " ".join(words)
            stems[field][stem] = stems[field].get(stem, 0) + 1
    repeated = []
    for field, counts in stems.items():
        repeated.extend((field, stem, count) for stem, count in counts.items() if count > 28)
    if repeated:
        raise ValueError(f"Repeated copy stems exceed limit: {repeated}")


def make_plan():
    if len(WEEKS) != 52:
        raise ValueError(f"Expected 52 weeks, found {len(WEEKS)}")

    days = []
    day_number = 1
    for week_number, (week_title, theme, readings) in enumerate(WEEKS, 1):
        if len(readings) != 7:
            raise ValueError(f"Week {week_number} must contain 7 readings")
        for position, (title, scripture) in enumerate(readings):
            if day_number in CURATED_COPY:
                discover, activity, prayer, family_prompt = CURATED_COPY[day_number]
            else:
                discover = discover_for(title, scripture, theme, position, day_number)
                activity = do_for(title, scripture, theme, position, day_number)
                prayer = pray_for(title, scripture, theme, position, day_number)
                family_prompt = family_prompt_for(title, scripture, theme, position, day_number)
            days.append({
                "day": day_number,
                "week": week_number,
                "title": title,
                "scripture": scripture,
                "theme": week_title,
                "discover": discover,
                "do": activity,
                "pray": prayer,
                "familyPrompt": family_prompt,
            })
            day_number += 1

    days.append({
        "day": 365,
        "week": 53,
        "title": "Celebrate the Story and Begin Again",
        "scripture": "Psalm 145:1-13",
        "theme": "Year-End Celebration",
        "discover": "How do praise, one generation commending God's works to another, honest testimony about His character, and the enduring kingdom turn remembrance into a bridge for those who come next?",
        "do": "Create a FAMILY TESTIMONY timeline: truth learned, hard season named honestly, help received, practice grown, person thanked, hope carried forward; celebrate, complete the certificate, and choose one realistic next reading goal.",
        "pray": "Faithful God, thank You for meeting us in Scripture through joy, questions, grief and growth; receive our praise, bless those who helped us, and lead us into another year of truthful love and wise practice.",
        "familyPrompt": "Which truth, honest question, growing habit, needed repair and shared memory will our family carry into the next chapter?",
    })
    validate_copy(days)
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
