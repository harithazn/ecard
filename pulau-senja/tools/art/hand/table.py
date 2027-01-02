from flesh import *
W = H = 26
def grid(): Y, X = np.mgrid[0:H, 0:W] + .5; return X, Y
def ell(X, Y, cx, cy, rx, ry, rot=0): a = np.radians(rot); u, v = (X - cx) * np.cos(a) + (Y - cy) * np.sin(a), -(X - cx) * np.sin(a) + (Y - cy) * np.cos(a); return (u / rx) ** 2 + (v / ry) ** 2
def maps(e, x, y, rows, col):
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c != '.': e.dots([(x + i, y + j)], col[c])
# a low white wheel with a wedge taken out, on a vine leaf; the rind is dry and grey, the inside soft
def goat_cheese():
    e = Easel(W, H); X, Y = grid(); LF = ['0c3a34', '14523a', '247238', '449638', '76bc40']
    for cx, a, r in ((7, 200, 8), (19, -20, 8), (13, 90, 7)):
        m = ell(X, Y, cx + np.cos(np.radians(a)) * 1, 19 + np.sin(np.radians(a)) * 1.5, r, 4.6, a if a != 90 else 0) < 1; e.paint(m, .75 - .03 * X + .1 * np.sin(X * 1.9 + Y), LF, [.3, .46, .6, .74], line='082a2c')
    RI = ['6e6078', '948698', 'b9adb0', 'd8cfc4', 'eee8d8', 'fbf8ec']; IN = ['b08a5c', 'd6b67c', 'f0d8a0', 'fbecc2', 'fff8e0']; L0 = '382c44'
    top = ell(X, Y, 13, 9.5, 10.6, 5.2) < 1; side = (np.abs(X - 13) < 10.6) & (Y > 9.5) & (ell(X, Y, 13, 16.5, 10.6, 5.2) < 1) | ((np.abs(X - 13) < 10.6) & (Y > 9.5) & (Y < 16.5)); side &= ~top
    L = .86 - .034 * X - .02 * (Y - 9) + .05 * np.sin(X * 2.3 + Y * 1.1); e.paint(side | top, np.where(top, 1.02 - .018 * X + .012 * (9 - Y), L), RI, [.2, .34, .5, .66, .9], line=L0)
    e.c[(ell(X, Y, 13, 9.5, 10.6, 5.2) > .8) & top & (Y > 9) & ~ring(side | top)] = rgb(RI[5])
    # the missing wedge: two cut faces, soft and pale, meeting in the middle
    def poly(P): n = len(P); q = [((P[(i + 1) % n][0] - P[i][0]) * (Y - P[i][1]) - (P[(i + 1) % n][1] - P[i][1]) * (X - P[i][0])) for i in range(n)]; return np.all([k >= 0 for k in q], 0) | np.all([k <= 0 for k in q], 0)
    gap = poly([(12.5, 9), (24, 11), (24, 24), (8, 24), (8, 14.5)]) & (top | side); e.c[gap] = rgb('1a5038'); sh = gap & (X < 16); e.c[sh] = rgb('103c34')
    back = poly([(12.5, 9), (23.4, 11), (23.4, 17.6), (12.5, 16.2)]) & gap; front = poly([(12.5, 9), (8, 14.5), (8, 21.5), (12.5, 16.2)]) & gap
    e.paint(back, .9 - .022 * (X - 13) - .02 * (Y - 9), IN, [.3, .5, .66, .84]); e.paint(front, .5 - .02 * (Y - 9), IN, [.16, .34, .44, .8]); e.path([(12, 9), (23, 11)], RI[5]); e.path([(12, 9), (8, 14)], RI[5]); e.path([(12, 10), (12, 16)], IN[1]); e.path([(13, 17), (22, 18)], L0); e.path([(12, 17), (8, 21)], L0); e.path([(23, 12), (23, 17)], RI[2])
    e.dots([(15, 12), (19, 14), (16, 15), (21, 16)], IN[1]); e.dots([(16, 12), (20, 14), (17, 15)], IN[4]); e.dots([(6, 9), (8, 7), (12, 6), (16, 7), (10, 8), (19, 8)], '4c8444'); e.dots([(7, 9), (9, 7), (13, 6), (17, 7)], '8ab860'); return e.image()
# a thick glazed bowl, orange porridge, a ribbon of coconut cream, three seeds, a wooden spoon and steam
def pumpkin_porridge():
    e = Easel(W, H); X, Y = grid(); BW = ['16284a', '20406c', '2e6494', '4c90b8', '84bed0', 'c4e6e0']; PO = ['8a3410', 'b8500e', 'dd7414', 'f29a24', 'fcc04a', 'ffe08c']
    Q = curve([(16, 11), (20, 6), (24, 2)]); e.dots([(int(x) + i, int(y) + j) for x, y in Q for i, j in ((-1, 0), (1, 0), (0, 1), (0, -1), (1, 1), (2, 1), (2, 0))], '3a1c14'); e.dots([(int(x), int(y)) for x, y in Q], 'd89850'); e.dots([(int(x) + 1, int(y)) for x, y in Q], 'a0602c')
    f = ball((13, 11, 0), (11.6, 12.4, 11)); m, N = model(W, H, f, 0, 12); m &= Y > 11; L = lit(N, .2, .1) + .06; e.paint(m, L, BW, [.22, .36, .5, .66, .82], line='0c1830'); foot = (np.abs(X - 13) < 5) & (Y > 22) & (Y < 25); e.paint(foot, .6 - .05 * (X - 8), BW, line='0c1830')
    rim = ell(X, Y, 13, 11.5, 12, 4.9) < 1; e.paint(rim, .8 - .025 * X, BW, [.2, .3, .44, .56, .74], line='0c1830'); so = ell(X, Y, 13, 11.8, 10, 3.5) < 1; e.paint(so, .78 - .03 * (X - 13) + .05 * (Y - 11), PO, [.2, .36, .5, .7, .95]); e.c[so & (Y < 9.8)] = rgb(PO[1]); e.c[so & (Y > 9.8) & (Y < 10.6) & (X > 6)] = rgb(PO[2])
    e.dots([(int(x), int(y)) for x, y in curve([(6, 12), (10, 9), (14, 11), (12, 14), (8, 13)])], 'fff4d8'); e.dots([(int(x), int(y)) for x, y in curve([(15, 13), (18, 14), (20, 12)])], 'fff4d8'); e.dots([(16, 10), (17, 10), (19, 11)], '3f7a34'); e.dots([(17, 11)], 'a8d060'); band = m & ~ring(m) & (Y > 17) & (Y < 19); e.c[band] = np.array([rgb('b8dcd4') if (i // 2) % 2 else rgb('2e6494') for i in range(W)])[np.mgrid[0:H, 0:W][1][band]]
    for x0, k in ((8, 0), (12, 2)): e.dots([(x0 + (1 if (i + k) % 4 < 2 else 0), 6 - i) for i in range(5)], 'fbf4e4')
    return e.image()
# squid from the grill, lying across a plate: charred bars, curled arms, a wedge of lime
def grilled_squid():
    e = Easel(W, H); X, Y = grid(); PL = ['5e6a84', '8c9ab0', 'bccad2', 'e2eae8', 'fbfdf6']; SQ = ['6a2a22', '9c4a30', 'cc7846', 'e8a468', 'f6c890', 'ffe8c0']
    pl = ell(X, Y, 13, 15.5, 12.6, 8.4) < 1; e.paint(pl, 1 - .02 * X - .018 * Y, PL, [.2, .36, .5, .66], line='283048'); w = ell(X, Y, 13, 14.8, 9.6, 5.9); e.c[(w < 1) & (w > .8) & (Y < 15)] = rgb(PL[1]); e.c[(w < 1) & (w > .8) & (Y >= 15)] = rgb(PL[4])
    arms = ([(15, 14), (20, 15), (23, 11), (19, 9)], [(15, 16), (20, 18), (25, 17), (22, 14)], [(14, 17), (16, 22), (22, 23), (20, 19)])
    for P in arms: Q = curve(P); e.dots([(int(x) + i, int(y) + j) for x, y in Q for i, j in ((-1, 0), (1, 0), (0, 1), (0, -1))], '5a1c24')
    for P in arms: Q = curve(P); e.dots([(int(x), int(y)) for x, y in Q], SQ[4]); e.dots([(int(x), int(y)) for i, (x, y) in enumerate(Q) if i > 30], SQ[3]); e.dots([(int(x), int(y)) for i, (x, y) in enumerate(Q) if i > 46], SQ[1])
    f = grow(2, ball((9.5, 11.5, 0), (7, 4.3, 4), 38), ball((5.5, 6.2, 0), (3, 2.2, 2), 38)); m, N = model(W, H, f, 0, 6); fin = (ell(X, Y, 3.6, 9.4, 3.6, 2, 70) < 1) | (ell(X, Y, 8.4, 4.6, 3.6, 2, 6) < 1); e.paint(fin, .7 - .02 * X, SQ, [.2, .36, .52, .68, .9], line='441420'); e.paint(m, lit(N) + .06, SQ, [.2, .34, .5, .66, .84], line='441420'); inn = m & ~ring(m)
    for k in range(4): d = (X - 5) * .79 + (Y - 7.5) * .61 - 1.2 - k * 2.7; q = inn & (np.abs(d) < .62); e.c[q] = rgb('6a2a22' if k % 2 else '7c3424')
    hd = ell(X, Y, 14.6, 15.4, 2.7, 2.4) < 1; e.paint(hd, .75 - .05 * (X - 12), SQ, [.2, .36, .5, .66, .9], line='441420'); e.dots([(14, 15), (16, 14)], '1c0c14'); e.dots([(14, 14)], 'fff4e0')
    lm = (ell(X, Y, 7, 18.2, 3.7, 2.9, -12) < 1) & (Y > 16.6); e.paint(lm, .8 - .06 * (X - 4), ['2c7030', '6cb03c', 'b8dc5c', 'e8f6a0'], [.3, .5, .7], line='14482c'); e.path([(4, 17), (10, 16)], 'f4fcd0'); e.dots([(6, 18), (8, 18)], 'f4fcd0'); return e.image()
# a cut log: bark in plates, a round end with its rings
def log(BK, EN, LN, seed=1, moss=0):
    e = Easel(W, H); X, Y = grid(); rng = np.random.default_rng(seed); a = np.radians(-38); ca, sa = np.cos(a), np.sin(a); x0, y0 = 7.6, 17.6; u = (X - x0) * ca + (Y - y0) * sa; v = -(X - x0) * sa + (Y - y0) * ca
    b = (u > 0) & (u < 15.5) & (np.abs(v) < 6) | (((u - 15.5) / 2.6) ** 2 + (v / 6) ** 2 < 1); L = .62 - .3 * (v / 6) - .12 * (v / 6) ** 2; pl = np.sin(v * 1.9 + .8 * np.sin(u * .9 + seed)); br = (np.sin(u * 1.35 + np.round(v / 1.7) * 2.2) > .86); L = L - .17 * (pl > .55) - .12 * br + .06 * (pl < -.5); e.paint(b, L, BK, [.2, .34, .48, .6, .74], line=LN)
    en = (u / 4.1) ** 2 + (v / 6.2) ** 2; E_ = en < 1; r = np.sqrt(en) + .05 * np.sin(np.arctan2(v, u) * 3 + seed); e.paint(E_, .8 - .035 * v, EN, [.3, .5, .6, .9], line=LN); inn = E_ & ~ring(E_); e.c[inn & (r > .76)] = rgb(BK[4]); e.c[inn & (r > .76) & (v > 1.5)] = rgb(BK[3]); e.c[inn & (r > .42) & (r < .6)] = rgb(EN[2]); e.c[inn & (r < .2)] = rgb(EN[1]); e.c[inn & (r < .76) & (r >= .6) & (v < 0)] = rgb(EN[4])
    if moss: q = b & ~ring(b) & (v < -2.6 + .9 * np.sin(u * 2)) & (u > 3) & (u < 12); e.c[q] = np.array([rgb(c) for c in ('2c6a34', '4f9438', '86bc44')])[np.digitize(L, [.66, .82])][q]
    return e.image()
def wood(): return log(['3c1c1a', '5c2e20', '7e4626', 'a2642e', 'c0823c', 'd89e50'], ['8a5228', 'bb7e3c', 'dea858', 'f2ca7c', 'fde4a4'], '2a1216', 1)
def hardwood(): return log(['20121e', '341c26', '4c2a2e', '683a34', '86503e', 'a66c50'], ['4a1c1c', '7a3426', 'a4543a', 'c67e54', 'e2a87a'], '170a14', 4, 1)
ALL = dict(goat_cheese=goat_cheese, pumpkin_porridge=pumpkin_porridge, grilled_squid=grilled_squid, wood=wood, hardwood=hardwood)
if __name__ == '__main__':
    import sys; show([f() for f in ALL.values()], sys.argv[1], 18)
