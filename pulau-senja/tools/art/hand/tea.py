# The tea bush, clipped round by many hands: dark polished leaves, and on top the two pale leaves and a bud that everyone wants
from green import *
W, H = 52, 46
G = ['08282e', '0e4434', '186438', '2a863e', '52ac46', '92d058', 'd6f090']; GL = '051c22'
T = ['2c6c2c', '4c9434', '7cbc40', 'aee054', 'd4f27c', 'eefab4', 'fdffe4']; TL = '0c3424'
def flower(e, x, y): stamp(e, x, y, ['..ww.w.', '.wwWWww', 'wWyYyWw', 'wWYoYWl', '.wyYyWl', '.wwWWl.', '..l.l..'], dict(w='f0f0ec', W='ffffff', y='f4b828', Y='ffe060', o='c87c1c', l='b8bccc'))
@size(.94)
def draw(v=0):
    e = Easel(W, H); s = Side(52, v)
    L = lambda x, y, ln, a, l: lf(e, s.x(x), y, ln, ln * .42, s.a(a), s.dim(x + 5 * np.cos(np.radians(a)), l), G, GL, ('saw', 6, .06), .3, .56, .68, 1, .06, 4, .1)
    X, Y = e.grid(); m = ((X - 26) / 20) ** 2 + ((Y - 28) / 13) ** 2 < 1; e.paint(m, 0 * X, G, line=GL); twig(e, [(26, 46), (26, 36)], 3, ('140c10', '4c3028', '805444')); twig(e, s.P([(26, 42), (20, 38), (16, 34)]), 1, ('140c10', '4c3028', '805444')); twig(e, s.P([(27, 42), (33, 38), (37, 34)]), 1, ('140c10', '4c3028', '805444'))
    rows = ((32, 12, [(6, 176), (13, 150), (20, 120), (26, 92), (32, 62), (39, 32), (46, 6)], -.08), (26, 12, [(3, 190), (9, 166), (16, 140), (23, 108), (30, 74), (37, 42), (44, 14), (49, -8)], -.03), (20, 12, [(5, 204), (12, 178), (19, 146), (26, 92), (33, 36), (40, 4), (47, -24)], .02), (14, 11.5, [(10, 218), (17, 196), (23, 150), (30, 34), (36, -14), (42, -36)], .06), (10, 10.5, [(16, 232), (22, 250), (30, -70), (37, -52)], .07))
    for y, ln, P, l in rows:
        for k, (x, a) in enumerate(P): L(26 + (x - 26) * .74, y + (k * 7 % 3) - 1, ln, a, l)
    for x, y, z in ((14, 13, .9), (21, 7, 1.0), (29, 6, 1.05), (37, 11, .92), (26, 15, .95), (8, 22, .8), (44, 20, .8)):  # two leaves and a bud
        x = s.x(x)
        for a, l, q in ((-140, .02, 1), (-40, -.05, 1)): lf(e, x, y, 7.4 * z, 3 * z, a, l, T, TL, None, .15, .5, .7, 1, others=(G,))
        lf(e, x, y, 7 * z, 2 * z, -90, .06, T, TL, None, 0, .5, .7, 0, others=(G,))
    flower(e, s.x(38), 24); flower(e, s.x(16), 27); return e
if __name__ == '__main__': main(draw)
