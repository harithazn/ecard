# Coffee: branches stretched out flat in floors, wavy shining leaves, and along every branch the cherries, green, gold and red at the same time
from green import *
W, H = 58, 70
G = ['08282c', '0e4834', '186c3a', '2c9040', '5cb848', '9cd85c', 'dcf498']; GL = '051c20'
R = ['4c0818', '880e24', 'c01c28', 'e83c2c', 'fc6c40', 'ffa880', 'ffe8d0']; Y_ = ['6c3810', 'a8641c', 'dc9c2c', 'f4cc4c', 'fce87c', 'fff4b4', 'fffce4']; C = ['1c4420', '306c2c', '549838', '8cc44c', 'c0e070', 'e4f4a4', 'fcffe0']; RL = '240610'
@size(.9)
def draw(v=0):
    e = Easel(W, H); s = Side(58, v); B = ('140a0e', '54342c', '8c6048')
    L = lambda x, y, ln, a, l: lf(e, s.x(x), y, ln, ln * .36, s.a(a), s.dim(x + 7 * np.cos(np.radians(a)), l), G, GL, ('wave', 3.4, .12), .35, .54, .66, 1, .09, 4, .1)
    twig(e, s.P([(29, 70), (28, 44), (29, 10)]), 3, B)
    F = ((54, 21, 4), (36, 22, 4), (19, 15, 2))
    for y, w, d in F:
        for q in (-1, 1): [L(29 + q * w * t, y + d * t * t + 1, 13, a if q > 0 else 180 - a, -.17) for t, a in ((.35, -40), (.35, 64), (.75, -34), (.75, 58))]
    for j, (y, w, d) in enumerate(F):
        for q in (-1, 1):
            P = [(29, y - 2), (29 + q * w * .5, y - 2), (29 + q * w, y + d)]; twig(e, s.P(P), 1, B, 50); Q = curve(P, 50)
            for t, a in ((.5, -36), (1, 8), (.98, -30)): i = int(t * 49); L(Q[i][0], Q[i][1], 12.5, a if q > 0 else 180 - a, .02 - .02 * (j < 1))
            for k, t in enumerate(np.linspace(.24, .82, 3 if w > 15 else 2)):
                i = int(t * 49)
                for m_, (dx, dy) in enumerate(((-2.6, 2), (2.6, 1.6), (0, 5))): K = (R, R, Y_, R, C, R, R, Y_)[(k * 3 + m_ + j * 5 + (q > 0) * 2) % 8]; x, yy = s.x(Q[i][0]) + dx, Q[i][1] + dy; orb(e, x, yy, 3.2, K, RL, .03 - .05 * (x > 31), behind=(G, R, Y_, C), hi=0, back=0); e.at = (x, yy); e.dots([(x - 1, yy - 1), (x - 1, yy - 2)], K[6]); e.at = None
            for t, a in ((.34, 74), (.7, 62)): i = int(t * 49); L(Q[i][0], Q[i][1] + 2, 10, a if q > 0 else 180 - a, .03) if j % 2 == 0 and t > .5 else None
    for a in (-120, -58, -92): L(29, 13, 11, a, .06)
    for x, y in ((21, 15), (42, 32)): stamp(e, s.x(x), y, ['.w.w.', 'wWwWw', '.wyw.', 'wWwWw', '.w.w.'], dict(w='e8ecf0', W='ffffff', y='f4d060'))
    return e
if __name__ == '__main__': main(draw)
