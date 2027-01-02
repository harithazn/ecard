# Lavender: a grey-green cushion of needles, and out of it spikes that lean every way, each made of little whorls
from green import *
W, H = 50, 56
G = ['20404a', '36605e', '558470', '7ea884', 'a8cc98', 'd0e8b4', 'f0f8d8']; GL = '142c38'
F = ['2c1660', '4c2c94', '7448c4', '9c72e4', 'c4a2f8', 'e6d2ff', 'faf4ff']; FL = '1c0c44'
def spike(e, x0, y0, x, y, n, z, light):
    q = curve([(x0, y0), (x0 + (x - x0) * .35, (y0 + y) / 2), (x, y)], 60); e.dots([(a + 1, b) for a, b in q], GL); e.dots(q, G[3]); d = np.array(q[-1]) - np.array(q[-14]); d = d / np.hypot(*d); nr = np.array((-d[1], d[0])); X, Y = e.grid(); M = np.zeros((e.h, e.w), bool)
    for k in range(n):  # from the lowest whorl up to the tip
        c = np.array((x, y)) - d * ((n - 1 - k) * 2.9 - 1) * z; w = z * (2.9 - 1.6 * (k / n) ** 1.5)
        for s in (1, -1, 0):
            o = c + nr * s * w * .55 + d * (0 if s else .9); u, t = (X - o[0]), (Y - o[1]); m = np.hypot(u / (w * .52), t / (1.75 * z)) < 1; M |= m; e.paint(m, .58 + light - .14 * u / w - .2 * t / 1.7 - .08 * (s * nr[0] > 0) + .05 * k / n, F, CUT)
        e.dots([(c[0] - w * .5, c[1] + 1.6 * z), (c[0], c[1] + 2 * z), (c[0] + w * .5, c[1] + 1.6 * z)], F[1])
    o = (np.roll(M, 1, 0) | np.roll(M, -1, 0) | np.roll(M, 1, 1) | np.roll(M, -1, 1)) & ~M; e.c[o] = rgb(FL); e.a |= o
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(50, v); N = lambda P, w, l: plume(e, s.P(P), (w, w, w * .8, .4), G, GL, l + .06 * (s.x(P[-1][0]) > 26), 30, [.18, .32, .46, .6, .74, .9], 1)
    for x0, x, y, n, l in ((22, 15, 17, 5, -.14), (28, 36, 18, 5, -.16), (25, 27, 13, 5, -.12)): spike(e, s.x(x0), 48, s.x(x), y, n, .9, l)
    for x, y, w, l in ((6, 30, 1.8, .18), (14, 25, 1.8, .18), (23, 23, 1.8, .18), (31, 24, 1.8, .18), (40, 28, 1.8, .18), (46, 34, 1.8, .18)): N([(25 + (x - 25) * .2, 54), (25 + (x - 25) * .7, 44), (x, y)], w, l)
    for x0, x, y, n, l in ((20, 6, 23, 6, .03), (30, 44, 24, 6, -.02), (23, 20, 15, 7, .05), (27, 32, 15, 7, .01)): spike(e, s.x(x0), 50, s.x(x), y, n, 1.06, s.dim(x, l, .04))
    for k, (x, y, l) in enumerate(((4, 40, .04), (10, 33, .0), (17, 31, .04), (24, 29, .0), (30, 32, .03), (38, 32, .0), (45, 39, .04), (8, 44, -.05), (15, 40, -.02), (21, 37, -.06), (27, 38, -.03), (34, 40, -.05), (41, 44, -.02), (12, 49, -.07), (19, 45, -.05), (30, 46, -.06), (37, 49, -.05))): N([(25 + (x - 25) * .25, 55), (25 + (x - 25) * .75, 49), (x, y)], 1.9, l)
    spike(e, s.x(24), 50, s.x(13), 27, 5, 1, .05); spike(e, s.x(27), 50, s.x(38), 28, 5, 1, -.01); return e
if __name__ == '__main__': main(draw)
