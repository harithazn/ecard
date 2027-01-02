# The young ones. Every crop looks like these until it shows what it is: seeds in opened soil, two first leaves, a small plant, a grown one in flower
from green import *
G = ['0e3a34', '1a5c40', '2e8444', '54ae44', '8cd84c', 'c2f26c', 'f0fcb0']; GL = '08282a'
@size(1)
def seed(v=0):
    e = Easel(24, 14); earth(e, 1, 23, 8, 8, 2 + v); P = ((7, 6), (12, 7), (16, 5)) if not v else ((6, 7), (11, 5), (17, 7))
    for x, y in P: e.dots([(x, y), (x + 1, y)], 'f4dca0'); e.dots([(x, y + 1), (x + 1, y + 1)], 'b88c54'); e.dots([(x + 2, y + 1), (x - 1, y + 1)], '24141c')
    return e
@size(1)
def small(v=0):
    e = Easel(30, 28); s = Side(30, v); earth(e, 5, 25, 23, 8, 3 + v); twig(e, s.P([(15, 24), (15, 18), (14, 12)]), 2, (GL, G[2], G[5]))
    lf(e, s.x(14), 13, 12, 5, s.a(206), .06, G, GL, None, .3, .62, .5, 1); lf(e, s.x(15), 13, 12.4, 5, s.a(-28), .02, G, GL, None, .3, .62, .5, 1); lf(e, s.x(14.5), 13, 6.4, 2.6, s.a(-100), .1, G, GL, None, 0, .5, .6, 1); return e
@size(1)
def middle(v=0):
    e = Easel(40, 46); s = Side(40, v); earth(e, 8, 32, 41, 8, 4 + v); twig(e, s.P([(20, 42), (19, 28), (21, 12)]), 2, (GL, G[2], G[5]))
    L = lambda x, y, ln, a, l: lf(e, s.x(x), y, ln, ln * .44, s.a(a), s.dim(x + 7 * np.cos(np.radians(a)), l), G, GL, ('wave', 3, .09), .35, .5, .64, 1, .12, 3.4, .2)
    for q in ((20, 34, 15, 190, -.1), (21, 33, 15, -6, -.12), (20, 26, 15.5, 208, .0), (21, 25, 15.5, -24, -.02), (20, 31, 14, 158, .03), (21, 31, 14, 26, .0), (20, 17, 13, 222, .05), (22, 16, 13, -38, .03), (21, 14, 11, -94, .07), (20, 22, 11, 160, .09), (22, 22, 11, 20, .06)): L(*q)
    return e
@size(.94)
def big(v=0):
    e = Easel(54, 62); s = Side(54, v); earth(e, 12, 42, 57, 8, 5 + v)
    L = lambda x, y, ln, a, l: lf(e, s.x(x), y, ln, ln * .44, s.a(a), s.dim(x + 7 * np.cos(np.radians(a)), l), G, GL, ('wave', 3, .09), .35, .5, .64, 1, .12, 3.4, .2)
    for q in ((22, 28, 17, 210, -.16), (32, 28, 17, -26, -.18), (27, 22, 17, -94, -.14), (20, 42, 16, 180, -.18), (34, 42, 16, 2, -.19), (27, 42, 15, 90, -.2)): L(*q)
    for P in ([(27, 58), (25, 40), (28, 16)], [(27, 52), (18, 38), (11, 30)], [(28, 50), (37, 36), (44, 28)]): twig(e, s.P(P), 2, (GL, G[2], G[4]))
    for q in ((14, 32, 14, 196, .0), (42, 30, 14, -14, -.02), (20, 20, 15, 216, .04), (36, 19, 15, -34, .01), (28, 15, 14, -96, .07), (19, 46, 15, 164, .0), (36, 46, 15, 16, -.03), (25, 32, 15, 176, .05), (30, 32, 15, 6, .02), (23, 46, 14, 124, .03), (32, 46, 14, 56, .0), (27, 26, 14, 210, .08), (29, 26, 14, -30, .05), (28, 34, 14, 92, .07)): L(*q)
    for x, y in ((17, 26), (38, 24), (28, 40), (14, 41), (30, 12)): stamp(e, s.x(x), y, ['.ww..', 'wWWw.', 'wWyWw', '.WWwl', '..wl.'], dict(w='f0f4ec', W='ffffff', y='f8c838', l='b8c4cc'))
    return e
@size(.94)
def sun(v=0):  # the sunflower the week before: tall already, its head still shut
    import sunflower as S; e = Easel(64, 84); s = Side(64, v); G_, GL_ = S.G, S.GL; q = s.P([(33, 84), (35, 64), (30, 44), (32, 24)]); twig(e, q, 4, (GL_, G_[2], G_[4])); q = curve(q, 90); e.dots([(x + 3, y) for x, y in q], G_[1]); e.dots([(x + 1, y) for x, y in q[::3]], G_[5])
    for x, y, ln, wd, a, l in ((34, 68, 20, 9, -8, -.1), (31, 58, 21, 10, 192, .02), (33, 48, 17, 8, -24, -.06), (31, 75, 16, 7, 170, .03), (31, 38, 14, 6, 204, .03)): lf(e, s.x(x), y, ln, wd, s.a(a), s.dim(x + 9 * np.cos(np.radians(a)), l + .04), G_, GL_, ('saw', 6, .14), .42, .5, .6, 1, .16, 4.4, .2)
    cx, cy = s.x(32), 20
    for k in range(9): a = np.radians(-172 + k * 20.5); lf(e, cx, cy, 13, 3.6, np.degrees(a), -.06, G_, GL_, None, .1, .5, .6, 1, others=(S.Y_,))
    for a in (-120, -90, -62, -104, -76): lf(e, cx, cy + 1, 13.4, 3.4, a, .02, S.Y_, S.YL, None, 0, .7, .6, 1, others=(G_,))
    for a, l in ((200, .02), (-20, -.05), (232, .04), (-52, -.02), (-90, .05), (160, .0), (20, -.06)): lf(e, cx, cy + 3, 11 if abs(a) != 90 else 9.6, 4.4, a, l, G_, GL_, None, .1, .5, .56, 1, others=(S.Y_,))
    return e
if __name__ == '__main__': main(big)
