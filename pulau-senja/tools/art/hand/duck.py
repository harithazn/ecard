# The duck. A little boat: low in front, high behind, a curl on the tail. Green head with a shine, white ring, chestnut breast, a blue window in the wing
from flesh import *
W, H = 58, 48
CO = ['5a4c70', '8c7e98', 'bab0b8', 'dcd2cc', 'f2ead8', 'fffaea', 'ffffff']; CL = '33243f'
BR = ['3c1620', '5e2424', '86382a', 'ac5230', 'cc7240', 'e69a60', 'f6c48c']
GR = ['0c2230', '0f3c3c', '14604a', '1e8a50', '44b258', '8cd872', 'd4f6a4']; GL = '0a1824'
WI = ['4a3a4a', '6c565c', '8f7670', 'b0988a', 'ccb8a4', 'e2d4c0', 'f4ecdc']
BI = ['7a4410', 'b06c14', 'd8941e', 'f2b936', 'fde27a']; LEG = ['6e280e', 'a8461a', 'd86a22', 'f48e36', 'ffbc68']
cu = [.14, .27, .40, .54, .70, .88]
def foot(e, x, top, gr, st, far):
    c = LEG if not far else ['54200c', '7e3614', 'aa521c', 'c46e2a', 'd88c44']; fx = x + st * 3.6; up = 2 if (st < 0 and not far) else 0
    for a, b in curve([(x, top), (x - 1 + st, (top + gr) / 2), (fx, gr - 2 - up)], 20): e.at = int(a), int(b); e.dots([(int(a) - 1, int(b)), (int(a) + 2, int(b))], c[0]); e.dots([(int(a), int(b))], c[3]); e.dots([(int(a) + 1, int(b))], c[2])
    f, y = int(fx), int(gr) - 1 - up; e.at = f, y  # a webbed foot: a fan, its front edge in three points
    if up: e.dots([(f - 3, y + 1), (f - 2, y + 1), (f - 1, y), (f, y), (f - 2, y), (f - 3, y)], c[2]); e.dots([(f - 4, y + 1), (f - 4, y), (f - 3, y + 2), (f - 2, y + 2), (f - 1, y + 1), (f, y + 1), (f + 1, y)], c[0]); e.at = None; return
    e.dots([(f + i, y - 1) for i in range(-1, 4)], c[3]); e.dots([(f + i, y) for i in range(-2, 7)], c[2]); e.dots([(f, y - 1), (f + 1, y - 1)], c[4]); e.dots([(f + 2, y), (f + 4, y)], c[1]); e.dots([(f - 3, y), (f + 7, y), (f + 4, y - 1), (f + 5, y - 1), (f - 2, y - 1)] + [(f + i, y + 1) for i in range(-2, 7) if i not in (3, 5)], c[0]); e.at = None
@size(.82)
def draw(fr=0):
    e = Easel(W, H); Y, X = G(H, W); st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hx = {2: 1, 4: 1, 3: 0, 5: 0}.get(fr, 0); gr = 44; tl = -1 if st else 0
    foot(e, 32, 36, gr, -st, 1)
    # tail: three short white feathers and the dark curl
    plume(e, [(15, 28 + b), (9, 25 + b), (4.5, 17.5 + b + tl)], (4, 4, 2.8, 1), CO, CO[0], .12)
    nx, ny = 41 + hx, 13 + b
    f = grow(5, ball((19.5, 30 + b, 0), (12, 7.8, 8.6), 12), limb((14, 29 + b, 0), (4.5, 22.5 + b + tl, 0), 5.2, 1.3), ball((29, 31.5 + b, 0), (13, 8.8, 10)), ball((37, 29.5 + b, 2), (8, 8.4, 8)), limb((37, 26 + b, 1), (nx - 1, ny + 2, 0), 5.6, 3.9))
    m, N = model(W, H, f, 10, 16); L = lit(N, .2, .12) - .03 - .12 * np.clip((Y - 30 - b) / 10, 0, 1); e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    for P in (((15, 30), (9, 28), (4, 24)), ((17, 33), (11, 32), (7, 28.5))): lift(e, curve([(x, y + b) for x, y in P], 24), CO, -2, body)
    # the chestnut breast, its edge in little steps, then the white ring
    br = m & (X > 33.5 + ((Y - 30 - b) / 6.5) ** 2 * 1.4 + np.where((Y * Z[0]).astype(int) % 3 == 0, 1, 0)) & (Y > 20.5 + b - (X - 38) * .12); e.c[br] = np.array([rgb(c) for c in BR])[np.digitize(L - .02, cu)][br]; e.c[br & ring(m)] = rgb(BR[0])
    for x, y in ((38, 25), (41, 28), (37.5, 29), (41, 32), (38, 33.5), (43.5, 30)): y += b; lift(e, [(x - 1, y), (x, y + 1), (x + 1, y + 1), (x + 2, y)], BR, -1, body); lift(e, [(x, y), (x + 1, y)], BR, 1, body)
    for x, y in ((23, 38), (28, 38.5), (18, 36.5), (32, 37)): y += b; lift(e, [(x - 1, y), (x, y + 1), (x + 1, y + 1), (x + 2, y)], CO, -1, body)
    # wing: two long feathers, the blue window with its white edges, the soft shoulder
    sh = ((X - 23) / 12.5) ** 2 + ((Y - 31.5 - b) / 6) ** 2 < 1; shade(e, sh & body & (Y > 28 + b) & ~br, CO, 1)
    for P, d in ((((27, 32.5), (17, 34), (8, 28.5)), .14), (((27, 30.5), (17, 31), (7, 24.5)), .02)): plume(e, [(x, y + b) for x, y in P], (3, 3, 2.4, .9), WI, WI[0], d)
    f = grow(3, ball((23.5, 28 + b, 2), (9.4, 5.4, 5), 10), ball((29.5, 28.8 + b, 2), (4.4, 5, 4))); m, N = model(W, H, f, 6, 9); L2 = lit(N, .18, .1) - .02; e.paint(m, L2, WI, cu); rm = ring(m); e.c[rm & (Y > 27 + b)] = rgb(WI[0]); e.c[rm & (X > 31) & (Y > 25 + b)] = rgb(WI[1]); wg = thin(m, 1)
    for x, y in ((20, 26.5), (24.5, 26.5), (29, 27), (22, 29), (26.5, 29.2)): y += b; lift(e, [(x - 2, y - 1), (x - 2, y), (x - 1, y + 1), (x, y + 1), (x + 1, y), (x + 1, y - 1)], WI, -1, wg); lift(e, [(x - 1, y - 1), (x, y - 1)], WI, 1, wg)
    for i, (x, y) in enumerate(((13, 29), (14, 29), (15, 30), (16, 30), (17, 31), (18, 31), (19, 31), (20, 32))): e.dots([(x, y + b), (x, y + 1 + b)], '2c50a8' if i > 2 else '3f74cc'); e.dots([(x, y - 1 + b)], 'fdf6e4'); e.dots([(x, y + 2 + b)], 'e9dccb')
    e.dots([(14, 29 + b), (15, 30 + b), (16, 30 + b)], '7cb4f0')
    # the curl, last of all
    for a, c in zip(curve([(12, 26 + b), (6, 22 + b), (6, 15 + b + tl), (11.5, 17 + b + tl)], 40), [0] * 40): e.dots([(int(a[0]), int(a[1])), (int(a[0]) + 1, int(a[1]))], '1c2a3c')
    for a in curve([(11, 26 + b), (7, 22 + b), (6.6, 16.5 + b + tl), (10, 17 + b + tl)], 40)[8:30]: e.dots([(int(a[0]), int(a[1]))], '3a5a72')
    foot(e, 25, 38, gr, st, 0); outline(e, [CO[0], WI[0], CO[1], BR[0]], CL)
    head(e, nx, ny, fr == 1); return e
def head(e, x, y, blink):
    Y, X = G(H, W)
    for i in range(-5, 5): j = int(y + 7.6 + (i < -2) * .6); e.dots([(int(x - 1 + i), j), (int(x - 1 + i), j + 1)] if e.has(x - 1 + i, j) else [], 'ffffff' if i < 2 else 'd8ccd4')  # the ring
    f = grow(3, ball((x, y, 0), (6.6, 6, 6)), ball((x + 1.6, y + 1.2, 0), (5.4, 4.8, 5)), limb((x - 1.4, y + 3, 0), (x - 2, y + 5.6, 0), 4.5, 4.3)); m, N = model(W, H, f, 4, 9); m &= Y < y + 7.6; L = lit(N, .16, .1) - .1; L = L + .16 * (np.hypot((X - x + 2.6) / 2.6, (Y - y + 2.8) / 1.7) < 1); e.paint(m, L, GR, cu, line=GL); r = thin(m, 1)
    vi = r & (L < .36) & (X > x + 1); e.c[vi & (((X + Y) * Z[0]).astype(int) % 3 == 0)] = rgb('2c3c78')  # the blue shine on the shady side
    # bill: broad and flat, a smile where the halves meet, a nostril
    bx, by = int(x + 6), int(y + 1); e.at = bx, by
    e.dots([(bx - 1, by - 2), (bx, by - 2), (bx + 1, by - 1), (bx + 2, by - 1), (bx + 3, by - 1), (bx + 4, by - 1), (bx + 5, by), (bx + 5, by + 1), (bx + 4, by + 2), (bx + 3, by + 3), (bx + 2, by + 3), (bx + 1, by + 3), (bx, by + 3), (bx - 1, by + 3)], BI[0])
    e.dots([(bx - 1, by - 1), (bx, by - 1), (bx + 1, by), (bx + 2, by)], BI[4]); e.dots([(bx - 1, by), (bx, by), (bx + 3, by), (bx + 4, by), (bx + 3, by + 1), (bx + 4, by + 1)], BI[3]); e.dots([(bx - 1, by + 1), (bx, by + 1), (bx + 1, by + 1), (bx + 2, by + 1)], BI[2]); e.dots([(bx - 1, by + 2), (bx, by + 2), (bx + 1, by + 2), (bx + 2, by + 2), (bx + 3, by + 2)], BI[1]); e.dots([(bx, by)], BI[0])
    ex, ey = int(x + 1), int(y - 2); e.at = ex, ey
    if blink: e.dots([(ex - 1, ey + 1), (ex, ey + 2), (ex + 1, ey + 2), (ex + 2, ey + 1)], 'd4f6a4')
    else: e.dots([(ex + i, ey + j) for i in range(-1, 3) for j in range(-1, 3) if (i, j) not in ((-1, -1), (2, -1), (-1, 2), (2, 2))], '0a0c18'); e.dots([(ex, ey)], 'fffbee'); e.dots([(ex + 1, ey + 1)], '8a5a34'); e.dots([(ex - 1, ey + 2), (ex + 2, ey + 2)], GR[4])
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(2).image()] if len(sys.argv) > 2 else [draw(k).image() for k in range(6)], sys.argv[1], 13 if len(sys.argv) > 2 else 4, cols=2 if len(sys.argv) > 2 else 6)
