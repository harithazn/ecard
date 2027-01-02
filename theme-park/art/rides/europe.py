# Europe: what people ride, swing and slide on between Iceland and the Black Sea
from fair import *
from classics import wheel_frame
def onion(e, x, y, r, R, n=8, ph=0, gold=1):  # an onion dome, r wide
    e.lathe(x, y, [(r * .62, 0), (r * .95, r * .3), (r, r * .62), (r * .8, r * 1.05), (r * .42, r * 1.45), (r * .14, r * 1.85), (r * .05, r * 2.3)], R, .22, n, ph, .5)
    if gold: e.ball(x, y - r * 2.35, 1.8, 1.8, GOLD, .7, spec=0); e.line([(x, y - r * 2.4), (x, y - r * 2.4 - 6)], GOLD[4])
def viking(t=0):  # Norway: a longship that swings until the dragon looks straight down. Shields along its side, one of them is a cheese
    e = Fair(250, 220); cx, f = 125, 214; px_, py = cx, 40; A = np.sin(t * TAU) * .62
    for s in (-1, 1): e.beam(px_ + s * 4, py + 6, cx + s * 64, f - 16, 7, OAK, .34)
    def T(x, y): return px_ + x * np.cos(A) - y * np.sin(A), py + x * np.sin(A) + y * np.cos(A)
    o = lambda P: [T(*p) for p in P]; a, b = T(-34, 94), T(34, 94); [e.beam(px_, py, *q, 3, STEEL, .5) for q in (a, b)]
    L = 120; tp = [(x, 94 + 2 - 20 * (abs(x) / 80) ** 3) for x in np.linspace(-80, 80, 33)]; bt = [(x, 128 - 26 * (abs(x) / 78) ** 2.4) for x in np.linspace(76, -76, 33)]
    sd = np.degrees(A)
    e.tube(o([(-76, 88), (-88, 74), (-92, 54), (-82, 46), (-78, 54)]), lambda u: 5 - 3 * u, OAK, .56); [e.tube(o([(-90 - 0, 72 - k * 7), (-97, 69 - k * 7)]), 1.2, GOLD, .6) for k in range(3)]
    e.tube(o([(76, 90), (88, 76), (90, 54), (80, 40)]), lambda u: 5.5 - 1.2 * u, OAK, .56, stripe=(GOLD, 11, 0)); hd = T(82, 38)
    for i, x in enumerate((-58, -42, -26, -10, 8, 24, 40, 56)): q = T(x, 97 - 15 * (abs(x) / 70) ** 3); rider(e, q[0], q[1], i + 60, 'up', t=t)
    e.poly(o(tp + bt), OAK, .58, tex=None); H = np.linspace(0, 1, 7)[1:-1]
    for h in (.34, .67): e.line(o([(x, (94 - 20 * (abs(x) / 80) ** 3) * (1 - h) + (128 - 26 * (abs(x) / 78) ** 2.4) * h) for x in np.linspace(-76, 76, 90)]), OAK[1])
    e.tube(o([(x, 96 - 20 * (abs(x) / 80) ** 3) for x in np.linspace(-80, 80, 20)]), 1.8, GOLD, .56)
    for i, x in enumerate(np.linspace(-60, 60, 9)):
        q = T(x, 105 - 17 * (abs(x) / 76) ** 3); R, R2 = [(RED, CREAM), (BLUE, GOLD), (TEAL, CREAM), (YEL, RED)][i % 4]; e.ball(*q, 7.4, 7.4, R, .52, spec=0)
        if i == 5: e.ball(*q, 7.2, 7.2, YEL, .6, spec=0); [e.ball(q[0] + u, q[1] + v, 1.4, 1.4, YEL, .1, line=0, spec=0) for u, v in ((-3, -2), (2, -3), (3, 2), (-1, 3))]
        else: [e.beam(q[0] + 6 * np.cos(z), q[1] + 6 * np.sin(z), q[0] - 6 * np.cos(z), q[1] - 6 * np.sin(z), 1.8, R2, .6, line=0) for z in (A + .4, A + .4 + PI / 2)]; e.ball(*q, 2, 2, GOLD, .7, spec=0)
    X, Y = hd; e.tube([(X + 2, Y + 2), (X + 8, Y - 2), (X + 18, Y + 3)], lambda u: 6.5 - 2.5 * u, RED, .56); e.tube([(X + 4, Y + 7), (X + 15, Y + 11)], lambda u: 3 - u, RED, .4); [e.poly([(X + 9 + k * 3, Y + 6), (X + 11 + k * 3, Y + 6), (X + 10 + k * 3, Y + 9)], WHITE, .8, line=0) for k in range(3)]; e.ball(X + 7, Y - 3, 2.6, 2.6, YEL, .8, spec=0); e.dots([(X + 8, Y - 3)], '1c1424'); [e.tube([(X + 1, Y - 5), (X - 5, Y - 10 + k * 5), (X - 10, Y - 9 + k * 6)], lambda u: 2 - 1.4 * u, GOLD, .6) for k in (0, 1)]
    for s in (-1, 1): e.beam(px_ + s * 2, py, cx + s * 78, f - 10, 8, PINE, .6, tex=grain(.3)); e.ball(cx + s * 40, py + 88, 4, 4, IRON_, .5) if 0 else None
    e.ball(px_, py, 9, 9, GOLD, .56); e.ball(px_, py, 4, 4, RED, .5); [e.tube([(px_ + s * 5, py - 7), (px_ + s * 12, py - 18), (px_ + s * 22, py - 20)], lambda u: 3.4 - 2.4 * u, OAK, .56) for s in (-1, 1)]
    e.box(24, f - 12, 226, f - 4, PINE, .62, tex=planks(8)); e.box(24, f - 4, 226, f + 1, STONE, .5, tex=bricks(9, 5)); steps(e, cx, f + 1, 32, 3); grass(e, [(22, f + 2, 4), (230, f + 2, 4), (70, f + 3, 3)]); return e
def helter(t=0):  # England: a wooden lighthouse with a slide wound round it. One goes down on a doormat
    e = Fair(150, 268); cx, f = 75, 261; deck(e, cx, f, 64, 19, 6, PINE, [BLUE, CREAM], 22)
    y0 = f - 26; r = lambda h: 33 - 15 * h / 168; N = 3.1; SL = []
    for k in range(401): h = 158 - 158 * k / 400; a = k / 400 * N * TAU + .6; SL.append((h, a, k / 400))
    def piece(front):
        for (h, a, k), (h2, a2, k2) in zip(SL, SL[1:]):
            if (np.cos((a + a2) / 2) > 0) != front: continue
            R1, R2 = r(h) + 1, r(h) + 19; q = []
            for hh, aa, rr in ((h, a, R1), (h, a, R2), (h2, a2, R2), (h2, a2, R1)): q.append((cx + rr * np.sin(aa), y0 - hh + rr * np.cos(aa) * .3))
            e.poly(q, YEL, .66 - .22 * np.sin(a), line=0, edge=0); x, y = q[1]; x2, y2 = q[2]
            for z in range(6): e.dots([(x, y - 3 + z), ((x + x2) / 2, (y + y2) / 2 - 3 + z)], RED[[5, 4, 4, 3, 2, 0][z] - (1 if np.sin(a) > .5 and z < 5 else 0)])
            e.dots([(x, y - 4)], RED.line)
    def guest(front):
        for j, sd in ((0, 3), (.5, 8)):
            k = (t + j) % 1; h, a, _ = SL[int(k * 400)]; 
            if (np.cos(a) > 0) == front: rr = r(h) + 11; x, y = cx + rr * np.sin(a), y0 - h + rr * np.cos(a) * .3; e.box(x - 7, y - 2, x + 7, y + 1, TEAL, .5); rider(e, x, y - 1, sd, 'up', t=t)
    piece(0); guest(0)
    def wall(sd, S): w = ((sd * 14) % 1 > .32) & ((sd * 14) % 1 < .68) & ((S * 6.3) % 1 > .3) & ((S * 6.3) % 1 < .72) & (np.floor(sd * 14) % 3 == 0); return np.where(w, 2, np.floor(S * 9.0 + sd * 3).astype(int) % 2), -.2 * w
    e.lathe(cx, y0, [(34, 0), (18, 168)], [CREAM, RED, SKY], .3, 0, 0, .54, pat=wall, tex=lambda x, y: -.1 * ((x % 7) < 1)); piece(1); guest(1)
    e.lathe(cx, y0 - 166, [(20, 0), (26, 4), (26, 8)], PINE, .3); [e.beam(cx + 24 * np.sin(a), y0 - 174 + 7 * np.cos(a), cx + 24 * np.sin(a), y0 - 184 + 7 * np.cos(a), 1.4, WHITE) for a in np.linspace(-1.5, 1.5, 7)]; rider(e, cx - 9, y0 - 170, 21, 'wave', t=t); e.box(cx - 2, y0 - 192, cx + 12, y0 - 170, DARK, .3); e.lathe(cx, y0 - 190, [(25, 0), (20, 5), (9, 20), (2, 32)], [BLUE, CREAM], .3, 12); e.ball(cx, y0 - 224, 2.4, 2.4, GOLD, .7); e.flag(cx, 10, 14, 7, RED, t, 9) if 0 else None
    e.box(cx - 9, f - 46, cx + 9, f - 20, RED, .36); e.box(cx - 7, f - 43, cx + 7, f - 20, DARK, .2, line=GOLD[3]); word(e, cx - 9, f - 54, 'FUN', GOLD[5], RED[0]); return e
def chairswing(t=0):  # Germany and Austria: chairs on chains that fly out when the crown turns. Painted with the mountains they can see from up there
    e = Fair(290, 236); cx, f = 145, 229; deck(e, cx, f, 62, 19, 8, PINE, [VIOLET, GOLD], 20, t / 8, t, lamps=17); top = 66
    n = 16; S = []
    for i in range(n): a = (i / n + t / 8) * TAU; S.append((np.cos(a), np.sin(a), i))
    def chairs(front):
        for cz, sx, i in sorted(S):
            if (cz > 0) != front: continue
            x0, y0 = cx + 84 * sx, top + 22 + 22 * cz; x, y = cx + 128 * sx, top + 88 + 33 * cz + 2 * np.sin(t * TAU + i); [e.line([(x0 + d, y0), (x + d * 2, y - 6)], STEEL[4 if front else 2]) for d in (-2, 2)]
            R = [RED, YEL, TEAL, PINK][i % 4]; rider(e, x, y, i + 90, ['up', 'hold', 'wave'][i % 3], t=t, back=cz < -.5); e.box(x - 7, y - 1, x + 7, y + 3, R, .56); [e.beam(x + s * 3, y + 4, x + s * 3 + 3 * sx, y + 11, 2, BLUE if i % 2 else BROWN, .5) for s in (-1, 1)]; e.dots([(x - 7, y - 2), (x + 6, y - 2)], GOLD[5])
    chairs(0)
    def pan(sd, S): q = sd * 10 % 1; hill = S < .30 + .30 * np.abs(((sd * 20) % 1) - .5) + .1 * np.sin(sd * 60); fr = (q < .07) | (q > .93) | (S < .06) | (S > .94); snow = hill & (S > .44); return np.where(fr, 1, np.where(snow, 3, np.where(hill, 2, 0))), 0. * S
    e.lathe(cx, f - 30, [(18, 0), (18, 6), (15, 10), (15, 96), (20, 104), (36, 112)], [SKY, GOLD, GREEN, WHITE], .3, 0, t / 8, .56, pat=pan)
    def crown(sd, S): q = sd * 16 % 1; o = (np.abs(q - .5) / .34) ** 2 + ((S - .5) / .36) ** 2 < 1; b = (S < .1) | (S > .9); return np.where(b, 1, np.where(o, 2, 0)), .2 * (o & (S < .4 + .2 * np.sin(q * 12)))
    e.lathe(cx, top + 26, [(86, 0), (92, 22)], [VIOLET, GOLD, TEAL], .26, 0, t / 8, .56, pat=crown); e.bulbs([(cx + 92 * np.sin(a), top + 4 + 24 * np.cos(a)) for a in np.linspace(-1.5, 1.5, 30)], t); e.bulbs([(cx + 86 * np.sin(a), top + 25 + 22 * np.cos(a)) for a in np.linspace(-1.5, 1.5, 28)], t + .5)
    e.lathe(cx, top + 4, [(92, 0), (60, 12), (34, 22), (12, 32)], [VIOLET, CREAM], .26, 16, t / 8, .56); onion(e, cx, top - 28, 9, [GOLD], 8, t / 8); chairs(1); return e
def teacups(t=0):  # Portugal: cups painted blue and white like the tiles at home, round a teapot that steams
    e = Fair(236, 150); cx = 118; cy = deck(e, cx, 145, 110, 42, 8, CREAM, [BLUE, WHITE], 40, 0, t, WHITE, tex='rays', lamps=29)
    def cup(x, y, i):
        ph = t * (1 if i % 2 else -1) + i * .2; e.lathe(x, y + 7, [(19, 0), (23, 2)], WHITE, .36, cap=WHITE); e.lathe(x, y, [(10, 0), (17, 7), (20, 17)], WHITE, .34, cap=DARK, capl=.2); rider(e, x - 7, y - 18, i * 2 + 120, 'up' if i % 2 else 'hold', t=t); rider(e, x + 7, y - 17, i * 2 + 121, 'hold', t=t); e.lathe(x, y - 6, [(3, 0), (3, 2)], GOLD, .3) if 0 else None
        def pat(sd, S): q = sd * 8 % 1; d = np.hypot((q - .5) * 1.5, S - .5); return np.where((S < .1) | (S > .88) | (d < .14) | ((d > .30) & (d < .44)) | (np.abs(q) < .06), 0, 1), .1 * (d < .14)
        W = e.win(x - 24, y - 34, x + 24, y + 8); sv = (e.c.copy(), e.a.copy()); e.lathe(x, y, [(10, 0), (17, 7), (20, 17)], [BLUE, WHITE], .34, 0, ph, .6, pat=pat); u = (W[1] - x) / 20.5; v = (W[2] - y + 17) / 7.; top = (u * u + v * v < 1); top |= (W[2] < y - 17); e.c[W[0]][top] = sv[0][W[0]][top]; e.a[W[0]][top] = sv[1][W[0]][top]
        e.tube([(x + 20 * s_ * 1., y - 12) for s_ in (.92,)] + [(x + 27, y - 10), (x + 25, y - 3), (x + 16, y - 2)], 1.7, BLUE, .6); e.line([(x + 20 * np.sin(a), y - 17 + 6.8 * np.cos(a)) for a in np.linspace(-1.55, 1.55, 40)], BLUE[3])
    P = [(np.sin(a), np.cos(a), i) for i in range(7) for a in [(i / 7 + t / 7) * TAU]]
    def pot():
        y = cy + 10; e.tube([(cx + 14, y - 18), (cx + 30, y - 20), (cx + 34, y - 36), (cx + 42, y - 42)], lambda u: 5.5 - 2.6 * u, WHITE, .58); e.tube([(cx - 16, y - 36), (cx - 33, y - 36), (cx - 32, y - 14), (cx - 16, y - 10)], 2.6, BLUE, .56)
        def pat(sd, S): q = sd * 7 % 1; d = np.hypot((q - .5) * 1.3, (S - .45) * 1.2); return np.where((S < .07) | (S > .9) | (np.abs(d - .30) < .06) | (d < .12) | (np.abs(q) < .05), 0, 1), 0 * S
        e.lathe(cx, y, [(15, 0), (23, 8), (25, 20), (20, 33), (13, 39)], [BLUE, WHITE], .3, 0, t / 7, .6, pat=pat); e.lathe(cx, y - 39, [(14, 0), (12, 4), (4, 9)], BLUE, .3); e.ball(cx, y - 51, 3.4, 3.4, GOLD, .6)
        for k in range(3): u = (t + k / 3) % 1; e.ball(cx + 45 + 4 * np.sin(u * 7 + k), y - 46 - 26 * u, 3.5 * (1 - u * .6), 3 * (1 - u * .6), ICE, .8, line=0, spec=0)
    for sx, cz, i in sorted(P, key=lambda q: q[1]):
        if cz < 0: cup(cx + 80 * sx, cy + 30 * cz, i)
    pot()
    for sx, cz, i in sorted(P, key=lambda q: q[1]):
        if cz >= 0: cup(cx + 80 * sx, cy + 30 * cz, i)
    return e
def matryoshka(t=0):  # Russia: nesting dolls that open and turn. The smallest one is the ticket seller's favourite and never gets a passenger
    e = Fair(236, 168); cx = 118; cy = deck(e, cx, 163, 110, 40, 8, PINE, [GOLD, RED], 36, 0, t, lamps=29)
    def doll(x, y, z, R, R2, i, full=1):
        ph = .10 * np.sin(t * TAU * 2 + i * 1.3)
        def body(sd, S): q = (sd + .5) % 1 - .5; fl = np.hypot(((sd * 9) % 1 - .5) * 1.2, S * 2.2 - .9); ap = (np.abs(q) < .17 - .05 * S); f2 = np.hypot(q * 5, (S - .5) * 1.3); return np.where(f2 < .12, 2, np.where((f2 < .34) & (np.sin(np.arctan2((S - .5) * 1.3, q * 5) * 5) > -.3), 3, np.where(ap, 1, np.where(fl < .24, 2, 0)))), 0 * S
        prof = [(11 * z, 0), (15 * z, 6 * z), (16 * z, 14 * z), (14.5 * z, 22 * z)]
        if full:
            e.lathe(x, y, prof, [R, CREAM, GOLD, R2], .3, 0, ph, .54, pat=body, cap=DARK, capl=.2); rider(e, x, y - 19 * z, i + 140, 'up', t=t); W = e.win(x - 17, y - 24 * z + 4, x + 17, y + 6)
            e.lathe(x, y, [(11 * z, 0), (15 * z, 6 * z), (15.6 * z, 17 * z)], [R, CREAM, GOLD, R2], .3, 0, ph, .54, pat=body); e.line([(x + 15.4 * z * np.sin(a), y - 17 * z + 4.6 * z * np.cos(a)) for a in np.linspace(-1.5, 1.5, 40)], GOLD[5])
            hx, hy = x, y - 44 * z; e.beam(x - 14 * z, y - 18 * z, x - 14 * z, hy + 8, 1.4, GOLD); e.beam(x + 14 * z, y - 18 * z, x + 14 * z, hy + 8, 1.4, GOLD)
        else: e.lathe(x, y, [(11 * z, 0), (15 * z, 6 * z), (16 * z, 14 * z), (13 * z, 26 * z), (11 * z, 30 * z)], [R, CREAM, GOLD, R2], .3, 0, ph, .54, pat=body); hx, hy = x, y - 30 * z
        def hd(sd, S): q = (sd + .5) % 1 - .5; f = np.hypot(q * 5.2, (S - .36) * 2.1) < .78; h = f & (S > .52 + .9 * np.abs(q)); return np.where(h, 2, np.where(f, 1, 0)), .0 * S
        e.lathe(hx, hy, [(11.5 * z, 0), (13 * z, 6 * z), (12 * z, 14 * z), (7.5 * z, 20 * z), (1, 23 * z)], [R, SKINS[0], HAIRS[1]], .3, 0, ph, .54, pat=hd)
        for s in (-1, 1):
            a = (ph * -TAU) + s * .36; 
            if np.cos(a) > .25: u, v = hx + 12.4 * z * np.sin(a), hy - 6.5 * z + 3 * np.cos(a); e.dots([(u, v), (u, v - 1)], '1c1424'); e.dots([(u + s, v + 2)], 'f08c7c')
        a = ph * -TAU
        if np.cos(a) > .3: e.dots([(hx + 12.4 * z * np.sin(a) + k, hy - 1 * z + 3 * np.cos(a)) for k in (-1, 0)], 'bc2c2c')
    P = [(np.sin(a), np.cos(a), i) for i in range(6) for a in [(i / 6 + t / 6) * TAU]]; C = [(RED, TEAL), (BLUE, RED), (GREEN, PINK), (VIOLET, ORANGE), (PINK, BLUE), (TEAL, RED)]
    for sx, cz, i in sorted(P + [(0, 0, 9)], key=lambda q: q[1]):
        if i == 9: doll(cx, cy + 6, 1.5, RED, TEAL, 0, 0)
        else: doll(cx + 78 * sx, cy + 6 + 26 * cz, 1., *C[i], i + 1)
    return e
def windmill(t=0):  # Netherlands: a windmill whose sails carry four baskets, in a field of tulips. The miller leans out and counts
    e = Fair(230, 262); cx, cy, f = 115, 104, 254; e.lathe(cx, f - 12, [(44, 0), (44, 8)], BRICK_, .25, tex=bricks(8, 4), cap=STONE)
    def wall(sd, S): w = (np.abs((sd * 7) % 1 - .5) < .17) & (np.abs((S * 3.0) % 1 - .55) < .17) & (np.floor(sd * 7) % 2 == 0); fr = (np.abs((sd * 7) % 1 - .5) < .24) & (np.abs((S * 3.0) % 1 - .55) < .23) & (np.floor(sd * 7) % 2 == 0); return np.where(w, 2, np.where(fr, 1, 0)), .0 * S
    e.lathe(cx, f - 20, [(38, 0), (22, 124)], [TEAL, CREAM, YEL], .25, 0, .07, .48, pat=wall, tex=lambda x, y: .1 - .26 * ((y % 5) < 1)); e.lathe(cx, f - 84, [(40, 0), (40, 4)], PINE, .25); [e.beam(cx + 39 * np.sin(a), f - 88 + 9 * np.cos(a), cx + 39 * np.sin(a), f - 97 + 9 * np.cos(a), 1.3, WHITE) for a in np.linspace(-1.5, 1.5, 11)]; e.line([(cx + 39 * np.sin(a), f - 97 + 9 * np.cos(a)) for a in np.linspace(-1.5, 1.5, 60)], WHITE[5]); rider(e, cx + 27, f - 84, 33, 'wave', t=t)
    e.lathe(cx, cy + 8, [(25, 0), (24, 8), (15, 22), (5, 29)], [OAK], .25, tex=thatch()); e.box(cx - 8, f - 48, cx + 8, f - 14, RED, .42, tex=planks(4)); e.box(cx - 10, f - 51, cx + 10, f - 48, CREAM, .7); e.dots([(cx + 5, f - 30)], GOLD[5])
    R = 92
    for i in range(4):
        a = (i / 4 + t / 4) * TAU; c, s = np.cos(a), np.sin(a); p = lambda u, v: (cx + u * c - v * s, cy + u * s + v * c); e.poly([p(20, 2), p(R - 2, 2), p(R - 2, 20), p(20, 16)], CREAM, .62, edge=0)
        for k in range(1, 6): u = 20 + k * 12; e.line([p(u, 2), p(u, 18)], PINE[2])
        e.line([p(20, 9), p(R - 2, 11)], PINE[2]); e.poly([p(R - 26, 2), p(R - 2, 2), p(R - 2, 20), p(R - 26, 18)], [RED, WHITE, BLUE, ORANGE][i], .58, edge=.08); e.beam(cx, cy, *p(R, 0), 4, OAK, .56, w1=3)
    e.ball(cx, cy, 8, 8, RED, .54); e.ball(cx, cy, 3.5, 3.5, GOLD, .64)
    for i in range(4): a = (i / 4 + t / 4) * TAU; x, y = cx + (R + 1) * np.cos(a), cy + (R + 1) * np.sin(a); [e.line([(x, y), (x + s * 9, y + 12)], STEEL[3]) for s in (-1, 1)]; rider(e, x, y + 17, i + 160, 'up' if i % 2 else 'wave', t=t); e.poly([(x - 11, y + 12), (x + 11, y + 12), (x + 8, y + 23), (x - 8, y + 23)], PINE, .6, tex=lambda u, v: -.2 * (((u + 2 * (v // 3)) % 4) < 1) - .1 * ((v % 3) < 1))
    for i in range(26):
        x = 8 + i * 8.6; y = f + 2 - (i * 5 % 4) - (3 if abs(x - cx) > 46 else -2)
        if abs(x - cx) < 12: continue
        C = [RED, YEL, PINK, VIOLET, ORANGE, WHITE][i % 6]; e.line([(x, y), (x, y - 6)], LEAF[3]); e.dots([(x - 1, y - 2), (x + 1, y - 3), (x - 2, y - 3)], LEAF[4]); e.rows(x - 2, y - 11, ['t.t.t', 'ttttT', 'tttTT', '.tTT.'], dict(t=C[4], T=C[2]), C.line)
    return e
BRICK_ = Ramp('3c1420 682028 94342c bc5034 dc7844 f2a868 fcd8a4', '260c18')
def geyser(t=0):  # Iceland: a tower in a hot spring. The water lifts the seats, and nobody knows when
    e = Fair(160, 288); cx, f = 80, 280; W = e.win(4, f - 46, 156, f); u, v = (W[1] - cx) / 74, (W[2] - f + 22) / 21; r = np.hypot(u, v) + .05 * np.sin(np.arctan2(v, u) * 9); e.lay(W[0], r < 1, .56 - .2 * u - .1 * v + .2 * (SOFT[:u.shape[0], :u.shape[1]] - .5), SAND); e.lay(W[0], r < .84, .40 + .2 * v, ORANGE, 0); e.lay(W[0], r < .76, .6 - .1 * v, YEL, 0); e.lay(W[0], r < .68, .5 - .2 * v + .16 * (np.sin(W[2] * 1.3 + np.sin(W[1] * .2 + t * TAU)) > .8), TEAL, 0); e.lay(W[0], r < .44, .4 - .2 * v, SKY, 0)
    h = [0, .06, .9, 1, .86, .62, .34, .12]; H = 150 * np.interp(t * 8, range(9), h + [0]); py = f - 46 - H
    for s in (-1, 1): e.beam(cx + s * 17, f - 18, cx + s * 17, 40, 4, STEEL, .42)
    wt = curve([(cx, f - 16), (cx + 1, py + 30), (cx, py + 10)], 20); hh = f - 16 - py
    W = e.win(cx - 30, py - 8, cx + 30, f - 10); yy = np.clip((W[2] - py) / max(hh, 1), 0, 1); w = 7 + 7 * np.abs(np.sin(yy * 9 + t * 20)) * .4 + 9 * (1 - yy) ** 3 + 2 * np.sin(W[2] * .6 + t * 40); m = (np.abs(W[1] - cx) < w) & (W[2] > py + 4); e.lay(W[0], m, .72 - .25 * np.abs(W[1] - cx) / w + .25 * np.sin(W[1] * 1.5 + np.sin(W[2] * .3 + t * 25)) * .6, WATER, WATER[2])
    g = np.random.default_rng(5)
    for k in range(26):
        q = (t * 2 + g.random()) % 1; a = g.uniform(-1, 1); x = cx + a * 42 * q ** .8; y = py + 8 - 26 * q * (1 - abs(a) * .4) + 70 * q * q; 
        if y < f - 6 and H > 12: e.ball(x, y, 2.2 - 1.2 * q, 2.4 - 1.2 * q, WATER, .8, spec=0)
    for s in (-1, 1): e.beam(cx + s * 17, py + 10, cx + s * 17, 40, 4, STEEL, .6, (RED, 16, 0)); e.ball(cx + s * 17, f - 18, 6, 4, STONE, .56)
    e.box(cx - 42, py - 6, cx + 42, py, RED, .5); [rider(e, cx - 30 + i * 20, py + 5, i + 180, 'up', t=t) for i in range(4)]; e.box(cx - 43, py + 3, cx + 43, py + 9, RED, .6); e.line([(cx - 42, py + 6), (cx + 42, py + 6)], GOLD[5]); [e.beam(cx - 34 + i * 20 + d, py + 10, cx - 34 + i * 20 + d, py + 17, 2.4, [BLUE, BROWN, VIOLET, TEAL][i], .5) for i in range(4) for d in (0, 7)]
    e.lathe(cx, 40, [(24, 0), (26, 4)], STEEL, .3); e.poly([(cx - 27, 34), (cx, 8), (cx + 27, 34)], RED, .58, tex=tiles(6, 5)); e.poly([(cx - 13, 34), (cx - 13, 26), (cx, 15), (cx + 13, 26), (cx + 13, 34)], WHITE, .66, tex=planks(5, .14)); e.box(cx - 4, 24, cx + 4, 33, SKY, .6, line=RED[2]); e.line([(cx, 24), (cx, 33)], RED[2])
    for a in (-2.7, -2.2, -.9, -.4, .3, .8, 1.3, 1.9, 2.5): x, y = cx + 73 * np.cos(a), f - 21 + 20 * np.sin(a); e.ball(x, y, 6 + (a * 7 % 3), 5, STONE, .5, tex=rough(.5), spec=0)
    return e
def icehill(t=0):  # Russia again, three hundred years ago: a hill of wood and ice in the middle of town. All roller coasters come from it
    e = Fair(290, 182); f = 174; top = 62
    P = curve([(58, top), (84, top + 4), (120, 110), (160, 158), (210, f - 10), (272, f - 9)], 80)
    for x in range(30, 176, 16):
        i = np.argmin(abs(P[:, 0] - x)); y = P[i, 1] if x > 58 else top; e.beam(x, y, x, f - 2, 3.4, PINE, .5)
        if x < 160: y2 = P[np.argmin(abs(P[:, 0] - x - 16)), 1] if x + 16 > 58 else top; e.beam(x, f - 4, x + 16, y2 + 3, 2, PINE, .42); e.beam(x, (y + f) / 2, x + 16, (y2 + f) / 2, 2, PINE, .46) if y < 120 else None
    W = e.win(50, top - 10, 282, f + 6); yy = np.interp(W[1], P[:, 0], P[:, 1]); d = W[2] - yy; m = (W[1] > 56) & (W[1] < 278) & (d > -9) & (d < 6); e.lay(W[0], m, .74 - .03 * d + .14 * np.sin(W[1] * .5 - d * .9) * (d < 1) - .3 * (d > 1), ICE); z = m & (d < -7); e.lay(W[0], z, .9 + 0 * d, WHITE, 0); [e.line([(x, np.interp(x, P[:, 0], P[:, 1]) + 6), (x, np.interp(x, P[:, 0], P[:, 1]) + 9 + (x * 7 % 6))], ICE[4]) for x in range(60, 270, 5)]
    for j, sd in ((0, 200), (.45, 204)):
        u = ((t + j) % 1) ** 1.5; k = int(u * 78); x, y = P[k]; a = np.arctan2(*(P[min(k + 2, 80)] - P[k])[::-1]); c, s = np.cos(a), np.sin(a); q = lambda a_, b: (x + a_ * c - b * s, y - 4 + a_ * s + b * c); rider(e, *q(-4, -4), sd, 'up', t=t); rider(e, *q(8, -4), sd + 1, 'hold', t=t); e.poly([q(-14, -5), q(15, -5), q(18, 0), q(-14, 0)], [RED, BLUE][int(j > 0)], .56); e.tube([q(-16, 3), q(12, 3), q(20, -3), q(18, -8)], 1.2, GOLD, .6)
        [e.ball(*q(-18 - k * 5, -1 - k * 2), 3 - k * .6, 2.4 - k * .5, WHITE, .8, line=0, spec=0) for k in range(4)]
    e.box(20, top - 2, 70, top + 5, PINE, .62, tex=planks(6)); rail(e, [(22, top - 2), (36, top - 2), (50, top - 2)], 8, WHITE); rider(e, 33, top - 3, 206, 'wave', t=t)
    [e.beam(x, top - 2, x, top - 30, 3, CREAM, .56, (RED, 7, 0)) for x in (22, 66)]; e.poly([(14, top - 29), (26, top - 42), (62, top - 42), (74, top - 29)], GREEN, .54, tex=tiles(6, 4)); onion(e, 44, top - 41, 8, [BLUE, GOLD], 8); e.box(15, top - 30, 73, top - 27, GOLD, .64)
    for k in range(9): y = f - 6 - k * 12; e.box(4 + k * 2, y, 22 + k * 1, y + 3, PINE, .64)
    e.line([(4, f), (20, top)], PINE.line, 2); W = e.win(2, f - 8, 286, f + 6); m = W[2] > f - 2 - 3 * np.sin(W[1] * .06) * np.sin(W[1] * .17) - 2; m &= (W[1] > 3) & (W[1] < 286) & (W[2] < f + 5 + np.sin(W[1] * .3)); e.lay(W[0], m, .86 - .05 * (W[2] - f + 3), WHITE, WHITE[1]); return e
