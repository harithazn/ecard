# The town under the lake where lost things go: a door that stands alone, a clock, a tree of keys, a line of socks, heaps of shoes and umbrellas, and the ferry with its bell
from bread import *
PLUM = ['20103c', '3a1c5c', '582c84', '7844a8', '9c6cc8', 'c8a0e4', 'f0dcfc']; PLL = '140824'; DRIFT = ['34284c', '544468', '786884', '9c8c9c', 'c0b0b4', 'e0d4cc', 'f8f0e8']; DRL = '1c1430'; AMBER = ['5c3010', '985c14', 'd09420', 'f4c444', 'fce488', 'fff8c8', 'ffffff']
def rosevine(e, P, n=14, seed=1, R=ROSEC, big=1., fl=.42):  # a climber: a thin stem, leaves left and right, roses where there is light
    g = np.random.default_rng(seed); C = curve(P, 120); e.dots(C, LEAF[0]); e.dots([(a + 1, b) for a, b in C], LEAF[1]); X, Y = e.grid(); F = []
    for i in range(n):
        a, b = C[min(119, int((i + .5) / n * 120))]
        for d in (-1, 1): an = (d * 46 + 90 + (g.random() - .5) * 60) if i % 2 else (d * 130 + (g.random() - .5) * 60); lf(e, a, b, (6.4 + 2 * g.random()) * big, 2.7 * big, an, .10 * (g.random() - .3) - .04 * (d > 0), LEAF, LL, None, .2, .62, .7, 1, over=True)
        if g.random() < fl: F.append((a + (g.random() - .5) * 7, b + (g.random() - .5) * 5))
    for x, y in F:  # a small rose: a round of petals, a darker turn in the middle
        m = np.hypot((X - x) / (3.6 * big), (Y - y) / (3.3 * big)) < 1 + .12 * np.sin(np.arctan2(Y - y, X - x) * 5); e.paint(m, .66 - .09 * (X - x) - .08 * (Y - y), R, CUT, line=None); rim(e, m, RCL if R is ROSEC else '241420'); e.dots([(x - 1, y), (x, y + 1), (x + 1, y), (x, y - 1)], R[2]); e.dots([(x, y)], R[1]); e.dots([(x - 1.6, y - 1.8)], R[6])
def lostdoor(at=0):  # a door without a house. Somebody painted the night sky on it; a round window, a brass ring to knock with, roses that grew up it while nobody came
    e = Easel(112, 146); f = 138; x0, x1, t0 = 30, 92, 14; X, Y = e.grid(); c = (x0 + x1) / 2
    s_ = (X > x0 - 9) & (X < x1 + 9) & (Y > f - 8) & (Y < f); n = val(e.w, e.h, 4, 3); e.paint(s_, .62 - .20 * (X - x0) / 62 + .18 * (n - .5) + .12 * (Y < f - 5.6) - .2 * (Y > f - 2) - .2 * (((X + 4) % 27) < 1), GREY, CUT, line=None); rim(e, s_, GL)
    F = (X > x0 - 6) & (X < x1 + 6) & (Y > t0 - 6) & (Y < f - 7); e.paint(F, .46 - .14 * (X - c) / 36 + .16 * (X < x0 - 4) + .14 * (Y < t0 - 4) - .1 * (X > x1 + 3), PLUM, CUT, line=None); rim(e, F, PLL); z = (X > x0 - 9) & (X < x1 + 9) & (Y > t0 - 11) & (Y < t0 - 4); e.paint(z, .62 - .16 * (X - c) / 36 - .18 * (Y > t0 - 6.6), PLUM, CUT, line=None); rim(e, z, PLL)
    D = (X > x0) & (X < x1) & (Y > t0) & (Y < f - 8); q = (X - x0) / 12.4; k = np.floor(q).astype(int); gr = val(e.w, e.h, 1, 7)[np.clip((Y / 7 + k * 9).astype(int), 0, e.h - 1), np.clip((X * 1.2).astype(int), 0, e.w - 1)]; sky = (Y - t0) / (f - 8 - t0); e.paint(D, .30 - .12 * (X - c) / 31 + .24 * sky + .10 * (gr - .5) + .05 * (k % 2) - .16 * ((q - k) < .09), PLUM, CUT, line=None); rim(e, D, PLL); e.c[D & (X < x0 + 1.2)] = rgb(PLL)
    for y in (t0 + 14, f - 28): strap(e, x0, y - 2.6, x0 + 34, y + 2.6, BRASS, BRL); m = np.hypot((X - x0 - 36) / 4.6, (Y - y) / 4.4) < 1; e.paint(m, .58 - .06 * (X - x0 - 36), BRASS, CUT, line=None); rim(e, m, BRL)
    w = np.hypot(X - c, Y - t0 - 36) < 13.6; e.paint(w, .60 - .03 * (X - c) - .02 * (Y - t0 - 36), BRASS, CUT, line=None); rim(e, w, BRL); g_ = np.hypot(X - c, Y - t0 - 36) < 10.2; e.paint(g_, .72 - .045 * np.hypot(X - c + 3, Y - t0 - 33), AMBER, CUT, line=None); rim(e, g_, BRL); mo = (np.hypot(X - c, Y - t0 - 36) < 7.4) & (np.hypot(X - c - 4.2, Y - t0 - 34) > 6.6); e.paint(mo, .92, AMBER, CUT, line=None); e.c[grow1(mo) & ~mo & g_] = rgb(AMBER[2])
    g = np.random.default_rng(4)
    for i in range(24):
        x, y = x0 + 4 + g.random() * 54, t0 + 5 + g.random() * (f - t0 - 20)
        if np.hypot(x - c, y - t0 - 36) < 17: continue
        if i % 4 == 0: e.dots([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], AMBER[3]); e.dots([(x, y)], AMBER[5])
        else: e.dots([(x, y)], ('f0e0ff', 'c8b0f0', 'fce488')[i % 3])
    R_ = np.hypot((X - c) / 6.6, (Y - t0 - 64) / 7); z = (R_ < 1) & (R_ > .62); e.paint(z, .66 - .06 * (X - c), BRASS, CUT, line=None); rim(e, z, BRL); z = np.hypot(X - c, Y - t0 - 57.6) < 3.4; e.paint(z, .6 - .1 * (X - c), BRASS, CUT, line=None); rim(e, z, BRL); orb(e, x1 - 8, t0 + 72, 4, BRASS, BRL, .04, 4, hi=1, back=1); e.dots([(x1 - 8, t0 + 81), (x1 - 8, t0 + 82), (x1 - 8, t0 + 83)], PLL)
    rosevine(e, [(x0 - 10, f - 2), (x0 - 6, f - 34), (x0 - 12, f - 66), (x0 - 4, f - 98), (x0 - 8, t0 - 2), (x0 + 12, t0 - 9), (x0 + 42, t0 - 7)], 19, 3); tufts(e, ((x0 - 14, f + 1, 6), (x1 + 8, f + 1, 6))); return e
