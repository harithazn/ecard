# Asia: kites, dragons, bamboo, lanterns and machines that are pushed by hand
from fair import *
from classics import wheel_frame, horse
from europe import onion, BRICK_
def dragoncoaster(t=0):  # China: a dragon that is the train. Its head looks for the pearl, the last seat is the wildest
    e = Fair(330, 196); f = 190; base(e, 6, 324, f, 5, STONE, RED, bricks(12, 6), 8); C = loop([(40, 168), (34, 120), (66, 74), (104, 88), (140, 140), (180, 150), (214, 96), (248, 50), (290, 76), (300, 134), (262, 170), (170, 172), (100, 173)], 220); C = np.vstack([C, C[:1]])
    for k in range(4): x = [70, 128, 196, 262][k]; e.poly([(x - 30, f - 12), (x - 10, f - 34 - k * 4), (x + 2, f - 44 - k * 3), (x + 16, f - 28), (x + 32, f - 12)], [TEAL, GREEN, TEAL, GREEN][k], .46, tex=rough(.3)); e.poly([(x - 6, f - 36 - k * 3), (x + 2, f - 44 - k * 3), (x + 9, f - 35 - k * 3)], WHITE, .76, line=0)
    track(e, C, f - 10, RED, GOLD, STONE, 27, skip=((60, 255),) if 0 else ())
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; L = d[-1]; g = lambda s: (np.interp(s % L, d, C[:, 0]), np.interp(s % L, d, C[:, 1])); hs = t * L; n = 7; gap = 17
    B = [g(hs - k * 3) for k in range(int(n * gap / 3) + 8)]; B = [(x, y - 5) for x, y in B]
    for i in range(n)[::-1]: x, y = g(hs - 20 - i * gap); rider(e, x, y - 8, i + 300, 'up' if i % 3 else 'hold', t=t)
    e.tube(B[::-1], lambda u: 1.5 + 5.6 * np.clip(u * 2.2, 0, 1) ** .7, GREEN, .54, smooth=0, tex=scales(6, 5), stripe=(ORANGE, 17, 0)); 
    for k in range(3, len(B) - 2, 4): (x, y), (x2, y2) = B[k], B[k + 1]; a = np.arctan2(y2 - y, x2 - x); nx, ny = -np.sin(a), np.cos(a); s = 1 if ny < 0 else -1; s = -s if 0 else s; e.poly([(x + s * nx * 6, y + s * ny * 6), (x2 + s * nx * 6, y2 + s * ny * 6), (x + s * nx * 11, y + s * ny * 11)], ORANGE, .6, line=0) if 0 else None
    for j in (14, 30): (x, y) = B[j]; e.tube([(x, y + 4), (x + 5, y + 10), (x + 1, y + 13)], lambda u: 2.6 - u, GREEN, .44); e.dots([(x - 1, y + 14), (x + 1, y + 15), (x + 3, y + 14)], GOLD[5])
    (x, y), (x2, y2) = B[0], B[3]; a = np.arctan2(y - y2, x - x2); s = 1 if np.cos(a) >= 0 else -1; q = lambda u, v: (x + u * np.cos(a) - v * s * np.sin(a) * 1, y + u * np.sin(a) + v * s * np.cos(a) * 1) if s > 0 else (x + u * np.cos(a) + v * np.sin(a) * -1 * -1, y + u * np.sin(a) - v * np.cos(a))
    [e.tube([q(-3, -5), q(-10 - k * 3, -9 + k * 5), q(-17 - k * 2, -7 + k * 6)], lambda u: 3 - 2.2 * u, ORANGE, .6) for k in range(3)]; e.tube([q(0, 4), q(9, 7), q(15, 6)], lambda u: 3.4 - u, RED, .4); e.tube([q(-4, 0), q(5, -2), q(16, -1)], lambda u: 8 - 3.2 * u, GREEN, .58); e.ball(*q(17, -3), 3.4, 3, GREEN, .64); e.dots([q(18, -4)], GREEN[0]); [e.tube([q(-1, -7), q(-6, -14 - k * 2), q(-12 - k * 3, -15 - k)], lambda u: 2 - 1. * u, GOLD, .64) for k in (0, 1)]; e.ball(*q(6, -7), 3.2, 3.2, WHITE, .8); e.dots([q(7, -7), q(7, -6)], '1c1424'); [e.poly([q(8 + k * 3, 3), q(10 + k * 3, 3), q(9 + k * 3, 6)], WHITE, .8, line=0) for k in range(3)]; w = np.sin(t * TAU * 2); e.tube([q(16, 0), q(22, 4 + w * 2), q(28, -2 - w * 2)], .9, GOLD, .7)
    px_, py = g(hs + 44); e.ball(px_, py - 16, 5.5, 5.5, PINK, .66); [e.tube([(px_ + 5 * k, py - 20), (px_ + 8 * k, py - 26 - w)], lambda u: 1.6 - u, ORANGE, .6) for k in (-1, 1)]; return e
def koinobori(t=0):  # Japan: carp of cloth that swim in the wind round a tall pole. Big black father, red mother, the children after them
    e = Fair(286, 236); cx, f = 143, 229; cy = deck(e, cx, f, 66, 20, 7, PINE, [RED, WHITE], 20, 0, t, lamps=17)
    for i in range(9): a = i / 9 * TAU; e.ball(cx + 50 * np.sin(a), cy + 15 * np.cos(a), 5, 4, STONE, .5, tex=rough(.4), spec=0) if np.cos(a) > -2 else None
    n = 8; S = sorted([(np.cos(a), np.sin(a), i) for i in range(n) for a in [(i / n + t / n) * TAU]])
    def carp(x, y, R, R2, i, d, z, back):
        w = [2.2 * np.sin(k * 1.1 - t * TAU * 2 + i) * k / 6 for k in range(7)]; P = [(x + d * (22 - k * 9) * z, y + w[k]) for k in range(7)]; e.poly([(P[5][0], P[5][1] - 2), (P[6][0] - d * 8, P[6][1] - 11), (P[6][0] - d * 2, P[6][1]), (P[6][0] - d * 8, P[6][1] + 11), (P[5][0], P[5][1] + 2)], R2, .54)
        rider(e, x + d * 2, y - 6, i + 320, 'up', t=t, back=back); e.tube(P, lambda u: 10.5 - 5.5 * u ** 1.3, R, .54, tex=scales(8, 6), belly=(WHITE, -d)); e.poly([(x - d * 2, y + 7), (x - d * 12, y + 15), (x - d * 9, y + 6)], R2, .5)
        X = x + d * 20 * z; e.ball(X, y, 7, 10, WHITE, .62, spec=0); e.ball(X + d * 3, y + 1, 4, 7.4, R2, .2, spec=0); e.ball(X - d * 2, y - 5, 3.6, 3.6, WHITE, .9, spec=0); e.ball(X - d * 2 + .5, y - 5, 1.6, 1.6, DARK, .1, line=0, spec=0); e.dots([(X - d * 2, y - 6)], 'ffffff')
    C = [(DARK, STEEL), (RED, ORANGE), (BLUE, SKY), (GREEN, LIME), (PINK, ROSE), (ORANGE, YEL), (VIOLET, PINK), (TEAL, SKY)]
    def arms(front):
        for cz, sx, i in S:
            if (cz > 0) != front: continue
            y = 112 + 30 * cz + 8 * np.sin(t * TAU + i * 1.6); x = cx + 104 * sx; e.beam(cx, 62, x, y - 16, 3, WHITE, .52, (RED, 14, 0)); e.beam(x, y - 16, x, y - 4, 1.6, STEEL); d = 1 if cz > 0 else -1; carp(x, y, *C[i], i, d, 1., cz < -.3)
    arms(0); e.beam(cx, cy + 4, cx, 30, 9, WHITE, .58, (RED, 30, 0)); e.lathe(cx, 70, [(8, 0), (18, 6), (18, 12), (8, 18)], GOLD, .3, 8, t); arms(1)
    e.ball(cx, 26, 6, 6, GOLD, .64); [e.tube([(cx, 26), (cx + 9 * np.cos(a), 26 + 9 * np.sin(a))], 1.6, [RED, GOLD][k % 2], .6) for k in range(8) for a in [k / 8 * TAU + t * TAU]]; e.ball(cx, 26, 3, 3, GOLD, .8)
    for k, (R, y) in enumerate(((RED, 34), (BLUE, 39), (GREEN, 44), (YEL, 49))): e.tube([(cx + 3, y)] + [(cx + 3 + j * 8, y + 2.4 * np.sin(j * 1.2 - t * TAU * 2 + k)) for j in range(1, 6)], 1.3, R, .6)
    return e
def wau(t=0):  # Malaysia: moon kites with a humming bow. They circle, rise and bow to each other
    e = Fair(290, 226); cx, f = 145, 219; cy = deck(e, cx, f, 60, 18, 8, PINE, [TEAL, GOLD], 18, 0, t, lamps=15)
    n = 6; S = sorted([(np.cos(a), np.sin(a), i) for i in range(n) for a in [(i / n + t / n) * TAU]])
    def kite(x, y, i, back):
        R, R2 = [(RED, GOLD), (VIOLET, PINK), (TEAL, YEL), (BLUE, ORANGE), (ORANGE, RED), (GREEN, LIME)][i]; w = 2 * np.sin(t * TAU + i)
        e.tube([(x - 15, y - 26 - w), (x, y - 33), (x + 15, y - 26 + w)], 1.2, PINE, .6); e.poly([(x - 2, y - 30), (x + 2, y - 30), (x + 1, y - 18), (x - 1, y - 18)], PINE, .5); e.poly([(x, y - 27), (x + 5, y - 20), (x, y - 14), (x - 5, y - 20)], R2, .6)
        W = [(x + 31 * np.sin(u) , y - 7 - 9 * np.cos(u * .5) * (1 - abs(u / 1.57) ** 3) + 0 * u - w * np.sin(u)) for u in np.linspace(-1.57, 1.57, 21)]; lo = [(x + 31 * np.sin(u), y - 7 + 8 * np.cos(u) - w * np.sin(u)) for u in np.linspace(1.57, -1.57, 21)]; e.poly(W + lo, R, .58, gy=-.25)
        for s in (-1, 1): [e.ball(x + s * u, y - 8 - w * s * u / 31, r, r * .8, c, .62, line=0, spec=0) for u, r, c in ((12, 3.4, R2), (19, 2.6, CREAM), (25, 1.8, R2))]; [e.dots([(x + s * u, y - 12 - w * s * u / 31), (x + s * u, y - 4 - w * s * u / 31)], R[5]) for u in (15, 22)]
        cr = [(x + 14 * np.sin(u), y + 14 + 9 * np.cos(u)) for u in np.linspace(-2.1, 2.1, 21)]; cu = [(x + 12 * np.sin(u), y + 9 + 8 * np.cos(u)) for u in np.linspace(1.9, -1.9, 17)]; e.poly(cr + cu, R, .54); [e.tube([(x + s * 12, y + 11), (x + s * 14 + w, y + 20), (x + s * 13 - w, y + 30)], lambda u: 1.6 - .8 * u, R2, .6) for s in (-1, 1)]
        e.beam(x, y + 2, x, y + 22, 2, PINE, .5); rider(e, x, y - 2, i + 340, 'up', t=t, back=back); e.poly([(x - 7, y - 3), (x + 7, y - 3), (x + 5, y + 5), (x - 5, y + 5)], PINE, .62); [e.dots([(x - 3 + k * 5, y + 6 + j) for j in range(6)] + [(x - 2 + k * 5, y + 6 + j) for j in range(6)], BLUE[3 if k else 4]) for k in (0, 1)]
    def half(front):
        for cz, sx, i in S:
            if (cz > 0) != front: continue
            x, y = cx + 106 * sx, 92 + 34 * cz + 10 * np.sin(t * TAU + i * 2.1); e.beam(cx, 70, x, y - 8, 3, GOLD, .52); kite(x, y, i, cz < -.4)
    half(0); e.lathe(cx, cy + 3, [(20, 0), (16, 8), (9, 20), (7, 60), (9, 92), (15, 104), (15, 112)], [TEAL, GOLD], .3, 8, t / 6, .52, tex=lambda x, y: .1 * ((y % 9) < 2)); half(1)
    e.lathe(cx, 72, [(17, 0), (20, 6), (10, 20), (4, 34)], [RED, GOLD], .28, 10, t / 6); W = e.win(cx - 10, 14, cx + 12, 40); m = (np.hypot(W[1] - cx, W[2] - 26) < 9) & (np.hypot(W[1] - cx - 3.4, W[2] - 24) > 7.6); e.lay(W[0], m, .7 - .02 * (W[2] - 20), GOLD); return e
def gasing(t=0):  # Malaysia: spinning tops as big as a cow. One sits on the rim, the rope is thrown by nobody and hums all the same
    e = Fair(220, 150); cx, f = 110, 145; cy = deck(e, cx, f, 104, 38, 7, CREAM, [OAK, GOLD], 30, 0, t, GOLD, 'rays', 27)
    for i, (dx, dy) in sorted(enumerate([(-62, 2), (0, -20), (62, 2), (0, 22)]), key=lambda q: q[1][1]):
        a = t * TAU * (1 if i % 2 else -1) + i; x, y = cx + dx + 6 * np.cos(a), cy + dy + 3 * np.sin(a); ln = .10 * np.sin(a); R, R2, R3 = [(RED, GOLD, CREAM), (TEAL, YEL, WHITE), (VIOLET, PINK, GOLD), (BLUE, ORANGE, CREAM)][i]
        W = e.win(x - 22, y - 4, x + 22, y + 10); m = ((W[1] - x) / 16) ** 2 + ((W[2] - y - 2) / 5) ** 2 < 1; e.c[W[0]][m & e.a[W[0]]] = (e.c[W[0]][m & e.a[W[0]]] * .74).astype(int)
        e.lathe(x, y + 2, [(1.5, 0), (3, 5), (14, 13), (24, 19), (26, 24), (23, 28)], [R, R2], .34, 12, t * (2 if i % 2 else -2), .52, lean=ln, tex=lambda u, v: .14 * ((v % 11) < 2), cap=R3)
        x2 = x + 28 * ln; [rider(e, x2 + s * 12, y - 24 - s * 12 * ln, i * 2 + s + 360, 'up' if s > 0 else 'hold', t=t) for s in (-1, 1)]; e.lathe(x2, y - 23, [(25, 0), (25, 4)], [R2, R], .34, 16, t * 2, .6, lean=ln, line=1) if 0 else None; e.line([(x2 + 24 * np.sin(u), y - 26 + 8.2 * np.cos(u) - 24 * np.sin(u) * -ln * 0) for u in np.linspace(-1.5, 1.5, 60)], R3[5]); e.beam(x2, y - 24, x2 + 3 * ln, y - 44, 3, GOLD, .6); e.ball(x2 + 3 * ln, y - 46, 3.5, 3.5, R, .6)
    return e
def handwheel(t=0):  # Myanmar: a wheel without an engine. Three young men climb up inside it and their weight makes it go
    e = Fair(206, 236); cx, cy, r, f = 103, 100, 76, 230; n = 8; [e.beam(cx + s * 6, cy, cx + s * 52, f - 8, 4, PINE, .36) for s in (-1, 1)]
    A = [(i / n + t / n) * TAU for i in range(n)]
    for rr in (r, r * .62): e.poly_ = 0; P = [(cx + rr * np.cos(a), cy + rr * np.sin(a)) for a in A]; [e.beam(*P[i], *P[(i + 1) % n], 3, TEAL if rr == r else YEL, .58) for i in range(n)]
    for i, a in enumerate(A): e.beam(cx, cy, cx + r * np.cos(a), cy + r * np.sin(a), 3, [RED, TEAL][i % 2], .56); b = a + TAU / n; e.beam(cx + r * .62 * np.cos(a), cy + r * .62 * np.sin(a), cx + r * np.cos(b), cy + r * np.sin(b), 1.6, PINE, .5)
    for i, a in enumerate(A): e.dots([(cx + k * np.cos(a), cy + k * np.sin(a)) for k in (26, 40, 62)], 'fff29c')
    for k, (rr, sd) in enumerate(((.62, 3), (.80, 7), (.44, 11))):
        aa = -.75 + k * .42 - (t * TAU / n) % (TAU / n) * 0 ; x, y = cx + r * rr * np.cos(aa), cy + r * rr * np.sin(aa) + 4; st = np.sin(t * TAU * 2 + k); [e.beam(x + s * 2, y, x + s * 4 + st * s, y + 11, 2.6, [BLUE, GREEN, RED][k], .5) for s in (-1, 1)]; rider(e, x, y + 2, sd, 'up', p=dict(person_of(sd), style='short', beard=False), t=t, back=True)
    for i, a in sorted(enumerate(A), key=lambda q: np.sin(q[1])):
        x, y = cx + r * np.cos(a), cy + r * np.sin(a); R = [RED, YEL, BLUE, PINK][i % 4]; [e.line([(x, y), (x + s * 11, y + 20)], '5c4048') for s in (-1, 1)]; rider(e, x, y + 21, i + 380, 'hold' if i % 3 else 'wave', t=t); e.poly([(x - 12, y + 17), (x + 12, y + 17), (x + 10, y + 28), (x - 10, y + 28)], R, .6, tex=planks(4, .2)); e.line([(x - 10, y + 22), (x + 9, y + 22)], CREAM[5])
    for s in (-1, 1): e.beam(cx, cy, cx + s * 62, f - 4, 5, PINE, .62, tex=grain(.3)); e.beam(cx + s * 50, f - 30, cx + s * 20, cy + 50, 2.4, PINE, .5)
    e.beam(cx - 42, 184, cx + 42, 184, 3.4, PINE, .58); e.ball(cx, cy, 6, 6, GOLD, .6); base(e, 14, 192, f, 5, PINE, TEAL); e.bunt(30, 196, 82, 198, 7, [RED, YEL, TEAL]); e.bunt(124, 198, 176, 196, 7, [YEL, PINK, BLUE]); return e
def bamboo_swing(t=0):  # Nepal: four bamboos, ropes of grass, one plank. At the festival everybody must leave the ground once
    e = Fair(170, 210); cx, f = 85, 202; W = e.win(8, f - 14, 162, f + 4); m = ((W[1] - cx) / 74) ** 2 + ((W[2] - f + 4) / 9) ** 2 < 1 + .1 * np.sin(W[1] * .5); e.lay(W[0], m, .6 - .1 * (W[1] - cx) / 70 + .3 * (SOFT[:m.shape[0], :m.shape[1]] - .5), SAND)
    bam = lambda x0, y0, x1, y1, l, w=5: (e.beam(x0, y0, x1, y1, w, LIME, l, w1=w - 2), [e.beam(x0 + (x1 - x0) * k / 9, y0 + (y1 - y0) * k / 9, x0 + (x1 - x0) * (k / 9 + .006), y0 + (y1 - y0) * (k / 9 + .006), w + 1 - 2 * k / 9, LIME, .24, line=0) for k in range(1, 9)])
    top = (cx, 34); bam(cx - 48, f - 12, cx + 10, 14, .42); bam(cx + 48, f - 12, cx - 10, 14, .38); A = .78 * np.sin(t * TAU); L = 138; x, y = top[0] + L * np.sin(A), top[1] + L * np.cos(A); px_, py = np.cos(A), -np.sin(A)
    for s in (-1, 1): e.line([(top[0] + s * 4, top[1] + 4), (x + s * 11 * px_, y + s * 11 * py)], PINE.line, 2); e.line([(top[0] + s * 4, top[1] + 4), (x + s * 11 * px_, y + s * 11 * py)], PINE[4])
    e.beam(x - 13 * px_, y - 13 * py, x + 13 * px_, y + 13 * py, 4, OAK, .6); [e.beam(x + s * 3, y - 1, x + s * 3 + 5 * np.cos(t * TAU), y - 11, 3, BLUE, .5) for s in (-1, 1)]; rider(e, x, y - 10, 402, 'up', p=dict(person_of(402), style='tails', shirt=RED), t=t)
    bam(cx - 66, f, cx + 14, 8, .6, 6); bam(cx + 66, f, cx - 14, 8, .54, 6); [e.tube([(cx - 11, 26 + k * 4), (cx, 29 + k * 4), (cx + 11, 26 + k * 4)], 1.6, SAND, .56) for k in range(4)]
    for s, r_ in ((-1, 0), (1, 1)): [e.tube([(cx + s * 13, 9), (cx + s * (20 + k * 4), 4 + k * 3), (cx + s * (26 + k * 4), 10 + k * 5)], lambda u: 2.4 * (1 - u) + .4, LEAF, .6) for k in range(3)]
    for k in range(13): u = (k + .5) / 13; C = [ORANGE, YEL][k % 2]; e.ball(cx - 30 + 60 * u, 62 + 30 * 4 * u * (1 - u) * .5 - 8, 3, 3, C, .6, spec=0) if 0 else e.ball(cx - 48 + 20 * 0 + 96 * u, 104 + 18 * np.sin(u * PI), 2.6, 2.6, C, .6, spec=0)
    for i, x in enumerate((20, 148)): rider(e, x, f - 9, 410 + i, 'wave', t=t); [e.beam(x + s * 2.5, f - 9, x + s * 2.5, f, 3, [VIOLET, TEAL][i], .5) for s in (-1, 1)]
    return e
def rocket(t=0):  # Thailand and Laos: bamboo rockets that ask the sky for rain. They climb their tower, hiss, and come down again with a smile
    e = Fair(224, 250); cx, f = 112, 243; cy = deck(e, cx, f, 92, 28, 8, PINE, [YEL, RED], 26, 0, t, lamps=23); n = 6; S = sorted([(np.cos(a), np.sin(a), i) for i in range(n) for a in [(i / n + t / n) * TAU]])
    def rk(x, y, i, back):
        R, R2 = [(RED, GOLD), (PINK, YEL), (TEAL, GOLD), (VIOLET, PINK), (ORANGE, RED), (BLUE, YEL)][i]; [e.ball(x + (k % 3 - 1) * 3 * (1 + k * .2) + np.sin(t * 20 + k), y + 20 + k * 4, 4 - k * .5, 4 - k * .5, ORANGE if k < 3 else WHITE, .74 - .05 * k, line=ORANGE[1] if k < 3 else WHITE[2], spec=0) for k in range(6)[::-1]]
        e.beam(x, y - 30, x, y + 16, 13, R, .58, (R2, 12, 0), tex=None); e.lathe(x, y - 30, [(7, 0), (7.6, 3), (5, 10), (1, 20)], GOLD, .25, 6); [e.poly([(x + s * 6, y + 2), (x + s * 14, y + 19), (x + s * 6, y + 16)], R2, .58) for s in (-1, 1)]; e.lathe(x, y + 20, [(5, 0), (6.5, 5)], STEEL, .3)
        rider(e, x, y + 2, i + 420, 'up', t=t, back=back); e.poly([(x - 9, y + 1), (x + 9, y + 1), (x + 7, y + 11), (x - 7, y + 11)], R, .6); e.line([(x - 8, y + 3), (x + 7, y + 3)], GOLD[5]); e.ball(x, y + 7, 2.4, 2.4, GOLD, .7, spec=0)
    def half(front):
        for cz, sx, i in S:
            if (cz > 0) != front: continue
            h = .5 + .5 * np.sin(t * TAU + i * TAU / 3); x, y = cx + 78 * sx, cy - 28 - 92 * h + 22 * cz; e.beam(cx + 12 * sx, cy - 60 + 4 * cz, x, y + 8, 4, GOLD, .5); rk(x, y, i, cz < -.4)
    half(0); e.lathe(cx, cy + 6, [(24, 0), (24, 8), (18, 14), (18, 30), (22, 34), (14, 42), (14, 62), (18, 66), (10, 76), (10, 94), (13, 98), (6, 112), (3, 140), (1, 168)], [GOLD, RED, TEAL], .3, 12, t / 6, .54); half(1); return e
def basketboats(t=0):  # Vietnam: round baskets for the river, tarred with coconut. The fisherman stands and spins until somebody screams
    e = Fair(226, 138); cx, cy = 113, 90; pool(e, cx, cy, 108, 42, t, TEAL, STONE, 6); g = np.random.default_rng(2)
    L = [(np.sin(a) * r, np.cos(a) * r, i) for i, (a0, r) in enumerate(((0, .62), (1.05, .66), (2.1, .6), (3.2, .64), (4.2, .62), (5.3, .66))) for a in [a0 + t * TAU / 6 * (6 if 0 else 1)]]
    for k in range(5): x, y = cx + [-88, 70, -30, 92, 20][k], cy + [6, 24, 32, -6, -34][k]; e.ball(x, y, 7, 3.2, LEAF, .56, spec=0); e.dots([(x, y), (x + 1, y)], LEAF[1]); e.rows(x - 3, y - 5, ['.p.p.', 'pPPPp', '.pPp.'], dict(p=PINK[4], P=PINK[5]), PINK.line) if k % 2 else None
    for sx, cz, i in sorted(L, key=lambda q: q[1]):
        x, y = cx + 100 * sx, cy + 36 * cz + np.sin(t * TAU + i); ln = .09 * np.sin(t * TAU + i * 2); W = e.win(x - 30, y - 2, x + 30, y + 12); rr = np.hypot((W[1] - x) / 27, (W[2] - y - 1) / 9); m = (np.abs(rr - .95) < .09); e.c[W[0]][m & e.a[W[0]]] = rgb(TEAL[5]); e.lathe(x, y + 2, [(13, 0), (20, 6), (23, 13)], PINE, .36, 0, t, .56, tex=lambda u, v: .16 - .34 * ((np.floor(u / 3.2) + np.floor(v / 3)) % 2), cap=DARK, lean=ln); x2 = x + 13 * ln
        if i % 2: rider(e, x2 - 8, y - 13, i * 2 + 440, 'up', t=t); rider(e, x2 + 8, y - 12, i * 2 + 441, 'hold', t=t)
        else: rider(e, x2 - 7, y - 20, i * 2 + 440, 'wave', p=dict(person_of(i), style='straw', shirt=BROWN), t=t); e.beam(x2 - 14, y - 30, x2 - 24, y + 8, 2, PINE, .6); rider(e, x2 + 8, y - 12, i * 2 + 441, 'up', t=t)
        sv = None; e.tube([(x2 + 23 * np.sin(u), y - 12 + 8.3 * np.cos(u)) for u in np.linspace(-1.5, 1.5, 24)], 1.6, OAK, .62, smooth=0); W = e.win(x2 - 22, y - 12, x2 + 22, y + 4)
    return e
def skylantern(t=0):  # Taiwan: paper lights that carry wishes up. Four guests to a lantern, and a brush to write with
    e = Fair(214, 262); cx, f = 107, 255; cy = deck(e, cx, f, 74, 22, 8, STONE, [VIOLET, PINK], 20, 0, t, GOLD, 'rays', 19); e.lathe(cx, cy + 4, [(13, 0), (9, 8), (6, 20), (6, 214)], GOLD, .3, 6, t / 5, .46); n = 5; S = sorted([(np.cos(a), np.sin(a), i) for i in range(n) for a in [(i / n + t / n) * TAU]])
    def lan(x, y, i, back):
        R = [ORANGE, PINK, YEL, RED, VIOLET][i]; def_ = 0
        fl = .5 + .5 * np.sin(t * TAU * 3 + i); W = [(14, 0), (21, 12), (22, 24), (18, 33), (10, 38)]
        def pat(sd, S): return np.where((((sd * 4) % 1) < .05) | (S < .06), 1, 0), .34 * (1 - S) ** 1.6 * (.8 + .2 * fl) + .05
        e.lathe(x, y - 20, W, [R, PINE], .26, 4, t / 5, .5, pat=pat); k = i % 4; c = R[0]
        if not back: [e.line(l, c, 2) for l in ([[(x - 5, y - 46), (x + 5, y - 46)], [(x, y - 50), (x, y - 32)], [(x - 6, y - 38), (x + 6, y - 38)]], [[(x - 4, y - 44), (x, y - 40), (x + 5, y - 46)], [(x, y - 40), (x, y - 32)]], [[(x - 5, y - 44), (x - 3, y - 47), (x, y - 44), (x + 3, y - 47), (x + 5, y - 44), (x, y - 36), (x - 5, y - 44)]], [[(x - 6, y - 40), (x - 2, y - 46), (x + 2, y - 40), (x + 6, y - 46)], [(x - 6, y - 34), (x - 2, y - 40)]])[k]]
        e.ball(x, y - 19, 3 + fl, 4 + fl, YEL, .8, spec=0); [e.line([(x + s * 13, y - 20), (x + s * 11, y - 2)], GOLD[3]) for s in (-1, 1)]; rider(e, x - 6, y, i * 2 + 460, 'up', t=t, back=back); rider(e, x + 6, y, i * 2 + 461, 'hold', t=t, back=back); e.lathe(x, y + 10, [(11, 0), (14, 10)], PINE, .3, tex=lambda u, v: .12 - .3 * ((np.floor(u / 3) + np.floor(v / 3)) % 2)) if 0 else e.poly([(x - 14, y - 2), (x + 14, y - 2), (x + 11, y + 9), (x - 11, y + 9)], PINE, .62, tex=lambda u, v: .1 - .28 * ((np.floor(u / 3) + np.floor(v / 3)) % 2))
    for front in (0, 1):
        for cz, sx, i in S:
            if (cz > 0) != bool(front): continue
            h = .5 - .5 * np.cos(t * TAU + i * TAU / 5 * 2); x, y = cx + 76 * sx, cy - 8 - 128 * h + 18 * cz; e.beam(cx, y - 2, x, y + 2, 3, GOLD, .5); lan(x, y, i, cz < -.5)
    lantern(e, cx, 6, 6, RED, t); return e
def buntower(t=0):  # Hong Kong: a tower covered with sweet buns. Who climbs highest brings the most luck home
    e = Fair(150, 262); cx, f = 75, 255; base(e, 8, 142, f, 7, PINE, RED); n = 14
    for r in range(n):
        y = f - 20 - r * 14.5; w = 46 - r * 2.6; k = max(3, int(w * 2 / 11))
        for i in range(k): x = cx - w + (i + .5) * 2 * w / k + (2.5 if r % 2 else -2.5) * .5; gone = (i * 7 + r * 3) % 17 == 0; (e.ball(x, y, 4, 4, PINE, .2, spec=0) if gone else (e.ball(x, y, 6.4, 6, CREAM, .62, spec=0), e.dots([(x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1), (x + 1, y + 1), (x, y)], RED[3])))
    for s in (-1, 1): e.beam(cx + s * 52, f - 14, cx + s * 13, 30, 4, LIME, .52)
    for j, (sd, d) in enumerate(((481, -1), (487, 1), (484, 0))):
        u = (t + j / 3) % 1; h = min(1, u * 1.5) if u < .7 else 1 - (u - .7) / .3; y = f - 26 - 168 * h; x = cx + d * (26 - 14 * h); cl = np.sin(t * TAU * 4 + j) * 3; P = dict(person_of(sd), shirt=[RED, BLUE, YEL][j]); e.line([(x, 28), (x, y - 8)], 'f4d890'); [e.beam(x + s * 3, y - 2, x + s * 6, y + 7 + s * cl, 3.2, [DARK, BROWN, BLUE][j], .5) for s in (-1, 1)]; rider(e, x, y, sd, 'up', p=P, t=t, back=True); e.box(x - 5, y - 2, x + 5, y + 1, GOLD, .6)
    e.lathe(cx, 34, [(18, 0), (20, 5), (17, 9)], [RED, GOLD], .3, 10); e.ball(cx, 18, 8, 7.4, CREAM, .66); [e.dots([(cx + a, 17 + b)], RED[3]) for a, b in ((-2, -1), (2, -1), (-2, 2), (2, 2), (0, 0))]; [e.flag(cx + s * 16, 28, 14, 7, [RED, YEL][int(s > 0)], t, 18, d=s) for s in (-1, 1)]
    for s in (-1, 1): e.beam(cx + s * 60, f - 8, cx + s * 60, f - 56, 2.6, RED, .5); e.poly([(cx + s * 60 - 5, f - 56), (cx + s * 60 + 5, f - 56), (cx + s * 60 + 5, f - 24), (cx + s * 60, f - 20), (cx + s * 60 - 5, f - 24)], [GOLD, RED][int(s > 0)], .6); [e.dots([(cx + s * 60 + a, f - 50 + k * 7 + b) for a, b in ((-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (0, 1), (0, 2), (-2, 3), (2, 3))], RED[1]) for k in range(3)]
    return e
def seesaw(t=0):  # Korea: two girls on a board over a straw roll. One comes down, the other sees over the wall
    e = Fair(190, 150); cx, f = 95, 143; W = e.win(4, f - 10, 186, f + 5); m = ((W[1] - cx) / 88) ** 2 + ((W[2] - f + 1) / 7) ** 2 < 1; e.lay(W[0], m, .62 - .1 * (W[1] - cx) / 80 + .25 * (SOFT[:m.shape[0], :m.shape[1]] - .5), SAND)
    for i in range(7): x = 12 + i * 28; e.box(x - 14, f - 46, x + 14, f - 10, STONE, .54, tex=lambda a, b: bricks(9, 6)(a, b), line='soft', edge=0) if 14 <= x <= 176 else None
    roof(e, 4, f - 44, 186, 11, STEEL, 2, .03, tiles(6, 4), trim=STEEL); h = np.sin(t * TAU); A = -.20 * np.sign(h) * min(1, abs(h) * 4); e.lathe(cx, f - 2, [(13, 0), (15, 5), (13, 11)], PINE, .3, tex=thatch()); q = loc(cx, f - 15, A); e.poly([q(-64, -3), q(64, -3), q(64, 2), q(-64, 2)], OAK, .6, tex=grain(.3)); e.beam(*q(-3, -4), *q(-3, 3), 3, CREAM, .6)
    for s, sd, R, R2 in ((-1, 501, PINK, YEL), (1, 502, BLUE, RED)):
        up = max(0, s * h); x, y = q(s * 55, -4); y -= 56 * up; sp = 3 * up; e.poly([(x - 5, y - 21), (x + 5, y - 21), (x + 12 + sp, y - 3), (x - 12 - sp, y - 3)], R, .58, tex=lambda a, b: -.14 * ((a % 5) < 1)); [e.ball(x + k * 3, y - 1, 2.4, 1.6, WHITE, .7, spec=0) for k in (-1, 1)]; rider(e, x, y - 19, sd, 'up' if up > .1 else 'wave', p=dict(person_of(sd), style='tails', hair=HAIRS[0], shirt=R2, skin=SKINS[0]), t=t); e.tube([(x, y - 24), (x + 2 + 3 * up, y - 18 - 6 * up), (x + 4, y - 10 - 8 * up)], 1.2, R, .7)
    rider(e, cx, f - 20, 505, 'hold', p=dict(person_of(505), style='short', hair=HAIRS[0], shirt=LIME), t=t) if 0 else None; return e
def jeepney(t=0):  # Philippines: a jeepney wheel. The bus that is never full, and now it flies in a circle
    e = Fair(270, 200); cx, f = 135, 193; cy = deck(e, cx, f, 70, 21, 8, STEEL, [BLUE, YEL], 20, 0, t, GOLD, 'rays', 19)
    A = t * TAU; n = 2
    def jeep(x, y, d, i):
        R, R2 = [(RED, YEL), (TEAL, PINK)][i]; X = lambda u: x + d * u
        for k in range(5): rider(e, X(-30 + k * 13), y - 6, i * 9 + k + 520, 'up' if k % 2 else 'hold', t=t)
        rider(e, X(32), y - 6, i + 540, 'hold', p=dict(person_of(540 + i), style='cap'), t=t); P = [(X(-40), y - 9), (X(38), y - 9), (X(40), y - 2), (X(56), y), (X(58), y + 14), (X(-42), y + 14)]; e.poly(P, WHITE, .62); e.poly([(X(-41), y - 4), (X(40), y - 4), (X(54), y + 2), (X(54), y + 6), (X(-41), y + 6)], R, .56, line=0); [e.ball(X(-34 + k * 10), y + 1, 3, 3, [R2, WHITE][k % 2], .62, line=0, spec=0) for k in range(8)]
        e.box(min(X(-44), X(42)), y - 33, max(X(-44), X(42)), y - 28, R, .58); e.line([(X(-43), y - 28), (X(41), y - 28)], GOLD[5]); [e.beam(X(u), y - 28, X(u), y - 8, 1.6, WHITE) for u in (-42, -20, 2, 24, 40)]; [e.ball(X(-36 + k * 12), y - 36, 3, 2.6, [YEL, PINK, BLUE][k % 3], .6, spec=0) for k in range(6)]; e.ball(X(57), y + 5, 3.4, 3.4, YEL, .8); e.box(min(X(56), X(61)), y + 9, max(X(56), X(61)), y + 14, STEEL, .74); horse_ = 0
        for u in (-26, 42): e.ball(X(u), y + 14, 8, 8, DARK, .36, spec=0); e.ball(X(u), y + 14, 4, 4, WHITE, .7); e.dots([(X(u) + 3 * np.cos(A * 4 + k * 2), y + 14 + 3 * np.sin(A * 4 + k * 2)) for k in range(3)], STEEL[1])
        e.bulbs([(X(-40 + k * 8), y - 25) for k in range(11)], t, ('fff29c', 'fc94b8', 'a0e0f4'))
    hx, hy = cx, 92; L = [(hx + 84 * np.cos(A + i * PI), hy + 62 * np.sin(A + i * PI), i) for i in (0, 1)]
    for s in (-1, 1): e.beam(hx + s * 3, hy, cx + s * 40, cy + 4, 7, BLUE, .36)
    for x, y, i in L: e.beam(hx, hy, x, y - 20, 9, YEL, .58, (BLUE, 20, 0))
    for s in (-1, 1): e.beam(hx + s * 3, hy, cx + s * 52, cy + 12, 8, BLUE, .58); 
    st = [(hx + (20 if k % 2 == 0 else 9) * np.sin(k * PI / 8 + A), hy + (20 if k % 2 == 0 else 9) * np.cos(k * PI / 8 + A)) for k in range(16)]; e.poly(st, YEL, .62); e.ball(hx, hy, 8, 8, RED, .58)
    for x, y, i in sorted(L, key=lambda q: q[1]): jeep(x, y, 1 if i else -1, i)
    return e
def autorick(t=0):  # India: rickshaws in a dance. They circle a garland of marigolds, each horn plays another song
    e = Fair(236, 150); cx, f = 118, 145; cy = deck(e, cx, f, 112, 42, 7, SAND, [PINK, GOLD], 34, 0, t, GOLD, 'rays', 29); n = 6; S = sorted([(np.cos(a), np.sin(a), i) for i in range(n) for a in [(i / n + t / n) * TAU]])
    def rk(x, y, i, d):
        R, R2 = [(GREEN, YEL), (YEL, GREEN), (PINK, WHITE), (BLUE, YEL), (ORANGE, GREEN), (VIOLET, PINK)][i]; X = lambda u: x + d * u; b = np.sin(t * TAU * 3 + i) * .8; y += b
        rider(e, X(-6), y - 11, i + 560, 'up', t=t); e.box(min(X(-18), X(-16)), y - 38, max(X(-18), X(-16)), y - 12, R2, .5); e.poly([(X(-19), y - 20), (X(6), y - 20), (X(10), y - 12), (X(20), y - 11), (X(22), y - 2), (X(-19), y - 2)], R, .58); e.line([(X(-18), y - 8), (X(20), y - 8)], R2[4], 2); [e.ball(X(u), y - 14, 2, 2, GOLD, .7, spec=0, line=0) for u in (-14, -8, -2)]
        e.beam(X(11), y - 12, X(8), y - 34, 1.5, STEEL); e.poly([(X(-20), y - 37), (X(-15), y - 42), (X(6), y - 42), (X(13), y - 34), (X(-20), y - 34)], R2, .6); [e.dots([(X(-18 + k * 3), y - 33), (X(-18 + k * 3), y - 32)], ORANGE[4 if k % 2 else 3]) for k in range(11)]; e.ball(X(20), y - 7, 2.6, 2.6, YEL, .84)
        for u, q in ((-12, 5.4), (16, 4.6)): e.ball(X(u), y - 0 - b, q, q, DARK, .36, spec=0); e.ball(X(u), y - b, 2, 2, STEEL, .8, line=0, spec=0)
    def pole():
        e.lathe(cx, cy + 8, [(22, 0), (22, 5), (15, 10), (15, 14)], [PINK, GOLD], .34, 12); e.lathe(cx, cy - 6, [(5, 0), (5, 56)], GOLD, .3, 6, t); 
        for k in range(8): a = k / 8 * TAU + t * TAU / 8; [e.ball(cx + (5 + 24 * np.sin(u * 1.57)) * np.sin(a), cy - 60 + 52 * u ** 1.6 + 6 * np.cos(a) * u, 2.4, 2.4, [ORANGE, YEL][int(u * 11) % 2], .58, spec=0) for u in np.linspace(.05, .9, 9)]
        onion(e, cx, cy - 60, 11, [PINK, GOLD], 10, t / 6)
    for cz, sx, i in S:
        if cz < 0: rk(cx + 84 * sx, cy + 10 + 28 * cz, i, -1 if cz < 0 else 1)
    pole()
    for cz, sx, i in S:
        if cz >= 0: rk(cx + 84 * sx, cy + 10 + 28 * cz, i, 1)
    return e
