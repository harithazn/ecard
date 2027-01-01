# Cosy farm prototype: art sets

Forty models built in code with an ink-and-paint look, in four sets of ten. Needs Godot 4.8.

- `renders/sheets/`: one sheet per set (tools, folk, crops, places)
- `renders/sprites/`: every model as a transparent PNG
- `data/catalog.json`: names, notes, groups and colours used on the sheets

## Look at the models live

Open the folder in Godot and press Play.

- Left and right: change item
- Up and down: change set
- 1, 2, 3: day, dusk, night
- Drag, or A and D: turn the model

## Rebuild the images

    godot --path . res://scenes/render_items.tscn -- --size=1000
    godot --path . res://scenes/sheet.tscn

Add `--sheet=folk` to either one to do a single set.

## The same models in raylib

    godot --path . res://scenes/render_items.tscn -- --glb
    pip install raylib
    python raylib/relight.py --sheet places

## Where things are

- `src/farm_items.gd`, `folk.gd`, `crops.gd`, `places.gd`: the models
- `src/mesh_kit.gd`: bevelled shapes, outlines and the colour palette
- `src/stage.gd`: lights for each time of day, and the game camera
- `shaders/ink_paint.gdshader`: flat paint tones, hard shadow edges, rim light

Fonts are Almendra and Alegreya Sans, both under the SIL Open Font License (see `fonts/`).
