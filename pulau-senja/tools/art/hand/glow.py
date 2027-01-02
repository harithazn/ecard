# What shines at night, cut out of the drawing itself, so that it can never stand beside the lamp it belongs to. NIGHT as in plaza.py
import numpy as np
from PIL import Image
import bits, plaza, rig, shore, bread, fest, lost
HOT = {c for m in (bits, plaza, rig, shore, bread, fest, lost) for n in ('GLOW', 'PANE', 'AMBER', 'EMBER', 'FLAME') if hasattr(m, n) for c in getattr(m, n)[1:]}
class lit:  # only the dots of these colours, inside these boxes (x0, y0, x1, y1)
    def __init__(s, f, *boxes, also=(), only=None): s.f, s.b, s.c = f, boxes, set(only or HOT) | set(also)
    def __call__(s): return s
    def image(s):
        a = np.array(s.f().image().convert('RGBA')); C = np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in s.c]); k = a[..., 0].astype(int) << 16 | a[..., 1].astype(int) << 8 | a[..., 2]; m = np.isin(k, C[:, 0] << 16 | C[:, 1] << 8 | C[:, 2]) & (a[..., 3] > 0); b = np.zeros_like(m)
        for x0, y0, x1, y1 in s.b: b[y0:y1, x0:x1] = True
        a[~(m & b)] = 0; assert a[..., 3].any(), s.f; return Image.fromarray(a, 'RGBA')
NIGHT = {
    'umbrlamp': (lit(lost.umbrlamp, (30, 34, 47, 53)), []), 'lightjar': (lit(lost.lightjar, (13, 20, 44, 60)), []), 'keytree': (lit(lost.keytree, (76, 112, 84, 119)), []),
    'lostclock': (lit(lost.lostclock, (28, 27, 57, 56), only=lost.CANV), []), 'ticketboat': (lit(lost.ferry, (162, 38, 175, 56)), [[64, -76, 0, 70]]),
    'bigoven1': (lit(bread.oven1, (40, 60, 84, 91), (76, 116, 92, 132)), [[0, -66, 0, 170]]), 'offer': (lit(bread.offer, (0, 0, 144, 44), only=rig.FLAME), [[-48, -52, 0, 70], [48, -52, 0, 70]]),
    'longtable': (lit(fest.longtable, (0, 0, 999, 60), only=rig.FLAME), [[0, -50, 0, 130]]),
    'buoy0': (lit(shore.buoy0, (10, 2, 23, 14)), [[0, -34, 0, 60]]), 'buoy1': (lit(shore.buoy1, (10, 2, 23, 14)), [[0, -34, 0, 60]])}
