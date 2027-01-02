# What grows in still water. Seen from above and a little from the front, so a leaf on the water is an oval
from green import *
PAD = ['0e3a3c', '165442', '26784a', '429c4c', '70c058', 'a8dc70', 'dcf4a0']; PL = '0a2634'
OLD = ['3c3a24', '5c5a2c', '8c8434', 'b8ac44', 'dccc60', 'f0e48c', 'fcf8c4']; OPL = '241e1c'  # a leaf that turns yellow
RED = ['3c1c34', '5c2c3c', '7c4444', '9c6c4c', 'bc9858', 'd8c478', 'f0e8a8']  # a young one, still dark red
PINK = ['6c1c50', 'a43470', 'd85c94', 'f48cb0', 'fcb8c8', 'fedce0', 'fffaf4']; PKL = '3c0c38'
SNOW = ['8078a8', 'a8a4cc', 'cccce4', 'e8ecf6', 'f8faff', 'ffffff', 'ffffff']; SNL = '34305c'
SUNY = ['8c3c1c', 'cc7020', 'f4a42c', 'fcd04c', 'fff088', 'fffcd0', 'ffffff']; SNY = '4c1c18'
def leaf(e, cx, cy, rx, ry, cut, R=PAD, line=PL, l=0., n=11, seed=0, gap=.17, bite=None, lip=None):
    """one floating leaf. cut: where its notch looks (degrees), n: how many veins, bite: (angle, size) what a snail has eaten, lip: (angle, half width) where the rim stands up"""
    X, Y = e.grid(); u, v = (X - cx) / rx, (Y - cy) / ry; q = np.hypot(u, v); a = np.arctan2(v, u); c = np.radians(cut); w = lambda d: np.abs((d + np.pi) % (2 * np.pi) - np.pi); ed = 1 + .035 * np.sin(3 * a + seed) + .03 * np.sin(5 * a + seed * 2.3) - .05 * np.cos(n * (a - c)) * .5
    nt = w(a - c); ed = ed - .16 * np.clip(1 - nt / .5, 0, 1) ** 2; m = (q < ed) & ~((nt * q < gap * (.30 + .5 * q)) & (q > .12))
    if bite: b = np.radians(bite[0]); m &= np.hypot((X - cx) / rx - np.cos(b), (Y - cy) / ry - np.sin(b)) > bite[1]
    ph = ((a - c) / (2 * np.pi) * n) % 1; d = np.minimum(ph, 1 - ph) * 2 * np.pi / n * q * rx; fork = (q > .56) & (np.abs(d - (q - .56) * rx * .42) < .50); sky = -(u * .55 + v * .85)
    L = .50 + l + .07 * sky + .10 * (ph - .5) * np.sign(np.cos(a + .9)) - .07 * (q > .34) * (ph > .30) * (ph < .78) ; L = np.where((q > ed - .17) & (sky > .1), L + .17, L); L = np.where((q > ed - .20) & (sky < -.25), L - .13, L)
    cast(e, m, PAD, OLD, by=2, dx=1, dy=2); e.paint(m, L, R, CUT, line=None); inn = m & ~ring(m); lift(e, [(p, o) for o, p in zip(*np.nonzero(inn & ((d < .52) & (q > .1) | fork)))], R, 1, inn, 1); lift(e, [(p, o) for o, p in zip(*np.nonzero(inn & (q < .17)))], R, 2, inn, 1)
    low = ring(m) & (sky < .30); e.c[low] = rgb(line); up = ring(m) & ~low; e.c[up] = rgb(R[1]); near = ring(m) & (nt * q < gap * 1.5) & (q < .80); e.c[near] = rgb(R[0])
    if lip: b = w(a - np.radians(lip[0])); k = m & (b < lip[1]) & (q > .80); e.paint(k, .80 + .12 * sky + .10 * (q > .9), R, CUT, line=None); e.c[k & ring(m)] = rgb(line)
    return m
def drops(e, *P):  # water that stays on a leaf: a light dot and its shade
    for x, y in P: e.dots([(x, y)], 'f4ffff'); e.dots([(x + 1, y + 1)], '1c5c50')
def pads0():  # a big one and a small one that touch
    e = Easel(46, 28); leaf(e, 36.5, 18.5, 7.4, 5.2, 215, l=.07, n=9, seed=2); leaf(e, 17.5, 13.5, 14, 9.4, 28, n=13, seed=1, lip=(205, .42)); drops(e, (11, 11), (20, 17), (38, 17)); return e
def pads1():  # three, one of them old and yellow with a hole at its rim
    e = Easel(52, 34); leaf(e, 38, 9.5, 9.4, 6.4, 120, l=-.03, n=10, seed=4); leaf(e, 13, 12, 11, 7.6, -20, OLD, OPL, -.02, 11, 3, bite=(150, .30)); leaf(e, 30, 23, 12.2, 8.2, 160, l=.03, n=12, seed=6, lip=(20, .5)); drops(e, (26, 21), (35, 26), (41, 8)); return e
def pads2():  # one alone, its young leaf still red beside it
    e = Easel(38, 26); leaf(e, 30.5, 7.5, 5.4, 3.8, 90, RED, PL, .04, 7, 1); leaf(e, 16, 15, 13, 8.8, 240, l=.01, n=12, seed=8, bite=(60, .22)); drops(e, (12, 15), (22, 17)); return e
BLUE_ = ['2c2c78', '4850a8', '6c84d4', '98b4f0', 'c4dcfc', 'e8f6ff', 'ffffff']; BLL_ = '181848'
def pet(e, x, y, ln, wd, a, R, line, l=0., cup=.1, bend=0.):  # one petal: broad in the middle, a pointed end, its edge catches the light
    return lf(e, x, y, ln, wd, a, l, R, line, None, bend, .74, .62, 0, over=True, others=(PAD, OLD), cup=cup)
def rim(e, M, line): e.c[grow1(M) & ~M] = rgb(line); e.a |= grow1(M)  # the dark line runs only round the whole flower, outside its petals
def grow1(m): o = m.copy(); o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]; return o
def bloom(e, x, y, z, R, line, rings, heart=1, mid=None, inner=1):
    """an open water lily. rings: from the outside in, each a list of (angle, length, width, light). What is behind is laid first, what looks at us last"""
    M = np.zeros((e.h, e.w), bool)
    for k, r in enumerate(rings):
        for a, ln, wd, l in sorted(r, key=lambda q: np.sin(np.radians(q[0]))): M |= pet(e, x, y - k * 1.3 * z, ln * z, wd * z, a, R, R[inner], l)
    rim(e, M, line)
    if heart:
        y -= len(rings) * 1.3 * z - .5; X, Y = e.grid(); m = (((X - x) / (3.4 * z)) ** 2 + ((Y - y) / (2.3 * z)) ** 2) < 1; e.paint(m, .74 - .10 * (X - x) / z / 2 - .12 * (Y - y) / z, SUNY, CUT, line=None); e.c[ring(m) & (Y > y)] = rgb(mid or 'd88428'); e.dots([(x - 1, y - 1)], SUNY[5])
def bud(e, x, foot, h, w, R, line, lean=0., green=1):  # a flower still shut, on its stalk
    twig(e, [(x - lean * 2, foot), (x - lean, foot - h * .5), (x, foot - h)], 1, (PL, PAD[2], PAD[4]), 40); y = foot - h + 2
    for d, k in ((-16, -.06), (16, -.16), (0, .06)): pet(e, x, y, w * 2.3, w * .86, -90 + d + lean * 5, R, line, k)
    if green:
        for d in (-34, 32): pet(e, x, y + .8, w * 1.35, w * .5, -90 + d + lean * 5, PAD, PL, .04)
def lotus0():  # white and wide open, in the middle of its leaf
    e = Easel(48, 38); leaf(e, 36.5, 29, 7.6, 5.2, 300, l=.02, n=9, seed=3); leaf(e, 18, 26, 15.4, 9.8, 155, l=-.05, n=13, seed=5, lip=(25, .4)); R, l = SNOW, SNL
    bloom(e, 19.5, 25, 1, R, l, [[(-90, 13, 4, -.06), (-122, 13, 3.9, .0), (-58, 13, 3.9, -.14), (-152, 13, 3.7, .04), (-28, 13, 3.7, -.16), (-180, 12.4, 3.2, .0), (0, 12.4, 3.2, -.2), (34, 9.4, 3.9, -.10), (146, 9.4, 3.9, .08)],
                                 [(-106, 9, 3.6, .10), (-74, 9, 3.6, .0), (-142, 8.4, 3.3, .14), (-38, 8.4, 3.3, -.06), (168, 7.4, 3, .14), (12, 7.4, 3, -.06), (66, 5.6, 3.5, .0), (114, 5.6, 3.5, .14)]], inner=0); return e
def lotus1():  # pink: a tall one half open and a bud that waits
    e = Easel(48, 46); leaf(e, 12, 36, 10.6, 7.2, 200, l=-.04, n=11, seed=2); leaf(e, 31, 37, 13, 8, -60, n=12, seed=7); bud(e, 11.5, 36, 15, 4.4, PINK, PKL, -.8); R, l = PINK, PKL; x = 31; M = np.zeros((e.h, e.w), bool)
    twig(e, [(x, 37), (x + .4, 32), (x, 26)], 2, (PL, PAD[2], PAD[4]), 40)
    for a, ln, wd, k in ((-168, 11, 3.2, -.06), (-12, 11, 3.2, -.20), (-142, 13, 3.6, -.10), (-38, 13, 3.6, -.22), (-118, 14, 3.8, -.16), (-62, 14, 3.8, -.24), (-90, 14.6, 4, -.22)): M |= pet(e, x, 27, ln, wd, a, R, R[0], k)
    X, Y = e.grid(); m = (((X - x) / 4.2) ** 2 + ((Y - 19.5) / 2.4) ** 2) < 1; e.paint(m, .78 - .08 * (X - x) / 2 - .1 * (Y - 19.5), SUNY, CUT, line=None); e.dots([(x - 3, 18), (x - 1, 17), (x + 1, 17), (x + 3, 18)], SUNY[4]); M |= m
    for a, ln, wd, k in ((-150, 10.2, 3.3, .10), (-30, 10.2, 3.3, -.10), (-122, 9.2, 3.9, .12), (-58, 9.2, 3.9, -.04), (-90, 8.2, 4.4, .08), (168, 9.6, 2.8, .06), (12, 9.6, 2.8, -.08)): M |= pet(e, x, 28.5, ln, wd, a, R, R[1], k, cup=.16)
    rim(e, M, l); return e
def lotus2():  # small blue stars, they open in the evening
    e = Easel(50, 38); leaf(e, 37, 15, 9.6, 6.4, 80, l=-.03, n=10, seed=9); leaf(e, 15, 26, 13, 8.4, 30, n=12, seed=4, lip=(210, .4)); leaf(e, 37.5, 30, 7.4, 5, 180, OLD, OPL, -.04, 8, 2); R, l = BLUE_, BLL_
    star = lambda x, y, z, t: bloom(e, x, y, z, R, l, [[(-90 + t + 36 * k, (8.4 if k % 2 else 9.2) - 2.2 * max(0, np.sin(np.radians(-90 + t + 36 * k))), 2.5, .08 - .16 * (np.cos(np.radians(-90 + t + 36 * k)) > .2)) for k in range(10)]])
    star(15, 23, 1.04, 0); star(37.5, 13, .84, 14); bud(e, 27, 27, 9, 3, R, l, .6); return e
REED = ['14382c', '28583a', '4a8040', '78a848', 'a8cc60', 'd4e88c', 'f4f8c8']; RL = '0c2426'
DRY = ['4c3424', '7c5834', 'ac8448', 'd4b064', 'ecd48c', 'f8ecb8', 'fffadc']; DL = '2c1c1c'
COB = ['32141c', '54242a', '7c3c30', 'a4583c', 'c87c50', 'e8a878', 'f8d0a8']; CBL = '200c16'
def blade(e, P, w, R=REED, line=None, l=0.):  # a long narrow leaf with a fold along its middle: one half in the light, the other not. No line of its own, see all_round
    Q = np.array(curve(P, 110)); X, Y = e.grid(); D = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D.argmin(-1); t = k / 109; wd = np.interp(t, [0, .25, .7, .9, 1], [w * .7, w, w * .85, w * .5, .45]); m = D.min(-1) < wd; T = np.gradient(Q, axis=0); T /= np.hypot(*T.T)[:, None] + 1e-9
    side = ((X - Q[k, 0]) * T[k, 1] - (Y - Q[k, 1]) * T[k, 0]) * np.where(T[k, 0] >= -.15, -1, 1) * np.where(T[k, 1] > .3, -1, 1)  # >0: the half that looks at the sky
    cast(e, m, R, by=1, dx=1, dy=1); e.paint(m, .50 + l + .15 * np.clip(side, -1, 1) + .26 * (t - .35), R, CUT, line=None)
def stalk(e, Q, R=REED, a=2, b=4, n=90):
    q = [(x, y) for x, y in (curve(Q, n) if len(Q) < 9 else Q)]; e.dots([(x + 1, y) for x, y in q], R[a]); e.dots(q, R[b])
def all_round(e, line=RL, *ramps, own_=()):  # the one dark line, round the whole clump, not under its foot; towards the foot it gets dark
    X, Y = e.grid(); own = np.zeros_like(e.a)
    for c in (CBL, SNL, IRL, *own_): own |= e.a & (np.abs(e.c.astype(int) - np.array(rgb(c))).sum(-1) < 3)
    ys = np.nonzero(e.a.any(1))[0].max(); 
    for R in ramps or (REED,): shade(e, e.a & (Y > ys - 7 + 2 * np.sin(X * 1.7)), R, 1); shade(e, e.a & (Y > ys - 2), R, 1)
    k = grow1(e.a & ~own) & ~e.a & (Y < ys + 1); e.c[k] = rgb(line); e.a |= k
def cat(e, P, h, w=2.3, spike=6, l=0.):  # a stalk, the brown head on it, and the thin tip above
    stalk(e, P); x, y = P[-1]; X, Y = e.grid(); t = (y - Y) / h; c = x + .5; m = (t > 0) & (t < 1) & (np.abs(X - c) < w * np.clip(np.sin(np.pi * np.clip(t, .001, .999)) * 3.2, 0, 1) ** .6); cast(e, m, REED, by=1); q = (X - c) / w
    e.dots([(x, y - h - k) for k in np.arange(0, spike + 1)], DRY[2]); e.dots([(x, y - h - k) for k in np.arange(spike * .5, spike + 1)], DRY[4]); e.paint(m, .60 + l - .30 * q - .12 * (t < .14) + .05 * np.sin(Y * 1.9 + x), COB, CUT, line=None); rim(e, m, CBL); e.dots([(x - 1, y - h * k) for k in np.arange(.45, .80, .5 / h)], COB[5])
def water(e, x, y, w):  # where stalks come out of the water or the mud: a few short new blades
    for k in range(5): d = (k - 2) / 2 * w; blade(e, [(x + d, y), (x + d * 1.25, y - 4), (x + d * 1.7, y - 8 - (k * 7 % 4))], 1.3, l=.05 - .04 * k)
def reed0():  # a full clump with three heads
    e = Easel(50, 72); f = 68
    for P, w, l in (([(23, f), (15, f - 34), (6, f - 52)], 1.9, -.14), ([(26, f), (33, f - 36), (44, f - 50)], 1.9, -.20), ([(25, f), (27, f - 40), (31, f - 61)], 1.8, -.16)): blade(e, P, w, l=l)
    cat(e, [(22, f), (19, f - 28), (16.5, f - 42)], 12, 2.4, 6); cat(e, [(27, f), (31, f - 24), (35.5, f - 36)], 11, 2.2, 5, -.06)
    for P, w, l in (([(22, f), (12, f - 26), (2.5, f - 31), (2, f - 24)], 1.9, .02), ([(24, f), (22, f - 30), (21, f - 50)], 1.9, .04), ([(28, f), (37, f - 22), (46, f - 29), (48, f - 22)], 1.8, -.06)): blade(e, P, w, l=l)
    cat(e, [(25, f), (25.5, f - 30), (26, f - 49)], 12.5, 2.5, 6, .03)
    for P, w, l in (([(21, f), (14, f - 14), (7, f - 20)], 1.8, .08), ([(29, f), (34, f - 13), (41, f - 16)], 1.7, -.02), ([(26, f), (28, f - 18), (30, f - 32)], 1.8, .08), ([(23, f), (19, f - 16), (16, f - 27)], 1.7, .12)): blade(e, P, w, l=l)
    water(e, 25, f + 1, 5); all_round(e); return e
def reed1():  # two thin ones at the edge, one blade broken and dry
    e = Easel(36, 66); f = 62
    blade(e, [(17, f), (22, f - 30), (29, f - 46)], 1.7, l=-.16); blade(e, [(16, f), (10, f - 32), (9, f - 53)], 1.8, l=-.08); cat(e, [(18, f), (20, f - 26), (22, f - 44)], 11.5, 2.3, 6)
    blade(e, [(17, f), (13, f - 22), (7.5, f - 35)], 1.7, l=.04); cat(e, [(16, f), (15, f - 18), (13.5, f - 29)], 9, 2.1, 4, .02); blade(e, [(19, f), (27, f - 20), (32, f - 25)], 1.6, l=-.04)
    blade(e, [(15, f), (8, f - 17), (6, f - 22)], 1.6, DRY, l=.0); blade(e, [(6, f - 22), (4, f - 17), (3, f - 11)], 1.4, DRY, l=-.08); blade(e, [(18, f), (20, f - 13), (24, f - 19)], 1.6, l=.10); water(e, 17, f + 1, 3.6); all_round(e); return e
def reed2():  # rush: round thin stalks, a small brown tuft sits at the side of each
    e = Easel(44, 54); f = 50
    for k, (x, y, b) in enumerate(((3, 21, 0), (39, 19, 1), (11, 9, 1), (31, 8, 0), (22, 4, 1), (7, 30, 0), (36, 30, 1), (16, 15, 1), (27, 17, 0))):
        P = [(21.5 + (x - 21) * .14, f), (21.5 + (x - 21) * .5, f - (f - y) * .6), (x, y)]; q = curve(P, 90); stalk(e, q, REED, 2 if x < 24 else 1, 5 if x < 24 else 4)
        if b: a, c = q[74]; d = -1 if x < 22 else 1; e.dots([(a + d * i, c + j) for i in (0, 1, 2, 3) for j in (-2, -1, 0, 1, 2) if i + abs(j) < 5], CBL); e.dots([(a + d * i, c + j) for i, j in ((1, -1), (1, 0), (2, 0), (1, 1), (2, 1))], COB[3]); e.dots([(a + d, c - 1), (a + d * 2, c)], DRY[4])
    water(e, 21.5, f + 1, 4.4); all_round(e); return e
ARROW = ['10403c', '1c6048', '30864c', '54ac4c', '88d060', 'bcec88', 'ecfcc0']
def arrow(e, x, y, z, a, l):  # a leaf like an arrow head: a long point in front, two behind
    for d, ln, w in ((152, 8.4, 2.3), (-152, 8.4, 2.3)): lf(e, x, y, ln * z, w * z * 1.15, a + d, l - .06 * (d * np.cos(np.radians(a)) > 0), ARROW, None, None, .1, .55, .7, 1)
    lf(e, x - np.cos(np.radians(a)) * 2 * z, y - np.sin(np.radians(a)) * 2 * z, 15 * z, 5 * z, a, l, ARROW, None, None, .12, .50, .72, 1, puff=.06)
def wfern0():  # arrowhead, with its small white flowers of three petals
    e = Easel(52, 50); f = 46
    for P, z, a, l in (([(25, f), (16, f - 14), (11, f - 24)], .92, -128, -.06), ([(28, f), (36, f - 13), (40, f - 23)], .92, -48, -.14), ([(27, f), (29, f - 18), (31, f - 28)], .9, -76, -.08)): stalk(e, P, ARROW, 1, 3); arrow(e, *P[-1], z, a, l)
    stalk(e, [(26, f), (22, f - 20), (20, f - 39)], ARROW)
    for x, y in ((20, f - 39), (17, f - 32), (23.5, f - 30)):
        for d in (-90, 30, 150): lf(e, x, y, 4.6, 2.3, d, .1 - .1 * (d == 30), SNOW, SNL, None, 0, .8, .5, 0)
        e.dots([(x - 1, y - 1), (x, y - 1), (x - 1, y), (x, y)], SUNY[3]); e.dots([(x, y)], SUNY[1])
    for P, z, a, l in (([(24, f), (14, f - 8), (10, f - 11)], .86, -158, .05), ([(29, f), (38, f - 7), (42, f - 9)], .84, -18, -.03), ([(26, f), (26, f - 9), (27, f - 14)], .8, -84, .10)): stalk(e, P, ARROW, 1, 3); arrow(e, *P[-1], z, a, l)
    all_round(e, RL, ARROW); return e
IRIS = ['3c1c68', '5c309c', '8450c8', 'ac7ce4', 'd0acf4', 'ecd8fc', 'fff8ff']; IRL = '220e40'
def iris(e, x, y, z, l=0.):  # three petals stand, three hang, a yellow tongue on each that hangs
    for d, ln, w in ((-112, 8, 2.5), (-68, 8, 2.5), (-90, 8.6, 2.7)): pet(e, x, y, ln * z, w * z, d, IRIS, IRL, l - .08 - .1 * (d == -68))
    for d, ln, w in ((168, 8, 2.9), (12, 8, 2.9), (100, 7.4, 3.3)): pet(e, x, y - .5, ln * z, w * z, d, IRIS, IRL, l + .10 - .14 * (d == 12), bend=.6 if d != 100 else 0); c, s_ = np.cos(np.radians(d)), np.sin(np.radians(d)); e.dots([(x + c * k * z, y - .5 + s_ * k * z) for k in (1.5, 2.5, 3.5)], SUNY[3]); e.dots([(x + c * 4.5 * z, y - .5 + s_ * 4.5 * z)], SUNY[1])
def wfern1():  # water iris: leaves like swords in a fan, two flowers and a bud
    e = Easel(46, 56); f = 52
    for P, w, l in (([(20, f), (13, f - 22), (7, f - 36)], 2.3, -.08), ([(26, f), (33, f - 22), (40, f - 33)], 2.3, -.18), ([(24, f), (28, f - 24), (32, f - 41)], 2.3, -.12)): blade(e, P, w, ARROW, l=l)
    stalk(e, [(22, f), (19, f - 20), (17, f - 35)], ARROW); stalk(e, [(25, f), (28, f - 16), (31, f - 26)], ARROW); iris(e, 17, f - 37, 1); iris(e, 31.5, f - 27, .9, -.05);
    for P, w, l in (([(19, f), (10, f - 14), (3, f - 21)], 2.2, .04), ([(28, f), (36, f - 12), (43, f - 15)], 2.1, -.06), ([(22, f), (19, f - 15), (16, f - 24)], 2.3, .10), ([(25, f), (27, f - 11), (31, f - 17)], 2.1, .06)): blade(e, P, w, ARROW, l=l)
    water(e, 23, f + 1, 4); all_round(e, RL, ARROW, REED); return e
if __name__ == '__main__': import sys; sheet([i.image() for i in (pads0(), pads1(), pads2(), lotus0(), lotus1(), lotus2(), reed0(), reed1(), reed2(), wfern0(), wfern1())], sys.argv[1], 7)
