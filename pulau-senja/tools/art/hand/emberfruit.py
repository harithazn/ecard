# The emberfruit: a charred little tree, leaves with fire in their edges, and fruit like lamps: dark shell, cracks, and the glow comes from inside
from green import *
W, H = 56, 64
A = ['180c14', '30181c', '502420', '7c3420', 'b84c1c', 'f08020', 'ffc850']; AL = '0c060c'; F = ['5c0c10', 'a01c10', 'e04410', 'ff7c14', 'ffb42c', 'ffe468', 'fffbd0']; FL = '2c0810'
def leaf_(e, s, x, y, ln, a, l):  # coal in the middle, an ember line round its edge
    m = lf(e, s.x(x), y, ln, ln * .36, s.a(a), s.dim(x, l, .04) - .2, A, AL, ('saw', 4.6, .16), .35, .5, .7, 0); inn = m & ~ring(m); r2 = ring(inn) & inn; X, Y = e.grid(); t = np.radians(s.a(a)); u = ((X - s.x(x)) * np.cos(t) + (Y - y) * np.sin(t)) / ln; g = r2 & (u > .25); e.c[g & (u > .72)] = rgb('ffb42c'); e.c[g & (u <= .72) & (u > .46)] = rgb('e85c18'); e.c[g & (u <= .46)] = rgb('a83418'); lift(e, [(s.x(x) + np.cos(t) * k * ln, y + np.sin(t) * k * ln + .3 * ln * .36 * k * k) for k in np.linspace(.1, .7, 20)], A, 2, inn)
def fruit(e, x, y, r, l=0., seed=1):
    f = grow(3, ball((x, y, 0), (r, r * 1.04, r)), ball((x, y - r * .7, 0), (r * .42, r * .6, r * .42))); m = orb(e, x, y, r, F, FL, 0, behind=(A,), f=f, hi=0, back=0); X, Y = e.grid(); d = np.hypot((X - x - .1 * r) / r, (Y - y - .2 * r) / r); e.paint(m, 1.02 - .62 * d + l, F, [.16, .32, .48, .64, .80, .94], line=FL); inn = m & ~ring(m); rng = np.random.default_rng(seed)
    for a0 in np.arange(5) * 1.257 + seed: P = [(x + np.cos(a0) * r * q + rng.uniform(-.8, .8), y + .2 * r + np.sin(a0) * r * q + rng.uniform(-.8, .8)) for q in (1.0, .74, .5)]; e.path([p for p in P], '7c1810', 1) if False else lift(e, curve(P, 24), F, -3, inn)
    top = inn & (Y < y - r * .42); e.c[top] = rgb('3c1418'); e.c[top & (X < x)] = rgb('6c2c20'); e.c[ring(m)] = rgb(FL); e.at = (x, y - r * 1.3); e.dots([(x, y - r * 1.3), (x, y - r * 1.3 - 1)], '7c3420'); e.at = None
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(56, v); ST = (AL, '3c1c1c', '7c4030')
    for q in ((20, 24, 15, 210, -.1), (36, 24, 15, -30, -.1), (28, 18, 15, -94, -.1), (18, 38, 14, 180, -.1), (38, 38, 14, 0, -.1)): leaf_(e, s, *q)
    for P in ([(28, 64), (23, 46), (11, 30)], [(28, 64), (34, 48), (45, 29)], [(28, 64), (27, 40), (29, 14)], [(27, 52), (20, 48), (12, 46)], [(29, 54), (38, 50), (44, 46)]): twig(e, s.P(P), 2, ST)
    X, Y = e.grid(); 
    for y in (46, 52, 58): e.dots([(28, y), (28, y + 1), (29, y + 2)], 'f08020')
    for q in ((11, 28, 14, 206, .0), (45, 27, 14, -24, .0), (17, 15, 14, 226, .02), (39, 14, 14, -46, .0), (28, 12, 13, -90, .03), (9, 45, 12, 170, .0), (47, 45, 12, 12, .0)): leaf_(e, s, *q)
    fruit(e, s.x(14), 35, 6.6, .03, 1); fruit(e, s.x(42.5), 34.5, 6.4, .0, 2); fruit(e, s.x(28.5), 27, 6.8, .04, 3); fruit(e, s.x(20), 50, 5.8, .0, 4); fruit(e, s.x(37.5), 51, 5.8, -.02, 5)
    for q in ((21, 20, 12, 160, .04), (36, 19, 12, 24, .02), (28, 38, 11, 120, .02)): leaf_(e, s, *q)
    for x, y, c in ((7, 20, 'ffb42c'), (51, 17, 'ff7c14'), (22, 5, 'ffe468'), (40, 3, 'ffb42c'), (31, 42, 'ffe468'), (50, 36, 'ffe468'), (5, 36, 'ff7c14')): e.dots([(s.x(x), y)], c); e.dots([(s.x(x), y + 1)], 'b84c1c')
    return e
if __name__ == '__main__': main(draw)
