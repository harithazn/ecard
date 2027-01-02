# Peanuts: small round leaves in fours, yellow flowers, and in the opened earth the nuts still hanging on their strings
from green import *
W, H = 52, 44
G = ['0e3430', '1e543a', '347c40', '58a446', '92cc54', 'c6ea74', 'f0f8b4']; GL = '0a2428'
N = ['4c2814', '7c4a22', 'ac7434', 'd09c50', 'e8c078', 'f8dca4', 'fff4d4']; NL = '2c1610'
def nut(e, x, y, z, a, l=0.):  # two rooms with a waist, a net of cracks over both
    t = np.radians(a); d = np.array((np.cos(t), np.sin(t))) * 3.9 * z; f = grow(2.2 * z, ball((x - d[0], y - d[1], 0), (4.3 * z, 4.1 * z, 4 * z)), ball((x + d[0], y + d[1], 0), (4.7 * z, 4.4 * z, 4 * z))); m = orb(e, x, y, 4 * z, N, NL, l, behind=(G, EARTH), f=f, hi=0, back=1); inn = m & ~ring(m); X, Y = e.grid(); u = ((X - x) * d[0] + (Y - y) * d[1]) / (3.9 * z); w = (-(X - x) * d[1] + (Y - y) * d[0]) / (3.9 * z); g = (np.abs((u / 2.7) % 1 - .5) < .2) ^ (np.abs((w / 2.5) % 1 - .5) < .18); lift(e, [(j, i) for i, j in zip(*np.nonzero(inn & g & ((X + Y).astype(int) % 2 == 0)))], N, -1, inn, 1); e.at = (x - 5 * z, y - 2 * z); e.dots([(x - d[0] - 1.6 * z, y - d[1] - 1.8 * z), (x - d[0] - .6 * z, y - d[1] - 1.8 * z)], N[6]); e.at = None
def bloom(e, x, y): stamp(e, x, y, ['.yYy.', 'yYYYy', 'yYoYo', '.yoy.', '..o..'], dict(y='f0b020', Y='ffe060', o='b8741c'))
@size(.94)
def draw(v=0):
    e = Easel(W, H); s = Side(52, v); earth(e, 3, 49, 37, 11, 6)
    def four(x0, y0, x, y, r, a, l):
        x, x0 = s.x(x), s.x(x0); A = np.radians(s.a(a)); twig(e, [(x0, y0), (x, y)], 1, (GL, G[2], G[4]), 30)
        for k, d in ((0, -62), (0, 62), (5, -30), (5, 30)): lf(e, x + np.cos(A) * k * .8, y + np.sin(A) * k * .8, r, r * .5, s.a(a) + d, s.dim(x, l) - .04 * (d * s.s > 0), G, GL, None, .06, .76, .48, 1, .0)
    for q in ((26, 30, 17, 18, 8, 216, -.16), (26, 30, 36, 18, 8, -36, -.18), (26, 30, 26, 14, 8, -92, -.14), (26, 30, 13, 26, 8, 184, -.18), (26, 30, 39, 26, 8, -4, -.18)): four(*q)
    for q in ((26, 30, 12, 17, 8.2, 206, .02), (26, 30, 40, 17, 8.2, -26, -.01), (26, 30, 20, 11, 8.2, 244, .05), (26, 30, 33, 11, 8.2, -62, .02), (26, 30, 9, 27, 8, 172, .0), (26, 30, 43, 27, 8, 8, -.03)): four(*q)
    for a, b in (((24, 30), (14, 37)), ((27, 30), (27, 37)), ((29, 30), (40, 36))): e.dots(curve(s.P([a, ((a[0] + b[0]) / 2 + 2, 32), b]), 40), 'd8b880')
    nut(e, s.x(13), 37, .92, s.a(18), .02); nut(e, s.x(40), 36.5, .9, s.a(-22), -.05); nut(e, s.x(27), 37.5, 1.08, s.a(-6), .03)
    for q in ((26, 30, 20, 22, 8.2, 160, .05), (26, 30, 32, 22, 8.2, 22, .02), (26, 30, 26, 19, 8.6, -88, .08)): four(*q)
    for x, y in ((16, 23), (35, 15), (28, 26)): bloom(e, s.x(x), y)
    return e
if __name__ == '__main__': main(draw)
