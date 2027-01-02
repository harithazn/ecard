# A pineapple in its nest of sword leaves: blue-green with a pale bloom, red at the heart, a saw along each edge; every eye of the fruit has its own light
from flesh import *
W, H = 60, 66
G = ['10303e', '1c5454', '2c7c60', '4ca270', '82c888', 'b8e4a8', 'e6f8d0']; GL = '08222c'
C = ['123c34', '1c6038', '34883c', '62b444', '9ed856', 'd2f07c', 'f2fcc0']
F = ['541c1c', '8c3a1c', 'c06420', 'e49428', 'f8c040', 'fce074', 'fff6c0']; FL = '381018'
def sword(e, P, R, by=0., ramp=G, saw=True, tip='b8603c'):
    plume(e, P, R, ramp, GL, by, 60, [.18, .31, .45, .59, .74, .90], 1); Q = curve(P, 60); w = np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(R)), R)
    if saw:
        for i in range(8, 54, 5):
            t = np.array(Q[i + 1]) - np.array(Q[i - 1]); t = t / np.hypot(*t)
            for s in (-1, 1): x, y = Q[i][0] - t[1] * s * (w[i] + .5), Q[i][1] + t[0] * s * (w[i] + .5); e.dots([(x, y)], ramp[5] if s * -t[0] > 0 and by < .1 else ramp[0])
    if tip: e.dots(Q[-3:], tip)
def fruit(e, x, y, r, ln):
    f = grow(5, ball((x, y + ln * .3, 0), (r * .9, ln * .34, r * .9)), ball((x, y + ln * .64, 0), (r, ln * .36, r))); m, N = model(W, H, f, 0, 15); L = lit(N, .1, .12); e.paint(m, L, F, [.14, .3, .46, .64, .82, .96], line=FL); inn = m & ~ring(m); X, Y = e.grid(); z = np.sqrt(np.clip(1 - ((X - x) / (r + .6)) ** 2, .05, 1)); u = np.arcsin(np.clip((X - x) / (r + .6), -1, 1)) * r * .95; v_ = Y - y
    a, b = (u / 2.9 + v_ / 3.3) / 2 * 1.16, (u / 2.9 - v_ / 3.3) / 2 * 1.16; fa, fb = a - np.round(a), b - np.round(b); seam = (np.abs(np.abs(fa) - .5) < .11) | (np.abs(np.abs(fb) - .5) < .11); q = lambda c: [(j, i) for i, j in zip(*np.nonzero(c & inn))]
    lift(e, q(seam), F, -2, inn, 1); up, mid = fa - fb, np.hypot(fa, fb); lift(e, q(~seam & (up < -.28)), F, 1, inn, 1); lift(e, q(~seam & (up > .34)), F, -1, inn, 1)
    for i, j in zip(*np.nonzero(inn & (mid < .13))): e.c[i, j] = rgb('7a4420' if L[i, j] < .55 else 'a86a28')
@size(.9)
def draw(v=0):
    e = Easel(W, H); mx = lambda x: 60 - x if v else x; M = lambda P: [(mx(x), y) for x, y in P]
    def S_(F_):
        for P, R, l in F_: sword(e, M(P), R, l + .09 * (mx(P[-1][0]) > 30))
    S_([([(30, 58), (20, 36), (11, 26)], (3.6, 3.6, 2.6, .7), .18), ([(30, 58), (40, 36), (49, 25)], (3.6, 3.6, 2.6, .7), .18), ([(28, 60), (15, 44), (5, 42)], (3.6, 3.8, 2.8, .7), .12), ([(32, 60), (45, 44), (55, 42)], (3.6, 3.8, 2.8, .7), .12)])
    for P, R, l in (([(30, 26), (23, 15), (17, 12)], (2.2, 2.2, 1.6, .5), .14), ([(30, 26), (37, 15), (43, 12)], (2.2, 2.2, 1.6, .5), .2), ([(30, 26), (25, 10), (21, 3)], (2.2, 2.4, 1.7, .5), .06), ([(30, 26), (35, 10), (39, 3)], (2.2, 2.4, 1.7, .5), .12), ([(30, 26), (31, 9), (30, 0)], (2.4, 2.8, 1.8, .5), .02)): sword(e, M(P), R, l, C, False, None)
    for P, R, l in (([(29, 27), (22, 21), (18, 21)], (2.2, 2.2, 1.5, .5), -.02), ([(31, 27), (38, 21), (42, 21)], (2.2, 2.2, 1.5, .5), .08), ([(30, 28), (27, 16), (26, 9)], (2.4, 2.6, 1.7, .5), -.06), ([(31, 28), (34, 17), (35, 11)], (2.4, 2.4, 1.6, .5), .04)): sword(e, M(P), R, l, C, False, None)
    fruit(e, 30, 24, 9.6, 27)
    S_([([(27, 62), (15, 52), (7, 34)], (3.6, 4, 2.9, .7), .0), ([(33, 62), (45, 52), (53, 35)], (3.6, 4, 2.9, .7), .0), ([(26, 63), (13, 55), (4, 58)], (3.4, 3.8, 2.8, .7), -.02), ([(34, 63), (47, 55), (56, 59)], (3.4, 3.8, 2.8, .7), .0), ([(28, 64), (20, 54), (18, 43)], (3.4, 3.8, 2.7, .7), -.04), ([(32, 64), (41, 55), (43, 44)], (3.4, 3.8, 2.7, .7), .0), ([(29, 65), (25, 57), (33, 47)], (3.4, 3.8, 2.7, .7), -.05)]); return e
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(1).image()], sys.argv[1], 11)
