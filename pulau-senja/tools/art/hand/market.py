# The market and the square: stalls with things you would really buy, parasols, the notice board, the well
from street import *
from stone import GREY, GL, MOSS, ML, BARE
CANV = ['8c7068', 'b89c84', 'dcc4a0', 'f4e4c4', 'fff6e0', 'fffdf4', 'ffffff']; CVL = '4a302c'; TILE = ['5c1a20', '8c2c28', 'bc4430', 'dc6840', 'f09458', 'fcc488', 'fff0cc']; TLL = '300c16'
SLATE = ['1c2c44', '2c4460', '446480', '64889c', '90b0b8', 'c0d8d4', 'f0f8f0']; SLL = '0e1626'
def awning(e, x0, x1, y0, y1, A, AL, n=10, lean=5, B=CANV, BL_=CVL):  # cloth in stripes: it falls forward, bellies a little between its ribs, ends in round flaps with the shade under them
    X, Y = e.grid(); t = (Y - y0) / (y1 - y0); a = x0 + lean * (1 - t); b = x1 - lean * (1 - t); u = (X - a) / (b - a); k = np.floor(u * n); q = u * n - k; w = (x1 - x0) / n; flap = y1 + 7.5 * np.sqrt(np.clip(1 - (2 * q - 1) ** 2, 0, 1)) * .86 + 1; m = (u > 0) & (u < 1) & (Y > y0) & (Y < flap)
    for s, R in ((0, B), (1, A)): z = m & (k % 2 == s); fold = .10 * np.sin(q * np.pi) - .10 * (q > .8); e.paint(z, (.52 if s else .72) - .18 * t - .14 * (u - .4) + fold - .16 * (Y > y1 - .2) + .12 * (np.abs(t - .12) < .05), R, CUT, line=None)
    rim(e, m, WBL); seam = m & (np.abs(Y - y1 + .4) < .6); shade(e, seam, B, 2); [shade(e, seam & (k % 2 == s), R, 2) for s, R in ((0, B), (1, A))]; e.c[m & (q < 1 / w) & (k > 0) & (Y > y1)] = rgb(WBL)
    for i in range(1, n): z = m & (np.abs(X - (a + (b - a) * i / n)) < .55) & (Y < y1); e.c[z] = rgb(A[1])
    r_ = (X > x0 + lean - 2.5) & (X < x1 - lean + 2.5) & (np.abs(Y - y0 + .4) < 1.9); e.paint(r_, .66 - .2 * u - .14 * (Y - y0), WOODB, CUT, line=None); rim(e, r_, WBL); return m
def under(e, m, by, R):  # the shade the awning throws on what stands behind it
    s = np.zeros_like(m); [s.__ior__(np.roll(m, k, 0)) for k in range(1, by)]; shade(e, s & ~m, R, 2)
def tiles(e, m, x0, y0, w, h, R=TILE, line=TLL, seed=0, lean=0, l=0.):  # round tiles: every row hangs over the next, every tile is lit from the left and has its own tone
    X, Y = e.grid(); g = np.random.default_rng(seed); own = g.random((40, 60)); r_ = np.floor((Y - y0) / h).astype(int); s = (Y - y0) / h - r_; c = (X - x0 + (r_ % 2) * w / 2) / w; k = np.floor(c).astype(int); q = c - k; o = own[np.clip(r_, 0, 39), np.clip(k + 4, 0, 59)]; s = s - .20 * (1 - np.abs(2 * q - 1) ** 2.4); up = s < 0; s = s + 1. * up
    e.paint(m, .56 + l - .22 * (q - .35) + .13 * (o - .5) + .13 * (np.abs(q - .30) < .11) - .26 * (s < .2) + .06 * (s > .8), R, CUT, line=None); e.c[m & ((q < .9 / w) | (q > 1 - .5 / w)) & (s > .2)] = rgb(R[0]); e.c[m & (s < 1.05 / h) & (r_ > 0) & (np.abs(2 * q - 1) < .9)] = rgb(R[0]); e.c[m & (s > 1.05 / h) & (s < 2.1 / h) & (r_ > 0)] = rgb(R[1]); rim(e, m, line)
def tag(e, x, y, c=CREAM_):  # a small price tag on a stick
    X, Y = e.grid(); e.dots([(x, y + k) for k in range(3, 8)], WOODB[1]); m = (np.abs(X - x) < 3.6) & (np.abs(Y - y) < 2.7); e.paint(m, .84 - .08 * (X - x), c, CUT, line=None); rim(e, m, WBL); e.dots([(x - 2, y - .6), (x - 1, y - .6), (x + 1, y - .6), (x - 2, y + 1), (x, y + 1)], WOODB[2])
def tray(e, x0, x1, y, h=7, R=PINE, line=PNL):  # a tray that leans towards you: only its front board is seen
    X, Y = e.grid(); m = (X > x0) & (X < x1) & (Y > y - h) & (Y < y); u = (X - x0) / (x1 - x0); e.paint(m, .62 - .2 * u + .2 * (Y < y - h + 1.6) - .2 * (Y > y - 1.6) - .1 * (np.abs(Y - y + h / 2) < .6), R, CUT, line=None); rim(e, m, line); nail(e, x0 + 2, y - h / 2); nail(e, x1 - 2, y - h / 2)
def booth(e, f, x0, x1, A, AL, seed=0):  # posts, a dark back wall with a shelf, the counter, its front of boards
    X, Y = e.grid(); m = (X > x0 + 3) & (X < x1 - 3) & (Y > f - 88) & (Y < f - 34); gr = ((X - x0) % 9) < 1; e.paint(m, .22 - .08 * (X - x0) / (x1 - x0) - .12 * gr - .10 * (Y < f - 70), WOODB, CUT, line=None)
    z = (X > x0 + 3) & (X < x1 - 3) & (np.abs(Y - f + 60) < 1.7); e.paint(z, .56 - .2 * (X - x0) / (x1 - x0) - .14 * (Y - f + 60), WOODB, CUT, line=None); rim(e, z, WBL); e.c[(X > x0 + 3) & (X < x1 - 3) & (Y > f - 57.4) & (Y < f - 55)] = rgb(WOODB[0])
    for a, l in ((x0 + 2.5, .06), (x1 - 2.5, -.08)): m = (np.abs(X - a) < 3) & (Y > f - 92) & (Y < f); e.paint(m, .58 + l - .09 * (X - a) + .06 * np.sin(Y * .5 + a), WOODB, CUT, line=None); rim(e, m, WBL)
    m = (X > x0) & (X < x1) & (Y > f - 30) & (Y < f - 1); n = 11; c = (X - x0) / (x1 - x0) * n; k = np.floor(c).astype(int); q = c - k; own = np.random.default_rng(seed).random(30)[np.clip(k, 0, 29)]; gr = val(e.w, e.h, 1, seed + 3)[np.clip((Y / 6 + k * 7).astype(int), 0, e.h - 1), np.clip((q * 4 + k * 5).astype(int), 0, e.w - 1)]; e.paint(m, .54 - .18 * (X - x0) / (x1 - x0) + .16 * (own - .5) + .14 * (gr - .5) - .30 * (q < .1) + .1 * ((q > .1) & (q < .24)) - .22 * (Y < f - 26) - .10 * (Y > f - 5), WOODB, CUT, line=None); rim(e, m, WBL)
def bench_top(e, f, x0, x1):  # the board of the counter, drawn after what stands at its back edge
    X, Y = e.grid(); m = (X > x0 - 3) & (X < x1 + 3) & (Y > f - 36) & (Y < f - 30); u = (X - x0) / (x1 - x0); e.paint(m, .84 - .2 * u - .28 * (Y > f - 32.4) + .06 * np.sin(X * .35), PINE, CUT, line=None); rim(e, m, PNL)
def flags(e, f, x0, x1, R1, L1, n=7):  # a string of little flags along the front of the counter
    X, Y = e.grid(); w = (x1 - x0) / n
    for i in range(n): c = x0 + w * (i + .5); R, L = (R1, L1) if i % 2 == 0 else (CANV, CVL); h = 9.5; d = (Y - f + 28.5) / h; m = (d > 0) & (d < 1) & (np.abs(X - c) < (w / 2 - 1.2) * (1 - d)); e.paint(m, (.48 if i % 2 == 0 else .66) - .2 * (X - c) / w - .1 * (d < .2), R, CUT, line=None); rim(e, m, L)
def garlic(e, x, y):  # a plait of garlic: fat bulbs left and right of a straw cord
    X, Y = e.grid(); e.dots([(x, y - k) for k in range(1, 7)], HAY_[3])
    for k in range(3):
        for d in (-2.5, 2.5): m = np.hypot(X - x - d, (Y - y - k * 5.6 - (d > 0) * 2.4) * .95) < 2.5; e.paint(m, .64 - .18 * (X - x - d) / 2.7 - .14 * (Y - y - k * 5.6 - (d > 0) * 2.4) / 2.7, CANV, CUT, line=None); rim(e, m, CVL); e.dots([(x + d + .6, y + k * 5.6 + (d > 0) * 2.4), (x + d + .6, y + k * 5.6 + 1 + (d > 0) * 2.4)], CANV[2])
def chili(e, x, y):  # a bunch of chillies, tips down
    e.dots([(x, y - k) for k in range(1, 6)], HAY_[2]); [lf(e, x + d * .8, y + (k % 2) * 1.5, 11 + (k % 3), 1.9, 90 - d * 9, .06 - .04 * d, APP, '38081c', None, .3, .35, .6, 0) for k, d in enumerate((-2, 2, -1, 1, 0))]; e.dots([(x - 1, y), (x, y), (x + 1, y), (x, y - 1)], LEAF[3])
def banana(e, x, y): [lf(e, x + d * .7, y + k * 5, 10, 2.5, 90 + d * 13, .08 - .03 * d, GOLD, MRL, None, .5, .5, .5, 0) for k in range(2) for d in (-3, -1, 1, 3)]; e.dots([(x, y - 1), (x, y - 2), (x + 1, y - 1), (x, y - 3)], HAY_[1])
def pineapple(e, x, y):  # scales in two directions, a tuft on top
    X, Y = e.grid(); [lf(e, x, y - 5, 7 + (k % 2), 1.5, -90 + (k - 2) * 24, .02, LEAF, LL, None, .1, .5, .7, 0) for k in range(5)]; m = ((X - x) / 4.6) ** 2 + ((Y - y) / 6) ** 2 < 1; p = ((X + Y) % 3.4 < 1) | ((X - Y + 99) % 3.4 < 1); e.paint(m, .66 - .07 * (X - x) - .03 * (Y - y) - .26 * p, MAR, CUT, line=None); rim(e, m, MRL)
def stallr():  # greengrocer: tomatoes, lemons, cabbages, aubergines and oranges in trays; above them chillies, garlic, bananas and two pineapples
    e = Easel(150, 138); f = 124; x0, x1 = 16, 132; booth(e, f, x0, x1, APP, '38081c', 3); X, Y = e.grid(); pineapple(e, 62, f - 67); pineapple(e, 73, f - 67); [orb(e, x, f - 65, 3.6, MAR, MRL, -.06, 3.5, hi=1, back=0) for x in (85, 92, 99)]; [orb(e, x, f - 66, 4.6, LIMEY, '0e2818', -.06, 4.2, hi=1, back=0) for x in (37, 47)]
    chili(e, 26, f - 77); banana(e, 112, f - 78); garlic(e, 122, f - 76)
    L = ((20, 42, 'a'), (43, 64, 'l'), (65, 86, 'c'), (87, 107, 'u'), (108, 129, 'o')); AUB = ['24103c', '3c1c60', '5c3088', '8450b4', 'b484dc', 'e0c4f8', 'ffffff']
    for a, b, k in L:
        n = [(a + 5, f - 44), ((a + b) / 2, f - 45), (b - 5, f - 44), (a + 8, f - 49), (b - 8, f - 49)]
        m = (X > a) & (X < b) & (Y > f - 47) & (Y < f - 38); e.paint(m, .06, WOODB, CUT, line=None)
        if k == 'u': [(lf(e, x - 2, y + 2, 9, 2.8, -40, .04, AUB, '140824', None, .2, .8, .5, 0), e.dots([(x - 3, y + 2), (x - 2, y + 1)], LEAF[3])) for x, y in sorted(n, key=lambda t: t[1])]
        elif k == 'l': [(orb(e, x, y, 4.1, GOLD, MRL, .04, 3.5, hi=1, back=1), e.dots([(x + 4, y)], GOLD[2])) for x, y in sorted(n, key=lambda t: t[1])]
        else: heap(e, [(x, y, k) for x, y in n], 4.2)
        tray(e, a, b, f - 36, 5)
    bench_top(e, f, x0, x1); flags(e, f, x0 + 3, x1 - 3, APP, '38081c'); tag(e, 42, f - 42); tag(e, 86, f - 42)
    m = awning(e, 6, 142, f - 120, f - 84, APP, '38081c', 10); under(e, m, 7, WOODB)
    crate(e, 108, f - 10, 138, f + 9, PINE, PNL, 2, 5, 0, 5); heap(e, [(114, f - 15, 'c'), (123, f - 16, 'c'), (132, f - 15, 'c'), (118, f - 20, 'c'), (128, f - 21, 'c')], 4.2); z = (X > 108) & (X < 138) & (np.abs(Y - f + 9) < 1.3); e.paint(z, .88 - .24 * (X - 108) / 30, PINE, CUT, line=None); e.c[(X > 107) & (X < 139) & (np.abs(Y - f + 10.6) < .6)] = rgb(PNL)
    basket(e, 17, f + 7, 11, 13); heap(e, [(10, f - 9, 'a'), (17, f - 10, 'a'), (24, f - 9, 'a'), (13.5, f - 15, 'a'), (20.5, f - 15, 'a')], 4.2); basket_lip(e, 17, f + 7, 11, 13); return e
def basket(e, x, f, w, h):  # wicker, wider at the top
    X, Y = e.grid(); hw = w - .16 * (Y - f + h); m = (Y > f - h) & (Y < f) & (np.abs(X - x) < hw); u = (X - x) / w; p = (np.floor((X - x + 50) / 2.7) + np.floor((Y - f + 50) / 2.3)) % 2; e.paint(m, .52 - .24 * u + .18 * p - .08 * (Y > f - 2.5), HAY_, CUT, line=None); rim(e, m, HL)
def basket_lip(e, x, f, w, h): X, Y = e.grid(); z = (np.abs(Y - f + h) < 1.6) & (np.abs(X - x) < w + 1.3); e.paint(z, .76 - .24 * (X - x) / w - .2 * (((X + Y) % 3) < 1), HAY_, CUT, line=None); rim(e, z, HL)
def jam(e, x, f, R, L, cloth):  # a jar with a cloth over its lid
    X, Y = e.grid(); m = (np.abs(X - x) < 3.6) & (Y > f - 9) & (Y < f); e.paint(m, .56 - .11 * (X - x) + .10 * (Y > f - 3), R, CUT, line=None); rim(e, m, L); e.dots([(x - 2, f - 7), (x - 2, f - 6), (x - 2, f - 5), (x - 2, f - 3)], 'ffffff'); z = (np.abs(X - x) < 4.4 - .5 * (Y < f - 11)) & (Y > f - 12.4) & (Y < f - 8.4 + .6 * np.sin(X * 2)); e.paint(z, .72 - .12 * (X - x) / 2 - .2 * ((np.floor(X / 1.6) + np.floor(Y / 1.6)) % 2), cloth, CUT, line=None); rim(e, z, L)
def loafs(e, x, y, l=0.):  # a round loaf with three cuts
    X, Y = e.grid(); m = ((X - x) / 7.4) ** 2 + ((Y - y) / 4.6) ** 2 < 1; m &= Y < y + 3; e.paint(m, .56 + l - .05 * (X - x) - .07 * (Y - y), MAR, CUT, line=None); rim(e, m, MRL); [e.dots([(x + d + k * .5, y - 2.5 + k) for k in range(4)], GOLD[5]) for d in (-4, -.6, 3)]
def flower_pail(e, x, f, R, RL_, kind, seed=0):  # a zinc pail full of one kind of cut flower
    X, Y = e.grid(); g = np.random.default_rng(seed)
    for k in range(7): a = -90 + (k - 3) * 15; lf(e, x + (k - 3) * .9, f - 12, 13, 1.8, a, -.06, LEAF, LL, None, .1, .6, .7, 0)
    for dx, dy in ((-6.5, -19), (6.5, -19), (0, -23), (-3.6, -16.5), (3.8, -16), (-.2, -18.6)): face(e, x + dx, f + dy, 3.9, 3.6, kind, R, RL_, g.random() * 6, None, l=.02, sep=2); e.dots([(x + dx, f + dy), (x + dx + 1, f + dy)], GOLD[3] if R is not GOLD else MAR[1])
    hw = 6.6 - .12 * (Y - f + 13); m = (Y > f - 13) & (Y < f) & (np.abs(X - x) < hw); u = (X - x) / 6.6; e.paint(m, .52 - .24 * u + .26 * (np.abs(u + .45) < .14) - .2 * (np.abs(Y - f + 8) < .6), IRON, CUT, line=None); rim(e, m, IL); z = (np.abs(Y - f + 13) < 1.3) & (np.abs(X - x) < 7.6); e.paint(z, .74 - .24 * u, IRON, CUT, line=None); rim(e, z, IL)
def firpail(e, x, f):  # in winter: fir twigs and red berries
    X, Y = e.grid()
    for k in range(9): a = -90 + (k - 4) * 17; lf(e, x + (k - 4) * .8, f - 12, 15 - abs(k - 4), 2.5, a, .04 - .03 * (k % 2) - .02 * (k - 4), DEEP, '081c28', None, .1, .45, .6, 1)
    for dx, dy in ((-5, -19), (4, -21), (0, -17), (7, -17), (-1, -24)): orb(e, x + dx, f + dy, 1.9, HIP, '440818', .0, 2, hi=1, back=0)
    hw = 6.6 - .12 * (Y - f + 13); m = (Y > f - 13) & (Y < f) & (np.abs(X - x) < hw); u = (X - x) / 6.6; e.paint(m, .52 - .24 * u + .26 * (np.abs(u + .45) < .14) - .2 * (np.abs(Y - f + 8) < .6), IRON, CUT, line=None); rim(e, m, IL); z = (np.abs(Y - f + 13) < 1.3) & (np.abs(X - x) < 7.6); e.paint(z, .74 - .24 * u, IRON, CUT, line=None); rim(e, z, IL)
def stallt_3(): return stallt(3)
def stallt(at=1):  # jam, bread, honey and cut flowers: what people make at home
    e = Easel(150, 138); f = 124; x0, x1 = 16, 132; booth(e, f, x0, x1, TEAL, TL, 8); X, Y = e.grid(); B = ['2c0c34', '541c5c', '7c3480', 'a854a4', 'd484c8', 'f4bce4', 'ffffff']
    for k, x in enumerate((28, 38, 48, 58, 68, 78)): R, L, c = ((APP, '38081c', CREAM_), (GOLD, MRL, APP), (B, '1c0824', CREAM_))[k % 3]; jam(e, x, f - 61, R, L, c)
    [loafs(e, x, f - 65, -.08) for x in (94, 110)]; [loafs(e, x, f - 64, .0) for x in (102, 119)]
    for x, l in ((38, .04), (54, .0), (46, .10)): loafs(e, x, f - 40 - (5 if x == 46 else 0), l)
    m = (np.abs(X - 46) < 19) & (Y > f - 40) & (Y < f - 36); e.paint(m, .7 - .2 * (X - 46) / 19 - .2 * ((X % 5) < 1), HAY_, CUT, line=None); rim(e, m, HL)
    for x, r_ in ((75, 6), (90, 6)):  # two wheels of cheese, one is cut
        m = (np.abs(X - x) < r_) & (Y > f - 44) & (Y < f - 36.5); e.paint(m, .6 - .05 * (X - x), GOLD, CUT, line=None); rim(e, m, MRL); m = ((X - x) / r_) ** 2 + ((Y - f + 44) / 2.4) ** 2 < 1; e.paint(m, .86 - .04 * (X - x), GOLD, CUT, line=None); rim(e, m, MRL)
    e.dots([(91, f - 42), (93, f - 39), (88, f - 40), (89, f - 38)], GOLD[1]); z = (np.abs(X - 112) < 9) & (Y > f - 50) & (Y < f - 36); w_ = np.floor((Y - f + 50) / 3); z &= np.abs(X - 112) < 9 - .9 * np.abs(w_ - 2); e.paint(z, .66 - .05 * (X - 112) - .2 * (((Y - f + 50) % 3) < 1), HAY_, CUT, line=None); rim(e, z, HL); h = np.hypot(X - 112, Y - f + 39) < 2; e.c[h] = rgb(WBL)  # a straw hive: here is honey
    bench_top(e, f, x0, x1); flags(e, f, x0 + 3, x1 - 3, TEAL, TL); tag(e, 64, f - 42); tag(e, 100, f - 42)
    m = awning(e, 6, 142, f - 120, f - 84, TEAL, TL, 10); under(e, m, 7, WOODB)
    if at == 3: firpail(e, 13, f + 8); firpail(e, 130, f + 8); return e
    flower_pail(e, 13, f + 8, ROSE, RSL, 6, 1); flower_pail(e, 124, f + 7, GOLD, MRL, 8, 2); flower_pail(e, 138, f + 9, VIO, VL, 6, 3); return e
def parasol(A, AL, B, BL_, seed=0):  # eight cloths on ribs, seen a little from above; a fringe, a wooden pole with a brass ring, a towel left at its foot
    e = Easel(112, 112); f = 106; c = 56; X, Y = e.grid(); cy = f - 76; rx, ry = 51, 25; top_ = f - 101
    stick(e, [(c, f), (c, f - 40), (c, f - 72)], 2.1, .02, R=WOODB, line=WBL, ends=(0, 0)); z = (np.abs(X - c) < 2.8) & (np.abs(Y - f + 36) < 2); e.paint(z, .66 - .12 * (X - c), BRASS, CUT, line=None); rim(e, z, BRL)
    n = 10; U = (X - c) / rx; V = (Y - cy) / ry; rr = np.hypot(U, V); an = np.arctan2(V + .34, U * 1.0); k = np.floor((an + np.pi) / (2 * np.pi) * n + .5); q = (an + np.pi) / (2 * np.pi) * n + .5 - k; edge = 1 - .05 * np.cos(q * 2 * np.pi); m = rr < edge; lo = m & (V > .0)
    inner = (np.hypot(U, (V - .30) / .62) < .93) & (V > .2); e.paint(inner & (V > .5), .12, B, CUT, line=None)
    for s, R in ((0, A), (1, B)): z = m & (k % 2 == s); d = np.hypot(U, V + .34); e.paint(z, (.46 if R is not CANV else .56) - .13 * U - .10 * V - .16 * (d > 1.02) + .10 * np.sin(q * np.pi) - .12 * (q > .80) + .12 * (np.hypot(U + .34, V + .42) < .22), R, CUT, line=None)
    [e.dots([(c + rx * t * np.cos(w), cy - .34 * ry + ry * t * np.sin(w)) for t in np.linspace(.08, 1.5, 90) if np.hypot(t * np.cos(w), t * np.sin(w) - .34) < .93], A[1]) for w in ((i - .5) / n * 2 * np.pi - np.pi for i in range(n))]; rim(e, m, AL)
    b = m & ~np.roll(m, -1, 0) & (V > -.05); ys, xs = np.nonzero(b); [e.dots([(x + .5, y + 1.5), (x + .5, y + 2.5)][:2 if x % 4 < 2 else 0], (B if R_ else A)[3]) for x, y in zip(xs, ys) for R_ in (x % 8 < 4,)]
    t = np.hypot((X - c) / 3.4, (Y - cy + ry * .34) / 2.4) < 1; e.paint(t, .6 - .1 * (X - c), A, CUT, line=None); rim(e, t, AL); stick(e, [(c, cy - ry * .34), (c, cy - ry * .34 - 7)], 1.5, .1, R=WOODB, line=WBL, ends=(0, 0)); return e
def parasol0(): return parasol(APP, '38081c', CANV, CVL)
def parasol1(): return parasol(COBALT, '0c1040', CANV, CVL)
def parasol2(): return parasol(GOLD, MRL, ROSE, RSL)
def blanket(e, m, y0, y1, deep=.62, seed=0):  # snow on a small roof: a thick quilt with a soft lower edge, the tiles below press through as shallow waves, a last strip lies on the eave
    X, Y = e.grid(); t = (Y - y0) / (y1 - y0); lo = deep + .09 * np.sin(X * .17 + seed) + .05 * np.sin(X * .41 + seed * 2); q = m & (t < lo); n = val(e.w, e.h, 3, seed + 3); v = (t * 3.6 + .16 * np.sin(X * .33 + seed) + .07 * np.sin(X * .8)) % 1; e.paint(q, .66 - .15 * (X - X[m].mean()) / (np.ptp(X[m]) / 2) - .17 * (v > .74) * (np.sin(X * .21 + np.floor(t * 3.6) * 2.1) > -.3) + .10 * (v < .2) + .12 * (t < .12) - .10 * (t > lo - .12), ICE, CUT, line=None); lip(e, q); u = m & (t > lo) & (t < lo + .07); shade(e, u, SLATE, 2) if 0 else None
    w = m & (t > .90 + .05 * np.sin(X * .6)) & (np.sin(X * .23 + seed * 3) > -.35); e.paint(w, .90 - .16 * (X - X[m].mean()) / (np.ptp(X[m]) / 2), ICE, CUT, line=None); up = grow1(m) & ~m & (Y < y0 + (y1 - y0) * lo); e.c[up & e.a] = rgb('6478ac')
def paper(e, x0, y0, x1, y1, c=CANV, tilt=0., pin=None, lines=3, mark=None):  # a note with a turned-up corner
    X, Y = e.grid(); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; a, b = (X - cx) + tilt * (Y - cy), (Y - cy) - tilt * (X - cx); w, h = (x1 - x0) / 2, (y1 - y0) / 2; m = (np.abs(a) < w) & (np.abs(b) < h) & ~((a > w - 2.6) & (b > h - 2.6) & (a + b > w + h - 2.6)); cast(e, m, WOODB, by=2, dx=1, dy=1); e.paint(m, .74 - .12 * a / w - .1 * b / h, c, CUT, line=None); rim(e, m, CVL); k = m & (a > w - 3.4) & (b > h - 3.4); e.c[k] = rgb(c[2])
    for i in range(lines): yy = cy - h + 4.4 + i * 2.6; e.dots([(x, yy + tilt * (x - cx)) for x in np.arange(x0 + 2.5, x1 - 2.5 - (i == lines - 1) * 3) if (int(x * 3) % 7)], c[1])
    p = np.hypot(X - cx, Y - y0 - 1) < 1.6; e.paint(p, .6 - .16 * (X - cx), pin or APP, CUT, line=None)
def board_3(): return board(3)
def board(at=1):  # the notice board under its own little roof of blue slate; ivy on one post, a robin has sat down on the ridge
    e = Easel(106, 142); f = 134; c = 52; X, Y = e.grid()
    for a, l in ((20, .05), (84, -.08)): m = (np.abs(X - a) < 3.4) & (Y > f - 112) & (Y < f); e.paint(m, .58 + l - .09 * (X - a) + .06 * np.sin(Y * .4 + a), WOODB, CUT, line=None); rim(e, m, WBL)
    m = (np.abs(X - c) < 38) & (Y > f - 92) & (Y < f - 32); n = 6; q = (Y - f + 92) / 10 % 1; k = np.floor((Y - f + 92) / 10).astype(int); own = np.array([.3, .8, .5, .2, .7, .4, .5])[np.clip(k, 0, 6)]; gr = val(e.w, e.h, 1, 9)[np.clip((Y * 1.3).astype(int), 0, e.h - 1), np.clip((X / 7 + k * 5).astype(int), 0, e.w - 1)]; e.paint(m, .46 - .14 * (X - c) / 38 + .14 * (own - .5) + .12 * (gr - .5) - .26 * (q > .9), PINE, CUT, line=None)
    fr = m & ((np.abs(X - c) > 34) | (Y < f - 88) | (Y > f - 36)); e.paint(fr, .66 - .2 * (X - c) / 38 - .1 * (Y > f - 36), WOODB, CUT, line=None); rim(e, m, WBL); e.c[m & ((np.abs(np.abs(X - c) - 33.6) < .6) & (Y > f - 88) & (Y < f - 36) | (np.abs(Y - f + 87.6) < .6) & (np.abs(X - c) < 34))] = rgb(WBL); [nail(e, x, y) for x in (c - 36, c + 36) for y in (f - 86, f - 62, f - 38)]
    paper(e, 22, f - 82, 38, f - 64, tilt=.06); paper(e, 42, f - 84, 58, f - 67, GOLD, -.04, TEAL); paper(e, 63, f - 82, 82, f - 62, tilt=-.07); paper(e, 21, f - 59, 42, f - 42, tilt=-.03, pin=TEAL, lines=4); paper(e, 46, f - 62, 62, f - 42, ROSE, .05, lines=0); paper(e, 66, f - 57, 81, f - 41, tilt=.08, pin=GOLD)
    stamp(e, 54, f - 52, ['.aa..aa.', 'ahaaaaab', 'ahaaaaab', 'aaaaaabb', '.aaaabb.', '..aabb..', '...ab...'], {'a': APP[2], 'h': APP[4], 'b': APP[1]}); lf(e, 72, f - 69, 8, 3, -40, .06, LIMEY, '0e2818', None, .1, .6, .7, 1)
    t = (Y - f + 122) / 32; m = (t > 0) & (t < 1) & (np.abs(X - c) < 33 + 17 * t); tiles(e, m, c - 50, f - 122, 10, 8, SLATE, SLL, 4); s = np.zeros_like(m); [s.__ior__(np.roll(m, j, 0)) for j in range(1, 7)]; shade(e, s & ~m & e.a, WOODB, 2); z = (np.abs(X - c) < 50.6) & (np.abs(Y - f + 89.6) < 1.9); e.paint(z, .62 - .2 * (X - c) / 50, WOODB, CUT, line=None); rim(e, z, WBL)
    z = (np.abs(X - c) < 34.5) & (np.abs(Y - f + 122.4) < 2.4); e.paint(z, .66 - .2 * (X - c) / 34 - .2 * ((X % 9) < 1), SLATE, CUT, line=None); rim(e, z, SLL)
    if at == 3: blanket(e, (m | z), f - 125, f - 90, .60, 1)
    if at == 3: tufts(e, ((16, f + 1, 4), (88, f + 1, 4))); return e
    if BARE[0]: return e
    Q = curve([(83, f), (88, f - 14), (80, f - 28), (87, f - 42)], 40); stalk(e, Q[::3], LEAF, 1, 3); [lf(e, *Q[i], 6.4, 2.9, a, .04 - .06 * (k_ % 2), LEAF, LL, None, .1, .6, .8, 1) for k_, (i, a) in enumerate(zip(range(2, 40, 4), (-160, -20, -140, 10, -150, -30, -170, 0, -120, -40)))]
    for x, R, L in ((10, ROSE, RSL), (18, WHITE, WL), (27, VIO, VL), (76, GOLD, MRL), (94, ROSE, RSL)): [lf(e, x, f + 1, 8, 1.8, a, .02, LEAF, LL, None, .2, .6, .7, 0) for a in (-155, -90, -25)]; face(e, x, f - 8 - (x % 3), 4.2, 3.8, 6, R, L, x * 5, None, l=.0, sep=2); e.dots([(x, f - 8 - (x % 3))], GOLD[2] if R is not GOLD else MAR[1])
    return e
def stonering(e, c, yc, rx, ry, h, R=GREY, line=GL, rows=3, seed=0):  # a wall of blocks that goes round: the blocks get narrower to the sides. Above it a ring of flat stones
    X, Y = e.grid(); g = np.random.default_rng(seed); own = g.random((9, 60)); u = np.clip((X - c) / rx, -1, 1); base = ry * np.sqrt(1 - u * u); s = Y - yc - base; m = (np.abs(X - c) < rx) & (s > -1) & (s < h); k = np.clip(np.floor(s / h * rows), 0, rows - 1).astype(int); q = s / h * rows - k; a = np.arcsin(u) / np.pi * 9 + .5 * (k % 2) + 9 + .12 * np.sin(k * 5.); j = np.floor(a).astype(int); p = a - j; n = val(e.w, e.h, 2, seed + 5)
    e.paint(m, .54 - .24 * u - .10 * u * u + .24 * (own[k, np.clip(j, 0, 59)] - .5) + .12 * (n - .5) + .12 * (q < .24) - .14 * (q > .84) - .10 * (p > .86), R, CUT, line=None); e.c[m & ((q < .9 * rows / h) & (k > 0) | (p < .07))] = rgb(R[0]); rim(e, m, line); return m
def hang(e, L, R=MOSS):  # moss that grows out of a joint and hangs down a little: uneven, light where it bulges
    for a, b, y, h in L:
        for x in range(int(a), int(b)): t = (x - a) / (b - a); d = h * np.sin(np.pi * t) ** .6 * (.55 + .45 * np.sin(x * 2.3) * np.sin(x * .9 + a)); yy = y + 2.2 * np.cos((t - .5) * 2); [e.dots([(x + .5, yy + j)], R[4 if j < 1 else 3 if j < d * .5 else 2]) for j in range(int(round(max(0, d))))]; e.dots([(x + .5, yy + round(max(0, d)))], GREY[1]) if d >= 1 else 0
def well_3(): return well(3)
def well(at=1):  # stone ring, water deep inside, a bucket on a rope that winds round a log with a crank, a roof of red tiles
    e = Easel(110, 151); f = 141; c = 52; X, Y = e.grid(); yc = f - 42; rx, ry = 37, 13
    stonering(e, c, yc, rx, ry, 29, seed=3); O = np.hypot((X - c) / (rx + 2.6), (Y - yc) / (ry + 1.6)) < 1; I = np.hypot((X - c) / (rx - 8), (Y - yc + .4) / (ry - 4)) < 1; a = np.arctan2((Y - yc) / ry, (X - c) / rx); k = np.floor((a + np.pi) / (2 * np.pi) * 15).astype(int); q = (a + np.pi) / (2 * np.pi) * 15 - k; own = np.random.default_rng(8).random(20)[np.clip(k, 0, 19)]
    e.paint(O, .74 - .16 * (X - c) / rx + .18 * (own - .5) + .06 * (val(e.w, e.h, 2, 6) - .5), GREY, CUT, line=None); e.c[O & (q < .07)] = rgb(GREY[1]); rim(e, O, GL); e.paint(I, .16 + .24 * (Y - yc + 9) / 18, GREY, CUT, line=None); e.c[ring(I)] = rgb(GL); W = I & (Y > yc - 1.5 + .0 * X); W &= np.hypot((X - c) / (rx - 9), (Y - yc - 2.4) / (ry - 5)) < 1; e.paint(W, .34 - .10 * (X - c) / rx + .08 * np.sin(X * .5 + Y), POOL, CUT, line=None); e.dots([(c - 18 + i, yc + 2) for i in range(7)] + [(c + 6 + i, yc + 5) for i in range(9)], POOL[4]); e.dots([(c - 16, yc + 1), (c - 15, yc + 1)], POOL[6])
    for x, l in ((c - 32, .05), (c + 32, -.08)): m = (np.abs(X - x) < 3.2) & (Y > f - 108) & (Y < yc + 2 + (x < c) * 0); e.paint(m, .58 + l - .09 * (X - x) + .06 * np.sin(Y * .45 + x), WOODB, CUT, line=None); rim(e, m, WBL)
    m = (np.abs(X - c) < 34) & (np.abs(Y - f + 84) < 3); e.paint(m, .6 - .12 * (Y - f + 84) - .14 * (X - c) / 34, WOODB, CUT, line=None); rim(e, m, WBL)
    for i in range(6): m = (np.abs(X - c - 1.4 * np.sin(i) - (i - 2.5) * 2.4) < 1.4) & (np.abs(Y - f + 84) < 4); e.paint(m, .7 - .12 * (Y - f + 84), HAY_, CUT, line=None); rim(e, m, HL)
    stick(e, [(c + 34, f - 84), (c + 42, f - 84), (c + 42, f - 75), (c + 47, f - 75)], 1.5, .1, R=IRON, line=IL, ends=(0, 0)); e.dots([(c + 1, y) for y in np.arange(f - 80, f - 67)], HAY_[3]); e.dots([(c + 2, y) for y in np.arange(f - 80, f - 67)], HAY_[1])
    P = np.array([[0, 0]]); [e.dots([(c + 1 + d * 6.4 * np.sin(t), f - 58 - 9 * np.cos(t)) for t in np.linspace(0, 1.57, 16)], IRON[3]) for d in (-1, 1)]; hw = 7.4 - .13 * (Y - f + 58); m = (np.abs(X - c - 1) < hw) & (Y > f - 58) & (Y < f - 44); u = (X - c - 1) / 7; kk = np.floor(u * 2.6); e.paint(m, .56 - .22 * u + .10 * (kk % 2) - .2 * ((u * 2.6 - kk) < .2), WOODB, CUT, line=None); rim(e, m, WBL); z = m & ((np.abs(Y - f + 55) < 1) | (np.abs(Y - f + 47) < 1)); e.paint(z, .56 - .24 * u, IRON, CUT, line=None); z = np.hypot((X - c - 1) / 7.6, (Y - f + 58) / 2.2) < 1; e.paint(z, .46, POOL, CUT, line=None); rim(e, z, WBL); e.dots([(c - 3, f - 58), (c - 2, f - 58)], POOL[6])
    t = (Y - f + 138) / 36; m = (t > .06) & (t < 1) & (np.abs(X - c) < 28 + 20 * t); tiles(e, m, c - 48, f - 138, 10.5, 9, TILE, TLL, 2); s = np.zeros_like(m); [s.__ior__(np.roll(m, j, 0)) for j in range(1, 7)]; shade(e, s & ~m & e.a, WOODB, 2); z = (np.abs(X - c) < 48.6) & (np.abs(Y - f + 101.4) < 1.9); e.paint(z, .62 - .2 * (X - c) / 48, WOODB, CUT, line=None); rim(e, z, WBL); z = (np.abs(X - c) < 31) & (np.abs(Y - f + 136) < 2.6); e.paint(z, .60 - .2 * (X - c) / 30 - .24 * ((X % 10) < 1), TILE, CUT, line=None); rim(e, z, TLL)
    if at == 3: blanket(e, (m | z), f - 139, f - 102, .64, 4)
    hang(e, ((c - 34, c - 18, f - 31, 5), (c - 8, c + 6, f - 20, 4), (c + 14, c + 30, f - 26, 6), (c - 30, c - 20, f - 12, 3)))
    if at == 3: return e
    for x, R, L in ((8, WHITE, WL), (16, GOLD, MRL), (24, WHITE, WL), (88, VIO, VL), (97, ROSE, RSL)): [lf(e, x, f + 2, 9, 1.9, a, .02, LEAF, LL, None, .2, .6, .7, 0) for a in (-155, -90, -25)]; face(e, x, f - 7 - (x % 4), 4.3, 3.9, 6, R, L, x * 5, None, l=.0, sep=2); e.dots([(x, f - 7 - (x % 4))], GOLD[2] if R is not GOLD else MAR[1])
    return e
ALL = (stallr, stallt, parasol0, parasol1, parasol2, board, well)
