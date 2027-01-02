# The rabbit. One round haunch, a small front, long ears with pink inside, a cotton tail. It hops: stretched in the air, then gathered again
from flesh import *
W, H = 54, 50
CO = ['5b4a5e', '8c7884', 'baa6a6', 'dfcfc4', 'f5e9da', 'fffaee', 'ffffff']; CL = '36263f'; PINK = ['b0606c', 'e08e92', 'f8bcb0']
TAN = ['5e3a34', '8c5a44', 'b8835e', 'd8ab80', 'ecc9a0', 'f8e0bf', 'fff0d6']
cu = [.15, .28, .41, .55, .71, .89]
def ear(e, x, y, a, ln, far, hr):  # from the root: a long spoon, pink in the middle, tan at the tip
    an = np.radians(a); Y, X = G(H, W); u, v = ((X - x) * np.cos(an) + (Y - y) * np.sin(an)) / ln, -(X - x) * np.sin(an) + (Y - y) * np.cos(an); w = 3.5 * np.sin(np.pi * np.clip(u * .86 + .12, 0, 1)) ** .6; m = (u > 0) & (u < 1) & (np.abs(v) < w); L = .7 - .05 * v * (1 if np.cos(an) < 0 else -1) - far * .24 + .03 * hr; e.paint(m, L, CO, cu, line=CL)
    if not far: i = (u > .12) & (u < .84) & (np.abs(v - .3) < w * .46); e.c[i] = rgb(PINK[1]); e.c[i & (v < -.2)] = rgb(PINK[0]); e.c[i & (u > .55) & (v > .2)] = rgb(PINK[2])
    t = thin(m, 1) & (u > .8); e.c[t] = rgb(TAN[3 - far])
@size(.82)
def draw(fr=0):
    e = Easel(W, H); Y, X = G(H, W); air = fr in (2, 4); low = fr in (3, 5); gr = 46; b = -2 if air else 1 if low else 0; hr = np.roll(hair((H, W), (1, .5), 5, 4), b, 0); s = 3 if air else 0
    def paw(x0, y0, x1, y1, r0, r1, d):  f = grow(2, limb((x0, y0, 0), (x1, y1, 0), r0, r1)); m, N = model(W, H, f, 0, 7); m &= Y < gr; was, had = e.c.copy(), thin(e.a, 2); e.paint(m, lit(N) - d, CO, cu, line=CO[0]); top = ring(m) & had & (Y < y0 + 4); e.c[top] = was[top]; soft = ring(m) & had & ~top; e.c[soft] = rgb(CO[2]); return m
    # the far legs
    if air: paw(20, 37, 8, 43, 3, 2.2, .25); paw(36, 34, 45, 38.5, 2.8, 2, .25)
    else: paw(36, 38 + b, 41, 44, 2.6, 2.2, .25)
    # tail
    f = ball((8.5 - s * .4, 33 + b, 0), (4.6, 4.4, 4)); m, N = model(W, H, f, 0, 6); m2, lv = tufts(e, m, lit(N) + .12, CO, size=4, seed=3, line=CO[1], off=b)
    # body: haunch, back, breast
    f = grow(5, ball((19 - s * .3, (34.2 if not air else 33) + b, 0), (11, 11.2 - s * .6, 10), -8), ball((28 + s * .5, 33.4 + b, 0), (9.4, 8.4, 8.6)), ball((35 + s, 32.5 + b, 1), (6.4, 8, 7)), limb((35 + s, 29 + b, 0), (38 + s, 22 + b, 0), 5.6, 5))
    m, N = model(W, H, f, 10, 16); m &= Y < gr; L = lit(N, .2, .12) - .05 - .14 * np.clip((Y - 33 - b) / 11, 0, 1) + .03 * hr; e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    sp = body & (Y < 29.5 + b + 1.3 * hr - ((X - 22) / 10) ** 2 * 1.4) & (X < 37 + s); e.c[sp] = np.array([rgb(c) for c in TAN])[np.digitize(L - .02, cu)][sp]  # a tan saddle, its edge in hair
    # the haunch: a soft line in front, the long foot under it
    lift(e, curve([(20, 26 + b), (29, 28 + b), (29, 37 + b), (25, 42 + b * .5)], 50)[8:], CO, -2, body & ~sp); lift(e, curve([(20, 26 + b), (29, 28 + b), (29, 37 + b), (25, 42 + b * .5)], 50)[:16], TAN, -1, body)
    if air: paw(16, 36, 5.5, 44.5, 5, 2.5, .02); paw(34, 35, 45, 41.5, 4, 2.3, .02)
    else:
        f = grow(3, limb((17, 43.6, 0), (26, 43.4, 0), 2.4, 2.9), ball((27, 43.4, 0), (3.6, 3, 3))); mm, N = model(W, H, f, 0, 6); mm &= Y < gr; was, had = e.c.copy(), thin(e.a, 2); e.paint(mm, lit(N) + .04, CO, cu, line=CO[0]); top = ring(mm) & had & (X < 25); e.c[top] = was[top]; e.dots([(27, 44), (27, 43), (29, 44)], CO[1]); e.dots([(x, 41) for x in range(19, 26)], CO[2])
        paw(33.5, 36 + b, 36, 43.6, 3.6, 2.6, .02); up = (np.hypot(X - 33.5, Y - 35.5 - b) < 3.6) & body; lift(e, [(x, y) for y, x in zip(*np.nonzero(up & (e.c == np.array(rgb(CO[0]))).all(-1)))], CO, 3, up, 1); e.dots([(36, 44), (38, 44)], CO[1])
    for x, y in ((35.5, 30), (37.5, 33), (35, 35)): lift(e, [(x + s, y + b), (x + 1 + s, y + 1 + b), (x + 2 + s, y + b)], CO, -1, body)
    outline(e, [CO[0], CO[1], TAN[0], TAN[1]], CL)
    # head: a soft egg, the cheek round, ears back in the air
    x, y = 41 + s, 19.5 + b; back = 26 if air else 0
    shade(e, (((X - x + 2) / 8) ** 2 + ((Y - y - 4) / 8) ** 2 < 1) & e.a, CO, 1)
    ear(e, x - 1, y - 5, -84 - back, 13.4, 1, hr)
    f = grow(3, ball((x, y, 0), (8, 7.2, 7), 14), ball((x + 4, y + 2.4, 1), (5, 4.4, 5)), ball((x - 2, y + 3, 2), (5.6, 4.8, 5))); m, N = model(W, H, f, 6, 11); L = lit(N, .2, .1) - .02 + .026 * hr; e.paint(m, L, CO, cu, line=CL); r = thin(m, 1)
    p = r & (((X - x + 1) / 6.4) ** 2 + ((Y - y + 4.6) / 3.8) ** 2 + .1 * hr < 1); e.c[p] = np.array([rgb(c) for c in TAN])[np.digitize(L - .02, cu)][p]
    ear(e, x - 4, y - 4.5, -104 - back, 14.6, 0, hr)
    e.at = int(x + 7), int(y + 1); e.dots([(int(x + 7), int(y + 1)), (int(x + 8), int(y + 1)), (int(x + 7), int(y + 2))], PINK[1]); e.dots([(int(x + 7), int(y + 3)), (int(x + 6), int(y + 4)), (int(x + 5), int(y + 4))], CO[1]); e.at = int(x + 1), int(y + 3); e.dots([(int(x + 1), int(y + 3)), (int(x + 2), int(y + 3)), (int(x + 1), int(y + 4)), (int(x + 2), int(y + 4))], 'fcd6c8')
    ex, ey = int(x + 2), int(y - 2); e.at = ex, ey
    if fr == 1: e.dots([(ex - 1, ey + 1), (ex, ey + 2), (ex + 1, ey + 2), (ex + 2, ey + 1)], CL)
    else: e.dots([(ex + i, ey + j) for i in range(-1, 3) for j in range(-1, 3) if (i, j) not in ((-1, -1), (2, -1), (-1, 2), (2, 2))], '1c0c1c'); e.dots([(ex, ey)], 'fffbf2'); e.dots([(ex + 1, ey + 1)], '9a3c48')
    e.at = None
    for P in (((x + 8.5, y + 3), (x + 11, y + 2.5)), ((x + 8, y + 4.5), (x + 10.5, y + 5.5))): e.dots([(int(a), int(c)) for a, c in curve(P, 6)], 'fff6ea')
    return e
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(2).image()] if len(sys.argv) > 2 else [draw(k).image() for k in range(6)], sys.argv[1], 13 if len(sys.argv) > 2 else 4, cols=2 if len(sys.argv) > 2 else 6)
