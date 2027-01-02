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
    rim(e, m, line); snowfield(e, m, V, U, rh, l, R, line, seed) if WHEN[0] == 3 else None; return m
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
    X, Y = e.grid(); e.dots([(x - 1, y - 7), (x, y - 7), (x, y - 8), (x + 1, y - 7)], IRON[2]); z = (np.abs(X - x - .5) < 3.2 * np.clip((Y - y + 7) / 3, 0, 1)) & (Y > y - 7) & (Y < y - 3); e.paint(z, .56 - .08 * (X - x), IRON, CUT, line=None); rim(e, z, IL); z = (np.abs(X - x - .5) < 2.9) & (Y > y - 3) & (Y < y + 4); e.paint(z, .74 - .06 * (X - x) if DUSK[0] else .62 - .10 * (X - x), WARMG if DUSK[0] else SKYG, CUT, line=None); rim(e, z, IL); keep(e, z); e.dots([(x, y + 5), (x + 1, y + 5)], IL); e.__dict__.setdefault('lamps', []).append((x, y))
def signboard(e, x0, y0, x1, y1, R=OAK, line=OL, P=CANV, chain=6, l=0.):  # a board on two chains, its field is pale; what is painted on it comes afterwards
    X, Y = e.grid(); [e.dots([(x, y0 - 1 - k) for k in range(chain)], IRON[3 if 1 else 1]) for x in (x0 + 4, x1 - 5)]; m = box_(e, x0, y0, x1, y1); e.paint(m, .66 + l - .14 * (X - x0) / (x1 - x0) - .2 * (Y > y1 - 2), R, CUT, line=None); rim(e, m, line); z = box_(e, x0 + 3.4, y0 + 3.4, x1 - 3.4, y1 - 3.4); e.paint(z, .74 + l - .14 * (X - x0) / (x1 - x0) + .1 * (hsh(e, int(x0), 5) - .5), P, CUT, line=None); e.c[z & (Y < y0 + 4.6)] = rgb(P[2]); rim(e, z, line)

# ---- the year. WHEN: 1 summer, 2 autumn, 3 winter. The brushes above know nothing of it, here they learn it
WHEN = [1]; COLDG = ['101c34', '1c3444', '2c5050', '447060', '6c9478', '9cb898', 'd0e0c8']; DRYG = ['2c1820', '54302c', '845038', 'b47c4c', 'd4a868', 'ecd09c', 'faf0d0']; FALLG = ['3c1420', '74201c', 'b43c1c', 'e06c20', 'f4a030', 'fccc54', 'fff0a0']; OLIVE = ['2c2420', '54441c', '846c20', 'b0982c', 'd4c044', 'ecdc78', 'fcf4b8']; SNL_ = '5c70a4'
def year(f, at):  # the same house at another time of the year
    def g(*a, **k):
        WHEN[0] = at
        try: e = f(*a, **k); lay(e, e.a & ~e.__dict__.get('dry', np.zeros_like(e.a)), 3, sky=1) if at == 3 else None; return e
        finally: WHEN[0] = 1
    return g
def snowfield(e, m, V, U, rh, l, R, line, seed=1, cov=None):  # a blanket on a roof. Its lower edge is torn: there one still sees the last tiles
    if not m.any(): return
    H = V[m].max(); rh = min(rh, 14); q = np.clip((U - U[m].min()).astype(int), 0, 999); g = np.random.default_rng(seed + 77); w = lambda z: np.interp(np.arange(1000) / z, np.arange(1000), g.random(1000))[q]; c = (H - rh * (.30 + 1.15 * w(17) + .55 * w(5)) if cov is None else cov * (.75 + .5 * w(12))) ; z = m & (V < c); n = hsh(e, seed + 31, 13); n2 = hsh(e, seed + 32, 4); wave = np.sin(V / rh * 2 * np.pi + 2.6 * w(21))
    n3 = hsh(e, seed + 33, 26); e.paint(z, .74 + .9 * np.minimum(l - .02, .06) + .20 * (n - .5) + .18 * (n3 - .5) + .10 * (n2 - .5) + .085 * wave - .10 * np.clip((V - c + 9) / 9, 0, 1) + .12 * np.clip(1 - V / (rh * 1.6), 0, 1), ICE, CUT, line=None); b = z & (V > c - 1.5); e.paint(b, .52 + .4 * np.minimum(l, .05), ICE, CUT, line=None); shade(e, m & (V >= c) & (V < c + 2.6), R, 2)
def lay(e, M, deep=4, sky=0):  # a cushion on all of M that looks up. sky: only where nothing at all is above it
    M = M & e.a; Y_, X_ = np.where(M)
    if not len(Y_): return
    H, W = M.shape; T = M & ~np.roll(M, 1, 0); T[0] = False; T[3:] &= M[3:] ; seen = np.zeros_like(M); runs = []; pts = np.argwhere(T.T)
    if sky: A = np.cumsum(e.a, 0); T &= A == 1
    for x, y in pts:
        if seen[y, x] or not T[y, x]: continue
        run = []; a, b = x, y
        while a < W:
            run.append((a, b)); seen[b, a] = True; n = next((b + j for j in (0, -1, 1, -2, 2, -3, 3) if a + 1 < W and 0 < b + j < H and T[b + j, a + 1] and not seen[b + j, a + 1]), -1)
            if n < 0: break
            a += 1; b = n
        if len(run) > 4: runs.append(run)
    ice = set(ICE); hx = lambda p: '%02x%02x%02x' % tuple(int(v) for v in p[:3])
    for run in runs:
        n = len(run); big = min(1, n / 26)
        if sky and np.mean([hx(e.c[y, x]) in ice or hx(e.c[min(H - 1, y + 2), x]) in ice for x, y in run[::3]]) > .4: continue
        for i, (x, y) in enumerate(run):
            a, b = run[max(0, i - 4)], run[min(n - 1, i + 4)]; s = abs(b[1] - a[1]) / max(1, b[0] - a[0]); w = min(1, min(i, n - 1 - i) / 3.4 + .1) * (1 if s < .5 else .75 if s < 1.1 else .4 if s < 2 else 0)
            if w < .12: continue
            v = np.sin(x * .62 + y * .1) + .7 * np.sin(x * .27 + 2); t = y - round((.5 + 1.5 * big) * w); d = y + max(1, round((deep * (.45 + .55 * big) + v * 1.2) * w))
            for k in range(max(0, t - 1), min(H, d + 2)):
                if k > y and not M[k, x]: break
                if k == d + 1: shade(e, np.pad(np.ones((1, 1), bool), ((k, H - k - 1), (x, W - x - 1))), ICE, 0); e.c[k, x] = (np.array(e.c[k, x], float) * (.66, .70, .80)).astype(e.c.dtype); continue
                if k == t - 1:
                    if not e.a[k, x] or sky: e.c[k, x] = rgb(SNL_); e.a[k, x] = True
                    continue
                e.c[k, x] = rgb(ICE[6] if k < d - 1 and (k - t < 2 or i < n * .5) else ICE[5] if k < d - 1 else ICE[4] if k < d else ICE[3]); e.a[k, x] = True
def snowy(f, deep=4):  # a thing that lies outside: what has changed in the picture gets its cushion
    def g(e, *a, **k):
        if WHEN[0] != 3: return f(e, *a, **k)
        A, C = e.a.copy(), e.c.copy(); r = f(e, *a, **k); lay(e, e.a & (~A | (e.c != C).any(-1)), deep); return r
    return g
from street import barrel, vase, crate, bale
from market import awning, basket, basket_lip
barrel, vase, crate, bale, signboard, chimney, basket_lip = snowy(barrel, 3), snowy(vase, 2), snowy(crate, 3), snowy(bale, 4), snowy(signboard, 3), snowy(chimney, 5), snowy(basket_lip, 2)
def _in(f, deep, cold=COLDG, fall=OLIVE):  # a plant: cold green under snow, tired green in autumn
    def g(e, x, y, rx, ry, R, *a, **k): return (snowy(f, deep)(e, x, y, rx, ry, cold, *a, **k) if WHEN[0] == 3 else f(e, x, y, rx, ry, fall if WHEN[0] == 2 and fall and R is IVYG else R, *a, **k))
    return g
pad0 = pad; pad = _in(pad0, 4); leaf_at0 = leaf_at
def leaf_at(e, x, y, a, L, w, R, *k, **q): (snowy(leaf_at0, 2) if WHEN[0] == 3 else leaf_at0)(e, x, y, a, L, w, COLDG if WHEN[0] == 3 and R is IVYG else R, *k, **q)
window0, flowerbox0, creeper0, bushlet0, eaves0, ridge0, ridgev0, awning0, railing0, steps0, blooms0, floor0 = window, flowerbox, creeper, bushlet, eaves, ridge, ridgev, awning, railing, steps, blooms, floor_
def blooms(e, L, big=2): None if WHEN[0] == 3 else blooms0(e, [(x, y, {'p': 'o', 'w': 'y'}.get(k, k)) for x, y, k in L] if WHEN[0] == 2 else L, big)
def window(e, x0, y0, x1, y1, *a, **k): window0(e, x0, y0, x1, y1, *a, **k); lay(e, box_(e, x0 - 4, y1 - 3, x1 + 4, y1 + 4), 3) if WHEN[0] == 3 and k.get('sill', 1) else None
def flowerbox(e, x0, x1, y, kinds='ry', h=10, **k):  # in winter a few red berries look out of the snow
    flowerbox0(e, x0, x1, y, kinds, h, **k)
    if WHEN[0] == 3: lay(e, box_(e, x0 - 3, y - 9, x1 + 3, y + h), 4); g = np.random.default_rng(int(x0)); [e.dots([(x, v), (x + 1, v), (x, v + 1), (x + 1, v + 1)], TERRA[3]) or e.dots([(x, v)], TERRA[5]) for x, v in ((round(x0 + 4 + g.random() * (x1 - x0 - 8)), round(y - 1 + g.random() * 3)) for _ in range(max(2, int((x1 - x0) / 11))))]
def creeper(e, P, w=7, seed=1, R=IVYG, l=0., fl=None):
    if WHEN[0] == 1: return creeper0(e, P, w, seed, R, l, fl)
    if WHEN[0] == 2: return creeper0(e, P, w, seed, FALLG, l, None)
    g = np.random.default_rng(seed); Q = [(x + 1.6 * np.sin(i * 1.9 + seed), y) for i, (x, y) in enumerate((np.interp(t, range(len(P)), [p[0] for p in P]), np.interp(t, range(len(P)), [p[1] for p in P])) for t in np.linspace(0, len(P) - 1, len(P) * 5))]; e.path([(x + 1, y) for x, y in Q], '24141c', 1); e.path(Q, '7c5440', 1)
    for i, (x, y) in enumerate(Q[1:-1]):
        d = 1 if i % 2 else -1; T = [(x + d * k, y - k * .7 - .5 * np.sin(k)) for k in range(int(3 + g.random() * w * .8))]; e.path([(a + 1, b + 1) for a, b in T], '24141c', 1) if len(T) > 1 else None; e.path(T, '8c6450', 1) if len(T) > 1 else None
        if g.random() < .30: pad0(e, x + d * 4, y - 3, 3.4, 2.8, DRYG, l, seed + i, ln=4, wd=1.5, step=3)
        if g.random() < .55: e.dots([(T[-1][0] - k * d, T[-1][1] - 1 + k * .6) for k in range(4)], ICE[6]); e.dots([(T[-1][0] - k * d, T[-1][1] + k * .6) for k in range(4)], ICE[4])
def bushlet(e, x, f, rx, ry, kinds='y', seed=1, R=IVYG, l=0., n=5): bushlet0(e, x, f, rx, ry, kinds, seed, R, l, n) if WHEN[0] != 3 else snowy(pad0, 5)(e, x, f - ry * .8, rx, ry, COLDG, .02 + l, seed, ln=6, wd=1.9, step=3.8)
def eaves(e, x0, x1, y, *a, **k):  # icicles where the roof drips
    m = eaves0(e, x0, x1, y, *a, **k)
    if WHEN[0] == 3:
        g = np.random.default_rng(int(x0 + y)); x = x0 + 3
        while x < x1 - 3:
            h = int(2 + 8 * g.random() ** 2); t = y + k.get('th', 6) + 1; e.dots([(x, t + i) for i in range(h)], ICE[5]); e.dots([(x + 1, t + i) for i in range(h - 2)], ICE[3]); x += int(3 + g.random() * 13)
    return m
def ridge(e, x0, x1, y, *a, **k): ridge0(e, x0, x1, y, *a, **k); lay(e, box_(e, x0, y - 5, x1, y + 6), 6) if WHEN[0] == 3 else None
def ridgev(e, c, y0, y1, R=TERRA, line=RFL, w=4.4, h=10, l=0.):
    ridgev0(e, c, y0, y1, R, line, w, h, l)
    if WHEN[0] == 3: X, Y = e.grid(); v = .9 * np.sin(Y * .42) + .5 * np.sin(Y * .17 + 1); z = (np.abs(X - c) < w + 2.5 + .6 * v) & (Y > y0 - 2) & (Y < y1 - 5 + 2 * np.cos((X - c) * .5)); e.paint(z, .86 - .045 * (X - c) + .10 * (hsh(e, 5, 6) - .5), ICE, CUT, line=None); z = z & (X > c + w + 1.1 + .6 * v); e.c[z] = rgb(ICE[2]); z = (np.hypot((X - c) / (w + 2.4), (Y - y0 + 1.5) / 3.6) < 1); e.paint(z, .95 - .05 * (X - c), ICE, CUT, line=None); rim(e, z & (Y < y0 - 1), SNL_)
def awning(e, x0, x1, y0, y1, A, AL, n=10, lean=5, **k):  # the snow slides down the cloth and stops halfway
    m = awning0(e, x0, x1, y0, y1, A, AL, n, lean, **k)
    if WHEN[0] == 3: X, Y = e.grid(); snowfield(e, m & (Y < y1), Y - y0 + 2, X - x0, 8, .02, CANV, WBL, int(x0), cov=(y1 - y0) * .62 + 2); z = box_(e, x0 + lean - 2, y0 - 3, x1 - lean + 2, y0 + 3); e.paint(z, .94, ICE, CUT, line=None); rim(e, z & (Y < y0), SNL_)
    return m
def railing(e, x0, x1, y, h=22, *a, **k): railing0(e, x0, x1, y, h, *a, **k); lay(e, box_(e, x0, y - h - 1, x1, y - h + 4), 2) if WHEN[0] == 3 else None
def steps(e, x0, x1, y0, n=2, tr=5, ri=5, R=STN, line=STL, l=0., grow=3):  # swept in the middle, where one walks
    steps0(e, x0, x1, y0, n, tr, ri, R, line, l, grow); X, Y = e.grid()
    if WHEN[0] == 3:
        for i in range(n): a, b, y = x0 - grow * i, x1 + grow * i, y0 + i * (tr + ri); c = (a + b) / 2; hw = (b - a) / 2; z = box_(e, a, y - 1, b, y + tr + 1.4 * np.sin(X * .7)) & (np.abs(X - c) > hw * (.34 + .16 * hsh(e, 3 + i, 4))); e.paint(z, .92 - .1 * (X - a) / (b - a) - .2 * (Y > y + tr - 1.2), ICE, CUT, line=None)
def dry(e, m): d = e.__dict__.setdefault('dry', np.zeros_like(e.a)); d |= m  # no snow here: whatever lives

# ---- what the great wind did, and how people put it right. STATE: 0 whole, 1 broken, 2 half repaired, 3 whole but with poles in front because it grows, 4 only remember what it is built of (see frame)
STATE = [0]; SIDE = [None]; HOLLOW = ['120a18', '1e1220', '2e1c2a', '402a34', '543840', '6c4c4c', '846458']
GREYW = ['2c2028', '4c3a3c', '70584c', '94785c', 'b89a74', 'd6be98', 'eee0c4']; GWL = '1a1018'; NEWW = ['4c2c1c', '845028', 'b87c3c', 'dca858', 'f4cc80', 'fce8b0', 'fffad8']; NWL = '28140e'
BAM = ['3c3414', '6c5c20', '9c8830', 'c8b048', 'e6d470', 'f8eeb0', 'fffce0']; BML = '1c1a0c'
def rnd(*k): return np.random.default_rng([abs(int(v)) for v in k])
def plank(e, x0, y0, x1, y1, w=3.8, R=GREYW, line=GWL, l=0., nails=1):  # a board that somebody nailed on in a hurry
    from rig import bar; m, t = bar(e, x0, y0, x1, y1, w, R, line, l); e.paint(m & (hsh(e, int(x0 + y0) % 90 + 1, 1)[np.clip((np.mgrid[0:e.h, 0:e.w][0] * .5).astype(int), 0, e.h - 1), np.arange(e.w) // 7] > .74), .40 + l, R, CUT, line=None)
    if nails: [e.dots([(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k - 1)], HOLLOW[0]) or e.dots([(x0 + (x1 - x0) * k - 1, y0 + (y1 - y0) * k - 2)], R[6]) for k in (.07, .93)]
    return m
def pole(e, x0, y0, x1, y1, w=2.1, l=0.):  # bamboo: a ring every now and then
    from rig import bar; m, t = bar(e, x0, y0, x1, y1, w, BAM, BML, l); d = np.hypot(x1 - x0, y1 - y0); q = (t * d + x0 * 3) % 19; e.paint(m & (q < 1.2), .28 + l, BAM, CUT, line=None); e.paint(m & (q >= 1.2) & (q < 2.3), .86 + l, BAM, CUT, line=None); return m
def rope(e, x, y): z = box_(e, x - 3.4, y - 3, x + 3.4, y + 3); e.c[z] = rgb('8c6038'); X, Y = e.grid(); e.c[z & (((X + Y).astype(int) % 3) == 0)] = rgb('d8b070'); rim(e, z, BML)
def rafters(e, h, V, U, R, line, rh, gap=17, l=0., clear=None, every=2.):  # what one sees where the tiles are gone: darkness, thin battens, beams that run down the slope
    if not h.any(): return
    n = hsh(e, 51, 5); e.paint(h, .16 + .16 * (n - .5) + .10 * np.clip(V / max(1, V[h].max()), 0, 1), HOLLOW, CUT, line=None); q = (V / (rh * every)) % 1; b = h & (q < 1.9 / (rh * every) + .06); e.paint(b, .50 + l - .2 * (q > .10), R, CUT, line=None); t = (U + 400) % gap - gap / 2; a = h & (np.abs(t) < 2.3); e.paint(a, .60 + l - .10 * t, R, CUT, line=None); s = h & (t >= 2.3) & (t < 3.5); e.c[s] = rgb(HOLLOW[0]); e.c[h & (t <= -2.3) & (t > -3.4)] = rgb(line)
    if clear is not None: z = clear & ~a & ~b; e.a[z] = False
def tiles_(V, U, rh, tw): r = np.floor(V / rh).astype(int); c = np.floor(U / tw + (r % 2) * .5).astype(int); return r, c
roof0, slope0, gable0 = roof, slope, gable
def gable(e, c, *a, **k):
    SIDE[0] = c
    try: return gable0(e, c, *a, **k)
    finally: SIDE[0] = None
def roof(e, m, V, U, kind, R, line=RFL, rh=10, tw=11, seed=1, l=0., **k):
    st = STATE[0]; A = e.a.copy(); rec = e.__dict__.setdefault('rec', [])
    if st == 4: rec.append((m, V, U, l))
    if st == 2 and m.sum() > 2600: R_ = R; roof0(e, m, V, U, kind, R, line, rh, tw, seed, l=l, **k)
    else: roof0(e, m, V, U, kind, R, line, rh, tw, seed, l=l, **k)
    if st not in (1, 2) or not m.any(): return m
    e.__dict__.setdefault('tile', (R, line)); X, Y = e.grid(); g = rnd(seed, 5, m.sum()); r, c = tiles_(V, U, min(rh, 16), tw); side = (X > SIDE[0]) * 1 if SIDE[0] is not None else 0; key = (r - r[m].min()) * 4000 + (c - c[m].min()) * 4 + side; K, inv = np.unique(key[m], return_inverse=True); cnt = np.bincount(inv); cx, cy = np.bincount(inv, X[m]) / cnt, np.bincount(inv, Y[m]) / cnt; x0, x1, y0, y1 = X[m].min(), X[m].max(), Y[m].min(), Y[m].max(); own = g.random(len(K))
    if st == 1:
        out = np.zeros(len(K), bool); n = 1 + int(m.sum() > 2600) + int(m.sum() / 7500)
        for i in range(n): hx, hy = x0 + (x1 - x0) * ((i + .2 + .6 * g.random()) / n), y0 + (y1 - y0) * (.06 + .74 * g.random()); j = np.argmin(np.hypot(cx - hx, cy - hy)); hx, hy = cx[j], cy[j]; rx, ry = min(34, (x1 - x0) * .2) * (.7 + .7 * g.random()), min(26, (y1 - y0) * .42) * (.6 + .6 * g.random()); out |= np.hypot((cx - hx) / rx, (cy - hy) / ry) + .55 * (own - .5) < 1
        out |= own > .985
    else:
        if m.sum() < 2600: return m
        d = 1 if g.random() < .5 else -1; t = (cx - (x0 + x1) / 2) / (x1 - x0) * 2 * d; out = t + .34 * ((cy - y0) / (y1 - y0) - .5) + .10 * (own - .5) > .12
    h = np.zeros_like(m); h[m] = out[inv]; top = V < min(rh, 16) * 1.3
    rafters(e, h, V, U, NEWW if st == 2 else GREYW, NWL if st == 2 else GWL, min(rh, 16), 17, l, h & top & ~A if st == 1 else None, 1.0 if st == 2 else 2.); u = m & ~h; e.c[h & grow1(u)] = rgb(HOLLOW[0]); z = h & np.roll(u, 2, 0); e.c[z] = rgb(HOLLOW[1]); e.__dict__['gone'] = e.__dict__.get('gone', np.zeros_like(m)) | h
    if st == 1: w = u & (hsh(e, seed + 9, 6) > .70); shade(e, w, R, 1); z = u & (hsh(e, seed + 10, 4) > .86); e.paint(z, .5 + l, MOSSY, CUT, line=None) if WHEN[0] != 3 else None
    return m
def undone(e, f, pick):  # draw f, then take away again the parts that pick(mask of what is new) says
    A, C = e.a.copy(), e.c.copy(); r = f(); new = (e.a & ~A) | (e.c != C).any(-1); z = pick(new); e.a[z] = A[z]; e.c[z] = C[z]; return r, new, z
def worn(f, kind):  # a wall after ten years without a brush: boards are gone, green climbs up from the ground
    def g(e, m, *a, **k):
        r = f(e, m, *a, **k)
        if STATE[0] == 4: e.__dict__.setdefault('wall', []).append(m)
        if STATE[0] != 1 or m.sum() < 900: return r
        X, Y = e.grid(); q = rnd(m.sum(), 3); ys, xs = np.nonzero(m); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        if kind != 'stone':
            for i in range(1 + int(m.sum() / 5200)):
                if kind == 'clap': w = q.integers(16, 40); x = q.uniform(x0, max(x0 + 1, x1 - w)); y = y0 + 7 * q.integers(1, max(2, (y1 - y0) // 7)); z = box_(e, x, y, x + w, y + 7)
                else: w = q.integers(14, 42); x = x0 + 9 * q.integers(0, max(1, (x1 - x0) // 9)); y = q.uniform(y0, max(y0 + 1, y1 - w)); z = box_(e, x, y, x + 9, y + w)
                z &= m; e.paint(z, .20 + .22 * (hsh(e, 52, 3) - .5), HOLLOW, CUT, line=None); e.c[z & ~np.roll(z, 1, 0)] = rgb(HOLLOW[0])
        z = m & (hsh(e, 53, 7) * .6 + hsh(e, 54, 2.4) * .4 > .50 + .9 * (y1 - Y) / max(30, y1 - y0)); e.paint(z, .46 + .3 * (hsh(e, 55, 2) - .5) - .12 * (X - x0) / max(1, x1 - x0), MOSSY if WHEN[0] != 3 else COLDG, CUT, line=None); return r
    return g
clap, vert, stonew, plaster = worn(clap, 'clap'), worn(vert, 'vert'), worn(stonew, 'stone'), worn(plaster, 'stone')
def crack(e, m, x, y, r, seed):  # a hole in a pane with its long splinters
    X, Y = e.grid(); a = np.arctan2(Y - y, X - x); g = rnd(seed, x, y); k = g.random(9); s = np.interp((a / (2 * np.pi) % 1) * 9, range(10), list(.45 + .75 * k) + [.45 + .75 * k[0]]); z = m & (np.hypot(X - x, Y - y) < r * s); e.paint(z, .14, HOLLOW, CUT, line=None); e.c[grow1(z) & m & ~z] = rgb(SKYG[5]); [e.dots([(x + np.cos(b) * q, y + np.sin(b) * q) for q in np.arange(r * .9, r * 1.7)], SKYG[5]) for b in g.random(3) * 6.28]
window1, door1, shutter1, sign1, flower1, creeper1, bush1, rail1, awning1, chim1, ridge1, ridgev1, blooms1, lantern1, eaves1 = window, door, shutter, signboard, flowerbox, creeper, bushlet, railing, awning, chimney, ridge, ridgev, blooms, lantern, eaves
def window(e, x0, y0, x1, y1, *a, **k):
    window1(e, x0, y0, x1, y1, *a, **k)
    if STATE[0] != 1: return
    w, h = x1 - x0, y1 - y0; I = box_(e, x0 + 3, y0 + 3, x1 - 3, y1 - 3) & np.isin(e.c[..., 0] << 16 | e.c[..., 1] << 8 | e.c[..., 2], [int(c, 16) for c in SKYG]); shade(e, I, SKYG, 2); g = rnd(x0, y0, 7); n = int(g.integers(0, 4)); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if n in (0, 3): crack(e, I, x0 + w * (.3 + .4 * g.random()), y0 + h * (.3 + .3 * g.random()), min(w, h) * .26, 1)
    b = [] if w < 15 else [[(.30, .36), (.74, .66)], [(.24, .20), (.52, .57), (.80, .75)], [(.66, .30)], [(.44, .58)]][n]
    for p, q in b: plank(e, x0 - 4, y0 + h * p, x1 + 4, y0 + h * q, 3.8 if w > 24 else 3)
def door(e, x, y1, w=40, h=82, *a, **k):
    door1(e, x, y1, w, h, *a, **k)
    if STATE[0] == 1: I = box_(e, x - w / 2, y1 - h, x + w / 2, y1) & np.isin(e.c[..., 0] << 16 | e.c[..., 1] << 8 | e.c[..., 2], [int(c, 16) for c in SKYG]); shade(e, I, SKYG, 2); d = 1 if rnd(x, y1).random() < .5 else -1; plank(e, x - w / 2 - 5, y1 - h * .55 - 5 * d, x + w / 2 + 5, y1 - h * .55 + 5 * d, 4); plank(e, x - w / 2 - 4, y1 - h * .24 + 4 * d, x + w / 2 + 4, y1 - h * .24 - 5 * d, 4)
def shutter(e, x0, y0, x1, y1, *a, **k):
    n = int(rnd(x0, y0, 9).integers(0, 4)) if STATE[0] == 1 else 0
    if n == 0 or n == 3: return shutter1(e, x0, y0, x1, y1, *a, **k)
    if n == 1: return [e.dots([(x0 + 2, y), (x0 + 3, y)], IRON[2]) for y in (y0 + 6, y1 - 6)] and None
    A, C = e.a.copy(), e.c.copy(); shutter1(e, x0, y0, x1, y1, *a, **k); new = (e.a & ~A) | (e.c != C).any(-1); N = e.c.copy(); e.a, e.c = A, C; ys, xs = np.nonzero(new); s = -1 if x0 % 2 else 1; yy = ys + 4; xx = xs + s * ((ys - int(y0)) * .17).astype(int); ok = (xx >= 0) & (xx < e.w) & (yy < e.h); e.c[yy[ok], xx[ok]] = N[ys[ok], xs[ok]]; e.a[yy[ok], xx[ok]] = True
def signboard(e, x0, y0, x1, y1, *a, chain=6, **k):
    if STATE[0] == 1: e.__dict__.setdefault('tilt', []).append((x0, y0, x1, y1, e.a.copy(), e.c.copy()))
    return sign1(e, x0, y0, x1, y1, *a, chain=chain, **k)
def tilted(e):  # one chain has come off: the sign hangs by the other
    for x0, y0, x1, y1, A, C in e.__dict__.get('tilt', []):
        z = box_(e, x0 - 2, y0 - 14, x1 + 2, y1 + 2); s = box_(e, x0 - 1.2, y0 - 1.2, x1 + 1.2, y1 + 1.2); ys, xs = np.nonzero(s & e.a); N = e.c.copy(); r = z & (s | (np.mgrid[0:e.h, 0:e.w][1] > (x0 + x1) / 2)); e.c[r] = C[r]; e.a[r] = A[r]; yy = ys + ((xs - x0 - 4) * .22).round().astype(int); xx = xs - ((ys - y0) * .16).round().astype(int); ok = (yy < e.h) & (xx >= 0); e.c[yy[ok], xx[ok]] = N[ys[ok], xs[ok]]; e.a[yy[ok], xx[ok]] = True
def lush(e, x, f, rx, ry, seed, R=None): pad(e, x, f - ry * .8, rx, ry, R or (MOSSY if WHEN[0] != 2 else OLIVE), -.02, seed, ln=8, wd=1.5, step=3.6, ragged=.6)
def flowerbox(e, x0, x1, y, kinds='ry', h=10, **k):
    if STATE[0] == 1: slab(e, x0, x1, y, y + h, GREYW, GWL, .0, 3, h / 2); [e.dots([(x + .6 * np.sin(j * .7 + x), y - j) for j in range(int(4 + 6 * rnd(x, y).random()))], DRYG[3 + int(x) % 2]) for x in np.arange(x0 + 3, x1 - 2, 3.4)]; return
    return None if STATE[0] == 2 else flower1(e, x0, x1, y, kinds, h, **k)
def creeper(e, P, w=7, seed=1, R=IVYG, l=0., fl=None): None if STATE[0] == 2 else creeper1(e, P, w * (1.35 if STATE[0] == 1 else 1), seed, R, l, None if STATE[0] == 1 else fl)
def bushlet(e, x, f, rx, ry, kinds='y', seed=1, *a, **k):
    if STATE[0] == 1: lush(e, x, f + 1, rx * 1.1, ry * 1.25, seed); [e.dots([(x + d + .25 * d / 8 * j, f - ry - j) for j in range(int(5 + 7 * rnd(seed, d + 90).random()))], (IVYG if WHEN[0] == 1 else DRYG)[3 + (d % 2)]) for d in range(-int(rx * .8), int(rx * .8), 4)]; return
    return None if STATE[0] == 2 else bush1(e, x, f, rx, ry, kinds, seed, *a, **k)
def blooms(e, L, big=2): None if STATE[0] in (1, 2) else blooms1(e, L, big)
def railing(e, x0, x1, y, h=22, *a, **k):
    if STATE[0] != 1 or x1 - x0 < 30: return rail1(e, x0, x1, y, h, *a, **k)
    g = rnd(x0, y, 3); X, Y = e.grid(); s = x0 + (x1 - x0) * (.2 + .5 * g.random()); w = 12 + 12 * g.random(); undone(e, lambda: rail1(e, x0, x1, y, h, *a, **k), lambda n: n & (X > s + 2 * np.sin(Y)) & (X < s + w + 2 * np.sin(Y * 1.3)) & (Y < y - 5 + 0 * X)); plank(e, s - 6, y - h + 5, s + w * .8, y + 3, 2.2, nails=0)
def awning(e, x0, x1, y0, y1, *a, **k):
    if STATE[0] != 1: return awning1(e, x0, x1, y0, y1, *a, **k)
    X, Y = e.grid(); g = rnd(x0, y0); T = [(x0 + (x1 - x0) * (i + .25 + .5 * g.random()) / 3, y0 + (y1 - y0) * (.1 + .5 * g.random()), .5 + .7 * g.random()) for i in range(3)]; A = lambda n: n & np.any([(np.abs(X - a_ - 1.6 * np.sin(Y * .9)) < (Y - b_) * s_ * .5) & (Y > b_) for a_, b_, s_ in T], 0); m, n, z = undone(e, lambda: awning1(e, x0, x1, y0, y1, *a, **k), A); e.c[grow1(z) & ~z & n] = rgb(HOLLOW[1]); return m
def chimney(e, x0, x1, y0, y1, *a, **k):
    if STATE[0] != 1: return chim1(e, x0, x1, y0, y1, *a, **k)
    X, Y = e.grid(); g = rnd(x0, 4); d = 10 + 8 * g.random(); J = y0 + d + 9 * np.array([g.random() for _ in range(99)])[np.clip(((X - x0) / 6).astype(int), 0, 98)] * (1 + 0 * X); k['cap'] = 0; undone(e, lambda: chim1(e, x0, x1, y0, y1, *a, **k), lambda n: n & (Y < J) & (X > x0 - 4) & (X < x1 + 4)); z = box_(e, x0 - 1, y0, x1 + 1, y1 if np.isscalar(y1) else 999) & e.a & ~np.roll(e.a, 1, 0); e.c[z] = rgb(STL)
def ridge(e, x0, x1, y, *a, **k):
    if STATE[0] == 0 or STATE[0] > 2: return ridge1(e, x0, x1, y, *a, **k)
    X, Y = e.grid(); gone = e.__dict__.get('gone', np.zeros_like(e.a)); col = np.zeros(e.w, bool); yy = int(np.clip(y + 6, 0, e.h - 1)); col |= gone[max(0, yy - 1):yy + 4].any(0); col = np.convolve(col, np.ones(7), 'same') > 0; undone(e, lambda: ridge1(e, x0, x1, y, *a, **k), lambda n: n & col[None, :]); m = box_(e, x0 + 2, y - 1.6, x1 - 2, y + 2.4) & col[None, :]; e.paint(m, .62 - .3 * (Y > y + .6), NEWW if STATE[0] == 2 else GREYW, CUT, line=None); rim(e, m, NWL if STATE[0] == 2 else GWL)
def debris(e, x0, x1, f, seed=1):  # what lies in front of it: tiles, a beam, high grass
    R, line = e.__dict__.get('tile', (TERRA, RFL)); g = rnd(seed, x0); X, Y = e.grid(); a = x0 + (x1 - x0) * (.10 + .2 * g.random()); plank(e, a, f + 6, a + 44, f + 2, 3.2, nails=0)
    for c, n in ((x0 + (x1 - x0) * (.72 + .18 * g.random()), 7), (x0 + 8 + 20 * g.random(), 4)):
        for i in range(n): x, y = c + (i - n / 2) * 6 + 3 * g.random(), f + 7 - (i % 3) * 3.4 * (i % 2); z = box_(e, x - 4, y - 2.6, x + 4, y + 2.6) & ((X - x) * (1 if i % 2 else -1) * .5 + (Y - y) < 3.2); e.paint(z, .64 + .2 * (g.random() - .5) - .1 * (Y - y), R, CUT, line=None); rim(e, z, line)
    for i in range(5): x = x0 + (x1 - x0) * g.random(); lush(e, x, f + 5, 7 + 5 * g.random(), 5, 60 + i)
def scaffold(e, x0, x1, f, top, door_, seed=1, lv=(58, 118), new=1):  # bamboo, rope, a few boards to stand on. The way to the door stays free
    g = rnd(seed, 8); n = max(3, round((x1 - x0) / 74)); P = [x0 + (x1 - x0) * i / n for i in range(n + 1)]; P = [p if abs(p - door_) > 29 else door_ + (30 if p >= door_ else -30) for p in P]; L = [f - v for v in lv if f - v > top + 8]
    a, b = P[0], P[1]; pole(e, a + 3, f + 2, b - 3, L[0], 1.7, -.12); pole(e, P[-1] - 3, f + 2, P[-2] + 3, L[0], 1.7, -.16) if abs(P[-2] - door_) > 31 else None
    for i, y in enumerate(L):
        for p, q in ([(x0 - 9, door_ - 26), (door_ + 26, x1 + 9)] if y > f - 92 else [(x0 - 9, x1 + 9)]):
            if q - p > 30: pole(e, p, y, q, y - (1 if i % 2 else -1), 2., .0 - .06 * i)
        s = (i * 2 + seed) % n; p, q = P[s] - 6, P[min(n, s + 2)] + 6; q = door_ - 24 if y > f - 92 and p < door_ - 24 < q else q; p = door_ + 24 if y > f - 92 and p < door_ + 24 < q else p; z = box_(e, p, y - 6, q, y - 1.5); X, Y = e.grid(); e.paint(z, .80 - .32 * (Y > y - 3) - .12 * (X - p) / (q - p) - .22 * (((X - p) % 31) < 1), NEWW, CUT, line=None); rim(e, z, NWL)
    for p in P: pole(e, p, top - 4 * (int(p) % 3), p, f + 9, 2.3); [rope(e, p, y) for y in L]
    s = 1 if door_ < (x0 + x1) / 2 else -1; lx = (x1 - 26) if s > 0 else (x0 + 26); ladder_(e, lx, L[-1] - 12, f + 10, 8, -s * 7)
    if new: bx = (x0 + 24) if s > 0 else (x1 - 40); heap(e, bx, f + 9, seed)
def ladder_(e, x, y0, y1, w=8, lean=0):
    from rig import bar; [bar(e, x + s * w, y1, x + s * w * .86 + lean, y0, 1.7, NEWW, NWL) for s in (-1, 1)]; [bar(e, x - w * .93 + lean * (y1 - y) / (y1 - y0), y, x + w * .93 + lean * (y1 - y) / (y1 - y0), y, 1.3, NEWW, NWL, .06) for y in np.arange(y0 + 7, y1 - 4, 10)]
def heap(e, x, f, seed=1):  # new tiles in stacks, a bucket of lime with its brush
    R, line = e.__dict__.get('tile', (TERRA, RFL))
    for j, (n, d) in enumerate(((5, 0), (3, 17))):
        for i in range(n): X, Y = e.grid(); z = box_(e, x + d - 8, f - 4 * i - 4, x + d + 8, f - 4 * i); e.paint(z, .72 - .03 * (X - x - d) - .2 * (Y > f - 4 * i - 1.6), R, CUT, line=None); rim(e, z, line)
    X, Y = e.grid(); c = x + 36; u = (Y - f + 13) / 13; z = (u > 0) & (u < 1) & (np.abs(X - c) < 7.4 - 1.8 * u); e.paint(z, .66 - .05 * (X - c) - .2 * (np.abs(u - .3) < .06), IRON, CUT, line=None); rim(e, z, IL); z = np.hypot((X - c) / 7.4, (Y - f + 13) / 2.6) < 1; e.paint(z, .9, CANV, CUT, line=None); rim(e, z, IL); bar_(e, c + 1, f - 14, c + 7, f - 25)
def bar_(e, *p):
    from rig import bar; bar(e, *p, 1.3, NEWW, NWL)
def state(f, n, x0, x1, fy, door_, top=None, seed=1, lv=(58, 118)):  # a house in one of its states. x0, x1: its walls, fy: its foot
    def g(*a, **k):
        STATE[0] = n
        try:
            e = f(*a, **k); tilted(e)
            if n == 1: debris(e, x0, x1, fy, seed)
            if n in (2, 3): scaffold(e, x0, x1, fy, top if top is not None else fy - 168, door_, seed, lv)
            return e
        finally: STATE[0] = 0
    return g
def goods(f): return lambda *a, **k: f(*a, **k) if whole() else None  # what is only there when somebody lives here
def whole(): return STATE[0] in (0, 3, 4)  # somebody lives here: goods on the shelves, wash on the line
def made(e, m): e.__dict__.setdefault('wall', []).append(m) if STATE[0] == 4 else None  # a wall that no brush of this kit painted: tell the carpenter about it
