# The quail. A walnut on two thin legs: brown back with cream streaks, scaled breast, a black and white face, the plume nodding over the brow
from flesh import *
W, H = 42, 38
CO = ['33161c', '54281f', '7a4026', 'a06036', 'c4864c', 'e0ac70', 'f6d6a2']; CL = '210d16'; CR = ['7c5c54', 'a98870', 'd4b88e', 'f0deb2', 'fff4d6']; GY = ['3c3a54', '5c5f7c', '8288a0', 'acb3c0', 'd4d8d8']; LEG = ['5a3a34', '8a6050', 'b48a6c', 'd8b48c']
cu = [.15, .28, .41, .55, .71, .89]; A = lambda R: np.array([rgb(c) for c in R]); c5 = [.28, .46, .64, .82]
def leg(e, x, top, gr, st, far):
    c = LEG if not far else ['3c2626', '5e403a', '846050', 'a48468']; fx = x + st * 3; up = 1 if st < 0 and not far else 0
    for a, b in curve([(x, top), (x - .8 + st, (top + gr) / 2), (fx, gr - 2 - up)], 14): e.at = int(a), int(b); e.dots([(int(a) - 1, int(b)), (int(a) + 1, int(b))], c[0]); e.dots([(int(a), int(b))], c[2])
    f, y = int(fx), int(gr) - 1 - up; e.at = f, y; e.dots([(f + i, y) for i in range(-1, 4)], c[2]); e.dots([(f, y - 1)], c[3]); e.dots([(f + i, y + 1) for i in range(-1, 4) if i != 2] + [(f - 2, y), (f + 4, y)], c[0]); e.at = None
@size(.8)
def draw(fr=0):
    e = Easel(W, H); Y, X = G(H, W); st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hx = 1 if st else 0; gr = 35
    leg(e, 23, 28, gr, -st, 1)
    for P, d in ((((11, 21), (6, 20), (2.5, 16.5)), .1), (((11, 23), (6, 23), (2, 20.5)), .02)): plume(e, [(x, y + b) for x, y in P], (2.4, 2.6, 2, .8), CO, CO[0], d)
    nx, ny = 29.5 + hx, 12 + b
    f = grow(5, ball((15.5, 21.5 + b, 0), (10, 7.8, 8), -10), ball((22.5, 22.5 + b, 1), (8.4, 8, 8)), limb((25, 18 + b, 0), (nx - 1, ny + 1, 0), 5.4, 4.4)); m, N = model(W, H, f, 10, 13); L = lit(N, .2, .12) - .14 - .12 * np.clip((Y - 22 - b) / 8, 0, 1); e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    br = body & (X > 21.5 + np.clip(23 + b - Y, -9, 9) * .5) & (Y > 16 + b); e.c[br] = A(CR)[np.digitize(L + .12, c5)][br]  # breast: pale, every feather with a dark edge
    for x, y in ((25, 19), (28, 20), (24, 22), (27, 23), (23, 25), (26, 26), (21.5, 28), (29, 23.5)): y += b; e.dots([(int(x) - 1, int(y)), (int(x), int(y) + 1), (int(x) + 1, int(y))], CO[2])
    f = grow(2, ball((14.5, 20.6 + b, 2), (8.4, 5, 5), 8)); m2, N2 = model(W, H, f, 6, 8); L2 = lit(N2, .18, .1) - .08; e.paint(m2, L2, CO, cu); rm = ring(m2) & (Y > 20 + b); e.c[rm] = rgb(CO[0]); wg = thin(m2, 1)
    for P in (((8, 17), (13, 18.5), (18, 18)), ((8, 20), (13, 21.5), (19, 21)), ((10, 23), (14, 24), (18, 23.5))): Q = [(x, y + b) for x, y in curve(P, 24)]; e.dots([(int(x), int(y)) for x, y in Q if wg[int(y * Z[0]), int(x * Z[0])]], CR[3]); lift(e, [(x, y + 1) for x, y in Q], CO, -2, wg)
    for x, y in ((11, 19), (15, 20), (12, 22), (16, 22.6)): e.dots([(x, int(y + b))], CO[1])
    leg(e, 18, 29, gr, st, 0); outline(e, [CO[0], CO[1]], CL)
    # head: grey cap, black throat with a white bow round it, the plume
    f = grow(2, ball((nx, ny, 0), (5.4, 5, 5)), ball((nx + 1, ny + 1.4, 0), (4.4, 3.8, 4))); m, N = model(W, H, f, 4, 8); L = lit(N, .18, .08) - .16; e.paint(m, L, CO, cu, line=CL); r = thin(m, 1); x, y = int(nx), int(ny); e.at = x, y
    th = r & (Y > ny + 2) & (X > nx - 1); e.c[th] = rgb('1c1424'); e.dots([(x - 2, y + 1), (x - 2, y + 2), (x - 2, y + 3), (x - 1, y + 4), (x, y + 4), (x + 1, y + 4)], 'fff6e0'); e.dots([(x - 2, y - 1), (x - 2, y - 2)], 'fff6e0')
    e.dots([(x + 5, y), (x + 6, y), (x + 5, y + 1)], '4a3c48'); e.dots([(x + 5, y)], '8c7c84'); e.dots([(x + 4, y + 2), (x + 6, y + 1), (x + 7, y), (x + 5, y - 1)], CL)
    if fr == 1: e.dots([(x, y - 1), (x + 1, y), (x + 2, y), (x + 3, y - 1)], CR[3])
    else: e.dots([(x + i, y + j) for i in range(0, 3) for j in range(-2, 1)], '140a14'); e.dots([(x, y - 2)], 'fffbee'); e.dots([(x + 2, y - 2), (x, y)], CO[2])
    nod = 1 if st else 0; e.at = None
    for a in curve([(nx + .5, ny - 4.6), (nx + 1, ny - 8), (nx + 4.6 + nod, ny - 8.8)], 20): e.dots([(int(a[0]), int(a[1]))], '1c1424')
    t = ((X - nx - 5 - nod) / 1.6) ** 2 + ((Y - ny + 7.4) / 1.9) ** 2 < 1; e.paint(t, .6 - (X - nx - 5) * .1, ['1c1424', '342a40', '54485c'], [.4, .66]); return e
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(2).image()] if len(sys.argv) > 2 else [draw(k).image() for k in range(6)], sys.argv[1], 16 if len(sys.argv) > 2 else 5, cols=2 if len(sys.argv) > 2 else 6)
