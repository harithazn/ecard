# Rice, ready: a tuft of thin blades out of wet ground, and the ears so full that they hang over like drops
from green import *
W, H = 56, 56
G = ['1a3c34', '2c5c38', '48803a', '74a83c', 'aacc48', 'd6e66c', 'f4f8ac']; GL = '102a28'
K = ['7a3c18', 'ac6420', 'd8922c', 'f0bc44', 'fcdc70', 'fff2ac', 'fffce0']; KL = '4a2014'
def blade(e, P, w, by): plume(e, P, (w, w, w * .8, .4), G, GL, by, 40, [.18, .32, .46, .60, .74, .90], 1)
def ear(e, P, light, n=10):  # grains in two rows along a bowed stalk, each a fat drop: dark under, light on its shoulder
    Q = curve(P, 100); M = np.zeros((e.h, e.w), bool); e.dots(Q, 'b8a848'); e.dots([(x + 1, y) for x, y in Q[:50]], GL)
    for k in range(n):
        i = 42 + int(56 * k / (n - 1)); x, y = Q[i]; t = np.array(Q[min(99, i + 3)]) - np.array(Q[i - 3]); a = np.degrees(np.arctan2(t[1], t[0]))
        for s in (-1, 1): z = 1 - .3 * (k / (n - 1)) ** 2; M |= lf(e, x, y, 5.6 * z, 2.3 * z, a + s * 30, light + .04 + .08 * (s * (1 if np.cos(np.radians(a)) > 0 else -1) < 0) - .02 * k / n, K, K[2], None, 0, .7, .55, 0, over=True, others=(G,)); tx, ty = x + np.cos(np.radians(a + s * 34)) * 5 * z, y + np.sin(np.radians(a + s * 34)) * 5 * z; lift(e, [(tx, ty), (tx, ty + 1)], K, -2); lift(e, [(x + np.cos(np.radians(a + s * 34)) * 2.4, y + np.sin(np.radians(a + s * 34)) * 2.4)], K, 1)
    o = (np.roll(M, 1, 0) | np.roll(M, -1, 0) | np.roll(M, 1, 1) | np.roll(M, -1, 1)) & ~M; e.c[o] = rgb(KL); e.a |= o
@size(.94)
def draw(v=0):
    e = Easel(W, H); s = Side(56, v); B = lambda P, w, l: blade(e, s.P(P), w, l + .07 * (s.x(P[-1][0]) > 29))
    X, Y = e.grid(); m = ((X - 28) / 19) ** 2 + ((Y - 51.5) / 3.6) ** 2 < 1; e.paint(m, .5 - .1 * (Y - 51) + .12 * np.sin(X * .9 + Y), ['1c3a4c', '2c5a6c', '4a8a94', '86c0bc'], [.3, .55, .8], line='14202c'); e.dots([(14, 51), (15, 51), (16, 51), (36, 53), (37, 53), (38, 53), (40, 50), (41, 50)], 'd8f4ec')
    for P, w, l in (([(26, 52), (20, 26), (11, 14)], 1.9, .2), ([(30, 52), (37, 26), (45, 13)], 1.9, .2), ([(28, 52), (27, 24), (23, 6)], 2, .18), ([(27, 52), (14, 34), (3, 32)], 1.9, .16), ([(30, 52), (43, 34), (54, 33)], 1.9, .16), ([(29, 52), (32, 22), (37, 7)], 1.9, .2)): B(P, w, l)
    ear(e, s.P([(29, 48), (33, 12), (42, 3), (49, 20)]), s.dim(45, -.06)); ear(e, s.P([(27, 48), (22, 12), (14, 4), (7, 19)]), s.dim(10, -.02))
    for P, w, l in (([(26, 52), (18, 36), (6, 24)], 2, .04), ([(31, 52), (39, 36), (51, 23)], 2, .04), ([(28, 52), (24, 32), (17, 20)], 2.1, .0), ([(29, 52), (33, 32), (40, 20)], 2.1, .02)): B(P, w, l)
    ear(e, s.P([(28, 50), (27, 10), (33, 2), (36, 22)]), s.dim(34, .02)); ear(e, s.P([(27, 50), (21, 22), (17, 14), (15, 33)]), s.dim(16, .06), 8); ear(e, s.P([(30, 50), (38, 24), (43, 17), (45, 36)]), s.dim(44, .0), 8)
    for P, w, l in (([(27, 53), (20, 42), (11, 38)], 2, -.06), ([(30, 53), (37, 42), (47, 39)], 2, -.04), ([(28, 53), (26, 40), (28, 30)], 2.1, -.08), ([(28, 53), (23, 44), (21, 34)], 1.9, -.03), ([(30, 53), (34, 44), (36, 36)], 1.9, -.02)): B(P, w, l)
    return e
if __name__ == '__main__': main(draw)
