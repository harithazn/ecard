# The candy cloud: a striped sugar stalk with a curl at the foot, and on it a cloud spun out of pink and blue, still turning
from green import *
W, H = 62, 74
P = ['7c3c84', 'b05ca8', 'e088c4', 'f8b0d8', 'ffcfe6', 'ffe8f2', 'ffffff']; B = ['3c5ca0', '5c8cc8', '84b8e8', 'acd8f8', 'cceeff', 'e8faff', 'ffffff']; L_ = '4c1c60'; K = ['8c1c3c', 'c83454', 'f05c6c', 'ff94a0']; WH = ['a894b0', 'd4c8d8', 'f8f2f4', 'ffffff']
def puff(e, x, y, r, R, l, line=L_):  # spun sugar: a soft heap, and threads that run round it
    rng = np.random.default_rng(int(x * 3 + y)); f = grow(2.2, *[ball((x + dx * r, y + dy * r, 0), (k * r, k * r * .9, k * r)) for dx, dy, k in ((0, 0, .8), (-.56, .18, .5), (.56, .14, .52), (-.24, -.46, .5), (.34, -.42, .46), (.05, .46, .48))]); m = orb(e, x, y, r, R, line, l + .05, behind=(P, B, K, WH), f=f, hi=0, back=1, cuts=[.16, .30, .45, .60, .76, .93]); inn = m & ~ring(m)
    for k in range(5): a0 = rng.uniform(0, 6.3); q = rng.uniform(.3, .82); lift(e, [(x + np.cos(a) * r * q, y + np.sin(a) * r * q * .8 + .08 * r * np.sin(a * 3)) for a in np.linspace(a0, a0 + 1.9, 26)], R, 1 if k % 2 else -1, inn)
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(62, v); X, Y = e.grid(); c = s.x(31) + s.s * 1.8 * np.sin(Y / 9); w = 3.1; m = (Y > 30) & (Y < 73) & (np.abs(X - c) < w); q = (X - c) / w; st = ((Y + q * 3.4 * s.s) / 7.4) % 1 < .5; e.paint(m & st, .64 - .34 * q, K, [.3, .5, .78]); e.paint(m & ~st, .66 - .34 * q, WH, [.34, .54, .8]); e.c[ring(m)] = rgb(L_)
    for x, y, r, R, l in ((24, 69, 4.6, B, -.04), (39, 69.5, 4.2, P, -.06), (31, 70, 5, P, .02)): puff(e, s.x(x), y, r, R, l)
    for x, y, r, R, l in ((14, 27, 10, B, -.10), (48, 26, 10, P, -.13), (31, 16, 12, P, -.06), (22, 35, 9, P, -.13), (41, 35, 9, B, -.16)): puff(e, s.x(x), y, r, R, l)
    for x, y, r, R, l in ((9, 33, 7.4, P, .0), (54, 32, 7.2, B, -.04), (20, 18, 10.6, P, .04), (43, 17, 10.6, B, .0), (31, 9, 9.4, B, .05), (31, 28, 11.4, P, .04), (17, 33, 8, B, .02), (45, 33, 8, P, -.02)): puff(e, s.x(x), y, r, R, l)
    for x, y, c_ in ((12, 22, 'ffe07c'), (26, 13, 'ffe07c'), (38, 24, '9cf0c0'), (24, 26, '9cf0c0'), (48, 22, 'ffe07c'), (34, 34, 'ffe07c'), (17, 37, 'ff8ca8'), (42, 10, 'ff8ca8'), (50, 35, '9cf0c0')): e.dots([(s.x(x), y), (s.x(x) + 1, y)], c_); e.dots([(s.x(x) + 1, y + 1)], L_)
    stamp(e, s.x(56), 12, ['..w..', '..w..', 'wwWww', '..w..', '..w..'], dict(w='ffd4ea', W='ffffff')); stamp(e, s.x(6), 16, ['.w.', 'wWw', '.w.'], dict(w='d0f0ff', W='ffffff')); stamp(e, s.x(50), 50, ['.w.', 'wWw', '.w.'], dict(w='ffd4ea', W='ffffff')); return e
if __name__ == '__main__': main(draw)
