# What stands in the yard: the gate, the scarecrow, the stone lantern, the bamboo torch
from fence import *
def box(e, x0, y0, x1, y1, L, R, line, cuts=CU): X, Y = e.grid(); m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); cast(e, m, R, by=1); e.paint(m, L(X, Y) if callable(L) else np.full(X.shape, L), R, cuts, line=line); return m
def round_(e, f, R, line, add=0., cuts=None, by=1, others=(), W_=None, tilt=12):  # a soft body from the clay
    m, N = model(e.W, e.H, f, tilt); cast(e, m, R, *others, by=by); e.paint(m, lit(N, .16, .12) + add, R, cuts or [.17, .31, .45, .59, .74, .90], line=line); return m, N
STRAW = ['5a2c18', '8c4c1c', 'c07c24', 'e4aa38', 'f8d060', 'fdea98', 'fffbdc']; SW = '341812'
def straw(e, x, y, L, seed=0):  # a handful of stalks: angle, length
    for i, (a, n) in enumerate(L):
        t = np.radians(a); P = [(x + np.cos(t) * k + .7 * np.sin(k * .5 + i + seed), y + np.sin(t) * k + .02 * k * k) for k in np.arange(0, n, .7)]; e.dots([(p + 1, q) for p, q in P] + [(p, q + 1) for p, q in P], SW if i % 2 else STRAW[0]); e.dots(P, STRAW[3 + (i * 2) % 3]); e.dots(P[-2:], STRAW[6 if i % 3 == 0 else 5])
# ---- the gate. 0: shut, 1: it stands open, swung away from us
ROSE = {'d': '7c1c44', 'r': 'd0406c', 'p': 'f47c9c', 'w': 'ffd0d8', 'y': 'ffe070'}
def gate(open_=0):
    e = Easel(56, 68); c, f = 28, 62; X, Y = e.grid(); R, line = LOG, LL; G1 = ['4a2420', '74402c', 'a4683c', 'd09850', 'ecc070', 'fae09c', 'fff4cc']  # the gate itself is newer wood than its posts
    P = [(-9.4, 29), (-4.7, 34), (0, 36), (4.7, 34), (9.4, 29)]
    if not open_:
        for y in (f - 8, f - 24): box(e, c - 13, y - 2.2, c + 13, y + 2.2, lambda X, Y: .5 - .1 * (Y - y), G1, line)
        for i, (d, h) in enumerate(P):
            x = c + d; m = (np.abs(X - x) < 2.85) & (Y < f - 2) & (Y > f - h + np.abs(X - x) ** 2 * .42); cast(e, m, G1, by=1); e.paint(m, .64 - .06 * (X - x) - .08 * (i % 2) + .05 * np.sin(Y * .6 + i * 2) - .08 * (Y > f - 7), G1, CU, line=line); grain(e, [(x - .6 + (k > 6) * .9, f - h + 7 + i % 3 * 3 + k) for k in range(12)], G1, -1, m & ~ring(m))
            for y in (f - 8, f - 24): e.dots([(x, y)], '3a2024'); e.dots([(x - 1, y - 1)], G1[6])
        e.dots([(c + a - 2.5, f - 19 + b) for a, b in ((0, 0), (1, 0), (3, 0), (4, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (1, 3), (2, 3), (3, 3), (2, 4))], '2a1018'); e.dots([(c - 2.5 + a, f - 19 + b) for a, b in ((1, 4), (3, 4), (0, 3), (4, 3), (2, 5))], G1[6])  # a small heart, cut with a knife
        box(e, c + 9, f - 18, c + 14, f - 14, .7, ['6c4414', 'b07c20', 'e8b83c', 'fce48c'], '3a2410', [.3, .5, .8])
    else:  # the leaf goes back and up, its boards close together
        for i, (d, h) in enumerate(reversed(P)):
            t = (d * -1 + 8.6) / 17.2; x = c - 11 + (4 - i) * 2.5; y = f - 3 - (4 - i) * 3.4; h = h - 3; m = (np.abs(X - x) < 2.3) & (Y < y) & (Y > y - h + np.abs(X - x) ** 2 * .5); cast(e, m, G1, by=1); e.paint(m, .56 - .1 * (X - x) - .05 * (i % 2) + .05 * np.sin(Y * .6 + i), G1, CU, line=line)
        for h in (9, 24): Q = [(c - 12 + k, f - h - k * 1.36) for k in np.arange(0, 12, .4)]; e.dots([(x, y + 1) for x, y in Q], G1[1]); e.dots(Q, G1[5])
    for d in (-1, 1):  # two posts, one thinner than the other, neither quite straight
        w = 4.0 if d < 0 else 3.7; h = 49 if d < 0 else 46; x = c + d * 15.6; cx = x + .5 * np.sin(Y * .12 + d); m = (np.abs(X - cx) < w + .5 * (Y > f - 7)) & (Y > f - h + 2) & (Y < f); q = (X - cx) / w; band(e, m, .60 - .33 * q + .06 * np.sin(Y * .4 + q * 2 + d), R, line); inn = m & ~ring(m)
        for a, y0, n in ((-2, 8, 12), (.6, 17, 14), (2, 5, 9), (-1, 30, 9)): grain(e, [(x + a + .6 * np.sin(k * .3), f - h + y0 + k) for k in range(n)], R, -1, inn)
        o = ((X - x) / (w + .1)) ** 2 + ((Y - f + h - 2.4) / 2.6) ** 2; e.paint(o < 1, .74 - .05 * (X - x) - .1 * (Y - f + h - 2.4) - .26 * ((o > .3) & (o < .52)), END, line=line); tuft(e, x - 6, f + 1, (3, 6, 4) if d < 0 else (4, 3)); tuft(e, x + 2, f + 1, (3, 5) if d < 0 else (4, 7, 3))
    for y in (f - 10, f - 26): box(e, c - 17, y, c - 8, y + 3, lambda X, Y: .7 - .1 * (X - c + 13), ['20202c', '40404e', '6c6c7c', 'a8a8b4'], '14141e', [.3, .55, .85]); e.dots([(c - 16, y + 1), (c - 10, y + 1)], 'd8d8e0')
    G_ = ['0e3c34', '1e6440', '3c9444', '74c04c', 'b8e464', 'ecfaa0']; q = curve([(c - 21, f), (c - 18, f - 7), (c - 12, f - 14), (c - 12, f - 20), (c - 19, f - 27), (c - 19, f - 34), (c - 13, f - 41), (c - 14, f - 47), (c - 18, f - 50)], 120)
    for i, (x, y) in enumerate(q):  # it goes round the post: half of each turn is behind it
        if not (20 < i < 34 or 66 < i < 80): e.dots([(x, y + 1)], '0c2c28'); e.dots([(x, y)], '4ca448' if i % 9 < 6 else '2c7844')
    for x, y, a, l in ((-20, -5, 215, 6), (-12, -14, -15, 5), (-19, -27, 190, 7), (-18, -35, 150, 5), (-12, -41, -30, 7), (-17, -49, 205, 7), (-15, -49, -62, 6)): lf(e, c + x, f + y, l, 2.7, a, .05, G_, '0a2828', None, .35, .6, .7, 1)
    for x, y in ((-16, -12), (-16, -23), (-20, -33), (-15, -44)): stamp(e, c + x, f + y, ['.drr.', 'dppwr', 'rpyyp', 'rpyyr', '.rrd.'], ROSE)
    return e
# ---- the scarecrow. Somebody's old blue coat, two buttons that do not match, and a sparrow that is not afraid
COAT = ['161c48', '20306c', '2c4c94', '4070b8', '64a0d4', '9ccce8', 'd8f0f8']; CT = '0e1030'
SACK = ['5a3430', '8a5a44', 'b88860', 'dcb480', 'f4d8a4', 'fdf0cc', 'fffbe8']; SK = '34181c'
RED = ['4c1030', '7c1834', 'b42c38', 'dc4c3c', 'f47c50', 'fcb47c', 'ffe0b8']; RL = '2c0a20'
def scare(v=0):
    e = Easel(84, 108); c, f = 42, 104; X, Y = e.grid()
    log_ = (np.abs(X - c - .5 * np.sin(Y * .2)) < 2.9) & (Y > 70) & (Y < f); band(e, log_, .6 - .12 * (X - c) + .06 * np.sin(Y * .6), LOG, LL); [grain(e, [(c - 1 + a, 78 + b + k) for k in range(8)], LOG, -1, log_ & ~ring(log_)) for a, b in ((0, 0), (1.6, 8), (-.4, 15))]
    earth(e, c - 11, c + 11, f + 1, 7); tuft(e, c - 13, f + 3, (3, 6, 8, 4)); tuft(e, c + 7, f + 3, (4, 7, 5, 3))
    straw(e, c - 5, 78, [(100, 11), (84, 13), (112, 10), (72, 9)]); straw(e, c + 5, 78, [(80, 12), (66, 10), (96, 13), (54, 9)], 2)
    # sleeves: a stick runs through them, so they are nearly straight and hang a little at the end
    for d, y1 in ((-1, 52), (1, 49)):
        x1 = c + d * 31; straw(e, x1, y1, [(180 + a if d < 0 else a, n) for a, n in ((-28, 8), (-10, 10), (6, 10), (22, 9), (38, 7), (-42, 6))], d)
        P0, P1 = (c + d * 8, 51, 0), (x1, y1 + 1, 0); m, N = round_(e, grow(4, limb(P0, P1, 6.6, 5.0), limb((c + d * 18, 55, 1), (c + d * 27, y1 + 4, 1), 4, 3.4)), COAT, CT, -.10); inn = m & ~ring(m)
        for k, (a, b) in enumerate(((13, 5), (18, 7), (24, 6))): grain(e, curve([(c + d * a, 47 + k), (c + d * (a + 2), 52), (c + d * (a + 1), 52 + b)], 14), COAT, -1, inn); grain(e, curve([(c + d * a - 1, 47 + k), (c + d * (a + 2) - 1, 52), (c + d * (a + 1) - 1, 50 + b)], 14), COAT, 1, inn)
        k = m & (np.abs(X - x1 + d * 1.6) < 1.9); e.paint(k, .66 - .06 * (Y - y1), COAT, CU); e.dots([(x1 - d * 4, y) for y in range(int(y1) - 4, int(y1) + 7)], CT)
    # the coat, wide at the hem, torn
    body = grow(5, ball((c, 55, 0), (11.5, 10, 8)), limb((c, 58, 0), (c - .5, 75, 0), 10, 13)); m, N = model(84, 108, body); hem = 82 + 1.6 * np.sin(X * .9) + 1.4 * np.sin(X * 2.3); m &= Y < hem; cast(e, m, COAT, LOG, by=2); fold = .09 * np.sin((X - c) * .62 + Y * .05) * np.clip((Y - 58) / 14, 0, 1); e.paint(m, lit(N, .16, .06) + fold - .10, COAT, [.2, .34, .48, .62, .77, .92], line=CT); inn = m & ~ring(m)
    for a, b in ((c - 1, 52), (c, 82)): pass
    e.dots([(c + .6 * np.sin(y * .2), y) for y in range(54, 82)], CT); grain(e, [(c - 1 + .6 * np.sin(y * .2), y) for y in range(54, 82)], COAT, 1, inn)
    for y in (60, 68, 76): stamp(e, c + 3, y, ['ab', 'bc'], {'a': 'fff0b0', 'b': 'd89c34', 'c': '6c4014'})
    X0, Y0 = c - 11, 66; p = (np.abs(X - X0 - 4.5) < 4.6) & (np.abs(Y - Y0 - 4) < 4.4); e.paint(p, .68 - .025 * (X - X0 - 4.5) - .035 * (Y - Y0 - 4), ['7c3818', 'b8601c', 'e88c2c', 'fcb850', 'ffe090'], [.3, .5, .68, .84], line='4a1c14'); e.dots([(X0 + a, Y0 + b) for a, b in ((2, 2), (5, 2), (2, 5), (5, 5))], 'fff0c0'); e.dots([(X0 - 1, Y0 + 1), (X0 - 1, Y0 + 5), (X0 + 9, Y0 + 2), (X0 + 9, Y0 + 6), (X0 + 2, Y0 - 1), (X0 + 6, Y0 + 9)], 'f4e8d0')
    k = (np.abs(Y - 73 - .02 * (X - c) ** 2) < 1.7) & inn & (X > c - 1); rope = (np.abs(Y - 64.5 - .016 * (X - c) ** 2) < 1.6) & m; e.paint(rope, .55 + .3 * np.sin((X + Y) * 1.6), ['6a4020', 'a87838', 'dcb060', 'fce4a0'], [.3, .55, .8], line='3c2014')
    # the head: a sack, stuffed, tied off under the chin
    m, N = round_(e, grow(4, ball((c, 31, 0), (12.6, 11.6, 11)), ball((c - 1, 37, 2), (11, 7.4, 9))), SACK, SK, -.10, None, 2, (COAT,)); inn = m & ~ring(m)
    for i, (x, y) in enumerate(((-9, 36), (-7, 41), (8, 40), (10, 34), (-10, 30), (5, 43), (-3, 43))): grain(e, [(c + x, y), (c + x + 1, y), (c + x, y + 1)], SACK, -1, inn)
    stamp(e, c - 5.5, 30.5, ['.aaa.', 'abbca', 'abdca', 'accba', '.aaa.'], {'a': '1a1c34', 'b': '8cc8e8', 'c': '3c74b0', 'd': '14182c'}); stamp(e, c + 6, 31, ['.aaa', 'abca', 'adba', 'aaa.'], {'a': '1c2c24', 'b': 'a8d870', 'c': '4c9450', 'd': '12201c'})
    o = (np.abs(X - c - .5) < (Y - 31) * .62) & (Y > 31) & (Y < 36); e.paint(o, .7 - .14 * (X - c), ['a84c1c', 'e07c28', 'fcb048'], [.35, .65], line='5a2014')
    M_ = curve([(c - 8, 36.5), (c - 4, 39.4), (c + 2, 39.6), (c + 8.5, 35.5)], 40); e.dots(M_, '4a1c20'); [e.dots([(x, y - 1), (x, y + 1)], '4a1c20') for x, y in M_[4::7]]
    for x in (-9.5, 9): e.dots([(c + x, 34), (c + x + 1, 34), (c + x, 35), (c + x + 1, 35)], 'ec8878')
    # the scarf, one end longer
    for P, r0, r1 in (([(c + 5, 50), (c + 9, 57), (c + 8, 66)], 3.4, 3.8),): m, N = round_(e, grow(2, limb((*P[0], 4), (*P[1], 5), r0, r0), limb((*P[1], 5), (*P[2], 4), r0, r1)), RED, RL, -.12, None, 2, (COAT,)); [e.dots([(P[2][0] - 3 + i * 1.9, P[2][1] + 4 + (i % 2))], RED[3]) for i in range(4)]; grain(e, [(c + 5.5 + i, 62) for i in range(6)], RED, 2, m & ~ring(m)); grain(e, [(c + 5.5 + i, 64) for i in range(6)], RED, 2, m & ~ring(m))
    m, N = round_(e, grow(2, ball((c - 1, 48, 3), (12, 4.4, 9)), ball((c + 5, 49, 8), (4, 3.6, 4))), RED, RL, -.12, None, 2, (COAT, SACK)); grain(e, curve([(c - 10, 47), (c - 2, 50), (c + 4, 48)], 24), RED, -1, m & ~ring(m))
    # the hat: brim first, the crown over it, a bite out of the brim
    straw(e, c - 9, 27, [(118, 8), (100, 9), (136, 7)], 1); straw(e, c + 9, 27, [(62, 8), (80, 9), (46, 7)], 3)
    d = ((X - c) / 23) ** 2 + ((Y - 22.5 - .012 * (X - c) ** 2 + .05 * (X - c)) / 5.8) ** 2; m = (d < 1) & ~((X > c + 15) & (np.hypot(X - c - 21, Y - 27) < 3.6)); cast(e, m, SACK, by=2, dy=3); weave = .05 * np.sin(np.arctan2(Y - 22, (X - c) * .3) * 9) + .05 * np.sin(d * 16); e.paint(m, .66 - .10 * (Y - 22) / 5 - .011 * (X - c) + weave, STRAW, CU, line=SW)
    straw(e, c + 17, 25, [(40, 6), (64, 5), (18, 5)], 4); straw(e, c - 20, 24, [(150, 5), (128, 4)], 5)
    m, N = model(84, 108, grow(3, ball((c, 14, 0), (12, 10.6, 11)), ball((c - 1, 18, 0), (13, 7.5, 12)))); m &= Y < 22 + .03 * (X - c) ** 2 * -.4 + 1.6; cast(e, m, STRAW, by=2); e.paint(m, lit(N, .14, .12) + .05 * np.sin(Y * 1.5 + (X - c) ** 2 * .012) - .13, STRAW, CU, line=SW); dent = curve([(c - 4, 6), (c, 8.5), (c + 5, 7)], 20); grain(e, dent, STRAW, -2, m & ~ring(m)); grain(e, [(x, y + 1) for x, y in dent], STRAW, -1, m & ~ring(m))
    b = m & (Y > 16 - .018 * (X - c) ** 2 * -1 - 1.5 + 0) & (Y < 22); b = m & (np.abs(Y - 18.6 - .012 * (X - c) ** 2 * -.6) < 2.3); e.paint(b, .50 - .024 * (X - c), RED, CU); e.dots([(x, y) for y, x in zip(*np.nonzero(b & ~np.roll(b, 1, 0)))], RED[4]) if not v else None
    stamp(e, c + 8, 17.5, ['.a.a.', 'awwwa', '.wyw.', 'awwwa', '.a.a.'], {'w': 'fffdf0', 'y': 'f8b830', 'a': 'd8d4e8'}); lf(e, c + 10, 19, 6, 2.4, 20, 0, ['12443a', '2c8448', '74c44c', 'c4ec70'], '0a2c2c', None, .2, .6)
    # the sparrow on the sleeve
    B = ['3c201c', '6c3c28', 'a0643c', 'cc9458', 'ecc88c', 'fcecc8']; x, y = c - 24, 44; m, N = round_(e, grow(1.5, ball((x, y, 4), (5.4, 4.2, 4)), ball((x - 3.4, y - 4, 4), (3.1, 2.9, 3))), B, '24121a', -.14, [.2, .36, .52, .68, .84], 2, (COAT,)); tail = (X > x + 3) & (X < x + 11) & (np.abs(Y - y + .3 * (X - x - 3) - .2) < 1.7); e.paint(tail, .5 - .2 * (Y - y), B, [.2, .36, .52, .68, .84], line='24121a')
    e.dots([(x - 4, y - 4)], '140c14'); e.dots([(x - 5, y - 5)], 'fff8e8'); e.dots([(x - 7, y - 3), (x - 8, y - 3)], 'f0a030'); lift(e, [(x + i, y - 1 + i // 2) for i in range(5)], B, -2); lift(e, [(x + i, y + 1) for i in range(4)], B, -2); e.dots([(x - 1, y + 4), (x + 1, y + 4)], 'c87830')
    return e
# ---- the stone lantern
def lantern(v=0):
    e = Easel(48, 84); c, f = 24, 79; X, Y = e.grid(); S_ = STONE
    def slab(x0, y0, x1, y1, l=0., k=4., R=S_): m = (np.abs((X - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** k + np.abs((Y - (y0 + y1) / 2) / ((y1 - y0) / 2)) ** k) < 1; cast(e, m, S_, by=2, dx=1); e.paint(m, .60 + l - .30 * (X - (x0 + x1) / 2) / (x1 - x0) - .16 * (Y - (y0 + y1) / 2) / (y1 - y0) + .05 * np.sin(X * 1.3 + y0) * np.cos(Y * 1.1), R, CU, line=SL); return m
    slab(c - 15, f - 7, c + 15, f + 1, -.04); slab(c - 11, f - 13, c + 11, f - 5, .04, 3)
    for y in range(0, 1): m = (np.abs(X - c) < 5.4 + 1.6 * np.abs((Y - f + 21) / 9) ** 3) & (Y > f - 31) & (Y < f - 11); cast(e, m, S_, by=2); e.paint(m, .60 - .36 * (X - c) / 6 + .04 * np.sin(Y * 1.2 + X), S_, CU, line=SL); inn = m & ~ring(m); grain(e, [(c - 2 + (k > 4), f - 26 + k) for k in range(9)], S_, -1, inn); grain(e, [(c - 4 + k, f - 21) for k in range(9)], S_, -1, inn); grain(e, [(c - 4 + k, f - 20) for k in range(9)], S_, 1, inn)
    slab(c - 12, f - 35, c + 12, f - 28, .04, 4)
    m = slab(c - 9.5, f - 50, c + 9.5, f - 33, -.08, 7); w = (np.abs(X - c) < 6.2) & (Y > f - 47.5) & (Y < f - 36.5) & ((np.abs(X - c) < 5) | (np.abs(Y - f + 42) < 4.6)); r = np.hypot((X - c) / 7, (Y - f + 40.5) / 8); e.paint(w, 1.0 - r * .8, ['c8641c', 'f09828', 'fcc84c', 'ffec90', 'fffbd8'], [.3, .48, .66, .84], line='3c1c1c'); e.dots([(c, y) for y in range(f - 47, f - 37)] + [(x, f - 42) for x in range(c - 6, c + 6)], '5a3020')
    # the roof: wide, its corners look up, a seam in the middle of each side
    t = np.clip((Y - f + 64) / 14, 0, 1); half = 5 + 15.5 * t ** 1.5 + 1.2 * (t > .86); low = f - 49.5 - .012 * (X - c) ** 2; m = (np.abs(X - c) < half) & (Y > f - 64) & (Y < low); cast(e, m, S_, ['c8641c', 'f09828', 'fcc84c', 'ffec90', 'fffbd8'], by=2, dy=3); q = (X - c) / np.maximum(half, 1); e.paint(m, .74 - .32 * (q > .28) - .12 * (q > -.34) + .05 * np.sin(X * .8 + Y * .9) - .16 * (Y > low - 2.6) + .1 * (Y < f - 60), S_, CU, line=SL); inn = m & ~ring(m)
    grain(e, [(c - 2.5 - 5 * k / 12 * 1.2, f - 62 + k) for k in range(11)], S_, 1, inn); grain(e, [(c + 2.2 + 5 * k / 12 * 1.2, f - 62 + k) for k in range(11)], S_, -1, inn)
    slab(c - 6, f - 67, c + 6, f - 62, .1, 3); orb(e, c, f - 69.5, 4.4, S_, SL, .0, 4); e.dots([(c - 1, f - 75), (c, f - 75), (c - 1, f - 74), (c, f - 74)], S_[4]); e.dots([(c - 2, f - 75), (c + 1, f - 75), (c - 1, f - 76), (c, f - 76)], SL)
    moss(e, [(c - 9, f - 54, 4), (c + 6, f - 58, 2), (c + 10, f - 6, 3), (c - 7, f - 12, 2)]); tuft(e, c - 17, f + 2, (3, 6, 4, 2)); tuft(e, c + 11, f + 2, (4, 7, 5, 3)); return e
# ---- the bamboo torch. Three flames, one after the other
FIRE = ['a01c24', 'd83c20', 'f47424', 'fcac34', 'fedc60', 'fff8b8', 'ffffff']
def flame(e, c, y, h, w, v, line='5c0c24'):
    X, Y = e.grid(); t = np.clip((y - Y) / h, 0, 1); sway = np.sin(t * 4.2 + v * 2.1) * 2.1 * t; r = w * np.sin(np.pi * np.clip(t * .82 + .2, 0, 1)) ** 1.1 * (1 + .12 * np.sin(Y * .9 + v * 2)); m = (Y < y) & (Y > y - h) & (np.abs(X - c - sway) < r); q = np.abs(X - c - sway + .6) / np.maximum(r, .6); e.paint(m, 1.02 - .62 * q - .50 * t + .05 * np.sin(Y * 1.4 + X + v), FIRE, [.14, .28, .44, .60, .76, .92], line=line)
    for a, b in (((-4, 4), (5, 8)), ((5, 2), (-3, 9)), ((-5, 7), (4, 4)))[v]: e.dots([(c + a, y - h - b + 6), (c + a, y - h - b + 7)], FIRE[3 + (a > 0)])
def torch(v=0):
    e = Easel(40, 84); c, f = 20, 79; X, Y = e.grid(); cane(e, c, f - 46, f, 3.9, 0, 0, (15, 28, 40), CANE, CL)
    for d, a in ((1, -24), (-1, 205)): lf(e, c + d * 3, f - 20 + d * 2, 12, 3.2, a, .08, CANE[1:6], CL, None, .6, .6); lf(e, c + d * 3, f - 19 + d * 2, 9, 2.8, a + d * 34, -.04, CANE[1:6], CL, None, .5, .6)
    for i, (d, l) in enumerate(((-6, .1), (-3, .04), (3, -.1), (6, -.18), (0, .02))):  # the cup: the cane split and spread, woven round
        P = curve([(c + d * .3, f - 42), (c + d * .8, f - 49), (c + d * 1.25, f - 56)], 24); e.dots([(x - 1, y) for x, y in P] + [(x + 2, y) for x, y in P], BL); e.dots([(x, y) for x, y in P], BAM[4 if i < 3 else 3]); e.dots([(x + 1, y) for x, y in P], BAM[3 if i < 3 else 2])
    for y, w in ((-45, 3.6), (-49, 5.2), (-53, 6.8)): b = (np.abs(X - c - .3) < w + 1) & (np.abs(Y - f - y) < 1.9); e.paint(b, .58 + .28 * np.sin(X * 1.9 + y) - .04 * (X - c), ['5a2c1c', '8c4c24', 'c08034', 'ecb85c', 'fce4a0'], [.3, .5, .7, .9], line=BL)
    o = ((X - c - .3) / 8.6) ** 2 + ((Y - f + 56.5) / 2.6) ** 2 < 1; e.paint(o, .5 - .2 * (Y - f + 56), ['2c1018', '541c1c', 'a03c20', 'f08030'], [.3, .5, .7], line=BL); flame(e, c, f - 55, 23, 7.2, v)
    knot(e, c - .5, f - 40, 3); tuft(e, c - 7, f + 1, (3, 6, 4)); tuft(e, c + 3, f + 1, (5, 3, 6)); return e
if __name__ == '__main__':
    import sys; L = [gate(0), gate(1), scare(0), lantern(0), torch(0), torch(1)]; z = int(sys.argv[2]) if len(sys.argv) > 2 else 5; w = sum(i.W for i in L) + 20; O = Image.new('RGB', (w * z // 2 + 200, 2 * 112 * z), (146, 190, 92)); x, y = 4, 0
    for i in L:
        q = i.image(); q = q.resize((q.width * z, q.height * z), 0)
        if x + q.width > O.width: x, y = 4, y + 112 * z
        O.paste(q, (x, y + 110 * z - q.height), q); x += q.width + 2 * z
    O.save(sys.argv[1]); print(O.size)
