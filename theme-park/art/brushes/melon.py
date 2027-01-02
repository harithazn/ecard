from flesh import *
W, H = 64, 50
G = ['0c3a34', '12523a', '1b7038', '36932f', '66b62c', 'a6d63c']; GL = '0a2c30'
LT = ['175030', '2e7a36', '55a03a', '82c044', 'aed65a', 'd2ea84', 'eefab8']
DS = ['072428', '0a322e', '0e4232', '145436', '1c693a', '2a7e40', '48984c']; ML = '06242a'
def draw(alt=0):
    e = Easel(W, H); X, Y = e.grid(); K = .8; my = lambda y: 47 + (y - 47) * K; cx, cy = 32, my(25); mx = lambda x: 32 + ((64 - x if alt else x) - 32) * K; ma = lambda a: 180 - a if alt else a; rd = 11 if alt else -13
    broad(e, mx(48), my(15), 12.5 * K, ma(-40), G[:5], GL, .78, pts=5, cut=.27, light=-.16, vein=G[3], seed=40); broad(e, mx(14), my(18), 11 * K, ma(212), G[:5], GL, .8, pts=5, cut=.27, light=-.1, vein=G[3], seed=10)
    # the melon lies a little on its side: long stripes run from stalk to flower end, ragged like ink in water
    rot = np.radians(rd); f = ball((cx, cy, 0), (20.5 * K, 15.6 * K, 15.6 * K), rd); m, N = model(W, H, f, 0, 17); dx, dy = X - cx, Y - cy; u = (dx * np.cos(rot) + dy * np.sin(rot)) / (20.5 * K); v = (-dx * np.sin(rot) + dy * np.cos(rot)) / (15.6 * K); z = np.sqrt(np.clip(1 - u * u - v * v, 0, 1)); lon = np.arctan2(v, z)
    L = lit(N, .18, .12) - .01 + .07 * np.clip((Y - my(34)) / 6, 0, 1) * (N[..., 2] > .3); cu = [.16, .3, .45, .61, .78, .94]; e.paint(m, L, LT, cu, line=ML); inn = m & ~ring(m)
    rng = np.random.default_rng(6 + 5 * alt); wob = np.cumsum(rng.uniform(-.16, .16, (9, 60)), 1); wob -= np.linspace(0, 1, 60) * wob[:, -1:]; ui = np.clip(((u + 1) * 29.5).astype(int), 0, 59); S_ = np.zeros_like(m); taper = np.clip(1.25 - np.abs(u) ** 2 * .7, .3, 1)
    for k in range(7): c = -1.38 + k * .46; w = .115 * taper * (1 + .75 * np.sin(u * 15 + k * 2.1) * .5 + .25 * np.sin(u * 31 + k)); S_ |= np.abs(lon - c - wob[k][ui] * .42) < w
    thinl = np.zeros_like(m)
    for k in range(6): c = -1.15 + k * .46; thinl |= (np.abs(lon - c - wob[k][ui] * .3) < .022) & (np.sin(u * 22 + k * 3) > -.1)
    k = np.digitize(L - .02, cu); C = np.array([rgb(c) for c in DS]); q = S_ & inn; e.c[q] = C[k][q]; lo = thinl & inn & ~S_; C2 = np.array([rgb(c) for c in LT]); e.c[lo] = C2[np.clip(k - 1, 0, 6)][lo]
    gl = inn & (((u + .32) / .2) ** 2 + ((v + .55) / .13) ** 2 < 1); e.c[gl & ~S_] = rgb('ffffe4'); e.c[gl & S_] = rgb('7cc06c')
    # dried stalk
    Q = curve([(mx(x), my(y)) for x, y in ((50, 19), (54, 14), (49, 9), (45, 11))]); e.dots([(int(a) + i, int(b) + j) for a, b in Q for i, j in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1))], GL); e.dots([(int(a), int(b)) for a, b in Q], '8aa63c'); e.dots([(int(a), int(b)) for a, b in Q[:20]], 'c2cc62')
    # vine and leaves in front
    def over(x, y, r, a, fl, **k):
        x, y, r, a = mx(x), my(y), r * .84, ma(a); p = Easel(W, H); mm = broad(p, x, y, r, a, G, GL, fl, **k); sh = (np.roll(mm, -2, 0) | np.roll(mm, -1, 0) | np.roll(np.roll(mm, -1, 0), 1, 1)) & ~mm; shade(e, sh & inn, LT, 2); shade(e, sh & inn, DS, 2); broad(e, x, y, r, a, G, GL, fl, **k)
    Q = curve([(mx(x), my(y)) for x, y in ((18, 42), (30, 47), (42, 43), (52, 41))]); e.dots([(int(a), int(b) + j) for a, b in Q for j in (-1, 1)], GL); e.dots([(int(a), int(b)) for a, b in Q], G[3])
    over(17, 39, 14, 172, .68, pts=5, cut=.27, light=.06, seed=10, vein='8ecb38'); over(49, 40, 11, 14, .68, pts=5, cut=.27, light=.0, seed=130, vein='5aab30'); over(32, 43, 7.5, 96, .62, pts=3, cut=.3, light=.02, seed=60, vein='5aab30')
    e.path([(mx(x), my(y)) for x, y in ((8, 30), (5, 29), (3, 27), (3, 24), (5, 23), (6, 24), (6, 25))], G[2]); fx = int(mx(40)); fy = int(my(42))
    # one yellow flower
    for dx_, dy_ in ((0, -2), (2, 0), (0, 2), (-2, 0)): e.dots([(fx + dx_ + i, fy + dy_ + j) for i in (-1, 0, 1) for j in (-1, 0, 1) if abs(i) + abs(j) < 2], 'f8cc34')
    e.dots([(fx, fy), (fx + 1, fy), (fx, fy + 1)], 'c8761c'); e.dots([(fx - 1, fy - 2), (fx, fy - 3), (fx - 2, fy - 1)], 'fff09a'); return e
if __name__ == '__main__':
    import sys; show([draw().image()], sys.argv[1], 16)
