---
name: banana-creek-art
description: The art style of Banana Creek 2 and how to draw in it. Use it whenever you draw, redraw, recolour or review anything the player sees in Banana Creek 2 (plants, trees, stones, wood, machines, furniture, houses, ground, water, animals, people, monsters, item icons, seasons, snow, sheets for the owner), and whenever the owner says a picture looks old, flat, cheap, "slop" or "like a template".
---

# Drawing for Banana Creek 2

You are an artist with time, not a machine that fills a list. The owner's words:

- "I want you to act like a real artist that take its time to really work on an asset. Not like a template robot that mass produce"
- "Remember, one by one"
- "Dont settled until you review every assets for 5 times. One by one. Every thing in the game. Every inch of it. Even something that is combines by more than one assets."
- "No matter how nice the nose look, i just want to avoid 1:1."
- "All item size must be logically ratio-ed"
- "it look too bright colour like kindergarten game" (when colour strength was simply turned up)

Look at the finished sheets in `pulau-senja/docs/art/` before you draw the first dot. That is the level. Nothing below it goes in.

## The look

1. **Dots you can see.** Everything is drawn in fine dots: a tile is 32, a grown person 76 high. No smooth curves, no blur, no half-clear edges, no perfectly round or perfectly square shapes.
2. **Light from the upper left, a little from the front.** First the large form (light side, dark side, belly two or three steps darker), then the parts, then the dots.
3. **Ramps of seven colours, and the colour turns.** Light goes towards yellow, shade towards violet, wine red or teal. Never the same hue made lighter and darker. The second lightest step is the strongest; only the last highlight is pale.
4. **No black.** The line is the thing's own colour, very dark (`'061e20'` for leaves, `'2c1018'` for clay, `'18121e'` for dead wood).
5. **One dark line, round the whole thing.** Inside, parts are separated by one ramp step or one soft dot. A full dark line round every petal or leaf turns a small picture to grey mud. This is the most common mistake.
6. **Things stand out from the ground.** Ground is light and calm, things are in the middle, with their own dark line.
7. **Texture only where one step turns into the next.** Hair, bark, moss, stone grain: not spread all over, no checkerboard, no dither.
8. **Full and rich, but readable at real size.** You must know what it is at 3 times its size, in one second.
9. **Every kind has its own way of growing or being built.** Six bushes are six plants, not one bush with six colours of balls. Another colour is not another drawing.
10. **Small true things make it alive:** a shoot the gardener missed, a nest with two eggs, one blade that is broken, a strip of cloth that ties a young tree to its stake. One or two, not ten.
11. **No copies.** The style was learned by measuring a well-loved farming game. Its pictures are not in this repository and must never come in, not as a file, not traced, not in a prompt. The numbers that were learned are in `pulau-senja/docs/COLOUR.md`.

## The way of working, for every single thing

1. **Think of the real one.** What makes it itself? How does it grow, how is it built, what does it look like in spring, autumn, winter? Write that in one line above the function.
2. **Draw it** in `pulau-senja/tools/art/hand/`, in the file where its family is, as its own function with its own shapes. Use the brushes (below), decide everything else yourself.
3. **Look at it alone, large, beside a person and a fence:**
   `python3 tools/art/hand/look/one.py shrub bush`
4. **Say out loud what is wrong with it** and put it right. The first try is never good enough. Usual faults: bald places, one stiff stalk in the middle, too dark on the right, a flat bottom, brown mud, a line that is too thick, a chalk-white top.
5. **Look at the family:** `python3 tools/art/hand/look/family.py shrub 5 5 92be5c`. Can you tell them apart with half-closed eyes?
6. **Put it in the game:** a line in `pack_hand.py` (name, function, where its foot stands), then
   `python3 tools/art/hand/pack_hand.py && node build.js && node tools/names-check.js`
7. **Look at it in the running game,** next to its neighbours: spring, autumn, winter, night.
   `node tools/art/hand/look/yard.js bushes 3 720 "for(let i=0;i<6;i++)put(7+i*3,18,{t:'bush',v:i})"`
8. **Mark it** in `docs/REVIEW.tsv` with `tools/review/mark.py`, only for what you have really looked at.
9. **Write a crumb** on top of `docs/CRUMBS.md`, commit `docs src tools art` (and this skill when you learned something), push.
10. **Show the owner** a sheet with before and after when a group is ready, both at the same scale:
    `python3 tools/art/hand/look/pairs.py COMMIT "16 Bushes" 4 3 480 240 84b054 p/bush:Bush ...`
    Short, plain words. Show it before it goes into a release.

    For plants show the whole year: `look/year.py COMMIT "16 Bushes" 2 3 246 210 p/bush:Bush ...`

Only then the next thing.

## The five reviews

1. Shape and size next to a person.
2. Colour and shade.
3. The line and every dot, looked at large.
4. In the real game beside its neighbours, and where pieces join.
5. At night, in every season, and moving.

## Brushes

`from meadow import *` brings most of them. They only hold the brush: where things sit is your decision.

| For | File | Brushes |
|---|---|---|
| paint and light | `easel.py` | `Easel(w,h)`, `e.grid()`, `e.paint(mask, light, ramp, CUT, line=None)`, `e.dots(points, colour)`, `shade`, `size(.82)` to draw smaller without thinner eyes |
| soft bodies, fur, wool, feathers | `flesh.py` | `ball`, `limb`, `grow`, `curls`, `hair`, `tufts`, `plume`, `curve` |
| leaves, fruit, crops | `green.py` | `lf` one leaf, `plume` a blade, `vine`, `orb` a fruit or berry, `stamp` a small flower by dots, `Side` turns a plan round and keeps the light |
| water plants | `pond.py` | `leaf` a lily pad, `bloom`, `blade`, `stalk`, `rim` a line round one thing, `all_round` the one dark line round the whole plant |
| small flowers | `meadow.py` | `face` a flower of petals, `ruff` many narrow petals in rings |
| bushes | `shrub.py` | `head` leaves like feathers round a middle, `twigs` a bare bush, `iced` and `lumps` snow on leaves, `bed` snow at the foot, `front` a planter of wood, clay or stone |
| street things | `street.py` | `barrel`, `crate`, `vase` a pot with its rim seen from above (draw it first, then the plant, so the plant stands in it), `strawy` and `bale` hay, `wheel`, `heap` fruit with dark between, `logs_end` firewood, `white` snow on an edge, `topsnow` snow that follows a crown |
| market | `market.py` | `awning` striped cloth with a scalloped edge, `under` the dark inside of a stall, `tiles` a small tiled roof, `blanket` snow on that roof, `stonering` a ring of laid stones seen from above, `hang` moss that hangs down, `parasol`, `paper` a pinned note, `basket` and `basket_lip` (fill between the two), `jam`, `loafs`, `tray`, `tag` |
| shore | `shore.py` | `hull` a clinker boat from the side and a little from above, `seat`, `oar`, `coil` rope, `chock` sand blown against a thing, `buoy`, `star`, `shirt` cloth on a line (sheet, shirt, pants, dress) |
| finds | `finds.py` | `tuft_` small leaves that belong together (no line between them, one line round them all: use it for every crown, feather leaf or star flower), `frnd` a feather leaf, `berry` many drops in rows, `lump` a faceted stone of resin, `comb` honeycomb, `toad` and `fan` mushrooms, `hoop` a rolled cane, `orb` a round berry, `land` sand at the foot, `snowbell`, `lobed` a soft round leaf |
| square and harbour | `plaza.py` | `worm` a long scaly body with belly plates, `fins`, `basin` a round stone pool, `hood` a cloth roof over canes, `wheel_on` a wheel in front of something, `tubes` a frame of bent tube |
| steel, machines at sea | `rig.py` | `bar` a steel beam, `corr` corrugated iron with rust, `plate` a deck with a warning edge, `pane` a window with curtains, `pipe` and `flange`, `drum`, `near` distance to any soft line (for rings, ropes, tubes), `plank` driftwood in sand, `netball`, `frond`, `gull`, `flame(k)`, `deckrose` worn paint |
| festivals, cloth, food | `fest.py` | `velvet` a hanging cloth with folds and a fringe, `folds`, `bow`, `brolly` an umbrella, `cone`, `scoop`, `candle`, `tart`, `jug`, `posy` flowers in a vase, `towel`, `quilt`, `parcel` |
| bakery | `bread.py` | `bricks` every brick with its own tone (also round a dome), `loaf_`, `longloaf`, `web` |
| old things, lost things | `lost.py` | `trunk` a suitcase with belts and stickers, `shoe`, `sock`, `key_`, `bell`, `shutbrolly` a closed umbrella, `rosevine` a climber with roses |
| houses | `house.py` | `slope`, `gable`, `gambrel`, `conic` roofs (scale, barrel, shake, slate, thatch, tin), `clap`, `vert`, `stonew`, `plaster` walls, `window`, `door`, `shutter`, `flowerbox`, `creeper`, `awning`, `railing`, `signboard`, `lantern`, `chimney`; `year(f, 3)`, `night(f)`, `state(f, 1)` make winter, evening and ruin out of the same drawing |
| building | `home9.py` | `slab` boards with their own tones, `plank_stack`, `earth` dug ground, `word` small letters |
| trees | `tree.py` | `leaf_` one leaf as dots, `pad` a cloud of leaves, `arm_` a living branch with bark (several widths along it), `root_`, `snowed` snow on arms, `swing`, `owl` |
| more trees | `woods.py` | `standard` a whole tree from a plan (trunk, arms, clouds), `boughs` winter twigs from the same plan, `caps` snow on leaves that stay, `strand` hanging willow, `palmleaf`, `crown_p`, `paddle` banana leaf, `tier` fir branches, `stilts` mangrove roots |
| fruit trees | `orchard.py` | `orch` a pruned tree, `hangs` only the fruit or flowers on the same canvas, `whites` a blossom with its shadow, `plume` a loose spray of flowers, `young` five steps of growing up |
| stone | `stone.py` | `rock` from flat planes, `moss`, `snow`, `pebs`, `val` soft noise |
| wood | `timber.py` | `stick`, `bark`, `log_`, `disc_` a cut with rings |
| snow, autumn | `frost.py` | `drift`, `pile` fallen leaves, `dry_` dry grass, `hips`; ramps `ICE`, `FALL` |
| boards, metal, pots, glass | `bits.py`, `yard.py` | `boards`, `strap`, `top`, `leg`, `jar`, `box`, `straw` |
| fences | `fence.py` | five kinds |
| machines | `machines1.py` to `machines5.py` | `planks`, `rod`, `block`, `hoop`, `rocks`, `arch`, `heat`; three pictures each: idle, at work, finished |
| rooms | `indoors.py`, then `seats beds tables shelves stoves tall store2 wallart roomwalls shopkit hole` | wood and cloth take any colour (`W1`, `C1` ramps), `shine` and `glow` for night. Pack with `pack_rooms.py` |
| bag pictures, 26 x 26 | `harvest.py` and the modules after it | `lay`, `orb_`, `tube`, `line_`, `spark`, `sticker`. `bigfish.py` shows how to get a finer, twice as large picture from the same drawing |

Ground, water, cliffs, paths and soil are painted by the game itself, in `src/06m*.js`. The same rules hold there.

## What each material needs

- **Leaves:** pick the leaf first (broad and shiny, narrow and grey, with teeth, in pairs). Outer ones first, young light ones in the middle. A hole in the middle of a plant is dark, a gap at its edge stays open.
- **Small flowers:** petals parted by one soft dot (`sep`). Give the flower's own line to `all_round(..., own_=(line,))`, or it gets a second one.
- **Many very small leaves** (crowns, feather leaves, stars): never one dark line per leaf, that turns into a dark blot. Lay them without a line, then one line round them all (`tuft_`).
- **Leaves that must be read one by one** (clover): set dot by dot.
- **Stone:** broken into planes, each plane one light. Cracks jump sideways and are never straight. Grey nearly neutral: a violet grey turns bright blue at night. The top is not white, white is snow.
- **Bark and old wood:** long plates that wander. Never rows of bricks. Thin wood has corners; without them it looks like a sausage.
- **Metal:** a dark band, a narrow bright one beside it, rivets.
- **Snow:** a cushion, thick in the middle and thin at its ends, with its own cool line (`'5468a0'`), blue in the shade. Snow on a bush lies on the leaves that look up.
- **Water:** its real edge is crooked; see "water" in the crumbs.
- **Red and white paint:** the light side is orange red, never white. Start at a light of .50, not .60: the first try of red steel always came out chalk white.
- **Something that stands in the world needs a small story you can see:** blinds half down like eyelids on a crane that is asleep, two yellow eyes in a pipe, tomatoes in an oil drum. One per thing.
- **Gold, glass, berries:** one spark at the upper left, light thrown back at the lower right.

**Trees.** Start with what makes this kind different: how the arms leave the trunk, how large the leaf is, what hangs. Write the plan once (trunk, arms, clouds of leaves) and draw all four seasons from it. Clouds are lit as one big ball each, then every leaf gets its own light edge and dark lower edge; the clouds on the right are darker. Dark holes between clouds make depth. Trunks get thinner upwards and stand on roots, never like a pipe. Leaf size is the best way to tell trees apart: 5 dots for a starfruit tree, 14 for cacao. Small flowers need a dark dot below them or nobody sees them. A solid cone of flowers looks like a toy fir; make it a loose spray.

**Houses.** First the person who lives there, then the shape: what would they have built, what did they repair themselves, what stands outside because it did not fit in? No two houses share a roof colour and a wall colour. A door is higher than a grown-up. One big roof shape that can be read from far away, then one surprise (a boat as a roof, a cake on the ridge, cats). Draw the house once; winter, night, ruin and building site come from the same drawing, so they always fit on top of each other.

## Seasons

A plant is not the same plant all year. Draw its seasons as their own pictures, with the season behind the name: `p/bushv_0` spring, `_2` autumn, `_3` winter. The name without a number is summer and is used when a season has none. Hydrangea: green young balls, blue and violet, faded rose, dry brown heads with white caps. Berries stay in winter, camellias flower in the snow, other bushes are bare twigs. Stone and wood get their snow by themselves (`snowLay` in `src/14z-two-seasons.js`).

## In the game

- **Packed is not shown.** Open the real screen where it belongs. Once 59 new bag pictures were ready and the game went on showing the old ones, because an older key came first.
- What shines at night is its own small picture, cut out of the drawing by `lit(function, box)` in `glow.py`. Windows, lamps, fire.
- A heap (shoes, umbrellas, glasses): one row after the other from the top down, each thing whole, no dark hole in the middle. A thin thing gets long lines along it, never dots: dots turn an umbrella into a corn cob.
- Doors, ceilings and ladders: measure against the person (76 dots) before you draw the rest.

- Pictures from the sheet `hand` carry `c.body = 2`: they show exactly the colours you painted, and the light engine leaves them alone. A picture made out of others must hand `body` on, or it gets hard stripes.
- Names: `p/` stands outside, `m/` stands on the farm, `f/` fence, `c/` crop, `w/` winter and autumn, `i/` item icon (26 dots square). A picture with an old name takes the place of the old one.
- The foot point in `pack_hand.py` is in dots of your canvas: the middle of its foot, where it touches the ground.
- A low plant in a field is at most 48 wide and 37 high, or it hides the row in front.
- Real sizes alone are too small (a hen could not be seen). The table of agreed sizes is in `docs/CRUMBS.md`.

## Do not

- Do not recolour everything with one filter and call it done.
- Do not say "drawn by hand" to the public: the drawings are written as programs, one by one. Do not say something looks right before you have seen it in the running game.
- Do not touch what the owner approved: the faces and bodies of the people, the six shop rooms, the agreed world look. Ask by showing a sheet.
- No durian, kampung or curry clichés. Fantasy is welcome when it has a use.
- No personal details, no keys and no pictures from other games in this repository. It is public.

## What is next

`docs/REVIEW.tsv` has one line for every picture, with the five marks. `python3 tools/review/mark.py` says how far we are. The newest crumb in `docs/CRUMBS.md` says what is in work right now. When you learn something new about drawing, write it into this skill.
