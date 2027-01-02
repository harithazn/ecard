# Purple yam: a climber with polished heart leaves, and at its foot the big rough root, one of them cut so that the purple shows
from green import *
W, H = 56, 88
G = ['0c3038', '165040', '247844', '3e9e48', '74c652', 'aee668', 'e4f8ac']; GL = '08222a'
B = ['24140e'.lower(), '40261c', '64402c', '8c6040', 'b08658', 'd0ac7c', 'ecd4ac']; BL = '160c10'
P = ['34106c', '54209c', '7c3cc8', 'a468e4', 'c898f6', 'e4c8ff', 'faf0ff']
@size(.88)
def draw(v=0):
    e = Easel(W, H); s = Side(56, v); pole(e, s.x(28), 1, s.x(28), 78, 2.4)
    H_ = lambda x, y, r, a, l: lf(e, s.x(x), y + 5, r * 1.35, r * .78, s.a(a), s.dim(x + 8 * np.cos(np.radians(a)), l), G, GL, None, .2, .40, .62, 1, .15, 3.0, .1)
    for q in ((26, 14, 11, 210, -.16), (30, 16, 11, -20, -.18), (26, 32, 11, 200, -.17), (30, 34, 11, -14, -.18), (26, 50, 11, 190, -.18), (30, 50, 11, -8, -.19)): H_(*q)
    for ph in (0, 3.14): vine(e, [(28.3 + 5 * np.sin(y / 5.6 + ph + v), y) for y in np.arange(9, 76, .4)], (GL, 'a0587c' if ph else G[4]))
    for q in ((26, 9, 10, 212, .05), (30, 6, 9.4, -62, .02), (24, 21, 11.4, 186, .03), (32, 23, 11.4, 2, .0), (25, 36, 11.6, 172, .02), (31, 39, 11.6, 14, -.02), (27, 27, 11.4, 120, .07), (29, 44, 11.4, 70, .03), (25, 49, 10.6, 156, .0), (32, 54, 10, 24, -.03), (28, 14, 10.6, 78, .05)): H_(*q)
    earth(e, 3, 53, 81, 9, 3)
    def rough(x, y, rx, ry, a, l, n):  # bark like an old tree, short hairs below
        f = grow(3, ball((x, y, 0), (rx, ry, ry), a), ball((x - rx * .45 * s.s, y + ry * .2, 1), (rx * .55, ry * .72, ry * .8)), ball((x + rx * .4 * s.s, y - ry * .24, 0), (rx * .6, ry * .84, ry * .9))); m = orb(e, x, y, ry, B, BL, l, behind=(G, EARTH, WOOD, B), f=f, tall=14, hi=0); inn = m & ~ring(m); rng = np.random.default_rng(n)
        for _ in range(int(rx * 2.4)): p, q = x + rng.uniform(-.9, .9) * rx, y + rng.uniform(-.8, .8) * ry; d = int(rng.choice((-1, -1, 1))); lift(e, [(p, q), (p + 1, q), (p + 2, q + (rng.random() < .5))], B, d, inn)
        for k in np.linspace(-.8, .8, 6): e.dots([(x + k * rx, y + ry * np.sqrt(1 - k * k) + .6), (x + k * rx - 1, y + ry * np.sqrt(1 - k * k) + 1.6)], B[4])
    rough(s.x(17), 73, 12, 7.6, 10 * s.s, .03, 5)
    x, y = s.x(40), 73; rough(x + 1.5 * s.s, y, 10.4, 8.8, 0, -.05, 8); X, Y = e.grid(); cx, cy = x - 1.8 * s.s, y + .6; d = np.hypot((X - cx) / 7.4, (Y - cy) / 7.2); e.paint(d < 1.12, 0 * X + .9, B, line=BL); m = d < 1; e.paint(m, .60 - .22 * d - .02 * (X - cx) - .03 * (Y - cy), P, [.16, .28, .40, .52, .66, .84], line=B[5]); inn = d < .86
    for k in range(3, 30): a = k * 2.4; r = .176 * np.sqrt(k); lift(e, [(cx + np.cos(a) * r * 7, cy + np.sin(a) * r * 7)], P, 2 if k % 3 else -2, inn)
    e.dots([(cx, cy), (cx - 1, cy)], P[5]); H_(27, 58, 8, 150, .04); H_(29, 58, 8, 30, .0); return e
if __name__ == '__main__': main(draw)
