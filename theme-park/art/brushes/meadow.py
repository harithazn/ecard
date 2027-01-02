# What flowers in the meadow and at the edge of the wood. No two share a body: each has its own leaves, its own stem and its own way to open
from pond import *
LEAF = ['143c34', '1c5a3c', '30803f', '58a848', '8ccc58', 'c0e880', 'f0fcc0']; LL = '0a2628'
GOLD = ['7c3018', 'bc5c1c', 'ec9424', 'fcc43c', 'fce470', 'fff6b4', 'ffffff']; GLL = '441818'
VIO = ['3e2480', '5e3ab0', '8a5ce0', 'b088f4', 'd0b0fc', 'ecdcff', 'ffffff']; VL = '1e0e40'
WHITE = ['8880ac', 'b4b0d0', 'd8dae8', 'f0f4fa', 'ffffff', 'ffffff', 'ffffff']; WL = '383258'
def spoon(e, P, w, l=0., R=LEAF):  # a leaf with a narrow foot and a broad round end
    Q = np.array(curve(P, 80)); X, Y = e.grid(); D = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D.argmin(-1); t = k / 79; wd = np.interp(t, [0, .35, .62, .82, .95, 1], [.6, .9, w * .85, w, w * .7, w * .3]); m = D.min(-1) < wd; T = np.gradient(Q, axis=0); T /= np.hypot(*T.T)[:, None] + 1e-9
    side = ((X - Q[k, 0]) * T[k, 1] - (Y - Q[k, 1]) * T[k, 0]) * np.where(T[k, 0] >= -.1, -1, 1); cast(e, m, R, by=1, dy=1); e.paint(m, .48 + l + .11 * np.clip(side, -2, 2) + .20 * (t - .4), R, CUT, line=None); lift(e, Q[6:-10], R, 1, m, 1)
def face(e, x, y, rx, ry, n, R, line, turn=0., eye=None, er=1.9, l=0., cut=.16, deep=.26, sep=2, shape='round', tip=.0):
    """a small flower that looks at us: n petals round an eye, parted by one soft dot (sep: how dark), never by a full line. deep: how far the gaps go in from the rim. shape: round, point or heart"""
    X, Y = e.grid(); u, v = (X - x) / rx, (Y - y) / ry; q = np.hypot(u, v); a = np.degrees(np.arctan2(v, u)) - turn; ph = (a / 360 * n + .5) % 1; d = np.abs(ph - .5) * 2; ed = {'round': 1 - deep * d ** 2.6, 'point': 1 - deep * d ** .9, 'heart': 1 - deep * d ** 3 - .16 * np.clip(1 - d * 3.2, 0, 1)}[shape]; m = q < ed
    L = .64 + l - .15 * (u * .55 + v * .80) + .12 * (q - .55) - .07 * (ph > .62) + tip * (q > .72); e.paint(m, L, R, CUT, line=None); gap = m & (d * 180 / n * np.pi / 180 * q * rx > 180 / n * np.pi / 180 * q * rx - cut * 3.2) & (q > .34); e.c[gap & (d > .5)] = rgb(R[sep]); rim(e, m, line)
    if eye: disc(e, x, y, er, eye)
    return m
def ruff(e, x, y, rx, ry, rings, R, line, seed=0., l=0.):  # many narrow petals in rings, the inner ones stand higher and catch more light. rings: (radius, how many)
    M = np.zeros((e.h, e.w), bool); X, Y = e.grid()
    for k, (r, n) in enumerate(rings):
        cy = y - k * 1.1; u, v = (X - x) / (rx * r), (Y - cy) / (ry * r); q = np.hypot(u, v); a = np.arctan2(v, u) / (2 * np.pi) * n + seed + k * .5; ph = a % 1; m = q < 1 - .16 * (np.abs(ph - .5) * 2) ** 2
        L = .46 + l + .11 * k - .14 * (u * .5 + v * .85) + .16 * (q > .72) - .20 * ((q > .5) & (ph < .26)); e.paint(m, L, R, CUT, line=None); M |= m
        if k: sh = grow1(m) & ~m & M & (Y > cy); shade(e, sh, R, 1)
    rim(e, M, line)
def disc(e, x, y, r, R):
    X, Y = e.grid(); m = np.hypot(X - x, (Y - y) / .9) < r; e.paint(m, .62 - .14 * (X - x) / r - .18 * (Y - y) / r, R, CUT, line=None); e.dots([(x - r * .4, y - r * .5)], R[5])
def daisy():  # two that look at us, one turned away, one still shut. A ring of spoon leaves lies on the ground
    e = Easel(40, 44); f = 39; c = 20
    for P, w, l in (([(c - 1, f), (c - 8, f - 7), (c - 14, f - 8)], 2.6, -.05), ([(c + 1, f), (c + 9, f - 7), (c + 15, f - 7)], 2.6, -.14)): spoon(e, P, w, l)
    stalk(e, [(c, f), (c - 1, f - 14), (c + 2, f - 27)], LEAF); stalk(e, [(c - 1, f), (c - 6, f - 10), (c - 9, f - 19)], LEAF); stalk(e, [(c + 1, f), (c + 7, f - 8), (c + 11, f - 15)], LEAF); stalk(e, [(c + 1, f), (c + 9, f - 14), (c + 12, f - 25)], LEAF, 1, 3)
    for P, w, l in (([(c - 1, f), (c - 7, f - 3), (c - 13, f - 1)], 2.7, .06), ([(c + 1, f), (c + 7, f - 2), (c + 13, f)], 2.6, -.02), ([(c, f), (c - 2, f - 6), (c - 4, f - 10)], 2.3, .08), ([(c, f), (c + 3, f - 5), (c + 6, f - 8)], 2.2, .0)): spoon(e, P, w, l)
    W_ = {'k': WL, 'w': WHITE[3], 'W': WHITE[5], 's': WHITE[1], 'g': LEAF[3], 'G': LEAF[5], 'd': LEAF[1]}
    stamp(e, c + 12, f - 27, ['..kkk..', '.kWwsk.', 'kWWwwsk', 'kWwWwsk', 'kwwwssk', '.kGggk.', '..kdk..'], W_)  # still shut
    stamp(e, c + 11, f - 18, ['...kk.kk.k..', '..kWwkWwkwk.', '.kWWwwWwswsk', 'kWwsWwswwsk.', '.kwswwswssk.', '..kkGGgdkk..', '....kggk....'], W_)  # turned away
    face(e, c - 9, f - 20, 6.6, 5.9, 10, WHITE, WL, 6, GOLD, 2.3, .06, sep=1); face(e, c + 2, f - 29, 7.6, 6.7, 12, WHITE, WL, 0, GOLD, 2.7, .06, sep=1); all_round(e, LL, LEAF, own_=(WL,)); return e
def violet():  # heart leaves on thin stalks, flowers that hang their heads
    e = Easel(42, 36); f = 32; c = 21
    def heart(x, y, z, a, l):  # two round shoulders and a point
        for d in (38, -38): lf(e, x, y, 6.4 * z, 3.6 * z, a + d, l - .07 * (d > 0), LEAF, None, None, 0, .8, .5, 0)
        lf(e, x, y, 10 * z, 4.6 * z, a, l, LEAF, None, None, .1, .62, .7, 1, puff=.06, over=False)
    for P, z, a, l in (([(c, f), (c - 8, f - 9), (c - 11, f - 14)], .9, -152, -.04), ([(c, f), (c + 8, f - 9), (c + 11, f - 13)], .9, -30, -.14)): stalk(e, P, LEAF, 1, 3); heart(*P[-1], z, a, l)
    for Q in ([(c - 1, f), (c - 3, f - 14), (c - 6, f - 22), (c - 9, f - 20)], [(c + 1, f), (c + 2, f - 16), (c + 5, f - 27), (c + 8, f - 25)], [(c + 1, f), (c + 6, f - 10), (c + 13, f - 15), (c + 15, f - 13)]): stalk(e, Q, LEAF, 2, 5)
    for P, z, a, l in (([(c, f), (c - 6, f - 3), (c - 9, f - 4)], .95, 176, .06), ([(c, f), (c + 7, f - 3), (c + 10, f - 4)], .95, 6, -.03), ([(c, f), (c, f - 6), (c, f - 8)], .85, -94, .05)): stalk(e, P, LEAF, 1, 3); heart(*P[-1], z, a, l)
    for x, y, z, t in ((c - 10, f - 19, 1, 8), (c + 8.5, f - 24, 1.08, -6), (c + 16, f - 12, .86, -12)):
        M = np.zeros((e.h, e.w), bool)
        for d, ln, w, l in ((-118 + t, 5.4, 2.2, -.06), (-62 + t, 5.4, 2.2, -.16), (168 + t, 5.2, 2.0, .08), (12 + t, 5.2, 2.0, -.08), (90 + t, 5.8, 2.9, .06)): M |= pet(e, x, y, ln * z, w * z, d, VIO, VIO[0], l)
        rim(e, M, VL); e.dots([(x - 1, y + 1), (x + 1, y + 1), (x, y + 2), (x, y + 3)], 'fffaff'); e.dots([(x, y)], GOLD[3]); e.dots([(x, y + 1)], GOLD[2])
    all_round(e, LL, LEAF, own_=(VL,)); return e
def sunny():  # buttercup: wiry stems that fork, leaves cut into fingers, cups that shine as if wet
    e = Easel(44, 46); f = 42; c = 22
    def fingers(x, y, z, a, l, n=5):
        for k in range(n): d = (k - (n - 1) / 2) * 27; blade(e, [(x, y), (x + np.cos(np.radians(a + d * .6)) * 4 * z, y + np.sin(np.radians(a + d * .6)) * 4 * z), (x + np.cos(np.radians(a + d)) * (9 - abs(k - (n - 1) / 2)) * z, y + np.sin(np.radians(a + d)) * (8 - abs(k - (n - 1) / 2)) * z)], 1.25 * z, LEAF, l=l - .05 * (k - 2))
    for P in ([(c, f), (c - 1, f - 12), (c - 2, f - 20), (c - 7, f - 29)], [(c - 2, f - 19), (c + 1, f - 27), (c + 3, f - 34)], [(c + 1, f), (c + 6, f - 12), (c + 12, f - 21)], [(c + 7, f - 13), (c + 14, f - 15), (c + 17, f - 14)], [(c - 1, f), (c - 9, f - 9), (c - 14, f - 16)]): stalk(e, P, LEAF, 2, 4)
    fingers(c - 2, f - 17, .8, -150, -.02, 3); fingers(c + 6, f - 11, .8, -12, -.08, 3); fingers(c - 3, f - 3, 1.15, -155, .03); fingers(c + 3, f - 3, 1.15, -24, -.06); fingers(c, f - 3, 1.05, -92, .06)
    def shine(x, y, z, t=0):  # five round petals, each with its bright spot
        face(e, x, y, 6 * z, 5.2 * z, 5, GOLD, GLL, -90 + t, None, l=-.04, deep=.34, sep=1)
        for k in range(5): a = np.radians(-90 + t + 72 * k); p, o = x + np.cos(a) * 3.7 * z - .5, y + np.sin(a) * 3.1 * z - .5; e.dots([(p, o)], GOLD[6]); e.dots([(p + 1, o)], GOLD[5]) if k in (0, 4, 3) else None
        e.dots([(x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1), (x + 1, y + 1), (x - 1, y), (x + 1, y)], GOLD[1]); e.dots([(x, y)], LEAF[4]); e.dots([(x, y - 1)], GOLD[2])
    shine(c - 8, f - 31, 1.05, 6); shine(c + 3, f - 35.5, .92, -10); shine(c + 12.5, f - 23, 1.05, 0); shine(c - 15, f - 17.5, .84, 12)
    x, y = c + 17, f - 16; orb(e, x, y, 2.2, GOLD, GLL, .02, 2.4, hi=0); e.dots([(x - 1, y + 2), (x, y + 2), (x + 1, y + 2)], LEAF[3]); all_round(e, LL, LEAF, own_=(GLL,)); return e
def dande():  # dandelion: a flat rosette with teeth like a saw, one sun, one clock that the wind has already touched
    e = Easel(48, 42); f = 37; c = 23
    def tooth(P, w, l):  # lobes that point back to the root
        Q = np.array(curve(P, 100)); X, Y = e.grid(); D2 = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D2.argmin(-1); D = D2.min(-1); t = k / 99; n = 4; T = np.gradient(Q, axis=0); T /= np.hypot(*T.T)[:, None] + 1e-9; ph = (t * n + D / w * .30) % 1; wd = w * np.interp(t, [0, .15, .8, 1], [.35, .6, 1, .35]) * np.where(t > .82, 1, .30 + .75 * (1 - ph)); m = D < np.maximum(wd, .8)
        side = ((X - Q[k, 0]) * T[k, 1] - (Y - Q[k, 1]) * T[k, 0]) * np.where(T[k, 0] >= -.1, -1, 1); cast(e, m, LEAF, by=1, dy=1); e.paint(m, .47 + l + .10 * np.clip(side, -2, 2) + .16 * (t - .4), LEAF, CUT, line=None); lift(e, Q[4:-8], LEAF, 2, m, 1)
    for P, w, l in (([(c, f - 1), (c - 11, f - 9), (c - 19, f - 9)], 3.6, -.06), ([(c, f - 1), (c + 11, f - 9), (c + 20, f - 8)], 3.6, -.14), ([(c, f - 1), (c - 5, f - 9), (c - 10, f - 14)], 3.2, -.02), ([(c, f - 1), (c + 5, f - 9), (c + 11, f - 14)], 3.2, -.10)): tooth(P, w, l)
    stalk(e, [(c, f - 2), (c - 4, f - 12), (c - 5, f - 23)], ['6c3c40', '8c5c48', 'a89058', 'c0b868', 'd8d888'], 1, 3); stalk(e, [(c + 1, f - 2), (c + 7, f - 9), (c + 9, f - 16)], LEAF, 2, 4)
    for P, w, l in (([(c, f - 1), (c - 10, f - 3), (c - 19, f + 1)], 3.6, .06), ([(c, f - 1), (c + 10, f - 3), (c + 18, f + 1)], 3.5, -.02), ([(c, f - 1), (c - 4, f - 2), (c - 8, f + 3)], 2.8, .08), ([(c, f - 1), (c + 4, f - 2), (c + 7, f + 3)], 2.8, .04)): tooth(P, w, l)
    x, y = c + 9, f - 18; X, Y = e.grid(); ruff(e, x, y, 7.2, 5.6, ((.98, 15), (.72, 11), (.42, 7)), GOLD, GLL, l=-.05)
    x, y = c - 5, f - 27; rng = np.random.default_rng(5); q = np.hypot(X - x, Y - y); a = np.arctan2(Y - y, X - x); m = (q < 6.6) & ~((a > -.9) & (a < .1) & (q > 3.4)); e.paint(m, .40 + .05 * q - .10 * ((X - x) * .5 + (Y - y) * .8) / 3, WHITE, CUT, line=None)  # the clock, a bite of it already gone
    for k in range(15):
        b = 2 * np.pi * k / 15 + .2
        if -.9 < (b + np.pi) % (2 * np.pi) - np.pi < .1: continue
        e.dots([(x + np.cos(b) * r, y + np.sin(b) * r) for r in np.arange(2, 5, .5)], WHITE[1]); e.dots([(x + np.cos(b) * 5.8, y + np.sin(b) * 5.8)], 'ffffff')
    rim(e, m, '7c7ca8'); e.dots([(x + i, y + j) for i, j in ((0, 0), (1, 0), (0, 1), (1, 1), (-1, 0), (0, -1))], '8c6444'); e.dots([(x, y)], 'c89c6c')
    for p, q_ in ((x + 9, y - 6), (x + 14, y - 3)): e.dots([(p - 1, q_), (p + 1, q_), (p, q_ - 1)], 'ffffff'); e.dots([(p, q_ + 1)], 'd8dae8'); e.dots([(p, q_ + 2)], '8c6444')
    keep = np.zeros_like(e.a); keep[:px(y + 1), px(x + 6):] = True; air = keep & e.a & (X > x + 7.2); col = e.c[air].copy(); e.a[air] = False; all_round(e, LL, LEAF, own_=(GLL, '7c7ca8')); e.c[air] = col; e.a |= air; return e
CLO = ['10403a', '1c6444', '30904c', '58b454', '90d864', 'c4f08c', 'f0fccc']; CL = '08262a'
TRIO = [['..kkk.kkk..', '.klllkmmmk.', 'kllmlkmlmmk', 'klmhmkmhlmk', 'kmhmmkmmhdk', '.kmmmdmmdk.', '..kkmdmkk..', '..kllmmmk..', '.klmhhmmdk.', '.kmhmmhmdk.', '..kmmmmdk..', '...kkkkk...'],
        ['.kkk.kkkk..', 'klllkmmmmk.', 'klhlkmlhmk.', 'kmmhkmhmmdk', '.kmmkdmmdk.', '..kkmdmkkk.', '.klllkmmmk.', 'klmhmkmhmdk', 'kmhmmkmmhdk', '.kmmdkkmdk.', '..kkk..kk..'],
        ['.kkk.kkk.', 'kllmkmlmk', 'klhmkmhdk', '.kmmmmdk.', '..kmlmk..', '.kmlhmdk.', '..kmmdk..', '...kkk...']]
def trio(e, x, y, k, l=0):  # a clover leaf: three hearts, each with its pale mark. 0: the usual one, 1: it has four, 2: a small one
    T = {'k': CLO[0], 'd': CLO[max(1, 2 - l)], 'm': CLO[3 - l], 'l': CLO[4 - l], 'h': CLO[5 - l]}; w, h = len(TRIO[k][0]) / 2, len(TRIO[k]) / 2; X, Y = e.grid(); shade(e, (np.hypot((X - x - 1) / w, (Y - y - 2.5) / h) < 1) & e.a, CLO, 1); stamp(e, x, y, TRIO[k], T)
def globe(e, x, y, r, R, line, l=0.):  # a clover head: a ball of small tubes, dark below where the first ones already hang
    X, Y = e.grid(); q = np.hypot((X - x) / r, (Y - y) / (r * .92)); m = q < 1 + .06 * np.sin(np.arctan2(Y - y, X - x) * 9); row = (Y - y + np.abs(X - x) * .42) % 2.6; col = (X + (((Y - y + np.abs(X - x) * .42) // 2.6) % 2) * 1.3) % 2.6; L = .66 - .13 * (X - x) / r - .24 * (Y - y) / r + .17 * (row < 1.1) - .22 * (col < .9) * (row > .6)
    e.paint(m, L + l, R, CUT, line=None); rim(e, m, line)
def cloverbed(e, c, f, L_):  # which leaves, one after the other, each on its own stalk
    for x, y, k, l in L_: stalk(e, [(c + (x > c) - .5, f), (c + (x - c) * .5, (f + y) / 2 + 2), (x, y + 2)], CLO, 1, 3)
    for x, y, k, l in L_: trio(e, x, y, k, l)
def clover():  # only leaves, one of them has four
    e = Easel(48, 36); f = 33; c = 24
    cloverbed(e, c, f, ((15, 9, 2, 1), (34, 10, 2, 1), (24.5, 9, 0, 0), (7, 18, 0, 1), (41, 18, 0, 1), (18, 18, 0, 0), (31, 19, 1, 0), (10, 26, 2, 0), (38, 27, 2, 0), (24, 27, 0, 0), (16, 29, 2, 0), (32, 29, 2, 0))); all_round(e, CL, CLO, own_=(CLO[0],)); return e
PINKC = ['7c2458', 'b04478', 'dc70a0', 'f49cc0', 'fcc4d8', 'ffe6ee', 'ffffff']; PCL = '441038'
def cloverw():  # with two white heads, one on its way
    e = Easel(46, 36); f = 34; c = 23
    for P in ([(c, f), (c - 3, f - 14), (c - 4, f - 22)], [(c + 1, f), (c + 8, f - 12), (c + 11, f - 18)], [(c, f), (c - 11, f - 9), (c - 15, f - 13)]): stalk(e, P, CLO, 2, 4)
    cloverbed(e, c, f, ((9, 22, 2, 1), (30, 17, 2, 1), (40, 23, 0, 1), (23, 21, 0, 1), (14, 27, 0, 0), (32, 27, 0, 0), (23, 30, 2, 0)))
    globe(e, c - 4, f - 25, 4.9, WHITE, WL, -.20); globe(e, c + 11.5, f - 21, 4.3, WHITE, WL, -.20); globe(e, c - 15.5, f - 15.5, 2.9, ['6c8c5c', '8cac70', 'b4cc94', 'd8e4b8', 'f0f4dc', 'ffffff', 'ffffff'], '2c4438'); all_round(e, CL, CLO, own_=(WL, '2c4438', CLO[0])); return e
def cloverp():  # red clover: taller, its leaves narrow, one big head with a collar of leaves
    e = Easel(42, 44); f = 42; c = 21
    def slim(x, y, t, l):
        for d in (-90 + t, -150 + t, -30 + t): lf(e, x, y, 9.4, 3.1, d, l - .06 * (d > -60), CLO, CLO[0], None, .1, .66, .7, 1, over=True)
    for P in ([(c, f), (c - 1, f - 18), (c + 1, f - 30)], [(c + 1, f), (c + 8, f - 10), (c + 12, f - 19)], [(c - 1, f), (c - 9, f - 8), (c - 13, f - 15)]): stalk(e, P, CLO, 2, 4)
    slim(c - 13, f - 15, -14, -.06); slim(c + 1, f - 27, 0, -.02); slim(c + 12, f - 17, 10, -.10); slim(c - 7, f - 6, -20, .05); slim(c + 8, f - 6, 20, -.03)
    globe(e, c + 1, f - 33, 5.9, PINKC, PCL); globe(e, c + 12.5, f - 22, 4.3, PINKC, PCL); all_round(e, CL, CLO, own_=(PCL, CLO[0])); return e
PHL = ['8c2c74', 'c04c94', 'ec7cb4', 'fca8cc', 'fccce0', 'fff0f4', 'ffffff']; PHLL = '4a1444'
def candy():  # phlox: a dome of little flowers on leafy stems, pink with a dark eye
    e = Easel(46, 48); f = 46; c = 22
    for P in ([(c - 1, f), (c - 5, f - 14), (c - 7, f - 26)], [(c + 1, f), (c + 7, f - 10), (c + 11, f - 20)]): stalk(e, P, LEAF, 1, 4)
    for x, y, ln, d, l in ((c - 2, f - 5, 12, 196, .02), (c + 2, f - 5, 12, -14, -.08), (c - 4, f - 12, 12, 206, .04), (c - 4, f - 12, 11, -26, -.06), (c + 5, f - 9, 11, -8, -.10), (c - 6, f - 20, 9, 200, .06), (c + 8, f - 15, 8, -2, -.06), (c - 5.5, f - 19, 9, -22, -.02), (c, f - 3, 9, -96, .06)): lf(e, x, y, ln, 2.3, d, l, LEAF, None, None, .5, .6, .7, 1)
    def dome(x, y, L_):
        for p, o, z, t in L_: face(e, x + p, y + o, 3.7 * z, 3.3 * z, 5, PHL, PHL[0], t, None, l=-.02 - .04 * (p > 2) - .03 * o / 4, deep=.3, cut=.10, sep=2); e.dots([(x + p, y + o)], PHL[0])
    M0 = e.a.copy(); dome(c - 7, f - 32, ((0, -6, .95, 0), (-6, -3, .95, 20), (6, -3, .95, 40), (-7.5, 2.5, .9, 10), (7.5, 2.5, .9, 30), (-3.4, .4, 1, 50), (3.4, .6, 1, 5), (0, 5, .95, 24), (-4.6, 6, .8, 0), (4.8, 6, .8, 40)))
    dome(c + 12, f - 23, ((0, -4.5, .9, 10), (-4.6, -1.5, .9, 30), (4.8, -1.2, .9, 0), (-.2, .8, .95, 44), (-3.4, 4, .8, 20), (3.8, 4, .8, 50)))
    all_round(e, LL, LEAF, own_=(PHL[0],)); return e
COR = ['78203c', 'b03444', 'e45c54', 'fc8c74', 'fcb8a0', 'ffe0d0', 'ffffff']; CRL = '3c0c20'
def coral():  # coral bells: round leaves with soft lobes near the ground, and high above them thin stems full of small bells
    e = Easel(44, 56); f = 52; c = 22; X, Y = e.grid(); R = ['3c2038', '5c3044', '7c4c50', 'a07464', 'c8a480', 'e8d0a8', 'fcf0d4']  # leaves with a red breath
    def lobed(x, y, r, l, seed=0):
        u, v = (X - x) / r, (Y - y) / (r * .78); q = np.hypot(u, v); a = np.arctan2(v, u); ed = 1 - .14 * np.abs(np.cos(a * 3.5 + seed)); m = (q < ed) & ~((np.abs(a - np.pi / 2) < .30) & (q > .2) & (v > 0)); cast(e, m, LEAF, by=1, dy=1)
        vein = np.abs(((a * 3.5 + seed) / np.pi) % 1 - .5) * q * r * .9; e.paint(m, .52 + l - .13 * (u * .5 + v * .8) + .06 * (q - .5), LEAF, CUT, line=None); lift(e, [(p, o) for o, p in zip(*np.nonzero(m & ~ring(m) & (vein < .42) & (q > .15)))], LEAF, 1, m, 1); w = ring(m) & (v > .1); e.c[w] = rgb(LEAF[1])
    for x, y, r, l in ((c - 12, f - 12, 6, -.08), (c + 12, f - 12, 6.2, -.14), (c, f - 14, 6, -.10)): stalk(e, [(c, f), (x * .5 + c * .5, f - 5), (x, y + 2)], LEAF, 1, 3); lobed(x, y, r, l, x)
    for P in ([(c - 2, f), (c - 5, f - 24), (c - 9, f - 39)], [(c + 1, f), (c + 1, f - 30), (c + 3, f - 47)], [(c + 2, f), (c + 8, f - 20), (c + 13, f - 34)]): stalk(e, P, R, 1, 3); q = curve(P, 60)
    for x, y, r, l in ((c - 15, f - 5, 6.2, .04), (c + 15, f - 5, 6, -.06), (c - 6, f - 7, 6.4, .08), (c + 6, f - 7, 6.4, .0), (c, f - 2, 5.4, .08)): lobed(x, y, r, l, x)
    BELL = ['.kk.', 'khak', 'kaab', '.b.b']; T = {'k': CRL, 'h': COR[5], 'a': COR[3], 'b': COR[2]}
    for P, n in (([(c - 2, f), (c - 5, f - 24), (c - 9, f - 39)], 7), ([(c + 1, f), (c + 1, f - 30), (c + 3, f - 47)], 9), ([(c + 2, f), (c + 8, f - 20), (c + 13, f - 34)], 6)):
        q = curve(P, 90)
        for k in range(n):
            x, y = q[int(89 - k * 42 / n)]; d = -1 if k % 2 else 1; big = k > 1; x2 = x + d * (1.5 + min(k, 4) * .7) * (k > 0); e.dots([(x + (x2 - x) * t, y + .5) for t in (.3, .6, 1)], R[2]); m = (np.hypot((X - x2) / (2.3 if big else 1.6), (Y - y - 1.6) / (2.2 if big else 1.5)) < 1); e.paint(m, .66 - .16 * (X - x2) / 2 - .12 * (Y - y - 1.6), COR, CUT, line=None); rim(e, m, CRL); e.dots([(x2 - 1, y + 1)], COR[5]); e.dots([(x2 - 1, y + 4), (x2 + 1, y + 4)], COR[2]) if big else None
    all_round(e, LL, LEAF, own_=(CRL,)); return e
BEL = ['2c2c84', '4a50b4', '7080e0', '98acf8', 'c0d0ff', 'e4ecff', 'ffffff']; BEL_L = '14144c'
def lilac():  # bluebells: a stem that bows under its bells, all on one side
    e = Easel(42, 52); f = 48; c = 18; X, Y = e.grid()
    for P, w, l in (([(c, f), (c - 9, f - 17), (c - 15, f - 20)], 2.3, -.06), ([(c + 1, f), (c + 9, f - 15), (c + 18, f - 19)], 2.2, -.16)): blade(e, P, w, LEAF, l=l)
    A = [(c - 1, f), (c - 2, f - 24), (c + 3, f - 39), (c + 12, f - 42), (c + 18, f - 38)]; B = [(c + 1, f), (c + 3, f - 14), (c + 9, f - 24), (c + 16, f - 25)]; stalk(e, A, LEAF, 1, 4); stalk(e, B, LEAF, 1, 3)
    def bell(x, y, z, l=0., d=0.):  # a tube with its rim curled back
        t = (Y - y) / (7.4 * z); w = z * np.interp(t, [0, .2, .7, .86, 1], [1.5, 2.3, 2.5, 3.2, 3.9]); cx = x + d * t * 2; m = (t > 0) & (t < 1) & (np.abs(X - cx) < w); m &= ~((t > .86) & (np.abs(np.abs(X - cx) - 1.3 * z) < .5)); q = (X - cx) / w; cast(e, m, LEAF, BEL, by=1); e.paint(m, .58 + l - .20 * q + .18 * (t > .84) - .10 * (t < .15), BEL, CUT, line=None); rim(e, m, BEL_L); e.dots([(x - 1 + d * .6, y + k) for k in (2, 3, 4)], BEL[5]); e.dots([(x, y - 1), (x + 1, y - 1)], LEAF[3])
    for x, y, z, l in ((c + 4, f - 36, .95, .02), (c + 9, f - 39, 1, .04), (c + 14.5, f - 39, .95, -.02), (c + 19, f - 36, .74, -.06)): bell(x, y, z, l, .4)
    for x, y, z, l in ((c + 6.5, f - 19, .8, .0), (c + 11.5, f - 22.5, .82, -.02), (c + 16.5, f - 23, .7, -.06)): bell(x, y, z, l, .3)
    for P, w, l in (([(c - 1, f), (c - 8, f - 10), (c - 15, f - 9)], 2.3, .04), ([(c + 1, f), (c + 8, f - 7), (c + 15, f - 5)], 2.2, -.04), ([(c, f), (c - 2, f - 13), (c - 6, f - 24)], 2.2, .08)): blade(e, P, w, LEAF, l=l)
    all_round(e, LL, LEAF, own_=(BEL_L,)); return e
MAR = ['7c2410', 'b8400c', 'ec6c14', 'fc9824', 'fcc044', 'fce484', 'fffad0']; MRL = '3c100c'
def marig():  # marigold: leaves like small feathers, heads like ruffled cushions
    e = Easel(44, 46); f = 43; c = 22
    def feather(P, n, w, l):  # a rib with narrow teeth on both sides
        q = curve(P, 60)
        for k in range(n):
            t = .22 + .74 * k / (n - 1); x, y = q[int(t * 59)]; a, b = q[min(59, int(t * 59) + 3)]; d = np.degrees(np.arctan2(b - y + 1e-6, a - x + 1e-6)); z = w * (1 - .55 * abs(t - .5) * 1.4)
            for s_ in (-52, 52): r_ = np.radians(d + s_); blade(e, [(x, y), (x + np.cos(r_) * z * .5, y + np.sin(r_) * z * .5), (x + np.cos(r_) * z, y + np.sin(r_) * z)], 1., LEAF, l=l + (.06 if s_ * (1 if a >= x else -1) < 0 else -.07))
        stalk(e, P, LEAF, 2, 4)
    for P, n, w, l in (([(c, f), (c - 9, f - 15), (c - 16, f - 19)], 5, 6, -.06), ([(c, f), (c + 9, f - 15), (c + 17, f - 18)], 5, 6, -.14)): feather(P, n, w, l)
    for P in ([(c, f), (c - 2, f - 14), (c - 1, f - 27)], [(c + 1, f), (c + 7, f - 11), (c + 12, f - 21)], [(c - 1, f), (c - 8, f - 9), (c - 13, f - 16)]): stalk(e, P, LEAF, 1, 4)
    for P, n, w, l in (([(c, f), (c - 9, f - 6), (c - 18, f - 4)], 6, 5.6, .05), ([(c, f), (c + 9, f - 6), (c + 18, f - 3)], 6, 5.6, -.03), ([(c, f), (c - 3, f - 9), (c - 7, f - 15)], 4, 5, .08), ([(c, f), (c + 3, f - 9), (c + 7, f - 14)], 4, 5, .02)): feather(P, n, w, l)
    for x, y, z in ((c - 13, f - 19, .72), (c + 12, f - 24, .88), (c - 1, f - 31, 1.06)):
        e.dots([(x - 1, y + 6 * z), (x, y + 6 * z), (x + 1, y + 6 * z), (x, y + 6 * z + 1)], LEAF[3]); ruff(e, x, y, 8 * z, 6.6 * z, ((1, 9), (.76, 8), (.50, 6), (.26, 4)), MAR, MRL, l=-.04); shade(e, (np.abs(e.grid()[0] - x) < 1.2) & (np.abs(e.grid()[1] - y + 3.4) < 1), MAR, 1)
    all_round(e, LL, LEAF, own_=(MRL,)); return e
ROSE = ['7c1c48', 'b43c6c', 'e06c94', 'f8a0b8', 'fccad4', 'ffecec', 'ffffff']; RSL = '3c0a28'
def rosy():  # wild rose: arching canes with thorns, leaves in fives, flowers of five hearts
    e = Easel(50, 44); f = 41; c = 25; CANE = ['3c2430', '5c3c38', '7c6444', '98944c', 'b8c464', 'd8e48c', 'f4fac4']
    canes = ([(c, f), (c - 9, f - 18), (c - 20, f - 19)], [(c, f), (c + 9, f - 20), (c + 21, f - 17)], [(c, f), (c - 2, f - 20), (c + 3, f - 34)], [(c, f), (c + 9, f - 8), (c + 18, f - 7)], [(c, f), (c - 9, f - 8), (c - 18, f - 6)])
    for P in canes: stalk(e, P, CANE, 1, 3)
    def five(x, y, a, l):  # a stalk with leaflets
        p = np.radians(a); q = lambda k: (x + np.cos(p) * k, y + np.sin(p) * k); e.dots([q(k) for k in np.arange(0, 7, .5)], LEAF[2])
        for k, d, z in ((2.5, 62, .9), (2.5, -62, .9), (5.2, 50, 1), (5.2, -50, 1), (6.5, 0, 1.1)): lf(e, *q(k), 5.2 * z, 2.1 * z, a + d, l - .05 * (d > 0), LEAF, None, ('saw', 3, .18), 0, .7, .6, 1)
    for x, y, a, l in ((c - 9, f - 16, -128, -.04), (c - 15, f - 18, 160, .03), (c + 11, f - 17, -50, -.13), (c + 17, f - 17, 24, -.08), (c - 1, f - 22, -165, -.0), (c + 1, f - 27, -20, -.08), (c - 11, f - 7, 190, .06), (c + 12, f - 7, -4, -.04), (c - 5, f - 8, -120, .07), (c + 5, f - 9, -62, .0), (c - 4, f - 3, 176, .08), (c + 4, f - 3, 4, .03)): five(x, y, a, l)
    def rose(x, y, z, t):
        face(e, x, y, 6.9 * z, 6 * z, 5, ROSE, RSL, -90 + t, None, l=.02, shape='heart', deep=.3, sep=2, tip=-.10); disc(e, x, y, 2.1 * z, GOLD)
        for k in range(7): a = 2 * np.pi * k / 7; e.dots([(x + np.cos(a) * 3.1 * z - .3, y + np.sin(a) * 2.7 * z - .3)], GOLD[2 if k % 2 else 4])
    rose(c - 12, f - 21, .95, 10); rose(c + 3, f - 33, 1, -8); rose(c + 14, f - 20, .9, 0)
    for x, y in ((c - 21, f - 10), (c + 20, f - 9)): orb(e, x, y, 1.9, ROSE, RSL, .0, 2.5, hi=0, back=0); e.dots([(x - 1, y + 2), (x, y + 2), (x + 1, y + 2)], LEAF[3])
    all_round(e, LL, LEAF, CANE, own_=(RSL,)); return e
LILT = ['6c1c5c', 'a43480', 'dc5ca4', 'f88cc0', 'fcb8d4', 'ffe4ec', 'ffffff']; LTL = '380a34'
def tulipp():  # wild tulips: petals with long points, leaves with a wave along their edge
    e = Easel(44, 50); f = 47; c = 22
    for P, w, l in (([(c - 2, f), (c - 9, f - 15), (c - 17, f - 23)], 3.4, -.06), ([(c + 2, f), (c + 9, f - 15), (c + 18, f - 21)], 3.3, -.16)): blade(e, P, w, LEAF, l=l)
    for P in ([(c, f), (c - 1, f - 16), (c + 1, f - 29)], [(c - 1, f), (c - 6, f - 12), (c - 10, f - 19)], [(c + 1, f), (c + 6, f - 12), (c + 12, f - 22)]): stalk(e, P, LEAF, 1, 4)
    def cup(x, y, z, a, op):
        M = np.zeros((e.h, e.w), bool)
        for d, ln, w, l in ((-24 - op, 13, 2.6, -.18), (24 + op, 13, 2.6, -.26), (0, 13.5, 3, -.20), (-13 - op * .6, 12, 3.3, .08), (14 + op * .6, 12, 3.3, -.08), (0, 11, 3.4, .04)): M |= pet(e, x, y, ln * z, w * z, a + d, LILT, LILT[1], l, bend=-.5 if d < -10 else .5 if d > 10 else 0)
        rim(e, M, LTL); e.dots([(x - 1, y + 1), (x, y + 1), (x + 1, y + 1)], LEAF[4])
    cup(c + 1, f - 29, 1.05, -88, 5); cup(c - 10.5, f - 19, .86, -104, 1); cup(c + 12.5, f - 22, .92, -76, 9)
    for P, w, l in (([(c - 2, f), (c - 8, f - 9), (c - 17, f - 10)], 3.3, .06), ([(c + 2, f), (c + 8, f - 8), (c + 16, f - 8)], 3.2, -.03), ([(c, f), (c - 3, f - 12), (c - 5, f - 21)], 2.9, .10), ([(c + 1, f), (c + 4, f - 10), (c + 7, f - 17)], 2.8, .04)): blade(e, P, w, LEAF, l=l)
    all_round(e, LL, LEAF, own_=(LTL,)); return e
def tulipy():  # crocus: cups that stand straight on the ground, thin leaves with a white stripe
    e = Easel(42, 32); f = 29; c = 21
    for P in ([(c - 3, f), (c - 11, f - 11), (c - 18, f - 12)], [(c + 3, f), (c + 11, f - 10), (c + 18, f - 11)], [(c - 2, f), (c - 6, f - 14), (c - 10, f - 20)], [(c + 2, f), (c + 7, f - 13), (c + 12, f - 18)]): blade(e, P, 1.4, LEAF, l=-.10); e.dots(curve(P, 40)[10:-6], LEAF[5])
    def cup(x, y, z, a, op, l0=0.):
        stalk(e, [(x, f), (x, (f + y) / 2), (x, y)], ['8c84b0', 'c8c4dc', 'e8e8f4', 'f8f8fc', 'ffffff', 'ffffff', 'ffffff'], 0, 1); M = np.zeros((e.h, e.w), bool)
        for d, ln, w, l in ((-26 - op, 10, 2.8, -.12), (26 + op, 10, 2.8, -.20), (0, 10.5, 3, -.16)): M |= pet(e, x, y, ln * z, w * z, a + d, GOLD, GOLD[2], l + l0 + .06)
        e.dots([(x, y - 9 * z), (x - 1, y - 8 * z), (x + 1, y - 8 * z), (x, y - 7 * z)], MAR[2])
        for d, ln, w, l in ((-16 - op, 9, 3.2, .08), (17 + op, 9, 3.2, -.10), (0, 8.2, 3.4, .04)): M |= pet(e, x, y, ln * z, w * z, a + d, GOLD, GOLD[2], l + l0 + .06)
        rim(e, M, GLL); e.dots([(x, y - k) for k in range(1, int(5 * z))], MAR[2])
    cup(c + 10, f - 6, .9, -84, 6, -.04); cup(c - 9, f - 7, .96, -97, 3); cup(c, f - 9, 1.14, -90, 9)
    for P in ([(c - 1, f), (c - 8, f - 5), (c - 15, f - 3)], [(c + 1, f), (c + 7, f - 5), (c + 14, f - 2)], [(c, f), (c - 3, f - 8), (c - 4, f - 12)], [(c + 1, f), (c + 4, f - 7), (c + 6, f - 11)]): blade(e, P, 1.3, LEAF, l=.02); e.dots(curve(P, 40)[10:-6], LEAF[6])
    all_round(e, LL, LEAF, own_=(GLL,)); return e
THI = ['284840', '3c6c54', '5c946c', '88b884', 'b4d8a0', 'dcf0c4', 'fafff0']; THL = '142c30'
PUR = ['5c1c6c', '8c349c', 'bc5ccc', 'dc8cec', 'f0bcf8', 'fce4ff', 'ffffff']; PUL = '300c40'
def thistle():  # grey green leaves full of spines, a brush of purple on a ball of scales
    e = Easel(46, 54); f = 50; c = 23; X, Y = e.grid()
    def thorny(P, w, l, n=5):  # lobes that end in a spine, left and right in turn
        Q = np.array(curve(P, 100)); D2 = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D2.argmin(-1); D = D2.min(-1); t = k / 99; T = np.gradient(Q, axis=0); T /= np.hypot(*T.T)[:, None] + 1e-9; sd = (X - Q[k, 0]) * T[k, 1] - (Y - Q[k, 1]) * T[k, 0]; ph = (t * n + (sd > 0) * .5 - D / w * .25) % 1; wd = w * np.interp(t, [0, .2, .7, 1], [.4, .9, .9, .15]) * (.34 + .8 * np.clip(1 - np.abs(ph - .5) * 2.2, 0, 1)); m = D < np.maximum(wd, .7)
        side = sd * np.where(T[k, 0] >= -.1, -1, 1); cast(e, m, THI, by=1, dy=1); e.paint(m, .47 + l + .09 * np.clip(side, -2, 2) + .14 * (t - .4), THI, CUT, line=None); lift(e, Q[4:-6], THI, 2, m, 1)
    for P, w, l in (([(c, f), (c - 9, f - 13), (c - 18, f - 17)], 4, -.06), ([(c, f), (c + 9, f - 13), (c + 19, f - 16)], 4, -.14)): thorny(P, w, l)
    stalk(e, [(c, f), (c - 1, f - 18), (c + 1, f - 32)], THI, 1, 4); stalk(e, [(c, f - 12), (c + 7, f - 19), (c + 12, f - 25)], THI, 1, 3); thorny([(c, f - 14), (c - 6, f - 20), (c - 11, f - 27)], 2.8, -.02, 4); thorny([(c + 1, f - 20), (c + 5, f - 24), (c + 6, f - 31)], 2.2, -.10, 3)
    for P, w, l in (([(c, f - 1), (c - 10, f - 5), (c - 20, f - 2)], 4, .06), ([(c, f - 1), (c + 10, f - 5), (c + 20, f - 1)], 4, -.02), ([(c, f), (c - 4, f - 8), (c - 8, f - 12)], 3.2, .09), ([(c, f), (c + 4, f - 7), (c + 8, f - 11)], 3.2, .03)): thorny(P, w, l, 5 if w > 3.5 else 3)
    for x, y, z in ((c + 12, f - 28, .78), (c + 1, f - 36, 1.05)):
        M = np.zeros((e.h, e.w), bool)
        for k, d in enumerate((-148, -32, -132, -48, -116, -64, -101, -79, -90)): r_ = np.radians(d); m = np.zeros((e.h, e.w), bool); blade(e, [(x, y - 1), (x + np.cos(r_) * 4 * z, y - 1 + np.sin(r_) * 5 * z), (x + np.cos(r_) * 8.6 * z, y - 1 + np.sin(r_) * 9 * z)], 1.15, PUR, l=-.06 + .05 * (k % 3) - .08 * (d > -80)); M |= np.hypot(X - x, Y - y) < 11
        M &= e.a & (Y < y + 1) & (np.abs(e.c.astype(int) - np.array(rgb(THI[3]))).sum(-1) > 30); pm = np.zeros((e.h, e.w), bool)
        for q in PUR: pm |= e.a & (np.abs(e.c.astype(int) - np.array(rgb(q))).sum(-1) < 3)
        pm &= np.hypot(X - x, Y - y) < 12; rim(e, pm, PUL); m = (((X - x) / (4.4 * z)) ** 2 + ((Y - y - 2 * z) / (4.2 * z)) ** 2) < 1; sc = ((X - x) * .9 + (Y - y)) % 2.9, (-(X - x) * .9 + (Y - y)) % 2.9; e.paint(m, .60 - .13 * (X - x) / 4 - .12 * (Y - y - 2) / 4 - .20 * ((sc[0] < .95) | (sc[1] < .95)), THI, CUT, line=None); rim(e, m, THL)
    all_round(e, THL, THI, own_=(PUL, THL)); return e
def palmlet():  # a palm in its first years: three fans, folded like paper, and a new one still shut
    e = Easel(60, 48); f = 45; c = 30; X, Y = e.grid(); R = ['123c30', '1c6040', '309048', '5cb850', '94d85c', 'ccf080', 'f4fcc4']
    def fan(x, y, r, a, span, n, l=0.):  # n folds; every fold has a bright side and a dark side and its own tip
        u, v = X - x, Y - y; q = np.hypot(u, v); d = (np.degrees(np.arctan2(v, u)) - a + 180) % 360 - 180; t = (d / span + .5) * n; ph = t % 1; k = np.floor(t); ln = r * (1 - .20 * (np.abs(k - (n - 1) / 2) / (n / 2)) ** 2) * (1 - .32 * (np.abs(ph - .5) * 2) ** 1.3); m = (np.abs(d) < span / 2) & (q < ln) & ~((q > r * .55) & (np.abs(ph - .5) > .5 - .55 / np.maximum(q * np.radians(span / n), .5)))
        cast(e, m, R, by=2, dy=2); e.paint(m, .50 + l + .17 * np.where(ph < .5, 1, -1) * np.sign(np.cos(np.radians(d + a)) * -.5 + .9) - .10 * (q < r * .25) + .08 * (q > r * .7), R, CUT, line=None); e.dots([(x - .5, y - .5), (x + .5, y - .5)], R[5])
    for P in ([(c, f), (c - 8, f - 12), (c - 12, f - 21)], [(c, f), (c + 8, f - 12), (c + 13, f - 20)], [(c, f), (c + 1, f - 16), (c + 1, f - 25)]): stalk(e, P, R, 1, 4)
    fan(c + 1, f - 24, 17, -88, 168, 9, -.06); fan(c - 12, f - 19, 15, -150, 176, 9, .0); fan(c + 13, f - 18, 15, -26, 176, 9, -.08)
    blade(e, [(c, f), (c - 2, f - 14), (c - 4, f - 27)], 1.9, R, l=.12)
    for P in ([(c, f), (c - 6, f - 6), (c - 9, f - 8)], [(c, f), (c + 6, f - 5), (c + 9, f - 7)]): stalk(e, P, R, 1, 4)
    fan(c - 9, f - 7, 11, -172, 168, 7, .06); fan(c + 9, f - 6, 11, -6, 168, 7, -.02); HUSK = ['3c2420', '5c3c2c', '84603c', 'ac8850', 'd0b070', 'ecd89c', 'fff4cc']; m = (np.abs(X - c) < 3.2 - (f - Y) * .16) & (Y > f - 9) & (Y < f + 1); e.paint(m, .56 - .14 * (X - c) / 3 - .22 * (((Y + np.abs(X - c) * .8) % 3.2) < 1), HUSK, CUT, line=None); all_round(e, LL, R, HUSK); return e
ARO = ['0c3430', '12503c', '1c7448', '34984c', '64bc54', 'a4dc70', 'e4f8b0']; ARL = '06201f'
def big(e, x, y, ln, wd, a, l=0., R=ARO, n=6, bend=.1):  # a large leaf shaped like a heart, cut in at its stalk, pale veins that run to the rim
    X, Y = e.grid(); r_ = np.radians(a); ca, sa = np.cos(r_), np.sin(r_); dx, dy = X - x, Y - y; u = (dx * ca + dy * sa) / ln; v = (-dx * sa + dy * ca) / wd; s_ = 1 if ca >= 0 else -1; v = v - bend * s_ * np.clip(u, 0, 1) ** 2; t = (u + .30) / 1.30; w = np.interp(t, [0, .08, .22, .42, .70, .9, 1], [.34, .74, 1, .98, .60, .22, .02]); m = (t > 0) & (t < 1) & (np.abs(v) < w) & ~((u < 0) & (np.abs(v) < .26 + .5 * -u)) & ~((u < -.12) & (np.abs(v) < .30)); nx, ny = -sa * np.sign(v), ca * np.sign(v); side = -(nx * .5 + ny * .8)
    ph = (t * n - np.abs(v) * 1.5) % 1; L = .50 + l + .13 * side + .07 * np.sin(ph * np.pi) - .05 * np.abs(v); cast(e, m, ARO, LEAF, by=2, dy=2); e.paint(m, L, R, CUT, line=None); inn = m & ~ring(m); vein = inn & ((np.abs(v) * wd < .55) & (u > -.05) | (np.abs(ph - .04) * ln / n < .42) & (np.abs(v) < w * .9)); up = side >= 0; lift(e, [(p, o) for o, p in zip(*np.nonzero(vein & up))], R, 1, inn, 1); lift(e, [(p, o) for o, p in zip(*np.nonzero(vein & ~up))], R, 2, inn, 1); w_ = ring(m) & (side < 0); e.c[w_] = rgb(R[0]); w_ = ring(m) & (side >= 0); e.c[w_] = rgb(R[1]); return m
def aroid():  # elephant ears: four leaves as large as a hat, a flower like a pale hood between them
    e = Easel(58, 54); f = 51; c = 29
    for P in ([(c, f), (c - 9, f - 18), (c - 12, f - 28)], [(c, f), (c + 9, f - 18), (c + 13, f - 26)], [(c, f), (c + 1, f - 22), (c + 1, f - 32)]): stalk(e, P, ARO, 2, 4)
    big(e, c + 1, f - 33, 15, 8, -82, -.10); big(e, c - 12, f - 28, 17, 9, 158, .0); big(e, c + 13, f - 26, 17, 9, 24, -.08)
    stalk(e, [(c + 1, f), (c + 3, f - 10), (c + 3, f - 16)], ARO, 2, 5); X, Y = e.grid(); H = ['8ca070', 'b4c488', 'd8e0a8', 'f0f4cc', 'fcfce8', 'ffffff', 'ffffff']; m = lf(e, c + 3, f - 13, 14, 4.2, -84, .04, H, None, None, .5, .62, .6, 0); rim(e, m, '34482c'); e.dots([(c + 2, f - 15 - k) for k in range(7)], GOLD[3]); e.dots([(c + 3, f - 15 - k) for k in range(7)], GOLD[2])
    for P in ([(c, f), (c - 6, f - 9), (c - 9, f - 12)], [(c, f), (c + 7, f - 8), (c + 11, f - 10)]): stalk(e, P, ARO, 2, 4)
    big(e, c - 9, f - 12, 14, 7.4, 150, .08); big(e, c + 11, f - 10, 13, 7, 26, .0); all_round(e, ARL, ARO, own_=('34482c',)); return e
PEN = ['10443c', '1a6848', '2c904c', '54b450', '8cd45c', 'c8f080', 'f4fcc8']
def penny():  # pennywort: round leaves like small umbrellas, each on its own thin stick, none at the same height
    e = Easel(46, 40); f = 37; c = 23; X, Y = e.grid()
    def coin(x, y, r, l, seed):
        u, v = (X - x) / r, (Y - y) / (r * .72); q = np.hypot(u, v); a = np.arctan2(v, u); m = q < 1 + .06 * np.cos(a * 7 + seed); cast(e, m, PEN, by=1, dy=2); ph = ((a / (2 * np.pi)) * 8 + seed) % 1; d = np.minimum(ph, 1 - ph) * 2 * np.pi / 8 * q * r; e.paint(m, .54 + l - .12 * (u * .5 + v * .85) - .10 * (q < .5) + .07 * (q > .78), PEN, CUT, line=None); inn = m & ~ring(m); lift(e, [(p, o) for o, p in zip(*np.nonzero(inn & (d < .5) & (q > .2) & (q < .86)))], PEN, 1, inn, 1); e.dots([(x - .5, y - .5)], PEN[6]); e.dots([(x + .5, y - .5), (x - .5, y + .5)], PEN[5]); w = ring(m); e.c[w & (v > -.2)] = rgb(PEN[0]); e.c[w & (v <= -.2)] = rgb(PEN[1])
    L_ = ((c - 9, f - 27, 6, -.08, 1), (c + 7, f - 29, 6.6, -.10, 2), (c + 16, f - 20, 5.6, -.12, 5), (c - 16, f - 18, 5.8, -.02, 3), (c - 1, f - 20, 7, .0, 4), (c + 9, f - 14, 6.4, -.02, 6), (c - 9, f - 10, 6.6, .06, 7), (c + 1, f - 6, 5, .06, 8), (c + 15, f - 6, 4.6, -.02, 9), (c - 17, f - 5, 4.2, .05, 2))
    for x, y, r_, l, k in L_: stalk(e, [(c + (x - c) * .35, f), (c + (x - c) * .7, (f + y) / 2), (x, y + 1)], ['5c2c38', '7c4440', '9c6c4c', 'b89858', 'd4c470', 'e8e090', 'ffffff'], 1, 3)
    for q in L_: coin(*q)
    all_round(e, LL, PEN, own_=(PEN[0],)); return e
NEST = ['1c4830', '2c6c34', '48943c', '78bc48', 'acdc5c', 'd8f488', 'fafcd0']; NEL = '0e2820'
def fern2():  # nest fern: whole leaves, long and shiny, all from one middle, each with a dark rib
    e = Easel(60, 50); f = 46; c = 30
    def strap(P, w, l):
        Q = np.array(curve(P, 110)); X, Y = e.grid(); D2 = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D2.argmin(-1); D = D2.min(-1); t = k / 109; T = np.gradient(Q, axis=0); T /= np.hypot(*T.T)[:, None] + 1e-9; sd = ((X - Q[k, 0]) * T[k, 1] - (Y - Q[k, 1]) * T[k, 0]) * np.where(T[k, 0] >= -.12, -1, 1); wd = w * np.interp(t, [0, .2, .55, .85, 1], [.35, .7, 1, .72, .2]) * (1 + .09 * np.sin(t * 26)); m = D < wd; cast(e, m, NEST, by=2, dy=2)
        e.paint(m, .46 + l + .13 * np.clip(sd, -1.6, 1.6) + .07 * np.sin(t * 26 + np.sign(sd)) + .14 * (t - .5), NEST, CUT, line=None); rib = [tuple(q) for q in Q[2:-22]]; e.dots(rib, NEST[1]); e.dots(rib[:46], '4c3420'); e.dots([(a - 1, b - 1) for a, b in Q[44:66]], NEST[5]); w_ = ring(m) & (sd < 0); e.c[w_] = rgb(NEST[0])
    for P, w, l in (([(c, f), (c - 6, f - 26), (c - 12, f - 38)], 3.4, -.10), ([(c, f), (c + 7, f - 26), (c + 14, f - 36)], 3.4, -.18), ([(c, f), (c + 1, f - 28), (c + 2, f - 42)], 3.4, -.12), ([(c, f), (c - 16, f - 22), (c - 27, f - 24)], 3.7, -.0), ([(c, f), (c + 17, f - 22), (c + 28, f - 22)], 3.7, -.08), ([(c, f), (c - 9, f - 17), (c - 19, f - 30)], 3.5, .0), ([(c, f), (c + 9, f - 17), (c + 20, f - 29)], 3.5, -.08),
                    ([(c, f - 1), (c - 4, f - 17), (c - 6, f - 29)], 3.2, .06), ([(c, f - 1), (c + 5, f - 16), (c + 9, f - 26)], 3.2, .0), ([(c, f - 1), (c - 15, f - 12), (c - 26, f - 8)], 3.5, .07), ([(c, f - 1), (c + 15, f - 12), (c + 27, f - 7)], 3.5, -.02), ([(c, f - 1), (c - 8, f - 9), (c - 14, f - 16)], 3, .10), ([(c, f - 1), (c + 8, f - 8), (c + 14, f - 14)], 3, .04), ([(c, f - 1), (c - 7, f - 4), (c - 15, f + 1)], 2.8, .08), ([(c, f - 1), (c + 7, f - 4), (c + 14, f + 1)], 2.8, .02)): strap(P, w, l)
    all_round(e, NEL, NEST, own_=(NEST[0],)); return e
import wild
def spiral():  # young ferns that come up together, still rolled like snail shells, and one that has begun to open
    e = Easel(46, 44); f = 40; c = 23; R, l = wild.LIME, wild.LML; HUSK = ['3c2420', '5c3c2c', '84603c', 'ac8850']
    wild.frond(e, [(c, f), (c - 9, f - 18), (c - 15, f - 23), (c - 20, f - 19)], 3.8, R, l, 9, -.16); wild.frond(e, [(c + 1, f), (c + 11, f - 14), (c + 17, f - 16), (c + 21, f - 9)], 3.8, R, l, 9, -.2)
    wild.coil(e, c - 4, f - 2, 26, -3, R, l); wild.coil(e, c + 3, f - 2, 31, 2, R, l); wild.coil(e, c + 9, f - 2, 19, 4, R, l, 1); wild.coil(e, c - 9, f - 2, 14, -4, R, l, 1)
    for P in ([(c - 1, f), (c - 9, f - 8), (c - 14, f - 7), (c - 18, f)], [(c + 1, f), (c + 9, f - 8), (c + 14, f - 7), (c + 18, f + 1)]): wild.frond(e, P, 3.4, R, l, 7, .0)
    for x in range(c - 9, c + 11, 2): e.dots([(x, f - 1 - (x * 7 % 3)), (x, f - (x * 7 % 3))], HUSK[2 + x % 2]); e.dots([(x + 1, f), (x + 1, f - 1 - (x * 5 % 2))], HUSK[x % 2])
    return e
ALL = (daisy, violet, sunny, dande, clover, cloverw, cloverp, candy, coral, lilac, marig, rosy, tulipp, tulipy, thistle, palmlet, aroid, penny, fern2, spiral)
if __name__ == '__main__': import sys; sheet([i().image() for i in ALL], sys.argv[1], 7)
