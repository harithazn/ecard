# More houses of the village: where one eats
from village import *
from market import garlic, chili, banana, parasol, flags
from bread import loaf_, longloaf
from fest import tart, jug, bowlof, lampion, CHOC
loaf_, longloaf, tart, garlic, chili = map(goods, (loaf_, longloaf, tart, garlic, chili))
HON = ['5c2830', '94502c', 'c4843c', 'e0ac58', 'f0cc80', 'f8e4a8', 'fff8d8']; HNL = '34141c'
SUGAR = ['8c6078', 'bc94a0', 'dcc0bc', 'f0dccc', 'faf0e0', 'fffaf0', 'ffffff']; SUL = '5c3454'
PINKW = ['5c1c48', '903460', 'c05478', 'e07c90', 'f4a8a8', 'fcd0c4', 'fff0e4']; PKL = '380c34'
CREAMP = ['8c5c58', 'c08c74', 'e0b894', 'f4dcb4', 'fcf0d0', 'fffae8', 'ffffff']
def put(e, q, x, f, flip=0):  # another finished thing set down here: x its middle, f its foot
    Y, X = np.where(q.a); x0, x1, y1, y0 = X.min(), X.max(), Y.max(), Y.min(); a, c = q.a[y0:y1 + 1, x0:x1 + 1], q.c[y0:y1 + 1, x0:x1 + 1]
    if flip: a, c = a[:, ::-1], c[:, ::-1]
    L, T = int(round(x - (x1 - x0) / 2)), int(f - (y1 - y0)); H, W = a.shape; l, t, r, b = max(0, -L), max(0, -T), min(W, e.w - L), min(H, e.h - T); s = np.s_[T + t:T + b, L + l:L + r]; m = a[t:b, l:r]; e.c[s][m] = c[t:b, l:r][m]; e.a[s] |= m
def stool(e, x, f, h=24, R=WINE, line=WNL):  # a bar stool: round seat, three legs
    X, Y = e.grid(); [bar(e, x + a * .6, f - h + 3, x + a, f, 1.1, OAK, OL) for a in (-6, 6)]; bar(e, x, f - h + 3, x, f + 1, 1.1, OAK, OL, .08); bar(e, x - 5, f - 8, x + 5, f - 8, .8, OAK, OL); z = (np.hypot((X - x) / 8, (Y - f + h) / 3.2) < 1) | ((np.abs(X - x) < 8) & (Y > f - h) & (Y < f - h + 3)); e.paint(z, .66 - .02 * (X - x) - .2 * (Y > f - h + 1.5), R, CUT, line=None); rim(e, z, line)
def pot_(e, x, f, w, h, R=IRON, line=IL):  # a cooking pot with a lid
    X, Y = e.grid(); z = (np.abs(X - x) < w) & (Y > f - h) & (Y < f) & ~((np.abs(X - x) > w - 1.6) & (Y > f - 1.6)); e.paint(z, .66 - .30 * (X - x) / w / 2 - .12 * (np.abs(Y - f + h * .62) < .7), R, CUT, line=None); rim(e, z, line); z = (np.hypot((X - x) / (w + 1.2), (Y - f + h) / 3.4) < 1) & (Y < f - h + 1); e.paint(z, .78 - .04 * (X - x), R, CUT, line=None); rim(e, z, line); orb(e, x, f - h - 4, 1.7, BRASS, BRL, .1, 1.6, hi=1, back=0)
def cafe(at=1):  # Ravi's Kitchen: half of it is a bar under a straw roof, and whoever sits there has to try the soup. Red tin, honey walls, a table under a parasol
    e = Easel(420, 318); ax, f = 72, 292; X, Y = e.grid(); R = TERRA
    chimney(e, ax + 222, ax + 246, f - 262, f - 190, 'brick', seed=6)
    slope(e, ax + 36, ax + 262, f - 236, f - 184, 'tin', R, RFL, lean=4, rh=26, tw=40, seed=81); z = box_(e, ax + 34, f - 240, ax + 264, f - 234); e.paint(z, .72 - .2 * (X - ax) / 288 - .2 * (Y > f - 237), R, CUT, line=None); rim(e, z, RFL)
    z = box_(e, ax + 98, f - 233, ax + 134, f - 185); e.paint(z, .60 + .18 * np.cos((((X - ax - 36) / 5.) % 1 - .3) * 2 * np.pi) - .26 * (((Y - f + 236) % 26) > 24.8), IRON, CUT, line=None); [e.dots([(ax + 99 + i * 8, f - y) for i in range(5)], IL) for y in (231, 211, 187)]
    U = box_(e, ax + 44, f - 184, ax + 254, f - 166); clap(e, U, ax + 44, ax + 300, f - 184, HON, HNL, 6, 4, -.08); shade(e, U & (Y < f - 177), HON, 1); [window(e, ax + x - 15, f - 181, ax + x + 15, f - 168, None, nx=3, ny=1, sill=0, th=2.4) for x in (72, 124, 176, 228)]
    slope(e, ax - 12, ax + 300, f - 168, f - 120, 'tin', R, RFL, lean=8, rh=26, tw=40, seed=82, l=.0); shade(e, box_(e, ax + 44, f - 167, ax + 256, f - 162), R, 2)
    W = box_(e, ax, f - 118, ax + 288, f - 20); plaster(e, W, HON, HNL, ax, ax + 288, l=-.02, seed=4, bare=.10, B=BRK); under(e, W, f - 114, 13, HON); eaves(e, ax - 12, ax + 300, f - 121, TRIM, WHL, 6, lace=1)
    door(e, ax + 112, f - 20, 42, 84, TEAL, TL); window(e, ax + 22, f - 92, ax + 64, f - 46, WINE, nx=2, ny=2); shutter(e, ax + 9, f - 92, ax + 19, f - 44, TEAL, TL, heart=0); shutter(e, ax + 67, f - 92, ax + 77, f - 44, TEAL, TL, heart=0); lantern(e, ax + 84, f - 82)
    # the bar: a hole in the wall, shelves, pots on the fire, a counter with blue tiles
    K = box_(e, ax + 146, f - 102, ax + 280, f - 42); e.paint(K, .18 + .05 * hsh(e, 4, 5), HON, CUT, line=None); rim(e, K, HNL)
    for y, L in ((f - 74, 'jgbjygjb'),):
        b = box_(e, ax + 147, y, ax + 279, y + 3); e.paint(b, .62 - .2 * (Y > y + 1.5), OAK, CUT, line=None)
        for i, k in enumerate((ROSEC, SUN, LEAF, COBALT, CARROT, ROSEC, SUN, LEAF)): x = ax + 156 + i * 16.4; z = box_(e, x - 4.4, y - 10 - 2 * (i % 2), x + 4.4, y); e.paint(z, .62 - .05 * (X - x), k, CUT, line=None); rim(e, z, OL); z = box_(e, x - 5, y - 12 - 2 * (i % 2), x + 5, y - 9 - 2 * (i % 2)); e.paint(z, .74, CANV, CUT, line=None); rim(e, z, OL)
    [garlic(e, ax + 166 + i * 92, f - 96) for i in (0, 1)]; [chili(e, ax + 182 + i * 50, f - 92) for i in (0, 1)]; pot_(e, ax + 176, f - 46, 11, 15); pot_(e, ax + 204, f - 46, 9, 11, COBALT, '0c1440'); [e.dots([(ax + 176 + 1.6 * np.sin(k * .7) + d, f - 68 - k) for k in range(0, 12, 2)], CANV[3]) for d in ((-3, 3) if whole() else ())]; jug(e, ax + 260, f - 46, h=14, w=4.6)
    for i, d in enumerate((-7, 0, 7) if whole() else ()): orb(e, ax + 232 + d, f - 53, 4, (CARROT, SUN, LEAF)[i], OL, .06, 4, hi=1, back=0)
    z = (np.hypot((X - ax - 232) / 12, (Y - f + 50) / 7) < 1) & (Y > f - 50); e.paint(z, .66 - .03 * (X - ax - 232), CANV, CUT, line=None); rim(e, z, '0c1440'); e.dots([(ax + 222 + i * 4, f - 47) for i in range(6)], COBALT[3])
    z = box_(e, ax + 140, f - 46, ax + 286, f - 39); e.paint(z, .80 - .14 * (X - ax - 140) / 146 - .26 * (Y > f - 42) + .05 * (hsh(e, 5, 3) - .5), OAK, CUT, line=None); rim(e, z, OL)
    z = box_(e, ax + 145, f - 39, ax + 281, f - 15); q, r = (X - ax - 145) % 12, (Y - f + 39) % 12; e.paint(z, .84 - .10 * (X - ax - 145) / 136 - .24 * (Y < f - 35), CANV, CUT, line=None); k = (np.abs(q - 6) + np.abs(r - 6) < 4.4) & (np.abs(q - 6) + np.abs(r - 6) > 1.6) | (np.abs(q - 6) + np.abs(r - 6) > 9.6); e.paint(z & k, .52 - .10 * (X - ax - 145) / 136 - .2 * (Y < f - 35), COBALT, CUT, line=None); rim(e, z, '0c1440')
    # straw roof over it on two posts
    for x in (ax + 142, ax + 284): post(e, x, f - 98, f - 14, 3, LOGW, LGL)
    m = (Y > f - 126) & (Y < f - 88) & (X > ax + 128 + (f - 88 - Y) * .18) & (X < ax + 298 - (f - 88 - Y) * .18); roof(e, m, Y - f + 126, X - ax, 'thatch', STRAW_, SWL, 13, 9, 84, .10 - .16 * (X - ax - 128) / 170)
    for x, c_ in ((ax + 160, ROSEC), (ax + 214, SUN), (ax + 266, TEAL)): lampion(e, x, f - 80, 5.6, c_, OL)
    [[leaf_at(e, ax + 138, f - 84 + r * 7, np.pi / 2 + d * .55, 11 - r, 2.5, SUN, .04 - .04 * d) for d in (-1.3, 1.3, -.5, .5)] for r in (0, 1, 2)]; bar(e, ax + 138, f - 89, ax + 138, f - 74, 1.1, OAK, OL)
    # deck
    floor_(e, ax - 62, ax + 296, f - 20, f - 4, 6, LOGW, LGL, 10, .02, 5); [(e.paint(z, .40, LOGW, CUT, line=None), rim(e, z, LGL)) for z in (box_(e, x - 3, f - 4, x + 3, f + 3) for x in (ax - 52, ax + 10, ax + 74, ax + 150, ax + 220, ax + 288))]
    [stool(e, ax + x, f - 9) for x in (168, 204, 240)]; steps(e, ax + 90, ax + 134, f - 6, 2, 5, 5, LOGW, LGL)
    # parasol over a round table, lights on a string from the roof to a mast
    z = (np.hypot((X - ax + 14) / 21, (Y - f + 36) / 5) < 1); [bar(e, ax - 14 + a, f - 34, ax - 14 + a * 1.3, f - 9, 1.2, OAK, OL) for a in (-10, 10)]
    bar(e, ax - 14, f - 92, ax - 14, f - 10, 1.5, OAK, OL); e.paint(z, .78 - .008 * (X - ax + 14), OAK, CUT, line=None); rim(e, z, OL); z2 = (np.hypot((X - ax + 14) / 21, (Y - f + 39) / 5) >= 1) & z; shade(e, z2, OAK, 2)
    c0 = ax - 14; u = (X - c0) / 46; t = (Y - f + 122) / 34; m = (np.abs(u) < 1) & (t > 1 - np.sqrt(np.clip(1 - np.abs(u) ** 1.7, 0, 1)) * 1.0) & (t < 1 + .10 * np.abs(np.sin(u * 4 * np.pi))); s = u / np.maximum((1 - (1 - np.clip(t, .004, 1)) ** 2) ** (1 / 1.7), .05); k = np.floor((np.clip(s, -1, .999) * .5 + .5) * 7).astype(int) % 2
    for j, RR in ((0, R), (1, CANV)): e.paint(m & (k == j), .78 - .26 * (u * .5 + .5) - .16 * (t > .94) + .05 * (1 - t) - .06 * j, RR, CUT, line=None)
    if WHEN[0] == 3: lay(e, m, 7)
    fr = (np.clip(s, -1, .999) * .5 + .5) * 7 % 1; e.c[m & (fr < .05) & (np.abs(s) < .97)] = rgb(RFL); rim(e, m, RFL); orb(e, c0, f - 124, 2.6, BRASS, BRL, .1, 2.6, hi=1, back=0)
    [stool(e, c0 + x, f - 6, 18, TEAL, TL) for x in (-26, 26)]; jug(e, c0 + 6, f - 36, h=13, w=4.4); loaf_(e, c0 - 8, f - 36, 5.4, 6)
    P = [(ax - 60 + i * 2, f - 138 + 14 * np.sin(np.pi * (i * 2) / 52) + i * .1) for i in range(27)]; bar(e, ax - 62, f - 142, ax - 62, f - 4, 1.7, LOGW, LGL); e.dots(P, OL); [orb(e, P[i][0], P[i][1] + 3, 2.4, SUN, BRL, .2, 2.6, hi=1, back=0) for i in (4, 10, 16, 22)]
    for i in (4, 10, 16, 22): zz = np.hypot(X - P[i][0], Y - P[i][1] - 3) < 2.2; keep(e, zz)
    # the board with the soup of the day, pots
    signboard(e, ax + 92, f - 142, ax + 132, f - 107, chain=0); x, y = ax + 112, f - 122; z = (np.hypot((X - x) / 12, (Y - y - 1) / 8) < 1) & (Y > y - 1); e.paint(z, .62 - .03 * (X - x), WINE, CUT, line=None); rim(e, z, WNL); z = np.hypot((X - x) / 12, (Y - y + 1) / 2.6) < 1; e.paint(z, .7, CARROT, CUT, line=None); rim(e, z, WNL); [e.dots([(x + d + 1.2 * np.sin(k * .9), y - 6 - k) for k in range(6)], OAK[3]) for d in (-5, 0, 5)]
    z = (np.abs(X - ax - 62 - (f - Y) * .1) < 9) & (Y > f - 34) & (Y < f - 8); e.paint(z, .74 - .1 * (Y > f - 12), OAK, CUT, line=None); rim(e, z, OL); z = (np.abs(X - ax - 62 - (f - Y) * .1) < 6.6) & (Y > f - 31) & (Y < f - 13); e.paint(z, .30, SLT, CUT, line=None); [e.dots([(ax + 60 + i, f - 28 + j * 4) for i in range(8 - j % 3 * 2)], CANV[4]) for j in range(4)]
    vase(e, ax + 306, f + 3, 11, 19, COBALT, '0c1440'); pad(e, ax + 306, f - 18, 12, 10, IVYG, .0, 53, ln=6, wd=1.8, step=3.6); blooms(e, [(ax + 300, f - 21, 'y'), (ax + 310, f - 24, 'y'), (ax + 307, f - 15, 'o')]); vase(e, ax - 62, f + 5, 9, 15, TERRA, RFL); [leaf_at(e, ax - 62 + a, f - 10, -np.pi / 2 + a * .14, 20, 2., IVYG, .1 - .02 * a) for a in (-6, 5, -3, 3, 0)]; bushlet(e, ax + 32, f + 6, 12, 6, 'yo', 7); bushlet(e, ax + 250, f + 6, 12, 6, 'yr', 8)
    return e
STRAW_ = ['54301c', '7c5028', 'a87c38', 'cca04c', 'e4c46c', 'f4e098', 'fff6c8']; SWL = '341c14'
def sugarroof(e, x0, x1, y0, y1, seed=1, ax_c=(-999,)):  # a roof under icing: it is thick, it has run over the edge and stopped there, and somebody threw sugar crumbs on it
    X, Y = e.grid(); g = np.random.default_rng(seed); xs = np.arange(x0 - 20, x1 + 20); d = np.zeros(len(xs)); x = x0 - 6.
    while x < x1 + 6:
        w, h = g.uniform(5, 9), g.uniform(6, 20); u = (xs - x) / w; d = np.maximum(d, np.where(np.abs(u) < 1, h * np.sqrt(np.clip(1 - u ** 2, 0, 1)) ** .6, 0)); x += w * 1.5
    lo = y1 + np.interp(np.arange(e.w), xs, d)[None, :]; lean = 8 * (1 - np.clip((Y - y0) / (y1 - y0), 0, 1)); m = (X > x0 + lean) & (X < x1 - lean) & (Y > y0 + 1.6 * np.sin(X * .11 + 1)) & (Y < lo); n = hsh(e, seed, 16); e.paint(m, .80 - .20 * (X - x0) / (x1 - x0) + .10 * (n - .5) + .09 * np.sin((Y - y0) * .30 + 2.2 * np.sin(X * .045 + seed) + 1.1 * np.sin(X * .13)) - .16 * (np.hypot((X - ax_c[0] - 6) / 42, (Y - y0 - 12) / 11) < 1) - .16 * (lo - Y < 3.2) + .10 * (np.abs(lo - Y - 6) < 1.6) * (Y > y1 - 3) - .05 * (Y - y0 < 3), SUGAR, CUT, line=None); rim(e, m, SUL)
    for i in range(int((x1 - x0) * (y1 - y0) / 92)):
        x, y = g.uniform(x0 + 12, x1 - 12), g.uniform(y0 + 7, y1 - 2); a = g.uniform(0, np.pi); R = (TERRA, SUN, TEAL, COBALT, ROSEC)[i % 5]; L = [(x + k * np.cos(a), y + k * np.sin(a)) for k in np.linspace(-1.9, 1.9, 6)]; e.dots([(p + 1, q + 1) for p, q in L], SUGAR[2]); e.dots([(p, q + 1) for p, q in L], R[2]); e.dots(L, R[4])
    if STATE[0] in (1, 2):  # the icing broke, and under it one sees how the house is made
        xx = (X - x0) / (x1 - x0); nn = hsh(e, seed + 4, 7) - .5; nb = hsh(e, seed + 5, 2.4) - .5
        if STATE[0] == 1: h = np.zeros_like(m); [h.__ior__(np.hypot((X - x0 - (x1 - x0) * a) / rx, (Y - y0 - b) / ry) + nn * .9 + nb * .3 < 1) for a, b, rx, ry in ((.08, 40, 26, 22), (.62, 22, 40, 26), (.83, 48, 26, 16))]
        else: h = xx + .05 * np.floor((Y - y0) / 12 % 2) * .6 + nn * .14 > .56
        h &= m & (Y < lo - 5) if STATE[0] == 1 else m & (Y < y1 + 1); gone_ = m & (Y >= y1 + 1) & (xx > .56) if STATE[0] == 2 else h & False; e.a[gone_] = False; ed = grow1(grow1(h)) & m & ~h; e.paint(ed, .46, PINKW, CUT, line=None) if STATE[0] == 1 else None; rafters(e, h, Y - y0, X - x0, NEWW if STATE[0] == 2 else GREYW, NWL if STATE[0] == 2 else GWL, 12, 17, 0., h & (Y < y0 + 14) if STATE[0] == 1 else None, 1. if STATE[0] == 2 else 2.); e.c[h & ~np.roll(h, 2, 0)] = rgb(HOLLOW[0])
        if STATE[0] == 1:
            old = m & ~h; shade(e, old & (hsh(e, seed + 6, 9) > .56), SUGAR, 1); e.paint(old & (hsh(e, seed + 7, 5) > .86), .46, MOSSY, CUT, line=None)
            for a, b in ((.30, 6), (.47, 30), (.70, 52), (.20, 44)): x, y = x0 + (x1 - x0) * a, y0 + b; g2 = rnd(a * 100, b); P_ = []; [P_.append((x := x + g2.uniform(-1.5, 1.9), y := y + 1)) for _ in range(20)]; P_ = [(p, q) for p, q in P_ if old[int(min(q, e.h - 1)), int(p)]]; e.dots(P_, SUL); e.dots([(p + 1, q) for p, q in P_], SUGAR[2])
    return m
def bigcake(e, x, f):  # the cake on the roof: two layers, cream that ran down, one cherry as big as a head
    X, Y = e.grid()
    for w, y0, y1, R, L_ in ((31, f - 30, f, ROSEC, PKL), (20, f - 54, f - 28, CHOC, '200c10')):
        z = (np.abs(X - x) < w) & (Y > y0) & (Y < y1 + 3.4 * np.sqrt(np.clip(1 - ((X - x) / w) ** 2, 0, 1))); e.paint(z, .62 - .32 * (X - x) / w / 1.6 - .10 * (np.abs(Y - y0 - 17) < 1.4), R, CUT, line=None); rim(e, z, L_)
        dr = y0 + 5 + 5 * np.abs(np.sin((X - x) / w * 7.6 + w)) + 3.4 * np.sqrt(np.clip(1 - ((X - x) / w) ** 2, 0, 1)); z = (np.hypot((X - x) / (w + 1.4), (Y - y0) / 6) < 1) | ((np.abs(X - x) < w + 1.4) & (Y > y0) & (Y < dr)); e.paint(z, .84 - .24 * (X - x) / w / 1.6 - .14 * (dr - Y < 2) + .06 * (Y < y0), SUGAR, CUT, line=None); rim(e, z, SUL)
        for i in range(7 if w > 25 else 5): u = (i - (3 if w > 25 else 2)) / (3.2 if w > 25 else 2.4); orb(e, x + u * w, y1 + 2 + 3 * np.sqrt(max(0, 1 - u * u)), 3.4, SUGAR, SUL, .10 - .1 * u, 3, hi=1, back=0)
    orb(e, x, f - 65, 8.4, TERRA, RFL, .06, 8, hi=1, back=1); [e.dots([(x + k * .45 + d, f - 73 - k) for k in range(13)], LEAF[2 + d]) for d in (0, 1)]; leaf_at(e, x + 5, f - 84, -.3, 13, 3, LEAF, .06)
cake0 = bigcake
def bigcake(e, x, f):  # broken: it leans, somebody was hungry, and the cherry rolled away. Half repaired: it has to wait for its roof
    if STATE[0] == 2: return
    if STATE[0] != 1: return cake0(e, x, f)
    A, C = e.a.copy(), e.c.copy(); cake0(e, x, f); new = (e.a & ~A) | (e.c != C).any(-1); N = e.c.copy(); e.a, e.c = A, C; ys, xs = np.nonzero(new); X, Y = e.grid(); bite = np.hypot(X - x - 30, Y - f + 22) < 15 + 2 * np.sin(np.arctan2(Y - f + 22, X - x - 30) * 9); edge = grow1(bite) & new & ~bite
    for a, b in zip(xs, ys):
        if b < f - 57 or bite[b, a]: continue
        q = f - b; xx, yy = a - int(q * .24), b + int((x - a) * .16) + 2
        if 0 <= xx < e.w and 0 <= yy < e.h: e.c[yy, xx] = rgb(CHOC[1]) if edge[b, a] else N[b, a]; e.a[yy, xx] = True
def bakery(at=1):  # the Cake Shop: icing for a roof, and the smell of it reaches the fountain. Benny started it with one oven and his grandmother's recipe
    e = Easel(390, 372); ax, f = 44, 344; X, Y = e.grid(); P, PL = PINKW, PKL
    chimney(e, ax + 228, ax + 252, f - 278, f - 216, 'brick', seed=6)
    U = box_(e, ax + 4, f - 172, ax + 284, f - 118); clap(e, U, ax, ax + 288, f - 172, P, PL, 7, 4, .0); under(e, U, f - 158, 16, P)
    [(window(e, ax + x - 17, f - 158, ax + x + 17, f - 124, CREAMP, nx=2, ny=2, sill=0), flowerbox(e, ax + x - 18, ax + x + 18, f - 121, k, 7, seed=x)) for x, k in ((50, 'wy'), (144, 'yw'), (238, 'wy'))]
    sugarroof(e, ax - 8, ax + 296, f - 246, f - 176, 5, (ax + 92,)); bigcake(e, ax + 92, f - 236)
    G_ = box_(e, ax, f - 118, ax + 288, f - 22); clap(e, G_, ax, ax + 288, f - 118, P, PL, 7, 5, .0); under(e, G_, f - 92, 12, P); [corner(e, x, f - 118, f - 22, 5, l=l_) for x, l_ in ((ax, 0), (ax + 283, -.14))]
    door(e, ax + 144, f - 22, 42, 82, CHOC, '200c10', F=CREAMP, FL=PKL)
    # shop window with everything that came out of the oven today
    z = box_(e, ax + 12, f - 84, ax + 116, f - 34); e.paint(z, .80, CREAMP, CUT, line=None); rim(e, z, PKL); z = box_(e, ax + 16, f - 80, ax + 112, f - 38); e.paint(z, .40 - .08 * (Y < f - 72), HON, CUT, line=None); rim(e, z, PKL); keep(e, z)
    for y in (f - 58, f - 39): b = box_(e, ax + 17, y, ax + 111, y + 2.4); e.paint(b, .86 - .2 * (Y > y + 1), CREAMP, CUT, line=None); rim(e, b, PKL)
    [loaf_(e, ax + 26 + i * 14, f - 59, 6.2, 8, .04) for i in range(3)]; [longloaf(e, ax + 78 + i * 20, f - 59 - 0 * i, 9, 7) for i in range(2)]; tart(e, ax + 32, f - 40, 11, 11); [cup_(e, ax + 54 + i * 12, f - 40, (ROSEC, CHOC, SUN)[i]) for i in range(3)]; tart(e, ax + 98, f - 40, 10, 10); e.dots([(ax + 20 + i, f - 78 + i) for i in range(12)] + [(ax + 24 + i, f - 78 + i) for i in range(6)], 'ffffff')
    window(e, ax + 190, f - 84, ax + 258, f - 38, CREAMP, F=CREAMP, line=PKL, nx=3, ny=2); flowerbox(e, ax + 190, ax + 258, f - 34, 'rwp', 9, seed=3); lantern(e, ax + 174, f - 74)
    awning(e, ax - 2, ax + 290, f - 124, f - 96, ROSEC, PKL, n=17)
    z = box_(e, ax - 3, f - 24, ax + 291, f - 9); k = (np.floor((X - ax + (Y - f) * .5) / 12) + np.floor((Y - f + 24) / 6)).astype(int) % 2; e.paint(z & (Y < f - 12), .80 - .14 * (X - ax) / 288, CREAMP, CUT, line=None); e.paint(z & (Y < f - 12) & (k > 0), .60 - .14 * (X - ax) / 288, ROSEC, CUT, line=None); e.paint(z & (Y >= f - 12), .54 - .16 * (X - ax) / 288, STN, CUT, line=None); rim(e, z, STL); S_ = box_(e, ax - 2, f - 9, ax + 290, f); stonew(e, S_, size=12, seed=8, l=-.04); steps(e, ax + 122, ax + 166, f - 10, 2, 5, 6)
    # a round table with a cake on it, and the day's flour
    c = ax - 4; bar(e, c, f - 22, c, f + 6, 2, CREAMP, PKL); z = np.hypot((X - c) / 9, (Y - f - 6) / 2.6) < 1; e.paint(z, .6, CREAMP, CUT, line=None); rim(e, z, PKL); z = np.hypot((X - c) / 22, (Y - f + 23) / 6) < 1; e.paint(z, .90 - .008 * (X - c) - .2 * (np.hypot((X - c) / 22, (Y - f + 25) / 6) > 1) * (Y > f - 23), CREAMP, CUT, line=None); rim(e, z, PKL); tart(e, c, f - 23, 11, 12); [stool(e, c + x, f + 5, 17, ROSEC, PKL) for x in (-29, 29)]
    for x, h in ((ax + 212, 23), (ax + 230, 19)):
        u = (X - x) / 10; z = (np.abs(u) < 1 - .18 * ((Y - f - 5 + h * .5) / (h * .6)) ** 2) & (Y > f + 5 - h) & (Y < f + 5); e.paint(z, .74 - .16 * u - .1 * (Y > f) + .08 * (hsh(e, int(h), 4) - .5), CANV, CUT, line=None); rim(e, z, OL); z = box_(e, x - 6, f + 1 - h, x + 6, f + 6 - h); e.paint(z, .80 - .1 * u, CANV, CUT, line=None); rim(e, z, OL); e.dots([(x - 6 + i, f + 6 - h) for i in range(13)], TERRA[2]); leaf_at(e, x - 2, f - h * .32 + 4, -1.2, 8, 2, SUN, -.1)
    crate(e, ax + 242, f - 10, ax + 272, f + 6, n=3, d=5); [loaf_(e, x, y, 6, 8) for x, y in ((ax + 249, f - 14), (ax + 264, f - 14), (ax + 257, f - 11))]
    for x, k, s_ in ((ax + 302, 'pwr', 52),): vase(e, x, f + 4, 11, 19, CREAMP, PKL); pad(e, x, f - 17, 12, 10, IVYG, .0, s_, ln=6, wd=1.8, step=3.6); blooms(e, [(x + a, f - 17 + b, k[i % 3]) for i, (a, b) in enumerate(((-6, -2), (2, -6), (7, 1), (-2, 4)))])
    bushlet(e, ax + 62, f + 5, 12, 6, 'pw', 11); bushlet(e, ax + 94, f + 5, 12, 6, 'wp', 12); bushlet(e, ax + 186, f + 5, 12, 6, 'pw', 13); return e
def cup_(e, x, f, R):  # a small cake in its paper
    X, Y = e.grid(); z = (np.abs(X - x) < 3.4 + (f - Y) * .22) & (Y > f - 6) & (Y < f); e.paint(z, .58 - .16 * (((X - x + 20) % 2) < 1), CREAMP, CUT, line=None); rim(e, z, PKL); orb(e, x, f - 8, 4.6, R, PKL, .1, 3.6, hi=1, back=0); e.dots([(x, f - 12), (x + 1, f - 12), (x, f - 13)], TERRA[3])
cup_ = goods(cup_)
