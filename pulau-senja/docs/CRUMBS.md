# Crumbs
For whoever works on this next. **New here? Read `CONTINUE-HERE.md` first.** Newest on top. Keep it honest: what was not checked is said to be not checked.

## The five things that went wrong before, so that they do not happen again
1. **The preview was not carried over.** The owner approved a preview (people, light, zoom, grass). The game was then built on the old pictures. Before saying "done", put the game beside the approved picture.
2. **Real-life sizes are too small.** A hen in its real size cannot be seen. Use the table below.
3. **The light spoils small drawings.** The light engine makes its own hills and valleys from every picture. Small things have their light drawn in, and turn brown. They need `body = 1` (see "Light").
4. **A picture alone says nothing.** Always look at it beside a person, three in a row, and in the running game. The sunflower stem was fine alone and a ladder in a row.
5. **Say it when something is left out.** The owner asked for raylib, the preview used it, the game does not. That was only said later.


## 3 January 2027: the bag, the machines, every room
- **Every one of the 752 bag pictures is new**, 26 x 26 dots. Modules in `tools/art/hand/`: `harvest packets pantry stuff kit arms larder gifts dishes feast catch small relics wear made machbag furnbag`; each has a dict `ALL`. `pack_hand.py` packs them as `i/NAME`.
- **Two traps found:** the 51 fish and the eight pieces of the home kit had new pictures, but the game went on showing the old ones (keys `i/NAME_s`, and `it.fix` in `icon()`). After drawing something, look at it IN THE GAME. Both are mended, the old sheet `fish.png` is gone.
- **`bigfish.py`: the fish on the catch card** are the bag drawings at twice the fineness (`i/NAME_l`, 52 x 52), made by the same code. `bigFish(id)` picks them. Used by the catch card, the item page and the leap out of the water.
- **All 36 machines and helpers** (`machines1.py` to `machines5.py`, `station.py`): idle, at work (moving parts), finished; what glows at night is its own picture (`m/NAME*`). Smoke: `BREATH` in `10y-two-look.js`. The drone station and its drone are new and larger.
- **All rooms.** Furniture: `indoors seats beds tables shelves stoves tall store2 wallart`; wall patterns: `roomwalls`; the six shops: `shopkit`; the sea hole in Elder Marlin's floor: `hole`. Packed by **`pack_rooms.py`** (7 seconds) into one sheet, `handr.png`. Keys: `x/` furniture that takes any wood and cloth colour (the dots are stored as steps of a ramp, `HAND9` and `handOf` in `10z-two-rooms.js`), `r/` shop pieces with their own colours, `*` what shines.
- **Lamps inside** are softer: 2-dot cells, nine steps, woven edges (`10j-light.js`). By day rooms are calmer, so white things are not burnt out. Outside at night too, seen in all four seasons. A lamp no longer blocks its own light (`carries`): that drew a straight line across the path.
- **`tools/look/hidden.js [least percent] [room]`** says which furniture is hidden behind other furniture. Six rooms were laid out better because of it.
- Sheets: `docs/art/bag1.png`, `bag2.png`, `machines.png`, `rooms.png`.
- **Not checked:** the big test has not run since the houses. The drone in flight, furniture set down by the player, most bag pictures in the real bag. Still old: rugs, mats, floors, people, wild animals, monsters, menus. `docs/REVIEW.tsv` is honest about each one.
- Next: these checks, then the big test, then people.

## 2 January 2027, night: every house, whole, broken and half built
- **All 34 houses and farm buildings are drawn anew and stand in the game**, each with its own shape and its own little story. The brushes are in `tools/art/hand/house.py`, the houses in `farmhouses.py`, `village.py`, `village2.py`, `village3.py`, `village4.py`, `waterside.py`, `wildhouses.py`, `barns.py`. The table of all of them (where the left wall is, where the foot is, chimney, lamps) is `homes.py`. A house is added there and nowhere else.
- **Seasons:** `house.year(f, 2)` autumn, `year(f, 3)` winter: the same drawing, but roofs carry snow, icicles hang, creepers lose their leaves. Keys `b/NAME_2`, `b/NAME_3`. No snow on the beach. **Night:** `house.night(f)` keeps only what shines (`b/NAME*`).
- **Broken, half done:** `house.state(f, 1)` takes the same drawing after the great wind (holes in the roof with beams behind, boards over windows, sign on one chain, weeds, empty shelves, cold oven), `state(f, 2)` while people repair it (new battens, bamboo poles, ladder, tiles in stacks), `state(f, 3)` whole with poles. So a ruin is always the ruin of exactly this house. What is only there when somebody lives in it goes through `goods(...)` or `whole()`.
- **`ruins.py`:** what is left of the four old farm buildings, and `frame()`, a new building while it is only wood. It reads the walls and roofs of the finished house, so the posts stand where the walls will be.
- Keys: village `!0` broken, `!1` being repaired. Farm `!0` old remains, `!1` wood, `!2` half a roof, `!3` with poles.
- **Map:** the steel cabin moved one tile to the right (x 21), because the new farmhouse is wider. The lamp of the farm stands at 11,14.
- **Things on planks and steel have a clean foot:** `p/NAMEb` is the same thing without grass (`DECK` in `pack_hand.py`). `onDeck` in `10y-two-look.js` picks it.
- **Shadows on the ground have a ragged edge now** (`comp` in `10j-light.js`). The flat ridge of a house threw a shadow with a ruler-straight edge on the snow.
- The earth of the old farm lots was cut off straight at its border. Mended in `14z-two-sites.js`.
- The sheets are cut into pieces not higher than 4000 dots, for old phones. `builds.png` and `broken.png` are gone, nobody used them any more. The game is 3 MB smaller.
- Sheets: `docs/art/houses.png`, `houses-year.png`, `houses-broken.png`.
- **Not checked:** the big test has not run since the trees. Poles in front of a grown building (`!3`) were only seen at the farmhouse and the coop. In the game not yet seen: smith, museum, hall up close, Talia, the inventor, Kai, the cats, the jungle hut, the first cabin; autumn at night. `docs/REVIEW.tsv` says for each one what was really looked at. Tick there only what you have seen yourself.
- Next: bag icons, one group at a time. Then rooms, people, wild animals, monsters, machines.

## 2 January 2027, evening: all the trees
- **Every tree in the game is drawn anew, one by one.** `tools/art/hand/tree.py`: the great rain tree on the square (swing, owl in its hole in winter, moss, stone ring) and the brushes for all trees. **`woods.py`**: 24 wild trees: kapok, strangler fig, breadfruit, orchid tree, evergreen, liana tree, beach almond, paperbark, tamarind, willow, jacaranda, flame tree, fir, blue spruce, old pine, three palms, three banana plants (leaves, bud, bunch), three mangroves. **`orchard.py`**: the eight fruit trees of the farm, their flowers and fruit, and five steps of growing up (`young(name, step)`), also for the wild sapling.
- **Connected in `src/14z-two-woods.js`**: `TREEFOLK` says which tree each number of a kind is; `standTree(key)` puts a picture's foot where the tree code wants it; `ORCHARD` lays what hangs (`p/NAME_f` fruit, `p/NAME_b` flowers) over the tree of the season. The old machines that thinned and recoloured trees are not used for these any more.
- **Seasons:** `_0` spring, `_2` autumn, `_3` winter. Winter is the same plan of arms without leaves, so a tree is the same tree all year. Trees that keep their leaves get caps of snow on every cloud of leaves. No snow on the beach.
- Sheets: `docs/art/trees.png`, `trees-year.png`, `trees-year2.png`, `orchard.png`.
- The fruit trees in the list that are not in `ORCHARD` were cut from game 2 long ago. Do not draw them.

## 2 January 2027, later: festivals, the old bakery, the lost town, Granny Joy's house
- **`tools/art/hand/fest.py`**: prize booth (`booth`, `booth_2` with pumpkins, `booth_3` with snow), ice cream cart, long table, tub, singing pots, market box, towels, quilts, parcels, sheet ghosts, ballot box, the first spade, the mayor's desk. **`bread.py`**: brick oven cold and lit, bread rack, the table with three bowls, the wagon that flies. **`lost.py`**: everything under the lake, and the ferry "Gus & Son" with its bell post. **`home9.py`**: the plot with the sign HENS, the frame, stairs, loft bed with a slide, the wall where Finn is measured, rocking chair.
- **Bug found and mended: lights hung in the air beside their lamps.** A picture `p/NAME*` holds only what shines at night. When a thing was drawn anew its old `*` stayed in `map.json` and was laid over the new one (oven, umbrella lamp, jar, clock, buoys, stalls, notice board). `pack_hand.py` now throws away every old `*` of a redrawn thing. New ones are cut out of the new drawing itself: `tools/art/hand/glow.py`, class `lit(function, box, ...)`. Use that, it cannot go out of step.
- `standTwo` (festival things) goes through `ofYear`, so `_2` and `_3` pictures work there too. The flag string no longer hangs over the festival place. The trishaw stands at 55,45.
- **A door must be higher than a grown-up (76 dots).** The first frame for the house had a door of 44. Looked fine alone, wrong beside a person.
- Filmed: nap, Halloween night, snow, donkey night, market, election day, splash, ice cream, rain at night, the lost town, the bakery in the evening, the ferry day and night, plot and frame, both rooms of Granny Joy. Not filmed: mayor's desk in his room, market box, cold oven, flying wagon, the door at the top of the creek, rocking chair.
- Next: the trees (done, see above).

## 2 January 2027: the square, the harbour and the rig
- **`tools/art/hand/plaza.py`**: the sea serpent fountain, trishaw, tide pole, flag string, the big harbour boat. **`tools/art/hand/rig.py`**: salmon pen with a walk of boards, kelp line, the captain's wreck (it lies on the sand, not in water), drill tower with its hut, flame pipe, sleeping crane, big tap, and new for the bare deck: drums with tomatoes, fire hose, pipes with a cat in them, a painted compass rose.
- **The village has a heart now:** the fountain stood in no map of the second game although people talk about it. It is at 41,31 on its own round of paving (`m.square(43, 30.4, ...)`), one wish a day works. The trishaw stands at 61,31. The flag string moved to 50 to 59. Festivals, places, village and fishing in the big test pass with it.
- **They live:** `fountainRuns`, `flareBurns`, `salmonSwim` in `10y-two-look.js`, called from `10b-life.js`. The flame has four pictures (`p/flame0` to `3`), salmon swim in the pens in winter when the captain is back.
- **Light at night for single things:** a dict `NIGHT = {'boat': (function that draws only the lit parts on the same canvas, [[x, y, 0, size], ...])}` in the drawing file; `pack_hand.py` makes `p/NAME*` and the lamp points from it. Add the file to `for mod in (plaza, rig):`.
- **Paint on the ground:** `m.marks = [['deckrose', x, y]]` in a map lays the picture `p/deckrose` flat under everything.
- A picture that has its own winter (`_3`) gets no second snow from `snowLay` any more.
- **When `pack_hand.py` stops with an error the old sheet stays and the build still says PASS.** Look for the line "723 pictures".
- Lines for `ONE` go before `P = {}`, next to the plaza line.
- Next: festival and quest things (see the list in the section below), then mangrove roots, shrine pillars, machines.

## 2 January 2027, early morning: the ground, one thing at a time
Owner: "Even the bridge, jeti and all", "Even pavement, walkway too", "Remember, one by one".
- **The art style is a skill now** (owner: "make it a skill in git so if your pc dead, the next know this style and direction"): `.claude/skills/banana-creek-art/SKILL.md`. With it came `docs/art/` (finished sheets) and `tools/art/hand/look/`: `one.py` (one thing large beside a person), `family.py` (many side by side), `pairs.py` (before and after from two commits), `yard.js` (things put into the running game, any season and hour). When you learn something about drawing, write it into the skill.
- **The 35 wild finds** (`tools/art/hand/finds.py`): each has two pictures, `NAME()` how it grows or lies there (key `f/ID`) and `NAME_b()` how it looks in the bag (key `i/ID`, 26x26). Looked at on beach, mangrove, mountain, jungle, farm, at night, in snow, in the bag, over the head. Sheet: `docs/art/finds.png`.
- **New rule for small pictures: never press or stretch one.** `ownIcon(id)` gives the new picture of a thing if it has one, `iconIn(g, id, x, y, w)` puts it in the middle of a box at its own size (old pictures are still fitted to the box). Use `iconIn` wherever the game draws a thing small. What people hold comes from `thingBig` (over the head) and `thingHand`: the new picture made again in the larger dots of people. So every new `i/ID` picture shows up everywhere by itself: ground, bubble, hand, bag.
- **`tools/art/hand/market.py` and `shore.py`**: two market stalls, three parasols, notice board, well; three boats on the beach, the rowing boat, nets, buoys, sandcastle, crab pot, flag pole, stone lantern, washing line, sell box, fish table. Winter pictures: `board_3` and `well_3` (a quilt of snow on the roof: brush `blanket`), `stallt_3` (fir and berries in the pails), `pole_3`. The fruit stall, well, washing line and red crab boat are drawn but **stand nowhere in the second game yet**.
- **Bug found and mended: after you had been on the farm, every street lamp stayed dark at night.** The light engine remembers the shape of a picture the first time it is shown; the farm lamp showed the same picture without `lampy`. Now `fixCv` sets it. The lamp on the farm also keeps day and night and seasons now, and sell box, cart, hay and letter box get snow. `fixCv(id, 1)` is the picture for the bag: always the plain one.
- Single things on the map (`TWOSOLO`: board, boat, well, crab pot...) go through `ofYear` too, and the new ones get `snowLay` in winter. The stone lantern shines at night.
- Seen on the way, still old: fish cages and the seaweed line at sea, broken buildings on the farm, produce stand, barrel and bench drawn into the house front.
- **`tools/art/hand/street.py`**: what stands in the streets. Water barrel with a ladle, two barrels (one with apples), crates, full crates with corn and cabbages, hay bales, hay roll, harvest cart, wheelbarrow, bench, mailbox, street lamp, two groups of flower pots (the second: a lemon tree and a bowl of lavender). Winter has its own pictures: firewood in the cart and the barrow, no cushion on the bench, a fir, a holly and white heather in the pots, fir twigs in the lamp's basket. Brushes: `barrel`, `crate`, `vase`, `strawy`, `bale`, `wheel`, `heap` (fruit, and the gaps between are dark), `logs_end`, `white` and `topsnow` (snow that follows an outline).
- **The street lamp has two pictures**: cool glass with a candle by day (`lampd`), warm light from about six in the evening (`lamp`). Before, it burned at noon. `PROPPIC` in `10y-two-look.js`: crates and full crates, cart and wheelbarrow, pots and lemon tree take turns.
- `p/mailbox` is drawn, but nothing in the second game shows it yet (`mailSprite` has no caller). When you film a lamp, wait 1.4 seconds: it flickers for half a second when it comes on.
- **`tools/art/hand/shrub.py`**: seven bushes, the clipped hedge, three planters, a young tree with its stake, two dead trees. Before, all bushes were one body with coloured balls. Brushes: `head` lays leaves like feathers round a middle; `close` makes holes inside a plant dark and leaves the gaps at its edge open; `twigs` is a bush without leaves; `lip` is the lower edge of snow.
- **Plants have their own seasons now:** `p/NAME_0` spring, `_2` autumn, `_3` winter; `ofYear` in `10y-two-look.js` picks it, `OWNYEAR` keeps the old recolouring away from it. Use the same for other plants. A hedge is only clipped in the village and on the farm; in the wild it becomes a bush. Dead trees carry snow in winter (`snowLay`).
- `tools/art/hand/look/year.py`: a sheet that shows a plant before and through its four seasons.
- **`src/06ma-two-works.js`** is new: what people and wind made of the ground, painted with two dots per old dot into one sheet (`c.wk`) that lies under grass and snow. In it: `paintDecks` (bridge, jetty, boardwalk: boards lie across the way you walk, every board its own wood, front beam, posts), `railsOf` (a bridge has rope rails, a jetty has not; both rails are things, so people pass before and behind), `paintPaving` (stones of many sizes), `paintWays` (trodden earth), `paintSand` (ripples, wet sand, shells), `puddlesOf` / `dryPuddles` (round puddles in a dry creek, no square ones), `shoreField` + `shoreFilm` (one wave line along the whole coast, 22 moments, each tile cached).
- `tools/art/hand/works.py`: rail pieces `m/rail/0-4` and mooring posts `p/post0-2`.
- Winter: snow lies along the edges of every deck; no yellow earth or green grass on snowy boards; snow no longer sways in the wind (`10j-light.js`, gpuMask). Autumn: the grass on the boards is gold.
- A thing on a deck no longer mirrors in the water below the deck (`10j-light.js`, water): the water must begin right under its foot. Fish are only drawn where there is water.
- `GAME_FILE=/path/index.html` lets the filming tools open another build: that is how before/after sheets are made.
- Painting a map takes about 2 seconds here in pieces of at most 0.13 s (village 2.1, farm 1.9, beach 1.7).
- **`src/06mb-two-paths.js`**: the six paths you can lay (slices of wood, stone, shell, brick, crystal, road). `edgeOf(mask,x,y)` says how far inside a joined surface a dot is; one place = one 48x48 picture, kept.
- **`src/06mc-two-soil.js`**: dug soil with furrows that run on from place to place, a wet line that soaks over the border, each fertiliser its own grains, rice field with a bank and shallow water.
- **`src/06md-two-cliffs.js`**: the rock face (own stone for mountain, jungle, mangrove, and one for the rest), moss that runs down, grass that hangs over, a few vines, stones at the foot; in winter snow caps and icicles. Above it the **deep woods** (`woodsOf`: crowns of leaves from above, 384 dots, no seam, per map and season). `leafClump` draws one crown out of five leaf shapes: use it again for hedges and bushes. Crowns lean out over the meadow on all sides; `m.lean` tells the snow to leave them alone, `m.cast` is their shade on the grass.
- **`src/06me-two-floor.js`**: the jungle floor: dark earth, dead leaves, roots, twigs, moss, mushrooms. It takes the grass away where it lies (`m.litter`). Off in winter.
- **`tools/art/hand/stone.py`**: every rock. `rock(e, planes, ...)` breaks a stone into flat planes, each with its own light; edges bright on the upper left, dark on the lower right; `cracks` jump sideways; `moss`, `snow`, `tufts`, `pebs` lie on top. Grey is nearly neutral on purpose: a violet grey turns bright blue at night.
- **`tools/art/hand/timber.py`**: stumps, logs, twigs. Bark = long plates with seams that wander (`bark`, `log_`), a cut shows rings and a crack (`disc_`), thin wood is `stick` (corners, never a sausage). `tools/art/hand/frost.py`: snow drifts, leaf piles, dry grass, hips, umbels, ice hole.
- **`snowLay(c)` in `14z-two-seasons.js`**: the snow on stones and wood in winter: a cushion with its own cool line on everything that looks up; moss and grass turn dull. It is only for new drawings (`c.body === 2`). Old pictures still go through `leafTo`/`snowLeaf`, which leave a dotted line when a picture has a dark outline.
- `rockSprite` tints the small stones in the mines, but leaves moss, grass and the dark line alone.
- **`tools/art/hand/meadow.py`**: twenty wild flowers and small plants. Before, they shared one body with another ball on top. Now each has its own leaves, stem and way to open. Three rules for small flowers: (1) petals are parted by **one soft dot** (`face`, `sep`), never by a full dark line, or the flower turns grey; (2) one dark line round the whole plant (`all_round`, give it the flower's own line in `own_`); (3) leaves that must be read one by one (clover) are set dot by dot (`TRIO`). In the game `twoClump` does not stack them: each is a whole plant, shown four ways (place and turn).
- **`tools/art/hand/pond.py`**: lily pads, water lilies, reeds, arrowhead, water iris. Same rule: a line only round the whole clump, inner edges one step darker.
- **`src/06mf-two-water.js`**: all water outside. `paintDeep` paints the bed, pebbles, sunlight net, weed, the bank in layers; `waveNow` makes the waves (crests in the sea, thin lines on a creek). Three rules: (1) **the true shore is `c.wet`** (one byte a dot, made by `wetMap` in 06m), not the squares of the map. Waves (`c.bands`), shine (`10j-light.js`) and fish (`swimAt`, `roomy`) all ask it. (2) Plants that stand or float in water are in `c.lids` and are drawn again above waves and fish (`drawLids`). (3) `roundShore` in 06ma makes a low creek end in a crooked line.
- `nearest()` in 06m is long on purpose: it runs over every dot of a map. It gives the same answer as the short one and takes half the time.
- Next on this list: jungle floor, grass, water, caves, then the machines on the farm.

## 2 January 2027, before sunrise: the yard, one thing at a time
The owner said it again: **one by one**. So: draw ONE thing, look at it alone at 14 times its size beside a person and a fence, put right what is wrong, only then start the next.
- Done, all five reviews: five fences (`tools/art/hand/fence.py`: pickets, stone, hardwood, logs, cane), the gate (`yard.py`; it opens when you come near: `gateOpen`), scarecrow, stone lantern, torch, and in `farm1.py` chest, campfire, both sprinklers, beehive, shipping box. Four ferns in `wild.py`, because the old ones had a white stick through them.
- A fence without a finish is now **logs** (`st` 3). Plank = pickets, sugarcane = cane (`st` 4). Names in the picture sheet: `f/KIND.LINKS/0-1`, and `m/ID` for what stands on the farm (`m/ID/0-2` if it burns).
- `footed()` in `10y-two-look.js`: the grass at the foot of a thing takes the colour of the season, and in winter snow lies on every edge that looks up (not where a fire burns). Everything drawn as `m/` or `f/` gets this by itself.
- Carpenter's brushes for the machines are in `bits.py` (boards, straps, table tops, legs, jars). Bees fly round the hive by day (`hiveBees`), not in rain or winter.
- Order from here: jetty, bridge, pavement, paths and the other joints (asked for by name), then the machines.

## 2 January 2027, later that night: every picture of the game, five reviews each
The owner saw old fences and an old scarecrow beside the new crops, and then said: **"Dont settled until you review every assets for 5 times. One by one. Every thing in the game. Every inch of it. Even something that is combines by more than one assets. All. Even the bridge, jeti and all"** and **"Even pavement, walkway too"**.

- **The list:** `docs/REVIEW.tsv`, 1,997 lines: group, name, how it is drawn now (`old` = big dots of the first game, `mid` = the finer look, `new` = redrawn one by one), five reviews, a note. Joined things, ground, joints, weather, menus, whole places and festivals have lines of their own.
- **Make the list again** after something was added: `node build.js && node tools/review/list.js`. It keeps all marks.
- **Put a mark:** `python3 tools/review/mark.py "stands on the farm" fence,scarecrow 123n "what was wrong"`. How far we are: `python3 tools/review/mark.py`.
- **The five reviews:** 1 shape and size next to a person; 2 colour and shade; 3 line and every dot, looked at large; 4 in the game beside its neighbours, and where pieces join; 5 at night, in every season, moving.
- **A mark is a promise:** you looked at it yourself, large, and what was wrong is put right. Never mark a whole group because one picture of it was good.
- **Order:** what stands on the farm, then ground and joints (soil, path, pavement, jetty, bridge, shore, cliff), then rocks and trees, item pictures, fish, houses, rooms, people, monsters, menus, festivals.

## 2 January 2027, night: drawn by hand, one at a time

The owner: "Make sheet asset style and art and colour style matched to them. Deep learn", and then: **"I want you to act like a real artist that take its time to really work on an asset. Not like a template robot that mass produce."** So: no recolour over everything as the answer. One asset, built, looked at large, put right, then the next. Show it, then go on.

- **Where:** `tools/art/hand/`. `easel.py` (paint in few steps, leaves, shade that goes down the ramp of what it falls on) and `flesh.py` (soft bodies, legs, wool laid on tuft by tuft, hair) are the tools; every drawing has its own file. `python pack_hand.py` puts all of them into `art/two/hand.png` and map.json; it runs after `tools/art/pack.py`. Needs pillow and numpy.
- **Done:** plants pumpkin, cabbage, strawberry, potato, watermelon, wheat (two drawings each, laid out differently, same light); cow, sheep, goat, donkey (six poses: stand, blink, four steps); goat cheese, pumpkin porridge, grilled squid, wood, hardwood; the meteorite; the clinic's sign (also behind scaffold and plank).
- **What makes it work, learned from the benchmark by measuring and looking:** form first (light from the upper left, the belly two or three steps darker), 6 or 7 steps in one ramp that turn in hue (light goes yellow, shade goes violet or wine red), a dark coloured line and never black, veins and wrinkles only ONE step away from what they run over, texture where a step turns (hair, tufts), one wet light, and a shade where one part lies on another.
- **Sizes in the field:** a tile is 32 fine dots. A low plant may be 48 wide and 37 high, no more, or the row in front hides the fruit. Wheat may be 60 high. Checked in a field planted tile to tile.
- **Icons:** `icon(id)` takes `i/<id>` from art/two first (`twoRaw`), 26 dots square.
- **Learned ramps** (`tools/style/ramps.page.js`, used by `STY.pic`): numbers only, per kind, hue and light. Good for showing where a colour should go; not put over the game.
- **Then all the other animals:** hen (white, russet), duck, quail, rabbit (a real hop), peacock, monkey, silkworm, buffalo, three cats (walking, sitting, asleep), two dogs. No old animal picture is left.
- **Size:** `@size(.82)` over a drawing makes it smaller the right way: shapes shrink, lines stay one dot, eyes, beaks and feet keep their dots (`spot` in easel.py). Never scale a finished picture. Hen, duck, quail and rabbit are .8 to .82, the silkworm .66, because a hen must not reach the back of a cow.
- **Sheet and game had different colours, and it was our light, not the engine.** 10j-light.js gave a flat standing picture 94.5 % of its colour at noon and then shaded its edges a second time. Everything on the sheet `hand` now has `c.body = 2`: at noon it shows exactly the colours it was painted in (measured: the sheep 100 %, before 95 %). Evening, rain and lamps still work on it. A picture put together from others must hand on `body`.
- Town cats: `COATS` in 14z-two-tin.js gives every colour of the drawn ginger cat its partner. If a colour in `cat.py` changes, change `COATKEY` too.
- `pack_hand.py` takes about 15 seconds on four cores.
- **All 52 crops are drawn by hand now** (46 new ones; before that, about 40 of them still used the tiny pictures of the first game). One file per plant in `tools/art/hand/`, two drawings each, and `green.py` holds the brushes for plants: `lf` a leaf, `broad` a hand of a leaf, `plume` a blade, `twig`, `vine`, `orb` a fruit, `pole`, `earth`, `stamp` a small flower by dots. `Side(w, v)` mirrors the plan and keeps the light in the upper left.
- **Young plants** are in `sprout.py`: seeds, two first leaves, then a small bush, or a grass, a climber on its stake, low leaves, or silver green for the magic ones. Which crop is which: `YOUNG` in 10y-two-look.js. The sunflower has a shut bud of its own.
- **To add a crop:** write its file, add its name to `PLANTS` in pack_hand.py, run it, add the id to `CROPPIC` in 10y-two-look.js. Room in the field: about 100 dots wide, 130 high; most are 44 to 60 wide, the banana 70.
- **Looked at:** every crop ripe on a sheet, and a field planted tile to tile at noon in spring, summer and winter, and at night in autumn. **Not looked at:** the greenhouse and pots.
- **Five crops shine at night** when they are ripe: ghost pepper lantern (its card always said so), emberfruit, starfall pumpkin, moonfruit, first seed fruit. `CROPGLOW` in 10y-two-look.js. In a bed every other plant is a lamp; one that stands alone always shines (the clip showed that it did not).
- **Clip of all 52 crops:** `node tools/clips/farm.js film FOLDER crops`. They grow from day 1 to 26, one of each is picked with its name and picture, it gets dark before the strange ones, and the whole garden glows at the end. To test only a part: `FROM=6` starts at the seventh row, `TAKE=10` stops after ten. In public words do not say "drawn by hand": the drawings are written as programs, one by one.
- **Found while filming:** the pictures of the harvest in the bag and in the menus are still the old ones (the clockwork melon is a pocket watch, the emberfruit a flame). Redraw them to match the plants.
- **Tests after this, all passed:** tools, machines, nature, places, info, and the breaking tests for world, save and hands (`all.sh crops1`). Run before the night glow was added; that was only looked at. The rest of the big test was not run again.
- **Furniture that is dyed (homes, your house, the shop that sells it) has a new recipe:** `WARE9` in 10z-two-rooms.js. Nine clear steps instead of 24 soft ones: shade goes deep and wine red (cold colours violet), light goes gold. Every piece got it, in every colour range. A first try was stronger in colour and looked like a toy shop, so strength stays at that of the base colour. Walls and floors keep the old recipe on purpose: they must stay calm. The six laid shops (store, clinic, museum, cafe, smith, carpenter) have their colours painted in and are **unchanged**. Tests passed after it: furniture (both), the home stories, half of the village.
- **Not in the download yet.** The download is still `899338c`. Sheets 01 to 09 were shown to the owner in the chat; make the release once the owner has looked.
- **Next:** the harvest icons of the 52 crops; wood in the six shops (only by hand, the owner agreed to how they look); rocks, fish, houses, people.

## 2 January 2027, last: our drawings next to the benchmark, 333 pairs by job
Asked for by the owner. 17 sheets (crops, harvest, wild, fish, stones, goods, food, tools, machines, furniture, animals, monsters, houses, trees, people, faces), three pictures each: benchmark, ours now, ours in the new style. They were sent in the chat only. **They must never come into git, the game, the wiki or a page**: half of every sheet is somebody else's art.
What the sheets taught:
- The style tool had faults that only show on many drawings: fixed in `tools/style/style.page.js` (rule 6 in `COLOUR.md` is new: no fixed number of colours, what stands out stays, eyes stay dark, a line goes on round the corner).
- Ours is stronger: houses, machines, monsters, faces, fish.
- Ours is weaker and worth a redraw one day (**not asked for, ask first**): wheat in the field reads as corn cobs; the plants of pumpkin, strawberry, cabbage and potato are low in their square; sheep, goat and donkey are flat, no fur; goat cheese reads as cake; pumpkin porridge reads as a whole pumpkin; grilled squid has no plate; the clinic's sign is a pouch and reads as a shop; the meteorite reads as a plain rock; wooden furniture is pale.
- Still open: the owner's yes or no to the new colours in the game. The game, `art/` and `dist` are unchanged.

## 2 January 2027, later: the colour style is written, still a TEST
- Owner asked: study all of the benchmark one by one, come to a style, test it on ours, "this includes outline and everything". Style and numbers: `docs/COLOUR.md`. Program: `tools/style/style.page.js`.
- One example was sent (farm corner now and new, a tulip and a stone lantern step by step). The game, `art/` and `dist` are unchanged. **Waiting for the owner's yes.**
- Next: all our things next to the matching ones of the benchmark, in the chat only. Those pictures never go into git, the game or a page.

## 2 January 2027 (UTC): colour study. A test only, the game is unchanged
The owner asked to study again how the benchmark plays with colour ("their colour choice is so good"). Measured in OKLCH, things in their colours beside ours. Waiting for the owner's word on the before and after picture.
- **Light ends keep their colour.** Theirs get stronger towards the light (crops 9, 17, 18 from dark to light). Ours go pale there (10, 15, 11). This is the biggest difference.
- **Shadows are never grey.** In their crops 0 of 100 dark dots are grey, in ours 72. Theirs are dark teal, green or plum.
- **The ground is calm and bright, things are darker.** Their grass has 6 colours and varies by 6 steps of light, ours by 11. Things stand about 20 steps darker than the grass, ours hardly at all.
- **Few colours.** 8 in a crop, 7 in a thing to carry, 18 in a person. Ours: 50, 21, 30. 44 of 100 of their colours are used by more than one thing, 17 of ours.
- **Not louder.** On average their colours are as strong as ours. Ours already turn from cool shade to warm light, more than theirs. So never just turn the colour up: the owner called that a kindergarten game.
- `tools/look/grade.page.js` puts these rules over our pictures (load it after `old-farm.page.js`, then `GR.on()`). First try made the sand and the lamps too orange: brown, sand and lamp yellow now stay nearly as they were. If the owner says yes: do it once on the sheets in `art/` and on the ground colours, not while playing.

## 1 January 2027, after the festival films (UTC): a calm film of the harvest, and an old farm to film in
The owner asked for a satisfying farming clip: fifty of the same crop, no rush, on a farm that looks played for years ("That is not a very good setup" about a bare field).
- `node tools/clips/farm.js film FOLDER harvest` makes it. `ROWS=1 node tools/clips/farm.js look FOLDER harvest` shows the whole story in stills with only one row picked, in about two minutes. `look FOLDER farm` shows only the farm.
- `tools/clips/old-farm.page.js` has `oldFarm(crop, season, day, time)`: house with every upgrade, barn, coop, pond, rice store, orchard, bees, flower beds, a row of machines, paths, fence, lamps, and the drone that really waters the flowers. Use it for every picture of a farm that somebody lives in. The bare starting farm is not a good picture.
- New camera helpers in `show.page.js`: `clip.drift(x, y)` floats after the farmer, `clip.glide(zoom, seconds)` goes slowly nearer or away, `clip.count(text)` is the number at the top. Zoom .5 is near, 1.75 is far.

## 1 January 2027, late night (UTC): films of the ten festivals
The owner asked for clips of all festivals, ready for TikTok. They are made by a tool, so they can be made again after every change.
- `tools/clips/`: `rig.js` films the real game picture by picture (1080 x 1920, 30 a second, with its own music and sounds), `show.page.js` has the words and the helpers (`clip.walk`, `clip.say`, `clip.cap`, ...), `festivals.js` has one script per festival, `join.js` + `best.json` make the film with all ten, `posts.txt` has a text for every post.
- `node tools/clips/festivals.js look FOLDER ween` gives a few still pictures in a minute and a half. `node tools/clips/festivals.js film FOLDER ween` makes the film, 3 to 5 minutes. Not more than three at the same time. Look first, film then.
- The time in there is not real time. Every picture is 1/30 second of the game, however slow the computer is. The sound goes into an offline mixer with the same clock.
- The films themselves are not in git (10 to 50 MB each). The owner has them.
- Trap: a new browser session for the pictures made them half the size. `sharp()` in `rig.js` puts that right, and the log says so if it ever comes back.
- **New download** in `dist/` (zip, exe, apk) with the three repairs below. Splash Day, The Big Market and The Donkey's Night Off were tested again after them: years 1 to 5, in English, in Malay and on a phone screen, 15 runs, 0 wrong.
- Filming found three things that were wrong in the game, 41 to 43 in `tools/full/BUGS.md`: the donkey's present stood behind the lamp post, the water gun could not be seen, "the 5 Honey". All fixed.

## 1 January 2027, night (UTC): the big test is finished, new download

- Three rounds of everything: 1 on a PC in English, 2 on a PC in Malay, 3 on a phone screen held sideways with fingers. Every part passes in every round. 40 bugs found, all 40 fixed here (`tools/full/BUGS.md`).
- `bash tools/full/all.sh ROUND [jobs] [only]` repeats a whole round (about 25 minutes, log in `/tmp/banana-full/ROUND.log`, last line "end"). `node tools/full/report.js FOLDER` makes the page for the owner out of the results. How each festival and story ends is written in `tools/full/report.text.js`.
- New since part four: rubies from floor 88 and diamonds from floor 94 lie in the rocks (`dungeonRock` in `06-world.js`); in Malay a number stays in front of the name (`trBit` in `01c-lang.js`); the treat on the table is Chili Crab or Pumpkin Porridge (`TREAT` in `07g-hearts.js`); five texts no longer name things that are cut.
- Two failures in round 3 were the test and not the game: birds ate two plants in front of the drone, and the pet sat where the furniture should go.
- **Four of the bugs are in the first game too** (checked by running it): three quick presses on Sleep are three nights; 8 percent of the coins are lost when you fall asleep at home; "Benih 2 Bendi" in Malay; unknown things in a save stop the picture. Nothing was changed there. The owner is asked.
- New zip, exe, apk and wiki in `dist/`. `docs/preview/tools-and-machines.png` is from before the Vine Grapple went; the right picture is `farm-2-build-and-use.png`.
- Not checked: a real phone or PC, how it sounds, whether it is fun, one farm from the first day to the vote in one go (the tests go straight to the days that matter). Seen and left as they are: the names Kaya Spread, Kaya Toast, Nasi Ulam, Jamu, Kerambit.

## 1 January 2027, evening (UTC): the big test, part four: 134 ways to break it, every door, every counter

- `tools/full/break.js ROUND PART` tries out what could go wrong, each one for real. Parts: `bag` (20), `time` (25), `body` (15), `save` (22), `world` (17), `hands` (15, real keys, mouse, fingers in round 3), `close0` and `close1` (20, the page is really closed at the worst moment and opened with the button on the title). `ONLY=regex` runs single ones. 134 ways, all hold now.
- `places.js ROUND` opens every thing and every door of every room. `village.js ROUND a|b` does the counters, the rebuilding, the blessings, the calendar.
- What was broken and is fixed (numbers 27 to 35 in `tools/full/BUGS.md`): locked in behind a broken road; wall pictures behind counters; Marlin's map out of reach; the cheap machine every day; three nights with three presses; 8 percent lost at home; a save with unknown things in it stopped the picture; closing the game on Halloween night or on the donkey's night lost the night.
- New in the code: `tidySave(s)` in `08-state.js` throws out what the game does not know when a farm is opened. Energy may go down to -20, that is meant so.
- Still to do: rounds 2 and 3 of the groups that have only round 1, the report for the owner, a new release. The download still has the old bugs until then.

## 1 January 2027, later (UTC): the big test, part three

The owner asked for a test of everything, three rounds, with the ending of each thing. The tests are in `tools/full/`, one file per subject, the bugs are in `tools/full/BUGS.md` (26 so far, all fixed here).

- `stories.js ROUND PART` plays the long stories with the real buttons. Parts: `gus nell house dinner vote homes` (round 1 and 2 done), `bala1 bala2 bala3 bala4` (he takes you / the winter fairy / a friend with a hat / the rig and the letters), `days` (the first evening in four ways, the wind, the donkey), `land` (Thunder Tree, creek, tide, water wood, rain tree), `book` (28 chapters). `dbg.js` with `PAGES=1 CODE="..."` runs a few lines with all helpers.
- `info.js ROUND` looks at every item: can it be had, picture, page, use. Then it fills the list of 100% by hand and checks that it says 100.
- Every test writes all texts that came up into `/tmp/banana-full/texts/`. Search them for words of the first game.
- What was broken and is fixed: water wood did not exist anywhere (chapter 18 stopped the story); you could not leave the rig; the small boat at the beach was out of reach; Tobias could not be talked to; the old ending with the Great Lamp came after the credits; season films spoke about the Monsoon and showed rice in the snow; Jasmine invited you to a festival that is not here; 100% was impossible.
- Cut from the item list because nothing makes them: Palm Sugar, Coconut Cordial, Letter Box. `harmony()` does not count your own bed and lamp post any more.
- Still to do: menus and saves, 101 ways to break it (`break.js`), the special counters in the shops, rounds 2 and 3 of everything, the report for the owner, a new release. The download still has the old bugs until then.

## 1 January 2027, night (UTC): the big test, part two: furniture, festivals, people, love
- `tools/full/`: `furniture.js w|f`, `festivals.js ROUND YEAR` (all ten, five years, every booth and game to its end), `people.js ROUND p1|p2|p3|r|l1..l5` (28 people: hello, favour, both heart scenes, presents, birthday; errands and board; all five women from garland to one year married). All pass in rounds 1, 2 and 3 (festivals so far only round 1).
- Every bug found so far and what was done: `tools/full/BUGS.md` (11, all fixed).
- New rule in the code: `about(id)` in `08f-favours.js` = can the player meet this person yet. Nell before `S.two.bakers` and Bala before `S.two.bala` are not. Use it before somebody asks, writes or is asked for.
- Gus, Otto and Nell have no favour tale: their long story sets `S.favs` (end of `14z-two-marks.js`).
- Shared helpers for tests that run in the page: `tools/full/flow.page.js` (`qaFlow` plays scenes and windows by itself, `qaSleep`, `qaWalk`, `qaFace`).
- Still to come: mysteries, story chapters, rebuilding, menus and saves, 101 ways to break it, report.

## 1 January 2027, late (UTC): the big test from A to Z has begun

- The owner asked for **everything** tested one by one, three rounds, with how each thing ends, festivals over five years, furniture too, and 101 ways in which the game could break, each one tried.
- The tests live in `tools/full/`: `kit.js` is what they share, then one file for each part of the game. `node tools/full/NAME.js ROUND [part]`, after `node build.js`. Round 1 is a PC in English, round 2 a PC in Malay, round 3 a phone by touch, each with its own dice. Every thing gets one line with its ending, in `/tmp/banana-full/ROUND/NAME.json`. `SHOW=40` shows more of what went wrong, `dbg.js` runs a piece of code for looking closer.
- They press the real button (`act`), walk, fight and reel in. They do not call the function behind it. Two traps when you write one: a window that opens by itself stops the clock (`QA.calm = 1`), and fish only swim while the picture is drawn (`shoalTick`, `reelTick` by hand).
- Done so far, round 1 only: tools, machines, dishes, crafts, shops, clothes and weapons, plants and ground, animals and farm buildings, fish and bugs, monsters, bosses and the hundred floors.
- **Bugs found and fixed:** the Crab Pot took no bait, so it never caught anything (`03z-two-cut.js`). The Grafting Knife could never take a cutting, because the button picked the fruit first (`14z-two-tools.js`). Two fruit trees could be planted side by side although the game says one free tile all round (`09-game.js`). The windmill made Peanut Oil, which is not in this game, and asked for cassava, which cannot be grown (`08i-plan.js`, `14u-plan.js`).
- **Not in the download yet.**

## 1 January 2027, evening (UTC): the Vine Grapple is out

- The owner: it can go. Taken out of the craft list (`03x-two-goods.js`) and off the table with the cloth at the Big Market (`14z-two-fests.js`). Four pocket tools are left: Grafting Knife, Potting Trowel, Hornbill Whistle, Yesterday Glass. `docs/preview/tools-and-machines.png` still shows five.
- **Not in the download yet.** `dist` and the help book are from before this.
- Known: a cutting that sits on a plant that fruits only once (watermelon) stops when that plant is picked. On a tomato it works, in any season.
- **Everything on the farm as three pictures**, sent to the owner: `docs/preview/farm-1-grows-and-lives.png`, `farm-2-build-and-use.png`, `farm-3-in-your-house.png`. Made by `node tools/look/farm-list.js V1|V2|V3 folder`, straight out of the game, so make them again after every cut.
- Offered to the owner, no answer yet: thin out the house furniture (163 pieces to buy, several pairs that look and do the same).
- Asked the owner, no answer yet: should two plants be able to make a new fruit of their own? Do not build it before they say so.

## 2 January 2027, late night: the last look before the draft goes out

- **A bad one, repaired: in a field with several rows only the front row was drawn.** The others grew and could be picked, but nobody saw them. It came with the new crop pictures (`rowSprite` in `10y-two-look.js`). Every check passed, because every check asked for the front row or for the data. `plant-check` now asks for every row. Lesson: look at a field that is three deep, not at one plant.
- Corn: its coat is a quiet green now (`HUSK` in `tools/art/crops2.py`). No fireflies in the snow.
- **`node tools/look/donkey.js [folder]`** plays the whole donkey's night: Wick, seven parcels, somebody sees you, a window, your own door. It passes.
- `node tools/look/year.js 224`: two whole years, twenty festivals, no errors.
- All ten festivals looked at on a phone screen (844 x 390): everything fits.

## 2 January 2027, night: the help book is the one of this game

- **The wiki is rewritten for Banana Creek 2:** 1,036 pages, 60 maps and rooms, every item, person, tale, festival and big story, in English and Malay. The chapters are `tools/wiki/*.js`. They read the built game, so numbers and prices cannot get old. What a person has to write by hand (how to reach a goal, what happens at a festival) is in `30-stages.js`, `40-places.js`, `70-year.js` and `80-how.js`. A new story goal without a line in `GOALHOW` stops the build.
- `node tools/wiki-build.js` (2 minutes), `--words` only looks up the Malay, `--page` only packs. `MISS=file` writes every text without Malay into a file. Words that only the wiki uses are in `lang/wiki-ms.txt`.
- `node tools/look/wiki-page.js out.png 390 844 page page` takes pictures of pages, `MS=1` in Malay. `node tools/wiki-check.js` and `node tools/wiki-malay-check.js` open all of them.
- Endings of stories are hidden behind a button, so that nobody reads them by accident.
- **Mistakes in the game that the wiki found, all repaired:** a goal gave a potion that was cut; a tip told of the old tools; a quail laid a hen's egg and a peafowl gave wool, because their own goods were cut, so both are out of the shop (8 animals now, old saves keep theirs); furniture colours asked for materials that are gone; four names still came from the first game (Woven Stool, Kitchen Chair, Moon Kite, Long Bar); "Farmhouse" furniture had no Malay.
- **Drawing on phones:** the light engine wrote over the same piece of memory 100 to 170 times a frame. Phone chips stop and wait then. Every draw now gets its own stretch (`flush` in `10j-light.js`). The picture is the same. Not measured on a real phone.
- `node tools/look/heavy.js [map] [time] [weather] [season]` shows where the time of a frame goes. The game's own work is 6 to 7 ms of the 16 that a frame has. On a computer without a graphics chip the rest looks terrible; that says nothing about a phone.
- `strain-check`, `paddy-check`, `box-check` and `lang-check words` asked for things of the first game. They pass now.
- A festival is "pesta" in Malay, everywhere.

## 2 January 2027, later: the whole game in Malay

- Everything new in Banana Creek 2 now has Malay: about 3,800 lines. The files are `lang/ms/two.txt` (lines in the code), `two-items.txt` (names), `two-gaps.txt` (sentences with a gap), `two-more.txt` (spring and the stories), `two-table.txt` (the New Year table and its 187 dishes).
- One line each: English, a tab, Malay. A gap is `{0}`. **Do not write a `~` in front**, `build.js` does that.
- How people speak: "awak", "tak", "dah"; the old men say "aku", Rosie "mak cik", Granny Joy "nenek". The cat Trouble is Masalah, Minister is Menteri.
- How to find what is missing, after you add text:
  - `node tools/look/no-malay.js list.txt`: walks through all the data. Ids and name lists show up too; those are not text.
  - `MS=1 node tools/look/words.js 0 4` (then 1, 2, 3): opens every window in Malay, prints `EN` for English that is left and `WIDE` for words that do not fit.
  - `LAB_MISS=file node tools/crawl-check.js rich 0 4`: writes down every text without Malay while it presses all the buttons.
  - `node tools/lang-check.js words`, `pc`, `phone`.
- A short sentence with a gap ("Bought {0}.") is only used when the gap holds no full sentence. If a gap has to hold sentences, put a line break in the code instead; lines are translated one by one.
- New: `node tools/crawl-check.js fest:snow` goes to a festival and presses everything there. `fest:ween:1200` is the same at eight in the evening. All ten pass.
- Jasmine lost her smell when she was twelve. One ice cream line said nineteen. Fixed.
- `lang-check.js words` still prints 2 FAIL: lists of names in `03x-two-goods.js`, and furniture of the first game that is not in this one. Both are not text that anybody sees.

## 2 January 2027: the money, looked at
- **New tool `node tools/money.js [steady|casual|focused]`:** plays two years on paper with the prices out of the built game. What people do in a day is assumed, prices are real.
- What it says for a steady player, coins a day: spring 350, summer 450, autumn 590, winter 770; second year 1,100 to 2,200. Twelve of fourteen roofs stand by the last day of year one, the hall around day 144. Winter is not a hole: the mine, the ice, and what was put into jars carry it. Nothing had to change there.
- **Changed: food.** Ravi and Bonnie asked 2.2 times what a dish sells for, 400 to 1,500 coins, more than a beginner earns in a day. Now 1.6 times to take away (`mealPrice`; nobody can resell it at a profit, the best seller in the game gets 1.5), and what it is worth at Ravi's counter, once a day (`platePrice`). `cheapFirst` keeps one cheap dish on the menu every day.
- The pumpkin for 1,327 at Rosie's is the rescue for the ghost's costume out of season. It is meant to hurt. It stays.
- Light looked at in storm, mangrove, caves, and at 7, 8, 9 and 11 in the evening: fine. Summer gets dark late on purpose. The clock shows a moon from nine in the evening.

## 1 January 2027, night: new download, the full list of tools, and three repairs
- **New download** in `dist/` (zip, exe, apk): the merged machines, the drone and the short menus are in it.
- **All tools and machines as one picture:** `docs/preview/tools-and-machines.png`. 7 hand tools, 5 pocket tools, 22 machines, 8 helpers, the watering steps and the drone. The menus before and after: `docs/preview/menus-before-now.png`.
- **Repaired:** the New Farm window fell apart on phones for one version, because a new button used the class name `look`, which that window already had. The button is `.looker` now. Before you invent a class name, search `shell/style.css` and `src/` for it.
- **Repaired:** a wild plant could come up on the very square where you stand, and then you could not walk. `passes()` in `09b-powers.js` lets you out.
- **Repaired:** the skin a new farm starts with is now one of the nine in the list. Before, one press on the arrow and it was gone for good.
- Sorting a tidy bag says "Already tidy."
- **Checks that pass on the packed build:** names, buttons, app, play on PC and phone, use 0, press 0 and 2, crawl rich (all parts). On the build just before the three repairs: slots, sheets, shelf, keepers, place, make, hand, use 1 and 2, press 1, 3 and 4, crawl ruins, tap, order, rooms, drone, controls, pond-wear, move, menu-speed, monkey, mayor, tales. `ways` fails up to three lines about the night card on a slow machine, as before. `source` fails for things out of the crab pots, as before.
- **Next:** storm, caves and mangrove in the new light; money balance; the Malay that is still missing; the wiki.

## 1 January 2027, evening: the windows lost most of their words
The owner: "I feel like menus and non chat related is too texty". People still talk as before; windows do not.
- **Pictures instead of words:** `src/12b-signs.js` holds 36 small painted signs (heart, bolt, clock, seasons, lock, gift, the menu pages). `sign('clock')` gives the picture, `fact('clock', '6 days', 'Ripe in')` a picture with a number (the third word is for screen readers), `facts([...])` a row of them.
- **The pane of a thing** (`detail` in `12-ui-core.js`): name, one short line (`brief(it)`), signs with numbers, small pictures of what it is used for. The magnifying glass opens the whole sheet, where the full text still is. Shops use `shopLine(it)`.
- The menu pages are pictures now; the name of the page is in the title. Health, energy, water and the weather on the screen are pictures too.
- Long pop-up notes are cut to one short sentence. Story notes (what you see when you look at something) stayed.
- **Rule for new windows:** no sentence that explains the window. A picture, a number, a label of one to three words. If a thing needs more, it goes on the sheet or in a folded "Hint".
- `node tools/look/words.js [part parts]` counts: words in long sentences over all windows went from about 1,600 to about 560. What is left: item jokes, achievements, the folded "Look closer" of broken houses.
- 220 short Malay lines for all of this are in `lang/ms/game.txt`.

## 1 January 2027, later: fewer machines, one fertilizer, one bomb, and the drone

The owner said: "Yes, do the merges then build the drone". Both are in the game and tested. The download is packed again after this.

**Merged: 32 machines are 22 now.** `MERGED`, `WAYS` and `SAMEAS` at the end of `src/03x-two-goods.js` say everything.

| Machine | does also what this one did |
|---|---|
| Furnace | Charcoal Kiln, Alloy Crucible |
| Mill | Stone Crusher, Pigment Mortar |
| Woodwork Bench | Sawmill Bench (its id is still `sawmill_bench`), Cabinet Bench |
| Oven | Roaster |
| Press | Sugar Boiler |
| Ferment Barrel | Bean Vat |
| Apothecary Table | Essence Still |
| Tailor's Table | Dye Table |

- Nothing that the old ones made is lost. A recipe of an old machine has `c.way` and opens at the level at which the old one could be built (`wayShut(way)` in `09-game.js`). The machine window groups by it and shows closed groups as one row of pictures.
- Gone: Great Sprinkler, Cloud Jar, Moisture Moss, Forest Antidote, Rich Fertilizer (now one Fertilizer, chance +25%), Ember Bomb (now one Bomb, circle of 3).
- Jamu is made of 2 Pegaga and 1 Ginger. Soybeans in the barrel become tofu, soy sauce is a recipe of its own. The Season Dome wants an Emberfruit.
- **Old saves:** `src/14z-two-merge.js` changes what stands on the farm, lies in chests and in the bag. A Cloud Jar comes back as Candy Cloud, by letter.

**The drone** (`src/14z-two-station.js`, art `tools/art/drone.py`, check `tools/drone-check.js`):
- The Drone Station is a thing that you place, outdoors or in the greenhouse. Farming level 10: 1 Golem Motor, 4 Steel Bar, 2 Circuit, 1 Aquamarine, 1 Candy Cloud. Old Cog writes a letter at level 10, with seeds of Candy Cloud from Ada.
- On the object: `water` (600 plants at most, one drop of the can is three plants), `fert` (60 of one kind), `fuel` (days, a Storm Cell is 14, only days that it flew count), `flew`, `st` (the picture of the tank).
- From ten past six it flies to the nearest dry plant, and so on. Only planted soil. It feeds what has no fertilizer yet. In the rain it stays in. While you are somewhere else it does one plant a minute, and what is left is done in the night. Out of water or power: it goes home, and a bubble over the station shows what it wants. Out of fertilizer: it goes on with water only, and the bubble shows the bag.
- The owner looked at it twice: the fans have to look as if they spin, "just make a round one" (`droneFan`, a round blur with streaks; leaves only when it rests), and station and drone had to be bigger. The station takes two tiles now (`wide: 2`). Picture: `docs/preview/drone.png`.
- With a can in the hand a tap pours. Otherwise a window opens with three bars.
- The row is now: can (1, 3, 6, 12, 25 squares), Simple Sprinkler (4), Good Sprinkler (8), drone (everything).

**Tests changed because of this:** hand, spots, powers-play. `powers-play` still fails for Golden hat and Fisher hat: both hats have other powers in this game, and the test asks for the old ones. `source-check` fails for the same 20 things as before (crab pots, letters, finds of the festivals: the test does not know these ways yet).

**For the owner to look at:** the numbers of the drone, its look, the sound (the bees of the hive), the recipe.


## 1 January 2027, night: no tool ever breaks, and the watering plan

**Done: tools never break.** The owner's wish: "I don't want it to be able to be broken." Copper and iron axe, pickaxe and hoe used to break after 200 and 400 uses. The whole rule is out of `src/09-game.js`, `12-ui-core.js` (the health bar), `13-screens.js` (the Tools tab on the Craft page, where a broken one was made again), `13c-sheets.js`, the tool texts and the Malay. A tool is now only upgraded, with Mei Lin's lessons or her forge. An old save keeps its tools. Checked by `tools/pond-wear-check.js`. The first game (the testers') still has the old rule: do not touch it.

**Fixed: treasure maps.** A Sailor's Map could point to a place that is not in this game (the old city, the islands) and nothing happened when it was used. `startHunt` in `src/09-game.js` now only names places that exist. 300 maps drawn without an error.

**The download on this branch is from before these two changes.**

**The engine is decided.** Owner: finish on ours first, "and then later on we try to move it and see how will it go". So: no move before the game is finished.

(The two plans that stood here, the drone and the merges, are built: see above.)

**How watering worked before the drone:**
- Can: Old 1 square (holds 40), Copper 3 (55), Iron 6 (75, rain fills it), Gold 12 (95, also fruit trees), Starmetal 25 (120, moonlight after dark).
- Sprinkler, every morning: Simple 4 (Farming 2), Good 8 (Farming 6), Great 24 (Farming 9).
- Whole field: Rain Totem (rain tomorrow, Foraging 10), Cloud Jar (three times, Farming 7).
- Helps: Moisture Moss, the book A Year of Rice, a partner on some mornings.
- A battery exists already: the Storm Cell (from a Storm Mast or a Parts Bench). One runs the Golem Farmhand for fourteen days.

## 1 January 2027, later that night: fishing works differently now, and all 51 fish have new pictures
**Fishing** (`src/03y-two-fish.js` = the lists, `src/14z-two-fishing.js` = the rules, `src/14o-fish-ring.js` = the ring):
- The shadows in the water are the real fish (`shoal`). Their shape and length tell you what it is. Some leap. They keep to the bank or to the deep, leave when their hour is over, and flee when the float falls on their head. The old `pondFish` are gone wherever there is real water.
- **On the hook:** tap the rod again in the bar (or key B), or use the buttons in the bag. `S.two.hook`: undefined = first bait in the bag, '' = plain hook, or an item id. Bugs, small fish, grain and fruit all work now, so bugs have a use. The right food brings a fish from 92 dots away, the wrong one sends it away. The bait is gone at the bite, not at the throw.
- **Every kind fights in its own way** (`fightMove`): dart, run, spin, sulk, puff, ink, heavy, jolt, echo. Words for the player: `FIGHTS`.
- Every catch is measured. The longest of each kind is in `S.two.long` and stands on the catch card and on the item page, with its home, its food and its fight.
- Captain Bala names one fish a day in his shop (`fishDay`, `balaSlate`). It bites five times as often that day.
- Fixed: a Crab Pot at the beach only ever gave rubbish. Each water has its own list now (`TRAPIN`).
- New check: `node tools/fishing-check.js` (bait, all fights won by a slow hand, lengths, pots, Bala). A clumsy hand with the first rod loses the mahseer, barracuda, oarfish, mirror carp and the big old ones. That is meant so: better rod, better skill.

**Fish pictures: all 51 are drawn again and in the game.** The owner saw 12 (`docs/preview/fish-redraw.png`) and said "I like it". Sheet of all: `docs/preview/all-fish.png`.
- Drawn by `tools/art/fishes.py` (runs all; `python fishes.py koi` for one). Kit: `fish.py`. Fish with fins: `fish1.py`, `fish3.py`. Rays, arms, claws, shells: `fish2.py`, `fish4.py`. Then `pack.py`, then `node build.js`.
- Two pictures each: `i/NAME` (big, up to 64 dots: catch card, item page, leap) and `i/NAME_s` (at most 32 dots, for the bag and the world; its outline and eyes are drawn again, not just shrunk). In the game: `bigFish(id)`, `fishIcon(id)` in `src/10y-two-look.js`.
- A small fish has a smaller picture than a big one, but less than in life, or a betta would be one dot.
- The King Crab has lost his crown. The Echo King keeps his.
- The catch card has the picture on the left and the words on the right on a low screen. Before that a phone cut the words off.

**Engine, said by the owner today:** "Hm i thought we agreed raylib, godot kinda thing", and "We aim for best in all expect even samsung corby could play it lol". What is true: the owner asked to try raylib, the village previews they liked ran in raylib, Godot was only tested. Banana Creek 2 kept its own JavaScript engine with the light of the raylib preview copied over, and the owner was told afterwards, never asked. My advice to them: finish the game on this engine, then try it on the weakest phone in the family, and move to raylib if it is slow there. **They have not answered yet. It is their choice.** Nobody has measured this game on a real phone.

**Packed:** the download on this branch is from 1 January 2027, with the winter, the farm buildings, the fishing and the fish. The wiki in the zip is still the old one.

**Checks:** `play-check` passes again (Finn comes on the first evening, so there is no night then; the check knows now). `use-check` knows that the burnt loaf goes to the birds. `ways-check` fails four lines about the night card and one walk on a slow machine; the build from before the fishing fails them in the same way.

## 1 January 2027, night shift: the whole farm is in the new drawing style
- **Four buildings that were still the old black-outlined drawings are redrawn:** Processing Shed (tin roof, open workshop, rain barrel), Pickle House (jars as big as a child), Dairy (round cool room with a cheese on top, a cow looks out of the door), Smokery (brick, a fish porch, logs).
- **The old places on a new farm:** coop (three nests, one egg, one white feather), barn (gate with a white X, four posts), six stone legs of the rice store, the shed with its hearth and a floor black with oil. Each one matches its line in `PLAN[k].old`.
- **Every building while it goes up:** pegs and string with a board, then bare bones, then half done inside bamboo. Made bigger: the whole house stands inside bamboo (`!3`). The player's house too.
- **The ground under them** is fine earth now (`fineEarth` in `src/14z-two-sites.js`), brown in spring to autumn, frozen with snow on it in winter.
- Everything follows the season: `wintry(c, roof)` gives gold moss in autumn and snow in winter. Green things that are not leaves must not use the `leaf` colours or they turn white in winter (that happened to the pickle jar).
- **Where:** pictures `tools/art/farm3.py` (in `make.sh`), game `src/14z-two-sites.js`. The gold statue is cut in this game, so it has no new pictures.
- Checked by picture in all four seasons and at night. Checks that pass: names, place, move, ways, spots, buttons, press, crawl (rich and ruins, all parts).
- Not redrawn: the fish pond while it is dug, and the dry pond.

## 1 January 2027, late: a real winter, leaves that fall, and trees in many colours
The owner asked: not only white grass, but snow on the land, small hills of snow, footprints, a frozen creek ("it is important"), leaves that fall in autumn, bare trees in winter. And: no sharp dark outline on trees, rich colours, but the same look.
- **Ground** (`src/06n-two-snow.js`): drifts of snow on grass, earth and the stone square, frozen earth between, tracks of boots, cats and birds. In autumn fallen leaves lie on the grass and the roads.
- **The creek freezes** on farm, village and forest (`src/14z-two-winter.js`). You can walk on it and you slide a little. Each map has up to four holes; a pickaxe or an axe cuts new ones, and they close overnight. Fish and fill the can at a hole. Nothing can be put down on ice. The sea and the mangrove do not freeze.
- **The far bank**, north-east of the farm (62 to 85, 3 to 6), can only be reached over the ice. Snowdrops and winterberries grow there. The news on winter day 3 hints at it.
- **Heaps** of snow in winter and of leaves in autumn. Wade through and they fall apart; up to three small finds a day. They are back in the morning.
- **Footprints** of everybody stay for about seven minutes, for less than one minute while it snows.
- **Two new finds:** Snowdrop (under snow heaps and on the far bank; Jasmine loves it) and Winterberry (farm, village, forest, mountain).
- **Trees** (`src/06o-two-trees.js`, `richTree(picture, ramp)`): the drawings are the same, twice as fine. A dark line becomes a deep shade of the leaf beside it. Warm light from the upper left, cool shade below. All seasons use it. Want another colour? Add a row to `TREERAMP`.
- **Autumn:** crowns thin out from day 9 to day 27 until the branches show. **Winter:** broad trees are bare with snow on the branches; pines, palms and some forest trees keep their leaves. Bare trees, dry plants and heaps come from `tools/art/winter.py`, packed as `w/NAME`.
- Checked: all maps reachable as before, no new way into closed places except the far bank, holes can be fished from four sides, frames in winter are no slower than in summer (software drawing, not on a phone). The new step and crack sounds were never listened to.

## 1 January 2027, night: the faces in the talk window fit the new people
- `tools/art/faces.py` (git) makes them from the first drawings in `art/npc/ID/`: **Captain Bala** has his white cap, grey beard and dark blue coat, **Elder Henry** lost the hat and has white hair and a bow tie, **Mayor Barnaby**, **Otto** and **Nell** have a real face now (before, the computer made one up, and Otto had red eyes), **Teo** the purple turban, **Miles** orange overalls, **Ada** blue. First drawings are never changed: the new ones are `ID_new.png`, and `ID.json` says which one is used.
- The other way round for five little figures (`src/10x-two-folk.js`): Kai has long golden hair, Old Moss long hair, Gus no hat, Ada one pony tail, Otto a round hat. **For the owner to look at.**
- Only the 28 people of this game are packed (`art/npc/people.txt`); the 75 others stay in git.
- Behind a face you now see the real place where that person stands (`src/14z-two-behind.js`), with the season and the hour. No more palm trees.
- "Who put up a hand?": you stand in front of the cake shop, and the small picture is your own head close by.
- New helper: `tools/look/draw.js out.png "<canvas expression>" [zoom]`.

## 1 January 2027, evening: every old check repaired, and two new ones
- All checks in `tools/` were run. They know the new maps now and **pass**: soil, move, tap, travel (parts 1 to 6 of 6), hand, ways, monkey, controls, orchard, regrow, spots, place, paddy, slots, turn, use, make, box, sheets, menu-speed, app, buttons, hearts, crawl.
- **New:** `press-check.js 0..3 4` walks up to every thing on every map and in every room and uses it (210 things, nothing breaks). `icon-check.js` finds pictures that a message asks for and that do not exist.
- **Real faults found and mended:** grass and young trees could grow on the new paths of the farm (`farmRoad` still knew the old road). The message at the very bottom of the caves asked for an item that is gone. Same for the spade of the mayor.
- `strain-check` without a graphics card: forest and mangrove take 16 to 17 thousandths of a second for a picture, the wanted number is 16. With a real card it was not measured here.
- `tales-check` fails: it builds its own small game and does not know the files of this one. Only the stories from the first game use it.
- Left to repair: `lang` (waits for the Malay), `wiki`.

## 1 January 2027: Codex's work looked through, love works again, old words gone
- **Codex's seven commits are all kept.** Nothing was broken, and the 20 new dish pictures fit. One pose was taken out: Finn held a dark lump (`10e-habits.js`, `aiman`).
- **Nobody could ask anybody out.** The garlands had been cut from the item list, and the garland is what starts it. Now Jasmine threads a **Flower Garland** for any five flowers (button under her shop, `threadGarland()` in `14z-two-shops.js`). At 8 hearts a small line says so. Tried by clicking, PC and phone: shop, thread, hold it, give it, she says yes. New place for an evening out: the tide pole in the mangrove.
- **Marriage in fact:** the game only lets you court women, so it is five: Mei Lin, Nora, Talia, Hana, Lani.
- **The plan of the farm is Granny Joy's now**, not "your grandfather's". Five places on the front, four on the back. Kai, Rosie, Gus and Finn stand in its little scenes in place of people who do not exist here (three of those scenes would have asked for a person that is gone).
- **Achievements are new** (`14z-two-marks.js`, 102 of them). Every number can be reached here, and the last ones are about the stories: Bala, Gus, Nell and Otto, the donkey, the vote, a wedding.
- **Journal:** the old mystery is out. In its place stands how many people would vote for you today (`voteCard()` in `14z-two-vote.js`, shown after the wind).
- Old words swept: island, grandfather, lighthouse, volcano, Mount Ember, New Sundown, "mayor" for the player, people of the first game. Colour ranges "Kampung" and "Volcano" are called Farmhouse and Hearth.
- **How to find such words again:** `LAB_MISS=file LAB_ALL=1` in front of any check writes down every text that the game showed. Then search the file.
- Checks that only fit the first game went to `tools/first-game/`: npc-art, plan, roads, rebuild.
- PASS today: names, hearts, buttons 0 to 2, crawl (rich and ruins, all parts), doors, dev, shelf, pond-wear, storm, motion. `source-check` says 760 of 769 can be had. The rest are story things that it does not know how to get (each one was looked up in the code).

## 31 December 2026, three idle actions each for the eight missing villagers (item 1, in progress)
- Added habits for siti, wan, aiman, Mei Lin, Kai, Barnaby, Otto and Nell. Looked at all 24 poses drawn in the built game beside the people sheet. The pose checks ran without drawing errors. The sleep and scene tests in motion-check are still being worked on.

## 31 December 2026, twenty dishes had generic pictures (item 1, in progress)
- Drew all twenty missing icons with the game's own kitchen drawing tools in 05z-two-dishes.js. The closest dishes used to score 0.018 for shape and shading (rain fritters and bahulu). Now the closest score is 0.175 (carrot cake and purple yam cake). Looked at all 73 together, drawn by the running game. Please check the new food.
- plant-check PASS, 52 crops and 73 dishes. Give it a PNG path to see the sheet. Packed crops have a shared sprout and approved leafy feet up to two tiles across. Check growth, lighting and width for these separately from the old one-tile drawings. Names and build PASS.

## 31 December 2026, routes to materials and visible things (item 1, in progress)
- Updated order-check for three roads, Echo Caves, the glasshouse materials, current suppliers, and 60 coin black roe. PASS, 747 items reached in four rounds, 19 outside the simulation. This checks ingredients and progress, not the time it takes to earn the money.
- look-check was reading the overlay instead of the world under WebGL. Changed the readback and the expected object types. PASS on the plain renderer, 33 looks across 14 kinds. Still needs a repeat with the new light. Both doors runs reported ERRS 0. Some Look actions on the sea and under maps said NOTHING in the log, worth checking in season.

## 31 December 2026, salmon at the pond (item 1, in progress)
- The old pond check caught a real crash. Salmon has the slim shape and there was no entry for it in PONDBODY. Added a long, narrow body. Drew all 35 eligible fish at all three levels in the built game, five frames each, with no errors. Looked at ten salmon in a level 3 pond beside the earlier pond picture. Longer swimming and tool checks still in progress.

## 31 December 2026, the pond cut-off in both languages (item 1, in progress)
- One English source line still said less than 150. Fixed it and all three Malay entries. In the built game 30 pond fish give ordinary roe, 5 give black roe. Checked all 35 against the price rule. Read both item sources in both languages and looked at a screenshot of the Malay pond panel. They now agree on 60. Names and build passed.

## 31 December 2026, banana taps and the first-game checks (item 1, in progress)
- No picking change needed. The old test started two walks in the new creek. Reproduced both misses on mouse and touch, saw the water in the running game. The patch starts after the wind, moves the plot twelve tiles west, checks the footing and lets the camera settle. All three walks picked exactly one each, no chopping. `banana-check` PASS on PC and simulated touch with LAB_PLAIN=1. Looked at both screenshots. Real devices and touch with WebGL still need a look.
- Moved the ten retired first-game checks listed below to tools/first-game/ and updated their lab paths. Syntax checked only. They are for the other game.

## 31 December 2026, who is at the counter (item 1, in progress)
- Fixed the hours for the opening dinner, vote and gatherings away from the square. The doors now tell you why the owner is away. The donkey night keeps normal hours. The winter helper covers Bala while he is at the wreck or asking for hands, too. This keeps the shed usable. Please check that choice.
- `keepers-check` PASS in the built game in Chromium, using the plain light option. All nine owners on a normal week, including visits near opening and closing, dates, spouse, all ten festivals, vote, Bala and his helper. Looked at a picture of Bala at his counter beside docs/people/today-and-new-people.png. That is an early comparison sheet. The original approved preview screenshot was not found.
- `LAB_PLAIN=1` disables WebGL for checks on slow machines. Leave it unset to check the new light. Name check and build passed. More checks follow. No release files changed in git.

## 31 December 2026, old checks on the new game (stopped half way, go on here)
- **The zip must be packed twice:** `build.js`, `build-apps.js`, `build.js` again. Without the last one the zip holds the old exe and apk. It happened once and is fixed.
- **Fixed in the game:** beating the last boss of the caves (floor 100) crashed, because all "boss" weapons were cut. Now `bossPrize()` in `09-game.js` gives a dungeon weapon you do not have yet. Black roe could never be made (no fish was worth 150): the line is now 60 (`06i-pond.js`, words in `02-data.js` and `14-shops.js`; the three Malay lines with 150 in `lang/ms/game.txt` still need the new number).
- **Checks changed for this game:** `source-check` (only caves; 760 of 768 things come up, the rest are story things it cannot play), `play-check` (new opening letter, waits for the real morning), `controls-check` (new zoom).
- **`play-check` now uses a carrot** (kangkung is cut and comes out as cucumber). It was changed just before stopping and has not been run again.
- **Tried by hand and fine:** Miles moves the coop and the house on the new farm map.
- **Still to do, checks that fail only because they know the old maps or cut things:** order, look, storm, keepers, banana (a tap from far away does not pick: look at this one, it may be real), motion (first night now has Finn's scene; 8 people have no small habit when they stand still: siti wan aiman mei kai barnaby otto nell), buttons, npc-art, plant, pond-wear, move, shelf, dev, hearts, plan, roads, rebuild, lang, wiki. The text "Grandfather's plan" is still in Miles's shop and must go.
- **Not needed any more** (first game only, move to `tools/first-game/`): mystery, whys, oil, hunt, fest, market, parade, old-save, review, world-art.

## 31 December 2026, the insides: every room looks like Rosie's store
The owner saw old rooms in the game and said: look back at the style we did for Rosie. That style is now the rule for **every** inside. Never put an old room picture back.
- **The six agreed shops** (store, café, smith, carpenter, clinic, museum) stand exactly as in the approved pictures: `LAID` in `src/10z-two-rooms.js`.
- **All other rooms** (hall, bakery, Talia, fish shop, hut, old house, boat house, rig cabins, container, homes 1 to 7, the player's own house at all five sizes) are built by `furnish(m)` in the same file. The list of furniture is still the plan of the room (`PLANS` in `09c-rooms.js`, `14z-two-homes.js`, `14z-two-sheet.js`). A new room needs only a plan.
- **How the pictures are made:** `tools/art/room3.py` (tools for it), `room4.py` (130 pieces of furniture), `room5.py` (11 walls), then `pack3.py` (one second) or `pack.py` (half a minute, everything), then `node build.js`. `sheet3.py` puts pieces on one sheet to look at.
- **One drawing, every colour.** Wood and cloth are drawn in four marker colours (`mA mA2 mB mB2`). They are packed as codes (red = which, green = 255, blue = how light, 0 to 23) and `dye()` in the game gives them the wood and cloth of the room. The packer keeps these codes exact. Do not run a colour reducer over `rooms2.png` or `walls.png`.
- **Rooms** snap to 7 woods and 13 cloths so that they belong together. Things the player buys (`own: 1`) keep their exact colour, so that all 14 colours are different.
- **Floors** (12 kinds), rugs and soft shadows are painted by code: `src/06n-two-rooms.js`. Wallpapers: 11 drawn, the other 13 are painted over the plain wall.
- **Light:** `m.lamps2` = [x, y, size, strength, kind]. Kind 0 lamp, 2 soft light on the floor, 3 fire (also by day). Paper lamps hang by themselves where the wall is free. The player's house now has windows.
- **Bugs found on the way, fixed:** opening the Map while inside any building crashed. Patchwork rugs, runners and round rugs were solid. The stairs of the old house went through the wall. All cats were drawn too high and to the side (`catPic` had its anchor doubled), also outside Gus's house. The photographs on Elder Henry's wall were empty.
- **The special things in the homes** (`src/14z-two-homes.js`) are all pressed and work: the wall of photographs, the machine that nearly works, sounds in jars, Hana's book, eleven cats, breakfast with Minister, the posts, fishing through Elder Marlin's floor.
- **To tell the owner after the draft:** single furniture cards were marked "ok, keep" on the review page. They were changed anyway, because an old chair in a new room looks wrong. The old drawings are still in the code (`pieceSprite` before the override).
- **Checked:** `rooms-check` clean, `doors.js` old and new without errors, `crawl-check rich` all three parts PASS, names-check PASS, pictures of every room by day and some by night, one phone size.
- **Not checked:** people sitting on stools in the new rooms, year 2, Malay (none of the new words are translated yet), speed on a weak phone, festivals that use a room.

## 31 December 2026, every door and every button
- **The big map** (Menu, Map, Whole game map) crashed, it still drew the islands of the first game. Now it draws this game: one piece of land with six places, the boat house and the rig out at sea. It changes with the seasons. `src/13d-worldmap.js`, places in `WPOS`, texts in `PLACEFOR`.
- **Three things crashed when you touched them. Now they have a job** (`src/14z-two-spots.js`):
  - The old rain tree tells the weather of tomorrow (a real rain tree folds its leaves before rain), and once a day you can sit under it: half an hour, 40 energy, 20 health.
  - The tide pole says when the sea comes and goes, and how much is left on the mud and up in the trees today.
  - The small boat puts you on the water. At low water it says when to come back.
- The mangrove was empty on the first visit (its finds only came at dawn). Fixed.
- **Three new test scripts, use them after every change:** `tools/look/doors.js old|new` touches everything on every map. `tools/look/dice.js` rolls every random thing thousands of times in all four seasons and says when something breaks or a cut item drops. `tools/crawl-check.js rich 0 3` (then 1 3 and 2 3) presses every button, about 40 seconds each.
- Weeds, chests and shops can no longer roll from an empty list.

## 31 December 2026, the shops: each one has a job of its own
- **Files:** `src/14z-two-shops.js` (what happens), `src/03y-two-shoplines.js` (the words), `tools/art/glassruin.py` (the broken glasshouse).
- **Gone:** 14 shops of places that are not in this game (noodles, sushi, market, lodge, library ...). What they sold has a new home, so that everything can still be had.
- **Rosie** seeds, trees, pantry, feed. **Miles** building and furniture. **Mei Lin** tools, and on her shelves ore, weapons and things for the caves. **Talia** hats, boots, cloth.
- **Ravi and Bonnie, why there are two food places:** Ravi cooks for YOU. Eat at his counter once a day, a bit cheaper, and the meal works twice as long. Bonnie bakes for OTHERS: one cake a week with a name on it, 400 coins, she brings it over the next morning. Everybody has their own cake and their own answer (`CAKEFOR`, 28 people). On a birthday it counts more than double.
- **Jasmine** sells flower seeds (Rosie does not any more). Talk to her. One flower a day, and she tells you what somebody loves.
- **Old Cog** sells parts and one machine a week for half price. Talk to him.
- **Dr. Anjali** swaps four wild plants for a bottle. **Nora** has a reading room: every six finds on show unlock one more book, and reading takes two hours. **Teo** has something under a cloth for 600 coins, and the goose looks first. She is right four times out of five.
- **The glasshouse** can be mended on the spot (12 glass panes, 6 iron bars, 60 wood, 5,000 coins). Before that it is drawn broken. In the first game it hung on the lighthouse, which is not here.
- **Four hats and charms did the same as a new tool trick.** New jobs: golden farmer hat, crops one step finer. Fisher's bucket hat, fish bite twice as soon. Star compass, fall in the caves and lose nothing, and start again on that floor. Sapphire amulet, twice as many chests on the line.
- **Bug fixed:** the page of about 100 items broke because it asked for shops on maps that are gone. `node tools/look/ways.js` opens the page of every item, says which ones nobody can get, and which ones name a place that is gone. Run it after every cut.
- **A cut thing can never reach the bag:** `standIn(id)` puts the nearest thing of its kind in its place, in `give`, `dropItem` and `chestLoot`.
- **Tried:** every window by pressing its buttons, in a house and in a tent, and on phone size. `year.js 116`: no errors.
- **The owner should see:** the prices (a cake 400, the cloth 600, the glasshouse 5,000).

## 31 December 2026, after the vote: every tool has its own trick
- **Why:** the owner said that some tools serve the same purpose and have no specialty. Until now a better tool only did more squares, and "hold it longer for a bigger square" was the way another game does it. That is gone.
- **Files:** `src/03z-two-tools.js` (five steps for each tool and the words, `TRICKS`), `src/14z-two-tools.js` (what they do). Steps: Old, Copper, Iron, Gold, Starmetal. The net has one step only. Cobalt and orichalcum tools are cut.
- **Hoe:** 1 hold and walk, it pulls a furrow. 2 weeds go under and feed the soil. 3 three furrows. 4 it sows the seeds that lie right next to it in the bar.
- **Can:** water runs on by itself into dug dry squares that touch: 2, 5, 11, 24 more (`TOOLRUN`). 2 rain fills it. 3 it may water a fruit tree once a day. 4 after dark the first twelve plants grow a day at once.
- **Axe:** 1 hard wood. 2 the stump comes out with the tree. 3 a tree takes the next one with it, up to four. 4 what you fell stands there again after three nights (`S.two.again`). Trees now tip over when they fall.
- **Pickaxe:** 1 iron. 2 knock, and rocks with something in them answer; the one over the ladder answers in gold. 3 the crack goes through three more rocks. 4 the whole vein comes.
- **Sickle:** 1 four weeds make one feed. 2 hold and walk. 3 it plants the seed again out of your bag. 4 everything ripe that touches comes too.
- **Rod:** 1 casts 9 squares, not 5. 2 you see the fish before you pull. 3 a second hook, one time in three. 4 mostly brings fish that you have never caught.
- ~~Copper and iron tools wear out~~ Taken out on 1 January 2027, owner's wish: no tool ever breaks.
- **Metals:** the last tool step needs 3 starmetal bars, not 5. Starmetal ore: under floor 75 of the caves, in the temple and volcano, and in the star rock on the farm, which an old gold pickaxe opens.
- **How it works:** things that happen a moment later go through `soonDo(seconds, fn)`. It runs on the map it was asked on, `fn(on)` says if you are still there. Marks that must be seen in the dark go into `motionTop`, not `festDraw`.
- **Tried in the running game:** furrow with sowing and weeds, water with moonlight, four trees in a row, a tree that comes back, fruit tree, knock and ladder rock, crack, ripe field with seeds put back, hay, both hooks, forge, lessons, tool table, item pages, phone size. `year.js 116`: no errors. Not tried: feeling of it by hand on a phone, Malay.
- **The owner should see:** are the last steps too strong, and is 12 plants by moonlight a good number.
- Starmetal is rare: one ore in five, deep down.

## 31 December 2026, last one of the year: the vote, Granny Joy's house, and the dinner in winter
- **Files:** `src/14z-two-vote.js` (the vote), `src/14z-two-home.js` (house and dinner), `src/03y-two-votelines.js` (every word of all three), pictures in `tools/art/vote2.py` (ballot table, mayor's spade, pegs and frame of the house, growth marks, rocking chair, bed with a slide, stairs, mayor's desk).
- **The vote:** last day of every winter, box opened at five in the square. `voteOf(id)` counts for each person: hearts up to 50, their own home or problem 20, share of the village that is built 15, years here up to 10, their favour 5, and 6 for the group that your speech was about. 50 is a yes. More than half of the papers wins. Finn and Ada share one paper. The notice board has a button "The vote" with everybody, and why not yet.
- **Lost:** people put food on your chair, and Henry writes who was close. Next winter again. **Won:** spade instead of a sash, Barnaby reads his paper out loud (only now, never before), the pier with Bala if that story is done, the feast, the credits. Then the game goes on. `S.two.won` is the year.
- **After winning:** the spade stands in the square at `SPADEAT`. Borrow it and digging with the hoe costs no energy that day. The hall has a desk with two chairs.
- **The house:** `S.two.hs.st` 0 nothing, 1 Miles has the list, 2 he builds at night (five nights, "a hen house"), 3 it stands and they do not know, 4 they live there. Miles speaks up when 7 places are rebuilt. Three questions (Finn's room, Granny Joy's wish, the third stair) and each answer changes the room, the scenes and what comes in the post. 60 plank, 50 brick, 6 glass, 2 cloth, 8,000 coins.
- **What it gives:** she crosses out her name on the paper of the farm and writes yours. The steel cabin is a store room with 60 places that also counts when you cook or build. Granny Joy sends something every week. You may give the farm a new name.
- **The dinner:** winter day 16, six in the evening, Finn's letter the day before. Three plates. From the second year your name is painted on the third one, with one letter the wrong way round. Bring something or nothing. First time: 5 energy for good.
- **New:** a room gets its own plan if `PLANS.home8` or `PLANS.home9` exists. Scenes indoors use `snapMap('in:village:home9', ...)`, so they show the real room. Do not draw rooms by hand for scenes, it looks empty beside the real ones.
- **Tried by pressing the buttons:** losing, winning, credits, all three choices of the house, moving in, both dinners, the door, the spade, the desk; phone size for the windows. `year.js 116`: no errors. Not tried: winning in a normal first year by playing, the pier scene after Bala's whole story, Malay.
- **The owner should see:** can somebody win in the first winter (maybe too easy or too hard), one paper for Finn and Ada, the words of Barnaby's confession.

## 31 December 2026, later that night: Gus and the tin box, his son, their boat, and the door
- **Files:** `src/14z-two-tin.js` (what happens), `src/03y-two-tinlines.js` (every word), pictures in `tools/art/tin2.py` (ticket boat, bell post, tree of keys, line of odd socks, umbrella lamp, suitcases, clock, jar, toy boat).
- **How far:** `S.two.gus` 0 the box is in the mud or in the bag, 2 the letter is on its way, 3 the son is back, 4 every summer after that. The rest is in `S.two.tin`.
- **Order:** summer, day 9 and later: a tin box in the dry creek of the village. Gus shouts at everybody who walks in the creek. Talk to him with the box: the fight, the two tickets, eleven cats. The player picks three sentences and that is the letter. Six days later a man stands at the edge of the village with a suitcase. Talk to him.
- **What it gives:** three hearts with Gus, a cat called Trouble on the farm (birds never touch the crops again), and **the boat, "Gus & Son"**: ring the bell at the creek and be in the village, on the farm, at the beach or in the forest in ten minutes. Free. Not in dry summer weeks, not after nine.
- **The summer after:** on day 24 a purple door stands at the top of the creek. Behind it is the place where lost things go. Odd keeps it. She sells four things every summer, others each year, for old coins, and one letter that was lost in the post. In the piles lie three things every summer that belong to somebody in the village. Give them back: one heart each.
- **New:** `m.mood` gives a room its own colour of light. Its ground is painted in `groundSteps` in the same file.
- **Cats were drawn again** (`tools/art/beast.py`): they were longer than a person is tall. Now 20 old dots high, and there are sitting and sleeping ones (`a/catsit`, `a/catnap`). The other animals still have dots that are twice as big as those of the people.
- **Tried by pressing the buttons:** all of it once, phone size for the windows and the bells. `year.js 116`: no errors. Not tried: finding the box by walking, a second summer with Odd, Malay.
- **The owner should see:** the names Nico, Odd, and Even (her brother), and whether a free boat makes walking pointless.

## 31 December 2026, late night: the ghost who bakes can be played
- **Files:** `src/14z-two-sheet.js` (what happens), `src/03y-two-breadlines.js` (every word), pictures in `tools/art/bread2.py` (the table with three bowls, the brick oven cold and lit, the bread rack, the wagon).
- **How far:** `S.two.nell.lv` 0 no letter, 1 to 3 the three offerings, 4 the last thing (something that YOU like to eat, after six in the evening), 5 caught (her loaf is in the bag), 6 together. `S.two.bakers` is the day of that.
- **Order:** autumn day 3 a letter with a key. Fill the bowls, next letter the next morning. Not finished when autumn ends: next autumn she writes that she has WAITED, and what was given stays given. Rosie has a tab "From the back room" with what is missing.
- **The last evening:** she is caught at the oven, runs out in her sheet, and you run after her through the forest. She gets tired. Then she tells you about Otto. Give the loaf to Otto (talk to him), one bite, the wagon, the storm, her name.
- **After that:** both live in the old house and sell bread until one in the morning, all year. Every morning there is one Morning Loaf (cannot be sold, 3 at most). A burnt loaf put down outside brings birds, and they leave something once a day.
- **A clue nobody explains:** on some autumn evenings there is a burnt loaf on her window sill, with birds.
- **New:** `m.dim` gives a room its own time of day (the old house is dark even at noon).
- **Tried by pressing the buttons:** level 1 from letter to full bowls, the evening, the chase (I stood next to her, I did not run it by hand), Otto, the shop, the birds, phone size for the windows. `year.js 116`: no errors. Not tried: levels 2 and 3 to the end, a second autumn, Malay, whether 1,327 for a pumpkin at Rosie's is fair.
- **The owner should see:** the names Nell and Otto, and the fourth letter, which is mine.

## 31 December 2026, night: Captain Bala's whole story can be played
- **Files:** `src/14z-two-sea.js` (what happens), `src/03x-two-sealines.js` (every word of it), pictures in `tools/art/sea2.py` (icebergs, snowy rocks, seaweed line, broken boat, drill, flame, crane, big tap) and `rigmess` in `tools/art/village2.py` (the steel cabins).
- **How far somebody is:** `S.two.bala` 0 not met, 1 his boat is mended (10 wood, on the beach, any day after the wind), 2 may work at the boat house, 3 family. Everything else is in `S.two.sea`.
- **Autumn 21 to 28:** with five hearts a letter says that he will fetch you. With fewer: "Need hands", 30 wood and 20 plant fiber before the season ends. He counts the days at the pier. Nobody came: you see his light go out to sea, everybody says one guilty line once, and the winter fairy comes after three of them or in the night before day 7. She takes three no's.
- **Winter work:** four salmon pens (feed every day, lift the net after four days), eight buoys and four cages (the crabs move the same number of buoys every night, new number every week, the slate shows what came up), two seaweed lines, fishing, a bunk. Wind or rain in the evening: no way home, sleep there.
- **Net and cages** use one small game: the sea lifts it, you say when (`swellSea`).
- **Eight hearts:** the chest, his father's rowing boat (all year), your name in the wall. Then his father stands at the pier after half past eight in the evening. He sends you to the rig, the crew give you the letters, and you give them to Bala or you do not. Either way both places run by themselves after that and the crate on the deck fills up by the same amount (one salmon a night, one king crab every third night), and machines get six hours further every night (the oil).
- **Names I made up, the owner has not seen them:** the father is Samudra. On the rig: Ingrid (runs it), Tobias (cooks), Marisol (radio).
- **New test tool:** `node tools/look/play.js out.png "step@@step"` runs any steps and prints what is on the screen. It explains itself at the top.
- **Fixed on the way:** reflections of things above the edge of the screen were smeared down the water (`src/10j-light.js`).
- **Tried by pressing the buttons:** mending, "Need hands", missing it, the fairy, pens, cages, slate, chest, ghost, rig, letters. At phone size: the windows, not the walking. Not tried: rowing to every buoy by hand, a whole winter by hand, Malay, whether the money is right (at best about 4 crabs a night, and 5 or 6 salmon from each pen every four days).

## 31 December 2026, evening: all ten festivals can be played
- **New file:** `src/14z-two-fests2.js` with the Big Market, Halloween, the Snow People and the Donkey's Night Off. Their words are in `src/03x-two-festlines2.js`.
- **The market box** stands on the farm all year, left of the door (`S.two.box`, 20 places). On the 14th of summer it is on the square. Three people say what they wish for next year (`S.two.wish`), and it is written on the lid.
- **`nightPlay`** is a night with other rules (Halloween after eight, the donkey's night): the clock stands still, the bars at the edge are hidden, and the button only does what the night allows.
- **The snow people** stay until the last day of winter and sink a little every day (`S.two.snow`). On day 28 there is a present in the puddle of yours.
- **A bad bug is gone:** every morning crashed as soon as somebody from the first game was looked for (`FANCY`, the list of who can be married). It is now cut down to the people of this game: Mei Lin, Miles, Ravi, Nora, Kai, Lani, Talia, Hana, Wick. The owner has not chosen these nine. Say it to them.
- **New test:** `node tools/look/year.js` sleeps through 116 days, visits every map, opens every booth and every page of the menu, and prints each error. It says "no errors in 116 days". Run it after every big change.
- **Not tried:** phone size, Malay, year 2 of each festival, walking the whole donkey round by hand from beginning to end.

## 31 December 2026, later: the first six festivals can be played
- **Files:** `src/14z-two-fests.js` (what all ten share, then New Beginning, Rain Song, Splash Day, Ice Cream Day, Fishing Day, Big Nap), `src/05z-two-table.js` (the food rules of New Beginning, five years), `src/03x-two-festlines.js` (what each of the 28 people says), pictures from `tools/art/fest.py`.
- **How a festival is built:** `FESTSET.name` = what stands there, `FESTSPOTS.name` = where the people stand (give back null and they keep their normal day), `festPerson.name` = what the button does with a person, `BOOTHS.name` = the booth. `S.two.f` remembers what happened today, `S.two.fest` in which year you came first (+5 energy for good).
- **How to try one:** build, then `node tools/look/fest.js splash out.png` (it explains itself at the top).
- **The Rain Song** is one tune whose instruments are let in one at a time (`tuneGate` in `src/11d-engine.js`). Nobody has listened to it. The owner has to approve it.
- **Tried by pressing the buttons:** all six, once each, at 1600 by 900. Not tried: on a phone screen, in Malay, in year 2.

## What the owner decided
- **How it is built: the game keeps its own JavaScript engine.** Reason: one offline file, saves, menus and Malay all work. The graphics chip (WebGL) draws the world with the same light programs as the raylib preview. The preview is kept in `tools/art/preview/` to read, not to build. The owner has been told and can still object.
- **People:** row A heads, small neck, shoulders wider than the waist, 8 steps in a walk. Rosie wears a green hijab, a rose dress and a cream apron. Our own look: never one-to-one like another game. In `src/10x-two-folk.js`.
- **World:** thick grass with daisies, pastel stone square, plump shops that you can enter, stepped light, a gliding camera, zoomed out to the middle. Every pixel is a visible square. No perfect circles, no perfect squares of ground.
- **New pictures are used for** the animals (buffalo, cat, chicken, cow, duck, goat), cabbage, eggplant, pineapple, pumpkin, rice, all farm buildings and shops, the shop insides, grass, trishaw, statue, notice board, cart, crate, hay, mailbox, scarecrow, bench, bush, stall, pots, planter, well, balls, birds, flags, small plants, laundry, lamp, sapling, banyan, wind harp.
- **The old pictures stay for** strawberry, tomato, the head of the sunflower, the dirt path, the tilled soil, all trees, bell pepper, bird's eye chili, bitter gourd, bok choy, bottle gourd, kangkung, long bean, okra, winged bean, the furniture in rooms, barrow, bugs, troughs.
- **Drawn a second time and approved** (their names start with `d_`, or end with a 2): carrot, cassava, cherry tomato, cucumber, daikon, lotus root, malabar spinach, mustard greens, purple yam, red amaranth, red chili, shallot, sweet corn, sweet potato, taro, watermelon, museum, the pond that shows its depth, beehive, fence, sprinkler, name board, nest, young plants, fern.
- The owner does not want to be asked in the middle of the draft. Do what is right, and list what needs a look when the draft is finished.
- Answers to the owner are short and in plain words.

## Sizes (measured, 31 December 2026)
A grown-up is 36 old dots. One tile is 16. Big things are true size, small things are larger than life, and the order between them stays true.

| Thing | Height in old dots | Against a grown-up |
|---|---|---|
| house door | 36 to 38 | 1 |
| house | 150 to 176 high, 9 tiles wide | 4 to 5 |
| street lamp | 61 | 1.7 |
| child | 29 | 0.8 |
| granny | 34 | 0.95 |
| Captain Bala | 40 | 1.1 |
| buffalo, donkey, cow | 37, 34, 33 | 0.9 to 1 |
| goat, sheep | 31 | 0.85 |
| dog, monkey | 27, 25 | 0.7 |
| cat, sitting cat, sleeping cat | 20, 19, 11 | 0.55 |
| hen, duck, rabbit | 20, 19, 19 | 0.55 |
| quail, bird, butterfly, bee | 15, 13, 10, 9 | 0.25 to 0.4 |
| what you carry, what lies on the ground | 20 | 0.55 |
| low crops (carrot, cabbage) | about 20 | 0.55 |
| tall crops (corn, sunflower) | 43, 44 | 1.2 |
| small flowers | 16 to 18 | 0.45 |

Where to change them:
- animals, crops, flowers: `TALL` and `SIZE` in `tools/art/pack.py`
- loose things: `K3` in `tools/art/big3.py`
- houses: `HOUSE` in `tools/art/big.py`
- how many tiles a house takes and which tile has the door: `WIDE2` in `src/04b-two-art.js`. The map keeps its doors: the walls move, not the way in.
- where the door is in the picture: `TWODOOR` in `src/10y-two-look.js`
- carried and dropped things: `thingBig` in `src/10y-two-look.js`
- people: `leg` and `t` in `FOLK` in `src/10x-two-folk.js`

## Light
- `src/10j-light.js`. `shapeOf(c)` guesses the form of a picture from its edge and its bright spots. Right for houses, props and trees.
- `c.body = 1` means: only the edge is round, the inside stays as it was drawn. Used for people, animals, crops, flowers and things on the ground. `PAINTED` in `src/04b-two-art.js` lists them, `softly()` in `src/10y-two-look.js` sets it for the rest.
- If a chip cannot do it, or with `OPT.plainLight`, the old flat drawing is used.

## Where the pictures come from
- `tools/art/make.sh` draws everything again and packs `art/two/*.png` and `map.json`. Then `node build.js`. Checked on 31 December: it runs from a fresh copy, about 90 seconds.
- Houses and props are built from blocks (`vx.py`, `shops.py`, `farm*.py`, `village2.py`, `broken2.py`, `props.py`, `things2.py`). Crops, flowers, animals and insects are drawn dot by dot (`crops2.py`, `sunflower.py`, `green.py`, `beast*.py`).
- `o/`, `f/`, `p2/`, `two/` hold finished parts that `pack.py` reads. `b3/` and `p3/` are made by `make.sh` and are not in git.
- `scene2.py`, `grassf.py`, `pondf.py`, `soil.py`, `two_spots.py` made the ground of the preview. They need files that are not here, so they are only for reading.

## Build and look
- `node tools/names-check.js`, then `node build.js`. All files in `src/` are joined in the order of their names and share one scope.
- For a milestone: `node build.js`, `node apps/build-apps.js` and `node tools/wiki-build.js`, then `node build.js` again. `dist/` is only committed at milestones, so the links in it can be older than the source.
- In `tools/look/` (Node with Playwright):
  - `node shot.js farm 25 22 out.png 640 sun 0`: a picture of any place, time (minutes), weather and season
  - `node shot.js farm 25 22 out.png 640 sun 0 1600 900 "$(cat crop-field.txt)"`: the same with a field of ripe crops, a coop and animals
  - `node whole-map.js village out.png`: a whole map in one picture
  - `node fits.js`: do houses overlap, can every door be reached
  - `node folk-sheet.js out.png "siti bala"`: people in every pose
  - `node heights.js`: how tall everybody is
  - `node ask.js "S.time"`: ask the running game anything
- Inside a shop the map is called `in:village:store`, `in:village:cafe` and so on.

## Next
The list is in `CONTINUE-HERE.md`, "What to do next". Keep it up to date there.

---
# Diary
## 31 December 2026, room in the village
- Ten people at the dinner stood behind a roof or behind the big tree. The lower row of shops moved two tiles down, the clinic went two up, the museum one to the right, the forge now stands on the road to the mangrove. `behindRoof` in `src/09-game.js` keeps guests away from places that a roof hides. Checked for every person and every hour: nobody is hidden.
- If a house moves, change it in three places: the map (`src/06z-two-maps.js`), and `PLACE2` and `HOME2` in `src/07y-two-cast.js`.
- The rain tree has a round stone seat (`ringWall`). The rain no longer leaves rings on roofs and heads: drops land on the ground layer.
- Looked at and fine: the windmill sails, the broken houses after the wind, the farm after the wind, forest and mountain.

## 31 December 2026, sunflower and crop colours
- Owner: "What happened to the crops colour" and "What happened to sunflower stem".
- Colours: the drawings were right, the light made them brown. Crops, flowers, animals and ground things now carry `body = 1`.
- Pumpkin, cabbage and strawberry were stretched so wide that they grew into each other. Back to about their first size.
- Sunflower: the owner's old head stays. New: a thin bent stem, three hanging leaves, two mirrored versions, a bud before it opens (the old bud floated in the air). 44 dots high, it was 60. `tools/art/sunflower.py`.
- The drawing tools and the test scripts moved into git (`tools/art`, `tools/look`). Before that they were only on one machine.

## 31 December 2026, sizes
- Owner: "All item size must be logically ratio-ed! Even the npc!" Then: "It is too damn small. Go look at stardew npc and compare with the assets."
- First try: everything in its real size. Doors became right, small things could not be seen.
- Second try: measured how a well-known farming game relates people and things. Only the proportions are used, never a picture.
- Houses are 9 tiles wide instead of 7, doors as tall as a person. No house covers another, every door on land can be reached (`fits.js`).
- A house turns see-through only when it really covers you (`covers` in `src/10-render.js`).

## 31 December 2026, the preview comes into the game
- Light, long shadows, reflections, wind, smooth camera, zoom (`src/10j-light.js`), the agreed people (`src/10x-two-folk.js`), greeting with a hop and a heart (`src/14z-two-hello.js`), the farm of grass with paths (`src/06z-two-maps.js`).

## Before that
- The story, the seasons and the rules were locked on 30 and 31 December: `RULES.md`, `STORY.md`, `PLACES.md`, `CAPTAIN-BALA.md`, `seasons/`. The history of the first game is in `DEVELOPMENT_HANDOVER.md`.
