# The easel: what one drawing by hand needs. A model in clay for the light, then paint in a few steps, then every dot that is wrong is put right by name.
# Light comes from the upper left and a little from the front, as everywhere in the game.
import numpy as np
from PIL import Image
SUN = np.array([-.48, -.72, .5]); SUN = SUN / np.linalg.norm(SUN)
Z = [1.]  # how large we draw: 1 is the drawing's own size. Shapes get smaller, lines stay one dot, and what is set dot by dot (eyes, beaks, feet) keeps its dots
def px(n): return int(np.ceil(n * Z[0] - 1e-6))
def G(h, w): return (np.mgrid[0:px(h), 0:px(w)] + .5) / Z[0]
def size(z):
    def on(f):
        def g(*a, **k):
            old = Z[0]; Z[0] = z
            try: return f(*a, **k)
            finally: Z[0] = old
        g.z = z; return g
    return on
def spot(pts, at=None):  # where dots land when we draw smaller: the group moves, its dots stay side by side
    pts = list(pts); z = Z[0]
    if z == 1 or not pts: return pts
    if at is None and len(pts) > 8: return [(x * z, y * z) for x, y in pts]
    ax, ay = at or pts[0]; return [(int(ax * z) + int(x) - int(ax), int(ay * z) + int(y) - int(ay)) for x, y in pts]
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
class Easel:
    def __init__(s, w, h): s.W, s.H = w, h; w, h = px(w), px(h); s.at = None; s.w, s.h = w, h; s.c = np.zeros((h, w, 3), int); s.a = np.zeros((h, w), bool); s.part = np.zeros((h, w), int); s.n = 0; s.lines = {}
    mat = None  # indoors.py: which dots are made of wood and cloth whose colour the game chooses
    def stuff(s, m, ramp):
        if s.mat is not None: s.mat[m] = getattr(ramp, 'mat', 0)
    def grid(s): y, x = (np.mgrid[0:s.h, 0:s.w] + .5) / Z[0]; return x, y
    def has(s, x, y): x, y = int(x * Z[0]), int(y * Z[0]); return 0 <= x < s.w and 0 <= y < s.h and s.a[y, x]
    # paint a part: mask, light 0..1, ramp from dark to light, edges between the steps. line: colour of its contour (None: no contour)
    def paint(s, m, light, ramp, cuts=None, line=None, lit=None, where='all'):
        light = light + np.zeros((s.h, s.w)); s.n += 1; cuts = cuts or [(i + 1) / len(ramp) for i in range(len(ramp) - 1)]; k = np.digitize(light, cuts); C = np.array([rgb(r) for r in ramp]); s.c[m] = C[np.clip(k, 0, len(ramp) - 1)][m]; s.a |= m; s.part[m] = s.n; s.stuff(m, ramp)
        if line:
            p = np.pad(m, 1); up, dn, lf, rt = p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]; e = m & ~(up & dn & lf & rt); s.c[e] = rgb(line)
            if lit: t = e & (~up | ~lf) & dn & rt; s.c[t] = rgb(lit)
        return s.n
    def dots(s, pts, col):
        for x, y in spot(pts, s.at):
            x, y = int(x), int(y)
            if 0 <= x < s.w and 0 <= y < s.h: s.c[y, x] = rgb(col); s.a[y, x] = True; s.stuff((y, x), col)
    def wipe(s, pts):
        for x, y in pts: s.a[y, x] = False
    def path(s, P, col, wide=1):
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
            for i in range(n + 1): x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n; s.dots([(int(x) + a, int(y) + b) for a in range(wide) for b in range(wide)], col)
    def shadow(s, m, by=.72):  # what lies in the shade of another part
        s.c[m & s.a] = (s.c[m & s.a] * np.array([by * .96, by * .97, by * 1.1])).clip(0, 255).astype(int)
    def image(s): return Image.fromarray(np.dstack([s.c, np.where(s.a, 255, 0)]).astype('uint8'), 'RGBA')
def show(ims, path, z=14, bg=(146, 190, 92), cols=3):
    w = max(i.width for i in ims) * z + 16; h = max(i.height for i in ims) * z + 16; rows = -(-len(ims) // cols); S = Image.new('RGB', (w * min(cols, len(ims)), h * rows), bg)
    for k, i in enumerate(ims): j = i.resize((i.width * z, i.height * z), 0); S.paste(j, (k % cols * w + (w - j.width) // 2, k // cols * h + (h - j.height) // 2), j)
    S.save(path)
# clay: a height field seen from the front and a little from above. f(x, y, z) < 0 is inside. Gives mask, normal and depth
def clay(w, h, f, tilt=32, zr=40, step=.5, scale=1):
    t = np.radians(tilt); y, x = G(h, w); h, w = y.shape; D = np.full((h, w), np.nan); fwd = np.array([0, np.sin(t), -np.cos(t)])  # the eye looks down a little
    def at(z): return x, y * np.cos(t) - z * np.sin(t), z * np.cos(t) + y * np.sin(t)
    hit = np.zeros((h, w), bool); Z = np.zeros((h, w))
    for z in np.arange(zr, -zr, -step):
        q = f(*at(z)) < 0; new = q & ~hit; Z[new] = z; hit |= new
    e = .35; F = lambda X, Y, W: f(X, Y, W); X, Y, W = at(Z); N = np.stack([F(X + e, Y, W) - F(X - e, Y, W), F(X, Y + e, W) - F(X, Y - e, W), F(X, Y, W + e) - F(X, Y, W - e)], -1); N = N / (np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9)
    return hit, N, (X, Y, W), Z

# A leaf lying over something: middle, length, width, angle (degrees, where the tip points), teeth, how much the far half turns away from the light
def leaf(e, cx, cy, ln, wd, ang, ramp, line, teeth=5, deep=.16, squash=.8, bend=0, vein=None, light=0):
    X, Y = e.grid(); a = np.radians(ang); dx, dy = X - cx, (Y - cy) / squash; u = (dx * np.cos(a) + dy * np.sin(a)) / ln; v = (-dx * np.sin(a) + dy * np.cos(a)) / wd; v = v - bend * u * u; t = np.clip(u, 0, 1)
    edge = np.sin(np.pi * np.clip(t, 0, 1) ** .72) ** .62 * (1 - deep * (.5 + .5 * np.cos(t * np.pi * 2 * teeth)))
    m = (u > 0) & (u < 1) & (np.abs(v) < edge); side = np.where(v < 0, 1, -1) * (1 if np.cos(a) >= 0 else -1)
    q = np.abs(v) / np.maximum(edge, .05); rib = np.cos((t * teeth - q * .9) * np.pi * 2)
    L = .52 + .17 * side - .16 * q * (side < 0) + .1 * q * (side > 0) + .1 * rib - .12 * t + light
    e.paint(m, L, ramp, line=line); c = vein or ramp[-1]
    for i in range(int(ln * 2)):
        k = i / (ln * 2)
        if .06 < k < .82: x, y = cx + np.cos(a) * k * ln - np.sin(a) * bend * k * k * wd, cy + (np.sin(a) * k * ln + np.cos(a) * bend * k * k * wd) * squash; e.dots([(int(x), int(y))], c)
    return m
# Shade one part throws on another: the same paint, some steps down its own ramp, never a grey film
def shade(e, m, ramp, by=2, to=None):
    R = [rgb(r) for r in ramp]; 
    for y, x in zip(*np.nonzero(m & e.a)):
        c = tuple(e.c[y, x])
        if c in R: i = R.index(c) - by; e.c[y, x] = R[i] if i >= 0 else rgb(to or ramp[0])
# A broad leaf with points (pumpkin, melon, squash): middle where the stalk meets it, radius, where the biggest point looks, how flat it lies
def broad(e, cx, cy, r, ang, ramp, line, flat=.66, pts=5, cut=.26, light=0, over=None, oramp=None, rimlit=True, vein=None, wave=.05, seed=0):
    X, Y = e.grid(); dx, dy = X - cx, (Y - cy) / flat; p = (np.degrees(np.arctan2(dy, dx)) - ang + 540) % 360 - 180; d = np.hypot(dx, dy) / r
    gap = 300 / pts; k = np.clip(np.round(p / gap), -(pts // 2), pts // 2); q = (p - k * gap) / (gap / 2); size = 1 - .13 * np.abs(k); R = size * (1 - cut * np.abs(q) ** 1.5) + wave * np.cos(np.radians(p * 11 + seed)); R = np.where(np.abs(p) > 150, .34, R)
    m = d < R; lob = np.radians(ang + k * gap); lx, ly = np.cos(lob), np.sin(lob); turn = -(np.sign(q) * (-ly * SUN[0] + lx * SUN[1])); 
    L = .5 + .2 * (-(lx * .62 + ly * .78)) * np.clip(d * 1.5, 0, 1) - .13 * np.sign(q) * np.sign(-(-ly * .62 + lx * .78)) * -1 - .2 * np.clip(d - .62, 0, 1) + .06 * np.cos(d * 17 + np.abs(q) * 3) + light
    if over is not None:
        sh = np.zeros_like(m)
        for a, b in ((0, -1), (-1, -1), (0, -2), (1, -1), (1, 0), (1, 1), (2, 1)): sh |= np.roll(np.roll(m, b, 0), a, 1)
        shade(e, sh & over & ~m, oramp)
    e.paint(m, L, ramp, line=line); mm = np.pad(m, 1); inn = m & mm[:-2, 1:-1] & mm[2:, 1:-1] & mm[1:-1, :-2] & mm[1:-1, 2:]
    for j in range(-(pts // 2), pts // 2 + 1):
        a = np.radians(ang + j * gap); n = int(r * 2.2); 
        for i in range(n):
            t = i / n * .74 * (1 - .13 * abs(j)); x, y = int(cx + np.cos(a) * t * r), int(cy + np.sin(a) * t * r * flat)
            if 0 <= x < e.w and 0 <= y < e.h and inn[y, x]: e.c[y, x] = rgb(vein or ramp[-1])
    if rimlit:  # the edge toward the light gets a light line just inside the dark one
        c = np.roll(np.roll(~inn & m, 1, 0), 0, 1) & inn & (L > .5); e.c[c] = rgb(ramp[-2])
    return m
