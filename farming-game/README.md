# Cosy farm prototype: tools and machines

Ten farm items modelled in code, with an ink-and-paint look. Needs Godot 4.8.

- `renders/item_sheet.png`: the sheet
- `renders/sprites/`: each item as a transparent PNG
- `data/items.json`: names, sizes, materials and rules text used on the sheet

## Look at the items live

Open the folder in Godot and press Play. Left and right change item, 1 2 3 switch day, dusk and night, drag to turn.

## Rebuild the images

    godot --path . res://scenes/render_items.tscn -- --size=1000
    godot --path . res://scenes/sheet.tscn

## The same models in raylib

    godot --path . res://scenes/render_items.tscn -- --glb
    pip install raylib
    python raylib/relight.py

## Where things are

- `src/farm_items.gd`: the ten items
- `src/mesh_kit.gd`: bevelled shapes, outlines and the colour palette
- `src/stage.gd`: lights for each time of day, and the game camera
- `shaders/ink_paint.gdshader`: flat paint tones, hard shadow edges, rim light

Fonts are Almendra and Alegreya Sans, both under the SIL Open Font License (see `fonts/`).
