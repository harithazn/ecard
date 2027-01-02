# What houses are built of: roofs, walls, windows, doors, porches, chimneys. Only the brush: what a house is like stands in the file of its street.
# A house stands with its left wall at x = ax and its foot at y = f, as the game wants it. A door is higher than a grown-up (76 dots).
from home9 import *
from woods import *
from orchard import whites, leaf_at
from timber import bark
from home9 import SUN, LEAF, CARROT, ROSEC, COBALT, CANV, CVL, OAK, OL, TEAL, TL, BRASS, BRL, IRON, IL
OLDT = ['34081c', '5c1426', '8c2428', 'c03c2c', 'dc6438', 'f09858', 'fcd098']; TERRA = ['3c0c24', '6c1428', 'a4242c', 'd43c30', 'f0643c', 'fc9c64', 'fcd4a0']; RFL = '22081c'
WHT = ['4a4468', '77708e', 'a89ea8', 'cfc4bc', 'ebe2cc', 'f9f4de', 'fffef4']; WHL = '2a2038'; TRIM = ['544c74', '847ca0', 'b4acbc', 'dcd4d0', 'f4ecdc', 'fffaec', 'ffffff']
STN = ['2c2834', '4a444c', '6c6466', '8e8480', 'b0a698', 'cec6b0', 'ece8d4']; STL = '1a1620'; WINE = ['38081c', '641024', '941c2c', 'c0342c', 'dc5c3c', 'f0906c', 'fcd0a4']; WNL = '20041a'
IVYG = ['0c2a30', '14483c', '226c40', '3c9444', '68b84c', 'a0dc5c', 'd8f48c']; DECK = ['3c2030', '64383c', '945844', 'bc8054', 'd8a870', 'eccc98', 'fcecc4']; DKL = '24101c'
SKYG = ['183454', '245480', '3884b0', '60b4d4', '98dcec', 'd0f4f8', 'ffffff']; WARMG = ['9c4818', 'd07824', 'f0a830', 'fcd050', 'fce88c', 'fff8c8', 'ffffff']
DUSK = [0]  # 1: the lamps are lit. Glass and lanterns are painted warm, and only they are kept (see night)
def box_(e, x0, y0, x1, y1): X, Y = e.grid(); return (X > x0) & (X < x1) & (Y > y0) & (Y < y1)
def keep(e, m): e.__dict__.setdefault('warm', []).append((m.copy(), e.c.copy())) if DUSK[0] else None
def night(f):  # the same house in the evening, and of it only what shines
    def g():
        DUSK[0] = 1
        try: e = f()
        finally: DUSK[0] = 0
        k = np.zeros_like(e.a)
        for m, c in e.__dict__.get('warm', []): k |= m & (e.c == c).all(-1)
        e.a &= k; return e
    return g
def hsh(e, sd, z=1.): return val(e.w, e.h, z, sd)
# ---- roofs. V: dots down the slope, U: dots across it. kind: scale (round shingles), barrel (bent clay tiles), shake (split wood, no two as wide), slate, thatch, tin
def roof(e, m, V, U, kind, R, line=RFL, rh=10, tw=11, seed=1, l=0., odd=None, some=.07, moss_=0.):
    g = np.random.default_rng(seed); own = g.random((97, 97)); own2 = g.random((97, 97)); r = np.floor(V / rh).astype(int); v = V / rh - r; X, Y = e.grid(); n = hsh(e, seed + 3, 9)
    if kind in ('shake', 'slate'):
        c = np.zeros_like(r); s = np.zeros_like(v); w = np.ones_like(v) * tw
        for k in np.unique(r[m]):
            W = tw * (.62 + .8 * np.random.default_rng(seed * 977 + int(k) + 400).random(90)); B = np.cumsum(W) - 60; z = (r == k) & m; j = np.clip(np.searchsorted(B, U[z] - U[m].min()), 1, 88); c[z] = j; w[z] = W[j]; s[z] = (U[z] - U[m].min() - B[j - 1]) / W[j] - .5
    else: q = U / tw + (r % 2) * .5 * (kind == 'scale'); c = np.floor(q).astype(int); s = q - c - .5; w = tw
    o, o2 = own[r % 97, c % 97], own2[r % 97, c % 97]; L = .60 + l + .10 * (n - .5)
    if kind == 'thatch':
        st = hsh(e, seed + 5, 1)[np.clip((v * 2 + r * 5).astype(int), 0, e.h - 1), np.clip((U + 300).astype(int) % e.w, 0, e.w - 1)]; rag = hsh(e, seed + 6, 2)[np.clip(r * 7 % e.h, 0, e.h - 1), np.clip((U + 300).astype(int) % e.w, 0, e.w - 1)]; ed = .96 - .42 * rag; low = v > ed; L += .30 * (st - .5) + .12 * ((ed - v) < .28) - .18 * (v < .16); L = np.where(low, .20 + l + .3 * st, L)
    elif kind == 'tin':
        p = (U / 5.) % 1; L += .18 * np.cos((p - .3) * 2 * np.pi) + .08 * (own[(V / rh).astype(int) % 97, (U / tw).astype(int) % 97] - .5); low = (V % rh) > rh - 1.1; L = np.where(low, L - .26, L) + .10 * ((V % rh) < 1.4)
    else:
        drop = {'scale': .40, 'barrel': .26, 'shake': 0, 'slate': 0}[kind] * (2 * s) ** 2; ed = 1.02 - drop - ({'shake': .24, 'slate': .10}.get(kind, .05) * o2); low = v > ed; L += .26 * (o - .5) - .20 * (v < .20) + .13 * ((ed - v) < .24) - .14 * s
        if kind == 'barrel': L += .13 - 1.25 * (s + .15) ** 2 - .16 * (np.abs(s) > .41)
        if kind == 'shake': st = hsh(e, seed + 5, 1)[(r * 7) % e.h, (U + 300).astype(int) % e.w]; L += .16 * (st - .5)
        L = np.where(low, .17 + l * .6 + .05 * o, L); L = np.where(((.5 - np.abs(s)) * w < .62) & (kind != 'barrel'), np.minimum(L - .24, .36), L)
    e.paint(m, L, R, CUT, line=None)
    if odd: z = m & (own2[(r * 3) % 97, (c * 5) % 97] < some) & ~low; e.paint(z, L, odd, CUT, line=None)
    if moss_: z = m & (hsh(e, seed + 11, 5) > 1 - moss_) & ~low; e.paint(z, L - .04, MOSSY, CUT, line=None)
    rim(e, m, line); return m
def slope(e, x0, x1, y0, y1, kind, R, line=RFL, lean=6, l=0., **k):  # a roof seen from its long side: ridge at y0, eaves at y1. lean: how much narrower it is at the ridge
    X, Y = e.grid(); t = (Y - y0) / (y1 - y0); m = (t > 0) & (t < 1) & (X > x0 + lean * (1 - t)) & (X < x1 - lean * (1 - t)); return roof(e, m, Y - y0, X - x0, kind, R, line, l=l + .10 - .22 * (X - x0) / (x1 - x0) - .04 * t, **k)
def gable(e, c, ya, x0, x1, ye, D, kind, R, l=0., **k):  # a roof seen from its narrow side: top at (c, ya), eaves at x0 and x1 at height ye, D deep. Draw it before the wall below it
    X, Y = e.grid(); fr = ya + np.where(X < c, (c - X) / (c - x0), (X - c) / (x1 - c)) * (ye - ya); m = (X > x0) & (X < x1) & (Y < fr) & (Y > fr - D); s = np.hypot(1, (ye - ya) / (c - x0)); roof(e, m, np.abs(X - c) * s, fr - Y, kind, R, l=l + np.where(X < c, .08, -.14) - .10 * (np.abs(X - c) < 2.4) * (X > c), **k); return fr
def barge(e, c, ya, x0, x1, ye, R=TRIM, line=WHL, th=6, l=0., lace=0):  # the board that closes the roof at the front
    X, Y = e.grid(); fr = ya + np.where(X < c, (c - X) / (c - x0), (X - c) / (x1 - c)) * (ye - ya); q = Y - fr; b = th + (2.2 * np.abs(np.sin(X * np.pi / 7)) if lace else 0); m = (X > x0 - 1) & (X < x1 + 1) & (q > -2) & (q < b); e.paint(m, .74 + l - np.where(X < c, 0, .16) - .22 * (q > th * .56) + .12 * (q < .2), R, CUT, line=None); rim(e, m, line)
    if lace: e.dots([(x, np.interp(x, [x0, c, x1], [ye, ya, ye]) + th - .5) for x in np.arange(x0 + 3.5, x1, 7)], R[1])
    return m
def eaves(e, x0, x1, y, R=TRIM, line=WHL, th=6, l=0., lace=0):  # the board under a long roof
    X, Y = e.grid(); q = Y - y; b = th + (2.4 * np.abs(np.sin((X - x0) * np.pi / 8)) if lace else 0); m = (X > x0) & (X < x1) & (q > -1) & (q < b); e.paint(m, .76 + l - .16 * (X - x0) / (x1 - x0) - .22 * (q > th * .55), R, CUT, line=None); rim(e, m, line); return m
def under(e, m, y, d, R, by=2):  # the shade of the roof on the wall: y may be a line
    X, Y = e.grid(); q = Y - y; w = 1.4 * np.sin(X * .21); shade(e, m & (q > -3) & (q < d + w), R, by); shade(e, m & (q >= d + w) & (q < d + w + 2), R, 1)
def ridge(e, x0, x1, y, R=TERRA, line=RFL, w=11, h=3.6, l=0.):  # bent tiles that ride on the top of a long roof
    X, Y = e.grid(); n = max(1, round((x1 - x0) / w)); q = (X - x0) / (x1 - x0) * n; s = q % 1 - .5; m = (X > x0) & (X < x1) & (np.abs(Y - y) < h + .9 * (s > .26)); e.paint(m, .72 + l - .18 * (X - x0) / (x1 - x0) - .12 * (Y - y + h * .4) / h * 1.4 - .16 * (s < -.36) + .08 * (s > .26), R, CUT, line=None); rim(e, m, line); e.c[m & (np.abs(s + .44) * w < .6)] = rgb(R[0])
def ridgev(e, c, y0, y1, R=TERRA, line=RFL, w=4.4, h=10, l=0.):  # the same, on a roof that runs away from us
    X, Y = e.grid(); n = max(1, round((y1 - y0) / h)); q = (Y - y0) / (y1 - y0) * n; t = q % 1; b = w - .6 + 1.1 * (t > .72); m = (np.abs(X - c) < b) & (Y > y0 - 2) & (Y < y1 + 2); e.paint(m, .74 + l - .085 * (X - c) - .18 * (t < .16) + .06 * (t > .74), R, CUT, line=None); rim(e, m, line); e.c[m & (t < 1.1 / h)] = rgb(R[0])
def corner(e, x, y0, y1, w=5, R=TRIM, line=WHL, l=0.):  # the board at the corner of a wooden wall
    X, Y = e.grid(); m = box_(e, x, y0, x + w, y1); e.paint(m, .76 + l - .05 * (X - x), R, CUT, line=None); rim(e, m, line)
# ---- walls
def clap(e, m, x0, x1, y0, R=WHT, line=WHL, lay=7, seed=1, l=0.):  # boards one over the other: each has a lit lip and throws a thin shade. Now and then two of them meet
    X, Y = e.grid(); q = (Y - y0) / lay; k = np.floor(q).astype(int); v = q - k; g = np.random.default_rng(seed); o = g.random(99)[k % 99]; J = g.random(99)[k % 99] * 70; j = ((X + J) % 83) < 1; own = g.random((99, 99))[k % 99, np.floor((X + J) / 83).astype(int) % 99]; gr = hsh(e, seed, 1)[np.clip((Y / lay * 2).astype(int) % e.h, 0, e.h - 1), np.clip((X / 9 + k * 13).astype(int) % e.w, 0, e.w - 1)]
    L = .66 + l - .20 * (X - x0) / max(1, x1 - x0) + .10 * (own - .5) + .07 * (gr - .5) + .12 * (v < .20) - .22 * (v > .84); e.paint(m, L, R, CUT, line=None); e.c[m & j & (v < .84)] = rgb(R[2]); rim(e, m, line); return m
def vert(e, m, x0, x1, R, line, lay=9, seed=1, l=0., batten=0):  # boards that stand
    X, Y = e.grid(); q = (X - x0) / lay; k = np.floor(q).astype(int); v = q - k; g = np.random.default_rng(seed); o = g.random(99)[k % 99]; gr = hsh(e, seed, 1)[np.clip((Y / 9 + k * 9).astype(int) % e.h, 0, e.h - 1), np.clip((X * 1.).astype(int), 0, e.w - 1)]; L = .62 + l - .20 * (X - x0) / max(1, x1 - x0) + .14 * (o - .5) + .14 * (gr - .5) + .10 * (v < .16) - .26 * (v > .87)
    if batten: L = np.where(v < .30, L + .12, L - .16 * ((v > .30) & (v < .42)))
    e.paint(m, L, R, CUT, line=None); rim(e, m, line); return m
def stonew(e, m, R=STN, line=STL, size=13, flat=.7, seed=1, l=0., x0=None, x1=None, mort=1, big=0):  # a wall of field stones: no two alike, mortar between them, each lit from above
    X, Y = e.grid(); g = np.random.default_rng(seed); ys, xs = np.nonzero(m); ax, bx, ay, by = xs.min() - size, xs.max() + size, ys.min() - size, ys.max() + size; P = []
    for i, y in enumerate(np.arange(ay, by, size * flat)):
        for x in np.arange(ax + (i % 2) * size * .5, bx, size): P.append((x + (g.random() - .5) * size * .6, y + (g.random() - .5) * size * flat * .5, g.random()))
    d1 = np.full_like(X, 1e9); d2 = d1.copy(); k = np.zeros_like(X, int)
    for i, (x, y, o) in enumerate(P): d = np.hypot(X - x, (Y - y) / flat); n = d < d1; d2 = np.where(n, d1, np.minimum(d2, d)); k = np.where(n, i, k); d1 = np.where(n, d, d1)
    A = np.array(P); u, v = (X - A[k, 0]) / size, (Y - A[k, 1]) / size / flat; o = A[k, 2]; a = xs.min() if x0 is None else x0; b = xs.max() if x1 is None else x1; L = .58 + l - .18 * (X - a) / max(1, b - a) + .26 * (o - .5) - .26 * v - .14 * u + .08 * (hsh(e, seed + 1, 2) - .5); gap = (d2 - d1) < 1.5
    e.paint(m, L, R, CUT, line=None); e.c[m & gap] = rgb(R[mort]); e.c[m & gap & (v > .2) & (hsh(e, seed + 2, 3) > .5)] = rgb(R[max(0, mort - 1)]); rim(e, m, line); return m
def plaster(e, m, R, line, x0, x1, l=0., seed=1, bare=0., B=None):  # limewash: soft clouds, a few cracks, and where it fell off one sees the bricks
    X, Y = e.grid(); n, n2 = hsh(e, seed, 14), hsh(e, seed + 1, 5); e.paint(m, .66 + l - .20 * (X - x0) / max(1, x1 - x0) + .16 * (n - .5) + .07 * (n2 - .5), R, CUT, line=None)
    if bare: z = m & (hsh(e, seed + 4, 12) * .7 + hsh(e, seed + 5, 4) * .3 > 1 - bare); bricks(e, z, X - x0, Y, 9, 5, B or BRK, BKN, seed); e.c[grow1(z) & m & ~z] = rgb(R[2])
    rim(e, m, line); return m
# ---- openings
def glass(e, m, x0, y0, l=0.):  # the sky in it by day, a lamp behind it in the evening
    X, Y = e.grid(); d = (X - x0) * 1.1 + (Y - y0) * .8; b = ((d % 31) < 7) * .22 + (((d + 9) % 31) < 2) * .16; e.paint(m, .44 + l + b + .10 * (hsh(e, 7, 9) - .5) if not DUSK[0] else .62 + .10 * np.sin(Y * .2) - .004 * np.abs(Y - y0 - 12), WARMG if DUSK[0] else SKYG, CUT, line=None)
def arched(e, x0, y0, x1, y1, a): X, Y = e.grid(); c, r = (x0 + x1) / 2, (x1 - x0) / 2; return box_(e, x0, y0, x1, y1) & ~((Y < y0 + a) & (np.hypot((X - c) / r, (Y - y0 - a) / max(a, .1)) > 1)) if a else box_(e, x0, y0, x1, y1)
def window(e, x0, y0, x1, y1, C=None, F=TRIM, line=WHL, arch=0, nx=2, ny=2, sill=1, th=3.4, l=0., how='tied'):  # frame, glass, curtains, bars, sill
    X, Y = e.grid(); w, h = x1 - x0, y1 - y0; M = arched(e, x0, y0, x1, y1, arch); e.paint(M, .78 + l - .16 * (X - x0) / w - .14 * (Y - y0) / h, F, CUT, line=None); rim(e, M, line); a, b, c, d = x0 + th, y0 + th, x1 - th, y1 - th; I = arched(e, a, b, c, d, max(0, arch - th * .6)); glass(e, I, a, b); e.c[I & ((Y < b + 1.4) | (X < a + 1.2))] = rgb(WARMG[1] if DUSK[0] else SKYG[0])
    if C:
        t = (Y - b) / (d - b); W = (c - a) * (.44 - .30 * np.sin(np.clip(t / .72, 0, 1) * np.pi / 2) + .16 * np.clip((t - .72) / .28, 0, 1)) if how == 'tied' else np.full_like(Y, (c - a) * .30); K = I & ((X - a < W) | (c - X < W)) if how != 'half' else I & (t > .52) ; e.paint(K, .66 + .18 * np.sin((X - a) * 1.7) - .12 * t - .10 * (X > (a + c) / 2) + (.1 if DUSK[0] else 0), C, CUT, line=None); e.c[grow1(K) & I & ~K] = rgb(C[0])
        if how == 'half': z = I & (np.abs(t - .52) < .035); e.c[z] = rgb('d8a040')
    for i in range(1, nx): x = a + (c - a) * i / nx; z = I & (np.abs(X - x) < 1.05); e.paint(z, .80 + l - .5 * DUSK[0], F, CUT, line=None); z = I & (np.abs(X - x - 1.9) < .55); e.c[z] = rgb(F[1])
    for i in range(1, ny): y = b + (d - b) * i / ny; z = I & (np.abs(Y - y) < 1.05); e.paint(z, .80 + l - .5 * DUSK[0], F, CUT, line=None); z = I & (np.abs(Y - y - 1.9) < .55); e.c[z] = rgb(F[1])
    keep(e, I)
    if sill: z = box_(e, x0 - 3, y1 - 2, x1 + 3, y1 + 3); e.paint(z, .82 + l - .16 * (X - x0) / w - .30 * (Y > y1 + .6), F, CUT, line=None); rim(e, z, line)
REDW = ['30061a', '541024', '80182c', 'ac2830', 'd04438', 'ec7c58', 'fcc49c']
def shutter(e, x0, y0, x1, y1, R=REDW, line=WNL, heart=1, l=0.):  # slats in a frame, and a heart sawn into it
    X, Y = e.grid(); m = box_(e, x0, y0, x1, y1); f = (X < x0 + 2) | (X > x1 - 2) | (Y < y0 + 2.4) | (Y > y1 - 2.4) | (np.abs(Y - (y0 + y1) / 2 - 2) < 1.6); e.paint(m, np.where(f, .66, .50 + .26 * (((Y - y0) % 4) < 1.6) - .20 * (((Y - y0) % 4) > 2.9)) + l - .10 * (X - x0) / (x1 - x0), R, CUT, line=None); rim(e, m, line)
    if heart: c, y = (x0 + x1) / 2, y0 + (y1 - y0) * .22; z = box_(e, c - 4, y - 4, c + 4, y + 5); e.paint(z, .58 + l, R, CUT, line=None); e.dots([(c + a, y + b) for a, b in ((-2, -1), (-1, -2), (0, -1), (1, -2), (2, -1), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (0, 2), (-1, -1), (1, -1))], line)
def door(e, x, y1, w=40, h=82, R=WINE, line=WNL, kind='panel', F=TRIM, FL=WHL, arch=0, l=0., knob=1, lite=1):  # x: its middle. The frame is part of h
    X, Y = e.grid(); x0, x1, y0 = x - w / 2, x + w / 2, y1 - h; M = arched(e, x0, y0, x1, y1, arch); e.paint(M, .76 + l - .16 * (X - x0) / w - .1 * (Y - y0) / h, F, CUT, line=None); rim(e, M, FL); a, b, c = x0 + 4, y0 + 4.4, x1 - 4; I = arched(e, a, b, c, y1, max(0, arch - 3)); u, t = (X - a) / (c - a), (Y - b) / (y1 - b)
    if kind == 'plank': q = (X - a) / 6.4; g = hsh(e, int(x), 1)[np.clip((Y / 8 + np.floor(q) * 9).astype(int), 0, e.h - 1), np.clip(X.astype(int), 0, e.w - 1)]; e.paint(I, .58 + l - .14 * u + .14 * (g - .5) + .10 * ((q % 1) < .18) - .24 * ((q % 1) > .84), R, CUT, line=None)
    else:
        e.paint(I, .60 + l - .12 * u - .05 * t, R, CUT, line=None)
        for p0, p1, q0, q1 in (((.14, .46, .56, .76), (.54, .86, .56, .76), (.14, .46, .82, .95), (.54, .86, .82, .95)) if lite else ((.14, .46, .08, .40), (.54, .86, .08, .40), (.14, .46, .48, .72), (.54, .86, .48, .72), (.14, .46, .80, .95), (.54, .86, .80, .95))): z = I & (u > p0) & (u < p1) & (t > q0) & (t < q1); e.paint(z, .56 + l - .1 * u, R, CUT, line=None); ed = z & ~np.roll(z, 1, 0) | z & ~np.roll(z, 1, 1); e.c[ed] = rgb(R[1]); ed = z & ~np.roll(z, -1, 0) | z & ~np.roll(z, -1, 1); e.c[ed] = rgb(R[5])
    if lite:
        z = arched(e, a + (c - a) * .18, b + 5, c - (c - a) * .18, b + (y1 - b) * .46, max(0, arch - 6)); glass(e, z, a, b); rim(e, z, line); keep(e, z); e.c[z & ((np.abs(X - (a + c) / 2) < .9) | (np.abs(Y - b - 5 - (y1 - b) * .2) < .9))] = rgb(R[3])
    e.c[I & ((Y < b + 1.6) | (X < a + 1.1))] = rgb(R[0]); rim(e, I, line)
    if knob: orb(e, c - 4.6, y1 - h * .40, 2., BRASS, BRL, .1, 2.2, hi=1, back=0)
# ---- porch, steps, chimney, flowers, creeper
def post(e, x, y0, y1, w=3.2, R=TRIM, line=WHL, l=0.):  # a post with head and foot
    X, Y = e.grid(); hw = w + 1.8 * (Y < y0 + 5) + 1.8 * (Y > y1 - 6) + .9 * (np.abs(Y - y0 - 9) < 1.2); m = (np.abs(X - x) < hw) & (Y > y0) & (Y < y1); e.paint(m, .72 + l - .10 * (X - x) - .14 * (np.abs(Y - y0 - 5.6) < .8) - .14 * (np.abs(Y - y1 + 6.6) < .8), R, CUT, line=None); rim(e, m, line)
def railing(e, x0, x1, y, h=22, R=TRIM, line=WHL, kind='turned', l=0., gap=7.5):  # one looks through it. y: its foot
    X, Y = e.grid(); m = box_(e, x0, y - h, x1, y - h + 4) | box_(e, x0, y - 5, x1, y - 2); n = max(1, round((x1 - x0) / gap)); q = ((X - x0) / (x1 - x0) * n) % 1 - .5; t = (Y - y + h) / h; W = {'turned': .16 + .13 * np.sin(np.clip((t - .2) / .6, 0, 1) * np.pi) ** 2, 'flat': .26, 'cross': 0}[kind]; b = box_(e, x0, y - h, x1, y - 2) & (np.abs(q) < W)
    if kind == 'cross': s = h - 6; d = (X - x0) % s; z = (Y - y + h - 3); b = box_(e, x0, y - h, x1, y - 2) & ((np.abs(d - z) < 1.3) | (np.abs(s - d - z) < 1.3))
    m |= b; e.paint(m, .76 + l - .14 * (X - x0) / max(1, x1 - x0) - .30 * q * b - .16 * (Y > y - 3.4) - .16 * ((Y > y - h + 2.6) & (Y < y - h + 4)), R, CUT, line=None); k = grow1(m) & ~m; e.c[k & box_(e, x0 - 1, y - h - 1, x1 + 1, y)] = rgb(line); e.a |= k & box_(e, x0 - 1, y - h - 1, x1 + 1, y)
def floor_(e, x0, x1, y0, y1, edge=5, R=DECK, line=DKL, lay=9, l=0., seed=1):  # a deck: boards that come towards us, and the beam in front of them
    X, Y = e.grid(); m = box_(e, x0, y0, x1, y1); k = np.floor((X - x0) / lay).astype(int); o = np.random.default_rng(seed).random(99)[k % 99]; g = hsh(e, seed, 1)[np.clip((Y / 4 + k * 9).astype(int) % e.h, 0, e.h - 1), np.clip(X.astype(int), 0, e.w - 1)]; z = m & (Y < y1 - edge); e.paint(z, .74 + l - .18 * (X - x0) / (x1 - x0) + .12 * (o - .5) + .10 * (g - .5) - .24 * (((X - x0) / lay % 1) > .88), R, CUT, line=None); z = m & (Y >= y1 - edge); e.paint(z, .46 + l - .16 * (X - x0) / (x1 - x0) + .18 * (Y < y1 - edge + 1.2) + .10 * (g - .5), R, CUT, line=None); rim(e, m, line); return m
def steps(e, x0, x1, y0, n=2, tr=5, ri=5, R=STN, line=STL, l=0., grow=3):  # steps that come towards us: a light tread, a dark riser
    X, Y = e.grid()
    for i in range(n): a, b, y = x0 - grow * i, x1 + grow * i, y0 + i * (tr + ri); m = box_(e, a, y, b, y + tr + ri); nn = hsh(e, 31 + i, 4); e.paint(m, np.where(Y < y + tr, .80, .44) + l - .16 * (X - a) / (b - a) + .14 * (nn - .5) - .12 * (Y > y + tr + ri - 1.4), R, CUT, line=None); e.c[m & (np.abs(Y - y - tr) < .6)] = rgb(R[5]); rim(e, m, line)
def chimney(e, x0, x1, y0, y1, kind='stone', R=None, lean=0, l=0., seed=3, cap=1):  # y1 may be a line: where it comes out of the roof
    X, Y = e.grid(); m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1)
    if kind == 'brick': bricks(e, m, X - x0, Y - y0, 8, 5, R or BRK, BKN, seed, l=.10 + l - .24 * (X - x0) / (x1 - x0) + .0); rim(e, m, BKN)
    else: stonew(e, m, R or STN, STL, 10, .62, seed, l=.06 + l)
    shade(e, m & (X > x1 - (x1 - x0) * .30), R or (BRK if kind == 'brick' else STN), 1)
    if cap: z = box_(e, x0 - 3, y0 - 6, x1 + 3, y0 + 1); e.paint(z, .74 + l - .2 * (X - x0) / (x1 - x0) - .26 * (Y > y0 - 2.4), STN, CUT, line=None); rim(e, z, STL); z = box_(e, x0 + 2, y0 - 9, x1 - 2, y0 - 5); e.paint(z, .20 + .2 * (X < x0 + 5), STN, CUT, line=None); rim(e, z, STL)
def dormer(e, c, ya, hw, h, D, kind, R, C=None, W=WHT, WL=WHL, F=TRIM, FL=WHL, over=6, arch=5, **k):  # a small house on the roof. ya: its top, h: from its top to its sill
    X, Y = e.grid(); ye = ya + hw * .86; fr = gable(e, c, ya, c - hw - over, c + hw + over, ye + over * .86, D, kind, R, **k); m = (np.abs(X - c) < hw) & (Y > fr) & (Y < ya + h); clap(e, m, c - hw, c + hw, ya, W, WL, 6, l=.02); under(e, m, fr, 8, W, 1); window(e, c - hw * .56, ya + h * .40, c + hw * .56, ya + h - 3, C, F, FL, arch=arch, sill=1, th=2.6); barge(e, c, ya, c - hw - over, c + hw + over, ye + over * .86, F, FL, 4.4)
FLOW = {'r': ('4c0c24', 'c02838', 'f05850', 'fcac98', 'fce070'), 'y': ('54300c', 'dc9820', 'fcd040', 'fff098', 'a8501c'), 'p': ('4c1444', 'c0488c', 'f088b8', 'fcd0dc', 'fcf0a0'), 'w': ('1c4c3c', 'c8b4b0', 'f4ece0', 'ffffff', 'fcd040'), 'v': ('28145c', '5c40b8', '8c74e4', 'ccc0fc', 'fce070'), 'o': ('5c1c0c', 'd85820', 'fc8c30', 'fcc868', 'fff0a0')}
def blooms(e, L, big=2): [whites(e, round(x), round(y), i, FLOW[k], big) for i, (x, y, k) in enumerate(L)]
def flowerbox(e, x0, x1, y, kinds='ry', h=10, R=OAK, line=OL, seed=1, l=0., hang_=1):  # a wooden box under a window: leaves first, then flowers, a few hang over its edge
    X, Y = e.grid(); g = np.random.default_rng(seed); m = box_(e, x0, y, x1, y + h); w = x1 - x0; slab(e, x0, x1, y, y + h, R, line, .02 + l, seed, h / 2); [e.dots([(x, y + 2), (x, y + h - 3)], R[1]) for x in (x0 + 2, x1 - 3)]
    n = max(2, round(w / 9)); [pad(e, x0 + (i + .5) * w / n, y - 2 + g.random() * 2, w / n * .78, 6.2, IVYG, .06 - .16 * i / n + l, seed + i, ln=5, wd=1.6, step=3.2) for i in range(n)]
    if hang_: [e.dots([(x + (k > 2), y + 2 + k), (x + 1 - (k % 2) * 2, y + 2 + k)], IVYG[4 - (k > 3)]) for x in np.linspace(x0 + 4, x1 - 5, max(2, n - 1)).round() for k in range(3 + int(g.random() * 4))]
    k = max(3, round(w / 6.5)); blooms(e, [(x0 + 3 + (i + .2 + .5 * g.random()) * (w - 5) / k, y - 5 + (i * 7 % 3) * 2.6 - 1.6 * g.random(), kinds[i % len(kinds)]) for i in range(k)])
def creeper(e, P, w=7, seed=1, R=IVYG, l=0., fl=None):  # ivy: stems first, then leaves in clouds, thin where it is young
    n = len(P); g = np.random.default_rng(seed); e.path(P, '5c3c30', 1)
    Q = [(np.interp(t, range(n), [p[0] for p in P]), np.interp(t, range(n), [p[1] for p in P]), t / max(1, n - 1)) for t in np.linspace(0, n - 1, int(sum(np.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(P, P[1:])) / (w * .95)) + 1)]
    for i, (x, y, t) in enumerate(Q): r = w * (1.05 - .5 * t) * (.8 + .4 * g.random()); pad(e, x + (g.random() - .5) * w * .7, y, r, r * .9, R, l + .04, seed + i, ln=5, wd=1.8, step=3.3, ragged=.5)
    if fl: blooms(e, [(x + (g.random() - .5) * w, y + (g.random() - .5) * 4, fl[i % len(fl)]) for i, (x, y, t) in enumerate(Q) if i % 2 == 0])
def bushlet(e, x, f, rx, ry, kinds='y', seed=1, R=IVYG, l=0., n=5):  # a low plant at the foot of a wall
    g = np.random.default_rng(seed); pad(e, x, f - ry * .8, rx, ry, R, .02 + l, seed, ln=6, wd=1.9, step=3.8); blooms(e, [(x + (g.random() - .5) * rx * 1.5, f - ry * .9 + (g.random() - .6) * ry * 1.1, kinds[i % len(kinds)]) for i in range(n)]) if kinds else None
def lantern(e, x, y, l=0.):  # a lamp on the wall: an arm, a hood, four panes
    X, Y = e.grid(); e.dots([(x - 1, y - 7), (x, y - 7), (x, y - 8), (x + 1, y - 7)], IRON[2]); z = (np.abs(X - x - .5) < 3.2 * np.clip((Y - y + 7) / 3, 0, 1)) & (Y > y - 7) & (Y < y - 3); e.paint(z, .56 - .08 * (X - x), IRON, CUT, line=None); rim(e, z, IL); z = (np.abs(X - x - .5) < 2.9) & (Y > y - 3) & (Y < y + 4); e.paint(z, .74 - .06 * (X - x) if DUSK[0] else .62 - .10 * (X - x), WARMG if DUSK[0] else SKYG, CUT, line=None); rim(e, z, IL); keep(e, z); e.dots([(x, y + 5), (x + 1, y + 5)], IL)
def signboard(e, x0, y0, x1, y1, R=OAK, line=OL, P=CANV, chain=6, l=0.):  # a board on two chains, its field is pale; what is painted on it comes afterwards
    X, Y = e.grid(); [e.dots([(x, y0 - 1 - k) for k in range(chain)], IRON[3 if 1 else 1]) for x in (x0 + 4, x1 - 5)]; m = box_(e, x0, y0, x1, y1); e.paint(m, .66 + l - .14 * (X - x0) / (x1 - x0) - .2 * (Y > y1 - 2), R, CUT, line=None); rim(e, m, line); z = box_(e, x0 + 3.4, y0 + 3.4, x1 - 3.4, y1 - 3.4); e.paint(z, .74 + l - .14 * (X - x0) / (x1 - x0) + .1 * (hsh(e, int(x0), 5) - .5), P, CUT, line=None); e.c[z & (Y < y0 + 4.6)] = rgb(P[2]); rim(e, z, line)
