from flesh import *
W, H = 50, 42
G = ['0b3438', '0f4a3c', '187042', '2f9440', '5dbb3c', '9ada4c', 'd2f07a']; GL = '082830'
B = ['56102c', '861830', 'b41e30', 'da3232', 'f0544a', 'fb8a72', 'ffc4a8']; BL = '3c0a24'
def leaflet(e, cx, cy, ln, wd, ang, light, seed=0, flat=.86):
    Y, X = np.mgrid[0:H, 0:W] + .5; a = np.radians(ang); dx, dy = X - cx, (Y - cy) / flat; u = (dx * np.cos(a) + dy * np.sin(a)) / ln; v = (-dx * np.sin(a) + dy * np.cos(a)) / wd; t = np.clip(u, 0, 1); saw = (t * 5.5 + seed) % 1; ed = np.sin(np.pi * t ** .62) ** .7 * (1 - .17 * saw); m = (u > 0) & (u < 1) & (np.abs(v) < ed)
    sidelight = (np.sin(a) * .55 - np.cos(a) * .75) * -np.sign(v) * -1; fold = np.abs(v) / np.maximum(ed, .1); rib = np.cos((t * 5.5 - fold * 1.1 + seed) * 2 * np.pi); L = .5 + light + .13 * sidelight - .1 * fold * (sidelight < 0) + .07 * fold * (sidelight > 0) + .07 * rib + .05 * (1 - t); e.paint(m, L, G, [.2, .32, .44, .56, .68, .82], line=GL)
    lift(e, [(cx + np.cos(a) * k * ln, cy + np.sin(a) * k * ln * flat) for k in np.linspace(.04, .82, 40)], G, 2, m & ~ring(m)); return m
def trefoil(e, x, y, r, ang, light, seed=0, over=None):
    for d, s in ((-62, .9), (62, .9), (0, 1.06)):
        if over is not None: p = Easel(W, H); mm = leaflet(p, x, y, r * s, r * .46 * s, ang + d, 0, seed); shade(e, (np.roll(mm, 2, 0) | np.roll(np.roll(mm, 1, 0), 1, 1)) & ~mm & e.a, B, 2); shade(e, (np.roll(mm, 2, 0) | np.roll(np.roll(mm, 1, 0), 1, 1)) & ~mm & e.a, G, 1)
        leaflet(e, x, y, r * s, r * .46 * s, ang + d, light - (.05 if d > 0 else -.02), seed + d * .01)
def berry(e, x, y, s, rot, light=0):
    Y, X = np.mgrid[0:H, 0:W] + .5; f = grow(3.2 * s, ball((x, y, 0), (5.2 * s, 4.8 * s, 5 * s)), ball((x - np.sin(np.radians(rot)) * 3.8 * s, y + 4.4 * s, 0), (2.7 * s, 3.2 * s, 3 * s))); m, N = model(W, H, f, 0, 9); sh = np.roll(np.roll(m, 1, 0), 2, 1) | np.roll(m, 1, 1); shade(e, sh & ~m & e.a, G, 2); L = lit(N, .16, .14) + light; e.paint(m, L, B, [.18, .32, .46, .62, .78, .94], line=BL); inn = thin(m, 1)
    for j in range(-4, 5):
        for i in range(-3, 4):
            px, py = int(x + (i + (j % 2) * .5) * 2.9 * s), int(y + j * 2.15 * s + .5)
            if 0 <= px < W and 1 <= py < H and inn[py, px] and inn[min(H - 1, py + 1), px]: e.c[py, px] = rgb('ffe08a' if L[py, px] > .4 else 'd08a4a'); e.c[py - 1, px] = np.maximum(0, (e.c[py - 1, px] * .74)).astype(int) if inn[py - 1, px] else e.c[py - 1, px]
    hx, hy = int(x - 2 * s), int(y - 1.4 * s); e.dots([(hx - 1, hy), (hx, hy - 1), (hx - 1, hy + 1)], 'fff0e0')
    for k, (dx, dy, c) in enumerate(((-4, -3, 3), (-2, -5, 5), (0, -3, 4), (1, -5, 4), (3, -3, 2), (-3, -4, 4), (2, -4, 3), (-1, -4, 5), (0, -4, 4), (0, -5, 5), (-1, -5, 4), (-2, -4, 4), (-1, -2, 3), (4, -4, 1), (-5, -4, 2), (1, -4, 3))): e.dots([(int(x + dx * s), int(y + dy * s + .5))], G[c])
def flower(e, x, y):
    for dx, dy in ((0, -3), (3, -1), (2, 2), (-2, 2), (-3, -1)): e.dots([(x + dx + i, y + dy + j) for i in (-1, 0, 1) for j in (-1, 0, 1) if abs(i) + abs(j) < 2], 'fff8ee'); e.dots([(x + dx, y + dy + 1)], 'd8cbe0')
    e.dots([(x - 1, y - 1), (x, y - 1), (x + 1, y - 1), (x - 1, y), (x, y), (x + 1, y), (x, y + 1)], 'f4bc2c'); e.dots([(x, y - 1), (x - 1, y - 1)], 'ffe88a'); e.dots([(x + 1, y + 1), (x - 1, y + 1)], 'b87a1c')
def draw(v=0):
    e = Easel(W, H); mx = lambda x: 25 + ((50 - x if v else x) - 25) * .86; my = lambda y: 38 + (y - 38) * .86; ma = lambda a: 180 - a if v else a; T = lambda x, y, r, *a: trefoil(e, mx(50 - x if v else x), my(y), r * .84, *a); B_ = lambda x, y, *a: berry(e, mx(50 - x if v else x), my(y), *a)
    for x, y, r, a, l, s in ((18, 18, 13, -122, -.1, .1), (32, 18, 13, -58, -.17, .5), (25, 15 - v, 12.5, -92 + 9 * v, -.06, .3 + .2 * v)): T(x, y, r, a, l, s)
    T(14 - v, 23 - v, 13, 172 + 8 * v, .02, .2, 1); T(36 + v, 23 + v, 13, 6, -.1, .7, 1)
    bush = (((np.mgrid[0:H, 0:W][1] - 25) / 11.) ** 2 + ((np.mgrid[0:H, 0:W][0] - 22) / 6.) ** 2 < 1) & ~e.a; e.c[bush] = rgb(G[0]); e.a |= bush  # no hole in the middle of a bush
    if v: B_(11, 29, .92, -12, .02); B_(38.5, 30.5, 1.08, 9, -.03); T(25, 19, 11, 96, .08, .1, 1); B_(20, 31.5, 1.06, -6, .05); B_(29.5, 32.5, .88, 8, -.02); flower(e, 25, 14); flower(e, 36, 20)
    else: B_(38, 29.5, 1, 12, -.05); B_(12, 30.5, 1.05, -8, .03); T(25, 18.5, 11, 92, .08, .4, 1); B_(25, 31.5, 1.14, 4, .04); flower(e, 32, 17); flower(e, 17, 17)
    return e
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(1).image()], sys.argv[1], 12)
