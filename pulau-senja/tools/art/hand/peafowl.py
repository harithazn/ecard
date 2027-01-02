# The peacock. A blue neck like silk, the crown of little fans, and the train: long feathers over one another, each ending in an eye of gold, green and blue
from flesh import *
W, H = 118, 72
BL = ['0a1440', '122466', '1b3c98', '2460c8', '3a8ce8', '6cc0f8', 'b8ecfc']; CL = '070b26'
GR = ['082a2c', '0c4438', '146444', '228a4c', '4cb054', '94d664', 'd6f49a']; TE = ['06243a', '0a3e54', '11607060'[:6], '1a8a88', '40b8a4', '86dcc0', 'c8f6e0']
WN = ['4a3234', '6e4c40', '967054', 'bc966c', 'dcbe90', 'f2e0b8', 'fff6dc']; LEG = ['4a3236', '7a5650', 'aa8068', 'd4b088']
cu = [.15, .28, .41, .55, .71, .89]; A = lambda R: np.array([rgb(c) for c in R])
def leg(e, x, top, gr, st, far):
    c = LEG if not far else ['362430', '5a3e40', '806052', 'a68868']; fx = x + st * 5; up = 2 if st < 0 and not far else 0
    for a, b in curve([(x, top), (x - 1.5 + st * 2, (top + gr) / 2), (fx, gr - 2 - up)], 30): e.dots([(int(a) - 1, int(b)), (int(a) + 2, int(b))], c[0]); e.dots([(int(a), int(b))], c[3]); e.dots([(int(a) + 1, int(b))], c[2])
    f, y = int(fx), int(gr) - 1 - up; e.dots([(f + i, y) for i in range(-2, 7)], c[2]); e.dots([(f + i, y - 1) for i in range(0, 3)], c[3]); e.dots([(f + i, y + 1) for i in range(-2, 7) if i not in (3,)] + [(f - 3, y), (f + 7, y), (f + 3, y)], c[0])
def eyelet(e, x, y, s, far=0):  # the eye of a feather: gold rim, green, blue, the dark heart to the front
    Y, X = np.mgrid[0:H, 0:W] + .5; d = np.hypot((X - x) / 1.25, Y - y) / s; R = [('7a5a1c', 'e0a83c', 'fbe48a'), ('0f6a4c', '24a468', '7ce09a'), ('14307c', '2a64d0', '64b4f8')]
    for r, c in zip((1.0, .72, .46), R): m = d < r; k = np.digitize((-(X - x) * .5 - (Y - y) * .8) / s, [-.25, .4]); e.c[m] = A(c)[k][m]; e.a |= m
    e.dots([(int(x + .4 * s), int(y)), (int(x + .4 * s), int(y) + (1 if s > 3 else 0))], '0a1030')
def draw(fr=0):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hx = {2: 1, 4: 1, 3: -1, 5: -1}.get(fr, 0); gr = 67; sw = {2: 1, 4: -1}.get(fr, 0)
    leg(e, 83, 50, gr, -st, 1)
    # the train, far feathers first: each a long soft blade with side hairs, its eye near the end
    F = [((64, 33), (36, 22), (17, 24), 4, 4.0), ((62, 34), (30, 27), (6, 33), 4.2, 4.3), ((66, 36), (42, 27), (27, 30), 4.2, 3.8), ((60, 40), (30, 40), (9, 48), 4.4, 4.2), ((64, 38), (38, 33), (19, 39), 4.4, 4.2), ((62, 43), (40, 47), (24, 53), 4.2, 3.8), ((66, 40), (46, 38), (34, 42), 4.2, 3.9), ((68, 38), (52, 33), (42, 34), 4, 3.5), ((68, 43), (54, 46), (43, 49), 4, 3.5), ((70, 41), (60, 39), (52, 41), 3.8, 3.1)]
    for n, (p, q, r, w, s) in enumerate(F):
        P = [(p[0], p[1] + b), (q[0], q[1] + b * .6 + sw * .4), (r[0], r[1] + sw * (.8 if r[0] < 30 else .3))]; Q = np.array(curve(P, 50)); D = np.stack([np.hypot(X - x, Y - y) for x, y in Q], -1); i = D.argmin(-1); t = i / 49; wd = np.interp(t, [0, .4, .8, .93, 1], [2.6, w * .9, w * 1.18, w * 1.12, w * .7]); m = D.min(-1) < wd
        T = np.gradient(Q, axis=0); tx, ty = T[i, 0], T[i, 1]; l = np.hypot(tx, ty) + 1e-6; sd = ((X - Q[i, 0]) * -ty + (Y - Q[i, 1]) * tx) / l; up = np.sign(-ty * SUN[0] + tx * SUN[1]); v = sd / np.maximum(wd, .5) * up; barb = np.cos((t * 50 + np.abs(sd) * 1.3) * 1.55); L = .47 + .2 * v + .1 * barb - .1 * (n < 2) + .06 * (n > 6) - .1 * np.clip((Y - 44) / 12, 0, 1); e.paint(m, L, GR, cu, line=GR[0]); lift(e, [(x, y) for x, y in Q[4:-9]], GR, 2, thin(m, 1)); x, y = Q[-7]; eyelet(e, x, y, s)
    # body
    nx, ny = 101 + hx, 15 + b
    f = grow(8, ball((74, 42 + b, 0), (14, 10, 11), 10), ball((86, 43 + b, 1), (11.5, 11, 11)), limb((90, 38 + b, 1), (98 + hx * .6, 24 + b, 0), 8.6, 5), limb((98 + hx * .6, 24 + b, 0), (nx - 1, ny + 1, 0), 5, 4.2))
    m, N = model(W, H, f, 10, 18); L = lit(N, .2, .12) - .1 - .12 * np.clip((Y - 42 - b) / 12, 0, 1); e.paint(m, L, BL, cu, line=BL[0]); body = thin(m, 1)
    for j in range(9):  # scales on the breast and up the neck, smaller as they rise
        for i in range(8):
            x, y = 77 + i * 4 + (j % 2) * 2 + j * 1.2, 50 - j * 3.6 + b
            if 0 <= int(y) < H and int(x) < W and body[int(y), int(x)] and (X[0, int(x)] > 84 - (50 - y) * -.1): lift(e, [(x - 1, y), (x, y + 1), (x + 1, y)], BL, -1, body); lift(e, [(x, y)], BL, 1, body)
    # wing: brown and cream bars, a teal shoulder
    for P, d in ((((88, 47), (76, 51), (62, 47)), .14), (((88, 44), (74, 46.5), (59, 42)), .02)): plume(e, [(x, y + b) for x, y in P], (3.6, 4, 3.2, 1), WN, WN[0], d); lift(e, [(x, y + j) for x in range(62, 86, 4) for y in (int(44 + b), int(45 + b), int(47 + b), int(48 + b), int(49 + b)) for j in (0,)], WN, -2, body)
    f = grow(3, ball((79, 39.5 + b, 2), (11.5, 6.6, 6), 12), ball((86, 41 + b, 2), (5, 6, 5))); m2, N2 = model(W, H, f, 6, 10); L2 = lit(N2, .18, .1) - .02; e.paint(m2, L2, TE, cu); rm = ring(m2); e.c[rm & (Y > 39 + b)] = rgb(TE[0]); e.c[rm & (X > 87) & (Y > 36 + b)] = rgb(TE[0]); wg = thin(m2, 1)
    for x, y in ((72, 36), (77, 36.5), (82, 38), (74.5, 40), (79.5, 41), (84.5, 42), (87, 38.5), (77, 44), (82, 45)): y += b; lift(e, [(x - 2, y - 1), (x - 2, y), (x - 1, y + 1), (x, y + 1), (x + 1, y), (x + 1, y - 1)], TE, -1, wg); lift(e, [(x - 1, y - 1), (x, y - 1)], TE, 1, wg)
    leg(e, 77, 51, gr, st, 0); th = (((X - 78) / 5) ** 2 + ((Y - 52 - b) / 4) ** 2 < 1); e.paint(th, .5 - (X - 78) * .05 - (Y - 51 - b) * .06, WN, cu); rt = ring(th) & (Y > 52 + b); e.c[rt] = rgb(WN[0])
    outline(e, [BL[0], BL[1], GR[0], TE[0], WN[0]], CL)
    # crown: five thin stalks, each with its little fan
    for a in (-122, -104, -86, -68, -50): x1, y1 = nx - 1 + np.cos(np.radians(a)) * 11, ny - 2 + np.sin(np.radians(a)) * 11; e.path([(nx - 1, ny - 3), (x1, y1)], '14307c'); e.dots([(int(x1), int(y1) - 1), (int(x1) - 1, int(y1)), (int(x1) + 1, int(y1)), (int(x1), int(y1) + 1)], '1a8a88'); e.dots([(int(x1), int(y1))], 'b8f4e0')
    f = grow(2, ball((nx, ny, 0), (5.6, 5, 5)), ball((nx + 2, ny + 1, 0), (4.4, 3.8, 4))); m, N = model(W, H, f, 4, 8); L = lit(N, .18, .08) - .04; e.paint(m, L, BL, cu, line=CL); x, y = int(nx), int(ny); m3 = m & (Y > ny + 3.4) & (X < nx + 3); 
    e.dots([(x - 2, y - 2), (x - 1, y - 3), (x, y - 3), (x + 1, y - 3), (x + 2, y - 3), (x + 3, y - 2)], 'ffffff'); e.dots([(x - 2, y + 2), (x - 1, y + 3), (x, y + 3), (x + 1, y + 3), (x + 2, y + 3)], 'f0f4ff')
    e.dots([(x + 5, y - 1), (x + 6, y - 1), (x + 7, y), (x + 8, y), (x + 9, y + 1), (x + 8, y + 2), (x + 7, y + 2), (x + 6, y + 3), (x + 5, y + 3)], '4a3436'); e.dots([(x + 5, y), (x + 6, y)], 'f6e4c0'); e.dots([(x + 5, y + 1), (x + 6, y + 1), (x + 7, y + 1), (x + 8, y + 1)], 'c8a47c'); e.dots([(x + 5, y + 2), (x + 6, y + 2)], '8e6a54')
    if fr == 1: e.dots([(x - 1, y), (x, y + 1), (x + 1, y + 1), (x + 2, y)], 'ffffff')
    else: e.dots([(x + i, y + j) for i in range(-1, 3) for j in range(-1, 3) if (i, j) not in ((-1, -1), (2, -1), (-1, 2), (2, 2))], '060816'); e.dots([(x, y)], 'fffbee'); e.dots([(x + 1, y + 1)], '9a5a2a')
    return e
if __name__ == '__main__':
    import sys; show([draw(0).image()] if len(sys.argv) > 2 else [draw(k).image() for k in range(6)], sys.argv[1], 11 if len(sys.argv) > 2 else 2, cols=2 if len(sys.argv) > 2 else 6)
