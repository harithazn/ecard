# Stone: every rock is broken from planes. Each plane has its own light; edges catch the sun on the upper left and fall dark on the lower right
from pond import *
GREY = ['2a283a', '484655', '6a6772', '928f96', 'b8b4b4', 'dcd8ce', 'fbf8ea']; GL = '191630'
MOSS = ['1c4428', '2c6430', '4c8c34', '7cb43c', 'acd450', 'd8f080', 'f4fcc0']; ML = '10301f'
def val(w, h, z, seed):  # soft noise, one value a dot
    r = np.random.default_rng(seed); g = r.random((int(h / z) + 3, int(w / z) + 3)); Y, X = np.mgrid[0:h, 0:w] / z; x0, y0 = X.astype(int), Y.astype(int); fx, fy = X - x0, Y - y0; fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    return (g[y0, x0] * (1 - fx) + g[y0, x0 + 1] * fx) * (1 - fy) + (g[y0 + 1, x0] * (1 - fx) + g[y0 + 1, x0 + 1] * fx) * fy
def inside(e, P):  # which dots lie in a shape with corners
    X, Y = e.grid(); m = np.zeros(X.shape, bool); n = len(P)
    for i in range(n):
        (x0, y0), (x1, y1) = P[i], P[(i + 1) % n]
        if y0 == y1: continue
        c = ((Y >= y0) != (Y >= y1)) & (X < (x1 - x0) * (Y - y0) / (y1 - y0) + x0); m ^= c
    return m
def rock(e, planes, R=GREY, line=GL, seed=1, rough=1.1, cracks=(), pits=6, grain=.10):
    """planes: (corners, light, fall) from back to front; fall: how much darker its foot is. cracks: lines that go down into the stone"""
    h, w = e.a.shape; X, Y = e.grid(); nx, ny = (val(w, h, 3.2, seed) - .5) * 2 * rough, (val(w, h, 3.2, seed + 1) - .5) * 2 * rough; g = val(w, h, 2.3, seed + 2) * .6 + val(w, h, 5, seed + 3) * .4 - .5; I = np.full((h, w), -1); L = np.zeros((h, w))
    Xo, Yo = X + nx, Y + ny
    class Bent:  # the corners stay, the edges between them become crooked
        def grid(s): return Xo, Yo
    for k, (P, l, fall) in enumerate(planes):
        m = inside(Bent(), P); ys = [q[1] for q in P]; t = np.clip((Y - min(ys)) / (max(ys) - min(ys) + 1e-6), 0, 1); I[m] = k; L[m] = (l - fall * (t - .35))[m]
    M = I >= 0; lit = np.array([p[1] for p in planes] + [0]); up, lf_ = np.roll(I, 1, 0), np.roll(I, 1, 1); dn, rt = np.roll(I, -1, 0), np.roll(I, -1, 1); L = L + grain * 2 * np.clip(g, -.35, .35)
    here = lit[I]; hi = M & (((up != I) & (here >= lit[up] - .02)) | ((lf_ != I) & (here > lit[lf_] + .04))); lo = M & (((dn != I) & (dn >= 0) & (here > lit[dn] - .02)) | ((rt != I) & (rt >= 0) & (here > lit[rt] + .1))) & ~hi
    brk = val(w, h, 2, seed + 7) > .30  # an edge is never one long line
    L[hi & brk] += .15; L[lo & ~brk] -= .12; e.paint(M, L, R, CUT, line=None)
    r = np.random.default_rng(seed + 5)
    for C in cracks:  # it jumps sideways as it goes down and is never lit along its whole length
        q = []
        for (x0, y0), (x1, y1) in zip(C, C[1:]):
            n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
            for t in np.linspace(0, 1, n * 2): q.append((px(x0 + (x1 - x0) * t + nx[min(h - 1, px(y0 + (y1 - y0) * t)), min(w - 1, px(x0))] * 1.3), px(y0 + (y1 - y0) * t)))
        q = list(dict.fromkeys(q)); last = len(q)
        for k, (a, b) in enumerate(q):
            if not (0 <= b < h - 1 and 0 <= a < w - 1 and M[b, a]): continue
            o = np.zeros_like(M); o[b, a] = 1; shade(e, o, R, 2 if k < last * .6 else 1)
            if M[b, a + 1] and (a + 1, b) not in q and r.random() < .55: lift(e, [(a + 1, b)], R, 1, M, 1)
    r = np.random.default_rng(seed + 9); ys, xs = np.nonzero(M & ~ring(M))
    for i in r.choice(len(ys), min(pits, len(ys)), replace=False) if pits else ():  # small holes, lit on their lower rim
        a, b = xs[i], ys[i]; o = np.zeros_like(M); o[b, a] = 1; o[b, min(w - 1, a + 1)] = r.random() < .5; shade(e, o & M, R, 2); lift(e, [(a, b + 1)], R, 1, M, 1)
    rim(e, M, line); return M
def moss(e, M, top, seed=3, deep=5., R=MOSS, line=None):  # a cushion on what faces the sky: thick above, in tongues below. top: function x -> where it begins to hang
    h, w = e.a.shape; X, Y = e.grid(); n = val(w, h, 2.6, seed); m = M & (Y < top(X) + (n - .5) * deep * 1.6); q = val(w, h, 1.7, seed + 4); d = top(X) + (n - .5) * deep * 1.6 - Y
    sh = np.roll(np.roll(m, 2, 0), 1, 1) & M & ~m; shade(e, sh, GREY, 1); e.paint(m, .43 + .55 * (q - .5) + .035 * np.clip(d, 0, 7) - .14 * ((X - X[M].min()) / (np.ptp(X[M]) + 1) - .4) - .16 * (d < 1.3), R, CUT, line=None); return m
BARE = [0]  # 1: it stands on planks or steel, and there no grass grows
def tufts(e, P, R=MOSS):  # grass that grows against the foot
    if BARE[0]: return
    for x, y, n in P:
        for k in range(n): a = np.radians(-90 + (k - (n - 1) / 2) * 26); ln = 4.5 - abs(k - (n - 1) / 2) * .9; e.dots([(x + k - n / 2 + np.cos(a) * t, y + np.sin(a) * t) for t in np.arange(0, ln, .5)], R[2 + (k + n) % 3])
def pebs(e, P, R=GREY, line=GL):
    X, Y = e.grid()
    for x, y, r in P: m = ((X - x) / r) ** 2 + ((Y - y) / (r * .72)) ** 2 < 1; e.paint(m, .62 - .2 * (X - x) / r - .3 * (Y - y) / r, R, CUT, line=None); rim(e, m, line)
def boulder1():  # a block that split long ago: a flat top, a broad front, the smaller half leans on it
    e = Easel(78, 58); f = 53
    rock(e, [([(8, f - 12), (11, f - 30), (22, f - 44), (43, f - 48), (52, f - 38), (55, f - 14), (52, f), (10, f)], .40, .1),
             ([(11, f - 30), (22, f - 44), (43, f - 48), (50, f - 40), (36, f - 33), (21, f - 29)], .76, .0),          # top
             ([(8, f - 12), (11, f - 30), (21, f - 29), (24, f - 12), (20, f + 1), (9, f + 1)], .62, .22),                # left cheek
             ([(21, f - 29), (36, f - 33), (40, f - 15), (37, f + 1), (20, f + 1), (24, f - 12)], .54, .22),             # front
             ([(36, f - 33), (50, f - 40), (54, f - 16), (53, f + 1), (37, f + 1), (40, f - 15)], .34, .14),             # right, in the shade
             ([(48, f - 9), (53, f - 22), (61, f - 27), (70, f - 18), (72, f), (48, f + 1)], .36, .1),
             ([(53, f - 22), (61, f - 27), (69, f - 19), (60, f - 16)], .70, .0), ([(48, f - 8), (53, f - 22), (60, f - 16), (59, f + 1), (48, f + 1)], .56, .2),
             ([(4, f - 4), (9, f - 11), (17, f - 9), (20, f), (4, f + 1)], .52, .2), ([(5, f - 5), (9, f - 11), (17, f - 9), (12, f - 5)], .70, .0)], seed=4,
         cracks=([(29, f - 31), (31, f - 22), (28, f - 15), (31, f - 8)], [(31, f - 22), (35, f - 18)], [(15, f - 24), (17, f - 17), (15, f - 12)], [(46, f - 30), (47, f - 20), (45, f - 13)], [(56, f - 14), (55, f - 7)]), pits=9)
    pebs(e, ((44, f + 1.5, 2.2), (75, f, 1.9))); tufts(e, ((22, f + 2, 4), (64, f + 2, 5), (5, f + 2, 3), (50, f + 2, 3))); return e
def boulder0():  # a round back under moss, worn by rain. A small one rests against it
    e = Easel(74, 54); f = 49; B = ([(5, f - 6), (9, f - 22), (20, f - 35), (34, f - 40), (45, f - 32), (52, f - 16), (54, f - 2), (50, f + 1), (7, f + 1)])
    M = rock(e, [(B, .46, .2), ([(9, f - 22), (20, f - 35), (34, f - 40), (45, f - 32), (34, f - 25), (20, f - 22)], .70, .0), ([(5, f - 6), (9, f - 22), (20, f - 22), (23, f - 9), (19, f + 1), (6, f + 1)], .60, .2), ([(20, f - 22), (34, f - 25), (38, f - 8), (36, f + 1), (19, f + 1), (23, f - 9)], .52, .2), ([(34, f - 25), (45, f - 32), (52, f - 16), (54, f + 1), (36, f + 1), (38, f - 8)], .34, .12)], seed=21, cracks=([(28, f - 24), (26, f - 14), (29, f - 6)], [(44, f - 24), (46, f - 12)], [(13, f - 19), (12, f - 10)]), pits=8)
    moss(e, M, lambda x: f - 24 + .012 * (x - 27) ** 2 + 2.4 * np.sin(x * .55), 5, 6)
    M2 = rock(e, [([(46, f - 5), (51, f - 17), (59, f - 21), (67, f - 13), (70, f + 1), (47, f + 1)], .36, .12), ([(51, f - 17), (59, f - 21), (66, f - 14), (58, f - 11)], .70, .0), ([(46, f - 5), (51, f - 17), (58, f - 11), (57, f + 1), (46, f + 1)], .55, .2)], seed=8, cracks=([(56, f - 10), (54, f - 4)],), pits=3)
    moss(e, M2, lambda x: f - 13 + 1.6 * np.sin(x * .7), 9, 4); pebs(e, ((40, f + 1.5, 2.3),)); tufts(e, ((16, f + 2, 5), (61, f + 2, 4), (4, f + 2, 3))); return e
def boulder2():  # three slabs on each other, moss in every gap, one fern-like tuft on top
    e = Easel(80, 54); f = 49
    def slab(x0, x1, y0, y1, l, sd, sk=3): return rock(e, [([(x0, y1), (x0 + 1, y0 + 5), (x0 + 6 + sk, y0), (x1 - 5, y0 - 1), (x1, y0 + 4), (x1 - 1, y1)], .46 + l, .2), ([(x0 + 1, y0 + 5), (x0 + 6 + sk, y0), (x1 - 5, y0 - 1), (x1, y0 + 4), (x1 - 9, y0 + 6), (x0 + 12, y0 + 7)], .72 + l, .0), ([(x1 - 9, y0 + 6), (x1, y0 + 4), (x1 - 1, y1), (x1 - 8, y1)], .33 + l, .1)], seed=sd, cracks=([((x0 + x1) / 2 + 4, y0 + 7), ((x0 + x1) / 2 + 2, y1 - 1)], [(x0 + 9, y0 + 8), (x0 + 10, y1 - 2)]), pits=4)
    a = slab(6, 62, f - 17, f + 1, .0, 31); b = slab(13, 66, f - 31, f - 15, .02, 37, 5); shade(e, (np.roll(b, 2, 0) & a & ~b), GREY, 2); c = slab(17, 52, f - 41, f - 29, .03, 41, 2); shade(e, (np.roll(c, 2, 0) & b & ~c), GREY, 2)
    X, Y = e.grid(); moss(e, c, lambda x: f - 34 + 2 * np.sin(x * .5) + .006 * (x - 34) ** 2, 12, 5); moss(e, b & (X > 44), lambda x: f - 26 + 1.8 * np.sin(x * .6), 14, 5); moss(e, a & (X < 22), lambda x: f - 12 + 1.8 * np.sin(x * .6), 15, 5)
    rock(e, [([(57, f - 5), (62, f - 14), (69, f - 16), (75, f - 9), (76, f + 1), (57, f + 1)], .38, .1), ([(62, f - 14), (69, f - 16), (75, f - 9), (67, f - 8)], .70, .0), ([(57, f - 5), (62, f - 14), (67, f - 8), (66, f + 1), (57, f + 1)], .56, .2)], seed=17, pits=2); tufts(e, ((33, f - 38, 5), (9, f + 2, 4), (40, f + 2, 4), (72, f + 2, 3), (62, f - 27, 3))); return e
BASA = ['1a1a30', '2c2e48', '444862', '60667e', '848a9c', 'b0b4bc', 'e0e0dc']; BAL = '0e0e20'
def basalt():  # it cooled in columns: six-sided posts of different height, broken flat on top
    e = Easel(74, 60); f = 54
    def post(x, y, w, l, sd): h = f + 1 - (1 if abs(x - 37) > 20 else 0); t = w * .34; return rock(e, [([(x - w, y), (x - w * .45, y + t), (x - w * .45, h), (x - w, h - 2)], .60 + l, .22), ([(x - w * .45, y + t), (x + w * .5, y + t), (x + w * .5, h), (x - w * .45, h)], .46 + l, .2), ([(x + w * .5, y + t), (x + w, y), (x + w, h - 2), (x + w * .5, h)], .26 + l, .08), ([(x - w, y), (x - w * .5, y - t), (x + w * .5, y - t), (x + w, y), (x + w * .5, y + t), (x - w * .45, y + t)], .80 + l, .0)], BASA, BAL, sd, .7, [[(x - w * .45, y + (h - y) * q), (x + w * .5, y + (h - y) * q + 1)] for q in ((.42, .75) if h - y > 30 else (.55,))], 3, .08)
    for x, y, w, l, sd in ((24, f - 36, 7, -.05, 3), (38, f - 44, 7.5, -.02, 5), (51, f - 33, 7, -.08, 7), (15, f - 24, 6.5, .0, 9), (31, f - 30, 7.5, .03, 11), (45, f - 24, 7, .0, 13), (60, f - 19, 6.5, -.06, 15), (23, f - 14, 7, .05, 17), (38, f - 15, 7, .04, 19), (52, f - 9, 6.5, .0, 21), (10, f - 8, 5.5, .03, 23)): post(x, y, w, l, sd)
    pebs(e, ((31, f + 2, 2.2), (68, f + 1, 2.4)), BASA, BAL); tufts(e, ((45, f + 2, 4), (16, f + 2, 4))); return e
QUA = ['4a3444', '7c5c60', 'a88880', 'd0b49c', 'ecd8bc', 'fcf2dc', 'ffffff']; QL = '2c1c2c'
def goldrock():  # pale stone that split open: a vein of gold runs through it like a river, with lumps where it is thick
    e = Easel(72, 58); f = 53; P = [([(6, f - 8), (11, f - 28), (21, f - 44), (34, f - 48), (43, f - 36), (50, f - 20), (52, f + 1), (8, f + 1)], .42, .1), ([(11, f - 28), (21, f - 44), (34, f - 48), (42, f - 37), (30, f - 30), (19, f - 27)], .74, .0), ([(6, f - 8), (11, f - 28), (19, f - 27), (23, f - 10), (19, f + 1), (7, f + 1)], .62, .2), ([(19, f - 27), (30, f - 30), (36, f - 12), (34, f + 1), (19, f + 1), (23, f - 10)], .54, .2), ([(30, f - 30), (42, f - 37), (50, f - 20), (52, f + 1), (34, f + 1), (36, f - 12)], .33, .1),
             ([(44, f - 7), (49, f - 21), (57, f - 25), (65, f - 15), (67, f + 1), (44, f + 1)], .34, .1), ([(49, f - 21), (57, f - 25), (64, f - 16), (56, f - 14)], .72, .0), ([(44, f - 7), (49, f - 21), (56, f - 14), (55, f + 1), (44, f + 1)], .56, .2)]
    M = rock(e, P, QUA, QL, 51, cracks=([(15, f - 22), (16, f - 12)], [(44, f - 26), (43, f - 12)]), pits=5); X, Y = e.grid(); G = ['6c2c18', 'a8541c', 'e08c20', 'fcc030', 'fce468', 'fffac0', 'ffffff']
    def lump(P, l=0.):  # a piece of gold: its own flat top and its own dark side, with the hole round it
        m = inside(e, P); h_ = grow1(grow1(m)) & M & ~m; shade(e, h_, QUA, 2); xs, ys = [p[0] for p in P], [p[1] for p in P]; u, v = (X - min(xs)) / (max(xs) - min(xs)), (Y - min(ys)) / (max(ys) - min(ys)); t = val(e.w, e.h, 2.2, int(xs[0] * 7 + ys[0])); e.paint(m, .74 + l - .26 * (u * .5 + v) + .16 * (v < .34) - .22 * (u > .74) + .2 * (t - .5), G, CUT, line=G[0]); e.dots([(min(xs) + 2.5, min(ys) + 1.5), (min(xs) + 3.5, min(ys) + 1.5)], 'ffffff')
    for C in ([(9, f - 24), (16, f - 27), (22, f - 33), (31, f - 33), (38, f - 41)], [(19, f - 7), (27, f - 13), (33, f - 14), (40, f - 22), (47, f - 23)], [(50, f - 12), (56, f - 15), (62, f - 12)]):  # thin threads that tie the lumps together
        for (x0, y0), (x1, y1) in zip(C, C[1:]):
            n = int(abs(x1 - x0) + abs(y1 - y0)) + 1
            for k in range(n + 1):
                t = k / n; a, b = px(x0 + (x1 - x0) * t), px(y0 + (y1 - y0) * t)
                if M[b, a] and (a * 7 + b * 3) % 6: e.c[b, a] = rgb(G[3 if a < 36 else 2]); e.c[b + 1, a] = rgb(QUA[1]) if M[b + 1, a] else e.c[b + 1, a]
    lump([(18, f - 37), (23, f - 41), (29, f - 39), (31, f - 32), (26, f - 28), (19, f - 30)]); lump([(33, f - 41), (38, f - 43), (40, f - 37), (35, f - 35)], -.02); lump([(9, f - 24), (14, f - 27), (17, f - 22), (12, f - 19)], .02)
    lump([(24, f - 16), (30, f - 19), (36, f - 16), (35, f - 9), (28, f - 7), (23, f - 11)]); lump([(39, f - 25), (45, f - 27), (47, f - 21), (42, f - 18)], -.12); lump([(14, f - 8), (19, f - 9), (20, f - 4), (15, f - 3)], .0); lump([(53, f - 17), (59, f - 18), (61, f - 11), (55, f - 9)], -.02)
    pebs(e, ((37, f + 1.5, 2.2),), G, G[0]); pebs(e, ((70, f + .5, 1.8),), QUA, QL); tufts(e, ((14, f + 2, 4), (60, f + 2, 4))); return e
def small(e, x, w, h, f, sd, l=0., R=GREY, line=GL, lean=0., cr=1, pits=3):  # a stone you can lift: three planes, a crack
    a = x - w / 2; b = x + w / 2; t = f - h; return rock(e, [([(a, f - h * .25), (a + w * .10, t + h * .36), (a + w * (.34 + lean), t), (a + w * (.66 + lean), t + h * .04), (b - w * .06, t + h * .42), (b, f - h * .12), (b - w * .05, f + 1), (a + w * .03, f + 1)], .44 + l, .16), ([(a + w * .10, t + h * .36), (a + w * (.34 + lean), t), (a + w * (.66 + lean), t + h * .04), (b - w * .16, t + h * .30), (a + w * .58, t + h * .40), (a + w * .30, t + h * .44)], .72 + l, .0), ([(a, f - h * .25), (a + w * .10, t + h * .36), (a + w * .30, t + h * .44), (a + w * .30, f + 1), (a + w * .03, f + 1)], .60 + l, .2), ([(a + w * .58, t + h * .40), (b - w * .16, t + h * .30), (b, f - h * .12), (b - w * .05, f + 1), (a + w * .62, f + 1)], .32 + l, .1)], R, line, sd, .8, [[(a + w * .44, t + h * .45), (a + w * .48, t + h * .68), (a + w * .42, t + h * .86)]] if cr else (), pits)
def rocka():  # on the farm: one stone, higher than wide, a chip has come off
    e = Easel(46, 36); f = 32; small(e, 20, 28, 25, f, 61, .0, lean=-.04); small(e, 36, 12, 9, f + 1, 63, .02, cr=0, pits=1); tufts(e, ((8, f + 2, 4), (29, f + 2, 4))); return e
def rockb():  # two that stand close, the one behind darker
    e = Easel(46, 38); f = 34; small(e, 30, 21, 20, f - 2, 65, -.08, lean=.06); small(e, 17, 23, 26, f, 67, .02, lean=.02); pebs(e, ((31, f + 1.5, 2.1), (41, f, 1.7))); tufts(e, ((7, f + 2, 3), (25, f + 2, 4))); return e
def rockc():  # a low broad one with moss on its back
    e = Easel(46, 32); f = 28; M = small(e, 22, 35, 20, f, 69, .0, lean=.06); moss(e, M, lambda x: f - 12 + 1.8 * np.sin(x * .6) + .01 * (x - 24) ** 2, 23, 4); small(e, 39, 10, 8, f + 1, 71, .0, cr=0, pits=0); tufts(e, ((10, f + 2, 4), (31, f + 2, 4))); return e
def rock1():
    e = Easel(38, 22); f = 18; small(e, 14, 20, 14, f, 73, cr=0, pits=2); small(e, 28, 12, 8, f + 1, 75, -.02, cr=0, pits=0); pebs(e, ((21, f + 2, 1.6),)); tufts(e, ((5, f + 1, 3),)); return e
def rock2():
    e = Easel(36, 20); f = 16; M = small(e, 20, 21, 11, f, 77, .0, lean=.05, cr=0, pits=1); moss(e, M, lambda x: f - 7 + 1.2 * np.sin(x * .8), 27, 3); small(e, 7, 9, 6, f + 1, 79, .03, cr=0, pits=0); pebs(e, ((32, f + .5, 1.6),)); return e
def rock3():
    e = Easel(34, 16); f = 12; small(e, 10, 14, 8, f, 81, .02, cr=0, pits=1); small(e, 24, 10, 6, f - 1, 83, -.02, cr=0, pits=0); pebs(e, ((17, f + 1.5, 1.7), (30, f + 1, 1.5))); return e
SEA = ['1c2038', '303854', '4a5674', '707e96', '9ca8b4', 'ccd4d0', 'f4f8ec']; SL = '101226'; KELP = ['16342c', '265034', '3c7038', '6c9840', 'a0bc50', 'd0dc78', 'f0f4b4']
def drip(e, M, f, wet):  # the sea has stood here: darker and smoother below this line, shells and weed along it
    X, Y = e.grid(); n = val(e.w, e.h, 3, 5); low = M & (Y > wet + (n - .5) * 3); shade(e, low & ~ring(M), SEA, 1); r = np.random.default_rng(3); ys, xs = np.nonzero(M & (np.abs(Y - wet) < 2.4) & ~ring(M))
    for i in r.choice(len(ys), min(6, len(ys)), replace=False): a, b = xs[i] + .5, ys[i] + .5; e.dots([(a, b)], 'f4ecd8'); e.dots([(a + 1, b)], 'c0b4a8'); e.dots([(a, b + 1), (a + 1, b + 1)], SEA[1])
def searock0():  # low and worn round, weed on its back
    e = Easel(52, 38); f = 34; M = rock(e, [([(5, f - 6), (9, f - 19), (19, f - 27), (29, f - 24), (36, f - 12), (38, f + 1), (6, f + 1)], .44, .16), ([(9, f - 19), (19, f - 27), (29, f - 24), (24, f - 17), (15, f - 15)], .72, .0), ([(5, f - 6), (9, f - 19), (15, f - 15), (16, f + 1), (6, f + 1)], .60, .2), ([(24, f - 17), (29, f - 24), (36, f - 12), (38, f + 1), (26, f + 1)], .30, .1)], SEA, SL, 91, .9, [[(19, f - 14), (20, f - 5)]], 4); moss(e, M, lambda x: f - 18 + 2.4 * np.sin(x * .7), 33, 6, KELP); drip(e, M, f, f - 8)
    M = rock(e, [([(32, f - 4), (36, f - 12), (43, f - 14), (48, f - 5), (49, f + 1), (32, f + 1)], .36, .1), ([(36, f - 12), (43, f - 14), (47, f - 7), (41, f - 7)], .70, .0), ([(32, f - 4), (36, f - 12), (41, f - 7), (40, f + 1), (32, f + 1)], .55, .2)], SEA, SL, 93, .7, (), 2); drip(e, M, f, f - 3); return e
def searock1():  # a tooth that the waves have left standing, white where the gulls sit
    e = Easel(48, 48); f = 43; M = rock(e, [([(14, f - 7), (18, f - 24), (26, f - 38), (31, f - 37), (37, f - 20), (42, f + 1), (14, f + 1)], .44, .18), ([(18, f - 24), (26, f - 38), (31, f - 37), (30, f - 29), (25, f - 22)], .74, .0), ([(14, f - 7), (18, f - 24), (25, f - 22), (26, f + 1), (14, f + 1)], .60, .22), ([(30, f - 29), (31, f - 37), (37, f - 20), (42, f + 1), (32, f + 1), (33, f - 14)], .30, .1)], SEA, SL, 95, 1., [[(27, f - 24), (29, f - 15), (26, f - 7)]], 5)
    X, Y = e.grid(); n = val(e.w, e.h, 2, 9); m = M & (Y < f - 31 + (n - .5) * 9) & ~ring(M); e.paint(m, .86 - .2 * (X > 30), ['8c98a8', 'b4bcc4', 'd8dcdc', 'f4f4ec', 'ffffff', 'ffffff', 'ffffff'], CUT, line=None); moss(e, M & (Y > f - 20), lambda x: f - 15 + 2.2 * np.sin(x * .8), 35, 5, KELP); drip(e, M, f, f - 9)
    M = rock(e, [([(4, f - 4), (7, f - 12), (13, f - 14), (18, f - 5), (19, f + 1), (4, f + 1)], .42, .12), ([(7, f - 12), (13, f - 14), (17, f - 7), (11, f - 7)], .72, .0)], SEA, SL, 97, .7, (), 2); drip(e, M, f, f - 4); return e
SNOW = ['5c70a8', '8498c8', 'acc0e4', 'd0e0f4', 'ecf4fc', 'ffffff', 'ffffff']; SNL = '2c3460'
def snow(e, M, low, sd=5, thick=3.5):  # a cushion on a stone: it stands higher than the stone and hangs over its edge in round drops
    h, w = e.a.shape; X, Y = e.grid(); xs = np.nonzero(M.any(0))[0]; top = np.array([np.argmax(M[:, x]) if M[:, x].any() else h for x in range(w)]); n = val(w, h, 3.4, sd); u = (X - xs.min()) / (np.ptp(xs) + 1); arch = np.sqrt(np.clip(1 - (2 * u - 1) ** 2, 0, 1)); m = (Y > top[None, :] - thick * arch) & (Y < low(X) + (n - .5) * 7) & (X > xs.min() - 1) & (X < xs.max() + 1)
    sh = np.roll(np.roll(m, 2, 0), 1, 1) & M & ~m; shade(e, sh, GREY, 2); shade(e, sh, SEA, 2); d = low(X) + (n - .5) * 7 - Y; e.paint(m, .66 - .34 * (u - .35) - .22 * (d < 2.2) + .10 * (Y < top[None, :] + 2) + .08 * (val(w, h, 2.5, sd + 1) - .5), SNOW, CUT, line=None); t = m & ~np.roll(m, 1, 0); rim(e, m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)) | t, SNL) if False else None
    full = e.a.copy(); edge = full & ~(np.roll(full, 1, 0) & np.roll(full, -1, 0) & np.roll(full, 1, 1) & np.roll(full, -1, 1)); rim(e, m | M, SL); return m
def snowrock0():
    e = Easel(56, 42); f = 37; M = rock(e, [([(18, f - 7), (21, f - 20), (31, f - 27), (42, f - 24), (49, f - 12), (51, f + 1), (19, f + 1)], .44, .16), ([(21, f - 20), (31, f - 27), (42, f - 24), (37, f - 15), (28, f - 14)], .72, .0), ([(18, f - 7), (21, f - 20), (28, f - 14), (29, f + 1), (19, f + 1)], .60, .2), ([(37, f - 15), (42, f - 24), (49, f - 12), (51, f + 1), (39, f + 1)], .30, .1)], SEA, SL, 101, .9, [[(32, f - 13), (33, f - 5)]], 4); snow(e, M, lambda x: f - 16 + .018 * (x - 34) ** 2); drip(e, M, f, f - 5)
    M = rock(e, [([(4, f - 4), (7, f - 11), (13, f - 14), (19, f - 9), (22, f + 1), (4, f + 1)], .44, .12), ([(4, f - 4), (7, f - 11), (12, f - 8), (12, f + 1), (4, f + 1)], .58, .2)], SEA, SL, 103, .7, (), 2); snow(e, M, lambda x: f - 8 + .03 * (x - 12) ** 2, 7, 3); drip(e, M, f, f - 3); return e
def snowrock1():
    e = Easel(56, 50); f = 45; M = rock(e, [([(5, f - 7), (9, f - 24), (18, f - 34), (28, f - 34), (36, f - 21), (40, f + 1), (6, f + 1)], .44, .18), ([(9, f - 24), (18, f - 34), (28, f - 34), (27, f - 24), (17, f - 21)], .72, .0), ([(5, f - 7), (9, f - 24), (17, f - 21), (19, f + 1), (6, f + 1)], .60, .22), ([(27, f - 24), (28, f - 34), (36, f - 21), (40, f + 1), (29, f + 1)], .30, .1)], SEA, SL, 105, 1., [[(22, f - 19), (24, f - 11), (21, f - 4)]], 5); snow(e, M, lambda x: f - 22 + .02 * (x - 21) ** 2, 11, 4); drip(e, M, f, f - 7)
    M = rock(e, [([(35, f - 4), (38, f - 13), (45, f - 16), (50, f - 7), (52, f + 1), (35, f + 1)], .40, .12), ([(35, f - 4), (38, f - 13), (43, f - 8), (42, f + 1), (35, f + 1)], .58, .2)], SEA, SL, 107, .7, (), 2); snow(e, M, lambda x: f - 9 + .03 * (x - 43) ** 2, 13, 3); drip(e, M, f, f - 3); return e
ALL = (boulder1, boulder0, boulder2, basalt, goldrock, rocka, rockb, rockc, rock1, rock2, rock3, searock0, searock1, snowrock0, snowrock1)
