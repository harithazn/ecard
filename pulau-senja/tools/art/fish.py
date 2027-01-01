# The fish, drawn dot by dot: a body with its own back and belly line, fins with rays, scales, light from the upper left. python fish.py [names] -> f2/NAME.png
import sys, os, math
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator as PI
W, H = 64, 48
def hx(s): return np.array([int(s[i:i+2], 16) for i in (0, 2, 4)], float) / 255
def lin(c): return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def unl(c): c = np.clip(c, 0, 1); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]]); M2 = np.array([[.2104542553, .793617785, -.0040720468], [1.9779984951, -2.428592205, .4505937099], [.0259040371, .7827717662, -.808675766]]); I1, I2 = np.linalg.inv(M1), np.linalg.inv(M2)
def lab(c): return M2 @ np.cbrt(M1 @ lin(c))
def rgb(l): return unl(I1 @ ((I2 @ l) ** 3))
def shade(c, k): # k steps lighter or darker. Light goes warm, shade goes to violet
    l = lab(c).copy(); g = 1 + (.05 * min(0, k) if k < 0 else -.07 * k); l[1] *= g; l[2] *= g; l[0] = min(.985, max(.12, l[0] + k * .075 * (1 if k < 0 else min(1, (1.02 - l[0]) * 3.2)))); l[1] += .006 * max(0, -k); l[2] += .009 * k; return rgb(l)
def mix(a, b, t): return a * (1 - t) + b * t
def hsh(x, y, s=0): n = math.sin(x * 127.1 + y * 311.7 + s * 74.7) * 43758.5453; return n - math.floor(n)
def noise(x, y, s=0):
    X, Y = math.floor(x), math.floor(y); u, v = x - X, y - Y; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); return (hsh(X, Y, s) * (1 - u) + hsh(X + 1, Y, s) * u) * (1 - v) + (hsh(X, Y + 1, s) * (1 - u) + hsh(X + 1, Y + 1, s) * u) * v
class Pic:
    def __init__(s): s.eyes = []; s.c = np.zeros((H, W, 3)); s.a = np.zeros((H, W), bool); s.z = np.zeros((H, W), int)
    def put(s, x, y, c, z=1):
        x, y = int(x), int(y)
        if 0 <= x < W and 0 <= y < H: s.c[y, x] = c; s.a[y, x] = True; s.z[y, x] = z
    def line(s, pts, c, z=9, under=None):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
            for i in range(n + 1): s.put(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c, z)
    def done(s): # a dark line in the colour of what it goes around, lighter where the light falls
        out = np.zeros((H, W, 4), np.uint8); ink = hx('2a1838')
        for y in range(H):
            for x in range(W):
                if s.a[y, x]: out[y, x] = [*(np.clip(s.c[y, x], 0, 1) * 255).round(), 255]; continue
                N = [(x + a, y + b) for a, b in ((0, 1), (1, 0), (-1, 0), (0, -1)) if 0 <= x + a < W and 0 <= y + b < H and s.a[y + b, x + a]]
                if N: c = np.mean([s.c[b, a] for a, b in N], 0); top = (x, y + 1) in N and (x, y - 1) not in N; q = lab(c); q[0] = min(q[0], .62); out[y, x] = [*(np.clip(mix(shade(rgb(q), -3 if top else -4), ink, .22 if top else .45), 0, 1) * 255).round(), 255]
        return Image.fromarray(out)
def fin(p, base, tip, col, rays=7, z=0, cut=.16, back=None, k0=0, edge=None, s_dark=0, curl=0): # a skin between rays: base and tip are lists of points
    bx, by = [PI(np.linspace(0, 1, len(base)), [q[i] for q in base]) for i in (0, 1)]; tx, ty = [PI(np.linspace(0, 1, len(tip)), [q[i] for q in tip]) for i in (0, 1)]; votes = {}
    for i in range(221):
        s = i / 220; fr = (s * rays) % 1; gap = math.sin(math.pi * fr); ex = 1 - cut * gap ** .8; X0, Y0, X1, Y1 = float(bx(s)), float(by(s)), float(tx(s)), float(ty(s))
        for j in range(91):
            t = j / 90 * ex; cu = curl * math.sin(t * math.pi) * 2; votes.setdefault((math.floor(X0 + (X1 - X0) * t + cu * (Y1 - Y0) / 20), math.floor(Y0 + (Y1 - Y0) * t + cu * (X0 - X1) / 20)), []).append((s, t / ex, min(fr, 1 - fr)))
    for (x, y), L in votes.items():
        if len(L) < 14: continue
        s, t, r = np.mean(L, 0); c = col(s, t) if callable(col) else col; k = k0 + (.9 if r < .17 else -.75) + (t - .5) * 1.1 - s_dark * s
        if edge is not None and t > .84: c = edge; k = .2
        p.put(x, y, shade(c, round(k * 2) / 2), z)
def little(p, most=32):
    ys, xs = np.nonzero(p.a); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; w, h = x1 - x0, y1 - y0; want = min(most - 2, 19 + (max(w, h) - 26) * 11 / 34); s = max(w, h) / max(want, 18); o = Pic(); C = lambda c: unl(c); lc = lin(np.clip(p.c, 0, 1)); n = 6
    for Y in range(int(h / s) + 1):
        for X in range(int(w / s) + 1):
            acc = np.zeros(3); m = 0
            for i in range(n):
                for j in range(n):
                    a, b = int(x0 + (X + (i + .5) / n) * s), int(y0 + (Y + (j + .5) / n) * s)
                    if a < W and b < H and p.a[b, a]: acc += lc[b, a]; m += 1
            if m >= n * n * .42: c = lab(unl(acc / m)); c[1:] *= 1.1; o.put(X + 1, Y + 1, rgb(c), 5)
    for x, y, r, ring, pup in p.eyes:
        X, Y = int((x + .5 - x0) / s) + 1, int((y + .5 - y0) / s) + 1; c = hx(ring)
        for a in range(-1, 2):
            for b in range(-1, 2):
                if r > 1 or abs(a) + abs(b) < 2: o.put(X + a, Y + b, shade(c, 1 if b < 0 else -.8), 8)
        o.put(X, Y, hx(pup), 9); r > 1 and (o.put(X + 1, Y, hx(pup), 9), o.put(X, Y + 1, mix(hx(pup), c, .35), 9), r > 2 and o.put(X + 1, Y + 1, hx(pup), 9), o.put(X - (r > 2), Y - 1, np.ones(3), 9))
    return o
LX, LY, LZ = -.36, -.74, .57
class Body:
    def __init__(s, x0, cy, L, top, bot, bend=0, tailup=0): s.x0, s.cy, s.L = x0, cy, L; s.T = PI([q[0] for q in top], [q[1] for q in top]); s.B = PI([q[0] for q in bot], [q[1] for q in bot]); s.bend = bend; s.tu = tailup
    def c(s, u): return s.cy + s.bend * math.sin(u * math.pi) - s.tu * u * u
    def at(s, u, v): # v: -1 on the back, 1 on the belly
        return (s.x0 + u * s.L, s.c(u) + (v * float(s.B(u)) if v > 0 else v * float(s.T(u))))
    def edge(s, u0, u1, v, n=5, tuck=.82): return [s.at(u0 + (u1 - u0) * i / (n - 1), v * tuck) for i in range(n)]
    def draw(s, p, col, scales=1, gloss=1, z=5, soft=0):
        for y in range(H):
            for x in range(W):
                u = (x + .5 - s.x0) / s.L
                if not 0 <= u <= 1: continue
                d = y + .5 - s.c(u); t, b = float(s.T(u)), float(s.B(u))
                if d < -t or d > b: continue
                v = d / (t if d < 0 else b) if (t if d < 0 else b) > .01 else 0; sl = (float(s.T(min(1, u + .03))) - float(s.T(max(0, u - .03)))) / (.06 * s.L) * (1 if d < 0 else 0) - (float(s.B(min(1, u + .03))) - float(s.B(max(0, u - .03)))) / (.06 * s.L) * (1 if d > 0 else 0)
                nz = math.sqrt(max(.0, 1 - v * v * .96)); nx = -sl * abs(v) * .8 if d < 0 else sl * abs(v) * .8; nx -= max(0, .14 - u) * 4; ln = math.sqrt(nx * nx + v * v + nz * nz); lum = (nx * LX + v * LY + nz * LZ) / ln; k = (lum - .5) * 4.6; c, kk = col(u, v, x, y)
                if v > .72: k += .9 # light from the water below
                row = math.floor((d + 60) / 2); ph = (x + (row % 2) * 2) % 4
                if scales and .3 < u < .97 and -.86 < v < .7: k += (-.8 if ph == 0 else .45 if ph == 1 else 0) * scales * ((d + 60) % 2 < 1 or ph != 1)
                if gloss and -.62 < v < -.3 and .16 < u < .78 and hsh(x // 3, 0, 3) > .2: k += 1.15 * gloss
                p.put(x, y, shade(c, max(-3, min(3, round((k + kk) * 1.5) / 1.5))), z)
    def gill(s, p, c, u=.27, r=.62, k=-2.4):
        for i in range(-10, 11): v = i / 10 * r; x, y = s.at(u + .045 * (1 - (v / r) ** 2), v); p.put(x, y, shade(c, k), 6); p.put(x + 1, y, shade(c, k + 3.2), 6) if i % 2 == 0 and v < .3 else 0
def eye(p, x, y, r=2, ring='f4e8b0', lid=None, pup='140c20'): # r 2: five dots across
    x, y = int(x), int(y); p.eyes.append((x, y, r, ring, pup)); R = {1: 1.5, 2: 2.3, 3: 3.25}[r]; c = hx(ring)
    for b in range(-4, 5):
        for a in range(-4, 5):
            d = math.hypot(a, b)
            if d > R: continue
            q = hx(pup) if d < R - .95 else shade(c, 1 if b < 0 else -1); p.put(x + a, y + b, q, 8)
    if r == 1: p.put(x, y, hx(pup), 8); return
    if r == 2: [p.put(x + a, y + b, hx(pup), 8) for a in (-1, 0, 1) for b in (-1, 0, 1)]; p.put(x - 1, y - 1, np.ones(3), 8); p.put(x + 1, y + 1, mix(hx(pup), hx('7aa8e8'), .6), 8); return
    [p.put(x + a, y + b, np.ones(3), 8) for a, b in ((-1, -1), (0, -1), (-1, 0))]; p.put(x + 1, y + 1, mix(hx(pup), hx('7aa8e8'), .6), 8)
ALL = {}
def fish(f): ALL[f.__name__.rstrip('_')] = f; return f
