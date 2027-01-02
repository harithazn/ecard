# Hibiscus: five wide crumpled petals, a dark throat and the long pollen brush that points at you. One bud for tomorrow
from green import *
W, H = 56, 60
G = ['0a3034', '14503c', '217840', '3a9e46', '6cc650', 'a8e264', 'e0f6a6']; GL = '06212a'
R = ['5c0828', '98102c', 'd42034', 'f44440', 'ff7a5c', 'ffb090', 'ffe4cc']; RL = '3c041c'
def flower(e, x, y, z, tilt, l=0.):
    for k in (1, 4, 0, 2, 3): a = tilt + k * 72; lf(e, x, y, 13.5 * z, 7.6 * z, a, l + .03 - .07 * np.sin(np.radians(a)) - .04 * (np.cos(np.radians(a)) > .3), R, RL, ('wave', 2.4, .08), .12, .84, .44, 1, .14, 3.2, .1, others=(G,), cup=-.04)
    X, Y = e.grid(); d = np.hypot(X - x, Y - y); th = np.arctan2(Y - y, X - x); m = (d < 4.6 * z + 1.4 * z * np.cos(5 * (th - np.radians(tilt)))) & e.a; shade(e, m, R, 3, '3c041c'); Q = curve([(x, y), (x + 3 * z, y + 2 * z), (x + 7.4 * z, y + 6.4 * z)], 30); e.dots([(a, b + 1) for a, b in Q], 'a84820'); e.dots(Q, 'ffdc8c')
    for i in (14, 18, 22, 26, 29): a, b = Q[i]; e.dots([(a - 1, b), (a + 1, b - 1)], 'ffec6c'); e.dots([(a + 1, b + 1)], 'e09828')
    a, b = Q[-1]; e.dots([(a + 1, b), (a, b + 1), (a + 1, b + 1)], 'd02840'); e.dots([(a + 1, b)], 'ff8c8c')
@size(.9)
def draw(v=0):
    e = Easel(W, H); s = Side(56, v)
    L = lambda x, y, ln, a, l: lf(e, s.x(x), y, ln, ln * .46, s.a(a), s.dim(x + 7 * np.cos(np.radians(a)), l), G, GL, ('saw', 5.4, .13), .25, .5, .66, 1, .10, 3.6, .2)
    for q in ((20, 24, 15, 210, -.17), (36, 24, 15, -30, -.18), (28, 20, 15, -96, -.16), (16, 38, 15, 184, -.18), (40, 38, 15, -4, -.19), (24, 44, 14, 130, -.2), (34, 44, 14, 50, -.2), (28, 34, 15, 90, -.2)): L(*q)
    for P in ([(28, 60), (24, 46), (14, 30)], [(28, 60), (33, 46), (42, 30)], [(28, 60), (28, 40), (26, 18)]): twig(e, s.P(P), 2, ('1c1020', '5c3430', '94644a'))
    for q in ((13, 30, 14, 200, .01), (43, 30, 14, -18, -.01), (18, 18, 14, 226, .04), (37, 17, 14, -44, .01), (27, 13, 13, -104, .05), (12, 42, 13.5, 166, .0), (44, 42, 13.5, 14, -.03), (20, 48, 13, 146, .02), (36, 48, 13, 34, -.01), (28, 50, 12, 92, .03)): L(*q)
    flower(e, s.x(40), 21, .84, 20 if not v else 60, -.04); flower(e, s.x(15), 26, .92, -14, .03); flower(e, s.x(31), 39, 1.06, 34 if not v else -6, .02)
    lf(e, s.x(27), 15, 9, 3.4, s.a(-80), .0, R, RL, None, .1, .5, .5, 1, others=(G,)); lf(e, s.x(27), 16, 5, 2.4, s.a(-110), .0, G, GL, None, 0, .5, .6, 0); lf(e, s.x(27.5), 16, 5, 2.4, s.a(-60), .0, G, GL, None, 0, .5, .6, 0)
    for q in ((22, 34, 10, 176, .06), (43, 33, 10, 40, .0), (18, 40, 10, 120, .05)): L(*q)
    return e
if __name__ == '__main__': main(draw)
