# The water buffalo. A barrel on short strong legs, a hump over the shoulder, folds at the neck, horns in a wide crescent with rings, a broad wet nose
from flesh import *
W, H = 138, 94
CO = ['1f1a2e', '342d44', '4c455c', '676074', '857d8c', 'a69da4', 'c8bfbe']; CL = '120e1e'
SO = ['5a4c58', '81707a', 'a8989a', 'cbbdb6', 'e6dccf', 'f7f0e2']; HN = ['4a3c40', '75605a', 'a48c74', 'cdb694', 'ead9b6', 'fbf3dc']; PK = ['6c4a58', '9a7078', 'c69a98', 'e4c0b6']
cu = [.15, .28, .41, .55, .71, .89]; wc = [.2, .34, .48, .64, .84]; A = lambda R: np.array([rgb(c) for c in R])
def leg(e, x, top, foot, st, far, back, hr, up=0):
    fx = x + st * 9; fy = foot - up; kx, ky = x + st * 5 + (-2.5 if back else .8), (top + fy) / 2 + 3
    f = grow(4, limb((x, top, 0), (kx, ky, 0), 11.5 if back else 9, 6.2), limb((kx, ky, 0), (fx, fy - 7, 0), 6.2, 5.2), ball((kx, ky, 0), (6.6, 6, 6)), ball((fx + .8, fy - 4, 0), (7.4, 5.4, 6))); m, N = model(W, H, f, 4, 14); m[int(fy):] = False; Y, X = np.mgrid[0:H, 0:W] + .5; old, oa = e.c.copy(), thin(e.a, 1); L = lit(N) - (.2 if far else .02) + .035 * hr; e.paint(m, L, CO, cu, line=CL); r = ring(m)
    so = m & ~r & (Y > fy - 18 + 1.2 * hr) & (Y < fy - 6); e.c[so] = A(SO)[np.digitize(L - .02, wc)][so]; lift(e, [(a, int(ky + 1) + (a > kx)) for a in range(int(kx - 3), int(kx + 4))], CO, -1, m)
    ho = m & (Y >= fy - 6); e.c[ho] = A(['171220', '2a2232', '443a48', '665a66'])[np.digitize(L, [.3, .52, .74])][ho]; e.c[ho & r] = rgb('0c0814'); e.dots([(int(fx + 1), int(fy) - j) for j in range(1, 5)], '0c0814'); e.dots([(x_, int(fy) - 6) for x_ in range(int(fx - 5), int(fx + 7))], '3a303e')
    if not far: q = m & oa & (Y < top + 4 + .8 * hr); e.c[q] = old[q]; z = r & oa & ~q & (Y < top + 14); e.c[z] = old[z]; z &= X > x; e.c[z] = rgb(CO[1]); z2 = r & q & (X > x + 3) & (Y > top - 4); e.c[z2] = rgb(CO[2])
def horn(e, P, w0, far):  # thick at the brow, rings across it, a fine tip
    Q = np.array(curve(P, 70)); Y, X = np.mgrid[0:H, 0:W] + .5; D = np.stack([np.hypot(X - x, Y - y) for x, y in Q], -1); i = D.argmin(-1); t = i / 69; w = np.interp(t, [0, .3, .7, 1], [w0, w0 * .95, w0 * .62, .7]); m = D.min(-1) < w; T = np.gradient(Q, axis=0); tx, ty = T[i, 0], T[i, 1]; l = np.hypot(tx, ty) + 1e-6; s = ((X - Q[i, 0]) * -ty + (Y - Q[i, 1]) * tx) / l / np.maximum(w, .6) * np.sign(-ty * SUN[0] + tx * SUN[1]); L = .54 + .27 * s + .16 * t - .14 * far; e.paint(m, L, HN, [.2, .36, .52, .7, .88], line=CL); b = thin(m, 1)
    for a in np.arange(.06, .62, .085): lift(e, [(x, y) for y, x in zip(*np.nonzero(b & (np.abs(t - a) < .014)))], HN, -1, b)
    tp = m & (t > .9); e.c[tp] = rgb('3a2c34')
def ear(e, x, y, rx, ry, a, dark): f = ball((x, y, 0), (rx, ry, 3), a); m, N = model(W, H, f, 0, 5); Y, X = np.mgrid[0:H, 0:W] + .5; e.paint(m, lit(N) - dark, CO, cu, line=CL); an = np.radians(a); u, v = (X - x) * np.cos(an) + (Y - y) * np.sin(an), -(X - x) * np.sin(an) + (Y - y) * np.cos(an); i = ((u / (rx * .64)) ** 2 + ((v - .6) / (ry * .46)) ** 2 < 1) & thin(m, 1); e.c[i] = rgb(PK[1]); e.c[i & (v > .9)] = rgb(PK[2])
def draw(fr=0):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hd = 1 if st else 0; gr = 90; hr = np.roll(hair((H, W), (.5, 1), 7, 6), b, 0)
    leg(e, 34, 60, gr, -st, 1, 1, hr, 3 if st > 0 else 0); leg(e, 86, 60, gr, st, 1, 0, hr, 3 if st < 0 else 0)
    # tail with its tassel
    for d, c in ((1, CL), (0, CO[3])):
        for x, y in curve([(15, 36 + b), (7, 40 + b), (8, 52 + b), (7 + st, 62 + b)], 60): e.dots([(int(x) + i, int(y) + j) for i in (range(-1, 3) if d else range(0, 2)) for j in ((0,) if d else (0,))], c)
    f = grow(2, ball((7 + st, 66 + b, 0), (3.6, 6, 3)), limb((7 + st, 70 + b, 0), (6 + st, 76 + b, 0), 2.4, .6)); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) - .2 + .08 * hr, CO, cu, line=CL)
    # body
    f = grow(12, ball((31, 46 + b, 0), (17, 18, 16)), ball((56, 48 + b, 0), (30, 18.5, 20)), ball((83, 45 + b, 1), (17, 20, 18)), ball((77, 33 + b, 0), (13, 8, 9)), ball((24, 36 + b, 0), (8, 7, 9)), limb((90, 44 + b, 1), (104, 40 + b + hd, 0), 14, 11), ball((31, 54 + b, 8), (10, 11, 8)), ball((83, 54 + b, 8), (9.5, 12, 8)))
    m, N = model(W, H, f, 12, 30); L = lit(N, .22, .14) - .05 - .15 * np.clip((Y - 46 - b) / 20, 0, 1) + .036 * hr; e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    for P, d in ((((40, 29), (45, 38), (44, 52)), -1), (((26, 30), (33, 34), (35, 44)), -1), (((66, 28), (70, 40), (68, 56)), -1), (((52, 60), (62, 63), (72, 61)), -1), (((94, 31), (91, 42), (95, 55)), -2), (((98, 32), (95.5, 43), (99, 55)), -1), (((102, 48), (98, 54), (100, 59)), -1)): Q = curve([(x, y + b) for x, y in P], 40); lift(e, Q, CO, d, body); lift(e, [(x - 1, y) for x, y in Q[6:-6]], CO, 1, body)
    for x0 in (50, 56, 62): lift(e, curve([(x0, 41 + b), (x0 + 2.5, 47 + b), (x0 + 1, 54 + b)], 20), CO, -1, body)  # ribs, only just
    ch = body & (np.abs(Y - 58 - b - (X - 97) * -.6) < 2.6 + .7 * hr) & (X > 88) & (X < 106); e.c[ch] = A(SO)[np.digitize(L + .02, wc)][ch]  # the pale bow on the throat
    for x0, n in ((72, 2), (78, 3), (60, 2), (94, 3), (98, 2), (48, 2)):
        ys = np.nonzero(m[:, x0])[0]; y1 = ys.max(); e.dots([(x0 - 1, y1 + 1), (x0 + 1, y1 + 1)] + [(x0, y1 + i) for i in range(1, n + 1)], CO[0])
    leg(e, 28, 60, gr, st, 0, 1, hr, 3 if st < 0 else 0); leg(e, 80, 61, gr, -st, 0, 0, hr, 3 if st > 0 else 0)
    outline(e, [CO[0], CO[1], SO[0]], CL); head(e, 112, 40 + b + hd, fr == 1, hr); return e
def head(e, x, y, blink, hr):
    Y, X = np.mgrid[0:H, 0:W] + .5; shade(e, (((X - x + 4) / 15) ** 2 + ((Y - y - 6) / 17) ** 2 < 1) & e.a, CO, 2)
    horn(e, [(x + 5, y - 9), (x + 22, y - 7), (x + 25, y - 21), (x + 11, y - 30)], 5, 1); ear(e, x + 15, y - 1, 7.4, 3.8, 14, .12); ear(e, x - 16, y + .5, 8.4, 4, -16, 0)
    f = grow(6, ball((x, y, 0), (12.5, 11.5, 11)), ball((x + 2, y - 7, 0), (9, 5.5, 8)), limb((x + 1, y + 4, 2), (x + 4, y + 15, 3), 9.6, 8.6)); m, N = model(W, H, f, 8, 18); L = lit(N, .2, .1) - .05 + .036 * hr; e.paint(m, L, CO, cu, line=CL); r = thin(m, 1)
    # broad nose, wet, and the mouth under it
    f = grow(5, ball((x + 4, y + 15.5, 3), (11, 7, 8)), ball((x + 4, y + 20, 2), (8, 4.4, 6))); mz, N2 = model(W, H, f, 8, 14); L2 = lit(N2, .2, .12) + .0; e.paint(mz, L2, PK[:1] + ['85606c', 'a67e86', 'c49e9e', 'dcbcb4', 'f0d8cc'], [.2, .36, .52, .68, .86], line=CL); up = mz & r & (Y < y + 11); rr = ring(mz) & r & (Y < y + 14); e.c[rr] = rgb(CO[3])
    for nx in (int(x - 1), int(x + 8)): e.dots([(nx, int(y + 14)), (nx + 1, int(y + 14)), (nx, int(y + 15)), (nx + 1, int(y + 15)), (nx + 2, int(y + 15)), (nx + 1, int(y + 16))], '2e1826'); e.dots([(nx - 1, int(y + 13)), (nx, int(y + 13))], 'f0d8cc')
    for a in curve([(x - 4, y + 19), (x + 4, y + 21.6), (x + 12, y + 19)], 30): e.dots([(int(a[0]), int(a[1]))], '4a2c3c')
    e.dots([(int(x - 1), int(y + 11)), (int(x), int(y + 10)), (int(x + 1), int(y + 10))], 'fdf2ea')
    lift(e, curve([(x + 1, y - 5), (x + 2, y + 2), (x + 3, y + 9)], 20), CO, 1, r & ~mz)  # the bridge of the nose
    for ex in (int(x - 7), int(x + 7)):
        ey = int(y - 1); w = 5 if ex < x else 4
        if blink: e.dots([(ex, ey + 2)] + [(ex + i, ey + 3) for i in range(1, w - 1)] + [(ex + w - 1, ey + 2)], '08060e')
        else: e.dots([(ex + i, ey + j) for i in range(w) for j in range(5) if (i, j) not in ((0, 0), (w - 1, 0), (0, 4), (w - 1, 4))], '0a0712'); e.dots([(ex + 1, ey + 1), (ex + 1, ey + 2)], 'fffbee'); e.dots([(ex + i, ey + 3) for i in range(1, w - 1)], '7c5436')
        e.dots([(ex + i, ey - 1) for i in range(1, w - 1)], CO[4]); e.dots([(ex + i, ey + 5) for i in range(1, w - 1)], CO[4])
    horn(e, [(x - 4, y - 9), (x - 23, y - 5), (x - 27, y - 21), (x - 12, y - 31)], 5.8, 0)
    # a mop of hair between the horns
    f = grow(3, ball((x + .5, y - 10.5, 0), (7, 4, 4)), limb((x - 2, y - 9, 0), (x - 3, y - 4.6, 0), 2.6, .6), limb((x + 2, y - 9, 0), (x + 2, y - 3.4, 0), 2.8, .6), limb((x + 5, y - 9, 0), (x + 6.4, y - 5, 0), 2.4, .6)); m, N = model(W, H, f, 0, 7); e.paint(m, lit(N) - .12 + .09 * hair((H, W), (.1, 1), 7, 9), CO, cu, line=CO[0])
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(2).image()] if len(sys.argv) > 2 else [draw(k).image() for k in range(6)], sys.argv[1], 6 if len(sys.argv) > 2 else 2, cols=2 if len(sys.argv) > 2 else 6)
