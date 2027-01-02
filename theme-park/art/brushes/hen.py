# The hen. Full breast, a dip in the back, a tail of single feathers, the folded wing laid over the side, thin legs with toes. Two hens: the white one and the russet one
from flesh import *
W, H = 60, 52
WHITE = dict(cheek=('ffb0a0', 'f48a84'), co=['5e4a74', '8f7c9c', 'bfaebb', 'e2d4cf', 'f6ecda', 'fffaec', 'ffffff'], line='3a2a4c', tail=['54426c', '83709a', 'b3a2b8', 'd9cacb', 'f3e6d4', 'fffaec', 'ffffff'], neck=None)
RUSSET = dict(cheek=('ee6a48', 'd8482f'), co=['43141f', '6e2320', '97381f', 'bd5424', 'd97632', 'efa04e', 'ffcb80'], line='260a1a', tail=['14121e', '1f2433', '2b3c48', '3a5c5c', '55847a', '86b49c', 'c4e4c0'], neck=['5e2018', '93391a', 'c25c1e', 'e0842a', 'f4ac42', 'ffd070', 'ffeaa4'])
RED = ['6a0e28', '9c1a30', 'cc2c36', 'ec4c42', 'ff8468']; GOLD = ['7a3a14', 'b8621a', 'e2922a', 'f8c04c', 'ffe694']
cu = [.14, .27, .40, .54, .70, .88]
def leg(e, x, top, foot, st, far):
    c = GOLD if not far else ['5e2c18', '8c4818', 'b46c20', 'cc8c30', 'dca648']; kx = x - 1.5 + st * 1.4; fx = x + st * 3.4; P = curve([(x, top), (kx, (top + foot) / 2), (fx, foot - 2)], 24)
    for a, b in P: e.at = int(a), int(b); e.dots([(int(a), int(b)), (int(a) + 1, int(b))], c[2]); e.dots([(int(a), int(b))], c[3]); e.dots([(int(a) + 2, int(b)), (int(a) - 1, int(b))], '4a2012')
    f = int(fx); y = int(foot) - 1; e.at = f, y
    if st < 0 and not far: e.dots([(f - 2, y - 1), (f - 3, y), (f - 1, y), (f, y - 1), (f + 1, y)], c[2]); e.dots([(f - 1, y - 1)], c[3]); e.at = None; return
    e.dots([(f + i, y) for i in range(-2, 7)], c[2]); e.dots([(f + i, y - 1) for i in range(0, 4)], c[3]); e.dots([(f + 1, y - 1), (f + 2, y - 1)], c[4]); e.dots([(f + 6, y), (f - 2, y), (f + 3, y)], c[0]); e.dots([(f + i, y + 1) for i in (-1, 0, 1, 2, 4, 5)], '4a2012'); e.at = None
@size(.82)
def draw(fr=0, k=WHITE):
    e = Easel(W, H); Y, X = G(H, W); CO, CL, TA, NE = k['co'], k['line'], k['tail'], k['neck'] or k['co']
    st = {2: 1, 4: -1}.get(fr, 0); b = -1 if fr in (3, 5) else 0; hx = {2: 1, 4: 1, 3: -1, 5: -1}.get(fr, 0); gr = 47
    leg(e, 34, 37, gr - (1 if st > 0 else 0), -st, 1)
    # the tail: sickle feathers that swing back, the upright far ones first, each a little over the one before
    for P, R, d in ((((18, 24), (20, 14), (15, 5)), (2.4, 3.4, 3.2, 1.0), .2), (((17, 24), (16.5, 12), (9, 4.5)), (2.4, 3.6, 3.4, 1.1), .1), (((16, 25), (12, 14), (4, 9)), (2.4, 3.6, 3.4, 1.1), .02), (((15, 26), (9, 18), (2.6, 15.5)), (2.4, 3.4, 3.1, 1.0), .05), (((16, 27), (10, 23), (5, 22)), (2.6, 3.2, 2.7, 1.0), .14)):
        plume(e, [(x, y + b) for x, y in P], R, TA, TA[0], d)
    nx, ny = 41 + hx, 14 + b
    f = grow(5, ball((20.5, 29 + b, 0), (11, 8.6, 8.6), -24), ball((29, 32 + b, 0), (12.5, 9.8, 10.5)), ball((37, 29.5 + b, 2), (8.8, 9.6, 8.6), 10), limb((34.5, 25.5 + b, 1), (nx - 1.5, ny + 1.5, 0), 6.6, 4.3), ball((14.5, 24.5 + b, 0), (4.6, 4.2, 5), -40))
    m, N = model(W, H, f, 10, 16); L = lit(N, .2, .12) - .05 - .14 * np.clip((Y - 30 - b) / 12, 0, 1); e.paint(m, L, CO, cu, line=CO[0]); body = thin(m, 1)
    if k['neck']:  # a cape of golden feathers round the neck, its edge in points
        edge = 27 + b - np.abs(X - 37.5) * .3 + np.where((X * Z[0]).astype(int) % 3 == 1, 1.5, 0); ca = body & (Y < edge) & (X > 31 - (Y - 22 - b) * .2); e.c[ca] = np.array([rgb(c) for c in NE])[np.digitize(L, cu)][ca]; rim = ca & ~np.roll(ca, -1, 0); lift(e, [(x, y + 1) for y, x in zip(*np.nonzero(rim))], CO, -1, body, 1)
    # saddle feathers hang from the back over the root of the tail
    for P in (((21, 22.5), (17, 24), (13.5, 28)), ((24, 23), (20, 25), (17, 29))): lift(e, curve([(x, y + b) for x, y in P], 20), CO, -1, body)
    for x, y in ((40, 28), (43, 31), (37, 32), (41, 34), (36, 37), (40, 37.5), (32, 39), (27, 40), (22, 38)):  # breast feathers
        y += b; lift(e, [(x - 1, y), (x, y + 1), (x + 1, y + 1), (x + 2, y)], CO, -1, body); lift(e, [(x, y), (x + 1, y)], CO, 1, body)
    for P in (((38.5, 18), (36, 22), (34.5, 25)), ((41.5, 19), (40, 22), (39, 25))): lift(e, curve([(x + hx * .6, y + b) for x, y in P], 20), NE, -1, body)
    # the wing: long feathers below, the soft shoulder over them
    sh = ((X - 24) / 13) ** 2 + ((Y - 31.5 - b) / 7.6) ** 2 < 1; shade(e, sh & body & (Y > 27 + b), CO, 1)
    for P, d in ((((27, 34), (18, 37), (10.5, 33.5)), .2), (((27, 32.5), (17, 34.5), (8.5, 30)), .1), (((27, 30), (17, 31), (8.5, 26.5)), .03)): plume(e, [(x, y + b) for x, y in P], (3, 3, 2.6, .9), CO, CO[0], d)
    f = grow(3, ball((25, 28 + b, 2), (8.6, 6, 5), 14), ball((30.5, 29 + b, 2), (4.6, 5.6, 4))); m, N = model(W, H, f, 6, 9); L2 = lit(N, .18, .1); e.paint(m, L2, CO, cu); rm = ring(m); e.c[rm & (Y > 27.5 + b)] = rgb(CO[0]); e.c[rm & (X > 32.5) & (Y > 25.5 + b)] = rgb(CO[1]); wg = thin(m, 1)
    for x, y in ((20.5, 27.5), (25, 27), (29.5, 27.5), (22.5, 30.5), (27, 30.5), (31.5, 31)):
        y += b; lift(e, [(x - 2, y - 1), (x - 2, y), (x - 1, y + 1), (x, y + 1), (x + 1, y), (x + 1, y - 1)], CO, -1, wg); lift(e, [(x - 1, y + 1), (x, y + 1)], CO, -1, wg); lift(e, [(x - 1, y - 1), (x, y - 1)], CO, 1, wg)
    leg(e, 25, 39.5, gr, st, 0); th = (((X - 26) / 4.2) ** 2 + ((Y - 39.5 - b) / 3.2) ** 2 < 1); e.paint(th, .5 - (X - 26) * .05 - (Y - 39 - b) * .07, CO, cu); rt = ring(th) & (Y > 40 + b); e.c[rt] = rgb(CO[0])  # soft trousers
    outline(e, [CO[0], TA[0], CO[1]], CL)
    head(e, nx, ny, NE, CL, fr == 1, k); return e
def head(e, x, y, C, CL, blink, k):
    Y, X = G(H, W)
    f = grow(3, ball((x, y, 0), (5.9, 5.4, 5)), ball((x + 2, y + 1.5, 0), (4.6, 4, 4))); m, N = model(W, H, f, 4, 9); L = lit(N, .18, .08) + .04; top = m & (Y < y + 4.5); o = e.c.copy(); e.paint(m, L, C, cu, line=CL); back = m & (Y > y + 1.5) & (X < x + 2); e.c[back] = o[back]; back &= ~e.a; 
    # comb: three rounds, the middle one the tallest
    f = grow(.8, limb((x - 4, y - 4.2, 0), (x + 3, y - 4.6, 0), 1.7, 1.7), limb((x - 3.5, y - 5, 0), (x - 5.6, y - 7.4, 0), 2, 1.7), limb((x - .6, y - 5, 0), (x - 1.2, y - 9.2, 0), 2.2, 1.9), limb((x + 2.4, y - 5, 0), (x + 3.4, y - 7.6, 0), 2, 1.6)); m, N = model(W, H, f, 0, 5); e.paint(m, lit(N), RED, [.22, .42, .62, .82], line='4a0a22')
    e.at = None; e.dots([(int(x - 3) + i, int(y - 5)) for i in range(7) if e.has(int(x - 3) + i, y - 5)], RED[1]); e.at = int(x + 2), int(y + 3); e.dots([(int(x + 2), int(y + 3)), (int(x + 3), int(y + 3)), (int(x + 2), int(y + 4)), (int(x + 3), int(y + 4)), (int(x + 4), int(y + 4))], k['cheek'][1]); e.dots([(int(x + 2), int(y + 3))], k['cheek'][0])
    # beak: two halves, the upper one with a wet light
    bx, by = int(x + 6), int(y); e.at = bx, by
    e.dots([(bx - 1, by - 1), (bx, by - 1), (bx + 1, by - 1), (bx + 2, by), (bx + 3, by), (bx + 4, by + 1), (bx - 1, by + 3), (bx, by + 3), (bx + 1, by + 3), (bx + 2, by + 2), (bx + 3, by + 2)], '5e2810')
    e.dots([(bx - 1, by), (bx, by), (bx + 1, by)], GOLD[4]); e.dots([(bx - 1, by + 1), (bx, by + 1), (bx + 1, by + 1), (bx + 2, by + 1), (bx + 3, by + 1)], GOLD[2]); e.dots([(bx - 1, by + 2), (bx, by + 2), (bx + 1, by + 2)], GOLD[1])
    # wattle
    e.at = None
    f = grow(1, ball((x + 4.4, y + 6.5, 0), (2.2, 3.1, 2))); m, N = model(W, H, f, 0, 4); e.paint(m, lit(N), RED, [.22, .42, .62, .82], line='4a0a22')
    ex, ey = int(x), int(y - 1); e.at = ex, ey
    if blink: e.dots([(ex - 1, ey + 1), (ex, ey + 2), (ex + 1, ey + 2), (ex + 2, ey + 1)], '2a0a18')
    else: e.dots([(ex + i, ey + j) for i in range(-1, 3) for j in range(-1, 3) if (i, j) not in ((-1, -1), (2, -1), (-1, 2), (2, 2))], '1a0c1c'); e.dots([(ex, ey)], 'fffbee'); e.dots([(ex + 1, ey + 1)], 'b8622a')
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(0, RUSSET).image()] if len(sys.argv) > 2 else [draw(k, c).image() for c in (WHITE, RUSSET) for k in range(6)], sys.argv[1], 13 if len(sys.argv) > 2 else 4, cols=2 if len(sys.argv) > 2 else 6)
