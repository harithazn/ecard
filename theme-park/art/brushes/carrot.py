# Carrots pushing out of the earth: cracked soil, orange shoulders with rings, tops as fine as feathers
from flesh import *
W, H = 50, 56
G = ['0e3a30', '1c5c34', '35843a', '5cac3c', '92cf46', 'c6ea6a', 'eefaa8']; GL = '082c28'
C = ['5c1a18', '94301a', 'cc521a', 'f0781e', 'fc9a38', 'ffc06a', 'ffe6b4']; CL = '3c101c'
S_ = ['24141c', '3c2226', '583430', '78503c', '98704e']
def fern(e, P, ln, light=0., seed=0, step=3.3):  # a feather of green: side twigs in pairs, one dot of dark air between each and the next, longest a third of the way up
    Q = np.array(curve(P, 200)); D = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]); tot = D[-1]; tw = []; rng = np.random.default_rng(seed)
    for k, s0 in enumerate(np.arange(tot * .16, tot - 1, step)):
        i = int(np.searchsorted(D, s0)); i = min(i, 198); q = Q[min(199, i + 6)] - Q[max(0, i - 6)]; a = np.arctan2(q[1], q[0]); f = s0 / tot; l = ln * np.sin(np.pi * (.22 + .74 * f)) ** .8 * rng.uniform(.9, 1.1)
        for s in (-1, 1):
            b_ = a + s * np.radians(50 - 14 * f); d = np.array((np.cos(b_), np.sin(b_))); tw.append((Q[i] + s * np.array((-q[1], q[0])) / np.hypot(*q) * .4, d, l, -(d[0] * .6 + d[1] * .5) + .25 * -s * np.sign(np.cos(a) + .01) * 0))
    M = np.zeros((e.h, e.w), bool); N = []
    for o, d, l, up in tw:
        pts = [tuple((o + d * t + np.array((0, .10 * t * t / l))).astype(float)) for t in np.arange(0, l, .4)]; pix = list(dict.fromkeys((px(x) - 1, px(y) - 1) for x, y in pts)); N.append((pix, up))
        for x, y in pix:
            for dx, dy in ((0, 0), (0, 1)):
                if 0 <= x + dx < e.w and 0 <= y + dy < e.h: M[y + dy, x + dx] = True
    sp = [(px(x) - 1, px(y) - 1) for x, y in Q]; [M.__setitem__((min(e.h - 1, max(0, y)), min(e.w - 1, max(0, x))), True) for x, y in sp]
    o = np.roll(M, 1, 0) | np.roll(M, -1, 0) | np.roll(M, 1, 1) | np.roll(M, -1, 1); o &= ~M; free = o & ~e.a; e.c[o & e.a] = rgb(G[0]); e.c[free] = rgb(GL); e.a |= o
    def put(x, y, k):
        if 0 <= x < e.w and 0 <= y < e.h: e.c[y, x] = rgb(G[int(np.clip(k, 0, 6))]); e.a[y, x] = True
    for pix, up in N:
        g = 3 + round(light * 10 + up * 1.1); n = len(pix)
        for j, (x, y) in enumerate(pix): put(x, y + 1, g - 2)
        for j, (x, y) in enumerate(pix): put(x, y, g + (1 if j > n * .55 else 0) + (1 if j >= n - 2 else 0) - (1 if j < 2 else 0))
    for j, (x, y) in enumerate(sp): put(x, y, 5 if j > 90 else 4)
def root(e, x, y, r, ln, light=0.):  # shoulders round, body dives into the earth; rings are short cuts, lit below
    f = grow(5, ball((x, y + 1, 0), (r, r * .86, r)), limb((x, y + 2, 0), (x + .5, y + ln + 6, 0), r * .92, r * .5)); m, N = model(W, H, f, 0, 10); X, Y = e.grid(); m &= Y < y + ln; L = lit(N, .12, .1) + light; e.paint(m, L, C, [.16, .32, .48, .66, .84, .97], line=CL); inn = m & ~ring(m)
    for k, (yy, a, b) in enumerate(((y + 1.5, -.8, -.1), (y + 4.5, .05, .85), (y + 7.5, -.75, .1), (y + 10.5, .1, .7), (y + 13.5, -.6, .0))):
        pts = [(px(x + r * (a + (b - a) * t)), px(yy + .9 * np.sin(np.pi * t))) for t in np.linspace(0, 1, 14)]; lift(e, pts, C, -1, inn, 1); lift(e, [(p, q + 1) for p, q in pts], C, 1, inn, 1)
    top = [(x + dx, y - r * .62 + dy) for dx, dy in ((-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (-1, -1), (0, -1), (1, -1))]; e.at = (x, y - r * .62); e.dots(top, G[1]); e.dots(top[:3], G[3]); e.at = None
    hx, hy = px(x - r * .5), px(y - r * .1); lift(e, [(hx, hy), (hx + 1, hy), (hx, hy + 1), (hx, hy + 2)], C, 1, inn, 1)
def earth(e, x0, x1, y, h, seed=2):
    X, Y = e.grid(); c, w = (x0 + x1) / 2, (x1 - x0) / 2; top = y - h * .55 * np.sqrt(np.clip(1 - ((X - c) / w) ** 2, 0, 1)) + .9 * np.sin(X * 1.1 + seed) + .5 * np.sin(X * 2.7); m = (Y > top) & (Y < y + h * .5 * np.sqrt(np.clip(1 - ((X - c) / w) ** 2, 0, 1)) + .6 * np.sin(X * 1.7)) & (np.abs(X - c) < w); L = .72 - .13 * (Y - top) + .2 * np.random.default_rng(seed).uniform(-1, 1, (e.h, e.w)); e.paint(m, L, S_, [.16, .36, .58, .8], line='180c14'); return m
@size(.92)
def draw(v=0):
    e = Easel(W, H); mx = lambda x: 50 - x if v else x; M = lambda P: [(mx(x), y) for x, y in P]; d = lambda P, l: l - .1 * (mx(P[-1][0]) > 26)
    def tops(F):
        for P, n, l, s in F: fern(e, M(P), n, d(P, l), s)
    earth(e, 3, 47, 49, 9, 2)
    tops([([(25, 36), (18, 22), (9, 14)], 8, -.16, 3), ([(26, 36), (33, 22), (42, 15)], 8, -.16, 4), ([(26, 34), (29, 20), (21, 4)], 8.4, -.1, 5)])
    tops([([(12, 42), (8, 33), (3, 27)], 5.6, -.06, 6), ([(39, 42), (43, 34), (47, 28)], 5.6, -.04, 9)])
    root(e, mx(11.5), 42, 4.6, 9, .02 if not v else -.04); root(e, mx(39.5), 42.5, 4.4, 8, -.04 if not v else .02)
    tops([([(24, 37), (15, 30), (10, 22)], 7, .02, 10), ([(27, 37), (36, 31), (40, 23)], 7, .02, 11), ([(25, 37), (22, 27), (27, 13)], 7.4, .08, 12)])
    root(e, mx(25.3), 37, 6.8, 15, .0); earth(e, 15, 36, 51.5, 5, 5); earth(e, 4, 19, 51, 4, 7); earth(e, 31, 46, 51, 4, 9)
    for x, y in ((18, 51), (31, 50), (9, 51), (40, 52)): e.dots([(x, y)], S_[4]); e.dots([(x + 1, y), (x, y + 1)], S_[1])
    return e
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(1).image()], sys.argv[1], 11)
