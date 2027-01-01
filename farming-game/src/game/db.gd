class_name DB
extends RefCounted
## Every number in the game: items, crops, recipes, fish, tools, rebuilds and skills.
## Prices are what the player is paid. Shops charge BUY prices listed with each shop.

const SEASONS := ["Spring", "Summer", "Autumn", "Winter"]
const SEASON_DAYS := 14
const WEEKDAYS := ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
const DAY_START := 360
const DAY_END := 1560
const ENERGY_BASE := 120

## kind: crop, seed, forage, fish, junk, part, material, find, food, place, animal, key
## icon: [shape, colour, second colour]
const ITEMS := {
	# Materials
	"wood": {"n": "Wood", "k": "material", "p": 2, "icon": ["log", "wood"], "d": "Good dry timber."},
	"stone": {"n": "Stone", "k": "material", "p": 2, "icon": ["rock", "stone"], "d": "Heavy, and always in the way until you need it."},
	"fibre": {"n": "Plant Fibre", "k": "material", "p": 1, "icon": ["bundle", "moss"], "d": "Weeds, dried and twisted. Ties most things to most other things."},
	"hay": {"n": "Hay", "k": "material", "p": 3, "icon": ["bundle", "cloth_gold"], "d": "Cut grass. The goats have opinions about quality."},
	"compost": {"n": "Compost", "k": "material", "p": 12, "icon": ["heap", "soil_rich"], "d": "Spread on tilled soil before planting. Better soil, better crops."},
	"copper_scrap": {"n": "Copper Scrap", "k": "material", "p": 3, "icon": ["scrap", "copper"], "d": "Old wire and pipe. Five pieces melt into one bar."},
	"steel_scrap": {"n": "Steel Scrap", "k": "material", "p": 5, "icon": ["scrap", "steel"], "d": "Shelving, mostly. Five pieces melt into one bar."},
	"gold_scrap": {"n": "Gold Contacts", "k": "material", "p": 9, "icon": ["scrap", "brass"], "d": "Picked off old circuit boards with tweezers."},
	"copper_bar": {"n": "Copper Bar", "k": "material", "p": 25, "icon": ["bar", "copper"], "d": "Still warm."},
	"steel_bar": {"n": "Steel Bar", "k": "material", "p": 48, "icon": ["bar", "steel"], "d": "Strong enough for a plough."},
	"gold_bar": {"n": "Gold Bar", "k": "material", "p": 95, "icon": ["bar", "brass"], "d": "Soft, shiny, and it never rusts."},
	# Salvage parts
	"gear": {"n": "Gear", "k": "part", "p": 9, "icon": ["gear", "brass"], "d": "Nine teeth, all present."},
	"wire": {"n": "Coil of Wire", "k": "part", "p": 8, "icon": ["coil", "copper"], "d": "Enough to wire a lamp, if you are careful."},
	"spring": {"n": "Spring", "k": "part", "p": 10, "icon": ["spring", "steel"], "d": "It wants to be somewhere else."},
	"circuit": {"n": "Circuit Board", "k": "part", "p": 10, "icon": ["board", "board"], "d": "It used to decide things."},
	"battery": {"n": "Battery", "k": "part", "p": 12, "icon": ["battery", "teal"], "d": "Holds about a third of what it once did."},
	"glass": {"n": "Glass Pane", "k": "part", "p": 8, "icon": ["pane", "pane"], "d": "From a supermarket fridge."},
	"fan": {"n": "Server Fan", "k": "part", "p": 14, "icon": ["fan", "teal"], "d": "Cooled somebody's holiday photos for thirty years."},
	"timer": {"n": "Kitchen Timer", "k": "part", "p": 12, "icon": ["dial", "red"], "d": "Wind it up. It ticks. It rings. That is all it does."},
	# Junk
	"bottle": {"n": "Plastic Bottle", "k": "junk", "p": 1, "icon": ["bottle", "mint"], "d": "Throw it in the old works to distract a tidy-up robot."},
	"wet_board": {"n": "Soggy Circuit", "k": "junk", "p": 2, "icon": ["board", "cloth_green"], "d": "Something lived in this."},
	"boot": {"n": "Single Boot", "k": "junk", "p": 1, "icon": ["boot", "leather"], "d": "Left foot. It is always the left foot."},
	"robot_arm": {"n": "Robot Arm", "k": "junk", "p": 5, "icon": ["arm", "steel"], "d": "It waves if you shake it."},
	# Bland shop crops
	"tomato": {"n": "Tomato", "k": "crop", "p": 24, "e": 8, "icon": ["fruit", "tomato"], "d": "Round, red, and tastes faintly of water."},
	"cabbage": {"n": "Cabbage", "k": "crop", "p": 32, "e": 10, "icon": ["head", "cabbage"], "d": "Exactly one kilogram. They all are."},
	"carrot": {"n": "Carrot", "k": "crop", "p": 26, "e": 9, "icon": ["root", "carrot"], "d": "Perfectly straight. Suspiciously straight."},
	"potato": {"n": "Potato", "k": "crop", "p": 36, "e": 10, "icon": ["tuber", "crust"], "d": "Washed by a machine before it was ever dirty."},
	"strawberry": {"n": "Strawberry", "k": "crop", "p": 30, "e": 10, "icon": ["berry", "tomato"], "d": "Large, pretty, and hollow in the middle."},
	"corn": {"n": "Corn", "k": "crop", "p": 30, "e": 10, "icon": ["cob", "yellow"], "d": "Every kernel in line."},
	"wheat": {"n": "Wheat", "k": "crop", "p": 20, "e": 4, "icon": ["sheaf", "cloth_gold"], "d": "The baker will talk about this for an hour."},
	"pumpkin": {"n": "Pumpkin", "k": "crop", "p": 95, "e": 14, "icon": ["gourd", "pumpkin"], "d": "Grown to fit a standard shelf."},
	"kale": {"n": "Kale", "k": "crop", "p": 34, "e": 11, "icon": ["leafy", "leaf_dark"], "d": "The only thing in the shop that minds its own business in winter."},
	# Lost varieties
	"purple_tomato": {"n": "Purple Tomato", "k": "crop", "p": 60, "e": 18, "icon": ["fruit", "tomato_purple"], "d": "Dark, sweet, and never the same size twice."},
	"knobbly_carrot": {"n": "Knobbly Carrot", "k": "crop", "p": 74, "e": 20, "icon": ["forked", "carrot"], "d": "This one appears to be walking somewhere."},
	"blue_potato": {"n": "Blue Potato", "k": "crop", "p": 108, "e": 22, "icon": ["tuber", "potato"], "d": "Blue all the way through, even mashed."},
	"ember_corn": {"n": "Ember Corn", "k": "crop", "p": 96, "e": 20, "icon": ["cob", "red"], "d": "No two cobs share a pattern."},
	"striped_pumpkin": {"n": "Striped Pumpkin", "k": "crop", "p": 280, "e": 30, "icon": ["gourd", "leaf_dark", "pumpkin"], "d": "Grows as large as you have patience for."},
	"snow_cabbage": {"n": "Snow Cabbage", "k": "crop", "p": 104, "e": 24, "icon": ["head", "mint"], "d": "Frost makes it sweeter. Nobody in the city knew that."},
	"sour_apple": {"n": "Tiny Sour Apple", "k": "crop", "p": 42, "e": 16, "icon": ["fruit", "apple"], "d": "Small, sharp, and very good in a pie."},
	"giant_sunflower": {"n": "Giant Sunflower", "k": "crop", "p": 190, "e": 12, "icon": ["sunflower", "petal"], "d": "Turned its head when you walked past."},
	"moon_melon": {"n": "Moon Melon", "k": "crop", "p": 340, "e": 40, "icon": ["gourd", "moon_on"], "d": "Ripens after dark. Bright enough to read by."},
	# Forage
	"dandelion": {"n": "Dandelion", "k": "forage", "p": 12, "e": 6, "icon": ["flower", "petal"], "d": "A weed to some."},
	"wild_garlic": {"n": "Wild Garlic", "k": "forage", "p": 16, "e": 8, "icon": ["leafy", "leaf"], "d": "You smelled it before you saw it."},
	"bluebell": {"n": "Bluebell", "k": "forage", "p": 18, "e": 0, "icon": ["flower", "cloth_blue"], "d": "Grows where old trees used to be."},
	"wild_rose": {"n": "Wild Rose", "k": "forage", "p": 22, "e": 0, "icon": ["flower", "petal_pink"], "d": "Mind the thorns."},
	"raspberry": {"n": "Raspberry", "k": "forage", "p": 18, "e": 12, "icon": ["berry", "petal_pink"], "d": "Most of them never make it home."},
	"chanterelle": {"n": "Chanterelle", "k": "forage", "p": 34, "e": 12, "icon": ["mushroom", "pumpkin"], "d": "The good kind. Check twice anyway."},
	"blackberry": {"n": "Blackberry", "k": "forage", "p": 20, "e": 12, "icon": ["berry", "tomato_purple"], "d": "Stains everything it touches."},
	"hazelnut": {"n": "Hazelnut", "k": "forage", "p": 26, "e": 10, "icon": ["nut", "crust"], "d": "You beat a squirrel to it."},
	"aster": {"n": "Aster", "k": "forage", "p": 24, "e": 0, "icon": ["flower", "cloth_plum"], "d": "Waits until everything else has finished."},
	"snowdrop": {"n": "Snowdrop", "k": "forage", "p": 28, "e": 0, "icon": ["flower", "cloth_cream"], "d": "First one through the frost."},
	"winter_root": {"n": "Winter Root", "k": "forage", "p": 30, "e": 14, "icon": ["forked", "cloth_cream"], "d": "Ugly, filling, and honest about both."},
	"honey": {"n": "Honey", "k": "animal", "p": 62, "e": 20, "icon": ["jar", "cloth_gold"], "d": "Tastes of whatever was flowering."},
	"egg": {"n": "Egg", "k": "animal", "p": 28, "e": 10, "icon": ["egg", "cloth_cream"], "d": "Brown, warm, slightly speckled."},
	"milk": {"n": "Goat's Milk", "k": "animal", "p": 64, "e": 18, "icon": ["bottle", "cloth_cream"], "d": "The goat was looking the other way."},
	# Fish
	"minnow": {"n": "Minnow", "k": "fish", "p": 14, "e": 4, "icon": ["fish", "steel"], "d": "Barely a fish, but it came back first."},
	"mud_loach": {"n": "Mud Loach", "k": "fish", "p": 20, "e": 6, "icon": ["fish", "leather"], "d": "Never left. It likes it filthy."},
	"stickleback": {"n": "Stickleback", "k": "fish", "p": 26, "e": 6, "icon": ["fish", "red"], "d": "Three spines and a bad temper."},
	"perch": {"n": "Perch", "k": "fish", "p": 42, "e": 12, "icon": ["fish", "leaf_dark"], "d": "Stripes like a deckchair."},
	"roach": {"n": "Roach", "k": "fish", "p": 36, "e": 10, "icon": ["fish", "cloth_cream"], "d": "An unfortunate name for a nice fish."},
	"trout": {"n": "Brown Trout", "k": "fish", "p": 68, "e": 16, "icon": ["fish", "crust"], "d": "Only stays where the water is clean."},
	"bream": {"n": "Bream", "k": "fish", "p": 58, "e": 14, "icon": ["fish", "brass"], "d": "Flat, slow, and as wide as a dinner plate."},
	"eel": {"n": "Eel", "k": "fish", "p": 88, "e": 18, "icon": ["eel", "iron"], "d": "Swam here from an ocean you have never seen."},
	"grayling": {"n": "Grayling", "k": "fish", "p": 96, "e": 18, "icon": ["fish", "cloth_plum"], "d": "Smells of thyme. Truly."},
	"pike": {"n": "Pike", "k": "fish", "p": 130, "e": 22, "icon": ["fish", "moss"], "d": "Looks at you as if you owe it money."},
	"salmon": {"n": "Salmon", "k": "fish", "p": 160, "e": 26, "icon": ["fish", "petal_pink"], "d": "It remembered the way home."},
	"ghost_carp": {"n": "Ghost Carp", "k": "fish", "p": 420, "e": 40, "icon": ["fish", "moon_on"], "d": "The fisher swore it was real. The fisher was right."},
	# Finds for the museum
	"cassette": {"n": "Cassette Tape", "k": "find", "p": 30, "icon": ["tape", "orange"], "d": "Side A says: driving songs, do not lend to Martin."},
	"paper_map": {"n": "Paper Map", "k": "find", "p": 28, "icon": ["paper", "cloth_green"], "d": "Folded wrong by everyone who ever owned it."},
	"film_camera": {"n": "Film Camera", "k": "find", "p": 50, "icon": ["camera", "iron"], "d": "Three pictures left on the roll."},
	"dial_phone": {"n": "Dial Telephone", "k": "find", "p": 42, "icon": ["phone", "red"], "d": "You could slam it down when you were cross."},
	"house_key": {"n": "House Key", "k": "find", "p": 30, "icon": ["key", "brass"], "d": "Opened one door, and somebody always knew which."},
	"wristwatch": {"n": "Wind-up Watch", "k": "find", "p": 45, "icon": ["dial", "brass"], "d": "Engraved: for forty years of being late."},
	"chess_knight": {"n": "Chess Knight", "k": "find", "p": 45, "icon": ["knight", "wood_dark"], "d": "Chewed by a dog, or a child."},
	"school_bell": {"n": "School Bell", "k": "find", "p": 55, "icon": ["bell", "brass"], "d": "Rings a clear, bossy note."},
	"typewriter": {"n": "Typewriter", "k": "find", "p": 70, "icon": ["typewriter", "teal"], "d": "The letter E is worn smooth."},
	"record": {"n": "Vinyl Record", "k": "find", "p": 38, "icon": ["disc", "black"], "d": "Scratched in exactly the best part."},
	"library_card": {"n": "Library Card", "k": "find", "p": 35, "icon": ["paper", "cream"], "d": "Eleven books overdue."},
	"teacup": {"n": "Chipped Teacup", "k": "find", "p": 30, "icon": ["cup", "cloth_cream"], "d": "Someone glued the handle back on, twice."},
	"bike_bell": {"n": "Bicycle Bell", "k": "find", "p": 35, "icon": ["bell", "steel"], "d": "Still works. Of course you rang it."},
	"recipe_card": {"n": "Handwritten Recipe", "k": "find", "p": 60, "icon": ["paper", "cloth_gold"], "d": "Apple pie. The last line says: do not tell your uncle about the lemon."},
	# Food
	"toast": {"n": "Garlic Toast", "k": "food", "p": 48, "e": 40, "icon": ["bread", "crust"], "d": "Keeps everyone at a respectful distance."},
	"loaf": {"n": "Country Loaf", "k": "food", "p": 70, "e": 45, "icon": ["bread", "crust"], "d": "The crust argues back."},
	"salad": {"n": "Hedge Salad", "k": "food", "p": 60, "e": 45, "icon": ["bowl", "leaf"], "d": "You found most of it on the way here."},
	"soup": {"n": "Tomato Soup", "k": "food", "p": 95, "e": 60, "icon": ["bowl", "tomato"], "d": "Fixes a bad morning."},
	"fish_pie": {"n": "Fish Pie", "k": "food", "p": 190, "e": 85, "icon": ["pie", "crust"], "d": "Ask no questions about which fish."},
	"omelette": {"n": "Mushroom Omelette", "k": "food", "p": 130, "e": 70, "icon": ["pie", "yellow"], "d": "Folded on the second attempt."},
	"mash": {"n": "Blue Mash", "k": "food", "p": 210, "e": 90, "icon": ["bowl", "potato"], "d": "Alarming to look at. Excellent to eat."},
	"popcorn": {"n": "Ember Popcorn", "k": "food", "p": 160, "e": 55, "icon": ["bowl", "pumpkin"], "d": "Popped in every colour it grew in."},
	"apple_pie": {"n": "Sour Apple Pie", "k": "food", "p": 260, "e": 110, "icon": ["pie", "crust"], "d": "There is a little lemon in it. You are not supposed to say."},
	"pumpkin_stew": {"n": "Harvest Stew", "k": "food", "p": 420, "e": 140, "icon": ["bowl", "pumpkin"], "d": "Feeds the whole square, or you for a week."},
	"goat_cheese": {"n": "Goat's Cheese", "k": "food", "p": 150, "e": 50, "icon": ["wedge", "cloth_cream"], "d": "Sharp. Possibly smug."},
	"moon_sorbet": {"n": "Moon Sorbet", "k": "food", "p": 620, "e": 160, "icon": ["bowl", "moon_on"], "d": "Glows gently on the way down."},
	"jam": {"n": "Jam", "k": "food", "p": 90, "e": 35, "icon": ["jar", "tomato"], "d": "Summer, with a lid on."},
	# Placeables
	"chest": {"n": "Wooden Chest", "k": "place", "p": 20, "icon": ["crate", "wood"], "d": "Holds what your bag will not."},
	"sprinkler": {"n": "Wind-up Sprinkler", "k": "place", "p": 70, "icon": ["model", "sprinkler"], "d": "Wind it each morning and it waters the eight tiles around it."},
	"composter": {"n": "Barrel Composter", "k": "place", "p": 60, "icon": ["model", "composter"], "d": "Feed it five fibre, turn the crank, come back tomorrow for compost."},
	"jam_pot": {"n": "Jam Pot", "k": "place", "p": 80, "icon": ["model", "jam_pot"], "d": "Put one crop or berry in. Two days later, jam."},
	"beehive": {"n": "Server Rack Beehive", "k": "place", "p": 110, "icon": ["model", "beehive"], "d": "Honey every four days, except in winter."},
	"cold_frame": {"n": "Fridge Cold Frame", "k": "place", "p": 120, "icon": ["model", "cold_frame"], "d": "Crops within one tile ignore the season."},
	"lamp": {"n": "Signal Lamp", "k": "place", "p": 50, "icon": ["model", "lamp"], "d": "Amber light for evening work."},
	"path": {"n": "Stone Path", "k": "place", "p": 2, "icon": ["slab", "stone"], "d": "Weeds cannot grow through it."},
	"fence": {"n": "Fence Post", "k": "place", "p": 3, "icon": ["log", "wood_dark"], "d": "Keeps nothing in, looks nice."},
	"apple_sapling": {"n": "Apple Cutting", "k": "seed", "p": 60, "icon": ["sprout", "apple"], "d": "Plant it anywhere on tilled soil. Ten days to the first apples."},
	# Keys and story things
	"photo": {"n": "Old Photograph", "k": "key", "p": 0, "icon": ["paper", "leaf_gold"], "d": "A farm, a red tractor, and someone waving. On the back: come when you can."},
	"archive_drive": {"n": "Archive Drive", "k": "key", "p": 0, "icon": ["battery", "blue"], "d": "Labelled by hand: everything we meant to remember."},
	"old_packet": {"n": "Faded Seed Packet", "k": "key", "p": 0, "icon": ["paper", "orange"], "d": "The picture shows a carrot with legs."},
}

## days to ripen, regrow days (0 = once), seasons it grows in, shop price of the fruit (0 = not sold)
const CROPS := {
	"tomato": {"days": 5, "regrow": 3, "seasons": [0, 1], "buy": 20, "look": "vine"},
	"cabbage": {"days": 4, "regrow": 0, "seasons": [0], "buy": 22, "look": "head"},
	"carrot": {"days": 4, "regrow": 0, "seasons": [0, 2], "buy": 18, "look": "root"},
	"potato": {"days": 5, "regrow": 0, "seasons": [0, 1], "buy": 26, "look": "bush"},
	"strawberry": {"days": 6, "regrow": 2, "seasons": [0], "buy": 48, "look": "low"},
	"corn": {"days": 7, "regrow": 3, "seasons": [1, 2], "buy": 40, "look": "tall"},
	"wheat": {"days": 4, "regrow": 0, "seasons": [1, 2], "buy": 14, "look": "grass"},
	"pumpkin": {"days": 8, "regrow": 0, "seasons": [2], "buy": 60, "look": "gourd"},
	"kale": {"days": 5, "regrow": 0, "seasons": [3], "buy": 24, "look": "leafy"},
	"purple_tomato": {"days": 6, "regrow": 3, "seasons": [0, 1, 2], "buy": 0, "look": "vine", "lost": true},
	"knobbly_carrot": {"days": 4, "regrow": 0, "seasons": [0, 2, 3], "buy": 0, "look": "root", "lost": true},
	"blue_potato": {"days": 5, "regrow": 0, "seasons": [0, 1, 2], "buy": 0, "look": "bush", "lost": true},
	"ember_corn": {"days": 7, "regrow": 3, "seasons": [1, 2], "buy": 0, "look": "tall", "lost": true},
	"striped_pumpkin": {"days": 8, "regrow": 0, "seasons": [2], "buy": 0, "look": "gourd", "lost": true},
	"snow_cabbage": {"days": 5, "regrow": 0, "seasons": [3, 0], "buy": 0, "look": "head", "lost": true},
	"sour_apple": {"days": 10, "regrow": 4, "seasons": [0, 1, 2, 3], "buy": 0, "look": "tree", "lost": true},
	"giant_sunflower": {"days": 7, "regrow": 0, "seasons": [1, 2], "buy": 0, "look": "sun", "lost": true},
	"moon_melon": {"days": 9, "regrow": 0, "seasons": [1, 2], "buy": 0, "look": "gourd", "lost": true},
}

## Two different crops crossed at the seedling table. Keys are sorted "a+b".
const CROSSES := {
	"cabbage+tomato": "purple_tomato",
	"corn+tomato": "ember_corn",
	"potato+purple_tomato": "blue_potato",
	"corn+pumpkin": "striped_pumpkin",
	"cabbage+kale": "snow_cabbage",
}

## min river health, seasons, difficulty 1 to 10, weight
const FISH := {
	"mud_loach": {"health": 0, "seasons": [0, 1, 2, 3], "hard": 1, "w": 4},
	"minnow": {"health": 10, "seasons": [0, 1, 2, 3], "hard": 1, "w": 8},
	"stickleback": {"health": 15, "seasons": [0, 1], "hard": 2, "w": 7},
	"roach": {"health": 25, "seasons": [0, 1, 2, 3], "hard": 3, "w": 7},
	"perch": {"health": 30, "seasons": [1, 2], "hard": 4, "w": 6},
	"bream": {"health": 40, "seasons": [1, 2, 3], "hard": 4, "w": 5},
	"trout": {"health": 50, "seasons": [0, 1, 2], "hard": 5, "w": 5},
	"eel": {"health": 55, "seasons": [1, 2], "hard": 6, "w": 3, "night": true},
	"grayling": {"health": 65, "seasons": [3, 0], "hard": 6, "w": 4},
	"pike": {"health": 75, "seasons": [2, 3], "hard": 8, "w": 2},
	"salmon": {"health": 85, "seasons": [2], "hard": 8, "w": 3},
	"ghost_carp": {"health": 100, "seasons": [0, 1, 2, 3], "hard": 10, "w": 1, "night": true},
}

const FORAGE := [
	["dandelion", "wild_garlic", "bluebell"],
	["wild_rose", "raspberry", "dandelion"],
	["blackberry", "chanterelle", "hazelnut", "aster"],
	["snowdrop", "winter_root"],
]

## what you need, and which lesson or skill unlocks it
const CRAFT := [
	{"id": "path", "n": 4, "need": {"stone": 2}, "from": "start"},
	{"id": "fence", "n": 2, "need": {"wood": 2}, "from": "start"},
	{"id": "chest", "n": 1, "need": {"wood": 20}, "from": "start"},
	{"id": "composter", "n": 1, "need": {"wood": 12, "gear": 1, "steel_scrap": 3}, "from": "lesson_soil"},
	{"id": "sprinkler", "n": 1, "need": {"timer": 1, "copper_scrap": 6, "spring": 1}, "from": "lesson_salvage"},
	{"id": "lamp", "n": 1, "need": {"wood": 8, "wire": 2, "battery": 1}, "from": "lesson_salvage"},
	{"id": "jam_pot", "n": 1, "need": {"glass": 2, "copper_scrap": 4, "wood": 6}, "from": "farming_3"},
	{"id": "cold_frame", "n": 1, "need": {"glass": 4, "wood": 20, "spring": 2}, "from": "farming_5"},
	{"id": "beehive", "n": 1, "need": {"fan": 1, "steel_scrap": 8, "wood": 10}, "from": "foraging_4"},
]

const COOK := [
	{"id": "toast", "need": {"wheat": 1, "wild_garlic": 1}, "from": "start"},
	{"id": "salad", "need": {"cabbage": 1, "dandelion": 2}, "from": "start"},
	{"id": "soup", "need": {"tomato": 3}, "from": "start"},
	{"id": "loaf", "need": {"wheat": 3}, "from": "baker_2"},
	{"id": "omelette", "need": {"egg": 2, "chanterelle": 1}, "from": "gardener_2"},
	{"id": "fish_pie", "need": {"roach": 1, "potato": 2, "milk": 1}, "from": "fisher_2"},
	{"id": "goat_cheese", "need": {"milk": 2}, "from": "shopkeeper_2"},
	{"id": "popcorn", "need": {"ember_corn": 1}, "from": "librarian_2"},
	{"id": "mash", "need": {"blue_potato": 1, "milk": 1}, "from": "smith_2"},
	{"id": "apple_pie", "need": {"sour_apple": 3, "wheat": 2}, "from": "baker_5"},
	{"id": "pumpkin_stew", "need": {"striped_pumpkin": 1, "carrot": 2, "potato": 1}, "from": "cook_2"},
	{"id": "moon_sorbet", "need": {"moon_melon": 1, "honey": 1}, "from": "cook_5"},
]

const TOOLS := {
	"sickle": {"n": "Sickle", "d": "Clears weeds, ivy and tall grass."},
	"hoe": {"n": "Hoe", "d": "Turns soil, and digs where the ground looks lumpy."},
	"can": {"n": "Drone Watering Can", "d": "Waters tilled soil. Refill it at any water."},
	"axe": {"n": "Axe", "d": "Fells trees and splits stumps."},
	"pick": {"n": "Pick", "d": "Breaks rocks, crates and scrap heaps. Also untills soil."},
	"rod": {"n": "Fishing Rod", "d": "Cast into the river. Junk comes up before fish do."},
}
const TOOL_TIERS := ["Worn", "Copper", "Steel", "Gold"]
const TOOL_COST := [
	{},
	{"coins": 250, "copper_bar": 3},
	{"coins": 700, "steel_bar": 3},
	{"coins": 1600, "gold_bar": 3},
]

## Village rebuilds. Each one brings a person home.
const REBUILDS := {
	"bakery": {"n": "The Bakery", "who": "baker", "coins": 150, "need": {"wood": 20, "stone": 10}, "quest": "cold_oven"},
	"workshop": {"n": "The Workshop", "who": "carpenter", "coins": 300, "need": {"wood": 40, "gear": 2}, "quest": "right_angles"},
	"forge": {"n": "The Forge", "who": "smith", "coins": 400, "need": {"stone": 40, "copper_scrap": 10}, "quest": "quiet_hammer"},
	"kitchen": {"n": "The Kitchen", "who": "cook", "coins": 600, "need": {"wood": 30, "stone": 20, "glass": 2}, "quest": "long_table"},
	"boathouse": {"n": "The Boathouse", "who": "fisher", "coins": 500, "need": {"wood": 50, "fibre": 20}, "quest": "dead_river"},
	"garden": {"n": "The Garden House", "who": "gardener", "coins": 600, "need": {"glass": 4, "wood": 20, "compost": 4}, "quest": "bees"},
	"library": {"n": "The Library", "who": "librarian", "coins": 900, "need": {"wood": 50, "steel_bar": 2, "archive_drive": 1}, "quest": "archive"},
	"market": {"n": "The Market", "who": "shopkeeper", "coins": 1500, "need": {"wood": 40, "steel_bar": 3, "jam": 2}, "quest": "human_hands"},
}

## Things the carpenter and smith can build for the farm.
const PROJECTS := {
	"coop": {"n": "Coop and Goat Shed", "by": "carpenter", "coins": 500, "need": {"wood": 50, "stone": 20}, "d": "Room for four hens and two goats."},
	"home": {"n": "A Proper Kitchen", "by": "carpenter", "coins": 800, "need": {"wood": 60, "steel_bar": 1}, "d": "Cook at home, and sleep a little better."},
	"bag": {"n": "Bigger Rucksack", "by": "carpenter", "coins": 400, "need": {"fibre": 30, "wood": 5}, "d": "Ten more pockets."},
	"tractor": {"n": "Little Tractor", "by": "smith", "coins": 1800, "need": {"gear": 6, "steel_bar": 4, "battery": 2}, "d": "Ploughs as you steer. It stops when you get off."},
}
const ANIMALS := {
	"hen": {"n": "Hen", "coins": 220, "max": 4, "gives": "egg", "every": 1},
	"goat": {"n": "Goat", "coins": 700, "max": 2, "gives": "milk", "every": 2},
}

const SKILLS := {
	"farming": "Farming", "foraging": "Foraging", "salvage": "Salvage", "fishing": "Fishing", "exploring": "Exploring",
}
const SKILL_XP := [0, 40, 100, 190, 310, 470, 680, 950, 1300, 1750, 2300]

const QUALITY := ["", "Good", "Fine", "Splendid"]
const QUALITY_MULT := [1.0, 1.25, 1.5, 2.0]

const FLOWERS := ["dandelion", "bluebell", "wild_rose", "aster", "snowdrop", "giant_sunflower"]
const RIVER_JUNK := ["bottle", "wet_board", "boot", "robot_arm"]
const FINDS := ["cassette", "paper_map", "film_camera", "dial_phone", "house_key", "wristwatch", "chess_knight", "school_bell", "typewriter", "record", "library_card", "teacup", "bike_bell", "recipe_card"]


static func lost() -> Array:
	return CROPS.keys().filter(func(c: String) -> bool: return CROPS[c].get("lost", false))


static func seed_of(crop: String) -> String:
	return "apple_sapling" if crop == "sour_apple" else "seed_" + crop


static func crop_of(seed_id: String) -> String:
	return "sour_apple" if seed_id == "apple_sapling" else seed_id.trim_prefix("seed_")


## Item record for any id, including generated seeds and tools.
static func item(id: String) -> Dictionary:
	if ITEMS.has(id):
		return ITEMS[id]
	if id.begins_with("seed_"):
		var c := crop_of(id)
		var names: Array = CROPS[c].seasons.map(func(s: int) -> String: return SEASONS[s].to_lower())
		return {"n": ITEMS[c].n + " Seeds", "k": "seed", "p": maxi(1, int(ITEMS[c].p * 0.04)), "icon": ["packet", ITEMS[c].icon[1]],
			"d": "Ripe in %d days. Grows in %s." % [CROPS[c].days, " and ".join(names) if names.size() < 3 else ", ".join(names)]}
	if TOOLS.has(id):
		return {"n": TOOLS[id].n, "k": "tool", "p": 0, "icon": ["tool", id], "d": TOOLS[id].d}
	push_error("Unknown item: %s" % id)
	return {"n": id, "k": "junk", "p": 0, "icon": ["rock", "stone"], "d": ""}


static func name_of(id: String) -> String:
	return item(id).n


static func cross(a: String, b: String) -> String:
	var k := [a, b]
	k.sort()
	return CROSSES.get("+".join(k), "")
