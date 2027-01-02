# Bushes. A bush is several heads of leaves; in every head the leaves lie like feathers, the outer ones first, the young ones in the middle and lighter
from meadow import *
from frost import ICE, ICL, HAY_, HL, HIP
from timber import BARK, BL, stick, val, tufts, root, MOSS
GLOSS = ['0e3a34', '14563c', '1e7c44', '3ca24c', '68c054', '94dc64', 'ccf490']; GLS = '061e20'
SAGE = ['1c4440', '2c6450', '488c60', '74b478', '9cd08c', 'c0e4a4', 'e4f8cc']
LIMEY = ['204c24', '34742c', '5ca034', '90c83c', 'c4e858', 'ecfc94', 'fcffd8']
DEEP = ['12303a', '1c5046', '2c7650', '48985a', '78bc68', 'a8e088', 'e8fcc4']
def head(e, x, y, r, leaf, l=0., ry=.82, rings=3, seed=0, tilt=0., n0=5, ice=None):  # leaf(e, x, y, angle, size, light, k)
    g = np.random.default_rng(seed)
    for k in range(rings):
        q = 1 - k / rings; n = int(round(n0 + (rings - 1 - k) * 3.2)); o = g.random() * 360
        for j in sorted(range(n), key=lambda j: -np.sin(np.radians(o + 360 * j / n)) * .5 + g.random() * .4):
            a = o + 360 * j / n + (g.random() - .5) * 16; c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); d = r * q * .56; px_, py_ = x + c * d, y + s * d * ry + tilt * d
            (ice if ice and s * q < .12 + .5 * (g.random() - .5) else leaf)(e, px_, py_, np.degrees(np.arctan2(s * ry + .12, c)), 1 - .10 * k, l + .07 + .08 * k - .10 * s * q - .07 * c * q, j + k)
def close(e, R):  # a hole in the middle of a bush is dark, not open; gaps along the edge stay open
    a = np.pad(e.a > 0, 1); o = np.zeros_like(a); o[0] = o[-1] = o[:, 0] = o[:, -1] = True
    while True:
        n = (o | np.roll(o, 1, 0) | np.roll(o, -1, 0) | np.roll(o, 1, 1) | np.roll(o, -1, 1)) & ~a
        if (n == o).all(): break
        o = n
    h = (~o & ~a)[1:-1, 1:-1]; e.c[h] = rgb(R[0]); e.a |= h
def round_leaf(R, ln=7.2, wd=2.9, edge=None, rib=1, pw=.7, fat=.62, puff=.0): return lambda e, x, y, a, z, l, k: lf(e, x, y, ln * z, wd * z, a, l, R, R[0], edge, .18, fat, pw, rib, puff=puff, over=True)
def iced(ln, wd): return lambda e, x, y, a, z, l, k: lf(e, x, y, ln * z, wd * z, a, l + .16, ICE, ICE[2], None, .1, .62, .6, 0, puff=.06, over=True)
def twigs(e, x, f, L, R=BARK, seed=0, snow=1, tips=None):  # a bush without leaves. L: (where at the foot, how far out, how high, how thick); every arm forks twice; snow lies where it can
    g = np.random.default_rng(seed); X, Y = e.grid(); T = []; M = np.zeros((e.h, e.w), bool)
    def arm(x0, y0, a, ln, w, d):
        nonlocal M
        k = ln * (.45 + .2 * g.random()); b = a + (g.random() - .5) * 26; x1, y1 = x0 + np.cos(np.radians(a)) * k, y0 + np.sin(np.radians(a)) * k; x2, y2 = x1 + np.cos(np.radians(b)) * (ln - k), y1 + np.sin(np.radians(b)) * (ln - k)
        if d:
            for s_ in (-1, 1): q = .55 + .3 * g.random(); arm(x0 + (x1 - x0) * q if q < .7 else x1, y0 + (y1 - y0) * q if q < .7 else y1, a + s_ * (24 + 16 * g.random()), ln * (.50 + .14 * g.random()), w * .68, d - 1)
        M |= stick(e, [(x0, y0), (x1, y1), (x2, y2)], w, .04, R=R, ends=(0, 0)); T.append((x2, y2, b))
    for a, b, h, w in L: arm(x + a, f, np.degrees(np.arctan2(-h, b - a)), np.hypot(h, b - a), w, 2)
    if snow:
        n = val(e.w, e.h, 3, seed + 1); up = M & ~np.roll(M, 1, 0) & ~np.roll(M, 2, 0) & (n > .42); P = np.argwhere(up); e.dots([(c, r_ - 1) for r_, c in P], 'ffffff'); e.dots([(c, r_) for r_, c in P], 'dce8f8')
    return T
def lip(e, m):  # the lower edge of snow: one blue row, above it a pale one. Single dots that stick out are taken away first
    b = m & ~np.roll(m, -1, 0); u = np.roll(b, -1, 0) & m; e.c[u] = rgb(ICE[3]); e.c[b] = rgb(ICE[1])
def bed(e, x, f, w, seed=0, l=0.):  # the snow it stands in
    X, Y = e.grid(); m = ((X - x) / w) ** 2 + ((Y - f + .5) / 3.4) ** 2 < 1 + .3 * (val(e.w, e.h, 3, seed) - .5); m &= Y > f - 3; e.paint(m, .82 + l - .2 * (X - x) / w - .2 * (Y > f + .5), ICE, CUT, line=None); b = m & ~np.roll(m, -1, 0); e.c[b] = rgb(ICE[1]); e.a &= (Y < f + 3.6) & ((Y < f + 1) | m)
def lumps(e, L):  # snow that has slid together on a bush: (x, y, half width, height)
    X, Y = e.grid(); n = val(e.w, e.h, 2.6, 17) - .5
    for x, y, w, h in L: u = (X - x) / w; m = (np.abs(u) < 1) & (Y > y - h * np.sqrt(np.clip(1 - u * u, 0, 1)) + n) & (Y < y + 1.8 + 1.6 * n + .9 * np.sin(X * .62 + x)); e.paint(m, .80 - .22 * u - .12 * (Y > y), ICE, CUT, line=None); lip(e, m)
def stems(e, x, f, L): [stick(e, [(x + a * .3, f), (x + a, f - b)], 1.6, -.1, ends=(0, 0)) for a, b in L]
EMBER = ['5c1420', '941c24', 'c83c24', 'ec6c2c', 'fca044', 'fcd078', 'fff0c0']; EML = '2c0c18'; AMBER = ['64340c', '985414', 'd08420', 'f0b030', 'fcd458', 'fcf09c', 'fffcdc']; AML = '301808'; FADE = ['3c4428', '5c6430', '8c8c3c', 'bcb04c', 'dcd070', 'f4ecac', 'fffce0']
def bush(R=GLOSS, line=GLS):  # the plain one: broad shiny leaves, new ones yellow green; fire red in autumn
    e = Easel(74, 54); f = 50; L = round_leaf(R, 8.2, 3.3); stems(e, 37, f, ((-10, 9), (0, 12), (11, 9)))
    for x, y, r, l, s in ((23, f - 31, 12, -.06, 1), (50, f - 30, 12, -.14, 2), (37, f - 35, 13, .0, 3), (14, f - 17, 12, -.06, 4), (60, f - 17, 12, -.18, 5), (37, f - 21, 14, .02, 6), (24, f - 12, 13, -.02, 7), (50, f - 11, 13, -.12, 8), (37, f - 9, 11, -.08, 9)): head(e, x, y, r, L, l, seed=s)
    close(e, R); all_round(e, line, R, own_=(R[0],)); return e
def bush_2(): return bush(EMBER, EML)
def bush_3(): e = Easel(74, 54); f = 50; twigs(e, 37, f, ((-7, -25, 22, 1.9), (-3, -11, 33, 2.1), (1, 4, 36, 2.2), (4, 15, 31, 2.0), (7, 26, 20, 1.8)), seed=4); all_round(e, BL, BARK, own_=(BL,)); bed(e, 37, f, 19); return e
def busho(at=1):  # sea orange: narrow grey-green leaves, berries so close together that the branch disappears
    e = Easel(74, 56); f = 52; L = round_leaf(SAGE, 9.5, 1.7, fat=.8); stems(e, 37, f, ((-12, 12), (-2, 14), (12, 12)))
    for x, y, r, l, s in ((20, f - 32, 12, -.04, 11), (52, f - 32, 12, -.12, 12), (36, f - 37, 13, .02, 13), (12, f - 17, 12, -.04, 14), (61, f - 17, 12, -.16, 15), (37, f - 22, 14, .02, 16), (24, f - 11, 12, -.02, 17), (50, f - 11, 12, -.12, 18)): head(e, x, y, r, L, l, seed=s, n0=6)
    for P, n in () if at != 1 else (([(12, f - 20), (22, f - 27), (28, f - 36)], 9), ([(36, f - 15), (40, f - 25), (38, f - 36)], 9), ([(60, f - 18), (53, f - 26), (50, f - 35)], 8), ([(20, f - 7), (28, f - 12), (32, f - 18)], 6), ([(46, f - 6), (51, f - 11), (57, f - 12)], 5)):
        q = curve(P, 60)
        for k in range(n): x, y = q[int(4 + k * 52 / n)]; orb(e, x + (1.9 if k % 2 else -1.7), y, 2.1, MAR, MRL, .02, 2.6, hi=1, back=0)
    [face(e, x, y, 3.3, 3.0, 4, GOLD, GOLD[1], 30 * x, None, l=.05, sep=2) for x, y in ((11, f - 23), (19, f - 31), (25, f - 38), (32, f - 32), (39, f - 41), (44, f - 27), (52, f - 35), (61, f - 24), (55, f - 16), (36, f - 18), (22, f - 18), (16, f - 11), (29, f - 9), (47, f - 9), (63, f - 12))] if at == 0 else 0; close(e, SAGE); all_round(e, '0e2c2c', SAGE, own_=(SAGE[0], MRL)); return e
def busho_0(): return busho(0)
def busho_3():  # the leaves are gone, the berries stay: birds live on them
    e = Easel(74, 56); f = 52; T = twigs(e, 37, f, ((-6, -28, 18, 1.8), (-3, -16, 33, 2.0), (1, 2, 38, 2.2), (4, 18, 32, 2.0), (7, 28, 17, 1.8)), seed=9)
    for k, (x, y, a) in enumerate(sorted(T, key=lambda t: t[1])):
        for j in range(3): orb(e, x - np.cos(np.radians(a)) * j * 2.6 + (1.3 if j % 2 else -1), y - np.sin(np.radians(a)) * j * 2.6, 1.9, MAR, MRL, .02, 2.6, hi=1, back=0)
        if k % 2 == 0: e.dots([(x - 1, y - 2.4), (x, y - 2.4), (x + 1, y - 2.4), (x, y - 3.2)], 'ffffff')
    all_round(e, BL, BARK, own_=(BL, MRL)); bed(e, 37, f, 20, 3); return e
CAM = ['6c1440', 'a8285c', 'e04c84', 'fc80a8', 'fcb4c8', 'ffe0e8', 'ffffff']; CAML = '380a28'
def bushp(at=1):  # camellia: dark leaves like leather, flowers as large as a fist, petals laid round and round
    e = Easel(76, 58); f = 54; L = round_leaf(DEEP, 8, 3.4, pw=.8); I = iced(8.4, 4) if at == 3 else None; stems(e, 38, f, ((-10, 10), (1, 12), (11, 10)))
    for x, y, r, l, s in ((24, f - 34, 12, -.04, 21), (51, f - 33, 12, -.12, 22), (38, f - 39, 12, .02, 23), (14, f - 18, 12, -.04, 24), (62, f - 18, 12, -.16, 25), (38, f - 23, 14, .02, 26), (24, f - 11, 12, .0, 27), (52, f - 11, 12, -.10, 28), (38, f - 9, 10, -.06, 29)): head(e, x, y, r, L, l, seed=s, ice=I)
    def cam(x, y, z):
        for k, (r_, n) in enumerate(((7, 6), (4.9, 5), (2.9, 4))): face(e, x - k * .2, y - k * .5, r_ * z, r_ * .86 * z, n, CAM, CAML if k == 0 else CAM[1], 20 + k * 34, None, l=-.10 + .07 * k, deep=.18, sep=1, cut=.10)
        e.dots([(x - .5, y - 1.5), (x + .5, y - 1.5), (x - .5, y - .5)], GOLD[4]); e.dots([(x + .5, y - .5)], GOLD[2])
    if at == 3: lumps(e, ((23, f - 42, 9, 5), (51, f - 42, 9, 5), (38, f - 50, 9, 5), (12, f - 24, 7, 4), (64, f - 24, 7, 4)))
    for x, y, z in () if at == 2 else ((17, f - 27, 1), (40, f - 37, 1.08), (57, f - 25, .96), (32, f - 16, 1.05), (51, f - 9, .84)): cam(x, y, z)
    for x, y in ((28, f - 42), (11, f - 12), (63, f - 12)) + (((17, f - 27), (40, f - 37), (57, f - 25), (32, f - 16), (51, f - 9), (46, f - 22), (22, f - 17)) if at == 2 else ()): orb(e, x, y, 2.5, CAM, CAML, .0, 2.5, hi=0, back=0); e.dots([(x - 1, y + 2), (x, y + 2.5), (x + 1, y + 2)], DEEP[4])
    close(e, DEEP); all_round(e, '081c28', DEEP, own_=(DEEP[0], CAML) + ((ICE[0], ICE[1], ICE[2]) if at == 3 else ())); bed(e, 38, f, 24, 5) if at == 3 else 0; return e
def bushp_2(): return bushp(2)
def bushp_3(): return bushp(3)  # it flowers in the snow
HYD_ = ['343090', '5458c4', '7c8cec', 'a8bcfc', 'd0dcff', 'f0f4ff', 'ffffff']; HYL = '181850'; HYP_ = ['5c2890', '8c48c0', 'b878e8', 'd8a8f8', 'ecd0fc', 'fbf0ff', 'ffffff']
HYG = ['3c6834', '64903c', '94b84c', 'c0dc70', 'e0f4a4', 'f8fcdc', 'ffffff']; HYR = ['6c3458', '985078', 'c07c98', 'dca8b0', 'f0d0c8', 'fcece0', 'ffffff']; HYT = ['50583c', '788050', 'a4a868', 'c8c48c', 'e4dcb0', 'f8f4dc', 'ffffff']; HYB = ['3c2420', '5c3c2c', '885c3c', 'b08458', 'd0ac80', 'ecd4ac', 'fcf4dc']
def bushv(at=1):  # hydrangea: big leaves with teeth, flower balls that are blue on one side of the bush and violet on the other
    e = Easel(78, 58); f = 54; G = FADE if at == 2 else LEAF; L = round_leaf(G, 10.5, 4.6, edge=('saw', 6, .16), puff=.05); stems(e, 39, f, ((-10, 10), (1, 12), (11, 10)))
    for x, y, r, l, s in ((24, f - 31, 13, -.06, 31), (54, f - 30, 13, -.14, 32), (39, f - 36, 13, -.0, 33), (14, f - 16, 13, -.04, 34), (64, f - 16, 13, -.16, 35), (39, f - 20, 15, .02, 36), (26, f - 9, 12, .0, 37), (52, f - 9, 12, -.10, 38)): head(e, x, y, r, L, l, seed=s, rings=2, n0=6)
    def ball(x, y, r_, R):  # little flowers of four petals, no two turned alike, the ones below in the shade of the ones above
        X, Y = e.grid(); m = np.hypot(X - x, (Y - y) / .88) < r_ + .8 + .5 * np.sin(np.arctan2(Y - y, X - x) * 9); e.paint(m, .30 - .22 * (Y - y) / r_, R, CUT, line=None); rim(e, m, HYL); g = np.random.default_rng(int(x)); P = []
        for gy in np.arange(-r_ + 1.2, r_, 2.5):
            for gx in np.arange(-r_ + .8, r_, 3.3): P.append((gx + g.random() * 2.2, gy + g.random() * 1.6))
        for k in g.permutation(len(P)):
            a, b = P[k]
            if np.hypot(a, b / .88) > r_ - .4: continue
            l = .66 - .22 * a / r_ - .34 * b / r_ + .22 * (g.random() - .5); D_ = (((-1, 0), .06), ((0, -1), .10), ((1, 0), -.08), ((0, 1), -.12)) if g.random() < .6 else (((-1, -1), .10), ((1, -1), .02), ((-1, 1), -.02), ((1, 1), -.12))
            for d, q in D_: e.dots([(x + a + d[0], y + b + d[1])], R[min(6, np.digitize(l + q, CUT))]) if np.hypot(a + d[0], (b + d[1]) / .88) < r_ else None
            e.dots([(x + a, y + b)], R[max(0, np.digitize(l, CUT) - 1)] if k % 3 else GOLD[5])
    HYD, HYP = {0: (HYG, HYG), 1: (HYD_, HYP_), 2: (HYR, HYT)}[at]; z = .78 if at == 0 else 1
    ball(19, f - 28, 8.5 * z, HYD); ball(41, f - 36, 9 * z, HYD); ball(60, f - 25, 8.2 * z, HYP); ball(36, f - 15, 8.8 * z, HYD); ball(56, f - 8, 7 * z, HYP); ball(13, f - 10, 6.4 * z, HYD); close(e, G); all_round(e, LL if at != 2 else AML, G, own_=(G[0], HYL)); return e
def bushv_0(): return bushv(0)
def bushv_2(): return bushv(2)
def bushv_3():  # dry heads, each with a white cap. Leave them on: they keep the buds warm
    e = Easel(78, 58); f = 54; X, Y = e.grid(); g = np.random.default_rng(6)
    for a, b, x, y in ((-6, -2, 18, f - 27), (-2, 0, 40, f - 37), (4, 2, 59, f - 27), (-1, 2, 35, f - 18), (6, 4, 58, f - 11), (-7, -2, 12, f - 12)): stick(e, [(39 + a, f), (39 + a * 1.5 + b, f - (f - y) * .5), (x, y + 4)], 1.5, .0, ends=(0, 0))
    for x, y, r_ in ((18, f - 27, 8), (40, f - 37, 8.6), (59, f - 27, 8), (35, f - 18, 8), (58, f - 11, 6.6), (12, f - 12, 6)):
        m = np.hypot(X - x, (Y - y) / .88) < r_ + .5 * np.sin(np.arctan2(Y - y, X - x) * 9); e.paint(m, .22, HYB, CUT, line=None); rim(e, m, HL)
        for _ in range(int(r_ * r_ * 1.1)):
            a, b = (g.random(2) * 2 - 1) * r_
            if np.hypot(a, b / .88) < r_ - 1.2: l = .62 - .24 * a / r_ - .34 * b / r_ + .24 * (g.random() - .5); e.dots([(x + a, y + b), (x + a + 1, y + b)], HYB[np.digitize(l, CUT)]); e.dots([(x + a, y + b + 1)], HYB[max(0, np.digitize(l, CUT) - 2)])
        u = (X - x) / r_; c = (np.abs(u) < .86) & (Y > y - r_ * .30 - r_ * .84 * np.sqrt(np.clip(1 - u * u, 0, 1))) & (Y < y - r_ * .30 + 1.5 * np.sin(X * .66 + x)); e.paint(c, .84 - .24 * u, ICE, CUT, line=None); lip(e, c)
    all_round(e, HL, BARK, HYB, own_=(HL, ICE[1])); bed(e, 39, f, 20, 7); return e
def bushw(at=1):  # jasmine: a loose bush, thin arms hang out of it, small leaves in pairs, white stars that open in the evening
    e = Easel(80, 56); f = 52; L = round_leaf(GLOSS, 5.6, 2.1)
    for P in ([(34, f - 22), (18, f - 36), (5, f - 27)], [(46, f - 22), (62, f - 36), (75, f - 25)], [(38, f - 25), (34, f - 42), (24, f - 48)], [(42, f - 25), (48, f - 42), (58, f - 46)], [(30, f - 14), (12, f - 20), (3, f - 8)], [(50, f - 14), (68, f - 20), (77, f - 7)]):
        stalk(e, P, GLOSS, 1, 3); q = curve(P, 60)
        for k in range(6): i = 14 + k * 8; x, y = q[min(i, 59)]; a = np.degrees(np.arctan2(q[min(59, i + 3)][1] - y, q[min(59, i + 3)][0] - x + 1e-6)); [lf(e, x, y, 5.4, 1.9, a + d, .04 - .08 * (x > 40) - .05 * (d > 0), GLOSS, GLOSS[0], None, .1, .62, .7, 0) for d in (-50, 50)]
    for x, y, r, l, s in ((27, f - 29, 10, .0, 41), (52, f - 29, 10, -.10, 42), (40, f - 33, 11, .04, 43), (19, f - 15, 11, -.02, 44), (61, f - 15, 11, -.14, 45), (40, f - 20, 12, .02, 46), (28, f - 9, 11, .0, 47), (52, f - 9, 11, -.10, 48), (40, f - 8, 9, -.04, 49)): head(e, x, y, r, L, l, seed=s, n0=6, ice=iced(6, 2.8) if at == 3 else None)
    if at == 3: lumps(e, ((27, f - 36, 8, 4), (52, f - 36, 8, 4), (40, f - 42, 8, 5), (18, f - 22, 7, 4), (62, f - 22, 7, 4), (7, f - 29, 4, 3), (73, f - 27, 4, 3)))
    if at == 2: [lf(e, x, y, 5.6, 2.1, a, .06, AMBER, AMBER[0], None, .1, .62, .7, 0) for x, y, a in ((20, f - 34, -60), (34, f - 20, 30), (57, f - 30, -120), (26, f - 11, 160), (48, f - 9, 20), (64, f - 17, -30), (43, f - 31, -90), (14, f - 16, 200))]
    for k, (x, y) in enumerate(() if at > 1 else ((8, f - 27), (20, f - 34), (26, f - 46), (39, f - 39), (57, f - 45), (62, f - 33), (74, f - 24), (28, f - 24), (47, f - 27), (15, f - 15), (35, f - 12), (55, f - 15), (67, f - 11), (4, f - 9), (44, f - 5), (24, f - 5))): face(e, x, y, 3.7, 3.4, 5, WHITE, WL, 20 * k, None, l=.06, shape='point', deep=.5, sep=2); e.dots([(x - .5, y - .5)], GOLD[4]); e.dots([(x + .5, y + .5)], GOLD[3])
    close(e, GLOSS); all_round(e, GLS, GLOSS, own_=(GLOSS[0], WL, AMBER[0]) + ((ICE[1], ICE[2]) if at == 3 else ())); bed(e, 40, f, 24, 9) if at == 3 else 0; return e
def bushw_2(): return bushw(2)
def bushw_3(): return bushw(3)
def bushs(R=LIMEY, line='0e2818'):  # a young one: you can still see its stems
    e = Easel(56, 50); f = 46; L = round_leaf(R, 7.6, 2.9)
    for P in ([(27, f), (24, f - 14), (14, f - 24)], [(28, f), (28, f - 16), (27, f - 30)], [(29, f), (34, f - 13), (43, f - 22)], [(26, f), (18, f - 8), (11, f - 11)], [(30, f), (39, f - 7), (46, f - 10)]): stick(e, P, 1.5, .0, ends=(0, 0))
    for x, y, r, l, s in ((14, f - 26, 10, -.04, 51), (43, f - 24, 10, -.14, 52), (28, f - 33, 11, .02, 53), (10, f - 12, 8, -.02, 54), (47, f - 11, 8, -.14, 55), (28, f - 19, 11, .0, 56)): head(e, x, y, r, L, l, seed=s, rings=2)
    close(e, R); all_round(e, line, R, own_=(R[0],)); tufts(e, ((22, f + 1, 4), (34, f + 1, 4))); return e
def bushs_2(): return bushs(AMBER, AML)
def bushs_3(): e = Easel(56, 50); f = 46; twigs(e, 28, f, ((-4, -17, 20, 1.5), (-1, -5, 30, 1.7), (2, 9, 29, 1.6), (4, 18, 16, 1.4)), seed=12); all_round(e, BL, BARK, own_=(BL,)); bed(e, 28, f, 14, 4); return e
HIB = ['7c1c18', 'b83820', 'ec6428', 'fc9440', 'fcc070', 'ffe4b0', 'ffffff']; HIL = '3c0c14'
def bushb(at=1):  # hibiscus, taller than a child: wide flowers with a long tongue, one day each
    e = Easel(92, 80); f = 75; G = FADE if at == 2 else LEAF; L = round_leaf(G, 9.4, 3.9, edge=('saw', 5, .14)); stems(e, 46, f, ((-14, 14), (-4, 17), (6, 17), (15, 14)))
    for x, y, r, l, s in ((28, f - 52, 14, -.04, 61), (62, f - 52, 14, -.12, 62), (45, f - 58, 14, .02, 63), (16, f - 35, 14, -.04, 64), (75, f - 35, 14, -.16, 65), (34, f - 40, 15, .0, 66), (57, f - 40, 15, -.06, 67), (15, f - 17, 13, -.04, 68), (77, f - 17, 13, -.18, 69), (45, f - 25, 16, .02, 70), (28, f - 13, 14, .0, 71), (62, f - 13, 14, -.10, 72), (45, f - 9, 12, -.06, 73)): head(e, x, y, r, L, l, seed=s, n0=6)
    def hib(x, y, z, t, d):  # five broad petals, dark heart, the tongue with its gold dust
        face(e, x, y, 8.6 * z, 7.6 * z, 5, HIB, HIL, t, None, l=-.02, deep=.30, sep=1); X, Y = e.grid(); q = np.hypot(X - x, (Y - y) / .88); e.c[q < 2.3 * z] = rgb(HIB[0]); e.c[(q >= 2.3 * z) & (q < 3.3 * z) & ((np.arctan2(Y - y, X - x) * 5 / np.pi) % 2 < 1)] = rgb(HIB[1]); P = [(x, y), (x + d * 2.5 * z, y - 1.5), (x + d * 6 * z, y - 1)]; e.dots(curve(P, 20), HIB[5]); e.dots([(a, b + 1) for a, b in curve(P, 20)], HIB[1]); [e.dots([(x + d * (4 + k) * z, y - 2 + k % 2 * 2)], GOLD[3 + k % 2]) for k in range(4)]
    for a in ((22, f - 46, 1, 10, 1), (50, f - 57, 1.05, 40, 1), (70, f - 43, .95, 0, -1), (40, f - 35, 1.05, 24, 1), (18, f - 19, .92, 50, 1), (62, f - 22, 1, 14, -1), (40, f - 11, .9, 30, 1))[1 if at == 2 else 0::3 if at == 2 else 1]: hib(*a)
    for x, y in ((34, f - 64), (80, f - 27), (10, f - 32), (54, f - 7)): orb(e, x, y, 2.3, HIB, HIL, .0, 2.5, hi=0, back=0); e.dots([(x - 1, y + 2), (x, y + 2.5), (x + 1, y + 2)], LEAF[4])
    close(e, G); all_round(e, LL if at != 2 else AML, G, own_=(G[0], HIL)); return e
def bushb_2(): return bushb(2)
def bushb_3():  # high bare rods, a dry seed cup on every tip
    e = Easel(92, 80); f = 75; T = twigs(e, 46, f, ((-10, -36, 30, 2.2), (-6, -24, 47, 2.4), (-2, -7, 57, 2.6), (3, 10, 56, 2.6), (7, 25, 46, 2.4), (11, 37, 28, 2.2)), seed=21)
    for k, (x, y, a) in enumerate(T):
        if k % 3 != 1: orb(e, x, y, 2.0, HYB, HL, .1, 2.5, hi=0, back=0); e.dots([(x - 1, y - 2.5), (x, y - 2.5), (x + 1, y - 2.5)], 'ffffff')
    all_round(e, BL, BARK, own_=(BL, HL)); bed(e, 46, f, 24, 6); return e
def hedge(at=1):  # clipped with shears: straight sides that are not quite straight, tiny leaves, one shoot the gardener missed
    e = Easel(62, 48); f = 44; X, Y = e.grid(); n = val(e.w, e.h, 4, 5) - .5; g = np.random.default_rng(7); top = f - 29; side = lambda y: 4 + 1.6 * np.sin(y * .5)
    for x, y in ((16, f), (31, f), (46, f)): stick(e, [(x, y), (x + 1, y - 7)], 1.7, -.1, ends=(0, 0))
    m = (X > 5 + 2.4 * n) & (X < 57 + 2.4 * n) & (Y > top + 2 * n) & (Y < f - 3 + 3 * n); e.paint(m, .38 - .10 * (X > 46) - .08 * (Y > f - 10), DEEP, CUT, line=None); P = [(x, y) for y in np.arange(f - 3, top - 1, -2.5) for x in np.arange(6, 58, 2.9)]
    for x, y in P:
        x, y = x + (g.random() - .5) * 2.4, y + (g.random() - .5) * 2; t = (y - top) / 27; lf(e, x, y, 5.2, 2.2, g.choice([-150, -30, -100, 165, 15, -60]), (.46 if t < .2 else .31) - .22 * t - .14 * (x > 44) + .16 * (g.random() - .5), DEEP, DEEP[1], None, .1, .62, .7, 0, over=True)
    stalk(e, [(40, top + 2), (41, top - 4), (43, top - 8)], DEEP, 3, 5); [lf(e, a, b, 4.6, 1.7, d, .2, DEEP, DEEP[0], None, .1, .62, .7, 0) for a, b, d in ((41, top - 3, -150), (42, top - 5, -20), (43, top - 7, -100))]
    close(e, DEEP); all_round(e, '081c28', DEEP, own_=(DEEP[0],)); 
    if at == 3:
        M = e.a & (X > 1); up = np.array([np.argmax(M[:, c]) if M[:, c].any() else 99 for c in range(e.w)]); up = np.array([np.sort(up[max(0, c - 4):c + 5])[len(up[max(0, c - 4):c + 5]) // 2] for c in range(e.w)]); a = np.sqrt(np.clip(1 - ((X - 31) / 29) ** 8, 0, 1)); m = (Y > up[None, :] - 3.5 * a + n) & (Y < up[None, :] + 5 + 5 * n + 1.5 * np.sin(X * .7)) & (X > 2) & (X < 60); e.paint(m, .84 - .24 * (X - 20) / 40 - .12 * (Y > up[None, :] + 3), ICE, CUT, line=None); rim(e, m, ICE[0]); m2 = (val(e.w, e.h, 2.2, 31) > .66) & M & ~m & (Y > up[None, :] + 8) & (Y < f - 6); e.paint(m2, .66 - .2 * (X > 44), ICE, CUT, line=None); bed(e, 31, f, 29, 8)
    else: tufts(e, ((9, f + 1, 4), (30, f + 1, 4), (52, f + 1, 3)))
    return e
def hedge_3(): return hedge(3)

CLAYR = ['5c2424', '8c3c2c', 'b85c3c', 'dc8454', 'f4b07c', 'fcd8b0', 'fff4e0']
def front(e, x0, x1, y0, y1, R, line, kind):  # the box a planter stands in
    X, Y = e.grid(); u = (X - x0) / (x1 - x0)
    if kind == 'wood':
        m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); b = ((Y - y0) / ((y1 - y0) / 3)) % 1; n = val(e.w, e.h, 3, 3); g_ = np.sin(X * .8 + 3 * np.floor((Y - y0) / 4)); e.paint(m, .58 - .22 * u - .30 * (b < .16) + .14 * ((b > .16) & (b < .36)) + .14 * (n - .5) - .06 * (g_ > .8), R, CUT, line=None); rim(e, m, line)
        for a in (x0 + 3, x1 - 3): p = (np.abs(X - a) < 2.2) & (Y > y0 - 1.5) & (Y < y1 + 1.5); e.paint(p, .66 - .2 * (X - a) / 2 - .1 * (a > 30), R, CUT, line=None); rim(e, p, line); e.dots([(a, y0 + 2), (a, y1 - 2)], 'd8d4cc')
    if kind == 'clay':
        t = (Y - y0) / (y1 - y0); in_ = 3.5 * t ** .8; m = (X > x0 + in_) & (X < x1 - in_) & (Y > y0) & (Y < y1); w = np.abs(t - .55 - .10 * np.sin(X * .7)) < .10; e.paint(m, .60 - .30 * u + .10 * (u < .15) - .10 * (t > .8) - .16 * w, R, CUT, line=None); rim(e, m, line); p = (X > x0 - 1.5) & (X < x1 + 1.5) & (Y > y0 - 1.5) & (Y < y0 + 3.5); e.paint(p, .74 - .32 * u - .16 * (Y > y0 + 1.5), R, CUT, line=None); rim(e, p, line)
    if kind == 'stone':
        m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); row = np.floor((Y - y0) / 5.5); jx = (X + row * 5 + 2 * np.sin(row * 3)) % 11; n = val(e.w, e.h, 3, 9); e.paint(m, .56 - .20 * u + .22 * (n - .5) - .28 * ((jx < 1.1) | ((Y - y0) % 5.5 < 1)) + .12 * (((Y - y0) % 5.5 > 1) & ((Y - y0) % 5.5 < 2.1)), R, CUT, line=None); rim(e, m, line); p = (X > x0 - 2) & (X < x1 + 2) & (Y > y0 - 2.5) & (Y < y0 + 2); e.paint(p, .78 - .24 * u - .2 * (Y > y0 + .5) + .12 * (n - .5), R, CUT, line=None); rim(e, p, line)
def planto():  # a box of old boards, marigolds and something green that hangs over its edge
    e = Easel(66, 46); f = 42; front(e, 7, 59, f - 15, f, BARK, BL, 'wood'); L = round_leaf(LEAF, 6.4, 2.3)
    for x, y, r, l, s in ((14, f - 19, 9, .02, 81), (27, f - 21, 10, .02, 82), (41, f - 21, 10, -.05, 83), (53, f - 18, 9, -.14, 84)): head(e, x, y, r, L, l, seed=s, rings=2)
    for x, y, z in ((14, f - 24, .78), (26, f - 29, .9), (39, f - 27, .84), (51, f - 23, .76), (32, f - 20, .7)): ruff(e, x, y, 7.4 * z, 6.2 * z, ((1, 9), (.76, 8), (.50, 6), (.26, 4)), MAR, MRL, l=-.04, seed=x)
    for P in ([(20, f - 15), (19, f - 9), (21, f - 3)], [(45, f - 15), (47, f - 10), (46, f - 5)]): stalk(e, P, LEAF, 2, 4); [lf(e, a, b, 4, 1.6, d, .04, LEAF, LEAF[0], None, .1, .62, .7, 0) for a, b in curve(P, 12)[3::3] for d in (30, 150)]
    all_round(e, LL, LEAF, own_=(LEAF[0], MRL, BL)); return e
PET = ['5c1c6c', '8c349c', 'c05cc4', 'e48ce0', 'f4bcf0', 'fce4fc', 'ffffff']
def plantp():  # a clay trough, petunias like small trumpets
    e = Easel(66, 46); f = 42; front(e, 9, 57, f - 15, f, CLAYR, '2c1018', 'clay'); L = round_leaf(LIMEY, 6.2, 2.5)
    for x, y, r, l, s in ((15, f - 19, 9, -.04, 85), (28, f - 21, 10, -.02, 86), (41, f - 21, 10, -.10, 87), (52, f - 18, 9, -.18, 88)): head(e, x, y, r, L, l, seed=s, rings=2)
    for x, y, z, R in ((13, f - 22, .9, CAM), (23, f - 28, 1, PET), (34, f - 23, 1, CAM), (44, f - 28, .95, PET), (54, f - 21, .88, CAM), (26, f - 16, .8, PET), (46, f - 15, .78, PET)): face(e, x, y, 5.2 * z, 4.7 * z, 5, R, R[0], x * 7, None, l=-.06, shape='heart', deep=.16, sep=1); e.dots([(x - .5, y - .5), (x + .5, y - .5), (x - .5, y + .5)], R[0]); e.dots([(x + .5, y + .5)], GOLD[4])
    all_round(e, '0e2818', LIMEY, own_=(LIMEY[0], CAM[0], PET[0], '2c1018')); return e
def plantw():  # a small wall of stones, white asters, lavender behind them
    from stone import GREY, GL
    e = Easel(66, 52); f = 48; L = round_leaf(SAGE, 6, 2)
    for k, x in enumerate(range(12, 58, 5)): h_ = 27 + (k * 7 % 5); stalk(e, [(x, f - 14), (x + (k % 3 - 1), f - h_)], SAGE, 2, 4); [e.dots([(x + (k % 3 - 1) + a, f - h_ + b)], VIO[c]) for b in range(-4, 5) for a, c in ((-1, 4 - (b > 1)), (0, 3 if b % 2 else 5), (1, 2 - (b > 2)))]
    front(e, 8, 58, f - 14, f, GREY, GL, 'stone')
    for x, y, r, l, s in ((14, f - 17, 8, .0, 89), (27, f - 18, 9, .0, 90), (40, f - 18, 9, -.06, 91), (53, f - 17, 8, -.14, 92)): head(e, x, y, r, L, l, seed=s, rings=2)
    for x, y, z in ((13, f - 19, .8), (23, f - 22, .9), (34, f - 19, .86), (44, f - 22, .88), (54, f - 18, .76), (28, f - 14, .7)): face(e, x, y, 5.4 * z, 4.8 * z, 9, WHITE, WL, x * 5, GOLD, 1.5, .06, sep=1)
    all_round(e, '0e2c2c', SAGE, own_=(SAGE[0], WL, GL, VIO[2])); return e
def fir(e, x, y, ln, a, l=0.):  # a cut fir twig
    c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); P = [(x + c * ln * t, y + s_ * ln * t + 2.5 * t * t) for t in np.linspace(0, 1, 14)]
    for k, (u, v) in enumerate(P[1:]): z = 5 - 3 * k / 14; [e.dots([(u + np.cos(np.radians(a + d)) * q, v + np.sin(np.radians(a + d)) * q)], DEEP[min(5, max(0, int(2 + l * 6 + (q > z * .5) * 1.5 - (d > 0) * 1.2)))]) for d in (-52, 52) for q in np.arange(0, z, .7)]
    e.dots(P, BARK[2])
def snowbox(e, x0, x1, y):  # snow on the rim of a box
    X, Y = e.grid(); n = val(e.w, e.h, 3, 23) - .5; u = (X - (x0 + x1) / 2) / ((x1 - x0) / 2); m = (np.abs(u) < 1) & (Y > y - 2.6 * np.sqrt(np.clip(1 - u ** 6, 0, 1)) + 2 * n) & (Y < y + 2 + 2 * n + 1.3 * np.sin(X * .52)); e.paint(m, .84 - .2 * u - .1 * (Y > y + .5), ICE, CUT, line=None); lip(e, m)
def planto_3():  # fir twigs and red berries
    e = Easel(66, 46); f = 42; front(e, 7, 59, f - 15, f, BARK, BL, 'wood')
    for x, a, n, l in ((12, -150, 11, .0), (20, -118, 15, .1), (30, -95, 16, .12), (41, -75, 16, .06), (50, -52, 14, .0), (55, -25, 10, -.06), (26, -60, 14, .04), (38, -120, 14, .08), (16, -80, 13, .08), (48, -95, 14, .0)): fir(e, x, f - 15, n, a, l)
    for x, y in ((16, f - 21), (19, f - 20), (17.5, f - 23), (34, f - 25), (37, f - 24), (35.5, f - 27), (50, f - 20), (53, f - 21)): orb(e, x, y, 1.9, HIP, '440818', .02, 2.6, hi=1, back=0)
    snowbox(e, 6, 60, f - 15); lumps(e, ((26, f - 25, 5, 3), (44, f - 26, 5, 3), (10, f - 20, 3.5, 2.5))); all_round(e, '081c28', DEEP, own_=(BL, '440818', ICE[1])); return e
def plantp_2():  # heather and a purple cabbage
    e = Easel(66, 46); f = 42; front(e, 9, 57, f - 15, f, CLAYR, '2c1018', 'clay'); L = round_leaf(SAGE, 6, 2.3)
    for x, y, r, l, s in ((17, f - 18, 8, .0, 85), (49, f - 18, 8, -.12, 88)): head(e, x, y, r, L, l, seed=s, rings=2)
    g = np.random.default_rng(3)
    for k in range(28): x = 9.5 + (k * 9 % 28) * 1.7; h_ = 10 + 8 * g.random() - .006 * (x - 33) ** 2; a = (x - 33) * .18 + (g.random() - .5) * 5; stalk(e, [(x, f - 15), (x + a, f - 15 - h_)], SAGE, 1, 3); [e.dots([(x + a * t + d, f - 15 - h_ * t)], PET[min(5, c + int(g.random() * 2))] if g.random() < .8 else SAGE[2]) for t in np.linspace(.3, 1, 9) for d, c in ((-1, 3), (0, 2), (1, 1))]
    for x, y, z in ((23, f - 19, 1), (43, f - 19, 1)): ruff(e, x, y, 9 * z, 7.4 * z, ((1, 8), (.78, 7)), SAGE, '0e2c2c', l=.0, seed=x); ruff(e, x, y - .5, 6 * z, 5 * z, ((1, 7), (.66, 5), (.36, 3)), PET, PET[0], l=-.02, seed=x + 1)
    all_round(e, '0e2c2c', SAGE, own_=(SAGE[0], PET[0], PET[1], '2c1018')); return e
def plantp_3():  # winter heather
    e = Easel(66, 46); f = 42; front(e, 9, 57, f - 15, f, CLAYR, '2c1018', 'clay'); g = np.random.default_rng(5)
    for k in range(30): x = 9.5 + (k * 7 % 30) * 1.6; h_ = 8 + 9 * g.random() - .008 * (x - 33) ** 2; a = (x - 33) * .2 + (g.random() - .5) * 5; stalk(e, [(x, f - 14), (x + a, f - 15 - h_)], DEEP, 1, 3); R = WHITE if 20 < x < 33 else CAM; [e.dots([(x + a * t + d, f - 15 - h_ * t)], R[min(5, c + int(g.random() * 2))] if g.random() < .8 else DEEP[2]) for t in np.linspace(.35, 1, 8) for d, c in ((-1, 3), (0, 2), (1, 1))]
    snowbox(e, 8, 58, f - 14); lumps(e, ((24, f - 30, 5, 3), (41, f - 30, 5, 3))); all_round(e, '081c28', DEEP, own_=(DEEP[0], CAM[1], WL, '2c1018', ICE[1])); return e
def plantw_3():  # snowdrops come through the snow
    from stone import GREY, GL
    e = Easel(66, 52); f = 48; front(e, 8, 58, f - 14, f, GREY, GL, 'stone')
    for x in (13, 21, 29, 37, 45, 53): d = 1 if x % 4 == 1 else -1; [blade(e, [(x + a, f - 15), (x + a * 2, f - 21), (x + a * 3.4, f - 24 + abs(a))], 1.2, SAGE, l=.0) for a in (-2, 2)]; stalk(e, [(x, f - 15), (x, f - 26 - x % 5), (x + d * 4, f - 27 - x % 5)], SAGE, 2, 4); y = f - 23 - x % 5; [lf(e, x + d * 4 + a, y - 3, 6.5, 2, b, .1 - .05 * a, WHITE, WL, None, .1, .6, .7, 0) for a, b in ((-1.5, 105), (1.5, 75), (0, 90))]; e.dots([(x + d * 4, y - 3), (x + d * 4 + 1, y - 3)], LIMEY[3]); e.dots([(x + d * 4, y + 3)], LIMEY[2])
    snowbox(e, 6, 60, f - 15); all_round(e, '0e2c2c', SAGE, own_=(SAGE[0], WL, GL, ICE[1])); return e
def sapling():  # planted this spring: a thin stem, a stake, a strip of cloth that holds them together
    e = Easel(44, 66); f = 61; X, Y = e.grid(); L = round_leaf(LIMEY, 7, 2.7); m = ((X - 21) / 12) ** 2 + ((Y - f + 1) / 4) ** 2 < 1 + .3 * (val(e.w, e.h, 3, 5) - .5); S_ = ['2c1820', '4c2c28', '704438', '94604a', 'b48460', 'd4ac84', 'f0d8b4']; e.paint(m, .44 - .16 * (X - 21) / 12 - .2 * (Y - f + 1) / 4 + .5 * (val(e.w, e.h, 1.8, 6) - .5), S_, CUT, line=None); rim(e, m, '180c14')
    stick(e, [(28, f), (28, f - 34)], 1.6, .06, ends=(0, 0)); e.dots([(27.5, f - 35), (28.5, f - 35), (28.5, f - 36)], CUTW_[4]); stick(e, [(20, f), (21, f - 16), (19, f - 30), (21, f - 42)], 1.8, .0, ends=(0, 0))
    for P in ([(20, f - 28), (13, f - 35), (9, f - 40)], [(20, f - 30), (27, f - 37), (33, f - 41)]): stick(e, P, 1.1, .0, ends=(0, 0))
    for x, y, r, l, s in ((10, f - 40, 9, -.02, 93), (33, f - 40, 9, -.10, 94), (21, f - 50, 11, .02, 95), (21, f - 38, 10, -.02, 96)): head(e, x, y, r, L, l, seed=s, n0=5)
    b = (X > 18) & (X < 30) & (np.abs(Y - f + 20 - .12 * (X - 24)) < 1.6); e.paint(b, .6 - .03 * (X - 24), HIB, CUT, line=None); rim(e, b, HIL); all_round(e, '0e2818', LIMEY, own_=(LIMEY[0], HIL)); tufts(e, ((11, f + 2, 3), (33, f + 1, 4))); return e
from timber import CUTW as CUTW_
def deadtree(v):  # it has stood dry for years: no bark left on one side, a hole, arms that end in points. One of them has a crow's nest
    e = Easel(96, 122); f = 114; s = Side(96, v); X, Y = e.grid(); D = ['2c2430', '4c4048', '746460', '9c8c7c', 'c4b49c', 'e4d8bc', 'fcf6e0']; DL = '18121e'
    def arm(P, w0, w1, l=0.):
        Q = np.array(curve(s.P(P), 110)); D2 = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D2.argmin(-1); d = D2.min(-1); t = k / 109; wd = w0 + (w1 - w0) * t; T = np.gradient(Q, axis=0); T /= np.hypot(*T.T)[:, None] + 1e-9; sd = ((X - Q[k, 0]) * T[k, 1] - (Y - Q[k, 1]) * T[k, 0]); nx, ny = T[k, 1], -T[k, 0]; side = sd / np.maximum(wd, .8) * -(nx * .8 + ny * .5); m = d < wd; cr = val(200, 200, 1, 9); z = (np.floor(sd / 1.9 + 40)).astype(int); gr = cr[np.clip(z * 3, 0, 199), np.clip((k / 7 + z * 5).astype(int) % 199, 0, 199)]; e.paint(m, .52 + l + .24 * side - .20 * ((sd / 1.9) % 1 < .30) * (wd > 2.4) + .20 * (gr - .5), D, CUT, line=None); rim(e, m, DL); return m
    for P, w0, w1 in (([(50, f - 62), (62, f - 74), (66, f - 92), (74, f - 104)], 3.6, .7), ([(46, f - 46), (30, f - 56), (20, f - 74), (9, f - 82)], 4.2, .7), ([(64, f - 82), (76, f - 84), (86, f - 92)], 2, .6), ([(28, f - 58), (16, f - 56), (7, f - 62)], 2, .6), ([(22, f - 70), (26, f - 84), (22, f - 94)], 1.9, .6), ([(52, f - 34), (64, f - 42), (78, f - 46), (84, f - 56)], 3, .6), ([(74, f - 46), (80, f - 42), (87, f - 42)], 1.4, .6)): arm(P, w0, w1, -.05 if P[-1][0] > 48 else .03)
    M = arm([(49, f - 2), (47, f - 30), (50, f - 58), (44, f - 84), (47, f - 102)], 9.4, .8, .02); hx, hy = s.x(48), f - 40; h_ = ((X - hx) / 3.4) ** 2 + ((Y - hy) / 5.4) ** 2; e.paint((h_ < 2) & M, .68 - .1 * (X - hx) / 4, D, CUT, line=None); e.paint(h_ < 1, .05, D, CUT, line=None); rim(e, h_ < 1, DL)
    for P, w in (([(45, f - 12), (37, f - 2), (23, f + 3)], 5.4), ([(53, f - 12), (62, f - 2), (75, f + 2)], 5.4), ([(46, f - 8), (43, f + 1), (35, f + 6)], 4.6), ([(51, f - 8), (54, f + 2), (60, f + 6)], 4.4)): arm(P, w, .8, .02 if P[-1][0] < 48 else -.06)
    for a, b in ((46, f - 18), (52, f - 14), (44, f - 62)): q = [(s.x(a), b), (s.x(a + 1), b - 5), (s.x(a), b - 10)]; e.dots(curve(q, 16), D[0]); e.dots([(x + 1, y) for x, y in curve(q, 16)], D[5])
    if v:
        nx_, ny_ = s.x(58), f - 75; r = np.random.default_rng(3); [stick(e, [(nx_ - 9 + r.random() * 5, ny_ - 2 + r.random() * 6), (nx_, ny_ + 2 + r.random() * 3), (nx_ + 5 + r.random() * 5, ny_ - 3 + r.random() * 6)], .8, -.05 + .2 * r.random(), ends=(0, 0)) for _ in range(9)]; [orb(e, nx_ + a, ny_ - 1, 2, ['4c7c88', '6ca4a8', '94ccc4', 'c0e8dc', 'e4fcf0', 'ffffff', 'ffffff'], '1c3440', .05, 2.4, hi=0, back=0) for a in (-2.4, 1.6)]
    else: [lf(e, s.x(a), b, 5.5, 2.1, s.a(d), .0, HIB, HIL, None, .2, .62, .7, 1) for a, b, d in ((9, f - 81, 120), (74, f - 103, 60))]
    tufts(e, ((s.x(28), f + 5, 4), (s.x(56), f + 4, 5), (s.x(70), f + 5, 3))); return e
def dead0(): return deadtree(0)
def dead1(): return deadtree(1)
ALL = (bush, busho, bushp, bushv, bushw, bushs, bushb, hedge, planto, plantp, plantw, sapling, dead0, dead1, bush_2, bush_3, busho_0, busho_3, bushp_2, bushp_3, bushv_0, bushv_2, bushv_3, bushw_2, bushw_3, bushs_2, bushs_3, bushb_2, bushb_3, hedge_3, planto_3, plantp_2, plantp_3, plantw_3)
