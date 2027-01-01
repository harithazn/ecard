"""Lays the painted styles out on one labelled sheet.

    python tools/styles/sheet.py folder-of-passes painted-folder out.png
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STYLES = [
    ("pixels", "16-bit pixel art", "Small grid, fixed palette. Closest to Stardew"),
    ("papercut", "Paper cut-out", "Stacked card with soft shadows"),
    ("watercolour", "Pencil and watercolour", "Washes on paper, like a picture book"),
    ("gouache", "Gouache painting", "No outlines, every shape a brush mark"),
    ("diorama", "Toy model", "Felt grass, soft lamp, shallow focus"),
    ("clear_line", "Clear-line comic", "One even pen line and flat tints"),
    ("woodblock", "Woodblock print", "Few muted inks and wood grain"),
    ("riso", "Three-ink print", "Pink, blue and yellow dots, slightly misaligned"),
    ("linocut", "Linocut", "Black, paper and one red"),
    ("early3d", "1997 console", "Chunky textures, fog and scan lines"),
]


def main(src, painted, out):
    W, IH, CAP, GAP, EDGE = 1180, 664, 118, 40, 60
    wide = EDGE * 2 + W * 2 + GAP
    top = 190
    sheet = Image.new("RGB", (wide, top + 5 * (IH + CAP + GAP) + EDGE - GAP), "#f4f1ea")
    d = ImageDraw.Draw(sheet)
    title = ImageFont.truetype(f"{ROOT}/fonts/Almendra-Bold.ttf", 92)
    name = ImageFont.truetype(f"{ROOT}/fonts/Almendra-Bold.ttf", 50)
    text = ImageFont.truetype(f"{ROOT}/fonts/AlegreyaSans-Medium.ttf", 34)
    d.text((EDGE, 48), "One farm, ten ways", font=title, fill="#1d1826")
    for i, (k, n, t) in enumerate(STYLES):
        x, y = EDGE + (i % 2) * (W + GAP), top + (i // 2) * (IH + CAP + GAP)
        sheet.paste(Image.open(f"{painted}/{k}.png").convert("RGB").resize((W, IH), Image.LANCZOS), (x, y))
        d.text((x, y + IH + 8), f"{i + 1}. {n}", font=name, fill="#1d1826")
        d.text((x, y + IH + 66), t, font=text, fill="#4c4658")
    sheet.save(out)


if __name__ == "__main__":
    main(*sys.argv[1:4])
