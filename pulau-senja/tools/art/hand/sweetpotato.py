# Sweet potatoes: a mat of heart leaves that crawls over the heap, one funnel flower, and the red roots lying open in front
from green import *
W, H = 58, 46
G = ['0c3436', '185440', '2a7c44', '48a248', '82ca52', 'baea70', 'eaf8b0']; GL = '08242a'
R = ['3c0c24', '681834', '963048', 'c0505c', 'dc7c78', 'f2aca0', 'fce0d0']; RL = '26061c'
def root(e, x, y, ln, r, a, l=0.):  # pointed at both ends, a little crooked, with fine hairs and eyes
    t = np.radians(a); d = np.array((np.cos(t), np.sin(t))); n = np.array((-d[1], d[0])); c = np.array((x, y)); f = grow(3, ball((*(c), 0), (ln * .42, r, r), a), ball((*(c + d * ln * .2 + n * .8), 0), (ln * .32, r * .82, r), a), limb((*(c - d * ln * .3), 0), (*(c - d * ln * .56 - n * 1.5), 0), r * .5, .5), limb((*(c + d * ln * .3), 0), (*(c + d * ln * .58 + n * 1.5), 0), r * .5, .5)); m = orb(e, x, y, r, R, RL, l, behind=(G, EARTH), f=f); inn = m & ~ring(m)
    for k, o in ((-.28, .2), (-.05, -.4), (.2, .3), (.05, .5), (.34, -.2)): p = c + d * ln * k + n * r * o; lift(e, [p, p + (1, 0), p + (2, 0)], R, -1, inn); lift(e, [p + (0, 1), p + (1, 1)], R, 1, inn)
def funnel(e, x, y, z):
    X, Y = e.grid(); d = np.hypot(X - x, (Y - y) * 1.2); th = np.arctan2(Y - y, X - x); m = d < 6 * z * (1 + .07 * np.cos(5 * th)); cast(e, m, G); e.paint(m, .74 - .05 * (X - x) - .06 * (Y - y) - .08 * (np.abs(np.cos(2.5 * th)) < .2), ['6c3494', '9c60c4', 'c898e4', 'e4c8f6', 'f8ecff'], [.3, .48, .66, .84], line='3c1858'); m = d < 2.7 * z; e.c[m] = rgb('9c3c9c'); m = d < 1.6 * z; e.c[m] = rgb('5c1868'); e.dots([(x, y)], 'f8e8a0')
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(58, v); H_ = lambda x, y, r, a, l: [lf(e, s.x(x) , y, r * 1.25, r * .8, s.a(a), s.dim(x, l), G, GL, None, .12, .42, .6, 1, .12, 3.4, .2)]
    earth(e, 3, 55, 39, 11, 4)
    for q in ((14, 16, 10, 200, -.16), (43, 16, 10, -20, -.18), (29, 12, 10, -96, -.14), (22, 14, 10, 236, -.16), (36, 14, 10, -54, -.18), (29, 20, 11, 90, -.18), (12, 24, 10, 170, -.18), (46, 24, 10, 10, -.2)): H_(*q)
    root(e, s.x(40), 37, 21, 4.8, s.a(-16), -.04); root(e, s.x(16), 37, 20, 4.6, s.a(14), .02)
    for P in ([(29, 26), (16, 26), (3, 30)], [(29, 26), (44, 24), (55, 30)], [(29, 26), (22, 14), (12, 12)], [(29, 26), (38, 14), (47, 12)]): vine(e, curve(s.P(P), 60), (GL, 'a85c7c'))
    for q in ((9, 22, 9.4, 196, .02), (49, 22, 9.4, -14, -.01), (17, 15, 9.6, 214, .05), (41, 15, 9.6, -36, .02), (24, 11, 9.6, 250, .04), (34, 11, 9.6, -72, .01), (12, 28, 8.8, 150, -.01), (47, 28, 8.8, 30, -.03), (20, 24, 10, 140, .04), (38, 24, 10, 40, .01), (29, 20, 10.4, 196, .06), (30, 20, 10.4, -10, .02)): H_(*q)
    root(e, s.x(29), 38.5, 24, 5.8, s.a(4), .03); H_(29, 22, 9.6, 96, .08); funnel(e, s.x(40), 12, 1.0)
    for x, y in ((8, 42), (50, 42), (25, 45), (35, 44)): e.dots([(x, y)], EARTH[4]); e.dots([(x + 1, y)], EARTH[1])
    return e
if __name__ == '__main__': main(draw)
