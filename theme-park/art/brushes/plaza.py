# What stands where people meet: the fountain with the sea serpent, the trishaw, the gate, the string of flags, the pole that measures the tide
from market import *
from finds import orb, arm, tuft_
from shore import hull, coil, NAVY, NVL, ROPE, RPL, MINT, MTL, SANDR
from stone import drip
from bits import boards
PATINA = ['0c2c3c', '18525c', '2c7c78', '50a894', '8cd0b0', 'c8f0cc', 'f8fff0']; PTL = '081c2c'; BELLY = ['5c6844', '8c9858', 'bcc470', 'e0e094', 'f6f4bc', 'fffce0', 'ffffff']; GILD = ['5c2c10', '985414', 'd08c1c', 'f4bc34', 'fcdc6c', 'fff4b0', 'ffffff']; GIDL = '34180c'; CREAMG = ['4c4454', '746a74', '9c9294', 'c4bab0', 'e2d8c8', 'f6f0e0', 'fffef8']; JET = ['4c90c8', '80bce4', 'b4e0f4', 'dcf4fc', 'ffffff', 'ffffff', 'ffffff']
def worm(e, P, w0, w1, R, line, l=0., belly=0, turn=9., last=1., fat=.0):  # a long round body along a soft line. belly: on which side (-1, 1) its pale plates are seen; scales on the rest in rows of half rounds
    X, Y = e.grid(); N = 90; C = np.array(curve(P, N)); D = np.full((e.h, e.w), 9e9); W = np.ones((e.h, e.w)); V = np.zeros((e.h, e.w)); T = np.zeros((e.h, e.w)); U = np.zeros((e.h, e.w)); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))]); g = np.gradient(C, axis=0); g /= np.maximum(np.hypot(*g.T), 1e-6)[:, None]
    for i, (a, b) in enumerate(C): d = np.hypot(X - a, Y - b); t = i / (N - 1); w = w0 + (w1 - w0) * t + fat * np.sin(t * np.pi); n = d - w < D; D[n] = (d - w)[n]; W[n] = w; V[n] = ((X - a) * .45 + (Y - b) * .80)[n]; T[n] = L[i]; U[n] = ((X - a) * -g[i, 1] + (Y - b) * g[i, 0])[n]
    m = D < 0; u = U / W; cast(e, m, R, GREY, by=1); row = np.floor(T / 3.6); q = T / 3.6 - row; s = np.abs(((u * 2.3 + .5 * (row % 2)) % 1) - .5); e.paint(m, .50 + l - .27 * V / W - .13 * (q + s * .9 > 1.12) + .05 * (q < .3), R, CUT, line=None)
    if belly: z = m & (u * belly > .12) & (u * belly < .90); e.paint(z, .60 + l - .22 * V / W - .20 * ((T % 5.2) < 1.1) + .05 * ((T % 5.2) > 3.8), BELLY, CUT, line=None)
    rim(e, m, line); return m, C, g
def fins(e, C, g, idx, side, ln=7, l=0.): [lf(e, *(C[i] + np.array([-g[i, 1], g[i, 0]]) * side * r), ln, ln * .40, np.degrees(np.arctan2(g[i, 0] * side, -g[i, 1] * side)) - 24 * side, l + .06, GILD, GIDL, None, .2, .4, .6, 0, over=False) for i, r in idx]
def basin(e, c, f, rx, ry, h, at, seed=2):  # a round pool: blocks with their joints, flat stones on top, water or ice in it
    X, Y = e.grid(); yc = f - h - ry; stonering(e, c, yc, rx, ry, h, rows=2, seed=seed); O = np.hypot((X - c) / (rx + 3), (Y - yc) / (ry + 2)) < 1; I = np.hypot((X - c) / (rx - 6), (Y - yc + .6) / (ry - 4.4)) < 1; a = np.arctan2((Y - yc) / ry, (X - c) / rx); k = np.floor((a + np.pi) / (2 * np.pi) * 19).astype(int); q = (a + np.pi) / (2 * np.pi) * 19 - k; own = np.random.default_rng(seed + 4).random(24)[np.clip(k, 0, 23)]
    e.paint(O, .76 - .16 * (X - c) / rx + .16 * (own - .5) + .06 * (val(e.w, e.h, 2, 6) - .5), GREY, CUT, line=None); e.c[O & (q < .055)] = rgb(GREY[1]); rim(e, O, GL); e.paint(I, .22 + .3 * (Y - yc + ry) / (2 * ry), GREY, CUT, line=None); e.c[ring(I)] = rgb(GL); W = np.hypot((X - c) / (rx - 7), (Y - yc - 1.6) / (ry - 5.6)) < 1; W &= I
    if at == 3: e.paint(W, .46 - .14 * (X - c) / rx + .22 * (val(e.w, e.h, 6, 3) - .5) + .12 * (((X + Y * 1.6) % 17) < 3), ICE, CUT, line=None); [e.dots([(c - 30 + i, yc + 4 - i // 3) for i in range(9)], ICE[1]), e.dots([(c + 20 + i, yc + 7 - i // 4) for i in range(13)], ICE[1]), e.dots([(c + 27, yc + 6), (c + 28, yc + 7), (c + 29, yc + 8)], ICE[1])]
    else: r = np.hypot((X - c) / 1., (Y - yc - 1.6) * 2.4); e.paint(W, .48 - .12 * (X - c) / rx + .10 * np.sin(r * .55) * (val(e.w, e.h, 4, 8) > .38) - .14 * (Y < yc - ry * .36), POOL, CUT, line=None)
    return yc, W
def statue_3(): return statue(3)
def statue(at=0):  # the sea serpent of the old story, cast in bronze that the sea wind has turned green. Its crown is kept bright
    e = Easel(124, 204); f = 194; c = 62; X, Y = e.grid(); yc, W = basin(e, c, f, 50, 18, 17, at)
    if at == 3: white(e, [(c - 40, c - 20, yc - 15, 2.6), (c + 22, c + 42, yc - 14, 2.8)])
    def block(x0, x1, y0, y1, l=0., R=CREAMG): m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); u = (X - c) / 20; e.paint(m, .66 + l - .22 * u - .12 * (Y > y1 - 2) + .12 * (Y < y0 + 1.6) + .12 * (val(e.w, e.h, 2, 4) - .5), R, CUT, line=None); rim(e, m, GL); return m
    block(c - 21, c + 21, yc - 1, yc + 5, -.06); block(c - 16, c + 16, f - 66, yc - 1, -.04); block(c - 20, c + 20, f - 72, f - 66, .04)
    if at != 3: z = W & (Y > yc + 5.4) & (Y < yc + 9) & (np.abs(X - c) < 21); shade(e, z, POOL, 1)
    z = (np.abs(X - c) < 10) & (np.abs(Y - f + 50) < 7.4); e.paint(z, .62 - .03 * (X - c) - .03 * (Y - f + 50), GILD, CUT, line=None); rim(e, z, GIDL); [e.dots([(c - 7 + i, y) for i in range(n) if i != k], GILD[1]) for y, n, k in ((f - 54, 14, 5), (f - 51, 14, 9), (f - 48, 9, 3))]; e.dots([(c - 9, f - 57), (c + 8, f - 57), (c - 9, f - 44), (c + 8, f - 44)], GILD[6])
    t = f - 72; B = PATINA, PTL
    worm(e, [(c + 15, t - 8), (c + 25, t - 15), (c + 14, t - 27), (c - 6, t - 29)], 8.6, 8.2, *B, -.16); m, C, g = worm(e, [(c - 28, t - 20), (c - 31, t - 10), (c - 22, t - 3), (c - 12, t - 4)], 1.4, 7.4, *B, .02); lf(e, c - 28, t - 19, 11, 3.9, -128, .05, GILD, GIDL, None, .2, .5, .6, 1); lf(e, c - 28, t - 19, 11, 3.9, -58, -.03, GILD, GIDL, None, -.2, .5, .6, 1)
    m, C, g = worm(e, [(c - 17, t - 7), (c - 4, t - 5), (c + 10, t - 6), (c + 19, t - 14)], 8.2, 9., *B, .03, belly=1)
    m, C, g = worm(e, [(c - 6, t - 30), (c - 17, t - 26), (c - 12, t - 18), (c + 4, t - 19), (c + 17, t - 27)], 7.4, 8.4, *B, .05, belly=1)
    i_ = [(30, -7), (48, -7.4), (66, -7.6)]; C2 = np.array(curve([(c + 12, t - 24), (c + 21, t - 40), (c + 10, t - 54), (c - 6, t - 62), (c - 7, t - 76), (c + 3, t - 84)], 90)); g2 = np.gradient(C2, axis=0); g2 /= np.hypot(*g2.T)[:, None]; fins(e, C2, g2, [(12, 6.8), (23, 7.), (34, 7.), (45, 6.8), (56, 6.4), (67, 6.2)], 1, 9.5)
    worm(e, [(c + 12, t - 24), (c + 21, t - 40), (c + 10, t - 54), (c - 6, t - 62), (c - 7, t - 76), (c + 3, t - 84)], 8., 6.6, *B, .04, belly=-1)
    x, y = c + 5, t - 86; [lf(e, x + a, y - 7, 13, 3.0, an, l, GILD, GIDL, None, b, .36, .6, 0) for a, an, b, l in ((-6, -142, .5, .04), (5, -44, -.5, -.04))]; lf(e, x - 9, y + 1, 11, 4.4, 168, .02, PATINA, PTL, ('saw', 4, .2), .1, .5, .6, 1)
    m = np.hypot((X - x) / 11.6, (Y - y) / 9.6) < 1; n_ = np.hypot((X - x - 8) / 9.4, (Y - y - 3.6) / 6.2) < 1; M = m | n_; cast(e, M, PATINA, BELLY, by=1); e.paint(M, .56 - .022 * (X - x) - .036 * (Y - y) + .06 * n_, PATINA, CUT, line=None); z = M & (Y > y + 4.6 + .012 * (X - x - 8) ** 2); e.paint(z, .66 - .02 * (X - x) - .05 * (Y - y - 6), BELLY, CUT, line=None); rim(e, M, PTL); e.dots([(x + k, y + 4.4 + .012 * (k - 8) ** 2) for k in range(-3, 17)], PTL); e.dots([(x - 4, y + 4), (x - 4, y + 3)], PTL); e.dots([(x + 13, y - .5), (x + 9.5, y - 1)], PTL); [e.dots([(x + a, y + 2.4) for a in (-5.5, -4.5, -6.5)], 'e88c84')]
    for a in (-3.2, 5.): q = np.hypot((X - x - a) / 3.1, (Y - y + 2.6) / 3.9) < 1; e.paint(q, .95, WHITE, CUT, line=None); rim(e, q, PTL); p = np.hypot((X - x - a - .9) / 1.7, (Y - y + 2.2) / 2.6) < 1; e.c[p] = rgb('142444'); e.dots([(x + a + .4, y - 4)], 'ffffff')
    for a, h_ in ((-5.6, 6), (-2.8, 4), (0, 8), (2.8, 4), (5.6, 6)): lf(e, x + a - .6, y - 8, h_ + 2.6, 2.3, -90 + a * 2.2, .1 - .014 * a, GILD, GILD[1], None, .0, .36, .6, 0)
    z = (np.abs(X - x + .6) < 8) & (np.abs(Y - y + 8.6 - .03 * (X - x) ** 2 * .6) < 2); e.paint(z, .66 - .03 * (X - x), GILD, CUT, line=None); rim(e, z, GIDL); e.dots([(x - 5, y - 9), (x - .5, y - 9), (x + 4.5, y - 9)], 'e03c5c'); e.dots([(x - 6, y - 15), (x - .5, y - 18), (x + 5, y - 15)], GILD[6])
    if at == 3:
        for a, h_ in ((6, 7), (10, 11), (13, 6)): [e.dots([(x + a, y + 8 + j)], ICE[4 if j < h_ * .6 else 2]) for j in range(h_)]; [e.dots([(x + a + 1, y + 8 + j)], ICE[1]) for j in range(h_ - 2)]
        for P in ((c - 28, c + 8, yc + 15.6, 3.4), (c - 50, c - 34, yc + 3, 3), (c + 24, c + 47, yc + 8, 3.2), (c + 11, c + 20, f - 73, 2.6), (c - 9, c + 9, t - 32, 2.6)): white(e, [P])
        return e
    J = np.array(curve([(x + 17, y + 6), (x + 26, y + 10), (x + 31, y + 34), (x + 32, yc + 1)], 120))
    for k, (a, b) in enumerate(J): w = 1.5 + 1.5 * k / 119; q = np.hypot(X - a, Y - b) < w; e.paint(q, .46 - .24 * (X - a) / w + .20 * (((k * .22 - (X - a) * .8) % 5) < 1.5), JET, CUT, line=None); s_ = np.abs(np.hypot(X - a - .5, Y - b) - w) < .6
    for a, b, r in ((-4, 2, 3.4), (4, 2.4, 3.6), (0, 4, 4), (-7, 4.6, 2), (8, 4.4, 2.2)): q = np.hypot(X - x - 32 - a, (Y - yc - b) * 1.5) < r; e.paint(q & W, .72 - .1 * (X - x - 32 - a) / r - .12 * (Y - yc - b), JET, CUT, line=None)
    e.dots([(x + 24, yc - 6), (x + 39, yc - 9), (x + 27, yc - 12), (x + 41, yc - 3)], 'e8fbff')
    for a, b, r in ((c - 33, yc + 3, 5), (c - 25, yc + 7.6, 4.2)): q = (np.hypot((X - a) / r, (Y - b) / (r * .5)) < 1) & ~((np.abs(Y - b + .5) < .7) & (X > a)); e.paint(q, .62 - .05 * (X - a) - .05 * (Y - b), LEAF, CUT, line=None); rim(e, q, LL)
    face(e, c - 34, yc + .6, 3.6, 2.8, 6, ROSE, RSL, 10, None, l=.04, sep=2); e.dots([(c - 34, yc + .6)], GOLD[4])
    hang(e, ((c - 46, c - 30, yc + 15, 4), (c + 4, c + 20, f - 9, 4), (c + 30, c + 44, yc + 17, 5))); tufts(e, ((c - 42, f - 7, 5), (c - 20, f + 1, 5), (c + 10, f + 2, 5), (c + 38, f - 5, 5))); return e
ROSEC = ['6c1440', 'a82c5c', 'dc5480', 'f484a0', 'fcb4c0', 'ffdcdc', 'fff6f4']; RCL = '380824'
def wheel_on(e, *a, **k):  # a wheel in front of something: through its spokes you see what stands behind
    c, a0 = e.c.copy(), e.a.copy(); g = wheel(e, *a, **k); b = g & a0; e.c[b] = c[b]; e.a[b] = True; shade(e, b, ALLR, 1); return g
ALLR = APP
def hood(e, x0, x1, y0, y1, A, AL, n=7, B=CANV, arch=7.):  # a cloth roof over bent canes: high in the middle, ends in round flaps
    X, Y = e.grid(); c = (x0 + x1) / 2; u = (X - x0) / (x1 - x0); k = np.floor(u * n); q = u * n - k; w = (x1 - x0) / n; tp = y0 + arch * np.abs(2 * u - 1) ** 2.2; flap = y1 + w * .5 * np.sqrt(np.clip(1 - (2 * q - 1) ** 2, 0, 1)); m = (u > 0) & (u < 1) & (Y > tp) & (Y < flap); t = (Y - tp) / (y1 - tp + .01)
    for s_, R in ((0, A), (1, B)): z = m & (k % 2 == s_); e.paint(z, (.60 if s_ == 0 else .76) - .22 * (u - .35) - .16 * np.clip(t, 0, 1) + .08 * np.sin(q * np.pi) + .14 * ((t > .1) & (t < .24)) - .12 * (Y > y1), R, CUT, line=None)
    for s_, R in ((0, A), (1, B)): shade(e, m & (np.abs(Y - y1 + .6) < .6) & (k % 2 == s_), R, 2)
    rim(e, m, AL); e.c[m & (q < 1 / w) & (k > 0) & (Y > y1)] = rgb(AL); return m
def tubes(e, L, R=APP, line='38081c', w=1.4): [arm(e, P, w, w, R, line, l) for P, l in L]; M = e.a.copy(); return M
def trishaw(at=0):  # three wheels, a soft seat for two under a striped roof, brass wherever somebody had time to polish
    e = Easel(154, 138); f = 130; X, Y = e.grid(); R, L_ = APP, '38081c'
    wheel(e, 26, f - 21, 19, 9, R=IRON, line=IL, fat=1.6, a0=.1); before = e.a.copy()
    F = Easel(154, 138); tubes(F, (([(26, f - 21), (33, f - 40), (38, f - 54)], .04), ([(37, f - 46), (48, f - 36), (59, f - 20)], .0), ([(38, f - 50), (52, f - 48), (66, f - 47)], .06), ([(59, f - 20), (63, f - 36), (67, f - 54)], -.02), ([(59, f - 20), (74, f - 20), (84, f - 20)], -.06))); M = F.a.copy(); e.c[M] = F.c[M]; e.a |= M; rim(e, M, L_)
    q = np.hypot(X - 26, Y - f + 21); m = (q > 20.6) & (q < 23.6) & (Y < f - 24) & (X < 46 + 0 * Y); e.paint(m, .58 - .012 * (X - 26) + .10 * (q > 22.4), R, CUT, line=None); rim(e, m, L_)
    arm(e, [(38, f - 54), (37, f - 60), (29, f - 62), (25, f - 58)], 1.2, 1.2, IRON, IL, .1); M = (Y < f - 54) & (X < 42) & (X > 20) & e.a; rim(e, M & (Y < f - 55), IL); z = ((X - 24) / 3.6) ** 2 + ((Y - f + 57) / 1.9) ** 2 < 1; e.paint(z, .5 - .1 * (Y - f + 57), WOODB, CUT, line=None); rim(e, z, WBL); z = np.hypot(X - 42, Y - f + 57) < 3.2; e.paint(z, .66 - .09 * (X - 42) - .09 * (Y - f + 57), GILD, CUT, line=None); rim(e, z, GIDL)
    z = (((X - 67) / 8.4) ** 2 + ((Y - f + 56) / 2.9) ** 2 < 1) | ((np.abs(X - 71) < 3.8) & (np.abs(Y - f + 57.6) < 2.4)); e.paint(z, .56 - .03 * (X - 66) - .09 * (Y - f + 57), WOODB, CUT, line=None); rim(e, z, WBL)
    z = np.hypot(X - 59, Y - f + 20) < 5.2; e.paint(z, .6 - .05 * (X - 59) - .05 * (Y - f + 20), GILD, CUT, line=None); rim(e, z, GIDL); e.dots([(58, f - 21), (59, f - 21), (58, f - 20), (59, f - 20)], GILD[1]); arm(e, [(59, f - 20), (54, f - 12)], 1., 1., IRON, IL, .1); z = (np.abs(X - 53) < 4) & (np.abs(Y - f + 11) < 1.5); e.paint(z, .5, WOODB, CUT, line=None); rim(e, z, WBL)
    x0, x1 = 84, 144; w_ = (X > x0 + 2) & (X < x1 - 2) & (Y > f - 88) & (Y < f - 44); e.paint(w_, .44 - .2 * (X - 112) / 34 - .1 * (Y < f - 78), ROSEC, CUT, line=None); rim(e, w_, RCL)
    p_ = (X - x0) / 11.6 + (Y - f + 88) / 10.6; q_ = (X - x0) / 11.6 - (Y - f + 88) / 10.6; a_, b_ = p_ % 1, q_ % 1; sm = (np.minimum(a_, 1 - a_) < .07) | (np.minimum(b_, 1 - b_) < .07); e.paint(w_, .53 - .14 * (X - 112) / 34 - .16 * (a_ - .5) - .12 * ((b_ - .5) * -1 + 0) * -1 - .15 * sm - .2 * (Y < f - 80), ROSEC, CUT, line=None); rim(e, w_, RCL)
    for j in range(0, 9):
        for i in range(0, 12): a, b = x0 + 11.6 * i / 2, f - 88 + 10.6 * j / 2; (i + j) % 2 == 0 and x0 + 4 < a < x1 - 4 and f - 82 < b < f - 54 and e.dots([(a - .5, b - .5)], GILD[4])
    z = (X > x0 + 3) & (X < x1 - 3) & (Y > f - 52) & (Y < f - 41); e.paint(z, .74 - .18 * (X - 112) / 34 - .05 * (Y - f + 47), ROSEC, CUT, line=None); rim(e, z, RCL); [e.dots([(a, y) for y in range(f - 50, f - 42)], ROSEC[1]) for a in (113,)]
    m = (X > x0 - 4 + .10 * (Y - f + 42)) & (X < x1 + 3 - .22 * np.clip(Y - f + 30, 0, 99)) & (Y > f - 43) & (Y < f - 17); e.paint(m, .46 - .13 * (X - 112) / 34 - .07 * (Y - f + 30) / 12 + .12 * (np.abs(Y - f + 38.5) < .6), R, CUT, line=None); rim(e, m, L_); z = m & (np.abs(Y - f + 20) < 1.6); e.paint(z, .62 - .2 * (X - 112) / 34, GILD, CUT, line=None)
    for a, C in ((93, TEAL), (107, CREAMG), (121, TEAL), (135, CREAMG)): q = np.abs(X - a) / 5.2 + np.abs(Y - f + 31) / 5.8; k = q < 1; e.paint(k & m, .66 - .05 * (X - a) - .05 * (Y - f + 31), C, CUT, line=None); e.c[(q > .84) & k & m] = rgb(GILD[3 if a < 120 else 2]); e.dots([(a - .5, f - 31.5)], GILD[1])
    z = (X > x0 - 6) & (X < x1 + 6) & (np.abs(Y - f + 43.5) < 2.5); e.paint(z, .68 - .2 * (X - 112) / 34 - .14 * (Y - f + 43.5), GILD, CUT, line=None); rim(e, z, GIDL)
    for a, l in ((x0 + 1, .04), (x1 - 1, -.1)): z = (np.abs(X - a) < 1.8) & (Y > f - 92) & (Y < f - 45); e.paint(z, .64 + l - .14 * (X - a) + .1 * np.sin(Y * .6), GILD, CUT, line=None); rim(e, z, GIDL)
    H = hood(e, x0 - 7, x1 + 7, f - 118, f - 93, TEAL, TL, 9); under(e, H | (e.grid()[1] < f - 93), 7, ROSEC)
    for i in range(1, 9): a = x0 - 7 + 74 * i / 9; e.dots([(a, f - 90), (a, f - 89)], GILD[3]); e.dots([(a, f - 88)], GILD[1])
    z = np.hypot(X - 114, Y - f + 120.5) < 3.2; e.paint(z, .66 - .1 * (X - 114) - .1 * (Y - f + 120), GILD, CUT, line=None); rim(e, z, GIDL)
    for a, b, r_, C, CL_ in ((88, f - 57, 3.4, ROSE, RSL), (86, f - 65, 3., WHITE, WL), (88, f - 73, 3.2, GOLD, MRL), (86, f - 80, 2.8, ROSE, RSL)): [lf(e, a, b + 1, 5.4, 1.7, an, .02, LEAF, LL, None, .2, .6, .7, 0) for an in (150, 30, 90)]; face(e, a, b, r_, r_ * .92, 5, C, CL_, b * 7, None, l=.02, sep=2); e.dots([(a, b)], GOLD[4] if C is not GOLD else MAR[1])
    wheel_on(e, 116, f - 17, 15.4, 8, R=IRON, line=IL, fat=1.6, a0=.3); q = np.hypot(X - 116, Y - f + 17); m = (q > 17.) & (q < 20.) & (Y < f - 20); e.paint(m, .60 - .012 * (X - 116), GILD, CUT, line=None); rim(e, m, GIDL)
    return e
def tidepole_3(): return tidepole(3)
def tidepole(at=0):  # red and white, a number at every hand's width, weed and shells up to where the sea comes
    e = Easel(40, 112); f = 104; c = 20; X, Y = e.grid(); m = (np.abs(X - c) < 4.6) & (Y > f - 88) & (Y < f); k = np.floor((f - Y) / 9); s_ = (k % 2 == 0)
    for R, z in ((APP, m & s_), (CANV, m & ~s_)): e.paint(z, (.60 if R is APP else .80) - .06 * (X - c) - .06 * (X > c + 2.6) + .10 * (val(e.w, e.h, 3, 5) - .5), R, CUT, line=None)
    rim(e, m, WBL); [e.dots([(c - 4 + i, f - 9 * j - .5) for i in range(3 if j % 2 else 5)], '2c1424') for j in range(2, 10)]
    z = np.hypot((X - c) / 5.8, (Y - f + 91) / 4.4) < 1; e.paint(z, .68 - .05 * (X - c) - .07 * (Y - f + 91), GILD, CUT, line=None); rim(e, z, GIDL); z = (np.abs(X - c) < 6.4) & (np.abs(Y - f + 86.6) < 1.5); e.paint(z, .6 - .05 * (X - c), IRON, CUT, line=None); rim(e, z, IL)
    z = (np.abs(X - c - 1) < 10) & (np.abs(Y - f + 65 - .06 * (X - c)) < 7); e.paint(z, .74 - .02 * (X - c) - .03 * (Y - f + 65) - .16 * (np.abs(Y - f + 65) < .6), PINE, CUT, line=None); rim(e, z, PNL); stamp(e, c + 1, f - 65, ['..aa...', '.aaaa..', '...a..a', 'a.....a', 'aa.a.aa', '.aaaaa.'], {'a': '2c5c8c'}); nail(e, c - 7, f - 70); nail(e, c + 9, f - 60)
    drip(e, m & (Y > f - 30), f, 24)
    for x, y, r_ in ((c - 3, f - 14, 2.1), (c + 3, f - 9, 2.3), (c - 1, f - 5, 2.), (c + 3, f - 20, 1.7)): q = np.hypot(X - x, Y - y) < r_; e.paint(q, .7 - .12 * (X - x) - .12 * (Y - y), CREAMG, CUT, line=None); rim(e, q, GL); e.dots([(x, y)], GL)
    tuft_(e, [(c - 5, f - 20, 12, 2., 112, .08), (c - 2, f - 22, 10, 1.8, 92, .02), (c + 5, f - 19, 13, 2., 66, -.04), (c + 2, f - 22, 9, 1.8, 84, .0)], MOSS, ML, .6, .5)
    if at == 3: white(e, [(c - 6, c + 6, f - 94, 3.2), (c - 9, c + 12, f - 72, 2.6)])
    return e
def bunt():  # fourteen little flags of leftover cloth, no two folded alike. The string has the same bend left and right, because the game cuts it to length in the middle
    e = Easel(354, 38); X, Y = e.grid(); sy = lambda x: 1.5 + 17.6 * (1 - (2 * x / 354 - 1) ** 2); K = ((TEAL, TL), (ROSE, RSL), (GOLD, MRL), (APP, '38081c'), (CANV, CVL), (NAVY, NVL), (ROSE, RSL), (GOLD, MRL), (APP, '38081c'), (MINT, MTL), (TEAL, TL), (CANV, CVL), (NAVY, NVL), (APP, '38081c'))
    for i, (R, L_) in enumerate(K):
        x = 14.5 + 25 * i; y = sy(x) + 1; t = (Y - y) / 14; v = X - x - .6 * np.sin(t * 3 + i * 2); swallow = i % 3 == 1; w = 7.2 * (1 - t) if not swallow else 6.2 - 1. * t; m = (t > 0) & (t < 1) & (np.abs(v) < w)
        if swallow: m &= ~((t > .58) & (np.abs(v) < (t - .58) * 13))
        e.paint(m, .60 - .030 * v * 1.4 - .16 * t + .10 * np.sin(v * .7 + i * 1.7) - .16 * (t < .16), R, CUT, line=None)
        if i % 4 == 0: z = m & (np.hypot(v, Y - y - 5) < 2.1)
        elif i % 4 == 2: z = m & (np.abs(t - .45) < .11)
        else: z = m & False
        e.paint(z, .9 - .2 * (R is CANV or R is GOLD) * 3, CANV if R not in (CANV, GOLD) else APP, CUT, line=None); rim(e, m, L_)
    for x in range(354): y = sy(x + .5); e.dots([(x, y - 1)], ROPE[4 if x % 4 else 3]); e.dots([(x, y)], ROPE[2 if x % 4 else 1]); 
    for i in range(14): e.dots([(14 + 25 * i - 5, sy(9.5 + 25 * i) + 1), (14 + 25 * i + 5, sy(19.5 + 25 * i) + 1)], 'f8ecd0')
    return e
def boat_3(): return boat(3)
def boat(at=0):  # the boat that takes you across: red strakes, a white wheelhouse, the sail rolled up on its boom, tyres against the quay, and always something to deliver
    e = Easel(286, 222); c = 142; X, Y = e.grid(); yf, yb = hull(e, c, 148, APP, '38081c', L=134, seed=3, z=1.5, rows=5.4, worn=0); hullm = e.a.copy(); u = (X - c) / 134; a = np.abs(u); low = hullm & (Y > 190 - 9 * np.clip(u, 0, 1) ** 3); e.paint(low, .50 - .2 * u - .03 * (Y - 192), TEAL, CUT, line=None); z = hullm & (np.abs(Y - 190 + 9 * np.clip(u, 0, 1) ** 3) < 1.3); e.paint(z, .84 - .2 * u, CANV, CUT, line=None); e.c[ring(hullm) & (Y > 184) & low] = rgb(TL)
    keep, km = e.c.copy(), hullm & (Y > yf - 3.9); line = e.a & ~hullm
    def thing(m, L, R, l_, cu=CUT): e.paint(m, L, R, cu, line=None); rim(e, m, l_)
    mx = c + 26; m = (np.abs(X - mx) < 3.1 - .008 * (150 - Y)) & (Y > 16) & (Y < 156); thing(m, .58 - .09 * (X - mx) + .06 * np.sin(Y * .35), OAK, OL)
    for P in ([(mx, 22), (c + 78, 84), (c + 128, 130)], [(mx, 22), (c - 40, 62), (c - 122, 140)]): C = curve([P[0], ((P[0][0] + P[2][0]) / 2, (P[0][1] + P[2][1]) / 2 + 3), P[2]], 260); e.dots(C, ROPE[2]); e.dots([(x, y + 1) for x, y in C], ROPE[0])
    t = (X - mx) / 84; bm = 92 - 12 * t; m = (t > -.06) & (t < 1) & (np.abs(Y - bm) < 1.8); thing(m, .6 - .12 * (Y - bm), OAK, OL); sw = (6.4 * np.clip(np.sin(np.clip(t, 0, 1) * np.pi) * 1.5, 0, 1) + 1.2 + .8 * np.sin(X * .9)); m = (t > .03) & (t < .96) & (Y > bm - 2 - sw) & (Y < bm + 1.5); thing(m, .78 - .2 * t - .030 * (Y - bm + 5) * 1.6 + .10 * np.sin(X * .42 + Y * .7), CANV, CVL)
    for k in np.arange(.14, .95, .13): z = m & (np.abs(t - k - .004 * (Y - bm)) < .012); e.paint(z, .5, ROPE, CUT, line=None); e.dots([(mx + 84 * k, 92 - 12 * k + 3), (mx + 84 * k, 92 - 12 * k + 4)], ROPE[2])
    pn = (X > mx + 3) & (X < mx + 33) & (np.abs(Y - 27 - 1.8 * np.sin((X - mx) * .2)) < 9.4 * (1 - (X - mx - 3) / 31)); thing(pn, .62 - .012 * (X - mx - 14) + .14 * np.sin((X - mx) * .2 + 1), GOLD, MRL); star(e, mx + 11, 27.6, 4, APP, GOLD[1]) if 0 else None; z = np.hypot(X - mx, Y - 15) < 3.6; thing(z, .66 - .09 * (X - mx) - .09 * (Y - 15), GILD, GIDL)
    x0, x1, yw, yd = c - 88, c - 8, 84, 158
    fn = (np.abs(X - c + 66) < 7) & (Y > 26) & (Y < 76); thing(fn, .56 - .05 * (X - c + 66), APP, '38081c'); z = fn & (np.abs(Y - 36) < 4.4); e.paint(z, .86 - .05 * (X - c + 66), CANV, CUT, line=None); z = (np.abs(X - c + 66) < 8.6) & (np.abs(Y - 27) < 2.6); thing(z, .5 - .05 * (X - c + 66), IRON, IL)
    boards(e, x0, yw, x1, yd, 9, CANV, CVL, seed=4, l=.02); z = (X > x0) & (X < x1) & (Y > yd - 24) & (Y < yd); 
    for k in range(9): pass
    shade(e, (X > x0) & (X < x1) & (Y > yw) & (Y < yw + 7), CANV, 2); shade(e, (X > x1 - 7) & (X < x1) & (Y > yw + 7) & (Y < yd), CANV, 1)
    r0 = (Y > 62 + .0040 * (X - c + 48) ** 2) & (Y < 80 + .0016 * (X - c + 48) ** 2) & (np.abs(X - c + 48) < 47 + .16 * (Y - 62)); v = (Y - 62) / 20; thing(r0, .58 - .18 * (X - c + 48) / 48 - .16 * v + .12 * (v < .3) - .14 * (((X - c + 48 + 60) % 13) < 1), NAVY, NVL); z = (np.abs(X - c + 48) < 51) & (np.abs(Y - 82.5 - .0016 * (X - c + 48) ** 2) < 2.3); thing(z, .82 - .2 * (X - c + 48) / 48 - .1 * (Y - 82), CANV, CVL)
    wx, wy = c - 66, 111; z = (np.abs(X - wx) < 13.5) & (np.abs(Y - wy) < 13); thing(z, .62 - .02 * (X - wx), OAK, OL); g_ = (np.abs(X - wx) < 10.6) & (np.abs(Y - wy) < 10); gl = .46 + .18 * (((X - wx) + (Y - wy)) % 15 < 4.6) - .016 * (Y - wy); e.paint(g_, gl, POOL, CUT, line=None); e.c[g_ & ((np.abs(X - wx) < .9) | (np.abs(Y - wy) < .9))] = rgb(OAK[2]); e.c[ring(g_)] = rgb(OL); z = (np.abs(X - wx) < 15.6) & (np.abs(Y - wy - 14.6) < 1.9); thing(z, .7 - .02 * (X - wx), OAK, OL)
    for a_, C, CL_ in ((-10, ROSE, RSL), (-3, GOLD, MRL), (4, WHITE, WL), (10.5, ROSE, RSL)): [lf(e, wx + a_, wy + 12, 5, 1.5, an, .03, LEAF, LL, None, .2, .6, .7, 0) for an in (-150, -30)]; orb(e, wx + a_, wy + 10, 2.4, HIP, '440818', -.1, hi=1, back=0) if at == 3 else face(e, wx + a_, wy + 9.4, 3., 2.8, 5, C, CL_, a_ * 9, None, l=.02, sep=2)
    dx = c - 24; z = (np.abs(X - dx) < 11.6) & (Y > 95) & (Y < yd); thing(z, .56 - .016 * (X - dx), TEAL, TL); [shade(e, z & (np.abs(X - dx - k) < .6), TEAL, 1) for k in (-5.6, 0, 5.6)]; q = np.hypot(X - dx, Y - 109) < 6.6; thing(q, .7 - .05 * (X - dx), GILD, GIDL); q = np.hypot(X - dx, Y - 109) < 4.5; e.paint(q, .5 + .2 * ((X - dx + Y - 109) < -2), POOL, CUT, line=None); e.c[ring(q)] = rgb(GIDL); e.dots([(dx + 8, 130), (dx + 9, 130), (dx + 8, 131)], GILD[4]); e.dots([(dx + 9, 131), (dx + 8, 132)], GILD[1])
    q = np.hypot(X - c + 57, Y - 143); z = (q < 9.6) & (q > 4.2); k = np.floor((np.arctan2(Y - 143, X - c + 57) + np.pi + .39) / (np.pi / 2) + .25); own = ((np.arctan2(Y - 143, X - c + 57) + np.pi + .39) / (np.pi / 2)) % 1; thing(z, .74 - .022 * (X - c + 57) - .022 * (Y - 143) - .10 * (q < 5.4), CANV, CVL); z2 = z & (own < .5); e.paint(z2, .46 - .022 * (X - c + 57) - .022 * (Y - 143) - .10 * (q < 5.4), APP, CUT, line=None); rim(e, z, CVL)
    lx, ly = x1 + 3, 92; z = (np.abs(X - lx) < 3.6) & (np.abs(Y - ly) < 5); thing(z, .84 - .05 * np.hypot(X - lx, Y - ly), GOLD, MRL); z = (np.abs(X - lx) < 4.6) & (np.abs(Y - ly + 6) < 1.6); thing(z, .5 - .06 * (X - lx), IRON, IL)
    barrel(e, c + 48, 160, 33, 12, seed=2); crate(e, c + 64, 140, c + 94, 158, seed=5); heap(e, [(c + 70, 139, 'o'), (c + 78, 138, 'r'), (c + 87, 139, 'o'), (c + 74, 134, 'r'), (c + 82, 133.6, 'o')]) if 0 else [orb(e, a_, b_, 4.6, R, L_, l) for a_, b_, R, L_, l in ((c + 70, 138, APP, '38081c', .0), (c + 79, 137, GOLD, MRL, .0), (c + 88, 138, APP, '38081c', -.06), (c + 74.5, 132.6, GOLD, MRL, .03), (c + 83.5, 132.6, MINT, MTL, .0))]
    coil(e, c + 9, 161, 6.6); coil(e, c + 10, 157.4, 5.6); e.c[km] = keep[km]; e.a |= km; e.c[line & (Y > yf - 2)] = keep[line & (Y > yf - 2)]; gun = (np.abs(u) < 1.0) & (np.abs(Y - yf) < 2.8); e.paint(gun, .76 - .22 * u - .22 * (Y > yf + .7), CANV, CUT, line=None); rim(e, gun, CVL)
    for x in (c - 104, c - 46, c + 20, c + 80):
        i_ = int(np.clip(x, 0, e.w - 1)); y0 = yf[0, i_]; [e.dots([(x - 1, y), (x, y)], ROPE[4 if y % 3 < 1 else 2]) or e.dots([(x + 1, y)], ROPE[0]) for y in np.arange(y0 - 2, y0 + 8)]; q = np.hypot((X - x) / 8.6, (Y - y0 - 16) / 9.6); z = q < 1; thing(z, .42 - .03 * (X - x) - .03 * (Y - y0 - 16) + .10 * ((np.arctan2(Y - y0 - 16, X - x) * 4) % 2 < .8) * (q > .72), IRON, IL); z = q < .42; e.paint(z, .10, IRON, CUT, line=None); e.c[ring(z) & (Y > y0 + 16)] = rgb(IRON[3])
    ex, ey = c + 112, 156; stamp(e, ex, ey - 6, ['..aaaaaa...', '.awwwwwwaa.', 'awwwbbwwwwa', 'awwbBBbwwwa', '.awwbbwwwa.', '..aaaaaaa..'], {'a': '38081c', 'w': 'fff6e0', 'b': '28548c', 'B': '0c1c40'})
    if at == 3: blanket(e, r0, 60, 82, .60, 3); white(e, [(c - 74, c - 57, 25, 3.4), (mx + 10, mx + 32, 83.5, 3), (mx + 32, mx + 54, 79, 3), (mx + 54, mx + 74, 75.5, 2.8), (c + 38, c + 59, 128, 3), (c - 128, c - 92, 140, 3), (c + 96, c + 128, 137, 3)])
    return e
# what shines at night: only the lit parts on a canvas of the same size, and where light falls from (dots from the anchor, size)
GLOW = ['a84c18', 'e08828', 'fcbc48', 'ffe484', 'fff8c8', 'ffffe8', 'ffffff']
def boat_night():
    e = Easel(286, 222); c = 142; X, Y = e.grid(); wx, wy = c - 66, 111; g_ = (np.abs(X - wx) < 9.6) & (Y > wy - 9.6) & (Y < wy + 6) & ~((np.abs(X - wx) < .9) | (np.abs(Y - wy) < .9)); e.paint(g_, .66 - .03 * np.abs(X - wx) - .022 * np.abs(Y - wy + 2), GLOW, CUT, line=None); q = np.hypot(X - c + 24, Y - 109) < 3.6; e.paint(q, .64 - .05 * np.hypot(X - c + 24, Y - 109), GLOW, CUT, line=None)
    lx, ly = c - 5, 92; z = (np.abs(X - lx) < 2.8) & (np.abs(Y - ly - .6) < 3.8); e.paint(z, .9 - .07 * np.hypot(X - lx, Y - ly), GLOW, CUT, line=None); return e
NIGHT = {'boat': (boat_night, [[137 - 121, 96 - 180, 0, 78], [76 - 121, 114 - 180, 0, 40]]), 'boat_3': (boat_night, [[137 - 121, 96 - 180, 0, 78], [76 - 121, 114 - 180, 0, 40]])}
ALL = (statue, statue_3, trishaw, tidepole, tidepole_3, bunt, boat, boat_3)
