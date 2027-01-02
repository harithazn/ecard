# The first plant there ever was. White bark with old letters in it, every leaf another kind of leaf, and fruit with a small green light that goes round inside
from green import *
W, H = 68, 84
A = ['0c3c44', '146458', '229070', '48bc88', '84e0a8', 'c0f8cc', 'f0fff0']; AL = '06242e'; Y_ = ['5c5014', '8c8020', 'bcb434', 'e0dc5c', 'f4f494', 'fcfcc8', 'ffffff']; R_ = ['5c1c4c', '8c3470', 'bc5494', 'e080b4', 'f4acd0', 'fcd4e8', 'ffffff']; B_ = ['1c3c74', '2c60a4', '4c8cd0', '7cb8ec', 'b0dcfc', 'dcf4ff', 'ffffff']
F = ['0c4c4c', '188468', '38c08c', '7cf0b0', 'c4ffd8', 'f0fff4', 'ffffff']; W_ = ['5c6c84', '94a4b4', 'c8d0d4', 'ecece4', 'ffffff', 'ffffff']
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(68, v); X, Y = e.grid()
    K = {'a': lambda x, y, l, t, d: lf(e, x, y, l, l * .42, t, d, A, AL, None, .25, .5, .64, 1, .08, 3, .1, others=(Y_, R_, B_, W_)), 'b': lambda x, y, l, t, d: broad(e, x, y, l * .8, t, A, AL, .86, 5, .34, d, e.a.copy(), A, True, A[6], .04, 1),
         'c': lambda x, y, l, t, d: [lf(e, x + np.cos(np.radians(t)) * k * l * .5, y + np.sin(np.radians(t)) * k * l * .5, l * .56, l * .2, t + q, d + .03 * (q < 0), Y_, '302c0c', None, .1, .5, .6, 1, others=(A, R_, B_)) for k in (.1, .8) for q in (-60, 60)] + [lf(e, x + np.cos(np.radians(t)) * l * .5, y + np.sin(np.radians(t)) * l * .5, l * .6, l * .22, t, d, Y_, '302c0c', None, .1, .5, .6, 1, others=(A, R_, B_))],
         'd': lambda x, y, l, t, d: lf(e, x, y, l, l * .5, t, d, R_, '300c2c', ('saw', 5, .16), .25, .5, .6, 1, .1, 3, .1, others=(A, Y_, B_)), 'e': lambda x, y, l, t, d: lf(e, x, y, l * 1.1, l * .26, t, d, B_, '0c1c40', None, .6, .5, .6, 1, others=(A, R_, Y_))}
    def leaves(Q):
        for k, x, y, l, t, d in Q: K[k](s.x(x), y, l, s.a(t), s.dim(x + 6 * np.cos(np.radians(t)), d))
    leaves((('a', 22, 26, 17, 206, -.17), ('b', 46, 26, 16, -24, -.19), ('a', 34, 18, 17, -92, -.15), ('a', 18, 38, 16, 176, -.19), ('b', 50, 38, 15, 6, -.2), ('a', 28, 34, 15, 100, -.2), ('a', 40, 34, 15, 76, -.2)))
    c = s.x(34) + s.s * 1.6 * np.sin(Y / 9); w = 3.6 + 2.6 * np.clip((Y - 62) / 20, 0, 1) ** 2 * 2; m = (Y > 26) & (Y < 82) & (np.abs(X - c) < w); q = (X - c) / w; e.paint(m, .66 - .36 * q + .10 * np.sin(Y * .6 + q * 2), W_, [.2, .36, .52, .7, .88], line='1c2c44')
    for P in ([(34, 52), (24, 42), (13, 34)], [(34, 50), (45, 40), (56, 32)], [(34, 40), (28, 26), (22, 16)], [(34, 38), (41, 24), (46, 14)]): twig(e, s.P(P), 2, ('1c2c44', W_[2], W_[4]))
    for y, sh in ((56, ((0, 0), (1, 1), (0, 2), (2, 2))), (62, ((1, 0), (0, 1), (2, 1), (1, 2))), (68, ((0, 0), (2, 0), (1, 1), (1, 2), (1, 3)))): x0 = s.x(34) + s.s * 1.6 * np.sin(y / 9) - 1; e.at = (x0, y); e.dots([(x0 + a, y + b) for a, b in sh], '48d89c'); e.at = None
    leaves((('c', 14, 28, 17, 200, .0), ('d', 54, 27, 15, -16, -.01), ('b', 20, 16, 15, 226, .04), ('a', 48, 14, 16, -44, .02), ('e', 30, 13, 16, 250, .05), ('a', 38, 12, 15, -74, .05), ('d', 10, 40, 13, 168, .0), ('c', 57, 39, 14, 10, -.02), ('e', 58, 46, 12, 40, -.03), ('a', 12, 46, 12, 140, .0)))
    def fruit(x, y, r, l):
        f = grow(3, ball((x, y, 0), (r, r * 1.02, r)), ball((x, y + r * .7, 0), (r * .36, r * .6, r * .36))); orb(e, x, y, r, F, '062c34', 0, behind=(A, Y_, R_, B_, W_), f=f, hi=0, back=0); m = (np.hypot(X - x, Y - y) < r * 1.02) | (((X - x) / (r * .4)) ** 2 + ((Y - y - r * .8) / (r * .5)) ** 2 < 1); d = np.hypot(X - x + .1 * r, Y - y + .05 * r) / r; e.paint(m & e.a & ~ring(m), .98 - .66 * d + l, F, [.18, .34, .5, .68, .84, .95]); inn = m & ~ring(m); lift(e, [(x + np.cos(t) * r * (.15 + .09 * t), y + np.sin(t) * r * (.15 + .09 * t)) for t in np.linspace(0, 6.6, 50)], F, -2, inn); e.at = (x, y - r); e.dots([(x, y - r - q) for q in range(3)], W_[2]); e.dots([(x - r * .5, y - r * .5)], 'ffffff'); e.at = None
    fruit(s.x(17), 44, 6.6, .02); fruit(s.x(51), 43, 6.6, .0); fruit(s.x(34), 27, 7, .03); fruit(s.x(25.5), 54, 6, .02); fruit(s.x(43), 54, 6, .0)
    leaves((('a', 26, 26, 13, 168, .07), ('d', 42, 26, 12.5, 14, .04), ('a', 29, 38, 12, 130, .07), ('c', 40, 38, 12, 40, .04), ('b', 34, 18, 12, 88, .09)))
    for x, y, c_ in ((5, 20, 'c4ffd8'), (62, 18, 'fcfcc8'), (8, 62, 'fcd4e8'), (60, 62, 'c4ffd8'), (22, 68, 'dcf4ff')): stamp(e, s.x(x), y, ['.w.', 'wWw', '.w.'], dict(w=c_, W='ffffff'))
    for x, h in ((25, 6), (43, 5), (29, 4)): e.path([(s.x(x), 82), (s.x(x) - 1, 82 - h)], A[3]); e.dots([(s.x(x) - 1, 82 - h)], A[5])
    return e
if __name__ == '__main__': main(draw)
