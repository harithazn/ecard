# The houses at the edge of the village: the surfer, the house of cats, the buffalo and its family, the house under a boat
from village3 import *
SKYW = ['1c2c5c', '34508c', '5480b8', '80acd4', 'aed0e4', 'd4ecf0', 'f6ffff']; SKL = '101c40'
def board_(e, x, f, h, R, L_, B, tilt=0.):  # a surfboard: a nose, a stringer, three bands
    X, Y = e.grid(); t = (f - Y) / h; c = x + tilt * (f - Y); w = 9.4 * np.sqrt(np.clip(np.sin(np.clip(t * .97 + .03, 0, 1) ** .86 * np.pi), 0, 1)); m = (np.abs(X - c) < w) & (t > 0) & (t < 1); e.paint(m, .68 - .036 * (X - c) - .05 * (t < .2), R, CUT, line=None)
    for a, b in ((.30, .36), (.39, .41), (.66, .70)): e.paint(m & (t > a) & (t < b), .78 - .036 * (X - c), B, CUT, line=None)
    e.c[m & (np.abs(X - c) < .7)] = rgb(CANV[5]); rim(e, m, L_)
@goods
def drying(e, x0, x1, y, sag, L):  # a line with washing: (at, width, height, ramp, line)
    X, Y = e.grid(); g = lambda x: y + sag * np.sin(np.pi * (x - x0) / (x1 - x0)); e.dots([(x, g(x)) for x in np.arange(x0, x1, .6)], OL)
    for x, w, h, R, L_ in L: m = (X > x) & (X < x + w) & (Y > g(x + w / 2) - .5) & (Y < g(x + w / 2) + h + 1.4 * np.sin(X * .6)); e.paint(m, .66 - .018 * (X - x) + .08 * np.sin(X * .9) - .05 * (Y - y) / h - .16 * (np.abs(Y - g(x + w / 2) - h * .7) < 1.2), R, CUT, line=None); rim(e, m, L_); e.dots([(x + 1, g(x) - 1), (x + 1, g(x)), (x + w - 1, g(x) - 1), (x + w - 1, g(x))], SUN[4])
def stilts_(e, xs, f, top, R=LOGW, L_=LGL, w=4):  # legs on flat stones
    X, Y = e.grid()
    for x in xs: z = box_(e, x - w, top, x + w, f); e.paint(z, .44 - .04 * (X - x) - .2 * (Y < top + 5), R, CUT, line=None); rim(e, z, L_); z = box_(e, x - w - 3, f - 3, x + w + 3, f + 3); e.paint(z, .6 - .03 * (X - x), STN, CUT, line=None); rim(e, z, STL)
def home4(at=1):  # Lani's: straw and blue boards. The waves decide when she opens the door. Three boards, and the yellow one is the good one
    e = Easel(400, 310); ax, f = 50, 282; X, Y = e.grid(); R = STRAW_; c = ax + 144
    m = (Y > f - 232) & (Y < f - 122 + 2 * np.sin(X * .05)) & (X > ax - 24 + (f - 122 - Y) * .07) & (X < ax + 312 - (f - 122 - Y) * .07); W = box_(e, ax, f - 128, ax + 288, f - 34); vert(e, W, ax, ax + 288, SKYW, SKL, 11, 5, .02); under(e, W, f - 112, 14, SKYW); roof(e, m, Y - f + 232, X - ax + 30, 'thatch', R, SWL, 14, 9, 121, .10 - .18 * (X - ax) / 288); z = box_(e, ax - 20, f - 236, ax + 308, f - 228); e.paint(z, .66 - .14 * (X - ax) / 288 - .2 * (Y > f - 231) + .14 * (((X + Y) % 9) < 2), R, CUT, line=None); rim(e, z, SWL)
    door(e, c, f - 34, 42, 82, CARROT, RFL); [(window(e, ax + x - 21, f - 100, ax + x + 21, f - 60, CANV, nx=2, ny=2, sill=0), shutter(e, ax + x - 35, f - 100, ax + x - 24, f - 58, CARROT, RFL), shutter(e, ax + x + 24, f - 100, ax + x + 35, f - 58, CARROT, RFL), flowerbox(e, ax + x - 22, ax + x + 22, f - 56, k, 8, seed=x)) for x, k in ((62, 'oy'), (226, 'pr'))]; lantern(e, ax + 110, f - 84)
    fr = gable(e, c, f - 186, c - 56, c + 56, f - 128, 34, 'thatch', R, line=SWL, rh=12, tw=9, seed=122); T = (np.abs(X - c) < 48) & (Y > fr) & (Y < f - 120); vert(e, T, c - 50, c + 60, SKYW, SKL, 9, 6, .0); under(e, T, fr, 9, SKYW, 1); barge(e, c, f - 186, c - 56, c + 56, f - 128, LOGW, LGL, 7); q = np.hypot(X - c, Y - f + 146); z = q < 14; e.paint(z, .88, CANV, CUT, line=None); rim(e, z, OL); z = (q < 11.4) & (Y > f - 148 + 3.4 * np.sin((X - c) * .5 + 1)); e.paint(z, .66 - .05 * (Y - f + 146) * .6, INDG, CUT, line=None); e.dots([(c - 9 + i, f - 148 + 3.4 * np.sin((i - 9) * .5 + 1)) for i in range(19)], 'ffffff')
    floor_(e, ax - 12, ax + 300, f - 36, f - 18, 6, LOGW, LGL, 11, .06, 5); stilts_(e, (ax - 4, ax + 82, ax + 206, ax + 292), f, f - 18)
    for x in (ax - 2, ax + 104, ax + 184, ax + 290): post(e, x, f - 120, f - 22, 3.2, LOGW, LGL)
    [railing(e, a, b, f - 21, 22) for a, b in ((ax + 2, ax + 101), (ax + 187, ax + 286))]; drying(e, ax + 186, ax + 288, f - 108, 5, ((ax + 196, 15, 24, TERRA, RFL), (ax + 218, 12, 15, CANV, OL), (ax + 238, 20, 28, TEAL, TL), (ax + 264, 13, 18, SUN, BRL)))
    steps(e, c - 22, c + 22, f - 22, 4, 5, 6, LOGW, LGL, .04, 2)
    board_(e, ax - 30, f + 2, 116, TERRA, RFL, CANV, .03); board_(e, ax - 12, f + 6, 102, SUN, BRL, TEAL, .05); board_(e, ax + 306, f + 4, 118, TEAL, TL, CANV, -.03)
    # sand she carries home in her shoes, a pot with a tall spiky friend, shells on the rail
    x = ax + 64; z = (np.abs(X - x) < 18 * np.clip((Y - f + 14) / 18, 0, 1)) & (Y < f + 5); e.paint(z, .72 - .014 * (X - x) + .14 * (hsh(e, 4, 1) - .5), ['8c6438', 'b88c50', 'd8b470', 'ecd094', 'f8e4b4', 'fff4d4', 'fffcec'], CUT, line=None); rim(e, z, '5c3c24'); bar(e, x + 6, f - 14, x + 2, f - 2, 1, TERRA, RFL); vase(e, ax + 30, f + 6, 11, 18, TERRA, RFL); [leaf_at(e, ax + 30 + a, f - 10, -np.pi / 2 + a * .13, 26, 2., IVYG, .1 - .02 * a) for a in (-7, 6, -4, 4, -1, 1)]; bushlet(e, ax + 226, f + 6, 15, 8, 'oy', 11); bushlet(e, ax + 262, f + 6, 12, 7, 'yo', 12); [orb(e, ax + x, f - 46, 3, ROSEC if i % 2 else CANV, OL, .06, 2.6, hi=1, back=0) for i, x in enumerate((22, 40, 78))]; return e
CATS = {'o': (['5c2414', '943c18', 'd06820', 'f09838', 'fcc070', 'fce0b0', 'fff4dc'], '34120c'), 'g': (['2c2c3c', '484858', '6c6c7c', '9494a0', 'b8b8bc', 'd8d8d4', 'f4f4ec'], '14141c'), 'w': (['6c6478', 'a098a8', 'ccc4c8', 'e8e0dc', 'f8f4ec', 'ffffff', 'ffffff'], '342c40'), 'b': (['141420', '242434', '34344c', '4c4c68', '68688c', '8c8cb0', 'b4b4d0'], '08080f')}
def cat(e, x, f, k='o', pose='sit', d=1):  # a cat. d: where it looks. Nothing in the village is taken as seriously as they take themselves
    R, L_ = CATS[k]; X, Y = e.grid(); u = (X - x) * d; v = Y - f
    if pose == 'sit':
        t = [(x - d * (6 + 4 * np.sin(s * 2.6)), f - 1 - s * 11) for s in np.linspace(0, 1, 18)]; T = np.zeros_like(e.a)
        for a, b in t: T |= np.hypot(X - a, Y - b) < 1.7
        B = (np.hypot((u + 1) / 6.2, (v + 6) / 6.6) < 1) | (np.hypot((u - 1.4) / 4.4, (v + 9) / 7) < 1); B &= v < .6; H = np.hypot((u - 3) / 5.4, (v + 17) / 4.6) < 1; hx, hy = 3, -17
    elif pose == 'lie':
        T = np.zeros_like(e.a)
        for s in np.linspace(0, 1, 18): T |= np.hypot(X - x + d * (10 + 5 * np.sin(s * 2)), Y - f + 2 + s * 5) < 1.6
        B = (np.hypot(u / 11, (v + 4.6) / 5.4) < 1) & (v < .6); H = np.hypot((u - 9) / 5.2, (v + 8) / 4.4) < 1; hx, hy = 9, -8
    else:  # walks, its tail up
        T = np.zeros_like(e.a)
        for s in np.linspace(0, 1, 18): T |= np.hypot(X - x + d * (9 + 2.4 * np.sin(s * 3)), Y - f + 10 + s * 11) < 1.5
        B = (np.hypot(u / 9.6, (v + 9) / 4.6) < 1) | ((v > -8) & (v < .6) & (np.minimum(np.abs(np.abs(u + .6) - 6), np.abs(np.abs(u + .6) - 3.4)) < 1.2)); H = np.hypot((u - 10) / 5, (v + 14) / 4.4) < 1; hx, hy = 10, -14
    E = np.zeros_like(e.a)
    for s in (-3.2, 2.6): E |= (np.abs(u - hx - s) < (v - hy + 8.4) * .62) & (v > hy - 8.4) & (v < hy - 2)
    M = T | B | H | E; st = (np.sin((u * .9 + v * .35) * 1.15) > .55) if k in 'og' else np.zeros_like(e.a); e.paint(M, .60 - .020 * (X - x) - .018 * (v + 8) - .16 * (st & (B | T)) + .05 * H, R, CUT, line=None); rim(e, M, L_); dry(e, grow1(M)); shade(e, (B & ~H & (np.hypot((u - hx) / 5.6, (v - hy - 2) / 5) < 1)), R, 1)
    ex = [(x + d * (hx + a), f + hy) for a in (-1.4, 2.6)]; e.dots(ex, L_ if k != 'b' else SUN[4]); e.dots([(x + d * (hx + 1), f + hy + 2)], ROSEC[3]); z = (B & (np.hypot((u - hx + 1) / 3, (v - hy - 9) / 3.4) < 1)) if pose == 'sit' else np.zeros_like(e.a); e.paint(z, .84, R, CUT, line=None)
def home5(at=1):  # the house of cats. Nobody knows who lives with whom
    e = Easel(400, 302); ax, f = 42, 276; X, Y = e.grid(); R = SLT; P, PL = MARB, MBL
    slope(e, ax - 10, ax + 298, f - 212, f - 122, 'slate', R, SLL, lean=6, rh=10, tw=14, seed=131, l=.02, moss_=.12, odd=PLUM, some=.06); ridge(e, ax - 4, ax + 292, f - 212, R, SLL, 15, 3.4); chimney(e, ax + 228, ax + 254, f - 250, f - 186, 'brick', seed=8); shade(e, box_(e, ax + 255, f - 208, ax + 263, f - 186), R, 2)
    dormer(e, ax + 88, f - 198, 22, 54, 28, 'slate', R, C=ROSEC, W=P, WL=PL, rh=9, tw=10, seed=7); flowerbox(e, ax + 72, ax + 104, f - 145, 'pw', 7, seed=4); cat(e, ax + 86, f - 207, 'o', 'lie', 1); cat(e, ax + 190, f - 214, 'g', 'walk', 1)
    W = box_(e, ax, f - 120, ax + 288, f - 14); clap(e, W, ax, ax + 288, f - 122, P, PL, 8, 5, -.02); under(e, W, f - 114, 14, P); eaves(e, ax - 10, ax + 298, f - 123, lace=1); z = box_(e, ax - 3, f - 16, ax + 291, f); stonew(e, z, size=13, seed=9, l=-.02); [corner(e, x, f - 118, f - 16, 5, l=l_) for x, l_ in ((ax, 0), (ax + 283, -.14))]
    door(e, ax + 144, f - 16, 42, 84, WINE, WNL); z = arched(e, ax + 136, f - 32, ax + 152, f - 17, 7); e.paint(z, .12, WINE, CUT, line=None); rim(e, z, WNL); e.dots([(ax + 141, f - 25), (ax + 146, f - 25)], SUN[4]); e.dots([(ax + 137 + i, f - 16) for i in range(15)], WINE[5])
    for x, C_, k in ((58, 'g', 'w'), (230, 'w', 'o')):
        window(e, ax + x - 22, f - 96, ax + x + 22, f - 46, ROSEC, nx=2, ny=2); shutter(e, ax + x - 36, f - 96, ax + x - 25, f - 44, PLUM, PLL); shutter(e, ax + x + 25, f - 96, ax + x + 36, f - 44, PLUM, PLL); cat(e, ax + x + (4 if x < 99 else -6), f - 46, k, 'sit', 1 if x < 99 else -1)
    lantern(e, ax + 112, f - 76); steps(e, ax + 120, ax + 168, f - 16, 3, 5, 5)
    # the climbing tree at the right, built by someone who had no say in it
    bar(e, ax + 320, f + 4, ax + 320, f - 122, 2.6, LOGW, LGL); [(bar(e, ax + 320, y + 8, ax + 320 + s * 14, y, 1.4, LOGW, LGL), e.paint(z, .76 - .26 * (Y > y + 1), LOGW, CUT, line=None), rim(e, z, LGL)) for y, s in ((f - 44, -1), (f - 76, 1), (f - 110, -1)) for z in (box_(e, min(ax + 318, ax + 320 + s * 22), y - 2, max(ax + 322, ax + 320 + s * 22), y + 4),)]
    cat(e, ax + 306, f - 46, 'o', 'sit', 1); cat(e, ax + 332, f - 78, 'b', 'lie', -1); cat(e, ax + 306, f - 112, 'w', 'lie', -1)
    # milk, a fish on a string, the rest of the family
    for x in (ax + 90, ax + 108): z = (np.hypot((X - x) / 8, (Y - f - 2) / 5) < 1) & (Y > f - 1); e.paint(z, .64 - .04 * (X - x), TEAL, CUT, line=None); rim(e, z, TL); z = np.hypot((X - x) / 7.6, (Y - f + 1) / 2.6) < 1; e.paint(z, .92, CANV, CUT, line=None); rim(e, z, TL)
    cat(e, ax + 66, f + 4, 'g', 'walk', 1); cat(e, ax + 24, f + 4, 'w', 'sit', 1); cat(e, ax + 196, f + 5, 'o', 'lie', 1); cat(e, ax + 244, f + 4, 'b', 'sit', -1); barrel(e, ax - 20, f + 4, 34, 11); cat(e, ax - 20, f - 29, 'g', 'sit', 1); creeper(e, [(ax - 2, f - 4), (ax + 1, f - 40), (ax - 3, f - 74), (ax + 2, f - 108), (ax + 14, f - 120)], 7, 26, fl='p'); bushlet(e, ax + 272, f + 4, 14, 9, 'vp', 9); return e
YELT = ['5c2418', '94481c', 'c87c24', 'ecac3c', 'fccc64', 'fce49c', 'fff6d4']; YLL = '34140c'; BUFF = ['20202c', '34343e', '4e4c54', '6c686c', '8e8888', 'b0a8a4', 'd4ccc4']; BFL = '100e18'
HORN_ = ['5c5458', '84786c', 'b0a488', 'd4c8a4', 'ece4c4', 'fcf8e4', 'ffffff']
def buffalo(e, x, y):  # a water buffalo looks out: wide horns, a soft nose, no hurry at all
    X, Y = e.grid(); u, v = X - x, Y - y
    z = (np.hypot(u / 26, (v - 30) / 18) < 1) & (v < 30); e.paint(z, .40 - .010 * u, BUFF, CUT, line=None); rim(e, z, BFL)
    H = np.zeros_like(e.a)
    for s in (-1, 1):
        for t in np.linspace(0, 1, 60): a = s * (9 + 27 * np.sin(t * 2.0)); b = -7 + 5 * np.sin(t * np.pi) - 20 * t ** 2.2; H |= np.hypot(u - a, v - b) < 4.4 * (1 - t) ** .7 + .8
    e.paint(H, .62 - .006 * u - .06 * v * .3 - .16 * ((np.hypot(u, v) % 5) < 1), HORN_, CUT, line=None); rim(e, H, BFL)
    for s in (-1, 1): a = np.radians(18) * s; p, q = (u - s * 16) * np.cos(a) + (v - 1) * np.sin(a), -(u - s * 16) * np.sin(a) + (v - 1) * np.cos(a); z = np.hypot(p / 8.4, q / 4) < 1; e.paint(z, .44 - .01 * u + .2 * (np.hypot(p / 5, (q - .6) / 2) < 1), BUFF, CUT, line=None); rim(e, z, BFL)
    z = (np.hypot(u / 11.4, (v + 1) / 11) < 1) | ((np.abs(u) < 10.4 - .16 * (v - 2)) & (v > -1) & (v < 20)); e.paint(z, .58 - .024 * u - .010 * v + .08 * (np.abs(u + 2) < 3) * (v < 12) + .06 * (hsh(e, 3, 2) - .5), BUFF, CUT, line=None); rim(e, z, BFL); z = np.hypot(u / 10.4, (v - 20) / 7) < 1; e.paint(z, .72 - .026 * u - .024 * (v - 20), BUFF, CUT, line=None); rim(e, z, BFL)
    for s in (-1, 1): z = np.hypot((u - s * 4.4) / 2, (v - 19) / 1.7) < 1; e.c[z] = rgb(BFL); z = np.hypot((u - s * 7.4) / 2.2, (v - 3) / 2.2) < 1; e.c[z] = rgb(BFL); e.dots([(x + s * 7.4 - 1, y + 2)], 'ffffff'); e.dots([(x + s * 7.4 - 2 + i, y) for i in range(5)], BUFF[5])
    e.dots([(x - 3 + i, y + 24) for i in range(7)], BFL); tuft = (np.abs(u) < 5 - .3 * (v + 12)) & (v > -13) & (v < -4 + 2 * np.sin(u * 1.7)); e.paint(tuft, .30 + .2 * (hsh(e, 5, 1) - .5), LOGW, CUT, line=None)
buffalo = goods(buffalo)
def home6(at=1):  # the buffalo has the bigger half of the house, and it was not asked about that either. Otto and his lunch live next door
    e = Easel(400, 326); ax, f = 44, 300; X, Y = e.grid(); c = ax + 82; R = YELT
    slope(e, ax + 152, ax + 302, f - 216, f - 120, 'barrel', R, YLL, lean=5, rh=12, tw=10, seed=141, odd=OLDT, some=.07); ridge(e, ax + 156, ax + 298, f - 216, R, YLL); chimney(e, ax + 240, ax + 264, f - 254, f - 188, 'stone', seed=8); shade(e, box_(e, ax + 265, f - 212, ax + 273, f - 188), R, 2)
    W = box_(e, ax + 160, f - 118, ax + 288, f - 16); stonew(e, W, CREAMP, PKL, 17, .66, 21, -.06); under(e, W, f - 114, 14, CREAMP); eaves(e, ax + 152, ax + 302, f - 121, lace=1); corner(e, ax + 282, f - 114, f - 16, 6, l=-.14)
    door(e, ax + 208, f - 16, 42, 84, TEAL, TL); window(e, ax + 242, f - 92, ax + 274, f - 48, CANV, nx=2, ny=2); flowerbox(e, ax + 240, ax + 276, f - 44, 'yo', 8, seed=5); lantern(e, ax + 176, f - 78)
    # the barn
    fr = gable(e, c, f - 222, ax - 14, ax + 178, f - 122, 62, 'barrel', R, line=YLL, rh=12, tw=10, seed=143, odd=OLDT, some=.07); M = (X > ax) & (X < ax + 164) & (Y > fr) & (Y < f - 12); vert(e, M, ax, ax + 200, WINE, WNL, 12, 7, .0); under(e, M, fr, 15, WINE); ridgev(e, c, f - 284, f - 224, R, YLL); barge(e, c, f - 222, ax - 14, ax + 178, f - 122, TRIM, WHL, 7); [corner(e, x, f - 112, f - 14, 6, l=l_) for x, l_ in ((ax, 0), (ax + 158, -.14))]
    z = box_(e, c - 20, f - 184, c + 20, f - 152); e.paint(z, .84, TRIM, CUT, line=None); rim(e, z, WHL); z = box_(e, c - 16, f - 180, c + 16, f - 156); e.paint(z, .10, WINE, CUT, line=None); rim(e, z, WHL); z &= (Y > f - 172 + 3 * np.sin(X * .5) + .02 * (X - c) ** 2); e.paint(z, .66 - .1 * (X - c) / 20 + .4 * (hsh(e, 5, 1) - .5), STRAW_, CUT, line=None)
    z = box_(e, c - 58, f - 116, c + 58, f - 10); e.paint(z, .82 - .1 * (X - c) / 116, TRIM, CUT, line=None); rim(e, z, WHL); K = box_(e, c - 51, f - 109, c + 51, f - 58); e.paint(K, .10 + .10 * hsh(e, 6, 7), WINE, CUT, line=None); rim(e, K, WHL); S0 = e.a.copy(); C0 = e.c.copy(); buffalo(e, c, f - 86); e.c[~K] = C0[~K]; e.a[~K] = S0[~K]
    D = box_(e, c - 51, f - 54, c + 51, f - 14); vert(e, D, c - 51, c + 60, WINE, WNL, 10, 8, .06); z = D & ((np.abs(np.abs(X - c) * 40 / 102 * 2 - np.abs(Y - f + 34) * 2) < 4.4)); e.paint(z, .80 - .1 * (X - c) / 116, TRIM, CUT, line=None); rim(e, z, WHL); rim(e, D, WHL); z = box_(e, c - 55, f - 60, c + 55, f - 54); e.paint(z, .88 - .2 * (Y > f - 57), TRIM, CUT, line=None); rim(e, z, WHL); [strap(e, c - 50, y, c - 34, y + 4) for y in (f - 48, f - 24)]
    z = box_(e, ax + 166, f - 18, ax + 292, f); stonew(e, z, size=13, seed=9, l=.0); z = box_(e, ax - 2, f - 12, ax + 168, f); stonew(e, z, size=12, seed=10, l=-.06); steps(e, ax + 186, ax + 230, f - 16, 3, 5, 5); lantern(e, ax + 152, f - 126)
    # hay, a wheel, a pail, his lunch
    bale(e, ax - 34, f + 6, 46, 24, 7, 3); bale(e, ax + 16, f + 7, 42, 22, 7, 5); bale(e, ax - 24, f - 20, 42, 22, 7, 7); x, y = ax + 150, f - 10; q = np.hypot(X - x, Y - y); r = (q < 18) & (q > 14); e.paint(r, .60 - .012 * (X - x) - .010 * (Y - y), OAK, CUT, line=None); rim(e, r, OL); [bar(e, x + np.cos(a) * 4, y + np.sin(a) * 4, x + np.cos(a) * 14, y + np.sin(a) * 14, 1.1, OAK, OL) for a in np.arange(0, 6.2, np.pi / 4)]; orb(e, x, y, 4, IRON, IL, .1, 4, hi=1, back=0)
    x = ax + 84; z = (np.abs(X - x) < 9 - (Y - f - 6) * -.0 + (f + 6 - Y) * .12) & (Y > f - 12) & (Y < f + 6); e.paint(z, .66 - .04 * (X - x) - .14 * (np.abs(Y - f + 4) < 1), IRON, CUT, line=None); rim(e, z, IL); z = np.hypot((X - x) / 11, (Y - f + 12) / 3) < 1; e.paint(z, .78, POOL, CUT, line=None); rim(e, z, IL)
    barrel(e, ax + 306, f + 4, 34, 11); bushlet(e, ax + 250, f + 4, 15, 9, 'oy', 11); bushlet(e, ax + 280, f + 5, 11, 7, 'yo', 12); return e
def float_(e, x, y, R, L_): orb(e, x, y, 6, R, L_, .06, 7, hi=1, back=0); X, Y = e.grid(); z = (np.hypot((X - x) / 6, (Y - y) / 7) < 1) & (np.abs(Y - y) < 1.6); e.paint(z, .8, CANV, CUT, line=None); e.dots([(x, y - 8 - i) for i in range(6)], OL)
def home7(at=1):  # an old boat came up this far in the great storm and nobody could carry it back. So they built a house under it
    e = Easel(400, 320); ax, f = 46, 288; X, Y = e.grid(); c = ax + 144; R = ['34303c', '545060', '787480', '9c9898', 'bcb8b0', 'd8d4c8', 'f4f0e4']; RL = '1a1824'; P, PL = ['14343c', '20545c', '34787c', '549c98', '80c0b0', 'b4e0cc', 'e4f8ec'], '0a2028'
    slope(e, ax - 20, ax + 308, f - 226, f - 128, 'shake', R, RL, lean=6, rh=12, tw=14, seed=151, l=.06, moss_=.06); ridge(e, ax - 14, ax + 302, f - 226, R, RL, 16, 3.6); chimney(e, ax + 232, ax + 258, f - 262, f - 200, 'stone', seed=8); shade(e, box_(e, ax + 259, f - 222, ax + 267, f - 200), R, 2)
    W = box_(e, ax, f - 126, ax + 288, f - 34); clap(e, W, ax, ax + 288, f - 128, P, PL, 8, 5, .0); under(e, W, f - 120, 14, P); eaves(e, ax - 20, ax + 308, f - 129, lace=1); [corner(e, x, f - 122, f - 34, 5, l=l_) for x, l_ in ((ax, 0), (ax + 283, -.14))]
    door(e, c, f - 34, 42, 82, INDG, INL); [(window(e, ax + x - 21, f - 98, ax + x + 21, f - 56, CANV, nx=2, ny=2, sill=0), shutter(e, ax + x - 35, f - 98, ax + x - 24, f - 54, INDG, INL), shutter(e, ax + x + 24, f - 98, ax + x + 35, f - 54, INDG, INL), flowerbox(e, ax + x - 22, ax + x + 22, f - 52, 'wy', 8, seed=x)) for x in (62, 226)]; [lantern(e, c + s * 32, f - 82) for s in (-1, 1)]
    floor_(e, ax - 24, ax + 312, f - 36, f - 18, 6, R, RL, 11, .10, 5); stilts_(e, (ax - 14, ax + 60, ax + 228, ax + 302), f, f - 18, R, RL)
    for x in (c - 48, c + 48): post(e, x, f - 130, f - 22, 4, R, RL, .06)
    # the boat: keel up, lapped planks that run to both ends, a patch
    u = (X - c) / 72; hull = f - 124 - 46 * np.sqrt(np.clip(1 - np.abs(u) ** 2.5, 0, 1)); m = (np.abs(u) < 1) & (Y > hull) & (Y < f - 122 - 2 * u ** 2); t = (Y - hull) / (f - 122 - hull + 1e-6); k = np.floor(t * 5); q = t * 5 - k; e.paint(m, .74 - .30 * (u * .5 + .5) - .16 * t - .16 * (q > .80) + .09 * (q < .20), TERRA, CUT, line=None); e.paint(m & (k == 2), .80 - .26 * (u * .5 + .5) - .16 * (q > .8), CANV, CUT, line=None); rim(e, m, RFL); z = (np.abs(X - c - 30) < 8) & (Y > f - 156) & (Y < f - 143); e.paint(z, .6, OAK, CUT, line=None); rim(e, z, OL); e.dots([(c + 30 + a, f - 149.5 + b) for a in (-6, 6) for b in (-4, 4)], OAK[5]); z = (np.abs(X - c) < 62) & (np.abs(Y - hull - 1.4) < 2.4) & (np.abs(u) < .5); e.paint(z, .72 - .2 * (Y > hull + 2), OAK, CUT, line=None); rim(e, z, OL)
    if WHEN[0] == 3: d = (11 + 1.8 * np.sin(X * .31) + 1.2 * np.sin(X * .13 + 2)) * np.clip(1 - np.abs(u) ** 2.4 * 1.15, 0, 1); s_ = (Y - hull > -2.6) & (Y - hull < d) & (np.abs(u) < .94) & (d > 1); e.paint(s_, .90 - .16 * u - .22 * (Y > hull + d - 1.6), ICE, CUT, line=None); tp = s_ & ~np.roll(s_, 1, 0) & (Y < hull); e.c[tp] = rgb(SNL_); b_ = m & (Y > hull + d) & (Y < hull + d + 2) & (d > 1); e.c[b_] = rgb(TERRA[1])
    z = (np.abs(X - c) < 76) & (Y > f - 126) & (Y < f - 119); e.paint(z, .76 - .1 * u - .24 * (Y > f - 122), OAK, CUT, line=None); rim(e, z, OL); z = box_(e, c - 20, f - 140, c + 20, f - 127); e.paint(z, .6, INDG, CUT, line=None); rim(e, z, INL); a5 = np.arctan2(X - c, -(Y - f + 133.5)); z = np.hypot(X - c, Y - f + 133.5) < 3.2 + 2.2 * np.cos(a5 * 5); e.paint(z, .86, SUN, CUT, line=None); [e.dots([(c + s * k, f - 133.5 + 1.5 * np.sin(k * .9)) for k in range(8, 18)], CANV[5]) for s in (-1, 1)]
    [railing(e, a, b, f - 21, 22, kind='cross') for a, b in ((ax - 20, c - 52), (c + 52, ax + 308))]
    # oars, a net over the rail, floats, stairs
    for x, d in ((ax + 2, .10), (ax + 16, .08)): bar(e, x, f - 24, x + 84 * d, f - 112, 1.5, OAK, OL); z = (np.abs(X - x - (f - 24 - Y) * d) < 4) & (Y > f - 124) & (Y < f - 98); e.paint(z, .72 - .05 * (X - x - 8), OAK, CUT, line=None); rim(e, z, OL)
    z = (X > ax + 26) & (X < ax + 84) & (Y > f - 46) & (Y < f - 24 + 5 * np.sin((X - ax) * .16)); g = (((X + Y) % 5) < 1) | (((X - Y) % 5) < 1); e.paint(z & g, .68 - .2 * ((X - ax - 26) / 58), HAY_, CUT, line=None); [e.dots([(ax + 28 + i * 9, f - 24 + 5 * np.sin((28 + i * 9) * .16)), (ax + 29 + i * 9, f - 24 + 5 * np.sin((28 + i * 9) * .16))], TERRA[3]) for i in range(7)]
    [float_(e, ax + x, f - 32, R_, L_) for x, R_, L_ in ((218, TERRA, RFL), (240, CANV, OL), (262, CARROT, RFL), (284, TEAL, TL))]; steps(e, c - 22, c + 22, f - 22, 4, 5, 6, R, RL, .08, 2)
    barrel(e, ax - 24, f + 4, 36, 12); vase(e, ax + 200, f + 6, 11, 18, COBALT, '0c1440'); pad(e, ax + 200, f - 14, 12, 9, IVYG, .0, 57, ln=6, wd=1.8, step=3.6); blooms(e, [(ax + 194, f - 16, 'w'), (ax + 204, f - 19, 'w'), (ax + 201, f - 11, 'y')]); crate(e, ax + 250, f - 10, ax + 280, f + 6, n=3, d=5); [leaf_at(e, ax + 258 + i * 7, f - 13, -.5 - .2 * i, 12, 3.2, INDG, .1) for i in range(3)]; bushlet(e, ax + 90, f + 6, 13, 7, 'wy', 12); return e
