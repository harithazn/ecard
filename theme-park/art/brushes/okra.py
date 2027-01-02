# Okra: pods that stand up instead of hanging, with five ribs, and a pale yellow flower with a dark red heart
from green import *
W, H = 54, 76
G = ['0c3236', '18543e', '2c7a42', '4a9e48', '82c852', 'b8e26a', 'e8f6ac']; GL = '08232a'
K = ['163c20', '2a642a', '4a9034', '7cb840', 'b0da58', 'def28c', 'fbffd8']; KL = '0c2820'
Y_ = ['a86820', 'd89c34', 'f0c858', 'fae48c', 'fff4b8', 'fffcdc', 'ffffff']; YL = '6c3c1c'
def pod(e, x, y, ln, r, a, l):
    t = np.radians(a); ca, sa = np.cos(t), np.sin(t); X, Y = e.grid(); u = ((X - x) * ca + (Y - y) * sa) / ln; w = -(X - x) * sa + (Y - y) * ca; R = r * np.interp(u, [0, .12, .4, .85, 1], [.75, 1, .92, .34, .1]); m = (u > 0) & (u < 1) & (np.abs(w) < R); q = w / np.maximum(R, .6) * (1 if -sa * .5 + ca * .2 > -.2 else 1); q = q * (1 if sa < 0 else -1); cast(e, m, G, K, by=2, dy=1); e.paint(m, .62 - .34 * q + l - .07 * (np.abs(((q + 1) * 1.6) % 1 - .5) < .16), K, CUT, line=KL); inn = m & ~ring(m); lift(e, [(x + ca * k * ln + sa * r * .34, y + sa * k * ln - ca * r * .34) for k in np.linspace(.12, .7, 40)], K, 1, inn)
    e.at = (x, y); e.dots([(x - 2, y), (x - 1, y), (x, y), (x + 1, y), (x + 2, y), (x - 1, y + 1), (x, y + 1), (x + 1, y + 1)], G[2]); e.dots([(x - 2, y), (x - 1, y)], G[5]); e.at = None
def flower(e, x, y, z):
    for k, a in enumerate((200, -20, 128, 52, 270)): lf(e, x, y, 10.5 * z, 5.4 * z, a, .02 - .05 * (a in (-20, 52)), Y_, YL, ('wave', 1.5, .08), .05, .7, .46, 1, others=(G, K), cup=-.05)
    X, Y = e.grid(); m = np.hypot(X - x, Y - y) < 3.6 * z; e.paint(m, .6 - .06 * (X - x) - .08 * (Y - y), ['3c0818', '5e1024', '8c1c34', 'b43850'], [.3, .5, .7]); stamp(e, x, y, ['.Y.', 'YyY', '.o.'], dict(Y='ffe884', y='f8c840', o='c88c24'))
@size(.88)
def draw(v=0):
    e = Easel(W, H); s = Side(54, v); twig(e, s.P([(27, 76), (26, 54), (29, 34), (27, 10)]), 3, (GL, '5c3c34', '9c7c58')); 
    def hand(x0, y0, x, y, r, a, l):  # a broad leaf cut into five, its stalk red
        x, x0 = s.x(x), s.x(x0); twig(e, [(x0, y0), ((x + x0) / 2, min(y, y0) - 1), (x, y)], 1, (GL, G[3], 'b06c58'), 40); broad(e, x, y, r, s.a(a), G, GL, .84, 5, .42, s.dim(x, l), e.a.copy(), G, True, G[5], .03, 1)
    for q in ((28, 46, 17, 44, 11, 176, -.17), (28, 44, 40, 42, 11, 4, -.18), (27, 26, 19, 26, 10, 190, -.16), (28, 26, 37, 24, 10, -6, -.17)): hand(*q)
    for x, y, ln, r, a, l in ((19, 33, 20, 3.9, -102, -.03), (37, 32, 20, 3.9, -76, -.07), (28, 19, 17, 3.7, -86, .0)): pod(e, s.x(x), y, ln, r, s.a(a), l)
    for q in ((27, 56, 13, 54, 12.5, 160, .0), (28, 54, 42, 53, 12.5, 20, -.01), (27, 38, 13, 37, 11.5, 172, .03), (28, 36, 42, 36, 11.5, 6, .0)): hand(*q)
    for x, y, ln, r, a, l in ((21.5, 52, 24, 4.6, -98, .04), (34, 50, 24, 4.6, -80, .0), (28, 62, 23, 4.8, -91, .03)): pod(e, s.x(x), y, ln, r, s.a(a), l)
    hand(27, 70, 17, 65, 11, 160, .02); hand(28, 70, 38, 66, 11, 20, -.02); flower(e, s.x(39), 14, 1.0); return e
if __name__ == '__main__': main(draw)
