# What lies about in autumn and winter: drifts, leaf piles, dry grass, berries on bare twigs, the hole in the ice
from timber import *
ICE = ['5468a4', '7c94c8', 'a8bfe4', 'cfdff4', 'eaf3fc', 'ffffff', 'ffffff']; ICL = '5468a0'
def drift(w, h, bumps, lip=(), lumps=(), sd=1, twig=None):
    """a heap of snow. bumps: (middle, half width, height) soft backs that melt into each other; lip: (x0, x1, how far down) where the wind has cut a small step; lumps: loose pieces at the foot"""
    e = Easel(w + 8, h + 12); f = h + 6; X, Y = e.grid(); n = val(e.w, e.h, 7, sd) - .5; fine_ = val(e.w, e.h, 2.4, sd + 1) - .5
    if twig: stick(e, twig, 1.5, -.05, ends=(0, 0))
    H = np.zeros(e.w); x = X[0]
    for c, hw, t in bumps: u = np.clip(np.abs(x - c - 4) / hw, 0, 1); H = np.maximum(H, 0) + 0; b = t * (1 - u ** 2.2) ** .85; H = np.where(H > b, H + .18 * b, b + .18 * H)
    H += 1.2 * np.sin(x * .33 + sd) * np.minimum(1, H / 8); top = f - H; on = H > 1.2; foot = f + 1.6 * np.sin(x * .41 + sd * 2) * .6 + .8; m = on[None, :] & (Y > top[None, :]) & (Y < foot[None, :])
    G_ = np.gradient(np.convolve(np.pad(H, 3, 'edge'), np.ones(7) / 7, 'valid')); t = np.clip((Y - top[None, :]) / np.maximum(H, 1)[None, :], 0, 1)
    L = .80 + .17 * np.clip(G_, -1.4, 1.2)[None, :] * (1 - .25 * t) - .30 * t ** 1.7 + .20 * n + .08 * fine_; e.paint(m, L, ICE, CUT, line=None)
    for x0, x1, d in lip:  # a small step: bright edge, blue under it
        for a in np.arange(x0 + 4, x1 + 4, .5): i = int(a); k = (a - x0 - 4) / (x1 - x0); y = top[i] + d + 3.2 * np.sin(k * np.pi) + 1.3 * np.sin(a * .5); q = [(a, y + j) for j in (1, 2)] + ([(a, y + 3)] if .2 < k < .8 else []); lift(e, [(a, y), (a, y - 1)], ICE, 2, m, 1); o = np.zeros_like(m); [o.__setitem__((px(v), px(u)), 1) for u, v in q if 0 <= px(v) < e.h]; e.c[o & m] = rgb(ICE[2] if k < .55 else ICE[1])
    rim(e, m, ICL); r = np.random.default_rng(sd); ys, xs = np.nonzero(m & ~ring(m) & (Y < foot[None, :] - 3))
    for i in r.choice(len(ys), min(len(ys), w // 12 + 1), replace=False): e.dots([(xs[i] + .5, ys[i] + .5)], 'ffffff'); e.dots([(xs[i] + 1.5, ys[i] + 1.5)], ICE[2])
    pebs(e, [(a + 4, f + b, c) for a, b, c in lumps], ICE, ICL)
    if twig: x_, y_ = twig[-1]; q = m & (np.abs(X - twig[0][0]) < 3) & (Y > twig[0][1] - 1) & (Y < twig[0][1] + 2); e.paint(q, .9, ICE, CUT, line=None)
    return e
def heap0(): return drift(24, 12, ((12, 11, 9), (18, 6, 5)), (), ((1, 1, 1.5),), 3)
def heap1(): return drift(36, 17, ((15, 14, 14), (26, 10, 8)), ((18, 30, 4),), ((34, 1, 1.8),), 5)
def heap2(): return drift(54, 30, ((21, 20, 24), (37, 16, 15)), ((24, 42, 7),), ((1, 1, 2), (52, 1, 1.7)), 8, [(18, 20), (17, 9), (20, 3)])
def heap3(): return drift(76, 36, ((28, 26, 30), (48, 22, 24), (64, 12, 12)), ((32, 52, 8), (12, 26, 15)), ((2, 1, 2.2), (72, 1.5, 1.8)), 11)
def heap4(): return drift(100, 50, ((36, 32, 40), (60, 28, 31), (84, 17, 18)), ((38, 62, 10), (14, 34, 20), (62, 84, 16)), ((3, 1, 2.4), (8, 2.5, 1.6), (97, 1, 2)), 15, [(66, 26), (69, 14), (65, 6), (67, 2)])
def heap5(): return drift(112, 26, ((30, 30, 16), (62, 32, 20), (94, 20, 12)), ((40, 68, 5), (76, 98, 5)), ((2, 1, 2), (109, 1, 1.8)), 19)
def heap6(): return drift(64, 15, ((20, 19, 10), (43, 20, 11)), ((28, 46, 4),), ((62, 1, 1.5),), 23)
FALL = [['5c1420', '98202c', 'd03c30', 'f07448', 'fcb078', 'ffe0b8', 'ffffff'], ['6c2c10', 'a8501c', 'e0842c', 'fcb444', 'fcdc80', 'fff4c0', 'ffffff'], ['4c4414', '807424', 'b8a838', 'e0d058', 'f4ec94', 'fffcd0', 'ffffff'], ['4c2018', '7c3c28', 'ac6040', 'd48c5c', 'f0bc88', 'ffe4c0', 'ffffff'], ['3c4c1c', '5c7428', '8ca038', 'bcc858', 'e0e48c', 'f8f8c4', 'ffffff']]
def pile(w, h, n, sd):  # leaves on leaves: dark ones below, whole ones on top, a few that the wind has already taken
    e = Easel(w + 14, h + 12); f = h + 6; X, Y = e.grid(); r = np.random.default_rng(sd); cx = (w + 14) / 2; top = lambda x: h * max(0, 1 - abs((x - cx) / (w / 2)) ** 2.1) ** .8
    M = (np.abs(X - cx) < w / 2 - 2) & (Y > f - h * np.clip(1 - np.abs((X - cx) / (w / 2)) ** 2.1, 0, 1) ** .8 + 2) & (Y < f); e.paint(M, .18 + .1 * val(e.w, e.h, 2, sd), FALL[3], CUT, line=None)
    P = []  # one leaf on every spot of a loose grid, so no bald place is left; the order is by chance
    st = 3.1
    for gy in np.arange(0, h, st * .8):
        for gx in np.arange(-w / 2 + 2, w / 2 - 1, st):
            x = cx + gx + (r.random() - .5) * 2.6; y = f - 1 - gy + (r.random() - .5) * 2
            if f - y < top(x) - .5: P.append((x, y, (f - y) / h))
    P = [P[k] for k in sorted(range(len(P)), key=lambda k: P[k][2] * .7 + r.random() * .6)]
    for x, y, t in P: a = r.random() * 360; z = 3.1 + 1.5 * r.random(); R = FALL[r.choice(5, p=[.32, .33, .13, .15, .07])]; lf(e, x - np.cos(np.radians(a)) * z * .7, y - np.sin(np.radians(a)) * z * .55, z * 1.55, z * .62, a, -.24 + .22 * t - .14 * (x - cx) / (w / 2), R, R[0], None, .2, .62, .7, 0, over=True)
    for k in range(3 if w > 45 else 2): x = (5, w + 9, 12)[k]; a = (20, 160, 70)[k]; R = FALL[k]; lf(e, x - 2, f + 1, 5, 2, a, .02, R, R[0], None, .2, .62, .7, 1)
    rim(e, e.a.copy(), '34101c'); return e
def leaf0(): return pile(38, 16, 52, 2)
def leaf1(): return pile(56, 24, 104, 4)
def leaf2(): return pile(80, 34, 190, 6)
HAY_ = ['4c3420', '74542c', 'a47c3c', 'd0a850', 'ecd07c', 'fcecb0', 'fffce0']; HL = '2c1c18'; HIP = ['6c1020', 'a81828', 'e03434', 'fc7058', 'fcb8a0', 'ffe8e0', 'ffffff']
def bed(e, x, f, rx, sd=1):  # the small hollow it stands in, snow pushed up round it
    X, Y = e.grid(); m = ((X - x) / rx) ** 2 + ((Y - f) / (rx * .30)) ** 2 < 1 + .2 * (val(e.w, e.h, 3, sd) - .5); e.paint(m, .74 - .16 * (X - x) / rx - .20 * (Y - f) / (rx * .3) * (Y > f), ICE, CUT, line=None); w = m & ~np.roll(m, -1, 0); e.c[w] = rgb(ICE[1])
def dry_(w, h, f, x, n, ln, sd, heads=0, rx=9):  # stiff grass: thin blades, every one bends its own way, some are broken, the old ones darker
    e = Easel(w, h); r = np.random.default_rng(sd); X, Y = e.grid(); tip = []
    for k in np.argsort(r.random(n)):
        u = (k - (n - 1) / 2) / ((n - 1) / 2 + .01); z = ln * (1 - .36 * abs(u)) * (.66 + .5 * r.random()); a = np.radians(-90 + u * 50 + (r.random() - .5) * 16); q = (x + u * 4 + np.cos(a) * z + u * 3, f - 1 + np.sin(a) * z + abs(u) * 2); P = [(x + u * 3, f - 1), (x + u * 4 + np.cos(a) * z * .5, f - 1 + np.sin(a) * z * .66), q]
        if r.random() < .25: P[2] = (P[1][0] + (4 if u > 0 else -4), P[1][1] + 2)
        o = r.random(); blade(e, P, .62, HAY_ if o > .3 else BARK, l=-.10 - .08 * (u > .2) + .14 * r.random()); tip.append(P[2])
    all_round(e, HL, HAY_, BARK, own_=())
    for k, q in enumerate(tip):
        if heads and k % 2 == 0 and q[1] < f - ln * .5: m = ((X - q[0]) / 1.4) ** 2 + ((Y - q[1] + .5) / 2.8) ** 2 < 1; e.paint(m, .62 - .16 * (X - q[0]) - .14 * ((Y + X) % 2 < 1), HAY_, CUT, line=None); rim(e, m, HL); e.dots([(q[0] - .5, q[1] - 3), (q[0] + .5, q[1] - 3)], 'ffffff')
    m = ((X - x) / rx) ** 2 + ((Y - f + .5) / (rx * .30)) ** 2 < 1 + .3 * (val(e.w, e.h, 3, sd) - .5); m &= Y > f - 2.5 + 1.3 * np.sin(X * 1.1); e.paint(m, .80 - .2 * (X - x) / rx - .18 * (Y > f + 1), ICE, CUT, line=None); w_ = m & ~np.roll(m, -1, 0); e.c[w_] = rgb(ICE[1]); return e
def dry0(): return dry_(22, 20, 15, 11, 7, 10, 3, 0, 7)
def dry1(): return dry_(30, 26, 21, 15, 9, 14, 5, 0, 9)
def dry2(): return dry_(28, 32, 27, 14, 9, 20, 7, 1, 8)
def weed3(): return dry_(38, 34, 28, 19, 15, 20, 9, 0, 13)
def weed0(): return dry_(48, 42, 36, 24, 17, 26, 11, 1, 15)
def hips(e, L):  # red and shiny, a little snow on the crown
    X, Y = e.grid()
    for x, y, r_ in L: r_ += .5; m = np.hypot(X - x, (Y - y) / 1.05) < r_; e.paint(m, .46 - .16 * (X - x) / r_ - .22 * (Y - y) / r_, HIP, CUT, line=None); rim(e, m, '440818'); e.dots([(x - .8, y - .6)], HIP[5]); e.dots([(x - .5, y - r_ - .2), (x + .5, y - r_ - .2)], 'ffffff'); e.dots([(x - .5, y - r_ + .8)], 'cfdff4')
def berry0():
    e = Easel(34, 34); f = 29; bed(e, 17, f, 8, 2); stick(e, [(16, f), (13, f - 9), (8, f - 16)], 0.95, ends=(0, 0)); stick(e, [(18, f), (19, f - 12), (18, f - 22)], 1.05, ends=(0, 0)); stick(e, [(19, f - 8), (24, f - 13), (27, f - 17)], 1.1, -.05, ends=(0, 0)); hips(e, ((7, f - 17, 2.1), (11.5, f - 12, 1.9), (18, f - 23, 2.2), (21.5, f - 16, 1.8), (28, f - 18, 2.1))); return e
def berry1():
    e = Easel(50, 36); f = 31; bed(e, 25, f, 10, 4); stick(e, [(23, f), (16, f - 10), (8, f - 13), (4, f - 9)], 1.05, ends=(0, 0)); stick(e, [(25, f), (25, f - 13), (28, f - 24)], 1.25, ends=(0, 0)); stick(e, [(27, f), (34, f - 11), (42, f - 15), (46, f - 11)], 1.05, -.06, ends=(0, 0)); stick(e, [(25, f - 12), (20, f - 19)], 1., ends=(0, 0)); hips(e, ((4, f - 7, 2.1), (9, f - 14.5, 2), (14, f - 13, 1.8), (19.5, f - 20.5, 2.1), (28.5, f - 25, 2.2), (26, f - 18, 1.8), (36, f - 14, 2), (42, f - 17, 2), (46, f - 9, 2.1))); return e
def weed1():  # a small rose in winter: canes, thorns and a crown of hips
    e = Easel(48, 46); f = 40; bed(e, 24, f, 12, 6)
    for P, w in (([(21, f), (13, f - 13), (6, f - 21)], 1.6), ([(24, f), (22, f - 16), (20, f - 30)], 1.8), ([(26, f), (31, f - 15), (33, f - 29)], 1.7), ([(28, f), (38, f - 11), (43, f - 20)], 1.5), ([(22, f - 15), (14, f - 24)], 1.1), ([(31, f - 14), (40, f - 27)], 1.1)): stick(e, P, w, ends=(0, 0))
    hips(e, ((6, f - 23, 2.3), (10, f - 16, 2), (13.5, f - 26, 2.2), (20, f - 32, 2.4), (24, f - 23, 2), (33, f - 31, 2.4), (28.5, f - 26, 1.9), (40.5, f - 28, 2.2), (43.5, f - 21, 2.1), (36.5, f - 16, 1.9))); return e
def weed2():  # last summer's tall umbels: brown umbrellas, each with its cap of snow
    e = Easel(56, 54); f = 48; X, Y = e.grid(); bed(e, 27, f, 12, 8); T = ((11, f - 24, 6.5), (24, f - 37, 8.5), (40, f - 29, 7.5), (48, f - 15, 5))
    for x, y, r_ in T: stick(e, [(27 + (x - 27) * .12, f), (27 + (x - 27) * .62, (f + y) / 2), (x, y + 2)], 1.15, -.04, ends=(0, 0)); [stick(e, [(x, y + 4), (x + d * r_ * .8, y - 1)], .8, .05, ends=(0, 0)) for d in (-1, -.4, .4, 1)]
    for x, y, r_ in T:
        m = (((X - x) / r_) ** 2 + ((Y - y) / (r_ * .42)) ** 2 < 1) & (Y > y - 2); n = val(e.w, e.h, 1.8, int(x)); e.paint(m, .42 + .5 * (n - .5) - .12 * (X - x) / r_, HAY_, CUT, line=None); rim(e, m, HL); s = (((X - x) / (r_ - .6)) ** 2 + ((Y - y + 1.2) / (r_ * .52)) ** 2 < 1) & (Y < y - .2 + 1.4 * np.sin(X * 1.3)); e.paint(s, .84 - .22 * (X - x) / r_ - .16 * (Y > y - 1.5), ICE, CUT, line=None); rim(e, s, ICL)
    return e
def hole():  # somebody sawed it: a ring of broken plates, black water, a skin of new ice along one side
    e = Easel(46, 36); x, y = 23, 18; X, Y = e.grid(); W_ = ['081838', '102850', '1c4474', '3c74a4', '7cb4d4', 'c4e8f4', 'ffffff']
    for k in range(9): a = 2 * np.pi * k / 9 + .2; c = (x + np.cos(a) * 15.5, y + np.sin(a) * 10.5); rr = 5.4 + (k * 7 % 3) * .7; P = [(c[0] + np.cos(a + t) * rr * q, c[1] + np.sin(a + t) * rr * .62 * q) for t, q in ((0, 1), (1.2, .9), (2.3, 1), (3.5, .85), (4.8, 1))]; m = inside(e, P); e.paint(m, .74 - .14 * (X - c[0]) / rr - .16 * (Y - c[1]) / rr, ICE, CUT, line=None); rim(e, m, ICL)
    q = np.hypot((X - x) / 14, (Y - y) / 9.2) * (1 + .10 * np.sin(np.arctan2(Y - y, X - x) * 5 + 1)); m = q < 1; e.paint(m, .30 - .22 * (1 - q) + .28 * (q > .86) * (Y > y) + .12 * ((Y - y + 1.5 * np.sin(X * .5)) % 4 < .9) * (q < .8), W_, CUT, line=None); rim(e, m, '0c1c40'); w = m & ~ring(m) & (q > .62) & (Y < y - 1) & (X < x + 3); e.paint(w, .70, W_, CUT, line=None); e.dots([(x + 4, y + 3), (x + 5, y + 3), (x + 6, y + 3), (x - 4, y + 5), (x - 3, y + 5)], W_[4]); return e
ALL = (heap0, heap1, heap2, heap3, heap4, heap5, heap6, leaf0, leaf1, leaf2, dry0, dry1, dry2, weed0, weed1, weed2, weed3, berry0, berry1, hole)
