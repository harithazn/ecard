# The clockwork melon: a round brass fruit with seams and screws, a dial where the sun falls on it, and one piece of its shell open on the wheels inside
from green import *
W, H = 62, 50
G = ['1c2c34', '2c4c44', '4c7050', '78985c', 'a8bc70', 'd4dc98', 'f4f4cc']; GL = '101a26'
M = ['3c1c14', '6c381c', 'a06020', 'd08c2c', 'f0b848', 'fcdc80', 'fff6cc']; ML = '240e10'; D = ['a89878', 'd8c8a0', 'f4ecd0', 'fffcf0']
def gear(e, x, y, r, n, R, line, ph=0., l=0.):
    X, Y = e.grid(); d = np.hypot(X - x, Y - y); th = np.arctan2(Y - y, X - x); m = d < r + 1.3 * (np.cos(th * n + ph) > 0); e.paint(m, .58 - .06 * (X - x) - .09 * (Y - y) + l, R, [.14, .3, .46, .62, .78, .94], line=line); h = d < r * .34; e.c[h] = rgb(line); e.c[(d < r * .7) & (d > r * .34) & (np.abs(np.cos(th * 2 + ph)) > .86)] = rgb(R[1])
@size(.94)
def draw(v=0):
    e = Easel(W, H); s = Side(62, v)
    L = lambda x, y, r, a, l: broad(e, s.x(x), y, r, s.a(a), G, GL, .7, 5, .28, s.dim(x, l), e.a.copy(), G, True, G[6], .05, 1)
    vine(e, curve(s.P([(6, 44), (16, 34), (30, 42), (44, 34), (57, 44)]), 80), (GL, G[3]))
    for q in ((12, 32, 12, 200, -.12), (51, 31, 12, -20, -.15), (20, 20, 10, 230, -.12), (43, 19, 10, -50, -.14)): L(*q)
    cx, cy = s.x(31), 29; f = ball((cx, cy, 0), (19, 16, 16)); m = orb(e, cx, cy, 16, M, ML, .0, behind=(G,), f=f, hi=0, tall=18, cuts=[.16, .30, .46, .64, .82, .97]); inn = m & ~ring(m); X, Y = e.grid(); u = (X - cx) / 19; z = np.sqrt(np.clip(1 - ((Y - cy) / 16) ** 2, .02, 1)); k = np.clip(u / z, -1, 1)
    for p in (-.82, -.46, .12, .58, .9):  # seams with a light edge, each held by small screws
        sm = inn & (np.abs(k - p) < .035 + .01 * abs(p)); lift(e, [(j, i) for i, j in zip(*np.nonzero(sm))], M, -2, inn, 1); lift(e, [(j + 1, i) for i, j in zip(*np.nonzero(sm)) if not sm[i, min(e.w - 1, j + 1)]], M, 1, inn, 1)
        for yy in (-9, -2, 5, 11): x = cx + 19 * (p + .12) * np.sqrt(1 - (yy / 16) ** 2); y = cy + yy; (e.has(x, y) and abs(p) < .8) and (setattr(e, 'at', (x, y)), e.dots([(x, y)], M[6]), e.dots([(x + 1, y + 1)], M[0]), setattr(e, 'at', None))
    dx, dy = cx - 6.5, cy - 3; d = np.hypot(X - dx, (Y - dy) * 1.02); e.paint(d < 8.4, .7 - .05 * (X - dx) - .06 * (Y - dy), M, [.14, .3, .46, .64, .82, .97], line=ML); e.paint(d < 6.7, .74 - .03 * (X - dx) - .04 * (Y - dy), D, [.45, .6, .85], line=M[1])  # the dial
    for k_ in range(12): a = k_ * np.pi / 6; e.dots([(dx + np.cos(a) * 5.2, dy + np.sin(a) * 5.2)], '4c2c20' if k_ % 3 == 0 else 'a88c68')
    h = -1.0 if not v else -2.3; e.path([(dx, dy), (dx + np.cos(h) * 4.4, dy + np.sin(h) * 4.4)], '2c1820'); e.path([(dx, dy), (dx + 2.8, dy + 1.6)], 'b02c2c'); e.dots([(dx, dy)], '2c1820')
    gx, gy = cx + 8.6, cy + 5.4; hole = (((X - gx) / 7.6) ** 2 + ((Y - gy) / 7) ** 2 < 1) & inn; e.paint(hole, .2 + 0 * X + .04 * (Y - gy), ['180a10', '2c141a', '44242a'], [.14, .4], line=ML); keep = (e.c.copy(), e.a.copy()); S_ = ['2c3444', '54607c', '8c9cb4', 'bccad8', 'e4eef4', 'ffffff', 'ffffff']
    gear(e, gx - 2.4, gy + .6, 3.5, 8, M, ML, 0, .1); gear(e, gx + 3.4, gy - 2.2, 2.6, 7, S_, '141828', 1); gear(e, gx + 2.6, gy + 4, 2.3, 7, M, ML, .5, .05); out = ~hole; e.c[out] = keep[0][out]; e.a = keep[1]; rim = ring(hole); e.c[rim] = rgb(ML); up = np.roll(rim, 1, 0) & ~hole & inn & (Y > gy); e.c[up] = rgb(M[5])
    for a, b in ((0, 0), (1, 0), (2, 0), (0, 1), (1, -1)): e.at = (cx - 12, cy - 11); e.dots([(cx - 12 + a, cy - 11 + b)], M[6]); e.at = None
    twig(e, curve([(cx, 14), (cx + 1, 9), (cx + 4 * s.s, 6)], 20), 2, (ML, M[1], M[3]), raw=1); kx, ky = cx + 5 * s.s, 5.5; d = np.hypot(X - kx, Y - ky); e.paint((d < 4) & (d > 1.5), .6 - .07 * (X - kx) - .1 * (Y - ky), M, [.14, .3, .46, .62, .8, .95], line=ML)  # the key to wind it
    for q in ((9, 42, 11, 168, .03), (53, 42, 11, 12, .0), (22, 44, 9.6, 140, .05), (40, 45, 9, 40, .02)): L(*q)
    return e
if __name__ == '__main__': main(draw)
