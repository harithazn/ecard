from flesh import *
W, H = 114, 78
WH = ['54445c', '7c6a84', 'a3929e', 'c8b8b2', 'e6dac8', 'f7f0de', 'fffef4']; WL = '38283e'
BR = ['3c1a20', '5c2a20', '7e3c20', 'a25226', 'c06c30', 'd68a44', 'e8a85e']; BL = '2a1018'
PK = ['7e3a4c', 'a8566a', 'd07c88', 'eda4a4', 'fbc6bc']
HN = ['8a6a4c', 'c8a468', 'f0d898', 'fff6d0']
def coat(e, m, L, pat, cuts):  # two coats in one skin: white, and brown where the patch is
    e.paint(m, L, WH, cuts); k = np.digitize(L - .02, cuts); C = np.array([rgb(c) for c in BR]); q = m & pat; e.c[q] = C[k][q]
def leg(e, x, top, foot, knee, far, back):
    f = grow(3, limb((x, top, 0), (x + knee, (top + foot) / 2 + 2, 0), 7.2 if back else 6.4, 4.6), limb((x + knee, (top + foot) / 2 + 2, 0), (x + knee * .2, foot - 4, 0), 4.6, 4.3), ball((x + knee * .2 + .8, foot - 3, 0), (5.8, 4, 4.6))); m, N = model(W, H, f, 4, 10); m[int(foot):] = False; L = lit(N) - (.2 if far else -.02); e.paint(m, L, WH, [.16, .28, .42, .56, .72, .9], line=WL); Y = np.mgrid[0:H, 0:W][0]; r = ring(m)
    hoof = m & (Y >= foot - 6); R = ['24141e', '3c2630', '5c424a', '86686a']; e.c[hoof] = np.array([rgb(c) for c in R])[np.digitize(L, [.34, .6, .8])][hoof]; e.c[hoof & r] = rgb('1a0e18'); e.dots([(int(x + knee * .2 + 2), int(foot - 3)), (int(x + knee * .2 + 2), int(foot - 2))], '1a0e18'); return m
def draw(fr=0):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; st = {2: 1, 4: -1}.get(fr, 0); up = 1 if fr in (3, 5) else 0; b = -up; hd = 1 if fr in (2, 4) else 0; gr = 73; cu = [.13, .25, .385, .53, .68, .85]
    # tail behind, with its tuft
    T = [(12, 26 + b), (8, 30 + b), (7, 38 + b), (8 + st, 46 + b)]; e.path([(x - 1, y) for x, y in T], WL, 5); e.path(T, WH[4], 2); f = ball((9 + st, 50 + b, 0), (3.6, 6, 3), 8); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) + .05 * hair((H, W), (.1, 1), 5, 2), BR, line=BL)
    leg(e, 38 - 5 * st, 52, gr - (2 if st < 0 else 0), 1.5 * st, 1, 1); leg(e, 71 + 5 * st, 52, gr - (2 if st > 0 else 0), -1.5 * st, 1, 0)
    # udder
    f = grow(2, ball((38, 57 + b, 3), (8, 5.5, 6)), limb((34, 60 + b, 5), (34, 64 + b, 5), 1.7, 1.4), limb((41, 60 + b, 5), (41.5, 64 + b, 5), 1.7, 1.4)); m, N = model(W, H, f, 0, 12); e.paint(m, lit(N) - .1, PK, [.25, .42, .58, .8], line='5c2638')
    leg(e, 26 + 6 * st, 52, gr - (2 if st > 0 else 0), -1 - st, 0, 1); leg(e, 60 - 6 * st, 54, gr - (2 if st < 0 else 0), 1 + st, 0, 0)
    # barrel: hip bone, belly, shoulder, thick neck
    f = grow(8, ball((25, 36 + b, 0), (16, 17.5, 15)), ball((44, 39 + b, 0), (23, 19.5, 18)), ball((62, 37 + b, 0), (16, 18.5, 16)), ball((74, 31 + b + hd, 1), (12, 14, 11))); m, N = model(W, H, f, 12, 24); hr = hair((H, W), (1, .5), 5, 7); L = lit(N, .22, .16) + .04 - .2 * np.clip((Y - 36 - b) / 22, 0, 1) + .018 * hr
    y = Y - b; w = lambda s: np.sin(X * .55 + s) * .9 + np.sin(y * .7 + s * 2) * .9; P = lambda cx, cy, rx, ry, s: ((X - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 + w(s) * .09 < 1
    pat = P(20, 25, 11, 9, 1) | P(14, 36, 5, 8, 2) | P(46, 24, 12, 9, 3) | P(40, 31, 7, 6, 5) | P(33, 47, 7.5, 6, 4) | P(59, 44, 8, 6, 6) | P(66, 48, 5, 4.5, 8) | P(70, 22, 8, 7, 9)
    coat(e, m, L, pat, cu); e.c[ring(m)] = rgb(WL); r = ring(m); p = np.pad(m, 1); tl = r & ~(p[:-2, 1:-1] & p[1:-1, :-2]) & (Y < 40) & (X < 84); e.c[tl & ~pat] = rgb('6c5870'); e.c[tl & pat] = rgb(BR[0])
    return e
if __name__ == '__main__':
    import sys; show([draw(0).image()], sys.argv[1], 9)
