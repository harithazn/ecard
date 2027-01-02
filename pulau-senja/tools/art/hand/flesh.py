# Flesh and fur: bodies from soft shapes that grow into each other, legs with a knee, and the two kinds of coat (curls and hair)
from easel import *
def ball(c, r, rot=0):
    a = np.radians(rot); ca, sa = np.cos(a), np.sin(a)
    def f(x, y, z): dx, dy, dz = x - c[0], y - c[1], z - c[2]; u, v = dx * ca + dy * sa, -dx * sa + dy * ca; k0 = np.sqrt((u / r[0]) ** 2 + (v / r[1]) ** 2 + (dz / r[2]) ** 2) + 1e-9; k1 = np.sqrt((u / r[0] ** 2) ** 2 + (v / r[1] ** 2) ** 2 + (dz / r[2] ** 2) ** 2) + 1e-9; return k0 * (k0 - 1) / k1
    return f
def limb(a, b, r1, r2):
    a, b = np.array(a, float), np.array(b, float); d = b - a; dd = d @ d
    def f(x, y, z): t = np.clip(((x - a[0]) * d[0] + (y - a[1]) * d[1] + (z - a[2]) * d[2]) / dd, 0, 1); return np.sqrt((x - a[0] - t * d[0]) ** 2 + (y - a[1] - t * d[1]) ** 2 + (z - a[2] - t * d[2]) ** 2) - (r1 + (r2 - r1) * t)
    return f
def grow(k, *fs):  # parts grow into each other over k dots
    def f(x, y, z):
        q = fs[0](x, y, z)
        for g in fs[1:]: b = g(x, y, z); h = np.clip(.5 + .5 * (b - q) / k, 0, 1); q = b + (q - b) * h - k * h * (1 - h)
        return q
    return f
def model(w, h, f, tilt=12, zr=26, step=.5):
    m, N, P, Z = clay(w, h, f, tilt, zr, step); return m, N
def lit(N, front=.16, low=.1): return np.clip(N @ SUN, -1, 1) * .5 + .44 + front * (N[..., 2] - .5) - low * np.clip(N[..., 1], 0, 1)
# curls: every curl is a small cushion with its own light. Points lie in rows that are never straight
def curls(m, L, size=7, seed=1, amp=.22, edge=.16):
    rng = np.random.default_rng(seed); h, w = m.shape; Y, X = np.mgrid[0:h, 0:w] + .5; pts = []
    for j, y in enumerate(np.arange(-size, h + size, size * .78)):
        for x in np.arange(-size, w + size, size): pts.append((x + (j % 2) * size / 2 + rng.uniform(-.28, .28) * size, y + rng.uniform(-.24, .24) * size, rng.uniform(.86, 1.16)))
    P = np.array(pts); d = np.hypot(X[..., None] - P[:, 0], (Y[..., None] - P[:, 1]) * 1.08) / P[:, 2]; i = np.argsort(d, -1)[..., :2]; d0, d1 = np.take_along_axis(d, i, -1)[..., 0], np.take_along_axis(d, i, -1)[..., 1]; p = P[i[..., 0]]; u, v = (X - p[..., 0]) / (size * .62), (Y - p[..., 1]) / (size * .62)
    gap = d1 - d0; cush = -(u * .5 + v * .8); return L + amp * np.clip(cush, -1, 1) * .8 - edge * (gap < .95) * (cush < .15), (u, v, gap, i[..., 0])
# hair: short strokes that follow the body, seen only where one shade goes over into the next
def hair(shape, flow=(1, .35), length=6, seed=1):
    rng = np.random.default_rng(seed); h, w = px(shape[0]), px(shape[1]); n = rng.uniform(-1, 1, (h, w)); out = np.zeros((h, w)); fx, fy = np.array(flow) / np.hypot(*flow)
    for t in np.arange(-length / 2, length / 2 + .1, 1): out += np.roll(np.roll(n, int(round(t * fy)), 0), int(round(t * fx)), 1)
    return out / out.std()
def ring(m): p = np.pad(m, 1); return m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
# wool as real bumps in the clay: the edge becomes lumpy by itself. Gives a new shape and, for the paint, where in its curl each dot lies
def woolly(f, w, h, size=8, high=2.2, seed=1, tilt=12):
    rng = np.random.default_rng(seed); q = 4; Y, X = np.mgrid[-20 * q:(h + 20) * q, -20 * q:(w + 20) * q] / q; best = np.full(X.shape, 99.); second = np.full(X.shape, 99.); U = np.zeros(X.shape); V = np.zeros(X.shape)
    for j, y in enumerate(np.arange(-18, h + 18, size * .8)):
        for x in np.arange(-18, w + 18, size):
            px, py, k = x + (j % 2) * size / 2 + rng.uniform(-.26, .26) * size, y + rng.uniform(-.22, .22) * size, rng.uniform(.84, 1.18); x0, x1, y0, y1 = [int((t + 20) * q) for t in (px - size * 1.5, px + size * 1.5, py - size * 1.5, py + size * 1.5)]; s = np.s_[max(0, y0):max(0, y1), max(0, x0):max(0, x1)]
            d = np.hypot(X[s] - px, Y[s] - py) / k / (size * .6); new = d < best[s]; second[s] = np.where(new, best[s], np.minimum(second[s], d)); U[s] = np.where(new, (X[s] - px) / size * 1.7, U[s]); V[s] = np.where(new, (Y[s] - py) / size * 1.7, V[s]); best[s] = np.where(new, d, best[s])
    B = np.sqrt(np.clip(1 - np.clip(best, 0, 1.15) ** 2 / 1.33, 0, 1)) * high; at = lambda T, x, y: T[np.clip(((y + 20) * q).astype(int), 0, T.shape[0] - 1), np.clip(((x + 20) * q).astype(int), 0, T.shape[1] - 1)]
    return (lambda x, y, z: f(x, y, z) - at(B, x, y)), (lambda x, y: (at(U, x, y), at(V, x, y), at(second, x, y) - at(best, x, y)))
# Tufts laid on one by one, from the belly up, each over the one below it: m, L = body and its light. back: lumpy mask
def tufts(e, m, L, ramp, size=8, seed=1, r=.68, line=None, off=0, cuts=None, lo=.2, hi=.95):
    rng = np.random.default_rng(seed); h, w = m.shape; Y, X = np.mgrid[0:h, 0:w] + .5; pts = []; lev = np.full((h, w), -1.); M = np.zeros((h, w), bool)
    for j, y in enumerate(np.arange(h + size, -size, -size * .66)):
        row = [(x + (j % 2) * size / 2 + rng.uniform(-.3, .3) * size, y + rng.uniform(-.22, .22) * size, rng.uniform(.82, 1.2)) for x in np.arange(-size, w + size, size * .92)]; rng.shuffle(row); pts += [(a, b + off, c) for a, b, c in row]  # off: how far the body has moved, so that the wool moves with it
    for px, py, k in pts:
        xi, yi = int(px), int(py)
        if not (0 <= xi < w and 0 <= yi < h and m[yi, xi]): continue
        R = size * r * k; dx, dy = (X - px) / R, (Y - py) / (R * .92); d = np.hypot(dx, dy); c = d < 1; base = L[yi, xi]; z = np.sqrt(np.clip(1 - d * d, 0, 1)); q = base + .17 * (-(dx * .5 + dy * .78)) + .07 * (z - .6); q = np.where((d > .78) & (dx * .55 + dy > .12), q - .13, q); q = np.where((d < .72) & (d > .3) & (dx * .6 + dy < -.28), q + .07, q)
        sh = (np.hypot((X - px - .8) / R, (Y - py - 1.6) / R) < 1) & ~c & M; lev[sh] -= .05; lev[c] = q[c]; M |= c
    C = np.array([rgb(c) for c in ramp]); k = np.digitize(lev, cuts or np.linspace(lo, hi, len(ramp) + 1)[1:-1]); e.n += 1; e.c[M] = C[k][M]; e.a |= M; e.part[M] = e.n
    if line: e.c[ring(M)] = rgb(line)
    return M, lev
def thin(m, n):  # n dots smaller all round
    for _ in range(n): m = m & ~ring(m)
    return m
def lift(e, pts, ramp, by=1, only=None, raw=0):  # a line that is only some steps lighter (or darker) than what it runs over
    R = [rgb(r) for r in ramp]; done = set()
    for x, y in (pts if raw else spot(pts)):
        x, y = int(x), int(y)
        if (x, y) in done or not (0 <= x < e.w and 0 <= y < e.h) or not e.a[y, x] or (only is not None and not only[y, x]): continue
        done.add((x, y)); c = tuple(e.c[y, x])
        if c in R: e.c[y, x] = R[max(0, min(len(R) - 1, R.index(c) + by))]
def curve(P, n=60):  # a soft line through its points
    P = np.array(P, float); t = np.linspace(0, 1, n); k = len(P) - 1
    if k == 1: return [tuple(P[0] + (P[1] - P[0]) * s) for s in t]
    from math import comb
    return [tuple(sum(comb(k, i) * (1 - s) ** (k - i) * s ** i * P[i] for i in range(k + 1))) for s in t]
def plume(e, P, R, ramp, line, by=0, n=26, cuts=None, quill=1):  # one feather along a soft line, R: how wide it is from root to tip
    Q = curve(P, n); X, Y = e.grid(); D = np.stack([np.hypot(X - x, Y - y) for x, y in Q], -1); i = D.argmin(-1); t = i / (n - 1); w = np.interp(t, np.linspace(0, 1, len(R)), R); m = D.min(-1) < w; T = np.gradient(np.array(Q), axis=0); tx, ty = T[i, 0], T[i, 1]; l = np.hypot(tx, ty) + 1e-6
    q = np.array(Q); side = ((X - q[i, 0]) * -ty + (Y - q[i, 1]) * tx) / l / np.maximum(w, .5); up = np.sign(-ty * SUN[0] + tx * SUN[1]); L = .56 + .22 * side * up + .1 * t - .1 * (np.abs(side) > .7) * (side * up < 0) - by; e.paint(m, L, ramp, cuts or [.14, .27, .40, .54, .70, .88], line=line); quill and lift(e, Q[5:-4], ramp, quill, thin(m, 1)); return m
def outline(e, inner, line):  # lines inside a body are soft; only the edge against the world gets the dark line
    I = [rgb(c) for c in inner]
    for y, x in zip(*np.nonzero(ring(e.a))):
        if tuple(e.c[y, x]) in I: e.c[y, x] = rgb(line)
