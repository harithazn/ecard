# World Fair (working title), the theme park

A theme park builder in the style of Banana Creek 2. **So far: the art, and a test park that runs.** The rules of the game are still open.
Branch `claude/pensive-heisenberg-r5zjp7`, folder `theme-park/`. It has nothing to do with Banana Creek 2 (`pulau-senja/`, another branch): never change anything there.

Before you draw: the skill `theme-park-art` in `.claude/skills/`.

## What is here
| | |
|---|---|
| 102 rides, all moving | `assets/ride` |
| 14 shops, 5 games, 7 houses (gate, toilets, first aid, workshop ...) | `assets/shop`, `game`, `house` |
| 32 guests, 6 staff, 4 mascots: four directions, walk, stand, cheer | `assets/guest`, `staff`, `mascot` |
| 12 trees, 31 decorations, 5 vehicles | `assets/tree`, `deco`, `car` |
| 15 paths (16 joining tiles each), grass, water | `assets/ground` |
| 28 icons (food, toys, moods) | `assets/item` |
| A world map with 32 places for land | `assets/map` |
| The list of everything, for any engine | `assets/park.json`, `assets/park.tsv` |
| Sheets to look at | `docs/sheets` |

## Start
```
pip install numpy pillow scipy
cd art && python3 export.py && python3 layout.py      # pictures and the test park; only what changed is drawn
sh raylib/build.sh /path/to/raylib && raylib/fair      # raylib 5.5
godot --path godot                                     # Godot 4.5
python3 web/pack.py && cd web && python3 -m http.server # the page for the phone
```
Drag or arrows: move. Wheel or pinch: zoom. Click a ride: its name. Tab: night. Space: stop.

A sheet has its frames in a grid, `cols` wide. `footx, footy` is where the thing touches the ground. Guests: rows down, left, right, up; columns four steps, stand, cheer.
To export a game from Godot, copy `assets/` into `godot/assets` first; while working it reads `../assets`.

## Open
- Name of the game. How one earns, builds and loses. How land in other countries works.
- Seasons and snow, opening and breaking down of rides, litter, queues, building steps.
- Sound: nothing yet.
- Nobody has tried it on a real phone or PC yet; it was checked in a test machine without a screen.
- The world map comes from Natural Earth (public domain).
