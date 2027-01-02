---
name: theme-park-art
description: The art style of the theme park game (World Fair, folder theme-park/) and how to draw in it. Use it whenever you draw, redraw, recolour, animate or review anything for the theme park - rides, shops, games, guests, staff, mascots, trees, decorations, paths, buses, icons, maps - and whenever the owner says a picture looks old, flat, cheap or like a template. This is the theme park's own copy; Banana Creek 2 has another skill and must not be touched.
---

# Drawing for the theme park

This skill began on 2 January 2027 as a copy of Banana Creek 2's art skill. From here on it belongs to the theme park alone. **Never change anything in `pulau-senja/`, on branch `banana-creek-v2`, or in Banana Creek's skill.** Need something from there? Read it, copy it here.

The owner's words, they hold for everything:
- "act like a real artist that take its time to really work on an asset. Not like a template robot that mass produce"
- "All item size must be logically ratio-ed"
- "it look too bright colour like kindergarten game" (when colour strength was simply turned up)
- For this game: as many things as possible, from every country, also the smallest, also the ones nobody has recognised; the same style as Banana Creek 2; not a copy of the old theme park games.
- **People: do not look at Banana Creek's people.** They are old drawings. Ours are made from these rules alone.

Look at the sheets in `theme-park/docs/sheets/` first. That is the level. Nothing below it goes in.

## The look
1. **Dots you can see.** No blur, no half-clear edges, no smoothing. A tile is 32. **One dot size for the whole park:** a grown guest is about 36 dots high, a child 28, a mascot 48, a stall 80 to 130, a ride 150 to 280. (Banana Creek draws people at 76; a park is seen from further away.)
2. **Seen from the front and a little from above.** Round platforms are flat ellipses (height about .28 of the width).
3. **Light from the upper left.** First the large form, then the parts, then the dots.
4. **Ramps of seven colours, and the colour turns:** light goes to yellow, shade to violet, wine red or teal. Only the last step is pale. All ramps are in `fair.py` (RED, TEAL, WOOD, STONE ...). Do not invent a colour inside a drawing; add a ramp.
5. **No black.** The dark line is the thing's own colour, very dark (`Ramp.line`).
6. **One dark line round each part that stands free;** inside a part use `'soft'` or no line. Many tiny parts with full lines turn to mud.
7. **Ground light and calm, things in the middle.**
8. **You must know what it is in one second** at real size.
9. **Another colour is not another drawing.** Each ride has its own body, its own movement and its own way of carrying people.
10. **One small true story per thing:** a cheese between the shields of the longship, a cat in the stone chimney, the bear nobody has won for eleven years. One or two, not ten.
11. **No copies.** No pictures, names or characters from other games, films or parks. No round black mouse ears.

## Respect
Rides come from what people really do there: a festival, a boat, a toy, a craft, a way to travel. Nothing holy becomes a ride, nobody is the joke, no flags of disputed places, no politics. Write only what is true.

## How a ride is made
`theme-park/art/rides/*.py`, one function a ride, one line above it that says what makes it itself. It takes `t` from 0 to 1 (one round) and must end where it began. Draw from back to front: far guests, middle, near guests.

| For | Brush in `fair.py` |
|---|---|
| any round body: cup, dome, tent, tower, barrel, balloon, skirt | `e.lathe(cx, foot, [(radius, height), ...], ramp or [ramps], tilt, fields, turn)`; `pat=` paints on it and turns with it |
| thick soft lines: snakes, slides, arms, necks, tails | `e.tube(points, width or f(u), ramp, stripe=, belly=, tex=)` |
| poles, beams, plates, balls | `e.beam`, `e.poly`, `e.box`, `e.ball` |
| surfaces | `bricks planks tiles thatch scales quilt rough grain` as `tex=` |
| platforms, water, stages | `deck`, `pool`, `waterbox`, `base`, `steps`, `rail` |
| coasters | `loop` or `curve` for the line, `track`, `train(e, C, t, cars, gap, draw)` |
| boats, roofs, lanterns, flags, lamps, leaves | `hull`, `roof`, `lantern`, `e.flag`, `e.bunt`, `e.bulbs`, `blob` |
| somebody in a seat | `rider(e, x, lap, seed, 'up' / 'hold' / 'wave')` |
| a part that turns with its guests | `loc(x, y, angle)` gives the place; for a whole figure draw it on a small `Fair` and rotate the image |
| letters | `word`, `sign` |

`theme-park/art/brushes/` is the reserve: Banana Creek's brushes as they were. Only `easel.py` is in use.

People: `park/people.py`. A person is one line in `FOLK` (skin, hair, style, top, lower part, colours, extras). Shops, games, houses: `park/shops.py`. Trees and decoration: `park/deco.py`. Paths: `park/ground.py` (a path knows its neighbours, 16 pictures each). Icons: `park/items.py`, 26 dots square.

## The way of working, for every single thing
Run these in `theme-park/art/`.
1. Think of the real one. Write its line.
2. Draw it. Look at it large: `OUT=look.png python3 look.py rides/asia.py wau -z 3`, and moving: `-f 4`.
3. Say what is wrong and put it right. The first try is never good enough.
4. Add it to `catalog.py` (name, place, frames: 16 for a turning ride, 48 for anything that travels along a track).
5. `python3 export.py` (draws only what changed), `python3 layout.py`, then look at it in the running park, by day and at night, next to its neighbours.
6. Show the owner a moving sheet: `python3 sheet.py ../docs/sheets/NAME.gif 'TITLE' 4 1 334 276 ride ride ...`
7. Commit and push. What is not in git is lost.

## Faults we have already made
- Things cut off at the edge of the canvas: cars that hang outside a loop, crowns, straws. Leave 30 dots.
- Guests sunk into their cup: the lap is at the rim, not at the foot.
- Turning bodies show their back at the start: `turn` 0 looks at us.
- Wings and arms drawn as sausages: a wing is a `poly` with feathers.
- An arm in front of the face of an animal that is the whole joke.
- Something hanging from nothing. Every rope has a beam, every bench an arm.
- A word behind a wheel.
- Noise in a tile repeats as a pattern. Tiles are nearly flat.

## Never say
"Drawn by hand": the drawings are programs, one by one. And never say it looks right before you have seen it in the running park.
