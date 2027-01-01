"""Draws the whole cast and packs it for the game.

    python tools/cast/pack.py        (needs skia-python, pillow, numpy)

Writes baked/cast.png and cast.json (the walking figures, animals and tools), baked/face_*.png (the portraits)
and renders/sheets/cast.png (everybody together, for looking at).
"""
import json
import os
from multiprocessing import Pool
from PIL import Image
import figures
import portraits

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SCALE = 0.8
OUT = os.environ.get("CAST_OUT")  # somewhere else to put the figures, leaving the game alone
PAD = 6
TOOLS = ["sickle", "hoe", "can", "axe", "pick", "rod"]
# where a hand ends up, measured from its shoulder, in the base frame
ARM = {"newcomer": 112, "baker": 112, "carpenter": 116, "smith": 126, "cook": 104, "fisher": 110, "gardener": 108, "librarian": 124, "shopkeeper": 114, "robot": 116}


def crop(im):
    box = im.getbbox()
    return im.crop(box), box[:2]


def draw(job):
    kind, n = job
    if kind == "who":
        d = figures.CAST[n]()
        pins = {k: d.pin(k) for k in d.pivot}
        if n in ARM:
            k = ARM[n]
            bend = 0.0 if n == "robot" else 0.34
            x, y = pins["ArmR"]
            pins["Hand"] = (x + bend * k * 0.60 * d.size, y + (k + 12) * d.size)
        sheet = None if n in ("hen", "goat") else figures.stand(d, "F", figures.POSE[n])
        return job, {k: crop(v) for k, v in d.parts.items()}, pins, sheet
    if kind == "tool":
        return job, {"F": crop(figures.tool(*n))}, {"Grip": (200 + figures.LEFT, 300 + figures.TOP)}, None
    return job, portraits.CAST[n](), None, None


def main():
    jobs = [("who", n) for n in figures.CAST] + [("tool", (t, i)) for t in TOOLS for i in range(4)] + [("face", n) for n in portraits.CAST if not OUT]
    with Pool(4) as pool:
        made = pool.map(draw, jobs, 1)
    pieces, book, stands, faces = [], {}, {}, {}
    for (kind, n), parts, pins, sheet in made:
        if kind == "face":
            faces[n] = parts
            parts.resize((532, 630), Image.LANCZOS).save(f"{ROOT}/baked/face_{n}.png")
            continue
        name = f"tool_{n[0]}_{n[1]}" if kind == "tool" else n
        book[name] = {"pins": {k: [round(v[0], 1), round(v[1], 1)] for k, v in pins.items()}, "parts": {}}
        if kind == "who":
            book[name]["pose"] = figures.POSE[n]
            stands[n] = sheet
        for part, (im, at) in parts.items():
            small = im.resize((max(1, round(im.width * SCALE)), max(1, round(im.height * SCALE))), Image.LANCZOS)
            pieces.append((small, name, part, at, im.size))
    pieces.sort(key=lambda q: -q[0].height)
    wide, x, y, row = 2048, PAD, PAD, 0
    spots = []
    for im, *_ in pieces:
        if x + im.width + PAD > wide:
            x, y, row = PAD, y + row + PAD, 0
        spots.append((x, y))
        x += im.width + PAD
        row = max(row, im.height)
    tall = 1024
    while tall < y + row + PAD:
        tall += 256
    atlas = Image.new("RGBA", (wide, tall), (21, 11, 28, 0))
    for (im, name, part, at, size), (px, py) in zip(pieces, spots):
        atlas.paste(im, (px, py))
        book[name]["parts"][part] = [px, py, im.width, im.height, at[0], at[1], size[0], size[1]]
    to = OUT or f"{ROOT}/baked"
    atlas.save(f"{to}/cast.png", optimize=True)
    json.dump({"size": [wide, tall], "foot": [200 + figures.LEFT, 490 + figures.TOP], "cast": book}, open(f"{to}/cast.json", "w"))
    print("atlas", atlas.size, "pieces", len(pieces))
    if OUT:
        return

    people = [n for n in portraits.CAST if n != "bot"]
    sheet = Image.new("RGB", (2500, 2000), "#3b2a63")
    for i, n in enumerate(people):
        cx, cy = i % 5 * 500, i // 5 * 1000
        tile = Image.new("RGB", (500, 1000), ["#4a3a78", "#8a3d4e", "#2f6a72", "#a85a34", "#5a3a6c"][(i + i // 5 * 2) % 5])
        a = faces[n].resize((500, 592), Image.LANCZOS)
        tile.paste(a, (0, 20), a)
        tile.paste("#150b1c", (0, 612, 500, 620))
        b = stands[n].resize((304, 380), Image.LANCZOS)
        tile.paste(b, (98, 618), b)
        sheet.paste(tile, (cx, cy))
    sheet.save(f"{ROOT}/renders/sheets/cast.png")


if __name__ == "__main__":
    main()
