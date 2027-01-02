# Vanilla: an orchid that climbs a mossy post, thick waxy leaves left and right, one cream flower, and the long pods in bunches
from green import *
W, H = 52, 80
G = ['0c3238', '17503f', '287648', '469c50', '7cc658', 'b6e470', 'e8f8b4']; GL = '08212a'
K = ['20321c', '3c5424', '64802c', '94a83c', 'c4cc5c', 'e8e894', 'fbfbd0']; D = ['180c0c', '34181a', '542a22', '7c442c', 'a86a40', 'd09a68', 'f0cca0']; KL = '120c10'
def pod(e, x, y, ln, sw, R, l):
    Q = curve([(x, y), (x + sw * .1, y + ln * .5), (x + sw, y + ln)], 70); X, Y = e.grid(); M = np.stack([np.hypot(X - a, Y - b) for a, b in Q], -1); i = M.argmin(-1); w = 1.9 * np.interp(i / 69, [0, .1, .85, 1], [.6, 1, .95, .6]); m = M.min(-1) < w; q = (X - np.array(Q)[i][..., 0]) / w; cast(e, m, G, K, D, by=1, dy=1); e.paint(m, .64 - .36 * q + l, R, CUT, line=KL); inn = m & ~ring(m); lift(e, [(a - .5, b) for a, b in Q[10:46]], R, 1, inn)
def orchid(e, x, y, z):
    C = ['7c8c3c', 'a8b45c', 'd4d890', 'eef0c0', 'fbfbe4', 'ffffff', 'ffffff']
    for a, ln, w in ((-90, 12, 2.8), (-148, 11.6, 2.6), (-32, 11.6, 2.6), (158, 10.6, 2.7), (22, 10.6, 2.7)): lf(e, x, y, ln * z, w * z, a, .04 - .06 * (abs(a) < 60), C, '4c5424', None, .1, .6, .66, 1, others=(G, K))
    lf(e, x, y - 1, 11 * z, 5 * z, 90, .04, ['8c5c14', 'bc8420', 'e4b038', 'f8d464', 'fdeea0', 'fffad8', 'ffffff'], '5c3810', ('wave', 2.4, .16), 0, .7, .5, 1, others=(C,)); e.dots([(x - 1, y + 4 * z), (x, y + 4 * z), (x + 1, y + 4 * z), (x, y + 5 * z)], 'b45c20'); e.dots([(x, y)], '7c3c14')
@size(.9)
def draw(v=0):
    e = Easel(W, H); s = Side(52, v); pole(e, s.x(26), 2, s.x(26), 79, 3.4, ['20281c', '3c3c28', '645c3c', '8c8054', 'b0a470', 'd4ca94'], '141a18')
    for x, y in ((24, 20), (27, 34), (25, 51), (28, 63), (24, 72)): e.dots([(x + a, y + b) for a, b in ((0, 0), (1, 0), (0, 1), (-1, 1), (1, 1), (0, 2))], '5c8c34'); e.dots([(x, y), (x - 1, y + 1)], '9cc84c')
    q = [(26.3 + 4.6 * np.sin(y / 7.4 + v * 2), y) for y in np.arange(6, 78, .4)]; twig(e, q, 2, (GL, G[2], G[4]), raw=1)
    L = lambda x, y, ln, a, l, w=.36: lf(e, s.x(x), y, ln, ln * w, s.a(a), s.dim(x + 8 * np.cos(np.radians(a)), l), G, GL, None, .42, .62, .58, 1, .0)
    for q in ((25, 16, 15, 212, -.14), (28, 24, 15, -24, -.16), (25, 42, 15, 206, -.15), (28, 48, 15, -20, -.17), (25, 66, 14, 196, -.15), (28, 70, 14, -14, -.17)): L(*q)
    for x, y, ln, sw, R, l in ((33, 32, 27, 3, K, -.08), (18, 50, 24, -2, K, -.02)): pod(e, s.x(x), y, ln, sw * s.s, R, l)
    for q in ((25, 14, 15, 218, .04), (28, 13, 15, -36, .02), (24, 27, 16, 198, .03), (29, 33, 16, -8, .0), (24, 55, 15, 190, .01), (29, 59, 15, -4, -.02), (26, 11, 11, -100, .06)): L(*q)
    for x, y, ln, sw, R, l in ((11, 34, 30, -3, K, .03), (15, 34, 34, -1, D, .04), (19.5, 34, 30, 1, K, .03), (35, 38, 31, -1, D, .0), (39, 38, 34, 1, K, .0), (43, 38, 29, 3, K, -.03)): pod(e, s.x(x), y, ln, sw * s.s, R, l)
    L(23, 32, 12, 172, .06); L(30, 37, 12, 6, .03); orchid(e, s.x(34), 17, 1.0); return e
if __name__ == '__main__': main(draw)
