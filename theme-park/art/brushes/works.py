# What people built on the way: the rail of a bridge, tile by tile. l and r: its two ends, p and q: a post, s: between two posts
from bits import *
def rail(k=0):  # 0 l, 1 s, 2 p, 3 q (flowers have climbed it), 4 r
    e = Easel(46, 52); c, f = 23, 48; X, Y = e.grid(); lo, hi = (c if k == 0 else 0), (c if k == 4 else 46); R, line = OAK, OL
    # the rope hangs from post to post and is deepest halfway
    xs = np.arange(lo, hi, .5); D = np.abs(xs - c) if k != 1 else 32 - np.abs(xs - c); ys = f - 21 + np.minimum(9.4, 10 * (1 - (1 - D / 32) ** 2)); P = list(zip(xs, ys)); RP = ['54301c', 'a87440', 'dcb06c', 'fce4a8']
    e.dots([(x, y + j) for x, y in P for j in (-1, 2)], '2e1610'); e.dots([(x, y) for x, y in P], RP[2]); e.dots([(x, y + 1) for x, y in P], RP[1]); e.dots([(x, y) for x, y in P if int(x + 1) % 4 == 0], RP[3]); e.dots([(x, y + 1) for x, y in P if int(x + 2) % 4 == 0], RP[0])
    m = (X > lo - 1) & (X < hi + 1) & (Y > f - 31) & (Y < f - 25); e.paint(m, .74 - .075 * (Y - f + 30) + .05 * np.sin(X * .35 + k) + .04 * np.sin(X * 1.1), R, CU, line=line); grain(e, [(x, f - 28) for x in np.arange(lo + 10, hi - 10)], R, -1, m & ~ring(m)); trim(e)
    if k == 1: return e
    m = (np.abs(X - c) < 4.4) & (Y > f - 36) & (Y < f); cast(e, m, R, by=2); e.paint(m, .64 - .08 * (X - c) + .05 * np.sin(Y * .45 + k) - .12 * np.clip((Y - f + 6) / 6, 0, 1), LOG, CU, line=LL); inn = m & ~ring(m); grain(e, [(c - 1 + (j > 8), f - 30 + j) for j in range(18)], LOG, -1, inn); grain(e, [(c + 1, f - 17 + j) for j in range(9)], LOG, -1, inn)
    o = ((X - c) / 5.4) ** 2 + ((Y - f + 37) / 3.2) ** 2; e.paint(o < 1, .84 - .035 * (X - c) - .25 * ((o > .32) & (o < .6)), END, line=LL)
    for y in (f - 22, f - 20): e.dots([(c + a, y) for a in range(-5, 5)], '2e1610'); e.dots([(c + a, y + 1) for a in range(-5, 5)], RP[2]); e.dots([(c - 3, y + 1), (c - 1, y + 1), (c + 1, y + 1)], RP[3]); e.dots([(c + a, y + 1) for a in (3, 4)], RP[1])
    e.dots([(c + a, f - 18) for a in range(-5, 5)], '2e1610')
    if k == 3:
        vine(e, curve([(c - 7, f), (c - 2, f - 8), (c + 6, f - 13), (c - 4, f - 21), (c + 5, f - 29), (c - 1, f - 36)], 90), ('1c5438', '3c8c40'))
        for a, b, t in ((-6, -4, 200), (4, -10, -20), (-4, -18, 190), (6, -26, -10), (-4, -33, 210), (3, -37, -50)): lf(e, c + a, f + b, 6.5, 2.4, t, .06, ['14502c', '24782c', '48a834', '84cc48', 'c4ec78'], '0c3420', None, .5, .6)
        for a, b, h in ((-2, -9, 'f8a8c8'), (4, -16, 'fff4e8'), (-3, -26, 'fff4e8'), (4, -32, 'f8a8c8')): stamp(e, c + a, f + b, ['.w.', 'wyw', '.w.'] if h[0:2] == 'ff' else ['ww.', 'wyw', '.ww'], {'w': h, 'y': 'f8b830'})
    return e
TAR = ['2c1c24', '442c2c', '644030', '885a3c', 'aa7c50', 'caa070', 'e4c494']
def pile(e, x, f, h, w, tilt=0., s=0, low=14):  # one post in the sea: pale and dry on top, dark and green where the tide reaches
    X, Y = e.grid(); cx = x + (f - Y) * tilt; u = X - cx; m = (np.abs(u) < w) & (Y > f - h) & (Y < f); wetp = np.clip((Y - f + low + 3 * np.sin(X * 1.3 + s)) / 5, 0, 1)
    e.paint(m, .68 - .09 * u * 4.4 / w + .06 * np.sin(Y * .5 + s) - .22 * wetp, TAR, CU, line=LL); inn = m & ~ring(m)
    for k, (a, b, n) in enumerate(((-1.5, 6, 14), (1.5, 15, 12), (-.5, 24, 9))): grain(e, [(x + a + (h - b - j) * tilt, f - h + b + j) for j in range(n) if b + j < h - 3], TAR, -1, inn)
    o = ((X - x - h * tilt) / (w + 1)) ** 2 + ((Y - f + h) / 3.2) ** 2; e.paint(o < 1, .86 - .04 * (X - x) - .28 * ((o > .3) & (o < .58)), END, line=LL)
    G_ = [(x + a + b * tilt, f - b) for a, b in ((-3, 2), (-3, 3), (-2, 2), (-3, 5), (-1, 3), (0, 2), (1, 4), (2, 2), (2, 3), (3, 5), (-2, 7), (3, 7), (0, 6))]; e.dots(G_[:8], '2c6444'); e.dots(G_[8:], '4c9458')
    for a, n in ((-4, 7), (-1, 4), (3, 6)): e.dots([(x + a + (b % 3 == 2) + b * tilt, f - 1 - b) for b in range(n)], '245440'); e.dots([(x + a + (b % 3 == 2) + b * tilt, f - 1 - b) for b in range(n - 2, n)], '5ca860')
    return m
def coil(e, x, y, w, n, tilt=0.):  # rope round a post
    for j in range(n): Y = y + j * 3; d = -j * 3 * tilt; e.dots([(x + d + a, Y - 1) for a in range(-w, w + 1)], '2e1610'); e.dots([(x + d + a, Y) for a in range(-w, w + 1)], 'dcb06c'); e.dots([(x + d + a, Y + 1) for a in range(-w, w + 1)], 'a87440'); e.dots([(x + d + a, Y) for a in range(-w + 1, w, 3)], 'fce4a8'); e.dots([(x + d + a, Y) for a in range(w // 2, w + 1)], 'b88448'); e.dots([(x + d + a, Y + 1) for a in range(w // 2 + 1, w + 1)], '7c4c2c'); e.dots([(x + d + q, Y + b) for q in (-w - 1, w + 1) for b in (0, 1)], '2e1610')
    e.dots([(x - n * 3 * tilt + a, y + n * 3 - 1) for a in range(-w, w + 1)], '2e1610')
def post(k=0):
    e = Easel(40, 72); x, f = 20, 66
    if k == 0:  # the one boats are tied to
        pile(e, x, f, 50, 5.4, 0, 1); coil(e, x, f - 40, 6, 4); P = curve([(x + 5, f - 29), (x + 9, f - 22), (x + 8, f - 14), (x + 11, f - 9)], 40); e.dots([(a + 1, b) for a, b in P], '2e1610'); e.dots([(a - 1, b) for a, b in P], '2e1610'); e.dots(P, 'dcb06c'); stamp(e, x + 11, f - 7, ['kkkk', 'kabk', 'kbbk', '.kk.'], {'k': '2e1610', 'a': 'fce4a8', 'b': 'b88448'})
    if k == 1:  # old, leaning, with shells
        pile(e, x - 3, f, 44, 5, .10, 4, 20)
        for a, b in ((-5, -8), (-1, -12), (2, -6), (-3, -16), (3, -14)): stamp(e, x + a, f + b, ['.k.', 'kwk', 'wgw'], {'k': '54606c', 'w': 'f4ece0', 'g': 'a8a4a8'})
    if k == 2:  # two driven in side by side and bound
        pile(e, x + 5, f - 4, 52, 4.6, -.03, 2); pile(e, x - 4, f, 42, 4.8, .03, 6); coil(e, x + 1, f - 31, 10, 3)
    return e
if __name__ == '__main__':
    import sys; sheet([post(k).image() for k in range(3)], sys.argv[1], 8, 1000)
