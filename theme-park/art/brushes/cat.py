# The cat: marmalade, soot and smoke. Supple back, soft head turned to us, stripes that bend round the body, white socks and bib
from flesh import *
W, H = 70, 52
ORANGE = dict(co=['5a1f1c', '8e3518', 'c25a1c', 'e6822a', 'f8a63e', 'ffc765', 'ffe39a'], wh=['8a6478', 'bb96a0', 'e2c8be', 'f8e8d4', 'fff8ea', 'ffffff'], line='341020', st=-2, eye=('6fb04a', 'bfe67a'), bib=1)
SOOT = dict(co=['0d0916', '181226', '261f38', '352c4b', '483e61', '615679', '877da0'], wh=['2c2439', '3f354e', '57496a', '766a88', '9a90a6', 'c0b6c8'], line='070410', st=-1, eye=('e0a020', 'ffe06a'), bib=0)
SMOKE = dict(co=['352f4c', '504a6c', '726d90', '9692ae', 'b6b3c8', 'd2d0dd', 'ecebf0'], wh=['756a88', 'a59ab0', 'd0c6d2', 'ece6ea', 'faf7f6', 'ffffff'], line='1c172e', st=-2, eye=('3f9c9c', '9ce8d4'), bib=1)
cu = [.15, .28, .41, .55, .71, .89]; PINK = ['a04a58', 'd87c86', 'f4a8a0']
def leg(e, x, top, foot, st, far, back, k, lift_=0):
    CO, WH, CL = k['co'], k['wh'], k['line']; kx = x + st * 2.2 + (-1.5 if back else .4); fx = x + st * 5.4; fy = foot - lift_
    f = grow(2.5, limb((x, top, 0), (kx, (top + fy) / 2 + 1, 0), 5.4 if back else 4.2, 2.9), limb((kx, (top + fy) / 2 + 1, 0), (fx, fy - 2.6, 0), 2.9, 2.5), ball((fx + 1.2, fy - 2, 0), (3.9, 2.7, 3))); m, N = model(W, H, f, 4, 8); m[int(fy):] = False; Y, X = np.mgrid[0:H, 0:W] + .5; old, oa = e.c.copy(), e.a.copy(); L = lit(N) - (.24 if far else .02) - .1 * np.clip((top + 5 - Y) / 6, 0, 1) * far; e.paint(m, L, CO, cu, line=CL); r = ring(m)
    so = m & ~r & (Y > fy - 6.5 + .6 * np.sin(X * 2)) if k['bib'] else m & ~r & (Y > 99); W_ = np.array([rgb(c) for c in WH]); e.c[so] = W_[np.digitize(L + .08, [.2, .34, .48, .64, .84])][so]; e.dots([(int(fx + 1.5), int(fy - 2)), (int(fx + 3.5), int(fy - 2))], WH[0] if k['bib'] else CL)
    if not far: up = m & oa & (Y < top + 4); e.c[up] = old[up]; e.c[r & up & (X > x + 1) & (Y > top - 1)] = rgb(CO[1])
    return m
def draw(fr=0, k=ORANGE):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; CO, WH, CL = k['co'], k['wh'], k['line']; st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hd = 1 if st else 0; gr = 48; hr = np.roll(hair((H, W), (1, .3), 5, 4), b, 0); tl = 1 if st else 0
    leg(e, 20, 33, gr, -st, 1, 1, k, 1 if st > 0 else 0); leg(e, 46, 33, gr, st, 1, 0, k, 1 if st < 0 else 0)
    # tail: up, a soft hook at the top, rings round it
    P = [(13, 29 + b), (-7, 30 + b), (18, 13 + b), (4.5 + tl, 6.5 + b)]; Q = curve(P, 40); D = np.stack([np.hypot(X - x, Y - y) for x, y in Q], -1); i = D.argmin(-1); t = i / 39; wd = np.interp(t, [0, .5, .9, 1], [3.1, 3.1, 3.3, 2.7]); m = D.min(-1) < wd; q = np.array(Q); nx_ = (X - q[i, 0]) / wd; L = .5 - .26 * nx_ + .03 * hr; e.paint(m, L, CO, cu, line=CO[0]); tm = thin(m, 1)
    for a in (.3, .5, .7): band = tm & (np.abs(t - a) < .045); lift(e, [(x, y) for y, x in zip(*np.nonzero(band))], CO, k['st'], tm)
    tip = tm & (t > .86); e.c[tip] = np.array([rgb(c) for c in (WH if k['bib'] else CO[:6])])[np.digitize(L + .05, [.2, .34, .48, .64, .84])][tip]
    # body
    f = grow(7, ball((19, 30 + b, 0), (10, 9.6, 9)), ball((32, 30.5 + b, 0), (14, 8.2, 9)), ball((45, 29 + b, 1), (9, 9.4, 8.6)), ball((17, 34 + b, 6), (6.6, 8, 5)), ball((46, 34 + b, 5), (5.4, 7, 5)))
    m, N = model(W, H, f, 12, 17); L = lit(N, .22, .14) - .04 - .14 * np.clip((Y - 29 - b) / 12, 0, 1) + .03 * hr; e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    for x0, y0, ln, sl in ((15, 21, 9, -2.2), (20.5, 20.5, 12, -2.6), (26.5, 21.5, 10, -2), (32.5, 22, 11, -1.4), (38, 21.5, 8, -.6)):  # stripes: thick on the back, running out on the side
        Q = curve([(x0, y0 + b), (x0 + sl * .1 + 1.4, y0 + ln * .5 + b), (x0 + sl, y0 + ln + b)], 26); lift(e, Q + [(x + 1, y) for x, y in Q[:17]], CO, k['st'], body)
    for P in (((12, 31), (15, 34), (20, 34)), ((13, 36), (16, 38), (20, 37.5))): lift(e, curve([(x, y + b) for x, y in P], 20), CO, k['st'], body)
    if k['bib']: bl = body & (Y > 37.6 + b + .6 * hr) & (X > 22) & (X < 43); e.c[bl] = np.array([rgb(c) for c in WH])[np.digitize(L + .16, [.2, .34, .48, .64, .84])][bl]
    leg(e, 15, 36, gr, st, 0, 1, k, 1 if st < 0 else 0); leg(e, 42, 35, gr, -st, 0, 0, k, 1 if st > 0 else 0)
    outline(e, [CO[0], CO[1], WH[0]], CL); head(e, 54, 20 + b + hd, k, fr == 1, hr); return e
def ear(e, x, y, dx, k, far):  # a soft triangle, pink inside, a tuft of hair
    CO, CL = k['co'], k['line']; Y, X = np.mgrid[0:H, 0:W] + .5; t = np.clip((y - Y) / 9.5, -1, 1.2); cx = x + dx * t; w = 5 * (1 - t) ** .82 if 0 else 5 * np.clip(1 - t, 0, 1) ** .8; m = (t > -.6) & (t < .98) & (np.abs(X - cx) < w); e.paint(m, .62 - (X - cx) * .05 - far * .2, CO, cu, line=CL)
    i = (t > -.3) & (t < .66) & (np.abs(X - cx - .5) < w * .5); e.c[i] = rgb(PINK[1]); e.c[i & (X < cx)] = rgb(PINK[0]); e.c[i & (t < .2) & (X > cx)] = rgb(PINK[2])
def head(e, x, y, k, blink, hr):
    CO, WH, CL = k['co'], k['wh'], k['line']; Y, X = np.mgrid[0:H, 0:W] + .5; W_ = np.array([rgb(c) for c in WH]); wc = [.2, .34, .48, .64, .84]
    sh = ((X - x + 1) / 11) ** 2 + ((Y - y - 4) / 10) ** 2 < 1; shade(e, sh & e.a, CO, 2); shade(e, sh & e.a, WH, 1)
    ear(e, x - 6.5, y - 5.5, -1.6, k, 0); ear(e, x + 5.5, y - 5.5, 1.8, k, 1)
    f = grow(4, ball((x, y, 0), (11, 9, 9)), ball((x - 4, y + 3.4, 2), (7, 5.6, 6)), ball((x + 5, y + 3.4, 2), (6.4, 5.4, 6))); m, N = model(W, H, f, 6, 13); L = lit(N, .2, .1) - .03 + .025 * hr; e.paint(m, L, CO, cu, line=CL); r = thin(m, 1)
    if k['bib']: mz = r & ((((X - x - 1.6) / 5.4) ** 2 + ((Y - y - 5) / 3.9) ** 2 < 1) | ((np.abs(X - x - 1.6) < 1.1) & (Y > y - 1.5) & (Y < y + 3))); e.c[mz] = W_[np.digitize(L + .12, wc)][mz]
    else: mz = r & (((X - x - 1.6) / 5) ** 2 + ((Y - y - 5) / 3.4) ** 2 < 1); lift(e, [(a, c) for c, a in zip(*np.nonzero(mz))], CO, 1, r)
    # forehead: three strokes, and two on each cheek
    for P in (((x + 1.6, y - 8), (x + 1.6, y - 4.5)), ((x - 2.4, y - 8), (x - 1.6, y - 5)), ((x + 5.4, y - 7.5), (x + 4.8, y - 5))): lift(e, curve(P, 9), CO, k['st'], r)
    for P in (((x - 10.5, y + .5), (x - 7.5, y + 1.5)), ((x - 9.5, y + 4), (x - 7, y + 4)), ((x + 10, y + .5), (x + 8.8, y + 1.5)), ((x + 10, y + 3.6), (x + 8.4, y + 4))): lift(e, curve(P, 9), CO, k['st'], r)
    X0, Y0 = int(x + 1), int(y + 3); ink = CL
    e.dots([(X0 - 1, Y0), (X0, Y0), (X0 + 1, Y0), (X0, Y0 + 1)], PINK[1]); e.dots([(X0 - 1, Y0)], PINK[2]); e.dots([(X0 + 1, Y0)], PINK[0]); e.dots([(X0, Y0 + 2), (X0 - 1, Y0 + 3), (X0 - 2, Y0 + 3), (X0 - 3, Y0 + 2), (X0 + 1, Y0 + 3), (X0 + 2, Y0 + 3), (X0 + 3, Y0 + 2)], ink if k['bib'] else CO[0])
    for ex, s in ((int(x - 5), 1), (int(x + 5), 0)):
        ey = int(y - 1); w = 4 if s else 3
        if blink: e.dots([(ex, ey + 1)] + [(ex + i, ey + 2) for i in range(1, w - 1)] + [(ex + w - 1, ey + 1)], ink)
        else: e.dots([(ex + i, ey + j) for i in range(w) for j in range(-1, 4) if (i, j) not in ((0, -1), (w - 1, -1), (0, 3), (w - 1, 3))], '120a18'); e.dots([(ex + i, ey + 2) for i in range(1, w - 1)], k['eye'][0]); e.dots([(ex + w - 2, ey + 1)], k['eye'][1] if not k['bib'] else k['eye'][0]); e.dots([(ex + 1, ey), (ex + 1, ey + 1)] if s else [(ex + 1, ey)], 'fffdf2')
    wk = 'fff8ea' if k['bib'] else 'cfc6d4'  # whiskers, short, only outside the face
    for P in (((x + 11.5, y + 5), (x + 14.5, y + 4.5)), ((x + 11, y + 7), (x + 14, y + 8))): e.dots([(int(a), int(c)) for a, c in curve(P, 8)], wk)
def sit(fr=0, k=ORANGE):  # sitting, seen from the front, the tail laid round the feet. fr 1: blink, 2 to 5: the tail tip taps
    e = Easel(46, 52); w, h = 46, 52; Y, X = np.mgrid[0:h, 0:w] + .5; CO, WH, CL = k['co'], k['wh'], k['line']; W_ = np.array([rgb(c) for c in WH]); wc = [.2, .34, .48, .64, .84]; hr = hair((h, w), (.2, 1), 5, 4); tp = {2: 1, 3: 2, 4: 1}.get(fr, 0); g = 49
    f = grow(6, ball((22, 29, 0), (8.6, 9, 8)), ball((21.5, 39, 0), (12, 10, 10)), ball((12.5, 42.5, 3), (5.4, 6.4, 6)), ball((31, 42.5, 3), (5.4, 6.4, 6))); m, N = model(w, h, f, 6, 15); m &= Y < g; L = lit(N, .2, .1) - .05 - .1 * np.clip((Y - 36) / 12, 0, 1) + .03 * hr; e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    for P in (((10.5, 33), (14, 34)), ((9.5, 37.5), (14, 38)), ((33.5, 33), (30.5, 34)), ((34.8, 37.5), (31, 38)), ((8.8, 42), (12, 42.5)), ((35, 42), (32, 42.5))): Q = curve(P, 9); lift(e, Q + [(x, y + 1) for x, y in Q], CO, k['st'], body)
    lift(e, curve([(15.5, 38), (17.5, 43), (15, 48)], 20) + curve([(28.5, 38), (26.5, 43), (29, 48)], 20), CO, -2, body)  # knees
    if k['bib']: bb = body & ((np.abs(X - 22) < np.interp(Y, [22, 27, 34, 40], [6, 6.4, 3.6, 0]) + .4 * hr)); e.c[bb] = W_[np.digitize(L + .12 - .1 * (X > 24), wc)][bb]
    for x in (18, 26):  # front legs and paws
        f = grow(2, limb((x, 36, 4), (x, g - 4, 4), 3.4, 3), ball((x, g - 2.6, 5), (4.1, 3, 3))); m, N = model(w, h, f, 0, 9); m &= (Y < g) & (Y > 36); L2 = lit(N) - .04 * (x > 22); old = e.c.copy(); e.paint(m, L2, CO, cu, line=CO[1]); up = m & (Y < 40); e.c[up] = old[up]
        if k['bib']: s_ = thin(m, 1) & (Y > g - 7); e.c[s_] = W_[np.digitize(L2 + .08, wc)][s_]
        e.dots([(x - 2, g - 2), (x, g - 2), (x - 2, g - 3), (x, g - 3)], WH[0] if k['bib'] else CO[0])
    # the tail, round from the right over the toes
    Q = curve([(34, 44), (42, 46), (38, 50.5), (27, 48.5 - tp * .7)], 40); D = np.stack([np.hypot(X - x, Y - y) for x, y in Q], -1); i = D.argmin(-1); t = i / 39; m = (D.min(-1) < np.interp(t, [0, .8, 1], [2.8, 2.9, 2.3])) & (Y < 51); q = np.array(Q); L3 = .56 - .13 * (Y - q[i, 1]) + .03 * hr; was, had = e.c.copy(), e.a.copy(); e.paint(m, L3, CO, cu, line=CL); cap = m & had & (t < .12); e.c[cap] = was[cap]; tm = thin(m, 1)
    for a in (.3, .5, .68): lift(e, [(x, y) for y, x in zip(*np.nonzero(tm & (np.abs(t - a) < .05)))], CO, k['st'], tm)
    tip = tm & (t > .84); e.c[tip] = W_[np.digitize(L3 + .05, wc)][tip] if k['bib'] else e.c[tip]
    outline(e, [CO[0], CO[1], WH[0]], CL); H_, W0 = H, W; globals().update(H=h, W=w); head(e, 20.5, 19, k, fr == 1, hr); globals().update(H=H_, W=W0)
    if k['bib']: e.dots([(int(20.5 - 11), 24), (int(20.5 - 12), 24), (int(20.5 - 13), 23), (int(20.5 - 11), 26), (int(20.5 - 12), 27)], 'fff8ea')
    return e
def nap(fr=0, k=ORANGE):  # asleep, rolled up like a bun, the tail over the nose. fr breathes
    w, h = 50, 32; e = Easel(w, h); Y, X = np.mgrid[0:h, 0:w] + .5; CO, WH, CL = k['co'], k['wh'], k['line']; W_ = np.array([rgb(c) for c in WH]); wc = [.2, .34, .48, .64, .84]; hr = hair((h, w), (1, .2), 5, 4); up = {2: .5, 3: 1, 4: .5}.get(fr, 0)
    f = grow(6, ball((20, 18 - up * .6, 0), (16.5, 10.5 + up * .5, 11)), ball((11, 20, 2), (8, 8, 8)), ball((29, 20, 1), (10, 8, 8))); m, N = model(w, h, f, 10, 17); m &= Y < 29; L = lit(N, .2, .12) - .04 - .12 * np.clip((Y - 18) / 10, 0, 1) + .03 * hr; e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    for x0, y0, ln, sl in ((8, 12, 8, -3), (13.5, 9, 10, -3), (19.5, 8, 10, -2), (25.5, 9, 8, -.6)): Q = curve([(x0, y0), (x0 + sl * .2 + 1, y0 + ln * .5), (x0 + sl, y0 + ln)], 22); lift(e, Q + [(x + 1, y) for x, y in Q[:14]], CO, k['st'], body)
    lift(e, curve([(8, 22), (14, 17), (22, 21), (23, 27)], 40), CO, -2, body)  # the thigh
    # head laid down, seen from the side of sleep
    sh = ((X - 34) / 12) ** 2 + ((Y - 21) / 9) ** 2 < 1; shade(e, sh & body, CO, 2); cx, cy = 36, 19.5; H_, W0 = H, W; globals().update(H=h, W=w); ear(e, cx - 5.5, cy - 4.5, -1.4, k, 0); ear(e, cx + 5, cy - 4, 2.2, k, 1); globals().update(H=H_, W=W0)
    f = grow(4, ball((cx, cy, 0), (10, 7.8, 8)), ball((cx + 1, cy + 3, 2), (8.4, 5.2, 6))); m, N = model(w, h, f, 6, 12); m &= Y < 29; L = lit(N, .2, .1) - .03 + .025 * hr; e.paint(m, L, CO, cu, line=CL); r = thin(m, 1)
    if k['bib']: mz = r & (((X - cx - 1) / 5) ** 2 + ((Y - cy - 4.4) / 3.2) ** 2 < 1) | r & (np.abs(X - cx - 1) < 1.1) & (Y > cy - 1) & (Y < cy + 3); e.c[mz] = W_[np.digitize(L + .12, wc)][mz]
    for P in (((cx + 1, cy - 7), (cx + 1, cy - 4)), ((cx - 2.6, cy - 7), (cx - 2, cy - 4.5)), ((cx + 4.6, cy - 6.5), (cx + 4, cy - 4.5)), ((cx - 9.6, cy + 1), (cx - 7, cy + 2)), ((cx + 9, cy + 1), (cx + 7.6, cy + 2))): lift(e, curve(P, 9), CO, k['st'], r)
    for ex in (int(cx - 6), int(cx + 4)): e.dots([(ex, int(cy)), (ex + 1, int(cy) + 1), (ex + 2, int(cy) + 1), (ex + 3, int(cy))], CL)
    nx, ny = int(cx + 1), int(cy + 3); e.dots([(nx - 1, ny), (nx, ny)], PINK[1]); e.dots([(nx - 1, ny + 1), (nx - 2, ny + 2), (nx, ny + 2)], CL if k['bib'] else CO[0])
    # tail laid along the front, its tip under the chin
    Q = curve([(6, 23), (6, 29.5), (18, 29), (29, 27.5)], 40); D = np.stack([np.hypot(X - x, Y - y) for x, y in Q], -1); i = D.argmin(-1); t = i / 39; m = (D.min(-1) < np.interp(t, [0, .8, 1], [2.6, 3, 2.3])) & (Y < 31); q = np.array(Q); L3 = .56 - .13 * (Y - q[i, 1]) + .03 * hr; was, had = e.c.copy(), e.a.copy(); e.paint(m, L3, CO, cu, line=CL); cap = m & had & (t < .12); e.c[cap] = was[cap]; tm = thin(m, 1)
    for a in (.3, .5, .68): lift(e, [(x, y) for y, x in zip(*np.nonzero(tm & (np.abs(t - a) < .05)))], CO, k['st'], tm)
    tip = tm & (t > .84); e.c[tip] = W_[np.digitize(L3 + .05, wc)][tip] if k['bib'] else e.c[tip]
    outline(e, [CO[0], CO[1], WH[0]], CL); return e
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(2, SMOKE).image()] if len(sys.argv) > 2 else [draw(f, c).image() for c in (ORANGE, SOOT, SMOKE) for f in range(6)], sys.argv[1], 11 if len(sys.argv) > 2 else 3, cols=2 if len(sys.argv) > 2 else 6)
