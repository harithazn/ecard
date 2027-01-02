# The dog. Deep chest, narrow waist, a soft ear that hangs, a mouth that laughs, a scarf round the neck. Two dogs: the golden one with cream, the white one with brown patches
from flesh import *
W, H = 104, 68
GOLD = dict(co=['54201c', '86381c', 'b4602a', 'd6883c', 'eeae5a', 'fcd083', 'ffe9b4'], wh=['84606e', 'b4949a', 'dcc6b8', 'f6e6cc', 'fff6e2', 'ffffff'], line='2f101e', ear=None, scarf=['6a0f28', 'a01e2e', 'd23a38', 'f0604c', 'ff9a7c'])
SPOT = dict(co=['5f5068', '8f7f92', 'bdb0b6', 'e0d6d0', 'f6eede', 'fffaee', 'ffffff'], wh=['7a6a7e', 'aa9aa8', 'd4c8cc', 'f2eae2', 'fffaf0', 'ffffff'], line='2c1d32', ear=['34161a', '54261e', '7a3c26', '9e5834', 'bf7a48', 'dca068', 'f2c894'], scarf=['142a60', '1f4a94', '2f74c4', '58a4e4', 'a0d8f8'])
cu = [.15, .28, .41, .55, .71, .89]; wc = [.2, .34, .48, .64, .84]
def leg(e, x, top, foot, st, far, back, k, hr, up=0):
    CO, WH, CL = k['co'], k['wh'], k['line']; fx = x + st * 7.5; fy = foot - up; kx, ky = ((x + st * 3 - 3.2, (top + fy) / 2 + 3) if back else (x + st * 4 + .6, (top + fy) / 2 + 1))
    f = grow(3, limb((x, top, 0), (kx if not back else x + 2.4 + st * 3, (top * 2 + fy) / 3, 0), 8.2 if back else 5.8, 5.2 if back else 4.3), limb((kx if not back else x + 2.4 + st * 3, (top * 2 + fy) / 3, 0), (kx, ky + 2, 0), 5 if back else 4.3, 3.4), limb((kx, ky + 2, 0), (fx, fy - 4, 0), 3.4, 3.1), ball((fx + 1.8, fy - 2.8, 0), (5.2, 3.6, 4))); m, N = model(W, H, f, 4, 11); m[int(fy):] = False; Y, X = np.mgrid[0:H, 0:W] + .5; old, oa = e.c.copy(), e.a.copy(); L = lit(N) - (.25 if far else .02) + .03 * hr; e.paint(m, L, CO, cu, line=CL); r = ring(m)
    so = m & ~r & (Y > fy - 9 + .8 * hr); e.c[so] = np.array([rgb(c) for c in WH])[np.digitize(L + .07, wc)][so]
    for d in (1, 4): e.dots([(int(fx + d), int(fy - 2)), (int(fx + d), int(fy - 3))], WH[0])
    if not far:  # the thigh lies on the body: its front edge is a soft line, its top melts away
        q = m & oa & (Y < top + (1.5 if back else 3) + .8 * hr); e.c[q] = old[q]; z = r & oa & ~q & (Y < top + 8); e.c[z] = old[z]; z &= (X > x); e.c[z] = rgb(CO[1]); z2 = r & q & (X > x + 2) & (Y > top - 4); e.c[z2] = rgb(CO[2])
def scarf(e, cx, cy, k, b):
    SC = k['scarf']; Y, X = np.mgrid[0:H, 0:W] + .5; u, v = (X - cx) * .78 + (Y - cy) * .62, -(X - cx) * .62 + (Y - cy) * .78; m = (np.abs(u) < 12.6) & (np.abs(v - .012 * u * u + .6) < 3) & e.a; L = .6 - .035 * u - .09 * v; e.paint(m, L, SC, [.24, .42, .6, .78], line=None)
    edge = ring(m); e.c[edge] = rgb(SC[0]); cx -= 5.5; cy -= .5; p = np.array([(cx + 1, cy + 5), (cx + 12.5, cy + 6), (cx + 7.5, cy + 18.5)], float)  # the corner that hangs
    s = lambda a, c: (X - a[0]) * (c[1] - a[1]) - (Y - a[1]) * (c[0] - a[0]); t = (s(p[0], p[1]) <= 0) & (s(p[1], p[2]) <= 0) & (s(p[2], p[0]) <= 0); L = .62 - (X - cx - 7) * .045 - (Y - cy - 8) * .02; e.paint(t, L, SC, [.24, .42, .6, .78], line=SC[0]); e.dots([(int(cx + 6), int(cy + 8)), (int(cx + 9), int(cy + 7)), (int(cx + 8), int(cy + 11)), (int(cx + 10), int(cy + 10))], SC[4])
def draw(fr=0, k=GOLD):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; CO, WH, CL = k['co'], k['wh'], k['line']; W_ = np.array([rgb(c) for c in WH]); st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hd = 1 if st else 0; gr = 64; hr = np.roll(hair((H, W), (1, .35), 7, 6), b, 0); tl = {2: 2, 3: 0, 4: -2, 5: 0}.get(fr, 0)
    leg(e, 30, 43, gr, -st, 1, 1, k, hr, 2 if st > 0 else 0); leg(e, 66, 44, gr, st, 1, 0, k, hr, 2 if st < 0 else 0)
    # tail: a plume, long hair hanging from it, the tip light
    Q = curve([(21, 32 + b), (10, 31 + b), (4, 20 + b), (10 + tl, 7 + b)], 50); D = np.stack([np.hypot(X - x, Y - y) for x, y in Q], -1); i = D.argmin(-1); t = i / 49; q = np.array(Q); sd = np.sign(-(X - q[i, 0]) + .0 * Y); wd = np.interp(t, [0, .35, .7, 1], [3.6, 4.6, 5.2, 2.2]) + .45 * np.roll(hair((H, W), (.3, 1), 6, 9), b, 0) * (sd > 0); m = D.min(-1) < wd; L = .56 - .05 * (X - q[i, 0]) * 1.4 + .05 * hr; e.paint(m, L, CO, cu, line=CO[0]); tm = thin(m, 1); tip = tm & (t > .62 + .05 * hr); e.c[tip] = W_[np.digitize(L + .06, wc)][tip]
    # body
    f = grow(9, ball((29, 35.6 + b, 0), (11.6, 11, 11)), ball((45, 34.6 + b, 0), (19, 8.6, 10)), ball((62, 36.4 + b, 1), (12.6, 12.8, 12)), limb((66, 31 + b, 1), (76, 22 + b + hd, 0), 10, 7.4), ball((28, 41 + b, 6), (8.4, 9.4, 7)), ball((62, 41 + b, 6), (7.6, 9, 7)))
    m, N = model(W, H, f, 12, 21); L = lit(N, .22, .14) - .04 - .15 * np.clip((Y - 36 - b) / 15, 0, 1) + .034 * hr; e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    if k['ear']:  # patches, their edge in hair
        EA = np.array([rgb(c) for c in k['ear']])
        for cx, cy, rx, ry in ((45, 31, 11, 8), (23, 32, 6, 8), (62, 40, 4.5, 4)): p = body & (((X - cx) / rx) ** 2 + ((Y - cy - b) / ry) ** 2 + .1 * hr < 1); e.c[p] = EA[np.digitize(L - .04, cu)][p]
    br = body & (X > 64 + .9 * hr + np.clip((42 - Y + b), 0, 20) * .55) & (Y > 30 + b); be = body & (Y > 42.4 + b + 1.1 * hr + ((X - 48) / 15) ** 2 * 1.5) & (X > 32) & (X < 62); w = br | be; e.c[w] = W_[np.digitize(L + .15, wc)][w]
    for P in (((34, 27), (38, 31), (38, 38)), ((52, 28), (54, 34), (53, 41))): lift(e, curve([(x, y + b) for x, y in P], 24)[4:], CO, -1, body)
    # hair hanging from breast and belly
    for x0, n in ((38, 1), (43, 2), (48, 1), (70, 2), (67, 2)):
        ys = np.nonzero(m[:, x0])[0]; y1 = ys.max(); e.dots([(x0 - 1, y1 + 1), (x0, y1 + 1), (x0 + 1, y1 + 1), (x0, y1 + n)], CO[0]); e.dots([(x0, y1)], WH[1])
    leg(e, 25, 43, gr, st, 0, 1, k, hr, 2 if st < 0 else 0); leg(e, 60, 45, gr, -st, 0, 0, k, hr, 2 if st > 0 else 0)
    outline(e, [CO[0], CO[1], WH[0]], CL); scarf(e, 71, 31 + b + hd * .5, k, b); head(e, 79, 18 + b + hd, k, fr == 1, hr, fr); return e
def head(e, x, y, k, blink, hr, fr):
    CO, WH, CL = k['co'], k['wh'], k['line']; EA = k['ear'] or [CO[0], CO[1], CO[1], CO[2], CO[3], CO[4], CO[5]]; Y, X = np.mgrid[0:H, 0:W] + .5; W_ = np.array([rgb(c) for c in WH])
    # mouth first: dark inside, tongue, lower jaw
    f = grow(2, limb((x + 4, y + 9.5, 0), (x + 13, y + 11.6, 0), 4, 2.6)); m, N = model(W, H, f, 0, 6); e.paint(m, lit(N) - .08, WH, wc, line=CL); mo = ((X - x - 11) / 6.4) ** 2 + ((Y - y - 9.2) / 2.3) ** 2 < 1; e.c[mo] = rgb('5a1226'); e.a |= mo
    f = grow(2, ball((x, y, 0), (11, 10, 9.4)), ball((x - 2, y + 4, 2), (8.6, 7, 7)), limb((x + 5, y + 3.4, 1), (x + 14, y + 5.2, 1), 6, 4.1)); m, N = model(W, H, f, 6, 14); L = lit(N, .2, .1) - .02 + .028 * hr; e.paint(m, L, CO, cu, line=CL); r = thin(m, 1)
    mz = r & ((X > x + 6.5 - (Y - y - 2) * .5 + .7 * hr) & (Y > y + 1) | (Y > y + 7.2 + .6 * hr) & (X > x - 6) | (((X - x - 6) / 2) ** 2 + ((Y - y + 4) / 7) ** 2 + .1 * hr < 1)); e.c[mz] = W_[np.digitize(L + .12, wc)][mz]
    if k['ear']: p = r & (((X - x + 1) / 7.4) ** 2 + ((Y - y + 2.5) / 7) ** 2 + .07 * hr < 1) & ~mz; e.c[p] = np.array([rgb(c) for c in EA])[np.digitize(L - .03, cu)][p]
    tg = ((X - x - 11.5) / 3) ** 2 + ((Y - y - 12.2) / 3.6) ** 2 < 1; e.paint(tg, .6 - .09 * (X - x - 11.5) - .04 * (Y - y - 12), ['a83450', 'd85c6c', 'f48c8c', 'ffb8ac'], [.34, .54, .74], line='6a1430'); e.dots([(int(x + 11), int(y + 11)), (int(x + 11), int(y + 12)), (int(x + 11), int(y + 13))], 'c8485c')
    for a in curve([(x + 4, y + 8), (x + 9, y + 9.6), (x + 16.5, y + 8.6)], 24): e.dots([(int(a[0]), int(a[1]))], CL)
    # nose, wet
    nx, ny = int(x + 15), int(y + 1); e.dots([(nx + i, ny + j) for i in range(5) for j in range(4) if (i, j) not in ((0, 3), (4, 3), (0, 0))], '1c0f1c'); e.dots([(nx + 1, ny), (nx + 2, ny)], '8a7488'); e.dots([(nx + 1, ny + 1)], 'd8c8d4'); e.dots([(nx + 3, ny + 2)], '4a3448')
    e.dots([(int(x + 10), int(y + 5)), (int(x + 12), int(y + 7)), (int(x + 9), int(y + 7))], WH[1])
    ex, ey = int(x + 3), int(y - 3)
    if blink: e.dots([(ex - 1, ey + 2), (ex, ey + 3), (ex + 1, ey + 3), (ex + 2, ey + 3), (ex + 3, ey + 2)], CL)
    else: e.dots([(ex + i, ey + j) for i in range(4) for j in range(5) if (i, j) not in ((0, 0), (3, 0), (0, 4), (3, 4))], '170c18'); e.dots([(ex + 1, ey + 1), (ex + 1, ey + 2)], 'fffdf2'); e.dots([(ex + 2, ey + 3), (ex + 1, ey + 3)], '8a4a22')
    e.dots([(ex, ey - 3), (ex + 1, ey - 4), (ex + 2, ey - 4), (ex + 3, ey - 3)], CO[2] if not k['ear'] else EA[1])  # brow
    # the ear hangs, soft, and swings a dot when walking
    sw = {2: -1.5, 4: 1}.get(fr, 0); f = grow(3, limb((x - 4, y - 7, 0), (x - 9, y - 3, 0), 3.6, 4.6), limb((x - 9, y - 3, 0), (x - 10 + sw, y + 7, 0), 4.8, 4)); m, N = model(W, H, f, 0, 8); L = lit(N) - .1 * np.clip((Y - y - 2) / 8, -1, 1) + .035 * np.roll(hair((H, W), (.1, 1), 7, 3), int(y), 0); sh = np.roll(np.roll(m, 1, 1), 1, 0) & ~m & e.a; shade(e, sh, CO, 2); shade(e, sh, WH, 1); e.paint(m, L, EA, cu, line=CL)
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(2, SPOT).image()] if len(sys.argv) > 2 else [draw(f, c).image() for c in (GOLD, SPOT) for f in range(6)], sys.argv[1], 8 if len(sys.argv) > 2 else 2, cols=2 if len(sys.argv) > 2 else 6)
