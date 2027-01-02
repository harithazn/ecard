# Small pictures, 26 dots square: what guests eat, carry home and wish for
from fair import *
def I(f):
    def g(t=0): e = Fair(26, 26); f(e); return e
    return g
def _(name):
    def w(f): globals()[name] = I(f); ITEMS.append(name); return f
    return w
ITEMS = []
@_('i_cone')
def a(e): e.poly([(7, 12), (19, 12), (13, 24)], ORANGE, .56, tex=quilt(4, .3)); e.ball(10, 9, 5, 5, PINK, .6); e.ball(16, 9, 5, 5, TEAL, .6); e.ball(13, 6, 4.6, 4.4, CREAM, .66)
@_('i_burger')
def a(e): e.ball(13, 10, 10, 7, ORANGE, .56, cut=lambda X, Y: Y < 12); e.box(3, 12, 23, 14, LIME, .6); e.box(4, 14, 22, 17, BROWN, .5); e.poly([(3, 18), (23, 18), (21, 22), (5, 22)], ORANGE, .56); e.dots([(9, 7), (13, 5), (17, 8)], CREAM[5])
@_('i_popcorn')
def a(e): e.poly([(7, 11), (19, 11), (17, 24), (9, 24)], WHITE, .66); [e.poly([(7 + k * 4.8, 11), (9.4 + k * 4.8, 11), (10.6 + k * 2.8, 24), (9 + k * 2.8, 24)], RED, .56, line=0) for k in range(3)]; [e.ball(x, y, 3, 2.8, [YEL, CREAM][k % 2], .68) for k, (x, y) in enumerate(((8, 10), (13, 10), (18, 10), (10, 6), (16, 6), (13, 4)))]
@_('i_floss')
def a(e): e.beam(13, 24, 13, 14, 1.6, WHITE); e.ball(13, 9, 8.4, 7.6, PINK, .64, tex=grain(.4))
@_('i_churro')
def a(e): [e.tube([(x, 20), (x + d, 4)], 2.2, ORANGE, .56, tex=lambda u, v: .24 * ((v % 2) < 1)) for x, d in ((9, -2), (13, 1), (17, 3))]; e.poly([(6, 14), (20, 14), (16, 25), (10, 25)], WHITE, .68)
@_('i_pretzel')
def a(e): e.tube([(9, 20), (4, 14), (5, 7), (10, 6), (13, 11), (16, 6), (21, 7), (22, 14), (17, 20)], 2.4, ORANGE, .52); e.tube([(8, 19), (13, 15), (16, 9)], 1.8, ORANGE, .56); e.tube([(18, 19), (13, 15), (10, 9)], 1.8, ORANGE, .5)
@_('i_satay')
def a(e): [(e.beam(6 + k * 5, 24, 10 + k * 5, 2, 1, PINE), [e.ball(7.2 + k * 5 + j * .9, 17 - j * 4.6, 2.6, 2.4, OAK, .56) for j in range(3)]) for k in range(3)]
@_('i_sushi')
def a(e): e.ball(13, 20, 11, 4, BLUE, .56, spec=0); [(e.ball(x, 15, 5, 4.4, WHITE, .74, spec=0), e.ball(x, 12, 5.4, 3, R, .6, tex=lambda u, v: .2 * ((u % 3) < 1))) for x, R in ((8, ORANGE), (18, RED))]
@_('i_taco')
def a(e): e.ball(13, 16, 11, 10, YEL, .56, cut=lambda X, Y: Y < 18); [e.ball(5 + k * 4, 11 - 3 * np.sin(k / 4 * PI), 2.6, 2.4, [LIME, RED, LIME, CREAM, LIME][k], .6, spec=0) for k in range(5)]; e.ball(13, 19, 10, 10, YEL, .64, cut=lambda X, Y: Y < 20, spec=0)
@_('i_tea')
def a(e): e.beam(15, 9, 18, 1, 2.4, PINK); e.poly([(6, 8), (20, 8), (18, 24), (8, 24)], OAK, .66); e.box(5, 6, 21, 9, WHITE, .7); [e.ball(9 + k * 2.7, 21 - (k % 2) * 3, 1.5, 1.5, DARK, .4, line=0, spec=0) for k in range(4)]
@_('i_coconut')
def a(e): e.beam(16, 11, 20, 2, 2, PINK); e.ball(13, 16, 9, 8, BROWN, .5); e.ball(13, 11, 7.4, 3, WHITE, .76, spec=0)
@_('i_corn')
def a(e): e.tube([(13, 21), (13, 4)], lambda u: 4.4 - 1.6 * u, YEL, .6, tex=lambda u, v: -.2 * (((u % 3) < 1) | ((v % 3) < 1))); [e.tube([(13, 24), (13 + s * 6, 17), (13 + s * 5, 9)], lambda u: 2.6 - 1.8 * u, LEAF, .58) for s in (-1, 1)]
@_('i_waffle')
def a(e): e.ball(13, 14, 10, 9, ORANGE, .58, tex=lambda u, v: -.24 * (((u % 5) < 1.2) | ((v % 5) < 1.2))); e.ball(13, 11, 5, 3.4, WHITE, .76, spec=0); e.ball(15, 9, 2.4, 2.4, RED, .6)
@_('i_dumpling')
def a(e): e.lathe(13, 22, [(11, 0), (11, 7)], PINE, .34, 12); [e.ball(x, y, 4, 3.6, CREAM, .7, spec=0) for x, y in ((8, 13), (18, 13), (13, 10))]; [e.dots([(x, y)], CREAM[2]) for x, y in ((8, 11), (18, 11), (13, 8))]
@_('i_lemonade')
def a(e): e.beam(14, 10, 17, 2, 2, LIME); e.poly([(7, 9), (19, 9), (17, 24), (9, 24)], YEL, .76); e.ball(19, 9, 4, 4, YEL, .6, tex=lambda u, v: .2 * np.sin(np.arctan2(v - 50, u - 50) * 6)); e.box(10, 14, 13, 17, WHITE, .8, line=0)
@_('i_balloon')
def a(e): e.tube([(13, 17), (12, 21), (14, 25)], .7, WHITE, .7, line=0); e.ball(13, 9, 7.4, 8.4, RED, .58); e.poly([(11, 19), (15, 19), (13, 16)], RED, .5)
@_('i_bear')
def a(e): [e.ball(13 + s * 6, 5, 3, 3, BROWN, .6) for s in (-1, 1)]; e.ball(13, 18, 7, 6.4, BROWN, .56); e.ball(13, 9, 7.4, 6.6, BROWN, .6); e.ball(13, 11, 3.4, 2.6, CREAM, .7, spec=0, line=0); e.dots([(10, 8), (15, 8), (13, 10)], '1c1424'); e.ball(13, 19, 4, 4, CREAM, .64, spec=0, line=0)
@_('i_hat')
def a(e): e.ball(13, 18, 11, 4, RED, .56, spec=0); e.ball(13, 13, 7, 8, RED, .6, cut=lambda X, Y: Y < 18); e.line([(6, 16), (19, 16)], GOLD[4], 2)
@_('i_map')
def a(e): [e.poly([(3 + k * 7, 5 + 2 * (k % 2)), (10 + k * 7, 7 - 2 * (k % 2)), (10 + k * 7, 21 - 2 * (k % 2)), (3 + k * 7, 19 + 2 * (k % 2))], CREAM, .7 - .1 * (k % 2)) for k in range(3)]; e.line([(6, 16), (11, 11), (15, 14), (20, 9)], RED[3]); e.dots([(20, 8), (19, 9), (21, 9), (20, 10)], RED[2]); e.ball(8, 9, 2, 1.6, LIME, .6, line=0, spec=0)
@_('i_ticket')
def a(e): e.poly([(3, 9), (21, 5), (23, 15), (5, 20)], YEL, .62); e.line([(16, 7), (18, 16)], YEL[1]); e.rows(8, 10, ['.r.', 'rrr', '.r.'], dict(r=RED[3]))
@_('i_coin')
def a(e): e.ball(13, 13, 9.4, 9.4, GOLD, .58); e.ball(13, 13, 6.6, 6.6, GOLD, .68, line=GOLD[2], spec=0); e.rows(11, 9, ['.g.', 'ggg', 'g..', 'ggg', '..g', 'ggg', '.g.'], dict(g=GOLD[1]))
@_('i_heart')
def a(e): e.ball(9, 10, 5.4, 5.4, RED, .6); e.ball(17, 10, 5.4, 5.4, RED, .56); e.poly([(4, 12), (22, 12), (13, 23)], RED, .54); e.ball(13, 11, 7, 4, RED, .58, line=0, spec=0); e.dots([(8, 7), (9, 7), (8, 8)], 'ffffff')
@_('i_sick')
def a(e): e.ball(13, 13, 9.4, 9.4, LIME, .56); e.dots([(9, 10), (10, 11), (11, 10), (9, 12), (11, 12), (15, 10), (16, 11), (17, 10), (15, 12), (17, 12)], LIME[0]); e.tube([(9, 17), (11, 16), (13, 18), (15, 16), (17, 17)], .8, LIME, .1, line=0)
@_('i_happy')
def a(e): e.ball(13, 13, 9.4, 9.4, YEL, .6); e.dots([(9, 10), (9, 11), (16, 10), (16, 11)], '1c1424'); e.tube([(8, 15), (13, 19), (18, 15)], 1, BROWN, .2, line=0)
@_('i_wrench')
def a(e): e.beam(7, 20, 18, 8, 4, STEEL, .66); e.ball(19, 7, 5, 5, STEEL, .66); e.poly([(18, 7), (25, 1), (25, 7)], STEEL, .2, line=0, edge=0) if 0 else e.ball(21, 5, 2.4, 2.4, DARK, .2, line=STEEL[1], spec=0); e.ball(7, 20, 3.4, 3.4, RED, .56)
@_('i_broom')
def a(e): e.beam(19, 3, 11, 16, 2, PINE); e.poly([(6, 14), (14, 18), (10, 25), (2, 20)], YEL, .56, tex=lambda u, v: -.2 * ((u % 3) < 1))
@_('i_umbrella')
def a(e): e.beam(13, 8, 13, 22, 1.6, OAK); e.tube([(13, 22), (15, 24), (17, 22)], .9, OAK); e.ball(13, 12, 10.4, 9, PINK, .6, cut=lambda X, Y: Y < 12); [e.line([(13, 3), (13 + d, 11)], PINK[1]) for d in (-5, 4)]
@_('i_gift')
def a(e): e.box(5, 11, 21, 23, VIOLET, .58); e.box(4, 8, 22, 12, VIOLET, .66); e.box(11.5, 8, 14.5, 23, YEL, .64, line=0); [e.ball(13 + s * 3.4, 6, 3.2, 2.4, YEL, .62) for s in (-1, 1)]
def icons(t=0):
    c = 9; n = len(ITEMS); e = Fair(c * 30 + 4, -(-n // c) * 30 + 4); [e.put(globals()[k](), 17 + (i % c) * 30, 30 + (i // c) * 30) for i, k in enumerate(ITEMS)]; return e
