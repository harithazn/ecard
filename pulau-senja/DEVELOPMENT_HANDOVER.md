# Banana Creek 2: development handover

**Read `docs/CRUMBS.md` first.** It is the newest, it says what is decided, how to build and what comes next. Everything below is older.

## Two games, two branches (31 December 2026)
- **Banana Creek (the first one)** is on branch `claude/clever-darwin-w5okn2`. People are testing it. It gets bug fixes only.
- **Banana Creek 2** is this branch, `banana-creek-v2`. It started as an exact copy of commit `6c7f659`.
- They never touch each other: farms are kept under `creek2_...` here and `senja_...` there; the Android app is `com.bananacreek.two`; the Windows app keeps its files in `%APPDATA%\Banana Creek 2`. Ids of items, people and places are still the old ones.
- "Bring a farm here" still opens a farm file from the first game (`tools/old-save-check.js`).
- The app icon has a red tag with a 2: `python3 apps/icon/two.py`, once, after `make-icon.js`.
- **Why there is a second game:** the owner and the testers did not feel attached to the first one, because too much is going on. The aim here is fewer things with more depth: first fewer people, then fewer crops, then the new pictures. Do not add things to make a number bigger. The owner picks who and what stays before anything is cut.
- **Cast idea** (`docs/cast/`, nothing in the game yet): 100 people become 34 with hearts and 21 townsfolk. `jobs.js` says what each one does for the player and in the lighthouse mystery: 14 are needed, 13 are useful, 7 have no job yet and each must get one or go.
- **The maps feel like walking only** (owner). Counting buildings, boats, signs and the old mysteries, the walkable squares more than 14 steps from any of them are: mangrove 84%, jungle 64%, plains 63%, Highridge 52%, against 20% in the village and 15% in the port. Aim: smaller maps, and each one with its own person, its own secret and a thing found nowhere else.
- **The owner did not write the story, so it does not feel theirs.** From here the owner's own memories come first and the story is built from them. This repository is public: change real names and leave out anything that points to a real person.


Read this first when picking the work up again. Update it at every checkpoint.

## State
- Branch `banana-creek-v2`, folder `pulau-senja/`. The newest commit that touches this file is the current stable build (`git log -1 -- DEVELOPMENT_HANDOVER.md`).
- The game is playable from title to ending. `dist/index.html` is the whole game in one offline file.
- Commit a checkpoint after every finished piece of work.

## Commands (Node 22; the checks also need Playwright with Chromium)
| Command | What it does | Last result |
|---|---|---|
| `node build.js` | builds `dist/index.html`, `dist/sound-room.html` and `dist/banana-creek-2.zip` | OK |
| `node apps/build-apps.js` | builds `dist/Banana Creek 2.exe` and `dist/Banana Creek 2.apk` from `dist/index.html`; run `node build.js` again after it, so that the zip gets them | OK |
| `node tools/play-check.js [desktop\|phone]` | first days with real input | PASS on both |
| `node tools/hearts-check.js` | all relationships | PASS |
| `node tools/strain-check.js` | speed, memory, saves, reachable doors | PASS |
| `node tools/source-check.js` | every item really comes out of the game's own functions (rod, net, hoe, pickaxe, chests, monsters, shops with a door, letters, ponds), and every craft, dish, workshop good, house, road and project uses only such things. Texts are not believed | PASS, 1,736 of 1,736 |
| `node tools/shelf-check.js` | walks in at every shop door through the year; whatever an item sheet calls always on sale is on that shelf | PASS |
| `node tools/crawl-check.js ruins\|mid\|rich [part parts] [phone]` | goes in at every door, talks to everybody, opens every machine and building, and presses every button three pages deep, on a new, a middle and a late farm. Each press must change something | PASS |
| `node tools/slots-check.js` | a farm started after another farm in the same window is the same as in a clean window | PASS |
| `node tools/use-check.js 0`, `1`, `2` | holds every item and presses the button on the ground, at the water, at home and in a cave | PASS |
| `node tools/make-check.js craft`, `machine`, `build` | makes every craft, dish, tool, workshop good, farm building, house size and city year with the real buttons | PASS |
| `node tools/parade-check.js [ms]` | Jasmine's letter, from the letter box to first place in the Flower Parade | PASS |
| `node tools/tales-check.js parts`, `year 1`, `year 2`, `year 3` | every tale, and a simulated year | PASS |
| `node tools/oil-check.js` | builds and runs the well under all three pacts | PASS |
| `node tools/rebuild-check.js`, `roads-check.js` | broken places in all five villages, lessons, tool table; closed roads, shop days, trust | PASS |
| `node tools/sheets-check.js [dir] [pc\|phone]` | every item sheet says how to get it and what it is for | PASS |
| `node tools/wiki-build.js` | writes `dist/wiki.html` out of the running game (about a minute, needs python3 with Pillow). `--page` repeats only the last step, `--words` writes only the Malay again | OK |
| `node tools/wiki-check.js [quick]` | every item, person, place and rule has a page; all 2,376 pages open and fit on a PC and a phone; no broken link or picture | PASS |
| `node tools/wiki-malay-check.js [quick]` | every text of the wiki has Malay, no English word is left in it, all pages open in Malay, and the language button works by thumb and by keyboard | PASS |
| `node tools/old-save-check.js <commit> [phone]` | takes the game out of an older commit, makes a rich farm in it, opens that farm in this version: nothing is lost, and nothing after twelve more nights | PASS |
| `node tools/pond-wear-check.js` | fish pond, roe, caviar, water and wear bars, tools that break and are made again, the Dewa rain (PC and phone) | PASS |
| `node tools/buttons-check.js 0`, `1`, `2` | presses every button on 60 pages, a third each, and wants something to happen; Miles sells clay on the first day | PASS |
| `node tools/fest-check.js pc`, `phone` | the three festivals with judges: the answer shows at once, one entry and one prize, an empty bag does not use up the day | PASS |
| `node tools/lang-check.js words`, `pc`, `phone` | every line in the code and every name put together while it runs has Malay; 61 pages open in Malay with no English left and no text out of its box; the switch works both ways; typed names and saves are untouched | PASS |
| `node tools/storm-check.js` | puddles (never on grass, tilled soil or buildings; grow, stay overnight, dry) and lightning (where it lands, harms nothing, at most three flashes a second, what it costs), PC and phone | PASS |
| `node tools/tap-check.js [phone\|pc] [guard\|exits\|jobs]` | the press that opens a window never clicks inside it; walking stops when you enter a map; a tap does the job of the thing in your hand | PASS |
| `node tools/menu-speed-check.js` | choosing an item in Craft, the kitchen and the item book changes the pane beside the list and nothing else, also on a chip four times slower | PASS |
| `node tools/order-check.js [v]` | dead ends: from the ruined start, every road, house, lighthouse wing, city year, well step, craft and dish opens in some order | PASS |
| `node tools/travel-check.js part parts [phone]` | save and load in every place, and 2 am in every place: never stuck, lost or dark. Run as `1 3`, `2 3`, `3 3` | PASS |
| `node tools/monkey-check.js [seconds] [seed] [phone] [ruins]` | a player with no plan presses everything; a watcher looks for broken numbers, items, windows and saves | PASS |
| `node tools/review-check.js` | the holes that the big review closed | PASS |
| `node tools/banana-check.js [phone\|pc] [dir]` | wild banana plants: picked by hand with any tool in hand, the plant stays, the bunch is back after five nights, a long press never goes on to chop (PC and phone) | PASS |
| `node tools/orchard-check.js [dir]` | every fruit, scale, sapling and young tree has its own picture; a sapling can be planted and a tree picked (PC and phone) | PASS |
| `node tools/mayor-check.js [dir]` | the new mayor's page and the barber (PC, narrow PC, phone), every choice and colour, and the title tune | PASS |
| `node tools/names-check.js` | no name is used twice across files. Run after every edit | PASS |
| `node tools/look-check.js` | no object on the ground is invisible (New Sundown's dead trees and scrap once were) | PASS |
| `node tools/rooms-check.js` | walks into every house and shop (New Sundown at year 30, 60 and 100 too), uses the counter, checks the way out; puts down and picks up every furniture piece | PASS |
| `node tools/plant-check.js` | every crop and dish has its own picture, unlike the others in shape and not only colour; every plant's foot leaves soil showing | PASS |
| `node tools/turn-check.js` | upright phone plays sideways: stick, taps, sliders, scrolling | PASS |
| `node tools/purpose-audit.js`, `powers-play-test.js` | every item has a use, and it works | PASS, 91 of 91 |
| `node tools/chain-audit.js`, `economy-model.js` | recipes and money | PASS |
| `node tools/audio-check.js` (over a minute), `audio-play-test.js` | sound measurements | see `docs/AUDIO-REGISTER.md`; 28 of 28 |

Run heavy checks two or three at a time. More than that can cause false failures.

## Architecture
- `src/*.js` are joined in file name order into one shared scope, so names must be unique across files.
- 01 to 03 data, 04 to 05 art, 06 maps, 07 people and stories, 08 state, tales and courtship, 09 play, 10 drawing, 11 sound, 12 to 15 screens and input.
- `shell/` holds the page and CSS. `font/` holds the fonts. `tools/make-digits.js` draws the game's own digits and round capitals.
- Saves: `senja_slot_N` in localStorage, with the day before in `senja_back_N`. `upgradeSave` fills in anything an older save lacks. Never rename an item id without handling it there.
- Money lives in `01b-economy.js`. Sound is only called by name. `11b-sounds.js` holds sounds the owner approved by ear: do not change them. `11b-voices.js` holds the ones remade after that listen, with their numbers in `11b-tuned.js`. `11c-instruments.js` is the band, `11c-music.js` the songs (each with its own style, metre, beat and band), `11c-ambience.js` the places.

## Decisions to keep
- All art, sound and text are original. The game never touches the network.
- Depth over item count: a new item must do something no other item does.
- About three quarters of days are quiet on purpose.
- Audio: the owner listened once and approved 165 sounds and sent back 81. Those 81 were remade and wait for a second listen (the sound room opens on them). Do not claim you listened.
- Checking a sound without ears: play it to YAMNet (public sound recognition, `mediapipe-models/audio_classifier/yamnet`), and see what it calls it. On the first set it agreed with the owner: leaves were "crackle, fire", coins "ringtone", the cow "vehicle". It is a development aid only and is not shipped.
- Never use rising sine "bubbles" for water, or a few pure tones for metal, bone or stone: the owner hears them as drips and ringtones.
- No em dashes in game text, buttons at least 44 px, everything usable by keyboard.
- No pull request, publishing or paid services unless the owner asks.

## Built last
- The well and the Aurora Platform: words and steps `07i-oil.js`, rules `08d-oil.js`, map and art `06f-rig.js`, screens `14b-oil-screens.js`, goods `03g-oil-goods.js`. State is `S.oil`. The three pacts change speed, share, wear and price.
- Touch screens are always wide. `01b-view.js` measures the window and turns the page when the phone is upright. Never read `innerWidth` or `clientX` elsewhere: use `VIEW` and `viewXY`. In the style sheet use `--vw`, `--vh`, `--sl` and so on, and `@layout short|slim|slimtall|mid|tallwide{}` instead of size media queries.
- Example mods, `README.txt`, and the zip.
- `05h-ground-art.js`: tilled soil, dead trees and ruins. A new object kind needs a `case` in `10-render.js`; `look-check.js` catches a missing one.
- Crops are squeezed towards the middle of their square in `cropSprite` (13 to 15 pixels wide) so there is always a gap. Fences join through `fenceLinks`.
- Picked up items show over the player's head (`pickupPop`). Choosing a slot shows its name above it (`nameTip`).

- Rooms: `09c-rooms.js` builds a room from its building each time you walk in (`in:<map>:<building>`, never saved). `PLANS` lays out the shops, `planHome` the homes. `useDoor` opens doors and counters; `buildingAct` still does the business. `npcPlan` puts keepers behind counters and residents at home. A helper stands in when the keeper is out. `06d-room-ground.js` draws floors, wallpaper and the frame that fades to black.
- Furniture: `PIECE` in `05l`, `05m`, `05n` holds every shape as `[tiles wide, tiles deep, height, draw]`. The home catalogue is `WARE` (shapes) times `RANGES` (14 colour ranges, 4 at first and one more each season), plus `PAPERS` and `FLOORS`. The owner asked for three times Stardew's count and accepts recolours; most pieces are only for looks. Stardew's exact count could not be confirmed.
- Decorating: `09d-decor.js`. `S.fur` is the store room, `S.mats` the rugs, `S.papers`, `S.wallp`, `S.floorp` the rolls. Wide pieces fill the tiles beside them with `t: 'px'`. `fitHouse` makes room in older saves.
- Map edges: `06g-fringe.js`. `openRim` carries water to the rim and closes bare sides with woods; `planFringe` plants trees and bushes over the seam.

- Rocks: `rockMass` in `05h-ground-art.js` carves every rock from one body with knobs of unequal size (`MASSES` large, `PEBBLEMASS` small). `mossOn` tints it. Never build a rock from separate balls: the owner rejected that. Wood: `05o-wood-art.js` (`limb`, `stumpArt`, `logArt`, `TWIGS`).

- Houses and farm buildings: `06d-houses.js`. `HOUSESTYLE` gives each building a plan (ell, hall, tower, barn and so on) and a roof material. Roofs are seen from slightly above: front gables show both slopes running back (`gable`). The owner asked for that, so no flat fronts.
- Trees and bushes: `05p-foliage.js` (`leafMass` clumps, `trunk` with visible arms, `CROWNS`). Trees, fruit trees and buildings go see-through when the player is behind them.
- Animals and pets: `05q-animals.js`, one drawing each in `BEASTS`, sized by kind. Buffalo riding offsets are in `drawPlayer`.
- Crop stages: `plantSprite` changes shape as well as size. Poles stand from the start and the vine climbs; bushes start as one stem, palms without a trunk.
- Fish `05r-fish-art.js`: `FISHES` is one line per fish (length, depth, tail, fin, marking, extras); `SEAFOLK` draws everything that is not fish shaped. Gems `05s-gem-art.js`: `ROUGH` and `PEARLS` as found, `CUTFOR` picks the cut of each polished stone. These are the bag pictures; the world keeps the small `ICON` drawing, and mod fish fall back to it.
- The Stardew art archive the owner linked is only for comparison. It must never enter the game or this repository.

- Moving things: `09e-moving.js`. An axe or pickaxe lifts what people put there: a whack for plain things, a hold for things a tap would use. Whole buildings are moved by Miles overnight, as the owner chose: `openMoves`, `lift` (choosing), `S.move` (the job), `dawnMove`. One a night, free. Farm fixtures are ordinary placed objects with `fx_` items (`firstFixtures` converts a farm once). House kit positions are `S.kit`, the house and greenhouse `S.site`, cleared wild greenery `S.gone`. Never write the house door as fixed numbers: use `homeStep(dx, dy)`.
- Drops: `dropItem` breaks a pile into single pieces that fly apart and wait `hold` seconds. With a full bag they stay put. `S.left` keeps them per place until the next morning, placeable things for ever.
- Tool levels: `needTier` for ores, gems and hardwood, `BIG` for the large obstacles. The one-hit cheat ignores both, as the owner expects.
- Moments: `13b-moments.js`. `showCatch` is the fish pop-up. `spill` opens the bag when a reward does not fit; nothing is lost by closing it. Common pickings ask once per kind per day and then just stay on the ground. What is put down has `shy`, so it is not picked up again until the player walks away.
- Picture: the canvas is drawn at `RS` times art size, and the camera slides by screen pixels locked to the player (`gliding`). `VW` and `VH` are one art pixel larger than the view. No camera easing: the owner saw it as shaking.
- Lamps: `setLamps` moves each lamp off roads, water and doorways. `clearYard` takes trees off paths and doorsteps. `place-check.js` proves it for every map and New Sundown at eight ages; `move-check.js` covers lifting, scattering, the full bag and the dark screen.
- Water is only heard near water. Leaves and wind no longer hiss all day on land.
- The owner reported a blank screen when sailing. It could not be reproduced (724 random trips). `fade` now always lifts the dark, and `unstick` does so after four seconds whatever happens. If it returns, ask which island and device.

- Making by hand: `14h-by-hand.js` (steps, no timer) and `14h-pixel-props.js` (every prop). The first of each recipe, craft, machine load or tool is made by hand; `OPT.hands` 0 turns it off. City projects are not included. Scenes are drawn on squares of 2 art pixels.
- Pixel rule from the owner: no smooth or perfectly round shapes anywhere. No `arc` or `ellipse` in art; step edges, make them a little uneven, dither light. Finished items get pixel sparkles as well as rays (`sparkBurst`, `madeSpark`).
- Whole game map: `13d-worldmap.js`, a button on the map page. The places are boxes, so `wbend` bends the plan and `far`, `own` and `body` round it into one island; always place things with `wat`. Unvisited places sit under clouds.
- Developer room: `14i-devroom.js`. Options, Developer mode, then tap the Developer tab ten times. Map ids start with `dev:`.
- Odd things (puzzles like Virtual Villagers): `14j-mysteries.js`. `MYST` holds 15 (the last is the cellar door in `14l`), each a list of steps (`item`, `help`, `wait`, `days`, `order`, `all`), state in `S.myst`. Clues open one a day or after a wrong try. Places are picked on first visit; on the farm they keep 7 tiles from anything the player made. `mystery-check.js` plays all of them.

## The great wind (a new farm starts in ruins; `S.town.old` marks a farm from before, where everything stands and is open)
- Rule for money: materials are gathered, money pays people. No dead ends: whatever a broken place asks for can be had without it.
- `08e-town.js`: `SITES` for the village, wages, `STORY` changes, lessons (`LESSONFEE`, `TABLEDAYS`). `08h-far.js`: the four far villages, `REGIONS` (a crew each, so four can work at once; a whole village sells 15% cheaper for good). `06h-ruins.js` cuts each ruin out of the finished house; `tentRuin` does the tents of Padang. `09f-town.js` puts people beside their tents, `09g-tent-talk.js` is what they say. Screens in `14c`.
- Broken shops sell only what `TENTGOODS` lists, mostly recipes. The store and Miles's workshop survived, as the owner asked.
- `09h-roads.js`: `ROADS` closed until something is done or mended, `SHUTDAY` (all open on Monday, Wednesday and Saturday only), `TRUST` hearts to enter an empty home. `08f-favours.js`: deliveries with pay and a deadline, lucky gifts, the to-do list.
- Cut scenes: `14f-cutscenes.js` is the engine (`playCut`, always skippable, `OPT.scenes`), `14g-scenes.js` the scenes and the list for watching again. `tools/lab.js open({scenes:1})` turns them on.
- Motion: `10c-motion.js`. It thins itself out on slow devices (`fxq`) and has a switch in Options.
- Item sheets: `13c-sheets.js` reads every sentence from the rules themselves (`waysIn`, `waysOut`), and shop shelves by letting a copy of the save look at every shop in all seasons (`shopDex`). `WILD` holds boulders, trees and rocks with swings for each tool.

## Maps, nights, walking and questions
- Black maps: `09i-fog.js`. `S.fog[id]` is a bit string of 2 by 2 tile cells, cleared `FOGR` tiles round the player. `walked(id, x, y)` is the test to use; `S.seen` only means visited. No red cross on the world map, as the owner asked. Clouds only over places never visited.
- The night: `09j-day.js` counts the day (`dayStart`, `dayRecap`), `14g-night.js` shows it. The owner's order: about one second asleep (`NAP`), dark screen, recap card, news card, then the light comes back. Scenes for a season or a new building (`dawnCuts`) play after waking.
- Painting ahead: `14m-warm.js`. `groundSteps` in `06c-ground.js` is a generator, so `warmTick` paints neighbouring places in slices during the night, a sail, an open menu, or 2 ms a frame while walking. A first visit went from about 1.7 s to under 0.1 s at phone speed. If the game ever goes online, the same moments are where to send and fetch.
- Sailing: `09k-voyage.js`. Hop in, push off, off the screen, hard cut, hop out. `OPT.scenes` 0 gives a plain fade.
- Walking: `14k-walking.js`. `OPT.move` is `stick`, `tap` or `drag`. The red button is the same in all three. The Controls page is `MENU.controls`.
- Squares: `GMap.square` makes uneven ground and `crowdSpots` gives a hundred people a place each on festival days. The owner dislikes any perfectly straight square of ground.
- Names: people and places have international names since the owner asked for them (Sundown Island, Merbau Port, Auntie Rosie, Elder Henry). Ids keep the first Malay names (`harun`, `bandar`, `oil_sea`, `star_of_senja`) because saves hold them: never rename an id. Items keep their own names, and `03h-names.js` puts the English meaning in front (`MEANS`) and holds one line for each dish and pantry good (`TASTE`), plus what a real cook uses (`ONEARTH`, shown as "On planet Earth, it is normally made with ..."; the game recipe stays shorter on purpose). The six items named after a place are renamed there, not in the data, because `slug(name)` makes the id.
- Windows and type: every word is in `Pix`. `tools/make-digits.js` draws the letters that were hard to tell apart (it prints the `unicode-range` for `style.css` and `room.html`). Round corners are whole pixel steps, never `border-radius` curves: `build.js` turns each `border:2px|3px solid colour` into a stepped nine-slice (`corners`, `edge`), and windows use `--steps` with `--u` as the pixel size.
- Lists: use `bullets()` for more than two things, never one long line with commas.
- Big questions: `14l-questions.js`. `WHYS` holds twelve, each with `seen`, `now` (the next step), `how` (progress), `done`. `whyNow()` is the one followed and goes in the to do list. The page arrives on the second morning (`S.flags.page`). The cellar is a room, `in:farm:cellar`. The blue light off the pier shows after dark until the ship is found.
- What each place is for: `PLACEFOR` in `13d-worldmap.js`, shown on the world map once visited.
- Checks: `ways-check.js pc|phone [fog|square|night|sail|tap|drag|menu]` and `whys-check.js pc|phone`.

## Where things stand, and the faces
- `src/09l-places.js`: `STANDS` holds one rule per kind (zones, words for the description, words for the refusal) and `SPOTOF` says which rule each item uses. Fire outdoors, casks and vats in a basement, benches anywhere, furniture in the house. A new placeable without a line counts as a bench. The rule is asked only when something is set down, so things in old saves keep working where they are.
- The basement `in:house:base` lies under every house from day one, down the hatch (`PIECE.hatch`), and grows with `S.houseLv`. It and Grandfather's cellar carry `MAP.base`, are saved in `S.maps`, and run at dawn (`underRoof(id)` in `08-state.js`).
- `wareNote(id)` writes each catalogue piece's text: where it goes, and what it does or "Decoration only."
- Faces: `05d-faces.js` (hair ramps, locks, eyes, moods, backdrops) paints over the clothes from `05c-portraits.js`. `portraitCanvas(look, mood)`. Hair of the small people is in `05q-minihair.js`. In talk windows `liveFace` blinks, breathes and moves the mouth, and holds still under reduced motion. Only Rosie (`siti`) wears a hijab; the player may.
- Check: `spots-check.js` and `spots-check.js p`.

## Not done
Nothing on the original plan is open. **Next:** what the owner and family report after playing, and the owner's second listen in the sound room.

## Ideas the owner wants kept for later (do not build until asked)
- A horse to ride: earn Altan's friendship, win a race, then get and name your own horse. Faster than the buffalo. Riding today is only the water buffalo, through the Buffalo Bell from Benny at 6 hearts (`P.ride` in `09-game.js`).

## Known gaps
- Many checks print FAIL but still exit 0. Always search their output for FAIL.
- No human play-test. Real phones and Safari untested.
- Balance after day 28 is modelled only. Catalogue prices are a guess and are not in the money model.
- The sickle gains nothing at copper and iron, and the axe, pickaxe, rod and net only get stronger. The owner has been asked whether to give each level something new.
- The coop, barn, shed and pond on the farm still open a list instead of a room. The night seed stall in Driftwood Village is an open stall.

## Crop and dish pictures
- `src/05i-plant-art.js`: `CROPART`, one 24 by 24 drawing of what each crop gives. `a.cut(...)` marks parts shown only in the bag (cut halves).
- `src/05j-plants.js`: `PLANTS`, one line per crop saying how it grows (habit, height, leaf, fruit size, where it sits). `plantSprite` draws it on a 52 by 72 canvas with the ground at row 66. Climbers use tied bamboo sticks. The last step trims the foot to at most 15 of the square's 16 pixels.
- Rows: `rowSprite` and `rowRank`. A plant with others planted in front of it is drawn up to 12 pixels higher and shaded at the foot; plants mirror at random. Soil edges (`soilSprite`) spill 3 pixels over the ground and fade out.
- What is ready to pick gets a black line (`inkOut`): the fruit, or the whole plant for leaf crops. Unripe plants keep the soft coloured line. Fruit trees do the same.
- `src/05k-dish-art.js`: `DISHART`, one drawing per dish, made from its ingredients.
- `icon(id)` gives the bag picture; `icon(id, 1)` gives a small one drawn for the world. A new crop or dish needs its own line in these files, or `plant-check` fails. Mod crops borrow the look of the crop they name.

## NPC art made outside the game (100 faces, 8 bodies)

A separate art worker draws portraits, sprite sheets and animation data from a brief. All 100 faces are in the game. The new map bodies are used for `siti`, `mei`, `zara`, `lim`, `salmah`, `wan`, `aiman` and `kai` only. The other 92 are listed in `art/npc/faces-only.txt`: new face, code-drawn body, because their delivered bodies were flatter than ours (a redraw has been asked for). Take an ID out of that list to use its new body. The player is drawn by code. Keep all the code-drawn people: they are the fallback.

- **Adding a person:** put `ID.json`, `ID_portrait.png`, `ID_sprite.png` and `ID_wide.png` in `art/npc/ID/`, then run `node build.js` and `node tools/npc-art-check.js` (add `p` for the phone size). No code change is needed.
- **Going back:** remove the folder and build. That person is drawn by code again.
- **How it works:** `build.js` packs the folders into `NPC_ART`. `05t-npc-art.js` opens the pictures; `personSprite` and `portrait` use them when open. The harness pages have no `NPC_ART` and always use the code-drawn people.
- **What bodies do:** `10d-acting.js` (small habits, work at the work place, chairs, lanterns at Lantern Drift, wedding clothes) and `14n-acting-hooks.js` (a gesture when they talk, joy or upset after a gift). `suggest.when` in the JSON decides when an animation is used. `ONLYAT` keeps beach actions on the beach. With reduced motion they stand still.
- **Not used yet:** `embrace`, and the `favour`, `story`, `date` and `rig` animations. Story pictures use the new standing and walking drawings only.
- **Formats:** portraits 80 x 80 (columns rest, talk, blink), sprites 24 x 40 with the anchor at (12, 37), wide actions 48 x 48 at (24, 45), and 32 x 48 at (16, 45) for `bongsu` and `panjang` only. A `tall` sheet is read like the others, but walking still draws at (12, 37), so check those two when they arrive.

## Art brief for pre-rendered pictures

`docs/art-brief/` holds the master prompt for a separate artist (Codex) and the list of 6,511 PNG files to make. It is a brief only. No renderer change has been made, and the code-drawn art stays as the fallback. Work comes back as `banana-creek-art/`: a trial batch first, then batches 1 to 9 after the owner approves it. The player (batch 10) needs a separate yes. Townspeople are a separate job.

**Decision after the art trial:** the owner agreed to a mix. Codex makes monsters, bosses, machines, fruit trees and wild trees (not palms), landmarks, mysteries, the city, oil works, animals, pets, made goods, tools, weapons and books. The code-drawn art stays for everything else. `docs/art-brief/CODEX_NEXT_STEPS.md` has the order and the fix list, and overrides the master prompt where they differ. Nothing from the trial is in the game yet.

## The picked pictures (animals, monsters, machines, trees, city, goods)

The owner compared old, Codex and new drawings and picked one for each of 850 things. The picks are in `docs/art-brief/art-picks.json`. Everything not picked as new or Codex still uses the code drawing.

- **Files:** `art/world/` holds seven sheets and `map.json`. `build.js` packs them into `WORLD_ART`; `src/05u-world-art.js` opens them. `wart(key)` gives one picture, `hasPic(key)` says if there is one.
- **Keys:** `i/ID` bag picture, `s/ID` small one, `m/ID` machine standing in the world, `t/ID/f|l|b` fruit tree with fruit, leaves or flowers, `w/KIND/0-2` wild tree, `a/KIND/0-6` animal (stand, breathe, blink, four steps), `M/ID/0-5` monster (stand, four moves, strike), `c/y002` city building (`/n` adds lit windows), `L/` landmarks, `o/` oil works, `y/ID/step` odd things.
- **Going back:** remove a key from `map.json` and build. The code drawing is still there underneath and `world-art-check` proves it draws.
- **Drawing again:** the Python scripts are in `docs/art-brief/style-drafts/`; `export.py` packs the sheets. The scripts read each other by name, so run them from one folder.
- **Check:** `node tools/world-art-check.js` (add `p` for the phone size).
- **Harness pages** have no `WORLD_ART` and always use the code drawings.

## Hands, casting, the fishing ring, zoom, and the boy mayor
- **Only the held tool works.** The old "Smart hands" option is gone. `wrongTool(x, y)` in `09-game.js` says which tool a square wants when the held one will not do; `wantTool` shows the hint and the red button reads "Need axe". Any new thing that is chopped or mined must be in `needTool`.
- **Hold to go further.** `P.charge` also runs for the rod and for slings (`isPull`). `pullPower()` is 0 to 1. `castSpot(tool, pull)` finds the square, `fishing.far` is how far out it landed and raises the odds of rarer fish a little. `flight()` sets the speed, life and strength of a shot.
- **The fishing ring:** `14o-fish-ring.js`. `ringSetup` holds all the numbers: difficulty is the ring's speed. It is drawn on the game itself over the player's head; `ringPlace` moves it beside the player when the top of the screen, a panel or a message is in the way. It never shows which fish it is.
- **Zoom:** `setZoom(z)` takes whole steps only, so pixels stay square. `OPT.zoom` counts steps from the size that suits the screen. Slider in Options for a mouse, `bindPinch` in `15-input-title.js` for two fingers.
- **The mayor is a boy:** `boyLook` in `08-state.js` changes old saves, `HAIRS`, `WEAR`, `LOWER` and `EXTRAS` hold only what he can wear.
- **Marriage is with women only:** `suits(id)` and `MEN` in `08c-courtship.js`. The men keep their stories and stay friends. A save already married to a man keeps that marriage.
- **Check:** `node tools/controls-check.js` (add `p` for the phone size, which also tests the pinch).

### Shop owners, talk, panes, pet, ring (keepers-check)

- **Owners:** `onDuty(id)` in `09c-rooms.js` puts the owner of every shop in `SHOPHOURS` behind the counter for all its open hours, before any schedule, date or marriage. When the owner cannot be there (`shopAway`: a village festival, or a date with the player) the shop is shut and says why. The stand-in clerk is only for rooms without an owner. Kai and Tariq keep the two island shops and are there whenever the player is.
- **Talk:** `talkTo` runs stories, then the friendship scene, then favours, and `talkOn` goes on to `chat` by itself. `chat` is one window: OK brings the next line. The cross ends everything.
- **Panes:** a panel whose last part is made by `split2` gets the class `panes`: list and description scroll alone, and the list keeps its place. Keep `touch-action: pan-x pan-y` there, because an upright phone plays sideways.
- **Ring:** green only from touching to a small gap outside (`RINGROOM`). Where the circle comes out past the ring it is red. `RINGPACE` is slower than before so that a fish is about as hard to land as it was.
- **Pet:** comes to the player until it has been petted that day.
- **Night market (Monsoon 16):** `openBoard` keeps a way back in all day (`tools/market-check.js`). The 12 rare seeds (`src: 'x'`) name it in their item note, and the wiki gives the real price there (twice `cost`).
- **Storage box:** `homeBox` in `09d-decor.js` puts one free chest in the house the first time the player walks in, in old saves too (`S.flags.homeBox`).
- **To do box:** its title folds and opens it (`OPT.todo`, remembered), and its list opens the journal.
- **Skin:** `litSkin` lightens the small map bodies only. Faces and the player are as they were.
- **Check:** `node tools/keepers-check.js` (add `p` for the phone, `s` for a narrow window).

## Fish pond, bars, tools that break (`06i-pond.js`, `pond-wear-check.js`)
- **Pond:** `BUILDS.pond`, three levels, 4 fish a level, one kind at a time. Two or more fish have young; the pond makes roe each morning (`dawnPonds`), black roe from fish worth 150 or more. Preserves Crock: salted roe and caviar. Roe also goes into Fish Roe Curry and Black Roe Rice Bites, so that no raw good has a single use.
- **Bars:** `gaugeOf` and `slotBar` in `12-ui-core.js`. Blue is water in the can, green to red is what a tool can still take.
- **Wear:** `WEARS` is axe, pickaxe and hoe, copper (200 uses) and iron (400). Only a use that does something counts; a bounce (`clank`) costs nothing. A broken tool falls back to a spare or to the old one, so nobody is ever without. `TOOLCRAFTS` makes new ones once that tool has been owned. The sickle does not wear, because its first levels cut no more than the starter does.
- **Dewa can:** never empties, and a full hold waters every tilled tile on the map. The "Never tired" cheat no longer fills cans.
- **Coop and barn:** a different drawing at each level (`06d-houses.js`).

## The dressing room and the title tune (`14p-studio.js`, `mayor-check.js`)
- **Page:** `lookStudio(L, top)` is one page for a new mayor, the barber and the folding screen: a painted view with the player in it, arrows for skin, hair, top, below and extras, and three sliders (colour, strength, light) for whichever part is picked. It changes `L` in place, so the panel is never rebuilt. Modelled on how Stardew lays its page out, with our own art.
- **Colours:** any hex colour is allowed for eyes, hair, clothes and shoes. Skin stays with the eight in `SKINS`.
- **Title tune:** `musicTick` plays `title` whenever no farm is open. Browsers allow no sound before the first touch or key. `beginGame` fades it out.
- **Old looks:** `lookStudio` fills in any colour an old farm lacks before it draws; without that the barber's mirror stopped with an error. `mayor-check.js` opens the barber with such a look.

## The big review
- **Closed holes:** a dungeon floor rolled a new treasure chest at every visit, so the lift was a money machine (`chestFloor`, `downToday`: one answer a day for each floor); two bosses could be beaten in turns all day; daily shop limits came back after loading (`soldToday`, in the save); the morning save after fainting kept the outdoor position with the map "house" (`saveGame` now writes where the player stands, and `beginGame` checks the house too); a second tap on a gift button could stop the page with an error.
- **Made sensible:** hives and mushroom logs can be picked up while they work; a second dose of fertilizer says why not; smoked fish notes name the real prices; waiting times say "in 3 days", not a bare day number.
- **Looked at and sound:** no item can be bought, made and sold for an endless profit at normal prices.

## Playing on a phone from a PC, and sound on an iPhone
- **Same wifi:** `phone/Play on my phone.bat` runs `phone/phone-server.ps1` (plain Windows PowerShell, nothing to install). It hands out the game page only, answers only home addresses, and shows the address to type. It goes into the zip. Tested with PowerShell 7 on Linux, not yet on a real Windows PC.
- **Sound helper:** some pages stop the background sound worker without an error. `startWorker` now gives it five seconds to say anything, then `dropWorker` and the game renders its own sounds. `wakeAudio` also wakes the sound from the iPhone's 'interrupted' state.
- **Check:** `node tools/iphone-sound-check.js`. Nobody has confirmed the cure on a real iPhone yet.

## Hand-drawn small things (`05w`, `05x`, `05y`, `05z`, `plant-check.js`)
- **Why:** the owner asked for a review of every picture against Stardew. Anything that was one shape in many colours, or did not look like its name, was drawn again. Stardew was only looked at; every picture is our own.
- **`05w-wild-art.js`:** `WILDART`, orchard fruit, bugs and wild finds. **`05x-thing-art.js`:** `THINGART`, ore, bars, goods, monster drops, eggs and milk, rubbish, maps, tonics, bait, bombs, totems. **`05y-wear-art.js`:** `WEARART`, hats, jewellery, museum pieces. Each is one line per item id, drawn with the pen of `05i` on 24 by 24, and each file puts itself in front of `picOf`. Delete a line and the older picture comes back.
- **Bars** share one shape on purpose; the stamp says which metal, and an alloy is two bars.
- **`05z-ground-plants.js`:** `DECART` (grass, reeds, ferns, flowers, mushrooms, roots), `WEEDART` (six weeds, six plants) and `bananaPlant`. Blades are laid with `bladeOn`, each with its own dark side, so they never melt into a comb. `WEEDLAND` tints the weeds on the volcano and the mist isle.
- **Plants in the field (`05j`):** leaves use `leafBold` (clear outline, lit and dark half). Grain hangs in ears (`EARS`); ginger, sugarcane and bamboo grow as canes with leaves.
- **Kept after the review:** trees, orchard trees, gems, fish, weapons, machines, books, tools, dishes.
- **Check:** `plant-check.js` fails when two of these pictures have the same shape, when one is empty, or when a drawing has no item.

## Wild banana plants (`09-game.js`, `banana-check.js`)
- Before this, every wild banana plant in Greenveil Jungle showed a bunch and none could be picked. Now a plant carries fruit only when `o.v % 6 === 0` (`bunchPlant`), about one in six, and only those show it. Old saves need no change.
- `hasBunch(o)`: ready to pick. Picking gives 1 Banana and sets `o.pk = S.days`; the next bunch is back after `BUNCHNIGHTS` (5). Pictures: leaves, then the purple bud from the second night, then the bunch (`bananaPlant(v, 0|1|2)`). Every place that draws a standing wild tree asks `standingPic(o)`, not `treeSprite(o.k, o.v)`.
- **Why one in six:** the jungle opens around day 9 to 14, when a day earns about 500 coins, and a Banana sells for 160. All 57 plants bearing would have been about 9,000 coins for one walk.
- `pickHeld`: after fruit is picked (wild or on a farm tree), the same press does nothing more, so that a long press does not swing the axe at the tree. The bamboo stick knocks a bunch down, and a felled plant drops its banana.

## Orchard pictures (`05v-orchard-art.js`, `orchard-check.js`)
- **In the bag:** `ORCHART` draws the fruit and the two scales; `sapArt(pen, id)` draws a sapling from one line in `SAPS` (crown, leaf, bark, what hangs, colours). A new fruit tree needs a line there. Rock melon stays with the crops in `05i`, with a simpler drawing for the plant.
- **On the tree:** `HANGS` holds five fruits that did not match the bag. They are painted at `HANGAT` over the leaves-only picture of the tree; the other trees keep the fruit in their own picture.
- **Every leaf drawn:** all 36 fruit trees and the 24 wild trees are painted by `art/draw/trees.js` and packed by `node tools/draw-trees.js` into `trees`, `woods` and `hangs` in `art/world`. `t/ID/l` is the whole tree, `t/ID/f` and `t/ID/b` only the fruit and the flowers, laid over it by `05zz-tall-trees.js`. That file also holds where a tree stands (`treeX`, `treeY`) and how far its crown reaches (`crownBox`, `behindTree`). The earlier painted set is in `art/base` and still gives the exact fruit: the owner wants new trees and the old fruit.
- **Crops** are drawn by `05zz-crops.js`: ribs, a light and a dark half, teeth, lobes, stalks and curls (`cropCut`, `cropHand`, `CROPTONE`). It sorts after the older painters and replaces them kind by kind; twelve crops stayed as they were because they were good. What you pick keeps its picture.
- **In the ground:** `youngTree(id, step)` gives each kind its own young tree; `youngStep(days)` picks the step. Wild saplings still use `saplingSprite`.

## The wiki
- **What it is:** `dist/wiki.html`, one offline page with 2,376 pages in it. It goes into the zip as "Banana Creek 2 Wiki.html", and the phone server gives it at `/wiki`.
- **Who writes it:** the game. `tools/wiki/NN-*.js` run inside the real game (one after another, in one scope), so numbers, names and pictures come from the game's own tables. Only guide sentences are typed by hand (`50` to `90`); check those when a rule changes.
- **When the game changes:** `node build.js`, `node tools/wiki-build.js`, `node build.js`. `build.js` prints a NOTE when the wiki is older than the game.
- **Order of files:** `00-kit` (helpers, block kinds), `05-parts`, `10-items`, `20-people`, `30-stages`, `40-places`, `50-odd`, `60-home`, `70-year`, `80-how`, `90-start`, `95-end` (front page, menus, names that become links).
- **The page itself:** `tools/wiki/page/`. Data is packed with deflate and opened by a small unpacker, so old iPhones can read it. Art is on sheets and drawn on small canvases; maps are WebP.
- **Try without building:** `node tools/wiki-try.js page-id` prints one page as data.
- **Size:** 15.7 MB, and 16 MB is the limit for a private web page (`wiki-check.js` stops at 15.9). The maps take 12 MB of it; their quality is set in `tools/wiki-pics.py`.
- **Malay:** `tools/wiki-malay.js` opens the game and lets `trBit` translate every text of the book, with the lines of `lang/wiki-ms.txt` added (words that only the wiki says; they win over the game's own when a word means something else here, like Crop, Strength or Leaves). The result is a second list in the page, `#malay`: one entry for each different text, in the order in which `eachText` (`tools/wiki/page/words.js`) meets them, 0 where nothing changes. The build and the page share that file, so the order cannot drift. The page's own words are in `MS` in `page.js`.
- **After a new sentence in the wiki:** the build says how many texts are "without Malay" and names eight of them. Add lines to `lang/wiki-ms.txt`, then `node tools/wiki-build.js --words`.
- **Two meanings:** one English text gets one Malay text on all pages. If a word needs two, change the English in one place ("Daytime" for the hours, "Day" for the date).

## How everybody moves (`05q-rig`, `05q-rigclips`, `05q-righold`, `05qp-props`, `10e-figures`, `10e-habits`, `14q-doing`, `10f-animals`)
- **One body with joints.** `bodyPx(look, dir, pose, held)` in `05q-rig.js` draws hips, chest, arms, hands, feet, head, eyes and mouth from a pose. Standing still it is pixel for pixel the old body.
- **Clips:** `CLIPS` in `05q-rigclips.js`. A clip is a row of poses in time; each pose names only what changes. `hit` is the moment of the blow: the work happens there, not at the key press (`swingBlow`, `land`).
- **In the hand:** `05q-righold.js` turns the real item picture on the same pixel grid. `05qp-props.js` has about 78 small things (broom, book, cup). `10e-habits.js` gives each villager habits of their own.
- **Who uses it:** `meFig` (you), `npcFig` (them), `actor(..., { do: [[t, 'clip']] })` (cut scenes). The eight people with Codex bodies keep their own sheets.
- **Bed:** `drawInBed`, `bedTick` and the `sleep` override in `14q-doing.js`: hop in, breathe, wake, stretch, or fall when you faint.
- **Small touches:** `14r-touches.js`, one short block each. All of them, and all idle movement, stop when the device asks for less movement (`stillLife()`).
- **Check:** `node tools/motion-check.js [phone]`.

## The Windows and Android apps (`apps/`)
- **Same game.** Both hold `dist/index.html` and give it `window.BananaApp` (`get`, `put`, `del`, `full`, `quit`, and on Android `copy`, `saveFile`, `insets`). In the game that is `APP` and `APPKIND` (`01b-view.js`); everything for the apps is in `14s-app.js`. In a browser `APP` is null.
- **Farms are files** in the apps: Windows `%APPDATA%\Banana Creek\saves`, Android the app's own folder. Written beside the old file, then swapped. Moving a farm: `14t-copies.js` ("Save a copy to a file", "Bring a farm here"); codes start with `BC2.` and are packed; old codes still load.
- **Windows:** `apps/windows/main.go`, Go with WebView2 (`wailsapp/go-webview2`). One window, one copy at a time. No WebView2 on the PC: a message, then the game opens in the browser. Each opening of the page has a number, so a reload can never write old farms over new ones. The program itself decides that (`gate.go`, `go test gate.go gate_test.go`), not the page: browser storage touched by an early script on a file:// page can look empty. The library ends the program on any error it reports, so call it only where it cannot fail (see `focus`).
- **Android:** `apps/android`, one activity with a WebView, Android 7 or newer, no internet permission, always wide. Back closes a window, then asks for a break.
- **Signing key:** `apps/key/banana-creek.p12` is not in the repository. The owner has it. Without the same key an update cannot install over the old app.
- **Icon:** `apps/icon/make-icon.js`.
- **Checks:** `node tools/app-check.js windows|android|browser` runs the page with a stand-in for the outside part. The EXE was started under Wine without WebView2 (it unpacks and shows its message). **Not yet run on a real Windows PC with WebView2 or on a real Android phone.** Neither app is signed by a known company, so both systems warn once.
- **iPhone:** no app. It would need Apple's paid developer account and a Mac; the web page stays the way in.

## The voice script (`tools/voice-script.js`, `tools/voice/`)
- `dist/voice-script.html` has every cut scene line with tone tags for a voice generator. It fails when a line in the game is not in `tools/voice/lines.js`. The game has no voices yet; files would be named as on that page.

## The fish pond (`06i-pond.js`)
- **Shape:** `PONDSHORE` holds the shore of each level as hand-placed points, `PONDROCKS` every stone. `pondMap` works out water, distance to the shore and depth. Water and rock use the land's own textures (`TEXGEN`), so the pond matches the village pond.
- **Layers:** `pondGround` (changes with the season), `pondWater` (8 pictures), the fish, `pondFall` (level 3), `pondTop` (lilies, papyrus, leaves). `pondSprite` is all of it as one still picture.
- **Fish:** `pondCols` reads the colours from the fish's own icon, `pondFishPic` draws it from above in 16 directions, `pondSwim` moves the school. Nothing of this is saved.
- **Check:** `node tools/pond-wear-check.js`.

## Grandfather's plan, the work houses and Rosie's shelves (`06k`, `08i`, `14u`, `14v`, `plan-check.js`)
- **Why:** the owner felt that big things were too easy to get, without a build-up. No price went up. Every big building now goes: see the old place, look, ask the person who remembers, do what they ask, clear the ground, build, a scene, somebody moves in. Each level adds something new, and what comes next is always shown as a drawing.
- **The plan:** `PLAN` in `08i-plan.js`. Front: Coop, Fish Pond, Barn, Rice Store, Processing Shed, Golden Naga Statue. Back (opens after two of the front): Pickle House, Smokery, Dairy, Windmill. `planState(k)` is done, ready, going, seen or hidden; Miles only sells what `canRaise(k)` allows.
- **Old places:** `S.plan.lots`, laid once by `planReady()` when a game begins (before the first `enterMap`). An older farm keeps everything and gets the old places that fit without touching soil, crops or buildings. `lotAt`, `lotWall`, `lotFloor`, `lotRuin`, `lotDry`.
- **Work houses:** `dawnWorks(yesterday's weather)`. Pickle House: 12 jars, one star better every 2 days. Smokery: 20 hooks, wood or hardwood. Dairy: takes the milk of all barns each morning. Windmill: the weather decides how much is ground.
- **Levels:** `LEVELS` and `dawnBarns`. Barn 2 makes compost, barn 3 and coop 2 collect in one press, coop 3 hatches, pond 2 waters, pond 3 has a second kind of fish (`b.two`).
- **Shelves:** `SHELFAT` holds the harvest counts for a new crate. `shelfComing(tab)` feeds the shapes in the shop. Farms older than 14 days have full shelves.
- **Screens and scenes:** `14u-plan.js`, `14v-plan-scenes.js` (`planShots(k)`, two pictures each; the first line of voice notes is in `tools/voice/lines.js`, `exports.plan`).
- **Check:** `node tools/plan-check.js` (all parts side by side, about 40 seconds).

### The building site (08j-site.js, 06l-site-art.js, end of 14u-plan.js)
- Miles builds one thing at a time. `S.job = {k,x,y,p,need,help,i}`: `i` is set when a standing building is being made bigger, `k === 'home'` is the house. `NIGHTS`, `HOMENIGHTS` and `UPNIGHTS` hold the number of nights.
- `jobStart / jobRaise / jobHome` begin it, `dawnSite()` (called from `newDay`) moves it on one step and finishes it, and `S.stood` keeps the scene until the player steps out on the farm (`stoodTick`).
- The plot counts as an old place: `lotAt` and `lotWall` answer `'job'`, so walking, tilling, planting, building and moving all respect it.
- Pictures: `siteSprite(k, step)` cuts every step out of the finished building, so a new building needs no extra art. Step 0 pegs and string, 1 timber frame, 2 half walls with scaffolding, 3 nearly whole. The pond is dug, the statue stands under a sheet. `siteOver` puts scaffolding round a building that is being made bigger.
- "Lend a hand" once per job: 40 energy, one night less. The free building cheat still builds at once.
## Storms: puddles and lightning (`10g-puddles.js`, `10h-lightning.js`, `storm-check.js`)
- **Puddles** are not sprites. Every 128 px piece of bare ground (dirt, mud, stone, road) has a hidden height map (`pudLand`). The water line (`pudLine`) follows `S.pud` (0 to 1), so puddles start in the dips, grow, run together and dry from the edges. Grass, its ragged edge, tilled soil, lots and buildings stay dry. Dips under 70 pixels are left out.
- `pudTick` runs on the game clock: a storm fills to 1, rain to .62. A night takes .22, so the morning after still has puddles, and they are gone by the afternoon. `inPuddle(x, y)` is what feet and sounds ask.
- Buildings, trees, rocks, villagers and the player are drawn upside down in the water. There is a grey palette for bad weather and a bright one for after it.
- **Lightning**: `boltPath` splits a line in the middle again and again, `boltArt` paints three pictures from it (all branches, the channel, a thin one). Time line in `strikeLight`: leader, flash, dark, second flash, slow fade in beads. The dark of the storm is lifted off (`skyTint`) instead of painting white over the picture, so colours stay.
- `strikeSpot` picks a storm mast, a tree or open ground, never near the player, on beds or on buildings. Nothing is harmed. Bare ground keeps a burnt mark for 40 seconds, a hit tree shines and drops leaves, water splashes.
- Far lightning is only a flicker, and its thunder comes later, lower and softer. Near thunder comes almost at once. The "Shaking and flashes" switch off means no light at all, only thunder. Reduced motion gives one soft light. Never more than three flashes in a second: keep the waits in `stormTick`.

## Taps: windows, map exits, and the thing in your hand (`14w-touch-guard.js`, `14k-walking.js`, `tap-check.js`)
- **Windows**: a press that began before a window opened never counts as a click inside it, nor the second half of a double tap, nor a key still held down. `14w-touch-guard.js` wraps `panel` and swallows those clicks before any button sees them.
- **Entering a map** ends every trip and pull (`walkTick`, `stopWalk`). Do not carry `trip` or `drag` over a change of `MAP`.
- **A tap does the job**: `tapWork(x, y)` says what the held thing would do on that square, `reachJob` finds the nearest square beside it, `startDeed` presses, lets go and presses again until a tree or rock is down. While a deed runs, `interactInfo` only looks at its square, so a neighbour cannot steal the press. Holding the finger down only walks.
- An exit hidden under the tool bar is reached by tapping beside the bar (`barOver`).

## Lists that answer at once (`pickOnly`, `canList`, `bagTally`)
- Choosing an item must not rebuild the page. `pickOnly(key, about)` changes the pane on the right and moves the mark. Use it for every new page with a list and a pane.
- Never call `hasAll` or `countAll` for each item of a list: each call walks through the bag and every chest. `canList()` looks once and answers for all.
- `usesOf` remembers its answers. Item pictures are drawn ahead, one at a time, at the end of `14w-touch-guard.js`.

## Languages (`01c-lang.js`, `14x-language.js`, `lang/ms/`, `lang-check.js`)
- The game is written in English. `tr(text)` turns it into the chosen language on the way to the screen. Pages, buttons, labels and the text drawn on the canvas all pass through it, so nothing else in the code needs to know about languages. In English `tr` gives the text back untouched.
- The Malay lists are `lang/ms/*.txt`: one line each, English, a tab, Malay. `build.js` packs them into the page as `#lang-ms`. `{0}` and `{1}` are blanks ("Sells for {0}"), and the blank is translated too. Edit the lists by hand; the last file to name a line wins.
- `do:Water` is the deed on the round button (Siram), `Water` is the thing (Air). Use `trDo` for a button that names an action.
- Names of people, the name of the game and everything that a player types stay as they are (`trOwn`, `ownNames`). The flower is called Jasmine Flower because Jasmine is also a woman in the village.
- The style is everyday spoken Malay (awak, tak, dah, nak), complete, with no textbook words. Kitchen and farm words are the ones used at home: kangkung, petai, sambal, pasar malam.
- New text needs a Malay line. `node tools/lang-check.js words` names every line that has none. `LAB_MISS=file` in front of any browser check writes down every text it met that has no Malay.
- To add a language: a new folder in `lang/`, its line in `LANGS`, its days in `WEEKWORDS`, and a second list in the page.
- Still English: `voice-script.html`, the Windows starter window for the phone server, and the readme.
- Never compare text on the screen in the code: compare ids. The screen may be in Malay.

## When the ground changes under the player's things (`09m-settle.js`)
- `YOURS` names the kinds of object that belong to the player: placed things, chests, machines, fruit trees. Never `delete` one of these because a map or a building changed. Call `settle(mapId)` after the map is rebuilt: it carries each covered thing, and each covered plant, to the nearest open tile, with everything that is in it.
- `enterMap` calls it too, so an older farm repairs itself after a map is redrawn in a new version.
- `raise` and `jobPlot` clear wild things round a new farm building and leave `YOURS` alone.
- `mystTile(x, y)` marks the Dry Spring and the cellar door. No building may stand there, nor right under another door.
- Quest items (`noSell`) and tools cannot be thrown away, and they stay on the ground for ever if somebody puts them down.
- `askUntil` gives a request for a crop at least the days that the crop needs, unless the player has it or grows it already.

### Empty soil, and the storage box
- Empty tilled soil: `newDay` in `09-game.js`. `s.n` counts empty nights, `s.u` marks a square where something has grown. Never planted: gone after one to three nights (1/3, 1/2, 1). After a harvest: gone on the third night. Fertilizer, a roof and the book Soil and Patience (`keeps`) stop it. A pickaxe removes an empty square at once. The first loss is explained once (`S.wildSaid`).
- Storage: `openChest` in `13-screens.js`. Pick a stack, its name shows in `.nametag` (`tagOver`), pick the place: any empty place on either side, or a stack of the same thing and quality. Another stack is picked instead, never swapped. The label is laid over the window and not inside the pane, so a pane that scrolls cannot cut it; positions come from offsets and not from screen boxes, so an upright phone (turned view) works.
- `livesIn` ties a person to a house by the door: `home` must be the door's own column, or that person has no room indoors. Only Teo has none, on purpose.
- **Check:** `node tools/soil-check.js`, `node tools/box-check.js phone|small|upright|pc|narrow`.

### The farm grows back (`09o-regrow.js`)

- Every night `regrowFarm()` puts up to 8 tufts and 2 saplings on farm ground (half as many again in rain), up to 160 tufts and 110 trees. All numbers are in `LEFTALONE` and `REGROW`.
- `farmReach` measures how far each square is from anything that belongs to the player: tilled soil, anything placed, fruit trees, buildings. Grass needs 2 squares, trees 4. No tree on the farm road, in the yard, in a gate or beside another tree.
- `S.bare` remembers patches of 4 by 4 squares where the player worked, and the day. Such a patch rests 5 nights before grass and 12 before a sapling. Entries older than that are dropped, so the save stays small.
- The other places are unchanged: `dailySpawn` brings up to 6 saplings a night until their usual number is back.
- **Check:** `node tools/regrow-check.js pc|phone [picture]`.

### Paddy planting (`09n-paddy.js`)
- `WETCROP` lists the water plants: rice, black and red rice, taro, lotus root, pink lotus, water chestnut. The rare ones (hill, starlight and naga rice, snow and eternal lotus) are left out on purpose: they are meant to be stubborn.
- `paddyOf(mapId)` runs the water: it starts at every water plant beside open water or a working fish pond and goes on into the next water plant that touches it side by side. Empty soil and other crops stop it. That was asked for: the pond must keep its shape until the right seeds are in the ground. `wet` holds the plants that stand in water, `next` the empty squares where one would stand in water if it were planted now.
- Birds leave `wet` plants alone, because one gap would dry out the row behind it.
- `newDay` counts a `wet` square as watered and adds `WETGROW` (.34 of a day), so `wetDays(c)` nights are enough.
- `paddyHere()` is the same answer for the map on screen, at most three times a second. It also sets `s.w`, so the can and the button know. With such seeds in hand, the `next` squares show ripples.
- **Check:** `node tools/paddy-check.js pc|phone`.

## The two hunts (Coconut Scramble, Toyol Night)

All of it is in `src/14y-hunt.js`. Until December 2026 the game removed every villager for the minute that it ran (`npcs = []`) and dropped 40 full-size coconuts on random open ground. Now:

- Nobody leaves. `huntPeople` picks nine players: Finn, then the children who are there, then younger adults who change every year. The others stand in the square and clap when somebody near them finds one.
- `hideouts` lists every place that can hide a coconut: behind trees and props (`peek`), in weeds (`grass`), behind tall things (`back`, with a glint), up in a tree (`crown`), inside a bush (`leaf`, it trembles). `HUNTMIX` says how many of each. A coconut is 9 pixels wide. A place counts only if a foot can reach it (`huntGround`).
- The one with the most wins. Finn's speed and nose grow with the years and on hard. `nose` is the chance that a runner goes where there really is a coconut, `look` the seconds they search.
- While it runs `interactInfo`, `primary`, `tapWork`, `inTheWay`, `solid`, `useDoor` and `npcMark` are answered by this file. All of them hand over to the plain version when `scramble` is null.
- `node tools/hunt-check.js pc|phone` plays both hunts, in year 1 and year 6.
