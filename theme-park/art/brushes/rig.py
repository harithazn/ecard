# Out at sea: the salmon pens, the kelp line, the captain's broken boat, and the old platform with its tower, flame, crane and big tap
from plaza import *
from stone import snow, inside
from bits import strap, nail, boards, TEAL, TL
CARROT = ['5c1c24', '9c3420', 'd8601c', 'f48c2c', 'fcb854', 'ffe09c', 'fffae0']; CRL = '340c1c'; SAILC = ['8c7480', 'b8a29c', 'dcccb8', 'f2e6cc', 'fdf6e4', 'ffffff', 'ffffff']; SLL = '3c2838'; PLANKS = ['3c2024', '643830', '8c5840', 'b07c54', 'd0a472', 'ecc898', 'fceccc']; PKL = '24121c'
def near(e, P):  # for every dot: how far to the soft line P, which point of it is nearest, and the way there
    X, Y = e.grid(); D = np.full((e.h, e.w), 9e9); I = np.zeros((e.h, e.w), int)
    for i, (a, b) in enumerate(P): d = np.hypot(X - a, Y - b); n = d < D; D[n] = d[n]; I[n] = i
    P = np.array(P); return D, I, X - P[I, 0], Y - P[I, 1]
def gull(e, x, y, d=1):  # a gull that waits for somebody to drop something
    t = Easel(e.W, e.H)
    K = ['....www....', '...wwwww...', '...wkwwwoo.', '...wwwwwo..', '..wwwwww...', '.swwwwww...', 'gggwwwww...', 'dggggwws...', '.ddggws....', '...oso.....', '...o.o.....']; K = K if d > 0 else [r[::-1] for r in K]; stamp(t, x, y, K, {'w': 'fbf8f0', 's': 'c8c4cc', 'k': '18141e', 'o': 'f09428', 'g': '8c94a8', 'd': '343a50'}); m = t.a.copy(); rim(e, m, '2a2838'); e.c[m] = t.c[m]; e.a |= m
def pen_3(): return pen(3)
def pen(at=0):  # the salmon pen: a ring of fat floats, a walk of boards on it, posts with two ropes, and the net that goes down where you cannot see
    e = Easel(190, 122); c, cy, rx, ry = 95, 80, 83, 32; X, Y = e.grid(); N = 720; A = np.arange(N) / N * 2 * np.pi; r0 = np.random.default_rng(4); R_ = lambda k, a=A: [(c + (rx - k) * np.cos(q), cy + (ry - k * .62) * np.sin(q)) for q in a]
    P = R_(0); ln = np.concatenate([[0], np.cumsum(np.hypot(*(np.diff(np.array(P + P[:1]), axis=0) * [1, 1.5]).T))]); D, I, dx, dy = near(e, P); ang = A[I]; seg = ln[I] / ln[-1] * 22; k = np.floor(seg).astype(int) % 22; q = seg - np.floor(seg); back = np.sin(ang) < 0
    O = np.hypot((X - c) / (rx - 2), (Y - cy) / (ry - 1)) < 1; B = O & (np.hypot((X - c) / (rx - 17), (Y - cy + 1) / (ry - 11.5)) > 1); IN = np.hypot((X - c) / (rx - 17), (Y - cy + 1) / (ry - 11.5)) < 1
    # the net behind: it hangs from the walk and goes down into the dark water
    top = cy - 1 - (ry - 11.5) * np.sqrt(np.clip(1 - ((X - c) / (rx - 17)) ** 2, 0, 1)); dn = Y - top; z = IN & (dn > 0) & (dn < 15) & ((((X + dn) % 6) < 1) | (((X - dn) % 6) < 1)); e.c[z] = rgb('1c4470'); e.a |= z; z2 = z & (dn < 6); e.c[z2] = rgb('3c6c94')
    def floats(m):
        t = (dy * .9 + dx * .30) / 7.2; w = 7.4 - 1.5 * np.abs(2 * q - 1) ** 5; f = m & (D < w); e.paint(f, .50 - .36 * t - .12 * (X - c) / rx + .03 * (k % 3) - .05 * np.abs(2 * q - 1), SAILC, CUT, line=None); o = f & (k % 2 == 0); e.paint(o, .49 - .34 * t - .12 * (X - c) / rx + .03 * (k % 3) - .05 * np.abs(2 * q - 1), CARROT, CUT, line=None); s = f & ((q < .07) | (q > .95)); e.paint(s, .42 - .3 * t, IRON, CUT, line=None); return f
    def walk(m):
        kb = np.floor(np.arctan2((Y - cy) / ry, (X - c) / rx) / (2 * np.pi) * 62).astype(int) % 62; qb = (np.arctan2((Y - cy) / ry, (X - c) / rx) / (2 * np.pi) * 62) % 1; own = r0.random(62)[kb]; b = B & m; e.paint(b, .58 + .20 * (own - .5) - .12 * (X - c) / rx + .05 * np.sin(np.hypot(X - c, (Y - cy) * 2) * 1.3), PLANKS, CUT, line=None); e.c[b & (qb < .16)] = rgb(PLANKS[0]); n = b & (np.abs(qb - .55) < .1) & (np.abs(np.hypot((X - c) / (rx - 4), (Y - cy) / (ry - 3)) - 1) < .022); e.c[n] = rgb(PLANKS[1])
    def edge(m): g = grow1(m) & ~m & ~e.a; e.c[g] = rgb('1c1830'); e.a |= g
    M = back; f1 = floats(M); walk(Y < cy); f2 = floats(~M); walk(Y >= cy); e.c[f2 & (D < 7.4)] = e.c[f2 & (D < 7.4)]; full = f1 | f2 | B; inner = grow1(IN) & B; e.c[inner] = rgb(PKL); edge(full)
    wet = f2 & (dy > 4.6); e.paint(wet, .30 - .04 * (dy - 4), TEAL, CUT, line=None)
    if at == 3: w = B & (val(e.w, e.h, 9, 5) > .40) | (f1 | f2) & (dy < -3.4 + 1.2 * np.sin(X * .7)); e.paint(w, .78 - .18 * (X - c) / rx - .05 * (dy > -4) + .1 * (val(e.w, e.h, 4, 8) - .5), ICE, CUT, line=None)
    # posts and ropes
    T = [(i + .25) / 14 * 2 * np.pi for i in range(14)]; H = 22; Q = [(c + (rx - 6) * np.cos(t), cy + (ry - 4) * np.sin(t)) for t in T]
    def rope(i, h, col): (x0, y0), (x1, y1) = Q[i], Q[(i + 1) % 14]; L = [(x0 + (x1 - x0) * s / 24, y0 - h + (y1 - y0) * s / 24 + 3.2 * np.sin(s / 24 * np.pi) * min(1, abs(x1 - x0) / 24)) for s in range(25)]; e.path([(a, b + 1) for a, b in L], '4a2c28'); e.path(L, col)
    def post(i):
        x, y = Q[i]; x = round(x); y = round(y); m = (X > x - 2) & (X < x + 2) & (Y > y - H) & (Y < y + 1); e.paint(m, .74 - .16 * (X - x) - .10 * (Y > y - 4), PLANKS, CUT, line=None); rim(e, m, PKL); k = m & (Y < y - H + 5); e.paint(k, .58 - .16 * (X - x) + .14 * (Y < y - H + 2), APP if i % 2 else SAILC, CUT, line=None); e.c[m & (Y > y - H + 5) & (Y < y - H + 6.4)] = rgb(PKL)
        if at == 3: e.dots([(x + a, y - H - 1 + b) for a, b in ((-2, 0), (-1, 0), (0, 0), (1, 0), (-1, -1), (0, -1), (-2, 1), (1, 1))], 'f4f8ff'); e.dots([(x + 1, y - H), (x, y - H + 1)], 'b8cce8')
    for i in sorted(range(14), key=lambda i: max(Q[i][1], Q[(i + 1) % 14][1])): rope(i, H - 4, 'e8cc94'); rope(i, 9, 'b08c5c')
    for i in sorted(range(14), key=lambda i: Q[i][1]): post(i)
    # the bucket with the food, its scoop, and somebody who knows the time
    bx, by = c - 37, cy + ry - 8; o = np.hypot((X - bx) / 7.2, (Y - by + 12) / 3.4) < 1; m = (np.abs(X - bx) < 7. - .17 * (Y - by + 12)) & (Y > by - 12) & (Y < by + 1.8 - .035 * (X - bx) ** 2) | o; e.paint(m, .58 - .30 * (X - bx) / 7 - .16 * ((Y > by - 6.4) & (Y < by - 5)) + .12 * ((Y > by - 5) & (Y < by - 3.8)), COBALT, CUT, line=None); rim(e, m, '0c1040'); e.paint(o, .70 - .2 * (X - bx) / 7, COBALT, CUT, line=None); n = np.hypot((X - bx) / 5.6, (Y - by + 11.6) / 2.3) < 1; e.paint(n, .46 + .5 * (val(e.w, e.h, 2, 3) - .5), OAK, CUT, line=None); e.c[n & ~(np.hypot((X - bx) / 5.6, (Y - by + 10.6) / 2.3) < 1)] = rgb('0c1040'); e.path([(bx + 1, by - 12), (bx + 6, by - 20)], PINE[4], 1); e.path([(bx + 2, by - 12), (bx + 7, by - 20)], PINE[2]); e.dots([(bx + 6, by - 21), (bx + 7, by - 21), (bx + 8, by - 20)], PNL)
    gx, gy = Q[12]; gull(e, round(gx), round(gy) - H - 5, -1); return e
KELP = ['28300c', '4c5018', '7c7824', 'b09c34', 'd8c450', 'f0e48c', 'fffcd0']; KPL = '18200c'; GLASSB = ['0c3c48', '186870', '2c9c98', '5cc8b4', 'a4ecd0', 'e0fff0', 'ffffff']; GBL = '082430'
def frond(e, P, w, l=0., seed=0, deep=None):  # a broad soft blade with a frilled edge and a smooth rib; what hangs deeper takes the colour of the water
    X, Y = e.grid(); C = curve(P, 70); D, I, dx, dy = near(e, C); t = I / 69; g = np.gradient(np.array(C), axis=0); g /= np.maximum(np.hypot(*g.T), 1e-6)[:, None]; u = dx * -g[I, 1] + dy * g[I, 0]; W = w * np.sin(np.clip(.12 + t * .92, 0, 1) * np.pi) ** .6 * (1 - .25 * t) + .8 * np.sin(t * 34 + seed + (u > 0) * 1.6); m = (D < W) & (D < w + 1)
    e.paint(m, .56 + l - .20 * u / w + .13 * np.sin(t * 34 + seed + (u > 0) * 1.6) * (np.abs(u) > w * .4) - .16 * (np.abs(u) < .8), KELP, CUT, line=None); rim(e, m, KPL)
    if deep is not None: z = (m | grow1(m)) & (Y > deep); a = np.clip((Y - deep) / 16, 0, .78)[z][:, None]; e.c[z] = (e.c[z] * (1 - a) + np.array([34, 92, 132]) * a).astype(int)
    return m
def netball(e, x, y, r=7):  # an old glass ball, tied into a few loops of rope
    X, Y = e.grid(); u, v = (X - x) / r, (Y - y) / r; m = u * u + v * v < 1; q = u * .45 + v * .8; e.paint(m, .50 - .40 * q + .22 * (q > .52), GLASSB, CUT, line=None); rim(e, m, GBL); w = np.sqrt(np.clip(1 - v * v, .02, 1)); n = m & ((np.abs(np.abs(u) / w - .48) < .11) | (np.abs(v - .16 * (1 - u * u)) < .09)); e.paint(n, .66 - .34 * q, ROPE, CUT, line=None); e.dots([(x - 3, y - 4), (x - 2, y - 5), (x - 4, y - 3)], 'ffffff')
def float_(e, x, y, R, line): X, Y = e.grid(); m = ((X - x) / 7.4) ** 2 + ((Y - y) / 5.6) ** 2 < 1; q = ((X - x) * .35 + (Y - y) * .9) / 6; e.paint(m, .56 - .36 * q, R, CUT, line=None); e.paint(m & (np.abs(X - x) < 1.6), .46 - .30 * q, IRON, CUT, line=None); rim(e, m, line)
def kelp(at=0):  # sugar kelp on a long rope between floats: it grows in the cold months, a hand's width a day
    e = Easel(160, 54); c, y = 80, 13; r = np.random.default_rng(8); xs = np.linspace(12, 148, 19)
    for i in sorted(range(19), key=lambda i: i % 3): x = xs[i] + r.uniform(-2, 2); s = r.uniform(-9, 9); ln = r.uniform(22, 35); frond(e, [(x, y + 1), (x + s * .2 + 3, y + ln * .35), (x + s * .7 - 2, y + ln * .7), (x + s, y + ln)], r.uniform(3.2, 4.6), (i % 3 - 1) * .07, i, y + 9)
    L = [(i, y + 1.6 * np.sin(i * .11)) for i in range(6, 156)]; e.path([(a, b + 1) for a, b in L], '4a2c28'); e.path(L, 'e8cc94'); e.dots([(a, b) for a, b in L if a % 4 == 0], 'b08c5c')
    for i, x in enumerate((10, 45, 80, 115, 150)): netball(e, x, y - 1) if i % 2 == 0 else float_(e, x, y - 1, CARROT, CRL)
    return e
def plank(e, x0, y0, x1, y1, w=2.6, l=0., R=PLANKS, line=PKL):  # a board that floats: one end splintered, a white line where the water licks it
    X, Y = e.grid(); d = np.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d; a = (X - x0) * ux + (Y - y0) * uy; b = -(X - x0) * uy + (Y - y0) * ux; m = (np.abs(b) < w) & (a > 0) & (a < d - 3.4 * ((np.floor(b + 9) * 7) % 3) / 2); e.paint(m, .62 + l - .16 * b / w - .14 * ((np.floor(a * .35 + b * 2.2) % 5) == 0), R, CUT, line=None); rim(e, m, line); z = m & (a > d - 5) & (np.floor(b + 9) % 2 == 0); e.c[z] = rgb(PLANKS[6]); n = m & (np.abs(a - 4) < 1) & (np.abs(b) < .8); e.c[n] = rgb(line)
    for k in range(-2, int(d) + 1): x, y = x0 + ux * k, y0 + uy * k + w + 1; h = 1.4 + 1.3 * np.sin(k * .34 + x0); e.dots([(x, y - j) for j in range(int(max(0, h)) + 1)], SANDR[3]); e.dots([(x, y - int(max(0, h)))], SANDR[4]); e.dots([(x, y + 1)], SANDR[1] if k % 6 else SANDR[3])
def wreck(at=0):  # the captain's boat after the storm: thrown on the beach belly up, its teal bottom to the sky, a hole where the rock was, and everything that was on board around it in the sand
    e = Easel(196, 96); X, Y = e.grid(); xa, xb, f = 20, 166, 74; u = (X - xa) / (xb - xa) * 2 - 1; k = np.where(u > 0, np.abs(u) ** 2.2, np.abs(u) ** 5); tp = f - 46 * np.clip(1 - k, 0, 1) ** .62 - 3 * u; wav = f + 1.4 * np.sin(X * .33) + .8 * np.sin(X * .71 + 1); m = (np.abs(u) < 1) & (Y > tp) & (Y < wav); v = np.clip((Y - tp) / np.maximum(f - tp, 1), 0, 1); row = np.floor(v ** .86 * 7.2); q = v ** .86 * 7.2 - row
    L = .66 - .44 * v ** 1.1 - .15 * u - .10 * (q > .84) + .07 * (q < .16) + .10 * (val(e.w, e.h, 5, 4) - .5) - .05 * (np.sin(X * 1.1 + row * 2.3) > .988)
    e.paint(m, L - .05, TEAL, CUT, line=None); red = m & (row >= 4); e.paint(red, L + .14, APP, CUT, line=None); wh = m & (row == 3); e.paint(wh, L + .10, SAILC, CUT, line=None); j = m & (q < .14) & (row > 0); e.c[j] = (e.c[j] * .62).astype(int); bt = m & (((X + row * 37) % 83) < 1) & (q > .1); e.c[bt] = (e.c[bt] * .72).astype(int); [e.dots([(x, y)], '6c2428') for x in range(30, 160, 9) for y in [f - 20 - (x * 5 % 3)] if m[y, x] and red[y, x]]; rim(e, m, '101428')
    # the keel runs over its back, a brass shoe at the bow, the rudder still hangs there
    kl = (np.abs(u) < .93) & (Y > tp - 4) & (Y < tp + 1.4); e.paint(kl, .72 - .12 * u - .10 * (Y > tp - 1), OAK, CUT, line=None); rim(e, kl, OL); bs = kl & (u > .66); e.paint(bs, .74 - .2 * (Y - tp), GOLD, CUT, line=None); rd = (X > xa - 7 + .12 * (Y - 32)) & (X < xa + 3) & (Y > f - 38 + .3 * (xa - X)) & (Y < f - 4); e.paint(rd, .60 - .05 * (X - xa), OAK, CUT, line=None); e.c[rd & (np.abs((X - xa) % 5) < .8)] = rgb(OAK[1]); rim(e, rd, OL); strap(e, xa - 5, f - 31, xa + 5, f - 28); strap(e, xa - 3, f - 15, xa + 5, f - 12)
    # the hole
    H_ = np.array([(104, 50), (108, 42), (114, 45), (118, 37), (124, 42), (131, 39), (133, 46), (141, 49), (136, 54), (139, 61), (130, 60), (126, 66), (119, 61), (112, 64), (111, 56)]); h = inside(e, [tuple(a) for a in H_]); e.paint(h, .20 + .2 * (Y - 38) / 28, ['0c0818', '18101e', '2c1a28', '402838', '5a3a44', '745050', '8c6858'], CUT, line=None); rb = h & ((np.abs(X - 118 - .1 * (Y - 50)) < 1.7) | (np.abs(X - 130 - .1 * (Y - 50)) < 1.7)); e.paint(rb, .46 - .1 * ((X % 2) > 1), OAK, CUT, line=None); g = grow1(grow1(h)) & ~h & m; e.c[g] = rgb(PLANKS[5]); g2 = grow1(h) & ~h & m; e.c[g2] = rgb(PLANKS[3])
    for a, b, c_, d in ((104, 50, 110, 51), (118, 37, 120, 44), (141, 49, 134, 50), (126, 66, 125, 59), (131, 39, 129, 45)): lf(e, a, b, np.hypot(c_ - a, d - b) + 3, 1.9, np.degrees(np.arctan2(d - b, c_ - a)), .16, PLANKS, PKL, None, .1, .2, .3, 0)
    # what grew on it, and what the water does to it
    for x in (44, 52, 61, 70, 84, 93, 150): y = f - 9 - (x * 7 % 6); e.dots([(x, y), (x + 1, y), (x, y + 1)], 'e8e4d4'); e.dots([(x + 1, y + 1)], '8c8890')
    for x, n in ((34, 9), (39, 13), (76, 8), (147, 10), (152, 7)): worm_ = [(x + 1.6 * np.sin(t * .8 + x), f - n - 3 + t * 1.) for t in range(n + 4)]; e.path(worm_, KELP[2], 2); e.path(worm_, KELP[4])
    def sand(x0, x1, y, hi, l=0.): t = np.clip((X - x0) / (x1 - x0), 0, 1); up = y - hi * np.sin(np.pi * t) ** .8 * (.62 + .38 * np.sin(X * .13 + x0)) + .5 * np.sin(X * .8); z = (X > x0) & (X < x1) & (Y > up) & (Y < y + 1.6 * np.sin(np.pi * t)); e.paint(z, .68 + l - .16 * t + .14 * (Y < up + 1.2) - .17 * (Y > y - .2), SANDR, CUT, line=None)
    e.a[(Y > f + 1.6) & (X > xa - 4) & (X < xb + 4)] = False; sand(xa - 10, 92, f + 3, 7, .02); sand(74, xb + 10, f + 4, 6, -.02); e.dots([(x, f + 7) for x in (22, 58, 61, 103, 149, 152)], SANDR[2])
    # the life ring, boards, the captain's crate of oranges
    plank(e, 24, 86, 62, 82, 2.6, .05); plank(e, 88, 88, 126, 91, 2.4, -.04); plank(e, 176, 60, 191, 66, 2.4, .0, APP, '38081c')
    rx, ry = 176, 84; a = np.hypot((X - rx) / 1.2, Y - ry); t = np.abs(a - 6.6); z = t < 3; an = np.arctan2(Y - ry, X - rx); s = ((an / np.pi * 2 + .25) % 1) < .42; e.paint(z, .62 - .05 * (Y - ry) - .03 * (X - rx), SAILC, CUT, line=None); e.paint(z & s, .60 - .05 * (Y - ry) - .03 * (X - rx), APP, CUT, line=None); rim(e, z, SLL); sand(rx - 12, rx + 12, ry + 9, 4)
    for x, y in ((71, 84), (80, 88), (138, 86)): orb(e, x, y, 4.1, CARROT, CRL); e.dots([(x - 1, y - 4), (x, y - 5)], '3c8c34'); e.dots([(x + k, y + 4) for k in range(-4, 5)], SANDR[3]); e.dots([(x + k, y + 3) for k in (-4, -3, 0, 1, 3, 4)], SANDR[4]); e.dots([(x + k, y + 5) for k in (-2, -1, 0, 1, 2, 3)], SANDR[1])
    gull(e, 66, 20, 1); return e
RUST = ['3c1420', '6c2824', '9c4428', 'c46834', 'e09450', 'f4c488', 'fcecc8']; ZINC = ['2c3044', '4c5468', '74808c', '9caaac', 'c4d0cc', 'e4ece0', 'fcfff8']; ZCL = '181a2c'; LAMPG = ['a84c18', 'e08828', 'fcbc48', 'ffe484', 'fff8c8', 'ffffe8', 'ffffff']
def bar(e, x0, y0, x1, y1, w=2., R=IRON, line=IL, l=0., cap=0):  # a steel beam: a lit edge, a flat, a dark edge
    X, Y = e.grid(); d = np.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / d, (y1 - y0) / d; a = (X - x0) * ux + (Y - y0) * uy; b = -(X - x0) * uy + (Y - y0) * ux; s = 1 if -uy * -.5 + ux * -.85 < 0 else -1; s = np.sign(-(-uy * .5 + ux * .85)) or 1; m = (np.abs(b) < w) & (a > -cap) & (a < d + cap); e.paint(m, .58 + l + .22 * s * b / w, R, CUT, line=None); rim(e, m, line); return m, a / d
def plate(e, x0, x1, y0, y1, h, seed=0, warn=1):  # a steel deck seen from above, its front edge painted with a warning
    X, Y = e.grid(); m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); e.paint(m, .60 - .10 * (X - x0) / (x1 - x0) + .08 * (((X + 2 * Y) % 8 < 1.2)) - .05 * (val(e.w, e.h, 6, seed) > .6), ZINC, CUT, line=None); rim(e, m, ZCL); n = (X > x0) & (X < x1) & (Y >= y1) & (Y < y1 + h); k = ((X + (Y - y1)) % 12) < 6; e.paint(n, .58 - .10 * (Y - y1) / h + .12 * (Y < y1 + 1.4), GOLD, CUT, line=None); e.paint(n & k, .30 + .14 * (Y < y1 + 1.4), IRON, CUT, line=None); rim(e, n, ZCL)
def corr(e, x0, y0, x1, y1, R, line, l=0., w=5., seed=1, rust=.0):  # corrugated iron: soft waves, rust where the rain runs down
    X, Y = e.grid(); m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); q = ((X - x0) % w) / w; e.paint(m, .56 + l + .15 * np.cos(q * 2 * np.pi) - .12 * (X - x0) / (x1 - x0) - .12 * (Y < y0 + 3), R, CUT, line=None)
    if rust: n = m & (val(e.w, e.h, 5, seed) * .6 + .4 * (Y - y0) / (y1 - y0) > 1 - rust); e.paint(n, .50 + .12 * np.cos(q * 2 * np.pi), RUST, CUT, line=None)
    rim(e, m, line); return m
def pane(e, x0, y0, x1, y1, F=OAK, FL=OL, cloth=APP, night=0):  # a window with a cross, two little curtains, the sky in the glass
    X, Y = e.grid(); m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); e.paint(m, .66 - .1 * (X - x0) / (x1 - x0), F, CUT, line=None); rim(e, m, FL); g = (X > x0 + 2) & (X < x1 - 2) & (Y > y0 + 2) & (Y < y1 - 2); e.paint(g, .46 + .22 * (((X - x0) + (Y - y0)) % 13 < 4) - .1 * (Y - y0) / (y1 - y0), POOL, CUT, line=None); cm = (x0 + x1) / 2; c_ = g & (Y < y0 + 11) & (np.abs(X - cm) > (x1 - x0) * .16 + .25 * (y0 + 11 - Y)); e.paint(c_, .62 - .12 * (((X) % 4) < 2), cloth, CUT, line=None); z = m & (np.abs(X - cm) < 1); e.c[z] = rgb(F[4]); z = m & (np.abs(Y - (y0 + y1) / 2 - 1) < .8); e.c[z] = rgb(F[4]); s = (X > x0 - 2) & (X < x1 + 2) & (Y >= y1) & (Y < y1 + 3); e.paint(s, .66 - .08 * (Y - y1), F, CUT, line=None); rim(e, s, FL)
def rigtower_3(): return rigtower(3)
def rigtower(at=0):  # the drill: a red and white tower that the wind sings in, a brass pipe that goes down and down, a hut with a kettle, and far up a lamp and a flag
    e = Easel(200, 306); X, Y = e.grid(); c, f, tp = 76, 276, 52; hb, ht = 55, 15; side = lambda s, t: (c + s * (hb + (ht - hb) * t), f + (tp - f) * t); T = [0, .22, .42, .60, .76, .89, 1.]
    plate(e, 4, 196, 270, 288, 11, 3)
    # the far side, darker and narrower
    bk = lambda s, t: (c + 4 + s * (hb * .80 + (ht * .8 - hb * .80) * t), f - 8 + (tp - f + 8) * t)
    for s in (-1, 1): bar(e, *bk(s, 0), *bk(s, 1), 1.6, IRON, IL, -.24)
    for a, b in zip(T, T[1:]): bar(e, *bk(-1, a), *bk(1, b), .8, IRON, IL, -.26); bar(e, *bk(-1, b), *bk(1, b), .9, IRON, IL, -.22)
    # the pipe, the block that carries it, its ropes
    for dx in (-5, 0, 5): e.path([(c + dx * .5, tp), (c + dx, 138)], '3a3448'); 
    z = np.hypot((X - c) / 17, (Y - 280) / 5.4) < 1; e.paint(z, .46 - .012 * (X - c) + .1 * (Y < 278), IRON, CUT, line=None); rim(e, z, IL); z = np.hypot((X - c) / 9, (Y - 279.4) / 2.8) < 1; e.paint(z, .12, IRON, CUT, line=None); e.c[grow1(z) & ~z] = rgb(GILD[3])
    m, a = bar(e, c, 150, c, 280, 2.6, GILD, GIDL, .02); e.c[m & ((Y % 26) < 2)] = rgb(GILD[1]); e.c[m & ((Y % 26) >= 2) & ((Y % 26) < 3)] = rgb(GILD[5])
    b = (np.abs(X - c) < 10 - .25 * np.maximum(0, np.abs(Y - 142) - 6)) & (Y > 130) & (Y < 156); e.paint(b, .60 - .022 * (X - c) - .010 * (Y - 142), GOLD, CUT, line=None); rim(e, b, GLL); z = np.hypot(X - c, Y - 141) < 5; e.paint(z, .62 - .05 * (X - c) - .05 * (Y - 141), IRON, CUT, line=None); rim(e, z, IL); e.dots([(c - 1, 140), (c, 140), (c - 1, 141), (c, 141)], GILD[5]); k = b & (Y > 149) & (((X + Y) % 6) < 3); e.c[k] = rgb('34243c')
    # the ladder on the left
    # front: cross beams first, then the girders, then the two legs in bands
    for i, (a, b) in enumerate(zip(T, T[1:])): bar(e, *side(-1, a), *side(1, b), 1.3, IRON, IL, .04); bar(e, *side(1, a), *side(-1, b), 1.3, IRON, IL, .10); x0, y0 = side(-1, a); x1, y1 = side(1, b); x2, y2 = side(1, a); x3, y3 = side(-1, b); w0, w1 = x2 - x0, x1 - x3; t = w0 / (w0 + w1); jx, jy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; z = np.hypot(X - jx, Y - jy) < 3; e.paint(z, .62 - .07 * (X - jx) - .07 * (Y - jy), ZINC, CUT, line=None); rim(e, z, IL)
    for t in T[1:]: bar(e, *side(-1, t), *side(1, t), 1.9, IRON, IL, .08)
    for s in (-1, 1):
        for i, (a, b) in enumerate(zip(T, T[1:])):
            p, q = side(s, a), side(s, b); bar(e, *p, *q, 3.1, APP if i % 2 == 0 else SAILC, '38081c' if i % 2 == 0 else SLL, -.08 if s > 0 else .04)
        for t in T[1:-1]: x, y = side(s, t); z = (np.abs(X - x) < 5) & (np.abs(Y - y) < 3.6); e.paint(z, .62 - .03 * (X - x) - .05 * (Y - y), ZINC, CUT, line=None); rim(e, z, IL); e.dots([(x - 3, y - 1), (x + 2, y - 1), (x - 3, y + 2), (x + 2, y + 2)], '4c5468')
        x, y = side(s, 0); z = (np.abs(X - x) < 8) & (Y > y - 9) & (Y < y + 5); e.paint(z, .56 - .02 * (X - x) + .2 * (Y < y - 6.4), GREY, CUT, line=None); rim(e, z, GL); e.dots([(x - 5, y - 2), (x + 4, y - 2)], GL)
    L0 = lambda t: side(-1, t)
    for t in np.linspace(.03, .97, 46): x, y = L0(t); e.path([(x - 9, y), (x - 4, y)], ZINC[4]); e.path([(x - 9, y + 1), (x - 4, y + 1)], ZCL)
    for d in (-10, -4.4): (x0, y0), (x1, y1) = L0(.02), L0(.985); e.path([(x0 + d, y0), (x1 + d, y1)], ZCL, 2); e.path([(x0 + d, y0), (x1 + d, y1)], ZINC[4])
    # the top: a small gallery with a rail, the wheel for the ropes, lamp and flag
    g = (np.abs(X - c) < 27) & (Y > tp - 5) & (Y < tp + 2); e.paint(g, .62 - .006 * (X - c) + .14 * (Y < tp - 3) - .1 * (Y > tp - 1), OAK, CUT, line=None); e.c[g & (((X - c) % 7) < 1)] = rgb(OAK[1]); rim(e, g, OL)
    z = np.hypot(X - c, Y - tp + 15) < 9.6; z2 = np.hypot(X - c, Y - tp + 15) < 6.4; e.paint(z & ~z2, .62 - .03 * (X - c) - .035 * (Y - tp + 15), APP, CUT, line=None); an = np.arctan2(Y - tp + 15, X - c); sp = z2 & (np.abs(((an / np.pi * 3 + .2) % 1) - .5) < .14); e.paint(sp, .6, APP, CUT, line=None); hb_ = np.hypot(X - c, Y - tp + 15) < 2.6; e.paint(hb_, .7 - .1 * (X - c), GILD, CUT, line=None); rim(e, (z & ~z2) | sp | hb_, '38081c')
    for x in (-25, -14, 14, 25): bar(e, c + x, tp - 19, c + x, tp - 5, 1.1, SAILC, SLL, 0)
    for y in (tp - 19, tp - 12): bar(e, c - 26, y, c - 13, y, .8, SAILC, SLL, 0); bar(e, c + 13, y, c + 26, y, .8, SAILC, SLL, 0)
    bar(e, c, tp - 42, c, tp - 25, 1.3, IRON, IL, .1); lx = (np.abs(X - c) < 4.2) & (Y > tp - 50) & (Y < tp - 41); e.paint(lx, .74 - .06 * np.hypot(X - c + 1, Y - tp + 46), APP if at != 9 else LAMPG, CUT, line=None); rim(e, lx, IL); e.dots([(c - 3, tp - 48), (c - 2, tp - 48), (c - 3, tp - 47)], 'fff4d8')
    fl = (X > c + 25) & (X < c + 43) & (Y > tp - 30 + 1.5 * np.sin((X - c) * .5)) & (Y < tp - 20 + 1.5 * np.sin((X - c) * .5 + .4)) & ~((X > c + 37) & (np.abs(Y - tp + 25 - 1.5 * np.sin((X - c) * .5)) < (X - c - 37) * .8)); bar(e, c + 25, tp - 32, c + 25, tp - 5, .9, SAILC, SLL, 0); e.paint(fl, .50 + .14 * np.sin((X - c) * .5), GOLD, CUT, line=None); rim(e, fl, GLL)
    # the hut: blue green iron, a zinc roof, a door somebody painted orange, a kettle pipe
    x0, x1, y0, y1 = 122, 190, 200, 276; bar(e, 180, 160, 180, 190, 2.6, IRON, IL, 0); z = (np.abs(X - 180) < 5) & (Y > 156) & (Y < 161); e.paint(z, .6 - .04 * (X - 180), IRON, CUT, line=None); rim(e, z, IL)
    corr(e, x0, y0, x1, y1, TEAL, TL, .0, 5, 7, .27)
    d = (X > 166) & (X < 186) & (Y > 211) & (Y < 276); e.paint(d, .58 - .012 * (X - 166) - .10 * ((X - 166) % 6.7 < 1), CARROT, CUT, line=None); rim(e, d, CRL); z = np.hypot(X - 176, Y - 224) < 5; e.paint(z, .5 + .2 * ((X + Y) % 7 < 3), POOL, CUT, line=None); rim(e, z, CRL); e.c[grow1(grow1(z)) & ~grow1(z)] = rgb(GILD[4]); e.dots([(169, 246), (170, 246), (169, 247), (170, 247)], GILD[5]); e.dots([(170, 248), (169, 248)], GILD[2]); strap(e, 166, 233, 186, 236); strap(e, 166, 262, 186, 265)
    pane(e, 129, 216, 157, 242, SAILC, SLL); m = corr(e, x0 - 6, 186, x1 + 6, 204, ZINC, ZCL, .06, 6, 3, .22); e.paint(m & (Y > 201), .36, ZINC, CUT, line=None)
    sh = (X > x0) & (X < x1) & (Y > 204.5) & (Y < 209); e.shadow(sh, .62)
    vase(e, 136, 282, 7, 11, RUST, '240c14'); [lf(e, 136 + a, 271, 11, 2.6, -90 + b, l_, MOSS, '0c2418', None, .2, .5, .6, 1) for a, b, l_ in ((-2, -44, -.04), (2, 44, -.1), (-1, -18, .06), (1, 20, 0), (0, 0, .1))]
    for x, y in ((132, 263), (139, 260), (143, 265)): stamp(e, x, y, ['.r.', 'ryr', '.r.'], {'r': 'f46478', 'y': 'fcdc6c'})
    if at == 3: blanket(e, (X > x0 - 7) & (X < x1 + 7) & (Y > 184) & (Y < 205), 184, 205, .55, 2); white(e, [(c - 27, c + 27, tp - 5, 2.8)]); [white(e, [(side(-1, t)[0] + 6, side(1, t)[0] - 6, side(1, t)[1] - 2, 2.2), (side(-1, t)[0] - 5, side(-1, t)[0] + 5, side(1, t)[1] - 4, 2.6), (side(1, t)[0] - 5, side(1, t)[0] + 5, side(1, t)[1] - 4, 2.6)]) for t in T[1:-1]]; white(e, [(6, 18, 271, 3), (c - 12, c + 20, 273, 2.6), (c + 24, c + 42, 271, 2.4), (176, 196, 286, 2.4), (128, 154, 241, 2.4)])
    return e
FLAME = ['a8281c', 'e0501c', 'f88c1c', 'fcc43c', 'ffe880', 'fffbd0', 'ffffff']; FML = '8c2018'
def rigflare_3(): return rigflare(3)
def rigflare(at=0):  # the tall pipe with the flame that you see from the pier at home: soot at its mouth, a ladder, a little gallery nobody likes to stand on
    e = Easel(52, 208); X, Y = e.grid(); c, f = 26, 202
    b = (np.abs(X - c) < 15) & (Y > f - 15) & (Y < f); t = np.hypot((X - c) / 15, (Y - f + 15) / 4.4) < 1; m = b & ~((Y > f - 3) & (np.abs(X - c) > 13.4)) | t; e.paint(m, .54 - .020 * (X - c) + .18 * (Y < f - 11) + .1 * (val(e.w, e.h, 4, 2) - .5), GREY, CUT, line=None); rim(e, m, GL); [e.dots([(c + x, f - 8), (c + x + 1, f - 8)], IRON[4]) or e.dots([(c + x, f - 7), (c + x + 1, f - 7)], IRON[1]) for x in (-11, 9)]
    for s in (-1, 1): bar(e, c + s * 12, f - 14, c + s * 4, f - 44, 1.2, IRON, IL, .05)
    w = lambda y: 5.2 + .8 * (y > 120); p = (np.abs(X - c) < np.where(Y > 128, 6., 5.)) & (Y > 26) & (Y < f - 13); e.paint(p, .50 - .050 * (X - c), ZINC, CUT, line=None); rb = p & (Y > 60) & (Y < 176) & ((np.floor((Y - 60) / 23) % 2) == 0); e.paint(rb, .50 - .050 * (X - c), APP, CUT, line=None); wb = p & (Y > 60) & (Y < 176) & ((np.floor((Y - 60) / 23) % 2) == 1); e.paint(wb, .46 - .052 * (X - c), SAILC, CUT, line=None); so = p & (Y < 54 + 5 * np.sin(X * 1.3) + 3 * np.sin(X * .6)); e.paint(so, .34 - .045 * (X - c) + .006 * (Y - 26), IRON, CUT, line=None); rim(e, p, IL)
    for y in (58, 106, 129, 152, 176): z = (np.abs(X - c) < 8.4) & (np.abs(Y - y) < 2.4); e.paint(z, .66 - .045 * (X - c) - .06 * (Y - y), ZINC, CUT, line=None); rim(e, z, IL); e.dots([(c - 6, y), (c + 5, y), (c, y)], ZINC[1])
    for y in range(66, 186, 5): e.path([(c + 8, y), (c + 13, y)], ZINC[4]); e.path([(c + 8, y + 1), (c + 13, y + 1)], ZCL)
    for x in (c + 7, c + 13): e.path([(x, 62), (x, 186)], ZCL, 2); e.path([(x, 62), (x, 186)], ZINC[4])
    g = (np.abs(X - c) < 18) & (Y > 80) & (Y < 85); e.paint(g, .64 - .012 * (X - c) + .12 * (Y < 82), OAK, CUT, line=None); e.c[g & ((X % 6) < 1)] = rgb(OAK[1]); rim(e, g, OL)
    for x in (-17, -7, 7, 17): bar(e, c + x, 67, c + x, 80, .9, GOLD, GLL, -.08)
    bar(e, c - 18, 67, c + 18, 67, .9, GOLD, GLL, -.04)
    h = (np.abs(X - c) < 8 + .35 * (32 - Y)) & (Y > 21) & (Y < 33); e.paint(h, .44 - .04 * (X - c), IRON, CUT, line=None); rim(e, h, IL); o = np.hypot((X - c) / 11.6, (Y - 21.5) / 3.4) < 1; e.paint(o, .2, IRON, CUT, line=None); rim(e, o, IL); z = np.hypot((X - c) / 8.6, (Y - 21.5) / 2.) < 1; e.paint(z, .5, FLAME, CUT, line=None); [e.dots([(c + x, 27), (c + x, 28)], FLAME[2]) for x in (-6, -2, 2, 6)]
    if at == 3: white(e, [(c - 18, c + 18, 80, 2.8)]); white(e, [(c - 15, c + 15, f - 15, 2.8)])
    return e
def flame(k=0):  # the same fire four times, never the same tongue
    e = Easel(44, 52); X, Y = e.grid(); c, f = 20, 48; q = k / 4 * 2 * np.pi; t = np.clip((f - Y) / 42, 0, 1.2); mid = c + 3.5 * np.sin(t * 4 - q) * t + 6 * t * t; M = np.zeros((e.h, e.w), bool); d = np.full((e.h, e.w), 9.)
    for dx, h, w, p in ((0, 1., 8.6, 0), (-5, .62 + .10 * np.sin(q), 4.4, 1.4), (5.5, .70 + .10 * np.cos(q + 1), 4.2, 2.6)): u = np.clip((f - Y) / 42 / h, 0, 1); ww = w * np.maximum(0, np.sin(np.clip(u * .86 + .22, 0, 1) * np.pi)) ** .8 * (1 - u * .35); z = np.abs(X - mid - dx * (1 - .4 * u) - 1.6 * np.sin(u * 5 - q + p)) / np.maximum(ww, .01); z = np.where((Y < f) & (u < 1), z, 9); d = np.minimum(d, z); M |= z < 1
    e.paint(M, .84 - .50 * d - .42 * np.clip(t - .25, 0, 1), FLAME, CUT, line=None); rim(e, M, FML)
    x, y = c + 10 + 3 * np.sin(q), f - 42 + 6 * ((k * .25) % 1); e.dots([(x, y), (x + 1, y), (x, y + 1)], FLAME[3]); e.dots([(x - 9, y + 5)], FLAME[2]); return e
def rigcrane_3(): return rigcrane(3)
def rigcrane(at=0):  # the crane is asleep: its two blinds are half down like eyelids, and it still holds on to its hook
    e = Easel(160, 214); X, Y = e.grid(); c, f = 44, 208
    # foot: a fat riveted post on a plate, a toothed ring it turns on
    b = (np.abs(X - c) < 26) & (Y > f - 9) & (Y < f); e.paint(b, .50 - .012 * (X - c) + .22 * (Y < f - 6), IRON, CUT, line=None); rim(e, b, IL); [e.dots([(c + x, f - 4), (c + x + 1, f - 4)], IRON[5]) for x in (-22, -12, 11, 21)]
    p = (np.abs(X - c) < 17 + 3 * ((Y - f + 40) / 32) ** 2) & (Y > f - 42) & (Y < f - 8); e.paint(p, .58 - .022 * (X - c) - .1 * (Y < f - 37), ZINC, CUT, line=None); e.c[p & (((X - c + 30) % 11) < 1) & (Y > f - 38)] = rgb(ZINC[1]); rs = p & (val(e.w, e.h, 5, 9) > .72) & (Y > f - 30); e.paint(rs, .5 - .02 * (X - c), RUST, CUT, line=None); rim(e, p, ZCL); [e.dots([(c + x, y)], ZINC[1]) or e.dots([(c + x - 1, y - 1)], ZINC[6]) for x in (-13, -2, 9) for y in (f - 33, f - 13)]
    t = (np.abs(X - c) < 24) & (Y > f - 51) & (Y < f - 41); e.paint(t, .52 - .014 * (X - c) + .2 * (Y < f - 48) - .24 * ((X % 5) < 2) * (Y > f - 47), IRON, CUT, line=None); rim(e, t, IL)
    # the stay behind, the arm, its ropes
    tip = (142, 20); root_ = (c + 16, f - 70); mast = (c - 20, f - 142)
    bar(e, c - 14, f - 96, *mast, 1.8, GOLD, GLL, -.06); bar(e, c + 10, f - 100, *mast, 1.5, GOLD, GLL, -.12)
    for dy in (0, 3): e.path([(mast[0], mast[1] + dy), (tip[0] - 4, tip[1] + dy)], '34243c')
    dx, dy = tip[0] - root_[0], tip[1] - root_[1]; d = np.hypot(dx, dy); nx, ny = dy / d, -dx / d; A = lambda t, s: (root_[0] + dx * t + nx * s * 7.5 * np.sin(np.clip(.18 + t * .84, 0, 1) * np.pi) ** .7, root_[1] + dy * t + ny * s * 7.5 * np.sin(np.clip(.18 + t * .84, 0, 1) * np.pi) ** .7); K = np.linspace(0, 1, 10)
    for i, (a, b) in enumerate(zip(K, K[1:])): s = 1 if i % 2 else -1; bar(e, *A(a, s), *A(b, -s), .8, GOLD, GLL, -.16)
    for s in (1, -1):
        for a, b in zip(K, K[1:]): bar(e, *A(a, s), *A(b, s), 1.5, GOLD, GLL, .02 if s > 0 else -.12)
    z = np.hypot(X - tip[0], Y - tip[1]) < 6; e.paint(z, .60 - .05 * (X - tip[0]) - .05 * (Y - tip[1]), APP, CUT, line=None); rim(e, z, '38081c'); z = np.hypot(X - tip[0], Y - tip[1]) < 2.2; e.paint(z, .7, GILD, CUT, line=None); rim(e, z, '38081c')
    hx, hy = tip[0] + 5, 118; e.path([(hx, tip[1] + 2), (hx, hy - 20)], '2a2030'); e.path([(hx - 3, tip[1] + 5), (hx - 3, hy - 20)], '4a3c48')
    w = (np.abs(X - hx + 1) < 7 - .2 * np.maximum(0, np.abs(Y - hy + 12) - 4)) & (Y > hy - 21) & (Y < hy - 3); e.paint(w, .58 - .05 * (X - hx) - .02 * (Y - hy + 12), APP, CUT, line=None); rim(e, w, '38081c'); z = w & (np.abs(Y - hy + 12) < 2.4); e.paint(z, .62 - .05 * (X - hx), SAILC, CUT, line=None)
    a = np.degrees(np.arctan2(Y - hy - 5, X - hx + 1)); r = np.hypot(X - hx + 1, Y - hy - 5); k = (np.abs(r - 6) < 1.8) & ((a > -60) & (a < 181) | (a < -178)) | (np.abs(X - hx + .2 - .5 * (Y - hy + 1)) < 1.7) & (Y > hy - 4) & (Y < hy + 2); e.paint(k, .66 - .05 * (X - hx) - .04 * (Y - hy - 5), IRON, CUT, line=None); rim(e, k, IL)
    # the cab: round corners, yellow, a dark belt with a warning, two windows
    x0, x1, y0, y1 = c - 27, c + 26, f - 106, f - 51; m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1) & ~((np.abs(X - (x0 + x1) / 2) > 24.5) & (Y < y0 + 2.6)); e.paint(m, .56 - .22 * (X - x0) / (x1 - x0) + .10 * (Y < y0 + 4) - .10 * (Y > y1 - 16), GOLD, CUT, line=None); q = m & (Y > y1 - 12) & (Y < y1 - 5); e.paint(q & (((X + Y) % 10) < 5), .34, IRON, CUT, line=None); rs = m & (val(e.w, e.h, 4, 21) > .80) & (Y > y1 - 22); e.paint(rs, .5, RUST, CUT, line=None); rim(e, m, GLL)
    for wx in (c - 21, c + 2):
        g = (X > wx) & (X < wx + 18) & (Y > y0 + 10) & (Y < y0 + 33); rim(e, g, GLL); e.paint(g, .40 + .22 * (((X - wx) + (Y - y0)) % 12 < 3.6), POOL, CUT, line=None); bl = g & (Y < y0 + 23 + .5 * np.sin(X)); e.paint(bl, .66 - .14 * (((Y - y0) % 3) < 1) - .010 * (X - wx), SAILC, CUT, line=None); e.c[g & (np.abs(Y - y0 - 24) < 1)] = rgb('5c3c38'); e.dots([(wx + 9, y0 + 25), (wx + 9, y0 + 26), (wx + 9, y0 + 27)], 'd4342c')
        rf = (X > wx - 2) & (X < wx + 20) & (Y > y0 + 6) & (Y < y0 + 9.6); e.paint(rf, .66 - .1 * (Y - y0 - 6), GOLD, CUT, line=None); rim(e, rf, GLL)
    rf = (X > x0 - 3) & (X < x1 + 3) & (Y > y0 - 6) & (Y < y0 + 1); e.paint(rf, .62 - .006 * (X - x0) + .12 * (Y < y0 - 3), IRON, CUT, line=None); rim(e, rf, IL); z = (np.abs(X - c + 16) < 4) & (Y > y0 - 12) & (Y < y0 - 6); e.paint(z, .66 - .06 * (X - c + 16) - .04 * (Y - y0 + 9), CARROT, CUT, line=None); rim(e, z, CRL)
    gull(e, c + 15, y0 - 12, -1)
    if at == 3: white(e, [(x0 - 3, x1 + 3, y0 - 6, 2.8)]); white(e, [(c - 26, c - 18, f - 9, 2.8)]); white(e, [(c + 18, c + 26, f - 9, 2.8)])
    return e
def pipe(e, x0, x1, y, r, R=TEAL, line=TL, l=0.):  # a fat pipe that lies: bright along its back, dark below, light thrown up from the deck at the very bottom
    X, Y = e.grid(); m = (X > x0) & (X < x1) & (np.abs(Y - y) < r); v = (Y - y) / r; e.paint(m, .52 + l - .36 * v + .20 * (v > .72) + .14 * (np.abs(v + .5) < .14) - .08 * (X - x0) / (x1 - x0), R, CUT, line=None); rim(e, m, line); return m
def flange(e, x, y, r, w=3.4, R=ZINC, line=ZCL): X, Y = e.grid(); m = (np.abs(X - x) < w) & (np.abs(Y - y) < r); v = (Y - y) / r; e.paint(m, .58 - .30 * v - .05 * (X - x), R, CUT, line=None); rim(e, m, line); [e.dots([(x - 1, y + k), (x, y + k)], R[1]) or e.dots([(x - 1, y + k - 1)], R[6]) for k in (-r * .7, -r * .1, r * .55)]
def rigvalve_3(): return rigvalve(3)
def rigvalve(at=0):  # the big tap: a wheel for two hands on a brass stem, a clock that says how hard it pushes, and a pipe that goes down through the deck
    e = Easel(172, 112); X, Y = e.grid(); X = X - 20; c, f = 74, 106; y = f - 26; r = 14
    H_ = e.grid; e.grid = lambda: (H_()[0] - 20, H_()[1]); D_ = e.dots; e.dots = lambda P, col: D_([(int(np.floor(a)) + 20, b) for a, b in P], col)
    for x in (40, 110): b = (np.abs(X - x) < 12 + .25 * (Y - f + 14)) & (Y > f - 16) & (Y < f); e.paint(b, .54 - .02 * (X - x) + .16 * (Y < f - 12), GREY, CUT, line=None); rim(e, b, GL)
    pipe(e, 24, 124, y, r)
    # left it bends down, right it goes on a little and ends in a blind plate
    d = np.hypot(X - 24, Y - y - r); el = (X <= 25) & (d < 2 * r) & (Y < y + r + 1); u = (d - r) / r; z = (X > 24 - 2 * r) & (X < 25) & (Y > y - r) & (d < 2 * r); q = z & (Y < f - 2); e.paint(q, .52 - .36 * np.where(Y < y + r, -u * 1.0, (X - 10) / r * .5) - .0 * X, TEAL, CUT, line=None); rim(e, q, TL); k = q & (np.abs(d - r * 1.55) < 1.4); e.paint(k, .80, TEAL, CUT, line=None)
    z = (np.abs(X - 10) < 17) & (Y > f - 6) & (Y < f); e.paint(z, .58 - .02 * (X - 10) + .16 * (Y < f - 4), ZINC, CUT, line=None); rim(e, z, ZCL); [e.dots([(x, f - 3), (x + 1, f - 3)], ZINC[1]) for x in (-3, 4, 15, 22)]
    for x in (26, 52, 96, 122): flange(e, x, y, r + 3)
    bl = pipe(e, 126, 132, y, r + 1, ZINC, ZCL); 
    # weed and rust where it always drips
    rs = (X > 54) & (X < 94) & (np.abs(Y - y) < r) & (val(e.w, e.h, 4, 12) > .74); e.paint(rs, .52 - .3 * (Y - y) / r, RUST, CUT, line=None)
    # the body of the tap
    b = (np.abs(X - c) < 15 - .12 * np.maximum(0, y - 6 - Y) ** 1.3) & (Y > y - 27) & (Y < y + 10); e.paint(b, .56 - .024 * (X - c) - .006 * (Y - y), GILD, CUT, line=None); e.c[b & (np.abs(Y - y + 14) < 1)] = rgb(GILD[1]); e.c[b & (np.abs(Y - y + 12.6) < .6)] = rgb(GILD[5]); rim(e, b, GIDL); [e.dots([(c + x, y + 4)], GILD[1]) or e.dots([(c + x - 1, y + 3)], GILD[6]) for x in (-11, -3, 5, 12)]
    bar(e, c, y - 52, c, y - 26, 2.4, ZINC, ZCL, .05); e.c[(np.abs(X - c) < 2.4) & (Y > y - 46) & (Y < y - 28) & ((Y % 3) < 1)] = rgb(ZINC[1])
    wy = y - 50; R1, R2 = 27, 21; rr = np.hypot(X - c, (Y - wy) * 1.06); an = np.arctan2((Y - wy) * 1.06, X - c); sp = (rr < R2 + 1) & (np.abs(((an / np.pi * 2.5 + .25) % 1) - .5) * rr < 2.6 * 2.5 / np.pi * 1.); rim(e, sp, '38081c'); e.paint(sp, .50 - .005 * (X - c) - .005 * (Y - wy), APP, CUT, line=None)
    t = np.abs(rr - (R1 + R2) / 2) < (R1 - R2) / 2; kn = (np.abs(((an / np.pi * 5 + .5) % 1) - .5) < .085) & t; rim(e, t, '38081c'); e.paint(t, .47 - .0055 * (X - c) - .0065 * (Y - wy) + .15 * (np.abs(rr - 24.8) < .9) - .13 * (rr < R2 + 1.4), APP, CUT, line=None); e.paint(kn, .58 - .0055 * (X - c) - .0065 * (Y - wy), SAILC, CUT, line=None)
    z = rr < 6.4; e.paint(z, .66 - .05 * (X - c) - .05 * (Y - wy), GILD, CUT, line=None); rim(e, z, GIDL); z = rr < 2.4; e.paint(z, .3, IRON, CUT, line=None)
    # the clock
    gx, gy = 109, y - 24; bar(e, gx, gy + 8, gx, y - r, 1.6, GILD, GIDL, 0); z = np.hypot(X - gx, Y - gy) < 10; e.paint(z, .62 - .03 * (X - gx) - .03 * (Y - gy), GILD, CUT, line=None); rim(e, z, GIDL); z = np.hypot(X - gx, Y - gy) < 7.4; e.paint(z, .66 - .02 * (X - gx), SAILC, CUT, line=None); rr2 = np.hypot(X - gx, Y - gy); a2 = np.degrees(np.arctan2(Y - gy, X - gx)); e.c[z & (rr2 > 5) & (a2 > -60) & (a2 < 30)] = rgb(APP[2]); e.c[z & (rr2 > 5) & (a2 > -140) & (a2 < -60)] = rgb(GOLD[3]); e.path([(gx, gy), (gx - 3, gy - 4)], '1c1428'); e.dots([(gx, gy), (gx - 1, gy)], '1c1428')
    # somebody tied a cloth to the pipe; a drop is always about to fall
    z = (X > 64 - 1.2 * np.sin(Y * .5)) & (X < 64) if 0 else None; k = (np.abs(X - 39) < 4.4 - .1 * (Y - y)) & (np.abs(Y - y) < r + 1.4); e.paint(k, .46 - .26 * (Y - y) / r + .24 * (((X - 39) % 4 < 1) | ((Y - y) % 4 < 1)), APP, CUT, line=None); rim(e, k, RSL); [lf(e, 40, y + 3, 9, 2.6, a, -.10, APP, RSL, None, .1, .5, .6, 1) for a in (62, 104)]; kn = np.hypot(X - 40, Y - y - 3) < 3; e.paint(kn, .44 - .07 * (X - 40), APP, CUT, line=None); rim(e, kn, RSL)
    e.dots([(c + 5, f - 8), (c + 4, f - 7), (c + 5, f - 7), (c + 6, f - 7), (c + 4, f - 6), (c + 5, f - 6), (c + 6, f - 6)], '58b0e4'); e.dots([(c + 4, f - 7)], 'e0f8ff'); z = np.hypot((X - c - 5) / 9, (Y - f + 1) / 2.2) < 1; e.paint(z, .42 + .2 * (np.hypot((X - c - 4) / 5, (Y - f + 1) / 1.1) < 1), POOL, CUT, line=None)
    if at == 3: white(e, [(28, 50, y - r, 2.8)]); white(e, [(98, 120, y - r, 2.8)]); white(e, [(c - 13, c + 13, wy - 24.5, 3.2), (c - 12, c + 12, y - 27, 2.4), (gx - 7, gx + 7, gy - 8, 2.6)])
    return e
def drum(e, x, f, w, h, R, line, l=0., lid=1, band=None):  # an oil drum: two ribs, a lid with a bung, paint that has come off
    X, Y = e.grid(); u = (X - x) / w; sag = 2.6 * np.sqrt(np.clip(1 - u * u, 0, 1)); m = (np.abs(u) < 1) & (Y > f - h) & (Y < f - 2.6 + sag); t = np.hypot(u, (Y - f + h) / 3.4) < 1; v = (Y - sag - f + h) / h; e.paint(m, .54 + l - .24 * u + .18 * (np.abs(u + .55) < .12), R, CUT, line=None)
    for b in (.30, .63): z = m & (np.abs(v - b) < .035); e.paint(z, .68 + l - .24 * u, R, CUT, line=None); z = m & (v > b + .035) & (v < b + .075); e.paint(z, .36 + l - .2 * u, R, CUT, line=None)
    if band: z = m & (v > .40) & (v < .56); e.paint(z, .56 + l - .22 * u, band, CUT, line=None)
    rs = m & (val(e.w, e.h, 4, int(x)) > .74) & (v > .5); e.paint(rs, .50 - .2 * u, RUST, CUT, line=None); rim(e, m | t, line)
    if lid: e.paint(t, .70 + l - .12 * u, R, CUT, line=None); z = t & (np.hypot(u / .82, (Y - f + h) / 2.6) > 1); e.paint(z, .46 + l - .2 * u, R, CUT, line=None); e.dots([(x + w * .4, f - h), (x + w * .4 + 1, f - h)], line)
    else: e.paint(t, .62 + l - .2 * u, R, CUT, line=None); z = np.hypot(u / .84, (Y - f + h) / 2.5) < 1; e.paint(z, .3 + .3 * (val(e.w, e.h, 2, 5) - .3), OAK, CUT, line=None)
def drums(at=0):  # three drums: one is full, one is a seat, and in the third somebody grows tomatoes, a long way from any garden
    e = Easel(84, 92); f = 88; drum(e, 30, f - 9, 12, 33, COBALT, '0c1040', -.05, 1, SAILC)
    drum(e, 64, f - 4, 12, 31, APP, '38081c', -.06, 0)
    for s, y, a, ln in ((-1, 26, -150, 13), (1, 30, -28, 13), (-1, 40, 166, 14), (1, 44, 12, 14), (-1, 16, -128, 11), (1, 17, -50, 11), (0, 12, -92, 10)): lf(e, 64 + s, y + 10, ln, 4.4, a, .04 + .03 * (y < 20) - .05 * (s > 0), MOSS, '0c2418', None, .2, .4, .6, 2)
    bar(e, 64, 18, 64, 52, .8, PINE, PNL, 0)
    for s, y, a, ln in ((-1, 34, 200, 10), (1, 36, -20, 10), (-1, 24, -140, 9), (1, 24, -42, 9), (-1, 45, 150, 11), (1, 47, 28, 11)): lf(e, 64 + s, y, ln, 3.6, a, .12, MOSS, '0c2418', None, .2, .4, .6, 2)
    for x, y, g in ((57, 36, 0), (72, 32, 0), (70, 45, 0), (58, 48, 1), (65, 27, 1)): orb(e, x, y, 3.6, MOSS if g else APP, '0c2418' if g else '38081c'); e.dots([(x - 1, y - 4), (x, y - 4), (x + 1, y - 4)], '5c9c3c') if not g else None
    drum(e, 15, f, 12, 24, GOLD, GLL, -.10, 1); cs = e.grid(); z = (np.hypot((cs[0] - 15) / 10, (cs[1] - f + 25.4) / 3.6) < 1); e.paint(z, .62 - .03 * (cs[0] - 15) - .1 * ((cs[0] + cs[1] * 2) % 7 < 1.2), APP, CUT, line=None); rim(e, z, '38081c'); return e
def hose(at=0):  # a fire hose rolled up on the deck with its brass nose, and the red cupboard it belongs in
    e = Easel(66, 64); X, Y = e.grid(); f = 60; m = (X > 30) & (X < 58) & (Y > f - 50) & (Y < f - 2); e.paint(m, .50 - .012 * (X - 30) + .12 * (Y < f - 47), APP, CUT, line=None); rim(e, m, '38081c'); g = (X > 34) & (X < 54) & (Y > f - 45) & (Y < f - 24); e.paint(g, .34 + .22 * (((X + Y) % 11) < 3), POOL, CUT, line=None); rim(e, g, '38081c'); [e.dots([(x, y)], GILD[4]) for x, y in ((51, f - 16), (51, f - 15), (52, f - 16))]
    x, y = 22, f - 10; r = np.hypot((X - x) / 1.85, Y - y); m = r < 9.6; k = (r % 3.1); e.paint(m, .56 - .011 * (X - x) - .020 * (Y - y) + .14 * (k > 1.2) * (k < 2.1), SAILC, CUT, line=None); e.c[m & (k < .9)] = rgb('7c6068'); rim(e, m, SLL); s = m & (((np.arctan2(Y - y, (X - x) / 1.85) * 6) % 6.28) < .5); e.paint(s, .5, APP, CUT, line=None); z = r < 2.2; e.paint(z, .1, IRON, CUT, line=None)
    arm(e, curve([(36, f - 7), (44, f - 2), (52, f - 5)], 10), 2.4, 2.2, SAILC, SLL, -.05); arm(e, [(51, f - 5), (59, f - 9)], 2.6, 1.6, GILD, GIDL, .0); return e
def tubestack(at=0):  # spare pipes, tied down; a cat would fit into the biggest one, and one does
    e = Easel(104, 60); X, Y = e.grid(); f = 56
    for x in (14, 88): bar(e, x, f - 34, x, f, 2.4, IRON, IL, 0)
    def tb(y, r, x0, x1, l, R, line): pipe(e, x0, x1, y, r, R, line, l); z = np.hypot((X - x0) / (r * .55), (Y - y) / r) < 1; e.paint(z, .66 + l, R, CUT, line=None); rim(e, z, line); z = np.hypot((X - x0) / (r * .55 - 1.6), (Y - y) / (r - 1.8)) < 1; e.paint(z, .10, IRON, CUT, line=None)
    tb(f - 29, 7, 10, 94, .02, ZINC, ZCL); tb(f - 22, 7.4, 8, 92, .0, TEAL, TL); tb(f - 9, 9, 6, 96, .0, RUST, '240c14')
    e.dots([(4, f - 11), (5, f - 11), (8, f - 11), (9, f - 11)], 'fcdc6c'); e.dots([(5, f - 10), (9, f - 10)], 'b08c1c')
    for x in (30, 72): s = (np.abs(X - x) < 2) & (Y > f - 37) & (Y < f); e.paint(s & e.a, .60 - .25 * (((Y - f + 37) % 15) / 15), CARROT, CUT, line=None); e.c[grow1(s & e.a) & ~s & e.a & (np.abs(X - x) < 3)] = rgb(CRL)
    return e
# what shines at night: only the lit parts, and where light falls from (dots from the anchor, size)
def tower_night():
    e = Easel(200, 306); X, Y = e.grid(); c, tp = 76, 52; z = (np.abs(X - c) < 4.2) & (Y > tp - 50) & (Y < tp - 41); e.paint(z, .96 - .10 * np.hypot(X - c, Y - tp + 46), ['7c1018', 'c42020', 'f04830', 'fc8c64', 'ffc8a8', 'fff0e0', 'ffffff'], CUT, line=None)
    g = (X > 131) & (X < 155) & (Y > 218) & (Y < 240) & ~(np.abs(X - 143) < 1) & ~(np.abs(Y - 230) < .8); e.paint(g, .84 - .03 * np.hypot(X - 143, Y - 229), GLOW, CUT, line=None); z = np.hypot(X - 176, Y - 224) < 5; e.paint(z, .84 - .06 * np.hypot(X - 176, Y - 224), GLOW, CUT, line=None); return e
def crane_night():
    e = Easel(160, 214); X, Y = e.grid(); c, y0 = 44, 102
    for wx in (c - 21, c + 2): g = (X > wx) & (X < wx + 18) & (Y > y0 + 25) & (Y < y0 + 33); e.paint(g, .74 - .02 * np.abs(X - wx - 9), GLOW, CUT, line=None)
    return e
def flare_night(): e = Easel(52, 208); X, Y = e.grid(); z = np.hypot((X - 26) / 8.6, (Y - 21.5) / 2.) < 1; e.paint(z, .8, FLAME, CUT, line=None); [e.dots([(26 + x, 27), (26 + x, 28)], FLAME[4]) for x in (-6, -2, 2, 6)]; return e
NIGHT = {}
for k_, f_, L_ in (('rigtower', tower_night, [[143 - 100, 229 - 296, 0, 52], [176 - 100, 224 - 296, 0, 30]]), ('rigcrane', crane_night, [[0, 130 - 208, 0, 44]]), ('rigflare', flare_night, [[0, 4 - 202, 0, 130], [0, -24, 0, 170]])): NIGHT[k_] = NIGHT[k_ + '_3'] = (f_, L_)
def kelp_3(): return kelp()
def salmon(k=0):  # seen from above through the water: a dark back with spots, a rosy side, and a tail that moves
    e = Easel(24, 12); X, Y = e.grid(); q = (0, 1, 0, -1)[k % 4]; t = (X - 3) / 18; mid = 6 + q * 1.6 * np.sin((1 - t) * 2.4) * (1 - t); w = 2.9 * np.sin(np.clip(.06 + t * .9, 0, 1) * np.pi) ** .7; m = (X > 5) & (X < 21) & (np.abs(Y - mid) < w); d = (Y - mid) / 2.9; e.paint(m, .50 + .36 * d, ['143048', '1c4460', '2c6078', '5c8c98', 'd08c84', 'f0b4a0', 'fcd8c8'], CUT, line=None); tl = (X > 1) & (X <= 6) & (np.abs(Y - 6 - q * 1.6) < 1 + (6 - X) * .55) & (np.abs(Y - 6 - q * 1.6) > (4 - X) * .5); e.paint(tl, .22, ['143048', '1c4460', '2c6078', '5c8c98', 'd08c84', 'f0b4a0', 'fcd8c8'], CUT, line=None); e.dots([(11, mid[6, 11] - 1), (14, mid[6, 14] - 1), (8, mid[6, 8] - 1)], '0c2034'); e.dots([(18, 5)], 'f4f8f0'); return e
def deckrose(at=0):  # painted on the steel long ago so that the helicopter and the gulls know where north is: a compass rose in red and cream, worn where everybody walks
    e = Easel(164, 138); X, Y = e.grid(); c, cy = 82, 72; u, v = X - c, (Y - cy) * 1.2; r = np.hypot(u, v); a = np.arctan2(u, -v); wear = val(e.w, e.h, 7, 31) * .6 + val(e.w, e.h, 2, 5) * .4; ok = wear > .33; W = ['8c8c94', 'a8a8a8', 'c4c0b8', 'dcd6c8', 'ece6d6', 'f6f2e4', 'fffaf0']; R = ['6c3c48', '8c3c40', 'ac4440', 'c85648', 'dc7458', 'eca07c', 'f8ccac']
    def part(m, R_, l=0.): m = m & ok; e.paint(m, .56 + l + .26 * (wear - .5) - .0012 * u, R_, CUT, line=None)
    part((np.abs(r - 70) < 2.6), W, .05); part((np.abs(r - 62) < 1.1), W, -.1); part((np.abs(r - 66) < 2) & (((a / np.pi * 24) % 1) < .18), W, -.1)
    for k, L, w in [(i, 40, 9) for i in (1, 3, 5, 7)] + [(i, 58, 13) for i in (0, 2, 4, 6)]:
        q = k * np.pi / 4; s, t = u * np.cos(q) + v * np.sin(q), u * np.sin(q) - v * np.cos(q); h = np.where(t < w, t, w * (L - t) / (L - w)); m = (t > 0) & (t < L) & (np.abs(s) < h); part(m & (s <= 0), W, .12); part(m & (s > 0), R if k % 2 == 0 else ['4c5468', '5c6878', '6c7c8c', '7c8c9c', '8c9cac', 'a4b4bc', 'bcc8cc'], -.04)
    part(r < 5, R, .1); N = ['#...#', '##..#', '#.#.#', '#..##', '#...#']; [e.dots([(c - 5 + i * 2 + p, 3 + j * 2 + q) for p in (0, 1) for q in (0, 1)], W[4]) for j, z in enumerate(N) for i, ch in enumerate(z) if ch == '#']; return e
