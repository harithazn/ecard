# What you carry home from the field: the harvest of every crop, as it lies in the bag (26 x 26 dots). Colours come from the plant itself, so the fruit in the bag is the fruit on the bed
from stone import *
import bokchoy, longbean, okra, chili, eggplant, cucumber, pumpkin, sweetpotato, yam, corn, tomato, carrot, cabbage, garlic, soybean, peanut, rice, pineapple, melon, strawberry, passionfruit, banana, roselle, grapes, sugarcane, coffee, tea, vanilla, ginger, mint, hibiscus, sunflower, butterflypea, cosmos, cotton, moonfruit, emberfruit, stormberry, ghostpepper, firstseed, potato, wheat, blueberry, lavender, tulip, artichoke, snowlotus, bellflower, glasspear, candycloud, clockmelon, starfall, orchard
def smooth(P, n=10, shut=1):  # a soft line through points
    P = [np.array(p, float) for p in P]; k = len(P); O = []
    for i in range(k if shut else k - 1):
        a, b, c, d = (P[(i - 1) % k], P[i], P[(i + 1) % k], P[(i + 2) % k]) if shut else (P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, k - 1)])
        for t in np.linspace(0, 1, n, endpoint=False): O.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return O if shut else O + [P[-1]]
def inside(e, P):
    X, Y = e.grid(); m = np.zeros(X.shape, bool)
    for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
        if y0 != y1: m ^= ((y0 > Y) != (y1 > Y)) & (X < (x1 - x0) * (Y - y0) / (y1 - y0) + x0)
    return m
def depth(m):  # how far each dot lies from the edge. Only the piece itself is measured, and only against the dots right beside it: the nearest outside dot is always one of those
    o = np.zeros(m.shape); ys, xs = np.nonzero(m)
    if not len(ys): return o
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; q = np.pad(m[y0:y1, x0:x1], 1); r = ~q & (np.roll(q, 1, 0) | np.roll(q, -1, 0) | np.roll(q, 1, 1) | np.roll(q, -1, 1)); b, a = np.nonzero(r); ys, xs = ys - y0 + 1, xs - x0 + 1; d = np.empty(len(ys))
    for i in range(0, len(ys), 4000): d[i:i + 4000] = ((xs[i:i + 4000, None] - a) ** 2 + (ys[i:i + 4000, None] - b) ** 2).min(1)
    o[ys + y0 - 1, xs + x0 - 1] = np.sqrt(d); return o
def lay(e, m, L, R, line, cuts=None, part=.62):  # one part: no black line inside the thing. Where it lies over something, that thing gets dark along the edge; the outer line comes at the very end and takes its colour from the part it runs along
    if not hasattr(e, 'own'): e.own = np.zeros((e.h, e.w, 3), int)
    b = grow1(m) & ~m & e.a; b |= np.roll(b, 1, 0) & np.roll(m, 2, 0) & ~m & e.a if part > .8 else b; e.c[b] = (e.c[b] * (1 - part) + np.array(rgb(line)) * part).astype(int); e.paint(m, L, R, cuts or CUT, line=None); e.own[m] = rgb(line); return m
def outline(e):
    o = grow1(e.a) & ~e.a; C = np.zeros((e.h, e.w, 3)); n = np.zeros((e.h, e.w))
    if not hasattr(e, 'own'): e.own = np.zeros((e.h, e.w, 3), int)
    z = e.a & (e.own.sum(-1) == 0); e.own[z] = (e.c[z] * np.array([.24, .22, .34]) + 6).astype(int)  # single dots: their own colour, very dark
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a = np.roll(np.roll(e.a & (e.own.sum(-1) > 0), dy, 0), dx, 1); k = o & a & (n == 0); C[k] = np.roll(np.roll(e.own, dy, 0), dx, 1)[k]; n[k] = 1
    e.c[o] = C[o].astype(int); e.a |= o
# a body with any outline: it rises from its edge like a cushion; the light comes from the upper left. r: how soon it is flat. own: more light and dark (a pattern) on top
def body(e, P, R, line, l=0., r=5., own=0, cuts=None, soft=10, cast_=(), m=None, tall=1., raw=0, part=.62):
    m = inside(e, P if raw else smooth(P, soft)) if m is None else m; d = depth(m); q = np.clip(d / r, 0, 1); z = np.sqrt(1 - (1 - q) ** 2) * r * tall; z = (z + np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1)) / 5; gy, gx = np.gradient(z); n = np.sqrt(gx ** 2 + gy ** 2 + 1); N = np.dstack([-gx, -gy, np.ones_like(gx)]) / n[..., None]
    lay(e, m, .5 + .46 * (N @ SUN - SUN[2]) + .1 * SUN[2] + l + own, R, line, cuts, part); return m
def tube(e, P, w, R, line, l=0., own=None, cuts=None, cast_=(), soft=12, part=.62):  # a round stalk along a line; w: one width or several
    Q = np.array(smooth(P, soft, 0)); X, Y = e.grid(); W = np.interp(np.linspace(0, 1, len(Q)), np.linspace(0, 1, len(np.atleast_1d(w))), np.atleast_1d(w)); D = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]) / W; i = D.argmin(-1); m = D.min(-1) < 1; T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; nx, ny = X - Q[i, 0], Y - Q[i, 1]; s = (nx * -.55 + ny * -.83) / W[i]
    lay(e, m, .54 + .3 * s + l + (own(i / len(Q), (nx * -T[i, 1] + ny * T[i, 0]) / W[i]) if own else 0), R, line, cuts, part); return m
def blade_(e, x, y, ln, w, a, R, line, l=0., part=.62, mid=None, bend=0.):  # one small pointed leaf without a line of its own, light along its middle
    X, Y = e.grid(); ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a)); u = ((X - x) * ca + (Y - y) * sa) / ln; v = -(X - x) * sa + (Y - y) * ca; v = v - bend * np.clip(u, 0, 1) ** 2; ed = w * np.sin(np.pi * np.clip(u, 0, 1) ** .6) ** .8; m = (u > -.02) & (u < 1) & (np.abs(v) < np.maximum(ed, .5)); up = -(ca * np.sign(v) * .8 - sa * np.sign(v) * .5); lay(e, m, .52 + l + .15 * up - .1 * u, R, line, part=part)
    if mid: e.c[m & (np.abs(v) < .5) & (u > .1) & (u < .75)] = rgb(mid)
    return m
def bag(f):  # what flies or shines (e.late) gets no dark line
    def g(): e = Easel(26, 26); e.late = []; f(e); outline(e); [e.dots(p, c) for p, c in e.late]; return e.image()
    return g
def spark(e, *P): e.late += [([(x, y)], c) for x, y, c in P]
def line_(e, P, col, soft=10): e.dots(smooth(P, soft, 0), col)

def bok_choy(e):  # a whole head: spoon leaves above, fat white stalks that clasp each other, the foot cut off
    G, GL, C, CL = bokchoy.G, bokchoy.GL, bokchoy.C, bokchoy.CL; X, Y = e.grid(); pk = .07 * np.sin(X * 1.9 + Y * .8) * np.sin(Y * 1.7 - X * .5)
    for P, l, rib in (([(9, 12), (8.6, 6), (10, 2.4), (13.4, 1.2), (17, 3), (17.6, 7), (17, 12)], -.16, None), ([(7.6, 14), (3.4, 12.4), (1.2, 9), (1.6, 5.4), (4, 3.6), (5, 1.8), (8.6, 2.6), (10.4, 6), (10.6, 12)], .07, ((8.8, 14), (7, 9.6), (5.2, 5.6))), ([(15.6, 13), (15.4, 8), (17, 3.6), (20.4, 2), (22, 3.4), (24.4, 5.4), (24.8, 9), (22.4, 12), (18.6, 14)], -.05, ((17.4, 14), (19.4, 9.4), (20.8, 5.8)))):
        body(e, P, G, GL, l, 3.4, pk)
        if rib: line_(e, rib, C[2]); [line_(e, [(rib[1][0] + d, rib[1][1] + k), (rib[1][0] + d * 2.4, rib[1][1] + k - 1.6)], G[4 if l > 0 else 3]) for d in (-1, 1) for k in (-1.4, 1.2)]
    for P, l in (([(6.4, 11), (9.4, 11.6), (12, 17), (12, 23.6), (8.8, 24.2), (5.2, 21), (4.6, 16)], .04), ([(19.6, 11), (16.6, 11.6), (14, 17), (14, 23.6), (17.2, 24.2), (20.8, 21), (21.4, 16)], -.12)): body(e, P, C, CL, l, 4)
    body(e, [(9.8, 12.6), (8.4, 9), (9.6, 6), (11.6, 6.4), (13, 5), (15, 6.2), (17, 6), (17.6, 9), (16.4, 12.8), (13, 14)], G, GL, .05, 3.4, pk); body(e, [(12.2, 9), (13.8, 9), (15.4, 12), (17.6, 16), (17.8, 21), (15.4, 24.4), (10.6, 24.4), (8.2, 21), (8.4, 16), (10.6, 12)], C, CL, .05, 5)
    for x in (11.4, 13.4, 15.4): line_(e, [(13 + (x - 13) * .6, 14), (x, 17), (x, 21)], C[3])
    e.dots([(13, 7), (13, 8), (12, 8)], C[2]); line_(e, [(10.8, 23.6), (15, 23.6)], C[1])
def long_bean(e):  # a handful of beans as long as an arm, folded once and tied with a strip of leaf
    G, B, BL = longbean.G, longbean.B, longbean.BL; sw = lambda t, v: .07 * np.cos(t * 62) * (np.abs(v) < .8)
    for P, l in (([(19, 3), (22.6, 8), (20, 14), (14, 17), (19, 23)], -.12), ([(7, 3.6), (3.4, 9), (5, 15), (12, 17), (7, 23.4)], -.04), ([(15, 3), (19.4, 7.4), (17.4, 13.6), (13, 17), (16, 23.6)], -.02), ([(9.8, 3), (6.4, 8), (8.4, 13.6), (13, 17), (10.4, 23.6)], .07), ([(9.6, 3.6), (13, 2.9), (15.6, 6.4), (14.4, 12), (12.8, 17), (13.4, 22.6)], .06)): tube(e, P, 1.75, B, BL, l, sw)
    tube(e, [(8.4, 16.8), (13, 18), (17.8, 16.6)], 1.7, KRAFT, KRL, .12); e.dots([(18, 18), (19, 19), (19, 18), (20, 20)], KRAFT[3]); e.dots([(18, 19), (19, 20)], KRL)
def okra_(e):  # two pods with five ribs, a third one cut across: a pale star with seeds
    G, K, KL, Y_ = okra.G, okra.K, okra.KL, okra.Y_; rb = lambda t, v: .14 * np.cos(v * 7.6) - .02
    for P, l in (([(17, 5), (21.6, 10), (23.6, 17)], -.07), ([(6.4, 5), (11, 12), (11, 24)], .06)): tube(e, P, [2.6, 3.6, 3.4, 2.4, .7], K, KL, l, rb)
    for x, y, l, a in ((16.6, 4.8, -.05, -56), (6, 4.8, .06, -50)):
        ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a)); q = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca); body(e, [q(-1, 3), q(1.4, 0), q(-1, -3), q(-2.6, -1), q(-1.4, 0), q(-2.6, 1)][::-1] if 0 else [(x - 2.8, y + .6), (x - 1, y - 2.2), (x + 2, y - 1.6), (x + 2.6, y + .8), (x, y + 1.6)], G, okra.GL, l + .05, 2); tube(e, [(x - .4, y - 1), (x - 2.4, y - 3)], 1.1, G, okra.GL, .1)
    c, d = 18, 18.4; X, Y = e.grid(); a = np.arctan2(Y - d, X - c) + 1.57; r = np.hypot(X - c, (Y - d) * 1.05); m = r < 5.9 + .55 * np.cos(a * 5); lay(e, m, .66 - .04 * (X - c), K, KL, part=.8); inn = r < 4.7 + .5 * np.cos(a * 5); e.c[inn] = rgb('f4fac4')
    for i in range(5): t = i * 2 * np.pi / 5 - 1.57 + .63; e.dots([(c + 2.9 * np.cos(t), d + 2.8 * np.sin(t)), (c + 2. * np.cos(t), d + 1.9 * np.sin(t))], K[4]); e.dots([(c + 2.9 * np.cos(t), d + 2.8 * np.sin(t))], 'fffff4')
    e.dots([(c, d), (c - 1, d), (c, d - 1)], K[5]); e.dots([(c - 1, d - 1)], 'fffff4')
def red_chili(e):  # three that hang together: two ripe, one still green at the tip
    R, RL, L_, LL = chili.R, chili.RL, chili.L_, chili.LL
    for P, w, l in (([(15, 7), (21, 11), (23, 17), (21, 23.4)], [2.6, 3, 2.3, .6], -.10), ([(11.6, 7), (6, 12), (4.4, 18), (6.6, 24)], [2.6, 3, 2.3, .6], .05), ([(13.4, 8), (14.8, 14), (13.4, 20), (11, 25)], [2.9, 3.3, 2.5, .7], .03)):
        i = tube(e, P, w, R, RL, l); Q = smooth(P, 12, 0); e.dots([(x - w[1] * .42, y - .4) for x, y in Q[7:17]], R[5]); e.dots([(x - w[1] * .42, y - .4) for x, y in Q[9:12]], R[6])
    for x, y, a in ((15.6, 7, -20), (11, 7, 20), (13.4, 7.4, 0)): body(e, [(x - 2.7, y - 1.4), (x, y - 2.6), (x + 2.7, y - 1.4), (x + 2, y + 1.3), (x, y + .5), (x - 2, y + 1.3)], L_, LL, .02 - (x - 13) * .03, 2)
    for P in ([(15.6, 5), (15, 2.6), (13, 1)], [(11, 5), (11.6, 2.8), (13, 1)], [(13.3, 5), (13.2, .6)]): tube(e, P, 1.05, L_, LL, .12)
def eggplant_(e):  # one fat, one behind; skin like polished leather
    P_, PL, G, GL = eggplant.P, eggplant.PL, eggplant.G, eggplant.GL
    for P, sh, l, x in (([(15, 8), (19, 7), (22.6, 11), (24.4, 16), (23, 21), (19.4, 22.6), (15, 20), (13, 13)], [(21, 10.6), (22.6, 14), (22.8, 17)], -.08, 17.4), ([(5.6, 9), (10, 7), (13.4, 11), (16.4, 17), (15, 22.4), (9.6, 24.6), (4, 22), (2.6, 16), (3.6, 11.6)], [(6, 11), (4.6, 14.6), (5, 18)], .02, 8.6)):
        body(e, P, P_, PL, l, 6); line_(e, sh, P_[5] if l > 0 else P_[3]); e.dots(smooth(sh, 10, 0)[4:11], P_[6]) if l > 0 else None; s = 1 if l < 0 else -1
        body(e, [(x - 4.4, 8.6), (x - 2.6, 5.2), (x, 4.2), (x + 2.6, 5.2), (x + 4.4, 8.4), (x + 3, 9.4), (x + 1.8, 8.4), (x + .6, 11.6), (x - .6, 11.6), (x - 1.6, 8.4), (x - 3, 9.6)], G, GL, .04 + l, 2.6, raw=1); tube(e, [(x, 5.4), (x + s * .4, 3.4), (x + s * 2.4, 2.4)], 1.3, G, GL, .1 + l)
def cucumber_(e):  # a whole one with bumps and pale stripes, two slices leaning on it
    G, C, CL = cucumber.G, cucumber.C, cucumber.CL; st = lambda t, v: .15 * (np.abs((v * 2.1) % 1 - .5) < .2) * (t > .3) - .02
    i = tube(e, [(4.4, 15), (9, 9.4), (15.6, 5.8), (21.6, 5)], [2.6, 4.1, 4.3, 3.8, 2.4], C, CL, .03, st); tube(e, [(22.6, 4.4), (24, 2.4)], 1.1, G, cucumber.GL, .1); e.dots([(7, 9), (11, 7), (15, 4), (19, 3), (12, 10), (17, 7)], C[6]); e.dots([(8, 10), (12, 8), (16, 5), (20, 4), (13, 11), (18, 8)], C[1])
    for x, y, rx, ry in ((18.6, 17.4, 5.6, 5.4), (9.4, 18.6, 6, 5.8)):
        X, Y = e.grid(); d = np.hypot((X - x) / rx, (Y - y) / ry); m = d < 1; lay(e, m, .5 + .12 * (x - X) / rx, C, CL, part=.8); e.c[(d < .88)] = rgb(C[5]); e.c[(d < .72)] = rgb('eefac8'); e.c[(d < .72) & (X + Y > x + y + 3)] = rgb('d6eca4'); e.c[d < .34] = rgb('d8efa0')
        for a in np.linspace(.3, 2 * np.pi + .3, 7)[:-1]: e.dots([(x + rx * .44 * np.cos(a), y + ry * .44 * np.sin(a)), (x + rx * .56 * np.cos(a), y + ry * .56 * np.sin(a))], 'b4d472'); e.dots([(x + rx * .5 * np.cos(a), y + ry * .5 * np.sin(a))], 'fffff0')
def disc(e, x, y, rx, ry, R, line, l=0., a=0, part=.8):  # a cut face: gives how far each dot is from its middle
    X, Y = e.grid(); ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a)); d = np.hypot(((X - x) * ca + (Y - y) * sa) / rx, (-(X - x) * sa + (Y - y) * ca) / ry); lay(e, d < 1, .5 + .1 * (x - X) / rx - .08 * (Y - y) / ry + l, R, line, part=part); return d
def pumpkin_(e):  # wide and heavy, its ribs swell, the stem has a knee and one curl
    O, OL, G, GL = pumpkin.O, pumpkin.OL, pumpkin.G, pumpkin.GL
    for x, w, h, l in ((4.9, 4, 7.4, -.02), (21.1, 4, 7.4, -.22), (8.6, 4.6, 8.8, .06), (17.6, 4.6, 8.8, -.12), (13.1, 4.4, 9.4, .04)): body(e, [(x + w * np.cos(a), 15.6 + h * np.sin(a) * (1 if np.sin(a) > 0 else .92)) for a in np.linspace(0, 2 * np.pi, 20)[:-1]], O, OL, l, 4.4, part=.5)
    e.dots([(4, 11), (4, 12), (8, 9), (7, 10), (7, 11), (12, 8), (12, 9)], O[6]); e.dots([(x, 24) for x in range(10, 16)], O[1])
    body(e, [(9.4, 8), (11, 6.4), (13, 7), (15.4, 6.4), (17, 8.2), (14.6, 9), (13, 10.2), (11.4, 9)], G, GL, .02, 2); tube(e, [(13.2, 8), (12.8, 5), (14.6, 2.6), (16.4, 2.4)], [2, 1.5, 1.7], G, GL, .1); line_(e, [(15, 7), (18, 6.4), (20.4, 4.4), (22.6, 5), (22.4, 7)], G[4])
def sweet_potato_(e):  # two roots with pointed ends, one cut: orange with a ring
    R, RL = sweetpotato.R, sweetpotato.RL; X, Y = e.grid(); own = .06 * np.sin(X * 1.1 + Y * 2.1)
    body(e, [(1.4, 3), (6, 3.4), (13, 3), (19.6, 6.6), (24.6, 13.4), (19, 13.6), (11, 12), (5, 8)], R, RL, -.07, 5, own); tube(e, [(24, 13), (25, 15)], .8, R, RL)
    body(e, [(1.6, 11), (5, 9.6), (11, 10.4), (17, 14), (21, 19), (17, 24), (10, 23.6), (4.4, 18.6)], R, RL, .05, 6, own); [line_(e, [(x, y), (x + 2, y + .6)], R[1]) for x, y in ((6, 13), (10, 15), (8, 19), (13, 5), (18, 8))]
    OR = ['8a2c10', 'c4500e', 'ee7e1c', 'fca43c', 'ffc868', 'ffe6a4']; d = disc(e, 18, 19.4, 5.8, 5.4, R, RL, .02, 40); i = d < .86; e.c[i] = rgb(OR[3]); e.c[i & (X + Y > 40)] = rgb(OR[2]); e.c[(np.abs(d - .58) < .1)] = rgb(OR[4]); e.c[d < .3] = rgb(OR[4]); e.dots([(17, 18), (15, 17), (16, 16)], OR[5])
def purple_yam_(e):  # a rough brown club with roots, cut across: inside a violet nobody expects
    B, BL, P_ = yam.B, yam.BL, yam.P; X, Y = e.grid(); own = .09 * np.sin((X + Y) * 1.7 + .6 * np.sin(X * 1.1)) + .05 * np.sin(X * 2.7 - Y)
    [tube(e, P, .7, B, BL, .05) for P in ([(12, 3), (11, 1)], [(20, 9), (23.4, 7.4)], [(5, 8), (1.6, 7)], [(18, 4), (19.6, 1.6)])]
    body(e, [(9, 4), (14, 2), (19, 4.4), (22, 9.4), (23.4, 15), (22, 20), (16, 24), (9, 24), (3.4, 21), (2, 15), (4.4, 8.4)], B, BL, .02, 6, own)
    d = disc(e, 11.4, 16.4, 8.9, 7.7, B, BL, .16, 8); i = d < .88; e.c[i] = rgb(P_[2]); e.c[i & (X + Y < 26)] = rgb(P_[3]); e.c[i & (X + Y > 33)] = rgb(P_[1]); e.c[(np.abs(d - .7) < .07)] = rgb(P_[3]); e.dots([(9, 13), (12, 12), (14, 15), (8, 17), (15, 18), (11, 19), (6, 15), (13, 20), (11, 15)], P_[4]); e.dots([(10, 14), (13, 17), (9, 18), (15, 14)], P_[5]); e.dots([(7, 13), (8, 12)], P_[6])
def sweet_corn_(e):  # the husk pulled down, silk still on the tip
    G, GL, K, KL, T_ = corn.G, corn.GL, corn.K, corn.KL, corn.T; X, Y = e.grid(); [tube(e, P, .8, T_, KL, l) for P, l in (([(13, 4), (11, 1.4), (8.6, 1.6)], .0), ([(13, 4), (15, 1), (17.6, 1.8)], -.1), ([(13, 4), (13.4, 1)], .1))]
    for P, l in (([(9, 24), (3.4, 21), (1.4, 14), (2.6, 8.4), (6, 13), (9.6, 17)], .05), ([(17, 24), (22.6, 21), (24.6, 14), (23.4, 8.4), (20, 13), (16.4, 17)], -.13)): body(e, P, G, GL, l, 3)
    row = np.floor((X - 13) / 2.02 + .5); own = .09 * (np.sin(Y * 3.14 + row * 1.57) > 0) - .16 * (((X - 13) / 2.02 + .5) % 1 < .22) * 1. + .02; body(e, [(13, 2.4), (16.6, 4.4), (18.6, 9), (18.8, 15), (17, 22), (9, 22), (7.2, 15), (7.4, 9), (9.4, 4.4)], K, KL, .02, 6, own)
    for P, l, r in (([(12.6, 25), (7, 24), (4.6, 18), (5, 12.4), (8.6, 17), (11.6, 20)], .07, [(5.6, 15), (7.4, 20), (11, 24)]), ([(13.4, 25), (19, 24), (21.4, 18), (21, 12.4), (17.4, 17), (14.4, 20)], -.08, [(20.4, 15), (18.6, 20), (15, 24)])): body(e, P, G, GL, l, 3); line_(e, r, G[5 if l > 0 else 4])
    e.dots([(9, 6), (9, 8), (9, 10)], K[6])
def tomato_(e):  # ripe, with shoulders; the green star sits in a dent
    R, RL, G, GL = tomato.R, tomato.RL, tomato.G, tomato.GL; X, Y = e.grid(); body(e, [(13, 7.4), (17, 5.6), (21.6, 7), (24.4, 12), (23.6, 18.6), (19, 23.4), (13, 24.2), (7, 23.4), (2.4, 18.6), (1.6, 12), (4.4, 7), (9, 5.6)], R, RL, .0, 7.6, -.05 * np.exp(-((X - 13) / 1.6) ** 2) * (Y < 14))
    e.dots([(5, 10), (5, 11), (6, 9), (7, 9), (6, 10)], R[6]); e.dots([(5, 13), (5, 14)], R[5]); line_(e, [(20, 20), (21.6, 17), (21.8, 15)], R[3])
    for a, ln, w in ((198, 8.4, 1.5), (-18, 8.4, 1.5), (160, 8, 1.7), (20, 8, 1.7), (122, 7.4, 1.7), (62, 7.4, 1.7)): blade_(e, 13, 7.4, ln, w, a, G, GL, .1 - .08 * np.cos(np.radians(a)), .7)
    body(e, [(10.6, 7.4), (13, 5.8), (15.4, 7.4), (13, 9)], G, GL, .14, 2, part=.3); tube(e, [(13, 7), (13.2, 4.6), (15.2, 2.6)], [1.5, 1.2, 1.5], G, GL, .12)
def carrot_(e):  # two carrots, one behind; the feathery tops cut short
    C, CL, G, GL = carrot.C, carrot.CL, carrot.G, carrot.GL; g = lambda t, v: -.15 * (np.abs(t * 7 % 1 - .5) < .1) * (np.sin(np.floor(t * 7) * 2.4) * v > -.3)
    for P, l in (([(16, 10.6), (18.6, 16), (21.8, 24)], -.1), ([(9.2, 10.4), (9.4, 17), (7.4, 25)], .05)):
        x, y = P[0]; [blade_(e, x, y - 1, h, 1.5, a, G, GL, l + .02) for a, h in ((-142, 7), (-40, 7), (-118, 8.6), (-64, 8.4), (-91, 9.2))]; tube(e, P, [3.7, 3.5, 2.4, .5], C, CL, l, g); e.dots([(x - 2, y + 1), (x - 2, y + 2), (x - 2, y + 3)], C[6 if l > 0 else 5]); e.dots([(x - 1, y - 2), (x + 1, y - 2)], G[1])
def cabbage_(e):  # a tight head in its outer leaves, every rib a little white river
    G, GL, I = cabbage.G, cabbage.GL, cabbage.I; X, Y = e.grid(); pk = .08 * np.sin(X * 1.6 + Y * .7) * np.sin(Y * 1.5 - X * .4)
    for P, l, r in (([(4, 9), (1.4, 13), (2, 19), (6, 23.4), (11, 24), (9, 15)], .04, [(4, 13), (6, 19), (11, 23)]), ([(22, 9), (24.6, 13), (24, 19), (20, 23.4), (15, 24), (17, 15)], -.1, [(22, 13), (20, 19), (15, 23)])): body(e, P, G, GL, l, 3.4, pk); line_(e, r, I[3]); 
    body(e, [(13, 1.8), (18.6, 3), (22.4, 7.6), (22.6, 13.6), (19.6, 19), (13, 21), (6.4, 19), (3.4, 13.6), (3.6, 7.6), (7.4, 3)], I, GL, -.02, 7, pk * .8)
    line_(e, [(13, 22), (12.6, 14), (13.4, 5)], I[6]); [line_(e, [(12.8, y), (12.8 + d * w * .5, y - 2.2), (12.8 + d * w, y - 3)], I[6 if d < 0 else 5]) for y, w in ((18, 5.6), (14, 6.6), (10, 5)) for d in (-1, 1)]; line_(e, [(7, 4), (4.6, 9), (6, 14)], I[1])
    for P, l in (([(2.6, 17), (6, 17.4), (10.6, 20), (13.4, 24.6), (7, 24.6), (3.4, 22)], .1), ([(23.4, 17), (20, 17.4), (15.4, 20), (12.8, 24.6), (19, 24.6), (22.6, 22)], -.06)): body(e, P, G, GL, l, 3, pk)
    body(e, [(10.6, 22), (13, 20.6), (15.4, 22), (15, 25), (11, 25)], I, GL, .24, 2)
def garlic_(e):  # one whole bulb with a papery neck, two cloves broken off
    C, CL = garlic.C, garlic.CL; X, Y = e.grid()
    body(e, [(13.4, 1.4), (15.2, 1.6), (15, 5), (17, 8), (21.6, 11), (23, 15.6), (21, 20), (16, 22), (10, 22), (5, 20.4), (2.6, 16), (4, 11.4), (9, 8), (11.6, 5), (11.4, 2)], C, CL, -.03, 6.4)
    for P in ([(12.4, 6), (7.6, 11), (7, 16), (9.4, 21.6)], [(13.4, 5), (13, 12), (13.4, 21.6)], [(14.4, 6), (18.4, 11), (19, 16), (17, 21.6)]): line_(e, P, C[2]); line_(e, [(x - 1, y) for x, y in P[1:]], C[5])
    e.dots([(6, 13), (5, 14), (5, 15)], ['c48ab0', 'd8a8c4'][0]); e.dots([(11, 12), (16, 11), (10, 14)], 'd8a8c4'); e.dots([(13, 2), (12, 3), (14, 3)], C[2])
    for P, l, d in (([(3, 24.4), (2, 20), (5, 16.4), (8.6, 19), (9.4, 23.6), (6.6, 25)], .05, 1), ([(15.6, 25), (15.4, 21), (19.6, 17.4), (23.4, 20), (24, 24), (20, 25.2)], -.08, -1)): body(e, P, C, CL, l, 3, part=.8); e.dots([(P[2][0], 17 + (d < 0)), (P[2][0] - .6, 18 + (d < 0))], 'c48ab0'); line_(e, [(P[2][0] + .4, 19), (P[0][0] + 2.4, 24)], C[2])
def soybean_(e):  # furry pods on a bit of stalk, one open with three beans
    K, KL, G, GL, Q_ = soybean.K, soybean.KL, soybean.G, soybean.GL, soybean.Q_; tube(e, [(13, 1.6), (12, 6), (13.4, 11)], 1.1, G, GL, .1); lf(e, 12.6, 5, 9.6, 3.6, -24, -.06, G, GL, None, .2, .5, .6, 1)
    for P, l in (([(11.6, 5), (6, 7), (3.4, 12.4), (3.6, 17.4)], .06), ([(13, 8), (18.6, 10), (22.6, 15), (23, 21)], -.07), ([(12.4, 7), (10.6, 12), (12, 18), (15.6, 23.6)], .04)): tube(e, P, [1.2, 2.9, 2.3, 3, 2.3, 2.8, .7], K, KL, l)
    e.dots([(4, 10), (5, 12), (3, 14), (10, 11), (11, 14), (12, 17), (20, 13), (21, 17)], K[1]); e.dots([(5, 9), (4, 12), (10, 13), (11, 16), (19, 12)], K[6])
    for x, y, r in ((4.6, 22.4, 2.8), (9.4, 22.8, 2.5)): body(e, [(x + r * np.cos(a), y + r * .9 * np.sin(a)) for a in np.linspace(0, 6.28, 14)[:-1]], Q_, KL, .1, 2.6, part=.8); e.dots([(x - 1, y - 1)], Q_[6]); e.dots([(x + .6, y)], Q_[1])
def peanut_(e):  # a shell with its net, one broken open with two red skins inside
    N, NL = peanut.N, peanut.NL; X, Y = e.grid(); net = -.17 * (((X + Y) % 4 < 1) | ((X - Y) % 4 < 1)) + .05; RD = ['4a1018', '7e2420', 'b44030', 'd86c4a', 'f09c74', 'ffd0b0']
    body(e, [(13, 2.6), (18, 1.6), (22.6, 4), (24, 8.6), (21.4, 12), (20, 15), (20.4, 19.6), (17, 23), (12, 21.6), (10.4, 17), (12, 13), (10, 9), (10.4, 5)], N, NL, -.05, 5, net)
    body(e, [(4, 8), (8, 6.4), (12, 8.6), (13, 12.6), (11.4, 15.4), (13.4, 19), (12, 23.4), (7.4, 25), (3, 22.6), (2.4, 18.4), (4, 15), (2, 11.6)], N, NL, .07, 4); body(e, [(4.6, 9.6), (8, 8), (11, 10), (11.4, 13), (9.8, 15.4), (11.6, 19), (10.4, 22.4), (7.2, 23.4), (4.4, 21.4), (4, 18.4), (5.6, 15), (3.8, 12)], ['7c4a22', 'ac7434', 'd09c50', 'e8c078'], NL, -.2, 3)
    for x, y, l in ((7.6, 11.8, .05), (7.8, 19.4, .03)): body(e, [(x + 2.9 * np.cos(a), y + 3.1 * np.sin(a)) for a in np.linspace(0, 6.28, 14)[:-1]], RD, '2c0812', l, 3); e.dots([(x - 1.2, y - 1.4)], RD[5])
def orb_(e, x, y, r, R, line, l=0., ry=None, hi=1, part=.62, back=1):  # a round berry: cushion light, a spark, light thrown back lower right
    X, Y = e.grid(); ry = ry or r; u, v = (X - x) / r, (Y - y) / ry; d2 = u * u + v * v; z = np.sqrt(np.clip(1 - d2, 0, 1)); lay(e, d2 < 1, .44 + .42 * (u * SUN[0] + v * SUN[1]) * .92 + .12 * z + l, R, line, part=part)
    if back: e.c[(d2 < .92) & (d2 > .6) & (u > .25) & (v > .3)] = rgb(R[2])
    if hi: e.dots([(x - r * .42, y - ry * .46)], R[min(6, len(R) - 1)]); e.dots([(x - r * .42 + 1, y - ry * .46), (x - r * .42, y - ry * .46 + 1)], R[min(5, len(R) - 1)]) if r > 2.6 else None
def rice_(e):  # a sheaf: the ears are so heavy that they bow to both sides
    G, GL, K, KL = rice.G, rice.GL, rice.K, rice.KL; gr = lambda t, v: .15 * np.sin(t * 36 + np.sign(v) * 1.2) - .22 * (np.abs(v) < .2) + .03
    for P, l in (([(9.6, 24.6), (12.4, 18), (9.6, 10)], -.05), ([(16.4, 24.6), (13.6, 18), (16.4, 10)], -.15), ([(6.6, 23.6), (12.2, 18), (7.6, 12)], .03), ([(19.4, 23.6), (13.8, 18), (18.4, 12)], -.12), ([(13, 24.8), (13, 16), (13, 8)], .05)): tube(e, P, 1, G, GL, l + .08)
    for P, l in (([(13.6, 9), (14.8, 4.6), (17.6, 3.2), (19.2, 7)], -.06), ([(12.6, 9), (11.2, 4.4), (8.6, 3), (6.8, 6.6)], .04), ([(18, 12), (20.6, 8.4), (23, 11), (22.8, 17)], -.1), ([(8, 12), (5.4, 8.2), (3, 11), (3.2, 17)], .06)): tube(e, P, [.8, 1.7, 2.1, .9], K, KL, l + .04, gr, part=.75)
    body(e, [(10.2, 16.6), (13, 17.6), (16, 16.6), (16.2, 19.4), (13, 20.4), (10, 19.4)], KRAFT, KRL, .1, 2, part=.8); e.dots([(11, 19), (14, 19)], KRAFT[2])
def pineapple_(e):  # a proud crown, and a coat of diamonds with an eye in each
    F, FL, G, GL = pineapple.F, pineapple.FL, pineapple.G, pineapple.GL; X, Y = e.grid()
    for a, h, l in ((-168, 8, .0), (-12, 8, -.12), (-146, 9.8, .04), (-34, 9.8, -.1), (-122, 10, -.02), (-58, 10, -.1), (-90, 9.4, .08)): blade_(e, 13, 10.4, h, 2., a, G, GL, l, mid=G[5] if a == -90 else None)
    i, j = X - .5, Y - .5; k = ((i + j) % 6 < 1) | ((i - j) % 6 < 1); c = ((i + j) % 6 == 3) & ((i - j) % 6 == 3); z = ((i + j) % 6 < 2) & ~k
    m = body(e, [(13, 8.4), (18, 9), (21.6, 13), (21.8, 18), (19, 23), (13, 24.8), (7, 23), (4.2, 18), (4.4, 13), (8, 9)], F, FL, .03, 6.8); L = .5 - .03 * (X - 13) - .022 * (Y - 17); n = np.array([rgb(q) for q in F]); q = np.clip(np.digitize(L + .03, CUT), 0, 6)
    e.c[m & k] = n[np.clip(q - 2, 0, 6)][m & k]; e.c[m & z] = n[np.clip(q + 1, 0, 6)][m & z]; e.c[m & c] = n[np.clip(q - 1, 0, 6)][m & c]; e.dots([(7, 12), (7, 13), (8, 11)], F[6])
def watermelon_(e):  # the whole fruit behind, the first slice in front
    G, LT, DS, ML = melon.G, melon.LT, melon.DS, melon.ML; X, Y = e.grid(); m = np.hypot((X - 12) / 10.8, (Y - 11.8) / 10.2) < 1; z = np.sqrt(np.clip(1 - ((X - 12) / 10.8) ** 2 - ((Y - 11.8) / 10.2) ** 2, 0, 1)); L = .5 + .42 * ((X - 12) / 10.8 * SUN[0] + (Y - 11.8) / 10.2 * SUN[1]) + .1 * z
    lay(e, m, L + .06, LT, ML); t = (X - 12) / np.maximum(.3, np.sqrt(np.clip(1 - ((Y - 11.8) / 10.4) ** 2, .02, 1))) + .8 * np.sin(Y * 1.5) + .4 * np.sin(Y * 3.1); st = m & ((t + 11) % 5.1 < 2.5); C = np.array([rgb(c) for c in DS])[np.clip(np.digitize(L + .2, CUT), 0, 6)]; e.c[st] = C[st]; e.dots([(6, 5), (7, 4), (5, 7)], LT[6]); tube(e, [(12, 2.4), (13.6, .8)], .9, G, ML, .1)
    P = [(5.6, 17.6), (24.6, 11.6), (24.8, 17), (21.4, 22.6), (15.4, 25), (9.4, 23.4)]; RD = ['8c1028', 'c41c34', 'ec3c44', 'fc6460', 'ff9484', 'ffc8b4']; w = inside(e, P); lay(e, w, .5 - .02 * (X - 15), LT, ML, part=.85); d = depth(w); q = inside(e, [(5.6, 17.6), (24.6, 11.6), (24.4, 16), (20.8, 21.2), (15.4, 23.2), (10, 21.8)]) & w; e.c[q] = rgb('f4f8d0'); q = inside(e, [(6.6, 17.4), (24.4, 11.8), (23.4, 15.8), (20.2, 20.2), (15.4, 21.8), (10.8, 20.6)]) & w; e.c[q] = rgb(RD[2]); e.c[q & (X - Y * .6 < 5)] = rgb(RD[3]); e.c[q & (X + Y > 38.4)] = rgb(RD[1])
    for k in range(18): x = 6.4 + k; y = 17.6 - (x - 5.6) * 6 / 19 + .5; e.dots([(x, y)], RD[4])
    for x, y in ((11, 18), (15, 19), (19, 18), (14, 16), (18, 15), (21, 15)): e.dots([(x, y)], '2c0c18'); e.dots([(x, y - 1)], RD[4])
def strawberry_(e):  # one big and glossy, a small one leaning on it
    B, BL, G, GL = strawberry.B, strawberry.BL, strawberry.G, strawberry.GL
    def berry_(x, y, w, h, l, S_, a=0):
        body(e, [(x, y), (x + w * .6, y - h * .07), (x + w, y + h * .2), (x + w * .8, y + h * .58), (x + w * .2 + a, y + h), (x - w * .2 + a, y + h), (x - w * .8, y + h * .58), (x - w, y + h * .2), (x - w * .6, y - h * .07)], B, BL, l, 5.4); [(e.dots([(x + p, y + q)], 'ffe48c'), e.dots([(x + p, y + q + 1)], B[1])) for p, q in S_]
        for t, n in ((200, w * .95), (-20, w * .95), (155, w * .85), (25, w * .85), (112, w * .62), (68, w * .62)): blade_(e, x, y + .4, n, 1.5, t, G, GL, .1 - .08 * np.cos(np.radians(t)) + l, .7)
    berry_(19, 11.4, 5.6, 12, -.1, ((-2, 5), (2, 4), (0, 8), (3, 7), (0, 3)), 1); tube(e, [(19, 11.4), (18, 8.6)], 1, G, GL, .0)
    berry_(9.8, 6.8, 8.4, 17.6, .03, ((-6, 5), (-3, 7), (0, 5), (3, 7), (6, 5), (-5, 9), (-1, 10), (3, 11), (-3, 13), (1, 14), (6, 9))); e.dots([(3, 9), (3, 10), (4, 8)], B[6]); tube(e, [(9.8, 6.8), (10, 4), (12.4, 1.8)], [1.4, 1.1, 1.3], G, GL, .12)
def passion_fruit_(e):  # wrinkled like an old plum, and full of yellow suns inside
    P_, PL, G, GL = passionfruit.P, passionfruit.PL, passionfruit.G, passionfruit.GL; X, Y = e.grid(); w = .07 * np.sin(X * 1.3 + 1.2 * np.sin(Y * .9)) + .05 * np.sin(Y * 1.7 - X * .6)
    body(e, [(10, 3), (15.4, 3.4), (19, 7.4), (19.6, 13), (16, 18), (10, 19.4), (4.4, 17), (1.6, 11.6), (4, 5.6)], P_, PL, .0, 6.6, w); e.dots([(5, 7), (5, 8), (6, 6)], P_[6]); blade_(e, 11, 3.6, 7.6, 2, -18, G, GL, .0, mid=G[5]); tube(e, [(10.6, 3.8), (9.4, 1.6)], 1, G, GL, .1)
    d = disc(e, 16.8, 17, 7.9, 7.4, P_, PL, .05); e.c[d < .86] = rgb('e8c8d8'); e.c[d < .78] = rgb('fff0ec'); Yl = ['a85c10', 'e09420', 'f8c434', 'ffe468', 'fff6b0']; i = d < .66; e.c[i] = rgb(Yl[2]); e.c[i & (X + Y < 31)] = rgb(Yl[3]); e.c[i & (X + Y > 37)] = rgb(Yl[1])
    for x, y in ((14, 14), (17, 13), (20, 15), (13, 17), (16, 17), (19, 19), (15, 20)): e.dots([(x, y), (x, y + 1)], '241020'); e.dots([(x - 1, y)], Yl[4]); e.dots([(x + 1, y + 1)], Yl[1])
def banana_(e):  # a whole hand, still a little green where it hung
    Y_, YL = banana.Y_, banana.YL; GR = banana.G; ow = lambda t, v: .12 * (np.abs(v + .1) < .2) - .06 * (v > .45)
    for P, l in (([(15.4, 4), (20.4, 7), (22.2, 12.6), (21.4, 18.4)], -.15), ([(14.6, 4.4), (18, 9), (18.9, 15), (17.2, 21)], -.08), ([(13.6, 4.6), (14.6, 11), (14.6, 17), (12.6, 22.8)], .0), ([(12.2, 4.6), (10.4, 11), (9.8, 16.6), (7.8, 21.8)], .05), ([(11.2, 4), (6.4, 8.6), (4.6, 13.6), (4, 18.6)], .09)):
        tube(e, P, [1.3, 2.7, 3, 2.6, 1.], Y_, YL, l, ow, part=.72); x, y = P[-1]; e.dots([(x, y), (x - 1, y), (x, y - 1)], YL); x, y = smooth(P, 12, 0)[6]; e.dots([(x, y), (x - 1, y)], GR[4])
    body(e, [(9.6, 4), (10.4, 1.6), (13, 1.2), (15.6, 1.6), (16.4, 4), (15, 6.4), (11, 6.4)], ['3c3c18', '5c6420', '8c9430', 'b8b848', 'dcd474', 'f4f0b0'], '241c10', .02, 2.6)
def roselle_(e):  # two fleshy cups with long fingers, as they are picked for the drink
    R, RL, G, GL = roselle.R, roselle.RL, roselle.G, roselle.GL
    for x, y, z, l in ((18.4, 21.4, .8, -.1), (9.4, 24, 1, .04)):
        q = lambda P: [(x + a * z, y - b * z) for a, b in P]
        for P, d in (([(-2, 9), (-4, 15), (-2.6, 20.4), (.4, 14), (1, 9)], -.14), ([(-1, 9), (1.4, 14.6), (4, 19.6), (4.6, 14), (3, 9)], -.18)): body(e, q(P), R, RL, l + d, 2.4)
        body(e, q([(0, 2), (-4.4, 2.6), (-7, 7), (-7.2, 12), (-8.2, 17), (-4, 13.6), (-2.6, 11), (0, 9), (2.8, 11), (4.4, 13.6), (8, 16), (7.2, 11), (6.8, 6.6), (4.4, 2.6)]), R, RL, l + .03, 4.6); body(e, q([(0, 2.6), (-3, 5), (-2.8, 10), (-.2, 16.6), (2.4, 10), (2.8, 5)]), R, RL, l + .1, 3.2, part=.5)
        line_(e, q([(-.2, 4), (-.2, 11)]), R[4 if l < 0 else 5]); e.dots(q([(-5.4, 8), (-5.6, 9)]), R[6]); line_(e, q([(4.6, 4.6), (5.4, 9)]), R[2])
        for a in (-170, -10, 155, 25): blade_(e, x, y - 2 * z, 4.6 * z, 1, a, G, GL, l + .1)
        tube(e, [(x, y - 1.6), (x, y)], 1.1, G, GL, l)
def grapes_(e):  # a heavy bunch with the morning still on it, under one leaf like a hand
    G, GL, V, VL = grapes.G, grapes.GL, grapes.V, grapes.VL; tube(e, [(11, 8), (10.4, 4), (7.4, 1.8)], [1.3, 1.2, 1.7], ['4c2c20', '7c4c30', 'ac7444', 'd4a064'], '28141c', .1)
    for x, y, l in ((12.6, 22.4, -.06), (10, 19, .0), (15.4, 18.8, -.1), (7.4, 15, .04), (12.6, 15.4, .0), (18, 14.8, -.12), (4.8, 11, .06), (20.4, 11, -.14), (10, 11.2, .05), (15.4, 11.4, -.06)): orb_(e, x, y, 3, V, VL, l + .04, part=.8)
    x0, y0 = 16.4, 3.4; body(e, [(14, 3.4), (11, 5), (11.6, 8), (14.4, 7.6), (15.4, 11.4), (18.2, 8.4), (22.4, 10.4), (22.6, 6.6), (25, 4.4), (21, 3), (19, 1.2), (16.4, 2.6)], G, GL, -.02, 3.4, part=.8, soft=5)
    for a, n in ((160, 4), (104, 6.4), (48, 7), (8, 6)): e.dots([(x0 + np.cos(np.radians(a)) * k, y0 + np.sin(np.radians(a)) * k) for k in np.arange(0, n, .7)], G[5])
def sugarcane_(e):  # three canes as thick as a wrist, tied; where they are cut they are wet and white
    C, CL, D = sugarcane.C, sugarcane.CL, sugarcane.D
    for (x0, y0, x1, y1), R, l, o in (((13, 3.4, 2.6, 15), D, .0, .2), ((22.4, 11.6, 11, 23), D, -.1, .6), ((20, 5, 6, 20), C, .04, .38)):
        rg = lambda t, v, o=o: -.26 * (np.abs((t * 3 + o) % 1 - .5) < .07) + .16 * (np.abs((t * 3 + o - .15) % 1 - .5) < .06); tube(e, [(x0, y0), ((x0 + x1) / 2 + .3, (y0 + y1) / 2 + .3), (x1, y1)], 2.9, R, CL, l, rg, part=.78)
        disc(e, x0 + .3, y0 - .3, 3, 2.4, ['a89858', 'dcd090', 'f4f0c0', 'fffce4'], CL, .2, 42, part=.6); e.dots([(x0, y0 - 1), (x0 + 1, y0)], 'd0c080'); e.dots([(x0 - 1, y0 - 1)], 'ffffff')
    for P in ([(5, 8.4), (10, 12), (16.6, 20)], [(6.4, 7), (11.6, 11), (18, 18.6)]): tube(e, P, .8, KRAFT, KRL, .1, part=.7)
def coffee_bean_(e):  # cherries on a twig, and two beans out of them
    G, GL, R, RL, Y_ = coffee.G, coffee.GL, coffee.R, coffee.RL, coffee.Y_; BR = ['24100c', '40201a', '683828', '90563a', 'b87c54', 'd8a478', 'f4d0a8']; tube(e, [(1.6, 9), (9, 7), (17, 7.4), (24.4, 4.4)], 1, ['4c2c20', '7c4c30', 'ac7444', 'd4a064'], '28141c', .1)
    for x, y, n, a, l in ((9, 7, 9, -122, .05), (17, 7, 9, -60, -.06)): blade_(e, x, y, n, 2.8, a, G, GL, l, mid=G[5])
    for x, y, R_, l in ((20.4, 9.4, R, -.1), (4.6, 11.4, Y_, .0), (15.4, 9, R, -.03), (9.6, 10.6, R, .05), (13, 14, R, .0), (18.4, 14, R, -.1)): orb_(e, x, y, 3.3, R_, RL, l, part=.8); e.dots([(x, y + 2)], R_[1])
    for x, y, a, l in ((18, 21, -24, -.04), (8.4, 20.4, 28, .06)): d = disc(e, x, y, 5.4, 3.7, BR, '180a08', .02 + l, a); ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a)); [e.dots([(x + u * ca - v * sa, y + u * sa + v * ca)], BR[0]) for u in np.linspace(-4, 4, 20) for v in (.8 * np.sin(u * .9),)]; e.dots([(x - 2, y - 2), (x - 1, y - 2)], BR[5])
def tea_leaf_(e):  # two leaves and a bud: nothing else is picked
    G, GL, T_, TL = tea.G, tea.GL, tea.T, tea.TL; tube(e, [(13.4, 24.8), (12.6, 18), (13, 12)], 1, T_, TL, .06)
    for x, y, n, w, a, R, l in ((12.8, 19, 12.4, 3.6, -14, G, -.06), (12.8, 20, 12.2, 3.6, 196, G, .05), (13, 15, 13, 3.5, -50, T_, -.12), (13, 15.4, 13, 3.5, -132, T_, -.02)):
        blade_(e, x, y, n, w, a, R, GL if R is G else TL, l, mid=R[5], bend=.6 if np.cos(np.radians(a)) > 0 else -.6)
    blade_(e, 13, 14, 12.6, 2.1, -90, T_, TL, .16, mid=T_[6])
def vanilla_pod_(e):  # thin black pods, oily and bent, tied at the neck, with the flower that made them
    D, K, KL, G, GL = vanilla.D, vanilla.K, vanilla.KL, vanilla.G, vanilla.GL
    for P, l in (([(17.4, 2), (18.6, 6), (23, 13), (23, 21.6)], -.06), ([(15.8, 1.8), (16.8, 7), (18.6, 15), (17.4, 24)], .0), ([(13, 2), (14, 7), (9, 13), (3, 17)], .1), ([(14.4, 1.6), (15.4, 7), (13.6, 15), (11.6, 23)], .06)):
        tube(e, P, [.9, 1.3, 1.5, 1.5, .8], D, KL, l, part=.85); q = smooth(P, 12, 0); e.dots([(x - .5, y - .2) for x, y in q[16:27]], D[5]); e.dots([(x - .5, y - .2) for x, y in q[19:22]], D[6])
    body(e, [(12.4, 4.8), (16, 5.8), (19.4, 4.8), (19.6, 7.2), (16, 8.4), (12.4, 7.4)], KRAFT, KRL, .1, 1.8, part=.85); e.dots([(14, 7), (17, 7)], KRAFT[2])
    sticker(e, 1, 13, ['.....wc....', '.....wc....', 'ww..wwcc..w', 'wwwcwwccwwc', '.wwwcyycwc.', '..wcyYYyc..', '..wyYooYyc.', '.wwcyoOyccc', 'wwc.cyyc.cc', 'wc..wwc...c', '....cc.....'], {'w': 'fffff0', 'c': 'e4e2b0', 'y': 'fce888', 'Y': 'f4c440', 'o': 'd08c20', 'O': '9c5c18'}, '4c4424')
def ginger_(e):  # a knobby hand of root, pink where it wanted to grow
    N, NL = ginger.N, ginger.NL; X, Y = e.grid(); rg = -.12 * (np.sin(X * 1.5 - Y * .6) > .82); PK = ['8c3450', 'c05c70', 'e890a0', 'fcc4c4', 'ffe8e0']
    for P, l in (([(15, 8), (18, 3), (21.6, 2.6), (22.4, 6), (19, 12)], -.08), ([(4, 16), (1.6, 12), (3.4, 8.4), (7, 9), (9, 14)], .05), ([(18, 13), (22.6, 13), (24.6, 17), (22, 20.4), (17, 19)], -.1), ([(8, 9), (8.6, 4), (12, 2.4), (14.6, 5), (14, 11)], .04), ([(9, 18), (7, 23), (10, 25), (13.6, 23), (14, 18)], .0)): body(e, P, N, NL, l, 3.4, rg)
    body(e, [(5, 13), (9, 9.6), (15, 9), (19.4, 12), (20, 17), (16, 20.6), (9, 20.4), (5, 18)], N, NL, .03, 5, rg, part=.35)
    for x, y in ((20, 3), (11, 3), (3, 10)): e.dots([(x, y), (x + 1, y)], PK[2]); e.dots([(x, y - 1)], PK[3])
    d = disc(e, 21, 17, 2.9, 2.9, N, NL, .2, part=.5); e.c[d < .7] = rgb('fcec9c'); e.c[d < .35] = rgb('f0cc60')
def mint_(e):  # a sprig: leaves in crossed pairs with teeth, each pair smaller
    G, GL, F = mint.G, mint.GL, mint.F; tube(e, [(13, 25), (13.4, 16), (13, 6)], 1, ['3c2c54', '5c6c5c', '6cb080', 'a8e0a0'], GL, .05)
    def tooth(x, y, n, w, a, l):
        X, Y = e.grid(); ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a)); u = ((X - x) * ca + (Y - y) * sa) / n; v = -(X - x) * sa + (Y - y) * ca; ed = w * np.sin(np.pi * np.clip(u, 0, 1) ** .72) ** .7 * (1 - .22 * ((u * n * .62) % 1)); m = (u > 0) & (u < 1) & (np.abs(v) < ed); vn = np.sin(u * n * 1.9 - np.abs(v) * 1.2); lay(e, m, .54 + l + .12 * vn - .13 * np.sign(v) * (ca * .8 - sa * .5), G, GL, part=.72); e.c[m & (np.abs(v) < .55) & (u < .8)] = rgb(G[5])
    for a in ((13, 20, 12, 4.8, 200, .04), (13, 20, 12, 4.8, -20, -.08), (13, 20, 7.6, 4, 90, -.02), (13, 13, 11, 4.3, 208, .07), (13, 13, 11, 4.3, -28, -.05), (13, 8, 8, 3.2, 224, .1), (13, 8, 8, 3.2, -44, .0), (13, 8.6, 8, 3, -90, .1)): tooth(*a)
def hibiscus_(e):  # one wide flower, its pollen brush pointing at you
    R, RL, G, GL = hibiscus.R, hibiscus.RL, hibiscus.G, hibiscus.GL; X, Y = e.grid(); blade_(e, 8, 17, 11, 3.4, 140, G, GL, .05, mid=G[5]); blade_(e, 18, 18, 10, 3.4, 52, G, GL, -.06, mid=G[4])
    for a in (-162, -18, 126, 54, -90):
        c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); q = lambda u, v: (12.6 + u * c - v * s_, 12.4 + u * s_ + v * c); w = .07 * np.sin(np.arctan2(Y - 12.4, X - 12.6) * 15); body(e, [q(0, -1), q(5, -4.4), (q(9.4, -4.6)), q(11.4, -2), q(10.6, 0), q(11.6, 2.2), q(9, 4.8), q(5, 4.2), q(0, 1)], R, RL, .05 - .07 * (c + .3 * s_), 3.4, w, part=.66)
    d = np.hypot(X - 12.6, Y - 12.4); e.c[d < 3.1] = rgb(R[0]); [e.dots([(12.6 + np.cos(a) * k, 12.4 + np.sin(a) * k) for k in (3, 4, 5)], R[1]) for a in np.radians((-162, -18, 126, 54, -90))]
    tube(e, [(12.6, 12.6), (16, 10), (20.6, 8.6)], .9, ['8c2c2c', 'e87c5c', 'ffc89c', 'fff0cc'], '5c0828', .2); e.dots([(19, 7), (21, 7), (22, 9), (20, 10), (18, 10), (22, 7)], 'fcd44c'); e.dots([(20, 8), (21, 9)], 'fff6b0')
def sunflower_(e):  # a face as big as a plate; the seeds sit in crossing rows
    Y_, YL, B, BL, G, GL = sunflower.Y_, sunflower.YL, sunflower.B, sunflower.BL, sunflower.G, sunflower.GL; X, Y = e.grid(); blade_(e, 9, 20, 9, 2.8, 150, G, GL, .05, mid=G[5]); blade_(e, 17, 20, 9, 2.8, 34, G, GL, -.07, mid=G[4])
    for k in range(12): a = k * 30 + 15; blade_(e, 13 + 4 * np.cos(np.radians(a)), 12.4 + 4 * np.sin(np.radians(a)), 7.9, 2.3, a, Y_, YL, -.14 - .05 * np.cos(np.radians(a)), .6)
    for k in range(12): a = k * 30; blade_(e, 13 + 4 * np.cos(np.radians(a)), 12.4 + 4 * np.sin(np.radians(a)), 7.2, 2.3, a, Y_, YL, .12 - .1 * np.cos(np.radians(a + 40)), .5)
    d = disc(e, 13, 12.4, 5.6, 5.4, B, YL, .0, part=.75); i, j = (X - .5).astype(int), (Y - .5).astype(int); c = ((i + j) % 2 == 0) & (d < .95); e.c[d < .95] = rgb(B[2]); e.c[c] = rgb(B[3]); e.c[(d > .74) & (d < .95) & c] = rgb(B[4]); e.c[d < .46] = rgb(B[1]); e.c[c & (d < .46)] = rgb('7c8a34'); e.c[c & (d < .25)] = rgb('a8b848'); e.dots([(9, 11), (11, 9), (10, 10), (12, 8)], B[5])
def butterfly_pea_(e):  # blue wings folded like cloth, white in the throat, with a pod of next year's seeds
    B, BL, G, GL = butterflypea.B, butterflypea.BL, butterflypea.G, butterflypea.GL; X, Y = e.grid(); tube(e, [(20, 13), (23.2, 18), (21, 24.4)], [.8, 1.6, 1.5, .6], G, GL, .04, lambda t, v: .1 * np.sin(t * 30)); blade_(e, 15, 19, 9, 2.8, 40, G, GL, -.02, mid=G[4])
    w = .09 * np.sin(np.arctan2(Y - 11, X - 20) * 14); body(e, [(19.6, 12), (16, 9), (15.6, 4.4), (18.6, 2), (21, 3), (23.8, 2.6), (25, 6), (23.6, 10)], B, BL, -.1, 4, w); e.dots([(20, 8), (20, 9), (21, 8), (20, 10)], B[5]); e.dots([(20, 9)], 'f4c834')
    w = .1 * np.sin(np.arctan2(Y - 21, X - 10.6) * 22); body(e, [(10.6, 21), (5.6, 19.4), (1.6, 15), (1.4, 9), (4, 5), (7, 4.4), (10, 5.6), (13.6, 4.2), (17.6, 6.6), (19, 11), (18, 16), (14.6, 19.8)], B, BL, .0, 5.4, w)
    sticker(e, 7, 9, ['...w...', '..www..', '.wwvww.', '.wvYvw.', 'vwvYvwv', '.vvYvv.', '..vYv..', '..vYv..', '...v...'], {'w': 'f4f8ff', 'v': 'b4c8ff', 'Y': 'f8cc3c'}, B[3], .5)
    body(e, [(6.6, 18), (8.6, 16.6), (10.6, 17.6), (12.6, 16.6), (14.4, 18), (13.4, 22), (10.6, 24.4), (7.8, 22)], B, BL, .1, 2.8, part=.8); line_(e, [(10.6, 18), (10.6, 23)], B[2])
def sticker(e, x, y, rows, cols, line, part=.85):  # a small thing set dot by dot; x, y is its upper left corner. What lies behind gets dark at its edge
    m = np.zeros_like(e.a); C = np.zeros((e.h, e.w, 3), int)
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c not in '. ' and 0 <= x + i < e.w and 0 <= y + j < e.h: m[y + j, x + i] = 1; C[y + j, x + i] = rgb(cols[c])
    lay(e, m, .5, ['808080'], line, part=part); e.c[m] = C[m]; return m
def cosmos_(e):  # three open faces in three pinks on thread-thin leaves
    G, GL, K, KL = cosmos.G, cosmos.GL, cosmos.K, cosmos.KL; [line_(e, P, G[c]) for P, c in (([(9, 12), (11, 19), (12, 25)], 4), ([(18, 9), (15, 18), (13, 25)], 3), ([(18, 20), (15, 23), (13, 25)], 3), ([(11, 19), (6, 18), (3, 21)], 4), ([(12, 22), (7, 22), (5, 25)], 3), ([(14, 20), (21, 15), (24, 16)], 2), ([(11, 20), (8, 20), (6, 17)], 4))]
    for x, y, r, R, l, t in ((18.4, 7, 6.4, K[1], -.03, 10), (18.4, 18.4, 5.8, K[2], -.03, 30), (8.6, 10.6, 7.8, K[0], .04, 22)):
        for k in range(8):
            a = k * 45 + t; c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); q = lambda u, v: (x + (u * c - v * s_) * r, y + (u * s_ + v * c) * r); body(e, [q(.1, -.08), q(.7, -.34), q(.98, -.22), q(.9, 0), q(.98, .2), q(.7, .34), q(.1, .08)], R, KL, l + .05 - .1 * (c + s_) * .7 + .05 * (k % 2), 2.2, part=.42)
        e.dots([(x + np.cos(np.radians(k * 45 + t)) * r * .42, y + np.sin(np.radians(k * 45 + t)) * r * .42) for k in range(8)], R[2]); sticker(e, int(x) - 1, int(y) - 1, ['yY.', 'YYo', '.oo'], {'y': 'fff4a0', 'Y': 'fccc3c', 'o': 'd88c20'}, KL, .4)
def cotton_(e):  # a burst boll: four soft cushions in a brown claw
    C, CL, HU, G, GL = cotton.C, cotton.CL, cotton.HU, cotton.G, cotton.GL; X, Y = e.grid(); tube(e, [(13, 18), (13.4, 24.8)], 1.1, HU, '200c0c', .1); fz = .06 * np.sin(X * 2.1 + np.sin(Y * 1.7)) * np.sin(Y * 1.9)
    for P, l in (([(13, 20), (6, 20), (1.4, 15.4), (5, 16.4), (9, 15)], .05), ([(13, 20), (20, 20), (24.6, 15.4), (21, 16.4), (17, 15)], -.1)): body(e, P, HU, '200c0c', l, 2.4)
    for x, y, rx, ry, l in ((13, 6.6, 5.6, 5, -.02), (19, 11, 5.6, 5.4, -.14), (7, 11, 5.8, 5.6, .06), (13, 14.4, 6, 5.4, .02)): body(e, [(x + rx * np.cos(a) * (1 + .07 * np.sin(a * 5)), y + ry * np.sin(a) * (1 + .07 * np.sin(a * 5))) for a in np.linspace(0, 2 * np.pi, 16)[:-1]], C, CL, l + .04, 5, fz, part=.5)
    for P, l in (([(13, 22), (9.6, 20.4), (7.4, 16), (10.6, 18), (13, 18.6)], .07), ([(13, 22), (16.6, 20.4), (18.8, 16), (15.6, 18), (13, 18.6)], -.05), ([(11, 21), (13, 14.6), (15.2, 21)], .03)): body(e, P, HU, '200c0c', l, 2)
def moonfruit_(e):  # two of them from one branch: a full moon, and one that has only begun
    G, GL, M, D, ML = moonfruit.G, moonfruit.GL, moonfruit.M, moonfruit.D, moonfruit.ML; X, Y = e.grid()
    for a, n, l in ((-166, 11, .0), (-14, 11, -.1), (-134, 7, .06), (-50, 7, -.05)): blade_(e, 13, 6, n, 2, a, G, GL, l, mid=G[5])
    def moon(x, y, r, l, R, cr=()): u, v = (X - x) / r, (Y - y) / r; z = np.sqrt(np.clip(1 - u * u - v * v, 0, 1)); k = sum(np.exp(-((X - a) ** 2 + (Y - b) ** 2) / c) - .5 * np.exp(-((X - a - 1) ** 2 + (Y - b - 1) ** 2) / c) for a, b, c in cr) if cr else 0; m = u * u + v * v < 1; lay(e, m, .5 + .42 * (u * SUN[0] + v * SUN[1]) + .1 * z + l - .5 * k, R, ML, part=.85); return m
    tube(e, [(13, 6), (18, 7), (19.4, 10)], .8, G, GL, .0); m = moon(18.8, 14.4, 5.9, .06, ['10143c', '1c2458', '2c3878', '404c94', '5c6cb4', '7c8cc8', 'acb8e4']); c = m & (np.hypot(X - 17, Y - 12.8) > 5.9); e.c[c] = rgb(M[5]); e.c[c & (Y > 17.4)] = rgb(M[4]); e.c[c & (np.hypot(X - 17.6, Y - 13.2) < 5.9)] = rgb(M[2])
    moon(9.6, 16, 8.2, .0, M, ((7, 13, 3), (11.4, 19.6, 5), (5.4, 18, 1.6), (12.6, 13, 1.4))); e.dots([(5, 11), (6, 10), (4, 12)], 'ffffff'); tube(e, [(9.8, 8.6), (10.4, 5.4), (13.4, 4), (14.6, 1.6)], 1, G, GL, .1)
def emberfruit_(e):  # a dark shell with cracks, and the glow comes from inside
    A, AL, F, FL = emberfruit.A, emberfruit.AL, emberfruit.F, emberfruit.FL; X, Y = e.grid()
    for a, n, l in ((-158, 10, .05), (-24, 10, -.06)): blade_(e, 13, 6.6, n, 2.6, a, A, AL, l, mid=F[4])
    m = body(e, [(13, 4.4), (17.6, 7), (21.6, 12), (21.4, 18.6), (17.6, 23.4), (13, 24.8), (8.4, 23.4), (4.6, 18.6), (4.4, 12), (8.4, 7)], A, AL, -.04, 6)
    g = np.hypot((X - 12.6) / 6.2, (Y - 16.4) / 6.4); hole = m & (g < 1 + .16 * np.sin(np.arctan2(Y - 16.4, X - 12.6) * 7 + 1)); k = np.clip(np.digitize(-g, [-1, -.86, -.68, -.46, -.24]), 0, 5); e.c[hole] = np.array([rgb(c) for c in F[1:]])[k][hole]
    for P in ([(8, 12), (6.4, 9.4), (8, 7.6)], [(17.6, 12.4), (19.4, 11), (19.4, 8.6)], [(18, 20), (20.4, 20.4)], [(9, 21), (8, 23.4)], [(7, 18), (4.6, 18.6)], [(13, 10.6), (14, 8), (13, 6)]): line_(e, P, F[3]); e.dots([P[0]], F[5])
    e.dots([(6, 11), (7, 9)], A[3]); tube(e, [(13, 6), (12.6, 3), (14.4, 1.4)], 1, A, AL, .2); spark(e, (1, 14, F[4]), (1, 15, F[3]), (24, 17, F[4]), (24, 7, F[5]), (24, 8, F[3]), (2, 21, F[4]))
def stormberry_(e):  # drops of night under a little cloud, and a spark that jumps
    G, GL, B, BL, Y_ = stormberry.G, stormberry.GL, stormberry.B, stormberry.BL, stormberry.Y_
    for x, y, r, l in ((6.4, 14.4, 3.8, .03), (19.6, 14.4, 3.8, -.1), (13, 14, 4, .0), (9.2, 20.2, 4, .02), (17, 20.4, 4, -.06)): orb_(e, x, y, r, B, BL, l, part=.85); e.dots([(x + r * .3, y + r * .3)], B[5])
    for x, y, r, l in ((6, 9, 3.9, .02), (20, 9, 3.9, -.14), (10, 6, 4.4, .06), (16.4, 5.8, 4.5, -.04), (13, 9.4, 4.2, .0)): orb_(e, x, y, r, G, GL, l + .08, hi=0, part=.5, ry=r * .84)
    sticker(e, 9, 11, ['...ab', '..ab.', '.abb.', 'aabbb', '..ab.', '.ab..', '.b...', 'b....'], {'a': Y_[0], 'b': Y_[1]}, 'a8641c', .8); spark(e, (23, 19, Y_[1]), (24, 20, Y_[0]), (23, 21, Y_[1]), (24, 22, Y_[1]), (2, 20, Y_[1]), (1, 21, Y_[0]), (2, 22, Y_[1]))
def ghost_pepper_lantern_(e):  # folded like a paper lantern, two eyes and a small mouth, and something warm behind them
    G, GL, O, OL = ghostpepper.G, ghostpepper.GL, ghostpepper.O, ghostpepper.OL; X, Y = e.grid(); f = -.16 * (np.abs(((X - 13) / (1 - ((Y - 15) / 22) ** 2) / 3.5 + .5) % 1 - .5) < .12)
    for a, n, l in ((-164, 9, .04), (-16, 9, -.08)): blade_(e, 13, 6, n, 2.6, a, G, GL, l, mid=G[5])
    body(e, [(13, 5), (18, 5.6), (22, 9.4), (22, 15), (18.6, 20), (14.4, 22.6), (13, 25), (11.6, 22.6), (7.4, 20), (4, 15), (4, 9.4), (8, 5.6)], O, OL, .03, 6.6, f); body(e, [(8.6, 6.6), (10.4, 4.4), (13, 5), (15.6, 4.4), (17.4, 6.6), (15, 7), (13, 8.4), (11, 7)], G, GL, .06, 2); tube(e, [(13, 5), (12.6, 3), (14.4, 1.6)], 1.1, G, GL, .1)
    for x in (7, 15): sticker(e, x, 10, ['.dd.', 'dyyd', 'dYyd', 'doYd', '.dd.'], {'d': '5c1410', 'y': 'fff6b0', 'Y': 'ffd850', 'o': 'f89834'}, O[1], .3)
    sticker(e, 10, 16, ['d....d', 'yddddY', '.yyYY.', '..dd..'], {'d': '5c1410', 'y': 'fff6b0', 'Y': 'ffd850'}, O[1], .2); e.dots([(6, 9), (6, 8), (7, 8)], O[6])
def first_seed_fruit_(e):  # green glass with old letters, and a small light that goes round inside
    F, A, AL, W_ = firstseed.F, firstseed.A, firstseed.AL, firstseed.W_; X, Y = e.grid()
    for a, n, R, l in ((-160, 10, A, .05), (-22, 10, firstseed.R_, -.02), (-128, 8, firstseed.Y_, .0), (-56, 8.4, firstseed.B_, .0)): blade_(e, 13, 7, n, 2.3, a, R, AL, l, mid=R[5])
    body(e, [(13, 5.6), (17.4, 6), (21.6, 10), (22, 16), (18.4, 22), (13, 25), (7.6, 22), (4, 16), (4.4, 10), (8.6, 6)], A, AL, .02, 7); g = np.hypot((X - 13.4) / 6.4, (Y - 16) / 6.6); e.c[g < 1] = rgb(A[3]); e.c[g < .8] = rgb(F[2]); e.c[g < .58] = rgb(F[3]); e.c[g < .34] = rgb(F[4])
    for x0, y0, r in ((8, 9, ['x.x', '.x.', '.x.']), (17, 9, ['xx', '.x', 'x.']), (6, 15, ['x', 'x', 'x']), (19, 16, ['x.', 'xx', 'x.']), (11, 21, ['x.x.x', '.x.x.'])): [e.dots([(x0 + i, y0 + j)], A[6]) for j, q in enumerate(r) for i, c in enumerate(q) if c == 'x']
    e.dots([(13, 15), (14, 15), (13, 16)], 'ffffff'); e.dots([(6, 10), (6, 9), (7, 8)], 'ffffff'); tube(e, [(13, 7), (12.6, 3.6), (14.6, 1.6)], 1, W_, '2c3444', .1); spark(e, (2, 20, F[4]), (1, 21, F[3]), (23, 22, F[4]), (24, 9, F[4]), (25, 8, F[3]), (1, 11, F[3]))
def potato_(e):  # two of them, earth still in the eyes
    PO, PL = potato.PO, potato.PL; X, Y = e.grid(); sp = .05 * np.sin(X * 2.3 + Y * 1.1) * np.sin(Y * 2.1 - X)
    body(e, [(12, 3.4), (18, 2), (23.4, 5), (24.6, 11), (21.4, 15.6), (15, 15), (11, 10)], PO, PL, -.1, 5.4, sp); body(e, [(2, 13), (5, 8.4), (10.6, 7.4), (16.4, 9.6), (20.6, 14), (20, 20), (15, 23.8), (8, 23.4), (3, 19)], PO, PL, .04, 7, sp, part=.8)
    for x, y in ((8, 12), (14, 14), (10, 18), (16, 19), (5, 16), (19, 6), (21, 11)): e.dots([(x, y), (x + 1, y)], PO[1]); e.dots([(x, y + 1), (x + 1, y + 1)], PO[5]); e.dots([(x - 1, y)], PO[2])
    e.dots([(6, 10), (7, 10), (5, 11)], PO[6]); e.dots([(12, 22), (6, 21), (17, 22)], '583430')
def wheat_(e):  # three heavy ears, every grain with its whisker, tied with red
    Y_, YL = wheat.Y_, wheat.YL; S_ = ['7c5a20', 'ae8434', 'd2ac50', 'ecd080', 'fceebc']
    for P, l in (([(7.4, 24.4), (12.4, 17), (17, 11)], -.06), ([(18.6, 24.4), (13.6, 17), (9, 11)], .03), ([(10.6, 24.6), (13, 17), (13, 11)], -.02), ([(15.6, 24.6), (13, 17), (13, 11)], .05)): tube(e, P, 1, S_, YL, l)
    for x, y, a, l in ((17, 12.6, -56, -.1), (9, 12.6, -124, .05), (13, 12.4, -90, .0)):
        c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); [e.dots([(x + c * k - s_ * d * 2.8, y + s_ * k + c * d * 2.8)], Y_[2]) for d in (-1, 1) for k in (3, 6, 8.6)]
        m = tube(e, [(x, y), (x + c * 5, y + s_ * 5), (x + c * 10.6, y + s_ * 10.6)], [1.5, 2.4, 2.3, .7], Y_, YL, l, lambda t, v: .2 * (((t * 10.6 + np.abs(v) * -1.5) % 2.4) < 1.5) - .16 - .14 * (np.abs(v) < .2), part=.8)
    body(e, [(10.2, 14.4), (13, 15.4), (15.8, 14.4), (16, 17), (13, 18), (10, 17)], ['6c1c20', 'a8302c', 'd8503c', 'f4846a', 'fcc0a8'], '3c0c14', .05, 2, part=.85); line_(e, [(15, 18), (18, 19), (18, 21)], 'd8503c')
def blueberry_(e):  # the grey bloom still on them, each with its little crown
    G, GL, B, BL = blueberry.G, blueberry.GL, blueberry.B, blueberry.BL; tube(e, [(13, 8), (13.4, 4), (11.6, 1.6)], .9, ['4c2c20', '7c4c30', 'ac7444'], '28141c', .1)
    for a, n, R, l in ((-162, 10.4, G, .05), (-20, 10.4, G, -.07), (-42, 8, blueberry.P, .0)): blade_(e, 13, 6.4, n, 2.6, a, R, GL, l, mid=R[5])
    for x, y, r, l in ((6.4, 11.6, 4, .04), (19.8, 11.8, 4, -.12), (13, 11, 4.2, .0), (9, 18.6, 4.6, .04), (17.6, 19, 4.5, -.06)):
        orb_(e, x, y, r, B, BL, l + .03, part=.85); e.dots([(x + r * .1, y + r * .12), (x + r * .1 + 1, y + r * .12)], B[0]); e.dots([(x + r * .1 - 1, y + r * .12), (x + r * .1, y + r * .12 - 1), (x + r * .1 + 1, y + r * .12 - 1), (x + r * .1 + 2, y + r * .12)], B[4]); e.dots([(x + r * .1, y + r * .12 + 1), (x + r * .1 + 1, y + r * .12 + 1)], B[3])
def lavender_(e):  # a bunch with its cuffs of whorls, tied with a ribbon
    F, FL, G, GL = lavender.F, lavender.FL, lavender.G, lavender.GL
    for P, l in (([(9, 24.6), (12.6, 18), (17, 10)], -.08), ([(17, 24.6), (13.4, 18), (9, 10)], .03), ([(13, 25), (13, 17), (13, 9)], .05), ([(6.6, 23.4), (12, 18), (20, 13)], -.04), ([(19.4, 23.4), (14, 18), (6, 13)], .0)): tube(e, P, .9, G, GL, l)
    for x, y, a, n, l in ((19.4, 14.6, -50, 9, -.14), (6.6, 14.6, -130, 9, .06), (16.8, 13, -72, 11, -.07), (9.2, 13, -108, 11, .07), (13, 13.6, -90, 12, .02)):
        c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); tube(e, [(x, y), (x + c * n * .5, y + s_ * n * .5), (x + c * n, y + s_ * n)], [1.5, 2.1, 1.7, .7], F, FL, l, lambda t, v, n=n: .18 * np.cos(t * n * 2.5) + .1 * np.sign(np.sin(v * 5 + t * n * 2.5)) * (np.abs(v) < .9), part=.8)
    body(e, [(9.8, 17), (13, 18), (16.2, 17), (16.4, 19.6), (13, 20.6), (9.6, 19.6)], ['8c5470', 'c484a0', 'ecb4c8', 'fcdce4', 'fff4f4'], '4c2040', .05, 2, part=.85); line_(e, [(15, 20), (18, 22), (18, 24)], 'ecb4c8')
def tulip_(e):  # two cups, one red and one orange, just cut
    G, GL, T, TL, U, UL = tulip.G, tulip.GL, tulip.T, tulip.TL, tulip.U, tulip.UL; tube(e, [(18.6, 11), (17, 18), (13.4, 25)], 1.1, G, GL, -.02); tube(e, [(9.4, 12), (11, 18), (13, 25)], 1.1, G, GL, .06); blade_(e, 13.4, 24.6, 13, 2.4, -36, G, GL, -.08, mid=G[4]); blade_(e, 12.6, 24.6, 12.6, 2.6, 214, G, GL, .05, mid=G[5])
    for x, y, z, R, L_, l in ((19, 12.4, .8, U, UL, -.08), (9, 14.6, 1, T, TL, .03)):
        q = lambda P: [(x + a * z, y + b * z) for a, b in P]; body(e, q([(-3, 0), (-3.6, -8), (-1, -13), (1.4, -10), (4, -13), (4.6, -6), (3, 0)]), R, L_, l - .22, 3)
        for P, d in (([(0, 0), (-5, -1.4), (-6.8, -6), (-6.6, -12.4), (-3.4, -10), (-.6, -6)], .04), ([(0, 0), (5, -1.4), (6.8, -6), (6.4, -12), (3.4, -10), (.6, -6)], -.12), ([(0, .4), (-3.4, -1.6), (-3.8, -6), (0, -11), (3.8, -6), (3.4, -1.6)], .05)): body(e, q(P), R, L_, l + d, 3.6, part=.72)
        line_(e, q([(0, -2), (0, -8)]), R[5]); e.dots(q([(-5, -8), (-5, -7)]), R[6])
def artichoke_(e):  # scales like a shut armour, violet at every tip
    A, AL = artichoke.A, artichoke.AL; VT = 'a860b8'; VD = '6c3c80'; tube(e, [(13, 20), (13.4, 24.8)], 2, A, AL, .04); body(e, [(13, 2), (18, 4.4), (22.4, 10), (22.6, 16), (18, 21.4), (13, 22.6), (8, 21.4), (3.4, 16), (3.6, 10), (8, 4.4)], A, AL, -.2, 7)
    for y, xs, w in ((7.6, (10.4, 15.6), 2.5), (10.4, (7.4, 13, 18.6), 2.8), (13.8, (4.8, 10.2, 15.8, 21.2), 2.9), (17.2, (6.6, 13, 19.4), 3), (20.6, (9.4, 16.6), 3)):
        for x in xs: body(e, [(x, y - 5), (x + w * .8, y - 2), (x + w * .9, y + .8), (x, y + 2.2), (x - w * .9, y + .8), (x - w * .8, y - 2)], A, AL, .1 - .016 * (x - 13) - .008 * (y - 12), 2.6, part=.66); e.dots([(x, y - 4)], VT); e.dots([(x - 1, y - 3), (x, y - 3)], VT if x < 15 else VD)
def snow_lotus_(e):  # petals like thin ice, rose at the root, a warm heart, one drop of melted snow
    G, GL, P_, PL, R = snowlotus.G, snowlotus.GL, snowlotus.P, snowlotus.PL, snowlotus.R
    for a, n, l in ((172, 11, .04), (8, 11, -.08), (146, 9, .0), (34, 9, -.1)): blade_(e, 13, 20, n, 3, a, G, GL, l, mid=G[5])
    def petal(a, n, w, l, y=20): c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); q = lambda u, v: (13 + u * c - v * s_, y + u * s_ + v * c); body(e, [q(0, -1), q(n * .55, -w), q(n * .86, -w * .5), q(n, 0), q(n * .86, w * .5), q(n * .55, w), q(0, 1)], P_, PL, l, 2.6, part=.6); e.dots([q(n * .25, 0), q(n * .36, 0)], R[3]); e.dots([q(n * .92, 0)], R[3])
    for a, n, w, l in ((-90, 17, 3.2, -.14), (-116, 16.4, 3.2, -.06), (-64, 16.4, 3.2, -.18), (-142, 14, 3, .0), (-38, 14, 3, -.16), (-168, 12, 2.8, .04), (-12, 12, 2.8, -.12)): petal(a, n, w, l)
    for a, n, w, l in ((-104, 11, 3, .02), (-76, 11, 3, -.07), (-134, 10.4, 2.9, .06), (-46, 10.4, 2.9, -.08)): petal(a, n, w, l, 21)
    body(e, [(10.4, 17.4), (13, 15.6), (15.6, 17.4), (15, 20), (13, 21), (11, 20)], ['b06c1c', 'e08c1c', 'f4b42c', 'fcd050', 'ffe888'], '7c3c24', -.06, 2, part=.5)
    for a, n, w, l in ((-158, 9.6, 3, .1), (-22, 9.6, 3, -.05), (168, 7, 2.6, .1), (12, 7, 2.6, -.04)): petal(a, n, w, l, 21.6)
    spark(e, (3, 4, 'ffffff'), (23, 3, 'ffffff'), (22, 3, 'd0e4f6'), (24, 3, 'd0e4f6'), (23, 2, 'd0e4f6'), (23, 4, 'd0e4f6'))
def singing_bellflower_(e):  # three glass bells on an arch, each with its clapper; rings in the air where one hums
    G, GL, B, BL = bellflower.G, bellflower.GL, bellflower.B, bellflower.BL; tube(e, [(11, 24.6), (9.6, 15), (11, 6), (16, 2.6), (21, 5)], [1.1, 1, .9, .8], G, GL, .08); blade_(e, 10.6, 24.6, 12, 2.4, -42, G, GL, -.06, mid=G[4]); blade_(e, 10.6, 24.6, 10, 2.4, 214, G, GL, .04, mid=G[5])
    for x, y, z, l in ((20.6, 5.4, 1, -.08), (13.4, 4.2, .92, .0), (5.4, 7, 1.02, .06)):
        if x < 8: tube(e, [(10, 7), (7.6, 4.6), (5.4, 6.4)], .8, G, GL, .1)
        q = lambda P: [(x + a * z, y + b * z) for a, b in P]; body(e, q([(0, 0), (2.4, .8), (3.2, 4), (3.6, 7), (5, 9.4), (2.4, 9.2), (0, 10), (-2.4, 9.2), (-5, 9.4), (-3.6, 7), (-3.2, 4), (-2.4, .8)]), B, BL, l, 3.4, part=.8); line_(e, q([(-.6, 2), (-1, 8)]), B[5]); line_(e, q([(1.6, 2), (2, 8)]), B[1]); e.dots(q([(-2, 3), (-2.2, 4)]), B[6]); e.dots(q([(0, 10.4), (0, 11.2)]), 'fcd45c'); body(e, q([(-1.6, .6), (0, -1), (1.6, .6), (0, 1.6)]), G, GL, .06, 1.4)
    spark(e, (1, 19, 'c4f6ff'), (2, 20, 'c4f6ff'), (3, 20, '84dcf8'), (5, 20, '84dcf8'), (6, 20, 'c4f6ff'), (24, 18, 'c4f6ff'), (23, 19, '84dcf8'), (21, 19, '84dcf8'))
def glass_pear_(e):  # you see its seeds, the light bends at its edge, and it throws a small piece of rainbow
    G, GL, B, BL = glasspear.G, glasspear.GL, glasspear.B, glasspear.BL; X, Y = e.grid(); blade_(e, 13, 5, 10.4, 2.8, -20, G, GL, -.02, mid=G[5]); m = body(e, [(12, 4.4), (15, 5), (16.4, 9), (18.6, 13), (21, 17), (19.6, 22.4), (14.6, 24.8), (9, 24.6), (4.6, 21.6), (4, 16.6), (6.8, 12.6), (8.6, 8.6), (9.4, 5)], B, BL, .04, 4.4)
    d = depth(m); i = m & (d > 3); e.c[i] = (e.c[i] * .45 + np.array(rgb('bcecf0')) * .55).astype(int); e.c[i & (X + Y > 33)] = rgb('a4dcec'); e.c[i & (X + Y < 24)] = rgb('dcf8fa')
    line_(e, [(8, 10), (6.6, 14), (5.8, 18)], 'ffffff'); line_(e, [(9, 10), (7.8, 14)], 'ffffff'); e.dots([(7, 20), (8, 22)], 'ffffff'); e.dots([(18, 19), (18, 20), (17, 22)], 'f0ffff'); sticker(e, 11, 16, ['.a.a', 'ab.b', 'ab.b', '.b..'], {'a': '6c98b0', 'b': '48748c'}, '94ccd8', .3); [e.dots([(12 + k, 11 + k), (13 + k, 11 + k)], c) for k, c in enumerate(('fcb4b8', 'fce09c', 'b8f0b4', 'b4ccfc'))]
    tube(e, [(12, 5), (12.4, 2.8), (10.8, 1.4)], 1, ['4c2c20', '7c4c30', 'ac7444', 'd4a064'], '28141c', .1)
def candy_cloud_(e):  # spun sugar on a striped stick, still turning
    P_, B, K, WH = candycloud.P, candycloud.B, candycloud.K, candycloud.WH; L_ = candycloud.L_; X, Y = e.grid()
    tube(e, [(13, 14), (13, 24.6)], 1.9, WH, L_, .2, lambda t, v: 0 * t); m = (np.abs(X - 13) < 1.9) & (Y > 15) & (Y < 25); st = m & ((Y + X * .9) % 4.4 < 2.1); e.c[st] = rgb(K[1]); e.c[st & (X < 12.6)] = rgb(K[2])
    for x, y, r, R, l in ((13, 6, 5.2, P_, .0), (19.4, 7, 4.4, B, -.12), (6.8, 7, 4.5, B, .05), (21, 12, 4, P_, -.14), (5, 12.4, 4, P_, .05), (16.4, 11.6, 4.8, B, -.05), (9.6, 12.4, 4.9, P_, .03), (14, 15.4, 3.7, P_, -.08)):
        body(e, [(x + r * np.cos(a) * (1 + .06 * np.sin(a * 6)), y + r * .9 * np.sin(a) * (1 + .06 * np.sin(a * 6))) for a in np.linspace(0, 2 * np.pi, 18)[:-1]], R, L_, l + .05, 4.4, part=.45); q = [(x + r * k * np.cos(k * 7 + x), y + r * .9 * k * np.sin(k * 7 + x)) for k in np.linspace(.15, .72, 14)]; e.dots(q, R[2]); e.dots([(x - r * .4, y - r * .5), (x - r * .4 + 1, y - r * .5)], R[6])
    spark(e, (24, 3, P_[4]), (2, 3, B[4]), (23, 20, B[4]), (3, 19, P_[4]), (24, 2, 'ffffff'))
def clockwork_melon_(e):  # brass ribs and screws, a dial that runs, and one piece of the shell open on the wheels
    M, ML, D, G, GL = clockmelon.M, clockmelon.ML, clockmelon.D, clockmelon.G, clockmelon.GL; X, Y = e.grid(); rb = -.13 * (np.abs(((X - 13) / np.sqrt(np.clip(1 - ((Y - 15) / 12) ** 2, .05, 1)) / 4.4 + .5) % 1 - .5) < .1)
    body(e, [(13, 4.8), (18, 5.2), (22.6, 8.6), (24.4, 14), (22.8, 20), (18, 24), (13, 24.8), (8, 24), (3.2, 20), (1.6, 14), (3.4, 8.6), (8, 5.2)], M, ML, .0, 7.4, rb)
    d = disc(e, 9.6, 14, 5.6, 5.6, M, ML, .22, part=.55); e.c[d < .78] = rgb(D[2]); e.c[(d < .78) & (X + Y < 21)] = rgb(D[3]); e.c[(d < .78) & (X + Y > 26.4)] = rgb(D[1]); e.dots([(9, 10), (13, 14), (9, 17), (6, 14)], D[0]); e.dots([(9, 14), (9, 13), (9, 12), (10, 14), (11, 15)], ML); e.dots([(9, 14)], 'c83c2c')
    h = inside(e, [(17, 11), (21.6, 10.4), (22.6, 15), (20.6, 19.6), (16.6, 19), (16.2, 14.6)]); lay(e, h, .1, ['180a10', '2c1418'], ML, part=.5)
    for x, y, r, R in ((19, 13, 2.3, M), (18.4, 17, 1.9, M)): a = np.arctan2(Y - y, X - x); q = h & (np.hypot(X - x, Y - y) < r + .45 * np.sign(np.sin(a * 6))); e.c[q] = rgb(R[4]); e.c[q & (X + Y > x + y + 1)] = rgb(R[2]); e.dots([(x, y)], ML)
    e.dots([(5, 8), (20, 7), (14, 22), (5, 20), (20, 21)], M[6]); e.dots([(6, 9), (21, 8), (15, 23), (6, 21), (21, 22)], M[1]); tube(e, [(13, 5.4), (13.4, 3), (16, 2), (17.6, 3.4)], [1.5, 1.1, 1, 1], M, ML, .06); e.dots([(12, 5), (14, 5)], M[1])
def starfall_pumpkin_(e):  # night inside a pumpkin; where it broke when it came down, the star still glows
    G, GL, B, BL, Y_ = starfall.G, starfall.GL, starfall.B, starfall.BL, starfall.Y_; X, Y = e.grid()
    for x, w, h, l in ((4.9, 4, 7.4, .02), (21.1, 4, 7.4, -.2), (8.6, 4.6, 8.8, .1), (17.6, 4.6, 8.8, -.1), (13.1, 4.4, 9.4, .06)): body(e, [(x + w * np.cos(a), 15.6 + h * np.sin(a) * (1 if np.sin(a) > 0 else .92)) for a in np.linspace(0, 2 * np.pi, 20)[:-1]], B, BL, l, 4.4, part=.5)
    Q = [(12, 9), (13, 11), (11, 13), (13, 15), (12, 17), (14, 19), (12, 21), (13, 24)]; e.dots([(x + d, y) for x, y in smooth(Q, 6, 0) for d in (-1, 1)], Y_[0]); e.dots(smooth(Q, 6, 0), Y_[2]); e.dots([(13, 11), (13, 15), (13, 19)], Y_[3])
    e.dots([(4, 12), (7, 17), (18, 12), (21, 16), (17, 20), (9, 21), (6, 21), (22, 12)], 'ffffff'); e.dots([(8, 11), (17, 16), (3, 17), (20, 20)], Y_[2]); e.dots([(6, 9), (5, 10)], B[6])
    body(e, [(9.4, 8), (11, 6.4), (13, 7), (15.4, 6.4), (17, 8.2), (14.6, 9), (13, 10.2), (11.4, 9)], G, GL, .02, 2); tube(e, [(13.2, 8), (12.8, 5), (14.6, 2.6), (16.4, 2.4)], [2, 1.5, 1.7], G, GL, .1)
    spark(e, (22, 3, Y_[3]), (21, 3, Y_[1]), (23, 3, Y_[1]), (22, 2, Y_[1]), (22, 4, Y_[1]), (3, 5, Y_[2]))
def coconut_(e):  # one whole with its three eyes, one half with the white inside and a little water
    N = orchard.NUT; NL = '2a1214'; X, Y = e.grid(); fb = .09 * np.sin(X * 2.4 + Y * .8) + .05 * np.sin(X * .7 - Y * 2.9); body(e, [(13, 2), (18.6, 2.6), (23, 6.6), (24, 12), (21.4, 17.4), (15, 19), (9, 17), (6.4, 12), (7.4, 6)], N, NL, -.03, 6.6, fb); [e.dots([(x, y), (x + 1, y), (x, y + 1)], NL) for x, y in ((15, 6), (19, 7), (16, 10))]
    for P in ([(12, 2.4), (10.4, .8)], [(21, 4), (23, 2.4)], [(23.6, 13), (25, 14.4)]): line_(e, P, N[3])
    d = disc(e, 9.4, 17, 8.2, 7.6, N, NL, .02); e.c[(d < .86)] = rgb('e0d8d0'); e.c[(d < .82)] = rgb('fffdf4'); q = np.hypot((X - 9.8) / 5.4, (Y - 17.6) / 4.8); e.c[q < 1] = rgb('c4c8c8'); e.c[(q < 1) & (Y > 16)] = rgb('e4ece8'); e.c[(q < .9) & (Y > 18.4)] = rgb('b4e0e4'); e.c[(q < .9) & (Y > 18.4) & (Y < 19.4)] = rgb('e8fcfc'); e.dots([(8, 21), (11, 20)], 'ffffff')
def mango_(e):  # fat above, a beak below, its cheek red from the sun; still warm
    R, G, GL = orchard.MANF, orchard.MANGOL, '08242a'; X, Y = e.grid(); m = body(e, [(7, 6), (12, 4.6), (17.4, 7), (21.6, 11.6), (24, 17), (24.4, 20.4), (22.4, 21.6), (19.4, 23), (14, 23.6), (8, 21.4), (3.4, 17), (1.8, 11.6), (3.4, 7.8)], R, '4c1418', .06, 7)
    L = .5 - .035 * (X - 13) - .03 * (Y - 14); rd = m & (np.hypot((X - 6.6) / 7.6, (Y - 9) / 7) + .12 * ((X + Y) % 2 < 1) < 1); RC = ['8c1c20', 'c03428', 'e4543c', 'f47c50', 'fca878', 'ffd0a8']; e.c[rd] = np.array([rgb(c) for c in RC])[np.clip(np.digitize(L - .1, CUT), 0, 5)][rd]; e.dots([(6, 8), (6, 9), (7, 7), (5, 10)], 'ffe4c8'); [e.dots([(x, y)], R[2]) for x, y in ((15, 12), (19, 15), (13, 17), (17, 19), (10, 19), (21, 19))]
    blade_(e, 9.6, 5.6, 13, 3, -8, G, GL, -.02, mid=G[5]); tube(e, [(9.4, 6), (9, 3.4), (10.6, 1.6)], 1, ['4c2c20', '7c4c30', 'ac7444', 'd4a064'], '28141c', .1)
def lychee_(e):  # a bunch in rough red coats, one peeled: cold white glass
    R = orchard.LYCF; G = orchard.LYCH; X, Y = e.grid(); bp = .14 * (((X - .5).astype(int) + 2 * (Y - .5).astype(int)) % 4 == 0) - .1 * (((X - .5).astype(int) + 2 * (Y - .5).astype(int)) % 4 == 2); tube(e, [(13, 11), (13, 5), (11, 1.4)], .9, ['4c2c20', '7c4c30', 'ac7444'], '28141c', .1)
    for a, n, l in ((-164, 10.6, .05), (-18, 10.6, -.08)): blade_(e, 13, 5.4, n, 2.6, a, G, '0a201c', l, mid=G[5])
    for x, y, r, l in ((6.8, 12, 4.8, .03), (19.4, 12, 4.8, -.13), (13, 13, 5, .0)): body(e, [(x + r * np.cos(a), y + r * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 18)[:-1]], R, '2c0814', l, 5, bp, part=.85); e.dots([(x - 2, y - 2)], R[6])
    W = ['8c7c98', 'b8a8c0', 'd8d0dc', 'f0ecee', 'ffffff', 'ffffff']
    body(e, [(13 + 4.9 * np.cos(a) + 5, 19.4 + 4.9 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 18)[:-1]], W, '3c2c48', .02, 5, part=.85); body(e, [(13, 19), (15, 21.4), (18, 20.8), (21, 21.6), (23, 19.4), (22.4, 23), (18, 25), (14.4, 23.4)], R, '2c0814', -.05, 3, bp, part=.8); e.dots([(16, 17), (15, 18)], 'ffffff'); r = 4.6; x, y = 7.6, 20; body(e, [(x + r * np.cos(a), y + r * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 18)[:-1]], R, '2c0814', .05, 5, bp, part=.85); e.dots([(x - 2, y - 2)], R[6])
def starfruit_(e):  # one whole with its five edges, one slice: a star, of course
    R = orchard.STARF; RL_ = '4c2c0c'; body(e, [(8, 2), (13, 2.6), (19, 6), (23.4, 12), (24, 18), (19.4, 16.4), (13, 13.4), (8, 9)], R, RL_, -.04, 4); line_(e, [(8, 3), (14, 6), (20, 11), (23.4, 17)], R[1]); line_(e, [(9, 3), (15, 6), (21, 11)], R[6]); line_(e, [(9, 6.4), (14, 10.4), (20, 14.6)], R[2]); line_(e, [(13, 3.4), (19, 7.4), (22.4, 12)], R[5]); tube(e, [(8.4, 2.8), (6, 1.4)], .9, orchard.STARL, '14301c', .1)
    c, d = 10, 16.6; P = [(c + (9 if i % 2 == 0 else 4.4) * np.cos(a), d + (8.6 if i % 2 == 0 else 4.2) * np.sin(a)) for i, a in enumerate(np.linspace(0, 2 * np.pi, 11)[:-1] - 1.57)]; X, Y = e.grid(); m = inside(e, P); m |= grow1(m) & (np.hypot(X - c, Y - d) < 8); lay(e, m, .5 - .02 * (X - c) - .02 * (Y - d), R, RL_, part=.9); w = depth(m) > 1.3; e.c[w] = rgb(R[5]); e.c[depth(m) > 2.4] = rgb(R[6])
    for i in range(5): a = i * 2 * np.pi / 5 - 1.57; e.dots([(c + np.cos(a) * k, d + np.sin(a) * k) for k in (5, 6)], R[4]); e.dots([(c + np.cos(a) * 2.8, d + np.sin(a) * 2.8)], 'a86c24'); e.dots([(c + np.cos(a) * 2, d + np.sin(a) * 2)], '7c4818')
    e.dots([(c, d)], R[3])
def citrus(e, R, L_, IN, leafR, y0, half, spot):  # shared only by the two fruits that are built the same: a whole one and a half with its rooms
    X, Y = e.grid(); pr = .05 * np.sin(X * 3.1 + Y * 1.3) * np.sin(Y * 2.7); body(e, [(15, y0), (20, y0 + 1), (23.6, y0 + 5), (23.4, y0 + 10.6), (19, y0 + 14.4), (13, y0 + 14.4), (8.4, y0 + 10.6), (7.8, y0 + 5), (10.4, y0 + 1)], R, L_, -.02, 6.6, pr); e.dots([(11, y0 + 3), (11, y0 + 4), (12, y0 + 2)], R[6]); x, y, r = half; d = disc(e, x, y, r, r * .96, R, L_, .06); e.c[d < .87] = rgb(IN[0]); i = d < .76; e.c[i] = rgb(IN[1]); e.c[i & (X + Y > x + y + 3)] = rgb(IN[2]); e.c[i & (X + Y < x + y - 4)] = rgb(IN[3])
    for k in range(8): a = k * np.pi / 4 + .39; e.dots([(x + np.cos(a) * q, y + np.sin(a) * q) for q in np.arange(.5, r * .78, .7)], IN[0])
    e.dots([(x, y), (x - 1, y)], IN[0]); [e.dots([(x + a, y + b)], spot) for a, b in ((2, -3), (-4, 1), (3, 2), (-1, 4))]
def lime_(e):  # shiny and hard, with a nipple at its end; cut, it stings your eyes
    F = orchard.LIMEF; blade_(e, 16, 5.4, 9.6, 2.7, -14, orchard.LIMEG, '0c2420', -.04, mid=orchard.LIMEG[5]); citrus(e, F, '14301c', ('f4fcd0', 'b8e454', '8cc838', 'd8f484'), None, 4, (9.4, 16.8, 7.9), 'f4ffb8'); tube(e, [(16, 5), (15.4, 2.6)], .9, ['4c2c20', '7c4c30', 'ac7444'], '28141c', .1)
def mandarin_(e):  # loose in its skin, two leaves still on, and half of it waiting
    F = orchard.MANDF; G = orchard.LIMEG; [blade_(e, 15.4, 6, n, 2.6, a, G, '0c2420', l, mid=G[5]) for a, n, l in ((-20, 9, -.06), (-158, 10, .05))]; citrus(e, F, '4c1810', ('fff0cc', 'fca434', 'ec8420', 'fcc868'), None, 5, (9.2, 17.4, 7.6), 'ffe0a0'); tube(e, [(15.4, 6), (15, 3)], 1, ['2c4c20', '4c8434', '84c04c'], '142c1c', .1)
def cacao_(e):  # a ribbed pod, and one broken open: the beans sleep in white fluff
    F = orchard.CACF; L_ = '340c14'; rb = lambda t, v: .17 * np.cos(v * 6.6) - .03; tube(e, [(21, 2.6), (19, 10), (12, 17)], [1.4, 5.4, 4.6, .9], F, L_, -.04, rb); tube(e, [(21, 3), (23, 1.4)], 1, ['4c2c20', '7c4c30', 'ac7444'], '28141c', .1)
    tube(e, [(2.6, 12), (10, 17), (20.6, 23.6)], [1.4, 5.4, 5, 1], F, L_, .05, part=.85); tube(e, [(4, 13), (10.4, 17), (19, 22.4)], [1, 3.9, 3.5, .8], ['c8a894', 'e0ccbc', 'f4e8dc', 'fffaf4'], '8c3c20', .02, part=.5)
    for x, y in ((6, 13.6), (9.6, 15), (8.4, 18), (12.6, 17), (12, 20.4), (15.6, 19.6), (15.8, 22)): orb_(e, x, y, 1.75, ['5c2c34', '8c4c50', 'b47c78', 'd8aca0', 'f0d4c8', 'fff0e8', 'ffffff'], 'a87c74', .04, ry=1.4, part=.5, back=0)
def island_fig_(e):  # one whole with its dust, one split: a small red garden inside
    F = orchard.FIGF; L_ = '1c0c28'; X, Y = e.grid(); st = -.1 * (np.sin((X - 16.6) * 2.1) > .7)
    body(e, [(16.6, 2.6), (18.6, 6), (22.6, 10), (23.8, 15), (21, 19.6), (16, 20.6), (11, 19), (9.6, 14), (11.4, 9.4), (14.8, 6)], F, L_, -.06, 6, st); tube(e, [(16.6, 4.4), (17.6, 1.6)], 1, orchard.LYCH, '14302c', .1); e.dots([(13, 10), (12, 11), (12, 12)], F[6])
    body(e, [(7.6, 6.6), (9.6, 10), (14, 14), (15.4, 19), (12.6, 23.4), (7.6, 24.6), (3, 22.6), (1.4, 18), (2.8, 13), (6, 10)], F, L_, .0, 5, part=.9); P = [(7.8, 9), (9.4, 12), (12.6, 15), (13.6, 19), (11.4, 22.4), (7.8, 23.2), (4.2, 21.6), (3, 18), (4.2, 14), (6.6, 12)]; m = inside(e, smooth(P)); e.c[m] = rgb('f4e4c8'); d = depth(m); e.c[d > 1.4] = rgb('fcb4a0'); e.c[d > 2.2] = rgb('d84858'); e.c[(d > 2.2) & (X + Y > 27)] = rgb('b02c48'); e.c[(d > 3.4)] = rgb('8c1c3c'); i = (d > 1.4) & (((X - .5).astype(int) * 3 + (Y - .5).astype(int) * 2) % 5 == 0); e.c[i] = rgb('fce0a4')
KRAFT = ['6e4420', '9a682e', 'c8944a', 'e6bc72', 'f8dca0', 'fff2cc']; KRL = '3c2014'
ALL = dict(bok_choy=bok_choy, long_bean=long_bean, okra=okra_, red_chili=red_chili, eggplant=eggplant_, cucumber=cucumber_, pumpkin=pumpkin_, sweet_potato=sweet_potato_, purple_yam=purple_yam_, sweet_corn=sweet_corn_, tomato=tomato_, carrot=carrot_, cabbage=cabbage_, garlic=garlic_, soybean=soybean_, peanut=peanut_, rice=rice_, pineapple=pineapple_, watermelon=watermelon_, strawberry=strawberry_, passion_fruit=passion_fruit_, banana=banana_, roselle=roselle_, grapes=grapes_, sugarcane=sugarcane_, coffee_bean=coffee_bean_, tea_leaf=tea_leaf_, vanilla_pod=vanilla_pod_, ginger=ginger_, mint=mint_, hibiscus=hibiscus_, sunflower=sunflower_, butterfly_pea=butterfly_pea_, cosmos=cosmos_, cotton=cotton_, moonfruit=moonfruit_, emberfruit=emberfruit_, stormberry=stormberry_, ghost_pepper_lantern=ghost_pepper_lantern_, first_seed_fruit=first_seed_fruit_, potato=potato_, wheat=wheat_, blueberry=blueberry_, lavender=lavender_, tulip=tulip_, artichoke=artichoke_, snow_lotus=snow_lotus_, singing_bellflower=singing_bellflower_, glass_pear=glass_pear_, candy_cloud=candy_cloud_, clockwork_melon=clockwork_melon_, starfall_pumpkin=starfall_pumpkin_, coconut=coconut_, mango=mango_, lychee=lychee_, starfruit=starfruit_, lime=lime_, mandarin=mandarin_, cacao=cacao_, island_fig=island_fig_)
if __name__ == '__main__':
    import sys; N = sys.argv[2:] or list(ALL); show([bag(ALL[n])() for n in N], sys.argv[1], 12, (214, 184, 140), 5)
