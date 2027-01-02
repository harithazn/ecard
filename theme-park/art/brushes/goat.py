from flesh import *
W, H = 99, 74
CO = ['3a1c1e', '5a2a1c', '80401e', 'a65a26', 'c87a34', 'e09a4c', 'f2bc74']; CL = '28101a'
CR = ['6a5058', '94787a', 'c0a594', 'e2cfb0', 'f8ecd0', 'fffaea']
DK = ['1e1018', '341c22', '4c2c2a', '6c4434', '8c5e44']
HO = ['3e3440', '5e5260', '867a80', 'b4a8a0', 'dcd2bc', 'f6efdc']; HL = '241a2a'
cu = [.13, .25, .385, .53, .68, .86]
def leg(e, x, top, foot, knee, far, back):
    w = 5.6 if back else 4.8; f = grow(2.5, limb((x, top, 0), (x + knee - (1 if back else 0), (top + foot) / 2 + 2, 0), w, 3.1), limb((x + knee - (1 if back else 0), (top + foot) / 2 + 2, 0), (x + knee * .2, foot - 4, 0), 3.1, 2.7), ball((x + knee * .2 + .8, foot - 2.6, 0), (4.2, 3.4, 3.4))); m, N = model(W, H, f, 4, 9); m[int(foot):] = False; old, oa = e.c.copy(), e.a.copy(); Y, X = np.mgrid[0:H, 0:W]; L = lit(N) - (.2 if far else -.02) - .1 * np.clip((Y - top - 4) / 12, 0, 1); e.paint(m, L, CO, cu, line=CL); r = ring(m)
    low = m & (Y > foot - 13) & ~r; e.c[low] = np.array([rgb(c) for c in DK])[np.digitize(L, [.2, .38, .56, .74])][low]  # dark stockings
    if not far: up = m & oa & (Y < top + 3); e.c[up] = old[up]; e.c[r & up & (X > x + 2) & (Y > top - 3)] = rgb(CO[1])
    hoof = m & (Y >= foot - 4); e.c[hoof] = np.array([rgb(c) for c in ('181018', '302630', '54464e')])[np.digitize(L, [.3, .55])][hoof]; e.c[hoof & r] = rgb('120a12'); e.dots([(int(x + knee * .2 + 1), int(foot - 2)), (int(x + knee * .2 + 1), int(foot - 3))], '120a12')
def draw(fr=0):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hd = 1 if fr in (2, 4) else 0; gr = 69; hr = np.roll(hair((H, W), (.8, .75), 7, 5), b, 0); e.hr = hr
    leg(e, 32 - 5 * st, 48, gr - (2 if st < 0 else 0), 1.5 * st, 1, 1); leg(e, 60 + 5 * st, 48, gr - (2 if st > 0 else 0), -1.5 * st, 1, 0)
    # tail: short, up, with light hair under it
    f = grow(1.5, limb((13, 30 + b, 0), (8.5, 23 + b, 0), 3.4, 2.6), limb((8.5, 23 + b, 0), (8, 18.5 + b, 0), 2.6, 1.4)); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) + .05 * hr, CO, cu, line=CL); e.dots([(11, 30 + b), (10, 28 + b), (9, 26 + b), (10, 29 + b)], CR[3])
    # body: hips high, belly round, deep chest, neck rising
    f = grow(7, ball((22, 37 + b, 0), (12.5, 13, 12)), ball((38, 39 + b, 0), (19, 14.5, 15)), ball((54, 37 + b, 0), (12.5, 15, 13)), ball((64, 29 + b + hd, 0), (8.5, 12, 8), 28), ball((20.5, 43 + b, 7), (8, 10.5, 7)), ball((53, 43 + b, 7), (7, 10, 7)))
    m, N = model(W, H, f, 12, 20); L = lit(N, .22, .16) - .05 - .16 * np.clip((Y - 34 - b) / 18, 0, 1) + .032 * hr; e.paint(m, L, CO, cu, line=CL); r = ring(m)
    bel = m & ~r & (Y > 47 + ((X - 38) / 11) ** 2 * 3.2 + b + .8 * hr); e.c[bel] = np.array([rgb(c) for c in CR])[np.digitize(L + .12, [.2, .32, .46, .6, .8])][bel]
    sp = m & ~r & (N[..., 1] < -.72 - .05 * hr) & (X < 62); e.c[sp] = np.array([rgb(c) for c in DK])[np.digitize(L, [.3, .5, .68, .9])][sp]  # the dark line along the back
    # ragged hair hanging from breast and belly: little points that start inside the body
    p = np.pad(m, 1); low = m & ~p[2:, 1:-1]
    for x0, n in ((30, 2), (37, 3), (45, 2), (61, 3), (63, 2)):
        ys = np.nonzero(m[:, x0])[0]
        if len(ys): y1 = ys.max(); e.dots([(x0, y1 + n), (x0 - 1, y1 + 1), (x0 + 1, y1 + 1)], CL); e.dots([(x0 - 1, y1 + 2), (x0 + 1, y1 + 2)] if n > 2 else [], CL); e.dots([(x0, y1 + i) for i in range(n)], CR[1] if x0 < 52 else CO[1])
    leg(e, 23 + 6 * st, 50, gr - (2 if st > 0 else 0), -1 - st, 0, 1); leg(e, 51 - 6 * st, 51, gr - (2 if st < 0 else 0), 1 + st, 0, 0)
    head(e, b + hd, fr == 1); return e
def horn(e, ox, oy, r, dark, a0=-4, a1=-176):  # a swept horn: thick at the brow, rings across it, a fine tip
    Y, X = np.mgrid[0:H, 0:W] + .5; dx, dy = (X - ox) / 1.15, Y - oy; a = np.degrees(np.arctan2(dy, dx)); a = np.where(a > 90, a - 360, a); t = (a - a0) / (a1 - a0); d = np.hypot(dx, dy) - r + t * .8; w = 3.6 * (1 - t * .86); m = (t > -.02) & (t < 1) & (np.abs(d) < np.maximum(w, .8)); q = d / np.maximum(w, .8); L = .56 + .3 * q * np.sin(np.radians(-a)) - .12 * np.cos(np.radians(a)) * q - dark - .1 * (q < -.4); ringy = ((t * 9) % 1 < .3) & (t < .8); L = np.where(ringy, L - .17, L); e.paint(m, L, HO, [.14, .3, .46, .6, .76], line=HL)
def head(e, b, blink):
    Y, X = np.mgrid[0:H, 0:W] + .5; cx, cy = 72, 22 + b; hr = e.hr
    sh = ((X - cx + 2) / 12) ** 2 + ((Y - cy - 7) / 11) ** 2 < 1; shade(e, sh & e.a, CO, 2)
    horn(e, cx - 5, cy - 7, 10.5, .22)
    f = ball((cx + 9.5, cy - 4, 0), (6, 2.7, 2), -12); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) - .2, CO, cu, line=CL)
    # long face: brow, bridge of the nose, jaw
    f = grow(5, ball((cx, cy, 0), (9.6, 9, 8)), ball((cx + 6.5, cy + 6.5, 1), (9, 6.4, 6.6), 32), ball((cx - 1, cy + 5, 1), (7.6, 6.6, 6))); m, N = model(W, H, f, 8, 13); L = lit(N, .2, .1) + .02 + .022 * hr; e.paint(m, L, CO, cu, line=CL); r = ring(m); x, y = X - cx, Y - cy
    C = np.array([rgb(c) for c in CR]); k = np.digitize(L - .02, [.18, .32, .48, .64, .84]); bl = m & ~r & (np.abs((y - x * .62 + 3.4)) < 2 + .3 * hr) & (x > 2); mz = m & ~r & (((x - 12) / 5.4) ** 2 + ((y - 9.6) / 4.6) ** 2 + .05 * hr < 1); e.c[bl | mz] = C[k][bl | mz]  # white stripe down the nose, pale mouth
    e.dots([(cx + 14, cy + 7), (cx + 15, cy + 7), (cx + 15, cy + 8)], '4a2430'); e.dots([(cx + 9, cy + 12), (cx + 10, cy + 13), (cx + 11, cy + 13), (cx + 12, cy + 12)], '6a3a40'); ch = m & ~r & (((x + .5) / 3) ** 2 + ((y - 7) / 2) ** 2 < 1); e.c[ch] = rgb('c46c3e')
    x0, y0 = cx + 2, cy - 1
    if blink: e.dots([(x0 - 1, y0 + 2), (x0, y0 + 3), (x0 + 1, y0 + 3), (x0 + 2, y0 + 3), (x0 + 3, y0 + 3), (x0 + 4, y0 + 2)], '140c18')
    else: e.dots([(x0 + i, y0 + j) for i in range(5) for j in range(5) if (i, j) not in ((0, 0), (4, 0), (0, 4), (4, 4))], '140c18'); e.dots([(x0 + 1, y0 + 1), (x0 + 2, y0 + 1), (x0 + 1, y0 + 2)], 'fffbe8'); e.dots([(x0 + 2, y0 + 3), (x0 + 3, y0 + 3), (x0 + 3, y0 + 2)], 'b87420')
    # the beard: one soft lock, split at the end, with long strokes
    f = grow(1.5, limb((cx + 9, cy + 13, 0), (cx + 8, cy + 19, 0), 3.9, 2.5), limb((cx + 8, cy + 19, 0), (cx + 5, cy + 26, 0), 2.3, .5), limb((cx + 9, cy + 17, 0), (cx + 9.5, cy + 22, 0), 1.9, .5)); m, N = model(W, H, f, 0, 6); m &= Y > cy + 12; st = np.roll(hair((H, W), (-.18, 1), 7, 8), b_(cy), 0); e.paint(m, lit(N) + .1 * st - .12 * np.clip((Y - cy - 17) / 8, 0, 1) + .08, CR, [.18, .32, .46, .62, .82], line=HL); e.dots([(cx + 6, cy + 12), (cx + 7, cy + 12), (cx + 8, cy + 12)], CR[2])
    horn(e, cx - 9, cy - 6.5, 12, 0)
    f = ball((cx - 11, cy - .5, 0), (7.4, 3.3, 2.4), -8); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N) + .03, CO, cu, line=CL); q = (((X - cx + 11) / 4.8) ** 2 + ((Y - cy + .2) / 1.3) ** 2 < 1) & m & ~ring(m); e.c[q] = rgb('d08c80')
def b_(cy): return cy - 22
if __name__ == '__main__':
    import sys; show([draw(0).image()] if len(sys.argv) > 2 else [draw(k).image() for k in range(6)], sys.argv[1], 9 if len(sys.argv) > 2 else 4)
