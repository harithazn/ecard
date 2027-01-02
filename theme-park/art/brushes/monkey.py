# The monkey. On all fours, long arms, a tail like a question mark, a heart-shaped face that looks at you, round ears, pale belly and fingers
from flesh import *
W, H = 92, 66
CO = ['2e141c', '4e2422', '743a28', '9a5632', 'bc7844', 'd8a064', 'f2ca90']; CL = '1c0c14'; SK = ['7a4038', 'aa6a52', 'd69a74', 'f0c49a', 'fce0bc', 'fff2da']
cu = [.15, .28, .41, .55, .71, .89]; wc = [.2, .36, .52, .68, .86]; A = lambda R: np.array([rgb(c) for c in R])
def limb_(e, P, R, hr, far, hand, gr, up=0):
    f = grow(2.5, *[limb((*a, 0), (*c, 0), r0, r1) for a, c, r0, r1 in zip(P, P[1:], R, R[1:])]); m, N = model(W, H, f, 4, 11); m &= np.mgrid[0:H, 0:W][0] < gr - up; Y, X = np.mgrid[0:H, 0:W] + .5; old, oa = e.c.copy(), thin(e.a, 1); L = lit(N) - (.24 if far else .02) + .035 * hr; e.paint(m, L, CO, cu, line=CL); r = ring(m); q = m & oa & (Y < P[0][1] + 4 + .8 * hr) & (not far); e.c[q] = old[q]; z = r & oa & ~q & (Y < P[0][1] + 10) & (not far); e.c[z] = np.where((X > P[0][0])[z][:, None], rgb(CO[1]), old[z]); hx, hy = P[-1]
    f = grow(1.5, ball((hx + 1.5, hy, 0), (4.6, 2.8, 3)), limb((hx - 1, hy - 3, 0), (hx + 1, hy, 0), 2.6, 2.6)); m, N = model(W, H, f, 0, 5); m &= Y < gr - up; L = lit(N) - .2 * far; e.paint(m, L, SK, wc, line=CL); fy = min(int(hy + 1), gr - up - 2); e.dots([(int(hx + 2), fy), (int(hx + 4), fy), (int(hx), fy)], SK[0])
def draw(fr=0):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hd = 1 if st else 0; gr = 62; hr = np.roll(hair((H, W), (.9, .6), 7, 5), b, 0); sw = {2: 1, 4: -1}.get(fr, 0)
    limb_(e, [(36, 40), (40 - 5 * st, 50), (37 - 7 * st, 59)], [7, 5, 3.2], hr, 1, 1, gr, 2 if st > 0 else 0); limb_(e, [(60, 38), (62 + 4 * st, 49), (62 + 8 * st, 59)], [5.6, 4.2, 3], hr, 1, 1, gr, 2 if st < 0 else 0)
    Q = np.array(curve([(28, 36 + b), (8, 42 + b), (0, 20 + b), (16 + sw, 9 + b), (20 + sw, 22 + b)], 70)); D = np.stack([np.hypot(X - x, Y - y) for x, y in Q], -1); i = D.argmin(-1); t = i / 69; w = np.interp(t, [0, .3, .8, 1], [3.6, 3.1, 3, 2.2]); m = D.min(-1) < w; T = np.gradient(Q, axis=0); tx, ty = T[i, 0], T[i, 1]; l = np.hypot(tx, ty) + 1e-6; s = ((X - Q[i, 0]) * -ty + (Y - Q[i, 1]) * tx) / l / w * np.sign(-ty * SUN[0] + tx * SUN[1]); L = .46 + .24 * s + .04 * hr; e.paint(m, L, CO, cu, line=CL); tp = thin(m, 1) & (t > .86); lift(e, [(x, y) for y, x in zip(*np.nonzero(tp))], CO, 1, tp)
    f = grow(8, ball((32, 35 + b, 0), (12, 11, 11), -14), ball((46, 32.5 + b, 0), (14, 9, 10), -8), ball((58, 32 + b, 1), (10, 11, 10)), ball((32, 39 + b, 6), (8, 8, 7))); m, N = model(W, H, f, 12, 19); L = lit(N, .22, .14) - .06 - .15 * np.clip((Y - 34 - b) / 12, 0, 1) + .036 * hr; e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    be = body & (Y > 39.5 + b + 1. * hr) & (X > 38) & (X < 58); e.c[be] = A(SK)[np.digitize(L + .12, wc)][be]; lift(e, curve([(36, 27 + b), (41, 33 + b), (40, 41 + b)], 30)[6:], CO, -1, body); lift(e, curve([(52, 24 + b), (51, 31 + b), (54, 39 + b)], 30)[6:], CO, -1, body)
    limb_(e, [(31, 39 + b), (36 + 5 * st, 50), (31 + 7 * st, 59)], [9.4, 5.4, 3.4], hr, 0, 1, gr, 2 if st < 0 else 0); limb_(e, [(56, 36 + b), (57 - 5 * st, 48), (55 - 8 * st, 59)], [7, 4.8, 3.3], hr, 0, 1, gr, 2 if st > 0 else 0)
    outline(e, [CO[0], CO[1]], CL); x, y = 67, 21 + b + hd
    shade(e, (((X - x + 2) / 13) ** 2 + ((Y - y - 5) / 12) ** 2 < 1) & e.a, CO, 2)
    for ex, d in ((x + 12.5, .16), (x - 12.5, 0)): f = ball((ex, y + 1, 0), (4.6, 5.2, 3)); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) - d, CO, cu, line=CL); i = ((X - ex) / 2.6) ** 2 + ((Y - y - 1.4) / 3.2) ** 2 < 1; e.c[i] = rgb(SK[2] if not d else SK[1]); e.c[i & (X < ex)] = rgb(SK[1] if not d else SK[0])
    f = grow(4, ball((x, y, 0), (12, 11.4, 11)), ball((x, y + 5, 2), (9.6, 7, 8))); m, N = model(W, H, f, 6, 14); L = lit(N, .2, .1) - .06 + .036 * hr; e.paint(m, L, CO, cu, line=CL); r = thin(m, 1)
    fx = x + 1.5; fa = r & ((np.hypot((X - fx + 4) / 5.4, (Y - y - .6) / 5) < 1) | (np.hypot((X - fx - 4) / 5, (Y - y - .6) / 5) < 1) | (np.hypot((X - fx) / 7.4, (Y - y - 6.4) / 4.8) < 1)); e.c[fa] = A(SK)[np.digitize(L + .1, wc)][fa]; rim = fa & ~thin(fa, 1) & ~np.roll(fa, 1, 0); e.c[rim] = rgb(SK[1])
    for a, c, d in ((-2, -11.5, -15.5), (1.5, -11, -14.5), (-5, -10.5, -13.5)): e.path([(x + a, y + c), (x + a + 1.4, y + d)], CL); e.path([(x + a, y + c + 1), (x + a + .7, y + c - 1)], CO[3])  # a tuft
    for ex, w_ in ((int(fx - 6), 4), (int(fx + 2), 4)):
        ey = int(y - 2)
        if fr == 1: e.dots([(ex, ey + 2)] + [(ex + i, ey + 3) for i in range(1, w_ - 1)] + [(ex + w_ - 1, ey + 2)], CL)
        else: e.dots([(ex + i, ey + j) for i in range(w_) for j in range(5) if (i, j) not in ((0, 0), (w_ - 1, 0), (0, 4), (w_ - 1, 4))], '140a14'); e.dots([(ex + 1, ey + 1), (ex + 1, ey + 2)], 'fffbee'); e.dots([(ex + 2, ey + 3), (ex + 1, ey + 3)], '8a4a22')
    nx, ny = int(fx), int(y + 4); e.dots([(nx - 2, ny), (nx + 1, ny)], '7a3a34'); e.dots([(nx - 1, ny - 1), (nx, ny - 1)], SK[5]); e.dots([(nx - 4, ny + 3), (nx + 3, ny + 3)] + [(nx + i, ny + 4) for i in range(-3, 3)], '6a2a30'); e.dots([(nx - 1, ny + 5), (nx, ny + 5)], SK[1]); e.dots([(int(x - 6), ny + 1), (int(x - 5), ny + 1), (int(x + 8), ny + 1)], 'f4a486')
    return e
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(2).image()] if len(sys.argv) > 2 else [draw(k).image() for k in range(6)], sys.argv[1], 8 if len(sys.argv) > 2 else 3, cols=2 if len(sys.argv) > 2 else 6)
