# What stands at the side of a street: barrels, crates, pots, hay, carts, benches. Everything has been used: one board is newer than the others, one hoop has slipped
from shrub import *
from bits import IRON, IL, OAK, OL, CLAY as POT, CLL, TEAL, TL, BRASS, BRL
WOODB = ['34181c', '54301f', '7c4a28', 'a46c38', 'c8924c', 'e6bc74', 'f8e0a8']; WBL = '200e14'; PINE = ['4c2c1c', '784c28', 'a47238', 'cc9c50', 'e8c474', 'f8e29c', 'fff6cc']; PNL = '281410'
POOL = ['143c64', '1c5c8c', '2c84b4', '54b0d4', '90d8ec', 'd0f4fa', 'ffffff']
def barrel(e, cx, f, h, w, R=WOODB, line=WBL, full='lid', hoops=(.10, .30, .72, .92), n=7, seed=0, l=0., slip=None):  # a round body seen a little from above: staves that bulge, iron hoops that bend round it, and what is in it
    X, Y = e.grid(); g = np.random.default_rng(seed); ry = w * .36; y0 = f - h; hw = lambda t: w * (1 + .15 * np.sin(np.pi * np.clip(t, 0, 1))); t0 = (Y - y0 - ry) / (h - 2 * ry); u = np.clip((X - cx) / hw(t0), -1, 1); s = Y - ry * np.sqrt(1 - u * u); t = (s - y0 - ry) / (h - 2 * ry); m = (np.abs(X - cx) < hw(t0)) & (Y > y0 + ry) & (t < 1)
    a = np.arcsin(u) / np.pi * n + n / 2 + .35; k = np.floor(a).astype(int); q = a - k; own = g.random(40)[np.clip(k, 0, 39)]; gr = val(e.w, e.h, 1, seed + 3)[np.clip((Y / 5 + k * 7).astype(int) % e.h, 0, e.h - 1), np.clip((a * 4).astype(int) % e.w, 0, e.w - 1)]
    e.paint(m, .60 + l - .30 * u - .14 * u * u - .24 * (q < .13) + .08 * ((q > .13) & (q < .36)) + .16 * (own - .5) + .14 * (gr - .5) - .12 * (t > .9), R, CUT, line=None); rim(e, m, line)
    for i, b0 in enumerate(hoops):
        b = b0 + (.05 * u if slip == i else 0); d = (t - b) * (h - 2 * ry); z = m & (np.abs(d) < 1.6); shade(e, m & (d > 1.5) & (d < 2.7), R, 2); e.paint(z, .44 + l - .24 * u - .14 * (u < -.8) + .30 * (np.abs(u + .5) < .08) + .12 * (np.abs(u + .5) < .2) - .16 * (d > .6), IRON, CUT, line=None); x = cx + w * (.30 if i % 2 else -.16); e.dots([(x, y0 + ry + b0 * (h - 2 * ry) + ry * .95)], IRON[5])
    yc = y0 + ry; U = (X - cx) / (w + .5); o = lambda k_, dy=0: U ** 2 / k_ ** 2 + ((Y - yc - dy) / ry) ** 2 / k_ ** 2 < 1; T = o(1.0); e.paint(T, .74 + l - .22 * U, R, CUT, line=None); rim(e, T & ~m, line); I = o(.80)
    if full == 'lid':
        e.paint(I, .58 + l - .18 * U - .26 * (((X - cx + 40) % 6.5) < 1) + .12 * (gr - .5), R, CUT, line=None); e.c[ring(I)] = rgb(R[1]); p = (np.abs(Y - yc) < 1.6) & I & (np.abs(X - cx) < w * .62); e.paint(p, .74 - .2 * U, R, CUT, line=None); e.c[p & ~np.roll(p, -1, 0)] = rgb(R[1])
    else:
        e.paint(I, .30 - .2 * (Y > yc), R, CUT, line=None); e.c[ring(I)] = rgb(R[0]); J = I & o(.80, 3)
        if full == 'water': e.paint(J, .44 - .12 * U + .10 * (Y > yc + 2), POOL, CUT, line=None); e.dots([(cx - w * .4 + i, yc + 2) for i in range(4)] + [(cx + w * .1 + i, yc + 4) for i in range(5)], POOL[5]); e.dots([(cx - w * .3, yc + 3)], 'ffffff')
    return m | T
def barrel1():  # the rain barrel: it fills itself. A leaf has fallen in, the ladle hangs on its rim
    e = Easel(44, 62); f = 57; barrel(e, 20, f, 50, 14.5, full='water', seed=2, slip=1); lf(e, 22, f - 42.5, 5, 1.5, 8, .1, LIMEY, '0e2818', None, .1, .62, .7, 0)
    stick(e, [(31, f - 48), (35, f - 42), (36, f - 28)], 1.3, .1, ends=(0, 0)); X, Y = e.grid(); m = ((X - 36) / 3.6) ** 2 + ((Y - f + 25.5) / 3.6) ** 2 < 1; m &= Y > f - 27.5; e.paint(m, .6 - .14 * (X - 36), WOODB, CUT, line=None); rim(e, m, WBL); tufts(e, ((8, f + 1, 4), (30, f + 1, 5))); return e
APP = ['5c0c1c', '981c24', 'd4342c', 'f46440', 'fca46c', 'ffe0b0', 'ffffff']
def barrels():  # one with a tap, one shorter and open, full of apples
    e = Easel(70, 62); f = 57; barrel(e, 21, f - 2, 50, 14.5, full='lid', seed=5); X, Y = e.grid()
    b = (np.abs(X - 17) < 2) & (np.abs(Y - f + 15) < 1.6) | (np.abs(X - 17) < 1.2) & (Y > f - 15) & (Y < f - 9) | (np.abs(Y - f + 18) < 1) & (np.abs(X - 17) < 3); e.paint(b, .66 - .14 * (X - 17), BRASS, CUT, line=None); rim(e, b, BRL); e.dots([(17, f - 6)], POOL[4])
    barrel(e, 50, f, 36, 12.6, R=PINE, line=PNL, full='open', hoops=(.14, .84), n=6, seed=9)
    for x, y in ((42, f - 33), (50, f - 35), (58, f - 33), (46, f - 30.5), (54, f - 30.5)): orb(e, x, y, 3.7, APP if (x + y) % 3 else LIMEY, '38081c' if (x + y) % 3 else '0e2818', .04, 3.4, hi=1, back=0); e.dots([(x + .5, y - 4)], BARK[1])
    barrel_lip(e, 50, f - 36, 12.6, PINE, PNL); tufts(e, ((7, f, 4), (34, f + 1, 4), (62, f + 1, 4))); return e
def barrel_lip(e, cx, y0, w, R, line):  # the front of the rim, drawn again over what is in the barrel
    X, Y = e.grid(); ry = w * .36; U = (X - cx) / (w + .5); yc = y0 + ry; m = (U ** 2 + ((Y - yc) / ry) ** 2 < 1.05) & (U ** 2 / .66 + ((Y - yc) / ry) ** 2 / .66 > 1) & (Y > yc + .5); e.paint(m, .82 - .24 * U, R, CUT, line=None); b = m & ~np.roll(m, -1, 0); e.c[b] = rgb(R[1]); i = m & ~np.roll(m, 1, 0); e.c[np.roll(i, -1, 0) & ~m] = rgb(line)
def crate(e, x0, y0, x1, y1, R=PINE, line=PNL, n=3, d=5, brace=0, seed=0, l=0., inside=1):  # front with a frame, slats with dark gaps between them, and its opening seen from above, d deep
    X, Y = e.grid(); g = np.random.default_rng(seed); W = x1 - x0; u = (X - x0) / W
    if d: m = (X > x0 + .5) & (X < x1 - .5) & (Y > y0 - d) & (Y <= y0 + 1); e.paint(m, (.24 if inside else .78) - .10 * u - (.20 * ((Y - y0 + d) % 3.4 < 1) if not inside else -.10 * (Y < y0 - d + 1.5)), R, CUT, line=None); rim(e, m, line); [e.paint(m & (np.abs(X - a) < 1.7), .84 - .2 * u, R, CUT, line=None) for a in (x0 + 1.5, x1 - 1.5)]; e.paint(m & (Y < y0 - d + 2), .76 - .2 * u, R, CUT, line=None)
    m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); b = (Y - y0) / (y1 - y0) * n; k = np.floor(b).astype(int); q = b - k; own = g.random(12)[np.clip(k, 0, 11)]; gr = val(e.w, e.h, 1, seed + 1)[np.clip((k * 9 + q * 4).astype(int) % e.h, 0, e.h - 1), np.clip((X / 6 + k * 5).astype(int) % e.w, 0, e.w - 1)]
    e.paint(m, .56 + l - .20 * u + .18 * (own - .5) + .16 * (gr - .5) + .12 * (q < .3) - .5 * (q > .86), R, CUT, line=None); rim(e, m, line)
    if brace: v = (X - x0) / W - (1 - (Y - y0) / (y1 - y0) if brace > 0 else (Y - y0) / (y1 - y0)); z = m & (np.abs(v) * W < 3.4); shade(e, m & ~z & (np.abs(v - 1.2 / W) * W < 4.6), R, 2); e.paint(z, .72 + l - .2 * u - .18 * (v * W > 1.8), R, CUT, line=None); e.c[z & ~(np.roll(z, 1, 0) & np.roll(z, -1, 0))] = rgb(R[1])
    for a, s_ in ((x0 + 2.4, 1), (x1 - 2.4, 0)): z = m & (np.abs(X - a) < 2.5); e.paint(z, (.80 if s_ else .58) + l - .09 * (X - a), R, CUT, line=None); e.c[z & (np.abs(X - a - (2 if s_ else -2)) < .6)] = rgb(R[1]); [nail(e, a, y) for y in (y0 + 2.5, y1 - 3)]
    z = m & (Y < y0 + 2); e.paint(z, .88 + l - .24 * u, R, CUT, line=None)
def nail(e, x, y): e.dots([(x, y)], IRON[2]); e.dots([(x - 1, y - 1)], IRON[5])
def crates():  # oranges on the left, one that is nailed shut with the mark of the farm, and a small one on top with straw in it and two bottles
    e = Easel(80, 72); f = 67; X, Y = e.grid(); crate(e, 40, f - 27, 74, f, WOODB, WBL, 4, 6, 0, 3, inside=0); crate(e, 5, f - 25, 38, f + 1, PINE, PNL, 3, 6, 0, 1)
    for x, y in ((10, f - 27), (17, f - 29), (25, f - 29), (33, f - 27), (14, f - 31), (21, f - 33), (29, f - 32), (21, f - 27), (29, f - 26), (13, f - 25)): orb(e, x, y, 4, MAR, MRL, .04, 3.8, hi=1, back=0); e.dots([(x + .5, y - 1.5)], LEAF[1])
    X0 = (X > 5) & (X < 38) & (Y > f - 25) & (Y < f - 21); e.paint(X0, .86 - .24 * (X - 5) / 33 - .3 * (Y > f - 22.2), PINE, CUT, line=None); e.c[(X > 4.5) & (X < 38.5) & (np.abs(Y - f + 25.5) < .6)] = rgb(PNL)
    c = '3c1c14'; [e.dots([(57 + np.cos(a) * r_ , f - 13 + np.sin(a) * r_)], c) for r_ in (6.5, 7.2) for a in np.linspace(.35, 2.9, 24)]; [e.dots([(57 + np.cos(a) * 4.2, f - 15.4 + np.sin(a) * 6.2)], c) for a in np.linspace(.3, 2.84, 18)]; e.dots([(50, f - 12), (50, f - 13), (64, f - 12), (64, f - 13)], c)  # a banana, burnt in
    crate(e, 29, f - 51, 58, f - 31, PINE, PNL, 3, 5, 1, 7, .04)
    g = np.random.default_rng(4)
    for x in np.arange(32, 57, 1.3): h_ = 3 + 5 * g.random(); e.dots([(x + (g.random() - .5) * k * .6, f - 51 - k) for k in range(int(h_))], HAY_[3 + int(g.random() * 3)])
    for x, R, L in ((39, TEAL, TL), (48, APP, '38081c')): b = (np.abs(X - x) < 2.9) & (Y > f - 60) & (Y < f - 51) | (np.abs(X - x) < 1.3) & (Y > f - 64) & (Y < f - 59); e.paint(b, .46 - .11 * (X - x), R, CUT, line=None); rim(e, b, L); e.dots([(x - 1.5, f - 58), (x - 1.5, f - 57), (x - 1.5, f - 55)], 'ffffff'); e.dots([(x - .5, f - 65), (x + .5, f - 65)], HAY_[4])
    z = (X > 29) & (X < 58) & (np.abs(Y - f + 50) < 1.2); e.paint(z, .88 - .24 * (X - 29) / 29, PINE, CUT, line=None); tufts(e, ((4, f + 1, 4), (39, f + 2, 4), (76, f, 3))); return e
def vase(e, x, f, w, h, R, line, neck=.72, foot=.56, band=None, B=None, l=0.):  # a pot: its rim seen a little from above with earth in it, a belly, a narrow foot
    X, Y = e.grid(); t = np.clip((f - Y) / h, 0, 1); hw = w * np.where(t < .62, foot + (1 - foot) * np.sin(t / .62 * np.pi / 2), 1 - (1 - neck) * np.clip((t - .62) / .28, 0, 1)); ry = w * neck * .30; u = (X - x) / hw; m = (np.abs(u) < 1) & (Y > f - h) & (Y < f - 1 + 1.6 * np.sqrt(np.clip(1 - u * u, 0, 1)))
    L = .60 + l - .30 * u - .12 * u * u - .10 * (t < .16); e.paint(m, L, R, CUT, line=None)
    if band: lo, hi, kind = band; z = m & (t > lo + .03 * np.sin(X * .2)) & (t < hi); e.paint(z & ((np.abs(t - (lo + hi) / 2 - (hi - lo) * .34 * np.sin((X - x) * 1.05)) < .05) if kind == 'wave' else z), L, B, CUT, line=None)
    rim(e, m, line); yc = f - h; U = (X - x) / (w * neck + 1.6); T = U * U + ((Y - yc) / (ry + 1.4)) ** 2 < 1; e.paint(T, .76 + l - .26 * U, R, CUT, line=None); rim(e, T, line); I = (U / .76) ** 2 + ((Y - yc) / (ry * .9)) ** 2 < 1; e.paint(I, .26 + .3 * val(e.w, e.h, 1.5, int(x)), ['2c1820', '4c2c28', '704438', '94604a', 'b48460', 'd4ac84', 'f0d8b4'], CUT, line=None); e.dots([(x - w * .5, f - h * .58), (x - w * .5, f - h * .52), (x - w * .46, f - h * .64)], R[6])
COBALT = ['14205c', '203c94', '2c60c4', '4c8ce4', '88b8f8', 'c4e0fc', 'ffffff']
def pots():  # a geranium in clay, a tall agave in blue glaze, and in front a small one that nobody waters and that flowers all the same
    e = Easel(78, 72); f = 66; X, Y = e.grid()
    vase(e, 56, f - 5, 12, 22, COBALT, '0c1040', .74, .6, (.34, .52, 'wave'), WHITE)
    for k, (a, ln) in enumerate(((-168, 15), (-12, 15), (-146, 20), (-34, 20), (-126, 25), (-54, 25), (-104, 28), (-76, 28), (-90, 23), (-62, 17), (-118, 17))): lf(e, 56, f - 27, ln, 2.7, a, .10 - .10 * (a > -90) - .02 * k % 3, SAGE, SAGE[0], None, .22, .5, .6, 1, over=True)
    vase(e, 20, f - 4, 13, 19, POT, CLL, .84, .58, (.62, .76, 'band'), CREAM_)
    L = round_leaf(LEAF, 6.2, 3)
    for x, y, r_, l, s in ((11, f - 26, 8, .0, 31), (29, f - 26, 8, -.10, 32), (20, f - 31, 9, .04, 33)): head(e, x, y, r_, L, l, seed=s, rings=2)
    for x, y, z in ((12, f - 33, 1), (21, f - 39, 1.15), (30, f - 32, 1), (20, f - 28, .85)):
        C = np.hypot(X - x, (Y - y) / .9) < 5.6 * z; e.paint(C, .22, CAM, CUT, line=None); rim(e, C, CAML)
        for k, (a, b) in enumerate(((-3, 0), (3, 0), (0, -2.6), (-1.5, 2), (2, 2.4), (0, 0))): face(e, x + a * z, y + b * z, 2.5, 2.3, 5, CAM, CAM[1], 24 * k, None, l=.06 - .05 * k % 3, sep=3)
    vase(e, 38, f, 9.5, 12, MAR, MRL, .86, .6, (.30, .48, 'wave'), APP); L = round_leaf(LIMEY, 4.6, 1.9)
    for x, y, r_, l, s in ((33, f - 15, 6, .02, 41), (43, f - 15, 6, -.08, 42), (38, f - 18, 6, .04, 43)): head(e, x, y, r_, L, l, seed=s, rings=2)
    for x, y in ((32, f - 18), (38, f - 22), (44, f - 18), (38, f - 15)): face(e, x, y, 3.2, 2.9, 6, GOLD, MAR[1], x * 11, None, l=.06, shape='point', sep=3); e.dots([(x, y)], MRL)
    all_round(e, LL, LEAF, LIMEY, SAGE, own_=(LEAF[0], CAML, MRL, SAGE[0], LIMEY[0], CLL, '0c1040')); tufts(e, ((4, f - 2, 4), (49, f + 1, 3), (71, f - 3, 4))); return e
def topsnow(e, where, deep=6):  # snow on a crown: it follows the outline from above, thick where the crown is flat, thin where it falls away
    X, Y = e.grid(); M = e.a & where; top = np.where(M.any(0), M.argmax(0), 9999); m = np.zeros_like(M); W_ = M.shape[1]
    for x in range(W_):
        if top[x] > 9000: continue
        a, b = top[max(0, x - 3)], top[min(W_ - 1, x + 3)]; fall = min(1, abs(float(a) - b) / 7) if max(a, b) < 9000 else .9; d = int(round((deep + 1.6 * np.sin(x * .8) + 1.1 * np.sin(x * .37 + 2)) * (1 - .75 * fall))); m[top[x]:top[x] + d, x] = True
    m &= M | (Y > 0); e.paint(m, .95 - .14 * (X - X[m].mean()) / 20, ICE, CUT, line=None); lip(e, m); o = grow1(m) & ~e.a; e.c[o] = rgb('6478ac'); e.a[o] = True
SAGE_ = ['1c3c38', '34584c', '54806a', '7ca888', 'a8ccac', 'd4ecd0', 'f4fcf0']; LAV = ['2c1c58', '4c3488', '7454b8', '9c80dc', 'c4b0f4', 'e8dcfc', 'ffffff']
def pots1(at=1):  # a lemon tree in a tall green glazed pot, and a low clay bowl of lavender. In winter a clipped holly and white heather
    e = Easel(72, 92); f = 86; X, Y = e.grid(); c = 26
    vase(e, c, f - 1, 11.5, 27, TEAL, TL, .80, .62, (.24, .38, 'wave'), CREAM_)
    if at == 3: m = e.a & (np.hypot((X - c) / 7.4, (Y - f + 27) / 1.5) < 1); e.paint(m, .9 - .1 * (X - c) / 8, ICE, CUT, line=None)
    stick(e, [(c, f - 28.5), (c + .8, f - 37), (c, f - 46)], 1.9, .0, R=BARK, line=BL, ends=(0, 0)); G_ = DEEP if at == 3 else LEAF; ln = '081c28' if at == 3 else LL; L = round_leaf(G_, 5.4, 2.3)
    for x, y, r_, l, s_ in ((c, f - 62, 14, .02, 3), (c - 9, f - 53, 11, .0, 5), (c + 9, f - 52, 11, -.10, 7), (c, f - 50, 12, -.03, 9), (c - 3, f - 65, 8, .08, 11)): head(e, x, y, r_, L, l, seed=s_, rings=3)
    if at == 3: [orb(e, x, y, 1.9, HIP, '440818', .0, 2, hi=1, back=0) for x, y in ((c - 11, f - 55), (c - 4, f - 48), (c + 5, f - 56), (c + 13, f - 50), (c - 5, f - 62), (c + 6, f - 45))]; topsnow(e, (Y < f - 36) & (np.abs(X - c) < 22), 6)
    else:
        for x, y in ((c - 11, f - 52), (c - 2, f - 46), (c + 7, f - 56), (c + 13, f - 48), (c - 5, f - 63)): orb(e, x, y, 3.3, GOLD, MRL, .06, 3.7, hi=1, back=1); e.dots([(x, y - 4)], BARK[1]); lf(e, x, y - 4, 4, 1.5, -20, .06, G_, ln, None, .1, .6, .7, 0)
        for x, y in ((c + 4, f - 67), (c - 13, f - 59), (c + 1, f - 54)): face(e, x, y, 2.6, 2.4, 5, WHITE, WL, x * 7, None, l=.0, sep=2); e.dots([(x, y)], GOLD[3])
    vase(e, 55, f + 1, 13, 12, POT, CLL, .96, .56, (.44, .60, 'band'), CREAM_)
    S_ = [(x, a) for x, a in zip(np.linspace(-12, 12, 13), np.linspace(-142, -38, 13))]
    for k, (dx, a) in enumerate(S_[::2] + S_[1::2]):  # stalks fan out; each ends in an ear of small bells
        ln_ = 19 + (k * 5 % 4) - abs(dx) * .2; r_ = np.radians(a); x0, y0 = 55 + dx * .5, f - 10 + (k % 2); x1, y1 = x0 + np.cos(r_) * ln_ * .7, y0 + np.sin(r_) * ln_; stalk(e, [(x0, y0), (x1, y1)], DEEP if at == 3 else SAGE_, 1, 3); R = WHITE if at == 3 else LAV; z = np.linspace(.52, 1.08, 8)
        for j, t in enumerate(z): px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; e.dots([(px - 1, py), (px + 1, py)], R[2 - (dx > 4)]); e.dots([(px, py)], R[4 - (j % 2) - (dx > 4)]); e.dots([(px - .6, py - .8)], R[4])
    for k in range(7): lf(e, 55 + (k - 3) * 2.6, f - 9, 8, 1.7, -90 + (k - 3) * 22, .02 - .03 * (k % 2), DEEP if at == 3 else SAGE_, '10302c', None, .3, .5, .7, 0)
    tufts(e, ((6, f + 1, 3), (34, f + 3, 3), (69, f + 2, 3))) if at != 3 else 0; return e
def pots1_3(): return pots1(3)
def pots_3():  # the same three pots: a small fir, a rose cut back to its twigs, and a Christmas rose that flowers in the cold
    e = Easel(78, 72); f = 66; X, Y = e.grid(); vase(e, 56, f - 5, 12, 22, COBALT, '0c1040', .74, .6, (.34, .52, 'wave'), WHITE)
    for k, (y, w) in enumerate(((f - 27, 15), (f - 34, 12), (f - 41, 9), (f - 48, 6))):  # four skirts of needles, the upper over the lower, each with snow on it
        t = (Y - y + 9) / 9; n = np.abs(((X - 56) * .8 + k) % 3 - 1.5); m = (t > 0) & (np.abs(X - 56) < w * np.clip(t, 0, 1) ** .8 + 1) & (Y < y + 1.6 - n * 1.2 + .5 * np.abs(X - 56) / w * 3); cast(e, m, DEEP, by=1); e.paint(m, .40 - .18 * (X - 56) / w - .1 * t + .1 * (n < .5), DEEP, CUT, line=None); z = m & (t < .62 + .16 * np.sin(X * 1.1 + k)) & (np.abs(X - 56) < w * .86); e.paint(z, .84 - .2 * (X - 56) / w, ICE, CUT, line=None); lip(e, z)
    vase(e, 20, f - 4, 13, 19, POT, CLL, .84, .58, (.62, .76, 'band'), CREAM_); T = twigs(e, 20, f - 24, ((-3, -11, 11, 1.4), (-1, -3, 17, 1.5), (2, 7, 15, 1.4), (4, 13, 9, 1.2)), seed=5); [orb(e, x, y, 1.6, HIP, '440818', .0, 2, hi=1, back=0) for x, y, a in T[1::3]]
    vase(e, 38, f, 9.5, 12, MAR, MRL, .86, .6, (.30, .48, 'wave'), APP); L = round_leaf(DEEP, 5, 1.9)
    for x, y, r_, l, s_ in ((33, f - 15, 6, .02, 41), (43, f - 15, 6, -.08, 42)): head(e, x, y, r_, L, l, seed=s_, rings=2)
    for x, y in ((32, f - 18), (39, f - 21), (45, f - 17)): face(e, x, y, 3.6, 3.3, 5, WHITE, WL, x * 11, None, l=.0, sep=2); e.dots([(x - .5, y), (x + .5, y)], GOLD[3])
    for x, y, w in ((56, f - 27, 7), (20, f - 23, 10), (38, f - 12, 7)): lumps(e, ((x, y, w, 2),)) if x == 20 else 0
    all_round(e, '081c28', DEEP, own_=(DEEP[0], CLL, '0c1040', MRL, WL, BL, ICE[1], '440818')); return e
CREAM_ = ['a07858', 'c49c74', 'dcbc90', 'ecd8b0', 'f8ecd0', 'fffcf0', 'ffffff']
def strawy(e, m, L, seed, way=0., R=HAY_):  # pressed straw: short strokes, all nearly one way, a few across
    X, Y = e.grid(); g = np.random.default_rng(seed); e.paint(m, L, R, CUT, line=None); P = np.argwhere(m)
    for y, x in P[g.choice(len(P), int(len(P) * .16), replace=False)]:
        a = way + (g.random() - .5) * .7 + (1.2 if g.random() < .12 else 0); n = 3 + int(4 * g.random()); d = 1 if g.random() < .5 else -1
        for k in range(n):
            i, j = int(y + np.sin(a) * k + .5), int(x + np.cos(a) * k + .5)
            if 0 <= i < e.h and 0 <= j < e.w and m[i, j]: q = np.clip(np.digitize(L[i, j], CUT) + d, 0, 6); e.c[i, j] = rgb(R[q])
def loose(e, L, seed=0):  # single straws that stick out
    g = np.random.default_rng(seed)
    for x, y, n in L: [e.dots([(x + np.cos(a) * k, y + np.sin(a) * k) for k in range(2 + int(g.random() * 3))], HAY_[2 + int(g.random() * 3)]) for a in g.random(n) * 6.28]
def bale(e, x0, y1, w, h, d, seed, l=0.):  # a pressed block: long front, top seen from above, two cords that cut in
    X, Y = e.grid(); n = val(e.w, e.h, 2.4, seed) - .5; u = (X - x0) / w; c1, c2 = x0 + w * .27, x0 + w * .74; pin = 1.5 * (np.exp(-((X - c1) / 1.8) ** 2) + np.exp(-((X - c2) / 1.8) ** 2)); y0 = y1 - h
    F = (X > x0 + 1.4 * n) & (X < x0 + w + 1.4 * n) & (Y >= y0) & (Y < y1 + 1.6 * n - pin * .5); T = (X > x0 + 1 + 1.4 * n) & (X < x0 + w - 1 + 1.4 * n) & (Y < y0) & (Y > y0 - d + 1.4 * n + pin)
    strawy(e, T, .80 + l - .18 * u + .12 * n - .16 * (pin > .8), seed, .0); strawy(e, F, .62 + l - .16 * u - .12 * np.clip((Y - y0) / h, 0, 1) + .12 * n - .18 * (pin > .8), seed + 1, .05); rim(e, F | T, HL); e.c[F & (np.abs(Y - y0) < .6)] = rgb(HAY_[5])
    for c in (c1, c2): z = (F | T) & (np.abs(X - c - .6 * n) < .7); e.paint(z, .46 - .16 * u + .14 * (Y % 3 < 1), HIP, CUT, line=None)
def bales():  # three, the upper one put on a little crooked
    e = Easel(86, 62); f = 55; bale(e, 44, f - 1, 35, 17, 7, 3, -.05); bale(e, 5, f, 36, 18, 7, 5, .0); bale(e, 22, f - 24, 36, 17, 7, 7, .05); loose(e, ((6, f - 16, 5), (40, f - 2, 6), (78, f - 12, 5), (24, f - 38, 5), (57, f - 30, 5), (47, f - 1, 5), (14, f + 1, 5), (70, f + 1, 6)), 2)
    g = np.random.default_rng(8); [e.dots([(x + k, y) for k in range(2 + int(2 * g.random()))], HAY_[2 + int(3 * g.random())]) for x, y in zip(g.random(16) * 80 + 2, f + 1 + g.random(16) * 3)]; return e
def roll():  # a rolled one: you see the winding. It has sunk in a little under its own weight
    e = Easel(64, 70); f = 62; X, Y = e.grid(); cx, cy, r_ = 31, f - 26, 26; n = val(e.w, e.h, 2.2, 3) - .5; q = np.hypot((X - cx) / 1.02, Y - cy); a = np.arctan2(Y - cy, X - cx); M = ((np.hypot((X - cx) / 1.02, Y - cy + 6) < r_ + n * 1.6) | (q < r_ + n * 1.6)) & (Y < f - .6); u = (X - cx) / r_
    strawy(e, M, .70 - .20 * u - .08 * (Y > cy), 11, .1); D = (q < r_ - 1.5 + n * 1.4) & (Y < f - .6); s_ = (q / 3.9 - a / (2 * np.pi)) % 1; L = .58 - .18 * u - .16 * (Y - cy) / r_ - .26 * (s_ < .24) + .14 * ((s_ > .24) & (s_ < .5)) + .16 * n
    strawy(e, D, L, 13, 1.1); e.c[D & (s_ < .15) & (n > -.18)] = rgb(HAY_[1]); rim(e, M, HL); e.c[ring(D) & (Y < cy + 6) & (n > -.25)] = rgb(HAY_[5]); z = M & ~D & (np.abs(np.abs(X - cx) - 9) < 1); e.paint(z, .40, HIP, CUT, line=None)
    loose(e, ((8, cy - 8, 5), (54, cy - 10, 5), (40, cy - 30, 5), (20, cy - 30, 4), (31, cy, 5), (12, f - 2, 6), (50, f - 2, 6)), 5); g = np.random.default_rng(3); [e.dots([(x + k, y) for k in range(2 + int(2 * g.random()))], HAY_[2 + int(3 * g.random())]) for x, y in zip(g.random(16) * 58 + 2, f + g.random(16) * 4)]; return e
def wheel(e, x, y, r, n=8, R=OAK, line=OL, hub=BRASS, fat=2.2, a0=.2):  # an iron tyre round wood, spokes that get thinner, a brass hub
    X, Y = e.grid(); q = np.hypot(X - x, Y - y); a = np.arctan2(Y - y, X - x); e.paint(q < r + 1, .5, R, CUT, line=None); rim(e, q < r + 1, IL); hole = q < r - fat; sp = np.zeros_like(hole)
    for k in range(n): b = a0 + k * 2 * np.pi / n; d = np.abs(-(X - x) * np.sin(b) + (Y - y) * np.cos(b)); along = (X - x) * np.cos(b) + (Y - y) * np.sin(b); sp |= (d < 1.15) & (along > 0)
    gone = hole & ~sp; e.a[gone] = False; e.paint(hole & sp, .50 - .16 * (X - x) / r - .14 * (Y - y) / r, R, CUT, line=None); w = (q >= r - fat) & (q < r - .2); e.paint(w, .50 - .18 * np.cos(a - .8) , R, CUT, line=None); t = (q >= r - .2) & (q < r + 1); e.paint(t, .42 - .24 * np.cos(a - .9), IRON, CUT, line=None); edge = gone & grow1(~gone & (q < r)); e.c[edge] = rgb(line); e.a[edge] = True
    h = q < 2.6; e.paint(h, .66 - .12 * (X - x) - .1 * (Y - y), hub, CUT, line=None); rim(e, h, BRL); return gone & ~edge
def heap(e, L, r_=4.4):  # fruit in a heap, the back row first. L: (x, y, kind)
    X, Y = e.grid(); M = np.zeros_like(e.a)
    for x, y, k in L: M |= np.hypot(X - x, Y - y) < r_ * {'m': 1.25, 'c': 1.2}.get(k, .95)
    for _ in range(5): M = grow1(M)
    for _ in range(5): M = ~grow1(~M)
    e.paint(M & ~e.a, .1, BARK, CUT, line=None)  # between the fruit it is dark, never the meadow behind
    for x, y, k in sorted(L, key=lambda t: t[1]):
        if k == 'o': orb(e, x, y, r_, MAR, MRL, .04, r_ * .94, hi=1, back=1); e.dots([(x + .5, y - r_ * .5)], LEAF[1]); e.dots([(x + 1.5, y - r_ * .5 - 1)], LEAF[3])
        elif k == 'm':  # melon: dark stripes down a green ball
            orb(e, x, y, r_ * 1.35, LIMEY, '0e2818', .02, r_ * 1.2, hi=1, back=1); X, Y = e.grid(); q = np.hypot((X - x) / (r_ * 1.35), (Y - y) / (r_ * 1.2)); u = np.arcsin(np.clip((X - x) / (r_ * 1.35) / np.sqrt(np.clip(1 - ((Y - y) / (r_ * 1.2)) ** 2, .05, 1)), -1, 1)); z = (q < .97) & (((u * 1.9 + .25 * np.sin(Y * 1.3) + 9) % 1) < .30); shade(e, z, LIMEY, 2); e.dots([(x, y - r_ * 1.2), (x + 1, y - r_ * 1.2 - 1)], HAY_[2])
        elif k == 'a': orb(e, x, y, r_ * .9, APP, '38081c', .04, r_ * .84, hi=1, back=1); e.dots([(x, y - r_ * .9), (x + 1, y - r_ * .9 - 1)], BARK[2]); e.dots([(x + 2, y - r_ * .9 - 1)], LEAF[3])
        elif k == 'c':  # cabbage
            ruff(e, x, y, r_ * 1.34, r_ * 1.16, ((1, 7), (.70, 5), (.36, 3)), LIMEY, '0e2818', l=-.02, seed=int(x * 3)); lift(e, curve([(x - r_ * .8, y + r_ * .5), (x, y + r_ * .2), (x + r_ * .2, y - r_ * .5)], 20), LIMEY, 1)
        elif k == 'b':  # a hand of bananas
            [lf(e, x + d, y - r_ * .9, r_ * 1.9, 1.9, 90 + d * 16, .06 - .05 * d, GOLD, MRL, None, .5, .5, .5, 0) for d in (-3, -1, 1, 3)]; e.dots([(x - 1, y - r_), (x, y - r_ - 1), (x + 1, y - r_)], HAY_[1])
def logs_end(e, x, y, r_, R=BARK, l=0.):  # the sawn end of a piece of firewood: bark round it, pale wood with two rings and a crack
    X, Y = e.grid(); q = np.hypot(X - x, (Y - y) * 1.04); m = q < r_; e.paint(m, .5 + l - .1 * (X - x) / r_, R, CUT, line=None); rim(e, m, BL); z = q < r_ - 1.1; e.paint(z, .66 + l - .12 * (X - x) / r_ - .12 * (Y - y) / r_ - .16 * (np.abs(q - r_ * .5) < .5), CUTW_, CUT, line=None); a = (x * 3 + y) % 6; e.dots([(x + np.cos(a) * k, y + np.sin(a) * k) for k in np.arange(0, r_ - 1.4, .6)], CUTW_[1])
def cart(at=1):  # the harvest cart: two wheels, a rack of boards, a red blanket over its side, shafts for the donkey with their prop
    e = Easel(142, 94); f = 88; X, Y = e.grid(); CB, CL = WOODB, WBL
    stick(e, [(92, f - 38), (116, f - 31), (131, f - 27)], 2.5, -.14, R=CB, line=CL, ends=(0, 0)); stick(e, [(125, f - 26), (126, f - 13), (126, f)], 1.9, -.06, R=CB, line=CL, ends=(0, 0))
    if at == 3: [logs_end(e, x + (k % 3) * .6 - .6, y, 5.2 + (k * 7 % 3) * .4, l=-.03 * (x > 60) + .05 * ((k * 5) % 3 - 1)) for k, (x, y) in enumerate([(x, f - 48) for x in range(13, 95, 11)] + [(x, f - 57) for x in range(19, 90, 11)] + [(x, f - 66) for x in range(30, 80, 11)])]
    else:
        heap(e, [(18, f - 54, 'm'), (33, f - 56, 'o'), (45, f - 57, 'c'), (59, f - 57, 'm'), (74, f - 56, 'o'), (87, f - 54, 'c'), (26, f - 64, 'c'), (40, f - 66, 'm'), (54, f - 68, 'o'), (66, f - 66, 'c'), (79, f - 63, 'm'), (48, f - 73, 'o'), (60, f - 74, 'a'), (12, f - 50, 'o'), (33, f - 62, 'a'), (72, f - 61, 'o'), (24, f - 48, 'o'), (38, f - 48, 'm'), (52, f - 48, 'o'), (66, f - 48, 'm'), (80, f - 48, 'o'), (93, f - 49, 'm')], 5)
    wheel(e, 78, f - 15, 14, 8, a0=.35)
    for k, (y0, y1) in enumerate(((f - 47, f - 40), (f - 38.6, f - 31.5), (f - 30, f - 23))):
        m = (X > 5 + k) & (X < 99 - k) & (Y > y0) & (Y < y1); gr = val(e.w, e.h, 1, 7)[np.clip((Y * 1.3).astype(int), 0, e.h - 1), np.clip((X / 7 + k * 5).astype(int), 0, e.w - 1)]; e.paint(m, .58 - .18 * (X - 50) / 50 + .16 * (gr - .5) + .14 * (Y < y0 + 1.6) - .22 * (Y > y1 - 1.4) + .06 * (k == 1), CB, CUT, line=None); rim(e, m, CL)
    for a in (8, 36, 66, 95): m = (np.abs(X - a) < 2.8) & (Y > f - 50) & (Y < f - 21); cast(e, m, CB, by=1); e.paint(m, .68 - .09 * (X - a) - .05 * (a > 60), CB, CUT, line=None); rim(e, m, CL); [nail(e, a, y) for y in (f - 43, f - 35, f - 26)]
    B = np.array([[0, 0]]); m = (X > 41) & (X < 61 + 1.2 * np.sin(Y * .4)) & (Y > f - 52 + .6 * np.sin(X * .5)) & (Y < f - 24 + 1.6 * np.sin(X * .55)); w_ = np.sin(X * .9 + Y * .06); cast(e, m, CB, by=2); e.paint(m, .50 - .14 * (X - 51) / 10 + .14 * w_ + .2 * (Y < f - 47), APP, CUT, line=None); z = m & ((np.abs(Y - f + 31) < 1.4) | (np.abs(Y - f + 36) < .8)); e.paint(z, .74 - .14 * (X - 51) / 10 + .12 * w_, CREAM_, CUT, line=None); rim(e, m, '38081c'); [e.dots([(x, f - 23 + 1.6 * np.sin(x * .55)), (x, f - 22 + 1.6 * np.sin(x * .55))], CREAM_[3]) for x in range(43, 61, 3)]
    m = (X > 10) & (X < 96) & (Y > f - 21) & (Y < f - 17); e.paint(m, .42 - .16 * (X - 50) / 50, CB, CUT, line=None); rim(e, m, CL); wheel(e, 26, f - 15, 14.5, 8, a0=.1)
    stick(e, [(94, f - 30), (118, f - 22), (135, f - 17)], 2.8, .06, R=CB, line=CL, ends=(0, 0)); tufts(e, ((8, f + 1, 4), (42, f + 1, 4), (66, f + 2, 5), (96, f + 1, 4), (129, f + 1, 4))); return e
def cart_3(): return cart(3)  # in winter it carries firewood
def barrow(at=1):  # one wheel, a tub of blue sheet iron with a dent and a little rust, two handles
    e = Easel(108, 62); f = 56; X, Y = e.grid(); BL_ = ['12304c', '1c4c70', '2c7498', '48a0bc', '7cc8d4', 'bce8e8', 'f0fcfc']; BL2 = '0a1c30'
    stick(e, [(70, f - 26), (88, f - 29), (104, f - 32)], 1.9, -.12, R=WOODB, line=WBL, ends=(0, 0)); stick(e, [(74, f - 14), (76, f)], 2, -.1, R=IRON, line=IL, ends=(0, 0))
    if at == 3: [logs_end(e, x, y, 5.2 + (k * 7 % 3) * .4, l=.05 * ((k * 5) % 3 - 1)) for k, (x, y) in enumerate([(x, f - 33) for x in range(33, 80, 11)] + [(x, f - 42) for x in range(39, 72, 11)] + [(50, f - 51), (61, f - 50)])]
    else: heap(e, [(38, f - 38, 'a'), (48, f - 40, 'm'), (60, f - 39, 'o'), (70, f - 36, 'a'), (43, f - 46, 'o'), (54, f - 47, 'a'), (64, f - 45, 'm'), (34, f - 33, 'o'), (44, f - 33, 'a'), (54, f - 34, 'o'), (64, f - 33, 'a'), (74, f - 32, 'o')], 4.8)
    m = (Y > f - 31) & (Y < f - 12) & (X > 27 + .62 * (Y - f + 31)) & (X < 81 - .55 * (Y - f + 31)); n = val(e.w, e.h, 4, 9) - .5; dent = np.exp(-(((X - 60) / 5) ** 2 + ((Y - f + 21) / 4) ** 2)); e.paint(m, .46 - .20 * (X - 54) / 26 - .14 * (Y - f + 22) / 9 + .06 * n - .18 * dent * ((X - 60) < 0) + .2 * dent * ((X - 60) >= 0), BL_, CUT, line=None); rs = m & (Y > f - 17 + 3 * n) & (val(e.w, e.h, 2, 4) > .52); e.paint(rs, .5 - .2 * (X - 54) / 26 + .3 * n, CLAY_, CUT, line=None); rim(e, m, BL2)
    z = (Y > f - 33) & (Y < f - 29.5) & (X > 25) & (X < 83); e.paint(z, .68 - .22 * (X - 54) / 28 - .26 * (Y > f - 30.8), BL_, CUT, line=None); rim(e, z, BL2); [nail(e, x, f - 26) for x in (35, 73)]
    wheel(e, 15, f - 12.5, 12, 6, R=APP, line='38081c', fat=3.2, a0=.5); stick(e, [(15, f - 12), (34, f - 12), (58, f - 15), (80, f - 21), (105, f - 25)], 2.2, .06, R=WOODB, line=WBL, ends=(0, 0)); z = (X > 95) & (X < 106) & (np.abs(Y - f + 22.5 + .36 * (X - 93)) < 2.2); e.paint(z, .5 - .12 * (Y - f + 24), APP, CUT, line=None); rim(e, z, '38081c'); stick(e, [(66, f - 15), (64, f)], 2.1, .04, R=IRON, line=IL, ends=(0, 0)); nail(e, 15, f - 12.5); tufts(e, ((6, f + 1, 4), (28, f + 1, 3), (70, f + 1, 4))); return e
def barrow_3(): return barrow(3)
CLAY_ = ['3c1818', '6c2c1c', '9c4824', 'c86c30', 'e8984c', 'f8c884', 'fff0d0']
def harvest():  # crates full after a good day, and a basket with aubergines in front
    e = Easel(82, 62); f = 57; crate(e, 42, f - 19, 76, f, WOODB, WBL, 2, 6, 0, 3); heap(e, [(47, f - 22, 'c'), (56, f - 23, 'c'), (65, f - 23, 'c'), (73, f - 21, 'c'), (52, f - 27, 'c'), (61, f - 29, 'c'), (69, f - 26, 'c')], 4); crate(e, 6, f - 18, 40, f + 1, PINE, PNL, 2, 6, 0, 1); heap(e, [(11, f - 21, 'a'), (19, f - 22, 'a'), (27, f - 22, 'a'), (35, f - 20, 'a'), (15, f - 26, 'a'), (23, f - 27, 'a'), (31, f - 25, 'a')], 4.2)
    X, Y = e.grid()
    for a, b, y, R, L in ((42, 76, f - 19, WOODB, WBL), (6, 40, f - 18, PINE, PNL)): z = (X > a) & (X < b) & (Y > y) & (Y < y + 2.6); e.paint(z, .86 - .24 * (X - a) / (b - a), R, CUT, line=None); e.c[(X > a - 1) & (X < b + 1) & (np.abs(Y - y + .5) < .6)] = rgb(L)
    crate(e, 26, f - 42, 56, f - 30, PINE, PNL, 2, 5, 0, 7, .04)
    for k in range(8): x = 30 + k * 3.3; lf(e, x, f - 42, 12 + (k * 5 % 4), 3.0, -90 + (k - 3.5) * 7, .12 - .02 * k, GOLD, MRL, None, .1, .5, .5, 0); [e.dots([(x + (k - 3.5) * .12 * j + (j % 2), f - 44 - j)], GOLD[2]) for j in range(1, 9, 2)]
    for x in (28, 41, 55): lf(e, x, f - 41, 8, 2, -110 if x < 40 else -70, .0, LIMEY, '0e2818', None, .3, .6, .7, 1)
    z = (X > 26) & (X < 56) & (np.abs(Y - f + 41) < 1.4); e.paint(z, .88 - .24 * (X - 26) / 30, PINE, CUT, line=None); e.c[(X > 25) & (X < 57) & (np.abs(Y - f + 42.5) < .6)] = rgb(PNL)
    AUB = ['24103c', '3c1c60', '5c3088', '8450b4', 'b484dc', 'e0c4f8', 'ffffff']; [(lf(e, x, y, 11, 3, a, .04, AUB, '140824', None, .2, .8, .5, 0), e.dots([(x, y), (x + 1, y), (x, y - 1)], LEAF[3])) for x, y, a in ((36, f - 11, -150), (50, f - 11, -30), (40, f - 13, -115), (46, f - 13, -65), (43, f - 11, -92))]
    m = (Y > f - 12) & (Y < f + 2) & (np.abs(X - 43) < 9.5 - .2 * (Y - f + 12)); w_ = (np.floor((X - 30) / 2.6) + np.floor((Y - f + 12) / 2.2)) % 2; e.paint(m, .52 - .24 * (X - 43) / 9 + .18 * w_ - .05 * (Y > f - 3), HAY_, CUT, line=None); rim(e, m, HL); z = (np.abs(Y - f + 12) < 1.5) & (np.abs(X - 43) < 10.6); e.paint(z, .74 - .24 * (X - 43) / 9 - .2 * (((X + Y) % 3) < 1), HAY_, CUT, line=None); rim(e, z, HL); tufts(e, ((4, f + 1, 4), (60, f + 1, 3), (78, f, 4))); return e
GREENP = ['10302c', '1c4c40', '2e6e54', '4c946a', '7cbc84', 'b4e0a8', 'ecfcdc']; GPL = '0a1c20'; PANE = ['1c3c5c', '34688c', '5c9cb8', '90c8d8', 'c0e8ec', 'e8fcfc', 'ffffff']; GLOW = ['a04c14', 'e0881c', 'fcc03c', 'fce074', 'fff4b4', 'ffffe8', 'ffffff']
def lamp(at=1, lit=1):  # cast iron, painted green; a glass house with a warm light, and somebody hung up a basket of flowers
    e = Easel(58, 139); f = 132; X, Y = e.grid(); c = 19; G_, L_ = GREENP, GPL
    def col(y0, y1, w0, w1=None, l=0., bulge=0.):
        w1 = w1 or w0; t = np.clip((Y - y0) / (y1 - y0), 0, 1); w = w0 + (w1 - w0) * t + bulge * np.sin(np.pi * t); m = (Y > y0) & (Y < y1) & (np.abs(X - c) < w); u = (X - c) / w; e.paint(m, .52 + l - .30 * u + .22 * (np.abs(u + .5) < .22), G_, CUT, line=None); rim(e, m, L_)
    P = curve([(c, f - 82), (c + 10, f - 86), (c + 21, f - 84)], 40); [e.dots([(x, y - 1)], G_[4]) or e.dots([(x, y)], G_[2]) or e.dots([(x, y + 1)], L_) for x, y in P]; P = curve([(c + 2, f - 72), (c + 10, f - 74), (c + 15, f - 82)], 30); e.dots(P, G_[3]); e.dots([(x + 1, y + 1) for x, y in P], L_)
    col(f - 84, f - 14, 2.1, 2.7); col(f - 52, f - 47, 3.6, 3.6, .1, .8); col(f - 86, f - 82, 4.6, 3, .1); col(f - 18, f - 9, 3.4, 5.6, .04, .8); col(f - 9, f - 5, 7, 7, .1); col(f - 5, f + 1, 9, 9.6, .0)
    for y in (f - 44, f - 38, f - 32, f - 26): [e.dots([(c - 1 + k, y - k)], G_[1]) for k in range(3)]  # a line that winds up the post
    m = (Y > f - 107) & (Y < f - 86) & (np.abs(X - c) < 5.4 + 3.6 * (f - 86 - Y) / 21); q = np.hypot((X - c) / 7, (Y - f + 95) / 9); e.paint(m, .98 - .56 * q - .05 * (X - c) / 8 if lit else .50 - .16 * (X - c) / 8 - .10 * (Y - f + 96) / 10 + .26 * (np.abs(X - c + 1 + .55 * (Y - f + 97)) < 1.3) + .12 * (np.abs(X - c - 3 + .55 * (Y - f + 97)) < .7), GLOW if lit else PANE, CUT, line=None); rim(e, m, L_)
    if not lit: z = (np.abs(X - c - .2) < 1.7) & (Y > f - 94) & (Y < f - 88); e.paint(z, .7 - .2 * (X - c) / 2, CREAM_, CUT, line=None); e.dots([(c, f - 95), (c, f - 94)], IL)  # by day a white candle behind cool glass
    for a in (-1, 0, 1): P = [(c + a * (5.4 + 3.6 * t), f - 86 - 21 * t) for t in np.linspace(0, 1, 30)]; e.dots(P, G_[3 if a < 1 else 1]); e.dots([(x + 1, y) for x, y in P], L_) if a < 1 else 0
    e.dots([(c - 3, f - 100), (c - 3, f - 99), (c - 4, f - 101)], 'ffffff'); col(f - 88, f - 85, 6.6, 6, .12)
    t = (Y - f + 121) / 14; R_ = (t > 0) & (t < 1) & (np.abs(X - c) < 2 + 11 * t ** .8); u = (X - c) / 12; e.paint(R_, .56 - .30 * u + .14 * (np.abs(((X - c) / (2 + 11 * np.clip(t, .01, 1) ** .8)) + .34) < .12) - .24 * (t > .86), G_, CUT, line=None); rim(e, R_, L_); col(f - 125, f - 121, 2.6, 1.8, .1); k = np.hypot(X - c, Y - f + 127) < 2.2; e.paint(k, .7 - .12 * (X - c), BRASS, CUT, line=None); rim(e, k, BRL)
    bx, by = c + 21, f - 74; [e.dots([(bx + d * t_ , f - 83 + 9 * t_) for t_ in np.linspace(0, 1, 12)], IRON[1]) for d in (-6, 6)]; m = ((X - bx) / 8.4) ** 2 + ((Y - by) / 8) ** 2 < 1; m &= Y > by - 1; e.paint(m, .5 - .05 * (X - bx) + .2 * ((np.floor(X / 2) + np.floor(Y / 2)) % 2), HAY_, CUT, line=None); rim(e, m, HL); L = round_leaf(LIMEY, 5, 2)
    if at == 3:  # fir twigs and red berries in the cold months
        for a, l in ((-170, .0), (-145, .08), (-120, .02), (-92, .08), (-65, .0), (-38, -.04), (-12, -.1), (160, -.04), (20, -.14)): lf(e, bx, by, 13, 2.7, a, l, DEEP, '081c28', None, .1, .45, .6, 1)
        for x, y in ((bx - 6, by - 3), (bx, by - 6), (bx + 5, by - 2), (bx - 1, by - 1), (bx + 8, by + 1)): orb(e, x, y, 1.8, HIP, '440818', .0, 2, hi=1, back=0)
        return e
    for x, y, r_, l, s_ in ((bx - 6, by - 1, 6, .0, 3), (bx + 6, by - 1, 6, -.1, 4), (bx, by - 3, 7, .02, 5)): head(e, x, y, r_, L, l, seed=s_, rings=2)
    for P in ([(bx - 6, by), (bx - 8, by + 8), (bx - 6, by + 15)], [(bx + 5, by), (bx + 7, by + 7), (bx + 6, by + 12)]): stalk(e, P, LIMEY, 2, 4); [lf(e, a, b, 4, 1.6, d, .02, LIMEY, LIMEY[0], None, .1, .62, .7, 0) for a, b in curve(P, 12)[2::3] for d in (40, 140)]
    for x, y, R in ((bx - 7, by - 3, PET), (bx, by - 7, CAM), (bx + 7, by - 3, PET), (bx - 2, by, CAM), (bx + 4, by + 2, PET), (bx - 7, by + 7, CAM)): face(e, x, y, 3.3, 3, 5, R, R[0], x * 9, None, l=.02, shape='heart', sep=2); e.dots([(x, y)], GOLD[4])
    tufts(e, ((c - 9, f + 2, 4), (c + 10, f + 2, 4))); return e
def lampd(): return lamp(1, 0)
def white(e, P, line='6478ac'):  # snow that lies on something: P = (x0, x1, y, thick). Round at its ends, white on top, a pale and a blue row below
    X, Y = e.grid()
    for x0, x1, y, h in P: t = np.clip((X - x0) / (x1 - x0), 0, 1); up = h * np.clip(np.minimum(t, 1 - t) * (x1 - x0) / 2.6, 0, 1) ** .5; lo = .9 + .9 * np.sin(X * .7 + y); m = (X >= x0) & (X <= x1) & (Y > y - up) & (Y < y + lo); e.paint(m, .95 - .1 * t, ICE, CUT, line=None); lip(e, m); e.c[grow1(m) & ~m & (Y < y) & ~e.a] = rgb(line); e.a[grow1(m) & ~m & (Y < y)] = True
def lamp_snow(e, f=132, c=19):
    X, Y = e.grid(); t = (Y - f + 121) / 14; w = 2 + 11 * np.clip(t, 0, 1) ** .8; m = (t > -.05) & (t < .62 + .12 * np.sin(X * .9) + .05 * np.sin(X * 2.1)) & (np.abs(X - c) < w + .6); e.paint(m, .92 - .22 * (X - c) / 12, ICE, CUT, line=None); lip(e, m); white(e, ((c - 13, c - 8, f - 108, 1.6), (c + 8, c + 13, f - 108, 1.6), (c - 2.4, c + 2.6, f - 129, 1.8), (c - 9, c - 5, f - 4.6, 2), (c + 5, c + 9, f - 4.6, 2), (c + 7, c + 20, f - 85.6, 1.6), (c + 13, c + 20, f - 80, 2.2), (c + 22, c + 29, f - 79, 2.2))); return e
def lamp_3(): return lamp_snow(lamp(3))
def lampd_3(): return lamp_snow(lamp(3, 0))
def mailbox_3(): return mailbox(3)
def bench(at=1):  # boards on two iron sides with a curl; a cushion stays out all summer, and on the other end lies a book
    e = Easel(92, 64); f = 58; X, Y = e.grid(); B_, BL3 = OAK, OL
    def iron(x, l=0.):
        for P, w in (([(x, f), (x + 1, f - 12), (x, f - 22)], 1.7), ([(x + 2, f - 22), (x + 3, f - 36), (x + 1, f - 50)], 1.7)): Q = curve(P, 50); d = np.min([np.hypot(X - a, Y - b) for a, b in Q], 0); m = d < w; e.paint(m, .5 + l - .2 * (X - x) / 2, IRON, CUT, line=None); rim(e, m, IL)
        a = np.linspace(0, 5.2, 40); Q = [(x - 3.5 + np.cos(t) * 3.4 * (1 - t / 9), f - 29 + np.sin(t) * 3.4 * (1 - t / 9)) for t in a]; e.dots([(p + 1, q + 1) for p, q in Q], IL); e.dots(Q, IRON[4])
    def board(x0, x1, y0, y1, l, sd): gr = val(e.w, e.h, 1, sd)[np.clip((Y * 1.4).astype(int), 0, e.h - 1), np.clip((X / 8).astype(int), 0, e.w - 1)]; m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); e.paint(m, .58 + l - .18 * (X - 46) / 42 + .20 * (gr - .5) + .16 * (Y < y0 + 1.5) - .2 * (Y > y1 - 1.3), B_, CUT, line=None); rim(e, m, BL3)
    iron(11, .04); iron(78, -.06); board(4, 88, f - 52, f - 44, .04, 3); board(5, 87, f - 42, f - 34, .0, 5); [nail(e, x, y) for x in (13, 80) for y in (f - 48, f - 38)]
    board(3, 89, f - 26, f - 22.6, .22, 7); board(2, 90, f - 22.6, f - 19, .16, 9); board(2, 90, f - 19, f - 14, -.06, 11)
    if at == 3: tufts(e, ((9, f + 1, 4), (78, f + 1, 4))); return e
    m = (np.abs(X - 26) / 9.6) ** 3.4 + (np.abs(Y - f + 32) / 9) ** 3.4 < 1; cast(e, m, B_, by=2); q = (np.abs(X - 26) + np.abs(Y - f + 32)) % 6; e.paint(m, .58 - .2 * (X - 26) / 9 - .16 * (Y - f + 32) / 9 + .2 * (q < 1.6), TEAL, CUT, line=None); rim(e, m, TL); [e.dots([(x, y)], CREAM_[4]) for x, y in ((17, f - 40), (35, f - 40), (17, f - 24), (35, f - 24))]; z = np.hypot(X - 26, Y - f + 32) < 2; e.paint(z, .7 - .1 * (X - 26), GOLD, CUT, line=None)
    b = (X > 60) & (X < 76) & (Y > f - 30 + .1 * (X - 60)) & (Y < f - 24 + .1 * (X - 60)); cast(e, b, B_, by=1); e.paint(b, .5 - .16 * (X - 68) / 8 + .1 * (Y < f - 28.4 + .1 * (X - 60)), APP, CUT, line=None); z = b & (Y > f - 27 + .1 * (X - 60)) & (Y < f - 25.4 + .1 * (X - 60)) & (X > 61); e.paint(z, .8, CREAM_, CUT, line=None); rim(e, b, '38081c'); tufts(e, ((9, f + 1, 4), (78, f + 1, 4), (48, f + 1, 3))); return e
def bench_3(): return bench(3)  # nobody leaves a cushion out in the snow
def mailbox(at=1):  # a red box on a post that a climber found; the yellow flag is up: there is a letter
    e = Easel(60, 82); f = 76; X, Y = e.grid(); c = 27; stick(e, [(c, f), (c + .6, f - 20), (c, f - 38)], 2.9, .0, R=WOODB, line=WBL, ends=(0, 0)); stick(e, [(c, f - 30), (c + 8, f - 37)], 1.6, -.06, R=WOODB, line=WBL, ends=(0, 0))
    m = (X > c - 16) & (X < c + 15) & (Y < f - 37) & ((Y > f - 53) | (np.hypot((X - c + .5) / 15.5, (Y - f + 53) / 13) < 1)); u = (X - c) / 15; e.paint(m, .50 - .20 * u - .14 * (Y - f + 50) / 12 + .26 * (np.hypot((X - c + 5) / 9, (Y - f + 60) / 3.2) < 1), APP, CUT, line=None); rim(e, m, '38081c')
    D = (np.abs(X - c + 1) < 10.5) & (Y < f - 39.5) & ((Y > f - 53) | (np.hypot((X - c + 1) / 10.5, (Y - f + 53) / 9) < 1)); e.paint(D, .44 - .24 * (X - c) / 10 - .1 * (Y - f + 50) / 12, APP, CUT, line=None); e.c[ring(D)] = rgb(APP[0]); z = (np.abs(X - c + 1) < 7) & (np.abs(Y - f + 51) < 1.4); e.paint(z, .06, APP, CUT, line=None); e.c[(np.abs(X - c + 1) < 7) & (np.abs(Y - f + 49) < .6)] = rgb(APP[4])
    L_ = (np.abs(X - c + .6 * 0 - 1) < 6.5) & (Y > f - 57) & (Y < f - 50.5); e.paint(L_, .84 - .12 * (X - c) / 6, CREAM_, CUT, line=None); rim(e, L_, '3c2018'); e.dots([(c - 4 + k, f - 56 + k * .7) for k in range(6)] + [(c + 7 - k, f - 56 + k * .7) for k in range(6)], CREAM_[1]); e.dots([(c + 1, f - 53), (c + 2, f - 53), (c + 1, f - 52)], APP[2]); k = np.hypot(X - c + 1, Y - f + 44) < 1.7; e.paint(k, .7, BRASS, CUT, line=None); rim(e, k, BRL)
    e.dots([(c + 16, y) for y in np.arange(f - 67, f - 47)], IRON[4]); e.dots([(c + 17, y) for y in np.arange(f - 67, f - 47)], IL); z = (X > c + 16) & (X < c + 27) & (Y > f - 68 + .5 * np.sin(X * .7)) & (Y < f - 60 + .5 * np.sin(X * .7)); e.paint(z, .66 - .1 * (X - c - 22) / 5 + .12 * np.sin(X * .7), GOLD, CUT, line=None); rim(e, z, MRL)
    if at == 3: P = [(c + 6, f), (c - 5, f - 9), (c + 5, f - 19), (c - 4, f - 28), (c + 2, f - 36)]; stalk(e, P, BARK, 0, 3); Q = curve(P, 40); [lf(e, *Q[i], 5, 2.3, a, .02, DEEP, '081c28', None, .1, .6, .8, 1) for i, a in zip(range(5, 40, 7), (-160, -20, -150, 0, -130))]; [orb(e, x, y, 1.7, HIP, '440818', .0, 2, hi=1, back=0) for x, y in ((c - 7, f - 12), (c + 7, f - 21), (c - 5, f - 29))]; tufts(e, ((4, f + 1, 4), (30, f + 1, 4), (51, f + 1, 4))); return e
    P = [(c + 6, f), (c - 5, f - 9), (c + 5, f - 19), (c - 4, f - 28), (c + 2, f - 36)]; stalk(e, P, LEAF, 1, 3); Q = curve(P, 40); [lf(e, *Q[i], 5.4, 2.5, a, .04 - .06 * (k % 2), LEAF, LL, None, .1, .6, .8, 1) for k, (i, a) in enumerate(zip(range(3, 40, 4), (-160, -20, -140, 10, -150, -30, -170, 0, -120, -40)))]; [(face(e, x, y, 3.5, 3.2, 5, HYD_, HYL, x * 7, None, l=.06, shape='heart', sep=2), e.dots([(x, y)], GOLD[5])) for x, y in ((c - 7, f - 11), (c + 8, f - 20), (c - 6, f - 29))]
    for x, R in ((9, MAR), (16, GOLD), (44, CAM), (38, WHITE)): [lf(e, x, f, 7, 1.7, a, .02, LEAF, LL, None, .2, .6, .7, 0) for a in (-150, -90, -30)]; face(e, x, f - 9, 4, 3.6, 6, R, {id(WHITE): WL}.get(id(R), R[0]), x * 5, None, l=.0, sep=2); e.dots([(x, f - 9)], GOLD[2] if R is not GOLD else MAR[1])
    tufts(e, ((4, f + 1, 4), (30, f + 1, 4), (51, f + 1, 4))); return e
ALL = (barrel1, barrels, crates, pots, bales, roll, cart, barrow, harvest, lamp, bench, mailbox)
