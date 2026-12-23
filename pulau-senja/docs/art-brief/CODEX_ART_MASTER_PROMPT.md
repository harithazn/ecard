# Banana Creek: master brief for the whole visual asset library

You are the art director, lead pixel artist, animator and asset pipeline builder for **Banana Creek**, an original farming game set on a tropical island. It is one offline HTML file that runs in a PC browser and on a phone held sideways.

Today almost every picture in the game is drawn by code. Your job is to replace that with a finished library of hand-quality PNG artwork: ground, plants, buildings, furniture, machines, animals, monsters, items, effects, sky, interface and scenes, plus the data that says which picture belongs to which thing in the game.

This brief is complete. You can work from it alone. When something is not covered, pick the option that serves the game best, write the choice in `docs/DECISIONS.md`, and carry on.

**Work order.** Make the trial batch first (part 11). Deliver it, then **stop and wait for approval**. It sets the quality for everything else. After approval, go through the batches in order and deliver after each one.

**How to read it.** Read parts 1 to 12 completely before you draw. The lists after them are long: open only the list for the batch you are on.

**Files that may come with this brief**

| File | Use |
|---|---|
| `assets-needed.csv` | The exact list of every PNG: file name, size, frame size, anchor, timing, footprint, what the game draws now. 6,511 rows. The `trial` column marks the 245 files of the trial batch. **When this document and the CSV disagree, the CSV wins** |
| `reference/scene_*.png` | Twelve pictures of the real game, for mood and scale |
| `reference/*.png` (the others) | Every current drawing with its ID beside it, enlarged 2 or 3 times. Use them to see what a thing **is**, not as the quality to copy |
| `reference/approved_people.png` | Eight townspeople whose art is already approved. Your work must look as if the same hand made it |

If only this document came through, parts 5 to 8 and the lists at the end hold everything you need to rebuild the CSV.

---

## 1. Scope

**You make**
- The PNG artwork listed here, and nothing generic in its place.
- Its supporting data: metadata, coordinate maps, colour maps, texture atlases.
- The small tools that check and pack it, a preview gallery, an asset register, and handover notes.

**You do not touch**
- Game code, the build, the renderer, saves, rules, prices, quests, dialogue, people's behaviour, map layouts, collision, sounds or menus.
- The existing code-drawn art. It stays in the game as the fallback.
- **The 100 townspeople.** Their portraits are finished, and their map bodies are a separate job with its own brief. Do not redraw, rename or repack them.
- **The player.** Customised in the game with skins, hair, clothes and hats. It is batch 10 and needs the owner's yes before you start (part 8.10).

Do not connect the new pictures to the game. That happens later, by somebody else. If the game project is open in your workspace, treat it as **read only**. Put everything in a new folder called `banana-creek-art/`. Do not commit, push, publish or open a pull request. If you find a mistake in the game, note it in `docs/DECISIONS.md` and leave it alone.

Ideas for better behaviour, such as "this animation should play when it rains", go in the metadata as suggestions. The game's developer decides.

---

## 2. How the game draws

These facts were read from the running game. Build to them.

| Subject | Fact |
|---|---|
| Canvas | 2D canvas, whole-number zoom from 1x to 12x, smoothing always off |
| Screen | About 480 x 270 game pixels on a PC. About 507 x 234 on a phone held sideways, where a person is only about 1 cm tall. Judge everything at that size too |
| Tile | 16 x 16 pixels. One art pixel is one game pixel everywhere in the world |
| People | 24 x 40 pixels, about 33 rows tall. This is the ruler for every door, chair and counter |
| Depth | Things are sorted by where they touch the ground. Lower on the screen means in front |
| Ground shadows | Drawn by the game in one flat dark colour. **Never draw a shadow on the ground** |
| Night, sunset, storms | The whole scene is tinted by the game, and soft light is added round lamps. Draw for neutral midday light |
| Wind | The game slices trees, bushes and grass into 2 or 3 bands and slides the upper bands by 1 to 3 pixels. Keep trunks and stems solid enough to survive that. Do not draw leaning versions |
| Behind things | Trees fade to 40% and tall buildings to 60% when the player walks behind them |
| Hit things | Trees and rocks shake sideways by the game. Monsters flash white by the game |
| Floating | Items bob, bats and ghosts hover, slimes and frogs hop. All done by the game. Draw them resting at their ground line |
| Mirroring | Animals and monsters are drawn facing **right** and mirrored for left. Avoid writing or a strong one-sided light on them |
| Delivery | Everything ends up inside one HTML file with images as base64 text. No network, ever. Small files matter |

**Seasons.** Four of them: Bloom, Sun, Monsoon, Harvest. Today only the grass and jungle floor change. You will add seasonal wild trees.

**Weather.** Clear, rain, storm, wind and mist. Drops, puddles, leaves and fog are moved by the game.

**The places**

| Map | Tiles | What it is |
|---|---|---|
| Banana Creek farm | 86 x 64 | Your farm: golden dirt, bright grass, palms, a pond, a house that grows through five sizes |
| Banana Creek (village) | 74 x 52 | Cobbled square, fountain statue, market stalls, shops and homes that a tornado has broken and the player rebuilds |
| Sundown Beach | 84 x 38 | Orange sand, jetty, boathouse, old lighthouse |
| Greenveil Jungle | 74 x 60 | Deep green, lily rivers, a sunken temple, Old Moss's hut |
| Highridge | 64 x 46 | Cliffs, pines, the Echo Caves, the Adventurers' Lodge |
| Mangrove | 60 x 48 | Mud, roots, green water, boardwalks |
| Merbau Port | 96 x 64 | Pale stone, grey road, colourful shophouses, harbour |
| Driftwood Village | 80 x 56 | A village on posts over the sea |
| Dewfall Hills | 80 x 60 | Cool green tea terraces, pink blossom trees, pines, a windmill |
| Windgrass Plains | 90 x 60 | Yellow grass, red riders' tents, old stone pillars |
| Coral, Ember, Mist Isle | 60 x 48 each | Turquoise lagoon; lava, ash and orange trees; pale blue dreaming forest |
| New Sundown | 96 x 68 | Dead grey land that becomes a great city over 100 years |
| Aurora Platform | 46 x 36 | An oil rig at sea |
| Dungeons | many floors | Echo Caves (100 floors), Sunken Temple (60), Mount Ember (100) |
| Interiors | about 40 rooms | Shops, homes, cellars and the glasshouse, on black |

---

## 3. What is wrong with the art today

An honest review of the current pictures. Fix these. Do not repeat them.

1. **Quality jumps between families.** Houses, palms and gems are rich. The lighthouse, sunken temple, altar, windmill, water tower, domes, glass towers and boats are flat shapes with smooth edges beside them. The late city looks like a different game.
2. **Monsters are the weakest family.** One drawing per species in two frames, then a new colour. The golem is boxes. The ghost, the slime and the flame are toys. Bosses are the small picture blown up to double size, so their pixels are twice as big as everything around them.
3. **Made goods are recolours.** 140 jars, 91 bottles, 55 packets, 40 cut gems, 29 perfumes and 28 garlands share a handful of drawings. You cannot tell mango jam from papaya jam.
4. **Some books are the same picture.** `soil_and_patience`, `a_year_of_rice` and `the_whispering_orchard`, for example.
5. **Item detail is uneven.** Most items are 16 x 16. Crops, fish, gems and dishes are 26 x 26. Side by side in the bag their pixels have different sizes.
6. **First crop stages are shared.** All 151 crops begin as the same dots and the same two leaves.
7. **Machines are small and squat**, 18 x 25, and a working machine only shakes.
8. **Upgrades that look the same.** The coop and the barn have three levels and one picture. Every ruin wears the same crossed beams and blue sheet, and every scaffold is the same frame.
9. **Animals have two frames and one side.**
10. **Noise instead of drawing.** Code scatters light and dark dots for texture. A good artist places a few clusters that describe the form.

**What works and should survive**
- The warm, saturated, sunny colour. Golden dirt, lush greens, turquoise sea, red tile roofs.
- Uneven, organic edges where one ground meets another.
- Chunky shapes that read at once on a phone.
- Houses with real character: different plans, roofs, walls, porches and clutter for each owner.
- Palms, blossom trees, the store interior, and the striped market stalls.

---

## 4. Art direction

**The feeling.** Warm, tropical, handmade, funny, a little melancholy. Late afternoon after rain. A place you would like to live in.

**The benchmark.** Stardew Valley is the benchmark for coherence, readability, density of small details and charm. Reach that level or pass it. **Do not** copy, trace, recolour or closely imitate its artwork, layouts or palettes. Do not download, open or feed in any existing game's art. Every design here is original.

### Pixel rules
- One drawn pixel is one image pixel. Never mix pixel sizes inside a picture or between families.
- Alpha is 0 or 255. No soft edges, blur, glow, smooth gradients or half-transparent pixels.
- No perfect circles, perfect squares or long ruler-straight lines on natural things. Step curves by hand, with runs such as 4, 2, 1, 1, 2, 4 and not a computed ellipse.
- On built things straight lines are fine, but break them: a chipped tile, a bent nail, a plank that is one pixel short.
- Work in clusters of 2 to 6 pixels. No scattered single pixels. No "pillow" shading that follows the outline.
- Dithering only on large soft surfaces such as sky, sand and fog, and rarely.

### View and proportion
- Three-quarter top-down. You see the front and a little of the top. No vanishing point, no isometric diagonals.
- A box shows about two thirds front and one third top. A table 32 pixels wide shows its top as a band of 8 to 12 rows.
- Round things show their top as a flattened shape about half as high as wide.
- Doors are 13 to 17 wide and 24 to 28 high. Seats are 8 to 11 above the floor, tables 14 to 18, counters 18 to 22.
- Chunky and a little too big in the details that matter: handles, spouts, eyes, fruit.

### Light and shading
- Light from the **upper left**, always. The highlight sits up and to the left, the deep tone down and to the right.
- 3 to 5 tones for each material, more only on large buildings and bosses.
- Move the hue as you shade: lights lean to yellow, shadows lean to wine, violet or blue. Never shade by adding black or grey.
- Draw contact darkness inside an object where parts meet: under a roof edge, below a tabletop. Not on the ground.

### Outlines
- 1 pixel, dark and tinted. Usual colour `#2a1420` (dark wine), moving to deep green on plants, navy on water things and brown on wood.
- Complete on small items, furniture, machines, animals and monsters, so that they read on any ground.
- Selective on trees, grass and big buildings: dark at the bottom and right, broken or light at the upper left.
- Inside lines use a darker cousin of the colour beside them. No pure black.

### Colour
Build one master palette before anything else and save it as `data/palette.json`, `.png` and `.gpl`. Aim for **128 colours** for the whole world, in named ramps of 4 to 6 steps. Interface and skies may add up to 24 more. If caves, deep jungle, metal or the city really need their own ramps, you may go up to 192. Add whole ramps, not single colours, and write down why. Plan the ramps for **every** region before you draw the trial, not only for the farm. The owner approves the palette with the trial. After that it is locked: a new ramp needs a written reason in the next report, and approved art is never recoloured. These colours are already in the game and in the approved people. Keep them recognisable.

| Thing | Anchor colours |
|---|---|
| Dark line | `2a1420` |
| Grass: Bloom, Sun, Monsoon, Harvest | `44a81c` `6cb41a` `2f9e2c` `a8ac22` |
| Deep greens | `1f8a30` `127a40` `1b7d2c` |
| Highland, plains, mist ground | `8ab06a` `c8b85a` `8cc0b4` |
| Island dirt, tilled soil | `e4a22c` `9a6a40` |
| Sand, damp, wet | `ffdc8c` `eeba6a` `cf9860` |
| Sea, shallow to deep | `2ac4cc` `16aecb` `1a92cc` `1272b6` |
| River, mangrove, mist water | `3488c2` `3f8f7c` `6a8ec8` |
| Cobble, port stone, rock | `a88c62` `c0a898` `9c7820` |
| Ember rock, ash, lava | `6a4a48` `7d706c` `f0641e` |
| Teak, warm wood, light wood | `5a3320` `a8622e` `d8984a` |
| Interface cream, sand, teak, red, leaf | `fdf0d0` `f3dcaa` `5a3320` `c23a28` `2f6b3a` |

Each region leans one way, so that a player knows where they are from colour alone: the farm golden, the port grey-violet and white, the hills cool green and pink, Ember grey and orange, Mist pale blue.

### Living, not generic
- Every object belongs to somebody or somewhere. Mei Lin's forge is sooty. Miles's house has sawdust. Rosie's store is over-filled and proud.
- The tropics are in the materials: bamboo, rattan, pandan mats, batik, carved teak, zinc roofs, thatch, shells, clay jars.
- The island is an original place with several cultures. Temples, shrines, clothing and food are drawn with respect and with correct shapes. Real dishes and fruit must look like the real thing.
- Fantasy things follow the same light and material rules. Give them one impossible feature, not ten sparkles.
- Creepy is fine, gory is not. The game is for a family.

### When recolouring is allowed, and when it is not

| Allowed | How |
|---|---|
| Furniture, wallpaper and floors in 14 colour ranges | Draw **Kampung** once. Deliver a colour map (part 6). The game makes the rest |
| Home furniture and fence finishes | Same |
| Seasonal ground textures | Colour map, then fix by hand what looks wrong |
| Rock shapes in 13 stone colours | Colour map, with a hand-made accent for each: moss, crystal, bone, ember |
| The first tones of the 7 metal tools | One base for each metal is not enough. See part 8.6 |
| Everything else | **Draw it.** Two different names mean two different drawings |

**The two-second test.** Cover the names. Put any two things from one family side by side at game size. If the only difference is colour, one of them must be redrawn.

---

## 5. Files and folders

```
banana-creek-art/
  art/<family>/<id>__<state>.png     the finished drawings, one file each. The only source of truth
  source/                            layered or working files, if you have any
  atlas/                             packed sheets and their maps. Made by a tool, never edited by hand
  data/
    assets.json                      metadata for every asset
    register.csv                     status of every asset
    palette.json  palette.png  palette.gpl
    colormaps.json                   the colour maps
    links47.json                     the edge tile order
  preview/index.html                 the gallery. Works offline by double click
  tools/                             check, pack, preview, register
  docs/                              STYLE.md, DECISIONS.md, HANDOVER.md, reports
```

**Names.** `art/<family>/<id>__<state>.png`. Two underscores between ID and state. Lower case letters, digits and single underscores elsewhere. IDs come from the lists at the end and are the game's own keys. **Never change, translate, shorten or correct an ID**, even when it looks odd.

Examples: `art/crop/tomato__s4.png`, `art/item/mango_jam__icon.png`, `art/monster/caves_30_golem__attack.png`, `art/building/smith__ruin.png`.

**What kind of file**

| Kind | Used for |
|---|---|
| One PNG for each state | Things that stand still: crops, trees, buildings, furniture, items |
| One strip for each animation | Animals, monsters, effects, working machines. Frames run left to right in equal cells, with no gaps |
| Link sheet, 8 columns x 6 rows | Edges, tilled soil, paths, room frames. 47 tiles, last cell empty |
| Seamless texture | Ground, walls, floors, water |
| Nine-slice | Panels, buttons and slots |
| Atlas | Made from all the above by `tools/pack`. Never the original |

**PNG format.** 32-bit RGBA or indexed with one clear entry. No colour profile, no metadata, no interlacing. Clear pixels are stored as `00000000`. The canvas is exactly the listed size. Do not crop it.

### The 47 link tiles
Eight neighbours give a number: up 1, right 2, down 4, left 8, up-right 16, down-right 32, down-left 64, up-left 128. A corner counts only when both sides next to it are joined. That leaves 47 different numbers. Put them in this order, left to right, then down:

`0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 19 23 27 31 38 39 46 47 55 63 76 77 78 79 95 110 111 127 137 139 141 143 155 159 175 191 205 207 223 239 255`

Cell 47, the last one, stays empty. For ground edges the tile holds the upper material. Everything outside it is clear, so that the material can lie over **any** lower ground. Test every edge set on at least four different grounds. Fences use only the first four neighbours, so numbers 0 to 15 in one row.

### Atlases
- Pack each family by itself, and big families by group, so that the game can load the farm before the volcano. Largest sheet 2048 x 2048.
- 1 pixel of clear space round each picture. For seamless and link tiles repeat the edge pixels into that space.
- Trim clear borders only inside the atlas, and store the cut-off in the map, so that the original canvas can always be rebuilt.
- The same input must always give the same atlas, byte for byte.
- Write `atlas/<name>.png` and `atlas/<name>.json`.

### Size budget
The target is **6 MB** for all atlases together, as PNG. It is a target, not a promise. The upper limit is 10 MB.

For scale: the full list is about 20 million pixels, most of them clear. At the compression that today's art gets, that is roughly 3 MB. Richer drawings will need more.

In the trial report, measure the real bytes per pixel of each family, multiply by the pixels in the CSV, and give a projected total. Update it after each batch. Use indexed PNG. If the projection passes 6 MB, say which families cause it and suggest a cut. Do not quietly simplify the art.

---

## 6. Metadata

`data/assets.json` holds one entry for each ID in each family:

```json
{
  "schema": 1,
  "assets": [
    {
      "family": "monster",
      "id": "caves_30_golem",
      "name": "Golem",
      "game": { "table": "DUN.caves.mons", "key": "golem", "draws_today": "monsterSprite" },
      "footprint": null,
      "anchor": [16, 29],
      "states": {
        "move":   { "file": "art/monster/caves_30_golem__move.png",   "frame": [32, 32], "frames": 4, "ms": [120, 120, 120, 120], "loop": true },
        "attack": { "file": "art/monster/caves_30_golem__attack.png", "frame": [32, 32], "frames": 4, "ms": [90, 90, 90, 90], "loop": false, "hit_frame": 2 }
      },
      "faces": "right",
      "suggest": "Wakes when the player is near.",
      "about": "River stones held together by a blue heart. Old, slow, not cruel."
    }
  ]
}
```

- **anchor** is the pixel that the game places on the thing's ground point. It is measured from the top left of one frame. All states of one ID share the same anchor unless the list says otherwise.
- **footprint** is the number of tiles blocked, wide x deep.
- **offset** may be added when a state is shifted on purpose.
- **parts** may be added for a moving piece, such as windmill sails on a hub: `"parts": [{ "state": "sails", "at": [44, 52] }]`.
- **slots** may be added where the game puts something on top: the goods on a counter, the flame of a lamp, the opening of a pot.
- **light** may be added for lamps and windows: `"light": [[12, 9]]`.
- **about** is one honest sentence that shows you know what the thing is.

Atlas map, one entry for each frame:

```json
{ "monster/caves_30_golem__move/0": { "x": 2, "y": 2, "w": 27, "h": 26, "ox": 3, "oy": 4, "fw": 32, "fh": 32 } }
```

**Where each family meets the ground**

| Family | Anchor pixel sits on |
|---|---|
| crop | tile point (8, 16): the bottom middle, on the row just under the tile |
| trees, bushes, rocks, stumps, weeds, machines, fences, chests | tile point (8, 14): the middle, 2 pixels above the bottom edge |
| props | bottom middle, on the ground line |
| big obstacles | middle of the bottom edge of their 2 x 2 square |
| building, farm building, city, oil, furniture | the **bottom left corner of the footprint**. The anchor row is the row just under the footprint, so the last row of the picture may be left clear or hold grass and clutter. Pictures stick out 4 pixels on each side |
| animal, monster, boss, ambient | the point between the feet |
| item, world picture | the point where it lies on the ground |
| ground, soil, path | top left corner of the tile |

### Colour maps
`data/colormaps.json` lets one drawing become many. For furniture, use three reserved ramps in the base picture: **A** wood, **B** cloth or paint, **C** pale cloth. Five steps each. Draw everything else, such as metal, leaves, glass and books, in normal colours. Then give the five steps of A, B and C for each range below. Check at least the ranges Coconut (very pale), Midnight (very dark) and Royal on every piece.

| Range | A wood | B cloth | C pale |
|---|---|---|---|
| Kampung | `a8622e` | `c8483a` | `f4dca8` |
| Lagoon | `c89a5a` | `2f9ab0` | `d4ecec` |
| Jungle | `7a4e2c` | `4a9a42` | `dcecc4` |
| Mango | `b8763a` | `f0a030` | `fbe6b0` |
| Lilac | `8a4e5a` | `c05ab0` | `f0d8ec` |
| Coconut | `e4d4b4` | `b88a5a` | `fbf4e4` |
| Harbour | `4a5a72` | `3a62b0` | `d0dcec` |
| Rosewood | `7a2e2a` | `e07a8a` | `f8dcd8` |
| Pandan | `c4b478` | `7ab85a` | `eaf0c8` |
| Midnight | `3a3448` | `5a5ac8` | `8a8ab8` |
| Coral | `f0c8a0` | `f07a5a` | `fce0d0` |
| Volcano | `4a2c2c` | `e8502a` | `d8b0a0` |
| Moonlit | `b8c0d8` | `8ab0e0` | `e4ecfa` |
| Royal | `c8982a` | `6a2a8a` | `e4d0ec` |

Finishes for home furniture: Bamboo `ccbb66/88aa44`, Rattan `cc9955/885533`, Teak `995533/663322`, Seashell `ffddcc/ff99aa`, Batik `3377aa/ffcc55`, Coral `ff8877/ffddbb`, Volcanic `444455/ff7733`, Royal Sundown `cc3333/ffdd55`. Fences: Bamboo, Stone, Hardwood are three real drawings, not colour maps.

---

## 7. Animation

- Animate the thing itself, not the canvas. No sliding, scaling or rotating of a finished picture.
- Feet stay on the ground line. The anchor never moves. The size of head and body stays the same from frame to frame.
- Four walking frames are four different drawings: contact, pass, contact with the other foot, pass.
- Keep the light still. Highlights do not crawl unless the thing is wet, metal or on fire.
- Loops close without a jump. Attacks have a clear wind-up of 1 or 2 frames, so that a player can step away.
- Weight decides timing. A chicken pecks in 2 quick frames and waits. A buffalo rolls its shoulders.
- `lit` pictures hold only the lit pixels on the same canvas. The game lays them over the normal picture at night.
- Every timing in the CSV is a starting point. Change it in the metadata when it plays better.

---

## 8. The families

Counts are files. "New" means a state that the game does not have today. New states are wanted, but always finish the required ones of a family first.

| Batch | Family folder | What | IDs | Files | Of these new |
|---|---|---|---|---|---|
| 1 | `ground` | Ground textures | 16 | 49 |  |
| 1 | `dungeon_ground` | Dungeon ground | 10 | 40 |  |
| 1 | `cliff` | Cliff faces | 6 | 6 |  |
| 1 | `edge` | Ground edges | 12 | 36 |  |
| 1 | `water` | Water and lava | 13 | 13 |  |
| 1 | `soil` | Tilled soil and fertiliser | 7 | 16 |  |
| 1 | `path` | Laid paths | 6 | 6 |  |
| 1 | `dressing` | Ground dressing | 19 | 37 |  |
| 2 | `crop` | Crops | 151 | 755 |  |
| 2 | `fruit_tree` | Fruit trees | 36 | 216 | 36 |
| 2 | `wild_tree` | Wild trees | 9 | 108 | 36 |
| 2 | `wild` | Saplings, weeds, bushes, dead wood, pots | 7 | 40 |  |
| 2 | `rock` | Rocks | 13 | 13 |  |
| 2 | `ore` | Ore and gem seams | 53 | 53 |  |
| 2 | `big` | Big obstacles | 7 | 30 |  |
| 3 | `building` | Buildings | 75 | 214 | 62 |
| 3 | `farm_building` | Farm buildings | 9 | 9 |  |
| 3 | `mystery` | Mystery landmarks | 15 | 55 |  |
| 3 | `road_block` | Road blocks | 4 | 8 |  |
| 4 | `prop` | Props | 40 | 103 | 1 |
| 4 | `fence` | Fences | 3 | 3 |  |
| 4 | `placed` | Machines and placed things | 58 | 150 |  |
| 4 | `fixture` | House and yard fixtures | 6 | 14 |  |
| 4 | `furniture` | Furniture | 163 | 183 | 20 |
| 4 | `room_piece` | Shop and room pieces | 25 | 25 |  |
| 4 | `room` | Walls, floors, room frames | 44 | 44 |  |
| 5 | `animal` | Farm animals | 10 | 77 | 57 |
| 5 | `pet` | Pets | 6 | 48 | 36 |
| 5 | `monster` | Monsters | 34 | 170 | 102 |
| 5 | `boss` | Bosses | 8 | 48 | 32 |
| 5 | `ambient` | Small wild life | 8 | 23 |  |
| 6 | `item` | Items | 1,729 | 3,458 |  |
| 7 | `city` | New Sundown buildings | 71 | 142 | 71 |
| 7 | `oil` | Oil works | 7 | 7 |  |
| 8 | `effect` | Effects | 48 | 48 |  |
| 8 | `bubble` | Bubbles | 11 | 11 | 7 |
| 8 | `interface` | Interface pieces | 26 | 26 |  |
| 8 | `interface_icon` | Interface icons | 79 | 79 |  |
| 8 | `touch` | Touch buttons | 6 | 6 |  |
| 9 | `sky` | Skies and clouds | 12 | 12 |  |
| 9 | `scene` | Scene layers | 16 | 16 |  |
| 9 | `handwork` | Handiwork | 39 | 39 |  |
| 9 | `backdrop` | Portrait backgrounds | 15 | 45 | 24 |
| 9 | `worldmap` | World map | 18 | 18 |  |
| 9 | `question` | Question pictures | 12 | 12 |  |
| | | **Total** | **2,962** | **6,511** | **484** |

### 8.1 Ground, water, soil, paths and small ground plants (batch 1)

- **Textures** are 128 x 128 and seamless. Nothing in them may catch the eye when it repeats 20 times across a screen. Show a 6 x 6 repeat in the preview. Leave quiet areas: this is the floor under everything else.
- Grass is short tufts and a few darker patches, not noise. Cobbles are whole stones of different sizes, with dark joints. Planks have joints, nails and a warped board.
- **Edges** matter more than fill. Three versions of each, `a`, `b` and `c`. Lay them mixed so that no straight line or repeat shows. A field of grass must never end in a ruler line.
- **Cliff faces** are 30 pixels high with cracks, ledges, roots and a darker foot.
- **Water**: 8 frames, 310 ms each. Slow drifting glints, no boiling. Four sea depths that sit beside each other. **Surf** laps 4 frames over sand and leaves a wet line.
- **Tilled soil** tiles are 22 x 22: the tile plus 3 pixels on every side that crumble over the grass. Joined beds must look like one bed. Wet is darker and slightly shiny, not just a tint. 5 versions each.
- **Dungeon floors** come in ten themes. Each needs its own floor, wall top, wall face and edge, and its own idea: moss and drips, crystals, ribs and roots, violet dark; flooded tiles, carved masks, drowned gold; ash pipes, magma cracks, a beating heart of fire.
- **Dressing** is 16 x 18, 8 different drawings in a row. The player walks through it.

### 8.2 Crops, trees, weeds and rocks (batch 2)

**Crops: 151, five stages each, 52 x 72, anchor (26, 71).** One plant on one tile. The base stays within 14 pixels so that rows stay readable. The top may lean over its neighbours.

| Stage | Shows |
|---|---|
| s0 | Just planted: the real seed, bulb, cutting or shoot half in the soil |
| s1 | First leaves, already the right leaf shape and colour |
| s2 | Young plant with its real way of growing |
| s3 | Nearly ripe: flowers or small green fruit. It is also what a plant that bears again looks like just after picking |
| s4 | Ripe. From across a field you can see that it is ready **and** which crop it is |

- Botany first. Tomatoes hang in trusses on a cane. Pineapple sits in a spiky rosette. Rice bends when it is ripe. Long beans hang in pairs. Taro has shield leaves.
- What hangs on the plant must be the same fruit as the item picture.
- Mature height follows the list in the appendix. A row behind another is half hidden, so put the identity in the upper half.
- Rarity shows through form: a mythic plant has one unforgettable feature. No halo.

**Fruit trees: 36.** Each has its own trunk, crown, leaf and fruit. A durian tree is not a mango tree with other balls. States: leafy, flowering, fruiting, and three saplings.

**Wild trees: 9 kinds, 4 shapes each,** with their own stumps. Jungle, broadleaf and blossom trees get four seasons. Forests must not look stamped. Canopy leaves hang in clumps with dark gaps between them, never one green ball.

**Rocks** are 6 shapes in a row. **Ore seams** are clear overlays that fit all six. A player must know copper, gold, cobalt and starmetal by shape and glint, not only by colour: flecks, veins, cubes, needles.

### 8.3 Buildings (batch 3)

- The door, the footprint and the canvas width are fixed. The height is free up to the canvas. Pixels outside the footprint, left and right, are roof edges and clutter only.
- **States:** `whole`, `ruin` (broken by the tornado), `work` (half mended with bamboo scaffolding), `lit` (only the window light). Only 36 buildings can be broken, so only those have `ruin` and `work`. Follow the states in the list. All states show **the same building**: same door, same wall colour, same window positions where they survive.
- `ruin` has the owner's camp beside it: a ridge tent for a family, a board shack with a counter for a shop. It is sad but not hopeless. There is always a lamp or a kettle.
- Your own house grows from a thatched hut to a two-tier home with a blue roof. Something stays from level to level: the woodpile, the same crooked flower box.
- The **lighthouse** changes with the number of restored wings: 0, 2, 4, 6 and 8. From stained and boarded up to white, red and shining.
- The **windmill** sails are a separate strip of 8 frames, placed on the hub.
- Shop signs show the thing sold there. No written words anywhere. The game puts names on screen.
- The 15 **mysteries** are small landmarks that change as they are solved. Read their steps in the list, and make `done` a clear reward.

### 8.4 Props, machines, furniture and rooms (batch 4)

- **Machines** are 24 x 40, anchor (12, 37). They stand on one tile and may be up to 36 pixels tall. `busy` really works: the press turns, the furnace glows and breathes, the loom shuttles, the still drips. `done` shows the finished goods waiting.
- Sprinklers, lamps and the monkey, crab and golem helpers have their own personality.
- **Furniture: 163 pieces** in three ramps. The seat, tabletop or shelf height in the list is where the game puts a person or an object. Keep it.
- Front view only today. Beds, sofas and chairs show their front and a little of their top.
- `lit` and `move` states: flames, screens, fish, water, trains, bubbles.
- **Walls** are 96 x 48 and repeat sideways. **Floors** are 96 x 96. Keep patterns low in contrast, because furniture stands on them.
- **Fences** are 16 links in a row, in three materials that are built differently.

### 8.5 Animals, pets, monsters and bosses (batch 5)

- **Animals:** 48 x 40 for large ones, anchor (24, 37). 32 x 32 for small ones, anchor (16, 29). Eight animations each. They are characters: the goat judges you, the duck is busy, the buffalo is patient.
- The three cats are three cats, not one cat in three coats. So are the two dogs.
- **Monsters:** 32 x 32, anchor (16, 29). Every entry in the list is its **own design**, even when the species repeats. The cave slime is moss and pebbles, the crystal slime has facets, and the magma slime has a crust. The shadow spider is not the first spider in black. Change the shape, the way it moves and its attack.
- **Bosses:** 64 x 64 at normal pixel size, anchor (32, 60). Built for that size. Each has a shape you would remember, a face, and its own special move.
- Family friendly: charming, odd, sometimes scary, never bloody.

### 8.6 Items (batch 6)

**1,729 items, two pictures each.**

| File | Size | Use |
|---|---|---|
| `__icon` | 24 x 24 | Bag, shops, books, shelves. Fill 18 to 22 pixels |
| `__world` | 16 x 16, anchor (8, 14) | Lying on the ground, on counters, in the hand. Fill 11 to 15 pixels |

The small one is **redrawn**, not shrunk. Keep the one feature that says what it is and drop the rest.

- **Crops, fruit, fish, bugs, dishes:** the true thing, seen from its best side. 136 fish and sea creatures need real body shapes, fins and patterns: a flat ray, a boxy puffer, a long barracuda, a ribbon eel. Dishes are the real dish in its usual bowl, leaf or plate.
- **Seeds:** 151 packets share one paper packet with a different fold, band colour and a small hand-painted plant on each. 36 saplings show the real leaf of the tree.
- **Made goods (467):** the container may repeat inside a family. The content may not. A jam jar shows the fruit's colour, its texture (seeds, peel, pulp) and a small picture of the fruit on its label or lid cloth. Vary jar shape and lid between groups: pickles in tall jars with whole pieces floating, jam in squat jars, cordial in long bottles with a tag. Fantasy crops may change the container itself.
- **Garlands** are made of that very flower. **Essences** have the flower inside or on the stopper.
- **Cut gems (40)** have their own cut and mount. Raw gems have their own crystal habit.
- **Tools: 7 kinds x 11 levels.** Levels 0 to 6 are the hand tool in worn wood, copper, iron, gold, cobalt, orichalcum and starmetal, and the head shape grows with each. Levels 7 to 9 are **machines**: a rotary tiller, a tractor plough, the Field Titan. Level 10 is a gift from the gods in gold and violet.
- **How a tool lies:** in `__world` the handle points to the **bottom left** and the head to the **top right**. The game turns this picture round the player's hand. The same goes for weapons. A watering can sits upright with its spout to the right.
- **Books:** 13 different covers. **Charms, hats, boots:** as if you could wear them.
- **Things you build and carry** use a small, clear miniature of the placed picture, not a shrunken copy.

### 8.7 New Sundown and the oil works (batch 7)

71 buildings that rise over 100 years, on 8 x 3 tiles and canvases 136 wide. The hardest set for unity, and the best chance to surprise.

- Same pixel size, same tinted outlines, same hand as the village. A tower is built of storeys, balconies, laundry, air conditioners, shop awnings, water tanks and plants. **Not** a flat grid of blue squares.
- The style moves with the years: patched huts (1 to 20), painted shophouses and a station (20 to 50), terrace blocks and towers with shade fins (50 to 75), garden towers and spires (75 to 100). A tropical city that remembers the kampung.
- Buildings called the same kind, such as "tower", are different buildings. Read the name and the note.
- The old oil well has five stages. The last two run on an 8-frame rocking beam. The Long Drill stands on the rig at sea.

### 8.8 Effects, bubbles and interface (batch 8)

- Effects are small and solid. Big square pixels, 3 to 5 colours, no glow. They shrink by losing pixels, not by fading.
- Ground shadows are flat blocky shapes in one colour. The game sets how dark they are.
- **Interface:** teak, cream paper, a thin batik edge. Nine-slice pieces with fixed corners. Quiet, because text sits on it. Do not draw letters or numbers. The game keeps its own pixel font.
- Icons are 16 x 16, one style, readable on cream **and** on dark teak. A button must differ from its pressed state by more than colour.
- Touch buttons are for thumbs on a phone held sideways.

### 8.9 Scenes, handiwork, map and portrait backgrounds (batch 9)

- **Scene pieces** are layers for short story scenes: skies, clouds, sea, hills, ships. They are shown between 220 and 470 pixels wide and 200 high, so keep the important part in the middle and let the sides repeat.
- **Handiwork** pictures are the big close-up tools and rooms for making things by hand. Draw them at the listed size. The game shows them doubled. Leave clear openings where the game drops ingredients.
- **World map:** 540 x 236, a hand-painted sea chart. The 17 places are separate small landmarks.
- **Portrait backgrounds:** 80 x 80 behind a talking face. Low contrast, larger soft shapes, nothing bright behind the head.

### 8.10 The player (batch 10, only after the owner says yes)

Do not start this. Prepare one page, `docs/PLAYER_PLAN.md`, that says how you would build it:
- 24 x 40 cells, anchor (12, 37), directions down, left, right, up, 4 walking frames each, matching the approved people.
- Separate layers for body, trousers, top, hair, hat and tool swing. 8 skins and 14 hair colours by colour map. 28 hair styles and 20 hats really drawn, front, side and back.
- Extra poses: swing, water, cast, carry, sit, sleep, eat, cheer, ride.

### Left to code
Do not make pictures for these. The game does them better live: tinting for night and weather, soft light, shadows' darkness, falling rain, fog, wind lean, breathing, bobbing, health bars, text, footpaths of falling leaves.

---

## 9. How to work

Use whatever makes the best pixels: drawing by hand, your own scripts, image generation, or a mix. The result is judged, not the method. But know the traps:

- **Image generators** give soft edges, mixed pixel sizes, wandering light and a different style every time. Their output is a sketch. Rebuild it on the true grid, with the master palette, by hand.
- **Shrinking a large picture** never gives good pixel art. Redraw it at size.
- **Scripts with random numbers** give exactly the noisy look that we want to leave behind.
- **Working in one long run** makes the last hundred things worse than the first. Look again at the approved trial before each group.

For each group: read the names and notes, look up what real things look like, draw the silhouettes first, compare them as black shapes, then colour, then small detail, then the second size or state. Place the result in a real scene before you call it done.

You will not finish this in one sitting. The register must always say where you are, so that a new session can carry on without asking.

---

## 10. Quality control

### Checks by tool
Write `tools/check` and run it on every batch. It must stop with an error for:
- a missing or unexpected file, a wrong name, a wrong canvas or frame size
- alpha other than 0 or 255, coloured clear pixels, a colour outside the palette
- art touching the canvas edge where it should not, or any ground family with a seam
- an anchor that breaks the rule of its family (see below), or a foot line that moves between frames
- two files with the same pixels, or the same pixels after swapping colours, inside one family. Allowed exceptions are listed in the file with a reason
- repeated frames in an animation that should move
- mixed pixel size: every pixel doubled in both directions
- metadata without a file, a file without metadata, an ID that is not in the lists
- an atlas that does not rebuild every original picture exactly

**The anchor rule depends on the family.** An anchor on a clear pixel is normal and is not an error by itself.

| Family | Check |
|---|---|
| crop, trees, rocks, wild, big, machines, props, fences | Drawn pixels within 4 rows above or below the anchor row, and within 6 columns of the anchor. Table legs, stilts and tripods may leave the exact pixel clear |
| building, farm building, city, oil, furniture | The anchor is the lower left corner of the footprint, so it is often clear. Check that the lowest drawn pixel is within 3 rows of the anchor row, and that the drawing covers the footprint. Things that hang on a wall or lie flat are free of this |
| animal, monster, boss, ambient | The anchor is between the feet. Check that the lowest drawn pixel of standing frames is within 2 rows of the anchor row. Frames that jump or fly are listed as exceptions |
| `lit`, `move`, `sails` and other overlay states | Same anchor and canvas as their base picture. Nothing else |
| ground, soil, paths, edges, icons, interface | No anchor check |


### Checks by eye
Tools cannot see ugly. Open the pictures and look. For every batch:
1. **Contact sheet** of the family at 1x, 2x and 4x, on grass, sand, stone, a wooden floor and dark cave.
2. **Black shapes only.** Can you tell them apart?
3. **Grey only.** Does each one still read, and stand out from the ground?
4. **In the scene.** Build mock screens of 480 x 270 (PC) and 507 x 234 (phone) game pixels with old and new families together, a person for scale, by day and with a night tint. Look at the phone one at real phone size, about 15 cm wide. What cannot be read there must be simplified.
5. **Beside the approved people and the approved trial.** Same hand?
6. **Animations playing** at real speed, forwards and mirrored, with the anchor marked.
7. **States on top of each other:** whole, ruin and work. All crop stages. All levels.
8. **Names covered.** Guess ten at random. If you miss two, redraw the group.
9. **Neighbours.** Put the 40 most alike things of the family in one picture and hunt for the same outline, the same leaf stamp, the same face. The tool only finds exact copies. Your eye has to find the rest, and the report lists the closest pairs and what you changed.

Write what you found and what you redrew in `docs/reports/batch_NN.md`. A report with nothing redrawn means that nobody looked.

Do not say that something was checked when it was not. Do not call a batch finished because the tool says pass.

### The preview gallery
`preview/index.html` is for the owner, who is not a programmer. It opens with a double click, works offline, and works on a phone held sideways.
- Sections by family, a search box, and filters for batch and status.
- Each card: the picture at 3x, name, ID, all states, animations playing, and **old and new side by side** when the reference pictures are there.
- Switches for the ground behind it, 1x to 6x zoom, night tint, colour range, black shape and anchor cross.
- A page of mock scenes: farm, village, beach, jungle, hills, a dungeon, a shop, the city.
- **Approve**, **Reject** and a note field on every card. Choices are kept in the browser and exported as `review.json`. The register tool reads that file.

### The register
`data/register.csv`, one line for each PNG:

`file, family, id, state, batch, required_or_new, status, version, checked_by_tool, checked_by_eye, owner_note, updated`

| Status | Meaning |
|---|---|
| pending | not drawn yet |
| drawn | drawn, not yet checked |
| ready | passed the tool and your own eye. Waiting for the owner |
| approved | the owner said yes. **Never change it again** without asking |
| rejected | the owner said no. The note says why |

Start it with every file from the list as `pending`. Print the totals for each family at the end of each batch. Only the owner can set `approved`.

---

## 11. The trial batch

These are the 245 files marked `yes` in the `trial` column of the CSV. Make them, finish them completely, deliver, then stop. They are chosen to show one full corner of the farm and one example of every hard problem.

| Family | Make |
|---|---|
| Ground | `grass__bloom`, `grass_shade__bloom`, `dirt__island`, `cobble__village`, `river` water, edges a, b, c for grass, dirt and cobble, `bank_foam`, island cliff face |
| Soil | `tilled` dry and wet, version a. `wood` path |
| Dressing | tuft, daisy, fern, pebble (Bloom) |
| Crops, all 5 stages | `tomato`, `pumpkin`, `rice`, `pineapple`, `long_bean`, `singing_bellflower` |
| Trees | `palm` v0 and v1, `fruit` v0 in four seasons with its stump, `mango` and `durian` with all states |
| Wild | weed, twig and bush, two of each. Farm rock shapes, copper and gold seams, one Great Stump, one Mossy Boulder |
| Buildings | `home_1` (your farmhouse) and `store`, whole and lit. They are never broken. `home1` (the long house in the village) and `smith`, whole, ruin, work and lit. `lighthouse` at 0 and 8 wings |
| City | `y040` and `y059`, whole and lit |
| Props and machines | market stall, lamp post with lit, bench, fence in bamboo, `preserves_crock`, `clay_furnace`, `loom`, `simple_sprinkler`, all states |
| Furniture | `table`, `bigbed`, `hearth` with colour maps shown in Kampung, Coconut, Midnight and Royal. Wallpaper `wall_paper` and floor `floor_plank` |
| Creatures | `chicken`, `cow`, `blackcat` with every animation. `caves_00_slime`, `caves_25_slime`, `volcano_30_golem`. The boss `caves_boss_25` |
| Items, both sizes | `tomato`, `mango`, `durian`, `rice`, `long_bean`, `tomato_seeds`, `mango_sapling`, `mango_jam`, `papaya_jam`, `strawberry_jam`, `mango_cordial`, `pickled_cucumber`, `rose_garland`, `jasmine_garland`, `tilapia`, `red_snapper`, `diamond`, `ruby`, `copper_ore`, `gold_bar`, `hoe_0`, `hoe_3`, `hoe_7`, `hoe_10`, `temple_kris`, `straw_farmer_hat`, `soil_and_patience`, `a_year_of_rice`, `nasi_lemak` |
| Interface and effects | panel, button with its states, slot and slot_on, coin, health, sun, rain. Dust, small splash, sparkle |
| Scene | `day` sky, one cloud, village backdrop by day |

**With it, deliver:** palette, style page, colour maps, metadata, atlases, all tools, the gallery, the register, one report, and **three mock scenes**: the farm by day, the same farm at night, and the village square with `home1` in ruins, `smith` under scaffolding and `store` whole. Show each at PC size and at phone size. If something in this brief turned out to be wrong or impossible, say so now.

The trial passes when the three mock scenes look like one finished game, and when the owner would rather play that game than the one they have.

---

## 12. After approval

| Batch | Contents | Files |
|---|---|---|
| 1 | Ground, water, soil, paths, dressing | 203 |
| 2 | Crops, trees, weeds, rocks | 1,215 |
| 3 | Buildings, mysteries, road blocks | 286 |
| 4 | Props, machines, furniture, rooms | 522 |
| 5 | Animals, pets, monsters, bosses, wild life | 366 |
| 6 | Items | 3,458 |
| 7 | New Sundown and the oil works | 149 |
| 8 | Effects, bubbles, interface | 170 |
| 9 | Scenes, handiwork, map, backgrounds | 142 |
| 10 | The player. Plan only, until the owner says yes | |

- Start each batch by reading the owner's notes. Fix the rejected ones first.
- Items are more than half of all files. Draw them in groups that belong together: all jams, all pickles, all reef fish, all hoes. Settle the shared style of the group first (jar size, label place, light), then give every member its own outline or its own clear feature. Compare the whole group before you move on.
- Split big batches into groups of 40 to 80 things. Finish a group completely before you open the next.
- After each batch send one zip that holds the full folder so far, the updated register, the report and the gallery. Nobody should have to merge anything.
- Do not wait for approval between batches 1 to 9, unless the owner rejects something that changes the style.
- When you change a rule for the better, note it in `docs/STYLE.md`, and bring earlier work up to it only where it is not approved yet.

**Handover.** `docs/HANDOVER.md` explains, for a programmer who has never met you: how to add one picture, how to repack, how to look up a picture from a game ID, how colour maps work, what is finished and what is not, and what you would do next.

**Finished means**
- [ ] every required file is there and `ready` or `approved`, and every new state is there or listed as not made
- [ ] the check tool passes, and every family was looked at in a scene
- [ ] no two names share a drawing, apart from the listed exceptions
- [ ] metadata and atlas maps cover every file, and the originals can be edited one by one
- [ ] nothing outside `banana-creek-art/` was changed

---

# The lists

Everything below was taken from the running game. **ID | name | facts.** Copy the IDs exactly.

## List 1. Ground, water, soil, paths (batch 1)

### `ground`

- `grass` | Grass | 128x128, frame 128x128 | bloom: base colour #44a81c; sun: base colour #6cb41a; monsoon: base colour #2f9e2c; harvest: base colour #a8ac22; highland: base colour #8ab06a; plains: base colour #c8b85a; mist: base colour #8cc0b4
- `grass_shade` | Grass shade | 128x128, frame 128x128 | bloom: base colour #1b7d2c; sun: base colour #2f8c26; monsoon: base colour #0f7440; harvest: base colour #6a8a22
- `jungle_floor` | Jungle floor | 128x128, frame 128x128 | bloom: base colour #1f8a30; sun: base colour #3a9224; monsoon: base colour #127a40; harvest: base colour #6e9424
- `canopy` | Canopy | 128x128, frame 128x128 | bloom: solid tree tops at map edges. base colour #1f8a30; sun: solid tree tops at map edges. base colour #3a9224; monsoon: solid tree tops at map edges. base colour #127a40; harvest: solid tree tops at map edges. base colour #6e9424; ember: solid tree tops at map edges. base colour #5a4448; mist: solid tree tops at map edges. base colour #7aa4a8; dead: solid tree tops at map edges. base colour #6e6458
- `dirt` | Dirt | 128x128, frame 128x128 | island: base colour #e4a22c; highland: base colour #d09a3c; ember: base colour #9a7a68; mist: base colour #a8b0c8
- `sand` | Sand | 128x128, frame 128x128 | dry: base colour #ffdc8c; damp: base colour #eeba6a; wet: base colour #cf9860
- `cobble` | Cobble | 128x128, frame 128x128 | village: base colour #a88c62; port: base colour #c0a898; jungle: base colour #8c9478; ember: base colour #6a4a48; mist: base colour #7c86ac
- `rock_top` | Rock top | 128x128, frame 128x128 | island: base colour #9c7820; coast: base colour #a88434; city: base colour #8a7c74; ember: base colour #6a4a48; mist: base colour #7c86ac
- `bank` | Bank | 128x128, frame 128x128 | river: base colour #b0803c; sea: base colour #b88c58
- `plank` | Plank | 128x128, frame 128x128 | states: outdoor | base colour #b8834c
- `road` | Road | 128x128, frame 128x128 | states: city | base colour #8c8a98
- `mud` | Mud | 128x128, frame 128x128 | states: mangrove | base colour #8f7a50
- `ash` | Ash | 128x128, frame 128x128 | states: ember | base colour #7d706c
- `dead_soil` | Dead soil | 128x128, frame 128x128 | light: base colour #9c8474; dark: base colour #8a7266
- `field_soil` | Field soil | 128x128, frame 128x128 | states: brown | base colour #9a6a40
- `greenhouse_slab` | Greenhouse slab | 128x128, frame 128x128 | states: pale | base colour #c0b090

### `dungeon_ground`

- `mossy_halls` | Mossy Halls | 128x128, frame 128x128 | floor: base #6a6a58; wall_top: base #4a5248; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles
- `crystal_galleries` | Crystal Galleries | 128x128, frame 128x128 | floor: base #5d6480; wall_top: base #3f4468; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles
- `bone_gardens` | Bone Gardens | 128x128, frame 128x128 | floor: base #85765f; wall_top: base #55483c; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles
- `shadow_deep` | Shadow Deep | 128x128, frame 128x128 | floor: base #4a4260; wall_top: base #2a2440; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles
- `flooded_court` | Flooded Court | 128x128, frame 128x128 | floor: base #5f8a80; wall_top: base #3a5a58; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles
- `hall_of_masks` | Hall Of Masks | 128x128, frame 128x128 | floor: base #8a7a55; wall_top: base #5a4a38; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles
- `drowned_throne` | Drowned Throne | 128x128, frame 128x128 | floor: base #4a7088; wall_top: base #2a4058; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles
- `ash_tunnels` | Ash Tunnels | 128x128, frame 128x128 | floor: base #6a5a55; wall_top: base #453a3a; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles
- `magma_veins` | Magma Veins | 128x128, frame 128x128 | floor: base #6a4038; wall_top: base #40242a; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles
- `heart_of_fire` | Heart Of Fire | 128x128, frame 128x128 | floor: base #55283a; wall_top: base #2e1424; wall_face: 24 rows, light at the top, dark at the floor; edge: 47 link tiles

### `cliff`

- `island` | Island cliff | 128x30, frame 128x30 | states: face | 30 rows. Repeats sideways. 9c7820
- `coast` | Coast cliff | 128x30, frame 128x30 | states: face | 30 rows. Repeats sideways. a88434
- `city` | City cliff | 128x30, frame 128x30 | states: face | 30 rows. Repeats sideways. 8a7c74
- `ember` | Ember cliff | 128x30, frame 128x30 | states: face | 30 rows. Repeats sideways. 6a4a48
- `mist` | Mist cliff | 128x30, frame 128x30 | states: face | 30 rows. Repeats sideways. 7c86ac
- `highland` | Highland cliff | 128x30, frame 128x30 | states: face | 30 rows. Repeats sideways. 9c7820 with highland grass lip

### `edge`

- `grass` | Grass edge | 128x96, frame 16x16 | states: a b c | blades hang over the lower ground by 2 to 5 px. 47 link tiles
- `dirt` | Dirt edge | 128x96, frame 16x16 | states: a b c | crumbly, small clods. 47 link tiles
- `sand` | Sand edge | 128x96, frame 16x16 | states: a b c | soft, low ripples. 47 link tiles
- `cobble` | Cobble edge | 128x96, frame 16x16 | states: a b c | whole stones, never cut stones. 47 link tiles
- `road` | Road edge | 128x96, frame 16x16 | states: a b c | kerb stones 3 px. 47 link tiles
- `mud` | Mud edge | 128x96, frame 16x16 | states: a b c | wet lip. 47 link tiles
- `ash` | Ash edge | 128x96, frame 16x16 | states: a b c | cracked plates. 47 link tiles
- `plank` | Plank edge | 128x96, frame 16x16 | states: a b c | board ends and posts below, 5 px. 47 link tiles
- `dead_soil` | Dead soil edge | 128x96, frame 16x16 | states: a b c | crumbly. 47 link tiles
- `jungle_floor` | Jungle floor edge | 128x96, frame 16x16 | states: a b c | roots and big leaves. 47 link tiles
- `cliff_lip` | Cliff lip edge | 128x96, frame 16x16 | states: a b c | grass lip over the face. 47 link tiles
- `mist_grass` | Mist grass edge | 128x96, frame 16x16 | states: a b c | pale blades. 47 link tiles

### `water`

- `sea_shallow` | Sea shallow water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #2ac4cc
- `sea_near` | Sea near water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #16aecb
- `sea_mid` | Sea mid water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #1a92cc
- `sea_deep` | Sea deep water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #1272b6
- `river` | River water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #3488c2
- `mangrove` | Mangrove water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #3f8f7c
- `mist` | Mist water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #6a8ec8
- `coral_lagoon` | Coral lagoon water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #1fb4c0
- `temple` | Temple water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #2a8a90
- `cave` | Cave water | 512x64, frame 64x64 | states: flow | 8 frames, seamless. base #34608c
- `lava` | Lava | 512x64, frame 64x64 | states: flow | 8 frames, slow glowing plates
- `surf` | Surf line | 512x96, frame 16x16 | states: lap | 4 frames side by side, each a 128x96 sheet of 47 link tiles. White foam and wet sand
- `bank_foam` | River edge foam | 512x96, frame 16x16 | states: lap | as surf, thin and quiet

### `soil`

- `tilled` | Tilled soil | 176x132, frame 22x22 | states: dry_a dry_b dry_c dry_d dry_e wet_a wet_b wet_c wet_d wet_e | 47 link tiles of 22x22: the 16x16 tile plus 3 px that crumble over the ground on every side
- `basic_fertilizer` | Basic fertilizer on soil | 48x16, frame 16x16 | states: laid | 3 variants side by side. Sparse, soil shows through
- `rich_fertilizer` | Rich fertilizer on soil | 48x16, frame 16x16 | states: laid | 3 variants side by side. Sparse, soil shows through
- `star_fertilizer` | Star fertilizer on soil | 48x16, frame 16x16 | states: laid | 3 variants side by side. Sparse, soil shows through
- `growth_tonic` | Growth tonic on soil | 48x16, frame 16x16 | states: laid | 3 variants side by side. Sparse, soil shows through
- `twin_tonic` | Twin tonic on soil | 48x16, frame 16x16 | states: laid | 3 variants side by side. Sparse, soil shows through
- `moisture_moss` | Moisture moss on soil | 48x16, frame 16x16 | states: laid | 3 variants side by side. Sparse, soil shows through

### `path`

- `wood` | Wood path | 128x96, frame 16x16 | states: link | 47 link tiles. Edges are worn and uneven
- `stone` | Stone path | 128x96, frame 16x16 | states: link | 47 link tiles. Edges are worn and uneven
- `shell` | Shell path | 128x96, frame 16x16 | states: link | 47 link tiles. Edges are worn and uneven
- `terracotta` | Terracotta path | 128x96, frame 16x16 | states: link | 47 link tiles. Edges are worn and uneven
- `crystal_path` | crystal path path | 128x96, frame 16x16 | states: link | 47 link tiles. Edges are worn and uneven
- `asphalt_road` | asphalt road path | 128x96, frame 16x16 | states: link | 47 link tiles. Edges are worn and uneven

### `dressing`

- `tuft` | Tuft | 128x18, frame 16x18 | states: bloom sun monsoon harvest | 8 different drawings side by side. Found on: grass jungle mud
- `daisy` | Daisy | 128x18, frame 16x18 | states: bloom sun monsoon harvest | 8 different drawings side by side. Found on: grass
- `clover` | Clover | 128x18, frame 16x18 | states: bloom sun monsoon harvest | 8 different drawings side by side. Found on: grass
- `fern` | Fern | 128x18, frame 16x18 | states: bloom sun monsoon harvest | 8 different drawings side by side. Found on: grass jungle
- `pebble` | Pebble | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: grass sand mud cave ash mist
- `bloom` | Bloom | 128x18, frame 16x18 | states: bloom sun monsoon harvest | 8 different drawings side by side. Found on: grass jungle
- `shell` | Shell | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: sand
- `star` | Star | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: sand
- `beachgrass` | Beachgrass | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: sand
- `drift` | Drift | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: sand
- `shroom` | Shroom | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: jungle
- `bigleaf` | Bigleaf | 128x18, frame 16x18 | states: bloom sun monsoon harvest | 8 different drawings side by side. Found on: jungle
- `reed` | Reed | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: mud
- `root` | Root | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: mud
- `cavemoss` | Cavemoss | 128x18, frame 16x18 | states: cave | 8 different drawings side by side. Found on: cave
- `crack` | Crack | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: cave ash
- `emberplant` | Emberplant | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: ash
- `glowtuft` | Glowtuft | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: mist
- `crystalbit` | Crystalbit | 128x18, frame 16x18 | states: base | 8 different drawings side by side. Found on: mist

## List 2. Crops (batch 2)

151 IDs, files `s0` to `s4`. Each line: ID | name | seasons | days to ripen | how it grows | rarity | what it is. "Bears again" means that it keeps standing after picking.

- `kangkung` | Kangkung | all year | 3 days | upright stem, about 19 px tall, arrow shaped leaves, green #3aa03a | Common | Water spinach that will grow almost anywhere you drop it.
- `bok_choy` | Bok Choy | Bloom Harvest | 4 days | leaves fan from the ground, about 13 px tall, spoon shaped leaves, green #3a9a34 | Common | Bok choy is a crunchy Chinese cabbage. Crisp white stems and spoon-shaped leaves.
- `long_bean` | Long Bean | Bloom Sun | 8 days, bears again | climbs bamboo poles, about 40 px tall, three part leaves, green #4aa838 | Common | A bean that forgot when to stop growing.
- `okra` | Okra | Sun | 7 days, bears again | upright stem, about 34 px tall, hand shaped leaves, green #4a9a34 | Common | Slice it and it turns into little green stars.
- `birds_eye_chili` | Birds Eye Chili | Sun Monsoon | 6 days, bears again | bush, about 21 px tall, narrow leaves, green #3a9234 | Common | Small enough to look harmless. It is lying.
- `red_chili` | Red Chili | Bloom Sun | 7 days, bears again | bush, about 23 px tall, narrow leaves, green #3f9a30 | Common | The backbone of every good sambal.
- `bell_pepper` | Bell Pepper | Sun | 8 days, bears again | bush, about 24 px tall, oval leaves, green #3a9034 | Common | Sweet, crunchy and not one bit spicy.
- `eggplant` | Eggplant | Monsoon Harvest | 6 days, bears again | bush, about 28 px tall, frilled leaves, green #6a8a5a | Common | Glossy purple and happiest in hot sambal.
- `winged_bean` | Winged Bean | Monsoon | 8 days, bears again | climbs bamboo poles, about 38 px tall, three part leaves, green #4a9a3a | Common | Four frilly wings and no ability to fly.
- `bitter_gourd` | Bitter Gourd | Sun Monsoon | 9 days | climbs bamboo poles, about 40 px tall, hand shaped leaves, green #5ab03a | Common | Grandparents love it. Children negotiate.
- `bottle_gourd` | Bottle Gourd | Sun | 10 days | climbs bamboo poles, about 42 px tall, heart shaped leaves, green #6ab04a | Common | Dried ones make fine water flasks.
- `cucumber` | Cucumber | Bloom Sun | 6 days, bears again | climbs bamboo poles, about 34 px tall, hand shaped leaves, green #4a9a34 | Common | Cool slices for hot afternoons.
- `pumpkin` | Pumpkin | Harvest | 12 days | creeps over the soil, about 15 px tall, round leaves, green #4a9a3a | Uncommon | The heavyweight champion of the harvest table.
- `taro` | Taro | Monsoon | 10 days | leaves on long stalks, about 30 px tall, arrow shaped leaves, green #4a9a4a | Common | Grows faster near water. Purple flecks inside.
- `cassava` | Cassava | all year | 9 days | upright stem, about 38 px tall, hand shaped leaves, green #3a8a3a | Common | Tough, patient, and feeds a whole kampung.
- `sweet_potato` | Sweet Potato | Sun Harvest | 7 days | creeps over the soil, about 10 px tall, heart shaped leaves, green #5a9a3a | Common | Best roasted in the ashes of a beach fire.
- `purple_yam` | Purple Yam | Harvest | 10 days | climbs bamboo poles, about 36 px tall, heart shaped leaves, green #3a8a3a | Common | Turns every dessert a royal violet.
- `sweet_corn` | Sweet Corn | Sun Harvest | 11 days, bears again | single tall cane, about 42 px tall, strap leaves, green #5aac3a | Common | Knee-high by midday, or so it feels.
- `tomato` | Tomato | Bloom Sun | 8 days, bears again | tied to a stake, about 32 px tall, feathery leaves, green #4a9a30 | Common | The argument about fruit or vegetable continues.
- `cherry_tomato` | Cherry Tomato | Bloom | 7 days, bears again | tied to a stake, about 36 px tall, feathery leaves, green #5aa83a | Common | Rarely survives the walk back to the kitchen.
- `red_amaranth` | Red Amaranth | Bloom Monsoon | 4 days | upright stem, about 18 px tall, oval leaves, green #a83a5a | Common | Turns soup pink. Children approve.
- `malabar_spinach` | Malabar Spinach | Sun Monsoon | 5 days, bears again | climbs bamboo poles, about 32 px tall, heart shaped leaves, green #2f9a4a | Common | A climbing spinach that adores the heat.
- `lotus_root` | Lotus Root | Monsoon | 9 days | water plant with pads, about 24 px tall, round leaves, green #4aa05a | Common | Every slice looks like a flower window.
- `daikon` | Daikon | Harvest | 6 days | leaves fan from the ground, about 17 px tall, frilled leaves, green #5ab038 | Common | Daikon is a big white radish. A radish the size of your forearm.
- `carrot` | Carrot | Bloom Harvest | 5 days | leaves fan from the ground, about 15 px tall, feathery leaves, green #5ab83a | Common | Rabbits will find you.
- `cabbage` | Cabbage | Bloom Harvest | 9 days | leaves fan from the ground, about 11 px tall, frilled leaves, green #7ab85a | Common | Layer upon layer of quiet dignity.
- `mustard_greens` | Mustard Greens | Harvest | 4 days | leaves fan from the ground, about 17 px tall, frilled leaves, green #7ab83a | Common | Peppery leaves that wake up any broth.
- `shallot` | Shallot | Sun Harvest | 6 days | leaves fan from the ground, about 13 px tall, hollow tube leaves, green #4a9a4a | Common | Tiny onion, enormous smell.
- `garlic` | Garlic | Bloom Harvest | 6 days | leaves fan from the ground, about 20 px tall, strap leaves, green #7ab06a | Common | Repels ghosts, vampires and conversation.
- `onion` | Onion | Bloom Sun | 6 days | leaves fan from the ground, about 18 px tall, hollow tube leaves, green #5aa05a | Common | The reason you are crying. Not the storyline.
- `chayote` | Chayote | Monsoon | 9 days, bears again | climbs bamboo poles, about 36 px tall, frilled leaves, green #5aa83a | Common | A pear-shaped squash with a grumpy face.
- `jicama` | Jicama | Sun | 8 days | climbs bamboo poles, about 32 px tall, three part leaves, green #4a9a3a | Common | Jicama is a crisp, sweet root. Like an apple and a potato shook hands.
- `water_chestnut` | Water Chestnut | Monsoon | 8 days | tuft of grass, about 28 px tall, hollow tube leaves, green #5aa84a | Common | Crunchy no matter how long you cook it.
- `mung_bean` | Mung Bean | Sun Monsoon | 5 days, bears again | bush, about 17 px tall, three part leaves, green #5aa83a | Common | Sweet porridge starts here.
- `soybean` | Soybean | all year | 7 days | upright stem, about 24 px tall, three part leaves, green #7aa03a | Common | Tofu, tempeh and soy sauce, all in one pod.
- `peanut` | Peanut | Sun Harvest | 7 days | creeps over the soil, about 11 px tall, paired leaves, green #5aa83a | Common | Satay sauce is not going to make itself.
- `moringa` | Moringa | Bloom Sun Monsoon | 7 days, bears again | little tree, about 44 px tall, feathery leaves, green #6ab84a | Common | Moringa is a tree with leaves that you can eat. Tiny leaves with a very big reputation.
- `fiddlehead_fern` | Fiddlehead Fern | Monsoon | 5 days | curling fern, about 20 px tall, feathery leaves, green #4a9a3a | Common | Pick them before they uncurl.
- `bamboo_shoot` | Bamboo Shoot | Monsoon Harvest | 8 days | several canes, about 46 px tall, narrow leaves, green #6aa83a | Common | Grows so fast you can almost hear it.
- `rice` | Rice | Monsoon Harvest | 8 days | tuft of grass, about 25 px tall, strap leaves, green #8ab83a | Common | One bowl of rice holds a season of rain.
- `black_rice` | Black Rice | Monsoon | 11 days | tuft of grass, about 27 px tall, strap leaves, green #6a7a5a | Common | Once reserved for kings, now for breakfast.
- `red_rice` | Red Rice | Harvest | 9 days | tuft of grass, about 29 px tall, strap leaves, green #9aa84a | Common | Nutty, chewy and proud of it.
- `sorghum` | Sorghum | Sun | 8 days | single tall cane, about 40 px tall, strap leaves, green #6aa83a | Common | Stands tall when the rain forgets to come.
- `pearl_millet` | Pearl Millet | Sun | 7 days | tuft of grass, about 34 px tall, strap leaves, green #7ab43a | Common | Little grains that shine like beads.
- `pineapple` | Pineapple | Sun | 12 days, bears again | leaves fan from the ground, about 17 px tall, strap leaves, green #4a9a5a | Uncommon | Wears a crown because it earned one.
- `watermelon` | Watermelon | Sun | 12 days | creeps over the soil, about 13 px tall, deeply cut leaves, green #5a9a4a | Uncommon | Listen for the hollow knock.
- `golden_watermelon` | Golden Watermelon | Sun | 14 days | creeps over the soil, about 13 px tall, deeply cut leaves, green #7aaa4a | Uncommon | Bright yellow, honey sweet and seldom shared.
- `honeydew` | Honeydew | Sun | 11 days | creeps over the soil, about 12 px tall, round leaves, green #6aae5a | Common | Pale green sunshine.
- `rock_melon` | Rock Melon | Sun Harvest | 11 days | creeps over the soil, about 12 px tall, frilled leaves, green #5a9e4a | Common | The netting is prettier than most hats.
- `strawberry` | Strawberry | Bloom | 8 days, bears again | creeps over the soil, about 14 px tall, three part leaves, green #3a9a3a | Common | Highland cousins, lowland attitude.
- `passion_fruit` | Passion Fruit | Sun Monsoon | 10 days, bears again | climbs bamboo poles, about 38 px tall, hand shaped leaves, green #3a9a3a | Common | Ugly wrinkles mean it is ready.
- `red_dragon_fruit` | Red Dragon Fruit | Monsoon Harvest | 13 days, bears again | cactus, about 34 px tall, strap leaves, green #4a9a4a | Uncommon | Blooms for one night, then fruits like fireworks.
- `white_dragon_fruit` | White Dragon Fruit | Sun | 12 days, bears again | cactus, about 30 px tall, strap leaves, green #6aaa5a | Uncommon | Mild, cool and full of tiny black stars.
- `golden_dragon_fruit` | Golden Dragon Fruit | Harvest | 15 days, bears again | cactus, about 36 px tall, strap leaves, green #4a9a6a | Uncommon | The sweetest dragon guards its hoard well.
- `banana` | Banana | all year | 14 days, bears again | small palm, about 40 px tall, broad leaves, green #5ab83a | Uncommon | Technically a giant herb. Do not tell the bananas.
- `plantain` | Plantain | all year | 13 days, bears again | small palm, about 44 px tall, deeply cut leaves, green #4a9a3a | Uncommon | A banana that insists on being cooked.
- `papaya` | Papaya | all year | 12 days, bears again | small palm, about 46 px tall, hand shaped leaves, green #4aa03a | Uncommon | Breakfast on a tree, all year round.
- `roselle` | Roselle | Monsoon Harvest | 8 days, bears again | upright stem, about 28 px tall, narrow leaves, green #6a7a3a | Common | Steeps into a drink as red as sunset.
- `goldenberry` | Goldenberry | Bloom Harvest | 9 days, bears again | bush, about 20 px tall, heart shaped leaves, green #7aa84a | Common | Each berry comes in its own paper lantern.
- `grapes` | Grapes | Harvest | 10 days, bears again | climbs bamboo poles, about 36 px tall, frilled leaves, green #5aa83a | Common | They do not care what the climate chart says.
- `horned_melon` | Horned Melon | Sun | 10 days | climbs bamboo poles, about 32 px tall, hand shaped leaves, green #5a9a3a | Uncommon | Looks like a small, friendly monster.
- `snake_fruit` | Snake Fruit | Sun Monsoon | 13 days, bears again | spiny palm from the ground, about 28 px tall, feathery leaves, green #4a8a3a | Uncommon | Scaly outside, crisp and sweet inside.
- `sugarcane` | Sugarcane | all year | 9 days, bears again | several canes, about 48 px tall, strap leaves, green #7ab84a | Common | Chew a piece while you work. Everyone does.
- `coffee_bean` | Coffee Bean | Bloom Sun Monsoon | 10 days, bears again | bush, about 29 px tall, oval leaves, green #2a7a34 | Common | The true fuel of early mornings.
- `tea_leaf` | Tea Leaf | all year | 9 days, bears again | low clipped hedge, about 18 px tall, oval leaves, green #2f8a3a | Common | Two leaves and a bud, picked at dawn.
- `vanilla_pod` | Vanilla Pod | Monsoon | 15 days, bears again | climbs bamboo poles, about 38 px tall, narrow leaves, green #4aa04a | Uncommon | Pollinated by hand on one patient morning.
- `black_pepper` | Black Pepper | Sun Monsoon | 11 days, bears again | climbs bamboo poles, about 42 px tall, heart shaped leaves, green #2a7a34 | Common | Ships once crossed oceans for this.
- `cardamom` | Cardamom | Monsoon Harvest | 11 days, bears again | several canes, about 28 px tall, narrow leaves, green #4aa04a | Uncommon | Green pods that smell like holidays.
- `ginger` | Ginger | all year | 8 days | several canes, about 26 px tall, narrow leaves, green #6ab04a | Common | Good for colds, curries and courage.
- `galangal` | Galangal | Sun Monsoon | 9 days | several canes, about 34 px tall, narrow leaves, green #4a9a4a | Common | Looks like ginger, argues that it is not.
- `turmeric` | Turmeric | Monsoon Harvest | 9 days | leaves fan from the ground, about 26 px tall, broad leaves, green #6ab84a | Common | Your fingers will be yellow until next week.
- `lemongrass` | Lemongrass | all year | 7 days, bears again | tuft of grass, about 30 px tall, strap leaves, green #9ac06a | Common | Bruise the stalk to wake the scent.
- `thai_basil` | Thai Basil | Bloom Sun | 5 days, bears again | bush, about 19 px tall, oval leaves, green #4aa44a | Common | Purple stems and a liquorice whisper.
- `mint` | Mint | Bloom Monsoon | 4 days, bears again | upright stem, about 13 px tall, oval leaves, green #4ac07a | Common | Plant once, find it everywhere forever.
- `coriander` | Coriander | Bloom Harvest | 4 days | upright stem, about 16 px tall, three part leaves, green #5ab84a | Common | Half the village adores it. Half taste soap.
- `pandan` | Pandan | all year | 7 days, bears again | leaves fan from the ground, about 24 px tall, strap leaves, green #3a9a4a | Common | Pandan is a green leaf that smells of vanilla. The green perfume of a thousand cakes.
- `betel_leaf` | Betel Leaf | Monsoon | 6 days, bears again | climbs bamboo poles, about 40 px tall, heart shaped leaves, green #2a8a4a | Common | Heart-shaped and offered to honoured guests.
- `hibiscus` | Hibiscus | Bloom Sun | 7 days, bears again | bush, about 27 px tall, frilled leaves, green #2f8a3a | Common | The national show-off of tropical flowers.
- `jasmine` | Jasmine | Bloom Monsoon | 6 days, bears again | climbs bamboo poles, about 28 px tall, oval leaves, green #2f8a3a | Common | Opens after dark and fills the whole yard.
- `marigold` | Marigold | Sun Harvest | 5 days | upright stem, about 21 px tall, feathery leaves, green #4a9a3a | Common | Strung into garlands by the thousand.
- `purple_orchid` | Purple Orchid | Bloom | 11 days, bears again | arching flower spray, about 28 px tall, broad leaves, green #4a9a4a | Common | Clings to anything, needs almost nothing.
- `moon_orchid` | Moon Orchid | Monsoon | 14 days | arching flower spray, about 33 px tall, broad leaves, green #3a8a4a | Uncommon | Glows faintly when nobody is looking.
- `bird_of_paradise` | Bird of Paradise | Sun | 12 days, bears again | leaves on long stalks, about 28 px tall, broad leaves, green #4a8a5a | Uncommon | Always looks about to take off.
- `heliconia` | Heliconia | Monsoon | 10 days, bears again | leaves on long stalks, about 32 px tall, broad leaves, green #4a9a3a | Common | Hummingbirds queue for this one.
- `pink_lotus` | Pink Lotus | Monsoon | 9 days | water plant with pads, about 25 px tall, round leaves, green #4aa05a | Common | Rises spotless out of the mud each morning.
- `ixora` | Ixora | all year | 7 days, bears again | bush, about 22 px tall, oval leaves, green #2a8034 | Common | Children sip the nectar from every tiny tube.
- `bougainvillea` | Bougainvillea | Sun | 8 days, bears again | climbs an arch, about 34 px tall, oval leaves, green #3a9040 | Common | The colour is all leaves. The flower is tiny.
- `torch_ginger` | Torch Ginger | Monsoon Harvest | 10 days, bears again | several canes, about 38 px tall, narrow leaves, green #3a8a3a | Uncommon | A pink flame that ends up in good laksa.
- `anthurium` | Anthurium | Bloom | 9 days | leaves on long stalks, about 27 px tall, heart shaped leaves, green #2f8a3a | Common | Looks like polished plastic. Promise it is real.
- `sunflower` | Sunflower | Sun Harvest | 8 days | single tall cane, about 44 px tall, heart shaped leaves, green #4a9a34 | Common | Turns to greet the sun, then greets you.
- `tuberose` | Tuberose | Harvest | 8 days | leaves fan from the ground, about 30 px tall, strap leaves, green #6aa84a | Common | A quiet flower with a very loud scent.
- `butterfly_pea` | Butterfly Pea | Bloom Sun Monsoon | 6 days, bears again | climbs bamboo poles, about 32 px tall, three part leaves, green #3a9a4a | Common | Makes blue rice, blue tea and blue tongues.
- `cosmos` | Cosmos | Harvest | 6 days | upright stem, about 30 px tall, feathery leaves, green #6ab04a | Common | A whole galaxy in one flower bed.
- `cotton` | Cotton | Sun Harvest | 9 days, bears again | bush, about 27 px tall, hand shaped leaves, green #5a8a3a | Common | Soft clouds that grow on sticks.
- `indigo` | Indigo | Sun | 8 days, bears again | upright stem, about 26 px tall, paired leaves, green #4a7a7a | Common | The blue heart of old batik.
- `aloe_vera` | Aloe Vera | all year | 9 days, bears again | leaves fan from the ground, about 18 px tall, strap leaves, green #6ab87a | Common | Snap a leaf and cool a sunburn.
- `moonfruit` | Moonfruit | all year | 18 days, bears again | cactus, about 32 px tall, strap leaves, green #6a9ab0 | Mythic | Only swells under a full moon. Tastes like quiet.
- `emberfruit` | Emberfruit | Sun | 16 days, bears again | bush, about 25 px tall, narrow leaves, green #8a5a3a | Fantasy | Warm to the touch, even at night.
- `stormberry` | Stormberry | Monsoon | 14 days, bears again | bush, about 24 px tall, frilled leaves, green #4a6a8a | Fantasy | Your tongue will tingle. Hair too.
- `starlight_rice` | Starlight Rice | Monsoon Harvest | 15 days | tuft of grass, about 29 px tall, strap leaves, green #6a9ac0 | Mythic | Threshed grains float for a second before they fall.
- `coral_melon` | Coral Melon | Sun | 17 days | creeps over the soil, about 13 px tall, paired leaves, green #e88a8a | Mythic | Grown from a seed that crossed the reef.
- `ghost_pepper_lantern` | Ghost Pepper Lantern | Harvest | 14 days, bears again | bush, about 30 px tall, narrow leaves, green #7a9a7a | Fantasy | The heat arrives a full minute later.
- `sun_pearl_corn` | Sun Pearl Corn | Sun | 15 days, bears again | single tall cane, about 44 px tall, strap leaves, green #c8b84a | Mythic | Every kernel is a tiny polished pearl.
- `rafflesia` | Rafflesia | Monsoon | 21 days | one strange bloom on bare soil, about 9 px tall, oval leaves, green #7a5a3a | Mythic | The largest bloom on earth and the worst perfume.
- `rainbow_pineapple` | Rainbow Pineapple | Sun | 18 days, bears again | leaves fan from the ground, about 18 px tall, strap leaves, green #4ac0a8 | Mythic | Nobody knows who painted it.
- `first_seed_fruit` | First Seed Fruit | all year | 25 days, bears again | little tree, about 34 px tall, oval leaves, green #5ac8b8 | Mythic | The fruit the island was named for, long ago.
- `potato` | Potato | Bloom Harvest | 6 days | upright stem, about 18 px tall, paired leaves, green #4a8a3a | Famous | The most famous vegetable alive. It has not let that change it.
- `wheat` | Wheat | Sun Harvest | 6 days | tuft of grass, about 27 px tall, strap leaves, green #c8b04a | Famous | Built half the world, one loaf at a time.
- `avocado_squash` | Avocado Squash | Sun | 10 days | creeps over the soil, about 13 px tall, heart shaped leaves, green #4a8a3a | Famous | Always unripe, then suddenly far too late.
- `blueberry` | Blueberry | Bloom | 9 days, bears again | bush, about 22 px tall, oval leaves, green #4a9a5a | Famous | Small, blue, and gone from the bowl already.
- `lavender` | Lavender | Bloom Sun | 8 days, bears again | tuft of grass, about 21 px tall, strap leaves, green #8aa88a | Famous | Nobody has ever been angry in a lavender field.
- `rose` | Rose | Bloom Sun Harvest | 10 days, bears again | bush, about 25 px tall, frilled leaves, green #3a8a34 | Famous | Says what you were too shy to say. Has thorns about it.
- `tulip` | Tulip | Bloom | 7 days | leaves fan from the ground, about 22 px tall, narrow leaves, green #5aa84a | Famous | People once traded a house for one bulb.
- `saffron` | Saffron | Harvest | 12 days | leaves fan from the ground, about 14 px tall, strap leaves, green #5a9a5a | Famous | Three red threads per flower. Do not sneeze.
- `cherry_plum` | Cherry Plum | Bloom | 11 days, bears again | little tree, about 40 px tall, oval leaves, green #4a9a3a | Famous | Two on one stem, like good friends.
- `artichoke` | Artichoke | Bloom Harvest | 11 days | leaves fan from the ground, about 28 px tall, frilled leaves, green #8aa890 | Famous | A thistle that hired a good lawyer.
- `wasabi` | Wasabi | Bloom Monsoon | 14 days | leaves on long stalks, about 19 px tall, round leaves, green #5ab84a | Famous | Demands cold, clean running water and total silence. Withers if it goes one day without water.
- `white_truffle_spawn` | White Truffle Spawn | Harvest | 16 days | one strange bloom on bare soil, about 6 px tall, oval leaves, green #8a6a4a | Famous | Pigs know. Pigs are not telling. Only grows beside another planted crop.
- `stinging_nettle` | Stinging Nettle | Bloom Monsoon | 5 days, bears again | upright stem, about 25 px tall, frilled leaves, green #3a7a3a | Infamous | Hurts going in, heals going down.
- `deadly_nightshade` | Deadly Nightshade | Monsoon | 10 days, bears again | bush, about 28 px tall, oval leaves, green #4a7a4a | Infamous | Admire it. That is all. Just admire it.
- `venus_flytrap` | Venus Flytrap | Sun Monsoon | 12 days, bears again | leaves on long stalks, about 15 px tall, spoon shaped leaves, green #5aa84a | Infamous | It winks when a fly lands. You will learn to love that.
- `corpse_lily` | Corpse Lily | Monsoon | 24 days | one strange bloom on bare soil, about 30 px tall, oval leaves, green #7a5a3a | Infamous | Blooms once in years and clears the whole valley. Only grows with nothing planted within two tiles.
- `carolina_reaper` | Carolina Reaper | Sun | 13 days, bears again | bush, about 24 px tall, heart shaped leaves, green #4a8a3a | Infamous | The tail is a warning. The rest is a lawsuit.
- `wolfsbane` | Wolfsbane | Monsoon Harvest | 12 days | arching flower spray, about 31 px tall, hand shaped leaves, green #3a6a4a | Infamous | Keeps wolves away. There are no wolves here. It works.
- `strangler_fig_vine` | Strangler Fig Vine | Monsoon | 15 days, bears again | climbs an arch, about 38 px tall, heart shaped leaves, green #5a8a4a | Infamous | Hugs a little too long. Only grows with nothing planted within two tiles.
- `stinky_bean` | Stinky Bean | Sun Monsoon | 8 days, bears again | little tree, about 46 px tall, feathery leaves, green #4a9a3a | Infamous | You will smell of petai until Thursday. Worth it.
- `blood_orange_pepper` | Blood Orange Pepper | Sun | 12 days, bears again | bush, about 22 px tall, oval leaves, green #4a7a34 | Infamous | Cut one open at midnight and everybody screams.
- `jade_vine` | Jade Vine | Bloom Monsoon | 18 days, bears again | climbs an arch, about 40 px tall, oval leaves, green #3a8a4a | Endangered | Real, nearly gone, and a colour no other plant dares. Withers if it goes one day without water.
- `golden_paphiopedilum` | Golden Paphiopedilum | Bloom | 22 days | arching flower spray, about 22 px tall, strap leaves, green #5a9a4a | Endangered | Takes fifteen years in the wild. Your soil is kinder. Only grows in soil with rich or star fertilizer.
- `ghost_orchid` | Ghost Orchid | Sun Monsoon | 24 days | arching flower spray, about 26 px tall, narrow leaves, green #8ab89a | Endangered | Hangs in the air with no leaves at all. Please do not blink. Only grows beside another planted crop.
- `chocolate_cosmos` | Chocolate Cosmos | Harvest | 14 days, bears again | upright stem, about 24 px tall, frilled leaves, green #5a7a3a | Endangered | Extinct in the wild. Smells of dessert.
- `wild_cocoa_criollo` | Wild Cocoa Criollo | Monsoon Harvest | 18 days, bears again | little tree, about 40 px tall, narrow leaves, green #4a8a3a | Endangered | The grandmother of all chocolate, down to a few trees. Withers if it goes one day without water.
- `heirloom_hill_rice` | Heirloom Hill Rice | Monsoon Harvest | 13 days | tuft of grass, about 32 px tall, strap leaves, green #8a8a5a | Endangered | One family kept this grain alive in a clay jar.
- `wild_banana_musa` | Wild Banana Musa | all year | 17 days, bears again | small palm, about 34 px tall, broad leaves, green #6ab86a | Endangered | Pink, furry and full of seeds. Every banana came from her.
- `snow_lotus` | Snow Lotus | Harvest | 21 days | one strange bloom on bare soil, about 15 px tall, broad leaves, green #9ac0b8 | Endangered | Grows above the clouds. You will need to be stubborn. Only grows in soil with rich or star fertilizer.
- `silver_sword` | Silver Sword | Bloom Sun Harvest | 23 days | leaves fan from the ground, about 22 px tall, narrow leaves, green #c8d8e4 | Endangered | Lives fifty years, blooms once, then takes a bow. Only grows with nothing planted within two tiles.
- `moon_cabbage` | Moon Cabbage | all year | 15 days | leaves fan from the ground, about 12 px tall, broad leaves, green #8aa8e0 | Fantasy | Opens leaf by leaf, one for each night.
- `singing_bellflower` | Singing Bellflower | Bloom | 16 days, bears again | climbs an arch, about 32 px tall, oval leaves, green #5aa8a0 | Fantasy | Hums a little when it needs water. Off key. Withers if it goes one day without water.
- `thunder_yam` | Thunder Yam | Monsoon | 18 days | climbs bamboo poles, about 36 px tall, arrow shaped leaves, green #5a6ac0 | Fantasy | Only grows while the sky is shouting. Only grows on days of rain, or when watered with star fertilizer.
- `glass_pear` | Glass Pear | Sun Harvest | 17 days, bears again | little tree, about 38 px tall, oval leaves, green #9ae0d0 | Fantasy | You can see the seed inside, thinking.
- `dream_poppy` | Dream Poppy | Bloom Harvest | 18 days | upright stem, about 27 px tall, feathery leaves, green #7aa89a | Fantasy | Sleep near it and it tells you where you left your keys. Only grows beside another planted crop.
- `candy_cloud` | Candy Cloud | Bloom Sun Monsoon | 16 days, bears again | little tree, about 30 px tall, oval leaves, green #f0c8e0 | Fantasy | Weighs less than nothing. Tie it down.
- `dragon_scale_kale` | Dragon Scale Kale | Monsoon Harvest | 19 days | leaves fan from the ground, about 25 px tall, frilled leaves, green #2a9a6a | Fantasy | Chop it with respect. Only grows in soil with rich or star fertilizer.
- `phoenix_chili` | Phoenix Chili | Sun | 20 days, bears again | bush, about 26 px tall, narrow leaves, green #b8602a | Fantasy | Burns itself up each evening and is back by breakfast.
- `mermaid_grapes` | Mermaid Grapes | Sun Monsoon | 20 days, bears again | climbs an arch, about 34 px tall, spoon shaped leaves, green #2a9a8a | Fantasy | They taste of the first swim of the year. Withers if it goes one day without water.
- `clockwork_melon` | Clockwork Melon | Sun Harvest | 22 days | creeps over the soil, about 14 px tall, round leaves, green #b89a5a | Fantasy | Ticks. Ripe at exactly noon. Only grows with nothing planted within two tiles.
- `starfall_pumpkin` | Starfall Pumpkin | Harvest | 24 days | creeps over the soil, about 16 px tall, heart shaped leaves, green #5a7aa0 | Mythic | Whole constellations on the rind. One of them is new. Only grows in soil with rich or star fertilizer.
- `worldroot` | Worldroot | all year | 28 days | little tree, about 36 px tall, oval leaves, green #7ad890 | Mythic | Every plant on earth is a cousin of this one. Only grows with nothing planted within two tiles.
- `eternal_lotus` | Eternal Lotus | all year | 27 days, bears again | water plant with pads, about 28 px tall, round leaves, green #6ab8a0 | Mythic | Has been about to close for three thousand years. Withers if it goes one day without water.
- `naga_pearl_rice` | Naga Pearl Rice | all year | 26 days | tuft of grass, about 32 px tall, strap leaves, green #4ab8a0 | Mythic | A naga is a great sea dragon. One grain feeds one family. The naga counts them. Only grows on days of rain, or when watered with star fertilizer.
- `tree_of_senja` | Tree of Sundown | all year | 28 days, bears again | little tree, about 46 px tall, oval leaves, green #e8804a | Mythic | It is always sunset under its leaves. Nobody has ever grown two. Only grows beside another planted crop.

## List 3. Fruit trees (batch 2)

States: `leafy` `flowering` `fruiting` `s0` `s1` `s2`.

- `coconut` | Coconut tree | fruits in all seasons | fruit: Drink it, eat it, grate it, burn the husk.
- `mango` | Mango tree | fruits in Sun | fruit: Arguments start over who gets the seed.
- `golden_mango` | Golden Mango tree | fruits in Sun | fruit: A single tree feeds a very jealous village.
- `durian` | Durian tree | fruits in Sun Harvest | fruit: Forbidden in hotels. Worshipped everywhere else.
- `emperor_durian` | Emperor Durian tree | fruits in Sun | fruit: Bittersweet, buttery and wildly overpriced.
- `rambutan` | Rambutan tree | fruits in Sun Monsoon | fruit: Has a better hairstyle than you do.
- `mangosteen` | Mangosteen tree | fruits in Monsoon | fruit: The queen of fruit, stains included.
- `longan` | Longan tree | fruits in Sun | fruit: Its name means dragon eye. It does look back.
- `lychee` | Lychee tree | fruits in Bloom | fruit: Peel one and it smells of roses.
- `jackfruit` | Jackfruit tree | fruits in Sun Monsoon | fruit: One fruit, one wheelbarrow.
- `cempedak` | Cempedak tree | fruits in Monsoon | fruit: Cempedak is a smaller, sweeter jackfruit. Best met inside hot, crispy batter.
- `guava` | Guava tree | fruits in all seasons | fruit: Eat it hard, with salt and chili.
- `pink_guava` | Pink Guava tree | fruits in Bloom Harvest | fruit: Plain jacket, bright pink lining.
- `starfruit` | Starfruit tree | fruits in Bloom Monsoon | fruit: Every slice makes a wish.
- `lime` | Lime tree | fruits in all seasons | fruit: A squeeze fixes most problems.
- `calamansi` | Calamansi tree | fruits in all seasons | fruit: Calamansi is a tiny sour lime. Tiny citrus, gigantic personality.
- `kaffir_lime` | Kaffir Lime tree | fruits in Monsoon Harvest | fruit: Bumpy fruit, but the leaves are the treasure.
- `pomelo` | Pomelo tree | fruits in Harvest | fruit: The biggest citrus hug on the island.
- `mandarin` | Mandarin tree | fruits in Harvest | fruit: Give two for luck.
- `avocado` | Avocado tree | fruits in Bloom | fruit: Blended with chocolate syrup, trust us.
- `breadfruit` | Breadfruit tree | fruits in Sun | fruit: Fried, it really does taste like bread.
- `tamarind` | Tamarind tree | fruits in Harvest | fruit: Sour enough to fold your face in half.
- `soursop` | Soursop tree | fruits in Monsoon | fruit: Spiky, soft and tangy like clouds with opinions.
- `custard_apple` | Custard Apple tree | fruits in Bloom Harvest | fruit: Scoop it with a spoon and close your eyes.
- `sapodilla` | Sapodilla tree | fruits in Bloom Sun | fruit: Tastes exactly like brown sugar.
- `rose_apple` | Rose Apple tree | fruits in Bloom Sun | fruit: A crunchy bell full of rain water.
- `langsat` | Langsat tree | fruits in Monsoon | fruit: Langsat is a small fruit, like a sweet grape in a skin. Sweet, sour and gone before you notice.
- `cacao` | Cacao tree | fruits in all seasons | fruit: All chocolate begins as this odd lumpy pod.
- `cashew_apple` | Cashew Apple tree | fruits in Sun | fruit: The nut hangs outside like an afterthought.
- `nutmeg` | Nutmeg tree | fruits in Harvest | fruit: Wars were fought for these little seeds.
- `clove_bud` | Clove Bud tree | fruits in Sun Monsoon | fruit: Smells like a warm cupboard.
- `cinnamon_bark` | Cinnamon Bark tree | fruits in Harvest | fruit: Rolls itself up when it dries.
- `island_fig` | Island Fig tree | fruits in Bloom Harvest | fruit: Hornbills will compete with you for these.
- `noni` | Noni tree | fruits in all seasons | fruit: Smells dreadful, but Granny Joy swears by it.
- `miracle_berry` | Miracle Berry tree | fruits in Monsoon | fruit: Makes limes taste like candy for an hour.
- `frangipani` | Frangipani tree | fruits in all seasons | fruit: Tuck one behind your ear. Left means taken.

## List 4. Wild plants, rocks and big things (batch 2)

### `wild_tree`

- `jungle` | Jungle tree | 72x92 | v0_bloom v0_sun v0_monsoon v0_harvest v0_stump v1_bloom v1_sun v1_monsoon v1_harvest v1_stump v2_bloom v2_sun v2_monsoon v2_harvest v2_stump v3_bloom v3_sun v3_monsoon v3_harvest v3_stump | giant rainforest tree with buttress roots, deep green
- `fruit` | Fruit tree | 72x92 | v0_bloom v0_sun v0_monsoon v0_harvest v0_stump v1_bloom v1_sun v1_monsoon v1_harvest v1_stump v2_bloom v2_sun v2_monsoon v2_harvest v2_stump v3_bloom v3_sun v3_monsoon v3_harvest v3_stump | round broadleaf tree of the farm and village
- `bloom` | Bloom tree | 72x92 | v0_bloom v0_sun v0_monsoon v0_harvest v0_stump v1_bloom v1_sun v1_monsoon v1_harvest v1_stump v2_bloom v2_sun v2_monsoon v2_harvest v2_stump v3_bloom v3_sun v3_monsoon v3_harvest v3_stump | pink blossom tree of the hills
- `ember` | Ember tree | 72x92 | v0_all v0_stump v1_all v1_stump v2_all v2_stump v3_all v3_stump | orange leaves, black bark, grows in ash
- `mist` | Mist tree | 72x92 | v0_all v0_stump v1_all v1_stump v2_all v2_stump v3_all v3_stump | pale blue weeping tree
- `pine` | Pine tree | 72x92 | v0_all v0_stump v1_all v1_stump v2_all v2_stump v3_all v3_stump | tall layered hill pine
- `mangrove` | Mangrove tree | 72x92 | v0_all v0_stump v1_all v1_stump v2_all v2_stump v3_all v3_stump | stands on stilt roots in mud
- `palm` | Palm tree | 72x92 | v0_all v0_stump v1_all v1_stump v2_all v2_stump v3_all v3_stump | coconut palm, bent trunk with rings
- `banana` | Banana tree | 72x92 | v0_all v0_stump v1_all v1_stump v2_all v2_stump v3_all v3_stump | soft stem, torn leaves, a purple flower bud

### `wild`

- `sapling` | Sapling (all trees) | 20x28 | v0 v1 v2 v3 | young wild tree, 4 sizes
- `twig` | Fallen twig | 20x17 | v0 v1 v2 v3 v4 v5 | fallen branch, cleared by hand
- `weed` | Weed | 20x20 | v0 v1 v2 v3 v4 v5 | long grass and wild flowers, cut for fibre
- `bush` | Flowering bush | 28x23 | v0 v1 v2 v3 v4 v5 | flowering bush, pink, amber, white, violet
- `deadtree` | Dead tree | 40x50 | v0 v1 v2 v3 v4 v5 | bare grey tree of the dead land
- `scrap` | Scrap heap | 24x26 | v0 v1 v2 v3 v4 v5 | rusted scrap and broken bricks of the dead land
- `pot` | Breakable pot | 18x20 | v0 v1 v2 v3 v4 v5 | old clay jar in dungeons, breaks

### `rock`

- `farm_and_hills` | Rock, farm and hills | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #9a9a94
- `ember_isle` | Rock, ember isle | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #6a5a58
- `dead_land_of_New_Sundown` | Rock, dead land of New Sundown | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #8a7a74
- `mossy_halls` | Rock, mossy halls | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #8a8878
- `crystal_galleries` | Rock, crystal galleries | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #8088a0
- `bone_gardens` | Rock, bone gardens | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #a09080
- `shadow_deep` | Rock, shadow deep | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #6a6288
- `flooded_court` | Rock, flooded court | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #7a9a90
- `hall_of_masks` | Rock, hall of masks | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #a09070
- `drowned_throne` | Rock, drowned throne | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #6a90a8
- `ash_tunnels` | Rock, ash tunnels | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #807068
- `magma_veins` | Rock, magma veins | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #905048
- `heart_of_fire` | Rock, heart of fire | 108x18 | shapes (6 fr) | 6 shapes side by side. stone colour #703848

### `ore`

- `coal` | Coal in rock | 108x18 | seam (6 fr) | Black, dusty, essential.
- `copper_ore` | Copper Ore in rock | 108x18 | seam (6 fr) | Echo Caves, floors 1 and below.
- `iron_ore` | Iron Ore in rock | 108x18 | seam (6 fr) | Echo Caves, floor 20 and below.
- `gold_ore` | Gold Ore in rock | 108x18 | seam (6 fr) | Echo Caves, floor 45 and below.
- `cobalt_ore` | Cobalt Ore in rock | 108x18 | seam (6 fr) | Echo Caves floor 75, Sunken Temple.
- `orichalcum_ore` | Orichalcum Ore in rock | 108x18 | seam (6 fr) | Sunken Temple floor 30, Mount Ember.
- `starmetal_ore` | Starmetal Ore in rock | 108x18 | seam (6 fr) | Mount Ember floor 50 and below.
- `river_quartz` | River Quartz in rock | 108x18 | seam (6 fr) | Clear as the stream it rolled down.
- `beach_glass` | Beach Glass in rock | 108x18 | seam (6 fr) | Once a bottle. The sea took the sharpness out.
- `amber_drop` | Amber Drop in rock | 108x18 | seam (6 fr) | There is a gnat inside. It looks annoyed.
- `moss_agate` | Moss Agate in rock | 108x18 | seam (6 fr) | A tiny forest that never needs watering.
- `tiger_eye` | Tiger Eye in rock | 108x18 | seam (6 fr) | Tilt it and it blinks.
- `carnelian` | Carnelian in rock | 108x18 | seam (6 fr) | The orange of a good sambal.
- `rose_quartz` | Rose Quartz in rock | 108x18 | seam (6 fr) | Given in pairs, or not at all.
- `citrine` | Citrine in rock | 108x18 | seam (6 fr) | Holds a little afternoon.
- `amethyst` | Amethyst in rock | 108x18 | seam (6 fr) | Purple all through. The caves grow it like fruit.
- `smoky_quartz` | Smoky Quartz in rock | 108x18 | seam (6 fr) | Look through it and everything is evening.
- `turquoise` | Turquoise in rock | 108x18 | seam (6 fr) | Sailors sewed it into their hems for luck.
- `malachite` | Malachite in rock | 108x18 | seam (6 fr) | Its rings look like a tree that dreamed of the sea.
- `moonstone` | Moonstone in rock | 108x18 | seam (6 fr) | Cold on one side, always.
- `garnet` | Garnet in rock | 108x18 | seam (6 fr) | A pomegranate seed that got serious.
- `peridot` | Peridot in rock | 108x18 | seam (6 fr) | Volcanoes spit these out by accident.
- `topaz` | Topaz in rock | 108x18 | seam (6 fr) | Warms your palm before you notice.
- `aquamarine` | Aquamarine in rock | 108x18 | seam (6 fr) | Drop it in the shallows and you will not find it again.
- `lapis_lazuli` | Lapis Lazuli in rock | 108x18 | seam (6 fr) | Old painters traded houses for this blue.
- `jade` | Jade in rock | 108x18 | seam (6 fr) | Rings softly when you tap it. Fakes only click.
- `imperial_jade` | Imperial Jade in rock | 108x18 | seam (6 fr) | The palace counted these every night.
- `spinel` | Spinel in rock | 108x18 | seam (6 fr) | Spent centuries being mistaken for a ruby.
- `zircon` | Zircon in rock | 108x18 | seam (6 fr) | Older than the island. Older than most things.
- `tourmaline` | Tourmaline in rock | 108x18 | seam (6 fr) | Pink at one end, green at the other, like a melon.
- `black_opal` | Black Opal in rock | 108x18 | seam (6 fr) | A thunderstorm the size of a thumbnail.
- `fire_opal` | Fire Opal in rock | 108x18 | seam (6 fr) | Never set it down near paper. Just in case.
- `sapphire` | Sapphire in rock | 108x18 | seam (6 fr) | The deep water, holding still.
- `emerald` | Emerald in rock | 108x18 | seam (6 fr) | Nearly always cracked. The cracks are called its garden.
- `ruby` | Ruby in rock | 108x18 | seam (6 fr) | Glows in the last light before dark.
- `diamond` | Diamond in rock | 108x18 | seam (6 fr) | Only coal that was very patient.
- `alexandrite` | Alexandrite in rock | 108x18 | seam (6 fr) | Green by day, red by lamplight. It keeps two secrets.
- `blue_garnet` | Blue Garnet in rock | 108x18 | seam (6 fr) | Everybody says garnets are red. This one was not told.
- `tanzanite` | Tanzanite in rock | 108x18 | seam (6 fr) | From one hill in the whole world, and now this one.
- `sunstone` | Sunstone in rock | 108x18 | seam (6 fr) | Navigators found the sun with it, through cloud.
- `obsidian_shard` | Obsidian Shard in rock | 108x18 | seam (6 fr) | Sharper than Mei Lin's best knife. She has checked.
- `volcanic_glass` | Volcanic Glass in rock | 108x18 | seam (6 fr) | Cooled too fast to become a stone.
- `pink_diamond` | Pink Diamond in rock | 108x18 | seam (6 fr) | Nobody knows what makes them blush.
- `red_beryl` | Red Beryl in rock | 108x18 | seam (6 fr) | For every one of these there are a hundred thousand diamonds.
- `dragon_tear` | Dragon Tear in rock | 108x18 | seam (6 fr) | Still warm. Somebody was very sad, very long ago.
- `star_of_senja` | Star of Sundown in rock | 108x18 | seam (6 fr) | Six rays, one for each hour the sunset seems to last.
- `prismatic_pearl` | Prismatic Pearl in rock | 108x18 | seam (6 fr) | Every colour, taking turns.
- `white_pearl` | White Pearl in rock | 108x18 | seam (6 fr) | An oyster's answer to a small problem.
- `black_pearl` | Black Pearl in rock | 108x18 | seam (6 fr) | From oysters that keep to themselves.
- `golden_pearl` | Golden Pearl in rock | 108x18 | seam (6 fr) | The lagoon makes perhaps three a year.
- `naga_eye` | Naga Eye in rock | 108x18 | seam (6 fr) | A naga is a great sea dragon. Put it on a shelf and it faces the door by morning.
- `tin_ore` | Tin Ore in rock | 108x18 | seam (6 fr) | Soft, pale and useful in good company. Upper Echo Caves.
- `silver_ore` | Silver Ore in rock | 108x18 | seam (6 fr) | It rings when you tap it. Echo Caves below floor 30, and the temple.

### `big`

- `stump` | Great Stump | 48x44 | v0 v1 v2 | huge old stump with rings, needs a copper axe
- `log` | Fallen Giant | 48x44 | v0 v1 v2 v3 | fallen giant log
- `ironwood` | Petrified Ironwood | 48x44 | v0 v1 v2 | grey petrified stump with pale blue crystal in the cracks
- `boulder` | Mossy Boulder | 48x44 | v0 v1 v2 v3 v4 | mossy grey-brown boulder
- `basalt` | Basalt Block | 48x44 | v0 v1 v2 v3 v4 | cluster of dark six-sided columns
- `goldrock` | Gold-Veined Crag | 48x44 | v0 v1 v2 v3 v4 | brown crag with fat veins of gold
- `meteor` | Fallen Star | 48x44 | v0 v1 v2 v3 v4 | deep blue fallen star rock with glowing cracks

## List 5. Buildings (batch 3)

ID | name | map | footprint | canvas | body | wall and roof colour | sign shows | states. The owner is given where a house belongs to one person.

- `home_1` | First house | farm | 7x4 | 120x116 | on short posts with a porch, straw thatch. Chimney, woodpile and hanging plant stay the same | whole lit
- `home_2` | A second room | farm | 7x4 | 120x128 | low cabin, wide front gable, wooden shakes. Chimney, woodpile and hanging plant stay the same | whole lit
- `home_3` | A family house | farm | 7x4 | 120x112 | L shape with a side gable, red tiles. Chimney, woodpile and hanging plant stay the same | whole lit
- `home_4` | A house with a view | farm | 7x4 | 120x140 | two floors with dormers, red tiles. Chimney, woodpile and hanging plant stay the same | whole lit
- `home_5` | The big house | farm | 7x4 | 120x120 | two roof tiers with curled tips, blue-green tiles. Chimney, woodpile and hanging plant stay the same | whole lit
- `glass` | Glass | farm | 7x4 | 120x104 | glasshouse. broken: smashed panes, creepers. mended: warm glass full of green | broken mended lit
- `store` | Rosie's Store | village | 7x3 | 120x128 | two floors with dormers, tile roof, board walls. Has: awning, crates, papers, hanging plants | wall `3a8` roof `d64` | sign: kangkung | whole lit
- `clinic` | Clinic | village | 7x3 | 120x100 | L shape with a side gable, tile roof, plaster walls. Has: cross, planter | wall `eef` roof `5ab` | sign: jamu tonic | owner `anjali` | whole ruin work lit
- `museum` | Museum | village | 7x3 | 120x120 | two roof tiers with curled tips, tile roof, brick walls. Has: columns, banner | wall `ecb` roof `954` | sign: bronze drum | owner `nurul` | whole ruin work lit
- `cafe` | Ravi's Kitchen | village | 7x3 | 120x110 | one leaning roof over a shopfront, tin roof, plank walls. Has: awning, chimney, menu, lantern | wall `fc6` roof `c43` | sign: nasi lemak | owner `ravi` | whole ruin work lit
- `smith` | Mei Lin's Forge | village | 7x3 | 120x106 | broad gabled hall, shake roof, brick walls. Has: bigchimney, anvil, hanging plants | wall `998` roof `556` | sign: hammer | owner `mei` | whole ruin work lit
- `carpenter` | Miles Carpentry | village | 7x3 | 120x106 | broad gabled hall, shake roof, log walls, mirrored. Has: woodpile, saw | wall `c95` roof `863` | sign: wood | whole lit
- `dewi` | Talia's Weaving House | village | 7x3 | 120x116 | on short posts with a porch, thatch roof, plank walls. Has: cloth, lantern | wall `37a` roof `fb5` | sign: royal batik | owner `dewi` | whole ruin work lit
- `hall` | Village Hall | village | 7x3 | 120x148 | steep roof with a tall middle tower, tile roof, frame walls. Has: clockface, columns, banner, lantern | wall `fed` roof `b43` | sign: royal seal | owner `harun` | whole ruin work lit
- `home1` | The long house | village | 7x3 | 120x114 | two gables side by side, tile roof, board walls. Has: chimney, planter | wall `da7` roof `864` | owner `budi` | whole ruin work lit
- `home2` | The surf house | village | 7x3 | 120x116 | on short posts with a porch, shake roof, plank walls. Has: hanging plants, barrel | wall `8c9` roof `953` | owner `kai` | whole ruin work lit
- `home3` | The music house | village | 7x3 | 120x128 | two floors with dormers, tile roof, frame walls, mirrored. Has: planter, ivy | wall `f9a` roof `745` | owner `lani` | whole ruin work lit
- `home4` | The tinker's house | village | 7x3 | 120x117 | L shape with a side gable, tin roof, board walls, mirrored. Has: barrel, antenna | wall `adf` roof `864` | owner `tukang` | whole ruin work lit
- `statue` | Statue | village | 3x2 | 56x72 | village fountain: a teal naga coils up out of a basin, golden crown | whole
- `board` | Notice board | village | 2x1 | 40x72 | notice board with pinned papers, little roof | whole
- `trishaw` | Trishaw stop | village | 3x1 | 56x72 | trishaw waiting under a teal awning | whole
- `fishshop` | Captain Bala's Boathouse | beach | 7x3 | 120x114 | broad gabled hall, tin roof, plank walls. Has: buoys, barrel, antenna | wall `6bc` roof `357` | sign: red snapper | owner `bala` | whole ruin work lit
- `lighthouse` | Old Lighthouse | beach | 5x3 | 88x176 | tall round tower with red bands, gallery and lamp room, old door. The heart of the story | wings0 wings2 wings4 wings6 wings8
- `boat` | Captain Bala's boat | beach | 4x2 | 72x88 | small sailing boat with a striped sail, moored | whole
- `temple` | Sunken Temple | jungle | 7x4 | 120x136 | sunken stepped temple, green stone, carved face over a dark doorway, roots and water | whole
- `hut` | Old Moss's Hut | jungle | 5x3 | 88x110 | old herbalist's hut on posts, moss roof on short posts with a porch, thatch roof, log walls. Has: lantern, hanging plants | wall `864` roof `7a4` | sign: spirit lotus | whole lit
- `cave` | Echo Caves | mountain | 5x3 | 88x104 | mouth of the Echo Caves in the hill, timber props, a lantern | whole
- `lodge` | Adventurers' Lodge | mountain | 7x3 | 120x119 | low cabin, wide front gable, shake roof, log walls. Has: bigchimney, shield, barrel | wall `b74` roof `633` | sign: temple kris | whole lit
- `cshop` | Coral Isle Trader | coral | 6x3 | 104x116 | on short posts with a porch, tile roof, board walls. Has: buoys, lantern | wall `f9a` roof `3bc` | sign: sunset coral | whole lit
- `volcano` | Mount Ember | ember | 5x3 | 88x104 | mouth of Mount Ember, black rock, glow inside | whole
- `eshop` | Ember Isle Trader | ember | 6x3 | 104x100 | one leaning roof over a shopfront, tin roof, brick walls. Has: barrel, lantern | wall `544` roof `c42` | sign: emberfruit | whole lit
- `altar` | Altar of the First Tide | mist | 5x2 | 88x88 | altar of the First Tide: pale steps with a great blue pearl on top | whole
- `office` | Harbour Office | bandar | 7x3 | 120x120 | two roof tiers with curled tips, tile roof, plaster walls. Has: banner, columns | wall `e8e0d0` roof `2a5a7a` | sign: captains spyglass | whole lit
- `library` | Harbour Library | bandar | 7x3 | 120x148 | steep roof with a tall middle tower, tile roof, brick walls. Has: columns, ivy | wall `8a5a4a` roof `3a3a5a` | sign: white pearl | owner `elok` | whole ruin work lit
- `gym` | Rocky's Gym | bandar | 7x3 | 120x105 | broad gabled hall, tin roof, plaster walls. Has: banner, barrel | wall `d8a86a` roof `a83a3a` | sign: white pearl | whole lit
- `clock` | Felix Clockworks | bandar | 7x3 | 120x148 | steep roof with a tall middle tower, tile roof, board walls. Has: clockface, planter | wall `a8b8a0` roof `5a4a3a` | sign: gear | whole lit
- `lab` | Priya's Fireworks | bandar | 7x3 | 120x145 | two floors with dormers, tin roof, plaster walls, mirrored. Has: antenna, bigchimney | wall `e0a0c0` roof `6a3a7a` | sign: volcano bomb | whole lit
- `jewel` | Coco Jewels | bandar | 7x3 | 120x118 | town row house with a shaped parapet, tile roof, plaster walls. Has: awning, planter | wall `f8f0ff` roof `8a5ac8` | sign: gold pendant | whole lit
- `market` | Merbau Market | bandar | 7x3 | 120x118 | town row house with a shaped parapet, tile roof, plaster walls. Has: awning, crates, papers | wall `f0c850` roof `d8584a` | sign: potato | whole lit
- `noodle` | Baba's Noodles | bandar | 7x3 | 120x140 | two floors with dormers, tile roof, plank walls. Has: awning, lantern, chimney | wall `d84a3a` roof `3a2a2a` | sign: laksa | owner `baba` | whole ruin work lit
- `bakery` | Bonnie's Bakery | bandar | 7x3 | 120x114 | two gables side by side, shake roof, brick walls, mirrored. Has: awning, chimney, planter | wall `fbe0c0` roof `c87a4a` | sign: country loaf | owner `rosnah` | whole ruin work lit
- `barber` | Raju's Chair | bandar | 7x3 | 120x118 | town row house with a shaped parapet, tile roof, plaster walls. Has: barberpole, papers | wall `f0f8ff` roof `3a6ac8` | sign: coral comb | whole lit
- `sushi` | Kenji's Counter | bandar | 7x3 | 120x120 | two roof tiers with curled tips, tile roof, plank walls. Has: cloth, lantern | wall `3a4a5a` roof `1a2a3a` | sign: wasabi | whole lit
- `perfume` | House of Violet | bandar | 7x3 | 120x100 | L shape with a side gable, tile roof, frame walls. Has: awning, hanging plants, ivy | wall `f8c8d8` roof `a84a7a` | sign: perfume of senja | whole lit
- `stage` | Merbau Stage | bandar | 7x3 | 120x120 | two roof tiers with curled tips, tile roof, board walls. Has: columns, banner, lantern | wall `c83a5a` roof `f0c040` | sign: shadow puppet | whole lit
- `garage` | Heavy Works Garage | bandar | 7x3 | 120x100 | one leaning roof over a shopfront, tin roof, brick walls. Has: garage, barrel | wall `8a9098` roof `e8a020` | sign: engine | whole lit
- `home5bandar` | Harbour House | bandar | 7x3 | 120x116 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `f0b0a0` roof `8a4a3a` | owner `salmah` | whole ruin work lit
- `home6bandar` | Shipwright's Row | bandar | 7x3 | 120x114 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `a0d0c8` roof `3a6a6a` | owner `hakim` | whole ruin work lit
- `home7bandar` | The players' lodging | bandar | 7x3 | 120x140 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `f0d890` roof `a8643a` | owner `siew` | whole ruin work lit
- `home8bandar` | The net loft | bandar | 7x3 | 120x114 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `c0b0e0` roof `5a4a8a` | owner `omar` | whole ruin work lit
- `home9bandar` | The Captain's rest | bandar | 7x3 | 120x119 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `f0b0a0` roof `8a4a3a` | owner `lim` | whole ruin work lit
- `home10bandar` | The button house | bandar | 7x3 | 120x105 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `a0d0c8` roof `3a6a6a` | owner `mimi` | whole ruin work lit
- `home11bandar` | The young mayor's house | bandar | 7x3 | 120x116 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `f0d890` roof `a8643a` | owner `sofea` | whole ruin work lit
- `floatshop` | Lily's Floating Market | stilt | 7x3 | 120x109 | one leaning roof over a shopfront, tin roof, plank walls, mirrored. Has: awning, crates | wall `f0a0b8` roof `3a9a8a` | sign: pink lotus | owner `bunga` | whole ruin work lit
- `home5stilt` | Elder Marlin's house | stilt | 7x3 | 120x116 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `a8d0d8` roof `4a7a8a` | owner `laut` | whole ruin work lit
- `home6stilt` | The divers' house | stilt | 7x3 | 120x114 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `f0c898` roof `9a5a3a` | owner `mutiara` | whole ruin work lit
- `home7stilt` | The school on stilts | stilt | 7x3 | 120x123 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `d0e0a0` roof `6a8a4a` | owner `intan` | whole ruin work lit
- `home8stilt` | The healer's house | stilt | 7x3 | 120x116 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `e8b0a0` roof `8a4a4a` | owner `cempaka` | whole ruin work lit
- `stall` | A stall under a black cloth | stilt | 4x2 | 72x100 | a night stall under a black cloth. It sells strange seeds one leaning roof over a shopfront, tin roof, plank walls. Has: lantern | wall `2a2a3a` roof `4a3a6a` | sign: rafflesia | whole lit
- `teahouse` | Camille's Tea House | highland | 7x3 | 120x120 | two roof tiers with curled tips, tile roof, frame walls. Has: lantern, planter | wall `c8d8a0` roof `4a6a4a` | sign: dried tea | owner `seri` | whole ruin work lit
- `windmill` | Gale's Windmill | highland | 5x3 | 88x128 | white tower mill with a red cap. Body without sails | body sails (8 fr)
- `home5highland` | The painters' house | highland | 7x3 | 120x114 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `e0d0b0` roof `6a5a4a` | owner `embun` | whole ruin work lit
- `home6highland` | The twins' house | highland | 7x3 | 120x119 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `b8c8d8` roof `4a5a7a` | owner `jati` | whole ruin work lit
- `home7highland` | The star house | highland | 7x3 | 120x105 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `f0d0c0` roof `8a5a5a` | owner `langit` | whole ruin work lit
- `home8highland` | The rangers' house | highland | 7x3 | 120x116 | a home in the style of its village. Copy the plan from the reference sheet and give it the owner's character | wall `d8e0b8` roof `5a7a4a` | owner `rimau` | whole ruin work lit
- `bigtent` | The Red Tents | padang | 8x3 | 136x100 | great striped tent of the riders | wall `c8382a` roof `e8543a` | owner `gombak` | whole ruin work lit
- `tent0` | The Khan's own tent | padang | 5x2 | 88x66 | round felt tent of the plains, one family | wall `d8a86a` roof `b8783a` | owner `nomad` | whole ruin work lit
- `tent1` | The riders' tent | padang | 5x2 | 88x66 | round felt tent of the plains, one family | wall `a84a3a` roof `8a2a2a` | owner `altan` | whole ruin work lit
- `tent2` | The falconer's tent | padang | 5x2 | 88x66 | round felt tent of the plains, one family | wall `4a7a8a` roof `2a5a6a` | owner `sarnai` | whole ruin work lit
- `tent3` | The collector's tent | padang | 5x2 | 88x66 | round felt tent of the plains, one family | wall `e0c080` roof `b89048` | owner `temuri` | whole ruin work lit
- `pillar0` | Old stones | padang | 2x1 | 40x70 | tall broken pillar of an old kingdom | whole
- `pillar1` | Old stones | padang | 2x1 | 40x70 | shorter broken pillar | whole
- `pillar2` | Old stones | padang | 2x1 | 40x70 | tallest pillar, carved | whole
- `pillar3` | Old stones | padang | 2x1 | 40x70 | fallen stub, half in the grass | whole
- `rigmess` | The kitchen | rig | 7x3 | 120x128 | kitchen cabin of the oil rig, tough and cheerful | wall `f0e0c0` roof `c84a3a` | sign: steamed rice | whole lit

### `farm_building`

Levels 1, 2 and 3 of the coop and the barn are the same picture today. Make each level visibly bigger or better: more windows, a loft, a lean-to, a weather vane.

- `coop_1` | Coop size 1 | 5x3 | 88x101 | Home for chickens, ducks, quail and other small animals.
- `coop_2` | Coop size 2 | 5x3 | 88x101 | Home for chickens, ducks, quail and other small animals.
- `coop_3` | Coop size 3 | 5x3 | 88x101 | Home for chickens, ducks, quail and other small animals.
- `barn_1` | Barn size 1 | 6x3 | 104x108 | Home for cows, goats, sheep and buffalo.
- `barn_2` | Barn size 2 | 6x3 | 104x108 | Home for cows, goats, sheep and buffalo.
- `barn_3` | Barn size 3 | 6x3 | 104x108 | Home for cows, goats, sheep and buffalo.
- `silo_1` | Rice Store | 3x2 | 64x124 | Feeds every animal by itself each morning.
- `shed_1` | Processing Shed | 5x3 | 88x97 | Every machine on the farm finishes 15% faster.
- `statuegold_1` | Golden Naga Statue | 3x2 | 56x84 | Gives one Sea Pearl Shard every Sunday. Pure vanity otherwise.

### `mystery`

48x48 each. The words are the story steps as the player reads them. The `stepN` picture is how it looks **while** step N is waiting.

- `spring` | The Dry Spring | on farm | states: step0 step1 step2 done
  - step0: A ring of old stones, half sunk in the grass. The hole in the middle is dry, but it smells of rain. You put your ear to it. Something is dripping, a long way down, behind something heavy. A beam has come down across the shaft. This needs somebody who knows timber or stone, and has a rope.
  - step1: A bucket let down comes back damp. The walls drink the water before it can rise. The old lining has crumbled away. What do potters use to keep water in? Clay would hold it. Ten lumps, pressed in by hand.
  - step2: The spring is mended, and still dry. It is waiting for something. So are you. The ground up the hill has to drink first. Come and stand here while it rains.
  - done: The spring talks to itself all day.
- `banyan` | The Hungry Banyan | on village | states: step0 step1 step2 step3 step4 done
  - step0: An old stump with one green shoot and a stone bowl in its roots. The bowl is very clean. Somebody has scratched three pictures inside the bowl. The first one has petals. It wants a flower. Any flower.
  - step1: The shoot is a hand taller. The bowl looks patient. Perhaps tomorrow.
  - step2: The second picture is round, with a stalk. Something sweet, off a tree or a vine. It wants a fruit. Any fruit.
  - step3: There are four leaves now, and they follow you when you walk past.
  - step4: The third picture has steam coming off it. It has had the garden. Now it wants to know if you can cook. It wants a cooked dish. Any dish, made in your own kitchen.
  - done: The banyan has a hundred leaves, and all of them have opinions.
- `chest` | The Chest Without a Keyhole | on beach | states: step0 done
  - step0: An iron chest in the sand. No key, no hole for one. Four pictures on the lid, and they sink when you press them. Under the salt there are words: "I rise. He comes out to look at me. Then they go fishing. Then she counts them home." I rise: the sun. Then the crab, then the boat, then the moon.
  - done: It is empty now, and seems relieved.
- `harp` | The Wind Harp | on village | states: step0 step1 step2 done
  - step0: A tall crooked frame with pegs along the top. Something used to be stretched between them. When you flick a peg, the whole frame wants to hum and cannot. It needs strings. Two spools of thread would do, or two bars of copper, drawn thin.
  - step1: You pluck one. A dog in the next street leaves home. It is strung, but it is not tuned. Somebody with music in them should sit with it for a day.
  - step2: Tuned and ready. It does not want fingers. It is called a wind harp for a reason. Come and stand here on a windy day.
  - done: It plays whether or not anybody is listening. Usually the goats are.
- `bell` | The Bell Under the Sea | on beach | states: step0 step1 step2 done
  - step0: A thick chain runs from a stone post straight down the sand and into the sea. Fishermen do not sit near this post after dark. Ask them why and they look at their feet. Come back in the evening, after six, and listen.
  - step1: There is a bell on the other end of this chain. You pull. The sea pulls back, and it has had more practice. You want somebody who is at home in deep water, or in a boat.
  - step2: The bell is up, green and crusted and shut tight. The clapper will not move. Rust. It only wants loosening. Any oil from the kitchen would do.
  - done: You can hear it from the farm if the wind is kind.
- `eggs` | Somebody's Eggs | on beach | states: step0 step1 step2 done
  - step0: A dent in the sand, and in the dent, something round and white. Then another. Then you stop counting. There are gull prints all round it. They have been reading the menu. A little fence would keep the gulls off. Ten pieces of wood.
  - step1: The sand is warm, and very quiet, and busy underneath. Give it a few days.
  - step2: The sand is twitching. They will not come out while the gulls are up. Come back after six, when it is getting dark.
  - done: The fence is still up. There are always more eggs.
- `hive` | The Hive That Hums Wrong | on jungle | states: step0 step1 done
  - step0: A hive as big as a cupboard, in a split tree. It hums one long flat note, and it does not sound like contentment. You step closer. The note goes up. You step back. Somebody who understands small wild things should listen to it first.
  - step1: Hungry bees, and nothing in bloom near them. You could bring the garden to the bees. Five flowers, any kind, all of one kind at a time.
  - done: The hive hums something you almost know the words to.
- `drum` | The Rain Drum | on jungle | states: step0 step1 done
  - step0: A drum the size of a cartwheel, on three carved frogs. It has no top. The frogs are looking up, with their mouths open. Something tight and strong could be stretched over it. Good cloth, off a loom.
  - step1: Both hands Wait You hit it. Nothing falls out of the sky.
  - done: The frogs have had a good year.
- `faces` | Four Stone Faces | on mountain | states: step0 step1 done
  - step0: Four faces on one stone, all wearing a green beard of moss. You scratch at the moss with a nail. Under it, somebody is smiling. Something to scrub with. Sea salt, sage, or any good oil.
  - step1: The one asleep The one squinting The one yawning
  - done: They nod when you go by with a pickaxe.
- `hot` | The Warm Stones | on mountain | states: step0 step1 done
  - step0: A shallow bowl of rock. The snow never settles on it, people say, and there is no snow here either. The stones are warm. There is a smell of eggs that you decide not to blame on anybody. Somebody scientific, or a healer, ought to say whether this is safe.
  - step1: The bowl leaks on the low side. If it had a wall there, it would fill. Forty stones would build the wall.
  - done: The water is always the right temperature. Nobody knows how it knows.
- `water` | The Sour Water | on mangrove | states: step0 step1 step2 step3 done
  - step0: A backwater the colour of old tea. No bubbles, no crabs, no mosquitoes. Even the mosquitoes. You dip a finger. It stings. Somebody who studies living things should test it.
  - step1: Something chalky, to sweeten it. The beach is covered in it. Five sea shells of one kind, crushed and thrown in.
  - step2: Now something black and full of tiny holes. It comes out of the caves, and out of anybody's stove. Five lumps of coal, in a sack, where the water comes in.
  - step3: It is clearer at the edges already. Give it a few days.
  - done: You can see right down to the roots. A crab waves. It may be a threat.
- `path` | The Lantern Path | on mangrove | states: step0 step1 done
  - step0: A row of little glass houses on sticks, each with a door the size of a thumb. All empty. They were never made for candles. There is a tiny perch in each one. Something small that brings its own light. Three of them, caught with a net on a warm evening.
  - step1: Three lights in the daytime are not much of a show. They are waiting for their cue. Come back after seven in the evening.
  - done: They blink when you go by. You have started to blink back.
- `mirror` | The Sun Mirror | on highland | states: step0 step1 step2 done
  - step0: A bronze dish on a pole, black with a hundred years of weather. Where your sleeve touched it there is a small gold smear with your face in it. Good cloth and a lot of elbow would bring it up.
  - step1: It turns, stiffly, and points at a cow. There are tiny marks round the rim. Hours, or stars. Somebody who works with stars, clocks or things that turn could set it right.
  - step2: Set right, and still dull. The marks all point straight up. Come on a clear day, around noon.
  - done: You can shave in it, if you have the nerve.
- `cellar` | The Door in the Hill | on farm | states: step0 step1 step2 done
  - step0: Try the locks An iron door, set into a hump of earth a few steps from your own front door. Three locks, and over each one somebody has scratched a picture: a hen, a bat, a lamp. The hen lock is polished by use. Only one person here has walked your grandfather's fields for thirty years and talks to his hens. Elder Henry would have to know you better (3 hearts). Elder Henry's key is on your doorstep, tied to an egg. "He gave me this to lose," says the note. "I am very bad at losing things." The first lock turns.
  - step1: Try the locks The hen lock hangs open. The next picture is a bat, hanging over five short lines. Five lines, or five floors. Something was left at floor 5 of Echo Caves. The key from floor 5 was wedged behind the ladder, wrapped in a page about beans. It fits. The second lock drops into the grass.
  - step2: Try the locks One lock left. The picture is a lamp with eight rays, and one ray has been scratched deeper than the rest. The lighthouse has eight wings. One whole wing might be enough. It was hanging in the lighthouse, on a nail behind the first wall that you mended, with your name on it. YOUR name. The door swings in without a sound.
  - done: Cool air, the smell of wood and old paper. Somebody spent a great many evenings down here.
- `gate` | The Moon Gate | on jungle | states: step0 step1 done
  - step0: Two stone posts and nothing between them. The air there is slightly out of step with the rest of the air. There are fourteen small hollows round the base.
  - step1: All fourteen hollows are glowing. There is a fifteenth, at the very top, and it is dark. It is the shape of a small round stone, and it is cold, and it is white. A moonstone would fit. They turn up deep underground.
  - done: It hums when you walk by, like somebody holding a door.

### `road_block`

- `rocks` | The mountain road | `tall` 46x96, `flat` 92x48 | a rockfall of boulders and dark basalt
- `tree` | The jungle path | `tall` 46x96, `flat` 92x48 | huge fallen trees across the path
- `boards` | The mangrove boardwalk; The rope bridge to Windgrass Plains | `tall` 46x96, `flat` 92x48 | a broken boardwalk: rotten planks, crooked posts, gaps
- `gate` | The gate to Driftwood Village; The road to Merbau Port; The pass to Dewfall Hills; The old road to New Sundown | `tall` 46x96, `flat` 92x48 | a wooden barrier with posts, crossbars and an old rope

## List 6. Props, machines, furniture, rooms (batch 4)

### `prop`

- `bush` | Bush | frame 34x28 | v0 v1 v2 v3 v4 v5 | leafy bush, some in flower
- `hedge` | Hedge | frame 20x22 | v0 v1 v2 | clipped hedge piece
- `bigbush` | Bigbush | frame 46x36 | v0 v1 v2 v3 | large bush
- `fern` | Fern | frame 28x24 | v0 v1 v2 | big jungle fern
- `fence` | Fence | frame 16x18 | v0 | village fence piece, two rails
- `bench` | Bench | frame 34x20 | v0 v1 | park bench
- `bin` | Bin | frame 18x24 | v0 v1 | rubbish bin, closed
- `binopen` | Binopen | frame 24x26 | v0 v1 | rubbish bin, open and overfull
- `bike` | Bike | frame 34x24 | v0 v1 v2 v3 | bicycle or little motorbike, 4 colours and types
- `crates` | Crates | frame 32x28 | v0 v1 v2 | stacked market crates
- `pots` | Pots | frame 30x28 | v0 v1 v2 | group of clay and glazed pots
- `stall` | Stall | frame 60x58 | v0 v1 v2 | market stall with striped roof and goods, 3 different trades
- `parasol` | Parasol | frame 52x50 | v0 v1 v2 | beach parasol
- `mat` | Mat | frame 34x16 | v0 v1 v2 | beach mat with somebody's things
- `boatup` | Boatup | frame 56x30 | v0 v1 v2 | rowing boat pulled up on land
- `nets` | Nets | frame 48x36 | v0 v1 | fishing nets drying on poles
- `drum` | Drum | frame 16x22 | v0 v1 v2 | oil drum
- `hay` | Hay | frame 28x22 | v0 v1 | hay bale
- `cart` | Cart | frame 44x32 | v0 | wooden hand cart
- `log` | Log | frame 44x36 | v0 v1 v2 v3 | fallen log
- `boulder` | Boulder | frame 40x36 | v0 v1 v2 v3 v4 v5 | boulder
- `lavarock` | Lavarock | frame 40x36 | v0 v1 v2 v3 v4 v5 | black rock with red cracks
- `lantern` | Lantern | frame 16x30 | v0 v1 | stone lantern
- `planter` | Planter | frame 32x34 | v0 v1 v2 v3 | stone planter with flowers
- `post` | Post | frame 10x28 | v0 v1 v2 | mooring post in water, rope
- `buoy` | Buoy | frame 16x22 | v0 v1 | floating buoy
- `searock` | Searock | frame 32x25 | v0 v1 v2 v3 | rock in the sea with weed and foam line
- `sandcastle` | Sandcastle | frame 30x24 | v0 | proud, slightly melting sandcastle
- `pole` | Pole | frame 34x84 | v0 | street pole with wires and lamp
- `well` | Well | frame 40x48 | v0 | village well with a roof
- `nest` | Nest | frame 20x12 | v0 | ground nest with eggs
- `cone` | Cone | frame 14x18 | v0 | traffic cone
- `hydrant` | Hydrant | frame 16x22 | v0 | fire hydrant
- `lamppost` | Street lamp | frame 16x40 | still lit
- `mailbox` | Your mailbox | frame 18x26 | still
- `shipping_crate` | Shipping crate | frame 36x28 | still
- `ladder_down` | Ladder down (hole) | frame 20x26 | still
- `ladder_up` | Ladder up | frame 20x26 | still
- `chest` | Treasure chest, six tiers | frame 18x25 | t0 (4 fr) t1 (4 fr) t2 (4 fr) t3 (4 fr) t4 (4 fr) t5 (4 fr) | 4 frames: shut, loosened, half open, open with the glow of treasure
- `walltorch` | Wall torch | frame 10x18 | burn (4 fr) | 4 frames

### `fence`

- `bamboo` `stone` `hardwood` | `link`, 16 frames of 18x25

### `placed`

All 24x40, anchor (12, 37).

- `storage_chest` | Storage Chest | chest | still | Holds 36 stacks. Place it indoors or outdoors.
- `preserves_crock` | Preserves Crock | machine | still busy (4 fr) done | Fruit into jam, vegetables into pickles. Place it indoors or outdoors.
- `cordial_press` | Cordial Press | machine | still busy (4 fr) done | Fruit into bottled cordial. Place it indoors or outdoors.
- `drying_rack` | Drying Rack | machine | still busy (4 fr) done | Vegetables into crisps. Place it outdoors.
- `essence_still` | Essence Still | machine | still busy (4 fr) done | Flowers into essence. Place it indoors or outdoors.
- `garland_frame` | Garland Frame | machine | still busy (4 fr) done | Flowers into garlands. Place it indoors or outdoors.
- `clay_furnace` | Clay Furnace | machine | still busy (4 fr) done | Smelts 5 ore with 1 coal. Place it outdoors. It is too hot and smoky for a house.
- `charcoal_kiln` | Charcoal Kiln | machine | still busy (4 fr) done | 10 wood into charcoal and coal. Place it outdoors. It is too hot and smoky for a house.
- `beehive_box` | Beehive Box | machine | still busy (4 fr) done | Makes honey every few days on its own. Place it outdoors.
- `kaya_pot` | Kaya Pot | machine | still busy (4 fr) done | Kaya is coconut egg jam. Eggs into kaya spread. Place it indoors or outdoors.
- `cheese_churn` | Cheese Churn | machine | still busy (4 fr) done | Milk into cheese or curd. Place it in a basement, where it is cool and dark. The hatch in your house leads down to yours.
- `loom` | Loom | machine | still busy (4 fr) done | Cotton, wool or silk into cloth. Place it indoors or outdoors.
- `batik_dye_table` | Batik Dye Table | machine | still busy (4 fr) done | Batik is cloth patterned with hot wax and dye. Cloth into batik. Place it indoors or outdoors.
- `roaster` | Roaster | machine | still busy (4 fr) done | Coffee, tea and cacao into powder. Place it indoors or outdoors.
- `smokehouse` | Smokehouse | machine | still busy (4 fr) done | Fish into smoked fish. Place it outdoors. It is too hot and smoky for a house.
- `coconut_mill` | Coconut Mill | machine | still busy (4 fr) done | Coconut into coconut milk. Place it indoors or outdoors.
- `oil_press` | Oil Press | machine | still busy (4 fr) done | Coconut or peanuts into oil. Place it indoors or outdoors.
- `sugar_boiler` | Sugar Boiler | machine | still busy (4 fr) done | Sugarcane into palm sugar. Place it outdoors. It is too hot and smoky for a house.
- `rice_mill` | Rice Mill | machine | still busy (4 fr) done | Grain into milled goods. Place it indoors or outdoors.
- `bean_vat` | Bean Vat | machine | still busy (4 fr) done | Beans into tofu, tempeh and sauce. Place it in a basement, where it is cool and dark. The hatch in your house leads down to yours.
- `ferment_barrel` | Ferment Barrel | machine | still busy (4 fr) done | Small fish and prawns into sauces. Place it in a basement, where it is cool and dark. The hatch in your house leads down to yours.
- `seed_extractor` | Seed Extractor | machine | still busy (4 fr) done | Turns any crop into its seeds. Place it indoors or outdoors.
- `recycler` | Recycler | machine | still busy (4 fr) done | Trash into useful materials. Place it outdoors.
- `gem_garden` | Gem Garden | machine | still busy (4 fr) done | Grows a copy of any gem over a few days. Place it indoors or outdoors.
- `mushroom_log` | Mushroom Log | machine | still busy (4 fr) done | Grows mushrooms on its own. Place it outdoors or in a basement.
- `fish_trap` | Fish Trap | machine | still busy (4 fr) done | Set beside water, add bait, collect tomorrow. Place it outdoors.
- `mystic_loom` | Mystic Loom | machine | still busy (4 fr) done | Weaves monster drops into random charms. Place it indoors or outdoors.
- `simple_sprinkler` | Simple Sprinkler | sprinkler | still spray (4 fr) | Waters 4 tiles every morning. Place it outdoors or in the greenhouse.
- `good_sprinkler` | Good Sprinkler | sprinkler | still spray (4 fr) | Waters 8 tiles every morning. Place it outdoors or in the greenhouse.
- `great_sprinkler` | Great Sprinkler | sprinkler | still spray (4 fr) | Waters 24 tiles every morning. Place it outdoors or in the greenhouse.
- `monsoon_sprinkler` | Monsoon Sprinkler | sprinkler | still spray (4 fr) | Waters 48 tiles every morning. Place it outdoors or in the greenhouse.
- `scarecrow` | Scarecrow | deco | still | Keeps birds off crops within 8 tiles. Place it outdoors or in the greenhouse.
- `bamboo_torch` | Bamboo Torch | deco | still lit (4 fr) | The only light that will stand in a cave. Place it anywhere, even in a cave.
- `stone_lantern` | Stone Lantern | deco | still lit (4 fr) | Night bugs gather around its light. Place it outdoors.
- `garden_gate` | Garden Gate | deco | still | You can walk through it. Buffalo cannot. Place it outdoors.
- `campfire` | Campfire | kitchen | still busy (4 fr) | Cook anywhere outdoors. Place it outdoors or in a cave. Never indoors.
- `mini_shipping_box` | Mini Shipping Box | ship | still | A second place to sell overnight. Place it outdoors.
- `sawmill_bench` | Sawmill Bench | machine | still busy (4 fr) done | Wood into planks, hardwood into beams, fibre into paper. Place it outdoors.
- `stone_crusher` | Stone Crusher | machine | still busy (4 fr) done | Stone into glass sand, shells into powder. Place it outdoors.
- `alloy_crucible` | Alloy Crucible | machine | still busy (4 fr) done | Smelts tin and silver, casts glass, and joins two metals into a better one. Place it outdoors. It is too hot and smoky for a house.
- `clay_oven` | Clay Oven | machine | still busy (4 fr) done | Flour into bread, pastry and cakes that keep. Place it outdoors. It is too hot and smoky for a house.
- `pigment_mortar` | Pigment Mortar | machine | still busy (4 fr) done | Bugs, flowers, roots and shells into dyes and inks. Place it indoors or outdoors.
- `apothecary_table` | Apothecary Table | machine | still busy (4 fr) done | Wild plants, spices and monster drops into remedies. Place it indoors or outdoors.
- `ageing_cask` | Ageing Cask | machine | still busy (4 fr) done | Time turns cordial into reserve, and cheese into something grand. Place it in a basement, where it is cool and dark. The hatch in your house leads down to yours.
- `jewellers_bench` | Jewellers Bench | machine | still busy (4 fr) done | Cuts gems, then sets them in metal. Place it indoors or outdoors.
- `tailors_table` | Tailors Table | machine | still busy (4 fr) done | Cloth, thread and dye into fine clothing. Place it indoors or outdoors.
- `parts_bench` | Parts Bench | machine | still busy (4 fr) done | Gears, wire, engines and circuits. Place it indoors or outdoors.
- `cabinet_bench` | Cabinet Bench | machine | still busy (4 fr) done | Makes furniture for a fraction of the shop price. Place it indoors or outdoors.
- `packing_table` | Packing Table | machine | still busy (4 fr) done | Combines finished goods into gift sets for the export boat. Place it indoors or outdoors.
- `tool_table` | Tool Table | device | still busy (4 fr) | Lay a tool on it with the right bars and it is better a few days later. You need the lesson for that metal from Mei Lin. Place it indoors or outdoors.
- `storm_mast` | Storm Mast | device | still busy (4 fr) | Lightning strikes it on stormy nights, and sometimes in plain rain, and leaves a Storm Cell. Only one mast is struck a night. Place it outdoors.
- `tempo_coil` | Tempo Coil | device | still busy (4 fr) | Feed it a Storm Cell and every machine within four tiles finishes at once. Place it indoors or outdoors.
- `cloud_jar` | Cloud Jar | device | still busy (4 fr) | Leave it out in the rain and it fills with three clouds. Open one on a dry day to water the whole field. Place it outdoors.
- `season_dome` | Season Dome | device | still busy (4 fr) | Inside two tiles of it, every season is the right one. A Storm Cell keeps it warm for ten days. Place it outdoors or in the greenhouse.
- `twin_gate` | Twin Gate | device | still busy (4 fr) | Set two of them anywhere on the islands. Step into one and out of the other. Place it outdoors.
- `crab_porter` | Crab Porter | device | still busy (4 fr) | At dawn it carries finished goods from machines within six tiles to the nearest chest. Paid in rubbish: one piece buys three mornings. Place it indoors or outdoors.
- `monkey_foreman` | Monkey Foreman | device | still busy (4 fr) | At dawn it loads idle machines within six tiles with whatever they made last, if your chests hold the ingredients. Paid in fruit: one buys two mornings. Place it indoors or outdoors.
- `golem_farmhand` | Golem Farmhand | device | still busy (4 fr) | At dawn it picks ripe crops within four tiles, puts them in the nearest chest, and sows again if that chest holds the seed. Runs fourteen days on a Storm Cell. Place it outdoors or in the greenhouse.

### `fixture`

- `fx_cart` | Harvest Cart | 44x32 | still | Grandfather painted the wheels once a year. Decoration only. Place it on your farm.
- `fx_hay` | Hay Bale | 28x22 | still | Smells of the last dry season. Decoration only. Place it on your farm.
- `fx_bed` | My Bed | 40x58 | lv1 lv2 lv3 lv4 lv5 | Set it down at home to sleep in it.
- `fx_kitchen` | My Kitchen | 72x52 | lv1 lv2 lv3 lv4 lv5 | Set it down at home to cook on it.
- `fx_calendar` | Tide Calendar | 24x32 | still | Hang it on the back wall at home.
- `fx_album` | Decorating Book | 24x32 | still | Hang it on the back wall at home. It holds your furniture and wallpaper.

### `furniture`

ID | name | group | footprint | canvas | facts | states. All `base` files use the three ramps A, B, C.

- `seat` | Pandan Stool | Seats | you can sit on it | 1x1 | 24x26 | base
- `chair` | Kampung Chair | Seats | you can sit on it | 1x1 | 24x36 | base
- `barstool` | Tall Stool | Seats | you can sit on it | 1x1 | 24x34 | base
- `beanbag` | Beanbag | Seats | you can sit on it | 1x1 | 24x26 | base
- `zabuton` | Floor Cushion | Seats | you can sit on it | 1x1 | 24x14 | base
- `rocker` | Rocking Chair | Seats | you can sit on it | 1x1 | 24x40 | base
- `wingchair` | Wing Chair | Seats | you can sit on it | 1x1 | 24x44 | base
- `armchair` | Armchair | Seats | you can sit on it | 2x1 | 40x38 | base
- `bench` | Long Bench | Seats | you can sit on it | 3x1 | 56x26 | base
- `loveseat` | Porch Bench | Seats | you can sit on it | 2x1 | 40x36 | base
- `sofa` | Sofa | Seats | you can sit on it | 3x1 | 56x40 | base
- `sectional` | Wide Sofa | Seats | you can sit on it | 4x1 | 72x42 | base
- `peacock` | Peacock Chair | Seats | you can sit on it | 2x1 | 40x56 | base
- `hammock` | Hammock | Seats | you can sit on it | 4x1 | 72x42 | base
- `swing` | Porch Swing | Seats | you can sit on it | 3x1 | 56x54 | base
- `throne` | Carved Throne | Seats | you can sit on it | 2x1 | 40x60 | base
- `barber` | Barber Chair | Seats | 1x1 | 24x40 | base
- `table` | Plank Table | Tables | things may stand on it, top at 20 px | 2x1 | 40x34 | base
- `dining` | Supper Table | Tables | things may stand on it, top at 22 px | 2x1 | 40x36 | base
- `roundtable` | Round Table | Tables | things may stand on it, top at 18 px | 2x1 | 40x32 | base
- `coffee` | Glass Coffee Table | Tables | things may stand on it, top at 13 px | 2x1 | 40x24 | base
- `lowtable` | Tea Table | Tables | things may stand on it, top at 14 px | 2x1 | 40x26 | base
- `sidetable` | Bedside Table | Tables | things may stand on it, top at 19 px | 1x1 | 24x28 | base
- `console` | Hall Table | Tables | things may stand on it, top at 23 px | 3x1 | 56x32 | base
- `desk` | Writing Desk | Tables | things may stand on it, top at 24 px | 2x1 | 40x40 | base
- `vanity` | Dressing Table | Tables | things may stand on it, top at 20 px | 2x1 | 40x54 | base
- `bartop` | Island Bar | Tables | things may stand on it, top at 25 px | 3x1 | 56x42 | base
- `teacart` | Tea Cart | Tables | 2x1 | 40x36 | base
- `workbench` | Hobby Bench | Tables | things may stand on it, top at 24 px | 3x1 | 56x40 | base
- `case` | Glass Case | Tables | 1x1 | 24x44 | base
- `counter` | Kitchen Counter | Tables | things may stand on it, top at 22 px | 2x1 | 40x32 | base
- `display` | Market Stand | Tables | 2x1 | 40x36 | base
- `cot` | Single Bed | Beds | 2x2 | 40x48 | base
- `futon` | Futon | Beds | lies flat | 2x2 | 40x36 | base
- `bed` | Couch Bed | Beds | 3x1 | 56x40 | base
- `bunk` | Bunk Bed | Beds | 2x2 | 40x72 | base
- `canopy` | Canopy Bed | Beds | 3x2 | 56x76 | base
- `bigbed` | Double Bed | Beds | 2x3 | 40x58 | base
- `petbed` | Pet Bed | Beds | 1x1 | 24x18 | base
- `carriage` | Old Pram | Beds | 2x1 | 40x40 | base
- `trunk` | Travel Trunk | Storage | things may stand on it, top at 20 px | 2x1 | 40x30 | base
- `basket` | Laundry Basket | Storage | 1x1 | 24x24 | base
- `crates` | Stacked Crates | Storage | 1x1 | 24x36 | base
- `barrel` | Rain Barrel | Storage | 1x1 | 24x30 | base
- `bookcase` | Tall Bookcase | Storage | things may stand on it, top at 56 px | 1x1 | 24x62 | base
- `shelf` | Wide Bookcase | Storage | things may stand on it, top at 48 px | 2x1 | 40x54 | base
- `wardrobe` | Wardrobe | Storage | 2x1 | 40x62 | base
- `tallboy` | Tallboy | Storage | things may stand on it, top at 44 px | 1x1 | 24x52 | base
- `dresser0` | Dresser with a Set | Storage | things may stand on it, top at 26 px | 2x1 | 40x46 | base
- `dresser1` | Dresser with Flowers | Storage | things may stand on it, top at 26 px | 2x1 | 40x46 | base
- `dresser2` | Dresser with a Wireless | Storage | things may stand on it, top at 26 px | 2x1 | 40x46 | base
- `china` | China Cabinet | Storage | 2x1 | 40x62 | base
- `cabinet` | Rattan Cabinet | Storage | things may stand on it, top at 38 px | 2x1 | 40x48 | base
- `shoerack` | Shoe Rack | Storage | 2x1 | 40x30 | base
- `bottlerack` | Bottle Rack | Storage | 1x1 | 24x46 | base
- `goods` | Pantry Shelf | Storage | 2x1 | 40x58 | base
- `fridge` | Icebox | Storage | 1x1 | 24x50 | base
- `gclock` | Tall Clock | Household | 1x1 | 24x62 | base move (4 fr)
- `piano` | Upright Piano | Household | 3x1 | 56x48 | base
- `gramophone` | Gramophone | Household | 1x1 | 24x46 | base move (4 fr)
- `telly` | Television | Household | 2x1 | 40x46 | base move (4 fr)
- `arcade` | Arcade Machine | Household | 1x1 | 24x60 | base move (4 fr)
- `hearth` | Fireplace | Household | 3x1 | 56x62 | base move (4 fr)
- `tubbath` | Bubble Bath | Household | 3x1 | 56x34 | base
- `washstand` | Washstand | Household | 1x1 | 24x42 | base
- `stove` | Charcoal Stove | Household | 2x1 | 40x46 | base move (4 fr)
- `screen` | Painted Screen | Household | 2x1 | 40x46 | base
- `telescope` | Telescope | Household | 1x1 | 24x46 | base
- `easel` | Easel | Household | 1x1 | 24x50 | base
- `drumkit` | Drum Kit | Household | 2x1 | 40x40 | base
- `loom` | Hand Loom | Household | 2x1 | 40x58 | base
- `mannequin0` | Dress Form | Household | 1x1 | 24x46 | base
- `bag` | Punch Bag | Household | 1x1 | 24x64 | base
- `aquarium` | Show Aquarium | Household | 2x1 | 40x48 | base move (4 fr)
- `floorlamp` | Reading Lamp | Lights | 1x1 | 24x50 | base lit
- `lantern` | Paper Lantern | Lights | 1x1 | 24x42 | base lit
- `arclamp` | Arc Lamp | Lights | 2x1 | 40x60 | base lit
- `tiki` | Tiki Torch | Lights | 1x1 | 24x50 | base move (4 fr)
- `candelabra` | Candelabra | Lights | 1x1 | 24x48 | base move (4 fr)
- `tablelamp` | Table Lamp | Lights | may stand on a table | 1x1 | 24x26 | base lit
- `candles` | Three Candles | Lights | may stand on a table | 1x1 | 24x20 | base move (4 fr)
- `lavalamp` | Bubble Lamp | Lights | may stand on a table | 1x1 | 24x26 | base move (4 fr)
- `fairylights` | Fairy Lights | Lights | hangs on a wall | 3x1 | 56x44 | base move (4 fr)
- `neon` | Neon Banana | Lights | hangs on a wall | 2x1 | 40x42 | base move (4 fr)
- `planter` | Fern Pot | Plants | 1x1 | 24x42 | base
- `palmpot` | Potted Palm | Plants | 1x1 | 24x58 | base
- `monstera` | Monstera | Plants | 1x1 | 24x50 | base
- `cactus` | Cactus | Plants | 1x1 | 24x38 | base
- `bonsai` | Bonsai | Plants | 1x1 | 24x36 | base
- `snakeplant` | Snake Plant | Plants | 1x1 | 24x44 | base
- `orchid` | Orchid | Plants | 1x1 | 24x40 | base
- `flowerbox` | Flower Box | Plants | 2x1 | 40x30 | base
- `bamboopot` | Potted Bamboo | Plants | 1x1 | 24x58 | base
- `lotusbowl` | Lotus Bowl | Plants | 2x1 | 40x28 | base
- `hangfern` | Hanging Fern | Plants | hangs on a wall | 1x1 | 24x50 | base
- `ivywall` | Flowering Vine | Plants | hangs on a wall | 2x1 | 40x50 | base
- `wreath` | Flower Wreath | Plants | hangs on a wall | 1x1 | 24x42 | base
- `vase` | Vase of Flowers | Ornaments | may stand on a table | 1x1 | 24x26 | base
- `fruitbowl` | Fruit Bowl | Ornaments | may stand on a table | 1x1 | 24x18 | base
- `teaset` | Tea Set | Ornaments | may stand on a table | 1x1 | 24x18 | base
- `bookpile` | Pile of Books | Ornaments | may stand on a table | 1x1 | 24x18 | base
- `photo` | Framed Photograph | Ornaments | may stand on a table | 1x1 | 24x20 | base
- `wireless` | Little Wireless | Ornaments | may stand on a table | 1x1 | 24x20 | base
- `fishbowl` | Goldfish Bowl | Ornaments | may stand on a table | 1x1 | 24x20 | base move (4 fr)
- `snowglobe` | Island Globe | Ornaments | may stand on a table | 1x1 | 24x20 | base
- `conch` | Conch on a Dish | Ornaments | may stand on a table | 1x1 | 24x18 | base
- `trinket` | Trinket Box | Ornaments | may stand on a table | 1x1 | 24x16 | base
- `parrot` | Wooden Parrot | Ornaments | may stand on a table | 1x1 | 24x30 | base
- `bigvase` | Floor Vase | Ornaments | 1x1 | 24x40 | base
- `statcat` | Cat Statue | Ornaments | 1x1 | 24x36 | base
- `statturtle` | Turtle Statue | Ornaments | 2x1 | 40x30 | base
- `statbanana` | Golden Banana | Ornaments | 1x1 | 24x46 | base
- `totem` | Totem | Ornaments | 1x1 | 24x64 | base
- `fountain` | Fountain | Ornaments | 2x1 | 40x42 | base move (4 fr)
- `pillar` | Column | Ornaments | 1x1 | 24x64 | base
- `surfrack` | Surfboards | Ornaments | 1x1 | 24x62 | base
- `umbrellas` | Umbrella Stand | Ornaments | 1x1 | 24x38 | base
- `toys` | Toy Heap | Ornaments | 1x1 | 24x22 | base
- `trainset` | Train Set | Ornaments | 2x1 | 40x20 | base move (4 fr)
- `dollhouse` | Dolls' House | Ornaments | 2x1 | 40x46 | base
- `window` | Curtained Window | Walls | hangs on a wall | 2x1 | 40x48 | base
- `picture0` | Sunset Picture | Walls | hangs on a wall | 1x1 | 24x42 | base
- `picture1` | Palm Picture | Walls | hangs on a wall | 1x1 | 24x42 | base
- `picture2` | Portrait | Walls | hangs on a wall | 1x1 | 24x42 | base
- `picture3` | Starry Picture | Walls | hangs on a wall | 1x1 | 24x42 | base
- `picture4` | Batik Picture | Walls | hangs on a wall | 1x1 | 24x42 | base
- `bigpaint` | Grand Landscape | Walls | hangs on a wall | 3x1 | 56x48 | base
- `clock0` | Wall Clock | Walls | hangs on a wall | 1x1 | 24x42 | base
- `clock1` | Round Clock | Walls | hangs on a wall | 1x1 | 24x42 | base
- `clock2` | Shell Clock | Walls | hangs on a wall | 1x1 | 24x42 | base
- `clock3` | Copper Clock | Walls | hangs on a wall | 1x1 | 24x42 | base
- `mirror` | Tall Mirror | Walls | hangs on a wall | 1x1 | 24x48 | base
- `roundglass` | Round Mirror | Walls | hangs on a wall | 1x1 | 24x44 | base
- `banner` | Pennant | Walls | hangs on a wall | 1x1 | 24x50 | base
- `tapestry` | Tapestry | Walls | hangs on a wall | 2x1 | 40x50 | base
- `bunting` | Bunting | Walls | hangs on a wall | 3x1 | 56x44 | base
- `wallshelf` | Wall Shelf | Walls | hangs on a wall | 2x1 | 40x44 | base
- `fanwall` | Great Fan | Walls | hangs on a wall | 2x1 | 40x46 | base
- `waukite` | Wau Kite | Walls | hangs on a wall | 2x1 | 40x50 | base
- `mask` | Carved Mask | Walls | hangs on a wall | 1x1 | 24x44 | base
- `fishmount` | Mounted Fish | Walls | hangs on a wall | 2x1 | 40x40 | base
- `oldmap` | Old Chart | Walls | hangs on a wall | 2x1 | 40x46 | base
- `plates` | Painted Plates | Walls | hangs on a wall | 2x1 | 40x44 | base
- `guitar` | Guitar | Walls | hangs on a wall | 1x1 | 24x50 | base
- `paddles` | Crossed Paddles | Walls | hangs on a wall | 2x1 | 40x48 | base
- `hatpegs` | Hat Pegs | Walls | hangs on a wall | 2x1 | 40x44 | base
- `porthole` | Porthole | Walls | hangs on a wall | 1x1 | 24x44 | base
- `herbs` | Drying Herbs | Walls | hangs on a wall | 2x1 | 40x46 | base
- `trophy0` | Crossed Blades | Walls | hangs on a wall | 1x1 | 24x46 | base
- `trophy1` | Old Horns | Walls | hangs on a wall | 1x1 | 24x46 | base
- `chalk` | Chalkboard | Walls | hangs on a wall | 2x1 | 40x48 | base
- `toolrack` | Tool Rack | Walls | hangs on a wall | 2x1 | 40x48 | base
- `net` | Fishing Net | Walls | hangs on a wall | 2x1 | 40x46 | base
- `mat` | Door Mat | Rugs | lies flat | 1x1 | 24x16 | base
- `rug` | Woven Rug | Rugs | lies flat | 3x2 | 56x38 | base
- `roundrug` | Round Rug | Rugs | lies flat | 2x2 | 40x36 | base
- `runner` | Runner | Rugs | lies flat | 4x1 | 72x22 | base
- `striperug` | Striped Rug | Rugs | lies flat | 3x2 | 56x38 | base
- `leafrug` | Leaf Rug | Rugs | lies flat | 3x2 | 56x38 | base
- `fishrug` | Fish Rug | Rugs | lies flat | 3x2 | 56x38 | base
- `starrug` | Starfish Rug | Rugs | lies flat | 2x2 | 40x36 | base
- `patchrug` | Patchwork Rug | Rugs | lies flat | 4x2 | 72x38 | base
- `bigrug` | Grand Carpet | Rugs | lies flat | 5x3 | 88x52 | base

### `room_piece`

These belong to one room and are not sold, so they need no colour ramps.

- `stool` | 24x30 | 1x1 tiles | plain wooden stool
- `shrine` | 24x48 | 1x1 tiles | small household shrine with offerings
- `bin` | 40x34 | 2x1 tiles | shop bin full of goods
- `sacks` | 24x30 | 1x1 tiles | rice and flour sacks
- `oven` | 56x60 | 3x1 tiles | big brick bakery oven
- `sushibar` | 56x40 | 3x1 tiles | counter with a glass case
- `cat` | 24x20 | 1x1 tiles | shop cat asleep
- `forge` | 56x62 | 3x1 tiles | stone forge with hood and coals
- `anvil` | 24x26 | 1x1 tiles | anvil on a stump
- `bolts` | 40x48 | 2x1 tiles | rolls of cloth on a rack
- `weights` | 40x30 | 2x1 tiles | gym weights
- `stage` | 152x80 | 9x2 tiles | theatre stage with curtains, 9 tiles wide
- `lab` | 56x48 | 3x1 tiles | bench with flasks and burners
- `altar` | 56x46 | 3x1 tiles | altar table
- `cauldron` | 24x34 | 1x1 tiles | bubbling cauldron
- `stairs` | 56x76 | 3x2 tiles | stairs going up
- `lens` | 40x52 | 2x1 tiles | great lighthouse lens
- `millstone` | 56x68 | 3x2 tiles | turning millstones
- `engine` | 56x46 | 3x1 tiles | ship or generator engine
- `tyres` | 24x34 | 1x1 tiles | stack of tyres
- `pole` | 24x80 | 1x1 tiles | striped or tent pole
- `globe` | 24x36 | 1x1 tiles | standing globe
- `hatch` | 40x22 | 2x1 tiles | open floor hatch with a ladder down
- `ladder` | 24x48 | 1x1 tiles | wall ladder to an opening with daylight
- `strings` | 104x48 | 6x1 tiles | wall of notes, pictures and red string

### `room`

- `wall_paper` | Dado Sprig | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_stripe` | Stripes | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_plank` | Boards | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_log` | Logs | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_brick` | Brick | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_stone` | Stone Blocks | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_bamboo` | Bamboo | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_tile` | Half Tile | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_canvas` | Tent Canvas | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_screen` | Paper Screens | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_metal` | Tin Sheet | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_batik` | Batik | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_dado` | Panelling | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_leaf` | Leaves | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_bloom` | Hibiscus | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_wave` | Waves | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_fish` | Little Fish | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_star` | Night Stars | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_diamond` | Diamonds | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_scale` | Fish Scales | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_plaid` | Plaid | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_dots` | Dots | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_fruit` | Bananas | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `wall_weave` | Woven Mat | 96x48 | base | repeats sideways. Top 4 rows ceiling beam, bottom 5 rows skirting
- `floor_plank` | Boards | 96x96 | base | repeats both ways
- `floor_slab` | Flagstones | 96x96 | base | repeats both ways
- `floor_check` | Checks | 96x96 | base | repeats both ways
- `floor_mat` | Straw Mat | 96x96 | base | repeats both ways
- `floor_carpet` | Carpet | 96x96 | base | repeats both ways
- `floor_herring` | Herringbone | 96x96 | base | repeats both ways
- `floor_hex` | Hexagons | 96x96 | base | repeats both ways
- `floor_bricks` | Brick | 96x96 | base | repeats both ways
- `floor_parquet` | Parquet | 96x96 | base | repeats both ways
- `floor_terrazzo` | Terrazzo | 96x96 | base | repeats both ways
- `floor_stars` | Star Tile | 96x96 | base | repeats both ways
- `floor_bands` | Banded Carpet | 96x96 | base | repeats both ways
- `frame_house` | House room frame | 128x96 | link | 47 link tiles for the outside rim of a room against the black
- `frame_shop` | Shop room frame | 128x96 | link | 47 link tiles for the outside rim of a room against the black
- `frame_stone` | Stone room frame | 128x96 | link | 47 link tiles for the outside rim of a room against the black
- `frame_tent` | Tent room frame | 128x96 | link | 47 link tiles for the outside rim of a room against the black
- `frame_ship` | Ship room frame | 128x96 | link | 47 link tiles for the outside rim of a room against the black
- `frame_cellar` | Cellar room frame | 128x96 | link | 47 link tiles for the outside rim of a room against the black
- `doormat` | Doormat | 32x16 | still | 
- `doorway` | Doorway | 32x16 | still | 

## List 7. Creatures (batch 5)

### `animal`

- `chicken` | Chicken | 32x32 | white hen, busy | Lives in the coop. Gives Egg. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `duck` | Duck | 32x32 | yellow-cream, low and wide | Lives in the coop. Gives Duck Egg. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `quail` | Quail | 32x32 | tiny, round, speckled | Lives in the coop. Gives Quail Egg. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `peafowl` | Peafowl | 48x40 | long eyed train, crest, proud | Lives in the coop. Gives Peacock Feather. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `rabbit` | Rabbit | 32x32 | white, soft, long ears | Lives in the coop. Gives Rabbit Charm Foot. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `silkworm` | Silkworm | 32x32 | pale caterpillar on a mulberry leaf | Lives in the coop. Gives Silk Cocoon. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) sleep (2 fr) happy (4 fr)
- `goat` | Goat | 48x40 | beard, curved horns, judging look | Lives in the barn. Gives Goat Milk. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `cow` | Cow | 48x40 | brown and white, calm, a bell | Lives in the barn. Gives Cow Milk. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `buffalo` | Buffalo | 48x40 | huge, slate grey, sweeping horns | Lives in the barn. Gives Buffalo Milk. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `sheep` | Sheep | 48x40 | cream wool in curls, dark face | Lives in the barn. Gives Wool Bundle. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)

### `pet`

- `cat` | Cat | 32x32 | ginger tabby | Pet. Follows you and lives at home. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `blackcat` | Blackcat | 32x32 | black, thin, yellow eyes, watches everything | Pet. Follows you and lives at home. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `greycat` | Greycat | 32x32 | grey, fluffy, heavy, sleepy | Pet. Follows you and lives at home. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `dog` | Dog | 32x32 | brown island dog, one ear down | Pet. Follows you and lives at home. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `spotdog` | Spotdog | 32x32 | white with brown patches, small, bouncy | Pet. Follows you and lives at home. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)
- `monkey` | Monkey | 32x32 | long-tailed macaque, thief | Pet. Follows you and lives at home. | walk_side (4 fr) idle_side (4 fr) eat_side (4 fr) rest (2 fr) sleep (2 fr) happy (4 fr) walk_down (4 fr) walk_up (4 fr)

### `monster`

32x32. ID | name | where | colours today | seed of an idea. The idea is yours to improve.

- `caves_00_slime` | Slime | caves, from floor 1, drops Slime Jelly | `6d6` `bfb` | moss jelly with pebbles and a fern stuck in it
- `caves_00_bat` | Bat | caves, from floor 1, drops Bat Wing | `547` `87a` | round furry cave bat, big ears
- `caves_05_mushroom` | Mushroom | caves, from floor 5, drops Spore Dust | `d43` `fff` | red-capped toadstool on stubby feet, coughs spores
- `caves_10_crab` | Crab | caves, from floor 10, drops Crab Claw Tip | `a75` `fa8` | stone-backed crab, one claw larger
- `caves_15_frog` | Frog | caves, from floor 15, drops Frog Croak Sac | `7a4` `dfb` | swollen croaker with a pale throat sac
- `caves_25_slime` | Slime | caves, from floor 25, drops Slime Jelly | `6bf` `dff` | faceted crystal gel, refracts light
- `caves_25_spider` | Spider | caves, from floor 25, drops Spider Silk | `436` `e3a` | gem-bellied spider, thin legs
- `caves_30_golem` | Golem | caves, from floor 30, drops Golem Core | `889` `6df` | river stones round a blue heart
- `caves_38_bat` | Bat | caves, from floor 38, drops Bat Wing | `247` `6bf` | ice-blue bat with frost on ragged wings
- `caves_50_skeleton` | Skeleton | caves, from floor 50, drops Bone Shard | `edc` `f44` | old miner in a cracked helmet
- `caves_55_snake` | Snake | caves, from floor 55, drops Snake Fang | `ba7` `e64` | bone-pale burrowing snake
- `caves_60_mimic` | Mimic | caves, from floor 60, drops Mimic Splinter | `a63` `fc4` | treasure chest with a tongue
- `caves_75_ghost` | Ghost | caves, from floor 75, drops Shadow Ink | `96d` `fbf` | violet mourner under a veil
- `caves_78_imp` | Imp | caves, from floor 78, drops Imp Horn | `537` `f5a` | ink-dark imp, tail like a hook
- `caves_85_spider` | Spider | caves, from floor 85, drops Shadow Ink | `213` `a4f` | shadow weaver, almost only legs and eyes
- `temple_00_frog` | Frog | temple, from floor 1, drops Frog Croak Sac | `3a8` `cfd` | jade tree frog with gold spots
- `temple_00_jelly` | Jelly | temple, from floor 1, drops Jelly Tentacle | `e8d` `fcf` | pink jellyfish floating through wet air
- `temple_05_snake` | Snake | temple, from floor 5, drops Snake Fang | `3a6` `fd4` | green temple serpent, gold bands
- `temple_10_imp` | Toyol | temple, from floor 10, drops Toyol Sock | `7a7` `c33` | toyol, a small green sandal thief
- `temple_20_mummy` | Mummy | temple, from floor 20, drops Temple Bandage | `dcb` `4f8` | court servant in wet bandages
- `temple_25_golem` | Golem | temple, from floor 25, drops Golem Core | `a95` `5fc` | carved idol with a mask for a face
- `temple_30_mimic` | Mimic | temple, from floor 30, drops Mimic Splinter | `864` `fd4` | offering box full of teeth
- `temple_40_ghost` | Ghost | temple, from floor 40, drops Ghost Wisp | `8df` `fff` | drowned dancer, hair floating up
- `temple_45_mummy` | Mummy | temple, from floor 45, drops Cursed Coin | `8ab` `f84` | cursed treasurer, coins in the wrappings
- `volcano_00_lizard` | Lizard | volcano, from floor 1, drops Lizard Scale | `a64` `fc4` | plated ash lizard, spines
- `volcano_00_slime` | Slime | volcano, from floor 1, drops Magma Glob | `e42` `fc3` | magma blob with a cooling crust
- `volcano_08_bat` | Bat | volcano, from floor 8, drops Ash Feather | `422` `f73` | ember bat, wings like burnt paper
- `volcano_15_fire` | Fire | volcano, from floor 15, drops Fire Essence | `f62` `fe5` | fire spirit dancing on a coal
- `volcano_30_golem` | Golem | volcano, from floor 30, drops Golem Core | `433` `f62` | black basalt, lava in the joints
- `volcano_35_imp` | Imp | volcano, from floor 35, drops Imp Horn | `c33` `fd4` | red imp with a belt and a grin
- `volcano_50_skeleton` | Skeleton | volcano, from floor 50, drops Bone Shard | `654` `f84` | charred warrior, embers in the ribs
- `volcano_60_snake` | Snake | volcano, from floor 60, drops Magma Glob | `311` `f62` | obsidian snake, cracks of light
- `volcano_70_fire` | Fire | volcano, from floor 70, drops Fire Essence | `5bf` `fff` | blue flame, colder and crueller, a white face
- `volcano_80_lion` | Barong Cub | volcano, from floor 80, drops Ash Feather | `c42` `fd4` | Barong cub, big golden mane, tripping over its paws

### `boss`

64x64.

- `caves_boss_25` | King Crab | caves, floor 25, drops King Crab Crown | `d42` `fd5` | crusted old crab wearing a crown of stalagmites. Slams its great claw
- `caves_boss_50` | Stone Guardian | caves, floor 50, drops Stone Guardian Eye | `788` `5be` | sleeping statue that stands up. One blue eye. Throws its own fist
- `caves_boss_75` | Bone Naga | caves, floor 75, drops Bone Naga Spine | `dcb` `f44` | skeleton of a naga, rising in loops from the floor
- `caves_boss_100` | Echo Queen | caves, floor 100, drops Echo Queen Veil | `a7e` `fdf` | the Echo Queen: a tall ghost in a torn veil, her voice seen as rings
- `temple_boss_30` | Priest King | temple, floor 30, drops Priest Kings Staff | `da4` `4f8` | priest king, gold mask, staff that calls servants
- `temple_boss_60` | Lotus Leviathan Shade | temple, floor 60, drops Leviathan Scale | `39a` `fbd` | shade of the lotus leviathan: coils, fins, a pink lotus on its brow
- `volcano_boss_50` | Molten Barong | volcano, floor 50, drops Molten Heart | `e63` `fd4` | Molten Barong: great lion mask, mane of fire, mirrored gold
- `volcano_boss_100` | Naga of Mount Ember | volcano, floor 100, drops Naga Gold Horn | `fa2` `e33` | the Naga of Mount Ember: golden, horned, ancient. The last fight in the game

### `ambient`

- `lily` | Lily pad | frame 20x16 | v0 v1 v2
- `lotus` | Lotus on the water | frame 20x16 | v0 v1 v2
- `pond_duck` | Wild duck | frame 20x18 | swim_white (4 fr) swim_brown (4 fr) swim_greenhead (4 fr)
- `beach_crab` | Little beach crab | frame 16x14 | walk (4 fr) hide (3 fr)
- `bird` | Small bird | frame 18x16 | peck_mynah (4 fr) fly_mynah (4 fr) peck_sparrow (4 fr) fly_sparrow (4 fr) peck_kingfisher (4 fr) fly_kingfisher (4 fr)
- `coconut_ball` | Rolling coconut | frame 14x14 | roll (4 fr)
- `beach_ball` | Beach ball | frame 14x14 | roll (4 fr)
- `butterfly` | Butterfly | frame 12x12 | white (4 fr) yellow (4 fr) blue (4 fr) orange (4 fr)

## List 8. Items (batch 6)

ID | name | the game's words about it | today's shape word and two main colours. The shape word is only a hint. Every ID gets `__icon` and `__world`.

### Vegetables (48)

- `kangkung` | Kangkung | Water spinach that will grow almost anywhere you drop it. | leaf `33aa55` `77cc66`
- `bok_choy` | Bok Choy | Bok choy is a crunchy Chinese cabbage. Crisp white stems and spoon-shaped leaves. | leaf `44aa44` `eeffdd`
- `long_bean` | Long Bean | A bean that forgot when to stop growing. | long `55bb44` `33aa33`
- `okra` | Okra | Slice it and it turns into little green stars. | long `66aa44` `44aa33`
- `birds_eye_chili` | Birds Eye Chili | Small enough to look harmless. It is lying. | chili `ee3322` `22aa33`
- `red_chili` | Red Chili | The backbone of every good sambal. | chili `dd2222` `33aa33`
- `bell_pepper` | Bell Pepper | Sweet, crunchy and not one bit spicy. | pepper `ff9933` `33aa33`
- `eggplant` | Eggplant | Glossy purple and happiest in hot sambal. | long `773399` `33aa33`
- `winged_bean` | Winged Bean | Four frilly wings and no ability to fly. | long `77cc55` `55aa44`
- `bitter_gourd` | Bitter Gourd | Grandparents love it. Children negotiate. | gourd `66bb44` `88dd66`
- `bottle_gourd` | Bottle Gourd | Dried ones make fine water flasks. | gourd `99cc66` `77aa44`
- `cucumber` | Cucumber | Cool slices for hot afternoons. | long `44aa44` `77cc66`
- `pumpkin` | Pumpkin | The heavyweight champion of the harvest table. | pumpkin `ee8833` `55aa33`
- `taro` | Taro | Grows faster near water. Purple flecks inside. | tuber `996677` `bb99aa`
- `cassava` | Cassava | Tough, patient, and feeds a whole kampung. | tuber `885533` `aa7744`
- `sweet_potato` | Sweet Potato | Best roasted in the ashes of a beach fire. | tuber `cc5544` `aa4433`
- `purple_yam` | Purple Yam | Turns every dessert a royal violet. | tuber `8844aa` `663399`
- `sweet_corn` | Sweet Corn | Knee-high by midday, or so it feels. | corn `ffdd44` `55aa33`
- `tomato` | Tomato | The argument about fruit or vegetable continues. | round `ee4433` `33aa33`
- `cherry_tomato` | Cherry Tomato | Rarely survives the walk back to the kitchen. | berry `ff5544` `33aa33`
- `red_amaranth` | Red Amaranth | Turns soup pink. Children approve. | leaf `aa3355` `dd5577`
- `malabar_spinach` | Malabar Spinach | A climbing spinach that adores the heat. | leaf `22aa44` `993377`
- `lotus_root` | Lotus Root | Every slice looks like a flower window. | tuber `ddccbb` `aa9977`
- `daikon` | Daikon | Daikon is a big white radish. A radish the size of your forearm. | root `eeeeee` `55aa33`
- `carrot` | Carrot | Rabbits will find you. | root `ff8822` `44aa33`
- `cabbage` | Cabbage | Layer upon layer of quiet dignity. | cabbage `88cc66` `bbdd99`
- `mustard_greens` | Mustard Greens | Peppery leaves that wake up any broth. | leaf `66aa33` `aaee77`
- `shallot` | Shallot | Tiny onion, enormous smell. | bulb `bb4466` `dd7799`
- `garlic` | Garlic | Repels ghosts, vampires and conversation. | bulb `eeeedd` `ccbbaa`
- `onion` | Onion | The reason you are crying. Not the storyline. | bulb `ddaa55` `bb8833`
- `chayote` | Chayote | A pear-shaped squash with a grumpy face. | gourd `aadd66` `88bb44`
- `jicama` | Jicama | Jicama is a crisp, sweet root. Like an apple and a potato shook hands. | tuber `ddbb88` `bb9966`
- `water_chestnut` | Water Chestnut | Crunchy no matter how long you cook it. | bulb `664433` `997755`
- `mung_bean` | Mung Bean | Sweet porridge starts here. | bean `66aa33` `88cc55`
- `soybean` | Soybean | Tofu, tempeh and soy sauce, all in one pod. | bean `ccbb66` `aa9944`
- `peanut` | Peanut | Satay sauce is not going to make itself. | bean `cc9955` `aa7733`
- `moringa` | Moringa | Moringa is a tree with leaves that you can eat. Tiny leaves with a very big reputation. | leaf `55bb55` `88dd88`
- `fiddlehead_fern` | Fiddlehead Fern | Pick them before they uncurl. | curl `44aa33` `77cc55`
- `bamboo_shoot` | Bamboo Shoot | Grows so fast you can almost hear it. | stalk `ccaa66` `77aa44`
- `potato` | Potato | The most famous vegetable alive. It has not let that change it. | tuber `c9a060` `e8d0a0`
- `avocado_squash` | Avocado Squash | Always unripe, then suddenly far too late. | gourd `5a8a3a` `e8e0a0`
- `artichoke` | Artichoke | A thistle that hired a good lawyer. | scaly `7aa868` `9a78b0`
- `wasabi` | Wasabi | Demands cold, clean running water and total silence. Withers if it goes one day without water. | root `8ab868` `5a9a48`
- `white_truffle_spawn` | White Truffle Spawn | Pigs know. Pigs are not telling. Only grows beside another planted crop. | round `e8dcc0` `b8a888`
- `stinging_nettle` | Stinging Nettle | Hurts going in, heals going down. | leaf `3a7a3a` `7aa85a`
- `carolina_reaper` | Carolina Reaper | The tail is a warning. The rest is a lawsuit. | chili `d81a1a` `5a8a2a`
- `stinky_bean` | Stinky Bean | You will smell of petai until Thursday. Worth it. | bean `8ac84a` `5a8a2a`
- `blood_orange_pepper` | Blood Orange Pepper | Cut one open at midnight and everybody screams. | pepper `b81a2a` `f08030`

### Grains (8)

- `rice` | Rice | One bowl of rice holds a season of rain. | grain `ddcc77` `aabb55`
- `black_rice` | Black Rice | Once reserved for kings, now for breakfast. | grain `443355` `885599`
- `red_rice` | Red Rice | Nutty, chewy and proud of it. | grain `bb5544` `aa8866`
- `sorghum` | Sorghum | Stands tall when the rain forgets to come. | grain `bb6633` `889955`
- `pearl_millet` | Pearl Millet | Little grains that shine like beads. | grain `eedd99` `99aa55`
- `sugarcane` | Sugarcane | Chew a piece while you work. Everyone does. | stalk `88bb44` `cc99aa`
- `wheat` | Wheat | Built half the world, one loaf at a time. | grain `e8c050` `b89038`
- `heirloom_hill_rice` | Heirloom Hill Rice | One family kept this grain alive in a clay jar. | grain `c87ae0` `8a5aa8`

### Fruit (56)

- `pineapple` | Pineapple | Wears a crown because it earned one. | pineapple `ffbb33` `33aa44`
- `watermelon` | Watermelon | Listen for the hollow knock. | melon `33aa44` `226633`
- `golden_watermelon` | Golden Watermelon | Bright yellow, honey sweet and seldom shared. | melon `eebb33` `bb8822`
- `honeydew` | Honeydew | Pale green sunshine. | round `cceeaa` `99cc88`
- `rock_melon` | Rock Melon | The netting is prettier than most hats. | round `ddbbaa` `bb9966`
- `strawberry` | Strawberry | Highland cousins, lowland attitude. | strawberry `ee3344` `33aa33`
- `passion_fruit` | Passion Fruit | Ugly wrinkles mean it is ready. | round `663388` `ffcc55`
- `red_dragon_fruit` | Red Dragon Fruit | Blooms for one night, then fruits like fireworks. | dragon `ee3377` `77bb44`
- `white_dragon_fruit` | White Dragon Fruit | Mild, cool and full of tiny black stars. | dragon `ff6699` `ddeeaa`
- `golden_dragon_fruit` | Golden Dragon Fruit | The sweetest dragon guards its hoard well. | dragon `ffcc33` `dddd66`
- `banana` | Banana | Technically a giant herb. Do not tell the bananas. | banana `ffdd44` `77aa33`
- `plantain` | Plantain | A banana that insists on being cooked. | banana `99bb44` `668833`
- `papaya` | Papaya | Breakfast on a tree, all year round. | papaya `ff9944` `55aa44`
- `roselle` | Roselle | Steeps into a drink as red as sunset. | flower bud `bb2244` `773333`
- `goldenberry` | Goldenberry | Each berry comes in its own paper lantern. | berry `ffaa33` `ccbb88`
- `grapes` | Grapes | They do not care what the climate chart says. | grape `7744aa` `55aa33`
- `horned_melon` | Horned Melon | Looks like a small, friendly monster. | spiky `ff9922` `ee6600`
- `snake_fruit` | Snake Fruit | Scaly outside, crisp and sweet inside. | scaly `885533` `bb7744`
- `blueberry` | Blueberry | Small, blue, and gone from the bowl already. | berry `4a5ac8` `3a8a4a`
- `cherry_plum` | Cherry Plum | Two on one stem, like good friends. | berry `c02848` `5a9a3a`
- `wild_banana_musa` | Wild Banana Musa | Pink, furry and full of seeds. Every banana came from her. | banana `e87a9a` `f4c0d0`
- `coconut` | Coconut | Drink it, eat it, grate it, burn the husk. | coconut `885533` `ffffff`
- `mango` | Mango | Arguments start over who gets the seed. | mango `ffbb33` `ee7744`
- `golden_mango` | Golden Mango | A single tree feeds a very jealous village. | mango `ffdd33` `ffaa22`
- `durian` | Durian | Forbidden in hotels. Worshipped everywhere else. | durian `99aa44` `66aa22`
- `emperor_durian` | Emperor Durian | Bittersweet, buttery and wildly overpriced. | durian `ddcc44` `aa9922`
- `rambutan` | Rambutan | Has a better hairstyle than you do. | hairy `ee4433` `99bb44`
- `mangosteen` | Mangosteen | The queen of fruit, stains included. | mangosteen `553366` `ffffff`
- `longan` | Longan | Its name means dragon eye. It does look back. | berry `bb8855` `997755`
- `lychee` | Lychee | Peel one and it smells of roses. | berry `ee4466` `cc3355`
- `jackfruit` | Jackfruit | One fruit, one wheelbarrow. | durian `aacc44` `77aa33`
- `cempedak` | Cempedak | Cempedak is a smaller, sweeter jackfruit. Best met inside hot, crispy batter. | durian `bbaa55` `998844`
- `guava` | Guava | Eat it hard, with salt and chili. | round `99cc55` `ccffaa`
- `pink_guava` | Pink Guava | Plain jacket, bright pink lining. | round `bbdd66` `ff8899`
- `starfruit` | Starfruit | Every slice makes a wish. | star `eedd44` `bbcc33`
- `lime` | Lime | A squeeze fixes most problems. | citrus `77cc33` `ccff88`
- `calamansi` | Calamansi | Calamansi is a tiny sour lime. Tiny citrus, gigantic personality. | citrus `bbcc33` `ffbb44`
- `kaffir_lime` | Kaffir Lime | Bumpy fruit, but the leaves are the treasure. | citrus `44aa33` `88cc55`
- `pomelo` | Pomelo | The biggest citrus hug on the island. | citrus `ccdd77` `ff99aa`
- `mandarin` | Mandarin | Give two for luck. | citrus `ff9933` `ffbb55`
- `avocado` | Avocado | Blended with chocolate syrup, trust us. | avocado `447744` `ddcc77`
- `breadfruit` | Breadfruit | Fried, it really does taste like bread. | durian `88bb55` `eedd99`
- `tamarind` | Tamarind | Sour enough to fold your face in half. | pod `996644` `774422`
- `soursop` | Soursop | Spiky, soft and tangy like clouds with opinions. | durian `55aa44` `ffffff`
- `custard_apple` | Custard Apple | Scoop it with a spoon and close your eyes. | scaly `99bb77` `ccddbb`
- `sapodilla` | Sapodilla | Tastes exactly like brown sugar. | round `aa7744` `886644`
- `rose_apple` | Rose Apple | A crunchy bell full of rain water. | pear `ff6688` `ffbbbb`
- `langsat` | Langsat | Langsat is a small fruit, like a sweet grape in a skin. Sweet, sour and gone before you notice. | berry `ddcc88` `bbaa66`
- `cacao` | Cacao | All chocolate begins as this odd lumpy pod. | pod `bb5522` `773322`
- `cashew_apple` | Cashew Apple | The nut hangs outside like an afterthought. | cashew `ee6644` `997755`
- `nutmeg` | Nutmeg | Wars were fought for these little seeds. | round `ddbb77` `aa5533`
- `clove_bud` | Clove Bud | Smells like a warm cupboard. | sprig `aa4433` `55aa44`
- `cinnamon_bark` | Cinnamon Bark | Rolls itself up when it dries. | bark `aa6633` `885533`
- `island_fig` | Island Fig | Hornbills will compete with you for these. | mangosteen `774488` `cc4466`
- `noni` | Noni | Smells dreadful, but Granny Joy swears by it. | scaly `ccdd99` `aabb77`
- `miracle_berry` | Miracle Berry | Makes limes taste like candy for an hour. | berry `ee2244` `44aa33`

### Spices (18)

- `coffee_bean` | Coffee Bean | The true fuel of early mornings. | berry `bb3322` `33aa33`
- `tea_leaf` | Tea Leaf | Two leaves and a bud, picked at dawn. | leaf `449933` `77bb55`
- `vanilla_pod` | Vanilla Pod | Pollinated by hand on one patient morning. | pod `443322` `776644`
- `black_pepper` | Black Pepper | Ships once crossed oceans for this. | berry `334433` `55aa33`
- `cardamom` | Cardamom | Green pods that smell like holidays. | bean `88bb55` `66aa44`
- `ginger` | Ginger | Good for colds, curries and courage. | ginger `ddbbaa` `bb9977`
- `galangal` | Galangal | Looks like ginger, argues that it is not. | ginger `eeccbb` `cc8888`
- `turmeric` | Turmeric | Your fingers will be yellow until next week. | ginger `ee9922` `bb6611`
- `lemongrass` | Lemongrass | Bruise the stalk to wake the scent. | stalk `bbcc77` `88aa55`
- `thai_basil` | Thai Basil | Purple stems and a liquorice whisper. | leaf `44aa44` `8844aa`
- `mint` | Mint | Plant once, find it everywhere forever. | leaf `33bb66` `66ee99`
- `coriander` | Coriander | Half the village adores it. Half taste soap. | leaf `55bb44` `99dd77`
- `pandan` | Pandan | Pandan is a green leaf that smells of vanilla. The green perfume of a thousand cakes. | spikyleaf `33aa44` `66cc55`
- `betel_leaf` | Betel Leaf | Heart-shaped and offered to honoured guests. | leaf `228844` `55aa66`
- `saffron` | Saffron | Three red threads per flower. Do not sneeze. | flower bud `9a5ac0` `f07020`
- `deadly_nightshade` | Deadly Nightshade | Admire it. That is all. Just admire it. | berry `2a1a3a` `7a4a8a`
- `wolfsbane` | Wolfsbane | Keeps wolves away. There are no wolves here. It works. | spike `5a4ac0` `3a6a4a`
- `wild_cocoa_criollo` | Wild Cocoa Criollo | The grandmother of all chocolate, down to a few trees. Withers if it goes one day without water. | pod `d8a068` `8a4a2a`

### Flowers (28)

- `hibiscus` | Hibiscus | The national show-off of tropical flowers. | hibiscus `ee3333` `ffcc44`
- `jasmine` | Jasmine | Opens after dark and fills the whole yard. | daisy `ffffff` `ffee88`
- `marigold` | Marigold | Strung into garlands by the thousand. | puff `ffaa22` `ee7722`
- `purple_orchid` | Purple Orchid | Clings to anything, needs almost nothing. | orchid `aa44cc` `ffddee`
- `moon_orchid` | Moon Orchid | Glows faintly when nobody is looking. | orchid `eeeeff` `ffbbdd`
- `bird_of_paradise` | Bird of Paradise | Always looks about to take off. | heliconia `ff8822` `4466cc`
- `heliconia` | Heliconia | Hummingbirds queue for this one. | heliconia `ee4433` `ffcc33`
- `pink_lotus` | Pink Lotus | Rises spotless out of the mud each morning. | lotus `ff88bb` `ffcc55`
- `ixora` | Ixora | Children sip the nectar from every tiny tube. | puff `ff5544` `ffaa66`
- `bougainvillea` | Bougainvillea | The colour is all leaves. The flower is tiny. | puff `ee33aa` `ff88cc`
- `torch_ginger` | Torch Ginger | A pink flame that ends up in good laksa. | torch `ff5577` `cc2244`
- `anthurium` | Anthurium | Looks like polished plastic. Promise it is real. | anthurium `ee2244` `ffee66`
- `sunflower` | Sunflower | Turns to greet the sun, then greets you. | sunflower `ffcc22` `664422`
- `tuberose` | Tuberose | A quiet flower with a very loud scent. | spike `ffffee` `ddccaa`
- `butterfly_pea` | Butterfly Pea | Makes blue rice, blue tea and blue tongues. | hibiscus `4455dd` `ffee99`
- `cosmos` | Cosmos | A whole galaxy in one flower bed. | daisy `ff77bb` `ffdd44`
- `lavender` | Lavender | Nobody has ever been angry in a lavender field. | spike `a080e0` `6a8a5a`
- `rose` | Rose | Says what you were too shy to say. Has thorns about it. | puff `e03050` `f07080`
- `tulip` | Tulip | People once traded a house for one bulb. | lotus `f05a78` `ffe070`
- `corpse_lily` | Corpse Lily | Blooms once in years and clears the whole valley. Only grows with nothing planted within two tiles. | torch `7a2a4a` `c8b060`
- `jade_vine` | Jade Vine | Real, nearly gone, and a colour no other plant dares. Withers if it goes one day without water. | heliconia `3ad0b0` `2a8a8a`
- `golden_paphiopedilum` | Golden Paphiopedilum | Takes fifteen years in the wild. Your soil is kinder. Only grows in soil with rich or star fertilizer. | orchid `f0c83a` `a84a3a`
- `ghost_orchid` | Ghost Orchid | Hangs in the air with no leaves at all. Please do not blink. Only grows beside another planted crop. | orchid `f4fff8` `b8e0c8`
- `chocolate_cosmos` | Chocolate Cosmos | Extinct in the wild. Smells of dessert. | daisy `6a2028` `c89048`
- `snow_lotus` | Snow Lotus | Grows above the clouds. You will need to be stubborn. Only grows in soil with rich or star fertilizer. | lotus `f0faff` `b0d0f0`
- `singing_bellflower` | Singing Bellflower | Hums a little when it needs water. Off key. Withers if it goes one day without water. | hibiscus `6ad0e8` `f8f0a0`
- `dream_poppy` | Dream Poppy | Sleep near it and it tells you where you left your keys. Only grows beside another planted crop. | puff `d070f0` `ffd8f8`
- `frangipani` | Frangipani | Tuck one behind your ear. Left means taken. | daisy `ffffff` `ffcc44`

### Strange and rare crops (29)

- `cotton` | Cotton | Soft clouds that grow on sticks. | cotton `ffffff` `886644`
- `indigo` | Indigo | The blue heart of old batik. | leaf `335577` `6688aa`
- `aloe_vera` | Aloe Vera | Snap a leaf and cool a sunburn. | spikyleaf `66bb77` `99ddaa`
- `moonfruit` | Moonfruit | Only swells under a full moon. Tastes like quiet. | round `aaddff` `eeeeff`
- `emberfruit` | Emberfruit | Warm to the touch, even at night. | round `ff5522` `ffdd33`
- `stormberry` | Stormberry | Your tongue will tingle. Hair too. | berry `4466dd` `ffee55`
- `starlight_rice` | Starlight Rice | Threshed grains float for a second before they fall. | grain `ddffff` `88bbff`
- `coral_melon` | Coral Melon | Grown from a seed that crossed the reef. | melon `ff7788` `ffccbb`
- `ghost_pepper_lantern` | Ghost Pepper Lantern | The heat arrives a full minute later. | chili `ffaa88` `ffffff`
- `sun_pearl_corn` | Sun Pearl Corn | Every kernel is a tiny polished pearl. | corn `ffffff` `ffbb44`
- `rafflesia` | Rafflesia | The largest bloom on earth and the worst perfume. | rafflesia `cc4433` `ffddaa`
- `rainbow_pineapple` | Rainbow Pineapple | Nobody knows who painted it. | pineapple `ff77aa` `55ccdd`
- `first_seed_fruit` | First Seed Fruit | The fruit the island was named for, long ago. | star `77eedd` `ffffff`
- `venus_flytrap` | Venus Flytrap | It winks when a fly lands. You will learn to love that. | dragon `5aa84a` `e05068`
- `strangler_fig_vine` | Strangler Fig Vine | Hugs a little too long. Only grows with nothing planted within two tiles. | vine `6a8a4a` `8a6a4a`
- `silver_sword` | Silver Sword | Lives fifty years, blooms once, then takes a bow. Only grows with nothing planted within two tiles. | spikyleaf `d0dce8` `f0f4ff`
- `moon_cabbage` | Moon Cabbage | Opens leaf by leaf, one for each night. | cabbage `a8c0f8` `e8f0ff`
- `thunder_yam` | Thunder Yam | Only grows while the sky is shouting. Only grows on days of rain, or when watered with star fertilizer. | tuber `5a4ae0` `f8e850`
- `glass_pear` | Glass Pear | You can see the seed inside, thinking. | round `c8f4f8` `80d8e8`
- `candy_cloud` | Candy Cloud | Weighs less than nothing. Tie it down. | cotton `ffb0d8` `b0e0ff`
- `dragon_scale_kale` | Dragon Scale Kale | Chop it with respect. Only grows in soil with rich or star fertilizer. | scaly `2a9a6a` `f0c040`
- `phoenix_chili` | Phoenix Chili | Burns itself up each evening and is back by breakfast. | chili `ff6a1a` `ffe040`
- `mermaid_grapes` | Mermaid Grapes | They taste of the first swim of the year. Withers if it goes one day without water. | grape `3ad8d0` `f0a0e0`
- `clockwork_melon` | Clockwork Melon | Ticks. Ripe at exactly noon. Only grows with nothing planted within two tiles. | melon `d8a848` `8a5a3a`
- `starfall_pumpkin` | Starfall Pumpkin | Whole constellations on the rind. One of them is new. Only grows in soil with rich or star fertilizer. | pumpkin `4a3a9a` `f8e080`
- `worldroot` | Worldroot | Every plant on earth is a cousin of this one. Only grows with nothing planted within two tiles. | ginger `8ae0a0` `5a3a2a`
- `eternal_lotus` | Eternal Lotus | Has been about to close for three thousand years. Withers if it goes one day without water. | lotus `ffd8f0` `ffe890`
- `naga_pearl_rice` | Naga Pearl Rice | A naga is a great sea dragon. One grain feeds one family. The naga counts them. Only grows on days of rain, or when watered with star fertilizer. | grain `a0fff0` `ffd860`
- `tree_of_senja` | Tree of Sundown | It is always sunset under its leaves. Nobody has ever grown two. Only grows beside another planted crop. | star `ff9a5a` `ffe8a0`

### Seeds and saplings (187)

Packets are named after the plant, saplings after the tree. The plant is described in lists 2 and 3.

`kangkung_seeds` `bok_choy_seeds` `long_bean_seeds` `okra_seeds` `birds_eye_chili_seeds` `red_chili_seeds` `bell_pepper_seeds` `eggplant_seeds` `winged_bean_seeds` `bitter_gourd_seeds` `bottle_gourd_seeds` `cucumber_seeds` `pumpkin_seeds` `taro_seeds` `cassava_seeds` `sweet_potato_seeds` `purple_yam_seeds` `sweet_corn_seeds` `tomato_seeds` `cherry_tomato_seeds` `red_amaranth_seeds` `malabar_spinach_seeds` `lotus_root_seeds` `daikon_seeds` `carrot_seeds` `cabbage_seeds` `mustard_greens_seeds` `shallot_seeds` `garlic_seeds` `onion_seeds` `chayote_seeds` `jicama_seeds` `water_chestnut_seeds` `mung_bean_seeds` `soybean_seeds` `peanut_seeds` `moringa_seeds` `fiddlehead_fern_seeds` `bamboo_shoot_seeds` `rice_seeds` `black_rice_seeds` `red_rice_seeds` `sorghum_seeds` `pearl_millet_seeds` `pineapple_seeds` `watermelon_seeds` `golden_watermelon_seeds` `honeydew_seeds` `rock_melon_seeds` `strawberry_seeds` `passion_fruit_seeds` `red_dragon_fruit_seeds` `white_dragon_fruit_seeds` `golden_dragon_fruit_seeds` `banana_seeds` `plantain_seeds` `papaya_seeds` `roselle_seeds` `goldenberry_seeds` `grapes_seeds` `horned_melon_seeds` `snake_fruit_seeds` `sugarcane_seeds` `coffee_bean_seeds` `tea_leaf_seeds` `vanilla_pod_seeds` `black_pepper_seeds` `cardamom_seeds` `ginger_seeds` `galangal_seeds` `turmeric_seeds` `lemongrass_seeds` `thai_basil_seeds` `mint_seeds` `coriander_seeds` `pandan_seeds` `betel_leaf_seeds` `hibiscus_seeds` `jasmine_seeds` `marigold_seeds` `purple_orchid_seeds` `moon_orchid_seeds` `bird_of_paradise_seeds` `heliconia_seeds` `pink_lotus_seeds` `ixora_seeds` `bougainvillea_seeds` `torch_ginger_seeds` `anthurium_seeds` `sunflower_seeds` `tuberose_seeds` `butterfly_pea_seeds` `cosmos_seeds` `cotton_seeds` `indigo_seeds` `aloe_vera_seeds` `moonfruit_seeds` `emberfruit_seeds` `stormberry_seeds` `starlight_rice_seeds` `coral_melon_seeds` `ghost_pepper_lantern_seeds` `sun_pearl_corn_seeds` `rafflesia_seeds` `rainbow_pineapple_seeds` `first_seed_fruit_seeds` `potato_seeds` `wheat_seeds` `avocado_squash_seeds` `blueberry_seeds` `lavender_seeds` `rose_seeds` `tulip_seeds` `saffron_seeds` `cherry_plum_seeds` `artichoke_seeds` `wasabi_seeds` `white_truffle_spawn_seeds` `stinging_nettle_seeds` `deadly_nightshade_seeds` `venus_flytrap_seeds` `corpse_lily_seeds` `carolina_reaper_seeds` `wolfsbane_seeds` `strangler_fig_vine_seeds` `stinky_bean_seeds` `blood_orange_pepper_seeds` `jade_vine_seeds` `golden_paphiopedilum_seeds` `ghost_orchid_seeds` `chocolate_cosmos_seeds` `wild_cocoa_criollo_seeds` `heirloom_hill_rice_seeds` `wild_banana_musa_seeds` `snow_lotus_seeds` `silver_sword_seeds` `moon_cabbage_seeds` `singing_bellflower_seeds` `thunder_yam_seeds` `glass_pear_seeds` `dream_poppy_seeds` `candy_cloud_seeds` `dragon_scale_kale_seeds` `phoenix_chili_seeds` `mermaid_grapes_seeds` `clockwork_melon_seeds` `starfall_pumpkin_seeds` `worldroot_seeds` `eternal_lotus_seeds` `naga_pearl_rice_seeds` `tree_of_senja_seeds` `coconut_sapling` `mango_sapling` `golden_mango_sapling` `durian_sapling` `emperor_durian_sapling` `rambutan_sapling` `mangosteen_sapling` `longan_sapling` `lychee_sapling` `jackfruit_sapling` `cempedak_sapling` `guava_sapling` `pink_guava_sapling` `starfruit_sapling` `lime_sapling` `calamansi_sapling` `kaffir_lime_sapling` `pomelo_sapling` `mandarin_sapling` `avocado_sapling` `breadfruit_sapling` `tamarind_sapling` `soursop_sapling` `custard_apple_sapling` `sapodilla_sapling` `rose_apple_sapling` `langsat_sapling` `cacao_sapling` `cashew_apple_sapling` `nutmeg_sapling` `clove_bud_sapling` `cinnamon_bark_sapling` `island_fig_sapling` `noni_sapling` `miracle_berry_sapling` `frangipani_sapling`

### Made goods (467)

- `pickled_kangkung` | Pickled Kangkung | Kangkung is water spinach. Crunchy, sour and very hard to stop eating. | jar `33aa55` `77cc66`
- `kangkung_crisps` | Kangkung Crisps | Kangkung is water spinach. Sun-dried, fried once, and gone in a minute. | bag `33aa55` `77cc66`
- `pickled_bok_choy` | Pickled Bok Choy | Bok choy is a crunchy Chinese cabbage. Crunchy, sour and very hard to stop eating. | jar `44aa44` `eeffdd`
- `bok_choy_crisps` | Bok Choy Crisps | Bok choy is a crunchy Chinese cabbage. Sun-dried, fried once, and gone in a minute. | bag `44aa44` `eeffdd`
- `pickled_long_bean` | Pickled Long Bean | Crunchy, sour and very hard to stop eating. | jar `55bb44` `33aa33`
- `long_bean_crisps` | Long Bean Crisps | Sun-dried, fried once, and gone in a minute. | bag `55bb44` `33aa33`
- `pickled_okra` | Pickled Okra | Crunchy, sour and very hard to stop eating. | jar `66aa44` `44aa33`
- `okra_crisps` | Okra Crisps | Sun-dried, fried once, and gone in a minute. | bag `66aa44` `44aa33`
- `pickled_birds_eye_chili` | Pickled Birds Eye Chili | Crunchy, sour and very hard to stop eating. | jar `ee3322` `22aa33`
- `birds_eye_chili_crisps` | Birds Eye Chili Crisps | Sun-dried, fried once, and gone in a minute. | bag `ee3322` `22aa33`
- `pickled_red_chili` | Pickled Red Chili | Crunchy, sour and very hard to stop eating. | jar `dd2222` `33aa33`
- `red_chili_crisps` | Red Chili Crisps | Sun-dried, fried once, and gone in a minute. | bag `dd2222` `33aa33`
- `pickled_bell_pepper` | Pickled Bell Pepper | Crunchy, sour and very hard to stop eating. | jar `ff9933` `33aa33`
- `bell_pepper_crisps` | Bell Pepper Crisps | Sun-dried, fried once, and gone in a minute. | bag `ff9933` `33aa33`
- `pickled_eggplant` | Pickled Eggplant | Crunchy, sour and very hard to stop eating. | jar `773399` `33aa33`
- `eggplant_crisps` | Eggplant Crisps | Sun-dried, fried once, and gone in a minute. | bag `773399` `33aa33`
- `pickled_winged_bean` | Pickled Winged Bean | Crunchy, sour and very hard to stop eating. | jar `77cc55` `55aa44`
- `winged_bean_crisps` | Winged Bean Crisps | Sun-dried, fried once, and gone in a minute. | bag `77cc55` `55aa44`
- `pickled_bitter_gourd` | Pickled Bitter Gourd | Crunchy, sour and very hard to stop eating. | jar `66bb44` `88dd66`
- `bitter_gourd_crisps` | Bitter Gourd Crisps | Sun-dried, fried once, and gone in a minute. | bag `66bb44` `88dd66`
- `pickled_bottle_gourd` | Pickled Bottle Gourd | Crunchy, sour and very hard to stop eating. | jar `99cc66` `77aa44`
- `bottle_gourd_crisps` | Bottle Gourd Crisps | Sun-dried, fried once, and gone in a minute. | bag `99cc66` `77aa44`
- `pickled_cucumber` | Pickled Cucumber | Crunchy, sour and very hard to stop eating. | jar `44aa44` `77cc66`
- `cucumber_crisps` | Cucumber Crisps | Sun-dried, fried once, and gone in a minute. | bag `44aa44` `77cc66`
- `pickled_pumpkin` | Pickled Pumpkin | Crunchy, sour and very hard to stop eating. | jar `ee8833` `55aa33`
- `pumpkin_crisps` | Pumpkin Crisps | Sun-dried, fried once, and gone in a minute. | bag `ee8833` `55aa33`
- `pickled_taro` | Pickled Taro | Crunchy, sour and very hard to stop eating. | jar `996677` `bb99aa`
- `taro_crisps` | Taro Crisps | Sun-dried, fried once, and gone in a minute. | bag `996677` `bb99aa`
- `pickled_cassava` | Pickled Cassava | Crunchy, sour and very hard to stop eating. | jar `885533` `aa7744`
- `cassava_crisps` | Cassava Crisps | Sun-dried, fried once, and gone in a minute. | bag `885533` `aa7744`
- `pickled_sweet_potato` | Pickled Sweet Potato | Crunchy, sour and very hard to stop eating. | jar `cc5544` `aa4433`
- `sweet_potato_crisps` | Sweet Potato Crisps | Sun-dried, fried once, and gone in a minute. | bag `cc5544` `aa4433`
- `pickled_purple_yam` | Pickled Purple Yam | Crunchy, sour and very hard to stop eating. | jar `8844aa` `663399`
- `purple_yam_crisps` | Purple Yam Crisps | Sun-dried, fried once, and gone in a minute. | bag `8844aa` `663399`
- `pickled_sweet_corn` | Pickled Sweet Corn | Crunchy, sour and very hard to stop eating. | jar `ffdd44` `55aa33`
- `sweet_corn_crisps` | Sweet Corn Crisps | Sun-dried, fried once, and gone in a minute. | bag `ffdd44` `55aa33`
- `pickled_tomato` | Pickled Tomato | Crunchy, sour and very hard to stop eating. | jar `ee4433` `33aa33`
- `tomato_crisps` | Tomato Crisps | Sun-dried, fried once, and gone in a minute. | bag `ee4433` `33aa33`
- `pickled_cherry_tomato` | Pickled Cherry Tomato | Crunchy, sour and very hard to stop eating. | jar `ff5544` `33aa33`
- `cherry_tomato_crisps` | Cherry Tomato Crisps | Sun-dried, fried once, and gone in a minute. | bag `ff5544` `33aa33`
- `pickled_red_amaranth` | Pickled Red Amaranth | Crunchy, sour and very hard to stop eating. | jar `aa3355` `dd5577`
- `red_amaranth_crisps` | Red Amaranth Crisps | Sun-dried, fried once, and gone in a minute. | bag `aa3355` `dd5577`
- `pickled_malabar_spinach` | Pickled Malabar Spinach | Crunchy, sour and very hard to stop eating. | jar `22aa44` `993377`
- `malabar_spinach_crisps` | Malabar Spinach Crisps | Sun-dried, fried once, and gone in a minute. | bag `22aa44` `993377`
- `pickled_lotus_root` | Pickled Lotus Root | Crunchy, sour and very hard to stop eating. | jar `ddccbb` `aa9977`
- `lotus_root_crisps` | Lotus Root Crisps | Sun-dried, fried once, and gone in a minute. | bag `ddccbb` `aa9977`
- `pickled_daikon` | Pickled Daikon | Daikon is a big white radish. Crunchy, sour and very hard to stop eating. | jar `eeeeee` `55aa33`
- `daikon_crisps` | Daikon Crisps | Daikon is a big white radish. Sun-dried, fried once, and gone in a minute. | bag `eeeeee` `55aa33`
- `pickled_carrot` | Pickled Carrot | Crunchy, sour and very hard to stop eating. | jar `ff8822` `44aa33`
- `carrot_crisps` | Carrot Crisps | Sun-dried, fried once, and gone in a minute. | bag `ff8822` `44aa33`
- `pickled_cabbage` | Pickled Cabbage | Crunchy, sour and very hard to stop eating. | jar `88cc66` `bbdd99`
- `cabbage_crisps` | Cabbage Crisps | Sun-dried, fried once, and gone in a minute. | bag `88cc66` `bbdd99`
- `pickled_mustard_greens` | Pickled Mustard Greens | Crunchy, sour and very hard to stop eating. | jar `66aa33` `aaee77`
- `mustard_greens_crisps` | Mustard Greens Crisps | Sun-dried, fried once, and gone in a minute. | bag `66aa33` `aaee77`
- `pickled_shallot` | Pickled Shallot | Crunchy, sour and very hard to stop eating. | jar `bb4466` `dd7799`
- `shallot_crisps` | Shallot Crisps | Sun-dried, fried once, and gone in a minute. | bag `bb4466` `dd7799`
- `pickled_garlic` | Pickled Garlic | Crunchy, sour and very hard to stop eating. | jar `eeeedd` `ccbbaa`
- `garlic_crisps` | Garlic Crisps | Sun-dried, fried once, and gone in a minute. | bag `eeeedd` `ccbbaa`
- `pickled_onion` | Pickled Onion | Crunchy, sour and very hard to stop eating. | jar `ddaa55` `bb8833`
- `onion_crisps` | Onion Crisps | Sun-dried, fried once, and gone in a minute. | bag `ddaa55` `bb8833`
- `pickled_chayote` | Pickled Chayote | Crunchy, sour and very hard to stop eating. | jar `aadd66` `88bb44`
- `chayote_crisps` | Chayote Crisps | Sun-dried, fried once, and gone in a minute. | bag `aadd66` `88bb44`
- `pickled_jicama` | Pickled Jicama | Jicama is a crisp, sweet root. Crunchy, sour and very hard to stop eating. | jar `ddbb88` `bb9966`
- `jicama_crisps` | Jicama Crisps | Jicama is a crisp, sweet root. Sun-dried, fried once, and gone in a minute. | bag `ddbb88` `bb9966`
- `pickled_water_chestnut` | Pickled Water Chestnut | Crunchy, sour and very hard to stop eating. | jar `664433` `997755`
- `water_chestnut_crisps` | Water Chestnut Crisps | Sun-dried, fried once, and gone in a minute. | bag `664433` `997755`
- `pickled_mung_bean` | Pickled Mung Bean | Crunchy, sour and very hard to stop eating. | jar `66aa33` `88cc55`
- `mung_bean_crisps` | Mung Bean Crisps | Sun-dried, fried once, and gone in a minute. | bag `66aa33` `88cc55`
- `pickled_soybean` | Pickled Soybean | Crunchy, sour and very hard to stop eating. | jar `ccbb66` `aa9944`
- `soybean_crisps` | Soybean Crisps | Sun-dried, fried once, and gone in a minute. | bag `ccbb66` `aa9944`
- `pickled_peanut` | Pickled Peanut | Crunchy, sour and very hard to stop eating. | jar `cc9955` `aa7733`
- `peanut_crisps` | Peanut Crisps | Sun-dried, fried once, and gone in a minute. | bag `cc9955` `aa7733`
- `pickled_moringa` | Pickled Moringa | Moringa is a tree with leaves that you can eat. Crunchy, sour and very hard to stop eating. | jar `55bb55` `88dd88`
- `moringa_crisps` | Moringa Crisps | Moringa is a tree with leaves that you can eat. Sun-dried, fried once, and gone in a minute. | bag `55bb55` `88dd88`
- `pickled_fiddlehead_fern` | Pickled Fiddlehead Fern | Crunchy, sour and very hard to stop eating. | jar `44aa33` `77cc55`
- `fiddlehead_fern_crisps` | Fiddlehead Fern Crisps | Sun-dried, fried once, and gone in a minute. | bag `44aa33` `77cc55`
- `pickled_bamboo_shoot` | Pickled Bamboo Shoot | Crunchy, sour and very hard to stop eating. | jar `ccaa66` `77aa44`
- `bamboo_shoot_crisps` | Bamboo Shoot Crisps | Sun-dried, fried once, and gone in a minute. | bag `ccaa66` `77aa44`
- `pineapple_jam` | Pineapple Jam | Slow-cooked pineapple in a clay crock. | jar `ffbb33` `33aa44`
- `pineapple_cordial` | Pineapple Cordial | Pressed pineapple syrup. Add ice and sea breeze. | bottle `ffbb33` `33aa44`
- `watermelon_jam` | Watermelon Jam | Slow-cooked watermelon in a clay crock. | jar `33aa44` `226633`
- `watermelon_cordial` | Watermelon Cordial | Pressed watermelon syrup. Add ice and sea breeze. | bottle `33aa44` `226633`
- `golden_watermelon_jam` | Golden Watermelon Jam | Slow-cooked golden watermelon in a clay crock. | jar `eebb33` `bb8822`
- `golden_watermelon_cordial` | Golden Watermelon Cordial | Pressed golden watermelon syrup. Add ice and sea breeze. | bottle `eebb33` `bb8822`
- `honeydew_jam` | Honeydew Jam | Slow-cooked honeydew in a clay crock. | jar `cceeaa` `99cc88`
- `honeydew_cordial` | Honeydew Cordial | Pressed honeydew syrup. Add ice and sea breeze. | bottle `cceeaa` `99cc88`
- `rock_melon_jam` | Rock Melon Jam | Slow-cooked rock melon in a clay crock. | jar `ddbbaa` `bb9966`
- `rock_melon_cordial` | Rock Melon Cordial | Pressed rock melon syrup. Add ice and sea breeze. | bottle `ddbbaa` `bb9966`
- `strawberry_jam` | Strawberry Jam | Slow-cooked strawberry in a clay crock. | jar `ee3344` `33aa33`
- `strawberry_cordial` | Strawberry Cordial | Pressed strawberry syrup. Add ice and sea breeze. | bottle `ee3344` `33aa33`
- `passion_fruit_jam` | Passion Fruit Jam | Slow-cooked passion fruit in a clay crock. | jar `663388` `ffcc55`
- `passion_fruit_cordial` | Passion Fruit Cordial | Pressed passion fruit syrup. Add ice and sea breeze. | bottle `663388` `ffcc55`
- `red_dragon_fruit_jam` | Red Dragon Fruit Jam | Slow-cooked red dragon fruit in a clay crock. | jar `ee3377` `77bb44`
- `red_dragon_fruit_cordial` | Red Dragon Fruit Cordial | Pressed red dragon fruit syrup. Add ice and sea breeze. | bottle `ee3377` `77bb44`
- `white_dragon_fruit_jam` | White Dragon Fruit Jam | Slow-cooked white dragon fruit in a clay crock. | jar `ff6699` `ddeeaa`
- `white_dragon_fruit_cordial` | White Dragon Fruit Cordial | Pressed white dragon fruit syrup. Add ice and sea breeze. | bottle `ff6699` `ddeeaa`
- `golden_dragon_fruit_jam` | Golden Dragon Fruit Jam | Slow-cooked golden dragon fruit in a clay crock. | jar `ffcc33` `dddd66`
- `golden_dragon_fruit_cordial` | Golden Dragon Fruit Cordial | Pressed golden dragon fruit syrup. Add ice and sea breeze. | bottle `ffcc33` `dddd66`
- `banana_jam` | Banana Jam | Slow-cooked banana in a clay crock. | jar `ffdd44` `77aa33`
- `banana_cordial` | Banana Cordial | Pressed banana syrup. Add ice and sea breeze. | bottle `ffdd44` `77aa33`
- `plantain_jam` | Plantain Jam | Slow-cooked plantain in a clay crock. | jar `99bb44` `668833`
- `plantain_cordial` | Plantain Cordial | Pressed plantain syrup. Add ice and sea breeze. | bottle `99bb44` `668833`
- `papaya_jam` | Papaya Jam | Slow-cooked papaya in a clay crock. | jar `ff9944` `55aa44`
- `papaya_cordial` | Papaya Cordial | Pressed papaya syrup. Add ice and sea breeze. | bottle `ff9944` `55aa44`
- `roselle_jam` | Roselle Jam | Slow-cooked roselle in a clay crock. | jar `bb2244` `773333`
- `roselle_cordial` | Roselle Cordial | Pressed roselle syrup. Add ice and sea breeze. | bottle `bb2244` `773333`
- `goldenberry_jam` | Goldenberry Jam | Slow-cooked goldenberry in a clay crock. | jar `ffaa33` `ccbb88`
- `goldenberry_cordial` | Goldenberry Cordial | Pressed goldenberry syrup. Add ice and sea breeze. | bottle `ffaa33` `ccbb88`
- `grapes_jam` | Grapes Jam | Slow-cooked grapes in a clay crock. | jar `7744aa` `55aa33`
- `grapes_cordial` | Grapes Cordial | Pressed grapes syrup. Add ice and sea breeze. | bottle `7744aa` `55aa33`
- `horned_melon_jam` | Horned Melon Jam | Slow-cooked horned melon in a clay crock. | jar `ff9922` `ee6600`
- `horned_melon_cordial` | Horned Melon Cordial | Pressed horned melon syrup. Add ice and sea breeze. | bottle `ff9922` `ee6600`
- `snake_fruit_jam` | Snake Fruit Jam | Slow-cooked snake fruit in a clay crock. | jar `885533` `bb7744`
- `snake_fruit_cordial` | Snake Fruit Cordial | Pressed snake fruit syrup. Add ice and sea breeze. | bottle `885533` `bb7744`
- `hibiscus_essence` | Hibiscus Essence | A drop of hibiscus lasts all evening. | perfume `ee3333` `ffcc44`
- `hibiscus_garland` | Hibiscus Garland | Hand-threaded and lovely as a gift. | garland `ee3333` `ffcc44`
- `jasmine_essence` | Jasmine Essence | A drop of jasmine lasts all evening. | perfume `ffffff` `ffee88`
- `jasmine_garland` | Jasmine Garland | Hand-threaded and lovely as a gift. | garland `ffffff` `ffee88`
- `marigold_essence` | Marigold Essence | A drop of marigold lasts all evening. | perfume `ffaa22` `ee7722`
- `marigold_garland` | Marigold Garland | Hand-threaded and lovely as a gift. | garland `ffaa22` `ee7722`
- `purple_orchid_essence` | Purple Orchid Essence | A drop of purple orchid lasts all evening. | perfume `aa44cc` `ffddee`
- `purple_orchid_garland` | Purple Orchid Garland | Hand-threaded and lovely as a gift. | garland `aa44cc` `ffddee`
- `moon_orchid_essence` | Moon Orchid Essence | A drop of moon orchid lasts all evening. | perfume `eeeeff` `ffbbdd`
- `moon_orchid_garland` | Moon Orchid Garland | Hand-threaded and lovely as a gift. | garland `eeeeff` `ffbbdd`
- `bird_of_paradise_essence` | Bird of Paradise Essence | A drop of bird of paradise lasts all evening. | perfume `ff8822` `4466cc`
- `bird_of_paradise_garland` | Bird of Paradise Garland | Hand-threaded and lovely as a gift. | garland `ff8822` `4466cc`
- `heliconia_essence` | Heliconia Essence | A drop of heliconia lasts all evening. | perfume `ee4433` `ffcc33`
- `heliconia_garland` | Heliconia Garland | Hand-threaded and lovely as a gift. | garland `ee4433` `ffcc33`
- `pink_lotus_essence` | Pink Lotus Essence | A drop of pink lotus lasts all evening. | perfume `ff88bb` `ffcc55`
- `pink_lotus_garland` | Pink Lotus Garland | Hand-threaded and lovely as a gift. | garland `ff88bb` `ffcc55`
- `ixora_essence` | Ixora Essence | A drop of ixora lasts all evening. | perfume `ff5544` `ffaa66`
- `ixora_garland` | Ixora Garland | Hand-threaded and lovely as a gift. | garland `ff5544` `ffaa66`
- `bougainvillea_essence` | Bougainvillea Essence | A drop of bougainvillea lasts all evening. | perfume `ee33aa` `ff88cc`
- `bougainvillea_garland` | Bougainvillea Garland | Hand-threaded and lovely as a gift. | garland `ee33aa` `ff88cc`
- `torch_ginger_essence` | Torch Ginger Essence | A drop of torch ginger lasts all evening. | perfume `ff5577` `cc2244`
- `torch_ginger_garland` | Torch Ginger Garland | Hand-threaded and lovely as a gift. | garland `ff5577` `cc2244`
- `anthurium_essence` | Anthurium Essence | A drop of anthurium lasts all evening. | perfume `ee2244` `ffee66`
- `anthurium_garland` | Anthurium Garland | Hand-threaded and lovely as a gift. | garland `ee2244` `ffee66`
- `sunflower_essence` | Sunflower Essence | A drop of sunflower lasts all evening. | perfume `ffcc22` `664422`
- `sunflower_garland` | Sunflower Garland | Hand-threaded and lovely as a gift. | garland `ffcc22` `664422`
- `tuberose_essence` | Tuberose Essence | A drop of tuberose lasts all evening. | perfume `ffffee` `ddccaa`
- `tuberose_garland` | Tuberose Garland | Hand-threaded and lovely as a gift. | garland `ffffee` `ddccaa`
- `butterfly_pea_essence` | Butterfly Pea Essence | A drop of butterfly pea lasts all evening. | perfume `4455dd` `ffee99`
- `butterfly_pea_garland` | Butterfly Pea Garland | Hand-threaded and lovely as a gift. | garland `4455dd` `ffee99`
- `cosmos_essence` | Cosmos Essence | A drop of cosmos lasts all evening. | perfume `ff77bb` `ffdd44`
- `cosmos_garland` | Cosmos Garland | Hand-threaded and lovely as a gift. | garland `ff77bb` `ffdd44`
- `moonfruit_jam` | Moonfruit Jam | Slow-cooked moonfruit in a clay crock. | jar `aaddff` `eeeeff`
- `moonfruit_cordial` | Moonfruit Cordial | Pressed moonfruit syrup. Add ice and sea breeze. | bottle `aaddff` `eeeeff`
- `emberfruit_jam` | Emberfruit Jam | Slow-cooked emberfruit in a clay crock. | jar `ff5522` `ffdd33`
- `emberfruit_cordial` | Emberfruit Cordial | Pressed emberfruit syrup. Add ice and sea breeze. | bottle `ff5522` `ffdd33`
- `stormberry_jam` | Stormberry Jam | Slow-cooked stormberry in a clay crock. | jar `4466dd` `ffee55`
- `stormberry_cordial` | Stormberry Cordial | Pressed stormberry syrup. Add ice and sea breeze. | bottle `4466dd` `ffee55`
- `coral_melon_jam` | Coral Melon Jam | Slow-cooked coral melon in a clay crock. | jar `ff7788` `ffccbb`
- `coral_melon_cordial` | Coral Melon Cordial | Pressed coral melon syrup. Add ice and sea breeze. | bottle `ff7788` `ffccbb`
- `pickled_ghost_pepper_lantern` | Pickled Ghost Pepper Lantern | Crunchy, sour and very hard to stop eating. | jar `ffaa88` `ffffff`
- `ghost_pepper_lantern_crisps` | Ghost Pepper Lantern Crisps | Sun-dried, fried once, and gone in a minute. | bag `ffaa88` `ffffff`
- `pickled_sun_pearl_corn` | Pickled Sun Pearl Corn | Crunchy, sour and very hard to stop eating. | jar `ffffff` `ffbb44`
- `sun_pearl_corn_crisps` | Sun Pearl Corn Crisps | Sun-dried, fried once, and gone in a minute. | bag `ffffff` `ffbb44`
- `rainbow_pineapple_jam` | Rainbow Pineapple Jam | Slow-cooked rainbow pineapple in a clay crock. | jar `ff77aa` `55ccdd`
- `rainbow_pineapple_cordial` | Rainbow Pineapple Cordial | Pressed rainbow pineapple syrup. Add ice and sea breeze. | bottle `ff77aa` `55ccdd`
- `first_seed_fruit_jam` | First Seed Fruit Jam | Slow-cooked first seed fruit in a clay crock. | jar `77eedd` `ffffff`
- `first_seed_fruit_cordial` | First Seed Fruit Cordial | Pressed first seed fruit syrup. Add ice and sea breeze. | bottle `77eedd` `ffffff`
- `pickled_potato` | Pickled Potato | Crunchy, sour and very hard to stop eating. | jar `c9a060` `e8d0a0`
- `potato_crisps` | Potato Crisps | Sun-dried, fried once, and gone in a minute. | bag `c9a060` `e8d0a0`
- `pickled_avocado_squash` | Pickled Avocado Squash | Crunchy, sour and very hard to stop eating. | jar `5a8a3a` `e8e0a0`
- `avocado_squash_crisps` | Avocado Squash Crisps | Sun-dried, fried once, and gone in a minute. | bag `5a8a3a` `e8e0a0`
- `blueberry_jam` | Blueberry Jam | Slow-cooked blueberry in a clay crock. | jar `4a5ac8` `3a8a4a`
- `blueberry_cordial` | Blueberry Cordial | Pressed blueberry syrup. Add ice and sea breeze. | bottle `4a5ac8` `3a8a4a`
- `lavender_essence` | Lavender Essence | A drop of lavender lasts all evening. | perfume `a080e0` `6a8a5a`
- `lavender_garland` | Lavender Garland | Hand-threaded and lovely as a gift. | garland `a080e0` `6a8a5a`
- `rose_essence` | Rose Essence | A drop of rose lasts all evening. | perfume `e03050` `f07080`
- `rose_garland` | Rose Garland | Hand-threaded and lovely as a gift. | garland `e03050` `f07080`
- `tulip_essence` | Tulip Essence | A drop of tulip lasts all evening. | perfume `f05a78` `ffe070`
- `tulip_garland` | Tulip Garland | Hand-threaded and lovely as a gift. | garland `f05a78` `ffe070`
- `cherry_plum_jam` | Cherry Plum Jam | Slow-cooked cherry plum in a clay crock. | jar `c02848` `5a9a3a`
- `cherry_plum_cordial` | Cherry Plum Cordial | Pressed cherry plum syrup. Add ice and sea breeze. | bottle `c02848` `5a9a3a`
- `pickled_artichoke` | Pickled Artichoke | Crunchy, sour and very hard to stop eating. | jar `7aa868` `9a78b0`
- `artichoke_crisps` | Artichoke Crisps | Sun-dried, fried once, and gone in a minute. | bag `7aa868` `9a78b0`
- `pickled_wasabi` | Pickled Wasabi | Crunchy, sour and very hard to stop eating. | jar `8ab868` `5a9a48`
- `wasabi_crisps` | Wasabi Crisps | Sun-dried, fried once, and gone in a minute. | bag `8ab868` `5a9a48`
- `pickled_white_truffle_spawn` | Pickled White Truffle Spawn | Crunchy, sour and very hard to stop eating. | jar `e8dcc0` `b8a888`
- `white_truffle_spawn_crisps` | White Truffle Spawn Crisps | Sun-dried, fried once, and gone in a minute. | bag `e8dcc0` `b8a888`
- `pickled_stinging_nettle` | Pickled Stinging Nettle | Crunchy, sour and very hard to stop eating. | jar `3a7a3a` `7aa85a`
- `stinging_nettle_crisps` | Stinging Nettle Crisps | Sun-dried, fried once, and gone in a minute. | bag `3a7a3a` `7aa85a`
- `venus_flytrap_jam` | Venus Flytrap Jam | Slow-cooked venus flytrap in a clay crock. | jar `5aa84a` `e05068`
- `venus_flytrap_cordial` | Venus Flytrap Cordial | Pressed venus flytrap syrup. Add ice and sea breeze. | bottle `5aa84a` `e05068`
- `corpse_lily_essence` | Corpse Lily Essence | A drop of corpse lily lasts all evening. | perfume `7a2a4a` `c8b060`
- `corpse_lily_garland` | Corpse Lily Garland | Hand-threaded and lovely as a gift. | garland `7a2a4a` `c8b060`
- `pickled_carolina_reaper` | Pickled Carolina Reaper | Crunchy, sour and very hard to stop eating. | jar `d81a1a` `5a8a2a`
- `carolina_reaper_crisps` | Carolina Reaper Crisps | Sun-dried, fried once, and gone in a minute. | bag `d81a1a` `5a8a2a`
- `strangler_fig_vine_jam` | Strangler Fig Vine Jam | Slow-cooked strangler fig vine in a clay crock. | jar `6a8a4a` `8a6a4a`
- `strangler_fig_vine_cordial` | Strangler Fig Vine Cordial | Pressed strangler fig vine syrup. Add ice and sea breeze. | bottle `6a8a4a` `8a6a4a`
- `pickled_stinky_bean` | Pickled Stinky Bean | Crunchy, sour and very hard to stop eating. | jar `8ac84a` `5a8a2a`
- `stinky_bean_crisps` | Stinky Bean Crisps | Sun-dried, fried once, and gone in a minute. | bag `8ac84a` `5a8a2a`
- `pickled_blood_orange_pepper` | Pickled Blood Orange Pepper | Crunchy, sour and very hard to stop eating. | jar `b81a2a` `f08030`
- `blood_orange_pepper_crisps` | Blood Orange Pepper Crisps | Sun-dried, fried once, and gone in a minute. | bag `b81a2a` `f08030`
- `jade_vine_essence` | Jade Vine Essence | A drop of jade vine lasts all evening. | perfume `3ad0b0` `2a8a8a`
- `jade_vine_garland` | Jade Vine Garland | Hand-threaded and lovely as a gift. | garland `3ad0b0` `2a8a8a`
- `golden_paphiopedilum_essence` | Golden Paphiopedilum Essence | A drop of golden paphiopedilum lasts all evening. | perfume `f0c83a` `a84a3a`
- `golden_paphiopedilum_garland` | Golden Paphiopedilum Garland | Hand-threaded and lovely as a gift. | garland `f0c83a` `a84a3a`
- `ghost_orchid_essence` | Ghost Orchid Essence | A drop of ghost orchid lasts all evening. | perfume `f4fff8` `b8e0c8`
- `ghost_orchid_garland` | Ghost Orchid Garland | Hand-threaded and lovely as a gift. | garland `f4fff8` `b8e0c8`
- `chocolate_cosmos_essence` | Chocolate Cosmos Essence | A drop of chocolate cosmos lasts all evening. | perfume `6a2028` `c89048`
- `chocolate_cosmos_garland` | Chocolate Cosmos Garland | Hand-threaded and lovely as a gift. | garland `6a2028` `c89048`
- `wild_banana_musa_jam` | Wild Banana Musa Jam | Slow-cooked wild banana musa in a clay crock. | jar `e87a9a` `f4c0d0`
- `wild_banana_musa_cordial` | Wild Banana Musa Cordial | Pressed wild banana musa syrup. Add ice and sea breeze. | bottle `e87a9a` `f4c0d0`
- `snow_lotus_essence` | Snow Lotus Essence | A drop of snow lotus lasts all evening. | perfume `f0faff` `b0d0f0`
- `snow_lotus_garland` | Snow Lotus Garland | Hand-threaded and lovely as a gift. | garland `f0faff` `b0d0f0`
- `silver_sword_jam` | Silver Sword Jam | Slow-cooked silver sword in a clay crock. | jar `d0dce8` `f0f4ff`
- `silver_sword_cordial` | Silver Sword Cordial | Pressed silver sword syrup. Add ice and sea breeze. | bottle `d0dce8` `f0f4ff`
- `moon_cabbage_jam` | Moon Cabbage Jam | Slow-cooked moon cabbage in a clay crock. | jar `a8c0f8` `e8f0ff`
- `moon_cabbage_cordial` | Moon Cabbage Cordial | Pressed moon cabbage syrup. Add ice and sea breeze. | bottle `a8c0f8` `e8f0ff`
- `singing_bellflower_essence` | Singing Bellflower Essence | A drop of singing bellflower lasts all evening. | perfume `6ad0e8` `f8f0a0`
- `singing_bellflower_garland` | Singing Bellflower Garland | Hand-threaded and lovely as a gift. | garland `6ad0e8` `f8f0a0`
- `thunder_yam_jam` | Thunder Yam Jam | Slow-cooked thunder yam in a clay crock. | jar `5a4ae0` `f8e850`
- `thunder_yam_cordial` | Thunder Yam Cordial | Pressed thunder yam syrup. Add ice and sea breeze. | bottle `5a4ae0` `f8e850`
- `glass_pear_jam` | Glass Pear Jam | Slow-cooked glass pear in a clay crock. | jar `c8f4f8` `80d8e8`
- `glass_pear_cordial` | Glass Pear Cordial | Pressed glass pear syrup. Add ice and sea breeze. | bottle `c8f4f8` `80d8e8`
- `dream_poppy_essence` | Dream Poppy Essence | A drop of dream poppy lasts all evening. | perfume `d070f0` `ffd8f8`
- `dream_poppy_garland` | Dream Poppy Garland | Hand-threaded and lovely as a gift. | garland `d070f0` `ffd8f8`
- `candy_cloud_jam` | Candy Cloud Jam | Slow-cooked candy cloud in a clay crock. | jar `ffb0d8` `b0e0ff`
- `candy_cloud_cordial` | Candy Cloud Cordial | Pressed candy cloud syrup. Add ice and sea breeze. | bottle `ffb0d8` `b0e0ff`
- `dragon_scale_kale_jam` | Dragon Scale Kale Jam | Slow-cooked dragon scale kale in a clay crock. | jar `2a9a6a` `f0c040`
- `dragon_scale_kale_cordial` | Dragon Scale Kale Cordial | Pressed dragon scale kale syrup. Add ice and sea breeze. | bottle `2a9a6a` `f0c040`
- `phoenix_chili_jam` | Phoenix Chili Jam | Slow-cooked phoenix chili in a clay crock. | jar `ff6a1a` `ffe040`
- `phoenix_chili_cordial` | Phoenix Chili Cordial | Pressed phoenix chili syrup. Add ice and sea breeze. | bottle `ff6a1a` `ffe040`
- `mermaid_grapes_jam` | Mermaid Grapes Jam | Slow-cooked mermaid grapes in a clay crock. | jar `3ad8d0` `f0a0e0`
- `mermaid_grapes_cordial` | Mermaid Grapes Cordial | Pressed mermaid grapes syrup. Add ice and sea breeze. | bottle `3ad8d0` `f0a0e0`
- `clockwork_melon_jam` | Clockwork Melon Jam | Slow-cooked clockwork melon in a clay crock. | jar `d8a848` `8a5a3a`
- `clockwork_melon_cordial` | Clockwork Melon Cordial | Pressed clockwork melon syrup. Add ice and sea breeze. | bottle `d8a848` `8a5a3a`
- `starfall_pumpkin_jam` | Starfall Pumpkin Jam | Slow-cooked starfall pumpkin in a clay crock. | jar `4a3a9a` `f8e080`
- `starfall_pumpkin_cordial` | Starfall Pumpkin Cordial | Pressed starfall pumpkin syrup. Add ice and sea breeze. | bottle `4a3a9a` `f8e080`
- `worldroot_jam` | Worldroot Jam | Slow-cooked worldroot in a clay crock. | jar `8ae0a0` `5a3a2a`
- `worldroot_cordial` | Worldroot Cordial | Pressed worldroot syrup. Add ice and sea breeze. | bottle `8ae0a0` `5a3a2a`
- `eternal_lotus_jam` | Eternal Lotus Jam | Slow-cooked eternal lotus in a clay crock. | jar `ffd8f0` `ffe890`
- `eternal_lotus_cordial` | Eternal Lotus Cordial | Pressed eternal lotus syrup. Add ice and sea breeze. | bottle `ffd8f0` `ffe890`
- `naga_pearl_rice_jam` | Naga Pearl Rice Jam | A naga is a great sea dragon. Slow-cooked naga pearl rice in a clay crock. | jar `a0fff0` `ffd860`
- `naga_pearl_rice_cordial` | Naga Pearl Rice Cordial | A naga is a great sea dragon. Pressed naga pearl rice syrup. Add ice and sea breeze. | bottle `a0fff0` `ffd860`
- `tree_of_senja_jam` | Tree of Sundown Jam | Slow-cooked tree of Sundown in a clay crock. | jar `ff9a5a` `ffe8a0`
- `tree_of_senja_cordial` | Tree of Sundown Cordial | Pressed tree of Sundown syrup. Add ice and sea breeze. | bottle `ff9a5a` `ffe8a0`
- `coconut_jam` | Coconut Jam | Slow-cooked coconut in a clay crock. | jar `885533` `ffffff`
- `coconut_cordial` | Coconut Cordial | Pressed coconut syrup. Add ice and sea breeze. | bottle `885533` `ffffff`
- `mango_jam` | Mango Jam | Slow-cooked mango in a clay crock. | jar `ffbb33` `ee7744`
- `mango_cordial` | Mango Cordial | Pressed mango syrup. Add ice and sea breeze. | bottle `ffbb33` `ee7744`
- `golden_mango_jam` | Golden Mango Jam | Slow-cooked golden mango in a clay crock. | jar `ffdd33` `ffaa22`
- `golden_mango_cordial` | Golden Mango Cordial | Pressed golden mango syrup. Add ice and sea breeze. | bottle `ffdd33` `ffaa22`
- `durian_jam` | Durian Jam | Slow-cooked durian in a clay crock. | jar `99aa44` `66aa22`
- `durian_cordial` | Durian Cordial | Pressed durian syrup. Add ice and sea breeze. | bottle `99aa44` `66aa22`
- `emperor_durian_jam` | Emperor Durian Jam | Slow-cooked emperor durian in a clay crock. | jar `ddcc44` `aa9922`
- `emperor_durian_cordial` | Emperor Durian Cordial | Pressed emperor durian syrup. Add ice and sea breeze. | bottle `ddcc44` `aa9922`
- `rambutan_jam` | Rambutan Jam | Slow-cooked rambutan in a clay crock. | jar `ee4433` `99bb44`
- `rambutan_cordial` | Rambutan Cordial | Pressed rambutan syrup. Add ice and sea breeze. | bottle `ee4433` `99bb44`
- `mangosteen_jam` | Mangosteen Jam | Slow-cooked mangosteen in a clay crock. | jar `553366` `ffffff`
- `mangosteen_cordial` | Mangosteen Cordial | Pressed mangosteen syrup. Add ice and sea breeze. | bottle `553366` `ffffff`
- `longan_jam` | Longan Jam | Slow-cooked longan in a clay crock. | jar `bb8855` `997755`
- `longan_cordial` | Longan Cordial | Pressed longan syrup. Add ice and sea breeze. | bottle `bb8855` `997755`
- `lychee_jam` | Lychee Jam | Slow-cooked lychee in a clay crock. | jar `ee4466` `cc3355`
- `lychee_cordial` | Lychee Cordial | Pressed lychee syrup. Add ice and sea breeze. | bottle `ee4466` `cc3355`
- `jackfruit_jam` | Jackfruit Jam | Slow-cooked jackfruit in a clay crock. | jar `aacc44` `77aa33`
- `jackfruit_cordial` | Jackfruit Cordial | Pressed jackfruit syrup. Add ice and sea breeze. | bottle `aacc44` `77aa33`
- `cempedak_jam` | Cempedak Jam | Cempedak is a smaller, sweeter jackfruit. Slow-cooked cempedak in a clay crock. | jar `bbaa55` `998844`
- `cempedak_cordial` | Cempedak Cordial | Cempedak is a smaller, sweeter jackfruit. Pressed cempedak syrup. Add ice and sea breeze. | bottle `bbaa55` `998844`
- `guava_jam` | Guava Jam | Slow-cooked guava in a clay crock. | jar `99cc55` `ccffaa`
- `guava_cordial` | Guava Cordial | Pressed guava syrup. Add ice and sea breeze. | bottle `99cc55` `ccffaa`
- `pink_guava_jam` | Pink Guava Jam | Slow-cooked pink guava in a clay crock. | jar `bbdd66` `ff8899`
- `pink_guava_cordial` | Pink Guava Cordial | Pressed pink guava syrup. Add ice and sea breeze. | bottle `bbdd66` `ff8899`
- `starfruit_jam` | Starfruit Jam | Slow-cooked starfruit in a clay crock. | jar `eedd44` `bbcc33`
- `starfruit_cordial` | Starfruit Cordial | Pressed starfruit syrup. Add ice and sea breeze. | bottle `eedd44` `bbcc33`
- `lime_jam` | Lime Jam | Slow-cooked lime in a clay crock. | jar `77cc33` `ccff88`
- `lime_cordial` | Lime Cordial | Pressed lime syrup. Add ice and sea breeze. | bottle `77cc33` `ccff88`
- `calamansi_jam` | Calamansi Jam | Calamansi is a tiny sour lime. Slow-cooked calamansi in a clay crock. | jar `bbcc33` `ffbb44`
- `calamansi_cordial` | Calamansi Cordial | Calamansi is a tiny sour lime. Pressed calamansi syrup. Add ice and sea breeze. | bottle `bbcc33` `ffbb44`
- `kaffir_lime_jam` | Kaffir Lime Jam | Slow-cooked kaffir lime in a clay crock. | jar `44aa33` `88cc55`
- `kaffir_lime_cordial` | Kaffir Lime Cordial | Pressed kaffir lime syrup. Add ice and sea breeze. | bottle `44aa33` `88cc55`
- `pomelo_jam` | Pomelo Jam | Slow-cooked pomelo in a clay crock. | jar `ccdd77` `ff99aa`
- `pomelo_cordial` | Pomelo Cordial | Pressed pomelo syrup. Add ice and sea breeze. | bottle `ccdd77` `ff99aa`
- `mandarin_jam` | Mandarin Jam | Slow-cooked mandarin in a clay crock. | jar `ff9933` `ffbb55`
- `mandarin_cordial` | Mandarin Cordial | Pressed mandarin syrup. Add ice and sea breeze. | bottle `ff9933` `ffbb55`
- `avocado_jam` | Avocado Jam | Slow-cooked avocado in a clay crock. | jar `447744` `ddcc77`
- `avocado_cordial` | Avocado Cordial | Pressed avocado syrup. Add ice and sea breeze. | bottle `447744` `ddcc77`
- `breadfruit_jam` | Breadfruit Jam | Slow-cooked breadfruit in a clay crock. | jar `88bb55` `eedd99`
- `breadfruit_cordial` | Breadfruit Cordial | Pressed breadfruit syrup. Add ice and sea breeze. | bottle `88bb55` `eedd99`
- `tamarind_jam` | Tamarind Jam | Slow-cooked tamarind in a clay crock. | jar `996644` `774422`
- `tamarind_cordial` | Tamarind Cordial | Pressed tamarind syrup. Add ice and sea breeze. | bottle `996644` `774422`
- `soursop_jam` | Soursop Jam | Slow-cooked soursop in a clay crock. | jar `55aa44` `ffffff`
- `soursop_cordial` | Soursop Cordial | Pressed soursop syrup. Add ice and sea breeze. | bottle `55aa44` `ffffff`
- `custard_apple_jam` | Custard Apple Jam | Slow-cooked custard apple in a clay crock. | jar `99bb77` `ccddbb`
- `custard_apple_cordial` | Custard Apple Cordial | Pressed custard apple syrup. Add ice and sea breeze. | bottle `99bb77` `ccddbb`
- `sapodilla_jam` | Sapodilla Jam | Slow-cooked sapodilla in a clay crock. | jar `aa7744` `886644`
- `sapodilla_cordial` | Sapodilla Cordial | Pressed sapodilla syrup. Add ice and sea breeze. | bottle `aa7744` `886644`
- `rose_apple_jam` | Rose Apple Jam | Slow-cooked rose apple in a clay crock. | jar `ff6688` `ffbbbb`
- `rose_apple_cordial` | Rose Apple Cordial | Pressed rose apple syrup. Add ice and sea breeze. | bottle `ff6688` `ffbbbb`
- `langsat_jam` | Langsat Jam | Langsat is a small fruit, like a sweet grape in a skin. Slow-cooked langsat in a clay crock. | jar `ddcc88` `bbaa66`
- `langsat_cordial` | Langsat Cordial | Langsat is a small fruit, like a sweet grape in a skin. Pressed langsat syrup. Add ice and sea breeze. | bottle `ddcc88` `bbaa66`
- `cacao_jam` | Cacao Jam | Slow-cooked cacao in a clay crock. | jar `bb5522` `773322`
- `cacao_cordial` | Cacao Cordial | Pressed cacao syrup. Add ice and sea breeze. | bottle `bb5522` `773322`
- `cashew_apple_jam` | Cashew Apple Jam | Slow-cooked cashew apple in a clay crock. | jar `ee6644` `997755`
- `cashew_apple_cordial` | Cashew Apple Cordial | Pressed cashew apple syrup. Add ice and sea breeze. | bottle `ee6644` `997755`
- `nutmeg_jam` | Nutmeg Jam | Slow-cooked nutmeg in a clay crock. | jar `ddbb77` `aa5533`
- `nutmeg_cordial` | Nutmeg Cordial | Pressed nutmeg syrup. Add ice and sea breeze. | bottle `ddbb77` `aa5533`
- `clove_bud_jam` | Clove Bud Jam | Slow-cooked clove bud in a clay crock. | jar `aa4433` `55aa44`
- `clove_bud_cordial` | Clove Bud Cordial | Pressed clove bud syrup. Add ice and sea breeze. | bottle `aa4433` `55aa44`
- `cinnamon_bark_jam` | Cinnamon Bark Jam | Slow-cooked cinnamon bark in a clay crock. | jar `aa6633` `885533`
- `cinnamon_bark_cordial` | Cinnamon Bark Cordial | Pressed cinnamon bark syrup. Add ice and sea breeze. | bottle `aa6633` `885533`
- `island_fig_jam` | Island Fig Jam | Slow-cooked island fig in a clay crock. | jar `774488` `cc4466`
- `island_fig_cordial` | Island Fig Cordial | Pressed island fig syrup. Add ice and sea breeze. | bottle `774488` `cc4466`
- `noni_jam` | Noni Jam | Slow-cooked noni in a clay crock. | jar `ccdd99` `aabb77`
- `noni_cordial` | Noni Cordial | Pressed noni syrup. Add ice and sea breeze. | bottle `ccdd99` `aabb77`
- `miracle_berry_jam` | Miracle Berry Jam | Slow-cooked miracle berry in a clay crock. | jar `ee2244` `44aa33`
- `miracle_berry_cordial` | Miracle Berry Cordial | Pressed miracle berry syrup. Add ice and sea breeze. | bottle `ee2244` `44aa33`
- `frangipani_essence` | Frangipani Essence | A drop of frangipani lasts all evening. | perfume `ffffff` `ffcc44`
- `frangipani_garland` | Frangipani Garland | Hand-threaded and lovely as a gift. | garland `ffffff` `ffcc44`
- `honey` | Honey | From the boxes on your farm. It tastes of whatever was flowering. | jar `ffbb33` `ee9922`
- `jungle_honey` | Jungle Honey | Dark wild honey. The bees did not give it up easily. | jar `cc7722` `ffaa44`
- `kaya_spread` | Kaya Spread | Coconut egg jam, sweet and green. For toast. | jar `bbcc44` `eedd88`
- `fine_kaya` | Fine Kaya | Coconut egg jam, stirred for hours by somebody patient. | jar `dddd66` `ffffbb`
- `fresh_cheese` | Fresh Cheese | Soft, white and mild. | cheese `ffee99` `eecc66`
- `goat_cheese` | Goat Cheese | Tangy and crumbly, like the goat. | cheese `ffffee` `ddddbb`
- `buffalo_curd` | Buffalo Curd | Thick set buffalo milk. Good with palm sugar. | bowlart `ffffff` `bb8855`
- `cotton_cloth` | Cotton Cloth | Light cloth that breathes in the heat. | cloth `eeeeee` `ccccdd`
- `wool_cloth` | Wool Cloth | Warm hill cloth for cold mornings. | cloth `ddccbb` `bbaa99`
- `silk_cloth` | Silk Cloth | Smooth and cool, and it moves before you do. | cloth `ffddee` `eeaabb`
- `indigo_batik` | Indigo Batik | Cloth patterned by hand with hot wax, then dyed deep blue. | cloth `335577` `99bbdd`
- `royal_batik` | Royal Batik | Hand-waxed cloth with gold in the pattern. It was once kept for palaces. | cloth `773355` `ffcc55`
- `ground_coffee` | Ground Coffee | Roasted and ground this morning. Follow the smell. | bag `553322` `886644`
- `dried_tea` | Dried Tea | Hill tea leaves, rolled and dried. | bag `556644` `88aa66`
- `cocoa_powder` | Cocoa Powder | Bitter brown dust that becomes chocolate. | bag `774433` `aa6655`
- `smoked_fish` | Smoked Fish | Fish hung over slow smoke. Keeps for weeks. | plate `bb7744` `886644`
- `fine_smoked_fish` | Fine Smoked Fish | A better fish, smoked by somebody who did not hurry. | plate `cc6633` `ffaa66`
- `royal_smoked_fish` | Royal Smoked Fish | The best of the catch, smoked over sweet wood. | plate `dd5522` `ffdd55`
- `coconut_milk` | Coconut Milk | Pressed from grated coconut. Half the island's cooking starts here. | milk `ffffff` `886644`
- `coconut_oil` | Coconut Oil | For frying, for lamps and for hair. | bottle `ffee99` `ffffcc`
- `peanut_oil` | Peanut Oil | Clear, nutty oil for a very hot pan. | bottle `eecc66` `ffeeaa`
- `palm_sugar` | Palm Sugar | Dark sugar from palm sap. It tastes of caramel and smoke. | bar `aa6633` `cc8855`
- `milled_rice` | Milled Rice | Rice with the husk off, ready to cook. | sack `ffffff` `ddccbb`
- `rice_flour` | Rice Flour | Fine white flour for cakes and noodles. | sack `eeeeee` `bbccdd`
- `tofu` | Tofu | Soft white blocks made from soybean milk. | cheese `ffffff` `eeeeee`
- `tempeh` | Tempeh | Whole soybeans, fermented into a firm, nutty cake. | cheese `ccbb99` `aa9977`
- `soy_sauce` | Soy Sauce | Dark, salty and brewed from soybeans for a long time. | bottle `332211` `664433`
- `fish_sauce` | Fish Sauce | Salty amber drops of fish and time. Do not smell the barrel. | bottle `bb6622` `ee9955`
- `shrimp_paste` | Shrimp Paste | Belacan. A strong brick of dried shrimp. A little is plenty. | jar `aa5566` `cc7788`
- `charcoal_block` | Charcoal Block | Burns longer and hotter than wood. | rock `222233` `444455`
- `sugar` | Sugar | White sugar, boiled down from cane. | sack `ffffff` `ffddee`
- `sea_salt` | Sea Salt | Sea water, sunshine and waiting. | sack `eeeeff` `ccddff`
- `rice_noodles` | Rice Noodles | White noodles that soak up any soup. | noodle `ffffff` `eeeedd`
- `egg_noodles` | Egg Noodles | Springy yellow noodles made with egg. | noodle `ffdd77` `eebb55`
- `cooking_oil` | Cooking Oil | Plain oil for everyday frying. | bottle `ffee88` `ffdd55`
- `vinegar` | Vinegar | Sharp enough to pickle anything. | bottle `ddeeee` `bbccdd`
- `curry_powder` | Curry Powder | Ground spices, warm and yellow. Every family swears by its own. | bag `ee9922` `bb6611`
- `butter` | Butter | Churn until your arm has opinions. | cheese `fbe28a` `f8f0c0`
- `buffalo_cream` | Buffalo Cream | Thick enough to stand a spoon in. | jar `fffaf0` `d8c8a0`
- `flower_dye` | Flower Dye | Pick your favourite. Then crush it. | bottle `e0508a` `f8c0d8`
- `indigo_dye` | Indigo Dye | Blue hands for a week. | bottle `2a4a9a` `7a9ae0`
- `turmeric_dye` | Turmeric Dye | Sunshine that will not wash out. | bottle `f0b020` `fce080`
- `cut_river_quartz` | Cut River Quartz | Every face polished by hand. Ready to be set in metal. | cutgem `eeeeff` `ccccdd`
- `cut_beach_glass` | Cut Beach Glass | Every face polished by hand. Ready to be set in metal. | cutgem `99ddcc` `ccffee`
- `cut_amber_drop` | Cut Amber Drop | Every face polished by hand. Ready to be set in metal. | cutgem `ffaa33` `ffdd77`
- `cut_moss_agate` | Cut Moss Agate | Every face polished by hand. Ready to be set in metal. | cutgem `66aa66` `bbdd99`
- `cut_tiger_eye` | Cut Tiger Eye | Every face polished by hand. Ready to be set in metal. | cutgem `bb7722` `ffcc55`
- `cut_carnelian` | Cut Carnelian | Every face polished by hand. Ready to be set in metal. | cutgem `ee6633` `ffaa77`
- `cut_rose_quartz` | Cut Rose Quartz | Every face polished by hand. Ready to be set in metal. | cutgem `ffaacc` `ffddee`
- `cut_citrine` | Cut Citrine | Every face polished by hand. Ready to be set in metal. | cutgem `ffdd33` `ffffaa`
- `cut_amethyst` | Cut Amethyst | Every face polished by hand. Ready to be set in metal. | cutgem `9955dd` `ddbbff`
- `cut_smoky_quartz` | Cut Smoky Quartz | Every face polished by hand. Ready to be set in metal. | cutgem `887766` `ccbbaa`
- `cut_turquoise` | Cut Turquoise | Every face polished by hand. Ready to be set in metal. | cutgem `33bbbb` `99eedd`
- `cut_malachite` | Cut Malachite | Every face polished by hand. Ready to be set in metal. | cutgem `22aa66` `77dd99`
- `cut_moonstone` | Cut Moonstone | Every face polished by hand. Ready to be set in metal. | cutgem `ccddff` `ffffff`
- `cut_garnet` | Cut Garnet | Every face polished by hand. Ready to be set in metal. | cutgem `aa2244` `ee5577`
- `cut_peridot` | Cut Peridot | Every face polished by hand. Ready to be set in metal. | cutgem `99cc33` `ddff88`
- `cut_topaz` | Cut Topaz | Every face polished by hand. Ready to be set in metal. | cutgem `ffbb44` `ffeeaa`
- `cut_aquamarine` | Cut Aquamarine | Every face polished by hand. Ready to be set in metal. | cutgem `66ccff` `ccffff`
- `cut_lapis_lazuli` | Cut Lapis Lazuli | Every face polished by hand. Ready to be set in metal. | cutgem `2244bb` `ffdd55`
- `cut_jade` | Cut Jade | Every face polished by hand. Ready to be set in metal. | cutgem `33bb77` `99eebb`
- `cut_imperial_jade` | Cut Imperial Jade | Every face polished by hand. Ready to be set in metal. | cutgem `11aa55` `77ffaa`
- `cut_spinel` | Cut Spinel | Every face polished by hand. Ready to be set in metal. | cutgem `ee3366` `ff99bb`
- `cut_zircon` | Cut Zircon | Every face polished by hand. Ready to be set in metal. | cutgem `cceeee` `ffffff`
- `cut_tourmaline` | Cut Tourmaline | Every face polished by hand. Ready to be set in metal. | cutgem `33cc88` `ff66aa`
- `cut_black_opal` | Cut Black Opal | Every face polished by hand. Ready to be set in metal. | cutgem `332244` `55ccdd`
- `cut_fire_opal` | Cut Fire Opal | Every face polished by hand. Ready to be set in metal. | cutgem `ff6622` `ffee55`
- `cut_sapphire` | Cut Sapphire | Every face polished by hand. Ready to be set in metal. | cutgem `2255dd` `88bbff`
- `cut_emerald` | Cut Emerald | Every face polished by hand. Ready to be set in metal. | cutgem `11aa44` `66ff88`
- `cut_ruby` | Cut Ruby | Every face polished by hand. Ready to be set in metal. | cutgem `dd1133` `ff7788`
- `cut_diamond` | Cut Diamond | Every face polished by hand. Ready to be set in metal. | cutgem `ddeeff` `ffffff`
- `cut_alexandrite` | Cut Alexandrite | Every face polished by hand. Ready to be set in metal. | cutgem `55aa88` `bb55cc`
- `cut_blue_garnet` | Cut Blue Garnet | Every face polished by hand. Ready to be set in metal. | cutgem `3377aa` `66ccdd`
- `cut_tanzanite` | Cut Tanzanite | Every face polished by hand. Ready to be set in metal. | cutgem `5533cc` `aa99ff`
- `cut_sunstone` | Cut Sunstone | Every face polished by hand. Ready to be set in metal. | cutgem `ff9933` `ffdd99`
- `cut_obsidian_shard` | Cut Obsidian Shard | Every face polished by hand. Ready to be set in metal. | cutgem `221133` `665588`
- `cut_volcanic_glass` | Cut Volcanic Glass | Every face polished by hand. Ready to be set in metal. | cutgem `443322` `cc6633`
- `cut_pink_diamond` | Cut Pink Diamond | Every face polished by hand. Ready to be set in metal. | cutgem `ff99cc` `ffeeff`
- `cut_red_beryl` | Cut Red Beryl | Every face polished by hand. Ready to be set in metal. | cutgem `cc2255` `ff88aa`
- `cut_dragon_tear` | Cut Dragon Tear | Every face polished by hand. Ready to be set in metal. | cutgem `ee4422` `ffdd66`
- `cut_star_of_senja` | Cut Star of Sundown | Every face polished by hand. Ready to be set in metal. | cutgem `ffdd66` `ffffff`
- `cut_naga_eye` | Cut Naga Eye | A naga is a great sea dragon. Every face polished by hand. Ready to be set in metal. | cutgem `22bb55` `ffee44`
- `wheat_flour` | Wheat Flour | The start of every good breakfast. | sack `f8ecd0` `d8b878`
- `tapioca_flour` | Tapioca Flour | Turns soup glossy and cakes bouncy. | sack `ffffff` `ddddee`
- `country_loaf` | Country Loaf | The crust sings when it cools. | loaf `d8964a` `f8dca0`
- `butter_roti` | Butter Roti | Flaky, stretchy and gone. | pastry `f0c070` `a86a30`
- `coconut_bun` | Coconut Bun | Sweet in the middle, like most people. | loaf `f0b868` `ffffff`
- `jam_pastry` | Jam Pastry | The jam always escapes. That is the best bit. | pastry `e8a858` `d83a5a`
- `cheese_bread` | Cheese Bread | Pull it apart slowly and make eye contact. | loaf `f0c050` `fff0a0`
- `cassava_crackers` | Cassava Crackers | Loudest snack in the cinema. | bag `e8d8a8` `cc8844`
- `spice_biscuits` | Spice Biscuits | Grandmothers trade these like currency. | disc `b8763a` `e8c080`
- `chocolate_cake` | Chocolate Cake | Do not tell anybody you have it. | dish cake `5a3020` `f0d0b0`
- `island_fruitcake` | Island Fruitcake | Keeps for a year. Nobody has ever proved it. | dish cake `a85a30` `f0c040`
- `wedding_tower_cake` | Wedding Tower Cake | Four layers. Three uncles to carry it. | dish cake `fff4f0` `f8a0c0`
- `mango_yoghurt` | Mango Yoghurt | Breakfast that thinks it is dessert. | jar `f8c860` `ffffff`
- `reserve_cordial` | Reserve Cordial | Patience, bottled. | bottle `7a2a4a` `e8c060`
- `aged_village_cheese` | Aged Village Cheese | Hard, golden and smug. | cheese `d89a3a` `a86a20`
- `cave_goat_cheese` | Cave Goat Cheese | The moss is supposed to be there. | cheese `c8d0b0` `5a7a6a`
- `black_vinegar` | Black Vinegar | Three drops change an entire soup. | bottle `2a1a1a` `aa8866`
- `vintage_fish_sauce` | Vintage Fish Sauce | It smells like money and low tide. | bottle `8a4a1a` `f0c060`
- `beetle_lacquer` | Beetle Lacquer | Shines green, then purple, then green again. | jar `2a8a5a` `c8f060`
- `wing_shimmer` | Wing Shimmer | The dust of a very brief, very busy life. | jar `a8d8f8` `ffffff`
- `crawler_wax` | Crawler Wax | Waterproofs boats, boots and secrets. | jar `d8b050` `8a6a2a`
- `writing_ink` | Writing Ink | For contracts, comics and love letters. | bottle `1a1a3a` `6688cc`
- `foragers_tea` | Foragers Tea | Tastes like a walk you would like to take again. | sack `7a9a4a` `d8c890`
- `peacock_fan` | Peacock Fan | Says a great deal without speaking. | feather `1a8a9a` `f8d040`
- `lucky_anklet` | Lucky Anklet | The bell is for the ghosts. The charm is for you. | beads `f0d8c0` `f8c840`
- `pearl_choker` | Pearl Choker | Three quiet moons on a string. | necklace `2a2a3a` `f8f0ff`
- `specimen_frame` | Specimen Frame | Each one pinned with a handwritten apology. | box `8a6a4a` `a8d8f0`
- `beach_mosaic_kit` | Beach Mosaic Kit | Contains one piece more than you need. Always. | box `f0d8a8` `5ac0c0`
- `glazed_jar` | Glazed Jar | The crooked ones sell first. | vase `3a8aa0` `f0c060`
- `canned_sardines` | Canned Sardines | Opens with a key. The key is always missing. | can `d0d8e0` `d84a3a`
- `dusk_window` | Dusk Window | The same sunset, any time you like. | pane `f07a5a` `8a4ab0`
- `gem_lamp` | Gem Lamp | It throws a small, private aurora on the ceiling. | lamp `b088f0` `fff0a0`
- `wild_salve` | Wild Salve | Smells awful. Works by morning. | jar `7ab85a` `d8f0a0`
- `lotus_soap` | Lotus Soap | Too pretty to use. Use it. | cheese `f8c8d8` `ffffff`
- `spice_balm` | Spice Balm | Every uncle owns a jar of this. | jar `c8502a` `f8c080`
- `monster_tonic` | Monster Tonic | Fight the slime by becoming slightly slime. | potion `6a3ab0` `d8a0f8`
- `perfume_of_senja` | Perfume of Sundown | Dusk, warm stone, and someone you miss. | perfume `f0a0b8` `ffe0a0`
- `healers_kit` | Healers Kit | Everything but the bedside manner. | box `e8f0f0` `d84040`
- `elixir_of_long_years` | Elixir of Long Years | Granny Snow says she has never tried it. She winks. | potion `f8e060` `ffffff`
- `silver_ring` | Silver Ring | Small stone, big question. | ring `e0e8f8` `77aadd`
- `pearl_earrings` | Pearl Earrings | They make any ear look educated. | pearl `ffffff` `f0d0a0`
- `gold_pendant` | Gold Pendant | Worn close and shown rarely. | necklace `f8c840` `d84060`
- `rose_gold_bangle` | Rose Gold Bangle | It chimes against teacups. | ring `f0a890` `f8e0d0`
- `peacock_brooch` | Peacock Brooch | Talia has asked to borrow it twice. | feather `2a8ab0` `f0d040`
- `coral_comb` | Coral Comb | Holds up hair and conversation. | comb `f07a6a` `ffffff`
- `moonsilver_tiara` | Moonsilver Tiara | Somebody at every party asks if you are royalty. | crown `d0dcff` `9ab0f8`
- `regalia_of_the_tide` | Regalia of the Tide | There are four on earth. You made one of them. | crown `f8d040` `3ac8c0`
- `dyed_cloth` | Dyed Cloth | One cloth, one colour, endless opinions. | cloth `e8603a` `f8d060`
- `songket` | Songket | Songket is cloth woven with gold thread. Gold thread, counted by hand, in candlelight. | cloth `8a1a4a` `f8d040`
- `village_shirt` | Village Shirt | Fits everybody somehow. | garment `5aa8c8` `ffffff`
- `batik_shirt` | Batik Shirt | Batik is cloth patterned with hot wax and dye. With real shell buttons. | garment `2a5a9a` `f8c050`
- `wool_shawl` | Wool Shawl | Essential in Dewfall Hills, ridiculous anywhere else. | cloth `c86a5a` `ffccdd`
- `work_gloves` | Work Gloves | Thorns, chillies and handshakes, solved. | garment `b88a5a` `664433`
- `lucky_plush` | Lucky Plush | No rabbits were harmed. They leave the charms behind. | animal `f0c8d8` `d86a8a`
- `songket_gown` | Songket Gown | Songket is cloth woven with gold thread. The room goes quiet, then very loud. | garment `a01a4a` `f8d850`
- `clockwork_buffalo` | Clockwork Buffalo | Walks nine steps, then thinks about it. | cog toy `b87a4a` `f8d060`
- `storm_lantern` | Storm Lantern | Burns through any weather you can name. | lamp `e8b040` `fff0a0`
- `kampung_radio` | Kampung Radio | Kampung means village. One station, all of it good. | box `a85a3a` `f8e0a0`
- `brass_telescope` | Brass Telescope | Skye's waiting list is eleven names long. | spyglass `d8a040` `99ddff`
- `breakfast_basket` | Breakfast Basket | Leave it on a doorstep. Knock. Run. | hamper `d8a060` `f8d050`
- `picnic_hamper` | Picnic Hamper | A blanket is not included, but it is implied. | hamper `c88a4a` `6ab04a`
- `fishers_crate` | Fishers Crate | The boat crews fight over these. | box `b08a5a` `5ab0d8`
- `garden_gift` | Garden Gift | For apologies of medium size. | hamper `a87a4a` `f08ab0`
- `curiosity_cabinet` | Curiosity Cabinet | Someone else's attic, beautifully labelled. | box `6a4a3a` `d8c060`
- `tea_ceremony_set` | Tea Ceremony Set | Camille inspects every one herself. | bowlart `8ab8a0` `e8f0d0`
- `cheese_board` | Cheese Board | Somebody will eat the decorative grape. | cheese `e8b050` `c86a4a`
- `sunset_banquet_box` | Sunset Banquet Box | The export boat waits for this one. | hamper `b84a3a` `f8c840`
- `royal_dowry_chest` | Royal Dowry Chest | Eleven kingdoms have asked for the maker's name. | chest `a01a3a` `f8d840`
- `trophy_mount` | Trophy Mount | It follows you around the room. | mask `8a5a3a` `f0d8a0`
- `felt_slippers` | Felt Slippers | For people who have finished going out. | boots `b06a8a` `f0d8e0`
- `bone_naga_cloak` | Bone Naga Cloak | A naga is a great sea dragon. Nobody asks where you got it. They step back. | garment `4a3a6a` `c8a0f0`
- `navigators_orb` | Navigators Orb | It always knows where the dusk is. | pearl `6ab0f0` `f8e080`
- `bath_set` | Bath Set | For anyone who has been near the durians. | hamper `f0c8d8` `f0d880`

### Fish and sea life (136)

- `tilapia` | Tilapia | Found in rivers and the farm pond, at any hour, any season. | fish `99aabb` `ccddee`
- `climbing_perch` | Climbing Perch | Found in rivers and the farm pond, at any hour, Bloom, Monsoon. | fish `778855` `bbcc99`
- `river_catfish` | River Catfish | Found in rivers and the farm pond, after dark, Monsoon, Harvest. | fish `666677` `9999aa`
- `snakehead` | Snakehead | Found in rivers and the farm pond, at any hour, Sun, Monsoon. | fish `445533` `889977`
- `silver_barb` | Silver Barb | Found in rivers and the farm pond, by day, Bloom, Sun, Harvest. | fish `ccdddd` `eeffff`
- `giant_gourami` | Giant Gourami | Found in rivers and the farm pond, by day, Bloom, Sun. | fish `aa8877` `ddccbb`
- `kissing_gourami` | Kissing Gourami | Found in rivers and the farm pond, by day, Bloom, Harvest. | fish `ffbbaa` `ffdddd`
- `mahseer` | Mahseer | Found in rivers and the farm pond, by day, Harvest. | fish `bb9944` `eedd88`
- `rasbora` | Rasbora | Found in rivers and the farm pond, by day, any season. | fish `ee7755` `ffccbb`
- `glass_catfish` | Glass Catfish | Found in rivers and the farm pond, after dark, Sun. | fish `bbddee` `eeffff`
- `river_prawn` | River Prawn | Found in rivers and the farm pond, after dark, Bloom, Sun, Monsoon. | fish `6688aa` `aaddcc`
- `freshwater_eel` | Freshwater Eel | Found in rivers and the farm pond, after dark, Monsoon. | fish `555544` `998877`
- `archerfish` | Archerfish | Found in rivers and the farm pond, by day, Sun. | fish `cccc99` `333322`
- `clown_loach` | Clown Loach | Found in rivers and the farm pond, at any hour, Monsoon. | fish `ff9933` `222222`
- `zebra_danio` | Zebra Danio | Found in rivers and the farm pond, by day, Bloom. | fish `7788cc` `eeeeff`
- `featherback` | Featherback | Found in rivers and the farm pond, after dark, Harvest. | fish `bbcccc` `666666`
- `tiger_barb` | Tiger Barb | Found in rivers and the farm pond, by day, Sun, Harvest. | fish `eebb44` `333322`
- `rainbow_snakehead` | Rainbow Snakehead | Found in rivers and the farm pond, by day, Monsoon. | fish `4477cc` `ff8855`
- `common_carp` | Common Carp | Found in the mountain lake, at any hour, any season. | fish `bb8855` `ddcc99`
- `koi` | Koi | A koi is a coloured pond carp. Found in the mountain lake, by day, Bloom, Harvest. | fish `ffffff` `ff6633`
- `black_koi` | Black Koi | A koi is a coloured pond carp. Found in the mountain lake, after dark, Harvest. | fish `333344` `aa8855`
- `lake_bass` | Lake Bass | Found in the mountain lake, at any hour, Bloom, Sun, Harvest. | fish `669944` `bbdd88`
- `betta` | Betta | Found in the mountain lake, by day, Bloom, Sun. | fish `dd2255` `4466dd`
- `walking_catfish` | Walking Catfish | Found in the mountain lake, after dark, Monsoon. | fish `555566` `777766`
- `marble_goby` | Marble Goby | Found in the mountain lake, after dark, Sun, Monsoon. | fish `887766` `ccbb99`
- `arowana` | Arowana | An arowana is a long fish with scales like coins. Found in the mountain lake, by day, Harvest. | fish `dddd99` `cc9944`
- `red_arowana` | Red Arowana | An arowana is a long fish with scales like coins. Found in the mountain lake, by day, Sun. | fish `dd4433` `ffbb66`
- `giant_snakehead` | Giant Snakehead | Found in the mountain lake, at any hour, Monsoon. | fish `446655` `ddeebb`
- `moonfish_carp` | Moonfish Carp | Found in the mountain lake, after dark, any season. | fish `bbccee` `ffffff`
- `freshwater_crab` | Freshwater Crab | Found in the mountain lake, at any hour, any season. | fish `aa6633` `dd9966`
- `apple_snail` | Apple Snail | Found in the mountain lake, at any hour, Monsoon. | fish `886644` `ccbb77`
- `highland_trout` | Highland Trout | Found in the mountain lake, by day, Bloom. | fish `99aa88` `ee8877`
- `sardine` | Sardine | Found in the sea off Sundown Beach, at any hour, any season. | fish `7799bb` `ddeeee`
- `anchovy` | Anchovy | Found in the sea off Sundown Beach, at any hour, Bloom, Sun, Monsoon. | fish `aabbcc` `eeffff`
- `mackerel` | Mackerel | Found in the sea off Sundown Beach, by day, Bloom, Sun, Harvest. | fish `447788` `ccddee`
- `red_snapper` | Red Snapper | Found in the sea off Sundown Beach, by day, Sun, Monsoon. | fish `dd5544` `ffbbaa`
- `grouper` | Grouper | Found in the sea off Sundown Beach, at any hour, any season. | fish `887755` `bbaa88`
- `barracuda` | Barracuda | Found in the sea off Sundown Beach, by day, Sun. | fish `8899aa` `ddeeee`
- `mahi_mahi` | Mahi Mahi | Found in the sea off Sundown Beach, by day, Sun, Bloom. | fish `33aa77` `eedd44`
- `yellowfin_tuna` | Yellowfin Tuna | Found in the sea off Sundown Beach, by day, Sun, Harvest. | fish `335577` `ffdd44`
- `bluefin_tuna` | Bluefin Tuna | Found in the sea off Sundown Beach, by day, Harvest. | fish `224466` `bbccdd`
- `squid` | Squid | Found in the sea off Sundown Beach, after dark, Monsoon, Harvest. | fish `ee99bb` `ffccdd`
- `octopus` | Octopus | Found in the sea off Sundown Beach, after dark, Bloom, Sun, Harvest. | fish `bb4455` `ee8899`
- `flying_fish` | Flying Fish | Found in the sea off Sundown Beach, by day, Sun. | fish `5577bb` `cceeff`
- `pomfret` | Pomfret | Found in the sea off Sundown Beach, by day, any season. | fish `ccccdd` `888899`
- `stingray` | Stingray | Found in the sea off Sundown Beach, after dark, Sun, Monsoon. | fish `887755` `aa9977`
- `flower_crab` | Flower Crab | Found in the sea off Sundown Beach, at any hour, any season. | fish `5566aa` `bbccdd`
- `mud_lobster` | Mud Lobster | Found in the sea off Sundown Beach, after dark, Monsoon. | fish `775544` `aa8866`
- `tiger_prawn` | Tiger Prawn | Found in the sea off Sundown Beach, after dark, Bloom, Monsoon, Harvest. | fish `889966` `334433`
- `sea_bream` | Sea Bream | Found in the sea off Sundown Beach, by day, Bloom, Harvest. | fish `dd99aa` `ffcccc`
- `threadfin` | Threadfin | Found in the sea off Sundown Beach, at any hour, Monsoon. | fish `bbbb99` `ffee99`
- `garfish` | Garfish | Found in the sea off Sundown Beach, by day, Sun. | fish `77aacc` `ddffff`
- `milkfish` | Milkfish | Found in the sea off Sundown Beach, at any hour, Bloom, Sun. | fish `bbccdd` `ffffff`
- `sailfish` | Sailfish | Found in the sea off Sundown Beach, by day, Sun. | fish `224488` `99bbdd`
- `hammerhead_pup` | Hammerhead Pup | Found in the sea off Sundown Beach, after dark, Monsoon. | fish `778899` `bbcccc`
- `moon_jelly` | Moon Jelly | Found in the sea off Sundown Beach, after dark, Sun, Harvest. | fish `ccccff` `ffffff`
- `sea_cucumber` | Sea Cucumber | Found in the sea off Sundown Beach, at any hour, any season. | fish `664433` `886644`
- `cuttlefish` | Cuttlefish | Found in the sea off Sundown Beach, after dark, Bloom, Harvest. | fish `aa7766` `ddbbaa`
- `spanish_mackerel` | Spanish Mackerel | Found in the sea off Sundown Beach, by day, Harvest, Bloom. | fish `5588aa` `ccdddd`
- `mudskipper` | Mudskipper | Found in the mangrove, by day, any season. | fish `777766` `5599cc`
- `barramundi` | Barramundi | Found in the mangrove, at any hour, Sun, Monsoon. | fish `99aa99` `ddddcc`
- `mud_crab` | Mud Crab | Found in the mangrove, after dark, any season. | fish `447755` `88aa77`
- `mangrove_jack` | Mangrove Jack | Found in the mangrove, by day, Sun. | fish `aa4433` `cc7766`
- `tarpon` | Tarpon | Found in the mangrove, by day, Bloom, Sun. | fish `aabbcc` `eeffff`
- `scat` | Scat | Found in the mangrove, by day, Bloom, Harvest. | fish `bbaa66` `554433`
- `mono_fish` | Mono Fish | Found in the mangrove, by day, Sun. | fish `ddddee` `ffdd55`
- `green_puffer` | Green Puffer | Found in the mangrove, at any hour, Bloom, Monsoon. | fish `99cc44` `334433`
- `horseshoe_crab` | Horseshoe Crab | Found in the mangrove, after dark, Monsoon. | fish `776644` `998877`
- `fiddler_crab` | Fiddler Crab | Found in the mangrove, by day, any season. | fish `4466aa` `ff7733`
- `saltwater_eel` | Saltwater Eel | Found in the mangrove, after dark, Harvest. | fish `666655` `bbaa99`
- `banded_archer` | Banded Archer | Found in the mangrove, by day, Monsoon. | fish `ddddbb` `444433`
- `oyster` | Oyster | Found in the mangrove, at any hour, any season. | fish `999988` `ccccbb`
- `blood_cockle` | Blood Cockle | Found in the mangrove, at any hour, Sun, Monsoon. | fish `cc9988` `ffddcc`
- `electric_ray` | Electric Ray | Found in the mangrove, after dark, Monsoon. | fish `aa8844` `ffee55`
- `crocodile_gar` | Crocodile Gar | Found in the mangrove, after dark, Harvest. | fish `556644` `889977`
- `cave_tetra` | Cave Tetra | Found in Echo Caves pools, at any hour, any season. | fish `ffbbbb` `ffdddd`
- `blind_cavefish` | Blind Cavefish | Found in Echo Caves pools, at any hour, any season. | fish `eecccc` `ffeeee`
- `crystal_guppy` | Crystal Guppy | Found in Echo Caves pools, at any hour, any season. | fish `88ddff` `ddffff`
- `lanternfish` | Lanternfish | Found in Echo Caves pools, at any hour, any season. | fish `334488` `ffee66`
- `stone_loach` | Stone Loach | Found in Echo Caves pools, at any hour, any season. | fish `777777` `aaaaaa`
- `bone_pike` | Bone Pike | Found in Echo Caves pools, at any hour, any season. | fish `ddccbb` `ffffff`
- `shadow_eel` | Shadow Eel | Found in Echo Caves pools, at any hour, any season. | fish `332244` `7744aa`
- `glowshrimp` | Glowshrimp | Found in Echo Caves pools, at any hour, any season. | fish `66eecc` `ccffff`
- `geode_crab` | Geode Crab | Found in Echo Caves pools, at any hour, any season. | fish `996699` `ee88ff`
- `echo_ray` | Echo Ray | Found in Echo Caves pools, at any hour, any season. | fish `4455aa` `99aaff`
- `temple_koi` | Temple Koi | A koi is a coloured pond carp. Found in Sunken Temple pools, at any hour, any season. | fish `ffdd55` `ee5533`
- `jade_perch` | Jade Perch | Found in Sunken Temple pools, at any hour, any season. | fish `44aa77` `99eebb`
- `idol_puffer` | Idol Puffer | Found in Sunken Temple pools, at any hour, any season. | fish `ddaa44` `885544`
- `serpent_eel` | Serpent Eel | Found in Sunken Temple pools, at any hour, any season. | fish `338855` `eecc44`
- `mosaic_angelfish` | Mosaic Angelfish | Found in Sunken Temple pools, at any hour, any season. | fish `33bbcc` `ff8844`
- `priest_jelly` | Priest Jelly | Found in Sunken Temple pools, at any hour, any season. | fish `ffddff` `cc66ee`
- `drowned_king_crab` | Drowned King Crab | Found in Sunken Temple pools, at any hour, any season. | fish `994466` `ffcc55`
- `moss_ray` | Moss Ray | Found in Sunken Temple pools, at any hour, any season. | fish `557744` `aacc66`
- `ember_goby` | Ember Goby | Found in Mount Ember lava pools, at any hour, any season. | fish `ee5522` `ffbb33`
- `magma_eel` | Magma Eel | Found in Mount Ember lava pools, at any hour, any season. | fish `cc3311` `ffdd33`
- `obsidian_bass` | Obsidian Bass | Found in Mount Ember lava pools, at any hour, any season. | fish `222233` `ee5533`
- `ash_flounder` | Ash Flounder | Found in Mount Ember lava pools, at any hour, any season. | fish `998888` `ccbbbb`
- `cinder_crab` | Cinder Crab | Found in Mount Ember lava pools, at any hour, any season. | fish `551122` `ff7722`
- `phoenix_betta` | Phoenix Betta | Found in Mount Ember lava pools, at any hour, any season. | fish `ff6611` `ffee55`
- `lava_lantern` | Lava Lantern | Found in Mount Ember lava pools, at any hour, any season. | fish `440011` `ffff77`
- `clownfish` | Clownfish | Found in Coral Isle reef, by day, any season. | fish `ff7722` `ffffff`
- `blue_tang` | Blue Tang | Found in Coral Isle reef, by day, any season. | fish `2244cc` `ffdd33`
- `parrotfish` | Parrotfish | Found in Coral Isle reef, by day, Bloom, Sun, Harvest. | fish `33bbbb` `ff77aa`
- `moorish_idol` | Moorish Idol | Found in Coral Isle reef, by day, Sun, Monsoon. | fish `ffee88` `222222`
- `lionfish` | Lionfish | Found in Coral Isle reef, after dark, Monsoon, Harvest. | fish `bb4433` `ffeedd`
- `seahorse` | Seahorse | Found in Coral Isle reef, by day, any season. | fish `ffbb55` `cc7733`
- `leafy_seadragon` | Leafy Seadragon | Found in Coral Isle reef, by day, Harvest. | fish `88bb44` `eedd66`
- `mandarin_fish` | Mandarin Fish | Found in Coral Isle reef, after dark, Monsoon. | fish `2266cc` `ff7733`
- `butterflyfish` | Butterflyfish | Found in Coral Isle reef, by day, Bloom, Sun. | fish `ffdd44` `333333`
- `porcupinefish` | Porcupinefish | Found in Coral Isle reef, at any hour, any season. | fish `ccbb88` `776655`
- `napoleon_wrasse` | Napoleon Wrasse | Found in Coral Isle reef, by day, Sun. | fish `338899` `66ccbb`
- `blue_ringed_octopus` | Blue Ringed Octopus | Found in Coral Isle reef, after dark, Monsoon. | fish `ddcc77` `2266dd`
- `giant_clam` | Giant Clam | Found in Coral Isle reef, at any hour, any season. | fish `5566bb` `99ccee`
- `spiny_lobster` | Spiny Lobster | Found in Coral Isle reef, after dark, Bloom, Harvest. | fish `cc5544` `ffaa77`
- `reef_shark` | Reef Shark | Found in Coral Isle reef, at any hour, Sun, Harvest. | fish `8899aa` `ddeeee`
- `manta_ray` | Manta Ray | Found in Coral Isle reef, by day, Bloom. | fish `223355` `ccddee`
- `sea_turtle_friend` | Sea Turtle Friend | Found in Coral Isle reef, by day, any season. | fish `55aa66` `99cc88`
- `oarfish` | Oarfish | Found in the deep water of Mist Isle, after dark, Monsoon. | fish `ccddee` `ee4455`
- `coelacanth` | Coelacanth | Found in the deep water of Mist Isle, after dark, any season. | fish `334477` `99aacc`
- `dumbo_octopus` | Dumbo Octopus | Found in the deep water of Mist Isle, at any hour, any season. | fish `ffbb77` `ffeedd`
- `anglerfish` | Anglerfish | Found in the deep water of Mist Isle, after dark, any season. | fish `443333` `77ffee`
- `ghost_shark` | Ghost Shark | Found in the deep water of Mist Isle, after dark, Harvest. | fish `bbccdd` `eeffff`
- `vampire_squid` | Vampire Squid | Found in the deep water of Mist Isle, after dark, Monsoon. | fish `771133` `ff6666`
- `barreleye` | Barreleye | Found in the deep water of Mist Isle, at any hour, any season. | fish `446655` `99ff99`
- `goblin_fish` | Goblin Fish | Found in the deep water of Mist Isle, after dark, Sun. | fish `cc8899` `ffccdd`
- `mist_marlin` | Mist Marlin | Found in the deep water of Mist Isle, by day, Sun, Harvest. | fish `7788aa` `eeffff`
- `glass_jelly` | Glass Jelly | Found in the deep water of Mist Isle, after dark, any season. | fish `aaffff` `ffffff`
- `old_man_tide` | Old Man Tide | The grandfather of every fish off Sundown pier. | fish `446688` `ffffff`
- `naga_fingerling` | Naga Fingerling | A naga is a great sea dragon. Elder Henry saw it once, in 1974. | fish `22aa88` `ffdd44`
- `mirror_carp` | Mirror Carp | You can see tomorrow's weather in its scales. | fish `ddffff` `ffffff`
- `mangrove_phantom` | Mangrove Phantom | A shadow that pulls back. | fish `553377` `bb88ff`
- `the_echo_king` | The Echo King | Rules the still pools below floor fifty. | fish `331155` `ff88dd`
- `lotus_leviathan` | Lotus Leviathan | The last guest of the drowned court. | fish `339966` `ffbbdd`
- `sunscale` | Sunscale | It swims in fire because water is boring. | fish `ffaa22` `ffffff`
- `queen_of_the_reef` | Queen of the Reef | Every coral leans when she passes. | fish `ff66bb` `ffee88`
- `tidemother` | Tidemother | The sea remembers her name. So will you. | fish `114455` `99ffff`

### Bugs (50)

- `common_grass_butterfly` | Common Grass Butterfly | Seen around your farm, by day. | bug `ffee77` `ffffff`
- `common_mormon` | Common Mormon | Seen around your farm, by day. | bug `222244` `ee5555`
- `rajah_brooke_birdwing` | Rajah Brooke Birdwing | Seen around Greenveil Jungle, by day. | bug `112211` `33dd66`
- `blue_morpho` | Blue Morpho | Seen around Greenveil Jungle, by day. | bug `2277ee` `113355`
- `glasswing` | Glasswing | Seen around Greenveil Jungle, by day. | bug `ccddee` `aa7766`
- `tailed_jay` | Tailed Jay | Seen around Greenveil Jungle, by day. | bug `22bb66` `222222`
- `leaf_butterfly` | Leaf Butterfly | Seen around Greenveil Jungle, by day. | bug `885533` `bb8844`
- `paper_kite` | Paper Kite | Seen around Sundown Beach, by day. | bug `ffffff` `333333`
- `atlas_moth` | Atlas Moth | Seen around Greenveil Jungle, after dark. | bug `bb5522` `ffcc77`
- `luna_moth` | Luna Moth | Seen around your farm, after dark. | bug `bbff99` `ffdd99`
- `hawk_moth` | Hawk Moth | Seen around Banana Creek, after dark. | bug `887766` `ee8877`
- `lantern_bug` | Lantern Bug | Seen around Greenveil Jungle, after dark. | bug `33aa88` `ffdd44`
- `firefly` | Firefly | Seen around the Mangrove, after dark. | bug `333322` `ccff55`
- `rhinoceros_beetle` | Rhinoceros Beetle | Seen around your farm, after dark. | bug `332211` `664433`
- `atlas_beetle` | Atlas Beetle | Seen around Greenveil Jungle, after dark. | bug `223322` `557755`
- `rainbow_stag` | Rainbow Stag | Seen around Greenveil Jungle, after dark. | bug `22aa88` `cc44dd`
- `jewel_beetle` | Jewel Beetle | Seen around Highridge, by day. | bug `11bb77` `ee6644`
- `ladybird` | Ladybird | Seen around your farm, by day. | bug `ee3322` `222222`
- `tortoise_beetle` | Tortoise Beetle | Seen around your farm, by day. | bug `ffcc44` `ffffee`
- `scarab` | Scarab | Seen around Ember Isle, by day. | bug `556688` `aaddff`
- `violin_beetle` | Violin Beetle | Seen around Greenveil Jungle, after dark. | bug `774433` `aa8866`
- `longhorn_beetle` | Longhorn Beetle | Seen around Highridge, after dark. | bug `aa6633` `ffdd88`
- `red_dragonfly` | Red Dragonfly | Seen around the Mangrove, by day. | bug `ee3333` `ffcccc`
- `blue_dasher` | Blue Dasher | Seen around your farm, by day. | bug `4488dd` `ccddff`
- `emerald_damselfly` | Emerald Damselfly | Seen around Greenveil Jungle, by day. | bug `22cc88` `ddffee`
- `golden_darner` | Golden Darner | Seen around Highridge, by day. | bug `eebb33` `ffffcc`
- `orchid_mantis` | Orchid Mantis | Seen around Greenveil Jungle, by day. | bug `ffbbdd` `ffffff`
- `green_mantis` | Green Mantis | Seen around your farm, by day. | bug `66bb44` `99ee66`
- `dead_leaf_mantis` | Dead Leaf Mantis | Seen around Greenveil Jungle, by day. | bug `885533` `bb7755`
- `stick_insect` | Stick Insect | Seen around Greenveil Jungle, after dark. | bug `778855` `556644`
- `giant_katydid` | Giant Katydid | Seen around Greenveil Jungle, after dark. | bug `55aa44` `88dd66`
- `field_cricket` | Field Cricket | Seen around your farm, after dark. | bug `443322` `665544`
- `singing_cicada` | Singing Cicada | Seen around Banana Creek, by day. | bug `667744` `ddffee`
- `weaver_ant` | Weaver Ant | Seen around Greenveil Jungle, by day. | bug `bb5522` `dd8855`
- `fire_ant` | Fire Ant | Seen around Ember Isle, by day. | bug `dd3311` `ff7733`
- `honeybee` | Honeybee | Seen around Banana Creek, by day. | bug `ffbb33` `443322`
- `carpenter_bee` | Carpenter Bee | Seen around Highridge, by day. | bug `334477` `8899bb`
- `orchid_bee` | Orchid Bee | Seen around Coral Isle, by day. | bug `22bb88` `55ddee`
- `hermit_crab` | Hermit Crab | Seen around Sundown Beach, day or night. | bug `dd8866` `ffccaa`
- `ghost_crab` | Ghost Crab | Seen around Sundown Beach, after dark. | bug `eeeedd` `ccccbb`
- `coconut_crab` | Coconut Crab | Seen around Coral Isle, after dark. | bug `4466aa` `9977cc`
- `banana_spider` | Banana Spider | Seen around Greenveil Jungle, day or night. | bug `ffcc33` `222222`
- `peacock_spider` | Peacock Spider | Seen around Highridge, by day. | bug `3355cc` `ff5533`
- `giant_snail` | Giant Snail | Seen around your farm, day or night. | bug `996644` `ddcc99`
- `tree_snail` | Tree Snail | Seen around Greenveil Jungle, by day. | bug `ffee88` `ff8866`
- `centipede` | Centipede | Seen around Highridge, after dark. | bug `aa4422` `ffbb44`
- `lava_moth` | Lava Moth | Seen around Ember Isle, after dark. | bug `ff5522` `ffdd33`
- `coral_glider` | Coral Glider | Seen around Coral Isle, by day. | bug `ff77aa` `ffddcc`
- `mist_wisp_moth` | Mist Wisp Moth | Seen around Mist Isle, after dark. | bug `bbddff` `ffffff`
- `spirit_butterfly` | Spirit Butterfly | Seen around Mist Isle, by day. | bug `cc99ff` `ffffff`

### Wild finds (50)

- `wild_pegaga` | Wild Pegaga | Pegaga is pennywort, a round healing leaf. Penny-sized leaves for a bitter, healthy salad. | leaf `55bb44` `88dd66`
- `wild_ginger_flower` | Wild Ginger Flower | Bright cone hiding at ankle height. | torch `ff6677` `dd3355`
- `straw_mushroom` | Straw Mushroom | Pops up overnight after rain. | mushroom `aa8877` `ddccbb`
- `oyster_mushroom` | Oyster Mushroom | Grows in shelves on fallen trunks. | mushroom `ccccbb` `eeeedd`
- `ghost_fungus` | Ghost Fungus | Glows a soft green once the lanterns are out. | mushroom `bbffdd` `eeffee`
- `termite_mushroom` | Termite Mushroom | Farmed underground by very small farmers. | mushroom `ccbb99` `887766`
- `wood_ear` | Wood Ear | Rubbery, crunchy and oddly good in soup. | mushroom `554433` `776655`
- `red_cap` | Red Cap | Pretty. Do not eat this one raw. | mushroom `dd3333` `ffffff`
- `wild_honeycomb` | Wild Honeycomb | The bees have been informed. | honeycomb `ffbb33` `cc7722`
- `rattan_cane` | Rattan Cane | Rattan is a climbing palm, used like rope. Bends into chairs, baskets and cradles. | stalk `bb8855` `886644`
- `jungle_vine` | Jungle Vine | Strong enough to swing on. Usually. | vine `44aa33` `66bb55`
- `pitcher_plant` | Pitcher Plant | Half flower, half lunchbox. | pitcher `77bb44` `bb3355`
- `bamboo_fungus` | Bamboo Fungus | Wears a white lace skirt. | mushroom `ffffdd` `ccbb88`
- `agarwood_chip` | Agarwood Chip | Burns with a scent worth more than gold. | bark `443322` `775544`
- `damar_resin` | Damar Resin | Damar is a clear tree gum. Tree amber that once sealed every boat. | goo `eebb55` `ffdd99`
- `wild_raspberry` | Wild Raspberry | Scratches included at no extra cost. | berry `dd3355` `33aa33`
- `highland_blueberry` | Highland Blueberry | Tiny, tart and stains your teeth. | berry `4466bb` `33aa33`
- `mountain_sage` | Mountain Sage | Rubbed on aching knees all over the village. | leaf `88aa99` `bbccbb`
- `edelweiss` | Edelweiss | A promise that never wilts. | daisy `eeeeee` `dddd88`
- `pine_resin` | Pine Resin | Sticky fingers for the rest of the day. | goo `dd8833` `ffcc66`
- `wild_tea_flower` | Wild Tea Flower | White petals above the clouds. | daisy `ffffee` `ffcc33`
- `mangrove_apple` | Mangrove Apple | Sour fruit monkeys fight over. | round `77aa55` `bb5533`
- `sea_purslane` | Sea Purslane | Salty, juicy leaves growing right in the sand. | leaf `66bb66` `cc7766`
- `nipah_fruit` | Nipah Fruit | Nipah is a palm that grows in salt water. The palm heart of the swamp. | coconut `774433` `aa7755`
- `mangrove_honey` | Mangrove Honey | Dark, salty and nearly impossible to reach. | honeycomb `aa5522` `ee9944`
- `swamp_lily` | Swamp Lily | Opens only when the tide is slack. | lotus `ffffff` `ffcc66`
- `driftwood` | Driftwood | Smoothed by a journey nobody recorded. | bark `ccbb99` `aa9977`
- `sea_grapes` | Sea Grapes | Little green pearls that pop. | grape `55bb66` `88dd99`
- `nori_weed` | Nori Weed | Dry it, roast it, wrap things in it. | vine `224433` `447755`
- `beach_morning_glory` | Beach Morning Glory | Holds the dunes together with its roots. | hibiscus `aa55dd` `ffddff`
- `sunset_coral` | Sunset Coral | A broken branch washed in by the storm. | coral `ff7755` `ffbbaa`
- `blue_coral` | Blue Coral | Still faintly humming with the reef. | coral `4477dd` `99ccff`
- `brain_coral` | Brain Coral | It is not thinking about you. | round `ccbb77` `997755`
- `sea_sponge` | Sea Sponge | Not the talking kind. | coral `eecc55` `cc9933`
- `sulfur_bloom` | Sulfur Bloom | Yellow frost around a steaming vent. | crystal `eeee44` `bbbb22`
- `fire_lily` | Fire Lily | Germinates only after an eruption. | orchid `ff5511` `ffdd44`
- `ash_truffle` | Ash Truffle | Dug from warm soil by a curious nose. | round `443333` `776655`
- `mist_fern` | Mist Fern | Every frond drips though it never rains. | curl `88ccbb` `ddffff`
- `spirit_lotus` | Spirit Lotus | Closes politely when you speak too loudly. | lotus `bbddff` `ffffff`
- `cloudberry` | Cloudberry | Lighter than the bowl you put it in. | berry `ffddbb` `ffffff`
- `cowrie_shell` | Cowrie Shell | Once spent as money, still spent on children. | shell `ddbbaa` `886644`
- `conch_shell` | Conch Shell | Hold it to your ear, then answer politely. | conch `ffccbb` `dd8877`
- `scallop_shell` | Scallop Shell | A small pink fan. | scallop `ff99aa` `ffddcc`
- `nautilus_shell` | Nautilus Shell | Perfect maths, no homework. | spiral `ffeedd` `bb6633`
- `sand_dollar` | Sand Dollar | Accepted by no bank. | disc `eeddcc` `ccbbaa`
- `cone_shell` | Cone Shell | Pick up from the wide end. Really. | conch `aa6644` `ffeedd`
- `tritons_trumpet` | Tritons Trumpet | Loud enough to call a boat home. | conch `cc8855` `ffddbb`
- `abalone_shell` | Abalone Shell | Rough outside, rainbow inside. | scallop `55aa99` `cc88dd`
- `starfish` | Starfish | Put the live ones back. | starfish `ff7744` `ffbb77`
- `turtle_scute` | Turtle Scute | Naturally shed. Carries good luck. | scaly `667755` `99bb88`

### Materials (61)

- `wood` | Wood | Chopped from any tree. | log `aa6633` `cc9955`
- `hardwood` | Hardwood | Dense heartwood from old jungle trees. | log `774433` `aa6644`
- `stone` | Stone | Broken from any rock. | rock `999988` `bbbbaa`
- `plant_fiber` | Plant Fiber | Cut from weeds and tall grass. | vine `77bb44` `99dd66`
- `clay` | Clay | Turned up while digging. | goo `cc9977` `ddbbaa`
- `coal` | Coal | Black, dusty, essential. | rock `333344` `555566`
- `copper_ore` | Copper Ore | Echo Caves, floors 1 and below. | ore `cc7733` `999988`
- `iron_ore` | Iron Ore | Echo Caves, floor 20 and below. | ore `bbbbcc` `888877`
- `gold_ore` | Gold Ore | Echo Caves, floor 45 and below. | ore `ffcc33` `888877`
- `cobalt_ore` | Cobalt Ore | Echo Caves floor 75, Sunken Temple. | ore `4466dd` `777788`
- `orichalcum_ore` | Orichalcum Ore | Sunken Temple floor 30, Mount Ember. | ore `ee5588` `776666`
- `starmetal_ore` | Starmetal Ore | Mount Ember floor 50 and below. | ore `aaeeff` `555577`
- `copper_bar` | Copper Bar | Smelted from copper ore. | bar `dd8844` `ffbb77`
- `iron_bar` | Iron Bar | Smelted from iron ore. | bar `ccccdd` `ffffff`
- `gold_bar` | Gold Bar | Smelted from gold ore. | bar `ffcc44` `ffffaa`
- `cobalt_bar` | Cobalt Bar | Smelted from cobalt ore. | bar `5577ee` `99bbff`
- `orichalcum_bar` | Orichalcum Bar | Smelted from orichalcum ore. | bar `ee66aa` `ffbbdd`
- `starmetal_bar` | Starmetal Bar | Smelted from starmetal ore. | bar `bbffff` `ffffff`
- `tin_ore` | Tin Ore | Soft, pale and useful in good company. Upper Echo Caves. | ore `cfd3da` `888899`
- `silver_ore` | Silver Ore | It rings when you tap it. Echo Caves below floor 30, and the temple. | ore `eeeeff` `9999aa`
- `plank` | Plank | Straight, dry and ready to become something. | plank `c98a54` `e8b878`
- `hardwood_beam` | Hardwood Beam | It will hold up a roof for a hundred years. | beam `8a5230` `c98a54`
- `paper` | Paper | For letters, lanterns and recipes nobody follows. | paper `f8f0d8` `ccbbaa`
- `glass_sand` | Glass Sand | The beach, but useful. | sack `f4e8c0` `d8c890`
- `shell_powder` | Shell Powder | Polishes, whitens and thickens. | sack `fff4ec` `f0c8b8`
- `tin_bar` | Tin Bar | Quiet, but bronze would be nothing without it. | bar `d8dce4` `9999aa`
- `silver_bar` | Silver Bar | For fine tools, fine rings and werewolves. | bar `f0f4ff` `aaaabb`
- `rattan_weave` | Rattan Weave | Rattan is a climbing palm, used like rope. Light, springy and slightly squeaky. | cloth `d8b070` `a87a40`
- `bamboo_board` | Bamboo Board | Stronger than it has any right to be. | plank `b8c468` `8a9a4a`
- `cement_mix` | Cement Mix | Cities are mostly this and stubbornness. | sack `b0b0b0` `888888`
- `coral_grit` | Coral Grit | Gentle enough for soap, tough enough for steel. | sack `f8a090` `f0d8c8`
- `brick` | Brick | The original building block. | brick `c8623a` `e8946a`
- `glass_pane` | Glass Pane | Handle with care and dry hands. | pane `a8e0ec` `e8fcff`
- `coloured_glass` | Coloured Glass | Sunset, caught flat. | pane `d878c8` `fce0ff`
- `bronze_bar` | Bronze Bar | Two soft metals that made each other strong. | bar `d8843a` `a85a2a`
- `steel_bar` | Steel Bar | Iron that has been through something. | bar `b8c4d4` `6a7a90`
- `rose_gold_bar` | Rose Gold Bar | Sentimental, and priced accordingly. | bar `f0a890` `c86a5a`
- `moonsilver_bar` | Moonsilver Bar | Cold to the touch even beside the fire. | bar `c8d8ff` `8a9ae8`
- `naga_steel_bar` | Naga Steel Bar | A naga is a great sea dragon. The pattern on it moves when you are not looking. | bar `3ab890` `f0c040`
- `skymetal_bar` | Skymetal Bar | Weighs a little less than nothing should. | bar `b8f0ff` `a070f0`
- `animal_mash` | Animal Mash | Ground coarse, with something green in it. Animals eat it like it is a festival. Tips into the feed store: 1 day for one animal. | sack `c8a860` `8a7a40`
- `bug_meal` | Bug Meal | Animals adore it. Do not read the label aloud. Tips into the feed store: 2 days for one animal. | sack `8a6a3a` `c8a060`
- `gem_grit` | Gem Grit | For polishing better gems than this one was. | sack `d0c8f8` `ffffff`
- `silk_thread` | Silk Thread | One cocoon, almost a kilometre. | spool `fff4e0` `e8c890`
- `wool_felt` | Wool Felt | Hats, slippers and very patient puppets. | cloth `c8b8a8` `8a7a70`
- `mosaic_tile` | Mosaic Tile | A floor that remembers the beach. | brick `5ac0c0` `fce0a8`
- `ochre_glaze` | Ochre Glaze | Rock, ground until it remembers being fire. | jar `c86a3a` `f8b060`
- `thread_spool` | Thread Spool | A whole wardrobe, unmade. | spool `f8f0e0` `aa8866`
- `spider_cord` | Spider Cord | Thin as a hair, holds an ox. | spool `d8d8f0` `6a5a8a`
- `gear` | Gear | Round, toothy and obedient. | gear `c8ccd8` `555566`
- `copper_wire` | Copper Wire | The nerves of everything that hums. | spool `e8843a` `996633`
- `steel_frame` | Steel Frame | The bones of a tall idea. | beam `a8b4c8` `666677`
- `circuit` | Circuit | Small city, no traffic. | circuit `2a8a5a` `f8d060`
- `engine` | Engine | Feed it, oil it, never name it. You will name it. | engine `c8503a` `777788`
- `golem_motor` | Golem Motor | It hums when it thinks nobody is there. | engine `5a8ad8` `c8f0ff`
- `sky_engine` | Sky Engine | It would quite like to leave the ground. | engine `a070f0` `bbffff`
- `storm_cell` | Storm Cell | A little weather, caught and corked. Strange machines run on it. | stormcell `99ffff` `4466cc`
- `fuel_drum` | Fuel Drum | Boats drink it, drills drink it, and builders who work through the night drink it too. In a manner of speaking. | drumcan `c83a2a` `f4c84a`
- `plastic_pellets` | Plastic Pellets | Pipes, cable, and the windows of diving hoods. Made to last, so make only what should. | pellets `8ad0e0` `fff4dc`
- `asphalt` | Asphalt | Black, hot and patient. Nothing wild pushes up through it. | tarpot `3a3a44` `6a6a78`
- `paraffin_wax` | Paraffin Wax | It keeps air out and flavour in, and a floor shining for years. | waxblock `fff4dc` `e8c890`

### Gems (44)

- `river_quartz` | River Quartz | Clear as the stream it rolled down. | crystal `eeeeff` `ccccdd`
- `beach_glass` | Beach Glass | Once a bottle. The sea took the sharpness out. | gem1 `99ddcc` `ccffee`
- `amber_drop` | Amber Drop | There is a gnat inside. It looks annoyed. | gem3 `ffaa33` `ffdd77`
- `moss_agate` | Moss Agate | A tiny forest that never needs watering. | gem3 `66aa66` `bbdd99`
- `tiger_eye` | Tiger Eye | Tilt it and it blinks. | gem3 `bb7722` `ffcc55`
- `carnelian` | Carnelian | The orange of a good sambal. | gem2 `ee6633` `ffaa77`
- `rose_quartz` | Rose Quartz | Given in pairs, or not at all. | crystal `ffaacc` `ffddee`
- `citrine` | Citrine | Holds a little afternoon. | gem1 `ffdd33` `ffffaa`
- `amethyst` | Amethyst | Purple all through. The caves grow it like fruit. | crystal `9955dd` `ddbbff`
- `smoky_quartz` | Smoky Quartz | Look through it and everything is evening. | crystal `887766` `ccbbaa`
- `turquoise` | Turquoise | Sailors sewed it into their hems for luck. | gem3 `33bbbb` `99eedd`
- `malachite` | Malachite | Its rings look like a tree that dreamed of the sea. | gem3 `22aa66` `77dd99`
- `moonstone` | Moonstone | Cold on one side, always. | gem3 `ccddff` `ffffff`
- `garnet` | Garnet | A pomegranate seed that got serious. | gem2 `aa2244` `ee5577`
- `peridot` | Peridot | Volcanoes spit these out by accident. | gem1 `99cc33` `ddff88`
- `topaz` | Topaz | Warms your palm before you notice. | gem2 `ffbb44` `ffeeaa`
- `aquamarine` | Aquamarine | Drop it in the shallows and you will not find it again. | gem1 `66ccff` `ccffff`
- `lapis_lazuli` | Lapis Lazuli | Old painters traded houses for this blue. | gem3 `2244bb` `ffdd55`
- `jade` | Jade | Rings softly when you tap it. Fakes only click. | gem3 `33bb77` `99eebb`
- `imperial_jade` | Imperial Jade | The palace counted these every night. | gem2 `11aa55` `77ffaa`
- `spinel` | Spinel | Spent centuries being mistaken for a ruby. | gem2 `ee3366` `ff99bb`
- `zircon` | Zircon | Older than the island. Older than most things. | gem1 `cceeee` `ffffff`
- `tourmaline` | Tourmaline | Pink at one end, green at the other, like a melon. | gem2 `33cc88` `ff66aa`
- `black_opal` | Black Opal | A thunderstorm the size of a thumbnail. | gem3 `332244` `55ccdd`
- `fire_opal` | Fire Opal | Never set it down near paper. Just in case. | gem3 `ff6622` `ffee55`
- `sapphire` | Sapphire | The deep water, holding still. | gem2 `2255dd` `88bbff`
- `emerald` | Emerald | Nearly always cracked. The cracks are called its garden. | gem2 `11aa44` `66ff88`
- `ruby` | Ruby | Glows in the last light before dark. | gem2 `dd1133` `ff7788`
- `diamond` | Diamond | Only coal that was very patient. | gem1 `ddeeff` `ffffff`
- `alexandrite` | Alexandrite | Green by day, red by lamplight. It keeps two secrets. | gem2 `55aa88` `bb55cc`
- `blue_garnet` | Blue Garnet | Everybody says garnets are red. This one was not told. | gem2 `3377aa` `66ccdd`
- `tanzanite` | Tanzanite | From one hill in the whole world, and now this one. | gem2 `5533cc` `aa99ff`
- `sunstone` | Sunstone | Navigators found the sun with it, through cloud. | gem3 `ff9933` `ffdd99`
- `obsidian_shard` | Obsidian Shard | Sharper than Mei Lin's best knife. She has checked. | crystal `221133` `665588`
- `volcanic_glass` | Volcanic Glass | Cooled too fast to become a stone. | crystal `443322` `cc6633`
- `pink_diamond` | Pink Diamond | Nobody knows what makes them blush. | gem1 `ff99cc` `ffeeff`
- `red_beryl` | Red Beryl | For every one of these there are a hundred thousand diamonds. | gem2 `cc2255` `ff88aa`
- `dragon_tear` | Dragon Tear | Still warm. Somebody was very sad, very long ago. | gem1 `ee4422` `ffdd66`
- `star_of_senja` | Star of Sundown | Six rays, one for each hour the sunset seems to last. | gem2 `ffdd66` `ffffff`
- `prismatic_pearl` | Prismatic Pearl | Every colour, taking turns. | pearl `ffddff` `ddffff`
- `white_pearl` | White Pearl | An oyster's answer to a small problem. | pearl `ffffff` `ddddee`
- `black_pearl` | Black Pearl | From oysters that keep to themselves. | pearl `333344` `8888aa`
- `golden_pearl` | Golden Pearl | The lagoon makes perhaps three a year. | pearl `ffdd77` `ffffcc`
- `naga_eye` | Naga Eye | A naga is a great sea dragon. Put it on a shelf and it faces the door by morning. | gem3 `22bb55` `ffee44`

### Old things (66)

- `cracked_kendi` | Cracked Kendi | A spouted water jar. The spout still pours. | vase `bb6644` `996644`
- `kampung_marble` | Kampung Marble | Kampung means village. Champion of a game nobody finished. | pearl `55aacc` `ffffff`
- `rusty_parang_head` | Rusty Parang Head | A parang is a long jungle knife. Your grandfather's initials are scratched on it. | blade `aa6633` `776655`
- `clay_toy_buffalo` | Clay Toy Buffalo | One horn missing, much loved. | animal `bb7744` `996644`
- `old_seed_jar` | Old Seed Jar | Sealed with wax for a farmer not yet born. | vase `887755` `aa9977`
- `tin_animal_money` | Tin Animal Money | Coins shaped like small stubborn crocodiles. | coin `aaaabb` `888899`
- `trade_bead_string` | Trade Bead String | Glass from very far away. | beads `4466cc` `ee5544`
- `brass_betel_box` | Brass Betel Box | Hinged lid, still smells of lime. | box `ddaa44` `bb7733`
- `colonial_stamp` | Colonial Stamp | Postage due, one hundred years late. | paper `cc6655` `ffeedd`
- `shadow_puppet` | Shadow Puppet | The hero of a very long night. | puppet `553322` `ddaa55`
- `celadon_bowl` | Celadon Bowl | Sea green and thin as a petal. | bowlart `88bb99` `bbddcc`
- `shipwreck_coin` | Shipwreck Coin | Stamped with a king nobody recognises. | coin `ddaa44` `997755`
- `blue_china_shard` | Blue China Shard | A tiny painted boat sails along the edge. | shard `4466bb` `eeeeee`
- `ship_bell` | Ship Bell | Rings on its own before a storm. | bell `cc9933` `aa7722`
- `brass_sextant` | Brass Sextant | Still knows where it is. | compass `ddaa55` `aa7733`
- `barnacled_bottle` | Barnacled Bottle | The message has long since dissolved. | bottle `448866` `bbbbaa`
- `anchor_charm` | Anchor Charm | Wards off drifting. | anchor `888899` `bbbbbb`
- `captains_spyglass` | Captains Spyglass | The captain's name has been filed off. | spyglass `bb7733` `ffcc66`
- `megalodon_tooth` | Megalodon Tooth | Longer than your hand. Swim anyway. | tooth `aaaa99` `666655`
- `stone_adze` | Stone Adze | Polished by a thousand patient strokes. | blade `778888` `aaaa99`
- `forest_mask` | Forest Mask | Worn to ask the trees for permission. | mask `885533` `dd5544`
- `bark_cloth_scroll` | Bark Cloth Scroll | A map of rivers that have since moved. | scroll `bb9955` `885533`
- `bone_flute` | Bone Flute | Four notes. Birds answer the third. | flute `eeddcc` `aa9988`
- `blowpipe_dart_case` | Blowpipe Dart Case | Empty, thankfully. | flute `996644` `ccbb77`
- `hornbill_carving` | Hornbill Carving | The messenger between here and above. | idol `ffbb44` `442222`
- `tiger_claw_pendant` | Tiger Claw Pendant | The tiger is not mentioned in the story. | claw `ddcc99` `aa6633`
- `stone_tortoise` | Stone Tortoise | Points in a different direction each visit. | animal `888877` `666655`
- `trilobite_fossil` | Trilobite Fossil | It curled up one afternoon and never uncurled. | fossil `887766` `ccbbaa`
- `fern_fossil` | Fern Fossil | A leaf older than flowers. | fossil `778866` `bbccaa`
- `amber_mosquito` | Amber Mosquito | Please do not build a theme park. | gem3 `ee8822` `442211`
- `dinosaur_footprint` | Dinosaur Footprint | Heading west, in a hurry. | fossil `998877` `665544`
- `miners_lamp` | Miners Lamp | The flame is out, the story is not. | lamp `cc9944` `ffee77`
- `petrified_wood` | Petrified Wood | Tree that decided to be a stone. | log `aa7766` `ddccbb`
- `bronze_drum` | Bronze Drum | Frogs on the rim call the rain. | drum `aa7733` `dd9955`
- `canoe_prow` | Canoe Prow | A carved bird that led forty paddlers. | idol `774433` `cc9955`
- `crocodile_skull` | Crocodile Skull | Smiling, as they do. | skull `ddccbb` `aa9988`
- `salt_pot` | Salt Pot | Crusted white inside. | vase `ccccbb` `aa9988`
- `fishers_net_weight` | Fishers Net Weight | Someone carved a smiley fish on it. | disc `888877` `666655`
- `iron_kris_blade` | Iron Kris Blade | A kris is a dagger with a wavy blade. Thirteen waves in the steel. | kris `666677` `9999aa`
- `coral_idol` | Coral Idol | It faces the horizon no matter how you put it down. | idol `ff8877` `ffccbb`
- `mermaid_comb` | Mermaid Comb | Pearl teeth, one long blue hair. | comb `aaddcc` `ffffff`
- `ancient_diving_helmet` | Ancient Diving Helmet | Someone walked down there and back. | helm `bb8833` `77bbcc`
- `whale_song_stone` | Whale Song Stone | Hums if you hold it underwater. | tablet `557799` `99bbdd`
- `lava_rock_face` | Lava Rock Face | Frowns on weekdays. | mask `443333` `ee6633`
- `fire_priest_bell` | Fire Priest Bell | Warm all night long. | bell `aa4422` `ffbb44`
- `charred_tablet` | Charred Tablet | Half a recipe, half a warning. | tablet `443333` `aa6655`
- `phoenix_plume` | Phoenix Plume | It has been falling for years. | feather `ff6622` `ffdd44`
- `mist_compass` | Mist Compass | Points to whatever you lost. | compass `bbccdd` `ffffff`
- `moon_dial` | Moon Dial | Tells the time of dreams. | disc `ccddee` `8899bb`
- `crown_of_first_tide` | Crown of First Tide | The first queen of Sundown wore the sea. | crown `ffdd55` `66ddee`
- `cave_painting_slab` | Cave Painting Slab | Hands, fish, and one very proud dog. | tablet `bb8855` `663322`
- `echo_bell` | Echo Bell | Rings a second after you strike it. | bell `778899` `bbccdd`
- `miners_journal` | Miners Journal | The last page says: it is singing again. | book `775533` `ddccaa`
- `crystal_skull` | Crystal Skull | Definitely real. Do not check. | skull `cceeff` `ffffff`
- `giants_finger_bone` | Giants Finger Bone | Only one finger was found. So far. | bone `eeddcc` `bbaa99`
- `drowned_crown` | Drowned Crown | Barnacles where the jewels were. | crown `ddaa55` `448866`
- `temple_lion` | Temple Lion | One of a pair. The other blinked. | animal `ddaa44` `aa7722`
- `jade_tablet` | Jade Tablet | A love letter, according to Nora. | tablet `33aa77` `88ddbb`
- `golden_lotus` | Golden Lotus | Offered once every hundred years. | lotus `ffdd44` `ffaa22`
- `bronze_mirror` | Bronze Mirror | Shows the room, but emptier. | disc `bb8844` `eeddbb`
- `stone_naga_head` | Stone Naga Head | A naga is a great sea dragon. The missing head of the river statue. | idol `558866` `99bb88`
- `royal_seal` | Royal Seal | Whatever it approved is long underwater. | box `cc3333` `ffdd55`
- `obsidian_mirror` | Obsidian Mirror | Shows your face, slightly later. | disc `221133` `7755aa`
- `dragon_egg_fossil` | Dragon Egg Fossil | Do not sit on it. Do not keep it warm. | egg `996644` `ee6633`
- `heart_of_gunung_api` | Heart of Mount Ember | Still beating. | gem3 `ff3311` `ffee55`
- `ember_kris` | Ember Kris | A kris is a dagger with a wavy blade. Forged in one breath of the mountain. | kris `ee6622` `ffdd44`

### Monster drops (30)

- `slime_jelly` | Slime Jelly | Wobbles for an hour after you put it down. | goo `66dd66` `bbffbb`
- `bat_wing` | Bat Wing | Thin as umbrella silk, and almost as waterproof. | wing `554477` `8877aa`
- `crab_claw_tip` | Crab Claw Tip | Still pinches a bit. Hold it by the other end. | claw `ee6644` `ffaa88`
- `cave_moss` | Cave Moss | Drinks from the air and never lets go of it. | leaf `44aa55` `77dd77`
- `spore_dust` | Spore Dust | Do not sneeze. Do not make anyone else sneeze. | dust `cc99dd` `eeddee`
- `bone_shard` | Bone Shard | Ground up, it is the best thing a field can eat. | bone `eeddcc` `ccbbaa`
- `spider_silk` | Spider Silk | Stronger than wire, and far harder to put away. | thread `eeeeff` `ccccdd`
- `snake_fang` | Snake Fang | Hollow, curved, and best kept in a tin. | tooth `ffffff` `cccc99`
- `ghost_wisp` | Ghost Wisp | Weighs a little less than an empty hand. | wisp `bbddff` `ffffff`
- `golem_core` | Golem Core | A stone heart that hums when it is near machinery. | gem3 `999988` `ffcc44`
- `lizard_scale` | Lizard Scale | Overlaps neatly, like roof tiles. | scaly `55bb77` `99eeaa`
- `shadow_ink` | Shadow Ink | Writes darker than black. Keep the lid on. | goo `221133` `7744aa`
- `temple_bandage` | Temple Bandage | Three hundred years old and still has not come loose. | thread `ddccbb` `aa9988`
- `cursed_coin` | Cursed Coin | Always lands on its edge. | coin `44aa77` `ffdd44`
- `frog_croak_sac` | Frog Croak Sac | Squeeze it for a very short song. | goo `99cc44` `ddff88`
- `jelly_tentacle` | Jelly Tentacle | Carries a spark long after the jellyfish is gone. | thread `ee88dd` `ffccff`
- `imp_horn` | Imp Horn | Tiny. The imp insisted it was bigger. | claw `aa2244` `ff7766`
- `fire_essence` | Fire Essence | A flame that forgot to need wood. | flame `ff7722` `ffee55`
- `ash_feather` | Ash Feather | Falls upward if you let go near a fire. | feather `776666` `ccaa99`
- `magma_glob` | Magma Glob | Soft in the middle. Do not check. | goo `ee4422` `ffcc33`
- `toyol_sock` | Toyol Sock | A toyol is a small, thieving spirit. Just the one. It is always just the one. | sock `77aa77` `ffffff`
- `mimic_splinter` | Mimic Splinter | Looks like wood. Tastes, apparently, like wood. | bark `aa6633` `ffcc55`
- `king_crab_crown` | King Crab Crown | It grew this. It was very proud of it. | crown `ee6633` `ffdd55`
- `stone_guardian_eye` | Stone Guardian Eye | It watched one door for nine hundred years. | gem3 `55bbee` `ffffff`
- `bone_naga_spine` | Bone Naga Spine | A naga is a great sea dragon. Each link is carved with a name. | bone `cceecc` `ffffff`
- `echo_queen_veil` | Echo Queen Veil | Whisper near it and it answers a moment later. | thread `aa77ee` `ffddff`
- `priest_kings_staff` | Priest Kings Staff | The top turns, but nobody has found out what it opens. | flute `33aa77` `ffdd44`
- `leviathan_scale` | Leviathan Scale | Big enough to eat dinner from. | scaly `22aa99` `aaddff`
- `molten_heart` | Molten Heart | Beats about once a day. | flame `ff4411` `ffff88`
- `naga_gold_horn` | Naga Gold Horn | A naga is a great sea dragon. Shed, not taken. The naga let you have it. | claw `ffdd44` `ffffff`

### Animal goods (11)

- `egg` | Egg | White, warm and slightly surprised. | egg `ffeedd` `eeddcc`
- `brown_egg` | Brown Egg | Same hen, different mood. | egg `cc9966` `aa7744`
- `duck_egg` | Duck Egg | From your ducks. | egg `bbdddd` `99bbbb`
- `quail_egg` | Quail Egg | From your quails. | egg `ccbbaa` `776655`
- `peacock_feather` | Peacock Feather | From your peafowls. | feather `22aa77` `3366cc`
- `goat_milk` | Goat Milk | From your goats. | milk `ffffff` `bbccdd`
- `buffalo_milk` | Buffalo Milk | From your buffalos. | milk `ffffff` `aa8866`
- `cow_milk` | Cow Milk | From your cows. | milk `ffffff` `ee99bb`
- `wool_bundle` | Wool Bundle | From your sheeps. | cotton `eeeedd` `ccbbaa`
- `silk_cocoon` | Silk Cocoon | From your silkworms. | egg `ffffee` `ddccbb`
- `rabbit_charm_foot` | Rabbit Charm Foot | From your rabbits. | sock `ffeedd` `ccbbaa`

### Rubbish (5)

- `broken_flipflop` | Broken Flipflop | The left one. The right one is in another ocean. | sock `55aadd` `337788`
- `soggy_newspaper` | Soggy Newspaper | The headline is about rain. | paper `bbbbaa` `888877`
- `tin_can` | Tin Can | Labelled peaches. Contains a small crab, who has left. | can `9999aa` `cc5555`
- `plastic_bottle` | Plastic Bottle | It will outlive the lighthouse unless you recycle it. | bottle `bbddee` `ddeeff`
- `tangled_net` | Tangled Net | A good net, once. Free whatever is in it first. | thread `448866` `77aa99`

### Dishes (135)

- `steamed_rice` | Steamed Rice | Plain white rice, soft and hot. Everything else on the island is built on it. | dish bowl `ffffff` `eeeeee`
- `fried_egg` | Fried Egg | One egg, crisp at the edges, still runny in the middle. | dish plate `ffffff` `ffcc33`
- `grilled_fish` | Grilled Fish | A whole fish over charcoal with a squeeze of lime. | dish plate `aa7755` `77aa33`
- `garden_salad` | Garden Salad | Whatever was ready this morning, washed and torn into a bowl. | dish bowl `66bb44` `ee5544`
- `fruit_rojak` | Fruit Rojak | Mixed fruit salad under a sweet peanut sauce. | dish bowl `cc6633` `88cc44`
- `coconut_rice` | Coconut Rice | Rice cooked slowly in coconut milk until it smells like a holiday. | dish bowl `ffffee` `33aa33`
- `kangkung_belacan` | Kangkung Belacan | Water spinach, fried fast and hot with shrimp paste. | dish plate `33aa44` `dd4422`
- `ulam_platter` | Ulam Platter | A plate of raw wild herbs and leaves, for dipping. | dish plate `55bb44` `99dd66`
- `roasted_corn` | Roasted Corn | Corn turned over the coals until it pops at you. | dish skewer `ffdd44` `aa6633`
- `banana_fritters` | Banana Fritters | Ripe banana in crackling batter. Best at four o'clock. | dish plate `dd9933` `ffcc66`
- `sweet_potato_balls` | Sweet Potato Balls | Chewy little fried balls, hollow inside and gone too soon. | dish plate `ee8833` `cc6622`
- `cassava_cake` | Cassava Cake | A dense golden cake made from grated cassava and coconut. | dish cake `ddcc66` `aa8844`
- `tomato_omelette` | Tomato Omelette | Eggs folded over sweet cooked tomato. A quick, honest breakfast. | dish plate `ffcc44` `ee4433`
- `garlic_greens` | Garlic Greens | Greens and a great deal of garlic. Nobody will mind. | dish plate `44aa44` `eeffdd`
- `okra_sambal` | Okra Sambal | Okra fried in sambal, a hot chili paste. | dish plate `66aa44` `cc3322`
- `eggplant_sambal` | Eggplant Sambal | Soft eggplant buried under sambal, a hot chili paste. | dish plate `773399` `cc3322`
- `pickle_relish` | Pickle Relish | Chopped pickles, sharp enough to wake up any plate. | dish bowl `ff9933` `66aa44`
- `papaya_salad` | Papaya Salad | Shredded papaya, pounded with lime and chili. | dish bowl `ff9955` `77bb44`
- `pumpkin_porridge` | Pumpkin Porridge | Smooth, sweet and orange. For rainy mornings. | dish bowl `ee9933` `ffee99`
- `mung_bean_porridge` | Mung Bean Porridge | Sweet green bean soup, eaten hot or cold. | dish bowl `77aa33` `ccbb88`
- `taro_pudding` | Taro Pudding | Purple, silky and just sweet enough. | dish cake `aa88bb` `ffffff`
- `ondeh_ondeh` | Ondeh Ondeh | Green rice balls rolled in coconut. The palm sugar inside bursts when you bite. | dish plate `44aa44` `ffffff`
- `pandan_cake` | Pandan Cake | A tall, soft, green sponge cake that tastes of pandan leaf. | dish cake `66cc55` `99ee77`
- `kaya_toast` | Kaya Toast | Toast, spread thick with coconut egg jam. | dish plate `cc8844` `bbcc44`
- `teh_tarik` | Teh Tarik | Milk tea, poured from high up until it is covered in foam. The name means pulled tea. | dish glass `bb7733` `ffeedd`
- `kampung_coffee` | Kampung Coffee | Strong, dark village coffee with sugar at the bottom. | dish glass `332211` `886644`
- `iced_coffee` | Iced Coffee | Coffee, milk and more ice than seems right. | dish glass `776644` `ddccbb`
- `bandung_rose` | Bandung Rose | Red flower syrup in cold milk. Very pink. | dish glass `ff99bb` `ffffff`
- `roselle_tea` | Roselle Tea | Red, sour and cooling. Made from roselle flowers. | dish glass `bb2244` `ee5566`
- `blue_pea_tea` | Blue Pea Tea | Blue tea from butterfly pea flowers. Add lime and it turns purple. | dish glass `4466dd` `aa55ee`
- `ginger_tea` | Ginger Tea | Hot ginger that goes all the way down to your boots. | dish glass `cc9944` `ffcc77`
- `lemongrass_cooler` | Lemongrass Cooler | Lemongrass, lime and ice. It tastes like shade. | dish glass `ccdd88` `eeffcc`
- `mint_lime_soda` | Mint Lime Soda | Fizzy, green and very cold. | dish glass `88dd99` `ddffdd`
- `avocado_shake` | Avocado Shake | Thick enough to stand a spoon in, with chocolate down the glass. | dish glass `88aa55` `553322`
- `mango_lassi` | Mango Lassi | Mango and yoghurt, blended smooth. | dish glass `ffcc44` `ffffdd`
- `coconut_water` | Coconut Water | Straight from the shell, a little sweet and a little salty. | dish glass `eeffff` `885533`
- `dragon_smoothie` | Dragon Smoothie | Dragon fruit in a glass, brighter than any paint. | dish glass `ee3377` `ffbbdd`
- `sugarcane_juice` | Sugarcane Juice | Pressed cane over ice, with a squeeze of calamansi. | dish glass `ccdd77` `eeffaa`
- `hot_chocolate` | Hot Chocolate | Island cacao, melted slowly. For high places and bad days. | dish glass `774433` `ffffff`
- `nasi_lemak` | Nasi Lemak | Coconut rice with small crisp fish, peanuts and an egg, wrapped in a leaf. | dish leafwrap `ffffff` `dd3322`
- `nasi_goreng` | Nasi Goreng | Fried rice, dark and smoky, with an egg on top. | dish plate `cc8844` `ffcc44`
- `nasi_kerabu` | Nasi Kerabu | Rice turned blue by flowers, with fish and torch ginger. | dish plate `5599dd` `ff8866`
- `nasi_ulam` | Nasi Ulam | Rice tossed with a garden of finely cut herbs. | dish bowl `aadd77` `ffffff`
- `yellow_rice` | Yellow Rice | Turmeric rice, made for birthdays and good news. | dish plate `ffcc33` `ee9922`
- `black_rice_pudding` | Black Rice Pudding | Sticky black rice with a white swirl of coconut cream. | dish bowl `332244` `ffffff`
- `lontong` | Lontong | Soft rice cakes, steamed in banana leaf, in a coconut gravy. | dish leafwrap `eeffdd` `66aa44`
- `ketupat` | Ketupat | Rice boiled in a small woven leaf box. Every feast has a bunch hanging up. | dish leafwrap `aaee66` `ffffff`
- `claypot_rice` | Claypot Rice | Rice cooked in a clay pot. Fight somebody for the crisp bottom. | dish bowl `aa6644` `44aa44`
- `mushroom_risotto` | Mushroom Risotto | Slow, creamy rice with every mushroom you could find. | dish plate `ddccbb` `887766`
- `laksa` | Laksa | Noodles in a rich coconut soup with fish and shrimp paste. Wear a dark shirt. | dish soup `ee7733` `ffdd99`
- `asam_laksa` | Asam Laksa | Noodles in a sour tamarind and mackerel soup, with mint. | dish soup `bb5533` `77bb44`
- `curry_noodles` | Curry Noodles | Yellow noodles and tofu in a deep, warm curry. | dish soup `ee9922` `ffcc66`
- `fried_noodles` | Fried Noodles | Tossed in a very hot pan by somebody in a hurry. | dish plate `cc8844` `88cc55`
- `char_kway_teow` | Char Kway Teow | Flat rice noodles, fried in smoke and soy sauce. | dish plate `775533` `cc8855`
- `pad_thai` | Pad Thai | Thai fried noodles with prawns, tamarind and peanuts. | dish plate `ee9955` `ffcc88`
- `pho` | Pho | Vietnamese noodle soup. The broth takes all night. | dish soup `cc9966` `55aa44`
- `mee_rebus` | Mee Rebus | Yellow noodles and egg under a thick, sweet potato gravy. | dish soup `bb6622` `ffcc44`
- `satay` | Satay | Grilled skewers with peanut sauce. Nobody stops at ten. | dish skewer `bb6633` `ee9955`
- `tofu_satay` | Tofu Satay | Grilled tofu skewers with peanut sauce. | dish skewer `eecc88` `bb6633`
- `gado_gado` | Gado Gado | Long beans, tofu and tempeh under warm peanut sauce. | dish plate `bb8844` `66bb44`
- `pecel_greens` | Pecel Greens | Water spinach and mung beans with a peanut dressing. | dish plate `55aa44` `bb8844`
- `tempeh_crisps` | Tempeh Crisps | Thin slices of fermented soybean cake, fried until they snap. | dish plate `ccaa66` `aa7744`
- `tofu_puffs` | Tofu Puffs | Golden, hollow and always ready to soak up a sauce. | dish plate `ffcc77` `cc9944`
- `popiah` | Popiah | A fresh, soft spring roll, stuffed with sweet cooked vegetables. | dish roll `ffeedd` `ff9944`
- `spring_rolls` | Spring Rolls | Thin, crackling rolls. The noise is half the fun. | dish roll `ee9955` `cc7733`
- `curry_puffs` | Curry Puffs | A small fried pie with curried sweet potato inside. | dish plate `dd9944` `bb7733`
- `murtabak` | Murtabak | A folded pancake, stuffed with egg and onion, crisp on both sides. | dish plate `cc9944` `ffcc66`
- `roti_canai` | Roti Canai | Flaky flatbread, thrown in the air before it is fried. | dish plate `eecc88` `bb8844`
- `rendang_jackfruit` | Rendang Jackfruit | Jackfruit cooked in coconut and spice until it is dark, dry and tender. | dish plate `773322` `aa5533`
- `tempoyak_curry` | Tempoyak Curry | A creamy yellow curry made with fermented durian. Open a window. | dish soup `eecc44` `bb8833`
- `green_curry` | Green Curry | Thai coconut curry, green from herbs and hotter than it looks. | dish soup `99cc66` `ddffbb`
- `fish_head_curry` | Fish Head Curry | A whole fish head in sour, spicy curry. The cheek is the prize. | dish soup `dd6622` `ffbb55`
- `tom_yum` | Tom Yum | Hot and sour Thai soup. It clears your head by force. | dish soup `ee6644` `ffcc88`
- `tom_kha` | Tom Kha | Gentle Thai coconut soup with galangal. | dish soup `ffeedd` `aa8877`
- `bitter_gourd_soup` | Bitter Gourd Soup | Bitter, clean and good for you, as everybody will tell you. | dish soup `88bb55` `ffee99`
- `lotus_root_soup` | Lotus Root Soup | A quiet, clear soup, full of little wheels. | dish soup `cc8866` `eeddcc`
- `bamboo_shoot_curry` | Bamboo Shoot Curry | Crunchy young bamboo in a golden curry. | dish soup `eecc55` `bb8833`
- `seaweed_soup` | Seaweed Soup | Light, salty and green. The sea in a small bowl. | dish soup `337744` `ffffff`
- `fish_ball_soup` | Fish Ball Soup | Bouncy fish balls in clear broth with coriander. They do actually bounce. | dish soup `eeeedd` `77bb55`
- `crab_bisque` | Crab Bisque | Smooth crab soup, rich with coconut milk. Dangerously easy to finish. | dish soup `ee8855` `ffdd99`
- `chili_crab` | Chili Crab | Crab in a sticky, sweet and spicy sauce. Bring bread and no pride. | dish plate `dd4422` `ff8855`
- `black_pepper_crab` | Black Pepper Crab | Crab in cracked black pepper. Your lips will know about it. | dish plate `553322` `aa7744`
- `butter_prawns` | Butter Prawns | Fried prawns in a creamy sauce, yellow with curry powder. | dish plate `ffbb55` `ffee88`
- `sambal_prawns` | Sambal Prawns | Prawns cooked in sambal, a hot chili paste. | dish plate `ee4433` `ffaa66`
- `grilled_squid` | Grilled Squid | Smoky squid on a stick, with salt and calamansi. | dish skewer `eeccdd` `aa7755`
- `banana_leaf_fish` | Banana Leaf Fish | Spiced fish, grilled inside a banana leaf. | dish leafwrap `cc6622` `55aa33`
- `steamed_pomfret` | Steamed Pomfret | A flat silver fish, steamed with ginger and soy. | dish plate `ddddee` `ffcc66`
- `sweet_sour_fish` | Sweet Sour Fish | Crisp fish in a bright red, sweet and sour sauce. | dish plate `ee6633` `ffcc44`
- `salted_fish_crisps` | Salted Fish Crisps | Little salted sardines, fried until they shatter. | dish plate `ccaa77` `887766`
- `oyster_omelette` | Oyster Omelette | A lacy omelette, crisp outside and full of oysters. | dish plate `eecc66` `aaaa99`
- `seafood_platter` | Seafood Platter | The whole harbour on one plate. | dish plate `ee5533` `ffcc66`
- `sushi_boat` | Sushi Boat | Raw fish and rice, served on a small wooden boat. | dish plate `ee5555` `ffffff`
- `poke_bowl` | Poke Bowl | Cubes of raw fish over rice, the Hawaiian way. | dish bowl `ff7766` `77bb55`
- `fish_amok` | Fish Amok | Cambodian fish curry, steamed until it sets like custard. | dish leafwrap `eecc66` `55aa33`
- `volcano_curry` | Volcano Curry | The spoon came back shorter. Eat it on a dare. | dish soup `ff4411` `ffcc33`
- `cendol` | Cendol | Shaved ice with green rice jelly, coconut milk and palm sugar. | dish bowl `66cc55` `ffffff`
- `ais_kacang` | Ais Kacang | A mountain of shaved ice with red syrup, sweet corn and beans. | dish bowl `ff99bb` `aaddff`
- `mango_sticky_rice` | Mango Sticky Rice | Ripe mango, warm sticky rice and coconut cream. | dish plate `ffcc44` `ffffff`
- `bubur_cha_cha` | Bubur Cha Cha | Warm coconut milk with cubes of sweet potato and taro. | dish bowl `cc99dd` `ff9944`
- `durian_crepe` | Durian Crepe | Durian and cream, folded into a thin pancake. It hides nothing. | dish roll `ffee88` `ffdd55`
- `pineapple_tarts` | Pineapple Tarts | Crumbly bites topped with sticky pineapple jam. | dish plate `ffcc44` `cc8833`
- `coconut_candy` | Coconut Candy | Pink and white squares of sugared coconut. | dish plate `ffbbcc` `ffffff`
- `peanut_brittle` | Peanut Brittle | Peanuts in hard caramel. Mind your teeth. | dish plate `cc8844` `aa6622`
- `layer_cake` | Layer Cake | Baked one thin layer at a time. Peel it, or bite it. Choose a side. | dish cake `cc8844` `ffcc88`
- `purple_yam_cake` | Purple Yam Cake | Soft, violet and gently nutty. | dish cake `9966bb` `ddbbee`
- `durian_cheesecake` | Durian Cheesecake | Two loud flavours that somehow get along. | dish cake `ffee88` `cc9944`
- `passion_pavlova` | Passion Pavlova | Crisp meringue and sharp passion fruit. | dish cake `ffffff` `ffcc44`
- `fruit_sago` | Fruit Sago | Cold mango and honeydew in coconut milk, with tiny clear pearls. | dish bowl `ffee99` `99dd88`
- `lychee_jelly` | Lychee Jelly | Wobbly, clear and flowery. | dish bowl `ffdddd` `ff99aa`
- `honey_tea_eggs` | Honey Tea Eggs | Eggs steeped in tea until their shells leave a marble pattern. | dish bowl `885533` `cc9955`
- `vanilla_custard` | Vanilla Custard | Pale, smooth and speckled with real vanilla. | dish bowl `ffee99` `443322`
- `saffron_lotus_feast` | Saffron Lotus Feast | Gold and pink, and served without talking. | dish plate `ffbbdd` `ffdd55`
- `explorers_ration` | Explorers Ration | Dry, heavy and still good next month. | dish bag `bb8844` `ffcc44`
- `miners_stew` | Miners Stew | Thick enough to stay in the bowl when the cave shakes. | dish soup `885533` `ff9944`
- `farmers_lunchbox` | Farmers Lunchbox | Rice, greens and something fried, packed before sunrise. | dish leafwrap `ffffff` `66bb44`
- `hunters_jerky` | Hunters Jerky | Chewy, smoky strips for a long day on foot. | dish plate `774422` `aa6633`
- `lucky_dumplings` | Lucky Dumplings | One in every batch has a coin in it. Chew carefully. | dish plate `ffeedd` `ccbbaa`
- `guardian_broth` | Guardian Broth | A bone-coloured broth that makes you stand up straighter. | dish soup `77bb77` `ddffff`
- `tidecaller_stew` | Tidecaller Stew | Stir it one way and the tide seems to notice. | dish soup `55aabb` `ddffee`
- `rainbow_feast` | Rainbow Feast | Seven colours on seven little plates. | dish plate `ff77aa` `55ccdd`
- `feast_of_senja` | Feast of Sundown | Everything the island does best, on one long table. | dish plate `ffcc55` `ee5533`
- `cheese_toast` | Cheese Toast | Toast, cheese, fire. Some things need no help. | dish plate `f0c050` `cc8844`
- `roti_with_dhal` | Roti with Dhal | Flaky flatbread to tear up and dip in lentil curry. | dish plate `f0c070` `cc8833`
- `sambal_bread_bowl` | Sambal Bread Bowl | A round loaf filled with sambal, a hot chili paste. Eat the bowl. | dish bowl `d8964a` `dd4422`
- `mushroom_cream_soup` | Mushroom Cream Soup | Brown, thick and quiet. It asks for bread. | dish soup `e8d8c0` `aa8877`
- `aged_cheese_laksa` | Aged Cheese Laksa | Coconut noodle soup with old cheese. It should not work. | dish soup `f0a040` `ffee88`
- `black_vinegar_pork_style_tofu` | Black Vinegar Pork Style Tofu | Tofu in dark, sweet vinegar, cooked the way that meat would be. | dish plate `4a2a1a` `ee88cc`
- `potato_butter_mash` | Potato Butter Mash | Mashed potato that is honestly half butter. | dish bowl `f0d890` `ffffff`
- `blueberry_roti` | Blueberry Roti | Flaky flatbread, folded around hill blueberries. | dish plate `5a5ac8` `f0c070`
- `artichoke_fritters` | Artichoke Fritters | Hard to peel, easy to eat. | dish plate `8aa860` `e8c870`
- `truffle_noodles` | Truffle Noodles | Plain noodles, and one very expensive smell. | dish bowl `f0e0b0` `8a7a5a`
- `wasabi_sashimi` | Wasabi Sashimi | Raw fish and real wasabi. It goes up your nose, not down. | dish plate `f08a7a` `8ab868`
- `saffron_rice` | Saffron Rice | Golden rice for guests that you want to impress. | dish bowl `f0b030` `cc3333`
- `reaper_hot_wings` | Reaper Hot Wings | Made with the hottest chili there is. There is milk on the side for a reason. | dish plate `d83a1a` `ffaa44`
- `island_high_tea` | Island High Tea | Three small plates, one large pot and nowhere to be. | dish plate `a86a4a` `ffccee`

### Tools and machines (77)

- `hoe_0` | Old Hoe | Tills soil and digs up buried things. | tool hoe `aa8877` `aa6633`
- `hoe_1` | Copper Hoe | Tills soil and digs up buried things. Level 1: hold to cover more tiles. | tool hoe `dd8844` `aa6633`
- `hoe_2` | Iron Hoe | Tills soil and digs up buried things. Level 2: hold to cover more tiles. | tool hoe `ccccdd` `886644`
- `hoe_3` | Gold Hoe | Tills soil and digs up buried things. Level 3: hold to cover more tiles. | tool hoe `ffcc44` `775533`
- `hoe_4` | Cobalt Hoe | Tills soil and digs up buried things. Level 4: hold to cover more tiles. | tool hoe `5577ee` `554433`
- `hoe_5` | Orichalcum Hoe | Tills soil and digs up buried things. Level 5: hold to cover more tiles. | tool hoe `ee66aa` `443333`
- `hoe_6` | Starmetal Hoe | Tills soil and digs up buried things. Level 6: hold to cover more tiles. | tool hoe `bbffff` `444466`
- `hoe_7` | Rotary Tiller | Tills soil and digs up buried things. Ploughs a whole field at once. | tool hoe `f0a020` `4a4a55`
- `hoe_8` | Tractor Plough | Tills soil and digs up buried things. Ploughs a whole field at once. | tool hoe `ffc21a` `3a3a48`
- `hoe_9` | Field Titan | Tills soil and digs up buried things. Ploughs a whole field at once. | tool hoe `e0483a` `2a2a3a`
- `hoe_10` | Dewa Hoe of First Soil | Dewa means god. Tills soil and digs up buried things. Ploughs a whole field at once. | tool hoe `ffe26a` `7a4ad0`
- `can_0` | Old Watering Can | Waters crops. Refill at any water. | tool can `aa8877` `aa6633`
- `can_1` | Copper Watering Can | Waters crops. Refill at any water. Level 1: hold to cover more tiles. | tool can `dd8844` `aa6633`
- `can_2` | Iron Watering Can | Waters crops. Refill at any water. Level 2: hold to cover more tiles. | tool can `ccccdd` `886644`
- `can_3` | Gold Watering Can | Waters crops. Refill at any water. Level 3: hold to cover more tiles. | tool can `ffcc44` `775533`
- `can_4` | Cobalt Watering Can | Waters crops. Refill at any water. Level 4: hold to cover more tiles. | tool can `5577ee` `554433`
- `can_5` | Orichalcum Watering Can | Waters crops. Refill at any water. Level 5: hold to cover more tiles. | tool can `ee66aa` `443333`
- `can_6` | Starmetal Watering Can | Waters crops. Refill at any water. Level 6: hold to cover more tiles. | tool can `bbffff` `444466`
- `can_7` | Pressure Pump | Waters crops. Refill at any water. Waters a whole field at once. | tool can `f0a020` `4a4a55`
- `can_8` | Rain Truck | Waters crops. Refill at any water. Waters a whole field at once. | tool can `ffc21a` `3a3a48`
- `can_9` | Monsoon Titan | Waters crops. Refill at any water. Waters a whole field at once. | tool can `e0483a` `2a2a3a`
- `can_10` | Dewa Can of Endless Rain | Dewa means god. Waters crops. Refill at any water. Waters a whole field at once. | tool can `ffe26a` `7a4ad0`
- `axe_0` | Old Axe | Fells trees and splits stumps. | tool axe `aa8877` `aa6633`
- `axe_1` | Copper Axe | Fells trees and splits stumps. Level 1: stronger and less tiring. | tool axe `dd8844` `aa6633`
- `axe_2` | Iron Axe | Fells trees and splits stumps. Level 2: stronger and less tiring. | tool axe `ccccdd` `886644`
- `axe_3` | Gold Axe | Fells trees and splits stumps. Level 3: stronger and less tiring. | tool axe `ffcc44` `775533`
- `axe_4` | Cobalt Axe | Fells trees and splits stumps. Level 4: stronger and less tiring. | tool axe `5577ee` `554433`
- `axe_5` | Orichalcum Axe | Fells trees and splits stumps. Level 5: stronger and less tiring. | tool axe `ee66aa` `443333`
- `axe_6` | Starmetal Axe | Fells trees and splits stumps. Level 6: stronger and less tiring. | tool axe `bbffff` `444466`
- `axe_7` | Chainsaw | Fells trees and splits stumps. Fells everything in a wide path. | tool axe `f0a020` `4a4a55`
- `axe_8` | Timber Bulldozer | Fells trees and splits stumps. Fells everything in a wide path. | tool axe `ffc21a` `3a3a48`
- `axe_9` | Forest Titan | Fells trees and splits stumps. Fells everything in a wide path. | tool axe `e0483a` `2a2a3a`
- `axe_10` | Dewa Axe of Ten Thousand Trees | Dewa means god. Fells trees and splits stumps. Fells everything in a wide path. | tool axe `ffe26a` `7a4ad0`
- `pick_0` | Old Pickaxe | Breaks rocks and ore. | tool pick `aa8877` `aa6633`
- `pick_1` | Copper Pickaxe | Breaks rocks and ore. Level 1: stronger and less tiring. | tool pick `dd8844` `aa6633`
- `pick_2` | Iron Pickaxe | Breaks rocks and ore. Level 2: stronger and less tiring. | tool pick `ccccdd` `886644`
- `pick_3` | Gold Pickaxe | Breaks rocks and ore. Level 3: stronger and less tiring. | tool pick `ffcc44` `775533`
- `pick_4` | Cobalt Pickaxe | Breaks rocks and ore. Level 4: stronger and less tiring. | tool pick `5577ee` `554433`
- `pick_5` | Orichalcum Pickaxe | Breaks rocks and ore. Level 5: stronger and less tiring. | tool pick `ee66aa` `443333`
- `pick_6` | Starmetal Pickaxe | Breaks rocks and ore. Level 6: stronger and less tiring. | tool pick `bbffff` `444466`
- `pick_7` | Jackhammer | Breaks rocks and ore. Breaks every rock in a wide path. | tool pick `f0a020` `4a4a55`
- `pick_8` | Rock Excavator | Breaks rocks and ore. Breaks every rock in a wide path. | tool pick `ffc21a` `3a3a48`
- `pick_9` | Mountain Titan | Breaks rocks and ore. Breaks every rock in a wide path. | tool pick `e0483a` `2a2a3a`
- `pick_10` | Dewa Pick of Open Mountains | Dewa means god. Breaks rocks and ore. Breaks every rock in a wide path. | tool pick `ffe26a` `7a4ad0`
- `sickle_0` | Old Sickle | Clears weeds and grass at no energy cost. | tool sickle `aa8877` `aa6633`
- `sickle_1` | Copper Sickle | Clears weeds and grass at no energy cost. Level 1: hold to cover more tiles. | tool sickle `dd8844` `aa6633`
- `sickle_2` | Iron Sickle | Clears weeds and grass at no energy cost. Level 2: hold to cover more tiles. | tool sickle `ccccdd` `886644`
- `sickle_3` | Gold Sickle | Clears weeds and grass at no energy cost. Level 3: hold to cover more tiles. | tool sickle `ffcc44` `775533`
- `sickle_4` | Cobalt Sickle | Clears weeds and grass at no energy cost. Level 4: hold to cover more tiles. | tool sickle `5577ee` `554433`
- `sickle_5` | Orichalcum Sickle | Clears weeds and grass at no energy cost. Level 5: hold to cover more tiles. | tool sickle `ee66aa` `443333`
- `sickle_6` | Starmetal Sickle | Clears weeds and grass at no energy cost. Level 6: hold to cover more tiles. | tool sickle `bbffff` `444466`
- `sickle_7` | Brushcutter | Clears weeds and grass at no energy cost. Harvests and clears a wide path. | tool sickle `f0a020` `4a4a55`
- `sickle_8` | Combine Harvester | Clears weeds and grass at no energy cost. Harvests and clears a wide path. | tool sickle `ffc21a` `3a3a48`
- `sickle_9` | Harvest Titan | Clears weeds and grass at no energy cost. Harvests and clears a wide path. | tool sickle `e0483a` `2a2a3a`
- `sickle_10` | Dewa Sickle of Gold Fields | Dewa means god. Clears weeds and grass at no energy cost. Harvests and clears a wide path. | tool sickle `ffe26a` `7a4ad0`
- `rod_0` | Old Fishing Rod | Cast into any water and hold on. | tool rod `aa8877` `aa6633`
- `rod_1` | Copper Fishing Rod | Cast into any water and hold on. Level 1: stronger and less tiring. | tool rod `dd8844` `aa6633`
- `rod_2` | Iron Fishing Rod | Cast into any water and hold on. Level 2: stronger and less tiring. | tool rod `ccccdd` `886644`
- `rod_3` | Gold Fishing Rod | Cast into any water and hold on. Level 3: stronger and less tiring. | tool rod `ffcc44` `775533`
- `rod_4` | Cobalt Fishing Rod | Cast into any water and hold on. Level 4: stronger and less tiring. | tool rod `5577ee` `554433`
- `rod_5` | Orichalcum Fishing Rod | Cast into any water and hold on. Level 5: stronger and less tiring. | tool rod `ee66aa` `443333`
- `rod_6` | Starmetal Fishing Rod | Cast into any water and hold on. Level 6: stronger and less tiring. | tool rod `bbffff` `444466`
- `rod_7` | Power Reel | Cast into any water and hold on. Bites come fast and nothing slips off. | tool rod `f0a020` `4a4a55`
- `rod_8` | Trawler Winch | Cast into any water and hold on. Bites come fast and nothing slips off. | tool rod `ffc21a` `3a3a48`
- `rod_9` | Tide Titan | Cast into any water and hold on. Bites come fast and nothing slips off. | tool rod `e0483a` `2a2a3a`
- `rod_10` | Dewa Rod of All Waters | Dewa means god. Cast into any water and hold on. Bites come fast and nothing slips off. | tool rod `ffe26a` `7a4ad0`
- `net_0` | Old Bug Net | Catches butterflies, beetles and crabs. | tool net `aa8877` `aa6633`
- `net_1` | Copper Bug Net | Catches butterflies, beetles and crabs. Level 1: stronger and less tiring. | tool net `dd8844` `aa6633`
- `net_2` | Iron Bug Net | Catches butterflies, beetles and crabs. Level 2: stronger and less tiring. | tool net `ccccdd` `886644`
- `net_3` | Gold Bug Net | Catches butterflies, beetles and crabs. Level 3: stronger and less tiring. | tool net `ffcc44` `775533`
- `net_4` | Cobalt Bug Net | Catches butterflies, beetles and crabs. Level 4: stronger and less tiring. | tool net `5577ee` `554433`
- `net_5` | Orichalcum Bug Net | Catches butterflies, beetles and crabs. Level 5: stronger and less tiring. | tool net `ee66aa` `443333`
- `net_6` | Starmetal Bug Net | Catches butterflies, beetles and crabs. Level 6: stronger and less tiring. | tool net `bbffff` `444466`
- `net_7` | Vacuum Net | Catches butterflies, beetles and crabs. Pulls in every wing nearby. | tool net `f0a020` `4a4a55`
- `net_8` | Swarm Blower | Catches butterflies, beetles and crabs. Pulls in every wing nearby. | tool net `ffc21a` `3a3a48`
- `net_9` | Sky Titan | Catches butterflies, beetles and crabs. Pulls in every wing nearby. | tool net `e0483a` `2a2a3a`
- `net_10` | Dewa Net of Every Wing | Dewa means god. Catches butterflies, beetles and crabs. Pulls in every wing nearby. | tool net `ffe26a` `7a4ad0`

### Weapons (30)

- `bamboo_stick` | Bamboo Stick | Long reach. Also knocks coconuts and ripe fruit out of a tree without hurting it. | weapon spear `bbcc66` `77aa44`
- `farm_parang` | Farm Parang | A parang is a long jungle knife. A wide swing that clears weeds and twigs three tiles across. | weapon sword `aaaabb` `885533`
- `palm_slingshot` | Palm Slingshot | Shots break pots and weeds from across the room. | weapon sling `aa7744` `553322`
- `coconut_mallet` | Coconut Mallet | Slow, heavy, and one hit in three leaves a foe seeing stars. | weapon hammer `886644` `aa8866`
- `fishbone_dagger` | Fishbone Dagger | Quick little cuts that keep hurting for four seconds. | weapon dagger `eeddcc` `aa7744`
- `bamboo_blowpipe` | Bamboo Blowpipe | Weak darts. A foe that has not noticed you falls asleep. | weapon sling `99bb55` `668844`
- `stone_maul` | Stone Maul | Breaks rock as it swings, so you can mine and fight at once. | weapon hammer `888877` `885533`
- `kerambit` | Kerambit | A kerambit is a small knife, curved like a claw. Triple damage to a foe that is asleep, stunned or unaware. | weapon dagger `ccddee` `442222`
- `boar_spear` | Boar Spear | Each thrust carries you forward, out of harm for a moment. | weapon spear `bbbbcc` `774433`
- `bronze_gong_hammer` | Bronze Gong Hammer | Every third swing rings out and stuns everything close by. | weapon hammer `cc9944` `553322`
- `moonlit_sickleblade` | Moonlit Sickleblade | Half as strong again after dark. | weapon dagger `aaddff` `444466`
- `pirate_cutlass` | Pirate Cutlass | Shakes loose coins, once from each foe. | weapon sword `dddddd` `cc9933`
- `coral_trident` | Coral Trident | Thrown, passes through foes, and comes back to your hand. | weapon spear `ff8877` `cc5566`
- `shellshot_launcher` | Shellshot Launcher | Three shells in a fan. Best with your back to a wall. | weapon sling `ffccbb` `aa7755`
- `crab_claw_crusher` | Crab Claw Crusher | Drags foes toward you instead of knocking them away. | weapon hammer `ee6644` `885533`
- `temple_kris` | Temple Kris | A kris is a dagger with a wavy blade. A well-timed swing sends enemy shots back where they came from. | weapon sword `ffcc44` `553322`
- `viper_fang` | Viper Fang | Poison that jumps to everything nearby when the foe falls. | weapon dagger `66bb44` `224433`
- `shadow_kerambit` | Shadow Kerambit | A kerambit is a small knife, curved like a claw. You arrive behind the foe before the blade does. | weapon dagger `443377` `aa66ff`
- `tidebreaker_trident` | Tidebreaker Trident | Every thrust sends a wave rolling through a whole line of foes. | weapon spear `33bbcc` `ddffff`
- `monsoon_bow` | Monsoon Bow | Lightning leaps from the target to three more. | weapon sling `4488bb` `cceeff`
- `phoenix_spear` | Phoenix Spear | Leaves fire on the ground that foes must walk through. | weapon spear `ff6622` `ffdd44`
- `volcano_pestle` | Volcano Pestle | Each landing blow bursts, hurting a crowd and cracking rock. | weapon hammer `443333` `ff6622`
- `mist_needle` | Mist Needle | After a kill, nothing can see you for three seconds. | weapon dagger `cceeff` `7788aa`
- `star_slinger` | Star Slinger | Its shots turn in the air and find somebody. | weapon sling `ffdd66` `bbffff`
- `keris_taming_sari` | Keris Taming Sari | A keris is a dagger with a wavy blade. Fights on its own from inside your bag, whatever you are holding. | weapon sword `ffdd66` `bb3333`
- `whisper_of_the_naga` | Whisper of the Naga | A naga is a great sea dragon. Gives you back a little of the life it takes. | weapon dagger `22aa88` `ffdd44`
- `spear_of_first_dawn` | Spear of First Dawn | Double damage to ghosts, mummies and shadows, and it lights the dark. | weapon spear `ffffff` `ffbb44`
- `heavens_blowpipe` | Heavens Blowpipe | One breath, and darts fall on every foe you can see. | weapon sling `ffeeff` `ffcc66`
- `hammer_of_the_mountain` | Hammer of the Mountain | The ground answers: rocks shatter and foes lose their footing. | weapon hammer `aa3333` `ffdd44`
- `moonglass_keris` | Moonglass Keris | A keris is a dagger with a wavy blade. Cuts three times as deep as steel. It is glass, so it breaks after thirty good blows. | weapon sword `bbffff` `eeeeff`

### Hats (20)

- `straw_farmer_hat` | Straw Farmer Hat | Hoeing and watering under the sun tires you a third less. | hat cone `eecc77` `bb8844`
- `songkok` | Songkok | A songkok is a black velvet cap. The first kind thing you do for each villager in a day counts double. | hat fez `222233` `443355`
- `fishers_bucket_hat` | Fishers Bucket Hat | Shows what is on the hook before you decide to pull. | hat bucket `77aabb` `ccddee`
- `flower_crown` | Flower Crown | Bugs stop being afraid of you, and more of them come. | hat flowers `ff88bb` `55bb44`
- `coconut_helmet` | Coconut Helmet | Takes one whole hit for you, then needs half a minute to mend. | hat helm `885533` `553322`
- `miners_headlamp` | Miners Headlamp | A bright circle wherever you look. | hat helm `ffcc33` `ffffff`
- `turban_of_trade` | Turban of Trade | You can ship twice as much of one thing before its price drops. | hat turban `ee9922` `ffdd66`
- `leaf_umbrella_hat` | Leaf Umbrella Hat | Rain makes you quicker and slowly gives back energy. | hat cone `44aa44` `77cc55`
- `explorers_pith_hat` | Explorers Pith Hat | Small sparks fly toward buried things and open treasure hunts. | hat bucket `ddcc99` `997755`
- `cat_ears` | Cat Ears | Animals grow fond of you twice as fast. | hat ears `333322` `ff99aa`
- `mousedeer_ears` | Mousedeer Ears | You sidestep about one blow in six. | hat ears `aa6633` `ffddbb`
- `tiger_hood` | Tiger Hood | Anything below a fifth of its health falls at your next hit. Not bosses. | hat ears `ee8833` `222222`
- `chefs_toque` | Chefs Toque | One meal in four turns out to be two. | hat chef `ffffff` `ddddee`
- `beekeepers_veil` | Beekeepers Veil | Every hive you empty gives twice the honey. | hat bucket `ffffdd` `999999`
- `moon_rabbit_ears` | Moon Rabbit Ears | After six in the evening, time walks more slowly. | hat ears `ffffff` `ffccdd`
- `shadow_hood` | Shadow Hood | Foes notice you at half the distance. Striking first hurts far more. | hat hood `332244` `8855cc`
- `jade_circlet` | Jade Circlet | If you are knocked out, your purse is left alone. | hat crown `33bb77` `bbffdd`
- `golden_farmer_hat` | Golden Farmer Hat | Picking one ripe crop picks the ripe ones touching it too. | hat cone `ffdd44` `cc9922`
- `crown_of_the_island` | Crown of the Island | People are pleased with whatever you bring them. | hat crown `ffdd66` `ff5577`
- `engineers_goggles` | Engineers Goggles | Shows how long every machine in sight still needs. | hat band `c8a040` `99eeff`

### Charms (25)

- `lucky_coin` | Lucky Coin | Luck +2. It always lands the way you hoped. | coin `ffcc44` `cc9933`
- `seed_pouch` | Seed Pouch | Sowing one seed also sows the tilled tiles to its left and right. | pouch `aa7744` `66bb44`
- `swift_anklet` | Swift Anklet | You move 9% faster. | ring `55ccdd` `ffffff`
- `magnet_stone` | Magnet Stone | Things on the ground come to you from much further away. | gem3 `cc3333` `dddddd`
- `tortoise_amulet` | Tortoise Amulet | Whatever touches you gets most of the hurt back. | necklace `55aa55` `ccaa55`
- `friendship_beads` | Friendship Beads | Word gets round: please one villager and another thinks better of you too. | beads `ff77aa` `77ccff`
- `spider_brooch` | Spider Brooch | Foes you hit are tangled and slow for two seconds. | necklace `332244` `ee33aa`
- `healing_locket` | Healing Locket | Health comes back by itself. | necklace `ee5566` `ffffff`
- `moon_ring` | Moon Ring | Stand still a moment and energy returns, up to two fifths of full. | ring `ccccdd` `aaddff`
- `scholars_ring` | Scholars Ring | You learn 12% faster. | ring `aa8844` `5577cc`
- `phantom_ring` | Phantom Ring | After being hurt, nothing can touch you for much longer. | ring `553377` `ddbbff`
- `naga_bangle` | Naga Bangle | A naga is a great sea dragon. Defense +9. | ring `33aa66` `ffdd44`
- `emperor_ring` | Emperor Ring | Everything sells for 6% more. | ring `ffcc44` `dd2233`
- `heart_of_jade` | Heart of Jade | Health +70. | necklace `33bb77` `ccffee`
- `star_compass` | Star Compass | In a dungeon, the rock that hides the ladder glows. | compass `223366` `ffffcc`
- `copper_miners_band` | Copper Miners Band | Break one ore rock and the same ore touching it breaks too. | ring `dd8844` `66aacc`
- `garnet_war_ring` | Garnet War Ring | Each hit in a row is 5% stronger, up to half as much again. Being hurt starts you over. | ring `bb8844` `dd2244`
- `jade_growers_seal` | Jade Growers Seal | Your crops come up as if you were four levels wiser. | ring `33bb77` `ffdd66`
- `sapphire_diver_amulet` | Sapphire Diver Amulet | One catch in four brings a friend along. | necklace `2255dd` `ddffff`
- `emerald_ranger_clasp` | Emerald Ranger Clasp | One wild plant in three grows straight back where you picked it. | necklace `11aa44` `ffee88`
- `ruby_champion_collar` | Ruby Champion Collar | You hit bosses 35% harder. | necklace `dd1133` `ffcc44`
- `diamond_merchants_chain` | Diamond Merchants Chain | Notice board requests pay a quarter more. | necklace `ddeeff` `ffcc44`
- `dragon_tear_crownstone` | Dragon Tear Crownstone | The closer you are to falling, the harder you hit, up to double. | necklace `ee4422` `ffdd66`
- `star_of_senja_locket` | Star of Sundown Locket | Every morning, five of your plants wake three days older. | necklace `ffdd66` `ffffff`
- `eye_of_the_naga` | Eye of the Naga | A naga is a great sea dragon. Foes that look at you move a third slower. | necklace `22bb55` `ffee44`

### Boots (7)

- `trail_boots` | Trail Boots | Rough ground feels like a path. | boots `886644` `554433`
- `reef_shoes` | Reef Shoes | Wade up to two tiles out from any seashore. Now and then your toes find a shell. | boots `3377cc` `ffdd44`
- `miners_boots` | Miners Boots | One ladder in four drops you two floors instead of one. | boots `665544` `ccaa55`
- `cloud_walkers` | Cloud Walkers | Swinging and charging a tool no longer slow you down. | boots `ddeeff` `99ccff`
- `magma_boots` | Magma Boots | Walk on lava. Whole corners of the volcano open up. | boots `443333` `ff6622`
- `steel_toe_boots` | Steel Toe Boots | Walk into weeds, twigs and small stones to kick them apart. | boots `666677` `b8c4d4`
- `naga_steel_greaves` | Naga Steel Greaves | A naga is a great sea dragon. The heaviest armour there is. Nothing knocks you back. | boots `3ab890` `f0c040`

### Furniture you carry (12)

- `chair` | Chair | Sit for an hour and get some energy back. Place it in your house, your basement or on your farm. | f chair `995533` `663322`
- `table` | Table | Leave a cooked meal on it at night and wake with what it gives. Place it in your house. | f table `995533` `663322`
- `floor_lamp` | Floor Lamp | While it is lit, a late night no longer costs you the next morning. Place it in your house. | f floorlamp `995533` `663322`
- `daybed` | Daybed | One nap a day: two hours for a good rest. Place it in your house. | f bed `995533` `663322`
- `rug` | Rug | Your pet sleeps here, and brings home presents far more often. Place it in your house. | f rug `995533` `663322`
- `bookshelf` | Bookshelf | Read a chapter a day in whatever you know least about. Place it in your house. | f shelf `995533` `663322`
- `folding_screen` | Folding Screen | Change your hair and clothes at home, free. Place it in your house. | f screen `995533` `663322`
- `planter` | Planter | Grows a single crop indoors, in any season. Place it in your house. | f planter `995533` `663322`
- `drum_stool` | Drum Stool | Play any song you have in your head, as often as you like. Place it in your house. | f stool `995533` `663322`
- `cabinet` | Cabinet | Holds 36 stacks, and one press puts away everything that already has a place inside. Place it in your house or basement. | f cabinet `995533` `663322`
- `aquarium` | Aquarium | Keep one ordinary fish and it raises more of its kind. Place it in your house. | f aquarium `995533` `663322`
- `wall_shrine` | Wall Shrine | Offer a flower each day for a luckier one. Place it in your house. | f shrine `995533` `663322`

### Books (13)

- `soil_and_patience` | Soil and Patience | Tilled soil never goes back to grass. Reading it again gives Farming experience. | book `66aa44` `ffdd66`
- `a_year_of_rice` | A Year of Rice | Crops beside open water water themselves. Reading it again gives Farming experience. | book `66aa44` `ffdd66`
- `the_whispering_orchard` | The Whispering Orchard | A fruit tree can hold five fruit instead of three. Reading it again gives Farming experience. | book `66aa44` `ffdd66`
- `leaves_you_can_eat` | Leaves You Can Eat | Weeds sometimes hide wild plants. Reading it again gives Foraging experience. | book `33aa66` `ffdd66`
- `walking_with_hornbills` | Walking With Hornbills | Saplings in the wild grow up twice as fast. Reading it again gives Foraging experience. | book `33aa66` `ffdd66`
- `rocks_for_beginners` | Rocks for Beginners | Smelting needs four ore instead of five. Reading it again gives Mining experience. | book `887777` `ffdd66`
- `what_the_mountain_keeps` | What the Mountain Keeps | Bombs shake twice the ore out of a rock. Reading it again gives Mining experience. | book `887777` `ffdd66`
- `knots_hooks_and_lies` | Knots, Hooks and Lies | Half the time, your bait is still on the hook. Reading it again gives Fishing experience. | book `3388bb` `ffdd66`
- `reading_the_tide` | Reading the Tide | Bubbling fishing spots come more often and last longer. Reading it again gives Fishing experience. | book `3388bb` `ffdd66`
- `silat_basics` | Silat Basics | Silat is an old island way of fighting. Your first strike after being hurt lands twice as hard. Reading it again gives Combat experience. | book `bb3333` `ffdd66`
- `how_to_greet_a_naga` | How to Greet a Naga | A naga is a great sea dragon. Foes far weaker than you leave you alone unless you start it. Reading it again gives Combat experience. | book `bb3333` `ffdd66`
- `sambal_in_ten_lessons` | Sambal in Ten Lessons | Meals can fill you up to 50 energy past full. Reading it again gives Cooking experience. | book `ee9922` `ffdd66`
- `grandmothers_do_not_measure` | Grandmothers Do Not Measure | What a meal gives you lasts through the night. Reading it again gives Cooking experience. | book `ee9922` `ffdd66`

### Things you build (94)

- `storage_chest` | Storage Chest | Holds 36 stacks. Place it indoors or outdoors. | chest `aa6633` `ffcc44`
- `preserves_crock` | Preserves Crock | Fruit into jam, vegetables into pickles. Place it indoors or outdoors. | m pot `aa6644` `664422`
- `cordial_press` | Cordial Press | Fruit into bottled cordial. Place it indoors or outdoors. | m press `885533` `dd4433`
- `drying_rack` | Drying Rack | Vegetables into crisps. Place it outdoors. | m rack `bb8855` `774433`
- `essence_still` | Essence Still | Flowers into essence. Place it indoors or outdoors. | m still `cc9944` `99ccff`
- `garland_frame` | Garland Frame | Flowers into garlands. Place it indoors or outdoors. | m frame `bb7744` `ff88bb`
- `clay_furnace` | Clay Furnace | Smelts 5 ore with 1 coal. Place it outdoors. It is too hot and smoky for a house. | m furnace `bb6644` `443333`
- `charcoal_kiln` | Charcoal Kiln | 10 wood into charcoal and coal. Place it outdoors. It is too hot and smoky for a house. | m kiln `776655` `332222`
- `beehive_box` | Beehive Box | Makes honey every few days on its own. Place it outdoors. | m hive `ffcc55` `886644`
- `kaya_pot` | Kaya Pot | Kaya is coconut egg jam. Eggs into kaya spread. Place it indoors or outdoors. | m pot `66bb44` `ffdd66`
- `cheese_churn` | Cheese Churn | Milk into cheese or curd. Place it in a basement, where it is cool and dark. The hatch in your house leads down to yours. | m barrel `eeddaa` `996655`
- `loom` | Loom | Cotton, wool or silk into cloth. Place it indoors or outdoors. | m loom `aa6633` `ffeedd`
- `batik_dye_table` | Batik Dye Table | Batik is cloth patterned with hot wax and dye. Cloth into batik. Place it indoors or outdoors. | m table `774433` `3377aa`
- `roaster` | Roaster | Coffee, tea and cacao into powder. Place it indoors or outdoors. | m furnace `996644` `553322`
- `smokehouse` | Smokehouse | Fish into smoked fish. Place it outdoors. It is too hot and smoky for a house. | m house `775544` `aa8866`
- `coconut_mill` | Coconut Mill | Coconut into coconut milk. Place it indoors or outdoors. | m mill `aa8866` `ffffff`
- `oil_press` | Oil Press | Coconut or peanuts into oil. Place it indoors or outdoors. | m press `997755` `ffdd55`
- `sugar_boiler` | Sugar Boiler | Sugarcane into palm sugar. Place it outdoors. It is too hot and smoky for a house. | m pot `887766` `cc8855`
- `rice_mill` | Rice Mill | Grain into milled goods. Place it indoors or outdoors. | m mill `999999` `eeddcc`
- `bean_vat` | Bean Vat | Beans into tofu, tempeh and sauce. Place it in a basement, where it is cool and dark. The hatch in your house leads down to yours. | m barrel `886644` `eeeeee`
- `ferment_barrel` | Ferment Barrel | Small fish and prawns into sauces. Place it in a basement, where it is cool and dark. The hatch in your house leads down to yours. | m barrel `663322` `bb6622`
- `seed_extractor` | Seed Extractor | Turns any crop into its seeds. Place it indoors or outdoors. | m mill `77aa55` `ffdd66`
- `recycler` | Recycler | Trash into useful materials. Place it outdoors. | m box `558888` `ccdddd`
- `gem_garden` | Gem Garden | Grows a copy of any gem over a few days. Place it indoors or outdoors. | m crystal `775577` `cc99ff`
- `mushroom_log` | Mushroom Log | Grows mushrooms on its own. Place it outdoors or in a basement. | m log `774433` `ddccbb`
- `fish_trap` | Fish Trap | Set beside water, add bait, collect tomorrow. Place it outdoors. | m trap `aa8855` `55aadd`
- `mystic_loom` | Mystic Loom | Weaves monster drops into random charms. Place it indoors or outdoors. | m loom `553377` `ddbbff`
- `simple_sprinkler` | Simple Sprinkler | Waters 4 tiles every morning. Place it outdoors or in the greenhouse. | sprk `dd8844` `99ccff`
- `good_sprinkler` | Good Sprinkler | Waters 8 tiles every morning. Place it outdoors or in the greenhouse. | sprk `ffcc44` `99ccff`
- `great_sprinkler` | Great Sprinkler | Waters 24 tiles every morning. Place it outdoors or in the greenhouse. | sprk `5577ee` `ccffff`
- `monsoon_sprinkler` | Monsoon Sprinkler | Waters 48 tiles every morning. Place it outdoors or in the greenhouse. | sprk `bbffff` `ffffff`
- `scarecrow` | Scarecrow | Keeps birds off crops within 8 tiles. Place it outdoors or in the greenhouse. | scare `cc9955` `dd4433`
- `bamboo_torch` | Bamboo Torch | The only light that will stand in a cave. Place it anywhere, even in a cave. | torch item `bb8855` `ffbb33`
- `stone_lantern` | Stone Lantern | Night bugs gather around its light. Place it outdoors. | lantern `aaaaaa` `ffee88`
- `fence` | Fence | Keeps animals where you want them. Use bamboo board, stone or hardwood on it to change its look. Place it outdoors. | fence `bbcc66` `88aa44`
- `garden_gate` | Garden Gate | You can walk through it. Buffalo cannot. Place it outdoors. | gate `885533` `553322`
- `garden_path` | Garden Path | Walk a little faster. Use stone, clay or a cowrie on it to change its look. Place it outdoors. | path `bb8855` `996644`
- `crystal_path` | Crystal Path | Hums underfoot. You walk a quarter faster, and it glows at night. Place it outdoors. | path `bbddff` `88aadd`
- `basic_fertilizer` | Basic Fertilizer | Better chance of good crops. | fert `886644` `66aa44`
- `rich_fertilizer` | Rich Fertilizer | Much better chance of fine crops. | fert `554433` `99cc55`
- `star_fertilizer` | Star Fertilizer | Fine crops nearly every time. Its strength is spent carrying the plant through one change of season. | fert `332255` `ffff99`
- `growth_tonic` | Growth Tonic | Crops grow a quarter faster. | fert `33bb77` `ccffaa`
- `twin_tonic` | Twin Tonic | The next harvest from this soil gives one extra. | fert `22bbcc` `ccffff`
- `moisture_moss` | Moisture Moss | Soil often stays wet overnight. | fert `55aa66` `99ccff`
- `worm_bait` | Worm Bait | Fish bite twice as fast. | bait `cc7766` `996644`
- `shrimp_bait` | Shrimp Bait | Fish bite three times as fast. | bait `ff9988` `ffccbb`
- `glow_bait` | Glow Bait | Rare fish find it irresistible. | bait `66eecc` `ddffff`
- `cork_bobber` | Cork Bobber | The line can take a harder pull before it is in danger. | tackle `ee5544` `ffffff`
- `lead_sinker` | Lead Sinker | The line strains more slowly while you reel. | tackle `888899` `bbbbbb`
- `treasure_lure` | Treasure Lure | Something shiny drifts by twice as often while you reel. | tackle `ffdd44` `ee6633`
- `naga_hook` | Naga Hook | A naga is a great sea dragon. A hooked fish can hardly take any line back. | tackle `22aa88` `ffdd44`
- `palm_bomb` | Palm Bomb | Clears a small circle of rock. | bomb `885544` `ff7733`
- `durian_bomb` | Durian Bomb | Clears a large circle. Smells terrible. | bomb `99aa44` `ff7733`
- `volcano_bomb` | Volcano Bomb | Clears almost the whole screen. | bomb `cc3333` `ffee55`
- `jamu_tonic` | Jamu Tonic | Jamu is a drink of roots and herbs. Restores 120 health. | potion `bb7722` `ffcc66`
- `royal_jamu` | Royal Jamu | Jamu is a drink of roots and herbs. Restores all health and energy. | potion `dd4422` `ffee88`
- `jungle_antidote` | Jungle Antidote | Restores 60 health. | potion `44aa44` `ccffaa`
- `home_totem` | Home Totem | Whisks you home to the farm. | totem `aa6633` `66dd88`
- `sea_totem` | Sea Totem | Whisks you to Sundown Beach. | totem `55aabb` `ccffff`
- `hill_totem` | Hill Totem | Whisks you to Highridge. | totem `888877` `ccddee`
- `rain_totem` | Rain Totem | Calls rain for tomorrow. | totem `4466bb` `aaddff`
- `campfire` | Campfire | Cook anywhere outdoors. Place it outdoors or in a cave. Never indoors. | campfire `aa6633` `ff7733`
- `mini_shipping_box` | Mini Shipping Box | A second place to sell overnight. Place it outdoors. | shipbox `885533` `55bbdd`
- `sawmill_bench` | Sawmill Bench | Wood into planks, hardwood into beams, fibre into paper. Place it outdoors. | m mill `b87a42` `ccdddd`
- `stone_crusher` | Stone Crusher | Stone into glass sand, shells into powder. Place it outdoors. | m mill `9999aa` `666655`
- `alloy_crucible` | Alloy Crucible | Smelts tin and silver, casts glass, and joins two metals into a better one. Place it outdoors. It is too hot and smoky for a house. | m furnace `556677` `ff9944`
- `clay_oven` | Clay Oven | Flour into bread, pastry and cakes that keep. Place it outdoors. It is too hot and smoky for a house. | m furnace `c86a3a` `ffdd66`
- `pigment_mortar` | Pigment Mortar | Bugs, flowers, roots and shells into dyes and inks. Place it indoors or outdoors. | m pot `777788` `cc55aa`
- `apothecary_table` | Apothecary Table | Wild plants, spices and monster drops into remedies. Place it indoors or outdoors. | m table `6a4a3a` `77bb99`
- `ageing_cask` | Ageing Cask | Time turns cordial into reserve, and cheese into something grand. Place it in a basement, where it is cool and dark. The hatch in your house leads down to yours. | m barrel `7a4a2a` `ddcc88`
- `jewellers_bench` | Jewellers Bench | Cuts gems, then sets them in metal. Place it indoors or outdoors. | m table `553322` `99eeff`
- `tailors_table` | Tailors Table | Cloth, thread and dye into fine clothing. Place it indoors or outdoors. | m loom `885533` `dd5588`
- `parts_bench` | Parts Bench | Gears, wire, engines and circuits. Place it indoors or outdoors. | m box `666677` `ffbb44`
- `cabinet_bench` | Cabinet Bench | Makes furniture for a fraction of the shop price. Place it indoors or outdoors. | m table `b87a48` `664433`
- `packing_table` | Packing Table | Combines finished goods into gift sets for the export boat. Place it indoors or outdoors. | m table `cb8a55` `dd4444`
- `tool_table` | Tool Table | Lay a tool on it with the right bars and it is better a few days later. You need the lesson for that metal from Mei Lin. Place it indoors or outdoors. | d table `c08a4a` `8a94a4`
- `storm_mast` | Storm Mast | Lightning strikes it on stormy nights, and sometimes in plain rain, and leaves a Storm Cell. Only one mast is struck a night. Place it outdoors. | d mast `a8b4c0` `ffd84a`
- `tempo_coil` | Tempo Coil | Feed it a Storm Cell and every machine within four tiles finishes at once. Place it indoors or outdoors. | d coil `d89040` `99ffff`
- `cloud_jar` | Cloud Jar | Leave it out in the rain and it fills with three clouds. Open one on a dry day to water the whole field. Place it outdoors. | d jar `cfeaff` `5a8ac0`
- `season_dome` | Season Dome | Inside two tiles of it, every season is the right one. A Storm Cell keeps it warm for ten days. Place it outdoors or in the greenhouse. | d dome `bfe8ff` `6ac060`
- `twin_gate` | Twin Gate | Set two of them anywhere on the islands. Step into one and out of the other. Place it outdoors. | d gate `b07adf` `ffe08a`
- `crab_porter` | Crab Porter | At dawn it carries finished goods from machines within six tiles to the nearest chest. Paid in rubbish: one piece buys three mornings. Place it indoors or outdoors. | d crab `e2603a` `ffd0a0`
- `monkey_foreman` | Monkey Foreman | At dawn it loads idle machines within six tiles with whatever they made last, if your chests hold the ingredients. Paid in fruit: one buys two mornings. Place it indoors or outdoors. | d monkey `9a6a3a` `f0c890`
- `golem_farmhand` | Golem Farmhand | At dawn it picks ripe crops within four tiles, puts them in the nearest chest, and sows again if that chest holds the seed. Runs fourteen days on a Storm Cell. Place it outdoors or in the greenhouse. | d golem `8a94a0` `7adfc0`
- `grafting_knife` | Grafting Knife | Cut a ripe plant, then join the cutting to another that is growing. It bears both: the graft fruits three times, each as slowly as its parent. | g knife `cfd8e0` `5aa040`
- `potting_trowel` | Potting Trowel | Lifts a growing plant or a young fruit tree with its roots, so you can plant it somewhere better. | g trowel `b8c0c8` `c86a3a`
- `vine_grapple` | Vine Grapple | Swings you straight across up to eight tiles of water or lava, if there is ground beyond. | g grapple `5a9a3a` `c0c8d0`
- `wayang_decoy` | Wayang Decoy | A shadow puppet. For twelve seconds every foe goes after it and forgets you. | g wayang `f0d090` `a03020`
- `hornbill_whistle` | Hornbill Whistle | A hornbill flies out and brings back the nearest wild plant, however far. Three times a day. | g whistle `f0a830` `332a2a`
- `yesterday_glass` | Yesterday Glass | Turn it, and it is four hours ago. You keep everything you did. Works once a week, for one Storm Cell. | g glass `ffe6a0` `7a5ac8`
- `outboard_motor` | Outboard Motor | Hang it on any boat, at any water, in any weather, and go to any dock you know. Drinks one Fuel Drum a trip. | g motor `c83a2a` `c0c8d0`
- `diving_hood` | Diving Hood | Walk on the sea bed for an hour, once a day, and bring up what lies there. Every coast keeps something different. | g hood `d8a030` `8ad0e0`
- `export_seal` | Export Seal | Seals tonight's shipping crate for a far port, where nobody has too much of anything. Your goods cannot crowd their own price. | g seal `c83a5a` `fff4dc`
- `asphalt_road` | Asphalt Road | No weed, stone or seedling will ever settle within two tiles of it. Place it outdoors. | path `44444e` `6a6a78`

### Treasure (13)

- `scrap_map` | Scrap Map | A torn corner of coastline. Something is buried there. Use it to start the hunt. | mapscroll `ddcc99` `aa7755`
- `sailors_map` | Sailors Map | Salt-stained, with a neat red cross. Use it to start the hunt. | mapscroll `ccbb77` `3377aa`
- `smugglers_map` | Smugglers Map | Whoever drew this did not want it found. Use it to start the hunt. | mapscroll `bb9966` `bb3333`
- `royal_map` | Royal Map | Gold ink. The palace buried this one itself. Use it to start the hunt. | mapscroll `ffdd88` `773355`
- `naga_map` | Naga Map | A naga is a great sea dragon. The ink moves when you look away. Use it to start the hunt. | mapscroll `99dd88` `22aa66`
- `message_in_a_bottle` | Message in a Bottle | Open it. Somebody walked a long beach to throw this. | bottle `99ddcc` `ffeedd`
- `sealed_chest` | Sealed Chest | Rusted shut. Mei Lin can crack it open at the forge. | chest `997766` `cccc55`
- `mossy_geode` | Mossy Geode | Rattles. Mei Lin will open it for 50 coins. | rock `669977` `bbffaa`
- `shell_pendant` | Shell Pendant | Offer it to someone who loves you. Needs 10 hearts. | necklace `ffddcc` `66ccff`
- `sea_pearl_shard` | Sea Pearl Shard | Four of these become one Sea Pearl for Old Moss. | pearl `99eeff` `ffffff`
- `golden_coconut` | Golden Coconut | Palm trees drop one in a very, very long while. | coconut `ffcc33` `ffffbb`
- `buffalo_bell` | Buffalo Bell | Ring it outdoors to ride your water buffalo. | bell `ddaa44` `aa7722`
- `island_snow_globe` | Island Snow Globe | It has never snowed here. That is the joke. | pearl `bbddff` `55bb77`

### Things from your house and yard (9)

- `fx_lamp` | Lamp Post | Lights up the ground around it after dark. Place it on your farm. | rock `888888` `aaaaaa`
- `fx_cart` | Harvest Cart | Grandfather painted the wheels once a year. Decoration only. Place it on your farm. | rock `888888` `aaaaaa`
- `fx_hay` | Hay Bale | Smells of the last dry season. Decoration only. Place it on your farm. | rock `888888` `aaaaaa`
- `fx_mail` | Letter Box | Letters wait inside, wherever on the farm it stands. | rock `888888` `aaaaaa`
- `fx_crate` | Shipping Crate | What goes in is sold overnight. It works anywhere on the farm. | rock `888888` `aaaaaa`
- `fx_bed` | My Bed | Set it down at home to sleep in it. | rock `888888` `aaaaaa`
- `fx_kitchen` | My Kitchen | Set it down at home to cook on it. | rock `888888` `aaaaaa`
- `fx_calendar` | Tide Calendar | Hang it on the back wall at home. | rock `888888` `aaaaaa`
- `fx_album` | Decorating Book | Hang it on the back wall at home. It holds your furniture and wallpaper. | rock `888888` `aaaaaa`

## List 9. New Sundown and the oil works (batch 7)

The ID is the year it can be built. Canvas 136 wide, footprint 8x3. States `whole` and `lit`. "Replaces" means that it is built in place of an older building.

- `y002` | Dig the Old Well Out | well | height 80 | At nineteen metres, a drip. At twenty, a dance.
- `y006` | Surveyor's Hut | hut `c98a54` | height 124 | One table, one lamp, one enormous sheet of paper.
- `y009` | Seed Shelter | hut `7aa85a` | height 128 | A shelf for everything that must not be lost.
- `y012` | Three Brave Families | house `e0b070` | height 105 | They brought a goat, a radio and no doubts at all.
- `y013` | Rice Terrace | paddy | height 80 | The first bowl went to the well-digger.
- `y014` | Cook House | house `f0a070` | height 114 | Nobody eats alone here. It is a rule.
- `y015` | Clinic of One Bed | house `e8f0f0` | height 148 | The bed is mostly used by a cat.
- `y016` | Goat Pens | barn | height 116 | The goats wrote their own map of the town.
- `y017` | Little School | house `f0d060` | height 116 | Eleven pupils, four desks, one very good window.
- `y018` | Water Tower | watertower | height 104 | Every tap in town opened at once. People cheered at a tap.
- `y019` | Sunday Market | stall | height 80 | Haggling began at dawn and has not ended.
- `y022` | House of Worship | shrine | height 112 | Every faith has a day. The roof does not mind.
- `y023` | Weavers' Row | shop `4a7ab8` | height 124 | Forty looms. From the road it sounds like rain.
- `y024` | Sawmill | mill | height 114 | It plants two for every one it takes. The rule is painted on the saw.
- `y025` | Fish Ponds | pond | height 80 | Tilapia, and one koi that thinks it is the mayor.
- `y026` | Bakery with a Queue | shop `e8a860` | height 140 | Bonnie sent her second-best rolling pin.
- `y027` | Tea House on the Corner | shop `7ab890` | height 116 | All town decisions are made here, unofficially.
- `y028` | Post Office | shop `d8584a` | height 110 | The first letter was addressed to the future. It is still waiting.
- `y030` | Fire Station | shop `c83a3a` | height 116 | One truck, four volunteers, one very loud bell.
- `y031` | Upgrade the Clinic | hall `e8f0f0` | height 112 | There are nine beds now. The cat has its own. | replaces building number 15
- `y032` | Potters' Yard | shop `b8683a` | height 125 | Every cup in town is slightly crooked, on purpose.
- `y033` | Workers' Cottages | house `9ac0d8` | height 148 | Six doors, six colours, no arguments about it.
- `y035` | Cinema Sundown | hall `b04a6a` | height 116 | The first film was about a farm. The hero had your hat.
- `y036` | Radio Tower | radio | height 162 | Now broadcasting weather, songs and birthday wishes.
- `y037` | Covered Pasar | arcade `d8a040` | height 80 | There is a roof now, so rain is somebody else's problem. | replaces building number 19
- `y038` | Town Hall | hall `e8d8b0` | height 124 | The key is large, ceremonial and usually lost.
- `y040` | Shophouse Terrace | shophouse `e87a5a` | height 112 | Shop below, family above, laundry everywhere.
- `y041` | Second Terrace | shophouse `5aa8b8` | height 112 | Built to match the first, but its owners insist that it is nicer.
- `y042` | Bank of Small Savings | hall `c8c0a8` | height 105 | The vault holds coins, deeds and one child's tooth.
- `y043` | Public Library | hall `8a6ab0` | height 116 | Paige was the first to fall asleep in it.
- `y045` | Brewery and Cordial Works | factory `a86a3a` | height 116 | The whole street smells of mango on Thursdays.
- `y046` | Railway Station | station | height 104 | The first train was late. The crowd was delighted.
- `y048` | Grand Hotel Sundown | block `f0c8a0` | height 140 | Two hundred rooms, all of them facing the sunset. Do not ask how.
- `y049` | Hospital | block `e8f4f4` | height 140 | It is named for the woman who kept the one bed. | replaces building number 15
- `y050` | Technical College | hall `e0b040` | height 148 | The little school kept its window. It is in the lobby. | replaces building number 17
- `y052` | Shophouse Mile | shophouse `d8b84a` | height 112 | Forty shutters go up at eight. It is better than any alarm.
- `y053` | Opera House | dome `e8e0f0` | height 108 | Madam Siew sang the roof in. One tile fell.
- `y054` | Glass Factory | factory `6a9ab0` | height 116 | They make windows, lenses and one unreasonably large marble.
- `y055` | Apartment Blocks | block `d89a7a` | height 140 | Two hundred families and one shared, disputed mango tree.
- `y058` | Seed Vault and Lab | lab | height 116 | Extinct is a word they are working on.
- `y059` | Newspaper Tower | tower `c8b088` | height 188 | The first headline was: It Stands.
- `y060` | Botanic Dome | dome `9ae0b8` | height 108 | There are four climates and one lost tourist.
- `y061` | Covered Stadium | stadium | height 90 | Capacity twenty thousand. The goats have a box.
- `y063` | Electric Tram Depot | station `4a9a8a` | height 104 | The trams are washed at night, by hand, by choice.
- `y064` | Insurance Tower | tower `7a9ac0` | height 188 | Chance has a permanent desk in it.
- `y065` | Fashion Arcade | block `d87ab0` | height 140 | Indie came out of hiding to cut the ribbon. Perfectly. | replaces building number 23
- `y066` | Clean Water Works | lab `5ab0d8` | height 124 | What leaves the city is cleaner than what enters.
- `y067` | Conservatory of Music | dome `d0b0e8` | height 108 | On warm evenings the whole street practises. | replaces building number 35
- `y068` | Observatory Tower | tower `5a5a9a` | height 188 | Skye moved in the first night and has not come down.
- `y070` | University | campus | height 116 | Eleven pupils became eleven thousand. | replaces building number 17
- `y071` | Sky Garden Flats | garden `a8d0b0` | height 164 | Every balcony grows its own dinner.
- `y072` | Museum of the Dead Land | hall `8a7a70` | height 148 | One room is only the old soil, under glass. People go quiet.
- `y073` | Trade Centre | tower `d0b070` | height 188 | Merbau Port pretends not to be jealous.
- `y075` | Sundown Broadcasting | tower `e07a5a` | height 188 | Still birthday wishes, every evening at six. | replaces building number 36
- `y076` | International Station | dome `e8c890` | height 108 | Eleven platforms. The goats prefer platform three. | replaces building number 46
- `y077` | Twin Towers of Dusk | twin | height 212 | Between them, twice a year, the sun sets exactly.
- `y079` | Children's Hospital | garden `f0c0d0` | height 164 | There is a slide from every floor.
- `y080` | Vertical Farm One | garden `80c070` | height 164 | Forty fields, stacked. You were asked to plant the first seed.
- `y081` | Lotus Convention Hall | dome `f0a0c0` | height 108 | It opens in the morning and closes at dusk. The building does.
- `y083` | Robotics Works | factory `8090c0` | height 116 | They build gentle machines. The first one waters plants.
- `y084` | Archive of Every Recipe | tower `b090d0` | height 188 | Granny Joy's page says only: more. | replaces building number 43
- `y085` | Hanging Forest | garden `60b080` | height 164 | The hornbills chose the fortieth floor. | replaces building number 71
- `y086` | Peace Bell Tower | tower `e8d8a0` | height 188 | It rings once a year, very softly, and everybody stops.
- `y088` | Weather Institute | lab `c0d0f0` | height 148 | They can move a cloud, politely, a few metres.
- `y090` | Grand Library Spire | spire `c0a8f0` | height 248 | There is one book in it with no ending. It is yours.
- `y091` | Moonlight Theatre | dome `b8b8f8` | height 108 | There is no roof on clear nights. There is a rule about whispering. | replaces building number 53
- `y093` | Hall of Endangered Things | garden `e0d090` | height 164 | Its aim is to have nothing left to put in it.
- `y094` | Sundown Spire | spire `f0b060` | height 248 | The tallest thing anybody here has ever built together.
- `y096` | Space Lift Foundation | lift | height 262 | They have only built the bottom. It is a very good bottom.
- `y098` | Museum of You | shrine `f8e0a0` | height 105 | You asked them not to. They did it anyway. It has your old hoe.
- `y100` | City of the Hundredth Year | spire `ffe8b0` | height 248 | At the very top is a small room with a window and a pot of soil.

### `oil`

- `oilwell_0` | The old well, as found | frame 108x126 | still
- `oilwell_1` | The old well, bank built | frame 108x126 | still
- `oilwell_2` | The old well, derrick up | frame 108x126 | still
- `oilwell_3` | The old well, pump in | frame 108x126 | pump (8 fr)
- `oilwell_4` | The old well, stills in | frame 108x126 | pump (8 fr)
- `rigtower` | The Long Drill | frame 108x178 | still
- `rigvalve` | Valve | frame 40x34 | still

## List 10. Effects, bubbles, interface (batch 8)

### `effect`

- `dust` | Dust puff | frame 16x16, 70 ms | play (5 fr)
- `smoke` | Chimney smoke | frame 16x16, 140 ms | play (6 fr)
- `splash_small` | Small splash | frame 16x16, 60 ms | play (5 fr)
- `splash_big` | Big splash | frame 32x32, 60 ms | play (6 fr)
- `ripple_small` | Small ripple | frame 16x10, 90 ms | play (5 fr)
- `ripple_big` | Big ripple | frame 32x18, 90 ms | play (6 fr)
- `rain_hit` | Raindrop landing | frame 8x8, 50 ms | play (4 fr)
- `sparkle` | Sparkle | frame 11x11, 80 ms | play (5 fr)
- `sparkle_gold` | Gold sparkle | frame 11x11, 80 ms | play (5 fr)
- `chip_wood` | Wood chips | frame 8x8, 60 ms | play (4 fr)
- `chip_stone` | Stone chips | frame 8x8, 60 ms | play (4 fr)
- `clod` | Clod of earth | frame 8x8, 60 ms | play (4 fr)
- `leaf_green` | Falling leaf | frame 8x8, 120 ms | play (6 fr)
- `leaf_blossom` | Falling petal | frame 8x8, 120 ms | play (6 fr)
- `leaf_ember` | Ember leaf | frame 8x8, 120 ms | play (6 fr)
- `leaf_mist` | Mist leaf | frame 8x8, 120 ms | play (6 fr)
- `water_pour` | Water from the can | frame 16x24, 60 ms | play (4 fr)
- `spark` | Metal spark | frame 8x8, 50 ms | play (4 fr)
- `hit` | Hit flash | frame 24x24, 50 ms | play (4 fr)
- `swing_arc` | Swing arc | frame 48x48, 45 ms | play (4 fr)
- `thrust_line` | Thrust line | frame 48x16, 45 ms | play (4 fr)
- `explosion` | Bomb burst | frame 64x64, 60 ms | play (8 fr)
- `heart_rise` | Rising heart | frame 12x12, 140 ms | play (4 fr)
- `note_rise` | Rising note | frame 12x12, 140 ms | play (4 fr)
- `steam` | Steam from food | frame 12x16, 130 ms | play (6 fr)
- `fire_small` | Small fire | frame 16x20, 100 ms | play (6 fr)
- `ember_rise` | Rising ember | frame 6x6, 120 ms | play (4 fr)
- `glow_worm` | Firefly light | frame 9x9, 200 ms | play (4 fr)
- `fish_shadow` | Fish shadow in the water | frame 24x12, 160 ms | play (4 fr)
- `bubbles` | Bubbles in the water | frame 16x16, 140 ms | play (4 fr)
- `sapling_grow` | Growing burst | frame 24x24, 80 ms | play (6 fr)
- `zzz` | Sleeping sign | frame 12x14, 400 ms | play (3 fr)
- `lightning` | Lightning | frame 48x160, 60 ms | play (3 fr)
- `tornado` | The great wind | frame 96x170, 90 ms | play (6 fr)
- `confetti` | Confetti | frame 8x8, 90 ms | play (4 fr)
- `dig_spot` | Wriggling dig spot | frame 16x16, 140 ms | play (6 fr)
- `meteor_fall` | Falling star | frame 48x48, 60 ms | play (4 fr)
- `shadow_10` | Ground shadow | frame 10x5 | still | shadow: one solid colour #000000 in blocky rows, the game fades it
- `shadow_14` | Ground shadow | frame 14x6 | still | shadow: one solid colour #000000 in blocky rows, the game fades it
- `shadow_18` | Ground shadow | frame 18x8 | still | shadow: one solid colour #000000 in blocky rows, the game fades it
- `shadow_26` | Ground shadow | frame 26x11 | still | shadow: one solid colour #000000 in blocky rows, the game fades it
- `shadow_40` | Ground shadow | frame 40x16 | still | shadow: one solid colour #000000 in blocky rows, the game fades it
- `puddle_a` | Puddle | frame 28x14 | still
- `puddle_b` | Puddle | frame 28x14 | still
- `puddle_c` | Puddle | frame 28x14 | still
- `puddle_d` | Puddle | frame 28x14 | still
- `footprint_sand` | Footprint | frame 8x6 | still
- `footprint_wet` | Footprint | frame 8x6 | still

### `bubble`

- `talk` | ! | frame 16x16, 120 ms | pop (4 fr) | 4 frames
- `unknown` | ? | frame 16x16, 120 ms | pop (4 fr) | 4 frames
- `love` | Heart | frame 16x16, 120 ms | pop (4 fr) | 4 frames
- `sleepy` | Sleepy | frame 16x16, 120 ms | pop (4 fr) | 4 frames | new
- `angry` | Cross | frame 16x16, 120 ms | pop (4 fr) | 4 frames | new
- `music` | Note | frame 16x16, 120 ms | pop (4 fr) | 4 frames | new
- `idea` | Idea | frame 16x16, 120 ms | pop (4 fr) | 4 frames | new
- `sad` | Sad | frame 16x16, 120 ms | pop (4 fr) | 4 frames | new
- `dots` | Thinking | frame 16x16, 120 ms | pop (4 fr) | 4 frames | new
- `gift` | Gift | frame 16x16, 120 ms | pop (4 fr) | 4 frames | new
- `empty` | Empty pickup bubble | frame 22x24 | still

### `interface`

- `panel` | Panel | frame 48x48 | nine | nine-slice, corners 16 px. main panel, teak rim, cream paper
- `panel_dark` | Panel dark | frame 48x48 | nine | nine-slice, corners 16 px. dark HUD card
- `panel_small` | Panel small | frame 36x36 | nine | nine-slice, corners 12 px. small card
- `button` | Button | frame 36x24 | nine | nine-slice, corners 8 px.
- `button_hover` | Button hover | frame 36x24 | nine | nine-slice, corners 8 px.
- `button_down` | Button down | frame 36x24 | nine | nine-slice, corners 8 px.
- `button_off` | Button off | frame 36x24 | nine | nine-slice, corners 8 px.
- `button_main` | Button main | frame 36x24 | nine | nine-slice, corners 8 px. leaf green, the main choice
- `tab` | Tab | frame 36x24 | nine | nine-slice, corners 8 px.
- `tab_on` | Tab on | frame 36x24 | nine | nine-slice, corners 8 px.
- `slot` | Slot | frame 24x24 | nine | nine-slice, corners 6 px. bag square
- `slot_on` | Slot on | frame 24x24 | nine | nine-slice, corners 6 px. chosen
- `slot_new` | Slot new | frame 24x24 | nine | nine-slice, corners 6 px. new item
- `slot_off` | Slot off | frame 24x24 | nine | nine-slice, corners 6 px.
- `bar_frame` | Bar frame | frame 24x12 | nine | nine-slice, corners 4 px.
- `bar_health` | Bar health | frame 12x8 | nine | nine-slice, corners 2 px. red
- `bar_energy` | Bar energy | frame 12x8 | nine | nine-slice, corners 2 px. green
- `bar_progress` | Bar progress | frame 12x8 | nine | nine-slice, corners 2 px. amber
- `tooltip` | Tooltip | frame 24x24 | nine | nine-slice, corners 6 px.
- `input` | Input | frame 24x24 | nine | nine-slice, corners 6 px.
- `scroll_track` | Scroll track | frame 12x24 | nine | nine-slice, corners 4 px.
- `scroll_thumb` | Scroll thumb | frame 12x24 | nine | nine-slice, corners 4 px.
- `speech` | Speech | frame 48x48 | nine | nine-slice, corners 16 px. chat window
- `nameplate` | Nameplate | frame 36x18 | nine | nine-slice, corners 6 px.
- `portrait_frame` | Portrait frame | frame 96x96 | nine | nine-slice, corners 8 px. opening is exactly 80x80
- `logo` | Banana Creek logo | frame 220x90 | still | the two words, hand built in pixels, with a banana leaf. Also readable at half size

### `interface_icon`

16x16, state `icon`: `coin` `pearl` `heart` `heart_half` `heart_empty` `star_bronze` `star_silver` `star_gold` `star_mythic` `energy` `health` `sun` `rain` `storm` `wind` `mist` `moon` `sunrise` `sunset` `festival` `birthday` `mail` `quest_new` `quest_done` `lock` `unlock` `tick` `cross` `plus` `minus` `arrow_left` `arrow_right` `arrow_up` `arrow_down` `close` `menu` `bag` `map` `book` `people` `crafting` `skills` `settings` `sound` `sound_off` `music` `save` `load` `trash_bin` `sort` `search` `eye` `hand` `talk` `walk` `hold` `fullscreen` `warning` `info` `clock` `calendar` `season_bloom` `season_sun` `season_monsoon` `season_harvest` `skill_farming` `skill_fishing` `skill_foraging` `skill_mining` `skill_combat` `skill_cooking` `achievement` `gift` `ring` `pointer` `pointer_hand` `target_corner` `no_place` `yes_place`

### `touch`

- `stick_base` | Stick base | frame 48x48 | still | for thumbs. Clear at a glance, chunky, no perfect circle
- `stick_knob` | Stick knob | frame 48x48 | still | for thumbs. Clear at a glance, chunky, no perfect circle
- `button_use` | Button use | frame 48x48 | still | for thumbs. Clear at a glance, chunky, no perfect circle
- `button_talk` | Button talk | frame 48x48 | still | for thumbs. Clear at a glance, chunky, no perfect circle
- `button_bag` | Button bag | frame 48x48 | still | for thumbs. Clear at a glance, chunky, no perfect circle
- `button_run` | Button run | frame 48x48 | still | for thumbs. Clear at a glance, chunky, no perfect circle

## List 11. Scenes, handiwork, backgrounds, map (batch 9)

### `sky`

- `dawn` | Dawn sky | frame 480x200 | still | uneven pixel bands, repeats sideways. No clouds
- `day` | Day sky | frame 480x200 | still | uneven pixel bands, repeats sideways. No clouds
- `dusk` | Dusk sky | frame 480x200 | still | uneven pixel bands, repeats sideways. No clouds
- `night` | Night sky | frame 480x200 | still | uneven pixel bands, repeats sideways. No clouds
- `storm` | Storm sky | frame 480x200 | still | uneven pixel bands, repeats sideways. No clouds
- `rain` | Rain sky | frame 480x200 | still | uneven pixel bands, repeats sideways. No clouds
- `gold` | Gold sky | frame 480x200 | still | uneven pixel bands, repeats sideways. No clouds
- `cloud_0` | Cloud 1 | frame 96x40 | still | draw light cloud. The game tints it
- `cloud_1` | Cloud 2 | frame 96x40 | still | draw light cloud. The game tints it
- `cloud_2` | Cloud 3 | frame 96x40 | still | draw light cloud. The game tints it
- `cloud_3` | Cloud 4 | frame 96x40 | still | draw light cloud. The game tints it
- `cloud_4` | Cloud 5 | frame 96x40 | still | draw light cloud. The game tints it

### `scene`

- `sun` | Sun | frame 32x32 | still
- `moon` | Moon | frame 32x32 | still
- `stars` | Stars | frame 480x120, 200 ms | play (2 fr) | 2 frames that twinkle
- `sea_strip` | Sea strip | frame 480x64, 200 ms | play (4 fr) | 4 frames
- `far_hills` | Far hills | frame 480x60 | still | repeats sideways
- `near_hills` | Near hills | frame 480x60 | still | repeats sideways
- `far_island` | Far island | frame 160x50 | still
- `palm_frame_left` | Palm frame left | frame 90x200 | still | foreground
- `palm_frame_right` | Palm frame right | frame 90x200 | still | foreground
- `ferry_side` | Ferry side | frame 120x80, 200 ms | play (4 fr) | 4 frames
- `homeward_side` | Homeward side | frame 160x120, 200 ms | play (4 fr) | the old sailing ship, 4 frames
- `homeward_broken` | Homeward broken | frame 160x120 | still
- `lighthouse_far` | Lighthouse far | frame 40x110 | still | dark
- `lighthouse_far_lit` | Lighthouse far lit | frame 40x110 | still | lit
- `bedroom_night` | Bedroom night | frame 300x160 | still | window with night sky, bed at the front, room for the player head
- `voyage_deck` | Voyage deck | frame 300x120 | still | the boat deck you stand on

### `handwork`

- `board` | Board | frame 68x15 | still | shown at double size, so draw at this size.
- `knife` | Knife | frame 11x31 | still | shown at double size, so draw at this size.
- `mortar` | Mortar | frame 43x28 | still | shown at double size, so draw at this size.
- `pestle` | Pestle | frame 9x32 | still | shown at double size, so draw at this size.
- `pot` | Pot | frame 52x33 | still | shown at double size, so draw at this size. open top
- `wok` | Wok | frame 75x20 | still | shown at double size, so draw at this size.
- `bowl` | Bowl | frame 48x24 | still | shown at double size, so draw at this size.
- `glass` | Glass | frame 23x39 | still | shown at double size, so draw at this size. open glass, room inside for the fill
- `leaf` | Leaf | frame 65x22 | still | shown at double size, so draw at this size.
- `tray` | Tray | frame 63x15 | still | shown at double size, so draw at this size.
- `oven` | Oven | frame 65x52 | still | shown at double size, so draw at this size. the mouth is a clear black opening
- `stick` | Stick | frame 71x4 | still | shown at double size, so draw at this size.
- `grill` | Grill | frame 75x25 | still | shown at double size, so draw at this size.
- `anvil` | Anvil | frame 58x30 | still | shown at double size, so draw at this size.
- `hammer` | Hammer | frame 29x15 | still | shown at double size, so draw at this size.
- `furnace` | Furnace | frame 59x58 | still | shown at double size, so draw at this size. the mouth is a clear black opening
- `bellows` | Bellows | frame 30x20 | still | shown at double size, so draw at this size.
- `bucket` | Bucket | frame 42x29 | still | shown at double size, so draw at this size.
- `wheel` | Wheel | frame 46x46 | still | shown at double size, so draw at this size.
- `bench` | Bench | frame 86x13 | still | shown at double size, so draw at this size.
- `plank` | Plank | frame 74x16 | still | shown at double size, so draw at this size.
- `saw` | Saw | frame 56x15 | still | shown at double size, so draw at this size.
- `crate` | Crate | frame 58x31 | still | shown at double size, so draw at this size.
- `loom` | Loom | frame 72x46 | still | shown at double size, so draw at this size.
- `jar` | Jar | frame 30x38 | still | shown at double size, so draw at this size. open glass, room inside for the fill
- `barrel` | Barrel | frame 46x44 | still | shown at double size, so draw at this size.
- `mould` | Mould | frame 56x17 | still | shown at double size, so draw at this size.
- `crank` | Crank | frame 35x35 | still | shown at double size, so draw at this size.
- `bolt` | Bolt | frame 31x31 | still | shown at double size, so draw at this size.
- `shuttle` | Shuttle | frame 19x7 | still | shown at double size, so draw at this size.
- `brush` | Brush | frame 13x26 | still | shown at double size, so draw at this size.
- `ladle` | Ladle | frame 12x37 | still | shown at double size, so draw at this size.
- `jug` | Jug | frame 25x27 | still | shown at double size, so draw at this size.
- `room_kitchen` | Kitchen behind the work | frame 240x100 | still | shown at double size. Calm behind the work, the lowest 28 rows are the table top
- `room_bench` | Bench behind the work | frame 240x100 | still | shown at double size. Calm behind the work, the lowest 28 rows are the table top
- `room_forge` | Forge behind the work | frame 240x100 | still | shown at double size. Calm behind the work, the lowest 28 rows are the table top
- `room_cloth` | Cloth behind the work | frame 240x100 | still | shown at double size. Calm behind the work, the lowest 28 rows are the table top
- `room_lab` | Lab behind the work | frame 240x100 | still | shown at double size. Calm behind the work, the lowest 28 rows are the table top
- `room_yard` | Yard behind the work | frame 240x100 | still | shown at double size. Calm behind the work, the lowest 28 rows are the table top

### `backdrop`

- `village` | Village behind a portrait | frame 80x80 | day sunset night | soft, low contrast. The face must win
- `bandar` | Port behind a portrait | frame 80x80 | day sunset night | soft, low contrast. The face must win
- `stilt` | Driftwood village behind a portrait | frame 80x80 | day sunset night | soft, low contrast. The face must win
- `highland` | Highland behind a portrait | frame 80x80 | day sunset night | soft, low contrast. The face must win
- `padang` | Plains behind a portrait | frame 80x80 | day sunset night | soft, low contrast. The face must win
- `jungle` | Jungle behind a portrait | frame 80x80 | day sunset night | soft, low contrast. The face must win
- `beach` | Beach behind a portrait | frame 80x80 | day sunset night | soft, low contrast. The face must win
- `mountain` | Mountain behind a portrait | frame 80x80 | day sunset night | new
- `mangrove` | Mangrove behind a portrait | frame 80x80 | day sunset night | new
- `coral` | Coral behind a portrait | frame 80x80 | day sunset night | new
- `ember` | Ember behind a portrait | frame 80x80 | day sunset night | new
- `mist` | Mist behind a portrait | frame 80x80 | day sunset night | new
- `city` | City behind a portrait | frame 80x80 | day sunset night | new
- `rig` | Rig behind a portrait | frame 80x80 | day sunset night | new
- `indoors` | Indoors behind a portrait | frame 80x80 | day sunset night | new

### `worldmap`

- `base` | World map | frame 540x236 | still | sea, paper rim, compass, all land with no buildings
- `farm` | Farm on the map | frame 40x32 | open
- `village` | Village on the map | frame 40x32 | open
- `beach` | Beach on the map | frame 40x32 | open
- `jungle` | Jungle on the map | frame 40x32 | open
- `mountain` | Mountain on the map | frame 40x32 | open
- `mangrove` | Mangrove on the map | frame 40x32 | open
- `coral` | Coral on the map | frame 40x32 | open
- `ember` | Ember on the map | frame 40x32 | open
- `mist` | Mist on the map | frame 40x32 | open
- `bandar` | Bandar on the map | frame 40x32 | open
- `stilt` | Stilt on the map | frame 40x32 | open
- `highland` | Highland on the map | frame 40x32 | open
- `padang` | Padang on the map | frame 40x32 | open
- `city` | City on the map | frame 40x32 | open
- `rig` | Rig on the map | frame 40x32 | open
- `lighthouse` | Lighthouse on the map | frame 40x32 | open
- `temple` | Temple on the map | frame 40x32 | open

### `question`

44x30 pictures for the big questions of the story, state `still`.

- `light` | the dark lighthouse over a night sea
- `clock` | a stopped clock
- `door` | a locked old door
- `glass` | the broken glasshouse
- `blue` | a strange blue light out at sea at night
- `roads` | closed roads on a map
- `odd` | something that does not fit
- `land` | the dead land of New Sundown
- `song` | a tune nobody can finish
- `king` | the lost king of the temple
- `smoke` | smoke on the horizon at sea
- `mist` | an island in the mist
