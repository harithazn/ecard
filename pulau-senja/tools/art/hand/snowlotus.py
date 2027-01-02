# The snow lotus: it melts its own hole in the snow and opens in it. Petals like thin ice, rose at the root, and a warm heart
from green import *
W, H = 58, 48
G = ['1c4450', '2c6a68', '4c9480', '7cbc98', 'b0deb8', 'd8f4d8', 'f8fffc']; GL = '0e2838'
P = ['6c5494', '9c80c0', 'c8b0e0', 'e4d4f4', 'f6eefc', 'ffffff', 'ffffff']; R = ['8c3c7c', 'c068a0', 'e898c4', 'f8c0dc', 'fce0ee', 'fff4f8', 'ffffff']; PL = '3c2c64'; SN = ['7c98c8', 'a8c4e4', 'd0e4f6', 'eef8ff', 'ffffff']
def petal(e, x, y, ln, wd, a, l, R_=P): 
    m = lf(e, x, y, ln, wd, a, l, R_, PL, None, 0, .84, .56, 0, others=(G, P, R), cup=.08); t = np.radians(a); X, Y = e.grid(); u = ((X - x) * np.cos(t) + (Y - y) * np.sin(t)) / ln; inn = m & ~ring(m)
    for i, j in zip(*np.nonzero(inn & (u < .42))): k = (e.c[i, j] == [int(h[q:q + 2], 16) for h in () for q in ()]).all() if False else None; c = '%02x%02x%02x' % tuple(e.c[i, j]); e.c[i, j] = rgb(R[max(0, P.index(c) - (u[i, j] < .24))]) if c in P else e.c[i, j]
    lift(e, [(x + np.cos(t) * k * ln, y + np.sin(t) * k * ln) for k in np.linspace(.3, .86, 30)], P, 1, inn)
@size(.94)
def draw(v=0):
    e = Easel(W, H); s = Side(58, v); X, Y = e.grid()
    d = ((X - 29) / 27) ** 2 + ((Y - 39) / 8.4) ** 2; m = d < 1 + .05 * np.sin(X * .7) + .03 * np.sin(X * 1.9); e.paint(m, .86 - .09 * (Y - 37) * (Y > 37) + .05 * np.sin(X * .8), SN, [.24, .42, .62, .84], line='5c78ac'); pool = ((X - 29) / 20) ** 2 + ((Y - 39.6) / 5.2) ** 2 < 1; e.paint(pool, .66 - .12 * (Y - 39) + .1 * np.sin(X * .8 + Y), ['1c4470', '2c6c98', '5ca0c4', 'a8dcec'], [.34, .6, .85], line='7c98c8')
    for x, y, rx, ry, l in ((12, 38, 9, 3.6, .0), (46, 39, 9, 3.6, -.04), (28, 42.5, 11, 3.8, .03)): x = s.x(x); q = ((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2 < 1; q &= ~((np.abs(X - x) < .9) & (Y > y)); cast(e, q, ['1c4470', '2c6c98', '5ca0c4', 'a8dcec'], by=1); e.paint(q, .62 - .02 * (X - x) - .06 * (Y - y) + l + .1 * (np.sin(np.arctan2(Y - y, X - x) * 8) > .5), G, CUT, line=GL)
    cx, cy = s.x(29), 35
    for dx, a, ln, wd, l in ((-3, 196, 21, 5.4, -.06), (3, -16, 21, 5.4, -.10), (-3, 218, 22, 5.8, -.05), (3, -38, 22, 5.8, -.10), (-2, 242, 24, 6, -.05), (2, -62, 24, 6, -.09), (0, 270, 26, 6.4, -.07)): petal(e, cx + dx, cy, ln, wd, a, l)
    for dx, a, ln, wd, l in ((-4, 184, 18, 4.8, .0), (4, -4, 18, 4.8, -.05), (-3, 206, 19, 5.6, .03), (3, -26, 19, 5.6, -.03), (-2, 230, 20, 6, .04), (2, -50, 20, 6, -.02)): petal(e, cx + dx, cy + 2, ln, wd, a, l)
    h = ((X - cx) / 6) ** 2 + ((Y - cy + 8) / 5) ** 2 < 1; cast(e, h, P, R); e.paint(h, .7 - .05 * (X - cx) - .07 * (Y - cy + 8), ['a86c1c', 'e0a428', 'fcd44c', 'fff09c', 'fffce0'], [.3, .5, .68, .88], line='6c3c1c'); [e.dots([(cx + a, cy - 8 + b)], 'c8841c') for a, b in ((-3, 0), (0, -2), (3, 0), (-1, 2), (2, 2), (0, 0))]
    for dx, a, ln, wd, l in ((-4, 222, 12, 5.4, .06), (4, -42, 12, 5.4, .0), (-5, 190, 14, 4.6, .05), (5, -10, 14, 4.6, .0), (0, 268, 10.6, 6.6, .07)): petal(e, cx + dx, cy + 3, ln, wd, a, l)
    for x, y in ((6, 12), (50, 9), (54, 24), (16, 4), (4, 26)): stamp(e, s.x(x), y, ['.w.', 'wWw', '.w.'], dict(w='c4dcf8', W='ffffff'))
    return e
if __name__ == '__main__': main(draw)
