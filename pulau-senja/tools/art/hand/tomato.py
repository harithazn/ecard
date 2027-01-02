# A tomato plant tied to a stake. The leaves hang, cut deep like parsley; the fruit sits in trusses where a leaf leaves the stem
from flesh import *
W, H = 54, 70
G = ['0c2f34', '14493a', '24693c', '3c8c3e', '64b040', '98d04c', 'd0ec7c']; GL = '08242a'
R = ['4c0c2c', '7e142e', 'b01e2c', 'dc3428', 'f4583a', 'fc8c60', 'ffd0a8']; RL = '340820'
U = ['3c3a18', '66601c', '9a8a24', 'ccae34', 'ecca50', 'f8e488', 'fff6c8']
O = ['5a1820', '8e2c1c', 'c04a1c', 'e6742a', 'f89c40', 'fcc46c', 'ffe8b0']
B = ['3a1c20', '5e3428', '885038', 'ae7448', 'd09a5e', 'e8c084']; BL = '28101a'
def stalk(e, Q, light=0): e.dots([(x, y + 1) for x, y in Q], GL); e.dots([(x, y - 1) for x, y in Q], GL); e.dots(Q, G[3 if light < -.1 else 5])
def frond(e, P, light, s=1., n=2, seed=0.):  # one whole leaf: fat notched leaflets in pairs down a hanging stalk, one contour round all of it
    X, Y = e.grid(); Q = curve(P, 40); parts = []; stalk(e, Q[:30], light)
    def one(x, y, ln, wd, ang, l, sd):
        a = np.radians(ang); dx, dy = X - x, Y - y; u = (dx * np.cos(a) + dy * np.sin(a)) / ln; v = (-dx * np.sin(a) + dy * np.cos(a)) / wd; t = np.clip(u, 0, 1); saw = np.abs(((t * 2.2 + sd) % 1) - .5) * 2
        ed = np.sin(np.pi * t ** .62) ** .6 * (1 - .24 * saw ** 1.5); m = (u > 0) & (u < 1) & (np.abs(v) < ed); nx, ny = -np.sin(a) * np.sign(v), np.cos(a) * np.sign(v); side = -(nx * .5 + ny * .8); q = np.abs(v) / np.maximum(ed, .1); vein = np.abs(((t * 4.2 - q * .8 + sd) % 1) - .5) < .14
        parts.append((m, .5 + l + .2 * side - .08 * q * (side < 0) + .05 * q * (side > 0) + .05 * (1 - t) - .05 * (q > .8) + .10 * vein * (side < 0) * (q < .8), [(x + np.cos(a) * k * ln, y + np.sin(a) * k * ln) for k in np.linspace(.05, .76, 30)]))
    for k in range(n):
        i = int(40 * (.3 + .42 * k / max(1, n - 1))); x, y = Q[i]; tx, ty = np.array(Q[min(39, i + 2)]) - np.array(Q[i - 2]); a = np.degrees(np.arctan2(ty, tx)); z = s * (.86 + .12 * k); up = 1 if np.cos(np.radians(a)) > 0 else -1
        one(x, y, 9.5 * z, 4.6 * z, a - 66 * up, light + .05, seed + k * .3); one(x, y, 9.5 * z, 4.6 * z, a + 60 * up, light - .05, seed + k * .3 + .2)
    x, y = Q[27]; tx, ty = np.array(Q[39]) - np.array(Q[25]); one(x, y, 13.5 * s, 6 * s, np.degrees(np.arctan2(ty, tx)), light + .03, seed + .1)
    M = np.zeros((e.h, e.w), bool)
    for m, L, rib in parts:
        under = (np.roll(m, 1, 0) | np.roll(m, 1, 1)) & ~m & M; shade(e, under, G, 2); e.paint(m, L, G, [.16, .29, .42, .56, .70, .86]); lift(e, rib, G, 1, m); M |= m
    e.c[ring(M)] = rgb(GL); r2 = ring(M); up = r2 & ~np.roll(M, 1, 0) & np.roll(M, -1, 0); return M
def fruit(e, x, y, r, ramp, light=0, line=RL):
    f = grow(1.5, ball((x - r * .3, y, 0), (r * .78, r * .9, r * .9)), ball((x + r * .3, y + .1, 0), (r * .78, r * .9, r * .9))); m, N = model(W, H, f, 0, 9)
    sh = (np.roll(np.roll(m, 2, 0), 1, 1) | np.roll(m, 1, 0)) & ~m & e.a; shade(e, sh, G, 1); shade(e, sh, R, 1); shade(e, sh, O, 1)
    e.paint(m, lit(N, .14, .16) + light, ramp, [.17, .33, .50, .70, .88, .97], line=line); X, Y = e.grid(); inn = m & ~ring(m)
    back = inn & (np.hypot(X - x + 1.2, Y - y + 1.4) > r * .98) & (X > x) & (Y > y); lift(e, [(a, b) for b, a in zip(*np.nonzero(back))], ramp, 1, inn, 1)  # light thrown back up from the leaf below
    e.at = (x, y); hx, hy = int(x - r * .42), int(y - r * .3); e.dots([(hx, hy), (hx + 1, hy), (hx, hy + 1)], ramp[6]); e.dots([(hx + 1, hy - 1)], ramp[5])
    for dx, dy, c in ((0, -1, 3), (0, 0, 2), (-1, 0, 4), (1, 0, 3), (-2, 1, 4), (2, 1, 2), (-3, 0, 5), (3, 0, 3), (0, 1, 3), (0, -2, 5), (1, -2, 4)): e.at = (x, y - r * .78); e.dots([(int(x) + dx, int(y - r * .78) + dy)], G[c])
    e.at = None
def bloom(e, x, y):
    e.at = (x, y); e.dots([(x - 2, y), (x + 2, y), (x, y - 2), (x - 1, y + 2), (x + 1, y + 2)], 'e8a820'); e.dots([(x - 1, y), (x + 1, y), (x, y - 1), (x - 1, y + 1), (x + 1, y + 1), (x - 1, y - 1)], 'fcd43c'); e.dots([(x, y)], 'fff4a8'); e.dots([(x, y + 1)], 'c47818'); e.at = None
def stake(e, x0, y0, x1, y1):
    X, Y = e.grid(); t = (Y - y0) / (y1 - y0); c = x0 + (x1 - x0) * t; m = (Y > y0) & (Y < y1) & (np.abs(X - c) < 2.5); q = (X - c) / 2.5; L = .62 - .34 * q + .12 * np.sin(Y * .55 + q) * (np.sin(Y * 1.7) > -.3); e.paint(m, L, B, [.2, .36, .52, .68, .86], line=BL); k = int(x0); e.dots([(k - 1, int(y0) + 1), (k, int(y0) + 1), (k + 1, int(y0) + 1)], B[5])
def tie(e, x, y): e.dots([(x - 3, y), (x - 2, y), (x - 1, y + 1), (x, y + 1), (x + 1, y + 1), (x + 2, y), (x + 3, y)], 'f0e0b8'); e.dots([(x - 3, y + 1), (x - 1, y + 2), (x, y + 2), (x + 1, y + 2), (x + 3, y + 1)], '8c7450'); e.dots([(x + 4, y + 1), (x + 4, y + 2)], 'f0e0b8')
@size(.87)
def draw(v=0):
    e = Easel(W, H); M = lambda P: [(54 - x if v else x, y) for x, y in P]; mx = lambda x: 54 - x if v else x; dim = lambda l, x: l - .07 * (1 if mx(x) > 27 else 0)
    def leaves(F):
        for P, l, s, n, q in F: frond(e, M(P), dim(l, P[2][0]), s, n, q)
    leaves([([(27, 22), (20, 14), (11, 19)], -.2, .9, 2, .1), ([(28, 24), (36, 15), (44, 21)], -.2, .9, 2, .4), ([(27, 42), (18, 34), (9, 43)], -.2, .9, 2, .7), ([(28, 42), (38, 36), (46, 47)], -.2, .9, 2, .2), ([(28, 56), (36, 50), (43, 60)], -.18, .8, 2, .3)])
    stake(e, 27, 1, 27.4, 68); q = [(27.6 + 3.6 * np.sin(y / 7.2 + .6 + 2.6 * v), y) for y in np.arange(9, 69, .5)]; 
    for c, k in ((GL, (-1, 2)), (G[2], (1, 1)), (G[5], (0, 0))): e.dots([(x + k[0], y) for x, y in q] + [(x + k[1], y) for x, y in q], c)
    for P in ([(28, 32), (34, 28), (39, 32)], [(27, 33), (22, 29), (17, 33)], [(28, 50), (27, 47), (29, 54)]): stalk(e, curve(M(P), 30))
    tie(e, 27, 31); tie(e, 27, 51)
    leaves([([(27, 14), (20, 5), (10, 12)], .04, .86, 2, .3), ([(28, 14), (35, 6), (45, 13)], .02, .84, 2, .6), ([(26, 27), (16, 18), (6, 30)], .07, 1, 2, .2), ([(29, 29), (39, 20), (48, 32)], .02, 1, 2, .5)])
    for x, y, r, K in (((38, 36, 5.4, R), (45, 40.5, 4.8, O), (40, 45, 5.6, R))): fruit(e, mx(x), y, r, K, -.02)
    leaves([([(26, 46), (15, 40), (6, 54)], .05, .98, 2, .8), ([(29, 50), (39, 46), (48, 59)], .03, .94, 2, .1)])
    for x, y, r, K in (((11.5, 36, 5, R), (19, 37.5, 5.6, R), (14, 44, 5.6, R))): fruit(e, mx(x), y, r, K, .03)
    for x, y, r, K in (((33, 52, 5.0, O), (24.5, 53, 6, R), (30.5, 59, 5.6, R))): fruit(e, mx(x), y, r, K, .0)
    for x, y in ((34, 18), (20, 17)): bloom(e, int(mx(x)), y)
    return e
if __name__ == '__main__':
    import sys; A = [draw(0).image(), draw(1).image()]; show(A, sys.argv[1], 11)
