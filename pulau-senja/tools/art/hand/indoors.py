# What stands inside. Two stuffs of a piece take the colour the house wants: A the wood, B the cloth (A2, B2 the same, darker).
# We draw them in one colour; coded() then writes down for every dot which stuff it is and how light (stuff 1..4, 255, light 0..23), and the game dyes it (src/10z-two-rooms.js, dye)
import os, machines1; from machines1 import *
import made, stuff, farm1
class Hue(str): mat = 0
class Ramp(list):
    mat = 0
    def __getitem__(s, i):
        r = list.__getitem__(s, i)
        if isinstance(i, slice): r = Ramp(r); r.mat = s.mat
        return r
# one colour in 24 steps from its line to its brightest edge: [step, light, strength, turn to the shade, turn to gold]. The same table stands in the game: HAND9
HAND9 = [(0, -.50, .46, 34, 0), (3, -.385, .68, 26, 0), (6, -.27, .86, 17, 0), (9, -.16, .97, 8, 0), (12, -.055, 1.02, 1, 0), (15, .045, .96, 0, 6), (18, .14, .78, 0, 11), (21, .215, .54, 0, 14), (23, .26, .34, 0, 14)]
def lab_of(h):
    r, g, b = [(v / 255 / 12.92 if v / 255 <= .04045 else ((v / 255 + .055) / 1.055) ** 2.4) for v in rgb(h)]; l, m, s = np.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), np.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), np.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b)
    A, B = 1.9779984951 * l - 2.428592205 * m + .4505937099 * s, .0259040371 * l + .7827717662 * m - .808675766 * s; return .2104542553 * l + .793617785 * m - .0040720468 * s, np.hypot(A, B), np.degrees(np.arctan2(B, A))
def rgb_of(L, C, H):
    while True:
        a, b = C * np.cos(np.radians(H)), C * np.sin(np.radians(H)); l, m, s = (L + .3963377774 * a + .2158037573 * b) ** 3, (L - .1055613458 * a - .0638541728 * b) ** 3, (L - .0894841775 * a - 1.291485548 * b) ** 3
        o = np.array([4.0767416621 * l - 3.3077115913 * m + .2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s, -.0041960863 * l - .7034186147 * m + 1.707614701 * s])
        if C < .01 or ((o > -.002) & (o < 1.002)).all(): return [int(round(255 * np.clip(v * 12.92 if v <= .0031308 else 1.055 * max(v, 0) ** (1 / 2.4) - .055, 0, 1))) for v in o]
        C *= .96
def turn(H, to, d): q = (to - H + 540) % 360 - 180; return H + np.sign(q) * min(abs(q), d)
def steps(h):
    L, C, H = lab_of(h); to = 8 if C < .03 or -20 < H < 115 else -70; lo = min(1, max(.62, (L - .10) / .52)); hi = min(1, (.975 - L) / .26); o = []
    for c in range(24):
        i = max(k for k in range(9) if HAND9[k][0] <= c); A = HAND9[i]; B = HAND9[min(i + 1, 8)]; t = (c - A[0]) / max(B[0] - A[0], 1); m, a, b = [A[j] * (1 - t) + B[j] * t for j in range(2, 5)]
        la, lb = [min(L + q[1] * (lo if q[1] < 0 else hi), {0: .27, 3: .46, 6: .62}.get(q[0], 1)) for q in (A, B)]  # a pale thing has a dark line all the same
        o.append(rgb_of(np.clip(la * (1 - t) + lb * t, .12, .975), max(C, .014) * m, turn(turn(H, to, a), 98, b)))
    return o
def darker(h): return '%02x%02x%02x' % tuple(int(np.floor(v * .76 + (14, 4, 12)[i] * .24 + .5)) for i, v in enumerate(rgb(h)))
def ramp_(h, mat=0):
    s = steps(h); q = []
    for c in (3, 6, 9, 12, 15, 18, 21): k = Hue('%02x%02x%02x' % tuple(s[c])); k.mat = mat; q.append(k)
    R = Ramp(q); R.mat = mat; l = Hue('%02x%02x%02x' % tuple(s[0])); l.mat = mat; return R, l
BASE = ['cc8844', None, 'd84838', None]; BASE[1] = darker(BASE[0]); BASE[3] = darker(BASE[2])
(A, AL), (A2, A2L), (B, BL), (B2, B2L) = [ramp_(h, i + 1) for i, h in enumerate(BASE)]
def room(w, h): e = world(w, h); e.mat = np.zeros((e.h, e.w), int); return e
def done(e):
    was = e.a.copy(); o0 = e.own.copy() if hasattr(e, 'own') else None; machines1.done(e); o = e.a & ~was; M = e.mat.copy(); n = np.zeros_like(was)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): a = np.roll(np.roll(was, dy, 0), dx, 1); k = o & a & ~n; M[k] = np.roll(np.roll(e.mat, dy, 0), dx, 1)[k]; n |= k
    e.mat = np.where(o, M, e.mat); return e
def coded(e):  # the picture with its two stuffs written down instead of painted
    c = e.c.copy(); W = np.array([.3, .59, .11])
    for i, h in enumerate(BASE):
        m = e.mat == i + 1; S_ = np.array(steps(h)); c[m, 0] = i + 1; c[m, 1] = 255; c[m, 2] = np.abs((e.c[m] @ W)[:, None] - (S_ @ W)[None]).argmin(1) if m.any() else 0
    return c
def dyed(e, a='cc8844', b='d84838'):
    c = coded(e); o = c.copy()
    for i, h in enumerate((a, darker(a), b, darker(b))): m = e.mat == i + 1; o[m] = np.array(steps(h))[c[m, 2]] if m.any() else 0
    return Image.fromarray(np.dstack([o, np.where(e.a, 255, 0)]).astype('uint8'), 'RGBA')
def raw(e): return Image.fromarray(np.dstack([coded(e), np.where(e.a, 255, 0)]).astype('uint8'), 'RGBA')
def look(G, argv):  # python3 FILE.py OUT.png ZOOM name[:args][@wood,cloth] …
    P = Image.open(here + '/look/person.png').convert('RGBA'); P = P.resize((P.width * 2, P.height * 2), 0); L = []
    for q in argv[3:]:
        q, _, col = q.partition('@'); n, *a = q.split(':'); wood, cloth = (col.split(',') + ['d84838'])[:2] if col else ('cc8844', 'd84838'); r = G[n](*map(int, a)); L.append(dyed(r, wood or 'cc8844', cloth))
    bits.sheet(L + [P], argv[1], int(argv[2]), 2000, (206, 168, 118))
