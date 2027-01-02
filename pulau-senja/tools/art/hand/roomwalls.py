# The back wall of a room, eleven kinds, and the six shop walls with everything that hangs on them. A wall is quiet: what stands before it talks
import wallart; from wallart import *
TOP, FOOT = 16, 138; WB_, WL_ = BK['a86838']  # the beam ends here, the floor begins there
def noise(e, a, b, s=0): X, Y = e.grid(); return np.sin(X * a + s) * np.sin(Y * b + X * .13 + s * 2)
def beam(e, L, metal=0):  # the beam over the whole wall: two lengths of one tree
    X, Y = e.grid(); R, l = (IRON, IL) if metal else (WB_, WL_); m = Y < TOP - 1
    if metal: lay(e, m, .78 - .035 * Y + .04 * (X // 64 % 2), R, l, part=.9); [e.dots([(x, 4), (x + 1, 4), (x, 5)], R[5]) for x in range(8, L + 32, 32)]; [e.dots([(x + 1, 5)], R[1]) for x in range(8, L + 32, 32)]
    else: planks(e, 0, 0, L + 31.9, TOP - 1.2, 2, R, l, 1, .04, 7, g=3); [e.dots([(x, y)], R[1]) for x in range(int(L * .37), L, int(L * .6)) for y in range(2, 14) if y % 5]
    put(e, (Y > TOP - 1.5) & (Y < TOP), l)
def trim(e, L, R, l, w=16):  # a row of scallops under the beam, like the edge of a cloth
    X, Y = e.grid(); u = ((X - 16) % w - w / 2 + .5) / (w / 2); m = (Y >= TOP) & (Y < TOP + 3.4 + 4.4 * np.sqrt(np.clip(1 - u * u, 0, 1))) & (X >= 16) & (X < L + 16); k = m & ~np.roll(m, -1, 0); e.shadow((np.roll(m, 3, 0) | np.roll(m, 2, 0)) & ~m & (X >= 16) & (X < L + 16), .82); lay(e, m, .62 - .05 * (Y - TOP) * .6 - .1 * u + .1 * ((X - 16) // w % 2), R, l, part=1); put(e, k, R[1]); q = m & (np.abs(Y - TOP - 3) < .6); put(e, q, R[5])
def skirt(e, L, metal=0): X, Y = e.grid(); R, l = (IRON, IL) if metal else (WB_, WL_); m = (Y >= FOOT - 7) & (X >= 16) & (X < L + 16); lay(e, m, .66 - .07 * (Y - FOOT + 7) + .05 * noise(e, .11, .5), R, l, part=1); put(e, m & (Y < FOOT - 6), l); put(e, m & (Y >= FOOT - 6) & (Y < FOOT - 5), R[5]); put(e, m & (Y >= FOOT - 1), R[1])
def rail(e, L, y, R, l, h=5): X, Y = e.grid(); m = (Y >= y) & (Y < y + h) & (X >= 16) & (X < L + 16); lay(e, m, .74 - .1 * (Y - y), R, l, part=1); put(e, m & (Y < y + 1), l if R is not LINEN else R[1]); put(e, m & (Y >= y + 1) & (Y < y + 2), R[5]); put(e, m & (Y >= y + h - 1), R[0]); e.shadow((Y >= y + h) & (Y < y + h + 2) & (X >= 16) & (X < L + 16), .82)
def boards(e, L, y0, y1, R, l, w=16, seed=3, own=.0):  # upright boards, rounded at their edges
    X, Y = e.grid(); m = (Y >= y0) & (Y < y1) & (X >= 16) & (X < L + 16); i = ((X - 16) // w).astype(int); u = (X - 16) % w; g = np.random.default_rng(seed).random(L // w + 2); L_ = .52 + own + .09 * (g[np.clip(i, 0, len(g) - 1)] - .5) - .004 * (Y - y0); L_ = L_ + .11 * (u == 1) - .1 * (u >= w - 2) - .08 * ((np.sin(Y * .17 + i * 3.7) > .1) & (np.abs(u - 5 - (i * 3) % 6) < .6)); lay(e, m, L_, R, l, part=1); put(e, m & (u < 1), R[1]); [e.dots([(16 + j * w + w // 2, y0 + 3)], R[1]) for j in range(L // w)]
def plaster(e, L, y1, R=A, l=AL, lv=.6):  # smooth, with the marks of the trowel
    X, Y = e.grid(); m = (Y >= TOP) & (Y < y1) & (X >= 16) & (X < L + 16); lay(e, m, lv, R, l, part=1); g = np.random.default_rng(int(y1))
    for i in range(L // 22): x, y, w, k = int(g.integers(20, L + 4)), int(g.integers(TOP + 10, y1 - 5)), int(g.integers(3, 8)), g.random() < .5; c = R[3] if k else R[5]; e.dots([(x + a, y) for a in range(w)] + [(x + 1 + a, y + 1) for a in range(w - 2)], c)
    return m
def deep(e, L): X, Y = e.grid(); q = (X >= 16) & (X < L + 16); e.shadow(q & (Y >= TOP) & (Y < TOP + 5), .84); e.shadow(q & (X < 19), .9)
def flower5(e, x, y, R, c=None): e.dots([(x, y - 2), (x, y - 1), (x - 2, y), (x - 1, y), (x + 1, y), (x + 2, y), (x, y + 1), (x, y + 2), (x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1), (x + 1, y + 1)], R[3]); e.dots([(x, y - 2), (x - 2, y), (x - 1, y - 1)], R[5]); e.dots([(x + 1, y + 1), (x + 2, y), (x, y + 2)], R[2]); e.dots([(x, y)], c or GOLDC[4])
def strip(k, L=640):
    e = room(L + 32, FOOT); X, Y = e.grid(); metal = k == 'metal'; W_ = (X >= 16) & (X < L + 16) & (Y >= TOP); rng = np.random.default_rng(len(k) * 7 + 1)
    if k == 'bamboo':
        w = 11; x = 16; i = 0
        while x < L + 16:
            q = w + int(rng.integers(-1, 3)); u = (X - x) / q; m = W_ & (X >= x) & (X < x + q); o = (rng.random() - .5) * .16; off = rng.integers(0, 44); n = (Y + off) % 46; lay(e, m, .54 + o + .2 * np.cos((u - .33) * 3.4) - .1 + .05 * ((Y * .5 + i * 7).astype(int) % 11 == 0), A, AL, part=1); put(e, m & (X >= x + q - 1), A[1]); put(e, m & (n < 1), A[1]); put(e, m & (n >= 1) & (n < 2) & (u > .08) & (u < .8), A[5]); put(e, m & (n >= 45) & (u > .08) & (u < .8), A[4]); i += 1; x += q
        m = W_ & (np.abs(Y - 74) < 3); lay(e, m, .62 - .09 * (Y - 74) - .12 * (((X + Y * 1).astype(int) % 7) < 1), B, BL, part=.85)
    elif k == 'brick':
        y = TOP; j = 0; e.a |= W_; lay(e, W_, .32 + .06 * (noise(e, .9, 1.3) > .5), A, A[1], part=1)
        while y < FOOT:
            x = 16 - int(rng.integers(0, 20)) - (j % 2) * 14; h = 13
            while x < L + 16:
                w = int(rng.integers(24, 33)); m = W_ & (X >= x + 1) & (X < x + w) & (Y >= y + 1) & (Y < y + h); c_ = ((X < x + 2) | (X >= x + w - 1)) & ((Y < y + 2) | (Y >= y + h - 1)); m &= ~c_; o = (rng.random() - .5) * .2; lay(e, m, .54 + o - .012 * (Y - y) - .003 * (X - x) + .06 * (noise(e, .31, .43, j + x) > .55), A, A[2], part=1); put(e, m & (Y < y + 2), A[5] if o > .02 else A[4]); put(e, m & (Y >= y + h - 1), A[2]); put(e, m & (X >= x + w - 1), A[2])
                if rng.random() < .16: a, b = x + w * .4, y + 4; e.dots([(round(a), round(b)), (round(a) + 1, round(b) + 1), (round(a) + 1, round(b) + 2), (round(a) + 2, round(b) + 3)], A[1])
                x += w
            y += h; j += 1
    elif k == 'log':
        h = 19.2
        for j in range(6):
            y = TOP + 2 + j * h; m = W_ & (Y >= y) & (Y < y + h); v = (Y - y) / h; o = (rng.random() - .5) * .08; lay(e, m, .5 + o + .26 * np.cos((v - .34) * 3.1) - .12 + .05 * (np.sin(X * .05 + np.sin(Y * .9 + j) * 2 + j * 3) > .8), A, AL, part=1); put(e, m & (Y >= y + h - 1.6), A[0]); g = m & (np.abs(np.sin(Y * 1.15 + j + .7 * np.sin(X * .018 + j * 2))) < .13) & (np.sin(X * .037 + j * 5 + Y) > -.2) & (v > .14) & (v < .86); put(e, g, A[2])
            for x in 16 + rng.integers(20, L - 20, 3 if L > 500 else 2): D = np.hypot((X - x) / 1.4, Y - y - h * .5); q = m & (D < 5); e.paint(q, .35 + .14 * np.sin(D * 2.2), A)
            x = 16 + int(rng.integers(60, L - 60)); q = m & (np.abs(X - x) < .6) & (v < .9); put(e, q, A[1]); put(e, np.roll(q, 1, 1) & m, A[5])
        lay(e, W_ & (Y < TOP + 2), .2, A, AL, part=1)
    elif metal:
        u = (X - 16) % 10; lay(e, W_, .52 + .24 * np.cos((u - 3) / 10 * 2 * np.pi) + .04 * (noise(e, .03, .05, 3) > .6), A, AL, part=1); [lay(e, W_ & (X >= x) & (X < x + 2), .32, A, AL, part=1) for x in range(16 + 80, L + 16, 80)]; [e.dots([(x, y), (x + 1, y), (x, y + 1)], A[5]) for x in range(18, L + 16, 20) for y in (28, 66, 92, 122)]; [e.dots([(x + 1, y + 1), (x + 1, y + 2), (x, y + 2)], A[1]) for x in range(18, L + 16, 20) for y in (28, 66, 92, 122)]
        m = W_ & (Y >= 74) & (Y < 86); lay(e, m, .64 - .03 * (Y - 74) + .05 * (noise(e, .05, .2) > .6), B, BL, part=1); put(e, m & ((Y < 75) | (Y >= 85)), B[1]); put(e, m & (Y >= 75) & (Y < 76), B[5]); m = W_ & (Y >= 118) & (Y < FOOT - 7); lay(e, m, .4, B, BL, part=1); put(e, m & ((((X + Y) // 8).astype(int) % 2) == 0), B[4]); put(e, m & (Y < 119), B[1])
    elif k == 'plank':
        y = TOP; j = 0
        while y < FOOT:
            h = 12; x = 16 - int(rng.integers(0, 90))
            while x < L + 16:
                w = int(rng.integers(70, 120)); m = W_ & (X >= x) & (X < x + w) & (Y >= y) & (Y < y + h); o = (rng.random() - .5) * .13; lay(e, m, .55 + o - .006 * (Y - y), A, A[2], part=1); g = m & (np.abs(np.sin((Y - y) * .83 + 1.3 * np.sin(X * .035 + x) + x)) < .16) & (np.sin(X * .06 + Y * 2 + x) > .1); put(e, g, A[2] if o < 0 else A[3]); put(e, m & (Y < y + 1), A[5] if o > 0 else A[4]); put(e, m & (Y >= y + h - 1), A[2]); put(e, m & (X >= x + w - 1), A[2]); [e.dots([(x + a, y + b)], A[2]) for a in (3, w - 5) for b in (3, 8) if 16 <= x + a < L + 16 and y + b < FOOT]; x += w
            y += h; j += 1
        rail(e, L, 88, B, BL, 6)
    elif k == 'batik':  # big flowers in squares that stand on their corner
        plaster(e, L, 110); p = 64
        for j in range(3):
            for i in range(-1, L // (p // 2) + 1):
                if (i + j) % 2: continue
                x, y = 32 + i * p // 2, 38 + j * 32
                for s in (-1, 1):
                    for t in (-1, 1): [e.dots([(x + s * a, y + t * (28 - a))], B[3]) for a in range(2, 27, 2) if 16 <= x + s * a < L + 16 and TOP <= y + t * (28 - a) < 110]
                for th in range(8): a = th * np.pi / 4; r0 = 9 if th % 2 == 0 else 7; [e.dots([(round(x + np.cos(a) * r), round(y + np.sin(a) * r))], B[3 if r < r0 - 2 else 4]) for r in range(3, r0) if 16 <= x + np.cos(a) * r < L + 15 and TOP <= y + np.sin(a) * r < 109]
                if 20 < x < L + 12 and TOP + 3 < y < 107: flower5(e, x, y, B)
                [e.dots([(x + a, y + b), (x + a + (1 if a < 0 else -1), y + b)], B[2]) for a, b in ((-14, 0), (14, 0)) if 18 < x + a < L + 12 and TOP < y + b < 109]; [e.dots([(x, y + b)], B[2]) for b in (-13, -12, 12, 13) if 16 <= x < L + 16 and TOP < y + b < 109]
        rail(e, L, 108, WB_, WL_, 5); boards(e, L, 113, FOOT, A2, A2L, 16, 5, .0)
    elif k == 'dado':
        plaster(e, L, 92); [[e.dots([(x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)], A[5]) or e.dots([(x, y)], GOLDC[3]) for x in range(30 + (j % 2) * 16, L + 12, 32)] for j, y in enumerate(range(34, 88, 18))]; rail(e, L, 90, GOLDC, GCL, 5); m = W_ & (Y >= 95); lay(e, m, .5, B, B[2], part=1)
        for i in range(L // 40 + 1): x = 16 + i * 40; q = m & (X >= x + 5) & (X < x + 35) & (Y > 99) & (Y < 127); lay(e, q, .42, B, B[2], part=1); put(e, q & ((X < x + 6) | (Y < 101)), B[2]); put(e, q & ((X >= x + 34) | (Y >= 126)), B[4]); q = q & (X >= x + 9) & (X < x + 31) & (Y > 103) & (Y < 123); e.paint(q, .56 - .008 * (X - x + Y - 110), B); put(e, q & ((X < x + 10) | (Y < 105)), B[4]); put(e, q & ((X >= x + 30) | (Y >= 122)), B[2]); put(e, m & (X >= x) & (X < x + 1), B[2]); put(e, m & (X >= x + 1) & (X < x + 2), B[4])
    elif k == 'paper':
        plaster(e, L, 94); u = ((X - 16) // 16).astype(int) % 2; q = W_ & (Y < 94) & (u == 1); e.paint(q, .5 + .04 * (noise(e, .06, .09) > .6), A); put(e, W_ & (Y < 94) & ((X - 16) % 32 >= 15) & ((X - 16) % 32 < 16), A[5])
        for j, y in enumerate(range(34, 90, 19)):
            for x in range(24 + (j % 2) * 16, L + 12, 32): e.dots([(x, y + 3), (x, y + 4), (x, y + 5), (x, y + 6)], LEAFG[1]); e.dots([(x - 2, y + 4), (x - 1, y + 5), (x + 2, y + 5), (x + 1, y + 6)], LEAFG[2]); flower5(e, x, y, B)
        rail(e, L, 92, LINEN, LNL, 6); boards(e, L, 98, FOOT, B, BL, 16, 9)
    elif k == 'stripe':
        plaster(e, L, 98); u = (X - 16) % 32; q = W_ & (Y < 98) & (u >= 16); e.paint(q, .56 + .05 * (noise(e, .05, .08) > .6), B); put(e, W_ & (Y < 98) & ((u >= 16) & (u < 17) | (u >= 31)), B[2]); put(e, W_ & (Y < 98) & ((np.abs(u - 3.5) < .6) | (np.abs(u - 12.5) < .6)), A[5]); rail(e, L, 94, LINEN, LNL, 6); boards(e, L, 100, FOOT, LINEN, LNL, 16, 11, .05)
    elif k == 'tile':
        plaster(e, L, 76); i = ((X - 16) // 13).astype(int); j = ((Y - 84) // 12).astype(int); g = np.random.default_rng(4).random((60, 8)); m = W_ & (Y >= 76); lay(e, m, .68 + .13 * (g[np.clip(i, 0, 59), np.clip(j, 0, 7)] - .5) - .012 * ((Y - 84) % 12), LINEN, LNL, part=1); put(e, m & (((X - 16) % 13 < 1) | ((Y - 84) % 12 < 1)), LINEN[2]); put(e, m & ((X - 16) % 13 >= 1) & ((X - 16) % 13 < 2) & ((Y - 84) % 12 > 1) & ((Y - 84) % 12 < 5), LINEN[5]); m = W_ & (Y >= 76) & (Y < 84); lay(e, m, .66 - .06 * (Y - 76), B, BL, part=1); put(e, m & ((Y < 77) | (Y >= 83)), B[1]); put(e, m & (Y >= 77) & (Y < 78), B[5]); [e.dots([(x, 80), (x - 1, 81), (x + 1, 81), (x, 82)], B[5]) for x in range(22, L + 14, 13)]
        for a in range(3, L // 13, 5): b = (a * 3) % 3 + 1; x, y = 16 + a * 13 + 7, 84 + b * 12 + 6; flower5(e, x, y, B)
    else: plaster(e, L, 94); rail(e, L, 92, LINEN, LNL, 6); boards(e, L, 98, FOOT, B, BL, 16, 9)
    if k != 'log' or 1: deep(e, L)
    if k in ('bamboo', 'log', 'plank', 'batik'): trim(e, L, B, BL)
    elif k == 'tile': trim(e, L, B, BL)
    elif k == 'dado': trim(e, L, GOLDC, GCL)
    elif k in ('paper', 'plain', 'stripe'): trim(e, L, LINEN, LNL)
    skirt(e, L, metal); beam(e, L, metal); e.a[:] = (Y < TOP) | W_; return e
KINDS = ('bamboo', 'batik', 'brick', 'dado', 'log', 'metal', 'paper', 'plain', 'plank', 'stripe', 'tile')
# --- the six shops: a wall, its posts, and what the owner hung there. Everything keeps the place it had
def onto(P, q, x, y, far=3):  # hung up: it throws a small shadow on the wall, down and to the right
    p = np.array(P.convert('RGBA')).astype(float); a = np.array(q)[..., 3] > 0; H, W = a.shape
    for dy, dx in ((far, far), (far - 1, far)):
        for yy, xx in zip(*np.where(a)):
            Y_, X_ = yy + y + dy, xx + x + dx
            if 0 <= Y_ < p.shape[0] and 0 <= X_ < p.shape[1] and p[Y_, X_, 3] and not p[Y_, X_, 3] == 254: p[Y_, X_, :3] *= (.74, .7, .8); p[Y_, X_, 3] = 254
    p[..., 3] = np.where(p[..., 3] > 0, 255, 0); o = Image.fromarray(p.astype('uint8'), 'RGBA'); o.paste(q, (x, y), q); return o
def piece(n, a='a86838', b='d84838'): f, v, ax, ay = HANG[n]; return dyed(f(v), a, b), ax, ay
def chart(v=0):  # the letters at the doctor's. The last line says: stop guessing
    e = room(46, 62); c, t = 22, 6; m = paper_(e, c, t, 18, 47, .8, LINEN, AL); GL_ = {'E': '#####....###..#....####', 'F': '####...##..#...#...', 'P': '###.#.####..#..', 'T': '###.#..#..#..#.'}
    for (x, y, w, h) in ((c - 5, t + 6, 11, 2), (c - 5, t + 6, 3, 11), (c - 5, t + 10, 9, 2), (c - 5, t + 15, 11, 2), (c - 9, t + 20, 2, 7), (c - 9, t + 20, 6, 2), (c - 9, t + 23, 5, 1), (c - 1, t + 20, 2, 7), (c - 1, t + 20, 5, 1), (c + 3, t + 20, 2, 4), (c - 1, t + 23, 5, 1), (c + 7, t + 20, 5, 1), (c + 9, t + 20, 1, 7)): e.dots([(x + i, y + j) for i in range(w) for j in range(h)], '28243c')
    [e.dots([(c - 11 + i * 4, t + y), (c - 10 + i * 4, t + y), (c - 11 + i * 4, t + y + 1 + (i % 2)), (c - 10 + i * 4, t + y + 2)], '4c4860') for y in (30,) for i in range(6)]; [e.dots([(c - 10 + i * 3, t + 36), (c - 9 + i * 3, t + 36 + i % 2)], '6c6880') for i in range(7)]; frame2(e, c, t, 18, 47); return done(e)
def herbrow(v=0):  # what the doctor dries: each bunch has its own string
    e = room(96, 44); c, t = 47, 7; rod(e, c - 42, t, c + 42, t, 1.9, A, AL, .05); [orb_(e, c + s * 43, t, 2.6, A, AL, .0, part=.9, back=0) for s in (-1, 1)]
    for i, q in enumerate(('58a850', '8a5cc0', '46548c', 'f0b83c', '58a850', '2f8a68')): x = c - 35 + i * 14; line_(e, [(x, t + 2), (x, t + 6)], 'e8dcc0'); [blade_(e, x, t + 9, 13 + (i * 5 + int(a)) % 3, 3.2, a, *(BK[q] if i in (1, 2, 3) and a % 2 else (LEAFG, LGL)), .0, .6) for a in (60, 121, 75, 104, 91)]; block(e, x - 3, t + 6, x + 3, t + 9.4, B, BL, .0, 1.4)
    return done(e)
def panrack(v=0):  # the cafe: three pans, used every morning
    e = room(138, 52); c, t = 68, 7; rod(e, c - 62, t, c + 62, t, 1.8, IRON, IL, .1); [orb_(e, c + s * 63, t, 2.5, IRON, IL, .05, part=.9, back=0) for s in (-1, 1)]
    for x, (R_, l_) in ((-46, (TYRE, TYL)), (-18, (GOLDC, GCL)), (8, (TYRE, TYL))): rod(e, c + x, t + 2, c + x, t + 16, 1.5, WOODB, WBL); tube(e, [(c + x - 2, t + 3), (c + x, t - 1), (c + x + 2, t + 2)], .8, IRON, IL, .2, part=.9); X, Y = e.grid(); D = np.hypot(X - c - x, Y - t - 25); lay(e, D < 11, .62 - .03 * (X - c - x + Y - t - 25), R_, l_, part=.9); lay(e, D < 8, .3 + .016 * (X - c - x + Y - t - 25), R_, l_, part=.5)
    rod(e, c + 36, t + 2, c + 36, t + 22, 1, IRON, IL, .2); orb_(e, c + 36, t + 26, 5, IRON, IL, .05, part=.9); rod(e, c + 52, t + 2, c + 52, t + 18, 1, WOODB, WBL, .1); body(e, [(c + 48, t + 18), (c + 56, t + 18), (c + 57, t + 29), (c + 47, t + 29)], IRON, IL, .1, 3, raw=1, part=.9); [line_(e, [(c + 50 + i * 2, t + 20), (c + 50 + i * 2, t + 27)], IRON[1]) for i in range(3)]; return done(e)
def chili(v=0): e = room(20, 62); c = 9; line_(e, [(c, 4), (c, 50)], 'c8a464'); [blade_(e, c + (-1, 1)[i % 2], 9 + i * 4.6, 9, 2.4, (118, 62)[i % 2], *BK['d84838'], .0 + .04 * (i % 2), .5) for i in range(9)]; [e.dots([(c + (-1, 1)[i % 2], 8 + i * 5)], '4c8c34') for i in range(8)]; return done(e)
def garlicrope(v=0): e = room(22, 62); c = 10; line_(e, [(c, 4), (c, 50)], 'c8a464'); [(orb_(e, c + (-3, 3)[i % 2], 12 + i * 7, 4.4, LINEN, LNL, -.05, part=.9), e.dots([(c + (-3, 3)[i % 2], 8 + i * 7), (c + (-3, 3)[i % 2] + 1, 11 + i * 7)], 'c8a8b0')) for i in range(6)]; return done(e)
def menu(v=0):  # today: soup. Tomorrow: soup
    e = room(92, 68); c, t = 44, 6; X, Y = e.grid(); m = paper_(e, c, t, 37, 53, 0, ['143028', '1c4438', '285848', '3c7060'], AL); e.paint(m, .42 - .003 * (X - c) + .12 * (noise(e, .09, .2, 2) > .6), ['143028', '1c4438', '285848', '3c7060']); G = {'M': '#...###.###.#.##...##...#', 'E': '####...###.#...####', 'N': '#..###.##.###..##..#', 'U': '#..##..##..#' + '#..#.##.'}; x = c - 21
    for ch, w in (('M', 5), ('E', 4), ('N', 4), ('U', 4)):
        q = {'E': '#####...###.#...####'}.get(ch, G[ch]); [e.dots([(x + (i % w) * 2, t + 7 + (i // w) * 2), (x + (i % w) * 2 + 1, t + 7 + (i // w) * 2), (x + (i % w) * 2, t + 8 + (i // w) * 2), (x + (i % w) * 2 + 1, t + 8 + (i // w) * 2)], 'f4f0dc') for i, v_ in enumerate(q) if v_ == '#']; x += w * 2 + 2
    bowlf(e, c - 16, t + 42, 11, 9); [line_(e, [(c - 20 + i * 4, t + 29), (c - 19 + i * 4, t + 26), (c - 20 + i * 4, t + 23)], 'f4f0dc') for i in range(3)]; lay(e, np.hypot((X - c + 16) / 9.4, (Y - t - 33) / 2.4) < 1, .7, ORG, ORL, part=.6); [e.dots([(c + 4 + j, t + y) for j in range(w)], h) for y, w, h in ((24, 16, 'f4f0dc'), (29, 20, 'f4d468'), (34, 13, 'f49cb4'), (39, 18, 'f4f0dc'))]; [e.dots([(c + 27, t + y), (c + 28, t + y)], 'f4f0dc') for y in (24, 29, 34, 39)]; frame2(e, c, t, 37, 53); return done(e)
def shoe_(v=0): e = room(30, 34); tube(e, [(8, 27), (5, 14), (13, 5), (22, 14), (19, 27)], [2.6, 3, 3.4, 3, 2.6], IRON, IL, .05, soft=40, part=.9); [e.dots([(x, y)], IL) for x, y in ((6, 20), (6, 14), (9, 8), (18, 8), (21, 14), (21, 20))]; return done(e)
def shield(v=0):
    e = room(44, 52); c, t = 21, 6; X, Y = e.grid(); [(rod(e, c - s * 15, t + 2, c + s * 14, t + 37, 1.3, IRON, IL, .2), block(e, c + s * 12 - 3, t + 33, c + s * 12 + 3, t + 36, GOLDC, GCL, .0, 1), orb_(e, c + s * 15, t + 39, 1.9, GOLDC, GCL, .0, part=.9, back=0)) for s in (-1, 1)]; P = [(c - 12, t + 4), (c, t + 1), (c + 12, t + 4), (c + 12, t + 19), (c + 7, t + 30), (c, t + 36), (c - 7, t + 30), (c - 12, t + 19)]; m = inside(e, P); body(e, None, B, BL, .0, 4, m=m, part=.9); e.paint(m & (X > c) & (Y > t + 4), .7 - .02 * (X - c), LINEN); k = m & ~(np.roll(m, 2, 0) & np.roll(m, -2, 0) & np.roll(m, 2, 1) & np.roll(m, -2, 1)); e.paint(k, .74 - .02 * (X - c) - .008 * (Y - t), GOLDC); stone_(e, (([(c, t + 10), (c + 5, t + 17), (c, t + 24), (c - 5, t + 17)], .7),), GOLDC[2:], GCL, part=.9); return done(e)
def label(v=0): e = room(26, 12); block(e, 3, 3, 22, 8, GOLDC, GCL, .05, 1.6); line_(e, [(7, 5), (17, 5)], GOLDC[1]); return done(e)
def glass_(): a, b = window(0, 0), window(0, 1); g = (a.c != b.c).any(-1); o = np.dstack([b.c, np.where(g, 255, 0)]).astype('uint8'); return Image.fromarray(o, 'RGBA')
def post2(P, x, wood='a86838'): q = dyed(wpost(), wood, 'f0b83c'); return onto(P, q, x - 11, FOOT - 138, 2)
SHOPW = {  # width of the wall, its kind, its two colours, posts, and what hangs: name, x of its middle, y of its top edge, its colours
    'wall': (420, 'paper', 'f0cca0', 'c8743c', (20, 142, 310, 432), (('window', 191, 20, 'f0b83c', 'd84838'), (chili, 239, 24), (garlicrope, 294, 24), ('clock', 267, 26, 'c88030', 'd84838'))),
    'c_wall': (420, 'tile', 'f0d8d4', '40a8b0', (20, 432), ((chart, 160, 24, 'f0dcc8', '40a8b0'), ('window', 231, 18, 'f0b83c', '40a8b0'), (herbrow, 324, 22, 'a86838', 'd84838'))),
    'k_wall': (484, 'bamboo', 'd8a850', 'e87838', (20, 496), ((panrack, 100, 22), (chili, 205, 24), (menu, 255, 24, 'a86838', '40a8b0'), ('picture1', 421, 24, 'e0a058', 'd84838'))),
    'm_wall': (548, 'dado', 'f0d4c8', '7c3458', (20, 560), (('banner', 51, 18, 'f0b83c', '8a5cc0'), ('picture0', 174, 24, 'f0b83c', 'd84838'), ('picture2', 236, 24, 'f0b83c', 'd84838'), ('banner', 290, 18, 'f0b83c', '8a5cc0'), ('picture3', 344, 24, 'f0b83c', 'd84838'), ('picture1', 406, 24, 'f0b83c', 'd84838'), ('banner', 529, 18, 'f0b83c', '8a5cc0'), (label, 174, 74), (label, 236, 74), (label, 344, 74), (label, 406, 74))),
    's_wall': (420, 'brick', '8c8498', 'd84838', (20, 432), (('toolrack', 179, 30, 'a86838', 'd84838'), (shoe_, 232, 32), (shield, 348, 30, 'a86838', 'd84838'), (shield, 404, 30, 'a86838', '40a8b0'))),
    'w_wall': (484, 'plank', 'd08c54', '4c9c6c', (20, 496), (('toolrack', 181, 30, 'a86838', 'd84838'), ('window', 279, 20, 'f0b83c', '2f8a68'), ('picture0', 458, 24, 'e0a058', 'd84838')))}
NIGHTW = {'wall': 'night', 'c_wall': 'c_night', 'w_wall': 'w_night'}
def shopwall(k):  # the picture, and where the panes are after dark
    L, kind, a, b, posts, H = SHOPW[k]; P = dyed(strip(kind, L), a, b); N = None
    for x in posts: P = post2(P, x)
    for n, x, y, *col in H:
        ca, cb = (col + ['a86838', 'd84838'][len(col):])[:2] if col else ('a86838', 'd84838')
        if callable(n): q = dyed(n(), ca, cb); bb = q.getbbox(); q = q.crop(bb); P = onto(P, q, int(x - q.width // 2), y)
        else:
            q, ax, ay = piece(n, ca, cb); X0, Y0 = int(x - ax), int(y - ay + 4); P = onto(P, q, X0, Y0)
            if n == 'window': N = Image.new('RGBA', P.size); g = glass_(); N.paste(g, (X0, Y0), g)
    P = P.crop((0, 0, P.width, FOOT)); return P, N
if __name__ == '__main__':
    import sys; cols = {'bamboo': ('dcb47c', '58a850'), 'batik': ('e8dcc0', '3c78c0'), 'brick': ('b06048', 'd84838'), 'dado': ('e8d0c0', '8a5cc0'), 'log': ('b07038', 'd84838'), 'metal': ('8c9ca8', 'e87838'), 'paper': ('f0d8b4', 'd84838'), 'plain': ('f0dcb4', '40a8b0'), 'plank': ('c88850', '4c9c6c'), 'stripe': ('f4e0c0', '40a8b0'), 'tile': ('e8d4cc', '40a8b0')}; ks = sys.argv[3:] or KINDS; n = int(sys.argv[2]); O = Image.new('RGB', (360 * 2, (len(ks) + 1) // 2 * 146), (90, 60, 50))
    if ks[0] in SHOPW:
        Q = [shopwall(k)[0] for k in ks]; O = Image.new('RGB', (600, 146 * len(Q)), (90, 60, 50)); [O.paste(q, (4, 4 + i * 146), q) for i, q in enumerate(Q)]; O.resize((O.width * n, O.height * n), 0).save(sys.argv[1]); print(O.size); sys.exit()
    for i, k in enumerate(ks): p = dyed(strip(k), *cols[k]).crop((0, 0, 352, 138)); O.paste(p, (i % 2 * 360 + 4, i // 2 * 146 + 4), p)
    O.resize((O.width * n, O.height * n), 0).save(sys.argv[1]); print(O.size)
