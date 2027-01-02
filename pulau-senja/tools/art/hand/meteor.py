from flesh import *
W, H = 76, 58
SO = ['2a1820', '46282a', '6a3e34', '8e5a40', 'ae7850', 'cc9a68']; SL = '180e16'
IR = ['120e1e', '221b34', '362e4c', '514866', '746a84', 'a098a8', 'd2ccc8']; IL = '0a0814'
HOT = ['7a1420', 'c8301c', 'f47a1e', 'ffc848', 'fff6c0']
def draw():
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; rng = np.random.default_rng(4)
    # the crater: a wall of thrown-up earth, lower in front, darker inside
    ang = np.arctan2((Y - 42) * 2.1, X - 38); wob = 1 + .05 * np.sin(ang * 7 + 1) + .035 * np.sin(ang * 13 + 2); r = np.sqrt(((X - 38) / 36) ** 2 + ((Y - 42) / 14.5) ** 2) / wob; wall = r < 1; n = hair((H, W), (1, .1), 3, 2); L = .58 - .22 * (X - 38) / 36 * (r > .74) + .1 * (r > .86) - .34 * (r < .76) * (Y < 44) + .2 * ((r > .66) & (r < .82) & (Y > 44)) + .07 * n - .1 * np.clip((Y - 52) / 5, 0, 1); e.paint(wall, L, SO, [.16, .32, .48, .64, .8], line=SL); e.c[(r < .7) & wall] = np.array([rgb(c) for c in SO])[np.digitize(L - .12 + .1 * (Y > 46), [.16, .32, .48, .64, .8])][(r < .7) & wall]
    # clods lying round it
    for x, y, a, b in ((6, 51, 3.6, 2.6), (69, 52, 4, 2.8), (62, 55, 2.6, 2), (15, 55, 2.4, 1.8), (73, 46, 2.2, 1.8), (3, 45, 2, 1.6)): f = ball((x, y, 0), (a, b, 2)); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N), SO, [.2, .34, .5, .66, .84], line=SL)
    # the iron: a tilted lump, melted smooth on one side, with thumb marks pressed into it
    pits = [(28, 22, 5), (37, 15, 4.2), (43, 25, 5.4), (33, 32, 4.4), (50, 34, 4), (24, 33, 3.4), (47, 15, 3.2), (53, 24, 3)]
    base = grow(6, ball((36, 29, 0), (18, 17, 15), -24), ball((46, 26, 0), (12.5, 15, 12), 20), ball((28, 35, 0), (11.5, 10, 11)))
    def f(x, y, z):
        q = base(x, y, z)
        for px, py, pr in pits: d = np.sqrt((x - px) ** 2 + (y - py) ** 2 + (z - 13) ** 2 * .35); b = pr - d; h = np.clip(.5 - .5 * (-q + b * -1) / 2, 0, 1) if 0 else None; q = np.maximum(q, b * .9) if 1 else q
        return q
    m, N = model(W, H, f, 6, 18); m &= (Y < 45 + 1.6 * np.sin(X * .8)); L = lit(N, .1, .14) - .02 + .02 * hair((H, W), (1, .6), 3, 5); e.paint(m, L, IR, [.2, .33, .46, .6, .76, .93], line=IL); inn = m & ~ring(m)
    # fire still in the cracks: dark edge, red, orange, and nearly white where it is deepest
    cr = [[(39, 9), (36, 17), (41, 21), (37, 28), (40, 36), (36, 43)], [(37, 28), (30, 27), (25, 29), (20, 26)], [(41, 21), (48, 20), (52, 17)], [(40, 36), (47, 38), (52, 42)], [(30, 27), (28, 36), (25, 41)]]
    for w, c in ((2, 0), (1, 1)):
        for P in cr:
            for (x0, y0), (x1, y1) in zip(P, P[1:]):
                for t in np.linspace(0, 1, 30):
                    x, y = x0 + (x1 - x0) * t + .6 * np.sin(t * 9 + x0), y0 + (y1 - y0) * t
                    for i in range(-w + 1, w):
                        for j in range(-w + 1, w):
                            xi, yi = int(x + i), int(y + j)
                            if 0 <= xi < W and 0 <= yi < H and inn[yi, xi]: e.c[yi, xi] = rgb(HOT[c])
    for k, P in enumerate(cr):
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            for t in np.linspace(0, 1, 30):
                x, y = x0 + (x1 - x0) * t + .6 * np.sin(t * 9 + x0), y0 + (y1 - y0) * t; xi, yi = int(x), int(y); s = np.hypot(x - 38, y - 27) / 22
                if 0 <= xi < W and 0 <= yi < H and inn[yi, xi] and s < .95: e.c[yi, xi] = rgb(HOT[4 if s < .22 else 3 if s < .5 else 2])
    # glow the cracks throw on the soil in front, and star glass grown out of the iron
    gl = wall & ~m & (((X - 38) / 16) ** 2 + ((Y - 46) / 3.4) ** 2 < 1); e.c[gl] = (e.c[gl] * .62 + np.array(rgb('f4701e')) * .38).astype(int)
    for bx, by, h, lean, wd in ((55, 40, 13, 5, 2.4), (60, 42, 9, 6, 2), (19, 42, 11, -5, 2.3), (14, 43, 7, -5, 1.8)):
        C = ['1c2a6a', '2e5cb0', '4ea4e0', '9ce4f4', 'f0ffff']; t = (by - Y) / h; cx = bx + lean * t; w = wd * np.where(t > .68, (1 - t) / .32, 1); q = (t >= 0) & (t < 1) & (np.abs(X - cx) < w + .3); e.paint(q, np.where(X < cx - .2, .78 + .15 * t, .34 + .2 * t), C, [.2, .4, .62, .88], line='101440'); e.dots([(int(bx + lean * .6 - .8), int(by - h * .6)), (int(bx + lean * .7 - .8), int(by - h * .7))], C[4])
    return e
if __name__ == '__main__':
    import sys; show([draw().image()], sys.argv[1], 12)
