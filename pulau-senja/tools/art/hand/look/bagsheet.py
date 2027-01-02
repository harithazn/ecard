# All bag pictures of some modules on one sheet.  OUT=/full/path.png python3 look/bagsheet.py "TITLE" ZOOM COLS harvest:"The harvest" packets:"Seeds" ...
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from importlib import import_module
import numpy as np; from PIL import Image, ImageDraw, ImageFont
from harvest import bag
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
title, z, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); cell = 28 * z + 8; G = []
for a in sys.argv[4:]: k, t = a.split(':'); m = import_module(k); G.append((t, [np.array(bag(f)()) for f in m.ALL.values()]))
H = 96 + sum(44 + -(-len(P) // cols) * cell + 14 for _, P in G); im = Image.new('RGB', (cols * cell + 40, H), (36, 44, 52)); d = ImageDraw.Draw(im); d.text((24, 22), title, font=F(34), fill=(255, 236, 196)); y = 84
for t, P in G:
    d.text((24, y), f'{t}  ({len(P)})', font=F(20), fill=(200, 176, 132)); y += 34
    for i, p in enumerate(P):
        x0, y0 = 20 + i % cols * cell, y + i // cols * cell; d.rectangle([x0 + 2, y0 + 2, x0 + cell - 3, y0 + cell - 3], fill=(226, 200, 156)); q = Image.fromarray(p.astype('uint8')).convert('RGBA'); q = q.resize((q.width * z, q.height * z), 0); im.paste(q, (x0 + (cell - q.width) // 2, y0 + (cell - q.height) // 2), q)
    y += -(-len(P) // cols) * cell + 24
im.crop((0, 0, im.width, y)).save(os.environ['OUT']); print(im.width, y, sum(len(P) for _, P in G))
