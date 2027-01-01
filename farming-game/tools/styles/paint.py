"""Ten ways the same view of the farm could look.

    python tools/styles/paint.py folder-of-passes out-folder [style ...]        (needs numpy, scipy, opencv, pillow)

Works from the layers tools/styles/passes.gd takes apart, not from the finished picture.
"""
import sys

import cv2
import numpy as np
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2

rng = np.random.default_rng(4)


def rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255


def load(src):
    def im(n):
        return cv2.cvtColor(cv2.imread(f"{src}/{n}.png"), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    L = type("Layers", (), {})()
    L.now, L.base = im("now"), im("base")
    L.h, L.w = L.base.shape[:2]
    n = im("normal") * 2 - 1
    L.n = n / (np.linalg.norm(n, axis=2, keepdims=True) + 1e-5)
    i = np.round(im("id") * 255).astype(np.int32)
    L.obj, L.row, L.rnd = i[..., 0], i[..., 1], i[..., 2]
    L.ground = L.obj == 0
    L.path = L.ground & (L.row > 100)
    L.people = (L.row == 255) & ~L.ground
    d = im("depth")
    L.depth = np.round(d[..., 0] * 255) + d[..., 1]
    lit = im("light").mean(2) ** 2.2
    L.light = np.clip(lit / 0.79, 0, 1)
    L.cast = L.ground & (L.light < 0.45)
    # Loose tufts of grass: small things that should never get a heavy outline.
    lab, k = nd.label(~L.ground)
    size = np.bincount(lab.ravel(), minlength=k + 1)
    L.tuft = (size[lab] < 900) & ~L.ground & ~L.people
    L.face = np.clip((L.n * np.array([0.35, 0.80, 0.48])).sum(2), 0, 1)
    return L


def noise(h, w, size, seed=0, stretch=(1, 1)):
    """Smooth noise from 0 to 1 with blobs about size pixels across."""
    r = np.random.default_rng(seed)
    g = r.random((int(h / size / stretch[1]) + 3, int(w / size / stretch[0]) + 3)).astype(np.float32)
    g = cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
    return np.clip((g - 0.5) * 1.15 + 0.5, 0, 1)


def blur(a, s):
    return cv2.GaussianBlur(a.astype(np.float32), (0, 0), s)


def step(a, lo, hi):
    t = np.clip((a - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    if np.ndim(t) == 2:
        t = t[..., None]
    return a * (1 - t) + b * t


def differs(a):
    e = np.zeros(a.shape[:2], bool)
    e[:, 1:] |= a[:, 1:] != a[:, :-1]
    e[1:] |= a[1:] != a[:-1]
    return e


def edges(L):
    """Where a pen would go: round objects, round their parts, and along folds."""
    outer = differs(L.obj) | differs(L.path)
    parts = differs(L.row)
    c = np.zeros_like(outer)
    dx = np.abs(np.diff(L.n, axis=1)).sum(2) > 0.55
    dy = np.abs(np.diff(L.n, axis=0)).sum(2) > 0.55
    c[:, 1:] |= dx
    c[1:] |= dy
    # Inside the drawn people, follow their colours.
    col = np.zeros_like(outer)
    col[:, 1:] |= np.abs(np.diff(L.base, axis=1)).sum(2) > 0.34
    col[1:] |= np.abs(np.diff(L.base, axis=0)).sum(2) > 0.34
    near_tuft = nd.binary_dilation(L.tuft, iterations=2)
    return outer & ~near_tuft, parts & ~near_tuft, c & ~L.people & ~L.ground & ~near_tuft, col & nd.binary_erosion(L.people, iterations=3)


def pen(mask, width, shake=0.0, seed=0, soft=0.7):
    """Turns edge pixels into a smooth line of a given width, drawn by a hand that is not quite steady."""
    d = cv2.distanceTransform((~mask).astype(np.uint8), cv2.DIST_L2, 5)
    d = blur(d, 0.8)
    line = 1 - step(d, width * 0.5 - soft, width * 0.5 + soft)
    return shift(line, shake, seed) if shake else line


def shift(a, amount, seed=0, size=60):
    h, w = a.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return cv2.remap(a.astype(np.float32), x + (noise(h, w, size, seed) - 0.5) * 2 * amount, y + (noise(h, w, size, seed + 1) - 0.5) * 2 * amount, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def hsv(c, sat=1.0, val=1.0, hue=0.0):
    x = cv2.cvtColor(np.clip(c, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)
    x[..., 0] = (x[..., 0] + hue) % 360
    x[..., 1] = np.clip(x[..., 1] * sat, 0, 1)
    x[..., 2] = np.clip(x[..., 2] * val, 0, 1)
    return cv2.cvtColor(x, cv2.COLOR_HSV2RGB)


def nearest(c, pal):
    """Each pixel to the closest colour of a small palette, judged by eye distance."""
    lab = cv2.cvtColor(c.astype(np.float32), cv2.COLOR_RGB2LAB).reshape(-1, 3)
    p = cv2.cvtColor(pal.reshape(1, -1, 3).astype(np.float32), cv2.COLOR_RGB2LAB)[0]
    out = np.empty(len(lab), np.int32)
    for i in range(0, len(lab), 200000):
        out[i:i + 200000] = ((lab[i:i + 200000, None] - p[None]) ** 2).sum(2).argmin(1)
    return out.reshape(c.shape[:2])


def paper(h, w, tone="#f6eedd", seed=3, rough=0.05):
    f = noise(h, w, 2.2, seed) * 0.5 + noise(h, w, 7, seed + 1) * 0.3 + noise(h, w, 2, seed + 2, (9, 1)) * 0.2
    return rgb(tone) * (1 - rough + 2 * rough * f)[..., None]


# -- the styles ----------------------------------------------------------------

def gouache(L):
    """Opaque paint, no outlines, every shape made of brush marks."""
    col = hsv(L.base, 0.86, 1.02)
    lit = np.where(L.people, 0.8, blur(L.light, 2.5))
    form = np.where(L.ground | L.people, 0.75, L.face)
    shade_c = mix(col, rgb("#3a4a86"), 0.50) * 0.86
    sun = mix(col * 1.06, rgb("#ffdf9c"), 0.20)
    target = mix(shade_c, sun, step(lit * 0.65 + form * 0.35, 0.28, 0.72))
    # A meadow is never one green.
    g = noise(L.h, L.w, 150, 5)
    meadow = L.ground & ~L.path
    target = np.where(meadow[..., None], mix(target, target * np.array([1.28, 1.05, 0.62]), step(g, 0.45, 0.75) * 0.65), target)
    target = np.where(meadow[..., None], mix(target, target * np.array([0.78, 0.95, 1.12]), step(g, 0.45, 0.2) * 0.6), target)
    target = np.clip(target, 0, 1).astype(np.float32)
    grey = blur(cv2.cvtColor(target, cv2.COLOR_RGB2GRAY), 3)
    gx, gy = cv2.Sobel(grey, cv2.CV_32F, 1, 0), cv2.Sobel(grey, cv2.CV_32F, 0, 1)
    jxx, jyy, jxy = blur(gx * gx, 8), blur(gy * gy, 8), blur(gx * gy, 8)
    along = 0.5 * np.arctan2(2 * jxy, jxx - jyy) + np.pi / 2
    strong = np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2)
    along = np.where(strong > 2e-4, along, 0.45)
    busy = blur((edges(L)[0] | edges(L)[1] | edges(L)[3]).astype(np.float32), 5)
    canvas = np.ones_like(target) * rgb("#c9a46c")
    label = L.obj * 1000 + np.where(L.people, 0, L.row) + L.path * 7
    stamps = {}

    def stamp(r, ang, k):
        key = (r, int(ang / 0.13), k)
        if key not in stamps:
            n = int(r * 2.6) * 2 + 1
            y, x = np.mgrid[-(n // 2):n // 2 + 1, -(n // 2):n // 2 + 1].astype(np.float32)
            a = key[1] * 0.13
            u, v = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)
            hair = np.interp(v / r * 9, np.arange(-12, 13), np.random.default_rng(k).random(25))
            s = (np.abs(v) < r * 0.62) * (np.abs(u) < r * (1.7 + 0.6 * hair))
            stamps[key] = blur(s.astype(np.float32), 0.7) * (0.70 + 0.30 * hair)
        return stamps[key]
    for r, every, need in ((34, 20, 0.0), (17, 11, 0.0), (9, 6.5, 0.012), (4.5, 3.6, 0.055), (2.2, 2.0, 0.13)):
        ys, xs = np.mgrid[0:L.h:every, 0:L.w:every]
        pts = np.stack([ys.ravel(), xs.ravel()], 1) + rng.random((ys.size, 2)) * every
        rng.shuffle(pts)
        small = blur(target, r * 0.45) if r > 5 else target
        for y, x in pts:
            y, x = int(min(y, L.h - 1)), int(min(x, L.w - 1))
            if busy[y, x] < need:
                continue
            m = stamp(r, along[y, x] + rng.normal(0, 0.14), int(rng.integers(5)))
            q = m.shape[0] // 2
            y0, y1, x0, x1 = max(0, y - q), min(L.h, y + q + 1), max(0, x - q), min(L.w, x + q + 1)
            a = m[y0 - y + q:y1 - y + q, x0 - x + q:x1 - x + q]
            a = a * (label[y0:y1, x0:x1] == label[y, x]) if r < 20 else a
            c = (target if r < 20 else small)[y, x] * (1 + rng.normal(0, 0.055)) + rng.normal(0, 0.020, 3)
            canvas[y0:y1, x0:x1] += (c - canvas[y0:y1, x0:x1]) * a[..., None] * 0.94
    # The smallest brush goes back over faces and hands.
    canvas = mix(canvas, target, blur(L.people, 1.0) * 0.62)
    return np.clip(canvas * (0.97 + 0.06 * noise(L.h, L.w, 3, 8))[..., None], 0, 1)


def clear_line(L):
    """One even pen line, flat tints, barely a shadow."""
    o, p, c, k = edges(L)
    col = mix(hsv(L.base, 0.72, 1.12), rgb("#fff6df"), 0.20)
    meadow = L.ground & ~L.path
    col = np.where(meadow[..., None], rgb("#a9cf86"), col)
    col = np.where(L.path[..., None], rgb("#f0d7ab"), col)
    col = mix(col, mix(col, rgb("#7f93c9"), 0.42), (step(blur(L.light, 1.0), 0.42, 0.34)) * (~L.people))
    side = ~L.ground & ~L.people & (L.face < 0.45)
    col = mix(col, mix(col, rgb("#8f8fc0"), 0.22), blur(side, 0.7))
    out = mix(col, rgb("#1d1a26"), np.maximum(pen(o, 3.2, 0.8, 2), pen(k, 1.5, 0.3, 2) * 0.85))
    out = mix(out, rgb("#5d8f52"), blur(L.tuft, 0.8) * 0.9)
    inner = (p | c) & ~(blur((L.row > 0) & (L.face < 2), 1) < 0)
    return mix(out, rgb("#1d1a26"), pen(inner & ~L.ground, 1.9, 0.6, 7) * 0.92)


def pixels(L, W=384):
    """Sixteen-bit: a small grid, a fixed palette, dark edges chosen pixel by pixel."""
    H, q = W * 9 // 16, L.w // W
    pick = lambda a: a[q // 2::q, q // 2::q][:H, :W]
    obj, row, people = pick(L.obj), pick(L.row), pick(L.people)
    small = cv2.resize(L.base, (W, H), interpolation=cv2.INTER_AREA)
    base = np.where(people[..., None], pick(L.base) * 0.35 + small * 0.65, pick(L.base))
    light = cv2.resize(L.light, (W, H), interpolation=cv2.INTER_AREA)
    face, ground, path = pick(L.face), pick(L.ground), pick(L.path)
    bayer = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
    dith = np.tile(bayer, (H // 4 + 1, W // 4 + 1))[:H, :W]
    tone = np.where(ground, np.where(light < 0.45, 0, 2), np.where(people, 2, np.clip(np.floor(light * 1.7 + face * 1.5 + (dith - 0.5) * 0.35), 0, 3)))
    # Shadows lean blue and highlights lean yellow, as pixel artists have always done it.
    ramp = [lambda c: hsv(c, 1.12, 0.56, 18), lambda c: hsv(c, 1.08, 0.78, 8), lambda c: hsv(c, 1.05, 1.0), lambda c: np.clip(hsv(c, 0.88, 1.20, -10), 0, 1)]
    ramps = np.stack([f(base.astype(np.float32)) for f in ramp])
    col = np.take_along_axis(ramps, tone.astype(int)[None, ..., None].repeat(3, 3), 0)[0]
    # Grass as tiles, with the odd blade.
    y, x = np.mgrid[0:H, 0:W]
    t = np.random.default_rng(2).random((16, 16))
    tile = t[(y + (x // 16) * 5) % 16, x % 16]
    meadow = ground & ~path
    col = np.where((meadow & (tile > 0.93))[..., None], hsv(col, 0.95, 1.16), col)
    col = np.where((meadow & (tile < 0.05))[..., None], hsv(col, 1.05, 0.86), col)
    col = np.where((path & (tile > 0.95))[..., None], hsv(col, 1.0, 0.86), col)
    up = np.roll(obj, 1, 0) != obj
    lf = np.roll(obj, 1, 1) != obj
    dn = np.roll(obj, -1, 0) != obj
    rt = np.roll(obj, -1, 1) != obj
    near = pick(L.depth)
    solid = ~ground & (near < 1e9) & (row != 0)
    rim = solid & (up | lf | dn | rt)
    col = np.where(rim[..., None], hsv(col, 1.15, 0.40, 12), col)
    flat = col.reshape(-1, 3)
    pal, _ = kmeans2(flat[rng.choice(len(flat), 9000)].astype(np.float64), 56, minit="++", seed=3)
    col = pal[nearest(col, pal.astype(np.float32))]
    return cv2.resize(np.clip(col, 0, 1).astype(np.float32), (W * q, H * q), interpolation=cv2.INTER_NEAREST)[:L.h, :L.w]


def woodblock(L):
    """A few flat inks pressed from carved blocks, with the grain showing."""
    pal = np.stack([rgb(c) for c in ["#f2e6cb", "#e3cfa2", "#d9a05a", "#c9552f", "#9c3326", "#7d9a6b", "#4f7a5e", "#2f5a58", "#6f9db0", "#2c4f7c", "#1f2f52", "#8a6a4c", "#5a4038", "#d98c8c", "#a8b58a"]])
    flat = cv2.bilateralFilter(hsv(L.base, 0.9, 1.0), 9, 0.1, 5)
    col = pal[nearest(flat, pal)]
    meadow = L.ground & ~L.path
    y = np.linspace(0, 1, L.h, dtype=np.float32)[:, None] * np.ones((1, L.w), np.float32)
    x = np.linspace(0, 1, L.w, dtype=np.float32)[None] * np.ones((L.h, 1), np.float32)
    # Bokashi: the block is wiped so the ink fades across it.
    col = np.where(meadow[..., None], mix(rgb("#4f7a5e"), rgb("#c3c892"), step(y * 0.85 + x * 0.1, 0.05, 0.72)), col)
    col = np.where(L.path[..., None], mix(rgb("#d9b072"), rgb("#f2e6cb"), step(y, 0.0, 0.55)), col)
    col = mix(col, col * np.array([0.60, 0.68, 0.80]), (blur(L.cast, 1.2) > 0.5) * 0.75)
    side = ~L.ground & ~L.people & (L.light < 0.30)
    col = mix(col, col * np.array([0.68, 0.74, 0.88]), (blur(side, 1.3) > 0.5).astype(np.float32))
    col = blur(col, 0.8)
    grain = noise(L.h, L.w, 2.0, 11, (60, 1)) * 0.65 + noise(L.h, L.w, 9, 12, (60, 1)) * 0.35
    grain = shift(grain, 16, 5, 360)
    sheet = paper(L.h, L.w, "#f6ecd6", 9, 0.035)
    col = mix(col, sheet, step(grain, 0.58, 0.85) * 0.30 + 0.04)
    col = np.roll(col, (2, -2), (0, 1))
    o, p, c, k = edges(L)
    key = np.maximum.reduce([pen(o, 3.4, 1.2, 4), pen(k, 1.5, 0.4, 4) * 0.85, pen((p | c) & ~L.ground, 1.8, 1.0, 6) * 0.85])
    key = key * (1 - step(noise(L.h, L.w, 2.4, 17), 0.72, 0.92) * 0.5)
    return mix(col, rgb("#1c2742"), key * 0.95)


def papercut(L):
    """Coloured card, cut and stacked, each layer throwing a little shadow on the one below."""
    col = hsv(L.base, 0.95, 1.05)
    lev = np.where(L.people | L.ground, 1.0, 0.80 + 0.30 * step(L.face, 0.45, 0.62))
    col = np.clip(col * lev[..., None], 0, 1)
    meadow = L.ground & ~L.path
    hills = noise(L.h, L.w, 330, 21) + np.linspace(0, 0.9, L.h)[:, None]
    bands = np.floor(hills * 4.2)
    tint = np.stack([rgb(c) for c in ["#2f8063", "#3b9068", "#4a9f6b", "#5cae6c", "#72bb70", "#88c677", "#9fd082", "#b0d88c", "#c0df98"]])
    col = np.where(meadow[..., None], tint[np.clip(bands.astype(int), 0, 8)], col)
    col = np.where(L.path[..., None], rgb("#ecc894"), col)
    height = np.where(L.ground, np.where(L.path, 0.6, 1.0 + bands * 0.5), 0) + np.where(L.ground, 0, 60 - L.depth * 0.0)
    shade_m = np.zeros((L.h, L.w), np.float32)
    dep = np.where(L.ground, 400.0, L.depth)
    for k, s, a in ((4, 1.6, 0.55), (11, 4.5, 0.45), (22, 9, 0.30)):
        near = np.roll(dep, (int(k * 0.75), k), (0, 1))
        over = (near < dep - 0.9) & ~((L.obj == np.roll(L.obj, (int(k * 0.75), k), (0, 1))) & (L.row == np.roll(L.row, (int(k * 0.75), k), (0, 1))))
        shade_m = np.maximum(shade_m, blur(over, s) * a)
    b = np.where(meadow, bands, 50)
    for k, s in ((3, 1.5), (9, 4)):
        up = np.roll(b, (k, k // 2), (0, 1))
        shade_m = np.maximum(shade_m, blur((up > b) & (up < 20) & meadow, s) * 0.42)
    rim_p = L.path & ~np.roll(L.path, (6, 3), (0, 1))
    shade_m = np.maximum(shade_m, blur(rim_p, 3.5) * 0.75)
    # Leaves and tiles are separate snips too.
    part = L.rnd + L.row * 256 + L.obj * 65536
    snip = (np.roll(part, (2, 2), (0, 1)) != part) & ~L.ground & ~L.people
    shade_m = np.maximum(shade_m, blur(snip, 1.3) * 0.34)
    col = mix(col, rgb("#1e2250"), np.clip(shade_m, 0, 0.62))
    lit_edge = ((np.roll(part, (-2, -2), (0, 1)) != part) & ~L.ground) | (L.path & ~np.roll(L.path, (-3, -2), (0, 1)))
    col = mix(col, np.ones(3), blur(lit_edge, 0.9) * 0.38)
    fibre = noise(L.h, L.w, 2.0, 31) * 0.5 + noise(L.h, L.w, 2.4, 32, (6, 1)) * 0.25 + noise(L.h, L.w, 2.4, 33, (1, 6)) * 0.25
    return np.clip(col * (0.90 + 0.20 * fibre)[..., None], 0, 1)


def watercolour(L):
    """Pencil first, then washes that pool at their edges and leave the paper to do the light."""
    H, W = L.h, L.w
    sheet = paper(H, W, "#fbf6ea", 41, 0.035)
    o, p, c, k = edges(L)
    col = hsv(L.base, 0.92, 1.05)
    lab = L.obj * 1000 + np.where(L.people, 0, L.row) + L.path * 7
    # How much pigment: more in shade, pools along edges, blooms at random.
    dens = np.where(L.ground, 0.50, 0.62) + 0.34 * (1 - np.where(L.people, 1, blur(L.light, 2.0))) + 0.20 * (1 - np.where(L.ground | L.people, 1, L.face))
    d = cv2.distanceTransform((~(differs(lab) & ~nd.binary_dilation(L.tuft, iterations=2))).astype(np.uint8), cv2.DIST_L2, 5)
    dens = dens + 0.22 * np.exp(-((d - 3.5) / 2.6) ** 2)
    bloom = noise(H, W, 120, 43) * 0.6 + noise(H, W, 40, 44) * 0.4
    dens *= 0.62 + 0.72 * bloom
    line = np.abs(bloom - 0.52)
    dens += 0.10 * (1 - step(line, 0.0, 0.016)) * L.ground
    dens *= 0.90 + 0.22 * noise(H, W, 2.2, 45)
    # A thin dry gap where two wet shapes would have met.
    dens *= step(shift(d, 0.8, 47), 0.5, 2.6)
    g = noise(H, W, 210, 48)
    meadow = L.ground & ~L.path
    col = np.where(meadow[..., None], mix(rgb("#6fa85a"), rgb("#c9c25a"), step(g, 0.45, 0.8)), col)
    col = np.where(meadow[..., None], mix(col, rgb("#4d9a86"), step(g, 0.45, 0.15)), col)
    col = np.where(L.path[..., None], rgb("#d6a877"), col)
    col = mix(col, rgb("#5a62a8"), np.where(L.ground, 1 - blur(L.light, 2.0), (1 - L.light) * 0.45) * 0.55 * ~L.people)
    # The painting stops before the paper does.
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    m = np.minimum(np.minimum(x, W - x) / 90, np.minimum(y, H - y) / 62) + (noise(H, W, 90, 49) - 0.5) * 1.3 + (noise(H, W, 20, 50) - 0.5) * 0.35
    inside = step(m, 0.30, 0.42)
    dens = dens * inside + 0.12 * np.exp(-((m - 0.40) / 0.06) ** 2)
    soak = np.exp(np.log(np.clip(shift(col, 1.6, 51, 30), 0.02, 1)) * np.clip(dens, 0, 1.6)[..., None] * 1.05)
    out = sheet * soak
    lead = np.maximum.reduce([pen(o, 2.0, 1.8, 52, 0.8), pen(o, 1.2, 3.0, 60, 0.7) * 0.5, pen((p | c) & ~L.ground, 1.1, 1.3, 54, 0.7) * 0.55, pen(k, 1.1, 0.5, 52, 0.7) * 0.75])
    lead *= (0.55 + 0.6 * noise(H, W, 2.0, 56)) * step(m, 0.02, 0.2)
    return mix(out, rgb("#4a4450"), np.clip(lead, 0, 1) * 0.80)


def riso(L):
    """Three spot inks on cheap paper, printed as dots and never quite lined up."""
    H, W = L.h, L.w
    col = hsv(L.base, 1.05, 1.0)
    shade_k = np.where(L.people, 1.0, np.where(L.ground, 0.45 + 0.55 * step(L.light, 0.3, 0.5), 0.50 + 0.5 * step(L.light * 0.6 + L.face * 0.4, 0.25, 0.65)))
    col = np.clip(col * shade_k[..., None], 0, 1)
    meadow = L.ground & ~L.path
    col = np.where((meadow & (L.light > 0.4))[..., None], rgb("#7fc07c"), col)
    col = np.where((L.path & (L.light > 0.4))[..., None], rgb("#ffe0b8"), col)
    inks = np.stack([rgb("#ff5a7a"), rgb("#00718f"), rgb("#ffd02e")])
    od = -np.log(np.clip(inks, 0.03, 1))
    want = -np.log(np.clip(col, 0.03, 1)).reshape(-1, 3)
    amt = np.clip(want @ np.linalg.pinv(od), 0, 1.15)
    for _ in range(25):
        amt = np.clip(amt + 0.16 * (want - amt @ od) @ od.T, 0, 1)
    amt = amt.reshape(H, W, 3).astype(np.float32)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    out = paper(H, W, "#f7f1e3", 61, 0.03)
    o, p, c, k = edges(L)
    key = np.maximum.reduce([pen(o, 3.0), pen((p | c) & ~L.ground, 1.5) * 0.9, pen(k, 1.5)])
    for i, (ang, off) in enumerate(((75, (3, -4)), (15, (0, 0)), (0, (-4, 2)))):
        a = blur(amt[..., i], 1.2)
        if i == 1:
            a = np.maximum(a, key)
        a = np.roll(a, off, (0, 1))
        r = np.deg2rad(ang)
        f = 2 * np.pi / 7.5
        dots = (np.cos((x * np.cos(r) + y * np.sin(r)) * f) + np.cos((-x * np.sin(r) + y * np.cos(r)) * f)) * 0.25 + 0.5
        on = step(a * 1.12 - dots, -0.07, 0.07)
        on *= 0.84 + 0.22 * noise(H, W, 2.0, 62 + i) - 0.16 * step(noise(H, W, 260, 66 + i), 0.6, 1.0)
        out = out * (1 - np.clip(on, 0, 1)[..., None] * (1 - inks[i]))
    return out


def early3d(L, H=270):
    """A 1997 console: few pixels, chunky textures, fog, colours shaken into place."""
    W = H * 16 // 9
    q = L.w / W
    ys, xs = (np.arange(H) * q + q / 2).astype(int), (np.arange(W) * q + q / 2).astype(int)
    pick = lambda a: a[ys][:, xs]
    base, people, ground, path, dep = pick(L.base), pick(L.people), pick(L.ground), pick(L.path), pick(L.depth)
    n = np.round(pick(L.n) * 2.0) / 2.0
    vert = np.clip((n * np.array([0.3, 0.8, 0.5])).sum(2), 0, 1.1)
    shadow = pick(blur(L.cast, 4)) > 0.5
    y, x = np.mgrid[0:H, 0:W]
    # Textures sixteen pixels wide, stretched over everything.
    t = np.random.default_rng(7)
    tex = cv2.resize(t.random((32, 32)).astype(np.float32), (64, 64), interpolation=cv2.INTER_NEAREST)
    u, v = (x + y * 2) % 64, (y * 2 - x) % 64
    chunk = tex[v, u]
    col = hsv(base.astype(np.float32), 0.85, 0.95)
    col = np.where((ground & ~path)[..., None], mix(rgb("#4c7a3a"), rgb("#7c9a48"), chunk), col)
    col = np.where(path[..., None], mix(rgb("#9a7850"), rgb("#bf9a6c"), chunk), col)
    lum = np.where(people, 0.95, np.where(ground, 0.92, 0.42 + 0.66 * vert)) * np.where(ground | people, 1.0, 0.88 + 0.20 * chunk)
    col = col * lum[..., None]
    col = np.where(shadow[..., None], col * 0.58, col)
    far = step(dep, np.percentile(dep, 45), np.percentile(dep, 99.5)) * 0.62
    col = mix(col, rgb("#a9b6c8"), far)
    bayer = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - 0.47
    col = np.round(np.clip(col, 0, 1) * 15 + np.tile(bayer, (H // 4 + 1, W // 4 + 1))[:H, :W, None]) / 15
    big = cv2.resize(np.clip(col, 0, 1).astype(np.float32), (L.w, L.h), interpolation=cv2.INTER_NEAREST)
    # As seen on the television it was meant for.
    big = mix(big, blur(big, 1.6), 0.45)
    scan = 1 - 0.10 * (np.arange(L.h) % 4 >= 2)[:, None, None]
    return np.clip(big * scan * 1.06, 0, 1)


def diorama(L):
    """A model on a table: soft plastic and felt, one warm lamp, shallow focus."""
    H, W = L.h, L.w
    col = hsv(L.base, 0.98, 1.12)
    meadow = L.ground & ~L.path
    felt = noise(H, W, 2.2, 71) * 0.6 + noise(H, W, 5, 72) * 0.4
    col = np.where(meadow[..., None], rgb("#7fbf5a") * (0.84 + 0.30 * felt)[..., None], col)
    col = np.where(L.path[..., None], rgb("#e6bf8c") * (0.90 + 0.20 * felt)[..., None], col)
    # The floor is flat, so its distance can be worked out exactly; people are card and throw no gloom behind them.
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    A = np.stack([np.ones(H * W), yy.ravel() / H, xx.ravel() / W, (yy.ravel() / H) ** 2], 1)
    g = np.flatnonzero(L.ground.ravel())[::97]
    fit = np.linalg.lstsq(A[g], L.depth.ravel()[g], rcond=None)[0]
    flat = (A @ fit).reshape(H, W)
    dep = np.where(L.ground | L.people | L.tuft, flat, np.minimum(L.depth, flat)).astype(np.float32)
    occ = np.zeros((H, W), np.float32)
    for r, gain in ((5, 0.55), (14, 0.30), (34, 0.16)):
        mean = blur(dep, r)
        occ += np.clip((dep - mean) * gain / (r ** 0.5), 0, 0.16)
    occ = np.clip(occ * 1.25, 0, 0.72)
    soft = blur(np.where(L.ground, L.light, 1.0), 7) * 0.5 + blur(np.where(L.ground, L.light, 1.0), 2.5) * 0.5
    key = np.where(L.ground, soft, np.where(L.people, 1.0, 0.45 + 0.35 * blur(L.light, 2.5) + 0.25 * L.face))
    lit = mix(rgb("#6f7fc4"), rgb("#fff0cf"), np.clip(key, 0, 1)) * (0.60 + 0.52 * np.clip(key, 0, 1))[..., None]
    out = col * lit * (1 - occ)[..., None] + col * (occ * 0.20)[..., None]
    h = np.array([0.30, 0.82, 0.52]); h /= np.linalg.norm(h)
    gloss = np.clip((blur(L.n, 1.5) * h).sum(2), 0, 1) ** 46
    out += (gloss * 0.34 * (~L.ground) * (~L.people) * np.where(L.light > 0.3, 1, 0))[..., None]
    # A bright bevel along every edge, the way moulded plastic catches light.
    o, p, c, k = edges(L)
    out += (np.roll(pen(o & ~L.ground, 2.6), (2, 1), (0, 1)) * 0.13 * ~L.ground)[..., None]
    out = np.clip(out, 0, 1.2)
    y = np.linspace(0, 1, H)[:, None] * np.ones((1, W))
    away = np.clip(np.abs(y - 0.50) - 0.17, 0, 1) / 0.33
    res = out
    for s, a, b in ((3, 0.05, 0.35), (7, 0.35, 0.70), (13, 0.70, 1.0)):
        res = mix(res, np.stack([blur(out[..., i], s) for i in range(3)], 2), step(away, a, b))
    x = np.linspace(-1, 1, W)[None] * np.ones((H, 1))
    vig = 1 - 0.28 * np.clip(x ** 2 + (2 * y - 1) ** 2 - 0.55, 0, 1)
    res = res * vig[..., None]
    return np.clip(res * 1.04 - 0.01, 0, 1)


def linocut(L):
    """Black, paper and one red. Everything else is the mark of the gouge."""
    H, W = L.h, L.w
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    tone = np.where(L.ground, np.where(L.path, 0.98, 0.64), 0.24 + 0.62 * L.face)
    lum = cv2.cvtColor(L.base, cv2.COLOR_RGB2GRAY)
    tone = np.where(L.ground, tone, tone * 0.55 + lum * 0.58)
    tone = np.where(L.ground, np.where(L.light < 0.45, 0.16, tone), tone * (0.45 + 0.55 * L.light))
    hq = cv2.cvtColor(L.base, cv2.COLOR_RGB2HSV)
    skin = L.people & (hq[..., 0] > 8) & (hq[..., 0] < 32) & (hq[..., 1] > 0.35) & (hq[..., 1] < 0.80) & (hq[..., 2] > 0.30)
    tone = np.where(L.people, np.clip((lum - 0.22) * 2.1, 0.04, 1), tone)
    skin = nd.binary_closing(skin, iterations=2) & (lum > 0.22)
    tone = np.where(skin, 0.80, tone)
    tone = blur(tone, 1.0)
    # Gouge strokes run along each surface.
    side = np.where(L.ground, 0.42, np.arctan2(L.n[..., 2], L.n[..., 0] + 1e-4) * 0.5 + 0.9)
    side = np.where(np.abs(L.n[..., 1]) > 0.7, 0.42, np.round(side * 3) / 3)
    wob = (noise(H, W, 46, 81) - 0.5) * 11
    period = np.where(L.ground, 15.0, np.where(L.people, 5.5, 8.5))
    s = ((-x * np.sin(side) + y * np.cos(side) + wob) / period)
    cell = np.floor(s)
    along = x * np.cos(side) + y * np.sin(side)
    jump = (np.sin(cell * 127.1) * 43758.5) % 1
    cut = (along / np.where(L.ground, 92, 46) + jump * 5) % 1
    taper = np.clip(np.minimum(cut, 1 - cut) * 7, 0, 1) ** 0.6
    wave = np.abs((s % 1) - 0.5) * 2
    white = step(tone * (0.25 + 0.85 * taper) - wave * 0.92, -0.10, 0.06)
    white = np.where(tone > 0.90, 1, white)
    white = np.where(tone < 0.13, 0, white)
    o, p, c, k = edges(L)
    black = np.maximum.reduce([pen(o, 4.6, 1.2, 82), pen((p | c) & ~L.ground, 2.0, 0.8, 84) * 0.95, pen(k, 1.7, 0.4, 82)])
    white = np.where(L.people & (lum > 0.50) & ~skin, 1, white) * (1 - black)
    white = np.maximum(white, blur(L.tuft, 0.8) * 0.9)
    hs = cv2.cvtColor(L.base, cv2.COLOR_RGB2HSV)
    red = ((hs[..., 0] < 32) | (hs[..., 0] > 342)) & (hs[..., 1] > 0.68) & (hs[..., 2] > 0.60) & ~L.ground & ~skin
    roof = (hs[..., 0] > 168) & (hs[..., 0] < 196) & (hs[..., 1] > 0.5) & (L.n[..., 1] > 0.5) & ~L.people & ~L.ground
    spot = np.roll(blur(nd.binary_opening(red | roof, iterations=1), 0.9), (2, 2), (0, 1))
    sheet = paper(H, W, "#f4ead4", 85, 0.04)
    press = 1 - 0.20 * step(noise(H, W, 2.4, 86), 0.70, 0.95) - 0.06 * noise(H, W, 180, 87)
    out = sheet
    out = mix(out, out * rgb("#e0402c"), spot * 0.96 * press)
    ink = (1 - white) * press
    ink = np.where(spot > 0.5, np.maximum(ink * np.where(white < 0.5, 1, 0) * np.where(L.light > 0.3, 0.0, 1.0), black * press), ink)
    return mix(out, rgb("#17131c"), ink)


STYLES = {"gouache": gouache, "clear_line": clear_line, "pixels": pixels, "woodblock": woodblock, "papercut": papercut,
          "watercolour": watercolour, "riso": riso, "early3d": early3d, "diorama": diorama, "linocut": linocut}


def main(src, out, only):
    L = load(src)
    for n in only or STYLES:
        im = np.clip(STYLES[n](L), 0, 1)
        im = cv2.cvtColor((im * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
        cv2.imwrite(f"{out}/{n}.png", im)
        print("painted", n)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
