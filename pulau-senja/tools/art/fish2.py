from fish import *
# ---- the ones without a proper fish body: rays, arms, claws
def blob(p, f, col, x0=0, y0=0, x1=W, y1=H, z=5, lift=1.0): # f(x,y) > 0 inside, its slope is the light
    for y in range(y0, y1):
        for x in range(x0, x1):
            h = f(x + .5, y + .5)
            if h <= 0: continue
            e = .6; zz = lambda q: math.sqrt(max(0, min(1, q))); gx = (zz(f(x + .5 + e, y + .5)) - zz(f(x + .5 - e, y + .5))) * lift * 4; gy = (zz(f(x + .5, y + .5 + e)) - zz(f(x + .5, y + .5 - e))) * lift * 4; n = math.sqrt(gx * gx + gy * gy + 1); lum = (-gx * LX - gy * LY + LZ) / n; c, kk = col(x, y, h); p.put(x, y, shade(c, max(-3, min(3, round(((lum - .5) * 4.4 + kk) * 1.5) / 1.5))), z)
@fish
def stingray(p):
    c0, d, w = hx('a8845a'), hx('6e4e3c'), hx('58b0e8'); cx, cy = 27, 20
    T = [(27, 32), (28, 37), (32, 41), (38, 42.5), (45, 41), (51, 37), (55, 33)]
    px = PI(range(7), [q[0] for q in T]); py = PI(range(7), [q[1] for q in T])
    for i in range(301): t = i / 50; r = 1.7 - t * .24; [p.put(float(px(t)) + a, float(py(t)) + c, shade(d, 1.4 if c < 0 else 0), 1) for a in (-.5, .5) for c in (-.7, .5) if r > .8 or (a < 0 and c < 0)]
    p.line([(38, 41), (42, 38.5)], hx('f4ecd0'), 2)
    def f(x, y):
        X, Y = (x - cx) / 23.5, (y - cy) / 14; a = abs(X); wing = 1 - a ** 1.45 - (abs(Y + .1 - a * .18) / (1 - a * .35) if a < .98 else 9) ** 1.7; return wing * 1.3
    spots = [(13, 20), (18, 15), (19, 23), (25, 28), (31, 28), (35, 22), (37, 15), (42, 20), (24, 13), (31, 13), (10, 23), (45, 23)]
    def col(x, y, h):
        for a, b in spots:
            q = math.hypot(x - a, y - b)
            if q < 1.25: return w, .5
            if q < 1.9 and hsh(a, b, 2) > .3 and (x - a) * (y - b) < 0: return w, -.6
            if q < 2.2: return d, -.2
        return (mix(c0, d, .35) if noise(x / 4, y / 4, 3) > .55 else c0), .5 if h > .75 and abs(x - cx) < 5 else 0
    blob(p, f, col, lift=.8); [p.line([(cx + s * 3, 33), (cx + s * 6, 37), (cx + s * 3, 36)], c0, 2) for s in (-1, 1)]
    for s in (-1, 1): X = cx + s * 5; [p.put(X + a, 13 + b, shade(c0, 2 - b), 7) for a in (-2, -1, 0, 1, 2) for b in (-1, 0, 1) if abs(a) + abs(b) < 3]; eye(p, X, 13, 1, 'f4e8a0')
@fish
def octopus(p):
    r, d, pk = hx('e05a48'), hx('a83250'), hx('ffc0a8')
    arms = [([(21, 27), (13, 30), (6, 27), (4, 21), (8, 18), (11, 21)], 1), ([(43, 27), (51, 30), (58, 27), (60, 21), (56, 18), (53, 21)], 1), ([(24, 29), (17, 36), (9, 37), (5, 34), (7, 31)], 4), ([(40, 29), (47, 36), (55, 37), (59, 34), (57, 31)], 4), ([(28, 30), (25, 38), (18, 42), (12, 42), (12, 39.5)], 5), ([(36, 30), (39, 38), (46, 42), (52, 42), (52, 39.5)], 5), ([(31, 31), (31, 38), (28, 43), (24, 44.5)], 6), ([(34, 31), (34, 38), (37, 43), (41, 44.5)], 6)]
    for pts, z in arms:
        n = len(pts); X = PI(range(n), [q[0] for q in pts]); Y = PI(range(n), [q[1] for q in pts]); best = {}
        for i in range(401):
            t = i / 400 * (n - 1); R = 3.5 * (1 - i / 400) ** .8 + .7; cx, cy = float(X(t)), float(Y(t)); dx, dy = float(X(min(n - 1, t + .05))) - float(X(max(0, t - .05))), float(Y(min(n - 1, t + .05))) - float(Y(max(0, t - .05))); ln = math.hypot(dx, dy) or 1
            for a in range(-5, 6):
                for b in range(-5, 6):
                    x, y = math.floor(cx) + a, math.floor(cy) + b; ox, oy = x + .5 - cx, y + .5 - cy; q = math.hypot(ox, oy)
                    if q <= R and q / R < best.get((x, y), (9,))[0]: best[(x, y)] = (q / R, ox / R, oy / R, i / 400, (ox * -dy + oy * dx) / ln / R * (1 if dx > 0 else -1))
        for (x, y), (q, ox, oy, t, side) in best.items():
            k = ((ox * LX + oy * LY + math.sqrt(max(0, 1 - q * q)) * LZ) - .5) * 4.2; c = pk if side > .42 and t > .06 else r; k += (-1.2 if c is pk and int(t * 400) % 46 < 20 else 0) - (.5 if z == 1 else 0); p.put(x, y, shade(c, max(-3, min(3, round(k * 1.5) / 1.5))), z)
    def f(x, y): X, Y = (x - 32) / (12.4 - max(0, (y - 18) * .22)), (y - 16.5) / 14.5; return (1 - X * X - Y * Y) * 1.15
    blob(p, f, lambda x, y, h: (mix(r, d, .55) if noise(x / 3, y / 3, 5) > .74 and y < 14 else r, .3 if noise(x / 2.4, y / 2.4, 8) > .7 else 0), z=7, lift=.9)
    for s in (-1, 1): eye(p, 32 + s * 6, 21, 3, 'ffe48a'); [p.put(32 + s * 6 + a, 17, shade(r, 1.4), 9) for a in (-2, -1, 0, 1, 2)]; [p.put(32 + s * 10 - (s > 0) + a, 25, hx('ff9a8a'), 9) for a in (0, 1)]
    [p.put(a, c, hx('6a1a34'), 9) for a, c in ((30, 26), (31, 27), (32, 27), (33, 26))]
@fish
def mud_crab(p):
    g, d, l = hx('4a8a5a'), hx('2a5a4a'), hx('a8c86a'); cl = hx('e0904a')
    for s in (-1, 1):
        for i in range(4):
            a = [(32 + s * 11, 29 + i), (32 + s * (20 + i * .2 - (i == 3) * 3), 25 + i * 4.2), (32 + s * (23 - i * .6 - (i == 3) * 3), 32 + i * 3.6)]
            for w_ in (0, 1): p.line([(x, y + w_) for x, y in a[:2]], shade(g, 1 - w_ * 1.8 - i * .2), 1)
            p.line(a[1:], shade(l, -1 - i * .3), 1); p.put(a[2][0], a[2][1], hx('3a3a3a'), 1)
        p.line([(32 + s * 10, 26), (32 + s * 17, 23), (32 + s * 19, 18)], g, 2); p.line([(32 + s * 10, 27), (32 + s * 18, 24), (32 + s * 20, 18)], shade(g, -1), 2); p.line([(32 + s * 11, 25), (32 + s * 16, 22)], shade(g, 1), 2)
        def claw(x, y, s=s): X, Y = (x - (32 + s * 21)) * s, y - 11; gap = X > -1.2 and False; r = 1 - (X / 7.2) ** 2 - ((Y + .2) / 8) ** 2; cut = abs(X + 1.2 + Y * .18) < .55 + (-(Y + 1)) * .24 and Y < 0; return 0 if cut else r * 1.5
        blob(p, claw, lambda x, y, h, s=s: (cl if y < 8 else mix(g, cl, .5) if y < 11 else g, .2), z=6, lift=.8)
    def f(x, y): X, Y = (x - 32) / 15, (y - 29) / (8.4 if y < 29 else 9); return (1 - abs(X) ** 2.3 - abs(Y) ** 2) * 1.2
    blob(p, f, lambda x, y, h: (d if noise(x / 3, y / 3, 2) > .62 else l if noise(x / 3, y / 3, 6) > .72 else g, .2), z=5, lift=.9)
    for i in range(-3, 4): p.put(32 + i * 4 - .5, 20.5 + abs(i) * .9, shade(l, .5), 5)
    for s in (-1, 1): p.line([(32 + s * 4, 22), (32 + s * 5, 18)], g, 6); eye(p, 32 + s * 5, 17, 2, 'fff0b0')
    p.line([(28, 33), (30, 34.5), (34, 34.5), (36, 33)], shade(d, -2)); [p.put(32 + a, 31, shade(d, -1), 7) for a in (-6, 6)]
if __name__ == '__main__':
    import fish1, fish as F; os.makedirs('f2', exist_ok=True); allf = {**fish1.ALL, **F.ALL, **ALL}; want = sys.argv[1:] or list(allf)
    for n in want: p = Pic(); allf[n](p); p.done().save(f'f2/{n}.png')
    print(len(want))
