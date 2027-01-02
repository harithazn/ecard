# The glass pear: you see the twig behind it, the light bends at its edge, and each one throws a small piece of rainbow
from green import *
W, H = 58, 74
G = ['1c4454', '30706c', '509c84', '80c49c', 'b0e0b8', 'd8f4d4', 'f8fff4']; GL = '0e2a3c'
B = ['3c6c8c', '64a0b8', '94ccd8', 'bce6ec', 'd8f6f6', 'f0ffff', 'ffffff']; BL = '1c3c5c'
def pear(e, x, y, r, l=0., sw=0):
    f = grow(r * .7, ball((x, y, 0), (r, r * .96, r)), ball((x + sw, y - r * 1.15, 0), (r * .52, r * .66, r * .52))); m, N = model(e.W, e.H, f, 0, 12); old = e.c.copy(); had = e.a.copy(); cast(e, m, G, by=1); L = .56 + .36 * (N @ SUN) + l - .30 * np.clip(.42 - N[..., 2], 0, 1); e.paint(m, L, B, [.12, .26, .42, .60, .78, .92], line=BL); inn = m & ~ring(m)
    see = inn & had & (N[..., 2] > .55); e.c[see] = (e.c[see] * .66 + old[see] * .34).astype(int)  # what stands behind it shines through
    X, Y = e.grid(); low = inn & (np.hypot(X - x - .22 * r, Y - y - .30 * r) < .46 * r); lift(e, [(j, i) for i, j in zip(*np.nonzero(low))], B, 1, inn, 1); a = np.linspace(.25, 1.25, 30); e.dots([(x + np.cos(t) * r * .68, y + np.sin(t) * r * .68) for t in a], 'ffffff'); e.dots([(x + np.cos(t) * r * .5, y + np.sin(t) * r * .5) for t in a[:10]], 'ffd8a0'); e.dots([(x + np.cos(t) * r * .5, y + np.sin(t) * r * .5) for t in a[10:20]], 'ffc4e0'); e.dots([(x + np.cos(t) * r * .5, y + np.sin(t) * r * .5) for t in a[20:]], 'c8ccff')
    e.at = (x - r * .5, y - r * .4); [e.dots([(x - r * .5 + i, y - r * .4 + j)], 'ffffff') for i, j in ((0, 0), (1, 0), (0, 1), (0, 2), (1, -1), (-1, 1))]; e.at = (x + sw, y - r * 1.8); e.dots([(x + sw, y - r * 1.8 - k) for k in range(3)], '4c5c64'); e.at = None
@size(.9)
def draw(v=0):
    e = Easel(W, H); s = Side(58, v); ST = ('182c44', '5c8498', 'b4dce0')
    L = lambda x, y, ln, a, l: lf(e, s.x(x), y, ln, ln * .46, s.a(a), s.dim(x + 6 * np.cos(np.radians(a)), l), G, GL, None, .25, .5, .62, 1, .08, 3, .1)
    for q in ((20, 24, 14, 206, -.15), (38, 23, 14, -24, -.17), (29, 18, 14, -92, -.14), (22, 34, 13, 168, -.17), (37, 34, 13, 12, -.18), (29, 30, 13, 88, -.18), (24, 16, 13, 232, -.13), (35, 16, 13, -50, -.16)): L(*q)
    for P in ([(29, 74), (28, 50), (30, 12)], [(29, 50), (20, 38), (9, 30)], [(29, 48), (39, 36), (49, 28)], [(29, 38), (22, 24), (17, 12)], [(29, 36), (37, 22), (41, 10)]): twig(e, s.P(P), 2 if P[0][1] < 60 else 4, ST)
    for q in ((12, 24, 13, 206, .02), (46, 23, 13, -22, -.01), (18, 12, 13, 232, .05), (40, 11, 13, -50, .02), (29, 11, 13, -90, .07), (8, 32, 11, 168, .01), (50, 31, 11, 8, -.02)): L(*q)
    pear(e, s.x(40), 31, 6, -.02, .5 * s.s); pear(e, s.x(18), 31, 6.2, .02, -.5 * s.s); pear(e, s.x(29), 24, 5.8, .04); pear(e, s.x(10), 46, 6.2, .0); pear(e, s.x(48), 46, 6, -.04); pear(e, s.x(34.5), 47, 7, .02, .5); pear(e, s.x(22), 50, 6.4, .03)
    for q in ((21, 20, 11, 150, .08), (36, 20, 11, 30, .05), (29, 32, 10, 120, .08)): L(*q)
    for x, y in ((3, 50), (55, 39), (43, 56)): stamp(e, s.x(x), y, ['.w.', 'wWw', '.w.'], dict(w='d8fbff', W='ffffff'))
    return e
if __name__ == '__main__': main(draw)
