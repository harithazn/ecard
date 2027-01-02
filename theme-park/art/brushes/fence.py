# Four fences, each built its own way: split logs pushed through their posts, bamboo tied with cord, a dry stone wall, and crossed hardwood boards.
# m says where it goes on: 1 right, 2 left, 4 away from us, 8 towards us. 16: a tile of a row that runs away, without a post, so the ground shows between its rails.
from green import *
W, H, C, F = 46, 92, 23, 84  # the post stands in the middle, its foot at F. A tile reaches 16 to each side; the poles that run away reach 61 up
CU = [.16, .30, .44, .58, .72, .87]
LOG = ['34161c', '562a26', '7c4430', 'a4643c', 'c88a4e', 'e4b06c', 'f8d89c']; LL = '220c16'; END = ['7a4630', 'b27c4c', 'dcae70', 'f6d79a', 'fff0c4']
HARD = ['240e1c', '421824', '64282a', '8a3e32', 'ae5c40', 'd08658', 'f0ba84']; HL = '180814'
BAM = ['4a2c1c', '7c5222', 'ae822c', 'd8ae3c', 'f2d258', 'fcec8c', 'fffad0']; BL = '2e1a14'; CORD = ['3a1620', '7a3028', 'b8503a', 'e88c5c']; CANE = ['123628', '24583a', '42803e', '6cac48', 'a0d458', 'd4f080', 'f4fcc0']; CL = '0c2420'
STONE = ['2e2a40', '4a465e', '6c687c', '928c96', 'b6aeae', 'd6cec4', 'f2ece0']; SL = '1e1a30'; MOSS = ['24502c', '48803a', '82b048', 'bcd86a']
def trim(e): X, Y = e.grid(); e.a &= (X > 7) & (X < 39)  # what crosses the edge of a tile is drawn too long and cut here, so no line stands on the joint
def band(e, m, L, R, line, cuts=CU): cast(e, m, R, by=1); e.paint(m, L, R, cuts, line=line); return m
def grain(e, P, R, by=-1, keep=None): lift(e, P, R, by, keep)
def tuft(e, x, y, hs, G=('1c5438', '3c8c40', '74bc4a', 'b4e068')):  # grass at the foot, blade by blade
    for i, h in enumerate(hs):
        for k in range(h): e.dots([(x + i + (k > h * .6) * (1 if i % 2 else -1) * (h > 3), y - k)], G[min(3, 1 + (k * 3) // max(h, 1) - (i % 3 == 2))])
# ---- logs
def log_rail(e, a, b, ya, yb, ra, rb, R, line, seed, cut=0):  # a round pole from a to b, never quite level. cut: 1 its end is sawn and we see it, on the right; -1 on the left
    X, Y = e.grid(); t = (X - a) / (b - a); k = np.clip(t * 3, 0, 1) if not cut else 1; c = ya + (yb - ya) * np.clip(t, 0, 1) + .5 * k * np.sin(X * .33 + seed); r = ra + (rb - ra) * np.clip(t, 0, 1) + .35 * k * np.sin(X * .7 + seed * 2); o = 0 if cut else 3; m = (X > min(a, b) - o) & (X < max(a, b) + o) & (np.abs(Y - c) < r); q = (Y - c) / r
    band(e, m, .66 - .36 * q - .12 * (q > .55) + .07 * np.sin(X * .9 + q * 3 + seed) * (q < .2), R, line); inn = m & ~ring(m)
    for x, n, d in ((.18, 7, -.1), (.5, 9, .45), (.72, 5, -.45)):  # long splits
        x0 = a + (b - a) * ((x + seed * .37) % .8); grain(e, [(x0 + k, c[0, 0] * 0 + ya + (yb - ya) * ((x0 + k - a) / (b - a)) + d * ra + (k > n * .6)) for k in range(n)], R, -1, inn)
    if cut:
        x = max(a, b) - 1.6 if cut > 0 else min(a, b) + 1.6; yy = yb if (cut > 0) == (b > a) else ya; rr = rb if (cut > 0) == (b > a) else ra; o = ((X - x) / 1.9) ** 2 + ((Y - yy) / (rr + .2)) ** 2 < 1; e.paint(o, .75 - .28 * (Y - yy) / rr - .2 * (np.abs(Y - yy) < .8), END, line=line)
    return m
def log_away(e, x, w, y0, y1, R, line, seed, dark=0.):  # the same pole seen along its length
    X, Y = e.grid(); c = x + .6 * np.sin(Y * .09 + seed); m = (Y > y1) & (Y < y0) & (np.abs(X - c) < w); q = (X - c) / w; cast(e, m, R, by=2); e.paint(m, .66 - .30 * q - dark + .06 * np.sin(Y * .8 + seed), R, CU); s = m & ~(np.roll(m, 1, 1) & np.roll(m, -1, 1)); e.c[s] = rgb(line)
    for k in range(3): grain(e, [(x - 1.6 + k * 1.5, y0 - 9 - k * 11 - i - seed * 3) for i in range(6 + k)], R, -1, m & ~s)
def log_post(e, R, line, v, h=42, w=5.6):
    X, Y = e.grid(); top = F - h; c = C + .5 * np.sin(Y * .11 + v * 2); r = w + .5 * np.clip((Y - F + 12) / 12, 0, 1) + .25 * np.sin(Y * .5 + v); m = (Y > top + 2.2) & (Y < F - .8 * ((X - C) / w) ** 2) & (np.abs(X - c) < r); q = (X - c) / r
    band(e, m, .60 - .33 * q + .06 * np.sin(Y * .37 + q * 2.4 + v), R, line); inn = m & ~ring(m)
    for x, a, n in ((-3.2, 9, 12), (-.6, 20, 15), (1.9, 6, 17), (3.2, 27, 9), (-2.2, 30, 8)): grain(e, [(C + x + .7 * np.sin((a + i) * .3 + v), top + a + i + v * 2) for i in range(n)], R, -1, inn)
    grain(e, [(C - 3.6, top + 6 + i) for i in range(11)], R, 1, inn); k = (C + (1 if v else -2), top + 23 + v * 6); e.dots([(k[0], k[1]), (k[0] + 1, k[1])], R[0]); e.dots([(k[0] - 1, k[1]), (k[0] + 2, k[1]), (k[0], k[1] - 1), (k[0] + 1, k[1] + 1)], R[2])
    o = ((X - C) / (w + .2)) ** 2 + ((Y - top - 2.6) / 2.9) ** 2; cap = o < 1; e.paint(cap, .74 - .05 * (X - C) - .1 * (Y - top - 2.6) - .26 * ((o > .30) & (o < .5)), END, line=line); e.dots([(C - 1, top + 2)], END[0]); e.dots([(C + 3, top + 3), (C + 4, top + 3)], END[1])
def logs(m, v=0, R=LOG, line=LL):
    e = Easel(W, H); up, side = m & 4, m & 3; gap = m & 16
    if up or gap: log_away(e, C + 2.6, 2.6, F + (22 if gap else -14), F - 46, R, line, v + 1, .17); log_away(e, C - 1.2, 3.1, F + (6 if gap else -29), F - 61, R, line, v, 0)
    if gap: return e
    a, b = ((C + 2, 39), (C - 2, 7)); lone = not (m & 15)
    for hi, s in ((13, -1), (29, 1)):  # a rail starts a little high on its first post and ends a little low on the next
        if m & 2: log_rail(e, 7, C - 2, F - hi, F - hi + s * 1.2, 3.5, 3.0, R, line, v + hi)
        if m & 1: log_rail(e, 39, C + 2, F - hi, F - hi - s * 1.2, 3.5, 4.0, R, line, v + hi + 3)
        if lone or (not m & 2 and m & 1): log_rail(e, C - (12 if lone else 8), C, F - hi + s * .6, F - hi + s, 3.1, 3.3, R, line, v + hi + 1, -1)
        if lone or (not m & 1 and m & 2): log_rail(e, C, C + (12 if lone else 8), F - hi, F - hi + s * .6, 3.4, 3.1, R, line, v + hi + 2, 1)
    trim(e); log_post(e, R, line, v); tuft(e, C - 8, F + 1, (3, 6, 4, 2) if v else (4, 7, 3, 5)); tuft(e, C + 4, F + 1, (4, 3, 6) if v else (3, 5, 2)); return e
# ---- bamboo
def cane(e, x, top, foot, w, v, lean=0., nodes=(), R=BAM, line=BL, slant=1):
    X, Y = e.grid(); c = x + lean * (foot - Y) / 30; m = (Y > top + 1.6 + slant * (X - c) * .55) & (Y < foot) & (np.abs(X - c) < w); q = (X - c) / w; band(e, m, .62 - .36 * q - .10 * np.clip((Y - foot + 10) / 10, 0, 1) + .03 * np.sin(Y * .6 + v), R, line); inn = m & ~ring(m)
    o = (np.abs(X - c) < w) & (np.abs(Y - top - 1.6 - slant * (X - c) * .55) < 1.5); e.paint(o, .5 - .3 * q, ['5a5a30', 'c8c078', 'fff6c8'], line=None); e.dots([(x + lean * 1.1 - .2, top + 1.4)], '3a3420')
    for n in nodes:
        y = top + n; cx = x + lean * (foot - y) / 30; r = (np.abs(X - cx) < w - .6) & (np.abs(Y - y) < .6); e.paint(r, .90 - .36 * (X - cx) / w, R, CU); grain(e, [(cx + k, y + 1.2) for k in np.arange(-w + 1, w, .9)], R, -2, inn)
def reed(e, a, b, y, r, v, nodes):  # a pole lying across
    X, Y = e.grid(); m = (X > a - 3 * (a == 7)) & (X < b + 3 * (b == 39)) & (np.abs(Y - y) < r); q = (Y - y) / r; band(e, m, .64 - .36 * q, BAM, BL)
    for n in nodes:
        if a + 1 < n < b - 1: e.dots([(n, y - r - .2), (n, y + r - .4)], BL); grain(e, [(n + .2, y + k) for k in np.arange(-r + 1, r, .9)], BAM, 1, m); grain(e, [(n + 1.2, y + k) for k in np.arange(-r + 1, r, .9)], BAM, -2, m)
def knot(e, x, y, w=4):  # cord wound across, with two loose ends
    for j in (-2, 0, 2): e.dots([(x + i, y + j + (i > 1)) for i in range(-w, w + 2)], CORD[2]); e.dots([(x + i, y + j + 1 + (i > 1)) for i in range(-w, w + 2)], CORD[0]); e.dots([(x + i, y + j) for i in range(-w + 1, -1)], CORD[3])
    e.dots([(x - w - 1, y + j) for j in range(-2, 4)] + [(x + w + 2, y + j) for j in range(-1, 5)], BL); e.dots([(x + 1, y + 4), (x + 2, y + 5), (x + 2, y + 6)], CORD[1]); e.dots([(x + 1, y + 3)], CORD[3])
def bamboo(m, v=0):
    e = Easel(W, H); gap = m & 16
    X, Y = e.grid()
    def away(x, w, y0, y1, d):
        k = (Y > y1) & (Y < y0) & (np.abs(X - x) < w); cast(e, k, BAM, by=2); e.paint(k, .64 - .34 * (X - x) / w - d, BAM, CU); s = k & ~(np.roll(k, 1, 1) & np.roll(k, -1, 1)); e.c[s] = rgb(BL)
        for n in range(3): y = y0 - 7 - n * 13; grain(e, [(x + i, y) for i in np.arange(-w + 1, w, .9)], BAM, 1, k); grain(e, [(x + i, y + 1) for i in np.arange(-w + 1, w, .9)], BAM, -2, k & ~s)
    if m & 4 or gap: away(C + 2.4, 2.1, F + (22 if gap else -12), F - 44, .16); away(C - 1, 2.6, F + (6 if gap else -28), F - 60, 0)
    if gap: return e
    for d, t, n in ((-11, 35, (9, 22)), (11, 31, (6, 18))) if not v else ((-11, 30, (11, 21)), (11, 36, (8, 24))):
        if m & (1 if d > 0 else 2): cane(e, C + d, F - t, F - 1, 3.1, v, 0, n, CANE, CL, 1 if d < 0 else -1)
    a = 7 if m & 2 else C - (11 if not m & 15 else 7); b = 39 if m & 1 else C + (11 if not m & 15 else 7)
    if m & 3 or not m & 15:
        for y, n in ((F - 11, (12, 31)), (F - 26, (17, 35))): reed(e, a, b, y, 2.5, v, n)
        for d in (-11, 11):
            if m & (1 if d > 0 else 2): [e.dots([(C + d - 2 + i, y - 2 + i) for i in range(5)], CORD[1]) or e.dots([(C + d + 2 - i, y - 2 + i) for i in range(5)], CORD[2]) for y in (F - 11, F - 26)]
    trim(e); cane(e, C, F - 42, F, 4.8, v, 0, (10, 22, 35)); 
    if m & 3 or not m & 15: knot(e, C - .5, F - 26); knot(e, C - .5, F - 11)
    if v: lf(e, C + 4, F - 34, 11, 3.2, 20, .08, ['12443a', '247848', '58ac48', 'a4dc5c', 'e4f898'], '0a2c2c', None, .5, .6); lf(e, C + 4, F - 34, 9, 2.8, 62, -.04, ['12443a', '247848', '58ac48', 'a4dc5c', 'e4f898'], '0a2c2c', None, .4, .6)
    tuft(e, C - 7, F + 1, (4, 6, 3)); tuft(e, C + 4, F + 1, (3, 6, 4)); return e
# ---- stone: no two alike, laid by hand, flat ones on top
def stones(e, L, tone=0.):  # each: x0, y0, x1, y1, light, how round
    X, Y = e.grid()
    for i, (x0, y0, x1, y1, l, k) in enumerate(L):
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2; u, w = (X - cx) / rx, (Y - cy) / ry; o = (np.abs(u) ** k + np.abs(w + .08 * np.sin(X * .8 + i)) ** k); m = o < 1
        e.paint(m, .60 + l + tone - .20 * w - .16 * u - .18 * np.clip(o - .55, 0, 1) * (u + w > 0) + .05 * np.sin(X * 1.3 + i * 2) * np.cos(Y * 1.1 + i), STONE, CU, line=SL); inn = m & ~ring(m)
        if rx > 4: grain(e, [(cx - rx * .5 + t, cy - ry * .1 + (t > 2)) for t in range(int(rx * .8))], STONE, -1, inn)
def moss(e, pts):
    for x, y, r in pts: [e.dots([(x + i, y + (abs(i) > r * .6))], MOSS[3 if i < 0 else 2]) or e.dots([(x + i, y + 1 + (abs(i) > r * .6))], MOSS[1]) for i in range(-r, r + 1)]; e.dots([(x - r + 1, y + 2), (x + r - 2, y + 3)], MOSS[0]); e.dots([(x - 1, y - 1)], MOSS[3])
def stone(m, v=0):
    e = Easel(W, H); X, Y = e.grid(); m &= 15; row = m in (3, 12); R_ = []
    if m & 4 or m == 12:  # its top, running away from us
        y0 = F - 29 if m & 8 and not m & 3 and row else F - 30; g = (np.abs(X - C) < 8.2) & (Y < y0 + 2) & (Y > F - 62); e.c[g] = rgb(SL); e.a |= g
        for a, b, s, l in ((0, 11, 1, .10), (10, 20, -2, .03), (19, 32, 2, .08)) if not v else ((0, 9, -2, .05), (8, 21, 2, .10), (20, 32, -1, .02)): stones(e, [(C - 8 + (s < 0) * 1, y0 - b + .5, C + s + .6, y0 - a + .5, l, 3.4), (C + s - .4, y0 - b + 1 + s * .4, C + 8, y0 - a + .6, l - .07, 3.2)])
    if m == 12:
        stones(e, [(C - 8, F - 30, C + 8, F - 20, .0, 4), (C - 8, F - 21, C + 1, F - 10, -.06, 3.4), (C, F - 21, C + 8, F - 9, -.12, 3.2), (C - 8, F - 11, C + 8, F + 1, -.1, 4)])
    if m & 3:  # the wall. In every course the stone that lies over the edge of the tile is the same one, so any two tiles fit
        g = (X > (4 if m & 2 else C)) & (X < (42 if m & 1 else C)) & (Y > F - 27) & (Y < F); e2 = Easel(W, H); e2.c[g] = rgb(SL); e2.a |= g
        for y0, y1, c0, J, l in ((0, 10, 10, (-10, -2 if v else 2, 10), -.08), (9, 18, 7, (-14, -3 if v else -5, 7, 18), -.02), (17, 27, 13, (-19, -6 if v else -9, 3, 13), .04)):
            B = sorted({j + k for j in J for k in (-32, 0, 32)}); B = [b for b in B if -30 < b < 30]
            stones(e2, [(C + p - .3, F - y1, C + q + .6, F - y0 + .3, l + .05 * np.sin(i * 2.4 + y0 + v), 3.4) for i, (p, q) in enumerate(zip(B, B[1:])) if (p < 0 or m & 1) and (q > 0 or m & 2)])
        for p, q, h in ((-27, -12, 31), (-12, 5 - v * 4, 32), (5 - v * 4, 20, 31.4 + v * .5), (20, 37, 32)): stones(e2, [(C + p, F - h, C + q + .4, F - 25, .14, 4.2)])
        k = e2.a & g | e2.a & (Y <= F - 27) & (X > (4 if m & 2 else C)) & (X < (42 if m & 1 else C)); e.c[k] = e2.c[k]; e.a |= k; trim(e)
    if not row:  # the end or the corner: a stacked pillar with a slab on top
        g = (np.abs(X - C) < 9) & (Y > F - 38) & (Y < F + 1); cast(e, g, STONE, by=2, dx=2); e.c[g] = rgb(SL); e.a |= g
        for a, b, n in ((0, 11, -2), (10, 20, 3), (19, 29, -1), (28, 38, 2)): stones(e, [(C - 9, F + 1 - b, C + n + .5, F + 1 - a, -.02 + a * .003, 3.4), (C + n - .5, F + 1 - b + (a % 3) * .3, C + 9, F + 1 - a, -.10 + a * .003, 3.4)])
        stones(e, [(C - 11, F - 43, C + 11, F - 36, .0, 5)]); t = (np.abs(X - C) < 10) & (Y > F - 46) & (Y < F - 40) & (np.abs(X - C) * .2 + np.abs(Y - F + 43) < 4.4); e.paint(t, .86 - .012 * (X - C) + .05 * np.sin(X * .9 + Y), STONE, CU, line=SL)
        moss(e, [(C + (5 if v else -6), F - 45, 3), (C - 5 if v else C + 4, F - 9, 2)])
    else:
        if m == 3: moss(e, [(C + (9 if v else -8), F - 30, 4)] + ([(C - 4, F - 17, 2)] if v else []))
        else: moss(e, [(C - 4 + v * 7, F - 50 + v * 12, 3)])
    if m != 12: tuft(e, C - 11, F + 1, (4, 6, 3, 2)); tuft(e, C + 6, F + 1, (3, 4, 7, 3) if v else (5, 3))
    return e
# ---- hardwood: square posts with a cap, a board on top and two crossed boards under it
def board(e, P, r, R, line, l=0., seed=0):  # a flat board from point to point
    (x0, y0), (x1, y1) = P; X, Y = e.grid(); t = (X - x0) / (x1 - x0); c = y0 + (y1 - y0) * t; m = (X > min(x0, x1) - 3 * (min(x0, x1) == 7)) & (X < max(x0, x1) + 3 * (max(x0, x1) == 39)) & (np.abs(Y - c) < r); q = (Y - c) / r; band(e, m, .56 + l - .05 * q + .30 * (q < -.5) - .18 * (q > .5) + .05 * np.sin(X * .7 + q * 2 + seed), R, line)
    n = abs(x1 - x0); grain(e, [(min(x0, x1) + n * .25 + k, c[0, 0] * 0 + y0 + (y1 - y0) * ((min(x0, x1) + n * .25 + k - x0) / (x1 - x0)) + .4) for k in range(int(n * .45))], R, -1, m & ~ring(m)); return m
def hardwood(m, v=0):
    e = Easel(W, H); R, line = HARD, HL; X, Y = e.grid(); gap = m & 16
    def away(x, w, y0, y1, l): k = (Y > y1) & (Y < y0) & (np.abs(X - x) < w); q = (X - x) / w; cast(e, k, R, by=2); e.paint(k, .70 + l - .10 * q + .05 * np.sin(Y * .5 + q * 2), R, CU); s = k & ~(np.roll(k, 1, 1) & np.roll(k, -1, 1)); e.c[s] = rgb(line); [grain(e, [(x - w + 2 + j * 2, y0 - 8 - j * 12 - i) for i in range(10)], R, -1, k & ~s) for j in range(3)]
    if m & 4 or gap: away(C + 3.6, 1.8, F + (20 if gap else -14), F - 44, -.34); away(C - .4, 3.6, F + (0 if gap else -35), F - 67, .06)
    if gap: return e
    for d, on in ((-1, m & 2), (1, m & 1)):
        if on: E_ = C + d * 16; board(e, ((C, F - 7), (E_, F - 18.5)) if d > 0 else ((E_, F - 18.5), (C, F - 30)), 2.5, R, line, -.06, v); board(e, ((C, F - 30), (E_, F - 18.5)) if d > 0 else ((E_, F - 18.5), (C, F - 7)), 2.5, R, line, .03, v + 2); board(e, ((C, F - 35), (E_, F - 35)) if d > 0 else ((E_, F - 35), (C, F - 35)), 3.1, R, line, .08, v + d)
        elif m & 3 or not m & 15: n = 7 if m & 15 else 10; board(e, ((C, F - 35), (C + n, F - 35)) if d > 0 else ((C - n, F - 35), (C, F - 35)), 3.1, R, line, .06, v)
    trim(e)
    for d, on in ((-1, m & 2), (1, m & 1)):
        if on: e.dots([(C + d * 15 - (d < 0), F - 19), (C + d * 15 - (d < 0), F - 18)], 'f0ba84' if d < 0 else '8a3e32')
    f = (np.abs(X - C) < 5.6) & (Y > F - 40) & (Y < F); band(e, f, .52 + .16 * (X < C - 3) - .22 * (X > C + 3) + .05 * np.sin(Y * .3 + X), R, line); inn = f & ~ring(f)
    for x, a, n in ((-1.6, 8, 14), (.8, 18, 12), (-.4, 30, 7), (2, 5, 9)): grain(e, [(C + x + (i > n * .5) * .8, F - 40 + a + i) for i in range(n)], R, -1, inn)
    b = (np.abs(X - C) < 7.4) & (Y > F - 43) & (Y < F - 38.4); band(e, b, .66 - .03 * (X - C) - .22 * (Y > F - 40), R, line); p = (np.abs(X - C) < (Y - F + 49.5) * 1.15) & (Y > F - 49) & (Y < F - 42); e.paint(p, .80 - .36 * (X > C) + .06 * (F - 42 - Y) * (X < C) * .3, R, CU, line=line)
    for y in (F - 36, F - 33): e.dots([(C - 2, y)], 'd8d4e0'); e.dots([(C - 1, y)], '5a5070')
    tuft(e, C - 9, F + 1, (3, 6, 4)); tuft(e, C + 5, F + 1, (4, 3, 7) if v else (5, 3)); return e
# ---- light planks: a picket fence, every board cut by the same hand but not to the same length
PLANK = ['5c3434', '906052', 'bc8c6c', 'dcb88c', 'f2dcb0', 'fcf2d6', 'fffdf4']; PL = '341c24'
def picket(e, x, foot, h, w, v, l=0.):
    X, Y = e.grid(); tip = foot - h + np.abs(X - x) * 1.15; m = (np.abs(X - x) < w) & (Y > tip) & (Y < foot); q = (X - x) / w; cast(e, m, PLANK, by=2); e.paint(m, .70 + l - .13 * q - .16 * np.clip((Y - foot + 8) / 8, 0, 1) + .05 * np.sin(Y * .42 + v * 1.7 + q), PLANK, CU, line=PL); inn = m & ~ring(m)
    if w > 2.5: n = 6 + v * 3 % 5; grain(e, [(x - .4 + (k > n * .5) * .8, foot - h * .7 + k + v % 3) for k in range(n)], PLANK, -1, inn)
def pickets(m, v=0):
    e = Easel(W, H); m &= 15; X, Y = e.grid(); row = m in (3, 12); R, line = PLANK, PL
    if m & 4 or m == 12:  # going away: one narrow board behind the other
        k = (np.abs(X - C - 1.5) < 1.5) & (Y < F - 8) & (Y > F - 46); e.paint(k, .30 + 0 * X, R, CU)
        for i in range(4 if not row else 3, -1 if row else 0, -1): picket(e, C + (.4 if (i + v) % 2 else -.3), F - i * 8, 31 + (i * 3 + v * 2) % 4 * .7, 2.5, i, -.05)
    if m & 3 or not m & 15:
        a, b = (4 if m & 2 else C - (0 if m & 15 else 12)), (42 if m & 1 else C + (0 if m & 15 else 12))
        for y in (F - 9, F - 22): k = (X > a) & (X < b) & (np.abs(Y - y) < 2.5); band(e, k, .44 - .10 * (Y - y) / 2.5, R, line)
        for i, d in enumerate((-12, -4, 4, 12)):
            if (d < 0 and m & 2 or d > 0 and m & 1) and not (not row and abs(d) < 5): picket(e, C + d, F - .5, 30.5 + (i * 5 + v * 3) % 4 * .8, 3.3, i + v * 2)
        [e.dots([(C + d, y)], R[1]) for d in (-12, -4, 4, 12) for y in (F - 9, F - 22) if (d < 0 and m & 2 or d > 0 and m & 1) and not (not row and abs(d) < 5)]; trim(e)
    if not row:  # ends and corners: a square post with a ball on it
        k = (np.abs(X - C) < 4.6) & (Y > F - 37) & (Y < F); band(e, k, .66 + .12 * (X < C - 2.4) - .24 * (X > C + 2.2) + .04 * np.sin(Y * .4), R, line); inn = k & ~ring(k); grain(e, [(C - .6 + (i > 6) * .8, F - 28 + i) for i in range(13)], R, -1, inn); k = (np.abs(X - C) < 6.2) & (np.abs(Y - F + 37) < 2.2); band(e, k, .74 - .03 * (X - C) - .1 * (Y - F + 37), R, line); orb(e, C, F - 42, 4, R, line, -.02, 3.8)
    tuft(e, C - 15 if m & 2 else C - 8, F + 1, (3, 5, 4) if v else (4, 6, 3, 2)); tuft(e, C + 3, F + 1, (3, 6, 4) if v else (3, 4)); 
    if row and v and m == 3: stamp(e, C - 7, F - 4, ['.w.', 'wyw', '.wg', '.g.'], {'w': 'fffdf4', 'y': 'fcc83c', 'g': '3c9444'}); stamp(e, C + 9, F - 3, ['.w.', 'wyw', '.w.', '.g.'], {'w': 'f8d0e0', 'y': 'fcc83c', 'g': '3c9444'})
    return e
KINDS = [pickets, stone, hardwood, logs, bamboo]
def sheet(path, z=3):  # a small yard of each kind: a row, a corner, a row going away, and one post alone
    Y_ = ['111111.1', '1......1', '1......1', '1......1', '11111111', '........', '1.11....']; O = Image.new('RGBA', (8 * 32 * 2 + 60, 3 * (7 * 32 + 60)), (146, 190, 92, 255))
    for n, f in enumerate(KINDS):
        ox, oy = (n % 2) * (8 * 32 + 30) + 10, (n // 2) * (7 * 32 + 50) + 60
        for y, r in enumerate(Y_):
            for x, c in enumerate(r):
                at = lambda a, b: 0 <= y + b < 7 and 0 <= x + a < 8 and Y_[y + b][x + a] == '1'
                if c == '1': m = at(1, 0) | at(-1, 0) << 1 | at(0, -1) << 2 | at(0, 1) << 3; i = f(m | (16 if m == 12 and y % 2 else 0), (x * 3 + y) % 2).image(); O.alpha_composite(i, (ox + x * 32 + 16 - C, max(0, oy + y * 32 + 28 - F)))
    O = O.resize((O.width * z, O.height * z), 0); O.convert('RGB').save(path); print(O.size)
if __name__ == '__main__': import sys; sheet(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3)
