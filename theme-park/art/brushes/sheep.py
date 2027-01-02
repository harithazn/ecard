from flesh import *
W, H = 117, 75
WO = ['5b4a5e', '85708a', 'ab97a0', 'cdbcae', 'e8dbc0', 'f8f0d8', 'fffdf0']; WL = '3e3046'
FA = ['2a1c2c', '3f2a36', '573b42', '74524e', '93705f', 'b4907a']; FL = '1e1422'; CAP = 5
def leg(e, x, top, foot, knee, far):
    # upper part in wool, the shank bare and dark, a split hoof
    f = grow(2.5, limb((x, top, 0), (x + knee, (top + foot) / 2 + 1, 0), 4.6, 3), limb((x + knee, (top + foot) / 2 + 1, 0), (x + knee * .2, foot - 3, 0), 3, 2.5), ball((x + knee * .2 + 1, foot - 2.2, 0), (4.4, 3, 3.6))); m, N = model(W, H, f, 4, 9); m[int(foot):] = False; L = lit(N) - (.2 if far else 0); e.paint(m, L, FA[:4] if far else FA[:5], [.3, .48, .7] if far else [.24, .4, .56, .74], line=FL); Y = np.mgrid[0:H, 0:W][0]; hoof = m & (Y > foot - 4.5) & ~ring(m); e.c[hoof] = rgb('1e1422'); e.dots([(int(x + knee * .2 - 1), int(foot - 4)), (int(x + knee * .2), int(foot - 4))], '5a4450' if far else '7a6470'); return m
def draw(fr=0):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; st = {2: 1, 4: -1}.get(fr, 0); up = 1 if fr in (3, 5) else 0; b = -up; hd = 1 if fr in (2, 4) else 0
    gr = 69
    leg(e, 41 - 5 * st, 50, gr - (2 if st < 0 else 0), 1.5 * st, 1); leg(e, 71 + 5 * st, 50, gr - (2 if st > 0 else 0), -1.5 * st, 1)
    leg(e, 31 + 6 * st, 51, gr - (2 if st > 0 else 0), -1 - st, 0); leg(e, 61 - 6 * st, 51, gr - (2 if st < 0 else 0), 1 + st, 0)
    # the fleece: rump, barrel, chest and the thick neck in one
    f = grow(7, ball((32, 37 + b, 0), (18.5, 18, 17)), ball((49, 35 + b, 0), (22, 20, 18)), ball((64, 37 + b, 0), (16, 18, 16)), ball((75, 27 + b + hd, 1), (12, 14, 12))); m, N = model(W, H, f, 12, 24); L = lit(N, .2, .2) + .02 - .24 * np.clip((Y - 33 - b) / 25, 0, 1); cu = [.13, .25, .385, .54, .71, .9]; e.paint(m, L - .08, WO, cu); m2, L2 = tufts(e, thin(m, 3), L, WO, 7.4, 23, r=.7, cuts=cu, off=b); m2 = m2 | m
    r = ring(m2); e.c[r] = rgb(WL); p = np.pad(m2, 1); tl = r & ~(p[:-2, 1:-1] & p[1:-1, :-2]) & (Y < 34) & (X < 84); e.c[tl] = rgb('6f5a74'); m = m2
    # a small tail of wool, hanging over the rump
    tm = ((X - 15) / 5.2) ** 2 + ((Y - 33 - b) / 7.5) ** 2 < 1; t2, _ = tufts(e, tm, np.where(tm, .8 - .018 * (Y - 26 - b), .5), WO, 5.6, 3, r=.72, cuts=cu, off=b); q = ring(t2); e.c[q] = rgb('77627c'); e.c[q & (Y > 38 + b)] = rgb(WL); e.c[q & (X > 15) & np.roll(m2, -1, 1)] = rgb('b9a7a4')
    head(e, b + hd + (fr == 1) * 0, fr == 1)
    return e
def head(e, b, blink):
    Y, X = np.mgrid[0:H, 0:W] + .5; cx, cy = 86, 29 + b; cu = [.13, .25, .385, .54, .71, .9]
    f = grow(2, ball((cx + 11.5, cy - 7.5, 0), (7.6, 3.8, 2), -30)); m, N = model(W, H, f, 0, 6); e.paint(m, lit(N) - .2, FA[:4], [.3, .48, .7], line=FL)  # far ear
    sh = ((X - cx + 3) / 15.5) ** 2 + ((Y - cy - 7) / 13.5) ** 2 < 1; shade(e, sh & e.a & (e.c != rgb(WL)).any(-1), WO, 2)  # the head's shade on the chest
    f = grow(6, ball((cx, cy, 0), (11.6, 11.6, 10)), ball((cx + 7, cy + 7.6, 2), (10.6, 8.4, 8)), ball((cx - 2, cy + 6, 2), (8.6, 7.8, 7))); m, N = model(W, H, f, 10, 16); L = lit(N, .2, .12) + .03 + .03 * hair((H, W), (1, 1.2), 4, 3); e.paint(m, L, FA, [.22, .36, .5, .66, .82], line=FL)
    mz = m & (((X - cx - 11.3) / 7.8) ** 2 + ((Y - cy - 9.6) / 6) ** 2 < 1) & ~ring(m); k = np.digitize(L, [.24, .4, .56, .72]); C = np.array([rgb(c) for c in ('5b3a44', '7c5358', '9f7468', 'c09880', 'dcbc9c')]); e.c[mz] = C[k][mz]
    e.dots([(cx + 13, cy + 7), (cx + 14, cy + 7), (cx + 15, cy + 7), (cx + 14, cy + 8), (cx + 15, cy + 8)], '2a1420'); e.dots([(cx + 9, cy + 13), (cx + 10, cy + 13), (cx + 11, cy + 13), (cx + 12, cy + 13), (cx + 13, cy + 12), (cx + 14, cy + 12), (cx + 8, cy + 12)], '4a2836')
    ch = m & (((X - cx - .5) / 3.6) ** 2 + ((Y - cy - 7.5) / 2.3) ** 2 < 1); e.c[ch] = rgb('a8625c')  # a warm cheek
    x, y = cx + 3, cy - 1
    if blink: e.dots([(x - 1, y + 3), (x, y + 4), (x + 1, y + 4), (x + 2, y + 4), (x + 3, y + 4), (x + 4, y + 3)], FL)
    else:
        e.dots([(x + i, y + j) for i in range(5) for j in range(6) if (i, j) not in ((0, 0), (4, 0), (0, 5), (4, 5))], '140c18'); e.dots([(x + 1, y + 1), (x + 2, y + 1), (x + 1, y + 2), (x + 2, y + 2)], 'fdf6e4'); e.dots([(x + 3, y + 4), (x + 2, y + 4)], '5f4a78'); e.dots([(x, y - 1), (x + 1, y - 2), (x + 2, y - 2), (x + 3, y - 1)], FA[4])
    # the cap of wool between the ears, a fringe falling over the brow
    cap = ((X - cx + 1.5) / 12) ** 2 + ((Y - cy + 9.5) / 6.6) ** 2 < 1; _, N = model(W, H, ball((cx - 1.5, cy - 9.5, 0), (13, 8.5, 9)), 8, 12); L = np.where(cap, lit(N, .2, .2) + .03, .5); mm, _ = tufts(e, cap & (Y < cy - 5), L, WO, 5.4, CAP, r=.78, cuts=cu, off=b); r = ring(mm); p = np.pad(mm, 1); e.c[r] = rgb('77627c'); e.c[r & ~p[2:, 1:-1]] = rgb(WL); e.c[r & (X < cx - 6) & (Y > cy - 12)] = rgb('ab97a0')
    f = ball((cx - 11.5, cy - 1.5, 0), (9.6, 4.5, 2.8), -22); m, N = model(W, H, f, 0, 6); e.paint(m, lit(N) + .05, FA, [.24, .4, .56, .74, .9], line=FL); dx, dy = X - cx + 11.8, Y - cy + 1.2; inn = (dx * .927 - dy * .375) ** 2 / 38 + (dx * .375 + dy * .927) ** 2 / 4.2 < 1; inn &= m & ~ring(m); e.c[inn] = rgb('c08480'); e.c[inn & (Y > cy - 1 - dx * .3)] = rgb('94585f')
if __name__ == '__main__':
    import sys; show([draw(k).image() for k in range(6)], sys.argv[1], 4)
