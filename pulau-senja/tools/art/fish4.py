from fish import *
from fish2 import blob
# ---- long ones, arms, claws and shells
def tube(p, pts, R, col, z=5, n=460, lit=1): # a round thing along a line. R(t) its half width, col(t, side, q) its colour; side: -1 up to 1 down
    m = len(pts); X = PI(range(m), [q[0] for q in pts]); Y = PI(range(m), [q[1] for q in pts]); best = {}
    for i in range(n + 1):
        t = i / n; u = t * (m - 1); r = R(t); cx, cy = float(X(u)), float(Y(u)); dx, dy = float(X(min(m - 1, u + .04))) - float(X(max(0, u - .04))), float(Y(min(m - 1, u + .04))) - float(Y(max(0, u - .04))); ln = math.hypot(dx, dy) or 1
        for a in range(-9, 10):
            for b in range(-9, 10):
                x, y = math.floor(cx) + a, math.floor(cy) + b; ox, oy = x + .5 - cx, y + .5 - cy; q = math.hypot(ox, oy)
                if q <= r and q / r < best.get((x, y), (9,))[0]: best[(x, y)] = (q / r, ox / r, oy / r, t, (oy * dx - ox * dy) / ln / r)
    for (x, y), (q, ox, oy, t, sd) in best.items(): k = ((ox * LX + oy * LY + math.sqrt(max(0, 1 - q * q)) * LZ) - .5) * 4.2 * lit; c, kk = col(t, sd, q, x, y); p.put(x, y, shade(c, max(-3, min(3, round((k + kk) * 1.5) / 1.5))), z)
def ribbon(p, pts, up, dn, col, rays=40, z=2): # a fin that runs along a line
    m = len(pts); X = PI(range(m), [q[0] for q in pts]); Y = PI(range(m), [q[1] for q in pts]); B, E = [], []
    for i in range(25): u = i / 24 * (m - 1); x, y = float(X(u)), float(Y(u)); dx, dy = float(X(min(m - 1, u + .04))) - float(X(max(0, u - .04))), float(Y(min(m - 1, u + .04))) - float(Y(max(0, u - .04))); ln = math.hypot(dx, dy) or 1; h = up if not callable(up) else up(i / 24); B.append((x + dy / ln * dn, y - dx / ln * dn)); E.append((x + dy / ln * h, y - dx / ln * h))
    fin(p, B, E, col, rays, z, .2)
@fish
def freshwater_eel(p):
    P = [(9, 17), (17, 14), (26, 18), (31, 27), (38, 34), (48, 32), (52, 23), (57, 17)]; g, d, w = hx('6a6244'), hx('38362c'), hx('d8c890'); ribbon(p, P[1:], lambda t: 3.2 + 2.6 * math.sin(math.pi * min(1, t * 1.1 + .05)) - t * 1.6, 1, hx('54503c'), 34, 1)
    tube(p, P, lambda t: 2 + 2.6 * min(1, t * 9) - max(0, t - .35) * 4.9, lambda t, s, q, x, y: (w if s > .42 else d if s < -.35 or NS_(x, y) else g, .1)); fin(p, [(17, 17), (18, 19)], [(22, 20), (21, 24)], hx('7a7250'), 4, 7); eye(p, 12, 15, 2, 'f0d060'); p.line([(7, 18), (10, 19.5), (14, 19)], hx('1e1c16'))
def NS_(x, y): return noise(x / 3, y / 3, 5) > .7
@fish
def oarfish(p):
    P = [(13, 11), (22, 12), (33, 17), (40, 25), (37, 33), (26, 36), (15, 39), (8, 44)]; s, d, w = hx('b8d0dc'), hx('6a8ca8'), hx('f4fcff'); r = hx('e8384a')
    ribbon(p, P, lambda t: 7.4 - t * 3.6, 2, lambda s_, t: mix(r, hx('ff8a70'), t * .7), 46, 1); tube(p, P, lambda t: 2.6 + 2 * min(1, t * 8) - t * 3, lambda t, sd, q, x, y: (d if sd < -.45 else (hx('4a6484') if int(t * 120) % 9 == 0 and abs(sd) < .6 and t > .12 else s) if sd < .45 else w, .2), 5, 700)
    for i, (x, y) in enumerate(((5, 3), (9, 1.5), (14, 1), (19, 2))): p.line([(14 + i * .8, 8), ((14 + x) / 2 + 1, (8 + y) / 2 - 1), (x, y)], shade(r, .4 * (i % 2)), 4); p.put(x, y, hx('ffb090'), 5); p.put(x, y + 1, r, 5)
    p.line([(17, 15), (14, 21), (12, 27)], r, 7); [p.put(12 + a, 28 + c, hx('ff8a70'), 7) for a, c in ((0, 0), (-1, 0), (0, 1), (-1, 1))]; eye(p, 13, 11, 2, 'f4f4d8'); p.line([(9, 13), (12, 14)], hx('3a4a60')); fin(p, [(18, 12), (19, 14)], [(22, 13), (21, 16)], r, 3, 7)
@fish
def electric_ray(p):
    g, d, y_ = hx('a87848'), hx('6a4430'), hx('ffe458'); cx, cy = 30, 20
    P = [(30, 28), (30, 33), (32, 38), (37, 41), (43, 41)]; fin(p, [(42, 39), (42.5, 43)], [(51, 35), (52, 40), (49, 46)], d, 6, 2, .14, k0=.5); tube(p, P, lambda t: 3.6 - t * 2, lambda t, s, q, x, y: (g, 0), 3); [fin(p, [(a, b), (a + 3, b + 2)], [(a + 3, b - 5), (a + 6, b - 2)], d, 3, 2, .1, k0=.6) for a, b in ((33, 36), (37.5, 38))]; [fin(p, [(30 + s * 4, 29), (30 + s * 11, 28)], [(30 + s * 3.4, 37), (30 + s * 9, 38.5), (30 + s * 14, 33)], g, 6, 2, .12) for s in (-1, 1)]
    def f(x, y): X, Y = (x - cx) / 21, (y - cy) / (14.5 if y < cy else 12); return (1 - abs(X) ** 2 - abs(Y) ** 2.1) * 1.1
    blob(p, f, lambda x, y, h: (d if noise(x / 3.6, y / 3.6, 12) > .62 else g, .2), lift=.8)
    for s in (-1, 1):
        for a, b in ((11, 15), (10.5, 23)):
            for i in range(-3, 4):
                for j in range(-3, 4):
                    q = math.hypot(i, j)
                    if q < 2.4: p.put(cx + s * a + i, b + j, hx('fff6b0') if q < .5 else hx('3a2420') if q < 1.2 else shade(y_, .5 if j < 0 else -.8), 6)
        eye(p, cx + s * 4, 10, 1, 'fff0a8'); [p.put(cx + s * 4 + a, 8, shade(g, 1), 8) for a in (-1, 0, 1)]
    for L in ([(6, 9), (9, 12), (7, 13), (11, 17)], [(54, 9), (51, 12), (53, 13), (49, 17)], [(9, 33), (11, 30), (13, 31), (15, 28)], [(51, 33), (49, 30), (47, 31), (45, 28)]): p.line(L, y_, 9); p.line([(x, y - 1) for x, y in L[:3]], hx('fffbd0'), 9)
def prawn(p, g, d, l, arm, glow=None):
    P = [(21, 20), (29, 16), (38, 17), (45, 23), (46, 31), (41, 37)]
    for i in range(5): x0, y0 = [(30, 22), (34, 23), (38, 25), (40, 28), (40, 31)][i]; p.line([(x0, y0), (x0 - 2, y0 + 4), (x0 - 3.5 + i * .2, y0 + 7)], shade(l, -i * .3), 2); p.line([(x0 + 1, y0), (x0 - 1, y0 + 4)], shade(l, -.8), 2)
    for i in range(3): x0 = 20 + i * 3; p.line([(x0, 24), (x0 - 3, 29), (x0 - 1, 34)], shade(l, -.4 * i), 2)
    fin(p, [(40, 35), (43, 38)], [(29, 36), (30, 41), (35, 45), (40, 46)], l, 4, 3, .34)
    def col(t, s, q, x, y):
        sg = (t * 7.5) % 1
        if glow is not None and t > .3 and abs(s + .1) < .35 and abs(sg - .5) < .2: return hx('ffffff'), .8
        return (l if s > .5 else d if s < -.5 else g), (-1.6 if t > .3 and sg < .14 else .5 if t > .3 and sg < .32 else 0)
    tube(p, P, lambda t: 5.6 - 1 * abs(t - .15) - max(0, t - .4) * 4.6, col); tube(p, [(23, 21), (15, 21), (10, 19)], lambda t: 4.6 - t * 3, lambda t, s, q, x, y: (d if s < -.5 else g if s < .5 else l, 0), 6); p.line([(15, 17.5), (8, 14.5), (4, 14)], d, 6); p.line([(15, 18.5), (9, 16)], g, 6)
    for a in ([(11, 18), (5, 9), (12, 3), (24, 2), (36, 4)], [(11, 20), (3, 24), (2, 32), (6, 40)]): X = PI(range(len(a)), [q[0] for q in a]); Y = PI(range(len(a)), [q[1] for q in a]); p.line([(float(X(i / 8)), float(Y(i / 8))) for i in range((len(a) - 1) * 8 + 1)], shade(arm, .5), 1)
    eye(p, 14, 17, 2, 'f0e8c0')
@fish
def river_prawn(p):
    g, d, l = hx('5a98a8'), hx('2e5870'), hx('b0dcd0'); bl = hx('3a78c8'); prawn(p, g, d, l, hx('c87858'))
    tube(p, [(19, 25), (14, 30), (14, 37), (9, 42)], lambda t: 1.9 - t * .2, lambda t, s, q, x, y: (bl, -1 if abs(t - .5) < .05 else 0), 7); tube(p, [(9, 42), (5, 43.5), (3, 41.5)], lambda t: 1.6 - t, lambda t, s, q, x, y: (bl, .4), 7); tube(p, [(9, 42), (7, 46), (4, 46)], lambda t: 1.5 - t, lambda t, s, q, x, y: (shade(bl, -1), 0), 7)
@fish
def glowshrimp(p): prawn(p, hx('58e0c0'), hx('2a9aa0'), hx('d0fff0'), hx('a0fff0'), 1)
@fish
def squid(p):
    g, d, l = hx('f0a0b8'), hx('c05a90'), hx('ffe4e8'); cx = 32
    arms = [(-9, -1), (-6, 1), (-3, 2), (0, 2.5), (3, 2), (6, 1), (9, -1)]
    for s in (-1, 1): tube(p, [(cx + s * 4, 30), (cx + s * 11, 35), (cx + s * 16, 41), (cx + s * 21, 38)], lambda t: 1.3 - t * .2 + (t > .82) * 1.2, lambda t, q, r, x, y: (g, 0), 1)
    for i, (a, b) in enumerate(arms): tube(p, [(cx + a * .55, 28), (cx + a * .9, 35), (cx + a * 1.25 + (1.5 if i % 2 else -1.5), 42 + b)], lambda t: 2.1 - t * 1.5, lambda t, q, r, x, y: (l if q > .3 else g, -(i % 2) * .7 - (.9 if int(t * 400) % 60 < 24 and q > .3 else 0)), 2 + i % 2)
    for s in (-1, 1): fin(p, [(cx + s * 3, 3), (cx + s * 7, 15)], [(cx + s * 9, 4), (cx + s * 15, 11), (cx + s * 12, 15)], g, 5, 3, .06)
    def f(x, y): t = (y - 1) / 25; X = (x - cx) / max(.5, (8.6 * math.sin(math.pi * min(.5, t * .62 + .03)) ** .8)); return (1 - X * X) * 1.05 if 0 < t < 1 else -1
    blob(p, f, lambda x, y, h: (d if noise(x / 1.8, y / 1.8, 4) > .68 and y < 24 else g, .25), lift=.8, z=5); blob(p, lambda x, y: 1 - ((x - cx) / 7.6) ** 2 - ((y - 28) / 4.4) ** 2, lambda x, y, h: (mix(g, l, .4), 0), z=6, lift=.6)
    for s in (-1, 1): eye(p, cx + s * 5, 28, 3, 'f8f0c0')
    p.line([(cx - 8, 24), (cx - 4, 25), (cx + 4, 25), (cx + 8, 24)], shade(d, -.6), 7)
@fish
def cuttlefish(p):
    g, d, l = hx('b08468'), hx('6e4660'), hx('f0d0b0')
    for i in range(6): tube(p, [(17, 21 + i * 1.5), (11, 20 + i * 2), (5 + (i % 3), 15 + i * 4.2)], lambda t: 2.1 - t * 1.4, lambda t, s, q, x, y, i=i: (l if s > .2 else g, -(i % 2) * .8), 2 + i % 2)
    tube(p, [(16, 17), (11, 11), (5, 9)], lambda t: 1.5 - t * .5, lambda t, s, q, x, y: (g, .3), 2)
    b = Body(17, 25, 39, [(0, 6), (.12, 8.4), (.4, 9.8), (.7, 8.4), (.92, 4), (1, 1)], [(0, 6), (.12, 8.4), (.4, 9.8), (.7, 8.4), (.92, 4), (1, 1)], 0, 0); w = lambda s, t: mix(hx('c8a0a8'), hx('fff0e8'), t)
    E1 = [(x, 25 - float(b.T((x - 17) / 39)) - 2.6 - 1.2 * math.sin(x * .9)) for x in range(25, 57, 4)] + [(59, 24)]; fin(p, b.edge(.16, 1, -1, 8, .95), E1, w, 16, 1, .14); fin(p, b.edge(.16, 1, 1, 8, .95), [(x, 50 - y) for x, y in E1], w, 16, 1, .14)
    b.draw(p, lambda u, v, x, y: ((l if (x + round(2.4 * math.sin(y * .75))) % 7 < 2 else d if (x + round(2.4 * math.sin(y * .75))) % 7 < 4 else g) if u > .2 and v < .5 else hx('78b8b0') if v > .5 and u > .2 and hsh(x // 2, y, 4) > .86 else mix(g, l, .4), 0), 0, .8); x, y = 23, 22; eye(p, x, y, 3, 'f4e0a0'); [p.put(x + a, y + c, hx('140c20'), 8) for a, c in ((-1, 0), (0, 1), (1, 0))]; p.line([(x - 2, y - 3), (x + 2, y - 3)], shade(g, -1.6), 9)
@fish
def moon_jelly(p):
    l, g, pk = hx('e8ecff'), hx('a8b4f0'), hx('f0a8e0'); cx, cy = 32, 20
    for i in range(13): x0 = 15 + i * 2.85; ln = 9 + 7 * hsh(i, 1); p.line([(x0, 23), (x0 + 1.2 * math.sin(i * 2), 23 + ln * .5), (x0 + 1.6 * math.sin(i * 2 + 2), 23 + ln)], shade(g, .6 - i % 2), 1)
    for i, x0 in enumerate((26, 30, 34, 38)): tube(p, [(x0, 23), (x0 + (-2, 1, -1, 2)[i], 31), (x0 + (1, -1, 2, -1)[i], 38), (x0 + (-2, -1, 0, 2)[i], 44)], lambda t: 2.3 - t * 1.5 + .5 * math.sin(t * 26), lambda t, s, q, x, y: (l, -(int(t * 400) % 50 < 20) * .9), 3)
    def f(x, y): X = (x - cx) / 20; Y = (y - 23) / (19.5 if y < 23 else 3.6 + 1.1 * math.sin(x * 1.25)); return (1 - X * X - Y * Y) * 1.05
    def col(x, y, h):
        for a, b in ((24.5, 13.5), (32, 10.5), (39.5, 13.5), (32, 17.5)):
            q = math.hypot(x + .5 - a, (y + .5 - b) * 1.15)
            if 1.7 < q < 3.2: return pk, .2
            if q <= 1.7: return mix(pk, l, .6), .2
        return (l if y > 23 else mix(g, l, .25 + .5 * (math.hypot(x - cx, y - 23) % 5 < 1.2)), .6)
    blob(p, f, col, lift=.7); p.line([(18, 13), (21, 9), (25, 6.5)], np.ones(3), 7)
def crab(p, g, d, l, tip, claws=((-1, 1), (1, 1)), legs=None, top=None, eyes=2, wide=15, cy=29, hi=8.4, pat=None):
    legs = g if legs is None else legs
    for s in (-1, 1):
        for i in range(4):
            a = [(32 + s * (wide - 4), cy + i), (32 + s * (wide + 5 - (i == 3) * 3), cy - 4 + i * 4.2), (32 + s * (wide + 8 - i * .6 - (i == 3) * 3), cy + 3 + i * 3.6)]
            for w_ in (0, 1): p.line([(x, y + w_) for x, y in a[:2]], shade(legs, 1 - w_ * 1.8 - i * .2), 1)
            p.line(a[1:], shade(tip, -.4 - i * .3), 1)
    for s, z in claws:
        cx, cy_ = 32 + s * (wide + 4 + z * 1.6), cy - 12 - z * 5; j = (32 + s * (wide + 2), cy - 6); tube(p, [(32 + s * (wide - 5), cy - 3), j, (cx, cy_ + 5 * z)], lambda t: 1.8 * z, lambda t, sd, q, x, y: (g, 0), 2, 160)
        def claw(x, y): X, Y = (x - cx) * s, y - cy_; r = 1 - (X / (6.6 * z)) ** 2 - (Y / (8 * z)) ** 2; return 0 if Y < 0 and abs(X + 1 + Y * .18) < .5 - (Y + 1) * .24 else r * 1.5
        blob(p, claw, lambda x, y, h: (tip if y < cy_ - 2.5 * z else mix(g, tip, .5) if y < cy_ else g, .2), z=6, lift=.8)
    blob(p, lambda x, y: (1 - abs((x - 32) / wide) ** 2.3 - abs((y - cy) / (hi if y < cy else hi + .6)) ** 2) * 1.2, pat or (lambda x, y, h: (d if noise(x / 3, y / 3, 2) > .62 else l if noise(x / 3, y / 3, 6) > .72 else g, .2)), z=5, lift=.9)
    for s in (-1, 1): p.line([(32 + s * 4, cy - 7), (32 + s * 5, cy - 11)], g, 6); eye(p, 32 + s * 5, cy - 12, eyes, 'fff0b0')
    p.line([(28, cy + 4), (30, cy + 5.5), (34, cy + 5.5), (36, cy + 4)], shade(d, -2))
@fish
def fiddler_crab(p):
    or_ = hx('ff8a38'); crab(p, hx('4a6cb8'), hx('2a3c78'), hx('88b0e8'), hx('ff9a58'), ((1, .5),), hx('5a7cc8'), wide=10.5, cy=32, hi=6.6)
    tube(p, [(25, 29), (18, 27), (14, 21)], lambda t: 2, lambda t, s, q, x, y: (hx('e8703a'), 0), 6, 160) # the one big claw
    def claw(x, y): X, Y = (x - 17), (y - 13); a = math.radians(-24); X, Y = X * math.cos(a) - Y * math.sin(a), X * math.sin(a) + Y * math.cos(a); return 0 if Y < 1 and abs(X + .5) < .7 - (Y - 1) * .2 else (1 - (X / 8.4) ** 2 - (Y / 11.4) ** 2) * 1.4
    blob(p, claw, lambda x, y, h: (hx('ffd0a0') if y < 6 else or_, .2 - .8 * (noise(x / 2, y / 2, 3) > .72)), z=8, lift=.8)
@fish
def geode_crab(p):
    g, d, l = hx('8a6a92'), hx('54405e'), hx('b898b8'); cr = [hx('e88af8'), hx('a868f0'), hx('f8d0ff'), hx('78b8f8')]
    def pat(x, y, h):
        q = math.hypot((x - 32) / 9.5, (y - 27.5) / 5.6)
        if q < .8: i = int((math.atan2(y - 27.5, x - 32) + 3.2) * 2.1) + (q < .42) * 3; return cr[i % 4], 1 if q < .2 else .4 - (q > .66) * 1.2
        if q < 1: return hx('fff0ff'), .3
        return (d if noise(x / 2.4, y / 2.4, 2) > .55 else l if noise(x / 2.4, y / 2.4, 9) > .68 else g, 0)
    crab(p, g, d, l, hx('c8a0d0'), pat=pat); [p.line([(x, 19), (x + a, 19 - n)], cr[i % 4], 4) or p.line([(x + 1, 19), (x + 1 + a, 20 - n)], shade(cr[i % 4], -1.4), 4) for i, (x, a, n) in enumerate(((29.6, -1, 4), (31.6, 0, 7), (33.6, 1, 4)))]
@fish
def drowned_king_crab(p):
    g, d, l = hx('a83a4c'), hx('5e1e3a'), hx('f08a70'); cx, cy = 32, 27
    for s in (-1, 1): # legs like a tent, with thorns
        for i, (a, b) in enumerate((((16, 13), (26, 20)), ((20, 18), (30, 29)), ((20, 25), (29, 38)), ((16, 31), (22, 45)))): tube(p, [(cx + s * 8, 24 + i * 2), (cx + s * a[0], a[1]), (cx + s * b[0], b[1])], lambda t: 2.1 - t * 1.3, lambda t, sd, q, x, y, i=i: (l if sd < -.5 and hsh(x, y, 2) > .6 else g, .2 - i * .25), 1 + (3 - i) % 3, 260); p.put(cx + s * a[0], a[1] - 3, l, 2); p.put(cx + s * (a[0] + 2), a[1] - 2, l, 2)
        def claw(x, y, s=s): X, Y = (x - (cx + s * 11)) * s, y - 38; return 0 if Y > 0 and abs(X) < .4 + Y * .2 else (1 - (X / 5) ** 2 - (Y / 6) ** 2) * 1.4
        blob(p, claw, lambda x, y, h: (hx('f8d8c0') if y > 41 else g, .2), z=6, lift=.8); tube(p, [(cx + s * 7, 30), (cx + s * 11, 34)], lambda t: 2, lambda t, sd, q, x, y: (g, 0), 5, 90)
    blob(p, lambda x, y: (1 - abs((x - cx) / 12.5) ** 2.2 - abs((y - cy) / 9.5) ** 2) * 1.2, lambda x, y, h: (hx('ffd0a0') if (x % 5 == 2 and y % 4 == (x // 5) % 2 * 2) else d if noise(x / 3, y / 3, 4) > .64 else g, .2), z=7, lift=.9)
    for a, h in ((-9, 3), (-5, 4), (-2, 3), (2, 3), (5, 4), (9, 3)): y0 = 19 + abs(a) * .28 if abs(a) < 7 else 22; p.line([(cx + a, y0), (cx + a * 1.16, y0 - h)], l, 6); p.line([(cx + a + 1, y0), (cx + a + 1, y0 - 1)], shade(l, -1.4), 6)
    for s in (-1, 1): eye(p, cx + s * 5, 25, 2, 'fff0b0')
    p.line([(28, 31), (30, 32), (34, 32), (36, 31)], shade(d, -1.6), 9)
@fish
def horseshoe_crab(p):
    g, d, l = hx('8a7448'), hx('4e3e30'), hx('c0a870'); cx = 32
    tube(p, [(32, 34), (33, 40), (31, 47)], lambda t: 1.7 - t * 1.2, lambda t, s, q, x, y: (d, .6), 1)
    for s in (-1, 1): [p.line([(cx + s * (7 - i * 1.1), 29 + i * 2.6), (cx + s * (12 - i * 1.4), 31 + i * 2.6)], l, 2) for i in range(4)]
    blob(p, lambda x, y: (1 - abs((x - cx) / (9.5 - (y - 28) * .36)) ** 2.4 - ((y - 31) / 8) ** 4) * 1.1, lambda x, y, h: (g if abs(x - cx) > 2 else l, -.3 - (.8 if y % 3 == 0 else 0)), z=3, lift=.8)
    def f(x, y): X, Y = (x - cx) / 18.5, (y - 22) / 20; cut = (y - 27) / 10 - abs(X) * .5; return 0 if cut > .0 else (1 - abs(X) ** 2.2 - (abs(Y) ** 2 if y < 22 else abs(Y * 1.1) ** 2)) * 1.1
    blob(p, f, lambda x, y, h: (mix(d, g, .45) if noise(x / 4, y / 4, 6) > .66 else g, .9 if abs(x - cx) < 1 and y > 8 else -.6 if abs(abs(x - cx) - (7 + (y - 16) * .16)) < .7 and y > 10 else 0), z=5, lift=.9)
    for s in (-1, 1): eye(p, cx + s * 9, 17, 2, 'e8c868'); [p.put(cx + s * 9 + a, 14, shade(g, -1.4), 9) for a in (-1, 0, 1)]
    for a, b in ((20, 27), (44, 27), (32, 5)): p.put(a, b, l, 7)
@fish
def oyster(p):
    g, d, l = hx('8e8c86'), hx('54525c'), hx('dcd8cc'); cx, cy = 32, 25; rg = lambda a: 1 + .07 * math.sin(a * 5 + 1) + .05 * math.sin(a * 9) + .1 * math.cos(a - .6)
    def sh(r, dx=0, dy=0): return lambda x, y: (lambda a, q: (1 - (q / (r * rg(a))) ** 2) * 1.15)(math.atan2((y - cy - dy) * 1.28, x - cx - dx), math.hypot(x - cx - dx, (y - cy - dy) * 1.28))
    blob(p, sh(19.5), lambda x, y, h: ((d if (h * 9) % 2 < .9 else l if noise(x / 2, y / 2, 3) > .6 else g), 0), z=4, lift=.8); blob(p, sh(14.5, -1, -.5), lambda x, y, h: (hx('f4f0f4') if noise(x / 5, y / 4, 2) > .42 else hx('d8c8e8') if noise(x / 4, y / 4, 8) > .45 else hx('b8d8e0'), .9 - h * 1.1), z=5, lift=-.55)
    blob(p, lambda x, y: 1 - ((x - 29) / 9) ** 2 - ((y - 26) / 5.6) ** 2, lambda x, y, h: (mix(hx('c8b898'), hx('f0e4d0'), h) if noise(x / 2.5, y / 2.5, 5) < .62 else hx('a89888'), .3), z=6, lift=.7); blob(p, lambda x, y: 1 - ((x - 37) / 3.6) ** 2 - ((y - 21) / 3.6) ** 2, lambda x, y, h: (hx('fdf4f8'), .4), z=7); p.put(35, 19, np.ones(3), 8); p.put(36, 19, np.ones(3), 8)
@fish
def blood_cockle(p):
    g, d, l = hx('e0b098'), hx('9a5a50'), hx('fff0e0')
    def half(cx, cy, r, z, lift):
        def f(x, y): a = math.atan2(y - cy - 8, x - cx); q = math.hypot((x - cx) * .9, y - cy); return (1 - (q / (r + .8 * math.cos(a * 15))) ** 2) * 1.15 if y < cy + r * .72 else 0
        def col(x, y, h): a = math.atan2(y - (cy + r * .9), x - cx + .01); k = (a * 7.4) % 1; q = math.hypot(x - cx, y - cy - r * .9) % 6; return (l if k > .45 else g if k > .18 else d), (-.9 if q < 1.1 else 0)
        blob(p, f, col, z=z, lift=lift)
    half(36, 21, 15, 3, .7); half(29, 24, 16.5, 5, .9); [p.put(29 + a, 35 + c, shade(d, -c * .6 - abs(a) * .12), 7) for a in range(-4, 5) for c in (0, 1, 2) if abs(a) + c < 6]; p.line([(40, 34), (44, 30), (48, 25)], hx('b02838'), 4); p.line([(41, 35), (46, 29)], hx('e05050'), 4)
