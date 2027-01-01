"""A small ink-and-gouache drawing kit: curves through points, brush lines that swell, flat shadow shapes."""
import math
import os
import numpy as np
import skia

INK = "#150b1c"
FLAT = os.environ.get("INK_FLAT") == "1"  # plain colour shapes with no ink, for trying the cast in other styles
TENSION = 0.55  # below 1 flattens curves into planes, which is what makes a face look carved
SHADOW_SIDE = np.array([-0.80, 0.60])  # light comes from the upper right, so lines swell at the lower left


def rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


def mix(a, b, t):
    c = rgb(a) * (1 - t) + rgb(b) * t
    return "#%02x%02x%02x" % tuple(int(round(min(255, max(0, v)))) for v in c)


def shade(c, t=0.55):
    if FLAT:
        t *= 0.45
    return mix(c, "#2a1048", t)


def light(c, t=0.35):
    return mix(c, "#ffe9b8", t)


def paint(c, a=1.0):
    r, g, b = rgb(c)
    return skia.Paint(AntiAlias=True, Color=skia.Color(int(r), int(g), int(b), int(255 * a)))


def curve(pts, closed=True, step=2.0):
    """Smooth line through points. A third value of 1 makes that point a hard corner."""
    p = [np.array(q[:2], float) for q in pts]
    hard = [len(q) > 2 and q[2] == 1 for q in pts]
    n = len(p)
    out = []
    for i in range(n if closed else n - 1):
        a, b = p[i], p[(i + 1) % n]
        before = p[i - 1] if (closed or i > 0) else a
        after = p[(i + 2) % n] if (closed or i + 2 < n) else b
        d = np.linalg.norm(b - a) + 1e-6
        ta = np.zeros(2) if hard[i] else (b - before) / (np.linalg.norm(b - before) + 1e-6) * d
        tb = np.zeros(2) if hard[(i + 1) % n] else (after - a) / (np.linalg.norm(after - a) + 1e-6) * d
        ta, tb = ta * TENSION, tb * TENSION
        if hard[i]:
            ta = (b - a) * 1.0
        if hard[(i + 1) % n]:
            tb = (b - a) * 1.0
        m = max(2, int(d / step))
        for k in range(m):
            t = k / m
            h = np.array([2 * t**3 - 3 * t**2 + 1, t**3 - 2 * t**2 + t, -2 * t**3 + 3 * t**2, t**3 - t**2])
            out.append(h[0] * a + h[1] * ta + h[2] * b + h[3] * tb)
    if not closed:
        out.append(p[-1])
    return np.array(out)


def to_path(line):
    path = skia.Path()
    path.moveTo(*map(float, line[0]))
    for q in line[1:]:
        path.lineTo(float(q[0]), float(q[1]))
    path.close()
    return path


class Pad:
    def __init__(self, w, h, scale=2, seed=1):
        self.w, self.h, self.k = w, h, scale
        self.surface = skia.Surface(int(w * scale), int(h * scale))
        self.c = self.surface.getCanvas()
        self.c.scale(scale, scale)
        self.rng = np.random.default_rng(seed)

    # -- lines ---------------------------------------------------------------

    def _run(self, line, widths, colour, a=1.0):
        p = paint(colour, a)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        for i in range(len(line) - 1):
            w = float(widths[i])
            if w < 0.15:
                continue
            p.setStrokeWidth(w)
            self.c.drawLine(float(line[i][0]), float(line[i][1]), float(line[i + 1][0]), float(line[i + 1][1]), p)

    def line(self, pts, w=6.0, ends=(0.1, 0.1), colour=INK, belly=0.5, a=1.0):
        """One brush stroke. ends are how much of the full width is left at each tip."""
        ln = curve(pts, False)
        t = np.linspace(0, 1, len(ln))
        left = ends[0] + (1 - ends[0]) * np.clip(t / max(belly, 1e-3), 0, 1) ** 0.7
        right = ends[1] + (1 - ends[1]) * np.clip((1 - t) / max(1 - belly, 1e-3), 0, 1) ** 0.7
        self._run(ln, w * np.minimum(left, right), colour, a)

    def outline(self, ln, w, colour=INK):
        if FLAT:
            return
        nxt = np.roll(ln, -3, 0) - np.roll(ln, 3, 0)
        nrm = np.stack([nxt[:, 1], -nxt[:, 0]], 1)
        nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-6
        area = np.sum(ln[:, 0] * np.roll(ln[:, 1], -1) - np.roll(ln[:, 0], -1) * ln[:, 1])
        if area < 0:
            nrm = -nrm
        side = nrm @ SHADOW_SIDE
        wob = 1 + 0.16 * np.sin(np.arange(len(ln)) * 0.043 + self.rng.random() * 6)
        widths = w * (0.55 + 0.75 * np.clip(side, -0.3, 1)) * wob
        self._run(np.vstack([ln, ln[:1]]), np.append(widths, widths[0]), colour)

    # -- shapes --------------------------------------------------------------

    def shape(self, pts, fill, sh=(), hi=(), ink=6.0, extra=None):
        """Fill, then shadow and light shapes clipped to it, then anything in extra(), then the line."""
        ln = curve(pts)
        path = to_path(ln)
        self.c.drawPath(path, paint(fill))
        self.c.save()
        self.c.clipPath(path, skia.ClipOp.kIntersect, True)
        for s in sh:
            col = shade(fill)
            if isinstance(s, tuple) and isinstance(s[0], str):
                col, s = s
            self.c.drawPath(to_path(curve(s)), paint(col))
        for s in hi:
            col = light(fill)
            if isinstance(s, tuple) and isinstance(s[0], str):
                col, s = s
            self.c.drawPath(to_path(curve(s)), paint(col))
        if extra:
            extra()
        self.c.restore()
        if ink > 0:
            self.outline(ln, ink)
        return path

    def blot(self, pts, colour=INK, a=1.0):
        if FLAT and colour == INK:
            xs, ys = [q[0] for q in pts], [q[1] for q in pts]
            if (max(xs) - min(xs)) * (max(ys) - min(ys)) > 700:
                return
        self.c.drawPath(to_path(curve(pts)), paint(colour, a))

    def feather(self, edge, direction, n, length, w=5.0, colour=INK, jitter=0.25):
        """Short tapering strokes off the edge of a shadow, the way a brush runs dry."""
        ln = curve(edge, False)
        d = np.array(direction, float)
        for i in range(n):
            a = ln[int((i + 0.5) / n * (len(ln) - 1))]
            k = length * (1 - jitter + 2 * jitter * self.rng.random()) * (0.55 + 0.45 * math.sin(math.pi * (i + 0.5) / n))
            m = a + d * k * 0.5 + np.array([d[1], -d[0]]) * k * 0.05
            self.wedge(a - d * 6, a + d * k, w, colour)

    def wedge(self, a, b, w, colour=INK):
        """A single flick: wide where it leaves the shadow, nothing at the tip."""
        a, b = np.array(a, float), np.array(b, float)
        d = b - a
        n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
        m = a + d * 0.45 + n * w * 0.25
        self.c.drawPath(to_path(np.array([a + n * w, m + n * w * 0.35, b, m - n * w * 0.45, a - n * w])), paint(colour))

    def teeth(self, edge, direction, n, length, colour=INK, seed=0):
        """The ragged edge of a black shadow: one shape with long thin points, like a brush dragged off the page."""
        if FLAT:
            return
        ln = curve(edge, False)
        d = np.array(direction, float)
        out = []
        r = np.random.default_rng(seed + 11)
        for i in range(n):
            lo, hi = ln[int(i / n * (len(ln) - 1))], ln[int((i + 0.72) / n * (len(ln) - 1))]
            k = length * (0.45 + 0.75 * r.random()) * (0.45 + 0.55 * math.sin(math.pi * (i + 0.5) / n))
            out += [lo, lo * 0.35 + hi * 0.65 + d * k, hi]
        back = [q - d * 14 for q in ln[::-1]]
        self.c.drawPath(to_path(np.array(out + back)), paint(colour))

    def dot(self, x, y, r, colour=INK, ry=None):
        self.c.drawOval(skia.Rect.MakeLTRB(x - r, y - (ry or r), x + r, y + (ry or r)), paint(colour))

    # -- finishing -----------------------------------------------------------

    def array(self):
        a = self.surface.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
        al = a[..., 3:4]
        return np.concatenate([np.where(al > 0, a[..., :3], 0), al], 2)

    def finish(self, contour=7.0, rim=None, rim_w=7.0, rim_dir=(1, -0.35), grain=0.05):
        """Adds the dry-brush grain, a coloured rim along the dark side and the heavy outer contour."""
        from PIL import Image, ImageFilter
        if FLAT:
            contour, rim, grain = 0, None, 0.0
        a = self.array()
        al = a[..., 3]
        col = a[..., :3]
        lum = col.max(2)
        painted = np.clip((lum - 0.17) / 0.12, 0, 1)
        h, w = al.shape
        r = np.random.default_rng(5)

        def noise(gx, gy):
            n = Image.fromarray((r.random((gy, gx)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
            return np.asarray(n, float) / 255
        streak = noise(max(4, w // 90), max(4, h // 26)) * 0.6 + noise(max(4, w // 30), max(4, h // 10)) * 0.4
        m = np.clip((streak - 0.56) / 0.02, 0, 1) - np.clip((0.40 - streak) / 0.02, 0, 1)
        col = np.clip(col * (1 + grain * m[..., None] * painted[..., None]), 0, 1)
        if rim:
            k = self.k
            dx, dy = int(rim_w * k * rim_dir[0]), int(rim_w * k * rim_dir[1])
            moved = np.zeros_like(al)
            moved[-int(40 * k):] = 1  # no rim along the bottom, where the drawing is simply cut off
            ys, xs = slice(max(0, dy), h + min(0, dy)), slice(max(0, dx), w + min(0, dx))
            yo, xo = slice(max(0, -dy), h + min(0, -dy)), slice(max(0, -dx), w + min(0, -dx))
            moved[ys, xs] = al[yo, xo]
            moved[-int(14 * k):] = 1
            band = np.clip(al - moved, 0, 1) * np.clip((streak - 0.30) / 0.03, 0, 1)
            band = np.asarray(Image.fromarray((band * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), float) / 255
            t = (band * (0.75 + 0.25 * painted))[..., None]
            col = col * (1 - t) + (rgb(rim) / 255) * t
        out = Image.fromarray((np.dstack([col, al]) * 255).astype(np.uint8), "RGBA")
        if contour > 0:
            pad = int(contour * self.k)
            mask = Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(pad * 0.55))
            fat = np.clip((np.asarray(mask, float) / 255 - 0.10) / 0.06, 0, 1)
            under = Image.new("RGBA", out.size, tuple(int(v) for v in rgb(INK)) + (0,))
            under.putalpha(Image.fromarray((fat * 255).astype(np.uint8)))
            under.alpha_composite(out)
            out = under
        return out.resize((self.w, self.h), Image.LANCZOS)
