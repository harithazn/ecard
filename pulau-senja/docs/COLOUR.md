# The colour style of Banana Creek 2

A TEST so far. The game itself is unchanged until the owner says yes. Program: `tools/style/style.page.js` (`STY.pic(canvas, kind)`, `STY.on()` puts it over the running game). One example was shown to the owner on 2 January 2027.

How it was found: 43,063 pictures of the benchmark (335 files) and 3,797 of ours were measured one by one with the same ruler: light, strength, hue, steps, outline, direction of the light, size of the patches. L is how light a colour looks (0 to 100), C how strong it is (0 to about 30), hue in degrees (30 red-brown, 60 orange, 100 yellow, 140 green, 260 blue, 340 pink).

**What was already good:** our shapes, the size of the one-colour patches, light from the top, and how far a colour turns from shade to light. Nothing has to be drawn again for this style.

**What was wrong**
- The line round a thing was nearly the same purple-black everywhere (L 23, C 4).
- It ran round 80 to 87 % of every thing. The benchmark leaves it out on about a third.
- The light end of a colour went pale. In the benchmark it is the strongest.
- Far too many colours: 30 to 50 in a plant, hundreds in a house.
- The grass was darker and busier (L 57, spread 11) than what stands on it.

## The rules
1. **No black.** The darkest dot is L 21 and has a colour.
2. **Things in the middle, ground light.** Body of a thing L 45 to 58. Grass L 62 to 70, spread about 6. So everything stands out from the ground. Only yellow may stay very light in large parts.
3. **Shade cool, light warm.** Green goes from hue 150 to 126, red and orange from plum to gold, blue from violet to cyan.
4. **The light end keeps its colour.** Strength rises from about 7 in the shade to 17 in the light, and falls only in the last highlight.
5. **The line is the colour inside it, darker and turned a step.**
   - Light inside gives a lighter line: inside 30 makes 28, 45 makes 33, 60 makes 38, 75 makes 45.
   - Strength a little over half of what is inside, from 4.5 to 11.
   - Turn: red and orange 14 to 24 towards plum, green 10 to 14 towards teal, blue 14 towards violet.
   - The lit top is 3 lighter, the bottom 4 darker.
   - Where a long lit top edge is, the middle of the line is left out.
   - Stone, white and grey things all have the same plum line.
   - Between a pink flower and a green leaf there is never a mixed brown line: each dot takes the nearest material alone.
   - Bars and seams inside a thing stay dark (L 32 or less). Eyes, seeds and buttons are not lines and stay as they are.
   - People, animals and monsters: closed line, L 30 to 35. Houses: L 23 to 37. Trees: L 24 to 38.
6. **Few colours, by material.** Two steps that look almost the same become one; there is NO fixed number of colours for a picture (a fixed number made roofs flat and ate small things). Two materials never melt into one. What stands out from its surroundings (an eye, a button, a handle, a flag, a mushroom on a stump) always stays. The dark of an eye stays dark.
7. **Calm ground.** Grass and sand have half the contrast they had. No grey dots in the grass.
8. **No dither. No extra strength all over.** Turning everything up looked like a kindergarten.

## Still to do before it can go into the game
- Autumn and winter ground need their own rule (autumn sand turns grey at night).
- The dye codes in furniture (green 255) must not be touched.
- Do it once on the sheets in `art/` and in the colour lists of the code, not while the game runs: a big house takes up to a second.
- Player colours, faces, menus.

## Where this is used now
By hand, in `tools/art/hand/`: every ramp there follows the rules above (6 or 7 steps, light turning yellow, shade turning violet or wine red, a coloured dark line, lines inside a body softer than the line against the world). `tools/style/ramps.page.js` holds the measured numbers; it shows where a colour should go and is not put over the game.
