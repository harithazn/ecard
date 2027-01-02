# Passion fruit on an arch: fruit wrinkled and dark like old plums, and one flower that looks made by a clockmaker
from green import *
W, H = 58, 74
G = ['0a2e34', '144c3c', '217040', '3a9444', '68bc4c', 'a2dc5e', 'def4a0']; GL = '061f28'
P = ['1c0828', '38103e', '5c1c58', '843070', 'b45488', 'dc8cac', 'fcdce4']; PL = '120418'
def fruit(e, x, y, r, l=0.):
    m = orb(e, x, y, r, P, PL, l, behind=(G,)); inn = m & ~ring(m); rng = np.random.default_rng(int(x * 7 + y)); 
    for _ in range(7): a, b = x + rng.uniform(-.7, .7) * r, y + rng.uniform(-.5, .75) * r; lift(e, [(a, b), (a + 1, b), (a + 2, b + 1)], P, -1, inn); lift(e, [(a, b + 1), (a + 1, b + 1)], P, 1, inn)
    e.at = (x, y - r); e.dots([(x - 1, y - r), (x, y - r), (x + 1, y - r), (x, y - r - 1)], G[4]); e.dots([(x, y - r - 2), (x, y - r - 3)], G[3]); e.at = None
def flower(e, x, y, z):  # ten pale petals, a ring of threads violet and white, and the five-armed heart
    for k in range(10): lf(e, x, y, 10.4 * z, 3 * z, k * 36 + 8, .04 - .12 * np.sin(np.radians(k * 36 + 8)), ['6c7ca0', '98a8c0', 'c0ccd8', 'dfe8ea', 'f2f8f2', 'ffffff', 'ffffff'], '2c3858', None, 0, .7, .5, 1, others=(G, P))
    for k in range(28): a = k * 2 * np.pi / 28; e.dots([(x + np.cos(a) * r, y + np.sin(a) * r) for r in np.arange(2.5, 7.6 * z, .6)], ('7c48c8', 'f0e8ff', '4c2494')[k % 3]); 
    X, Y = e.grid(); m = np.hypot(X - x, Y - y) < 2.9 * z; e.paint(m, .6 - .1 * (Y - y), ['7c9430', 'b8cc4c', 'e4ec88'], [.4, .7]); [e.dots([(x + np.cos(a) * r, y + np.sin(a) * r) for r in (1.6, 2.6, 3.4)], 'f4f0a0') for a in (-1.57, -.31, .94, 2.2, 3.45)]; e.dots([(x, y)], '5c1c58')
@size(.88)
def draw(v=0):
    e = Easel(W, H); s = Side(58, v); pole(e, s.x(12), 14, s.x(11), 73, 2.2); pole(e, s.x(46), 14, s.x(47), 73, 2.2); X, Y = e.grid(); d = np.hypot(X - 29, (Y - 20) * 1.1); m = (np.abs(d - 17.4) < 2.1) & (Y < 20); e.paint(m, .66 - .16 * (d - 17) / -2 * -1 - .1 * (X - 29) / 17, WOOD, [.2, .36, .52, .68, .86], line='28101a')
    for P_ in ([(12, 73), (4, 46), (20, 30), (12, 12), (30, 2)], [(47, 73), (54, 44), (38, 32), (46, 12), (28, 3)], [(13, 30), (28, 40), (45, 28)]): vine(e, curve(s.P(P_), 170), (GL, G[3]))
    def tri(x, y, a, r, l):  # three lobes, the middle one longest
        for d, z in ((-52, .84), (52, .84), (0, 1)): lf(e, s.x(x), y, r * z, r * .4 * z, s.a(a) + d, s.dim(x, l) - .03 * (d * s.s > 0), G, GL, ('saw', 5, .07), .2, .54, .62, 1, .05, 3.2, .2)
    for q in ((20, 12, 70, 12, -.17), (38, 12, 110, 12, -.18), (29, 10, 90, 12, -.17), (15, 42, 30, 11, -.18), (43, 42, 150, 11, -.18), (29, 30, 90, 11, -.18)): tri(*q)
    for q in ((12, 20, 170, 12, .02), (46, 18, 8, 12, -.01), (19, 7, 220, 11.5, .05), (38, 6, -40, 11.5, .02), (10, 44, 160, 11.5, .0), (48, 42, 20, 11.5, -.03), (12, 62, 150, 10.5, -.02), (46, 62, 30, 10.5, -.04)): tri(*q)
    fruit(e, s.x(19), 30, 6, .02); fruit(e, s.x(39.5), 29, 5.8, -.03); fruit(e, s.x(29), 47, 6.5, .01); fruit(e, s.x(16), 52, 5.6, .0); fruit(e, s.x(42), 53, 5.6, -.05)
    for q in ((24, 20, 130, 12, .07), (34, 20, 50, 12, .03), (29, 36, 100, 11, .06), (22, 43, 200, 9.5, .04), (37, 43, -10, 9.5, .01)): tri(*q)
    flower(e, s.x(29), 14, .92); return e
if __name__ == '__main__': main(draw)
