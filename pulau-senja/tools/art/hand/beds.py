# Where you sleep. A: the wood, B: the cloth
import seats; from seats import *
LINEN = ['6c6074', '9c90a0', 'ccc0c0', 'ecdcd0', 'fcf0e0', 'fffaf0', 'ffffff']; LNL = '2c2034'
MOT = dict(star=['..x..', '.xxx.', 'xxxxx', '.xxx.', '..x..'], flow=['.x.x.', 'xxxxx', '.xox.', 'xxxxx', '.x.x.'], leaf=['...xx', '..xxx', '.xxx.', 'xxx..', 'x....'], dot=['.....', '..x..', '.xxx.', '..x..', '.....'], fish=['.....', '.xx.x', 'xxxxx', '.xx.x', '.....'], moon=['.xx..', 'xx...', 'xx...', 'xxx.x', '.xxx.'])
def quilt(e, m, x0, y0, cw, ch, R1=None, R2=None, mots=('star',), l=0., line=None, c1=None, c2=None):  # patches sewn together, each a little cushion of its own. R1, R2: the two cloths, mots: what is sewn on them
    R1 = R1 or B; R2 = R2 or LINEN; line = line or BL; X, Y = e.grid(); u, v = (X - x0) / cw, (Y - y0) / ch; i, j = np.floor(u).astype(int), np.floor(v).astype(int); p, q = u - i, v - j; L = .55 + l + .13 * (p < .2) + .11 * (q < .2) - .15 * (p > .84) - .15 * (q > .82) + .05 * np.sin(i * 3.1 + j * 1.7); k = (i + j) % 2 == 0
    lay(e, m, L, R1, line, part=.9); e.paint(m & ~k, L, R2); put(e, m & k & ((p < 1 / cw) | (q < 1 / ch)), R1[1]); put(e, m & ~k & ((p < 1 / cw) | (q < 1 / ch)), R2[2])
    for a in range(i[m].min(), i[m].max() + 1):
        for b in range(j[m].min(), j[m].max() + 1):
            M = MOT[mots[(a * 2 + b) % len(mots)]]; ev = (a + b) % 2 == 0; ox, oy = x0 + a * cw + (cw - 4) / 2, y0 + b * ch + (ch - 4) / 2
            for y, row in enumerate(M):
                for x, h in enumerate(row):
                    px_, py_ = int(ox + x), int(oy + y)
                    if h != '.' and 0 <= px_ < e.w and 0 <= py_ < e.h and m[py_, px_]: e.dots([(px_, py_)], (c1 or (R2[4] if h == 'x' else GOLDC[3])) if ev else (c2 or (R1[3] if h == 'x' else GOLDC[2])))
def pillow(e, x, y, a, b, R=None, line=None, l=0.): R = R or LINEN; line = line or LNL; pad_(e, x - a, y - b, x + a, y + b, R, line, l, min(7, b), 2.5); line_(e, [(x - a * .5, y + b * .2), (x - a * .1, y + b * .36), (x + a * .3, y + b * .2)], R[3]); line_(e, [(x - a * .62, y - b * .1), (x - a * .4, y + b * .06)], R[2])
def fold(e, x0, x1, y, h, R=None, line=None, seed=0):  # the sheet turned back over the blanket, a little uneven
    R = R or LINEN; X, Y = e.grid(); t = y + .7 * np.sin(X * .33 + seed); m = (X > x0) & (X < x1) & (Y > t) & (Y < t + h); lay(e, m, .66 - .1 * ((Y - t) / h) - .004 * (X - x0) + .05 * np.sin(X * .5 + seed), R, line or LNL, part=.9); seam(e, [(x0 + 1, y + h - 2), (x1 - 1, y + h - 2)], B[3])
def head_(e, c, y0, y1, w, seed, arch=6, heart=1):  # the board at the head: a bow on top, something carved
    X, Y = e.grid(); top = y0 + arch * ((X - c) / w) ** 2 - 1.6 * np.cos((X - c) / w * np.pi * 2); m = (np.abs(X - c) < w) & (Y > top) & (Y < y1); planks(e, c - w, y0 - 2, c + w, y1, max(3, int((y1 - y0) // 7)), A, AL, 1, .02, seed, m, g=2); k = m & (Y < top + 3.4); e.paint(k, .74 - .1 * (Y - top) / 3 - .05 * (X - c) / w, A); put(e, m & (Y > top + 3.4) & (Y < top + 4.5), A[1])
def post(e, x, y0, y1, w=2.4, l=0., k=3.2, foot=0): rod(e, x, y0 + 4, x, y1 - 2, w, A, AL, l); block(e, x - w - .6, y1 - 4, x + w + .6, y1 + .6, A, AL, l - .05, 1.6) if foot else 0; block(e, x - w - .9, y0 + 3.6, x + w + .9, y0 + 6, A, AL, l + .06, 1.5); orb_(e, x, y0 + 1, k, A, AL, l + .04, part=.9, back=0); e.dots([(x - 1, y0 - 1)], A[6])
def foot_(e, c, y0, y1, w, seed):  # the board at the feet: a rail, panels, a rail
    planks(e, c - w, y0, c + w, y1, 2, A, AL, 1, -.06, seed, g=1); planks(e, c - w - 1, y0 - 1.4, c + w + 1, y0 + 3, 1, A, AL, 1, .12, seed + 1, g=0)
def bigbed(v=0):
    e = room(84, 122); c, f = 41, 114; X, Y = e.grid(); head_(e, c, f - 102, f - 58, 30, 5, 7)
    k = [(c + a, f - 90 + b) for a, b in ((-3, -2), (-2, -3), (-1, -3), (0, -2), (1, -3), (2, -3), (3, -2), (3, -1), (3, 0), (2, 1), (1, 2), (0, 3), (-1, 2), (-2, 1), (-3, 0), (-3, -1))]; e.dots(k, A[1]); e.dots([(x, y) for x in range(c - 2, c + 3) for y in range(f - 92, f - 86) if abs(x - c) + max(0, y - f + 91) < 4 and (x, y) not in k], B[3]); [(line_(e, [(c + s * 7, f - 88), (c + s * 12, f - 91), (c + s * 19, f - 88)], A[1]), blade_(e, c + s * 12, f - 90, 5, 1.4, -90 + s * 30, A, AL, .2, .3), blade_(e, c + s * 16, f - 89, 5, 1.4, 90 - s * 30, A, AL, .2, .3)) for s in (-1, 1)]
    for s in (-1, 1): post(e, c + s * 31, f - 96, f - 20, 2.6, .0 - .05 * s, 3.6)
    block(e, c - 29, f - 62, c + 29, f - 24, LINEN, LNL, -.08, 3); [pillow(e, c + s * 14, f - 62, 14, 8.4, l=.02 - .03 * s) for s in (-1, 1)]; pad_(e, c - 9, f - 64, c + 9, f - 51, B, BL, .04, 5, 2.4); sticker(e, c - 3, f - 60, ['.ww.ww.', 'wwwwwww', 'wwwwwww', '.wwwww.', '..www..', '...w...'], {'w': 'fcf0e0'}, B[3], 0)
    m = (np.abs(X - c) < 30) & (Y > f - 49) & (Y < f - 15); quilt(e, m, c - 30, f - 46.4, 12, 11, mots=('star', 'flow')); e.shadow(m & (np.abs(X - c) > 27.6), .84); e.shadow(m & (Y > f - 20), .84); fold(e, c - 30.4, c + 30.4, f - 52, 6.6)
    foot_(e, c, f - 17, f - 1, 29, 11); [planks(e, c + x - 10, f - 12, c + x + 10, f - 4, 1, A2, A2L, 1, .1, 14 + x, g=1) for x in (-15, 15)]; [e.dots([(c + x + a, f - 9 + b) for a, b in ((0, -2), (-1, -1), (0, -1), (1, -1), (-2, 0), (-1, 0), (1, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (0, 2))], A[5]) for x in (-15, 15)]
    for s in (-1, 1): post(e, c + s * 31, f - 27, f, 2.8, .0 - .05 * s, 3.4, 1)
    return done(e)
def cot(v=0):  # 0: somebody tidy, with a bear. 1: somebody who reads until late
    e = room(74, 106); c, f = 36, 98; X, Y = e.grid(); head_(e, c, f - 86, f - 50, 24, 7 + v, 5); [planks(e, c + x - 1.3, f - 74, c + x + 1.3, f - 52, 1, A2, A2L, 0, .08, 40 + x, g=0) for x in (-16, -8, 0, 8, 16)]
    for s in (-1, 1): post(e, c + s * 25, f - 82, f - 16, 2.3, .0 - .05 * s, 3.1)
    block(e, c - 23, f - 54, c + 23, f - 20, LINEN, LNL, -.08, 3); pillow(e, c + (0 if v else -2), f - 54, 17, 8)
    m = (np.abs(X - c) < 24) & (Y > f - 43) & (Y < f - 13)
    if v: quilt(e, m, c - 24, f - 40, 9.6, 9, None, ['8c8478', 'b4a890', 'd8ccac', 'f0e4c4', 'fcf4dc', 'fffcf0', 'ffffff'], ('moon', 'dot', 'star'))
    else: j = (X - c + 48) % 12; lay(e, m, .55 + .12 * (j < 2) - .1 * (j > 10) + .05 * np.sin(Y * .5 + X * .2), B, BL, part=.9); k = m & (j > 3.4) & (j < 8.4); e.paint(k, .62 - .006 * (Y - f + 30) + .06 * np.sin(Y * .5), LINEN); put(e, m & (((j > 2.4) & (j < 3.4)) | ((j > 8.4) & (j < 9.4))), B[1]); [e.dots([(x, f - 36 + q * 7), (x + 1, f - 35 + q * 7), (x, f - 34 + q * 7), (x - 1, f - 35 + q * 7)], B[3]) for x in range(c - 18, c + 24, 12) for q in range(3)]
    e.shadow(m & (np.abs(X - c) > 22), .84); e.shadow(m & (Y > f - 18), .84); fold(e, c - 24.4, c + 24.4, f - 46, 5.6, seed=v)
    if v: stone_(e, (([(c + 2, f - 52), (c + 10, f - 54), (c + 11, f - 47), (c + 3, f - 45)], .8), ([(c + 10, f - 54), (c + 18, f - 52), (c + 19, f - 45), (c + 11, f - 47)], .55)), ['c8b48c', 'ecdcb4', 'fff8e0'], '1c3c5c', part=.9); [line_(e, [(c + 4 + i * .2, f - 51 + i * 2), (c + 9 + i * .2, f - 52 + i * 2)], '9c8c84') for i in range(3)]; line_(e, [(c + 10, f - 54), (c + 11, f - 47)], '2c5c8c'); body(e, [(c - 18, f - 30), (c - 4, f - 34), (c - 2, f - 24), (c - 16, f - 20)], GOLDC, GCL, .0, 3, .14 * (((X + Y).astype(int) % 3) == 0) - .07, part=.9)
    else:
        BE = ['4c2814', '84481c', 'b87430', 'dca054', 'f4cc88', 'fce8bc', 'ffffff']; BEL = '241008'; x, y = c + 13, f - 50; [orb_(e, x + s * 4, y - 9, 2.6, BE, BEL, .0, part=.9, back=0, hi=0) for s in (-1, 1)]; orb_(e, x, y - 5, 5.6, BE, BEL, .0, part=.9, back=0); orb_(e, x, y + 4, 5.6, BE, BEL, -.04, 5, part=.9, back=0, hi=0); orb_(e, x, y - 3, 2.4, BE[2:] + ['fce8bc'] * 2, BEL, .1, part=.3, back=0, hi=0); e.dots([(x - 2, y - 6), (x + 2, y - 6), (x, y - 4)], BEL); [orb_(e, x + s * 5.4, y + 3, 2.2, BE, BEL, -.03 * s, part=.9, back=0, hi=0) for s in (-1, 1)]; e.dots([(x - 1, y), (x, y + 1), (x + 1, y), (x - 2, y - 0), (x + 2, y)], 'd84848'); fold(e, c + 5, c + 22, f - 46, 5.6, seed=v)
    foot_(e, c, f - 15, f - 1, 23, 15 + v); [planks(e, c + x - 1.2, f - 12, c + x + 1.2, f - 3, 1, A2, A2L, 0, .08, 50 + x, g=0) for x in (-16, -8, 0, 8, 16)]
    for s in (-1, 1): post(e, c + s * 25, f - 24, f, 2.4, .0 - .05 * s, 3, 1)
    return done(e)
def bunk(v=0):  # whoever is older sleeps on top
    e = room(86, 144); c, f = 42, 136; X, Y = e.grid(); W = 31
    for s in (-1, 1): post(e, c + s * W, f - 122, f - 60, 2.5, .0 - .05 * s, 3.2)
    for y, who in ((f - 62, 1), (f, 0)):  # the upper first
        planks(e, c - W + 2, y - 46, c + W - 2, y - 33, 2, A2, A2L, 1, .04, 5 + who, g=1); block(e, c - W + 3, y - 34, c + W - 3, y - 12, LINEN, LNL, -.08, 3); pillow(e, c - 12, y - 35, 14, 7); m = (np.abs(X - c) < W - 2) & (Y > y - 27) & (Y < y - 9)
        if who: quilt(e, m, c - W + 2, y - 26, 9.7, 8.6, mots=('fish', 'star'))
        else: quilt(e, m, c - W + 2, y - 26, 9.7, 8.6, None, ['3c5c6c', '5c8c98', '84b8b8', 'b4dcd0', 'dcf4e4', 'f4fff4', 'ffffff'], ('leaf', 'dot'))
        fold(e, c - W + 1.6, c + W - 1.6, y - 29.6, 4.6, seed=who); e.shadow(m & (np.abs(X - c) > W - 4), .84)
        if not who: k = e.a & (Y < y - 40) & (Y > y - 47); e.shadow(k, .7)
        planks(e, c - W + 1, y - 11, c + W - 1, y - 3, 1, A, AL, 1, .04, 20 + who, g=2)
        if who: orb_(e, c + 15, y - 38, 5.4, ['5c0c14', '9c1c20', 'd43c30', 'f46c48', 'fca47c', 'fcd8c0', 'ffffff'], '24040c', .0, part=.9, back=0); k = np.hypot(X - c - 15, Y - y + 38) < 5.2; e.paint(k & (np.abs(X - c - 15 + .4 * (Y - y + 38)) < 1.5), .9, ['ece4d4', 'fffaf0']); e.dots([(c + 13, y - 41)], 'ffffff'); fold(e, c + 9, c + W - 2, y - 29.6, 4.6, seed=who)
    for s in (-1, 1): post(e, c + s * W, f - 66, f, 2.7, .0 - .05 * s, 3.2, 1)
    for s in (-1, 1): rod(e, c + 15 + s * 6.4, f - 74, c + 15 + s * 7.4, f - 1, 1.7, A, AL, .08 - .03 * s)
    for i in range(7): rod(e, c + 15 - 6.6, f - 66 + i * 10, c + 15 + 6.6, f - 66 + i * 10, 1.4, A, AL, .05)
    rod(e, c - W + 3, f - 105, c + 6, f - 105, 1.5, A, AL, .05); return done(e)
def futon(v=0):  # rolled out at night, rolled up by day, in theory
    e = room(78, 64); c, f = 38, 56; X, Y = e.grid(); pad_(e, c - 31, f - 40, c + 31, f + 1, LINEN, LNL, -.1, 6, 7); pillow(e, c, f - 42, 20, 7); [put(e, (np.abs(X - c - a) < .6) & (Y > f - 48) & (Y < f - 35) & (e.c.sum(-1) > 520), B[4]) for a in (-15, -13, 13, 15)]
    m = (np.abs(X - c) < 30) & (Y > f - 33) & (Y < f - 2 + .8 * np.sin(X * .3)); lay(e, m, .55 - .004 * (X - c), B, BL, part=.9)
    for j in range(5):  # waves, one behind the other
        for i in range(-3, 5):
            x, y = c + i * 12 - 6 * (j % 2), f - 27 + j * 7.4; d = np.hypot((X - x) / 6.2, (Y - y) / 6.6); k = m & (d < 1) & (Y < y + .6)
            for r0, r1, h in ((.84, 1, B[1]), (.62, .84, B[5]), (.42, .62, B[3]), (.2, .42, B[5]), (0, .2, B[3])): put(e, k & (d >= r0) & (d < r1), h)
    e.shadow(m & (X > c + 26), .84); e.shadow(m & (Y > f - 6), .84); fold(e, c - 30.4, c + 30.4, f - 36, 6, seed=3); return done(e)
def hammock(v=0):  # two posts from the boat shed, one sail nobody missed
    e = room(146, 88); c, f = 72, 82; X, Y = e.grid(); RO = ['5c4020', '94703c', 'ccA464'.lower(), 'f0d498']; W = 58
    for s in (-1, 1): block(e, c + s * W - 7, f - 6, c + s * W + 7, f + 1, A2, A2L, -.02 - .03 * s, 2); rod(e, c + s * W, f - 60, c + s * W, f - 5, 3.6, A, AL, .0 - .05 * s); orb_(e, c + s * W, f - 63, 4.6, A, AL, .04 - .04 * s, part=.9, back=0); [lay(e, (np.abs(X - c - s * W) < 4) & (np.abs(Y - y) < .9), .5 - .03 * (X - c - s * W), RO, '2c1c0c', part=.8) for y in (f - 50, f - 48, f - 46)]
    for s in (-1, 1): [tube(e, [(c + s * W, f - 48), (c + s * (W - 12), f - 40 + k * .6), (c + s * 33, f - 33 + k)], .8, RO, '2c1c0c', .0, soft=30, part=.9) for k in (-5, 0, 6)]
    sag = lambda x: 15 * np.sqrt(np.clip(1 - ((x - c) / 40) ** 2, 0, 1)); top = f - 35 + .42 * sag(X) + 1.2 * np.sin(X * .25); bot = f - 33 + 1.75 * sag(X); m = (np.abs(X - c) < 37) & (Y > top) & (Y < bot); u = (Y - top) / np.maximum(bot - top, 1); pi = np.arcsin(np.clip((X - c) / 40, -1, 1)) * 11 + 40; j = (pi.astype(int) // 4) % 2; L = .62 - .34 * u + .08 * np.sin(pi * 1.6) - .05 * (X - c) / 40
    back = (np.abs(X - c) < 34) & (Y > f - 37) & (Y < top + 2); lay(e, back, .2, LINEN, LNL, part=.9); pillow(e, c - 20, f - 34, 10, 6.4, GOLDC, GCL); lay(e, m, L, B, BL, part=.9); e.paint(m & (j == 1), L, LINEN); put(e, m & (((Y - top) < 1.6)), LINEN[5]); [e.dots([(x, int(f - 32 + 1.75 * sag(np.float64(x))) + q) for q in (0, 1, 2 + x % 2)], LINEN[4]) for x in range(c - 30, c + 31, 3)]
    body(e, [(c + 4, f - 31), (c + 16, f - 33), (c + 20, f - 30), (c + 19, f - 18), (c + 8, f - 15), (c + 5, f - 22)], ['1c3c5c', '2c6488', '4c94b0', '84c4cc', 'c4ecdc', 'f0fff4', 'ffffff'], '0c1c34', -.04, 4, .1 * (((X + Y).astype(int) % 4) < 1), part=.9); return done(e)
def canopy(v=0):  # the bed from the story Granny Joy tells when it rains
    e = room(108, 172); c, f = 53, 164; X, Y = e.grid(); W = 42
    head_(e, c, f - 104, f - 62, 34, 3, 9); D = np.hypot(X - c, Y - f + 90); [blade_(e, c, f - 90, 11, 2.6, t, GOLDC, GCL, .0, .7) for t in range(-180, 1, 30)]; disc(e, c, f - 89, 5, 5, GOLDC, GCL, .05, 0, part=.9)
    for s in (-1, 1): rod(e, c + s * (W - 4), f - 128, c + s * (W - 4), f - 30, 2, A2, A2L, -.04)
    block(e, c - 35, f - 64, c + 35, f - 26, LINEN, LNL, -.08, 3); [pillow(e, c + s * 17, f - 64, 16, 9, l=.02 - .03 * s) for s in (-1, 1)]; pillow(e, c, f - 58, 10, 7, GOLDC, GCL)
    m = (np.abs(X - c) < 36) & (Y > f - 50) & (Y < f - 16); quilt(e, m, c - 36, f - 47, 12, 11, None, None, ('flow', 'leaf', 'star')); e.shadow(m & (np.abs(X - c) > 33), .84); e.shadow(m & (Y > f - 21), .84); fold(e, c - 36.4, c + 36.4, f - 53, 7, seed=2)
    foot_(e, c, f - 18, f - 1, 35, 21); [planks(e, c + x - 9, f - 12, c + x + 9, f - 4, 1, A2, A2L, 1, .1, 14 + x, g=1) for x in (-23, 0, 23)]; [stone_(e, (([(c + x, f - 11), (c + x + 3, f - 8), (c + x, f - 5), (c + x - 3, f - 8)], .7),), GOLDC[2:], GCL, part=.8) for x in (-23, 0, 23)]
    # curtains, tied back with gold
    for s in (-1, 1):
        for P, l in (([(c + s * 28, f - 136), (c + s * 45, f - 136), (c + s * 45, f - 74), (c + s * 37, f - 72), (c + s * 30, f - 104)], .0), ([(c + s * 37, f - 72), (c + s * 45, f - 74), (c + s * 47, f - 30), (c + s * 34, f - 30)], -.05)): m = inside(e, smooth(P, 8) if 0 else P); lay(e, m, .52 + l + .2 * np.sin((X - c) * .9 + .02 * (Y - f) * s) - .05 * s, B, BL, part=.9)
        block(e, c + s * 41 - 6, f - 75, c + s * 41 + 6, f - 70, GOLDC, GCL, .0, 2); [line_(e, [(c + s * 38 + i, f - 69), (c + s * 38 + i, f - 62)], GOLDC[2 + i % 3]) for i in range(-1, 3)]
    for s in (-1, 1): post(e, c + s * W, f - 30, f, 3, .0 - .05 * s, 3.6, 1)
    # the roof: cloth over a frame, a hem of points with a bead on each
    top = f - 154 + 7 * ((X - c) / 46) ** 2; m = (np.abs(X - c) < 46) & (Y > top) & (Y < f - 126 + 4.6 * np.abs(np.sin((X - c) * np.pi / 15.3))); st = ((X - c + 92) / 7.66).astype(int) % 2; L = .66 - .012 * (Y - f + 150) + .12 * np.sin((X - c) * .82) - .05 * (X - c) / 46; lay(e, m, L, B, BL, part=.9); e.paint(m & (st == 1), L + .06, LINEN); k = m & (Y > f - 132) & (Y < f - 129); e.paint(k, .62 - .004 * (X - c), GOLDC); [orb_(e, c + x, f - 120, 1.8, GOLDC, GCL, .0, part=.9, back=0, hi=0) for x in np.arange(-38.3, 40, 15.3)]; planks(e, c - 47, f - 157, c + 47, f - 152, 1, A, AL, 1, .1, 6, (np.abs(X - c) < 47) & (Y > top - 3) & (Y < top + 2.4), g=0); [orb_(e, c + s * 46, f - 147, 3.4, GOLDC, GCL, .0, part=.9) for s in (-1, 1)]; orb_(e, c, f - 158, 3.6, GOLDC, GCL, .04, part=.9); return done(e)
PICS = dict(bigbed=(bigbed, 0, 41, 114), cot=(cot, 0, 36, 98), cot1=(cot, 1, 36, 98), bunk=(bunk, 0, 42, 136), futon=(futon, 0, 38, 56), hammock=(hammock, 0, 72, 80), canopy=(canopy, 0, 53, 164))
if __name__ == '__main__':
    import sys; look(globals(), sys.argv)
