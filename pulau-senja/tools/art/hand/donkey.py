from flesh import *
W, H = 117, 81
CO = ['2e2540', '453b5a', '5e5674', '7a748a', '95909e', 'b0aaae', 'cbc4bc']; CL = '241c30'
WH = ['6e5e70', '988694', 'c2b2b0', 'e2d6c6', 'f6eeda', 'fffdf0']
DK = ['181020', '2a2032', '3e3246', '56485c', '74667a']
cu = [.13, .25, .385, .53, .69, .87]
ramp = lambda R, L, cuts: np.array([rgb(c) for c in R])[np.digitize(L, cuts)]
def leg(e, x, top, foot, knee, far, back):
    k = -1.2 if back else 0; f = grow(3, limb((x, top, 0), (x + knee + k, (top + foot) / 2 + 2, 0), 6.6 if back else 5.6, 3.9), limb((x + knee + k, (top + foot) / 2 + 2, 0), (x + knee * .2, foot - 5, 0), 3.9, 3.2), ball((x + knee * .2 + .8, foot - 3, 0), (4.9, 4.2, 4))); m, N = model(W, H, f, 4, 10); m[int(foot):] = False; old, oa = e.c.copy(), e.a.copy(); Y, X = np.mgrid[0:H, 0:W]; L = lit(N) - (.2 if far else -.0) - .04; e.paint(m, L, CO, cu, line=CL); r = ring(m)
    for y0 in (top + 9, top + 13): q = m & ~r & (Y == int(y0)) & (X < x + 3); e.c[q] = ramp(DK, L, [.3, .5, .7, .9])[q]  # faint bars on the legs, as donkeys have
    if not far: up = m & oa & (Y < top + 3); e.c[up] = old[up]; e.c[r & up & (X > x + 2) & (Y > top - 4)] = rgb(CO[1])
    hoof = m & (Y >= foot - 5); e.c[hoof] = ramp(['1c1420', '382c3a', '5c4e5a', '807078'], L, [.28, .5, .74])[hoof]; e.c[hoof & r] = rgb('150e18')
def draw(fr=0):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hd = 1 if fr in (2, 4) else 0; gr = 75; hr = np.roll(hair((H, W), (1, .55), 7, 15), b, 0); e.hr = hr
    # tail: thin, with a brush
    f = grow(1, limb((13, 33 + b, 0), (9, 40 + b, 0), 2.6, 2), limb((9, 40 + b, 0), (8.5 + st, 47 + b, 0), 2, 1.8)); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) - .05, CO, cu, line=CL); f = ball((8.5 + 1.5 * st, 53 + b, 0), (3.5, 7, 3), 6); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) + .1 * hair((H, W), (.1, 1), 6, 2), DK, [.3, .46, .62, .84], line='140e1a')
    leg(e, 37 - 5 * st, 52, gr - (2 if st < 0 else 0), 1.5 * st, 1, 1); leg(e, 70 + 5 * st, 52, gr - (2 if st > 0 else 0), -1.5 * st, 1, 0)
    f = grow(8, ball((25, 39 + b, 0), (15, 15.5, 14)), ball((44, 41 + b, 0), (22, 16.5, 17)), ball((62, 39 + b, 0), (14.5, 17, 15)), ball((74, 29 + b + hd, 0), (9.5, 15, 9), 30), ball((24, 47 + b, 8), (9.5, 12.5, 8)), ball((61, 47 + b, 8), (8, 12, 8)))
    m, N = model(W, H, f, 12, 22); L = lit(N, .22, .16) - .05 - .15 * np.clip((Y - 38 - b) / 20, 0, 1) + .028 * hr; e.paint(m, L, CO, cu, line=CL); r = ring(m)
    bel = m & ~r & (Y > 51 + ((X - 43) / 13) ** 2 * 3.4 + b + .9 * hr); e.c[bel] = ramp(WH, L + .1, [.2, .32, .46, .6, .8])[bel]
    # the cross every donkey carries: a line along the back and one down the shoulder
    y = Y - b; spn = m & (N[..., 1] < -.8 - .05 * hr) & (X < 72); sh = m & ~r & (np.abs(X - 63.5 - (y - 24) * .1 - .4 * hr) < np.clip(2.6 - (y - 24) * .07, .8, 3)) & (y < 46); e.c[(spn & ~r) | sh] = ramp(DK, L - .04, [.26, .44, .62, .82])[(spn & ~r) | sh]
    leg(e, 26 + 6 * st, 55, gr - (2 if st > 0 else 0), -1 - st, 0, 1); leg(e, 60 - 6 * st, 56, gr - (2 if st < 0 else 0), 1 + st, 0, 0)
    head(e, b + hd, fr == 1); return e
def ear(e, x, y, rx, ry, rot, far):
    f = ball((x, y, 0), (rx, ry, 3), rot); m, N = model(W, H, f, 0, 6); e.paint(m, lit(N) - (.18 if far else -.02), CO, cu, line=CL); Y, X = np.mgrid[0:H, 0:W] + .5; a = np.radians(rot); u, v = (X - x) * np.cos(a) + (Y - y) * np.sin(a), -(X - x) * np.sin(a) + (Y - y) * np.cos(a); q = m & ~ring(m) & (((u - .6) / (rx - 2.3)) ** 2 + ((v - 1.5) / (ry - 3)) ** 2 < 1); e.c[q] = rgb('a86c78' if far else 'd89890'); e.c[q & (u < -.4)] = rgb('7c4c60' if far else 'a86470'); t = m & (v < -ry * .66); e.c[t & ~ring(m)] = rgb(DK[2] if far else DK[3])
def head(e, b, blink):
    Y, X = np.mgrid[0:H, 0:W] + .5; cx, cy = 86, 26 + b; hr = e.hr; x, y = X - cx, Y - cy
    sh = ((x + 3) / 13) ** 2 + ((y - 9) / 13) ** 2 < 1; shade(e, sh & e.a, CO, 2)
    # brush mane down the neck, behind the ears
    for i, (mx, my) in enumerate([(63, 20), (66, 17), (69, 14.5), (72, 12.5), (75, 11)]): f = ball((mx, my + b * 1., 0), (3, 5.4, 2), 24 - i * 6); m, N = model(W, H, f, 0, 4); e.paint(m, lit(N) + .06 * hair((H, W), (-.3, 1), 5, 4 + i), DK, [.28, .44, .62, .84], line='140e1a')
    ear(e, cx + 6.5, cy - 15, 4.2, 10.5, 16, 1)
    # a long heavy head: brow, nose, jaw; the mouth white as milk
    f = grow(7, ball((cx, cy, 0), (11, 11, 9.5)), ball((cx + 7, cy + 8, 1), (10.5, 7.8, 8), 38), ball((cx + 13, cy + 13, 1), (7.6, 7.2, 7)), ball((cx - 2, cy + 6, 1), (8.6, 8, 7))); m, N = model(W, H, f, 8, 15); L = lit(N, .2, .1) - .02 + .02 * hr; e.paint(m, L, CO, cu, line=CL); r = ring(m)
    mz = m & ~r & (((x - 15) / 8.4) ** 2 + ((y - 14.5) / 7.2) ** 2 + .05 * hr < 1); ey = m & ~r & (((x - 4.5) / 5.4) ** 2 + ((y - .5) / 5) ** 2 + .05 * hr < 1); e.c[mz | ey] = ramp(WH, L + .05, [.2, .34, .5, .66, .86])[mz | ey]
    e.dots([(cx + 17, cy + 11), (cx + 18, cy + 11), (cx + 18, cy + 12), (cx + 17, cy + 12), (cx + 16, cy + 11)], '4a3444'); e.dots([(cx + 9, cy + 15), (cx + 10, cy + 16), (cx + 11, cy + 17), (cx + 12, cy + 17), (cx + 13, cy + 17), (cx + 14, cy + 17), (cx + 15, cy + 16)], '8a6070'); ch = m & ~r & (((x + .5) / 3.3) ** 2 + ((y - 8) / 2.1) ** 2 < 1); e.c[ch] = rgb('946a7c')
    x0, y0 = cx + 2, cy - 3
    if blink: e.dots([(x0 - 1, y0 + 3), (x0, y0 + 4), (x0 + 1, y0 + 4), (x0 + 2, y0 + 4), (x0 + 3, y0 + 4), (x0 + 4, y0 + 3)], '140c18')
    else: e.dots([(x0 + i, y0 + j) for i in range(5) for j in range(7) if (i, j) not in ((0, 0), (4, 0), (0, 6), (4, 6))], '140c18'); e.dots([(x0 + 1, y0 + 1), (x0 + 2, y0 + 1), (x0 + 1, y0 + 2), (x0 + 2, y0 + 2)], 'fdf6e4'); e.dots([(x0 + 2, y0 + 5), (x0 + 3, y0 + 5), (x0 + 3, y0 + 4)], '6a5484'); e.dots([(x0 - 1, y0), (x0 - 2, y0 + 1)], '140c18')
    ear(e, cx - 6, cy - 14.5, 4.9, 11.5, -14, 0)
    # the fringe falls forward between the ears
    f = grow(1.5, ball((cx + .5, cy - 10.5, 0), (5.5, 4, 3)), limb((cx + 2, cy - 9, 0), (cx + 5.5, cy - 4.5, 0), 2.6, 1), limb((cx - 1, cy - 9, 0), (cx + .5, cy - 4, 0), 2.4, .9)); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) + .1 * hair((H, W), (.4, 1), 5, 21), DK, [.28, .44, .62, .84], line='140e1a')
if __name__ == '__main__':
    import sys; show([draw(0).image()] if len(sys.argv) > 2 else [draw(k).image() for k in range(6)], sys.argv[1], 9 if len(sys.argv) > 2 else 4)
