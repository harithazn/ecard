# The banana plant: a trunk of wrapped leaves, long paddles torn by the wind, one heavy hand of fruit and the purple heart under it
from green import *
W, H = 84, 108
G = ['0c343a', '165444', '267c44', '46a446', '7ecc4e', 'baec68', 'ecfaa8']; GL = '08242c'
Y_ = ['6c3c14', 'a86418', 'dc9820', 'f8c430', 'ffe254', 'fff294', 'fffcd8']; YL = '3c1c10'
T = ['2c3c28', '4c5c30', '7c8440', 'acac54', 'd4cc78', 'f0e8a8']
def paddle(e, P, wd, l, tears, seed=0):  # one leaf: the rib bows, the blade hangs down from it on both sides in strips
    Q = np.array(curve(P, 120)); X, Y = e.grid(); D = np.stack([np.hypot(X - x, Y - y) for x, y in Q], -1); i = D.argmin(-1); t = i / 119; tg = np.gradient(Q, axis=0); tg /= np.hypot(*tg.T)[:, None] + 1e-6; w = -(X - Q[i, 0]) * tg[i, 1] + (Y - Q[i, 1]) * tg[i, 0]; al = (X - Q[i, 0]) * tg[i, 0] + (Y - Q[i, 1]) * tg[i, 1]
    R = wd * np.sin(np.pi * np.clip(.1 + .88 * t, 0, 1)) ** .5; f = (t * 11 + np.abs(w) / wd * .9 + seed) % 1; cut = np.zeros_like(R, bool)
    for a, side, dp in tears: cut |= (np.abs(t + np.abs(w) / wd * .06 - a) < .010 + .012 * np.abs(w) / wd) & (np.sign(w) == side) & (np.abs(w) > R * dp)
    m = (np.abs(w) < R * (1 - .07 * np.abs(f - .5) * 2)) & ~cut & (np.abs(al) < 2); up = np.sign(-(-tg[i, 1] * .35 + tg[i, 0] * .9) * np.sign(w)); q = np.abs(w) / np.maximum(R, .5); L = .52 + l + .16 * up - .10 * q * (up < 0) + .05 * q * (up > 0) + .09 * (np.sin(f * np.pi) - .5) - .05 * t; cast(e, m, G, T, by=2); e.paint(m, L, G, CUT, line=GL)
    e.dots([(x, y + 1) for x, y in Q[:-6]], G[2]); e.dots([tuple(p) for p in Q[:-4]], G[6]); e.dots([(x, y - 1) for x, y in Q[:40]], G[5])
def fruit(e, x, y, a, z, l):
    t = np.radians(a); P = [(x, y), (x + np.cos(t) * 5 * z, y + np.sin(t) * 5 * z + 1.5 * z), (x + np.cos(t) * 6.6 * z, y - 4.4 * z)]; Q = curve(P, 30); X, Y = e.grid(); D = np.stack([np.hypot(X - p, Y - q) for p, q in Q], -1); i = D.argmin(-1); w = 2.7 * z * np.interp(i / 29, [0, .2, .7, 1], [.7, 1, .9, .45]); m = D.min(-1) < w; cast(e, m, Y_, G, by=1); q = np.array(Q); d = ((X - q[i, 0]) * .5 + (Y - q[i, 1]) * .8) / w; e.paint(m, .60 - .30 * d + l, Y_, [.14, .28, .42, .58, .76, .94], line=Y_[1]); e.at = Q[-1]; e.dots([Q[-1]], '4c2c18'); e.at = None; return m
def draw0(v=0):
    e = Easel(W, H); s = Side(84, v)
    for P, w, l, T_ in (([(42, 40), (52, 10), (72, 12), (80, 34)], 6.4, -.17, ((.5, 1, .2), (.7, -1, .3), (.78, 1, .2))), ([(42, 40), (34, 6), (14, 8), (5, 30)], 6.4, -.15, ((.46, -1, .2), (.66, 1, .3), (.8, -1, .2))), ([(42, 42), (44, 14), (40, 4), (50, 1)], 5.6, -.12, ((.6, 1, .3),))): paddle(e, s.P(P), w, l, [(a, b * s.s, c) for a, b, c in T_])
    X, Y = e.grid(); c = s.x(42) + s.s * .8 * np.sin(Y / 16); w = 5.2 + 2.2 * np.clip((Y - 40) / 66, 0, 1); m = (Y > 34) & (Y < 107) & (np.abs(X - c) < w); q = (X - c) / w; e.paint(m, .60 - .30 * q - .10 * (np.abs(((q * 1.3 + Y / 60) % 1) - .5) < .1) + .05 * np.sin(Y * .8 + q * 3), T, [.2, .36, .52, .68, .84], line='141f1c')
    for y, a, b in ((52, -4, 3), (66, -2, 5), (79, -6, 1), (91, -1, 6)): lift(e, curve([(c[0, 0] + a, y), (c[0, 0] + (a + b) / 2, y + 3), (c[0, 0] + b, y + 1)], 20), T, -2, thin(m, 1)); 
    for k, (x, y) in enumerate(((-3, 60), (2, 74), (-4, 86), (1, 97), (3, 56))): e.dots([(s.x(42) + x, y), (s.x(42) + x + 1, y), (s.x(42) + x, y + 1)], '6c4a30')
    for P, w, l, T_ in (([(41, 42), (28, 18), (8, 26), (2, 56)], 7, .02, ((.42, -1, .25), (.56, 1, .3), (.7, -1, .2), (.82, 1, .3))), ([(43, 42), (58, 18), (76, 28), (82, 58)], 7, .0, ((.44, 1, .25), (.6, -1, .3), (.72, 1, .2), (.84, -1, .3))), ([(41, 44), (34, 30), (20, 40), (16, 64)], 6, .05, ((.5, -1, .25), (.72, 1, .3)))): paddle(e, s.P(P), w, l, [(a, b * s.s, c) for a, b, c in T_])
    twig(e, curve(s.P([(44, 42), (56, 34), (58, 50), (57, 84)]), 80), 2, (GL, G[2], G[4]), raw=1); hx = s.x(57.5)
    M = np.zeros((e.h, e.w), bool)
    for j, (y, z, n) in enumerate(((56, 1.12, 5), (63, 1.14, 5), (70, 1.04, 5), (76, .86, 3))):
        for k in sorted(range(n), key=lambda k: -abs(k - (n - 1) / 2)): d = (k - (n - 1) / 2) / ((n - 1) / 2); M |= fruit(e, hx + d * 3.4, y, 90 - d * 76, z, .07 - .06 * (d > .2) - .02 * j)
    o = (np.roll(M, 1, 0) | np.roll(M, -1, 0) | np.roll(M, 1, 1) | np.roll(M, -1, 1)) & ~M; e.c[o] = rgb(YL); e.a |= o
    R = ['2c0828', '541040', '842058', 'b43c74', 'd86c94', 'f4a4b8', 'ffe0e0']; lf(e, hx, 82, 15, 5.4, 90, -.02, R, '1c0418', None, 0, .46, .6, 0, others=(G,)); lf(e, hx - 1.4, 82, 13.6, 3.6, 95, .08, R, '1c0418', None, 0, .46, .6, 0)
    paddle(e, s.P([(43, 44), (52, 32), (64, 38), (68, 56)]), 5.2, .03, [(a, b * s.s, c) for a, b, c in ((.5, 1, .25), (.74, -1, .3))]); 
    for P, w in (([(40, 106), (30, 92), (22, 90)], 3.4), ([(46, 107), (54, 97), (62, 98)], 3)): plume(e, s.P(P), (1.4, w, w * .9, .5), G, GL, .02, 40, CUT, 1)
    return e
draw = size(.84)(draw0)
if __name__ == '__main__': main(draw)
