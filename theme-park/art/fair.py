# The ride builder's brushes. They only hold the brush: what a ride is made of and what makes it itself is decided in each drawing.
# One dot size for the whole park: a grown guest is about 36 dots high, a tile is 32. Light comes from the upper left.
# A moving ride is a function of t (0 to 1, one round); the same function paints every frame.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'brushes'))
import numpy as np
from PIL import Image
from scipy import ndimage
from easel import Easel, rgb, SUN
CUT = [.16, .29, .42, .56, .70, .86]; PI = np.pi; TAU = 2 * np.pi
class Ramp(list):
    def __init__(s, t, line): super().__init__(t.split()); s.line = line; s.C = np.array([rgb(c) for c in s])
RED = Ramp('4c0c24 841828 bc2c2c e8483c f8704c fca070 ffdcb0', '2c0818'); ORANGE = Ramp('5c1c24 9c3420 d8601c f48c2c fcb854 ffe09c fffae0', '340c1c')
GOLD = Ramp('4c2814 84501c b87c20 e0a82c f8d050 fdee9c fffce0', '2e1610'); YEL = Ramp('7a3c14 b46a18 e09c20 f8c430 fce058 fff29c fffde0', '40200c')
GREEN = Ramp('0c3430 145040 1f7848 3ca050 78c858 b8e878 f0fcc0', '062020'); LIME = Ramp('1c4424 34701f 5c9c28 8cc838 bce454 e4f890 fafed8', '0e2818')
TEAL = Ramp('0c2c3c 145058 1e7c74 34a88c 68cca0 a8ecc0 e4fce8', '081c28'); BLUE = Ramp('14205c 203c94 2c60c4 4c8ce4 88b8f8 c4e0fc ffffff', '0c1040')
SKY = Ramp('1c4470 2c6c9c 449cc8 6cc4e4 a0e0f4 d0f4fc ffffff', '102848'); VIOLET = Ramp('24104c 40207c 6438ac 8c58d0 b484ec dcb8fc f8ecff', '160830')
PINK = Ramp('54143c 8c2458 c83c78 f0649c fc94b8 ffc8d4 fff0f0', '340c28'); CREAM = Ramp('6c4c50 9c7868 ccaa88 ecd4a8 f8e8c4 fff6e0 ffffff', '38242c')
WHITE = Ramp('5c5478 8884a8 b4b4cc d8d8e4 eeeef0 fcfcf8 ffffff', '2c2840'); STEEL = Ramp('1c1c2a 34364a 54586c 7c8294 a8b0bc d4dce0 f8fcfc', '12121e')
DARK = Ramp('14101e 201c30 302c46 444260 5e5e7c 8484a0 b4b4c8', '0c0814'); WOOD = Ramp('34181c 54301f 7c4a28 a46c38 c8924c e6bc74 f8e0a8', '200e14')
PINE = Ramp('4c2c1c 784c28 a47238 cc9c50 e8c474 f8e29c fff6cc', '281410'); OAK = Ramp('2e1418 502622 784030 a0603c c48850 e4b472 f8dca4', '1e0c14')
STONE = Ramp('2e2c3c 4c4a5a 6e6c78 94929a b8b6b6 d8d6cc f4f2e4', '1c1a28'); SAND = Ramp('6c4428 a0703c c89850 e4bc70 f4d890 fcecb8 fffae0', '3c2418')
CLAY = Ramp('4c1c1c 80342a b05434 d47c48 eca868 fad09c fff0d0', '301014'); WATER = Ramp('143c64 1c5c8c 2c84b4 54b0d4 90d8ec d0f4fa ffffff', '0c2848')
LEAF = Ramp('0a2c2c 124434 1e6838 3a8c3c 6cb444 a8d85c e4f494', '061e20'); ICE = Ramp('5468a0 7c98cc a0c0e4 c4dcf4 e0f0fc f8fcff ffffff', '3c4c84')
ROSE = Ramp('4c1430 7c2040 b03858 d85c74 f08c94 fcbcb4 ffe8dc', '2c0c20'); BROWN = Ramp('24121a 40201e 643428 8a5034 b07448 d4a06c f0d0a0', '180a12')
SKINS = [Ramp('7c3c38 b06450 dc9470 f4b88c fcd4a8 ffe8c8 fff4e0', '4c2028'), Ramp('5c2c2c 8c4c38 bc7a50 dc9c6c f0bc88 fcd8ac ffecd0', '381820'), Ramp('3c1c20 64342c 8c5038 ac6c48 cc8c60 e8b084 f8d4b0', '28101a'), Ramp('281418 44242a 643a30 84503a a46c4c c48c68 e4b890', '1a0a12')]
HAIRS = [Ramp('140e1c 221a2c 342a3e 4c4056 6c6078 948aa0 c4bccc', '0c0812'), Ramp('28121a 44221e 683828 8c5434 b07848 d4a468 f4d49c', '1a0a12'), Ramp('5c2c14 905020 c48030 e8ac48 f8d070 fceca0 fffcd8', '381810'), Ramp('4c1418 801f1c b43c20 dc642c f4904c fcc080 ffe8c0', '2c0c14'), Ramp('5c5478 8884a8 b4b4cc d8d8e4 eeeef0 fcfcf8 ffffff', '2c2840')]
def grow1(m): o = m.copy(); o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]; return o
def ring(m): p = np.pad(m, 1); return m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
def noise(h, w, z, seed):
    r = np.random.default_rng(seed); g = r.random((int(h / z) + 3, int(w / z) + 3)); y, x = np.mgrid[0:h, 0:w] / z; i, j = y.astype(int), x.astype(int); a, b = y - i, x - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    return (g[i, j] * (1 - b) + g[i, j + 1] * b) * (1 - a) + (g[i + 1, j] * (1 - b) + g[i + 1, j + 1] * b) * a
FINE = noise(900, 900, 1.4, 3); SOFT = noise(900, 900, 5, 4)
def curve(P, n=60):  # a soft line through its points
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for k in range(n + 1):
        u = k / n * (len(P) - 1); i = min(int(u), len(P) - 2); t = u - i; a, b, c, d = Q[i:i + 4]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)
def loop(P, n=120):  # the same, closed
    P = np.array(P, float); m = len(P); out = []
    for k in range(n):
        u = k / n * m; i = int(u); t = u - i; a, b, c, d = (P[(i + j) % m] for j in (-1, 0, 1, 2)); out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)
def along(C, n=None, step=None, off=0.):  # points at even steps along a line, with the way it runs there
    C = np.array(C, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; L = d[-1]; s = (np.arange(n) / n * L + off * L) % L if n else np.arange(0, L, step) + off; s = s[(s >= 0) & (s <= L)]
    x, y = np.interp(s, d, C[:, 0]), np.interp(s, d, C[:, 1]); h = .8; a = np.arctan2(np.interp(np.minimum(s + h, L), d, C[:, 1]) - np.interp(np.maximum(s - h, 0), d, C[:, 1]), np.interp(np.minimum(s + h, L), d, C[:, 0]) - np.interp(np.maximum(s - h, 0), d, C[:, 0])); return list(zip(x, y, a))
# --- patterns: they give back a little more or less light. x and y run over the surface
def bricks(w=8, h=4, d=.3, seed=0):
    def f(x, y): r = np.floor(y / h); q = (x / w + .5 * (r % 2)); k = np.floor(q); own = ((k * 37 + r * 57 + seed) % 11) / 11 - .5; return .2 * own - d * (((y / h) % 1 < 1 / h) | ((q % 1) < 1 / w))
    return f
def planks(w=5, d=.3, seed=0, lie=0):
    def f(x, y):
        if lie: x, y = y, x
        k = np.floor(x / w); own = ((k * 37 + seed * 13) % 11) / 11 - .5; gr = np.sin(y * .35 + k * 4 + np.sin(x * 2.1)) > .86; return .18 * own - d * ((x / w) % 1 < 1 / w) - .09 * gr
    return f
def tiles(w=6, h=5, d=.3):
    def f(x, y): r = np.floor(y / h); q = (x / w + .5 * (r % 2)) % 1; v = (y / h) % 1; return .16 - .30 * v * (v > .6) - d * ((v > .82) & (np.abs(q - .5) < .34)) - d * .8 * (q < .17) + .10 * ((q > .2) & (q < .5) & (v < .5))
    return f
def thatch(seed=0): return lambda x, y: .22 * (np.sin(x * 1.7 + np.sin(y * .5 + x * .3) * 1.4) > .3) - .12 - .16 * ((y % 9) < 1.2)
def scales(w=7, h=5): return lambda x, y: .14 - .34 * (np.hypot(((x / w + .5 * (np.floor(y / h) % 2)) % 1 - .5) * 1.7, (y / h) % 1) > .80)
def quilt(w=8, d=.18): return lambda x, y: d * .5 - d * ((((x + y) % w) < 1) | (((x - y) % w) < 1))
def grain(d=.2): return lambda x, y: d * (FINE[np.abs(y).astype(int) % 900, np.abs(x).astype(int) % 900] - .5)
def rough(d=.3): return lambda x, y: d * (SOFT[np.abs(y).astype(int) % 900, np.abs(x).astype(int) % 900] - .5)
class Fair(Easel):
    def win(s, x0, y0, x1, y1, pad=3):
        a, b, c, d = max(0, int(x0) - pad), max(0, int(y0) - pad), min(s.w, int(np.ceil(x1)) + pad), min(s.h, int(np.ceil(y1)) + pad); c = max(c, a + 1); d = max(d, b + 1); y, x = np.mgrid[b:d, a:c] + .5; return (slice(b, d), slice(a, c)), x, y
    def lay(s, W, m, L, R, line=1, cuts=CUT):  # light to paint. line: 1 its own dark line, 'soft' one step only over other things, 0 none, or a colour
        if not m.any(): return m
        k = np.digitize(np.broadcast_to(L, m.shape), cuts); c, a = s.c[W], s.a[W]; C = R.C if isinstance(R, Ramp) else np.array([rgb(q) for q in R]); c[m] = C[k][m]
        if line: o = grow1(m) & ~m; o = o & a if line == 'soft' else o; c[o] = rgb(R[0] if line == 'soft' else R.line if line == 1 else line); a |= o
        a |= m; return m
    def poly(s, P, R, l=.6, gx=-.16, gy=-.14, tex=None, line=1, edge=.13):
        P = np.array(P, float); W, X, Y = s.win(P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max()); m = np.zeros(X.shape, bool)
        for (x0, y0), (x1, y1) in zip(P, np.roll(P, -1, 0)):
            if y0 != y1: m ^= ((Y > min(y0, y1)) & (Y <= max(y0, y1))) & (X > x0 + (Y - y0) * (x1 - x0) / (y1 - y0))
        x0, y0, x1, y1 = P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max(); L = l + gx * ((X - x0) / max(1, x1 - x0) - .5) + gy * ((Y - y0) / max(1, y1 - y0) - .5)
        if tex: L = L + tex(X - x0, Y - y0)
        if edge: p = np.pad(m, 1); L = L + edge * (m & (~p[:-2, 1:-1] | ~p[1:-1, :-2])) - edge * (m & (~p[2:, 1:-1] | ~p[1:-1, 2:]))
        return s.lay(W, m, L, R, line)
    def box(s, x0, y0, x1, y1, R, l=.6, **k): return s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], R, l, **k)
    def ball(s, cx, cy, rx, ry, R, l=.5, line=1, spec=1, tex=None, rot=0, k=.42, cut=None):
        q = max(rx, ry); W, X, Y = s.win(cx - q, cy - q, cx + q, cy + q); a = np.radians(rot); dx, dy = X - cx, Y - cy; u = (dx * np.cos(a) + dy * np.sin(a)) / rx; v = (-dx * np.sin(a) + dy * np.cos(a)) / ry; d = u * u + v * v; m = d < 1
        if cut: m &= cut(X, Y)
        z = np.sqrt(np.clip(1 - d, 0, 1)); nx = dx / max(rx, ry); ny = dy / max(rx, ry); n = np.sqrt(nx * nx + ny * ny + z * z) + 1e-6; g = (nx * SUN[0] + ny * SUN[1] + z * SUN[2]) / n; L = l - .12 + k * g
        if tex: L = L + tex(u * rx + 50, v * ry + 50)
        s.lay(W, m, L, R, line)
        if spec and min(rx, ry) > 3: s.dots([(cx - rx * .38, cy - ry * .48)] + ([(cx - rx * .38 + 1, cy - ry * .48), (cx - rx * .38, cy - ry * .48 + 1)] if min(rx, ry) > 7 else []), R[6])
        return m
    def beam(s, x0, y0, x1, y1, w, R, l=.58, stripe=None, line=1, w1=None, tex=None, k=.3):  # a pole or a beam in any direction. stripe: (other ramp, length, phase) winds round it
        w1 = w if w1 is None else w1; d = np.hypot(x1 - x0, y1 - y0) + 1e-6; ux, uy = (x1 - x0) / d, (y1 - y0) / d; q = max(w, w1) / 2; W, X, Y = s.win(min(x0, x1) - q, min(y0, y1) - q, max(x0, x1) + q, max(y0, y1) + q); a = (X - x0) * ux + (Y - y0) * uy; b = -(X - x0) * uy + (Y - y0) * ux; h = (w + (w1 - w) * np.clip(a / d, 0, 1)) / 2; h = np.maximum(h, .55)
        m = (np.abs(b) <= h) & (a >= -.3) & (a <= d + .3); sg = 1 if (-uy * SUN[0] + ux * SUN[1]) > 0 else -1; v = b / h * sg; L = l + k * v * .8 - .1 * v * v; L = L + (tex(a, b) if tex else 0); s.lay(W, m, L, R, line)
        if stripe: R2, ln, ph = stripe; z = m & (((a + b * .8) / ln + ph) % 1 < .5); s.lay(W, z, L, R2, 0)
        return m
    def lathe(s, cx, cy, prof, R, tilt=.3, n=0, ph=0., l=.5, tex=None, pat=None, cap=None, line=1, k=.44, capl=.62, lean=0., seam=.16):  # a round body: prof is (radius, height over cy) from the foot up. R may be a list of ramps: n fields wind round it and turn with ph
        Rs = R if isinstance(R, list) and isinstance(R[0], Ramp) else [R]; P = np.array(prof, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; N = max(4, int(d[-1] * 1.6)); q = np.linspace(0, d[-1], N); r = np.interp(q, d, P[:, 0]); h = np.interp(q, d, P[:, 1]); rm = r.max(); hm = h.max()
        W, X, Y = s.win(cx - rm - abs(lean) * hm, cy - h.max() - rm * tilt, cx + rm + abs(lean) * hm, cy - h.min() + rm * tilt); T = np.full(X.shape, np.nan); dr = np.gradient(r); dh = np.gradient(h); A = np.zeros(X.shape); cols = X[0]
        for i in range(N):  # the far side first: on a flat roof one sees a little of it
            c = cx + lean * h[i]; u = (cols - c) / max(r[i], .01); ok = np.abs(u) < 1; by = cy - h[i] - r[i] * tilt * np.sqrt(np.clip(1 - u * u, 0, 1)); e_ = (Y >= by - .7) & (Y < by + 1.3) & ok; T[e_] = i; A[e_] = np.broadcast_to(PI - np.arcsin(np.clip(u, -1, 1)), Y.shape)[e_]
        for i in range(N):
            c = cx + lean * h[i]; u = (cols - c) / max(r[i], .01); ok = np.abs(u) < 1; fy = cy - h[i] + r[i] * tilt * np.sqrt(np.clip(1 - u * u, 0, 1)); by = cy - h[i] - r[i] * tilt * np.sqrt(np.clip(1 - u * u, 0, 1)); e_ = (Y <= fy + .7) & (Y >= np.where(i == 0, np.where(dr[0] > -.02, by, cy - h[0]), fy - .9)) & ok; T[e_] = i; A[e_] = np.broadcast_to(np.arcsin(np.clip(u, -1, 1)), Y.shape)[e_]
            if i == N - 1: top = (Y <= fy + .3) & (Y >= by) & ok
        hole = ndimage.binary_closing(np.pad(~np.isnan(T), 4), np.ones((3, 3)), 2)[4:-4, 4:-4]; hole = ndimage.binary_fill_holes(hole) & np.isnan(T)  # no holes where the far side meets the near side
        if hole.any(): near_ = ndimage.distance_transform_edt(np.isnan(T), return_distances=False, return_indices=True); T[hole] = T[tuple(near_)][hole]; A[hole] = A[tuple(near_)][hole]
        m = ~np.isnan(T); I = np.where(m, T, 0).astype(int); nr, nz = dh[I], -dr[I]; z_ = np.hypot(nr, nz) + 1e-6; nr, nz = nr / z_, nz / z_; g = np.sin(A) * nr * SUN[0] + np.cos(A) * nr * .52 - nz * SUN[1] * .9; L = l - .2 + k * g; sd = (A / TAU + ph) % 1; S = q[I] / d[-1]; idx = np.zeros(X.shape, int)
        if n: f = sd * n; idx = np.floor(f).astype(int) % len(Rs); L = L - seam * ((f % 1) < np.clip(n / (TAU * np.maximum(r[I], 1) * np.maximum(np.cos(A), .25)), 0, .5)) + .08 * np.sin((f % 1) * PI)
        if tex: L = L + tex(sd * TAU * rm, q[I])
        if pat: idx2, dl = pat(sd, S); idx = np.where(idx2 >= 0, idx2, idx); L = L + dl
        for j, R_ in enumerate(Rs): s.lay(W, m & (idx == j), L, R_, 0)
        if line: o = grow1(m) & ~m; s.c[W][o] = rgb(Rs[0].line if line == 1 else line); s.a[W] |= o
        if r[-1] > 1: s.lay(W, top, capl - .12 * (cols - cx) / rm + 0 * Y, cap or Rs[0], 0); e_ = ring(top) & m; s.c[W][e_ & (Y > cy - h[-1])] = rgb((cap or Rs[0])[5]); s.c[W][e_ & (Y <= cy - h[-1])] = rgb((cap or Rs[0])[2])
        return m
    def tube(s, P, w, R, l=.52, stripe=None, belly=None, tex=None, line=1, n=90, smooth=1, round_=1, k=.38):  # a thick soft line: snakes, slides, arms, ropes. w may be a function of 0..1. stripe: (ramp, length in dots, phase)
        C = curve(P, n) if smooth else np.array(P, float); f = w if callable(w) else (lambda t: w + 0 * t); q = float(np.max(f(np.linspace(0, 1, 20)))) + 1; W, X, Y = s.win(C[:, 0].min() - q, C[:, 1].min() - q, C[:, 0].max() + q, C[:, 1].max() + q); ds = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]
        D = np.full(X.shape, 9e9); S = np.zeros(X.shape); V = np.zeros(X.shape); tot = ds[-1]; T = np.zeros(X.shape); NX = np.zeros(X.shape); NY = np.zeros(X.shape)
        for i in range(len(C) - 1):
            ax, ay = C[i]; bx, by = C[i + 1] - C[i]; L2 = bx * bx + by * by + 1e-9; t = ((X - ax) * bx + (Y - ay) * by) / L2; t = np.clip(t, 0, 1); dx, dy = X - ax - t * bx, Y - ay - t * by; d = np.hypot(dx, dy); N = d <= D; D[N] = d[N]; S[N] = (ds[i] + t * (ds[i + 1] - ds[i]))[N]; NX[N] = dx[N]; NY[N] = dy[N]; V[N] = ((-dx * by + dy * bx) / np.sqrt(L2))[N]
        h = np.maximum(f(S / tot), .5); m = D < h; u = V / h; nz = np.sqrt(np.clip(1 - (D / h) ** 2, 0, 1)); g = NX / h * SUN[0] + NY / h * SUN[1] + nz * SUN[2]; L = l - .14 + k * g
        if tex: L = L + tex(S, V + 50)
        s.lay(W, m, L, R, line)
        if stripe: R2, ln, ph = stripe; s.lay(W, m & ((S / ln + ph) % 1 < .5), L, R2, 0)
        if belly: s.lay(W, m & (u * belly[1] > .25), L + .08 - .2 * ((S % 4) < 1), belly[0], 0)
        return m
    def line(s, P, c, w=1): s.path([(x, y) for x, y in P], c, w)
    def rope(s, x0, y0, x1, y1, c='8c6840', sag=0, w=1): s.line([(x0 + (x1 - x0) * i / 16, y0 + (y1 - y0) * i / 16 + 4 * sag * (i / 16) * (1 - i / 16)) for i in range(17)], c, w)
    def bunt(s, x0, y0, x1, y1, n, Rs, sag=6, z=5):  # a string of small flags
        s.rope(x0, y0, x1, y1, '5c4048', sag)
        for i in range(n):
            t = (i + .5) / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 4 * sag * t * (1 - t); R = Rs[i % len(Rs)]; x = int(x)
            for j in range(z): w = (z - j) / 2; s.dots([(x + a, y + 1 + j) for a in range(-int(w), int(w) + 1)], R[4 if j < 2 else 3]); s.dots([(x + int(w), y + 1 + j)], R[1])
    def bulbs(s, P, t=0., cols=('fff29c', 'f8704c'), off='8c5834', run=3, big=0):  # lamps that run: every third one is dark
        for i, (x, y) in enumerate(P):
            on = (i + int(t * run * 2.999)) % run != 0; c = cols[i % len(cols)] if on else off; x, y = int(x), int(y); s.dots([(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)], c); s.dots([(x + 1, y + 1)], off if on else '5c3424')
            if on: s.dots([(x, y)], 'fffef0')
    def flag(s, x, y, w, h, R, t=0., pole=14, R2=None, d=1, tail=1):  # a flag that waves, on its pole; x y is the foot of the pole
        s.beam(x, y, x, y - pole, 1.2, WOOD, line=1); s.ball(x + .5, y - pole - 1, 1.6, 1.6, GOLD, .7, spec=0); W, X, Y = s.win(x - w - 3, y - pole - 4, x + w + 3, y - pole + h + 5); u = (X - x - 1) * d / w; wy = y - pole + 1 + 1.4 * np.sin(u * 5 - t * TAU) * np.clip(u * 2, 0, 1); v = (Y - wy) / h; m = (u > 0) & (u < 1) & (v > 0) & (v < 1)
        if tail: m &= (u < .68) | (np.abs(v - .5) * 2 > (u - .68) / .32)
        L = .62 + .16 * np.sin(u * 5 - t * TAU + 1) - .06 * v; s.lay(W, m, L, R)
        if R2: s.lay(W, m & (np.abs(v - .5) < .18), L, R2, 0)
    def glow(s, pts): s.lights = getattr(s, 'lights', []) + list(pts)
    def put(s, o, x, y, flip=False, foot=None):  # another drawing on this one; x y is where its foot (middle below) comes
        c, a = o.c, o.a
        if flip: c, a = c[:, ::-1], a[:, ::-1]
        h, w = a.shape; fx, fy = foot or (w // 2, h); x0, y0 = int(round(x)) - fx, int(round(y)) - fy; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(s.w, x0 + w), min(s.h, y0 + h)
        if X1 <= X0 or Y1 <= Y0: return
        m = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; s.c[Y0:Y1, X0:X1][m] = c[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0][m]; s.a[Y0:Y1, X0:X1] |= m
    def rows(s, x, y, rows, cols, line=None, flip=False):  # set dot by dot; x y is the upper left
        rows = [r[::-1] for r in rows] if flip else rows; x, y = int(round(x)), int(round(y))
        if line:
            for j, r in enumerate(rows):
                for i, ch in enumerate(r):
                    if ch != '.': [s.dots([(x + i + a, y + j + b)], line) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if not (0 <= j + b < len(rows) and 0 <= i + a < len(rows[j + b]) and rows[j + b][i + a] != '.')]
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != '.': s.dots([(x + i, y + j)], cols[ch])
    def dark(s, x0, y0, x1, y1, by=.7):  # shade falls on a part
        W = (slice(max(0, int(y0)), max(0, int(y1))), slice(max(0, int(x0)), max(0, int(x1)))); m = s.a[W]; s.c[W][m] = (s.c[W][m] * np.array([by * .96, by * .97, min(1, by * 1.1)])).clip(0, 255).astype(int)
# --- letters for signs, three dots wide
ABC = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!?-. ', '757557 656567 744447 655556 746447 746444 745557 557555 722227 311157 556655 444447 577555 575555 755557 757444 755573 757655 743117 722222 555557 555552 555775 552255 557222 712447 755557 262227 717447 717117 557111 747117 747557 711222 757557 757117 222202 717202 007000 000002 000000'.split()))
ABC.update(A='255755', N='655555', B='656556', R='656655', O='255552', D='655556', M='577555', W='555772', G='345553', Q='255573', S='342116', C='344443')
def word(e, x, y, text, c, sh=None):
    for ch in text.upper():
        for j, d in enumerate(ABC.get(ch, '000000')):
            for i in range(3):
                if int(d) >> (2 - i) & 1:
                    if sh: e.dots([(x + i + 1, y + j + 1)], sh)
                    e.dots([(x + i, y + j)], c)
        x += 4
def sign(e, cx, y, text, R=RED, R2=GOLD, c='fff6e0', h=12):  # a painted board with a name on it
    w = len(text) * 4 + 9; e.box(cx - w / 2, y, cx + w / 2, y + h, R2, .6); e.box(cx - w / 2 + 2, y + 2, cx + w / 2 - 2, y + h - 2, R, .42, line=0, edge=.08); word(e, int(cx - len(text) * 2 + .5), int(y + h / 2 - 3), text, c, R[0])
# --- what stands on the ground of almost every ride
def deck(e, cx, f, rx, ry, h=7, R=PINE, side=RED, n=0, ph=0., t=0., trim=GOLD, tex='ring', lamps=0):  # a round platform: its floor of boards, its painted side, lamps along the edge. f is the lowest dot
    cy = f - ry - h; Rs = side if isinstance(side, list) and isinstance(side[0], Ramp) else [side]; e.lathe(cx, f - ry, [(rx, 0), (rx, h)], Rs, ry / rx, n, ph, .58, cap=R); W, X, Y = e.win(cx - rx, cy - ry, cx + rx, cy + ry); u, v = (X - cx) / rx, (Y - cy) / ry; d = np.hypot(u, v); m = d < .965; a = np.arctan2(v, u) / TAU
    L = .60 - .12 * u - .05 * v; L = L + (-.26 * (((d * rx) % 6) < 1) + .06 * np.sin(a * 60) if tex == 'ring' else -.24 * (((a + ph) * 24 % 1) < np.clip(.6 / np.maximum(d * rx * .26, .5), .05, .4)) if tex == 'rays' else planks(5)(X, Y) if tex == 'boards' else 0); e.lay(W, m, L, R, 0); z = (d > .965) & (d < 1.0); e.lay(W, z, .74 - .2 * u, trim, 0)
    if lamps: e.bulbs([(cx + rx * np.sin(q) * .99, cy + ry * np.cos(q) + h * .5) for q in np.linspace(-1.45, 1.45, lamps)], t)
    return cy
def steps(e, cx, f, w, n=3, R=PINE, d=3):  # a few steps up to the deck
    for i in range(n)[::-1]: e.box(cx - w / 2 - i, f - (n - i) * d, cx + w / 2 + i, f - (n - i - 1) * d, R, .74 - .06 * i, edge=.14)
def rail(e, P, h=9, R=WHITE, post=2, c=None):  # posts and two bars
    for (x0, y0), (x1, y1) in zip(P, P[1:]): e.line([(x0, y0 - h + 1), (x1, y1 - h + 1)], R.line); e.line([(x0, y0 - h), (x1, y1 - h)], R[5]); e.line([(x0, y0 - h / 2), (x1, y1 - h / 2)], R[3])
    for x, y in P: e.beam(x, y, x, y - h, 1.4, R, .6); e.dots([(x, y - h - 1)], GOLD[5])
def booth(e, x, f, R=TEAL, roof=RED, w=17, h=24):  # the small house where one pays
    e.box(x - w / 2, f - h, x + w / 2, f, R, .56, tex=planks(4, .16)); e.box(x - w / 2 + 3, f - h + 5, x + w / 2 - 3, f - h + 14, DARK, .3, line=CREAM[4]); rider(e, x, f - h + 15, seed=int(x + f), pose='head'); e.box(x - w / 2 - 1, f - h + 14, x + w / 2 + 1, f - h + 16, CREAM, .7); e.poly([(x - w / 2 - 3, f - h + 1), (x - w / 4, f - h - 8), (x + w / 4, f - h - 8), (x + w / 2 + 3, f - h + 1)], roof, .58); [e.poly([(x + a, f - h), (x + a * .5, f - h - 7), (x + (a + 4) * .5, f - h - 7), (x + a + 4, f - h)], CREAM, .7, line=0, edge=0) for a in (-9, -1, 7)]; e.ball(x, f - h - 10, 2, 2, GOLD, .7, spec=0)
def grass(e, P, R=LEAF):  # a few blades against the foot
    for x, y, n in P:
        for i in range(n): h = 2 + (i * 7 + int(x)) % 3; e.dots([(x + i * 2 - n + (j > 1) * (i % 2), y - j) for j in range(h)], R[3 + (i + 1) % 3])
def blob(e, cx, cy, r, R=LEAF, seed=0, l=.5, line=1, flat=.85):  # a round of leaves: many small heads, each with its own light
    g = np.random.default_rng(seed); W, X, Y = e.win(cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2); m = np.zeros(X.shape, bool); L = np.zeros(X.shape); n = int(10 + r * 1.6); pts = sorted([(r * .8 * np.sqrt(g.random()), g.random() * TAU) for _ in range(n)], key=lambda p: p[0] * np.sin(p[1]) * -1); pts = pts[::-1]
    for d, a in pts[::-1]:
        x, y = cx + d * np.cos(a), cy + d * np.sin(a) * flat; q = r * g.uniform(.22, .36); u, v = (X - x) / q, (Y - y) / (q * .85); z = u * u + v * v < 1; L[z] = (l - .02 + .26 * (-(x - cx) / r * .45 - (y - cy) / r * .75) + .20 * (-u * .5 - v * .8) - .12 * ((u * u + v * v) > .66) * (v > 0))[z]; m |= z
    L = L + .16 * (FINE[:X.shape[0], :X.shape[1]] - .5); return e.lay(W, m, L, R, line)
# --- guests in the seats
SHIRTS = [RED, BLUE, YEL, TEAL, PINK, VIOLET, ORANGE, LIME, WHITE, SKY, GREEN, ROSE]
FACE = ['..sssssss..', '.sssssssss.', '.sssssssss.', '.swkssskws.', '.sskssskss.', '.psssssssp.', '..ssmmmss..', '...SSSSS...']
def person_of(seed):
    g = np.random.default_rng(seed * 7919 + 13); return dict(skin=SKINS[g.integers(4)], hair=HAIRS[[0, 0, 0, 1, 1, 2, 3, 4][g.integers(8)]], style=['short', 'long', 'bun', 'afro', 'scarf', 'cap', 'tails', 'curl', 'straw', 'short', 'long', 'bald'][g.integers(12)], shirt=SHIRTS[g.integers(12)], hat=SHIRTS[g.integers(12)], beard=g.random() < .25)
def head(e, x, y, p, back=False, happy=1):  # x is the middle, y the chin
    x = int(round(x)) - 5; y = int(round(y)) - 11; K, H, T = p['skin'], p['hair'], p['hat']; st = p['style']; c = dict(s=K[4], S=K[3], w='fffdf4', k='1c1424', p=K[3] if K is SKINS[3] else 'f08c7c', m='8c2c34' if happy else K[1], h=H[3], H=H[4], d=H[2], D=H[1], t=T[4], T=T[3], u=T[5], v=T[2]); L = H.line
    if st == 'long': e.rows(x - 1, y + 2, ['.hhhhhhhhhhd.'] + ['hhhhhhhhhhhdd'] * 9 + ['hhh......hdd'], c, L)
    if st == 'tails': e.rows(x - 3, y + 4, ['.hh...........hd.', 'hHh...........hdd', 'hhh...........hdd', '.hd...........dd.'], c, L)
    if st == 'afro': e.ball(x + 5.5, y + 3.5, 8.5, 7.5, H, .42, tex=grain(.5), spec=0)
    if st == 'scarf': e.rows(x - 1, y - 1, ['....ttttt....', '..tuuttttTT..', '.tuutttttTTT.', '.tuttttttTTv.', 'ttuttttttTTvv', 'ttttttttttTvv', 'tttttttttTTvv', 'tttttttttTTvv', 'tttttttttTTvv', 'tttttttttTTvv', '.ttttttttTvv.', '..tttttttvv..', '.ttttttttTvv.'], c, T.line)
    F = FACE if not back else ['..hhhhhhh..', '.hhHHhhhhd.', '.hHHhhhhdd.', '.hhhhhhhdd.', '.hhhhhhhdd.', '.hhhhhhdDd.', '..hhhhddd..', '...SSSSS...']
    if not (back and st == 'scarf'): e.rows(x, y + 3, F, c, L if st != 'scarf' else None)
    if st == 'scarf' and not back: e.rows(x, y + 2, ['.ttttttttt.', 'ttt.....ttt', 'tt.......tt', 't.........t', 't.........t', 't.........t', 'tt.......tt', 'ttt.....tTT'], c)
    if st in ('short', 'long', 'bun', 'tails', 'curl'): e.rows(x, y, ['...hhhhh...', '.hhHHHhhhd.', 'hhHHhhhhhdd', 'hhHhhhhhhdd', 'hhhhdhhhddd' if seed_of(p) else 'hhhhhh.hhdd', 'hh.......dd', 'h.........d'] if not back else ['...hhhhh...', '.hhHHHhhhd.', 'hhHHhhhhhdd', 'hhHhhhhhhdd'], c, L)
    if back and st in ('short', 'long', 'bun', 'tails', 'curl'): e.rows(x, y + 3, F, c)
    if st == 'curl': [e.dots([(x + a, y + b)], H[5] if (a + b) % 3 else H[1]) for a, b in ((1, 1), (3, 0), (5, 1), (7, 0), (9, 2), (2, 3), (4, 3), (6, 3), (8, 3), (0, 4))]
    if st == 'bun': e.ball(x + 5.5, y - 2, 3, 2.6, H, .5, spec=0)
    if st == 'afro' and not back: e.rows(x, y + 3, FACE, c)
    if st == 'cap': e.rows(x - 1, y, ['...ttttttt...', '..tuutttTTv..', '.tuuttttTTTv.', '.tttttttTTTv.', 'vvvvvvvvvvvvv'], c, T.line)
    if st == 'straw': e.rows(x - 3, y - 1, ['.....ttttttt.....', '....tuutttTTv....', '....tutttTTTv....', '....vvvvvvvvv....', 'uuuutttttttTTTTvv', '.ttttttttTTTTvvv.'], dict(t=PINE[4], u=PINE[5], T=PINE[3], v=T[3]), PINE.line)
    if st == 'bald': e.dots([(x + 3, y + 3), (x + 4, y + 3), (x + 3, y + 4)], K[5])
    if p['beard'] and st in ('short', 'bald', 'cap', 'straw') and not back: e.rows(x, y + 8, ['.h.......d.', '.hhhhhhhdd.', '..hh...dd..', '...hhhdd...'], c)
def seed_of(p): return id(p['shirt']) // 64 % 2
def rider(e, x, y, seed=0, pose='up', p=None, t=0., back=False, kid=False):  # x middle, y where the lap is hidden by the seat. pose: up, hold, wave, head
    p = p or person_of(seed); x = int(round(x)); y = int(round(y)); S, K = p['shirt'], p['skin']
    if pose == 'head': e.rows(x - 5, y - 4, ['.sssssssss.', 'ssssssssssS', 'ssssssssssS', 'ssssssssssS'], dict(s=S[4], S=S[2]), S.line); head(e, x, y - 4, p, back); return
    e.rows(x - 5, y - 8, ['..sskkkss..', '.ssssssssS.', 'sssssssssSS', 'ssssssssSSS', 'ssssssssSSS', 'sssssssSSSS', 'sssssssSSSS', '.ssssssSSS.'], dict(s=S[4], S=S[3], k=K[3]), S.line)
    w = int(round(np.sin(t * TAU + seed)))
    if pose in ('up', 'wave'):
        for sd in ((-1, 1) if pose == 'up' else (1,)): X = x + sd * 7 - (sd > 0); e.line([(X, y - 7), (X + sd * 2 + w, y - 15)], S.line, 3); e.line([(X + (sd < 0), y - 7), (X + sd * 2 + w + (sd < 0), y - 15)], S[4 if sd < 0 else 3], 1); e.line([(X + 1 + (sd < 0), y - 7), (X + 1 + sd * 2 + w, y - 15)], S[3], 1); e.rows(X + sd * 2 + w - (sd > 0) * 0, y - 19, ['ss', 'ss', 'ss'], dict(s=K[4]), K.line)
    head(e, x, y - 8, p, back)
    if pose == 'hold': e.rows(x - 5, y - 3, ['ss.......sS'], dict(s=K[4], S=K[3]), K.line)
def crowd(e, P, seed=0, **k):
    for i, (x, y) in enumerate(P): rider(e, x, y, seed + i, **k)
def base(e, x0, x1, f, h=7, R=PINE, R2=RED, tex=None, deep=9):  # a long stage of boards, its floor seen from above, its painted front
    e.box(x0, f - h - deep, x1, f - h, R, .66, tex=tex or planks(8, .2)); e.box(x0, f - h, x1, f, R2, .48, tex=planks(12, .2)); e.line([(x0, f - h), (x1 - 1, f - h)], R[5])
def loc(x, y, a=0., d=1):  # a frame that turns: gives the place of a dot (u along, v down)
    c, s = np.cos(a), np.sin(a); return lambda u, v: (x + u * d * c - v * s, y + u * d * s + v * c)
def pool(e, cx, cy, rx, ry, t=0., R=WATER, edge=STONE, h=5, tex=None):  # a round pool with an edge of stone
    if edge: e.lathe(cx, cy + h, [(rx, 0), (rx, h)], edge, ry / rx, tex=tex or bricks(9, 5), cap=edge, capl=.72)
    W, X, Y = e.win(cx - rx, cy - ry, cx + rx, cy + ry); k = 5 if edge else 0; u, v = (X - cx) / (rx - k), (Y - cy) / (ry - k * .6); m = u * u + v * v < 1; w = np.sin(Y * 1.15 + 1.6 * np.sin(X * .13 + t * TAU) + np.sin(X * .31 - t * TAU)); e.lay(W, m, .46 + .1 * v + .22 * (w > .86) - .1 * (w < -.9), R, edge.line if edge else 1); z = m & (v < -np.sqrt(np.clip(1 - u * u, 0, 1)) + .22); e.lay(W, z, .24 + 0 * u, R, 0)
def waterbox(e, x0, y0, x1, y1, t=0., R=WATER, line=1, l=.46):  # a stretch of water with waves that run
    W, X, Y = e.win(x0, y0, x1, y1); m = (X > x0) & (X < x1) & (Y > y0 + np.sin(X * .2 + t * TAU)) & (Y < y1); w = np.sin(Y * 1.15 + 1.6 * np.sin(X * .11 + t * TAU) + np.sin(X * .29 - t * TAU)); top = Y < y0 + 2 + np.sin(X * .2 + t * TAU); e.lay(W, m, l + .22 * (w > .84) - .1 * (w < -.9) + .36 * top - .1 * (Y - y0) / max(1, y1 - y0), R, line)
def hull(e, x, y, L, h, R, trim=GOLD, a=0., rise=.35, n=4, l=.58, d=1, sharp=2.6, draw=True):  # a boat from the side: L long, h deep, its ends rise. x y is the middle of its edge. Gives the edge line
    q = loc(x, y, a, d); S = np.linspace(-1, 1, 33); top = [q(u * L / 2, -rise * h * abs(u) ** sharp * 2) for u in S]; bot = [q(u * L / 2 * .97, h * (1 - abs(u) ** 2.6) - rise * h * abs(u) ** sharp * 1.9 * 1.) for u in S[::-1]]
    if draw:
        e.poly(top + bot, R, l)
        for k in range(1, n): e.line([q(u * L / 2 * .97, k / n * (h * (1 - abs(u) ** 2.6)) - rise * h * abs(u) ** sharp * 2) for u in np.linspace(-.93, .93, 60)], R[1])
        e.tube(top, 1.5, trim, .6, smooth=0)
    return q, lambda u: q(u * L / 2, -rise * h * abs(u) ** sharp * 2)
def track(e, C, f=None, R=RED, R2=STEEL, sup=WHITE, step=22, gauge=5, tie=7, w=1.5, cross=1, skip=()):  # a coaster's track from the side: legs to the ground, ties, two rails. C are its points
    C = np.array(C, float)
    if f is not None:
        L = [(x, y) for x, y, a in along(C, step=step, off=step / 2) if y < f - 6 and not any(u < x < v for u, v in skip)]
        if cross:  # braces run from leg to leg, like a real frame
            for (x0, y0), (x1, y1) in zip(L, L[1:]):
                if abs(x1 - x0) < step * .35 or abs(x1 - x0) > step * 1.2: continue
                t_ = max(y0, y1) + 8
                for yy in np.arange(f - 2, t_ + 16, -30): e.beam(x0, yy, x1, yy - 24, 1.4, sup, .36, line='soft') if (int(yy - f) // 30) % 2 else e.beam(x1, yy, x0, yy - 24, 1.4, sup, .36, line='soft')
        for x, y in L: e.beam(x, y + 3, x, f, 3, sup, .52)
    for x, y, a in along(C, step=tie): e.beam(x + np.sin(a) * 1, y - 1, x - np.sin(a) * gauge, y + gauge * abs(np.cos(a)) + 1, 1.6, R2, .5)
    for k, l in ((0, .42), (1, .6)): e.tube([(x - np.sin(a) * gauge * k * .9, y + gauge * k * abs(np.cos(a))) for x, y, a in along(C, step=4)], w, R, l, smooth=0)
def train(e, C, t, n, gap, car, off=0., close=0):  # cars on the line; car(q, i, x, y, a) draws one. a flat copy of the track gives place and lean
    C = np.array(C, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; L = d[-1]
    for i in range(n)[::-1]:
        s = ((t + off) % 1) * L - i * gap; s = s % L if close else s
        if not 0 <= s <= L: continue
        x, y = np.interp(s, d, C[:, 0]), np.interp(s, d, C[:, 1]); x2, y2 = np.interp(min(s + 6, L), d, C[:, 0]), np.interp(min(s + 6, L), d, C[:, 1]); x1, y1 = np.interp(max(s - 6, 0), d, C[:, 0]), np.interp(max(s - 6, 0), d, C[:, 1]); a = np.arctan2(y2 - y1, x2 - x1); car(loc(x, y, a), i, x, y, a)
def roof(e, x0, y, x1, h, R, over=6, slope=.22, tex=None, curl=0, trim=GOLD):  # a roof seen from the front. curl lifts its corners
    w = x1 - x0; S = np.linspace(0, 1, 21); eave = [(x0 - over + (w + 2 * over) * u, y - curl * (abs(2 * u - 1) ** 4)) for u in S]; top = [(x1 - w * slope, y - h), (x0 + w * slope, y - h)]
    if curl: top = [(x1 - w * slope, y - h)] + [(x0 + w * slope, y - h)]; eave = eave
    mid = [(x1 + over - (w * slope + over) * u, y - curl * (1 - u) ** 3 - h * u ** 1.5) for u in np.linspace(.15, .9, 5)]; mil = [(x0 + w - (b - x0), c) for b, c in mid[::-1]]; e.poly(eave + mid + top + mil, R, .58, gx=-.2, tex=tex or tiles(6, 5)); e.tube([(a, b) for a, b in eave], 1.5, trim, .6, smooth=0); e.tube([(x0 + w * slope - 1, y - h), (x1 - w * slope + 1, y - h)], 2, trim, .6, smooth=0)
def lantern(e, x, y, r, R, t=0., lit=1, h=1.1):  # a paper lantern on its string; x y is where it hangs
    e.line([(x, y - 4), (x, y)], '4a2c28'); e.lathe(x, y + 2 * r * h, [(r * .4, 0), (r * .85, r * .35), (r, r * h), (r * .85, r * 1.75), (r * .4, r * 2 * h)], R, .2, 8, 0, .62 if lit else .5); e.box(x - r * .4, y - 1, x + r * .4, y + 1, GOLD, .6, line=0, edge=0); e.line([(x, y + 2 * r * h + 2), (x + np.sin(t * TAU), y + 2 * r * h + 6)], GOLD[4])
def img(e): return e.image()
