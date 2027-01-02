# The moonfruit: silver sickle leaves, and under them every shape of the moon at once, from thin to full
from green import *
W, H = 58, 70
G = ['1c2454', '2c3c7c', '4460a0', '6c8cc0', '9cb8dc', 'd0e0f4', 'f8fcff']; GL = '0c1030'
M = ['4c5484', '7c88b0', 'acb8d4', 'd4dcec', 'f0f0f4', 'fffdf0', 'ffffff']; D = ['10143c', '1c2458', '2c3878', '404c94']; ML = '181c40'
def moon(e, x, y, r, ph, l=0.):  # ph: how much of it is lit, 0 new, 1 full
    X, Y = e.grid(); m = np.hypot(X - x, Y - y) < r; cast(e, m, G, M, by=2); nx, ny = (X - x) / r, (Y - y) / r; z = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0, 1)); lim = np.sqrt(np.clip(1 - ny ** 2, .01, 1)) * (1 - 2 * ph) * -1; lit_ = nx < lim; L = .60 + .30 * (-.48 * nx - .72 * ny + .5 * z) + l; e.paint(m & ~lit_, .5 - .2 * ny, D, [.34, .5, .66]); e.paint(m & lit_, L, M, [.16, .30, .46, .62, .76, .92]); e.c[ring(m)] = rgb(ML); inn = m & ~ring(m) & lit_
    for a, b, k in ((-.3, .1, .22), (.25, .35, .18), (-.05, -.4, .14), (.35, -.15, .15), (-.45, .5, .12)): c = np.hypot(X - x - a * r, Y - y - b * r) < k * r; lift(e, [(j, i) for i, j in zip(*np.nonzero(c & inn))], M, -1, inn, 1); lift(e, [(x + a * r + k * r * .6, y + b * r + k * r * .8)], M, 1, inn)
    e.at = (x, y - r); e.dots([(x, y - r - q) for q in range(3)], G[4]); e.at = None
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(58, v); ST = (GL, '3c4474', '8c9cc8')
    S_ = lambda P, R, l: plume(e, s.P(P), R, G, GL, -l + .05 * (s.x(P[-1][0]) > 30), 50, [.16, .29, .42, .55, .68, .84], 2)
    for P, l in (([(29, 30), (14, 16), (4, 26)], -.16), ([(29, 30), (44, 14), (54, 24)], -.17), ([(29, 26), (22, 4), (10, 8)], -.15), ([(29, 26), (36, 3), (48, 6)], -.16)): S_(P, (1.4, 4, 3.4, .5), l)
    twig(e, s.P([(29, 70), (27, 48), (30, 24)]), 3, ST)
    for P in ([(28, 50), (18, 34), (10, 36)], [(29, 48), (40, 32), (48, 34)], [(29, 40), (22, 26), (18, 30)], [(29, 40), (36, 26), (40, 30)]): twig(e, s.P(P), 1, ST)
    for P, l in (([(29, 34), (12, 24), (3, 42)], .02), ([(29, 34), (46, 22), (56, 40)], -.01), ([(29, 28), (18, 8), (6, 18)], .04), ([(29, 28), (40, 7), (52, 16)], .01), ([(29, 26), (26, 6), (34, 2)], .06)): S_(P, (1.4, 4.2, 3.6, .5), l)
    for x, y, r, ph, l in ((9.5, 44, 6, .30, .0), (48.5, 43, 6, .42, -.02), (19, 38, 6.4, .64, .03), (39, 38, 6.4, .78, .0), (29, 48, 8.2, 1.0, .03)): moon(e, s.x(x), y, r, ph, l)
    for P, l in (([(29, 32), (20, 22), (14, 34)], .07), ([(29, 32), (38, 21), (44, 32)], .04), ([(29, 30), (28, 20), (23, 36)], .09)): S_(P, (1.4, 3.6, 3, .5), l)
    for x, y in ((6, 56), (51, 55), (40, 58), (17, 54)): stamp(e, s.x(x), y, ['.w.', 'wWw', '.w.'] if x != 40 else ['w'], dict(w='c8d8fc', W='ffffff'))
    return e
if __name__ == '__main__': main(draw)
