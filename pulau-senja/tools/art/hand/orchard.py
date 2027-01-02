# The eight fruit trees of the farm. Somebody prunes them, so they are lower than the wild ones and one can reach the fruit. NAME(at) is the tree in a season; NAME_f and NAME_b hang only the fruit and only the flowers on the same canvas, so every season can carry them
from woods import *
LIMEG = ['0c3030', '145040', '1e7844', '3ca448', '74c850', 'b4e864', 'eefca0']; LYCH = ['14302c', '245438', '3a8040', '64a848', '9ccc58', 'd0e880', 'f8fcc8']; MANGOL = ['102c34', '1c4c44', '2c7448', '4c9c50', '84c45c', 'c0e478', 'f4f8b8']; STARL = ['18402c', '28683a', '449444', '78bc4c', 'acdc5c', 'd8f080', 'fcffc8']; FIGL = ['143430', '20583c', '388448', '64ac54', '9cd068', 'd0ec90', 'f8fcd0']; CACAOL = ['0e2c2c', '184c3c', '247440', '409c48', '78c050', 'b8e070', 'f0f8ac']; MANDL = ['0c2c30', '124c3c', '1c7440', '389c44', '6cc44c', 'ace45c', 'ecfc98']
LIMEF = ['24501c', '3c7c20', '68ac28', '98d038', 'c8ec60', 'ecfca4', 'ffffe4']; LYCF = ['4c0c24', '8c1c34', 'c83840', 'ec5c54', 'fc8c78', 'fcc0ac', 'fff0e4']; MANF = ['7c2420', 'c04424', 'ec7428', 'fca834', 'fcd454', 'fcf09c', 'fffce4']; STARF = ['80500c', 'b88010', 'e8b41c', 'fcdc40', 'fcf078', 'fffcb8', 'ffffec']; FIGF = ['28143c', '482058', '703478', '985494', 'c080b0', 'e0b4cc', 'fce8f0']; CACF = ['6c1c18', 'a83418', 'd86020', 'f09030', 'fcbc50', 'fce08c', 'fffad8']; MANDF = ['842408', 'c04c0c', 'f07c14', 'fca02c', 'fcc454', 'fce498', 'fffae0']
def orch(w, h, T, girth, A, pads, R, leaf, RB, sd, at, ev, ramps=None, foot=9, l=0., mix=None):  # an orchard tree. ev: it keeps its leaves in winter
    w += 16; h += 10; mv = lambda P: [(x + 8, y + 10) for x, y in P]; T = mv(T); A = [(mv(P), a, b, q) for P, a, b, q in A]; pads = [(p[0] + 8, p[1] + 10) + tuple(p[2:]) for p in pads]; e, c, f = begin(w, h); bare_ = at == 3 and not ev; X, Y = e.grid(); x0 = T[0][0]; B = boughs(e, [T[1:]] + [a[0] for a in A], pads, RB, sd, 2, tw=11) if bare_ else np.zeros_like(e.a)
    for P, a, b, q in A: B |= arm_(e, P, a, b, q, R=RB, sd=int(P[-1][0]) + sd)
    for P, w_, q in threeroots(x0, f, foot - 3, 13): B |= root_(e, P, w_ * .84, q, RB)
    B |= arm_(e, T, girth[1][0], girth, .02, R=RB, sd=sd, to=Y < f + 1.5 * np.sin(X * .7)); edge_(e, B, BL)
    if bare_: return done(e, x0, f, B, at, RTL, RB, BL, foot + 6)
    crownshade(e, B, pads, RB); R_ = (ramps or {}).get(at, R); leafage(e, pads, R_, l, sd * 10, mix=(mix or {}).get(at), **leaf)
    if at == 3: caps(e, pads, sd, h=.44); snowed(e, B & (Y > max(p[1] + p[3] for p in pads)), 0, 0); all_round(e, RTL, R, own_=(BL, ICE[1])); bed(e, x0, f + 2, foot + 7); return e
    return done(e, x0, f, B, at, RTL if at != 2 or ev else GTL, R_, BL, grass=((-17, 4), (18, 4)))
def hangs(w, h, L, f, dx=8, dy=10):  # only what hangs: f(e, x, y, number)
    e, *_ = begin(w + dx * 2, h + dy); [f(e, x + dx, y + dy, i) for i, (x, y) in enumerate(L)]; return e
BLOS = ('1c4c3c', 'c8b4b0', 'f4ece0', 'ffffff', 'fcd040')
def whites(e, x, y, i, R=BLOS, r=2):  # five petals with their shadow on the leaves below, so that one sees them from across the field
    P = [(-2, 0), (-2, -1), (-1, -2), (0, -2), (1, -2), (2, -1), (2, 0), (1, 2), (-1, 2), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1), (-1, 0), (1, 0), (0, -1)] if r > 1 else [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1)]
    e.dots([(x + a + k, y + b + 1) for a, b in P for k in (0, 1)], R[0]); e.dots([(x + a, y + b) for a, b in P], R[2 if i % 3 == 2 else 3]); e.dots([(x + a, y + b) for a, b in P if a + b > 1], R[1]); e.dots([(x, y)], R[4])
def plume(e, x, y, h, w, R, i=0):  # a spray of very small flowers: thin twigs out of one stem, each twig ends in grains. Loose, one sees leaves through it
    d = (.5, -.5, .2, -.25)[i % 4]; D, L = [], []
    for j in range(h): D.append((x + d * j * .5, y - j))
    for j in range(1, h, 2):
        k = max(1, round(w * (1 - j / h) ** .8 + .6)); r = d * j * .5
        for q in (-1, 1): g = k if (j // 2 + q + i) % 3 else k - 1; [L.append((x + r + q * t, y - j - t * .6, t, q)) for t in range(1, g + 1)]
    L += [(x + d * h * .5, y - h, 1, -1), (x + d * h * .5, y - h - 1, 1, -1)]
    e.dots([(p + 1, r + 1) for p, r, *_ in L], '1c4c3c'); e.dots(D, R[1])
    for n, (p, r, t, q) in enumerate(L): e.dots([(p, r)], R[min(5, 3 + (q < 0) + (n * 7 % 3 == 0))]); e.dots([(p, r + 1)], R[2 + (q < 0)]) if t % 2 else None
# lime: low and dense, several stems from one foot, dark shiny leaves, small thorns
LIMEP = ((36, 44, 22, 15, -.02), (78, 42, 22, 15, -.14), (58, 28, 26, 16, .04), (26, 64, 18, 12, .02), (90, 62, 18, 12, -.14), (58, 54, 27, 15, .0), (42, 74, 19, 10, .0), (76, 74, 19, 10, -.10))
def lime(at=1): return orch(116, 132, [(58, 125), (57, 104), (59, 84), (58, 50)], ((0, .2, .6, 1), (7.4, 5.2, 4, 2)), (([(56, 112), (46, 96), (34, 76)], 3.8, 1.6, .03), ([(60, 112), (70, 94), (82, 74)], 3.8, 1.6, -.12)), LIMEP, LIMEG, dict(ln=7, wd=2.1, step=4.1), BARK, 71, at, 1, {0: YOUNG})
LIMEX = ((26, 48), (44, 36), (64, 26), (80, 40), (96, 60), (34, 68), (52, 62), (70, 58), (84, 76), (48, 82), (66, 80), (20, 70), (58, 44), (92, 48))
def lime_f(): return hangs(116, 132, LIMEX, lambda e, x, y, i: (orb(e, x, y, 3.8, LIMEF, '183c14', .06 - .14 * (x > 62), 4.2, hi=1, back=1), e.dots([(x, y - 5), (x + 1, y - 5)], '2c5c28')))
def lime_b(): return hangs(116, 132, LIMEX + ((38, 28), (74, 68), (30, 58), (54, 72), (100, 68), (70, 38)), whites)
# lychee: wider than high, its branches rest on their elbows, the fruit hangs in red bunches
LYCP = ((40, 42, 27, 15, -.02), (94, 40, 27, 15, -.14), (68, 26, 31, 16, .04), (22, 62, 17, 13, .03), (114, 60, 17, 13, -.16), (52, 54, 27, 13, .02), (86, 54, 27, 13, -.08), (36, 74, 20, 10, .01), (100, 73, 20, 10, -.14), (68, 66, 26, 10, .0))
def lychee(at=1): return orch(138, 130, [(68, 123), (66, 104), (69, 90), (68, 44)], ((0, .2, .55, 1), (8.4, 6.2, 5, 2)), (([(66, 104), (50, 90), (26, 72)], 4.6, 1.6, .04), ([(70, 104), (88, 88), (110, 70)], 4.6, 1.6, -.12), ([(67, 94), (54, 72), (42, 50)], 3.8, 1.5, .03), ([(69, 92), (84, 70), (94, 48)], 3.8, 1.5, -.1)), LYCP, LYCH, dict(ln=9, wd=1.8, step=4.5), DARKB, 73, at, 0, {0: YOUNG, 2: (GOLDT, RUSTT, GOLDT, GOLDT, RUSTT, GOLDT, GOLDT, RUSTT, GOLDT, GOLDT)}, mix={2: {2: OLIVE, 5: OLIVE, 8: OLIVE}})
LYCX = ((26, 56), (48, 40), (70, 26), (94, 38), (114, 58), (38, 76), (62, 58), (86, 62), (102, 78), (66, 78))
def bunch(e, x, y, i):
    for a, b in ((-4, 2), (4, 2), (0, 0), (-2, 6), (3, 7), (0, 11)): orb(e, x + a, y + b, 2.9, LYCF, '380818', .06 - .10 * (a > 0) - .1 * (x > 76), 3.1, hi=1, back=0)
    e.dots([(x, y - 3), (x, y - 4), (x + 1, y - 5)], '7c5030')
def lychee_f(): return hangs(138, 130, LYCX, bunch)
def lychee_b(): return hangs(138, 130, LYCX + ((58, 44), (82, 48), (20, 66), (120, 68)), lambda e, x, y, i: plume(e, x, y + 2, 11, 4.4, ('4c5c24', '8c9434', 'c4c050', 'e8dc78', 'f8f0a8', 'fcfcd8', 'ffffff'), i))
# mango: a big dome, long narrow leaves in rosettes, and every fruit hangs on its own string
MANP = ((38, 46, 26, 18, -.04), (94, 44, 26, 18, -.16), (66, 28, 31, 18, .04), (24, 70, 19, 14, .02), (108, 68, 19, 14, -.16), (48, 62, 25, 15, .02), (84, 62, 25, 15, -.08), (66, 72, 24, 12, .0))
def mango(at=1): return orch(134, 146, [(66, 139), (65, 116), (67, 96), (66, 48)], ((0, .2, .55, 1), (9.4, 7, 5.6, 2)), (([(65, 114), (50, 98), (30, 80)], 4.8, 1.7, .04), ([(67, 112), (84, 96), (104, 78)], 4.8, 1.7, -.12), ([(66, 100), (54, 78), (42, 56)], 4, 1.5, .03), ([(67, 98), (80, 76), (92, 54)], 4, 1.5, -.1)), MANP, MANGOL, dict(ln=12, wd=1.7, step=5, ragged=.2), BARK, 79, at, 1, {0: (YOUNG, MANGOL, YOUNG, YOUNG, MANGOL, YOUNG, YOUNG, MANGOL)})
MANX = ((26, 66), (42, 46), (60, 30), (84, 36), (100, 54), (36, 82), (56, 68), (76, 62), (92, 80), (66, 86), (112, 76))
def mango1(e, x, y, i):  # fat above, a small beak below, red cheek to the sun
    d = 1 if i % 2 else -1; X, Y = e.grid(); u, v = X - x - d * .10 * (Y - y), Y - y; m = (u / 4.4) ** 2 + (v / 6.2) ** 2 < 1; e.dots([(x, y - 7 - k) for k in range(5)], '6c8c3c'); e.paint(m, .74 - .30 * (v < u * d * .5 - 1) - .10 * u / 3 - .05 * v / 3 - .08 * (x > 76), MANF, CUT, line=None); rim(e, m, '40101c'); e.dots([(x - 2, y - 3), (x - 2, y - 2)], MANF[6])
def mango_f(): return hangs(134, 146, MANX, mango1)
def mango_b(): return hangs(134, 146, MANX + ((52, 48), (70, 44), (18, 76), (108, 66)), lambda e, x, y, i: plume(e, x, y + 3, 14, 4.8, ('7c3430', 'b85c4c', 'e08c6c', 'f4b48c', 'fcd4b0', 'fcecd4', 'fff8ec'), i))
# coconut: the short kind that gardens have, its nuts hang where a child can touch them
def coconut(at=1, nuts=None):
    e, c, f = begin(138, 150); P = [(68, f + 1), (70, 120), (67, 88), (69, 62)]; palmstem(e, P, 5.4, 4.2, .0, BARK, 83); edge_(e, e.a.copy(), BL); tufts(e, ((57, f + 3, 4), (81, f + 3, 3))) if at != 3 else bed(e, 68, f + 2, 15); crown_p(e, 69, 60, at, None, 1.02, 201); all_round(e, RTL, PALM, own_=(BL,)); return e
def coconut_f(): return hangs(138, 150, ((60, 66), (78, 67), (65, 71), (74, 73), (69, 66), (58, 74), (81, 76)), lambda e, x, y, i: orb(e, x, y, 5 - .5 * (i > 4), (NUT, GNUT)[i in (2, 4, 6)], ('2a1218', '18301c')[i in (2, 4, 6)], .06 - .08 * (x > 70), 5.3 - .5 * (i > 4), hi=1, back=1), 0, 0)
def coconut_b(): return hangs(138, 150, ((58, 62), (80, 62), (64, 70), (76, 71)), lambda e, x, y, i: [e.dots([(x + (1 if x > 69 else -1) * (k * .7 + j), y + k * .6 + j * (1.5 - .1 * k) + g)], ('8c7434', 'fcf0b0', 'f4dc8c', 'd8bc64')[(k + j) % 3 + 1 if g < 2 else 0]) for g in (2, 1, 0) for j in range(4) for k in range(11 - j)], 0, 0)
# starfruit: slender, feathers of leaves that fold up at night, yellow fruit with five edges
STARP = ((38, 40, 20, 14, .0), (78, 38, 20, 14, -.14), (58, 24, 23, 14, .05), (28, 62, 17, 12, .03), (88, 60, 17, 12, -.14), (58, 48, 24, 14, .01), (44, 76, 18, 10, .0), (74, 74, 18, 10, -.1))
def starfruit(at=1): return orch(116, 148, [(58, 141), (60, 116), (56, 92), (58, 42)], ((0, .2, .55, 1), (7, 4.8, 3.8, 1.8)), (([(58, 104), (46, 88), (32, 70)], 3.4, 1.4, .04), ([(58, 100), (72, 86), (86, 68)], 3.4, 1.4, -.12), ([(57, 88), (48, 66), (40, 48)], 3, 1.4, .03), ([(57, 86), (68, 64), (76, 46)], 3, 1.4, -.1)), STARP, STARL, dict(ln=5, wd=1.7, step=3.3), PALEB, 89, at, 0, {0: YOUNG, 2: GOLDT}, 8, -.03, {2: {1: OLIVE, 4: RUSTT, 5: OLIVE, 7: RUSTT}})
STARX = ((28, 58), (42, 42), (58, 26), (76, 40), (90, 60), (48, 62), (66, 56), (40, 80), (60, 78), (78, 78))
def star1(e, x, y, i):  # fat in the middle, pointed below, hanging a little askew. Three of its five edges are seen, with deep valleys between them
    X, Y = e.grid(); d = (.22, -.18, .10)[i % 3]; v = Y - y; u = X - x - .5 - d * v; t = np.clip((v + 7) / 14.5, 0, 1); w = 5.2 * np.clip(np.sin(t ** .8 * np.pi), 0, 1) ** .7; q = u / np.maximum(w, 1); m = (np.abs(u) < w) & (np.abs(v) < 7.4); e.dots([(x - round(d * 8), y - 8), (x - round(d * 9), y - 9), (x - round(d * 9), y - 10)], '6c9438'); e.paint(m, np.select([q < -.42, q < -.24, q < .22, q < .42], [.62, .30, .82, .26], .46) - .09 * (x > 74) - .05 * v / 4, STARF, CUT, line=None); rim(e, m, '4c2c0c'); e.dots([(x + round(d * 7), y + 7)], 'a4b43c')
def starfruit_f(): return hangs(116, 148, STARX, star1)
def starfruit_b(): return hangs(116, 148, STARX + ((34, 68), (50, 36), (70, 68), (84, 50), (56, 50)), lambda e, x, y, i: [whites(e, x + a, y + b, i, ('3c1c44', 'b8447c', 'f098bc', 'fcc4d8', 'fff8fc'), 1) for a, b in ((0, 0), (4, 2), (-4, 2), (1, 5))])
# fig: smooth grey arms like a candlestick, few leaves, each as big as a hand
FIGP = ((32, 48, 22, 15, .0), (94, 46, 22, 15, -.14), (62, 30, 26, 16, .05), (24, 72, 17, 12, .02), (102, 70, 17, 12, -.14), (48, 62, 20, 13, .02), (78, 60, 21, 13, -.08))
def figtree(at=1): return orch(126, 140, [(62, 133), (61, 114), (63, 98), (62, 46)], ((0, .2, .55, 1), (8, 6, 4.6, 2)), (([(61, 116), (42, 104), (26, 84)], 4.6, 1.8, .04), ([(63, 114), (84, 102), (102, 82)], 4.6, 1.8, -.12), ([(62, 104), (46, 84), (34, 60)], 4, 1.7, .03), ([(63, 102), (80, 82), (92, 58)], 4, 1.7, -.1)), FIGP, FIGL, dict(ln=12, wd=4, step=6.6, ragged=.12), PALEB, 97, at, 0, {0: YOUNG, 2: GOLDT}, 9, -.05, {2: {1: RUSTT, 3: OLIVE, 5: OLIVE}})
FIGX = ((30, 54), (48, 42), (66, 28), (84, 42), (100, 58), (38, 72), (56, 68), (76, 66), (22, 78), (104, 78))
def fig1(e, x, y, i): X, Y = e.grid(); v = Y - y; w = 4.4 * np.clip(np.sin(np.clip((v + 6.5) / 11.5, 0, 1) ** 1.25 * np.pi), 0, 1) ** .6; m = (np.abs(X - x) < w) & (np.abs(v) < 6.5); e.paint(m, .60 - .11 * (X - x) / 1.6 + .10 * (v < -4) - .04 * v / 3 - .08 * (x > 70), FIGF, CUT, line=None); rim(e, m, '180c28'); e.dots([(x - 2, y), (x - 2, y + 1)], FIGF[5]); e.dots([(x, y - 6), (x, y - 7)], '6c8c44')
def figtree_f(): return hangs(126, 140, FIGX, fig1)
def figtree_b(): return hangs(126, 140, FIGX + ((58, 48), (90, 66)), lambda e, x, y, i: orb(e, x, y, 2.4, LIMEF, '20481c', .0, 2.8, hi=1, back=0))
# cacao: the pods do not hang on the twigs, they sit on the trunk itself. New leaves are red and hang like wet cloth
CACP = ((34, 40, 23, 15, .0), (82, 38, 23, 15, -.14), (58, 24, 27, 15, .05), (22, 58, 16, 11, .02), (94, 56, 16, 11, -.14), (58, 48, 28, 13, .01))
def cacao(at=1): return orch(118, 144, [(56, 137), (58, 114), (55, 88), (58, 40)], ((0, .2, .6, 1), (8.4, 6.4, 5.4, 2)), (([(56, 86), (42, 70), (26, 58)], 4, 1.6, .04), ([(58, 84), (74, 68), (92, 56)], 4, 1.6, -.12), ([(56, 78), (46, 60), (36, 44)], 3.4, 1.5, .03), ([(58, 76), (70, 58), (80, 42)], 3.4, 1.5, -.1)), CACP, CACAOL, dict(ln=14, wd=2.9, step=6, ragged=.16), DARKB, 101, at, 1, {0: (CACAOL, CACAOL, YOUNG, CACAOL, CACAOL, CACAOL)}, 9, -.02, {0: {0: RUSTT, 2: RUSTT, 4: RUSTT}})
CACX = ((49, 78), (66, 84), (50, 99), (64, 106), (53, 118), (40, 66), (76, 66))
def pod1(e, x, y, i): R = (CACF, STARF, LYCF)[i % 3]; X, Y = e.grid(); v = Y - y; w = 4.5 * np.clip(np.sin(np.clip((v + 7.5) / 15, 0, 1) ** .85 * np.pi), 0, 1) ** .7; m = (np.abs(X - x) < w) & (np.abs(v) < 7.5); q = (X - x) / np.maximum(w, 1); e.dots([(x, y - 8), (x, y - 9)], '7c5030'); e.paint(m, .66 - .24 * q + .10 * np.cos(q * 8) - .03 * v / 3, R, CUT, line=None); rim(e, m, '341018')
def cacao_f(): return hangs(118, 144, CACX, pod1)
def cacao_b(): return hangs(118, 144, ((53, 76), (60, 82), (52, 92), (62, 98), (55, 108), (60, 116), (52, 122), (44, 68), (70, 68)), lambda e, x, y, i: [whites(e, x + a, y + b, i, ('341420', 'e0a4b0', 'f8dce0', 'ffffff', 'e85c78'), 1) for a, b in ((0, 0), (4, 1))])
# mandarin: clipped round like a ball, and in the middle of winter it is full of small suns
MDP = ((40, 42, 21, 16, .0), (78, 40, 21, 16, -.13), (59, 28, 25, 16, .05), (33, 64, 18, 14, .02), (85, 62, 18, 14, -.14), (59, 54, 26, 16, .01), (48, 78, 18, 10, .0), (71, 77, 18, 10, -.1))
def mandarin(at=1): return orch(118, 134, [(59, 127), (58, 108), (60, 90), (59, 50)], ((0, .2, .6, 1), (7.4, 5.4, 4.4, 2)), (([(58, 104), (48, 92), (38, 78)], 3.6, 1.5, .03), ([(60, 104), (70, 92), (82, 76)], 3.6, 1.5, -.12)), MDP, MANDL, dict(ln=7, wd=1.9, step=4), BARK, 103, at, 1, {0: (YOUNG, MANDL, YOUNG, YOUNG, MANDL, YOUNG, MANDL, YOUNG)})
MDX = ((30, 54), (42, 38), (59, 24), (76, 36), (90, 56), (36, 72), (50, 56), (66, 48), (80, 70), (48, 82), (66, 72), (60, 88), (24, 66), (92, 70))
def sun1(e, x, y, i): orb(e, x, y, 4.6, MANDF, '4c1408', .08 - .12 * (x > 66), 4.3, hi=1, back=1); e.dots([(x, y - 5), (x - 1, y - 5)], '2c6c34'); e.dots([(x + 1, y - 6), (x + 2, y - 6), (x + 3, y - 5)], '58a840')
def mandarin_f(): return hangs(118, 134, MDX, sun1)
def mandarin_b(): return hangs(118, 134, MDX + ((54, 40), (72, 58), (42, 64), (84, 46)), whites)
# ---- the young ones: five steps in thirteen days. 0 a seed has opened, 1 a whip with a few leaves, 2 tied to a stick so the wind does not bend it, 3 the first small crown, 4 as high as a person
HOW = dict(lime=(LIMEG, 7, 2.1, BARK), lychee=(LYCH, 9, 1.8, DARKB), mango=(MANGOL, 11, 1.7, BARK), coconut=None, starfruit=(STARL, 5, 1.7, PALEB), figtree=(FIGL, 10, 3.6, PALEB), cacao=(CACAOL, 11, 2.6, DARKB), mandarin=(MANDL, 7, 1.9, BARK), wild=(JUNG, 8, 2.4, BARK))  # wild: what comes up where a tree was
def leaf_at(e, x, y, a, ln, wd, R, l):  # one leaf on its own, a in radians
    for u, v, t in leaf_(np.degrees(a), ln, wd): e.dots([(round(x) + u, round(y) + v)], R[int(np.clip(round((.56 + l + .17 * t) * 6), 1, 6))])
def sized(R, at, n): return R if at != 2 else (GOLDT, RUSTT, GOLDT)[n % 3]
def young(name, s, at=1):
    H = HOW[name]; w, h = (44, 56, 64, 72, 84)[s], (40, 58, 78, 92, 106)[s]; e, c, f = begin(w, h)
    if name == 'coconut':  # a coconut that lies on the sand, and out of its eye comes a leaf
        if s > 1: palmstem(e, [(c, f + 1), (c + 1, f - (0, 0, 6, 14, 24)[s] // 2), (c, f - (0, 0, 6, 14, 24)[s])], 4 + s * .3, 3.6, .0, BARK, 11); edge_(e, e.a.copy(), BL)
        else: orb(e, c - 3, f - 3, 5.4, NUT, '2a1218', .04, 4.6, hi=1, back=1)
        y = f - (5, 6, 8, 16, 26)[s]
        k = (.24, .36, .44, .52, .64)[s]; crown_p(e, c, y, at if at == 3 else 1, None, k, 41 + s); tufts(e, ((c - 9, f + 3, 3), (c + 10, f + 3, 3))); all_round(e, RTL, PALM, own_=(BL, '2a1218')); return e
    R, ln, wd, RB = H; top = f - (12, 30, 50, 56, 66)[s]
    if s >= 2: e.paint((np.abs(e.grid()[0] - (c + 7)) < 1.6) & (e.grid()[1] > f - (0, 0, 40, 46, 50)[s]) & (e.grid()[1] < f + 2), .74 - .3 * (e.grid()[0] > c + 7), BARK, CUT, line=None); rim(e, (np.abs(e.grid()[0] - (c + 7)) < 1.6) & (e.grid()[1] > f - (0, 0, 40, 46, 50)[s]) & (e.grid()[1] < f + 2), BL)
    B = arm_(e, [(c, f + 2), (c - 1, (f + top) / 2), (c, top)], (1.3, 1.5, 2, 2.6, 3.2)[s], (1, 1, 1.1, 1.3, 1.5)[s], .04, R=RB, sd=7); edge_(e, B, BL)
    if s >= 2: q = f - 26; e.dots([(c + k, q + (k > 3)) for k in range(-2, 9)], 'f0e0b0'); e.dots([(c + k, q + 1 + (k > 3)) for k in range(-2, 9)], 'b08c58')
    if at == 3 and name in ('lychee', 'starfruit', 'figtree', 'wild'):  # asleep: a whip with buds and a few twigs, snow in every fork
        L = (((1, 4, 5), (-1, 3, 4)), ((1, 5, 5), (-1, 9, 6), (1, 14, 5)), ((-1, 3, 5), (1, 9, 7), (-1, 15, 8), (1, 21, 6)), ((-1, 2, 9), (1, 6, 12), (-1, 13, 14), (1, 18, 13)), ((-1, 2, 11), (1, 6, 14), (-1, 12, 18), (1, 18, 19), (-1, 24, 15), (1, 29, 11)))[s]; B2 = np.zeros_like(e.a)
        for d, k, g in L: P_ = [(c, top + k + 3), (c + d * g * .5, top + k - g * .22), (c + d * g * .95, top + k - g * .85)]; B2 |= arm_(e, P_, 1.1 + s * .12, .7, .04 if d < 0 else -.1, R=RB, sd=k); [e.dots([(P_[1][0] + d * j * .5 * v, P_[1][1] - j)], RB[3 + (d < 0)]) for v in ((1,) if s < 3 else (-.3, 1.7)) for j in range(1, 3 + s)]
        edge_(e, B2, BL); snowed(e, B2, 0, 0)
        e.dots([(c - 1, top - 1), (c, top - 2), (c + 1, top - 1)], 'ffffff'); all_round(e, RTL, R, own_=(BL, ICE[1])); bed(e, c + 2, f + 2, 7 + s); return e
    if s < 3:
        n = (4, 9, 15)[s]
        for i in range(n):
            t = i / max(n - 1, 1); y = top + (1 - t) * (f - top) * (.45, .66, .62)[s]; d = -1 if i % 2 else 1; a = -np.pi / 2 + d * (1.25 - .55 * t + .2 * np.sin(i * 2.3)); L = ln * (.8 + .35 * (1 - t)) * (1 + .1 * s); leaf_at(e, c + d * .6, y, a, L, wd * 1.1, sized(R, at, i), (.02 if d < 0 else -.10) + .06 * t)
        leaf_at(e, c, top + 2, -np.pi / 2 - .15, ln * .9, wd, sized(R, at, 1), .10)
    else:
        P = ((c - 9, top + 8, 13, 10, .0), (c + 9, top + 7, 13, 10, -.14), (c, top - 3, 14, 10, .05), (c, top + 15, 15, 9, -.02)) if s == 3 else ((c - 13, top + 9, 15, 12, .0), (c + 13, top + 8, 15, 12, -.14), (c, top - 4, 18, 12, .05), (c - 7, top + 20, 15, 9, .0), (c + 9, top + 19, 15, 9, -.1)); crownshade(e, B, P, RB); leafage(e, P, tuple(sized(R, at, i) for i in range(len(P))) if at == 2 else R, .0, 31 + s, ln=ln * .92, wd=wd, step=3.6 + ln * .12)
    if at == 3:
        if s > 2: caps(e, P, 31 + s, h=.5)
        else:
            A = e.a.copy(); sky = A & ~np.roll(A, 1, 0) & (e.grid()[1] < f - 4) & (np.sin(e.grid()[0] * 1.3 + e.grid()[1] * .7) > -.5); e.c[sky] = rgb('ffffff'); k = np.roll(sky, 1, 0) & A & ~sky; e.c[k] = rgb('ccdcf4')
        all_round(e, RTL, R, own_=(BL, ICE[1])); bed(e, c + 2, f + 2, 7 + s); return e
    tufts(e, ((c - 8, f + 3, 3), (c + 11, f + 3, 3))); all_round(e, RTL if at != 2 else GTL, R, own_=(BL,)); return e
ORCH = ('lime', 'lychee', 'mango', 'coconut', 'starfruit', 'figtree', 'cacao', 'mandarin')
for n_ in ORCH:
    for s_ in (0, 2, 3): globals()[f'{n_}_{s_}'] = (lambda g, k: lambda: g(k))(globals()[n_], s_)
def both(a, b):  # for looking: the tree with what hangs on it
    a.c[b.a] = b.c[b.a]; a.a |= b.a; return a
def seen(i, s=1, k=0): return both(globals()[ORCH[i]](s), globals()[ORCH[i] + '_' + 'fb'[k]]())
def yrow(i, at=1):  # for looking: all five steps in one picture
    L = [young(ORCH[i], s, at) for s in range(5)]; e = Easel(sum(q.w for q in L), max(q.h for q in L)); x = 0
    for q in L: e.c[e.h - q.h:, x:x + q.w] = q.c; e.a[e.h - q.h:, x:x + q.w] = q.a; x += q.w
    return e
def four(i):  # for looking: spring in flower, summer, autumn, winter
    L = [seen(i, 0, 1), seen(i, 1), globals()[ORCH[i] + '_2'](), globals()[ORCH[i] + '_3']()]; e = Easel(sum(q.w for q in L), max(q.h for q in L)); x = 0
    for q in L: e.c[e.h - q.h:, x:x + q.w] = q.c; e.a[e.h - q.h:, x:x + q.w] = q.a; x += q.w
    return e
