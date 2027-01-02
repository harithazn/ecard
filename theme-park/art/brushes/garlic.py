# Garlic: a fat white head half out of the earth, violet streaks running up to its neck, flat straps that fold over
from green import *
W, H = 46, 56
G = ['0e3a40', '1a5a50', '2e8058', '52a862', '8acc70', 'c0e68a', 'ecf8c4']; GL = '08262e'
C = ['5c3c5c', '8c6c88', 'b8a0b4', 'dccdd4', 'f2e9e6', 'fffaf2', 'ffffff']; CL = '2e1830'
def head(e, x, y, r, light=0.):
    f = grow(4, ball((x, y, 0), (r, r * .8, r)), ball((x - r * .5, y + r * .12, r * .3), (r * .56, r * .7, r * .5)), ball((x + r * .5, y + r * .14, r * .3), (r * .56, r * .7, r * .5)), limb((x, y - r * .4, 0), (x, y - r * 1.35, 0), r * .5, r * .2)); m, N = model(W, H, f, 0, 14); cast(e, m, EARTH, G); e.paint(m, lit(N, .14, .16) + light, C, [.18, .34, .50, .66, .82, .95], line=CL); inn = m & ~ring(m)
    for k, d in ((-.78, -1), (-.36, -1), (.05, -1), (.42, -1), (.8, -1)): q = curve([(x + k * .18 * r, y - r * 1.2), (x + k * .5 * r, y - r * .5), (x + k * 1.15 * r, y - r * .1), (x + k * .8 * r, y + r * .75)], 70); lift(e, q, C, d, inn); e.dots([p for p in q[14:34:2] if inn[px(p[1]) - 1, px(p[0]) - 1]], 'b884b4')
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(46, v); B = lambda P, R, l: plume(e, s.P(P), R, G, GL, l + .06 * (s.x(P[-1][0]) > 24), 50, [.2, .33, .46, .6, .74, .9], 1)
    earth(e, 4, 42, 49, 9, 3)
    for P, R, l in (([(23, 30), (17, 12), (11, 3)], (1.6, 2.4, 2, .5), .14), ([(23, 30), (30, 14), (36, 5)], (1.6, 2.4, 2, .5), .16), ([(22, 30), (12, 14), (3, 21)], (1.8, 2.6, 2.3, .5), .06), ([(24, 30), (36, 14), (44, 22)], (1.8, 2.6, 2.3, .5), .08), ([(23, 32), (22, 14), (25, 1)], (2, 2.8, 2.2, .5), .0), ([(22, 33), (16, 22), (9, 32)], (2, 2.6, 2.2, .5), -.04), ([(24, 33), (31, 22), (38, 33)], (2, 2.6, 2.2, .5), -.02)): B(P, R, l)
    head(e, s.x(23), 42, 9.6); earth(e, 9, 38, 52, 5, 6); earth(e, 3, 15, 50, 4, 8); earth(e, 32, 44, 50, 4, 9); return e
if __name__ == '__main__': main(draw)
