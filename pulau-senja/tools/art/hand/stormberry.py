# The stormberry: a small thundercloud for a crown, berries like drops of night with a light shut up inside, and now and then a spark jumps across
from green import *
W, H = 56, 60
G = ['101c40', '1e3460', '345488', '5480b0', '84acd0', 'bcd4ea', 'f0f8ff']; GL = '080e28'
B = ['120838', '24106c', '3c20a8', '5444e0', '7c80fc', 'b4c4ff', 'f4f8ff']; BL = '080420'; Y_ = ['fff8b0', 'ffe044', 'f0a418']
def cloudleaf(e, x, y, r, l, seed):  # leaves that curl like cloud: three swellings and a flat foot
    f = grow(1.4, *[ball((x + dx * r, y + dy * r, 0), (k * r, k * r * .84, k * r)) for dx, dy, k in ((-.62, .12, .52), (.0, -.22, .66), (.62, .1, .54), (.1, .2, .6))]); m = orb(e, x, y, r, G, GL, l, behind=(G, B), f=f, hi=0, back=0, cuts=[.18, .32, .46, .60, .76, .92]); inn = m & ~ring(m); t = np.linspace(.2, 2.6, 24)
    lift(e, [(x + (.05 + .2 * k / 6) * r * np.cos(k) - .1 * r, y + (.05 + .2 * k / 6) * r * np.sin(k)) for k in np.linspace(0, 6, 40)], G, 1, inn); return m
def berry(e, x, y, r, l=0.):
    m = orb(e, x, y, r, B, BL, l - .06, behind=(G,), hi=0, back=1); inn = m & ~ring(m); X, Y = e.grid(); c = inn & (np.hypot(X - x - .3 * r, Y - y - .34 * r) < .42 * r); lift(e, [(j, i) for i, j in zip(*np.nonzero(c))], B, 2, inn, 1); e.at = (x - r * .5, y - r * .5); e.dots([(x - r * .5, y - r * .5), (x - r * .5 + 1, y - r * .5)], B[6]); e.at = None; e.dots([(x, y - r), (x, y - r - 1)], G[4])
def bolt(e, P):
    e.path([(x, y + 1) for x, y in P], Y_[2], 1); e.path(P, Y_[1], 1); e.dots(P, Y_[0])
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(56, v); ST = (GL, '2c2858', '6c68a8')
    for x, y, r, l in ((14, 22, 9, -.18), (42, 21, 9, -.2), (28, 14, 10, -.15), (20, 34, 9, -.2), (37, 34, 9, -.22)): cloudleaf(e, s.x(x), y, r, l, 1)
    for P in ([(28, 60), (26, 46), (15, 30)], [(28, 60), (31, 46), (42, 30)], [(28, 60), (27, 40), (29, 20)]): twig(e, s.P(P), 2, ST)
    for x, y, r, l in ((9, 27, 8.4, .0), (47, 26, 8.4, -.04), (17, 13, 9.4, .05), (39, 12, 9.4, .01), (28, 8, 9.4, .07)): cloudleaf(e, s.x(x), y, r, l, 2)
    for x, y, r, l in ((12, 38, 5, .02), (20, 42, 5.4, .03), (45, 37, 5, -.03), (37, 42, 5.4, .0), (28, 46, 5.8, .03), (15, 29, 4.6, .0), (41, 28, 4.6, -.04)): berry(e, s.x(x), y, r, l)
    for x, y, r, l in ((22, 24, 9, .08), (35, 24, 9, .04), (28, 32, 8, .07)): cloudleaf(e, s.x(x), y, r, l, 3)
    berry(e, s.x(28), 21, 4.8, .03); berry(e, s.x(19.5), 32, 4.6, .03); berry(e, s.x(36.5), 32, 4.6, .0)
    bolt(e, [(s.x(x), y) for x, y in ((31, 24), (35, 27), (32, 29), (37, 31))] if not v else [(s.x(x), y) for x, y in ((24, 36), (21, 38), (25, 40), (21, 43))]); bolt(e, [(s.x(x), y) for x, y in ((6, 34), (3, 38), (7, 40), (4, 45))] if not v else [(s.x(x), y) for x, y in ((50, 34), (53, 38), (49, 40), (52, 45))])
    for x, y in ((48, 47), (9, 50), (24, 54)): e.dots([(s.x(x), y)], Y_[1]); e.dots([(s.x(x), y - 2)], '8cb0e8')
    return e
if __name__ == '__main__': main(draw)
