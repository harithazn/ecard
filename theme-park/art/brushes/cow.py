from flesh import *
W, H = 114, 78
WH = ['54445c', '7c6a84', 'a3929e', 'c8b8b2', 'e6dac8', 'f7f0de', 'fffef4']; WL = '38283e'
BR = ['3c1a20', '5c2a20', '7e3c20', 'a25226', 'c06c30', 'd68a44', 'e8a85e']; BL = '2a1018'
PK = ['7e3a4c', 'a8566a', 'd07c88', 'eda4a4', 'fbc6bc']
HN = ['8a6a4c', 'c8a468', 'f0d898', 'fff6d0']
def coat(e, m, L, pat, cuts):  # two coats in one skin: white, and brown where the patch is
    e.paint(m, L, WH, cuts); k = np.digitize(L * .8 - .02 + .035 * e.hr, cuts); C = np.array([rgb(c) for c in BR]); q = m & pat; e.c[q] = C[k][q]
def leg(e, x, top, foot, knee, far, back):
    f = grow(3, limb((x, top, 0), (x + knee, (top + foot) / 2 + 2, 0), 7.2 if back else 6.4, 4.6), limb((x + knee, (top + foot) / 2 + 2, 0), (x + knee * .2, foot - 4, 0), 4.6, 4.3), ball((x + knee * .2 + .8, foot - 3, 0), (5.8, 4, 4.6))); m, N = model(W, H, f, 4, 10); m[int(foot):] = False; old = e.c.copy(); oa = e.a.copy(); L = lit(N) - (.2 if far else -.02); e.paint(m, L, WH, [.16, .28, .42, .56, .72, .9], line=WL); Y, X = np.mgrid[0:H, 0:W]; r = ring(m)
    if not far:  # the upper end melts into the body: only its shaded side is drawn there
        up = m & oa & (Y < top + 2); e.c[up] = old[up]; fold = r & up & (X > x + 2) & (Y > top - 4); e.c[fold] = rgb(WH[1]); mid = m & ~r & (Y >= top + 2) & (Y < top + 7); e.c[mid & (L > .5)] = rgb(WH[3]); e.c[mid & (L <= .5)] = rgb(WH[2])
    hoof = m & (Y >= foot - 6); R = ['24141e', '3c2630', '5c424a', '86686a']; e.c[hoof] = np.array([rgb(c) for c in R])[np.digitize(L, [.34, .6, .8])][hoof]; e.c[hoof & r] = rgb('1a0e18'); e.dots([(int(x + knee * .2 + 2), int(foot - 3)), (int(x + knee * .2 + 2), int(foot - 2))], '1a0e18'); return m
def draw(fr=0):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; st = {2: 1, 4: -1}.get(fr, 0); up = 1 if fr in (3, 5) else 0; b = -up; hd = 1 if fr in (2, 4) else 0; gr = 73; e.hr = np.roll(hair((H, W), (1, .5), 6, 7), b, 0); cu = [.13, .25, .385, .53, .68, .85]
    # tail behind, with its tuft
    T = [(12, 26 + b), (8, 30 + b), (7, 38 + b), (8 + st, 46 + b)]; e.path([(x - 1, y) for x, y in T], WL, 5); e.path(T, WH[4], 2); f = ball((9 + st, 50 + b, 0), (3.6, 6, 3), 8); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) + .05 * hair((H, W), (.1, 1), 5, 2), BR, line=BL)
    leg(e, 38 - 5 * st, 52, gr - (2 if st < 0 else 0), 1.5 * st, 1, 1); leg(e, 71 + 5 * st, 52, gr - (2 if st > 0 else 0), -1.5 * st, 1, 0)
    # udder
    f = grow(2, ball((38, 57 + b, 3), (8, 5.5, 6)), limb((34, 60 + b, 5), (34, 64 + b, 5), 1.7, 1.4), limb((41, 60 + b, 5), (41.5, 64 + b, 5), 1.7, 1.4)); m, N = model(W, H, f, 0, 12); e.paint(m, lit(N) - .1, PK, [.25, .42, .58, .8], line='5c2638')
    # barrel: hip bone, belly, shoulder, thick neck
    f = grow(8, ball((25, 36 + b, 0), (16, 17.5, 15)), ball((44, 39 + b, 0), (23, 19.5, 18)), ball((62, 37 + b, 0), (16, 18.5, 16)), ball((74, 31 + b + hd, 1), (12, 14, 11)), ball((24, 45 + b, 9), (10.5, 14, 9)), ball((62, 46 + b, 8), (8.5, 13, 8))); m, N = model(W, H, f, 12, 24); hr = e.hr; L = lit(N, .22, .16) + .04 - .2 * np.clip((Y - 36 - b) / 22, 0, 1) + .018 * hr
    y = Y - b; w = lambda s: np.sin(X * .55 + s) * .9 + np.sin(y * .7 + s * 2) * .9; P = lambda cx, cy, rx, ry, s: ((X - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 + w(s) * .12 + .05 * hr < 1
    pat = P(20, 25, 11, 9, 1) | P(14, 36, 5, 8, 2) | P(46, 24, 12, 9, 3) | P(40, 31, 7, 6, 5) | P(33, 47, 7.5, 6, 4) | P(59, 44, 8, 6, 6) | P(66, 48, 5, 4.5, 8) | P(70, 22, 8, 7, 9)
    coat(e, m, L, pat, cu); e.c[ring(m)] = rgb(WL); r = ring(m); p = np.pad(m, 1); tl = r & ~(p[:-2, 1:-1] & p[1:-1, :-2]) & (Y < 40) & (X < 84); e.c[tl & ~pat] = rgb('6c5870'); e.c[tl & pat] = rgb(BR[0])
    leg(e, 26 + 6 * st, 54, gr - (2 if st > 0 else 0), -1 - st, 0, 1); leg(e, 60 - 6 * st, 55, gr - (2 if st < 0 else 0), 1 + st, 0, 0)
    head(e, b + hd, fr == 1)
    return e
def horn(e, P, flip):
    for (x0, y0, r0), (x1, y1, r1) in zip(P, P[1:]): pass
    f = grow(1.5, *[limb((x0, y0, 0), (x1, y1, 0), r0, r1) for (x0, y0, r0), (x1, y1, r1) in zip(P, P[1:])]); m, N = model(W, H, f, 0, 6); e.paint(m, lit(N) - (.12 if flip else 0), HN, [.34, .56, .82], line='4a3038')
def head(e, b, blink):
    Y, X = np.mgrid[0:H, 0:W] + .5; cx, cy = 84, 27 + b; cu = [.13, .25, .385, .53, .68, .85]
    # the head's shade on neck and shoulder
    sh = ((X - cx + 2) / 15.5) ** 2 + ((Y - cy - 8) / 15) ** 2 < 1; sk = sh & e.a & (e.c != rgb(WL)).any(-1) & (Y < 60); shade(e, sk, WH, 2); shade(e, sk, BR, 2)
    # far ear and far horn first
    horn(e, [(cx + 8, cy - 11, 2.6), (cx + 12, cy - 15, 2.3), (cx + 12.5, cy - 20, 1.2)], 1)
    f = ball((cx + 15.5, cy - 7, 0), (7, 3.8, 2.4), -14); m, N = model(W, H, f, 0, 6); e.paint(m, lit(N) - .16, BR, cu, line=BL); e.c[(((X - cx - 16) / 4.2) ** 2 + ((Y - cy + 6.6) / 1.6) ** 2 < 1) & m & ~ring(m)] = rgb('b8707a')
    # skull with a flat brow, cheeks, and the long bridge of the nose
    f = grow(7, ball((cx, cy - 3, 0), (12.6, 10.5, 10)), ball((cx + 2.5, cy + 6, 2), (11.4, 11, 10)), ball((cx - 3.5, cy + 4, 1), (9.5, 9.5, 8))); m, N = model(W, H, f, 8, 16); hr = hair((H, W), (.35, 1), 5, 9); L = lit(N, .2, .1) + .03 + .02 * hr
    y = Y - cy; x = X - cx; pat = ((x - 9.5) / 7.5) ** 2 + ((y + 1.5) / 10.5) ** 2 + .05 * hr + .12 * np.sin(y * .8) < 1; pat |= ((x + 10) / 5.5) ** 2 + ((y + 3) / 9) ** 2 + .06 * hr < 1; coat(e, m, L, pat, cu); e.c[ring(m)] = rgb(WL)
    # muzzle: a soft pink cushion with two nostrils and a small smile
    f = grow(3, ball((cx + 1.5, cy + 15, 3), (10, 7.6, 8)), ball((cx + 10.5, cy + 14.5, 3), (9, 7.2, 8))); m, N = model(W, H, f, 6, 16); L = lit(N, .2, .16) + .03; e.paint(m, L, PK, [.24, .42, .6, .84], line='5c2638')
    for nx in (-1, 11): e.dots([(cx + nx + i, cy + 13 + j) for i in range(4) for j in range(3) if (i, j) not in ((0, 0), (3, 2))], '8a3c50'); e.dots([(cx + nx + 1, cy + 14), (cx + nx + 2, cy + 14), (cx + nx + 1, cy + 15)], '4a1c30')
    e.dots([(cx + 1, cy + 18), (cx + 2, cy + 19), (cx + 3, cy + 19), (cx + 4, cy + 19), (cx + 5, cy + 19), (cx + 6, cy + 18), (cx + 7, cy + 19), (cx + 8, cy + 19), (cx + 9, cy + 19), (cx + 10, cy + 18)], '8a3c50')
    # eyes
    for ex, k in ((-5, 0), (8, 1)):
        x0, y0 = cx + ex, cy - 2
        if blink: e.dots([(x0 - 1, y0 + 3), (x0, y0 + 4), (x0 + 1, y0 + 4), (x0 + 2, y0 + 4), (x0 + 3, y0 + 4), (x0 + 4, y0 + 3)], '140c18'); continue
        e.dots([(x0 + i, y0 + j) for i in range(5) for j in range(7) if (i, j) not in ((0, 0), (4, 0), (0, 6), (4, 6))], '140c18'); e.dots([(x0 + 1, y0 + 1), (x0 + 2, y0 + 1), (x0 + 1, y0 + 2), (x0 + 2, y0 + 2)], 'fdf6e4'); e.dots([(x0 + 2, y0 + 5), (x0 + 3, y0 + 5), (x0 + 3, y0 + 4)], '6a4a68'); e.dots([(x0 + (4 if k else -1), y0), (x0 + (5 if k else -2), y0 + 1)], '140c18')
    # near ear, near horn, and the curl of hair on the brow
    f = ball((cx - 15.5, cy - 5, 0), (8.6, 4.6, 3), 16); m, N = model(W, H, f, 0, 6); e.paint(m, lit(N) + .03, BR, cu, line=BL); inn = (((X - cx + 15.5) * .96 + (Y - cy + 4.6) * .28) / 5.6) ** 2 + (((Y - cy + 4.4) * .96 - (X - cx + 15.5) * .28) / 2) ** 2 < 1; inn &= m & ~ring(m); e.c[inn] = rgb('d98c8c'); e.c[inn & (Y > cy - 4.5 + (X - cx + 15.5) * .3)] = rgb('a85c68')
    horn(e, [(cx - 7, cy - 11, 3), (cx - 11, cy - 15.5, 2.6), (cx - 11.5, cy - 21, 1.3)], 0)
    tf = ((X - cx - .5) / 7.5) ** 2 + ((Y - cy + 11) / 4.6) ** 2 < 1; _, N = model(W, H, ball((cx + .5, cy - 11, 0), (8, 5.5, 7)), 4, 9); mm, _ = tufts(e, tf, np.where(tf, lit(N) + .03, .5), WH, 5.2, 4, r=.74, cuts=cu, off=b); r = ring(mm); e.c[r] = rgb('8a7488')
    # bell on a red strap, under the throat
    e.path([(cx - 11, cy + 10), (cx - 10, cy + 15), (cx - 8, cy + 18)], '5a1420', 4); e.path([(cx - 10, cy + 11), (cx - 9, cy + 15), (cx - 7, cy + 18)], 'b8383a', 2)
    f = grow(1, limb((cx - 7, cy + 20, 0), (cx - 7, cy + 25, 0), 2.6, 4.2)); m, N = model(W, H, f, 0, 6); m &= Y < cy + 28; e.paint(m, lit(N), ['8a4a14', 'c87c18', 'f0b428', 'ffdf6a'], [.3, .5, .78], line='4a2410'); e.dots([(cx - 7, cy + 27), (cx - 8, cy + 27)], '2a1408'); e.dots([(cx - 9, cy + 21)], 'fff6c0')
if __name__ == '__main__':
    import sys; show([draw(k).image() for k in range(6)], sys.argv[1], 4)
