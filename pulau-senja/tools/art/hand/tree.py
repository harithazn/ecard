# Trees. A crown is pads of leaves, one above the other like clouds: the pad behind is darker, under every pad lies its shade, and in a pad the leaves lie like tiles, the upper one over the lower one
from market import *
from shrub import GLOSS, AMBER, twigs, lip, ICE
from stone import moss
RAINT = ['0c2c38', '14483e', '1e6c42', '389148', '68b84c', 'a6da58', 'e2f48c']; RTL = '061a24'
YOUNG = ['164434', '24683c', '3e9444', '6cbc4c', 'a4dc5c', 'd4f480', 'f8ffc0']
GOLDT = ['4c1c20', '802c1c', 'b8501c', 'e0862a', 'f4b43c', 'fcdc68', 'fff8b4']; GTL = '240c14'
RUSTT = ['441424', '74201c', 'a83c18', 'd8641c', 'f09030', 'fcc058', 'ffeca0']; OLIVE = ['26301c', '40481c', '68701e', '98962a', 'c8bc40', 'e8dc6c', 'fcf8b8']
_leaf = {}
def leaf_(a, ln, wd):  # one leaf as dots: (x, y, tone). tone: +1 its lit edge, -1 its lower edge, 0 between
    k = (round(a / 20) * 20 % 360, ln, wd)
    if k not in _leaf:
        r = np.radians(k[0]); c, s = np.cos(r), np.sin(r); n = int(ln) + 2; Y, X = np.mgrid[-n:n + 1, -n:n + 1]; u = (X * c + Y * s) / ln; v = (-X * s + Y * c); up = -v if c >= 0 else v; w = wd * np.sin(np.pi * np.clip(u, 0, 1) ** .75) ** .7; w = w * (1 - .55 * ((u * 3.4 + .1) % 1 < .32) * (u > .2) * (u < .9)) if wd > 3.4 else w;  # a large leaf is cut like a hand
        m = (u >= 0) & (u <= 1) & (np.abs(v) <= w + .25); low = m & ~np.roll(m, -1, 0); hi = m & ~np.roll(m, 1, 0) & ~low
        _leaf[k] = [(int(X[i]), int(Y[i]), -1 if low[i] else 1 if hi[i] and u[i] < .8 else 0) for i in zip(*np.nonzero(m))]
    return _leaf[k]
def pad(e, x, y, rx, ry, R, l=0., seed=0, mix=None, ln=7, wd=2.1, step=4.2, shade_=1, ragged=.16, where=None):  # a cloud of leaves. The light: one ball, then every leaf its own
    X, Y = e.grid(); g = np.random.default_rng(seed); n = val(e.w, e.h, 7, seed + 9) - .5; C0 = np.array([rgb(c) for c in R]); C1 = np.array([rgb(c) for c in mix or R]); q = ((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2
    if shade_: sh = (((X - x - 2) / (rx + 2)) ** 2 + ((Y - y - 9) / (ry + 1)) ** 2 < 1 + .5 * n) & e.a & (Y > y - ry * .2); shade(e, sh, R, 1)
    core = q < .74 + .5 * n; e.c[core] = rgb(R[1]); e.a |= core; L = []
    for j in np.arange(-ry - 1, ry + 2, step * .72):
        for i in np.arange(-rx - 1, rx + 2, step):
            a, b = i + (g.random() - .5) * step * 1.1, j + (g.random() - .5) * step * .8; d = (a / rx) ** 2 + (b / ry) ** 2
            if d < 1 + ragged * (g.random() * 2 - 1): L.append((b, a, d))
    for b, a, d in sorted(L, reverse=True):
        u, v = a / rx, b / ry; z = np.sqrt(max(0, 1 - d)); t = .44 + l - .22 * u - .31 * v + .15 * z + .22 * (g.random() - .5) + .34 * n[int(np.clip(y + b, 0, e.h - 1)), int(np.clip(x + a, 0, e.w - 1))]
        ang = np.degrees(np.arctan2(v * 1.1 + .55, u * 1.3 + (g.random() - .5) * .7)); s = ln * (.85 + .3 * g.random())
        C = C1 if g.random() < .5 else C0
        for dx, dy, k in leaf_(ang, round(s), wd):
            X_, Y_ = int(x + a) + dx, int(y + b) + dy
            if 0 <= X_ < e.w and 0 <= Y_ < e.h: e.c[Y_, X_] = C[int(np.clip((t + .11 * k) * 7, 0, 6))]; e.a[Y_, X_] = True
def arm_(e, P, w0, w1, l=0., R=BARK, line=BL, sd=1, to=None):  # a living branch: thick where it begins, bark in long plates along it
    Q = np.array(curve(P, 90)); X, Y = e.grid(); D2 = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D2.argmin(-1); d = D2.min(-1); t = k / 89; w = np.interp(t, *w1) if isinstance(w1, tuple) else w0 + (w1 - w0) * t; m = (d < w) & (True if to is None else to); T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; s = (X - Q[k, 0]) * -T[k, 1] + (Y - Q[k, 1]) * T[k, 0]; s = np.where(T[k, 1] < 0, s, -s)  # s: across, minus is the left side seen upwards
    al = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))][k]; c = s / np.maximum(w, 1); n = val(400, 400, 1, sd); nn = lambda a, b: n[np.clip(b.astype(int), 0, 399), np.clip(a.astype(int), 0, 399)]; col = np.floor((s + 40) / 3.1); row = np.floor((al + nn(col * 3, col * 0) * 20) / 13); gap = ((s + 40) / 3.1 % 1 < .3) & (nn(col * 5 + 9, np.floor(al / 4)) > .25)
    lx = np.abs(T[k, 1]); e.paint(m, .50 + l - .26 * c * lx - .24 * (Y - Q[k, 1]) / np.maximum(w, 1) * (1 - lx) + .20 * (nn(col * 7 + 3, row * 5 + 7) - .5) - .17 * gap * (w > 3), R, CUT, line=None); return m
def puff(e, x, y, r=4.2, R=('8c2458', 'd0447c', 'f47ca0', 'fcb8c4', 'fff0ec')):  # the flower of a rain tree: a brush of fine threads, white at its root, pink at the tips, air between them. No two alike
    g = np.random.default_rng(int(x * 7 + y)); x, y = int(x) + .5, int(y) + .5; t = (g.random() - .5) * 50; r = r * 1.15
    for a in np.linspace(-205, 25, 15) + t:
        q = r * (.72 + .42 * g.random()); c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); far = 2 if c < .3 else 1
        for d in np.arange(1, q, .6): e.dots([(x + c * d, y + s_ * d * .92)], R[4 if d < r * .34 else 3 if d < r * .62 else far])
        if g.random() < .5: e.dots([(x + c * (q + 1), y + s_ * (q + 1) * .92)], R[3])
    c, s_ = np.cos(np.radians(t + 90)), np.sin(np.radians(t + 90)); e.dots([(x + c * d, y + s_ * d) for d in (1, 2)], '1e5c38'); e.dots([(x, y)], R[3])
CROWN = ((96, 104, 40, 25, -.20), (232, 100, 40, 25, -.27), (164, 88, 48, 28, -.16), (130, 132, 40, 22, -.24), (202, 130, 42, 22, -.29),  # behind
         (58, 122, 42, 25, -.05), (276, 120, 40, 24, -.15), (92, 76, 44, 27, .02), (238, 74, 44, 27, -.09), (164, 52, 50, 29, .05), (122, 110, 38, 22, -.03), (210, 106, 40, 23, -.10), (36, 146, 28, 16, .0), (302, 142, 26, 15, -.13), (166, 92, 38, 22, .02), (78, 146, 30, 15, -.02), (254, 146, 30, 15, -.13))
ARMS = (([(160, 226), (146, 196), (132, 160), (114, 120), (100, 84)], 9.5, 3, .0), ([(173, 226), (186, 196), (200, 164), (220, 124), (238, 86)], 9, 3, -.12))  # behind, straight up
LOW = (([(160, 244), (148, 220), (122, 200), (88, 178), (62, 158), (40, 144)], 12.5, 3.2, .05), ([(175, 240), (188, 214), (214, 196), (248, 176), (276, 158), (296, 142)], 11.5, 3, -.12))  # the two that reach out over the square
TRUNK = [(168, 272), (165, 244), (164, 214), (170, 160), (165, 104), (160, 56)]; GIRTH = ((0, .06, .14, .28, .40, .6, 1), (25, 22, 19.5, 17.5, 12, 8, 3))
PUFFS = ((70, 62, 5), (150, 36, 5.4), (118, 96, 5), (226, 62, 5), (44, 122, 4.6), (190, 84, 5), (284, 110, 4.6), (92, 132, 4.4), (256, 92, 4.6), (176, 30, 4.8), (128, 52, 4.6), (92, 84, 5), (206, 42, 4.4), (160, 70, 5), (252, 62, 4.6), (62, 98, 4.8), (28, 142, 4), (70, 144, 4.4), (136, 116, 4.6), (176, 104, 4.4), (222, 98, 4.8), (306, 136, 4), (262, 140, 4.2), (236, 118, 4.4), (108, 66, 4.4), (196, 62, 4.6), (146, 88, 4.4), (272, 74, 4.2), (84, 112, 4.2), (204, 118, 4))
def fallen(e, c, f):  # leaves on the stones, in the earth, on the board of the swing, and five that are still on their way down
    g = np.random.default_rng(8)
    for i in range(64):
        a = g.random() * 2 * np.pi; r = .55 + .5 * g.random(); x, y = c + np.cos(a) * 70 * r, f - 17 + np.sin(a) * 17 * r; C = (GOLDT, RUSTT, OLIVE, GOLDT)[i % 4]; k = 3 + int(g.random() * 2)
        if np.hypot((x - c) / 66, (y - f + 19) / 17) > .45 and e.has(x, y): [e.dots([(x + dx, y + dy)], C[k + t]) for dx, dy, t in leaf_(g.random() * 360, 4, 1.6)]
BOUGH = (([(100, 88), (86, 62), (66, 48), (44, 44)], 4.6, 1.8), ([(104, 94), (108, 66), (122, 44), (126, 30)], 4.6, 1.6), ([(162, 62), (152, 42), (150, 30)], 4, 1.6), ([(162, 66), (176, 44), (184, 30)], 4, 1.5), ([(236, 90), (222, 62), (216, 46), (212, 30)], 4.4, 1.6), ([(238, 88), (258, 66), (280, 52), (292, 50)], 4.4, 1.6), ([(168, 142), (148, 120), (142, 98), (134, 76)], 5, 1.6), ([(168, 126), (188, 106), (194, 84), (204, 66)], 4.8, 1.6),
    ([(92, 180), (78, 150), (72, 120), (60, 92)], 5.4, 1.8), ([(66, 162), (40, 158), (22, 166)], 3.6, 1.4), ([(44, 146), (32, 122), (26, 100)], 3.6, 1.4), ([(114, 120), (96, 116), (84, 104)], 3.4, 1.4), ([(246, 178), (258, 146), (264, 118), (276, 90)], 5.2, 1.8), ([(272, 162), (296, 160), (314, 168)], 3.6, 1.4), ([(292, 146), (306, 122), (310, 102)], 3.6, 1.4), ([(222, 122), (240, 124), (252, 112)], 3.4, 1.4), ([(190, 204), (196, 176), (210, 156)], 4, 1.4), ([(140, 210), (136, 184), (122, 166)], 4, 1.4))
def winter_(e, c, f):  # bare: now one sees how it is built. Every bough forks into twigs; drawn before the arms, so that it grows out of them
    g = np.random.default_rng(31); M = np.zeros_like(e.a)
    def go(x, y, a, ln, w, d):
        nonlocal M
        P = [(x, y)]; b = a
        for _ in range(3): b += (g.random() - .5) * 30; P.append((P[-1][0] + np.cos(np.radians(b)) * ln / 3, P[-1][1] + np.sin(np.radians(b)) * ln / 3))
        P = [q for q in P if 7 < q[0] < e.w - 8 and q[1] > 9]
        if len(P) < 2: return
        M |= stick(e, P, w, -.06 - .08 * (x > c), R=BARK, ends=(0, 0))
        if d and len(P) == 4: [go(*P[j], b + s_ * (20 + 18 * g.random()), ln * (.60 + .16 * g.random()), max(w * .7, .7), d - 1) for j, s_ in ((3, 1), (3, -1), (2, 1 if g.random() < .5 else -1))]
    for P, a, b in BOUGH:
        Q = curve(P, 30)
        for i, s_ in ((11, 1), (17, -1), (23, 1), (29, .01)): (x0, y0), (x1, y1) = Q[i - 3], Q[i]; go(x1, y1, np.degrees(np.arctan2(y1 - y0, x1 - x0)) + s_ * (34 + 14 * g.random()), 15 + 6 * g.random(), 1.5, 1)
    for P, a, b in BOUGH: M |= arm_(e, P, a, b, .02 - .10 * (P[0][0] > c), sd=int(P[-1][0]))
    return M
def snowed(e, M, n, thick):  # snow on every arm that is flat enough to hold it
    k = val(e.w, e.h, 3.4, 51); up = M & ~np.roll(M, 1, 0); flat = up & (np.roll(up, 2, 1) | np.roll(up, -2, 1) | np.roll(np.roll(up, 2, 1), 1, 0) | np.roll(np.roll(up, 2, 1), -1, 0) | np.roll(np.roll(up, -2, 1), 1, 0) | np.roll(np.roll(up, -2, 1), -1, 0)) & (k > .30)
    for r, q in np.argwhere(flat):
        h = 0
        while h < 14 and r + h < e.h and M[r + h, q]: h += 1
        t = (1 if h < 4 else 2 if h < 9 else 4) + (k[r, q] > .62); e.dots([(q, r - j) for j in range(1, t)], ICE[6]); e.dots([(q, r)], ICE[5] if h > 2 else ICE[4]); e.dots([(q, r + 1)], ICE[3]) if h > 5 else 0
def bench_(e, c, f, at):  # the ring of stones round its foot: wide enough to sit on
    X, Y = e.grid(); rx, ry, yc = 66, 17, f - 19; stonering(e, c, yc, rx, ry, 15, rows=2, seed=21); O = np.hypot((X - c) / (rx + 2.5), (Y - yc) / (ry + 1.5)) < 1; I = np.hypot((X - c) / (rx - 9), (Y - yc + .6) / (ry - 5)) < 1; a = np.arctan2((Y - yc) / ry, (X - c) / rx); k = (a + np.pi) / (2 * np.pi) * 23; own = np.random.default_rng(5).random(30)[np.clip(k.astype(int), 0, 29)]
    e.paint(O, .72 - .14 * (X - c) / rx + .20 * (own - .5) + .08 * (val(e.w, e.h, 2, 6) - .5), GREY, CUT, line=None); e.c[O & (k % 1 < .06)] = rgb(GREY[1]); rim(e, O, GL); n = val(e.w, e.h, 2.4, 31); e.paint(I, .30 + .30 * (n - .5) + .16 * (Y - yc) / ry - .06 * (X - c) / rx, SOILT if at != 3 else ICE, CUT, line=None); e.c[ring(I)] = rgb(GL)
    if at == 3:  # cushions of snow on the stones, thin where somebody sat
        b = a * 9 + np.pi * 9; h = 4.6 * np.clip(.5 + .7 * np.sin(b * .31 + 1) + .5 * np.sin(b * .83), 0, 1.25); R_ = np.hypot((X - c) / (rx - 3.2), (Y - yc + h * .5) / (ry - 1.7)); sn = (np.abs(R_ - 1) * 30 < h * (1 + .5 * np.abs(np.sin(a))) * 1.1) & (h > .9); e.paint(sn, .84 - .16 * (X - c) / rx - .05 * (Y - yc) / ry + .1 * (n - .5), ICE, CUT, line=None); lip(e, sn)
    return I
SOILT = ['2c1820', '482830', '6c4034', '8c5838', 'ac7848', 'cc9c64', 'e8c890']
def owl(e, x, y):  # who lives in the hole: one only sees it when the leaves are gone
    for j, r in enumerate((".b...b.", "bbb.bbb", "bYYbYYb", "bYkbkYb", "bbbobbb", "blblblb", "bllbllb", ".blblb.")): e.dots([(x - 3 + i, y - 3 + j) for i, q in enumerate(r) if q == 'b'], '9c6440'); [e.dots([(x - 3 + i, y - 3 + j)], {'Y': 'fcdc58', 'k': '1c0e18', 'o': 'f09030', 'l': 'e4c08c'}[q]) for i, q in enumerate(r) if q in 'Ykol']
def swing(e, x, f, arm):  # two ropes round the arm, a board with a dent in the middle
    for a in (-9, 9):
        c = np.nonzero(arm[:, int(x + a)])[0]; y0, y1 = c.min(), c.max()
        for i, k in enumerate(np.arange(y0, f, 1.)): e.dots([(x + a, k), (x + a + 1, k)], DRYR[1 if i % 4 == 3 else 3]); e.dots([(x + a, k)], DRYR[4 if i % 4 < 2 else 2])
        e.dots([(x + a + j, y0 + k) for k in (2, 5) for j in (-1, 0, 1, 2)], DRYR[3]); e.dots([(x + a + j, y0 + k) for k in (3, 6) for j in (-1, 0, 1, 2)], DRYR[1]); e.dots([(x + a, f + 4), (x + a + 1, f + 4), (x + a, f + 5)], DRYR[2])
    X, Y = e.grid(); m = (np.abs(X - x - .5) < 14) & (np.abs(Y - f - 1.5 - .006 * (100 - (X - x) ** 2)) < 2.2); e.paint(m, .74 - .012 * (X - x) - .24 * (Y > f + 2), BARK, CUT, line=None); rim(e, m, BL); e.dots([(x - 9, f), (x + 9, f)], DRYR[1]); return m
MOSSY = ['14342c', '204c30', '3c6c34', '60903c', '88b44c', 'b8d868', 'e0f098']
def root_(e, P, w, l=0., R=BARK):  # a root without a line of its own: it grows out of the trunk
    Q = np.array(curve(P, 60)); X, Y = e.grid(); D2 = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D2.argmin(-1); d = D2.min(-1); t = k / 59; m = d < w * (1 - .8 * t) + .5; n = val(e.w, e.h, 2.4, int(P[2][0])); q = (Y - Q[k, 1]) / w; e.paint(m, .48 + l - .30 * q - .10 * (X - Q[k, 0]) / w + .22 * (n - .5) - .16 * (q > .55) - .14 * ((d / np.maximum(w * (1 - .8 * t), 1) * 2.4 + .3 * n) % 1 < .22), R, CUT, line=None); return m
DRYR = ['3c2420', '6c4830', 'a47c48', 'd0ac6c', 'f0d8a0', 'fff4d0', 'ffffff']
def raintree(at=1):  # the old one in the middle of the village: wider than it is high, arms as thick as a man, pink brushes, a ring of stones to sit on and a swing that somebody hung up for Finn
    e = Easel(334, 309); f = 292; c = 167; X, Y = e.grid(); R, line = {0: (YOUNG, '0a2420'), 1: (RAINT, RTL), 2: (GOLDT, GTL)}.get(at, (RAINT, RTL)); I = bench_(e, c, f, at); B = winter_(e, c, f) if at == 3 else np.zeros_like(I)
    for P, a, b, l in ARMS: B |= arm_(e, P, a, b, l, sd=int(P[-1][0]))
    B |= arm_(e, TRUNK, 21, GIRTH, .02, sd=3, to=Y < 270)
    for P, a, b, l in LOW: right = m = arm_(e, P, a, b, l, sd=int(P[-1][0])); B |= m; shade(e, np.roll(m, 4, 0) & ~m & B & (Y > 205), BARK, 1)
    for P, w, l in (([(152, 258), (138, 268), (116, 273)], 9, .07), ([(184, 258), (199, 268), (218, 272)], 9, -.16), ([(160, 260), (153, 273), (140, 281)], 9, .05), ([(175, 260), (184, 274), (197, 281)], 9, -.10), ([(167, 264), (168, 276), (165, 284)], 7, .0)): B |= root_(e, P, w, l)
    e.c[grow1(B) & ~B] = rgb(BL); e.a |= grow1(B); q = ((X - 160 + .15 * (Y - 228)) / 4.6) ** 2 + ((Y - 228) / 7.4) ** 2; e.paint((q < 2.1) & (q >= 1), .64 - .1 * (X - 158) / 5 - .1 * (Y - 228) / 8, BARK, CUT, line=None); e.paint(q < 1, .05 + .14 * (Y - 228) / 7, BARK, CUT, line=None)  # the hole where somebody lives
    n = val(e.w, e.h, 5, 12); k = val(e.w, e.h, 2.2, 13); mo = B & (Y > 238 - 9 * k) & (X < 149 + 22 * n * np.clip((Y - 236) / 14, 0, 1)) & (Y < 262 + 16 * n); e.paint(mo, .50 - .012 * (X - 140) + .5 * (k - .5) - .16 * ~np.roll(mo, 1, 0) * 0 - .22 * ~np.roll(mo, -2, 0), MOSSY, CUT, line=None); at == 3 or [shade(e, B & (Y < 176 - j * 14 + 16 * n + .07 * np.abs(X - c)), BARK, 1) for j in range(2)]
    swing(e, 246, 263, right)
    if at == 3: snowed(e, B, 0, 0); [e.dots([(246 + i, 262 - j) for i in range(-11 + j * 2, 8 - j * 3)], ICE[6 if j else 4]) for j in range(3)]; owl(e, 160, 228); all_round(e, line, R, own_=(BL, GL)); return e
    for i, (x, y, rx, ry, l) in enumerate(CROWN): pad(e, x, y, rx, ry, R if at != 2 else (GOLDT, RUSTT, GOLDT, GOLDT, RUSTT, GOLDT, GOLDT, GOLDT, RUSTT, GOLDT, RUSTT, GOLDT, GOLDT, RUSTT, GOLDT, RUSTT, GOLDT)[i], l - .05 * (at == 0), i + 40, {5: OLIVE, 7: RUSTT, 11: OLIVE, 12: OLIVE, 14: RUSTT, 9: RUSTT}.get(i) if at == 2 else None)
    if at == 2: fallen(e, c, f)
    [puff(e, x, y, r) for x, y, r in PUFFS[:{0: 30, 1: 9}.get(at, 0)]]
    all_round(e, line, R, own_=(BL, GL)); return e
def raintree_0(): return raintree(0)
def raintree_2(): return raintree(2)
def raintree_3(): return raintree(3)
