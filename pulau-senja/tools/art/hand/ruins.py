# What was left of the old farm, and a new building while it is only wood. Both come out of the drawing of the finished house: a ruin is that house cut off at a torn line, a frame stands exactly where its walls and its roof will be
from barns import *
import barns
def torn(e, f, P, step=10, seed=1):  # keep only what is lower than the line P (x, height): every board broke at its own height
    X, Y = e.grid(); g = rnd(seed, 77); n = int(e.w / step) + 2; o = g.random(n); q = X / step; k = np.floor(q).astype(int); mid = (k + .5) * step; h = np.interp(mid, [p[0] for p in P], [p[1] for p in P]); h = h + np.where(h > 1, (o[k] - .5) * 15 + np.where(o[(k * 7 + 3) % n] > .5, 1, -1) * (q - k - .5) * 9 + 2.4 * np.sin(X * 2.1), 0); keep_ = (Y > f - h) & (h > 1); e.a &= keep_; top = e.a & ~np.roll(e.a, 1, 0) & (h > 12); e.c[top] = rgb(GWL); t2 = np.roll(top, 1, 0) & e.a; e.c[t2] = rgb(LOGW[5]); t3 = np.roll(t2, 1, 0) & e.a; e.c[t3 & (((X + Y).astype(int) % 2) == 0)] = rgb(LOGW[4])
    s = e.a & ~(np.roll(e.a, 1, 1) & np.roll(e.a, -1, 1)) & (Y < f - 6); e.c[s] = rgb(GWL)
def fallen_roof(e, x, y, w, h, a, kind, R, line, rh, tw, seed):  # a piece of the roof that came down in one: its beams look out on both sides
    X, Y = e.grid(); ca, sa = np.cos(a), np.sin(a); U = (X - x) * ca + (Y - y) * sa; V = -(X - x) * sa + (Y - y) * ca; n = hsh(e, seed + 5, 3) - .5
    for k in np.arange(6, w - 2, 17): plank(e, x + k * ca + 6 * sa, y + k * sa - 6 * ca, x + k * ca - (h + 7) * sa, y + k * sa + (h + 7) * ca, 2.2, nails=0)
    m = (U > 2 * n * 3) & (U < w + n * 9) & (V > n * 5) & (V < h); s = STATE[0]; STATE[0] = 0; roof(e, m, V, U + 40, kind, R, line, rh, tw, seed, l=-.03, moss_=.16); STATE[0] = s; z = m & (hsh(e, seed + 8, 5) > .80); shade(e, m & (hsh(e, seed + 9, 7) > .62), R, 1)
def ruin_barn(at=1):  # the big one: a corner of the red wall, a door that still stands because nobody told it
    STATE[0] = 1
    try: e = barn()
    finally: STATE[0] = 0
    ax, f = 48, 344; torn(e, f, ((0, 0), (ax - 2, 0), (ax, 128), (ax + 26, 122), (ax + 52, 74), (ax + 70, 50), (ax + 84, 104), (ax + 124, 112), (ax + 130, 60), (ax + 168, 30), (ax + 186, 22), (ax + 192, 0), (400, 0)), 11, 3)
    plank(e, ax + 22, f - 116, ax + 96, f - 8, 4.4, LOGW, LGL, -.08); plank(e, ax + 118, f - 6, ax + 196, f - 76, 4.4, LOGW, LGL, -.04); plank(e, ax + 176, f - 88, ax + 182, f - 2, 4.6, LOGW, LGL); fallen_roof(e, ax + 126, f - 26, 62, 26, .10, 'scale', INDG, INL, 12, 12, 7)
    rooster(e, ax + 176, f + 6, -1); milkcan(e, ax + 6, f + 7); [lush(e, ax + x, f + 6, r, h, s) for x, r, h, s in ((28, 12, 8, 3), (64, 16, 10, 4), (100, 9, 6, 5), (150, 13, 7, 6), (-4, 9, 6, 7))]; creeper(e, [(ax + 2, f - 4), (ax + 5, f - 50), (ax + 1, f - 92), (ax + 12, f - 120)], 9, 33); bushlet(e, ax + 84, f + 5, 10, 6, 'yw', 5); return e
def ruin_coop(at=1):  # the fox won in the end, and then he moved out as well
    STATE[0] = 1
    try: e = coop()
    finally: STATE[0] = 0
    ax, f = 36, 276; X, Y = e.grid(); torn(e, f, ((0, 0), (ax - 8, 0), (ax - 6, 30), (ax, 62), (ax + 10, 76), (ax + 42, 84), (ax + 88, 98), (ax + 94, 44), (ax + 106, 28), (ax + 146, 26), (ax + 158, 0), (400, 0)), 9, 5)
    fallen_roof(e, ax + 92, f - 58, 66, 34, .42, 'scale', AQUA, AQL, 11, 13, 9); plank(e, ax + 90, f - 96, ax + 128, f - 2, 3.4, TEAL, TL, -.1); plank(e, ax + 20, f + 2, ax + 72, f + 6, 3.2)
    [lush(e, ax + x, f + 6, r, h, s) for x, r, h, s in ((6, 12, 8, 13), (58, 13, 8, 14), (104, 12, 7, 15), (146, 14, 9, 16))]; creeper(e, [(ax + 2, f - 20), (ax + 6, f - 46), (ax + 20, f - 70), (ax + 44, f - 78)], 8, 34); bushlet(e, ax + 80, f + 6, 9, 6, 'pw', 6); return e
def ruin_shed(at=1):  # the chimney is the last one to go, as always
    STATE[0] = 1
    try: e = shed()
    finally: STATE[0] = 0
    ax, f = 38, 262; X, Y = e.grid(); torn(e, f, ((0, 0), (ax - 4, 0), (ax - 2, 92), (ax + 16, 96), (ax + 40, 40), (ax + 52, 14), (ax + 96, 14), (ax + 106, 58), (ax + 150, 66), (ax + 160, 34), (ax + 166, 0), (400, 0)), 10, 8)
    STATE[0] = 1; chimney(e, ax + 118, ax + 146, f - 156, f - 6, 'brick', seed=8); STATE[0] = 0; z = arched(e, ax + 122, f - 38, ax + 142, f - 8, 9); e.paint(z, .12, HOLLOW, CUT, line=None); rim(e, z, BKN); z = box_(e, ax + 112, f - 46, ax + 152, f - 41); e.paint(z, .66 - .2 * (Y > f - 43), STN, CUT, line=None); rim(e, z, STL)
    cog(e, ax + 72, f - 14, 20, 12, COPR); cog(e, ax + 98, f - 4, 10, 8, BRASS, BRL); plank(e, ax + 8, f - 88, ax + 58, f - 4, 3.8, LOGW, LGL, -.06); [lush(e, ax + x, f + 6, r, h, s) for x, r, h, s in ((4, 12, 8, 23), (46, 10, 6, 24), (116, 13, 7, 25), (156, 12, 9, 26))]; creeper(e, [(ax + 148, f - 6), (ax + 145, f - 60), (ax + 148, f - 104), (ax + 138, f - 138)], 8, 35); bushlet(e, ax + 26, f + 6, 10, 6, 'oy', 7); return e
def ruin_silo(at=1):  # stones with flat hats on, so that no mouse climbs up. The mice are gone, the rice is gone, the hats stayed
    e = Easel(220, 200); ax, f = 34, 172; X, Y = e.grid(); c = ax + 48
    def stone_(x, y, h):
        z = (np.abs(X - x) < 6.4 + 3 * np.clip((Y - y + h) / h, 0, 1)) & (Y > y - h) & (Y < y); stonew(e, z, size=30, seed=int(x), l=.02, x0=x - 9, x1=x + 14); z = ((np.hypot((X - x) / 16, (Y - y + h) / 8.4) < 1) & (Y < y - h + 3)) | (np.hypot((X - x) / 16, (Y - y + h - 3) / 4) < 1); e.paint(z, .72 - .020 * (X - x) - .022 * (Y - y + h) + .12 * (hsh(e, 9, 3) - .5), STN, CUT, line=None); rim(e, z, STL); g = z & (hsh(e, 10, 4) - .05 * (Y - y + h) > .62); e.paint(g, .56 - .014 * (X - x), MOSSY, CUT, line=None)
    for x, y, h in ((c - 34, f - 34, 36), (c + 4, f - 40, 36), (c + 40, f - 32, 35)): stone_(x, y, h)
    for a, b, d, g_ in ((c - 42, f - 74, c + 46, f - 66),): plank(e, a, b, d, g_, 4.4, LOGW, LGL, -.04)
    o = np.hypot((X - c - 2) / 44, (Y - f + 22) / 13); z = (o < 1) & (o > .84); e.paint(z, .58 - .006 * (X - c) + .1 * (Y < f - 22), OAK, CUT, line=None); rim(e, z, OL)  # a ring of the old basket
    stone_(c - 46, f - 2, 38); stone_(c + 50, f + 1, 37); x = c + 2; z = np.hypot((X - x) / 17, (Y - f + 4) / 8) < 1; e.paint(z, .68 - .018 * (X - x) - .03 * (Y - f + 4), STN, CUT, line=None); rim(e, z, STL); z = np.hypot((X - x - 4) / 7, (Y - f + 6) / 3.4) < 1; e.paint(z, .36, STN, CUT, line=None)  # one hat fell
    m = (np.hypot((X - c + 20) / 20, (Y - f + 10) / 8) < 1) & (Y < f - 2); e.paint(m, .62 + .34 * (hsh(e, 5, 1) - .5) - .016 * (X - c + 20), STRAW_, CUT, line=None); rim(e, m, SWL)
    [lush(e, c + x, f + 4, r, h, s) for x, r, h, s in ((-58, 9, 6, 43), (-26, 11, 7, 44), (30, 11, 7, 45), (64, 9, 7, 46), (0, 8, 6, 47))]; bushlet(e, c - 8, f - 18, 9, 6, 'yw', 8); return e
def boards_(e, x, f, n=5, w=54):  # planks fresh from the saw, in a pile
    X, Y = e.grid()
    for i in range(n): y = f - 5 * i; d = (i * 7) % 5 - 2; z = box_(e, x + d, y - 5, x + w + d, y); e.paint(z, .74 - .12 * (X - x) / w - .24 * (Y > y - 2) + .08 * (hsh(e, i + 2, 2) - .5), NEWW, CUT, line=None); rim(e, z, NWL); z = box_(e, x + w + d - 5, y - 4, x + w + d, y); e.paint(z, .86 - .2 * (Y > y - 2), NEWW, CUT, line=None)
def frame(f, x0, x1, fy, door_, seed=1):  # only wood so far: where a wall will be stand posts, where a roof will be lie beams
    def g(at=1):
        STATE[0] = 4
        try: h = f()
        finally: STATE[0] = 0
        e = Easel(h.W, h.H); X, Y = e.grid(); wl = [m for m in h.__dict__.get('wall', []) if m.sum() > 850 and np.nonzero(m)[0].min() < fy - 40]
        z = box_(e, x0 - 3, fy - 26, x1 + 3, fy - 8); e.paint(z, .66 - .14 * (X - x0) / (x1 - x0) - .22 * (((X - x0) % 11) < 1) + .08 * (hsh(e, 3, 3) - .5), NEWW, CUT, line=None); rim(e, z, NWL); stonew(e, box_(e, x0 - 4, fy - 10, x1 + 4, fy), size=12, seed=seed, l=-.02)
        for m, V, U, l in h.__dict__.get('rec', []):  # roofs at the back first
            if m.sum() > 300: back = m & (((X + Y * .0) % 34) < 2.6) & (Y > np.nonzero(m)[0].min() + 10); e.paint(back, .30, NEWW, CUT, line=None)
        for m in wl:
            ys, xs = np.nonzero(m); a, b = xs.min(), xs.max(); low = min(ys.max(), fy - 14); n = max(2, round((b - a) / 34)); T = {x: np.nonzero(m[:, x])[0].min() for x in range(a, b + 1) if m[:, x].any()}; bt = {x: min(np.nonzero(m[:, x])[0].max(), fy - 12) for x in T}
            for y in np.arange(low - 44, ys.min() + 10, -44): r = np.nonzero(m[int(y)])[0]; plank(e, r.min() + 1, y, r.max() - 1, y, 2.2, NEWW, NWL, -.10, 0) if len(r) > 20 else None
            r0, r1 = [np.nonzero(m[int(y)])[0] for y in (ys.min() + 9, min(ys.max() - 9, fy - 14))]; mid = (a + b) // 2; house_ = len(r0) > 0 and len(r1) > 0 and np.ptp(r0) < .5 * np.ptp(r1)
            if not house_ and len(r0) and len(r1) and abs(r0.min() - r1.min()) > 3:  # a tower: its posts lean
                n = max(2, round((b - a) / 26)); L0, L1 = [[r.min() + 3 + (r.max() - r.min() - 6) * (.5 - .5 * np.cos(np.pi * i / n)) for i in range(n + 1)] for r in (r0, r1)]; [plank(e, u, ys.min() + 4, v, low, 2.7, NEWW, NWL, .05 - .03 * i, 0) for i, (u, v) in enumerate(zip(L0, L1))]; plank(e, r0.min(), ys.min() + 4, r0.max(), ys.min() + 4, 2.8, NEWW, NWL, .04, 0); continue
            P_ = [int(round(a + 3 + (b - a - 6) * i / n)) for i in range(n + 1)]; P_ = [p for p in P_ if p in T]
            for s_, (p, q) in ((1, P_[:2]), (-1, P_[-2:])): u, v = (p, q) if s_ > 0 else (q, p); plank(e, u, max(T[p], T[q], low - 88) + 8, v, low - 4, 2., NEWW, NWL, -.16, 0)
            for i, p in enumerate(P_): plank(e, p, T[p] + 2, p, bt[p], 3., NEWW, NWL, .05 - .03 * i, 0)
            top = np.zeros_like(m); [top.__setitem__((slice(max(0, t - 1), t + 5), x), True) for x, t in T.items()]; e.paint(top, .72 - .12 * (X - a) / (b - a) - .2 * np.roll(~top, -2, 0), NEWW, CUT, line=None); rim(e, top, NWL)
        for m, V, U, l in h.__dict__.get('rec', []):
            if m.sum() < 300: continue
            k = V[m].max(); q = (V % 15) < 2.6; t = (U + 400) % 17 - 8.5; a = m & (np.abs(t) < 2.1); b = m & q; ed = m & ~(np.roll(m, 3, 0) & np.roll(m, -3, 0) & np.roll(m, 3, 1) & np.roll(m, -3, 1)); l_ = l * .8; e.paint(b, .56 + l_ - .16 * ((V % 15) > 1.3), NEWW, CUT, line=None); rim(e, b, NWL) if 0 else None; e.c[m & ((V % 15) >= 2.6) & ((V % 15) < 3.7)] = rgb(NWL); e.a[m & ((V % 15) >= 2.6) & ((V % 15) < 3.7)] = True; z = m & (np.abs(t) >= 2.1) & (np.abs(t) < 3.2); e.c[z] = rgb(NWL); e.a[z] = True; e.paint(a, .74 + l_ - .09 * t, NEWW, CUT, line=None); e.paint(ed, .70 + l_, NEWW, CUT, line=None); rim(e, ed | (m & False), NWL)
        ladder_(e, x1 - 18, fy - 92, fy + 7, 8, -9); boards_(e, x0 + 4, fy + 8, 4, 48); return e
    return g
