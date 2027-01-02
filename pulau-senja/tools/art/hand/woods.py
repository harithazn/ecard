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
for n_ in ('kapok', 'fig', 'breadfruit', 'orchidtree', 'evergreen', 'lianatree'):
    for s_ in (0, 2, 3): globals()[f'{n_}_{s_}'] = (lambda g, k: lambda: g(k))(globals()[n_], s_)
