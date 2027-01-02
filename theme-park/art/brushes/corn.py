# Corn: a stalk with knots, long straps that rise and then fall over, two ears with the husk peeled back, the tassel on top
from flesh import *
W, H = 58, 92
G = ['12343a', '1c5040', '2f743c', '519a3c', '82bc44', 'b6d856', 'e2ee8e']; GL = '0a242c'
K = ['6a2c10', 'a05414', 'd08818', 'f0b424', 'fcd44c', 'ffec8c', 'fffcd8']; KL = '3c1610'
T = ['6a4220', '9c6c30', 'cc9c48', 'ecc870', 'fceab0']
def strap(e, P, R, by=0.):  # a long leaf: light upper side, its rib a bright line, in folds where it bends
    Q = curve(P, 60); plume(e, P, R, G, GL, by, 60, [.20, .34, .46, .58, .72, .88], 2)
def ear(e, x, y, ln, r, lean=0., light=0.):
    X, Y = e.grid(); t = np.clip((Y - y) / ln, 0, 1); c = x + lean * (t - .5); w = r * np.sin(np.pi * np.clip(.05 + t * .86, 0, 1)) ** .5; m = (Y > y) & (Y < y + ln) & (np.abs(X - c) < w); q = (X - c) / np.maximum(w, 1)
    sh = (np.roll(np.roll(m, 2, 0), 2, 1) | np.roll(m, 1, 1)) & ~m & e.a; shade(e, sh, G, 2); base = .74 - .36 * q - .25 * np.clip(q - .5, 0, 1) - .12 * (q < -.8) + light; e.paint(m, base, K, [.14, .28, .44, .62, .80, .97], line=KL); inn = m & ~ring(m)
    for j, yy in enumerate(range(int(y * Z[0]), int((y + ln) * Z[0]) + 1, 3)):  # kernels: rows of small cushions, each with a light corner and a dark seam
        for xx in range(e.w):
            k = (xx + (j % 2)) % 3
            if 0 <= yy < e.h and inn[yy, xx]: lift(e, [(xx, yy)], K, -1, inn, 1)
            for d in (1, 2):
                if yy + d < e.h and inn[yy + d, xx]:
                    if k == 2: lift(e, [(xx, yy + d)], K, -1, inn, 1)
                    elif k == 0 and d == 1: lift(e, [(xx, yy + d)], K, 1, inn, 1)
    return m
def husk(e, x, y, P, R, by=0.): plume(e, P, R, ['1c5040', '3c7c40', '6ca048', 'a0c460', 'cce08c', 'e8f0b8', 'f8f8dc'], GL, by, 30, [.18, .3, .44, .58, .72, .88], 1)
def tassel(e, x, y, v):
    for k, (dx, dy, b) in enumerate(((-13, -9, 3), (12, -10, 3), (-9, -14, 2), (8, -15, 2), (-4, -17, 1), (4, -18, 1), (0, -19, 0))):
        Q = curve([(x, y), (x + dx * .35, y + dy * .9), (x + dx, y + dy + b)], 40); e.dots([(p + 1, q + 1) for p, q in Q[8:]], T[0]); e.dots(Q, T[2])
        for i in range(10, 40, 4): p, q = Q[i]; e.dots([(p, q - 1)], T[4]); e.dots([(p - 1, q)], T[3]); e.dots([(p + 1, q)], T[1])
def draw0(v=0):
    e = Easel(W, H); mx = lambda x: 58 - x if v else x; M = lambda P: [(mx(x), y) for x, y in P]; dim = lambda P, l: l + .07 * (mx(P[-1][0]) > 29)
    def straps(F):
        for P, R, l in F: strap(e, M(P), R, dim(P, l))
    tassel(e, 29, 24, v)
    straps([([(29, 46), (20, 24), (10, 26), (5, 38)], (2.5, 3.4, 3.2, 2.2, .6), .2), ([(30, 44), (38, 22), (48, 24), (54, 36)], (2.5, 3.4, 3.2, 2.2, .6), .2), ([(30, 74), (40, 56), (50, 60), (55, 74)], (2.5, 3.6, 3.4, 2.4, .6), .2), ([(28, 76), (18, 60), (8, 62), (3, 76)], (2.5, 3.6, 3.4, 2.4, .6), .2)])
    X, Y = e.grid(); w = 2.7 + 1.1 * np.clip((Y - 30) / 60, 0, 1); m = (Y > 22) & (Y < 90) & (np.abs(X - 29.5) < w); q = (X - 29.5) / w; e.paint(m, .62 - .3 * q + .05 * np.sin(Y * .7), G, [.2, .34, .46, .58, .72, .88], line=GL)
    for y in (38, 54, 70, 82): e.dots([(27, y), (28, y), (29, y), (30, y), (31, y), (32, y)], G[5]); e.dots([(27, y + 1), (28, y + 1), (29, y + 1), (30, y + 1), (31, y + 1), (32, y + 1)], G[1])
    for dx in (-6, -3, 3, 6): e.path([(29.5 + dx * .4, 84), (29.5 + dx, 90)], '8a5a34', 1)
    straps([([(29, 36), (23, 16), (15, 15), (9, 22)], (2, 3, 2.8, 2, .6), .0), ([(30, 34), (36, 14), (44, 14), (50, 22)], (2, 3, 2.8, 2, .6), .0), ([(28, 60), (17, 40), (6, 46), (2, 60)], (2.6, 3.8, 3.8, 2.8, .7), -.02), ([(31, 58), (42, 38), (52, 44), (56, 58)], (2.6, 3.8, 3.8, 2.8, .7), .0)])
    def whole(x, y, ln, r, lean, l):
        x = mx(x); s = -1 if v else 1; lean *= s; husk(e, x, y, [(x - 1, y + ln + 4), (x - 9, y + ln - 2), (x - 9, y + ln * .42)], (2, 4, 3.6, .8), .1); husk(e, x, y, [(x + 1, y + ln + 4), (x + 9, y + ln - 2), (x + 9, y + ln * .42)], (2, 4, 3.6, .8), .16)
        for dx, dy in ((-4, -2), (4, -2), (-3, -4), (3, -5), (-1, -6), (1, -4), (0, -7)): e.path([(x - lean * .5, y + 3), (x + dx - lean * .5, y + dy)], ('7c341c', 'b85c30', 'd88048')[(dx + 9) % 3]); e.dots([(x + dx - lean * .5, y + dy)], 'f0b070')
        ear(e, x, y, ln, r, lean, l); husk(e, x, y, [(x, y + ln + 6), (x - 5, y + ln + 2), (x - 6.5, y + ln * .62)], (2.2, 4.2, 3.8, .8), -.02); husk(e, x, y, [(x + 1, y + ln + 6), (x + 5, y + ln + 2), (x + 6.5, y + ln * .66)], (2.2, 4, 3.4, .8), .1)
    whole(39, 50, 19, 5, -2, -.03); whole(19, 54, 21, 5.6, 2, .03)
    straps([([(29, 89), (23, 80), (13, 81), (8, 88)], (2.4, 3.4, 3.2, 2.2, .6), -.02), ([(31, 89), (37, 79), (46, 79), (51, 88)], (2.4, 3.2, 3, 2.1, .6), .02)]); return e
draw = size(.9)(draw0)
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(1).image()], sys.argv[1], 9)
