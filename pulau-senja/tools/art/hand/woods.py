# The trees of the woods. Six kinds stand in the jungle, and no two grow the same way. Each has its year: young leaves, full leaves, autumn, bare wood with snow
from tree import *
from tree import _leaf
PALEB = ['2c2434', '4a3e4a', '70645e', '988c78', 'bcb094', 'dcd2b0', 'f8f0d4']; REDB = ['30141c', '541f22', '82382a', 'ac5836', 'cc7c48', 'e8a868', 'f8d8a0']; DARKB = ['1e1420', '34202a', '523632', '74503e', '967050', 'b8946a', 'dcc094']
JUNG = ['0c2a34', '12453e', '1c6844', '349048', '66b84a', 'a8dc5c', 'e4f490']; FIGG = ['0a2432', '103c3c', '185a42', '2a8048', '54a850', '94d060', 'd8f090']; LIME_ = ['1c3c2c', '2c6434', '4c9038', '80bc40', 'b4dc54', 'e0f480', 'fcffc8']; SEAG = ['0c2838', '144450', '22685c', '3c9068', '6cb878', 'a4dc8c', 'dcf8b4']; BREAD = ['10302c', '185038', '247c40', '4aa848', '84d050', 'c0ec6c', 'f0fca8']
REDT = ['380c20', '64141f', '9c2420', 'd04428', 'f07438', 'fcac5c', 'ffe0a0']; PLUMT = ['2c1028', '4c1834', '7c2840', 'b04448', 'd87850', 'f4b070', 'ffe4b0']
def begin(w, h): e = Easel(w, h); return e, w / 2, h - 9
def boughs(e, limbs, pads, R, seed=1, n=2, w=2.6, tw=13):  # winter: from the nearest arm a bough into every place where leaves were, and twigs on it. Draw it before the arms
    g = np.random.default_rng(seed); M = np.zeros_like(e.a); Q = np.concatenate([np.array(curve(P, 40)) for P in limbs])
    def twig(x, y, a, ln, w, d):
        nonlocal M
        P = [(x, y)]; b = a
        for _ in range(3): b += (g.random() - .5) * 30; P.append((P[-1][0] + np.cos(np.radians(b)) * ln / 3, P[-1][1] + np.sin(np.radians(b)) * ln / 3))
        P = [q for q in P if 4 < q[0] < e.w - 5 and q[1] > 5]
        if len(P) < 2: return
        M |= stick(e, P, w, -.06 - .08 * (x > e.w / 2), R=R, ends=(0, 0))
        if d and len(P) == 4: [twig(*P[j], b + s_ * (20 + 18 * g.random()), ln * (.6 + .16 * g.random()), max(w * .7, .7), d - 1) for j, s_ in ((3, 1), (3, -1), (2, 1 if g.random() < .5 else -1))]
    L = []
    for x, y, rx, ry, *_ in pads:
        for k in range(n):
            tx, ty = x + rx * ((k + .5) / n * 2 - 1) * .8, y - ry * (.2 + .5 * g.random()); c = Q[Q[:, 1] > ty + 8]; c = c if len(c) else Q; o = c[np.argmin(np.hypot(c[:, 0] - tx, (c[:, 1] - ty) * .8))]; m = ((o[0] * .45 + tx * .55), (o[1] * .6 + ty * .4)); L.append([tuple(o), m, (tx, ty)])
    for P in L:
        q = curve(P, 30)
        for i, s_ in ((14, 1), (21, -1), (29, .01)): (x0, y0), (x1, y1) = q[i - 3], q[i]; twig(x1, y1, np.degrees(np.arctan2(y1 - y0, x1 - x0)) + s_ * (34 + 14 * g.random()), tw * (.8 + .4 * g.random()), 1.4, 1)
    for P in L: M |= arm_(e, P, w, 1.2, -.02 - .10 * (P[0][0] > e.w / 2), R=R, sd=int(P[-1][0]))
    return M
def leafage(e, pads, R, l=0., sd=40, mix=None, **k):  # R: one ramp, or one for every pad. mix: {number of a pad: second ramp}
    for i, (x, y, rx, ry, q) in enumerate(pads): pad(e, x, y, rx, ry, R[i % len(R)] if isinstance(R, tuple) else R, l + q, sd + i, (mix or {}).get(i), **k)
def fins(e, c, f, L, R, l=0.):  # roots like boards: high at the trunk, they run out into the ground
    X, Y = e.grid(); M = np.zeros_like(e.a)
    for d, h, w, k in L: u = (X - c) / d; top = f - h * np.clip(1 - u, 0, 1) ** 2.2; m = (u > 0) & (u < 1) & (Y > top) & (Y < f + 1 + k * u); e.paint(m, .56 + l + (.06 if d < 0 else -.20) - .22 * (Y - top) / 14 + .12 * ((Y - top) < 1.6) + .14 * (val(e.w, e.h, 2.4, int(h + k + 9)) - .5), R, CUT, line=None); M |= m
    return M
def edge_(e, B, line): k = grow1(B) & ~B & ~e.a; e.c[k] = rgb(line); e.a |= k
def done(e, c, f, B, at, line, R, own, foot=12, grass=((-10, 4), (11, 4))):
    if at == 3: snowed(e, B, 0, 0); all_round(e, BL, BARK, own_=(own,)); bed(e, c, f + 2, foot * 1.5); return e
    tufts(e, [(c + a, f + 4, n) for a, n in grass], R=MOSS if at != 2 else ['4c3c1c', '7c5c24', 'a8842c', 'd0ac3c', 'ecd060', 'fcf094', 'ffffd0']); all_round(e, line, R if not isinstance(R, tuple) else R[0], own_=(own, GL)); return e
def crownshade(e, B, pads, R):
    X, Y = e.grid(); n = val(e.w, e.h, 5, 12)
    for x, y, rx, ry, *_ in pads: shade(e, B & (((X - x) / rx) ** 2 + ((Y - y - 7) / (ry + 3)) ** 2 < 1 + .5 * (n - .5)), R, 1)
def kapok(at=1):  # the one that looks over all the others: a straight pale trunk with roots like boards, and its leaves in flat floors
    e, c, f = begin(156, 200); R = PALEB; pads = ((40, 50, 31, 14, -.10), (116, 50, 31, 14, -.20), (78, 40, 40, 17, -.06), (78, 24, 32, 14, .06), (36, 64, 27, 12, .05), (121, 65, 26, 11, -.08), (78, 58, 30, 12, .0), (112, 98, 19, 9, -.10), (45, 107, 17, 8, .04)); T = [(c, f + 2), (c - 1, 140), (c + 1, 90), (c, 44)]; A = (([(c, 92), (c - 18, 76), (c - 40, 62)], 4, 1.6, .03), ([(c, 86), (c + 20, 72), (c + 42, 60)], 4, 1.6, -.1), ([(c, 128), (c - 16, 118), (c - 30, 110)], 3.2, 1.6, .03), ([(c, 118), (c + 18, 108), (c + 34, 100)], 3.2, 1.6, -.1))
    B = boughs(e, [T[1:]] + [a[0] for a in A], pads, R, 3) if at == 3 else np.zeros_like(e.a); Y = e.grid()[1]
    for P, a, b, l in A: B |= arm_(e, P, a, b, l, R=R, sd=int(P[-1][0]))
    B |= fins(e, c, f, ((-31, 46, 0, 3), (32, 42, 0, 2)), R); B |= arm_(e, T, 9, ((0, .1, .3, .7, 1), (12, 9.5, 8, 5.6, 2)), .0, R=R, sd=5, to=Y < f + 1); B |= fins(e, c - 2, f, ((-15, 34, 0, 6), (17, 30, 0, 6)), R, .03); edge_(e, B, BL)
    if at == 3: return done(e, c, f, B, at, RTL, R, BL, 20)
    crownshade(e, B, pads[-4:], R); R_ = {0: YOUNG, 1: JUNG, 2: (GOLDT, GOLDT, RUSTT, GOLDT, OLIVE, GOLDT, GOLDT, OLIVE, GOLDT)}[at]; leafage(e, pads, R_, .02, ln=7, wd=1.7, step=4); return done(e, c, f, B, at, RTL if at != 2 else GTL, R_, BL, grass=((-24, 4), (4, 4), (25, 3)))
def fig(at=1):  # the strangler: it began as a seed high up in another tree. That tree is long gone; what is left is a basket of roots that stands on its own, and more that hang down and have not arrived yet
    e, c, f = begin(168, 196); R = BARK; X, Y = e.grid(); pads = ((50, 46, 34, 21, -.16), (120, 46, 34, 21, -.24), (84, 34, 40, 22, -.04), (30, 70, 26, 16, -.04), (135, 70, 26, 16, -.16), (60, 62, 34, 19, .02), (108, 64, 34, 19, -.08), (84, 54, 30, 18, .04), (46, 86, 24, 11, .0), (122, 87, 24, 11, -.12), (84, 80, 26, 12, -.05))
    A = (([(c - 6, 128), (c - 18, 104), (c - 42, 84), (c - 56, 74)], 6.5, 2, .04), ([(c + 6, 128), (c + 20, 102), (c + 42, 84), (c + 54, 74)], 6.5, 2, -.12), ([(c - 3, 126), (c - 8, 90), (c - 14, 54)], 6, 2, .02), ([(c + 3, 126), (c + 12, 90), (c + 20, 56)], 6, 2, -.08))
    B = boughs(e, [a[0] for a in A], pads, R, 5) if at == 3 else np.zeros_like(e.a)
    H = ((34, 84, 150, -1), (47, 90, f + 1, 2), (118, 92, 142, 1), (130, 86, f, -2), (110, 94, 164, 1))  # the roots that hang: where, from, to, how crooked
    for x, a, b, k in H: q = [(x + k * np.sin(t * 5), a + (b - a) * t) for t in np.linspace(0, 1, 6)]; B |= arm_(e, q, 1.3, 1.7 if b >= f else .8, .06 - .14 * (x > c), R=R, sd=int(x))
    for x, a, b, k in H: x = x + k * np.sin(5); e.dots([(x, b + 1), (x - 1, b + 2), (x + 1, b + 3)] if b < f - 2 else [(x - 2, b), (x + 2, b), (x - 3, b + 1), (x + 3, b + 1), (x - 4, b + 2), (x + 1, b + 1)], R[3])
    for P, a, b, l in A: B |= arm_(e, P, a, b, l, R=R, sd=int(P[-1][0]))
    core = (np.abs(X - c) < 15 + .012 * (Y - 150) ** 2 * (Y > 150)) & (Y > 118) & (Y < f - 2); e.paint(core, .10 + 0 * X, R, CUT, line=None); B |= core  # dark inside: the tree that was there is gone
    S_ = (([(c - 9, 112), (c - 17, 140), (c - 13, 165), (c - 27, f + 2)], 5.5, .08), ([(c + 9, 112), (c + 16, 138), (c + 15, 166), (c + 29, f + 1)], 5.5, -.16), ([(c + 6, 110), (c - 2, 138), (c - 10, 160), (c - 12, f + 4)], 5, .04), ([(c - 6, 110), (c + 5, 136), (c + 8, 162), (c + 12, f + 4)], 5, -.08), ([(c, 108), (c - 9, 126), (c - 3, 150), (c + 3, 172), (c - 1, f + 5)], 4.4, .06), ([(c + 12, 116), (c + 3, 146), (c + 17, 176), (c + 20, f + 3)], 3.2, -.10), ([(c - 13, 118), (c - 5, 148), (c - 19, 174), (c - 20, f + 3)], 3.2, .08))
    for P, w, l in S_: m = arm_(e, P, w, ((0, .8, 1), (w, w * .9, w * .7)), l, R=R, sd=int(P[-1][0] * 3)); shade(e, np.roll(m, 2, 1) & ~m & B, R, 1); B |= m
    edge_(e, B, BL)
    if at == 3: return done(e, c, f, B, at, RTL, R, BL, 24)
    crownshade(e, B, pads, R); R_ = {0: JUNG, 1: FIGG, 2: (RUSTT, PLUMT, RUSTT, PLUMT, RUSTT, REDT, RUSTT, RUSTT, REDT, PLUMT, RUSTT)}[at]; leafage(e, pads, R_, .0, 60, ln=8, wd=2.3, step=4.8)
    if at < 2: [orb(e, x, y, 1.9, MAR, MRL, .1, 2, hi=1, back=0) for x, y in ((40, 62), (44, 65), (70, 50), (74, 53), (98, 44), (102, 47), (118, 72), (122, 74), (60, 82), (64, 84), (92, 68), (96, 70), (28, 78), (140, 78))]  # small orange figs in pairs: that is why all the birds come here
    return done(e, c, f, B, at, RTL if at != 2 else '240814', R_, BL, grass=((-33, 4), (37, 4)))
def breadfruit(at=1):  # leaves as large as a tray and cut like a hand, and green balls that taste of bread when they come out of the fire
    e, c, f = begin(156, 186); R = DARKB; pads = ((38, 60, 26, 20, -.10), (112, 56, 27, 20, -.20), (74, 36, 34, 22, .0), (50, 46, 28, 18, .04), (98, 72, 28, 18, -.10), (44, 82, 25, 15, .02), (74, 66, 30, 19, .04), (112, 92, 19, 11, -.14)); T = [(c - 4, f + 2), (c - 5, 146), (c + 3, 110), (c + 1, 60)]; A = (([(c - 3, 128), (c - 16, 110), (c - 32, 88)], 5, 2, .04), ([(c + 1, 122), (c + 18, 104), (c + 36, 84)], 5, 2, -.12), ([(c + 2, 104), (c - 14, 84), (c - 26, 60)], 4, 2, .02))
    B = boughs(e, [T[1:]] + [a[0] for a in A], pads, R, 8, tw=15) if at == 3 else np.zeros_like(e.a); Y = e.grid()[1]
    for P, a, b, l in A: B |= arm_(e, P, a, b, l, R=R, sd=int(P[-1][0]))
    for P, w, l in (([(c - 11, f - 10), (c - 17, f - 2), (c - 25, f + 3)], 5, .05), ([(c + 3, f - 10), (c + 11, f - 2), (c + 20, f + 2)], 5, -.14)): B |= root_(e, P, w, l, R)
    B |= arm_(e, T, 9, ((0, .12, .4, 1), (11, 8.5, 7, 3)), .02, R=R, sd=9, to=Y < f + 1.5 * np.sin(e.grid()[0] * .7)); edge_(e, B, BL)
    if at == 3: return done(e, c - 4, f, B, at, RTL, R, BL, 18)
    crownshade(e, B, pads, R); R_ = {0: YOUNG, 1: BREAD, 2: (GOLDT, RUSTT, GOLDT, GOLDT, GOLDT, GOLDT, GOLDT, RUSTT)}[at]; leafage(e, pads, R_, -.05, 90, mix={4: OLIVE, 5: OLIVE, 7: OLIVE} if at == 2 else None, ln=14, wd=4.2, step=7.2, ragged=.1)
    if at == 1: [orb(e, x, y, r, LIMEB, '1c3c1c', .04, r * 1.05, hi=1, back=1) for x, y, r in ((34, 92, 5.6), (62, 84, 6.2), (96, 90, 6), (118, 72, 5.2), (80, 52, 5.4))]
    return done(e, c, f, B, at, RTL if at != 2 else GTL, R_, BL, grass=((-24, 4), (18, 4)))
LIMEB = ['2c4c20', '4a7428', '74a034', 'a4c848', 'cce468', 'ecf89c', 'fcffe0']
LILA = ['3c1c54', '6c2c84', 'a044b4', 'd074d4', 'f0a8e4', 'fcd8f0', 'ffffff']
def spray(e, x, y, d, n=7):  # orchids: a thin stem that bows out of the fork, the flowers sit on it in two rows
    q = curve([(x, y), (x + 9 * d, y - 7), (x + 18 * d, y + 1)], 40); e.dots([tuple(p) for p in q], ML)
    for i in range(n):
        u, v = q[int(10 + i * 29 / (n - 1))]; v += -2 if i % 2 else 1.5; e.dots([(u + a, v + b) for a, b in ((-2, 0), (-1, -1), (-1, 1), (0, -2), (1, -1), (1, 1), (2, 0), (0, 2))], LILA[3 if (i + (d > 0)) % 3 else 4]); e.dots([(u - 1, v), (u + 1, v), (u, v - 1)], LILA[5]); e.dots([(u, v), (u, v + 1)], 'fcd040'); e.dots([(u + 1, v + 2), (u + 2, v + 1)], LILA[1])
def nestfern(e, x, y, n=9, z=1.):  # a fern that sits in a fork like a nest
    for a in sorted(np.linspace(-172, -8, n), key=lambda a: -abs(a + 90)): lf(e, x, y, 15 * z * (.8 + .3 * abs(np.cos(np.radians(a * 2)))), 2.6 * z, a + 7 * np.cos(np.radians(a)), .04 - .10 * (a > -80), LIME_, LIME_[0], None, 0, .7, .6, 1)
def orchidtree(at=1):  # an open tree: one sees the sky between its leaves, and in every fork lives somebody else: a fern like a nest, orchids
    e, c, f = begin(164, 200); R = REDB; pads = ((34, 62, 28, 13, -.02), (127, 54, 26, 13, -.12), (72, 30, 32, 15, .05), (112, 26, 22, 11, -.06), (92, 56, 25, 12, -.04), (28, 98, 20, 10, .02), (132, 88, 20, 10, -.12)); T = [(c - 6, f + 2), (c - 10, 156), (c + 1, 122), (c - 2, 88), (c - 8, 40)]
    A = (([(c - 7, 140), (c - 28, 122), (c - 42, 112), (c - 54, 102)], 4.6, 1.6, .05), ([(c, 120), (c + 20, 106), (c + 40, 98), (c + 56, 92)], 4.6, 1.6, -.12), ([(c - 2, 104), (c - 20, 86), (c - 46, 68)], 4.4, 1.6, .03), ([(c, 100), (c + 22, 78), (c + 48, 58)], 4.4, 1.6, -.10), ([(c - 2, 86), (c + 12, 58), (c + 28, 32)], 3.6, 1.5, -.08), ([(c - 1, 92), (c + 6, 74), (c + 10, 60)], 3, 1.5, -.06))
    B = boughs(e, [T[1:]] + [a[0] for a in A], pads, R, 12) if at == 3 else np.zeros_like(e.a); X, Y = e.grid()
    for P, a, b, l in A: B |= arm_(e, P, a, b, l, R=R, sd=int(P[-1][0]))
    for P, w, l in (([(c - 11, f - 11), (c - 19, f - 2), (c - 28, f + 3)], 5, .05), ([(c - 1, f - 10), (c + 8, f - 2), (c + 17, f + 2)], 5, -.14), ([(c - 7, f - 7), (c - 9, f + 1), (c - 13, f + 5)], 4.2, .05)): B |= root_(e, P, w, l, R)
    B |= arm_(e, T, 8, ((0, .1, .35, .7, 1), (10.5, 8, 6.8, 4.4, 1.8)), .02, R=R, sd=15, to=Y < f + 1.5 * np.sin(X * .7)); edge_(e, B, BL)
    if at == 3: snowed(e, B, 0, 0); nestfern(e, c + 15, 108, 8, .8); [e.dots([(c + 9 + i, 99 + (i % 3))], ICE[6]) for i in range(12)]; all_round(e, BL, BARK, own_=(BL,)); bed(e, c - 5, f + 2, 18); return e
    crownshade(e, B, pads, R); R_ = {0: (YOUNG, YOUNG, YOUNG, YOUNG, YOUNG, YOUNG, YOUNG), 1: LIME_, 2: (RUSTT, REDT, REDT, RUSTT, GOLDT, RUSTT, REDT)}[at]; leafage(e, pads, R_, -.02, 130, ln=8, wd=1.8, step=4.4); nestfern(e, c + 15, 108); spray(e, c - 24, 120, -1); spray(e, c + 30, 99, 1, 6); spray(e, c - 21, 86, 1, 5) if at == 0 else 0
    return done(e, c, f, B, at, RTL if at != 2 else '240814', R_, BL, grass=((-30, 4), (16, 4)))
def caps(e, pads, seed=3, l=0., h=.52):  # snow on leaves that stay: it lies on top of every cloud, its edge hangs down between the leaves
    X, Y = e.grid(); n = val(e.w, e.h, 3.2, seed); k = val(e.w, e.h, 1.8, seed + 1)
    for x, y, rx, ry, *_ in pads:
        u = (X - x) / rx; m = e.a & (np.abs(u) < .94) & (Y < y - ry * .25 + ry * h * (1 - u * u) * (.3 + 1.1 * n) - ry * .25 * np.abs(u)) & (((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2 < 1.15) & ~((val(e.w, e.h, 2.4, seed + 7) > .74) & (Y > y - ry * .5)); e.paint(m, .84 + l - .16 * u - .18 * (Y - y + ry) / ry + .14 * (k - .5), ICE, CUT, line=None); lip(e, m)
def evergreen(at=1):  # the one that keeps its leaves all year: dark, tall, like a flame. In winter the birds sit in it
    e, c, f = begin(130, 204); R = DARKB; pads = ((c - 2, 24, 17, 15, .03), (c - 15, 48, 22, 16, .03), (c + 16, 46, 21, 16, -.10), (c, 62, 25, 16, .0), (c - 27, 78, 24, 17, .03), (c + 28, 76, 23, 17, -.14), (c + 1, 88, 27, 16, -.02), (c - 32, 108, 23, 15, .02), (c + 33, 106, 23, 15, -.15), (c - 8, 114, 24, 14, .02), (c + 13, 116, 22, 13, -.07)); T = [(c, f + 2), (c - 1, 160), (c + 1, 120), (c, 70)]; Y = e.grid()[1]; B = np.zeros_like(e.a)
    for P, a, b, l in (([(c - 1, 150), (c - 13, 134), (c - 24, 120)], 4, 2, .03), ([(c + 1, 144), (c + 14, 130), (c + 26, 118)], 4, 2, -.12)): B |= arm_(e, P, a, b, l, R=R, sd=int(P[-1][0]))
    for P, w, l in (([(c - 7, f - 11), (c - 15, f - 2), (c - 24, f + 3)], 5, .05), ([(c + 7, f - 11), (c + 15, f - 2), (c + 24, f + 2)], 5, -.14), ([(c + 1, f - 7), (c + 3, f + 1), (c + 1, f + 5)], 4.4, -.02)): B |= root_(e, P, w, l, R)
    B |= arm_(e, T, 9, ((0, .15, .5, 1), (11, 8.6, 7, 3)), .02, R=R, sd=19, to=Y < f + 1.5 * np.sin(e.grid()[0] * .7)); edge_(e, B, BL); crownshade(e, B, pads, R); leafage(e, pads, {0: JUNG}.get(at, SEAG), .0, 170, ln=7, wd=1.9, step=4.2)
    if at == 3: caps(e, pads); snowed(e, B & (Y > 128), 0, 0); all_round(e, RTL, SEAG, own_=(BL, ICE[1])); bed(e, c, f + 2, 20); return e
    return done(e, c, f, B, at, RTL, SEAG, BL, grass=((-26, 4), (26, 4)))
def vine_(e, P, seed=0, flowers=0, R=JUNG):  # a liana: two threads that wind round each other, a leaf here and there
    q = np.array(curve(P, 120)); g = np.random.default_rng(seed)
    for i, (x, y) in enumerate(q): k = np.sin(i * .5) * 1.1; e.dots([(x + k, y), (x + k + 1, y)], BARK[3 if i % 7 else 2]); e.dots([(x - k, y)], BARK[4])
    for i in range(6, 118, 8):
        x, y = q[i]; d = 1 if g.random() < .5 else -1; [e.dots([(x + d + dx, y + dy)], R[int(np.clip(3 + k + (d < 0), 0, 6))]) for dx, dy, k in leaf_(90 - 50 * d + 20 * (g.random() - .5), 5 + int(g.random() * 2), 1.7)]
        if flowers and i % 24 == 14: e.dots([(x + a, y + b) for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, 1))], 'f8683c'); e.dots([(x - 1, y - 1)], 'fca868'); e.dots([(x, y)], 'fce050')
def lianatree(at=1):  # it fell over once when it was young, and went on growing upwards from there. Children swing on what hangs from it
    e, c, f = begin(172, 194); R = BARK; X, Y = e.grid(); pads = ((64, 40, 32, 18, .03), (104, 32, 34, 19, -.03), (136, 52, 26, 17, -.16), (38, 62, 27, 16, .02), (84, 60, 33, 18, -.02), (120, 74, 26, 14, -.12), (58, 80, 24, 12, .0), (146, 78, 17, 10, -.18)); T = [(c - 4, f + 2), (c - 10, f - 20), (c - 24, 134), (c - 20, 112), (c + 2, 92), (c + 8, 54)]
    A = (([(c - 23, 124), (c - 36, 104), (c - 38, 84)], 5, 1.8, .04), ([(c - 6, 98), (c + 18, 90), (c + 42, 80), (c + 58, 78)], 5, 1.8, -.12), ([(c - 2, 94), (c - 12, 72), (c - 22, 48)], 4.4, 1.8, .03), ([(c + 4, 84), (c + 24, 66), (c + 48, 54)], 4.4, 1.8, -.10))
    B = boughs(e, [T[3:]] + [a[0] for a in A], pads, R, 22) if at == 3 else np.zeros_like(e.a)
    for P, a, b, l in A: B |= arm_(e, P, a, b, l, R=R, sd=int(P[-1][0]))
    for P, w, l in (([(c - 10, f - 10), (c - 22, f - 3), (c - 34, f + 2)], 5.5, .05), ([(c - 2, f - 10), (c + 9, f - 2), (c + 22, f + 2)], 5.5, -.14), ([(c - 7, f - 6), (c - 8, f + 1), (c - 13, f + 5)], 4.6, .04)): B |= root_(e, P, w, l, R)
    B |= arm_(e, T, 10, ((0, .1, .3, .6, 1), (12.5, 10, 8.4, 6.6, 2)), .0, R=R, sd=29, to=Y < f + 1.5 * np.sin(X * .7)); edge_(e, B, BL); mo = B & (Y > 112) & (Y < f - 6) & (X < c - 16 - .2 * np.abs(Y - 134) + 9 * val(e.w, e.h, 3, 44)); e.paint(mo, .5 + .5 * (val(e.w, e.h, 2.2, 45) - .5) - .2 * ~np.roll(mo, -2, 0), MOSSY, CUT, line=None)
    V = (([(c + 30, 84), (c + 27, 120), (c + 34, 158)], 1), ([(c + 48, 78), (c + 52, 104), (c + 49, 126)], 2), ([(c - 37, 88), (c - 41, 118), (c - 38, 146)], 3), ([(c + 30, 84), (c + 40, 112), (c + 49, 78)], 4))
    if at == 3: snowed(e, B, 0, 0); [[e.dots([(x + np.sin(i * .5) * 1.1, y)], R[3 if i % 7 else 2]) for i, (x, y) in enumerate(curve(P, 90))] for P, s_ in V]; all_round(e, BL, BARK, own_=(BL,)); bed(e, c - 5, f + 2, 21); return e
    crownshade(e, B, pads, R); R_ = {0: YOUNG, 1: JUNG, 2: (OLIVE, GOLDT, GOLDT, OLIVE, GOLDT, GOLDT, OLIVE, RUSTT)}[at]; [vine_(e, P, s_, at == 1, JUNG if at != 2 else OLIVE) for P, s_ in V]; leafage(e, pads, R_, .0, 210, mix={0: GOLDT, 3: GOLDT, 4: OLIVE} if at == 2 else None, ln=8, wd=2.4, step=4.8); return done(e, c, f, B, at, RTL if at != 2 else GTL, R_, BL, grass=((-36, 4), (20, 4)))
# ---- farm and village
def standard(e, c, f, T, girth, A, rootsL, pads, R, at, sd, tw=13, n=2):  # boughs, arms, roots and trunk of a tree with one trunk. Gives the mask of all its wood
    B = boughs(e, [T[1:]] + [a[0] for a in A], pads, R, sd, n, tw=tw) if at == 3 else np.zeros_like(e.a); X, Y = e.grid()
    for P, a, b, l in A: B |= arm_(e, P, a, b, l, R=R, sd=int(P[-1][0]) + sd)
    for P, w, l in rootsL: B |= root_(e, P, w, l, R)
    B |= arm_(e, T, girth[1][0], girth, .02, R=R, sd=sd, to=Y < f + 1.5 * np.sin(X * .7)); return B
def threeroots(c, f, w=8, r=20): return (([(c - w, f - 10), (c - w - r * .4, f - 2), (c - w - r, f + 3)], 4.6, .05), ([(c + w, f - 10), (c + w + r * .4, f - 2), (c + w + r, f + 2)], 4.6, -.14), ([(c + 1, f - 7), (c + 2, f + 1), (c - 1, f + 5)], 4.2, .0))
def almond(at=1):  # the beach almond: its branches stand out like the spokes of a wheel, floor above floor, like a pagoda. In autumn the big leaves turn red, one after the other
    e, c, f = begin(164, 190); R = DARKB; pads = ((c - 2, 24, 26, 12, .04), (c - 32, 52, 28, 12, .04), (c + 30, 50, 28, 12, -.12), (c - 1, 50, 28, 12, .0), (c - 44, 88, 29, 12, .03), (c + 43, 86, 29, 12, -.14), (c - 14, 86, 24, 11, -.02), (c + 16, 88, 24, 11, -.08)); T = [(c, f + 2), (c - 1, 140), (c + 1, 90), (c, 24)]
    A = (([(c, 112), (c - 24, 104), (c - 54, 96)], 4.4, 1.6, .04), ([(c, 110), (c + 24, 102), (c + 54, 94)], 4.4, 1.6, -.12), ([(c, 76), (c - 20, 68), (c - 42, 60)], 3.6, 1.5, .03), ([(c, 74), (c + 20, 66), (c + 42, 58)], 3.6, 1.5, -.12)); B = standard(e, c, f, T, ((0, .12, .4, .7, 1), (10.5, 7.6, 6.4, 4.4, 2)), A, threeroots(c, f, 7), pads, R, at, 31); edge_(e, B, BL)
    if at == 3: return done(e, c, f, B, at, RTL, R, BL, 18)
    crownshade(e, B, pads, R); R_ = {0: YOUNG, 1: BREAD, 2: (REDT, RUSTT, REDT, GOLDT, REDT, REDT, RUSTT, GOLDT)}[at]; leafage(e, pads, R_, -.09, 250, mix={1: GOLDT, 3: REDT, 7: OLIVE} if at == 2 else None, ln=10, wd=3.2, step=6, ragged=.12); return done(e, c, f, B, at, RTL if at != 2 else '240814', R_, BL, grass=((-26, 4), (26, 4)))
PAPER = ['3a2c3c', '6c5860', 'a08c84', 'ccbca4', 'e8dcc0', 'f8f0dc', 'fffcf0']
def paperbark(at=1):  # white bark that comes off in sheets like an old book; thin branches, narrow leaves that hang down and never stand still
    e, c, f = begin(130, 198); R = PAPER; pads = ((c + 4, 26, 21, 16, .03), (c - 20, 46, 20, 16, .04), (c + 26, 48, 20, 15, -.12), (c + 1, 58, 22, 15, .0), (c - 31, 76, 17, 14, .03), (c + 35, 80, 17, 14, -.14), (c + 8, 86, 19, 12, -.04)); T = [(c - 2, f + 2), (c - 4, 150), (c + 3, 100), (c + 4, 30)]
    A = (([(c - 2, 116), (c - 16, 96), (c - 32, 80)], 3.4, 1.4, .03), ([(c + 1, 108), (c + 18, 94), (c + 34, 84)], 3.4, 1.4, -.12), ([(c + 2, 84), (c - 8, 66), (c - 20, 50)], 3, 1.4, .02), ([(c + 3, 78), (c + 14, 62), (c + 26, 50)], 3, 1.4, -.1)); B = standard(e, c, f, T, ((0, .12, .4, .7, 1), (7.4, 5.6, 4.8, 3.6, 1.6)), A, (([(c - 7, f - 8), (c - 11, f - 1), (c - 18, f + 3)], 3.6, .05), ([(c + 3, f - 8), (c + 8, f - 1), (c + 15, f + 2)], 3.6, -.14)), pads, R, at, 37, 12)
    for x, y, w in ((c - 6, 168, 5), (c - 1, 152, 6), (c - 5, 136, 5), (c + 1, 124, 5), (c - 3, 180, 4), (c + 2, 142, 3)): e.dots([(x + i, y + (i > w * .6)) for i in range(w)], R[1]); e.dots([(x + i, y - 1) for i in range(1, w - 1)], R[6]); e.dots([(x + w, y + 1), (x + w, y + 2)], R[3]) if w > 4 else 0  # where a sheet has come off
    edge_(e, B, BL)
    if at == 3: return done(e, c - 2, f, B, at, RTL, R, BL, 13)
    crownshade(e, B, pads, R); R_ = {0: YOUNG, 1: SEAG, 2: GOLDT}[at]; leafage(e, pads, R_, .03, 290, mix={2: OLIVE, 4: OLIVE, 6: RUSTT} if at == 2 else None, ln=7, wd=1.3, step=3.6, ragged=.3); return done(e, c, f, B, at, RTL if at != 2 else GTL, R_, BL, grass=((-20, 4), (14, 3)))
def tamarind(at=1):  # the shade tree: everybody knows somebody who was asked to marry under one. Fine feathers of leaves, brown pods
    e, c, f = begin(180, 180); R = DARKB; pads = ((44, 50, 30, 18, -.08), (134, 48, 30, 18, -.18), (88, 30, 38, 19, .03), (28, 72, 24, 15, .02), (150, 70, 24, 15, -.15), (64, 58, 32, 17, .04), (112, 58, 32, 17, -.06), (88, 74, 30, 15, .0), (46, 86, 24, 11, .01), (130, 86, 24, 11, -.13)); T = [(c - 2, f + 2), (c, 138), (c - 3, 112), (c - 1, 40)]
    A = (([(c - 2, 122), (c - 24, 104), (c - 50, 92), (c - 62, 78)], 6.2, 1.8, .04), ([(c + 1, 120), (c + 26, 102), (c + 50, 90), (c + 62, 76)], 6.2, 1.8, -.12), ([(c - 2, 108), (c - 18, 82), (c - 34, 60)], 4.6, 1.7, .03), ([(c, 106), (c + 20, 82), (c + 36, 58)], 4.6, 1.7, -.1)); B = standard(e, c, f, T, ((0, .12, .4, .6, 1), (13, 10, 8.4, 5, 2)), A, threeroots(c, f, 10, 22), pads, R, at, 41); edge_(e, B, BL)
    if at == 3: return done(e, c, f, B, at, RTL, R, BL, 22)
    crownshade(e, B, pads, R); R_ = {0: YOUNG, 1: JUNG, 2: (RUSTT, GOLDT, GOLDT, OLIVE, RUSTT, GOLDT, RUSTT, GOLDT, GOLDT, RUSTT)}[at]; leafage(e, pads, R_, -.01, 330, mix={0: GOLDT, 3: GOLDT, 7: OLIVE, 8: OLIVE} if at == 2 else None, ln=5, wd=1.5, step=3.2)
    if at: [e.dots([(x + a, y + b) for a, b in ((0, 0), (0, 1), (1, 2), (1, 3), (2, 4), (1, 4), (0, 3), (1, 1))], 'a0663c' if (x + y) % 2 else '8a5230') or e.dots([(x, y), (x, y + 1)], 'd8a060') or e.dots([(x + 1, y + 5), (x + 2, y + 5)], '4c2420') for x, y in ((40, 86), (46, 90), (78, 80), (104, 82), (98, 78), (128, 88), (136, 86), (60, 70), (24, 78), (152, 76), (112, 66))]
    return done(e, c, f, B, at, RTL if at != 2 else GTL, R_, BL, grass=((-32, 4), (32, 4)))
def strand(e, x, y, ln, sw, R, l, seed):  # one long hanging twig with narrow leaves in pairs, light above, dark where it ends
    g = np.random.default_rng(seed); C = np.array([rgb(c) for c in R])
    for j, i in enumerate(np.arange(0, int(ln), 2.3)):
        t = i / ln; X_, Y_ = x + sw * t * t + np.sin(i * .16 + seed) * 1.2, y + i; q = .64 + l - .34 * t + .26 * (g.random() - .5)
        for d in ((-1,), (1,))[j % 2]:
            for dx, dy, k in leaf_(90 - 22 * d + 26 * (g.random() - .5), 6 + int(g.random() * 3), .9):
                u, v = int(X_) + dx, int(Y_) + dy
                if 0 <= u < e.w and 0 <= v < e.h: e.c[v, u] = C[int(np.clip((q + .10 * k - .05 * (d > 0)) * 7, 0, 6))]; e.a[v, u] = True
WILLOW = ['12322c', '1f5038', '3c7c3c', '6ca840', 'a0cc50', 'd0e874', 'f6fcb4']
def willow(at=1):  # it stands where its feet are wet, and its hair hangs down to the grass. Under it is a room
    e, c, f = begin(168, 184); R = BARK; T = [(c - 6, f + 2), (c - 10, 140), (c - 2, 104), (c, 50)]; pads = ((c - 30, 52, 28, 16, -.04), (c + 30, 50, 28, 16, -.15), (c, 32, 34, 18, .03), (c - 50, 70, 18, 11, .0), (c + 50, 68, 18, 11, -.15), (c - 2, 56, 30, 14, .0))
    A = (([(c - 6, 120), (c - 24, 96), (c - 46, 78)], 5.4, 1.8, .04), ([(c - 3, 112), (c + 20, 92), (c + 46, 76)], 5.4, 1.8, -.12), ([(c - 3, 100), (c - 14, 76), (c - 28, 56)], 4.2, 1.6, .03), ([(c - 1, 96), (c + 14, 74), (c + 28, 54)], 4.2, 1.6, -.1)); X, Y = e.grid(); g = np.random.default_rng(6)
    L = [(x, 60 + 20 * abs((x - c) / 66) ** 2 + 8 * g.random(), (52 + 34 * g.random()) * (1.05 - .2 * abs((x - c) / 66)), (x - c) * .10, -.10 * (x > c) - .07) for x in np.arange(c - 66, c + 67, 7.)]; F = [(x, 66 + 14 * abs((x - c) / 66) ** 2 + 8 * g.random(), (30 + 46 * g.random()) * (.5 + .75 * abs((x - c) / 66)), (x - c) * .12, -.13 * (x - c) / 66 + .03) for x in np.arange(c - 68, c + 69, 5.)]; g.shuffle(F)
    B = boughs(e, [T[1:]] + [a[0] for a in A], pads, R, 44, tw=14) if at == 3 else np.zeros_like(e.a)
    R_ = {0: YOUNG, 1: WILLOW, 2: GOLDT}.get(at)
    if at != 3: [strand(e, x, y, n * .9, sw, R_, l - .22, int(x)) for x, y, n, sw, l in L]  # the hair behind the trunk, dark
    for P, a, b, l in A: B |= arm_(e, P, a, b, l, R=R, sd=int(P[-1][0]) + 47)
    for P, w, l in threeroots(c - 5, f, 9, 20): B |= root_(e, P, w, l, R)
    B |= arm_(e, T, 12, ((0, .12, .4, .6, 1), (12.5, 9.6, 8, 5, 2)), .02, R=R, sd=47, to=Y < f + 1.5 * np.sin(X * .7)); edge_(e, B, BL)
    if at == 3:
        for x, y, n, sw, l in L: up = np.nonzero(B[:int(y + 30), int(x)])[0]; n += y - (up.max() if len(up) else y); y = up.max() + 4 if len(up) else y; q = [(x + sw * t * t + np.sin(t * 6 + x) * 1.2, y - 4 + n * .8 * t) for t in np.linspace(0, 1, 60)]; e.dots(q, BARK[2 if x > c else 3]); e.dots([(x + 1, y) for x, y in q[:20]], BARK[1])
        return done(e, c - 5, f, B, at, RTL, R, BL, 21)
    crownshade(e, B, pads, R); leafage(e, pads, R_, .0, 370, mix={0: OLIVE, 4: OLIVE} if at == 2 else None, ln=7, wd=1.4, step=3.8); gap = lambda x: abs(x - c + 4) < 20
    [strand(e, x, y, n * (.42 if gap(x) else 1), sw, OLIVE if at == 2 and int(x) % 4 == 0 else R_, l, int(x * 3)) for x, y, n, sw, l in F]; return done(e, c, f, B, at, RTL if at != 2 else GTL, R_, BL, grass=((-34, 4), (24, 4)))
JACA = ['28184c', '44307c', '6a50ac', '9078d0', 'b4a0e8', 'd8ccf8', 'f8f4ff']; JAL = '180e34'; FLAM = ['4c0c20', '8c1420', 'cc2c1c', 'f0501c', 'fc8434', 'fcbc5c', 'ffeca4']
def petals_(e, c, f, R, n=40, w=46, seed=5):  # what has fallen lies under the tree
    g = np.random.default_rng(seed)
    for _ in range(n): r = np.sqrt(g.random()); a = g.random() * 6.28; x, y = c + np.cos(a) * r * w, f - 1 + np.sin(a) * r * 7; k = int(3 + g.random() * 3); e.dots([(x, y), (x + 1, y)], R[k]) if y < e.h - 2 and not e.has(x, y) else 0
def jacaranda(at=1):  # four weeks a year it has no leaves, only bells of violet. Then the street is violet too
    e, c, f = begin(164, 188); R = DARKB; pads = ((40, 48, 28, 17, -.06), (122, 46, 28, 17, -.16), (80, 28, 34, 18, .04), (26, 72, 21, 13, .03), (138, 72, 21, 13, -.15), (58, 62, 27, 15, .03), (104, 60, 27, 15, -.07), (82, 52, 26, 13, .03)); T = [(c + 2, f + 2), (c + 1, 146), (c - 6, 118), (c - 2, 50)]
    A = (([(c - 4, 128), (c - 24, 104), (c - 54, 80)], 5, 1.7, .04), ([(c, 124), (c + 24, 104), (c + 54, 80)], 5, 1.7, -.12), ([(c - 5, 112), (c - 18, 84), (c - 40, 56)], 4.2, 1.6, .03), ([(c - 4, 108), (c + 18, 82), (c + 38, 54)], 4.2, 1.6, -.1)); B = standard(e, c, f, T, ((0, .12, .4, .6, 1), (10.5, 8, 6.6, 4.4, 2)), A, threeroots(c + 2, f, 8), pads, R, at, 53); edge_(e, B, BL)
    if at == 3: return done(e, c + 2, f, B, at, RTL, R, BL, 18)
    crownshade(e, B, pads, R); R_ = {0: JACA, 1: JUNG, 2: GOLDT}[at]; leafage(e, pads, R_, -.06, 410, mix={3: JACA, 7: JACA, 1: JACA} if at == 1 else {2: OLIVE, 5: OLIVE} if at == 2 else None, ln=6, wd=1.8, step=3.9, ragged=.22); done(e, c, f, B, at, JAL if at == 0 else RTL if at == 1 else GTL, R_, BL, grass=((-26, 4), (30, 4)))
    if at == 0: petals_(e, c, f, JACA)
    return e
def flametree(at=1):  # an umbrella on fire: in summer it is red from end to end. In autumn long brown pods hang in it and rattle
    e, c, f = begin(184, 174); R = PALEB; pads = ((c - 46, 54, 28, 12, -.02), (c + 46, 52, 28, 12, -.14), (c - 20, 38, 30, 14, .04), (c + 22, 36, 30, 14, -.05), (c - 66, 70, 21, 10, .03), (c + 66, 68, 21, 10, -.14), (c - 24, 60, 30, 12, .02), (c + 26, 58, 30, 12, -.08), (c, 52, 26, 11, .03)); T = [(c - 2, f + 2), (c + 2, 134), (c - 2, 108), (c, 52)]
    A = (([(c, 116), (c - 26, 96), (c - 52, 84), (c - 70, 74)], 5.4, 1.7, .04), ([(c + 1, 114), (c + 26, 94), (c + 52, 80), (c + 70, 72)], 5.4, 1.7, -.12), ([(c - 1, 104), (c - 16, 78), (c - 34, 58)], 4.4, 1.6, .03), ([(c, 102), (c + 18, 78), (c + 36, 56)], 4.4, 1.6, -.1)); B = standard(e, c, f, T, ((0, .12, .4, .6, 1), (11.5, 8.6, 7.2, 4.6, 2)), A, threeroots(c - 2, f, 9, 22), pads, R, at, 59); edge_(e, B, BL)
    if at == 3: return done(e, c - 2, f, B, at, RTL, R, BL, 19)
    crownshade(e, B, pads, R); R_ = {0: JUNG, 1: FLAM, 2: (OLIVE, GOLDT, GOLDT, OLIVE, GOLDT, OLIVE, GOLDT, GOLDT, OLIVE)}[at]; leafage(e, pads, R_, -.02, 450, mix={2: FLAM, 7: FLAM} if at == 0 else {0: JUNG, 7: JUNG, 5: JUNG} if at == 1 else {1: RUSTT, 6: RUSTT}, ln=6, wd=1.7, step=3.7, ragged=.2)
    if at == 2: [e.dots([(x + k * .18 * d, y + k) for k in range(n)], '7c4428') or e.dots([(x + k * .18 * d + 1, y + k) for k in range(n)], '4c2420') or e.dots([(x + k * .18 * d, y + k) for k in range(1, n - 2, 3)], 'b87848') for x, y, n, d in ((40, 78, 15, 1), (62, 70, 17, -1), (84, 66, 15, 1), (112, 66, 17, 1), (134, 72, 15, -1), (152, 76, 13, 1), (28, 76, 12, -1))]
    done(e, c, f, B, at, '30081a' if at == 1 else RTL if at == 0 else GTL, R_, BL, grass=((-32, 4), (30, 4)))
    if at == 1: petals_(e, c, f, FLAM, 46, 56, 7)
    return e
# ---- mountain
FIR = ['0a2030', '103840', '165448', '2c7850', '549c58', '90c468', 'd4ec98']; BLUEF = ['101c38', '1a3650', '28586a', '447e82', '74a898', 'a8d0b0', 'e4f8d8']
def tier(e, c, y0, h, w, R, l=0., seed=0, ln=7, wd=1.3, step=3.4, sag=.0):  # one skirt of a fir: needles that point down and outwards, longest at its edge
    g = np.random.default_rng(seed); C = np.array([rgb(q) for q in R]); X, Y = e.grid(); sh = e.a & (np.abs(X - c) < w) & (Y > y0 + h - 1) & (Y < y0 + h + 9 + 3 * np.sin(X * .6)); shade(e, sh, R, 1); L = []
    core = (np.abs(X - c) < w * np.clip((Y - y0) / h, 0, 1) ** .9 * .86) & (Y > y0) & (Y < y0 + h - 2); e.c[core] = rgb(R[1]); e.a |= core
    for j in np.arange(1, h + 1, step * .8):
        t = j / h; hw = w * (.10 + .90 * t ** .9)
        for i in np.arange(-hw, hw + .1, step): L.append((j + (g.random() - .5) * step * .8 - sag * (1 - abs(i / w)) * 3 * t, i + (g.random() - .5) * step, t))
    for j, i, t in sorted(L, reverse=True):
        u = i / w; q = .60 + l - .27 * u - .10 * abs(u) - .52 * (t - .40) + .22 * (g.random() - .5)
        for dx, dy, k in leaf_(np.degrees(np.arctan2(1 - .35 * abs(u), u * 2.6 + (g.random() - .5) * .5)), round(ln * (.8 + .4 * g.random())), wd):
            X_, Y_ = int(c + i) + dx, int(y0 + j) + dy
            if 0 <= X_ < e.w and 0 <= Y_ < e.h: e.c[Y_, X_] = C[int(np.clip((q + .11 * k) * 7, 0, 6))]; e.a[Y_, X_] = True
def firsnow(e, L, seed=5):  # snow on a fir: a cushion on the back of every skirt, heavier on the left where the wind comes from
    X, Y = e.grid(); n = val(e.w, e.h, 3, seed)
    for c, y0, h, w in L: u = (X - c) / w; top = y0 + h * np.abs(u) ** 1.1 * .92 - 1; m = e.a & (np.abs(u) < .95) & (Y > top - 2) & (Y < top + (h * .44) * (.35 + 1.1 * n) * (1.12 - .3 * u)); e.paint(m, .86 - .20 * u - .10 * (Y - top) / h, ICE, CUT, line=None); lip(e, m)
def fir(at=1, L=None, R=FIR, w=128, h=212, r0=5.5):  # eight skirts, every one a little torn
    e, c, f = begin(w, h); L = L or ((c, 6, 26, 15), (c - 1, 24, 26, 22), (c + 1, 42, 28, 29), (c - 1, 62, 28, 35), (c + 1, 82, 30, 42), (c, 104, 30, 48), (c + 1, 126, 32, 53)); X, Y = e.grid(); B = np.zeros_like(e.a)
    for P, w_, l in threeroots(c, f, 5, 14): B |= root_(e, P, w_ * .9, l)
    B |= arm_(e, [(c, f + 2), (c, f - 30), (c, f - 60)], r0, ((0, .2, 1), (r0 * 1.5, r0, r0 * .8)), .0, sd=61, to=Y < f + 1.5 * np.sin(X * .7)); edge_(e, B, BL); shade(e, B & (Y < L[-1][1] + L[-1][2] + 12), BARK, 1)
    for i, (x, y, hh, ww) in enumerate(reversed(L)): tier(e, x, y, hh, ww, R, .02 * i / len(L), 500 + i)
    if at == 3: firsnow(e, L)
    else: [e.dots([(x + a, y + b) for a in (0, 1, 2) for b in range(5)], '8a5430') or e.dots([(x, y + 1), (x, y + 3), (x + 1, y)], 'c88850') or e.dots([(x + 2, y + 2), (x + 2, y + 4), (x + 1, y + 5)], '4c2824') for x, y in ((c - 22, 92), (c + 14, 76), (c - 8, 62), (c + 28, 118), (c - 34, 138), (c + 4, 122)) if e.has(x, y) and e.has(x + 2, y + 5) and y < h - 62]  # cones
    all_round(e, '061624', R, own_=(BL, ICE[1])); tufts(e, ((c - 17, f + 3, 4), (c + 18, f + 3, 4))) if at != 3 else bed(e, c, f + 2, 15); return e
def spruce(at=1):  # the young one: narrow, blue, very straight, and sure of itself
    c = 52; return fir(at, ((c, 8, 24, 10), (c, 24, 24, 15), (c - 1, 42, 26, 21), (c + 1, 60, 26, 26), (c, 80, 28, 31), (c, 101, 28, 36)), BLUEF, 104, 168, 4)
def oldpine(at=1):  # three hundred winters have pushed it to one side. It holds its needles like trays
    e, c, f = begin(172, 184); R = REDB; pads = ((54, 34, 30, 10, .04), (100, 24, 24, 9, -.02), (34, 62, 26, 9, .03), (126, 52, 30, 10, -.10), (82, 50, 22, 8, .0), (138, 84, 25, 9, -.13), (46, 90, 20, 8, .02)); T = [(c + 2, f + 2), (c + 13, 148), (c - 9, 118), (c + 9, 88), (c - 10, 60), (c + 4, 32)]
    A = (([(c - 4, 112), (c - 20, 108), (c - 40, 96)], 4, 1.8, .04), ([(c + 2, 98), (c + 24, 98), (c + 50, 90)], 4.4, 1.8, -.12), ([(c + 2, 82), (c - 24, 78), (c - 50, 68)], 4.4, 1.8, .03), ([(c - 4, 68), (c + 16, 66), (c + 40, 58)], 4, 1.8, -.1), ([(c - 6, 56), (c - 18, 48), (c - 32, 40)], 3.4, 1.6, .03)); B = standard(e, c, f, T, ((0, .12, .4, .7, 1), (11.5, 8.8, 7.4, 5, 2)), A, threeroots(c + 5, f, 8, 22), pads, R, 1, 67); edge_(e, B, BL); crownshade(e, B, pads, R)
    leafage(e, pads, FIR, .02, 530, ln=8, wd=1.1, step=3.3, ragged=.2)
    if at == 3: caps(e, pads, h=.9); snowed(e, B & (e.c[..., 0] > e.c[..., 1] + 14), 0, 0); all_round(e, '061624', FIR, own_=(BL, ICE[1])); bed(e, c + 5, f + 2, 19); return e
    return done(e, c, f, B, at, '061624', FIR, BL, grass=((-22, 4), (32, 4)))
# ---- shore
PALM = ['0c2c30', '164c38', '248044', '48ac48', '84d04c', 'c4ec64', 'f4fcac']; NUT = ['34181c', '5c2c24', '8c4c2c', 'b87440', 'd8a064', 'f0cc94', 'fff0cc']; GNUT = ['204020', '38682c', '64983c', '98c04c', 'c8dc6c', 'ecf4a0', 'fffce0']
def palmleaf(e, x, y, a, ln, sag, R=PALM, l=0., seed=0, snow=0):  # a feather as long as a man: the rib bows, the leaflets hang from it, longest in the middle
    g = np.random.default_rng(seed); C = np.array([rgb(c) for c in R]); I_ = np.array([rgb(c) for c in ICE]); q = []; r = np.radians(a); c, s_ = np.cos(r), np.sin(r); n = int(ln)
    for i in range(n + 1): t = i / n; q.append((x + c * ln * t * (1 - .12 * t), y + s_ * ln * t + sag * t * t * ln))
    d = 1 if c >= 0 else -1
    for back in (1, 0):
        for i in np.arange(n - 1, 4, -2.7):
            i = int(i); t = i / n; X_, Y_ = q[i]; T = np.degrees(np.arctan2(q[min(i + 1, n)][1] - q[i - 2][1], q[min(i + 1, n)][0] - q[i - 2][0])); L = (3 + 15 * np.sin(np.pi * min(1, t * .86 + .10)) ** .7) * (.86 + .28 * g.random()) * ln / 56; w_ = (90 - T + 540) % 360 - 180; b = T + w_ * (.30 + .38 * (1 - t) + .22 * max(0, t - .5)) if not back else T - d * (30 - 14 * t)
            if abs(c) < .26: b = T + (26 if back else -26) * (1.2 - .6 * t); L *= .55
            k0 = .56 + l - .10 * (not back) - .10 * t - .14 * (d > 0) + .20 * (g.random() - .5) + .12 * back
            for dx, dy, k in leaf_(b, round(max(4, L * (.55 if back else 1))), .75):
                u, v = int(X_ + dx), int(Y_ + dy)
                if 0 <= u < e.w and 0 <= v < e.h: e.c[v, u] = (I_ if snow and back and k >= 0 else C)[int(np.clip((k0 + (.34 if snow and back else 0) + .12 * k) * 7, 0, 6))]; e.a[v, u] = True
    e.dots([(u, v) for u, v in q[1:n - 2]], R[5] if not snow else ICE[6]); e.dots([(u, v + 1) for u, v in q[1:n - 6]], R[2])
def palmstem(e, P, w0, w1, l=0., R=BARK, sd=1):  # rings where the old leaves sat, a swollen foot
    m = arm_(e, P, w0, ((0, .05, .16, 1), (w0 * 1.5, w0 * 1.25, w0, w1)), l, R=R, sd=sd, to=e.grid()[1] < P[0][1] + .9 * np.sin(e.grid()[0] * .9)); Q = np.array(curve(P, 90)); al = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    for d in np.arange(5, al[-1] - 4, 5.2):
        k = np.searchsorted(al, d); (x, y), (u, v) = Q[k - 1], Q[k]; t = np.array([u - x, v - y]); t = t / np.linalg.norm(t); N = np.array([-t[1], t[0]]); w = np.interp(k / 89, (0, .05, .16, 1), (w0 * 1.5, w0 * 1.25, w0, w1)) + .6
        for j in np.arange(-w, w + .1, .5): X_, Y_ = x + N[0] * j, y + N[1] * j + 1.3 * (1 - (j / w) ** 2); e.dots([(X_, Y_)], R[1]) if e.has(X_, Y_) else 0; e.dots([(X_, Y_ + 1)], R[5 if (X_ - x) < -w * .2 else 4 if X_ < x + w * .3 else 2]) if e.has(X_, Y_ + 1) else 0
    return m
def crown_p(e, x, y, at, nuts=NUT, big=1., seed=0, n=5):  # leaves behind, leaves in front, then the nuts in the middle where all begins; the youngest leaf stands straight up like a spear
    sn = at == 3; R = PALM if at != 2 else ['1c2c20', '34501f', '5c7c2c', '8ca43c', 'bcc850', 'e4e478', 'fcfcc0']; g = np.random.default_rng(seed + 70); z = lambda: (g.random() - .5) * 9
    for i, (a, ln, sag) in enumerate(((-96, 42, .16), (-122, 54, .42), (-60, 54, .42), (-172, 50, .74), (-8, 50, .74))): palmleaf(e, x, y, a + z(), ln * big * (1.1 if i else 1), sag, R, -.10, seed + i, sn)
    for i, (a, ln, sag) in enumerate(((-204, 38, .80), (24, 38, .80), (-106, 50, .54), (-76, 50, .56), (-148, 60, .66), (-34, 60, .66))): palmleaf(e, x, y, a + z(), ln * big * 1.12, sag, R, .06 - .03 * (i % 2), seed + 9 + i, sn)
    for a, b, r in ((-7, 3, 4.2), (7, 4, 4.2), (-3, 8, 4.6), (4, 10, 4.2), (-9, 10, 3.6))[:n if nuts else 0]: orb(e, x + a, y + b, r, nuts, '2a1218' if nuts is NUT else '18301c', .06 - .06 * (a > 0), r * 1.06, hi=1, back=1)
    e.dots([(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0)], R[4])
def sandfoot(e, x, f, at): tufts(e, ((x - 11, f + 3, 4), (x + 12, f + 3, 3))) if at != 3 else bed(e, x, f + 2, 14)
def palm(at=1):  # leans out to where the light is, with brown nuts that nobody should sleep under
    e, c, f = begin(168, 196); P = [(110, f + 1), (106, 150), (92, 104), (74, 64)]; palmstem(e, P, 5.2, 3.6, sd=71); edge_(e, e.a.copy(), BL); sandfoot(e, 110, f, at); crown_p(e, 73, 60, at, seed=1); all_round(e, RTL, PALM, own_=(BL, '2a1218')); return e
def palm2(at=1):  # straight as a mast, and its nuts are still green
    e, c, f = begin(150, 208); P = [(74, f + 1), (76, 150), (72, 104), (75, 62)]; palmstem(e, P, 5, 3.8, -.02, PALEB, 73); edge_(e, e.a.copy(), BL); sandfoot(e, 74, f, at); crown_p(e, 75, 60, at, GNUT, seed=21); all_round(e, RTL, PALM, own_=(BL, '18301c')); return e
def palm3(at=1):  # two sisters from one nut: one has grown past the other, and they look different ways
    e, c, f = begin(178, 200); palmstem(e, [(94, f), (100, 156), (114, 120), (128, 96)], 4.2, 3, -.10, sd=77); palmstem(e, [(84, f + 1), (80, 150), (70, 104), (62, 62)], 4.8, 3.4, .02, sd=79); edge_(e, e.a.copy(), BL); sandfoot(e, 88, f, at); crown_p(e, 129, 92, at, None, .78, 41); crown_p(e, 61, 58, at, NUT, .96, 61, 3); all_round(e, RTL, PALM, own_=(BL, '2a1218')); return e
BANL = ['10382c', '1c5838', '2c8440', '58b044', '94d450', 'd0ec70', 'f8fcb8']; BANS = ['2c3c20', '4c5c28', '7c8c38', 'acb850', 'd4d878', 'f0eca8', 'fffcdc']; BANY = ['5c300c', '985c10', 'd89c18', 'f8cc34', 'fce468', 'fff4a4', 'fffce0']
def paddle(e, x, y, a, ln, wd, sag, l=0., seed=0, R=BANL, tears=5):  # a leaf like a sail: a thick pale rib, folds from the rib to the edge, and the wind has torn it along the folds
    g = np.random.default_rng(seed); X, Y = e.grid(); r = np.radians(a); n = 60; Q = np.array([(x + np.cos(r) * ln * t, y + np.sin(r) * ln * t + sag * ln * t * t) for t in np.linspace(0, 1, n)]); D2 = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D2.argmin(-1); d = D2.min(-1); t = k / (n - 1); T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; s_ = (X - Q[k, 0]) * -T[k, 1] + (Y - Q[k, 1]) * T[k, 0]
    w = wd * np.clip((t - .10) / .22, 0, 1) ** .6 * np.clip((1.03 - t) / .42, 0, 1) ** .55; off = t * ln + d * .55; cut = np.zeros_like(e.a)
    for c_ in g.uniform(.3, .96, tears): side = g.random() < .5; cut |= (np.abs(off - c_ * ln - d * .05) < .5 + d * .10) & (d > wd * (.25 + .4 * g.random())) & ((s_ > 0) == side)
    m = (d < w) & ~cut & (t < 1); low = (s_ > 0) if np.cos(r) >= 0 else (s_ < 0); fold = np.sin(off * 1.25) ; e.paint(m, .60 + l - .20 * low - .10 * (d / wd) * low + .07 * (d / wd) * ~low + .09 * fold - .16 * (Y - y) / ln * .5 - .05 * (np.cos(r) > 0), R, CUT, line=None); rim(e, m, 'x' and R[0]); e.dots([tuple(q) for q in Q[2:-4]], R[5]); e.dots([(q[0], q[1] + 1) for q in Q[2:-14]], R[6] if l > 0 else R[4]); return m
def bananaplant(at=1, st=0, form=0):  # not a tree at all: a herb as high as a house. st: 0 leaves, 1 the purple bud, 2 the whole bunch
    e, c, f = begin(136, 176); X, Y = e.grid(); R, S_ = (BANL, BANS) if at < 2 else ((['343818', '545a1c', '808824', 'b4ac3c', 'd8cc5c', 'f0ec90', 'fffcd0'], BANS) if at == 2 else (['2c2018', '4c3820', '705430', '947444', 'b89860', 'd8c08c', 'f4e8c8'], ['30241c', '503c28', '745c3c', '988058', 'bca47c', 'dccca8', 'f8f0dc'])); d = -1 if form == 1 else 1; top = 74 + 4 * form; h_ = c - 2 * d
    def stem(x, y0, w, l, ln): u = (X - x - .04 * (Y - f)) / (w * (1 + .5 * np.clip((Y - f + 16) / 16, 0, 1) ** 2)); m = (np.abs(u) < 1) & (Y > y0) & (Y < f + 1.5 * np.sin(X * .8)); e.paint(m, .60 + l - .26 * u + .08 * np.sin((Y + X * 4) * .22) - .20 * (((u * 2.2 + Y * .012) % 1) < .14), S_, CUT, line=None); brown = m & (val(e.w, e.h, 4, int(x)) > .66) & (Y > y0 + ln * .3); e.paint(brown, .44 + l - .2 * u, ['3c2018', '64381f', '94602c', 'bc8c44', 'dcb86c', 'f0dca0', 'fff4d0'], CUT, line=None); rim(e, m, '1c2414'); return m
    if form != 2: x2 = c + 21 * d; paddle(e, x2, 128, -90 + 46 * d, 34, 7, .55, -.08, 31, R, 2); paddle(e, x2, 128, -90 - 30 * d, 30, 6, .4, -.06, 32, R, 1); stem(x2, 124, 4, -.06, 50); paddle(e, x2, 128, -90 + 6 * d, 36, 6.5, .1, -.02, 33, R, 1)  # the child beside it: next year it is its turn
    dead = at == 3; LV = (((-90 - 58 * d, 62, 11.5, .70, -.13), (-90 + 62 * d, 60, 11.5, .74, -.18), (-90 + 22 * d, 62, 11, .22, -.10), (-90 - 24 * d, 64, 11, .24, -.06)), ((-90 - 84 * d, 58, 11, .56, .02), (-90 + 86 * d, 56, 11, .58, -.06), (-90 - 42 * d, 66, 12, .50, .06), (-90 + 44 * d, 64, 12, .52, .0)))
    for i, (a, ln, wd, sag, l) in enumerate(LV[0]): paddle(e, h_, top + 6, a + form * 3, ln * (.8 if dead else 1.04), wd * (.72 if dead else 1.12), sag + .5 * dead, l, 60 + i + form * 9, R, 4 + 3 * dead)
    stem(c, top, 7.5, .0, 100)
    for i, (a, ln, wd, sag, l) in enumerate(LV[1]): paddle(e, h_, top + 4, a - form * 4, ln * (.72 if dead else 1.04), wd * (.7 if dead else 1.12), sag + .6 * dead, l, 80 + i + form * 9, R, 5 + 3 * dead)
    if not dead: m = (np.abs(X - h_ - 2 - .1 * (top - Y)) < 2.4 * np.clip((Y - top + 46) / 20, .2, 1)) & (Y > top - 44) & (Y < top + 4); e.paint(m, .66 - .12 * (X - h_ - 2 - .1 * (top - Y)) - .003 * (Y - top + 44), R, CUT, line=None); rim(e, m, R[0])  # the next leaf, still rolled up
    if st:
        q = np.array(curve([(h_ + 2 * d, top + 6), (h_ + 15 * d, top + 6), (h_ + 19 * d, top + 20), (h_ + 19 * d, top + (52 if st == 2 else 34))], 60)); [e.dots([(x + i, y) for i in (-1, 0, 1)], BANS[4 - i]) for i in (0,) for x, y in q]; e.dots([(x - 1, y) for x, y in q], BANS[2]); x, y = q[-1]
        b = ((X - x) / 5) ** 2 + ((Y - y - 6) / 8.5) ** 2 < 1; e.paint(b, .52 - .10 * (X - x) / 2 - .05 * (Y - y - 6) + .10 * np.sin((X - x) * 1.3), ['2c0c28', '541440', '8c2454', 'bc4468', 'dc7888', 'f4b0b0', 'fcdcd8'], CUT, line=None); rim(e, b, '1c0818')
        if st == 2:
            for j, n in enumerate((5, 6, 6, 5, 4)[::-1]):  # hands of fruit, the lowest first; they bend upwards to the light
                yy = top + 46 - j * 7
                for i in range(n): u = (i - (n - 1) / 2) / ((n - 1) / 2); xx = x + u * 7.5; P = [(xx, yy + 2), (xx + u * 2.4, yy - 1), (xx + u * 2.8, yy - 5)]; [e.dots([(a_ + k, b_) for a_, b_ in curve(P, 14)], BANY[c_]) for k, c_ in ((-1, 4 if u < .3 else 3), (0, 3 if u < .6 else 2), (1, 1))]; e.dots([P[-1]], BANY[0]); e.dots([(P[0][0], P[0][1] + 1)], BANY[1])
    if at == 3: all_round(e, BL, S_, own_=('1c2414', R[0], '1c0818')); bed(e, c + 3 * d, f + 2, 19); return e
    tufts(e, ((c - 14, f + 3, 4), (c + 26 * d, f + 3, 3)) if form != 2 else ((c - 14, f + 3, 4), (c + 13, f + 3, 3))); all_round(e, '0a201c', R, own_=('1c2414', R[0], '1c0818')); return e
for v_ in (0, 1, 2):
    for t_ in (0, 1, 2):
        for s_ in (1, 2, 3): globals()[f'banana{v_}{"abc"[t_]}' + (f'_{s_}' if s_ != 1 else '')] = (lambda a, b, c: lambda: bananaplant(a, b, c))(s_, t_, v_)
# ---- mangrove
MANG = ['0a2630', '123e40', '1c5e48', '34844c', '60a852', '98cc60', 'd4f090']; MUDB = ['241a28', '42303a', '66483e', '8c6a4c', 'b08e64', 'd0b488', 'f0dcb4']
def stilts(e, x, y, f, L, R=MUDB, w=2.6):  # roots on legs: each bows out of the trunk like the rib of an umbrella and stands in the mud. Below they are wet and dark, with small shells
    M = np.zeros_like(e.a); X, Y = e.grid()
    for a, h, b, k in L: m = arm_(e, [(x, y - h), (x + a * .55, y - h + 3), (x + a * .9, (y - h + f) / 2 + 2), (x + a, f + b)], w, w * .62, .04 - .14 * (a > 0) - .10 * k, R=R, sd=int(a) + 90); M |= m
    wet = M & (Y > f - 9 + 2 * np.sin(X * .7)); shade(e, wet, R, 1); [e.dots([(x + a * .96, f + b - 11), (x + a * .96, f + b - 12), (x + a * .96 - 1, f + b - 11)], 'e8e0d0') for a, h, b, k in L[1::2]]; return M
def mfinish(e, B, pads, R, sd, at, ln=8, wd=2.2, step=4.6):
    edge_(e, B, BL); crownshade(e, B, pads, MUDB); leafage(e, pads, R, .0, sd, ln=ln, wd=wd, step=step)
    if at == 3: caps(e, pads); snowed(e, B, 0, 0)
    all_round(e, RTL, MANG, own_=(BL, ICE[1])); return e
def mangrove(at=1):  # the grandmother: a whole hall of roots. At high tide fish sleep in there, at low tide children hide
    e, c, f = begin(168, 176); pads = ((44, 42, 28, 16, -.10), (122, 40, 28, 16, -.20), (82, 26, 34, 17, .03), (28, 62, 22, 13, .03), (140, 62, 22, 13, -.15), (62, 52, 28, 15, .03), (106, 52, 28, 15, -.08), (84, 64, 30, 13, .0)); y = 124; B = stilts(e, c, y, f, ((-50, 6, -3, 1), (48, 6, -3, 1), (-20, 0, -4, 1), (22, 0, -4, 1)))
    for P, a, b, l in (([(c - 3, 118), (c - 20, 96), (c - 46, 72)], 5, 1.8, .03), ([(c + 3, 118), (c + 22, 94), (c + 48, 72)], 5, 1.8, -.12), ([(c - 1, 112), (c - 8, 84), (c - 16, 52)], 4.4, 1.8, .02), ([(c + 1, 112), (c + 12, 82), (c + 22, 50)], 4.4, 1.8, -.08)): B |= arm_(e, P, a, b, l, R=MUDB, sd=int(P[-1][0]))
    B |= arm_(e, [(c, y + 12), (c - 2, y - 8), (c, 100), (c, 70)], 8, ((0, .3, .6, 1), (4, 8.6, 7.4, 3)), .02, R=MUDB, sd=91); B |= stilts(e, c, y, f, ((-62, 10, 2, 0), (60, 10, 1, 0), (-36, 4, 4, 0), (38, 4, 3, 0), (-12, -2, 5, 0), (14, -2, 4, 0)), w=3)
    return mfinish(e, B, pads, MANG, 610, at)
def mangrove2(at=1):  # it has leaned over the water to look at itself, and put out a few more legs so that it does not fall in
    e, c, f = begin(176, 158); pads = ((104, 30, 30, 15, .0), (136, 42, 26, 14, -.14), (74, 44, 26, 14, .03), (112, 56, 32, 14, -.04), (150, 62, 19, 10, -.16), (84, 66, 20, 10, .02)); x, y = 58, 112; B = stilts(e, x, y, f, ((-30, 4, -3, 1), (20, 0, -4, 1))); B |= stilts(e, 88, 88, f, ((8, 0, -6, 1), (30, 2, -2, 1)), w=2)
    for P, a, b, l in (([(88, 88), (82, 74), (76, 54)], 4, 1.8, .03), ([(104, 76), (128, 70), (148, 62)], 4, 1.8, -.12)): B |= arm_(e, P, a, b, l, R=MUDB, sd=int(P[-1][0]))
    B |= arm_(e, [(x - 2, y + 12), (x + 4, y - 4), (x + 30, 88), (x + 50, 62), (x + 52, 34)], 7.4, ((0, .2, .5, 1), (4, 8, 6.6, 2.4)), .02, R=MUDB, sd=95); B |= stilts(e, x, y, f, ((-44, 8, 2, 0), (34, 2, 3, 0), (-20, 2, 4, 0), (10, -4, 5, 0)), w=2.8); return mfinish(e, B, pads, MANG, 640, at)
def mangrove3(at=1):  # young ones, three from one place, with long green seeds that hang like candles. When one falls it lands upright and is a tree
    e, c, f = begin(128, 154); pads = ((38, 54, 20, 13, .02), (88, 50, 21, 13, -.13), (62, 30, 25, 15, .03), (64, 62, 24, 12, -.02)); B = np.zeros_like(e.a)
    for x, y, P, w, l in ((46, 118, [(46, 126), (46, 104), (38, 78), (36, 54)], 3.8, .0), (80, 116, [(80, 124), (80, 102), (88, 76), (88, 50)], 3.8, -.12), (62, 114, [(62, 124), (62, 96), (60, 66), (62, 32)], 4.8, .03)): B |= stilts(e, x, y, f, ((-18, 2, -2, 0), (17, 2, -3, 0)), w=2); B |= arm_(e, P, w, ((0, .25, 1), (w * .6, w, 1.8)), l, R=MUDB, sd=x); B |= stilts(e, x, y, f, ((-7, -2, 3, 0), (8, -2, 2, 0)), w=2)
    edge_(e, B, BL); crownshade(e, B, pads, MUDB); leafage(e, pads, JUNG, .0, 670, ln=8, wd=2.2, step=4.6)
    for x, y, n in ((30, 66, 11), (46, 70, 13), (58, 74, 12), (72, 74, 13), (84, 64, 11), (98, 62, 12)): e.dots([(x, y + k) for k in range(n)], LIMEB[4]); e.dots([(x + 1, y + k) for k in range(n - 1)], LIMEB[2]); e.dots([(x - 1, y + k) for k in range(3, n - 3)], LIMEB[3]); e.dots([(x, y - 1), (x + 1, y - 1)], '8c4c2c')
    if at == 3: caps(e, pads); snowed(e, B, 0, 0)
    all_round(e, RTL, JUNG, own_=(BL, ICE[1])); return e
for n_ in ('kapok', 'fig', 'breadfruit', 'orchidtree', 'evergreen', 'lianatree', 'almond', 'paperbark', 'tamarind', 'willow', 'jacaranda', 'flametree', 'fir', 'spruce', 'oldpine', 'palm', 'palm2', 'palm3', 'mangrove', 'mangrove2', 'mangrove3'):
    for s_ in (0, 2, 3): globals()[f'{n_}_{s_}'] = (lambda g, k: lambda: g(k))(globals()[n_], s_)
