# Soybeans: a stiff little bush, three round leaves on each stalk, and furry pods in bunches close to the stem, some of them already gold
from green import *
W, H = 50, 56
G = ['123436', '20543e', '387a42', '5ea048', '94c856', 'c8e874', 'f2f8b8']; GL = '0a2428'
K = ['2c4020', '4c6828', '7c9838', 'acc452', 'd4e47c', 'f0f6ae', 'fffede']; Q_ = ['5c3c14', '8c6420', 'bc9030', 'e0b848', 'f4d878', 'fcecac', 'fffad8']; KL = '1c2416'
def pod(e, x, y, ln, a, R, l=0.):  # three beans swell under the skin
    t = np.radians(a); d = np.array((np.cos(t), np.sin(t))); n = np.array((-d[1], d[0])); P = [(x + d[0] * ln * k + n[0] * 1.2 * np.sin(k * 3), y + d[1] * ln * k + n[1] * 1.2 * np.sin(k * 3)) for k in (.22, .5, .78)]; f = grow(1.3, *[ball((*p, 0), (r, r, r)) for p, r in zip(P, (2.9, 3.3, 2.8))], limb((x, y, 0), (*P[0], 0), .9, 1.6), limb((*P[2], 0), (x + d[0] * ln, y + d[1] * ln, 0), 1.6, .6)); m = orb(e, x, y, 3, R, KL, l, behind=(G, K, Q_), f=f, hi=0, back=1, cuts=[.16, .30, .46, .64, .82, .96])
    for p in P: e.at = p; e.dots([(p[0] - 1.1, p[1] - 1.2)], R[6]); e.at = None
@size(.94)
def draw(v=0):
    e = Easel(W, H); s = Side(50, v)
    def three(x0, y0, x, y, r, a, l):
        x, x0 = s.x(x), s.x(x0); twig(e, [(x0, y0), ((x + x0) / 2, min(y, y0)), (x, y)], 1, (GL, G[2], G[4]), 40)
        for d, z in ((-78, .9), (78, .9), (0, 1.05)): lf(e, x, y, r * z, r * .5 * z, s.a(a) + d, s.dim(x, l) - .05 * (d * s.s > 0), G, GL, None, .15, .44, .72, 1, .12, 3.2, .2)
    for q in ((25, 32, 15, 20, 11, 210, -.14), (25, 32, 35, 20, 11, -30, -.16), (25, 40, 12, 34, 11, 180, -.16), (25, 40, 38, 34, 11, 0, -.17)): three(*q)
    twig(e, s.P([(25, 56), (24, 38), (26, 14)]), 2, (GL, '5c7434', 'a4b84c'))
    for q in ((25, 30, 10, 17, 11, 206, .04), (25, 30, 41, 16, 11, -26, .01), (25, 22, 24, 12, 10.5, -112, .06)): three(*q)
    for x, y, ln, a, R, l in ((22, 29, 15, 128, K, .02), (28, 29, 15, 54, K, -.03), (20, 38, 15, 118, K, .03), (31, 38, 15, 64, Q_, -.02), (25, 30, 15, 96, Q_, .02), (16, 35, 14, 130, Q_, .02), (35, 35, 14, 52, K, -.04), (25, 40, 15, 86, K, .05)): pod(e, s.x(x), y, ln, s.a(a), R, l)
    for q in ((25, 30, 17, 25, 9.4, 196, .08), (26, 30, 34, 25, 9.4, -14, .05), (25, 28, 25, 20, 9.4, 100, .1)): three(*q)
    return e
if __name__ == '__main__': main(draw)
