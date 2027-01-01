# Come When You Can

A calm farming game. You leave the city for a farm in an old photograph, wake a teaching robot under the ivy, and bring a village back one building at a time. Made in Godot 4.8 with an ink-and-paint look. The title is a placeholder.

![The Harvest Fair](renders/game/fair.png)

![Everybody who lives here](renders/sheets/cast.png)

Open the folder in Godot 4.8 and press Play.

## Controls

| | Keyboard and mouse | Gamepad |
|---|---|---|
| Walk | WASD or arrows | Left stick |
| Use what you hold | Click or Space | X |
| Talk and open | E or right-click | A |
| Give a gift | G | Y |
| Choose a slot | 1 to 0, or mouse wheel | Shoulder buttons |
| Bag, journal, map | Tab, J, M | |

On a touch screen, drag the circle and use the three buttons. The farm saves when you sleep.

How it compares with Stardew Valley: [BENCHMARK.md](BENCHMARK.md).

## Tests

    godot --headless --path . --script tests/playthrough.gd -- --seed=1
    godot --headless --fixed-fps 30 --path . --script tests/hands_on.gd -- --only=farm
    godot --headless --path . --script tests/map_check.gd

`playthrough` finishes the whole story by the rules. `hands_on` presses the real keys; its parts are opening, farm, village, works, river, feasts, menus and ending. `compare_light` draws the same scene in both renderers.

## Build it

    godot --headless --path . --export-release Web build/web/index.html
    cp fonts/Almendra-Bold.ttf build/web/title.ttf && cp web/cover.jpg build/web/
    godot --headless --path . --export-release Windows build/windows/ComeWhenYouCan.exe

## Film the trailer

`tools/clip.gd` plays and films one shot, and `tools/clip.py` cuts the shots together with the game's own sounds. Repeat the first line for each name in `SHOTS`.

    godot --path . --fixed-fps 30 --resolution 1920x1080 --script tools/clip.gd -- arrive shots/arrive
    python tools/clip.py shots trailer.mp4

## Change the art or sound

The people, animals and hand tools are drawings. `tools/cast/portraits.py` holds the speaking portraits and `figures.py` the jointed figures that walk about. After changing one:

    pip install skia-python pillow numpy
    python tools/cast/pack.py

Buildings, trees and everything else are modelled in code, then baked so the game loads quickly:

    godot --headless --path . res://scenes/bake.tscn -- --models --only=cottage
    godot --path . res://scenes/bake.tscn -- --icons
    godot --path . --script tools/pictures.gd
    python tools/make_audio.py

## Where things are

- `src/game/db.gd`, `story.gd`, `map.gd`: items, words and the valley
- `src/game/game.gd`: every rule, with no drawing in it
- `src/game/world.gd`, `works_view.gd`, `ui.gd`, `main.gd`: what you see and press
- `src/game/actor.gd`: how a drawn figure walks, turns and swings a tool
- `src/props.gd`, `crops.gd`, `places.gd`, `farm_items.gd`: the models
- `shaders/`: paint, outlines, ground and river

## The first art sheets

The 40 models the game grew from are in `renders/sheets/` and `renders/sprites/`. The modelled people there were replaced by the drawn cast. Open `scenes/viewer.tscn` to turn them round under day, dusk and night light. `raylib/relight.py` shows the same models lit in raylib.

Fonts are Almendra and Alegreya Sans, under the SIL Open Font License (see `fonts/`).
