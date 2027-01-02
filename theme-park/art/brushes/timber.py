# Wood as it lies about: stumps, logs, twigs. Bark is plates with dark gaps, never stripes; a cut shows its rings, its crack and a pale edge under the bark
from stone import *
BARK = ['2e1822', '4c2c30', '704838', '986a44', 'c09058', 'e0ba7c', 'f8e0ac']; BL = '1c0e18'
CUTW = ['6c3c2c', '9c6438', 'cc9450', 'e8bc70', 'f8d894', 'fff0c0', 'ffffe8']
IRON = ['262636', '40434f', '60646e', '878c94', 'aeb4b6', 'd4dad8', 'f8fcf4']; ICUT = ['3c4058', '5c6478', '8890a0', 'b0b8c0', 'd0d8d8', 'e8f0ec', 'ffffff']; IL = '12122a'
def bark(e, m, across, along, l=0., R=BARK, sd=1, z=2.6, long=3.4, calm=0.):  # across 0..1 from the lit side to the dark side; along: dots down the trunk
    h, w = e.a.shape; n = val(400, 400, 1, sd); a = np.clip((across * 9 * (w / 40) + 20).astype(int), 0, 399); q = lambda u, v: n[np.clip(v.astype(int), 0, 399), np.clip(u.astype(int), 0, 399)]
    col = across * np.ptp(np.nonzero(m)[1]) * 1.25 / z; off = (q(np.floor(col) * 7 + 3, np.zeros_like(col)) * 9); row = (along + off) / (long * 2); gap = (col % 1 < .26) | ((row % 1) < .16); tone_ = q(np.floor(col) * 5 + 40, np.floor(row) * 3 + 50)
    L = .66 + l - .40 * across - .10 * (across < .07) + .18 * (tone_ - .5) - .22 * gap * (1 - calm) + .10 * (1 - calm) * ((col % 1 > .26) & (col % 1 < .52)); e.paint(m, L, R, CUT, line=None)
def disc_(e, x, y, rx, ry, R=CUTW, line=BL, B=BARK, sd=3, crack=(), l=0.):  # a cut: bark edge, pale wood, rings that are not round
    X, Y = e.grid(); n = val(e.w, e.h, 5, sd) - .5; u, v = (X - x) / rx, (Y - y) / ry; q = np.hypot(u, v) * (1 + .10 * n); m = q < 1; e.paint(m, .66 + l - .10 * (u * .6 + v * .6), B, CUT, line=None); k = q < .86; rg = (np.hypot(u + .10, v + .05) * (1 + .16 * n) * rx / 2.3) % 1; e.paint(k, .76 + l - .12 * u - .16 * (rg < .36) + .06 * (q > .72), R, CUT, line=None); e.dots([(x - rx * .1 - .5, y - .5), (x - rx * .1 + .5, y - .5)], R[1])
    for C in crack:
        for (x0, y0), (x1, y1) in zip(C, C[1:]): e.dots([(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t) for t in np.linspace(0, 1, 14)], R[1])
    return m
def root(e, P, w, l=0., R=BARK, line=BL):  # thick at the trunk, thin where it goes into the ground
    Q = np.array(curve(P, 60)); X, Y = e.grid(); D2 = np.hypot(X[..., None] - Q[:, 0], Y[..., None] - Q[:, 1]); k = D2.argmin(-1); d = D2.min(-1); t = k / 59; m = d < w * (1 - .78 * t) + .4; n = val(e.w, e.h, 2, int(P[0][0] * 3 + w)); e.paint(m, .58 + l - .15 * (Y - Q[k, 1]) / w - .08 * (X - Q[k, 0]) / w + .16 * (n - .5), R, CUT, line=None); e.dots([tuple(q) for q in Q[8:44:1] + np.array([0, w * .25])], R[1] if l < 0 else R[2]); rim(e, m, line); return m
def stump_(e, x, f, w, h, ry, roots, R=BARK, C=CUTW, line=BL, sd=1, crack=()):
    for P, rw, l in roots: root(e, P, rw, l, R, line)
    X, Y = e.grid(); t = f - h; fl = np.clip((Y - (f - h * .42)) / (h * .42), 0, 1) ** 2 * w * .24; hw = w / 2 + fl; m = (np.abs(X - x) < hw) & (Y > t) & (Y < f + 1 + ry * .25 * np.sqrt(np.clip(1 - ((X - x) / hw) ** 2, 0, 1))); bark(e, m, (X - x + hw) / (2 * hw), Y - t, 0, R, sd, calm=np.clip(fl / (w * .24) * 1.5, 0, .85)); rim(e, m, line); c = disc_(e, x, t, w / 2, ry, C, line, R, sd + 2, crack); rim(e, c, line); return m | c
CAP = ['6c1420', 'a82028', 'dc4038', 'f87858', 'fcb498', 'ffe8dc', 'ffffff']; STEM = ['8c7868', 'c8b498', 'f0e4cc', 'fffcf0', 'ffffff', 'ffffff', 'ffffff']
def shroom(e, x, y, r, R=CAP, line='34081c'):  # a mushroom: cap, white spots, a stem with its shade
    X, Y = e.grid(); m = (np.abs(X - x) < r * .36) & (Y > y - r * 1.1) & (Y < y + .6); e.paint(m, .5 - .3 * (X - x) / r, STEM, CUT, line=None); rim(e, m, line); m = (((X - x) / r) ** 2 + ((Y - y + r * 1.1) / (r * .95)) ** 2 < 1) & (Y < y - r * .75); e.paint(m, .44 - .20 * (X - x) / r - .18 * (Y - y + r * 1.4) / r, R, CUT, line=None); rim(e, m, line); e.dots([(x - r * .45, y - r * 1.45), (x + r * .3, y - r * 1.65), (x + r * .55, y - r * 1.05)], 'fff4e8')
def sprout(e, x, y, d=1):  # a stump is not dead: one green shoot
    stalk(e, [(x, y), (x + d, y - 4), (x + 2 * d, y - 7)], MOSS, 2, 4); lf(e, x + 2 * d, y - 6, 5.5, 2, -90 + 48 * d, .08, MOSS, ML, None, 0, .7, .6, 0); lf(e, x + d, y - 4, 5, 1.9, -90 - 52 * d, .04, MOSS, ML, None, 0, .7, .6, 0)
def stumpa():  # cut clean this year
    e = Easel(52, 42); f = 35; stump_(e, 26, f, 25, 21, 6.2, (([(18, f - 5), (11, f - 1), (4, f + 3)], 4, .04), ([(34, f - 5), (41, f - 1), (48, f + 2)], 4, -.16)), sd=5, crack=([(24, f - 21), (30, f - 19), (36, f - 18)],)); tufts(e, ((9, f + 5, 4), (44, f + 5, 4))); return e
def stumpb():  # the same tree years later: moss on one side, a mushroom, a shoot
    e = Easel(54, 48); f = 41; M = stump_(e, 26, f, 25, 20, 6.2, (([(18, f - 5), (11, f), (4, f + 3)], 4, .04), ([(34, f - 5), (42, f - 2), (49, f + 2)], 4, -.16)), sd=9, crack=([(25, f - 20), (20, f - 23)], [(25, f - 20), (33, f - 18)])); X, Y = e.grid()
    moss(e, M & (X < 17 + 13 * val(e.w, e.h, 3, 77)) & (Y > f - 20 + 5 * val(e.w, e.h, 2.6, 78)), lambda x: f - 8 - .5 * (x - 14) + 2 * np.sin(x * .7), 43, 6); moss(e, M & (X > 29) & (Y > f - 17), lambda x: f - 13 + 2 * np.sin(x * .9), 45, 5); sprout(e, 20, f - 22, -1); shroom(e, 43, f + 4, 4); shroom(e, 48.5, f + 5, 2.8); tufts(e, ((12, f + 5, 4), (35, f + 5, 3))); return e
def stumpc():  # the storm broke it: no cut, only splinters, highest where it held longest
    e = Easel(54, 50); f = 43; X, Y = e.grid(); x = 26; w = 23
    for P, rw, l in (([(18, f - 5), (11, f), (4, f + 3)], 4, .04), ([(34, f - 5), (42, f - 2), (49, f + 2)], 4, -.16)): root(e, P, rw, l)
    top = np.interp(X[0], [13, 16, 18, 21, 23, 26, 28, 31, 33, 35, 38, 40], [f - 15, f - 23, f - 19, f - 31, f - 25, f - 27, f - 18, f - 21, f - 14, f - 18, f - 11, f - 12]); back = np.interp(X[0], [14, 18, 22, 26, 30, 34, 38], [f - 19, f - 24, f - 28, f - 23, f - 22, f - 16, f - 14])
    fl = np.clip((Y - (f - 9)) / 9, 0, 1) ** 2 * 5; hw = w / 2 + fl; b = (np.abs(X - x) < w / 2 - 1) & (Y > back[None, :]) & (Y < f - 9); e.paint(b, .42 - .012 * (X - x) + .16 * ((X % 3) < 1.2), CUTW, CUT, line=None); rim(e, b, BL)
    m = (np.abs(X - x) < hw) & (Y > top[None, :] + 3.5) & (Y < f + 2); bark(e, m, (X - x + hw) / (2 * hw), Y - f + 30, 0, BARK, 31, calm=np.clip(fl / 5 * 1.5, 0, .85)); p = (np.abs(X - x) < hw) & (Y > top[None, :]) & (Y < top[None, :] + 4.2 + 2 * val(e.w, e.h, 2, 5)) & (Y < f); e.paint(p, .80 - .012 * (X - x) - .2 * ((X % 2.6) < .9), CUTW, CUT, line=None); rim(e, m | p, BL)
    tufts(e, ((9, f + 4, 4), (36, f + 4, 4))); stick(e, [(38, f + 4), (45, f + 2), (51, f + 4)], 1.3); return e
def bigstump():  # an old giant: three people could sit on it. Roots like hands, an axe mark, mushrooms in a family
    e = Easel(82, 66); f = 58; M = stump_(e, 40, f, 42, 34, 9.5, (([(26, f - 9), (14, f - 4), (3, f + 4)], 6.5, .05), ([(54, f - 9), (67, f - 4), (78, f + 3)], 6.5, -.17), ([(30, f - 5), (20, f + 1), (13, f + 6)], 4.6, .08), ([(50, f - 5), (58, f + 1), (66, f + 6)], 4.4, -.10)), sd=13, crack=([(37, f - 34), (44, f - 32), (52, f - 33), (59, f - 31)], [(37, f - 34), (30, f - 30), (26, f - 29)], [(37, f - 34), (36, f - 40)])); X, Y = e.grid()
    h = ((X - 47) / 3.6) ** 2 + ((Y - f + 15) / 4.6) ** 2; e.paint(h < 1, .12 + .1 * (Y - f + 15) / 5, BARK, CUT, line=None); w = (h >= 1) & (h < 1.9); e.paint(w, .60 - .12 * (X - 47) / 4, BARK, CUT, line=None)  # a hole where a branch was
    moss(e, M & (X < 24 + 16 * val(e.w, e.h, 3, 77)) & (Y > f - 29 + 6 * val(e.w, e.h, 3, 78)), lambda x: f - 16 - .45 * (x - 20) + 2.4 * np.sin(x * .6), 47, 7); shroom(e, 62, f + 5, 5); shroom(e, 69.5, f + 5.5, 3.6); shroom(e, 56.5, f + 6, 2.8); tufts(e, ((9, f + 7, 4), (36, f + 4, 5), (76, f + 6, 4))); return e
def ironstump():  # ironwood: grey as a tool, hard plates, sap that turned to amber glass
    e = Easel(82, 66); f = 58; M = stump_(e, 40, f, 42, 33, 9.5, (([(26, f - 9), (15, f - 5), (4, f + 3)], 6, .03), ([(54, f - 9), (66, f - 5), (78, f + 4)], 6, -.17), ([(31, f - 5), (23, f + 1), (17, f + 6)], 4.4, .06), ([(49, f - 5), (57, f + 1), (63, f + 6)], 4.4, -.10)), IRON, ICUT, IL, 17, ([(38, f - 33), (30, f - 36), (23, f - 35)], [(38, f - 33), (45, f - 29)], [(38, f - 33), (52, f - 36)])); AMB = ['6c2c14', 'a8501c', 'e08428', 'fcb444', 'fce08c', 'fffbd8', 'ffffff']; X, Y = e.grid()
    for x, y, h_, w in ((27, f - 22, 10, 2.5), (49, f - 18, 12, 2.7), (39, f - 9, 8, 2.1)): t = (Y - y) / h_; m = (t > 0) & (t < 1) & (np.abs(X - x - .6 * np.sin(t * 5)) < w * np.interp(t, [0, .3, .75, 1], [.4, .7, 1, .5])); shade(e, grow1(m) & M & ~m, IRON, 1); e.paint(m, .58 - .2 * (X - x) / w - .12 * t + .22 * (t > .7) * (X < x), AMB, CUT, line=AMB[0]); e.dots([(x - .5, y + h_ * .62)], 'ffffff')
    for x0, y0 in ((33, f - 21), (55, f - 26), (21, f - 15)): e.dots([(x0, y0), (x0 + 1, y0), (x0 + 2, y0 + 1)], IRON[6])  # where an axe slipped off
    tufts(e, ((9, f + 6, 4), (46, f + 4, 5), (74, f + 6, 4))); return e
def log_(e, x0, x1, y, r, sd, l=0., R=BARK, C=CUTW, line=BL, tilt=0.):  # a trunk that lies: its cut looks at us on the right
    X, Y = e.grid(); cy = y + (X - x0) * tilt; u = (Y - cy) / r; n = val(e.w, e.h, 7, sd); rr = 1 + .10 * (n - .5); m = (X > x0 + 1.5 * np.abs(u) ** 2) & (X < x1) & (np.abs(u) < rr); a = np.clip((u + 1) / 2, 0, 1)
    V = val(400, 400, 1, sd); wave = (val(400, 400, 6, sd + 3)[np.clip((Y * 1.6).astype(int), 0, 399), np.clip(X.astype(int), 0, 399)] - .5) * 4.4; z = (a * r * 2 + wave) / 3.1 + 9; row = np.floor(z); edge = z % 1; off = V[row.astype(int) % 400, 7] * 31; col = (X - x0 + off + edge * 2.5) / 21; cut_ = (col % 1 < .055) & (edge > .2); gap = (edge < .34) & (V[(row * 5).astype(int) % 400, (X / 3).astype(int) % 400] > .22) | cut_; t = V[(row * 3).astype(int) % 400, np.floor(col).astype(int) % 400]  # long plates whose seams wander, close and open again
    L = .70 + l - .44 * a - .10 * (a < .08) + .18 * (t - .5) - .17 * gap + .07 * (edge > .34) * (edge < .62); e.paint(m, L, R, CUT, line=None); rim(e, m, line); cx, c_ = x1, y + (x1 - x0) * tilt; k = disc_(e, cx, c_, r * .52, r, C, line, R, sd + 1, ([(cx - .5, c_), (cx + r * .1, c_ + r * .5)],)); rim(e, k, line); return m
def knob(e, x, y, ln, a, w, R=BARK, C=CUTW, line=BL):  # a branch sawn short
    r_ = np.radians(a); q = (x + np.cos(r_) * ln, y + np.sin(r_) * ln); X, Y = e.grid(); u = ((X - x) * np.cos(r_) + (Y - y) * np.sin(r_)) / ln; v = (-(X - x) * np.sin(r_) + (Y - y) * np.cos(r_)) / w; m = (u > 0) & (u < 1) & (np.abs(v) < 1); e.paint(m, .60 - .22 * v * (1 if np.cos(r_) >= 0 else -1), R, CUT, line=None); rim(e, m, line); k = ((X - q[0]) / w) ** 2 + ((Y - q[1]) / (w * .55)) ** 2 < 1; e.paint(k, .70 - .1 * (X - q[0]) / w, C, CUT, line=None); rim(e, k, line); e.dots([(q[0] - .5, q[1]), (q[0] + .5, q[1])], C[1])
def log0():  # it fell years ago: moss, shelf mushrooms, a sawn branch
    e = Easel(74, 44); f = 37; knob(e, 24, f - 18, 9, -112, 3.4); M = log_(e, 5, 61, f - 11, 11.5, 23); moss(e, M & (Y_(e) < f - 6), lambda x: f - 16.5 + 2.6 * np.sin(x * .42) + 1.4 * np.sin(x * 1.1), 53, 5); X, Y = e.grid()
    SH = ['7c3c24', 'b4643c', 'e09450', 'f8bc74', 'fce0a8', 'fff4d4', 'ffffff']
    for x, y, r_ in ((36, f - 7, 4.6), (43, f - 11, 3.8), (29, f - 3, 3.6)): m = (((X - x) / r_) ** 2 + ((Y - y) / (r_ * .62)) ** 2 < 1) & (Y < y + r_ * .30); shade(e, np.roll(m, 2, 0) & ~m & M, BARK, 2); e.paint(m, .62 - .14 * (X - x) / r_ + .18 * (Y > y - .2) - .16 * (((Y - y) / r_ + np.abs(X - x) / r_ * .5) % .5 < .16), SH, CUT, line=None); rim(e, m, '34141c')
    shroom(e, 13, f + 3, 4); shroom(e, 18.5, f + 4, 2.8); tufts(e, ((8, f + 4, 3), (48, f + 3, 5), (26, f + 3, 4), (66, f + 2, 4))); return e
def Y_(e): return e.grid()[1]
def log1():  # fresh: two sawn branches, a pale scar where the bark came off
    e = Easel(72, 44); f = 37; knob(e, 18, f - 17, 10, -72, 3.3); knob(e, 41, f - 17, 8, -120, 3.6); M = log_(e, 4, 59, f - 10, 10.5, 29, .02); X, Y = e.grid(); n = val(e.w, e.h, 2.6, 7); m = M & (((X - 30) / 11) ** 2 + ((Y - f + 11) / 3.6) ** 2 < .7 + .7 * n); shade(e, grow1(m) & M & ~m, BARK, 2); e.paint(m, .70 - .10 * (Y - f + 11) / 3 - .16 * (((Y + np.floor(X / 7)) % 3) < 1), CUTW, CUT, line=None); tufts(e, ((9, f + 3, 4), (35, f + 3, 4), (62, f + 2, 4))); return e
def stick(e, P, w, l=0., R=BARK, line=BL, ends=(1, 0)):  # thin wood: corners where a side branch broke off, a lit back, one end snapped with a pale splinter, the other runs out
    X, Y = e.grid(); M = np.zeros((e.h, e.w), bool); L = np.zeros((e.h, e.w)); n = len(P) - 1; T = 0
    for k, ((x0, y0), (x1, y1)) in enumerate(zip(P, P[1:])):
        ln = np.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / ln, (y1 - y0) / ln; u = (X - x0) * ux + (Y - y0) * uy; v = -(X - x0) * uy + (Y - y0) * ux; v = v * (1 if ux >= 0 else -1); t = (k + np.clip(u / ln, 0, 1)) / n; wd = w * (1 - .55 * t); m = (u > -.4) & (u < ln + .4) & (np.abs(v) < wd); L[m] = (.58 + l - .24 * v / w - .16 * ((u + k * 3) % 6.5 < 1))[m]; M |= m
    e.paint(M, L, R, CUT, line=None); rim(e, M, line)
    if ends[0]: x, y = P[0]; d = 1 if P[1][0] > x else -1; e.dots([(x + d * .5, y - 1), (x + d * .5, y), (x + d * 1.5, y - .5)], CUTW[4]); e.dots([(x + d * .5, y + 1)], CUTW[2]); e.dots([(x - d, y - 1)], CUTW[3])
    return M
def leafy(e, x, y, a, z=1., l=.06): lf(e, x, y, 6.5 * z, 2.3 * z, a, l, MOSS, ML, None, .2, .66, .7, 1, over=True)
def twiga():  # one long branch that kept two leaves
    e = Easel(46, 26); f = 20; stick(e, [(27, f - 4), (30, f - 9), (35, f - 12)], 1.3, ends=(0, 0)); stick(e, [(15, f - 4), (20, f - 1), (26, f + 1)], 1.3, -.05, ends=(0, 0)); stick(e, [(4, f - 1), (13, f - 4), (24, f - 3), (32, f - 6), (41, f - 7)], 2.1); leafy(e, 34, f - 12, -28); leafy(e, 31, f - 9, -138, .9, .12); leafy(e, 40, f - 7, 24, .8, .0); return e
def twigb():  # three that fell across each other
    e = Easel(46, 30); f = 23; stick(e, [(6, f - 9), (17, f - 7), (27, f - 5), (39, f)], 1.7, -.10); stick(e, [(29, f - 7), (33, f - 12), (34, f - 16)], 1.1, -.02, ends=(0, 0)); stick(e, [(41, f - 10), (29, f - 7), (20, f - 2), (8, f + 1)], 1.9, .02); stick(e, [(13, f - 17), (18, f - 10), (22, f - 6), (30, f + 2)], 1.6, .06); stick(e, [(18, f - 10), (23, f - 13)], 1.1, .04, ends=(0, 0)); return e
def twigc():  # snapped in the middle, both halves still hold by a few threads
    e = Easel(46, 26); f = 20; stick(e, [(3, f - 6), (11, f - 5), (21, f - 1)], 2.5, .02, ends=(1, 0)); stick(e, [(42, f - 2), (33, f - 5), (24, f - 1)], 2.3, -.05); stick(e, [(11, f - 6), (13, f - 11), (11, f - 15)], 1.3, .04, ends=(0, 0)); stick(e, [(12, f - 10), (17, f - 13)], 1., .0, ends=(0, 0)); e.dots([(20, f - 2), (21, f - 3), (22, f - 1), (23, f - 3), (22, f - 4), (24, f - 2)], CUTW[4]); e.dots([(21, f - 1), (23, f - 1), (22, f - 2)], CUTW[2]); leafy(e, 33, f - 6, -58, .9); return e
ALL = (stumpa, stumpb, stumpc, bigstump, ironstump, log0, log1, twiga, twigb, twigc)
