from flesh import *
W, H = 56, 62
Y_ = ['5a2c18', '8a4a1c', 'b87422', 'dc9c2e', 'f2c048', 'fbdc74', 'fff2b4']; YL = '40201a'
ST = ['4c4a1e', '7c7a2a', 'aea438', 'd2c256', 'ece08a']; SL = '33301c'
GRAIN = ['.k....', 'kyk...', 'khyk..', 'khyYk.', '.khyok', '.kyYok', '..kYob', '...kob']
TIP = ['...k...', '..kyk..', '.khyYk.', '.khyok.', '.kyYok.', '..kok..']
SUNNY = dict(k='6a3418', h='fff2b4', y='fbdc74', Y='f2c048', o='dc9c2e', b='a8641e'); SHADY = dict(k='54281a', h='f8d468', y='eebc44', Y='d8982c', o='b87422', b='7c401a')
def ear(e, x, y, lean, dim=0, n=4):
    # an ear, dot by dot: fat grains in pairs, pointing up and out like a plait, every pair over the foot of the one above it. Left in the sun, right in the shade
    tone = lambda d: {k: '%02x%02x%02x' % tuple(int(v * f) for v, f in zip(rgb(c), (1 - dim, 1 - dim * 1.15, 1 - dim * .9))) for k, c in d.items()}; sun, shd = tone(SUNNY), tone(SHADY); top = y - n * 4 - 7; off = lambda yy: int(round((y - yy) * np.tan(np.radians(lean)) * 1.0))
    for k in (1, 3, 4):  # awns: straight, fine, fanning out
        yy = y - k * 4 - 7
        for sd in (-1, 1): e.dots([(int(x + sd * (4 + i * (.5 - k * .05)) + off(yy - i)), yy - i) for i in range(9)], sun['Y'] if sd < 0 else shd['Y'])
    def put(M, x0, y0, col, flip):
        for j, r in enumerate(M):
            for i, c in enumerate(r[::-1] if flip else r):
                if c != '.': e.dots([(x + x0 + i + off(y0 + j), y0 + j)], col[c])
    put(TIP, -3, top, sun, 0); e.dots([(x + off(top - i), top - i) for i in range(1, 8)], sun['y'])
    for k in range(n - 1, -1, -1): yy = y - k * 4 - 8; w = 1 if k == n - 1 else 0; put(GRAIN, 0 - w, yy, shd, 1); put(GRAIN, -6 + w, yy, sun, 0)
def draw(v=0):
    e = Easel(W, H)
    if v: far = [(15, 40, 24, 60, -17, .13), (41, 37, 31, 60, 15, .17), (29, 32, 28, 60, 2, .1)]; near = [(22, 43, 26, 60, -6, 0), (35, 47, 29, 60, 9, .04)]
    else: far = [(15, 38, 25, 60, -16, .13), (41, 39, 31, 60, 16, .17), (28, 33, 27, 60, 0, .1)]; near = [(21, 45, 26, 60, -7, 0), (35, 46, 29, 60, 8, .04)]
    for q in far: one(e, *q, 1)
    blade(e, [(25, 58), (17, 49), (11, 53)], 1); blade(e, [(30, 58), (38, 48), (45, 52)], 2)
    for q in near: one(e, *q, 0)
    blade(e, [(24, 60), (19, 55), (13, 58)], 0); blade(e, [(31, 60), (36, 55), (42, 58)], 1); return e
def one(e, hx, hy, bx, by, rot, li, far):
    Q = curve([(hx, hy), ((hx + bx) / 2 - np.sin(np.radians(rot)) * 2, (hy + by) / 2), (bx, by)]); e.dots([(int(x) + i, int(y)) for x, y in Q for i in (-1, 2)], SL); e.dots([(int(x), int(y)) for x, y in Q], ST[2 if far else 4]); e.dots([(int(x) + 1, int(y)) for x, y in Q], ST[1 if far else 2])
    x, y = Q[25]; e.dots([(int(x), int(y)), (int(x) + 1, int(y))], ST[0]); ear(e, hx, hy, rot, li)
def blade(e, P, dark):  # a dry leaf that bends over
    Q = curve(P); n = len(Q)
    for k, (x, y) in enumerate(Q): w = 1.9 * np.sin(np.pi * (k / n) ** .7) + .5; e.dots([(int(x), int(y + j)) for j in np.arange(-w - 1, w + 1.5, .8)], SL)
    for k, (x, y) in enumerate(Q): w = 1.9 * np.sin(np.pi * (k / n) ** .7) + .4; e.dots([(int(x), int(y + j)) for j in np.arange(-w, .2, .8)], ST[4 - dark]); e.dots([(int(x), int(y + j)) for j in np.arange(.4, w, .8)], ST[max(0, 2 - dark)])
if __name__ == '__main__':
    import sys; show([draw().image()], sys.argv[1], 13)
