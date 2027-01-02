# Butterfly pea on a small ladder of sticks: each flower a blue wing with a yellow eye, so blue that it looks wet
from green import *
W, H = 52, 74
G = ['0c3038', '174e44', '28744a', '459a50', '78c058', 'b0e06a', 'e0f6a8']; GL = '08202a'
B = ['141050', '20208c', '2c3cc8', '3c64f0', '6c94fc', 'acc8ff', 'f4f8ff']; BL = '0c0838'
def wing(e, x, y, z, a, l=0.):  # one broad petal hanging like a shell, a pale throat, the small keel over it
    lf(e, x, y, 12 * z, 7.4 * z, a, l, B, BL, ('wave', 2, .06), .0, .4, .46, 0, .0, 3, .3, others=(G,), cup=.1); r = np.radians(a); X, Y = e.grid(); u = (X - x) * np.cos(r) + (Y - y) * np.sin(r); w = -(X - x) * np.sin(r) + (Y - y) * np.cos(r); m = ((u - 4.4 * z) / (3.3 * z)) ** 2 + (w / (2.1 * z)) ** 2 < 1; e.c[m] = rgb('f4f8ff'); m2 = ((u - 3.8 * z) / (2.3 * z)) ** 2 + (w / (1.2 * z)) ** 2 < 1; e.c[m2] = rgb('fcd848'); e.dots([(x + np.cos(r) * 2.2 * z, y + np.sin(r) * 2.2 * z)], 'd08c20')
    for d in (-28, 0, 28): q = np.radians(a + d); lift(e, [(x + np.cos(q) * k, y + np.sin(q) * k) for k in np.arange(7.6 * z, 10.4 * z, .5)], B, 1); 
    e.dots([(x - np.cos(r), y - np.sin(r)), (x - np.cos(r) * 2, y - np.sin(r) * 2)], G[3])
@size(.88)
def draw(v=0):
    e = Easel(W, H); s = Side(52, v); pole(e, s.x(14), 5, s.x(13), 73, 2.1); pole(e, s.x(38), 3, s.x(39), 73, 2.1); X, Y = e.grid()
    for y0 in (17, 36, 55): m = (np.abs(Y - y0 - (X - 26) * .05 * s.s) < 1.7) & (X > 8) & (X < 44); e.paint(m, .66 - .2 * (Y - y0) / 1.7 + .1 * np.sin(X * .7), WOOD, [.2, .36, .52, .68, .86], line='28101a')
    for k, (x, y) in enumerate(((13.5, 18), (38.5, 18), (13.5, 37), (38.5, 37), (13.5, 56), (38.5, 56))): e.dots([(s.x(x) - 2, y - 1), (s.x(x) - 1, y), (s.x(x), y + 1), (s.x(x) + 1, y), (s.x(x) + 2, y - 1)], 'f0e0b8')
    for P_ in ([(24, 73), (8, 56), (40, 44), (12, 30), (22, 8)], [(28, 73), (46, 54), (18, 46), (44, 26), (34, 6)]): vine(e, curve(s.P(P_), 160), (GL, G[3]))
    def spray(x, y, a, l, z=1.):
        r = np.radians(s.a(a)); x = s.x(x)
        for k in (0, 1):
            X_, Y_ = x + np.cos(r) * (3 + 5 * k) * z, y + np.sin(r) * (3 + 5 * k) * z
            for d in (-66, 66): lf(e, X_, Y_, 8 * z, 3.7 * z, s.a(a) + d, l, G, GL, None, .15, .5, .6, 1)
        lf(e, x + np.cos(r) * 8 * z, y + np.sin(r) * 8 * z, 9 * z, 4.2 * z, s.a(a), l + .04, G, GL, None, .15, .5, .6, 1)
    for x, y, a, l in ((22, 24, 200, -.16), (30, 26, -30, -.18), (20, 48, 170, -.16), (33, 50, 10, -.18), (26, 62, 100, -.16), (26, 36, 90, -.18)): spray(x, y, a, l)
    for x, y, a, l in ((17, 10, 216, .04), (34, 9, -34, .0), (12, 32, 168, .03), (40, 30, 14, -.01), (14, 52, 150, .0), (38, 54, 32, -.03), (25, 15, -84, .03)): spray(x, y, a, s.dim(x, l))
    for x, y, z, a, l in ((26, 22, 1.0, 84, -.02), (11, 20, .92, 108, .04), (42, 18, .9, 74, -.02), (33, 37, 1.0, 80, .0), (17, 39, 1.04, 100, .04), (43, 42, .84, 70, -.04), (27, 54, 1.0, 90, .02), (9, 58, .78, 104, .02)): wing(e, s.x(x), y, z, s.a(a), l)
    for x, y, a in ((21, 62, 160), (35, 64, 24)): spray(x, y, a, s.dim(x, .04))
    return e
if __name__ == '__main__': main(draw)
