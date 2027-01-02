# Ginger: reed stalks with leaves in two rows like a ladder, and the knobby root with its pink shoots lying open
from green import *
W, H = 54, 68
G = ['0e3438', '1a5444', '2c7c46', '4aa248', '84ca52', 'bcea6e', 'ecf8ae']; GL = '08242c'
N = ['5c3414', '945c24', 'c48c3c', 'e4b45c', 'f6d488', 'fce8b4', 'fffae0']; NL = '341a10'
def stalk(e, s, x0, x, y, n, ln, l):
    q = curve(s.P([(x0, 62), ((x0 * 1.2 + x) / 2.2, 38), (x, y)]), 100); twig(e, q, 1, (GL, G[3], 'd0d870'), raw=1)
    for k in range(n):
        t = .30 + .62 * k / (n - 1); X, Y = q[int(t * 99)]; d = (-1) ** k; z = np.sin(np.pi * (.25 + .6 * t)); lf(e, X, Y, ln * z, ln * .2, -90 + d * (64 - 20 * t), l + (.03 if d < 0 else -.05) + .05 * t, G, GL, None, .55, .5, .7, 1)
    X, Y = q[-1]; lf(e, X, Y + 1, ln * .6, ln * .13, -90 + 8 * s.s * (1 if x > 27 else -1), l + .05, G, GL, None, .1, .5, .7, 1)
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(54, v); earth(e, 4, 50, 60, 10, 5)
    for x0, x, y, n, ln, l in ((22, 14, 15, 6, 17, -.15), (32, 41, 14, 6, 17, -.17)): stalk(e, s, x0, x, y, n, ln, l)
    for x0, x, y, n, ln, l in ((27, 27, 7, 7, 18, .0), (17, 7, 27, 5, 16, .04), (36, 47, 26, 5, 16, .0), (22, 19, 22, 6, 17, .09), (32, 35, 23, 6, 17, .06)): stalk(e, s, x0, x, y, n, ln, l)
    X0 = s.x(27); K = [(-12, 1, 5.4, 4.4), (-5, -1.4, 6, 5.2), (2.6, .6, 6.4, 5.4), (10.4, -.8, 5.6, 4.7), (-9.4, -5.4, 3.6, 3.9), (6.4, -6, 3.7, 4.2), (14.6, 3, 3.9, 3.4), (-1, 4.6, 4.6, 3.6)]; f = grow(1.8, *[ball((X0 + a * s.s, 57 + b, 0), (c, d, 4.6)) for a, b, c, d in K]); m = orb(e, X0, 57, 5, N, NL, .04, behind=(G, EARTH), f=f, hi=0); inn = m & ~ring(m); X, Y = e.grid()
    for a, b, c, d in K:  # rings round every knob
        for k in (-.3, .35): lift(e, [(X0 + (a + c * k + .8 * np.cos(t)) * s.s, 57 + b + d * .9 * np.sin(t)) for t in np.linspace(-1.1, 1.1, 20)], N, -1, inn)
    for a, b in ((-9.4, -9.2), (6.4, -10)): e.at = (X0 + a * s.s, 57 + b); e.dots([(X0 + a * s.s + i, 57 + b + j) for i, j in ((-1, 1), (0, 1), (1, 1), (0, 0), (0, -1), (1, 0))], 'f08ca0'); e.dots([(X0 + a * s.s, 57 + b - 1), (X0 + a * s.s, 57 + b)], 'fcc8cc'); e.at = None
    for x, y in ((10, 64), (43, 63), (24, 66)): e.dots([(x, y)], EARTH[4]); e.dots([(x + 1, y)], EARTH[1])
    return e
if __name__ == '__main__': main(draw)
