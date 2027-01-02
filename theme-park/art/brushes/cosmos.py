# Cosmos: thread-thin leaves, stems that never stand straight, and open faces in three pinks. The last flower of the year for the bees
from green import *
W, H = 52, 66
G = ['123a38', '20583e', '387e42', '5ca64a', '92cc58', 'c6ea7c', 'f0fabc']; GL = '0a2628'
K = [['5c0c44', '941a64', 'cc3488', 'f05ca4', 'ff8cc0', 'ffc0dc', 'fff0f4'], ['7c3068', 'ac5890', 'd888b4', 'f0b0d0', 'fcd4e6', 'fff0f6', 'ffffff'], ['4c0838', '781048', 'a81c5c', 'd03070', 'ec6090', 'fca0b8', 'ffdce4']]; KL = '3c0830'
def face(e, x, y, r, k, a0, flat=1., l=0.):
    for j in sorted(range(8), key=lambda j: np.sin(np.radians(a0 + j * 45))): a = np.radians(a0 + j * 45); ln = r * np.hypot(np.cos(a), np.sin(a) * flat); d = np.degrees(np.arctan2(np.sin(a) * flat, np.cos(a))); lf(e, x, y, ln, r * .36, d, l + .05 - .1 * np.sin(a + .5), K[k], KL, None, 0, .86, .4, 1, others=(G, K[0], K[1], K[2])); t = np.radians(d); nr = (-np.sin(t), np.cos(t)); e.dots([(x + np.cos(t) * (ln - .4) + nr[0] * 0, y + np.sin(t) * (ln - .4))], KL)  # a small notch at each petal's end
    X, Y = e.grid(); m = np.hypot(X - x, (Y - y) / max(.7, flat)) < r * .30; e.paint(m, .62 - .1 * (X - x) - .12 * (Y - y), ['8c4c10', 'd08c18', 'f8c830', 'ffec84'], [.3, .5, .74], line='6c3410')
def threads(e, x, y, a, l, n=4):
    t = np.radians(a); d = np.array((np.cos(t), np.sin(t)))
    for k in range(n):
        o = np.array((x, y)) + d * (2 + k * 3.2)
        for q in (-1, 1): b = t + q * .8; L = 6.5 - k * .9; P = [(o[0] + np.cos(b) * i, o[1] + np.sin(b) * i) for i in np.arange(0, L, .5)]; e.dots([(p, q_ + 1) for p, q_ in P], GL if l < 0 else G[1]); e.dots(P, G[int(np.clip(4 + l * 10 + (q * np.cos(t) < 0), 1, 6))])
    P = [(x + d[0] * i, y + d[1] * i) for i in np.arange(0, n * 3.2 + 4, .5)]; e.dots([(p, q + 1) for p, q in P], GL); e.dots(P, G[5 if l >= 0 else 3])
@size(.94)
def draw(v=0):
    e = Easel(W, H); s = Side(52, v)
    for x, y, a, l in ((22, 40, 210, -.2), (30, 40, -30, -.2), (24, 50, 190, -.2), (30, 50, -10, -.2), (26, 34, 250, -.2), (27, 32, -60, -.2), (20, 56, 170, -.2), (32, 56, 10, -.2)): threads(e, s.x(x), y, s.a(a), l)
    for P in ([(25, 65), (18, 46), (10, 24)], [(26, 65), (28, 40), (24, 14)], [(27, 65), (36, 48), (41, 22)], [(25, 65), (13, 54), (8, 44)], [(27, 65), (40, 56), (45, 42)], [(27, 60), (32, 44), (33, 34)], [(26, 60), (21, 42), (20, 36)]): twig(e, s.P(P), 1, (GL, G[2], G[4]))
    for x, y, a, l in ((16, 42, 200, .02), (37, 44, -24, .0), (22, 52, 168, .03), (31, 54, 14, .0), (27, 46, 236, .04), (28, 46, -50, .02), (18, 60, 184, .0), (34, 61, -4, .0), (26, 58, 262, .05)): threads(e, s.x(x), y, s.a(a), l)
    face(e, s.x(41), 19, 9.4, 2, 10, .9, -.03); face(e, s.x(9.5), 23, 9.2, 1, 24, .94, .0); face(e, s.x(25), 12, 10.6, 0, 4, .96, .03); face(e, s.x(43.5), 41, 7.6, 1, 15, .84, -.04); face(e, s.x(9), 43, 7.2, 0, 30, .84, .0); face(e, s.x(26.5), 33, 9.2, 1, 12, .9, .02)
    for x, y in ((34, 30), (17, 34)): stamp(e, s.x(x), y, ['.p.', 'PpP', 'GgG', '.g.'], dict(p='f05ca4', P='941a64', g=G[4], G=G[2]))
    return e
if __name__ == '__main__': main(draw)
