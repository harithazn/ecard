# The old favourites of the fair, each from the country where it grew up
from fair import *
def horse(e, x, y, R, mane, sad, up=0, flip=False):  # a galloping horse of painted wood, 30 dots long
    o = Fair(44, 40); q = o.tube
    for a in ([(13, 24), (8, 28), (4, 31)], [(28, 23), (34, 26), (34, 31)]): q(a, lambda t: 2.4 - 1.1 * t, R, .34)
    q([(8, 17), (3, 19), (2, 26)], lambda t: 1.2 + 1.8 * np.sin(t * 2.6), mane, .5); q([(10, 20), (19, 21), (29, 19)], lambda t: 5.6 - 1.4 * np.sin(t * PI), R, .56)
    for a in ([(12, 24), (12, 29), (7, 34)], [(28, 22), (36, 22), (38, 28)]): q(a, lambda t: 2.7 - 1.2 * t, R, .56)
    o.dots([(6, 35), (7, 35), (38, 29), (39, 29), (4, 32), (34, 32)], GOLD[4]); q([(28, 18), (33, 11), (35, 7)], lambda t: 4.6 - 1.6 * t, R, .56); q([(34, 7), (39, 10), (41, 12)], lambda t: 3.2 - 1. * t, R, .56); o.poly([(33, 5), (34, 1), (36, 5)], R, .6)
    q([(33, 4), (29, 9), (25, 15)], lambda t: 1.6 + 1.2 * np.sin(t * PI), mane, .56); o.dots([(37, 8)], '1c1424'); o.line([(40, 12), (34, 11), (30, 15)], GOLD[3]); o.poly([(15, 15), (24, 15), (25, 22), (14, 22)], sad, .56); o.line([(15, 22), (24, 22)], GOLD[5]); o.dots([(30, 17), (31, 19), (30, 21)], GOLD[5])
    e.put(o, x, y - up, flip, (20, 36))
def carousel(t=0):  # England: the gallopers. Three horses abreast that rise and fall, a striped crown, mirrors in the middle and an organ that never stops
    e = Fair(230, 236); cx = 115; cy = deck(e, cx, 230, 100, 30, 9, PINE, [RED, CREAM], 28, t / 7, t, lamps=27)
    steps(e, cx, 233, 26, 3)
    pal = [(WHITE, GOLD, RED), (BROWN, CREAM, TEAL), (ROSE, WHITE, VIOLET), (CREAM, BROWN, BLUE), (DARK, RED, GOLD), (SKY, WHITE, PINK), (PINE, OAK, GREEN)]
    def ring_(front):
        n = 14; L = []
        for i in range(n): a = (i / n + t / 7) * TAU; L.append((np.sin(a) * 1., np.cos(a), i))
        for sx, cz, i in sorted(L, key=lambda q: q[1]):
            if (cz > -.12) != front: continue
            for rr, pr in ((.80, 0),): x = cx + 100 * rr * sx; y = cy + 30 * rr * cz; up = 5 + 4 * np.sin(t * TAU * 1 + i * 1.8); e.beam(x, y - 2, x, 88 + 14 * cz, 1.8, GOLD, .62, (CREAM, 6, 0)); horse(e, x, y + 1, *pal[i % 7][:3], up); rider(e, x + 1, y - 16 - up, i * 3 + 5, 'hold' if i % 3 else 'up', t=t)
    ring_(False)
    def mid(sd, S): k = np.floor(sd * 12).astype(int); q = sd * 12 % 1; fr = (q < .14) | (q > .86) | (S < .1) | (S > .9); mir = (np.abs(q - .5) < .28) & (S > .2) & (S < .8); return np.where(fr, 1, np.where(mir, 2, 0)), .14 * mir * (((q * 3 + S * 9) % 1.4) < .4) + 0.
    e.lathe(cx, cy + 4, [(30, 0), (30, 82)], [VIOLET, GOLD, SKY], .3, 0, t / 7, .52, pat=mid)
    ring_(True)
    # crown: rounding boards with lamps, then the tent
    def board(sd, S): q = sd * 20 % 1; return np.where(np.abs(q - .5) + np.abs(S - .5) * .9 < .34, 1, np.where((S < .14) | (S > .86), 1, 0)), 0. * S
    e.lathe(cx, 96, [(104, 0), (106, 15)], [RED, GOLD], .29, 0, t / 7, .56, pat=board); e.bulbs([(cx + 105 * np.sin(a), 96 - 15 + 31 * np.cos(a)) for a in np.linspace(-1.5, 1.5, 34)], t)
    e.lathe(cx, 81, [(107, 0), (82, 17), (48, 35), (18, 54), (7, 64)], [RED, CREAM], .28, 24, t / 7, .54); e.lathe(cx, 20, [(9, 0), (10, 5), (5, 8), (2, 12)], GOLD, .3, 8); e.flag(cx, 11, 16, 8, BLUE, t, 10, CREAM); return e
def wheel_frame(e, cx, cy, r, n, t, R, R2, hub, w=3):
    A = [(i / n + t / n) * TAU for i in range(n)]
    for a in A: e.beam(cx, cy, cx + r * np.cos(a), cy + r * np.sin(a), 1.6, R, .5)
    for rr, ww in ((r, w), (r * .84, 2), (r * .42, 2)):
        P = [(cx + rr * np.cos(a), cy + rr * np.sin(a)) for a in np.linspace(0, TAU, 73)]; e.tube(P, ww / 2 + .2, R if rr == r else R2, .56, smooth=0)
    for i, a in enumerate(A): b = a + PI / n; e.line([(cx + r * np.cos(a), cy + r * np.sin(a)), (cx + r * .84 * np.cos(b), cy + r * .84 * np.sin(b)), (cx + r * np.cos(a + TAU / n), cy + r * np.sin(a + TAU / n))], R2[4])
    return A
def ferris(t=0):  # United States: the big wheel of the world's fair. Cabins like little carriages, each in its own colour, and one where somebody always looks down
    e = Fair(262, 290); cx, cy, r = 131, 130, 104; n = 12
    for d in (1,): [e.beam(cx + s * 8, cy, cx + s * 62, 276, 5, STEEL, .36) for s in (-1, 1)]
    A = wheel_frame(e, cx, cy, r, n, t, WHITE, RED, GOLD)
    for k in range(3): e.bulbs([(cx + r * (.28 + .2 * k) * np.cos(a), cy + r * (.28 + .2 * k) * np.sin(a)) for a in A], t + k / 3, ('fff29c',), '8c5834', 3)
    e.bulbs([(cx + (r + .5) * np.cos(a), cy + (r + .5) * np.sin(a)) for a in np.linspace(0, TAU, 60, False) + t * TAU / n], t, big=0)
    star = [(cx + (22 if i % 2 == 0 else 10) * np.cos(i * PI / 8 + t * TAU / n), cy + (22 if i % 2 == 0 else 10) * np.sin(i * PI / 8 + t * TAU / n)) for i in range(16)]; e.poly(star, RED, .56); e.ball(cx, cy, 8, 8, GOLD, .6)
    cols = [RED, YEL, TEAL, VIOLET, ORANGE, SKY]
    for i, a in sorted(enumerate(A), key=lambda q: np.sin(q[1])):
        x, y = cx + r * np.cos(a), cy + r * np.sin(a); R = cols[i % 6]; x += .8 * np.sin(t * TAU + i); e.beam(x, y, x, y + 7, 1.4, STEEL); [e.beam(x + s * 11, y + 9, x + s * 11, y + 24, 1.2, GOLD) for s in (-1, 1)]
        if i % 4 != 2: rider(e, x - 4, y + 29, i * 2 + 40, 'hold'); rider(e, x + 5, y + 30, i * 2 + 41, 'wave' if i % 3 == 0 else 'hold', t=t)
        e.poly([(x - 13, y + 24), (x + 13, y + 24), (x + 10, y + 36), (x - 10, y + 36)], R, .58); e.line([(x - 10, y + 29), (x + 10, y + 29)], GOLD[5]); e.poly([(x - 14, y + 11), (x - 8, y + 5), (x + 8, y + 5), (x + 14, y + 11)], R, .62); e.line([(x - 13, y + 11), (x + 13, y + 11)], CREAM[5])
    for s in (-1, 1): e.beam(cx + s * 3, cy + 2, cx + s * 72, 280, 7, WHITE, .6, (RED, 26, 0)); e.beam(cx + s * 26, 190, cx - s * 0, 190, 3, WHITE, .5)
    e.beam(cx - 46, 234, cx + 46, 234, 4, WHITE, .56); e.ball(cx, cy, 7, 7, GOLD, .62)
    e.box(22, 274, 240, 284, PINE, .6, tex=planks(7)); e.box(22, 283, 240, 288, RED, .5); steps(e, cx, 288, 34, 3); rail(e, [(28, 275), (50, 275), (72, 275), (94, 275)]); rail(e, [(168, 275), (190, 275), (212, 275)]); booth(e, 226, 275, TEAL, RED); return e
