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
# Four families grow up in their own way: grasses, climbers, the low leafy ones, and the plants that are not quite of this world
def _grass(e, s, f, P, ln):
    for k, (x0, x1, y1, w, l) in enumerate(P): y = f - ln * y1; plume(e, s.P([(x0, f), (x0 + (x1 - x0) * .25, f - ln * y1 * 1.05), (x1, y + abs(x1 - x0) * .55)]), (w * .6, w, w * .86, .5), G, GL, s.dim(x1, l), 50, CUT, 1)
@size(1)
def grassB(v=0):
    e = Easel(36, 44); s = Side(36, v); earth(e, 7, 29, 39, 8, 6 + v); _grass(e, s, 41, ((18, 6, .74, 2.2, -.14), (18, 30, .72, 2.2, -.16), (18, 20, 1.0, 2.2, -.08), (17, 3, .46, 2.3, .03), (19, 33, .48, 2.3, .0), (17, 11, .9, 2.3, .05), (19, 26, .86, 2.3, .02)), 36); return e
@size(.94)
def grassC(v=0):
    e = Easel(54, 66); s = Side(54, v); earth(e, 11, 43, 61, 8, 7 + v); _grass(e, s, 63, ((26, 10, .78, 2.5, -.16), (28, 45, .76, 2.5, -.18), (27, 32, 1.0, 2.5, -.12), (26, 20, .96, 2.5, -.1), (25, 4, .56, 2.6, -.03), (29, 50, .55, 2.6, -.05)), 58)
    twig(e, s.P([(27, 63), (27, 44), (26, 28)]), 4, (GL, G[3], G[5])); _grass(e, s, 62, ((25, 3, .34, 2.6, .05), (29, 51, .35, 2.6, .02), (26, 13, .72, 2.6, .06), (28, 41, .7, 2.6, .03), (26, 22, .9, 2.5, .08), (28, 35, .86, 2.5, .05)), 56); return e
def _climb(e, s, foot, top, n, z):  # a stake, a thread that winds up, and hands of leaves left and right
    for k in range(n): y = foot - 6 - (foot - top - 10) * k / max(1, n - 1); q = 1 if k % 2 else -1; yield y, q, z * (1 - .05 * k)
@size(1)
def vineB(v=0):
    e = Easel(36, 50); s = Side(36, v); earth(e, 8, 28, 45, 8, 8 + v); pole(e, s.x(18), 4, s.x(18), 46, 2); twig(e, [(s.x(18 + 2.6 * np.sin(y / 3.4)), y) for y in np.arange(14, 46, .4)], 1, (GL, G[3], G[5]), raw=1)
    for y, q, z in _climb(e, s, 46, 13, 6, 9.6): lf(e, s.x(18 + q), y, z, z * .52, s.a(-18 if q > 0 else 198), s.dim(18 + q * 8, .03), G, GL, None, .2, .44, .7, 1, .1)
    lf(e, s.x(18), 14, 7, 3.2, s.a(-110), .08, G, GL, None, .1, .5, .6, 1); return e
@size(.94)
def vineC(v=0):
    e = Easel(50, 72); s = Side(50, v); earth(e, 11, 39, 67, 8, 9 + v); pole(e, s.x(25), 3, s.x(25), 68, 2.4)
    for y, q, z in _climb(e, s, 68, 14, 8, 15): lf(e, s.x(25 - q * 2), y - 3, z * .9, z * .46, s.a(-4 if q < 0 else 184), s.dim(25 - q * 10, -.15), G, GL, None, .2, .44, .7, 1, .1)
    twig(e, [(s.x(25 + 3 * np.sin(y / 3.6)), y) for y in np.arange(10, 68, .4)], 1, (GL, G[3], G[5]), raw=1)
    for y, q, z in _climb(e, s, 68, 12, 9, 13.6): lf(e, s.x(25 + q * 2), y, z, z * .5, s.a(-22 if q > 0 else 202), s.dim(25 + q * 10, .03), G, GL, None, .25, .44, .7, 1, .1)
    lf(e, s.x(25), 11, 9, 4, s.a(-112), .08, G, GL, None, .1, .5, .6, 1); vine(e, curve(s.P([(28, 20), (36, 12), (42, 17), (38, 20)]), 40), (GL, G[4])); 
    for x, y in ((15, 40), (35, 30), (33, 53)): stamp(e, s.x(x), y, ['.yy.', 'yYYy', 'yYoy', '.yy.'], dict(y='e8b82c', Y='ffe468', o='c8781c'))
    return e
def _low(e, s, Q):
    for x, y, ln, a, l in Q: lf(e, s.x(x), y, ln, ln * .5, s.a(a), s.dim(x + 7 * np.cos(np.radians(a)), l), G, GL, ('wave', 2.4, .1), .3, .62, .5, 1, .14, 3.6, .2)
@size(1)
def lowB(v=0):
    e = Easel(38, 32); s = Side(38, v); earth(e, 7, 31, 27, 8, 10 + v); _low(e, s, ((17, 24, 13, 240, -.08), (21, 24, 13, -60, -.1), (19, 23, 14, -92, -.04), (16, 26, 14, 200, .03), (22, 26, 14, -20, .0), (17, 27, 10, 156, .07), (21, 27, 10, 26, .05))); return e
@size(.94)
def lowC(v=0):
    e = Easel(56, 46); s = Side(56, v); earth(e, 9, 47, 41, 8, 11 + v); _low(e, s, ((24, 32, 21, 232, -.13), (32, 32, 21, -52, -.16), (28, 30, 22, -90, -.1), (22, 36, 21, 206, -.03), (34, 36, 21, -26, -.06), (25, 34, 17, 248, .03), (31, 34, 17, -68, .0), (21, 38, 19, 182, .03), (35, 38, 19, -2, .0), (24, 37, 14, 222, .07), (32, 37, 14, -42, .05), (24, 40, 13, 158, .08), (32, 40, 13, 22, .06), (28, 37, 12, -92, .1))); return e
M_ = ['1c2c54', '2c5078', '40808c', '64b4a4', '98e0bc', 'ccf8d4', 'f8fff4']; ML_ = '0e1438'
@size(1)
def oddB(v=0):  # silver green, and the tips shine
    e = Easel(40, 46); s = Side(40, v); earth(e, 8, 32, 41, 8, 12 + v); twig(e, s.P([(20, 42), (19, 28), (21, 14)]), 2, (ML_, M_[2], M_[5]))
    for x, y, ln, a, l in ((20, 34, 14, 200, -.08), (21, 33, 14, -16, -.1), (20, 26, 14, 214, .0), (21, 25, 14, -30, -.02), (20, 18, 12, 230, .04), (21, 17, 12, -46, .02), (21, 15, 12, -92, .07), (20, 32, 11, 164, .07), (21, 31, 11, 18, .05)): x_, a_ = s.x(x), s.a(a); lf(e, x_, y, ln, ln * .34, a_, s.dim(x + 6 * np.cos(np.radians(a)), l), M_, ML_, None, .5, .5, .62, 1); t = np.radians(a_); e.dots([(x_ + np.cos(t) * ln * .93, y + np.sin(t) * ln * .93 + .3 * ln * .34)], 'ffffff')
    return e
@size(.94)
def oddC(v=0):
    e = Easel(54, 62); s = Side(54, v); earth(e, 12, 42, 57, 8, 13 + v)
    def L(Q):
        for x, y, ln, a, l in Q: x_, a_ = s.x(x), s.a(a); lf(e, x_, y, ln, ln * .34, a_, s.dim(x + 7 * np.cos(np.radians(a)), l), M_, ML_, None, .5, .5, .62, 1); t = np.radians(a_); e.dots([(x_ + np.cos(t) * ln * .93, y + np.sin(t) * ln * .93 + .3 * ln * .34)], 'ffffff')
    L(((22, 28, 17, 214, -.15), (32, 28, 17, -30, -.17), (27, 22, 17, -94, -.12), (20, 42, 16, 186, -.17), (34, 42, 16, -4, -.18), (27, 44, 14, 90, -.18)))
    for P in ([(27, 58), (25, 40), (28, 16)], [(27, 52), (18, 38), (11, 30)], [(28, 50), (37, 36), (44, 28)]): twig(e, s.P(P), 2, (ML_, M_[2], M_[5]))
    L(((14, 32, 14, 202, .0), (42, 30, 14, -20, -.02), (20, 20, 15, 222, .04), (36, 19, 15, -40, .01), (28, 15, 14, -94, .07), (19, 46, 15, 170, .0), (36, 46, 15, 10, -.03), (25, 32, 14, 186, .05), (30, 32, 14, -4, .02), (24, 46, 13, 130, .03), (31, 46, 13, 50, .0), (28, 34, 12, 92, .07)))
    for x, y, c in ((14, 26, 'b0a0ff'), (41, 24, 'ffe48c'), (28, 24, 'b0a0ff'), (17, 42, 'ffe48c'), (38, 41, 'b0a0ff')): x = s.x(x); e.at = (x, y); e.dots([(x + a, y + b) for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1))], c); e.dots([(x, y)], 'ffffff'); e.dots([(x + a, y + b) for a, b in ((-1, 1), (1, 1))], ML_); e.at = None
    return e
if __name__ == '__main__': main(big)
