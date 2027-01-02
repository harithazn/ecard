# The machines, one by one. v 0: it rests, 1 and 2: it works. No grass at their feet: most of them also stand indoors
import os, made; from made import *
import bits; from bits import OAK, OL, IRON, IL, BRASS, BRL, BRICK, BKL, CLAY, CLL, TEAL, TL, FIRE
from stone import GREY, GL, MOSS, ML, val
CREAM = ['54404c', '84706c', 'b4a08c', 'd8c8a8', 'f0e4c4', 'fcf6e0', 'ffffff']; CRL = '241824'
PINE = ['3c2018', '6c4024', '9c6834', 'c8944c', 'e8bc74', 'f8dca4', 'fff4d4']; PNL = '200f0c'
DARKW = ['1c1018', '34201f', '543428', '784c34', '9c6c48', 'c49468', 'e4c094']; DKL = '10080c'
COP = ['3c1414', '742c1c', 'b04c28', 'dc7840', 'f4a868', 'fcd4a0', 'fff4dc']; COL = '240a0a'
here = os.path.dirname(os.path.abspath(__file__))
def world(w, h): e = Easel(w, h); e.late = []; return e
def done(e): outline(e); [e.dots(p, c) for p, c in e.late]; return e
def put(e, m, c): e.c[m & e.a] = rgb(c); e.stuff(m & e.a, c)
def planks(e, x0, y0, x1, y1, n, R=OAK, line=OL, flat=0, l=0., seed=0, m=None, part=.9, g=2):  # boards of different width and light, their grain runs the long way
    X, Y = e.grid(); rng = np.random.default_rng(abs(seed + 3)); cut = np.cumsum(rng.uniform(.82, 1.18, n)); cut = np.concatenate([[0], cut / cut[-1]]); m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1) if m is None else m; a, b, s, z = (Y, X, y0, y1) if flat else (X, Y, x0, x1); k = (a - s) / (z - s); i = np.clip(np.digitize(k, cut) - 1, 0, n - 1); w = (k - cut[i]) * (z - s); wd = (cut[i + 1] - cut[i]) * (z - s)
    L = .55 + l + rng.uniform(-.07, .07, n)[i] + .11 * (w < 1.3) - .10 * (w > wd - 1.4) - .10 * ((X - x0) / max(x1 - x0, 1) - .5) - .07 * ((Y - y0) / max(y1 - y0, 1) - .5); lo, hi = (x0, x1) if flat else (y0, y1)
    for j in range(n):
        for q in range(g): p, ln = rng.uniform(.03, .7), rng.uniform(.16, .36); o = s + (cut[j] + (cut[j + 1] - cut[j]) * (.34 + .34 * q)) * (z - s); bend = .5 * np.sin(b * .35 + j * 2 + q); L = L - .14 * ((np.abs(a - o - bend) < .5) & (b > lo + p * (hi - lo)) & (b < lo + (p + ln) * (hi - lo)))
    lay(e, m, L, R, line, part=part)
    for j in range(1, n): e.c[m & (np.abs(a - s - cut[j] * (z - s)) < .5)] = rgb(R[0])
    return m
def rod(e, x0, y0, x1, y1, w, R, line, l=0., own=None): return tube(e, [(x0, y0), (x1, y1)], w, R, line, l, own, soft=max(12, int(np.hypot(x1 - x0, y1 - y0) * 2)), part=.9)
def block(e, x0, y0, x1, y1, R, line, l=0., r=3, own=0.): return body(e, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], R, line, l, r, own, raw=1, part=.9)
def hoop(e, x0, x1, y, h, R=IRON, line=IL, l=0., dip=1.6):  # a band round something round: it hangs a little in the middle
    X, Y = e.grid(); c, r = (x0 + x1) / 2, (x1 - x0) / 2; u = (X - c) / r; yy = y + dip * np.sqrt(np.clip(1 - u * u, 0, 1)); m = (np.abs(u) < 1) & (Y > yy) & (Y < yy + h); lay(e, m, .52 + l - .26 * u - .12 * (u > .75) - .12 * (u < -.82) + .26 * (np.abs(u + .5) < .12), R, line, part=.8); return m
def rocks(e, L, R=GREY, line=GL, moss=0):  # broken stones side by side: x, y of the middle, half width, half height, light
    for n, (x, y, a, b, l) in enumerate(L): s = (n * 37 % 7) / 7; body(e, [(x - a, y + b * .2), (x - a * .8, y - b * (.7 + .2 * s)), (x - a * .1, y - b), (x + a * .8, y - b * (.9 - .3 * s)), (x + a, y + b * .1), (x + a * .8, y + b), (x - a * .7, y + b)], R, line, l, 2.6, .10 * (val(e.w, e.h, 2.2, n + 5) - .5), raw=1, part=.9)
def arch(e, x, y0, y1, w, k=1.): X, Y = e.grid(); return (Y < y1) & (np.abs(X - x) < w) & ((Y > y0 + w * k) | (((X - x) / w) ** 2 + ((Y - y0 - w * k) / (w * k)) ** 2 < 1))
def heat(e, m, x, y, r, v, k=0.):  # what burns behind an opening
    X, Y = e.grid(); q = np.hypot((X - x) / r, (Y - y) / r / 1.15); f = 1.05 - .62 * q + k + .13 * np.sin(X * 1.3 + v * 2.4) * np.sin(Y * .9 - v * 2.1); e.paint(m, f, FIRE, [.14, .28, .44, .60, .78, .95])

def crock(v=0):  # grandmother's, glazed blue; the stone on the lid decides when it is ready
    e = world(48, 60); c, f = 21, 54; X, Y = e.grid(); up = (0, 1, 2)[v]
    for s in (-1, 1): d = np.hypot(X - c - s * 14, (Y - f + 24) / 1.25); lay(e, (d < 4.4) & (d > 2), .6 - .16 * s, CREAM, CRL, part=.9)
    m = body(e, [(c - 10, f - 35), (c + 10, f - 35), (c + 14.6, f - 28), (c + 15.4, f - 15), (c + 11.6, f - 2), (c + 8, f), (c - 8, f), (c - 11.6, f - 2), (c - 15.4, f - 15), (c - 14.6, f - 28)], CREAM, CRL, -.02, 10, .05 * np.sin(Y * 1.1 + .4 * np.sin(X * .4)), part=.9)
    B = ['14245c', '20448c', '2c70b4', '4ca0d4', '88ccec', 'c4ecfc', 'f8ffff']; drip = f - 22 + 3 * np.sin(X * .72 + .8) * np.sin(X * .31 + 2) + 2.6 * (np.abs(X - c + 7.6) < 1.6) + 4 * (np.abs(X - c - 5) < 1.6); g = m & (Y < drip); d = depth(m); u = (X - c) / 15; e.paint(g, .5 - .26 * u - .014 * (Y - f + 30) + .12 * ((drip - Y) < 1.6) - .14 * (d < 2) + .06 * np.sin(Y * .9 + X * .25), B); e.c[m & ~g & np.roll(g, 1, 0)] = rgb(CREAM[1])
    line_(e, [(c - 10, f - 29), (c - 12, f - 25), (c - 12, f - 20)], 'f8ffff'); line_(e, [(c - 8, f - 31), (c - 7, f - 32)], 'f8ffff'); line_(e, [(c - 6, f - 1), (c + 6, f - 1)], CREAM[1])
    lay(e, np.hypot((X - c) / 11, (Y - f + 35) / 3.2) < 1, .74 - .02 * (X - c), CREAM, CRL, part=.9); lay(e, np.hypot((X - c) / 9, (Y - f + 35) / 2.2) < 1, .1, ['4c0c24', '8c1c34', 'c83c4c'], '24040c', part=.7)
    y = f - 36 - up; lid = np.hypot((X - c) / 10.4, (Y - y) / 2.9) < 1; lay(e, np.roll(lid, 3, 0) | np.roll(lid, 2, 0), .34 - .02 * (X - c), PINE, PNL, part=.9); planks(e, c - 11, y - 3, c + 11, y + 3, 4, PINE, PNL, 0, .10, 5, lid, g=1); rocks(e, [(c - 1, y - 5, 5.8, 4.4, .0)]); e.dots([(c - 4, y - 7), (c - 3, y - 8), (c - 2, y - 8)], GREY[6])
    if v: [spark(e, (c + a, y + 3 + b, 'fcd4dc'), (c + a + 1, y + 3 + b, 'f48ca4')) for a, b in (((-8, 1), (3, 1), (7, 0)), ((-5, 1), (6, 0), (0, 1)))[v - 1]]
    lay(e, (X > c - 9) & (X < c + 3) & (Y > f - 16) & (Y < f - 7), .8 - .02 * (X - c), ['c8b48c', 'ecdcb4', 'fff8e0'], CRL, part=.7); sticker(e, c - 7, f - 15, ['..gg...', '.rrgrr.', 'rrrrrrr', 'rrorrro', '.rrrrr.', '..rrr..'], {'r': 'd43c44', 'g': '3c9440', 'o': 'fca48c'}, 'ecdcb4', 0)
    j, h = c + 16, f + 2; body(e, [(j - 5, h - 11), (j + 5, h - 11), (j + 5.4, h - 2), (j + 4, h), (j - 4, h), (j - 5.4, h - 2)], ['5c0c20', '8c1428', 'c82438', 'ec4c50', 'fc8c80', 'ffd0c4', 'ffffff'], '2c0410', .0, 4, part=.9); [e.dots([(j + a, h + b)], 'fcb434') for a, b in ((-1, -4), (1, -7), (3, -3))]; line_(e, [(j - 3, h - 8), (j - 3, h - 4)], 'ffffff'); m2 = body(e, [(j - 6, h - 10), (j - 4.6, h - 15), (j + 4.6, h - 15), (j + 6, h - 10), (j + 3, h - 11), (j, h - 10), (j - 3, h - 11)], ['a8c4dc', 'd8ecf4', 'ffffff'], '1c3c5c', .0, 3, part=.9); put(e, m2 & ((X.astype(int) + Y.astype(int)) % 3 == 0), '4c8cc4'); line_(e, [(j - 4, h - 11), (j + 4, h - 11)], 'd43c44'); return done(e)
def press(v=0):  # everybody takes hold of the handle and walks
    e = world(50, 86); c, f = 23, 79; X, Y = e.grid(); dn = (0, 5, 6)[v]; J = ['3c0c4c', '6c1c7c', 'a83cac', 'dc74d4', 'fcc0f4']
    [planks(e, c + s * 13 - 2.4, f - 8, c + s * 13 + 2.4, f, 1, DARKW, DKL, 0, -.02, 2) for s in (-1, 1)]
    for s in (-1, 1): planks(e, c + s * 15.6 - 2.5, f - 61, c + s * 15.6 + 2.5, f - 11, 1, OAK, OL, 0, .0 - .05 * s, 4 + s)
    rod(e, c, f - 73, c, f - 38 + dn, 2.3, IRON, IL, .02); k = (np.abs(X - c) < 2.3) & (Y > f - 69) & (Y < f - 40 + dn); put(e, k & (((Y + X * .6 + v * 1.3) % 3) < 1.1), IRON[1]); put(e, k & (((Y + X * .6 + v * 1.3) % 3) > 2.2) & (X < c), IRON[6])  # the screw and its thread
    w = (13, 8, 12)[v]; rod(e, c - w, f - 74 + (v == 2), c + w, f - 74 - (v == 2), 1.3, IRON, IL, .05); [orb_(e, c + s * w, f - 74 - s * (v == 2), 2.4, BRASS, BRL, .05, part=.9) for s in (-1, 1)]; block(e, c - 3, f - 77, c + 3, f - 71, IRON, IL, .0, 2)
    planks(e, c - 20, f - 67, c + 20, f - 58, 2, OAK, OL, 1, .04, 9); [(e.dots([(c + s * 15, f - 63)], IRON[6]), e.dots([(c + s * 15 + 1, f - 62), (c + s * 15, f - 62), (c + s * 15 + 1, f - 63)], IRON[1])) for s in (-1, 1)]; block(e, c - 4.6, f - 68, c + 4.6, f - 57, IRON, IL, -.04, 2.4); e.dots([(c - 3, f - 66), (c - 3, f - 60), (c + 2, f - 66), (c + 2, f - 60)], IRON[6])
    planks(e, c - 20, f - 14, c + 20, f - 7, 1, OAK, OL, 1, .0, 12)
    lay(e, np.hypot((X - c) / 12.6, (Y - f + 14) / 3.6) < 1, .5 - .02 * (X - c), PINE, PNL, part=.9); lay(e, np.hypot((X - c) / 10.8, (Y - f + 14.4) / 2.5) < 1, .5, J, '1c0424', part=.7); GR = ['6c1c7c', '8c2c9c', 'b454c0', 'd484dc', 'ecb0f0', 'fce0ff', 'ffffff']
    if not v: [orb_(e, c + a, f - 35 + b, 2.9, R, L_, .0, part=.9) for a, b, R, L_ in ((-6.4, 0, GR, '1c0424'), (6, .4, GR, '1c0424'), (-.4, -1.6, ['b04c08', 'd4700c', 'f49424', 'fcb850', 'fcd888', 'fff0c0', 'ffffff'], '341004'))]
    for i, x in enumerate(np.linspace(c - 9.9, c + 9.9, 7)): u = (x - c) / 11.6; planks(e, x - 1.5, f - 33 + 1.4 * (1 - u * u), x + 1.5, f - 15 + 1.8 * (1 - u * u), 1, PINE, PNL, 0, .03 - .18 * u, i, g=1)
    hoop(e, c - 12, c + 12, f - 30, 3); hoop(e, c - 12, c + 12, f - 20, 3)
    if v: [e.dots([(c + a, f - 26 + b + v) for b in range(0, n)], J[2]) for a, n in ((-5, 3), (2, 4), (8, 2))]
    yy = f - 38 + dn; lay(e, np.hypot((X - c) / 9.8, (Y - yy - 1.4) / 2.6) < 1, .34, OAK, OL, part=.9); planks(e, c - 10, yy - 3, c + 10, yy + 3, 3, OAK, OL, 0, .12, 3, np.hypot((X - c) / 9.8, (Y - yy) / 2.5) < 1, g=1); block(e, c - 3.2, yy - 4, c + 3.2, yy, IRON, IL, .0, 2)
    if v: hoop(e, c - 12, c + 12, f - 30, 3)
    body(e, [(c + 8, f - 14), (c + 17, f - 12), (c + 17, f - 8), (c + 8, f - 9)], PINE, PNL, .05, 2, raw=1, part=.9); line_(e, [(c + 9, f - 12), (c + 16, f - 10)], J[2])
    b = c + 18; body(e, [(b - 1.6, f - 7), (b + 1.6, f - 7), (b + 2, f - 4), (b + 5, f - 1), (b + 5, f + 4), (b + 4, f + 5), (b - 4, f + 5), (b - 5, f + 4), (b - 5, f - 1), (b - 2, f - 4)], ['3c8c94', '74c4c4', 'b4ecdc', 'e4fff4', 'ffffff'], '0c3038', -.14, 3, raw=1, part=.9); lay(e, (np.abs(X - b) < 4) & (Y > f + 1 - v) & (Y < f + 4.4), .6 - .1 * (X - b), J, '1c0424', part=.4); e.dots([(b - 3, f), (b - 3, f + 1)], 'ffffff')
    if v: [spark(e, (b, f - 9 + k, J[3])) for k in ((0, 1, 4), (2, 3, 6))[v - 1]]
    return done(e)
def furnace(v=0):  # clay over stones from the creek, and it has cracked and been mended more than once
    e = world(50, 90); c, f = 24, 84; X, Y = e.grid()
    m = body(e, [(c - 6, f - 70), (c + 6, f - 70), (c + 6.4, f - 54), (c + 8.6, f - 45), (c + 15, f - 35), (c + 18, f - 20), (c + 17.4, f - 4), (c - 17.4, f - 4), (c - 18, f - 20), (c - 15, f - 35), (c - 8.6, f - 45), (c - 6.4, f - 54)], CLAY, CLL, -.05, 11, .13 * (val(e.w, e.h, 3.4, 4) - .5) + .05 * np.sin(Y * .8 + .6 * np.sin(X * .3)), part=.9)
    for P in ([(c + 7, f - 43), (c + 9, f - 39), (c + 8, f - 36)], [(c - 13, f - 33), (c - 11, f - 30)], [(c + 1, f - 61), (c + 3, f - 57), (c + 1, f - 53)]): line_(e, P, CLAY[1]); line_(e, [(x + 1, y + 1) for x, y in P], CLAY[5])
    body(e, [(c - 9, f - 43), (c - 3, f - 45), (c - 1, f - 39), (c - 7, f - 37)], ['b07c58', 'd4a47c', 'ecc8a0', 'fce4c4'], CLL, -.12, 3, part=.5); [e.dots([(c + a, f + b)], CLAY[1]) for a, b in ((-8, -42), (-3, -44), (-2, -39), (-7, -38))]  # mended with a paler clay
    [hoop(e, c - 7.2, c + 7.2, f - y, 3, IRON, IL, .0, 1.4) for y in (66, 54)]; lay(e, np.hypot((X - c) / 7.6, (Y - f + 71) / 2.6) < 1, .62 - .03 * (X - c), CLAY, CLL, part=.9); lay(e, np.hypot((X - c) / 5.4, (Y - f + 71) / 1.5) < 1, .2, ['1c0c10', '4c1410'], '1c0c10', part=.5)
    R_ = ['2c2432', '504858', '7c7480', 'a8a0a0', 'd0c8bc', 'f0e8d4', 'fffcf0']
    for i, a in enumerate(np.linspace(180, 360, 7)): t = np.radians(a); x, y = c + np.cos(t) * 11, f - 17 + np.sin(t) * 11; body(e, [(x + np.cos(t + d) * r, y + np.sin(t + d) * r) for d, r in ((-2.5, 3.6), (-.8, 4.2), (.8, 4.2), (2.5, 3.6))], R_, GL, .05 - .12 * max(np.cos(t), 0) - .05 * (i % 2), 2, raw=1, part=.9)
    [rocks(e, [(c + s * 11, f - y, 3.2, 3, .0 - .06 * s)], R_) for s in (-1, 1) for y in (12, 7)]
    o = arch(e, c, f - 26, f - 3, 7.8, .9); lay(e, o, .1, ['180c14'], '180c14', part=.8)
    if v:
        heat(e, o & ~ring(o), c, f - 5, 12, v)
        for x, h, w in (((-3.4, 13, 3), (3, 17, 3.2)), ((-2.6, 17, 3.2), (3.8, 12, 2.8)))[v - 1]: t = np.clip((f - 4 - Y) / h, 0, 1); k = o & (Y < f - 4) & (np.abs(X - c - x - np.sin(t * 5 + v) * 1.2 * t) < w * (1 - t) ** .7); e.paint(k, .98 - .3 * t, FIRE[3:], [.5, .74, .9])
    else: [orb_(e, c + x, f - 6 - y, 2.4, ['140c14', '241c28', '3c3444', '5c5464', '847c8c', 'b4acb8', 'd8d0d8'], '0c080c', .0, part=.8) for x, y in ((-4.4, 0), (4.4, .4), (0, 1), (-2, 3.4), (2.6, 3.6))]; e.dots([(c - 1, f - 7), (c + 3, f - 5)], 'dc5c1c')
    planks(e, c - 13, f - 4, c + 13, f - .6, 1, IRON, IL, 1, .0, 1, g=0); rocks(e, [(c - 18, f - 3, 4.6, 4.8, .0), (c + 18, f - 3, 4.6, 4.6, -.12), (c - 19.6, f + 1.6, 3, 3, .0), (c - 10.4, f + 1.8, 6, 3.2, .0), (c + 1, f + 2.4, 5.8, 3, -.03), (c + 11.6, f + 1.8, 5, 3.4, -.08), (c + 19.6, f + 2, 3.2, 3, -.14)])
    if v: [e.dots([(c + x, f - 1 + (k % 2)) for k, x in enumerate(range(a, b))], 'fcb870') for a, b in ((-3, 5), (-14, -8), (9, 13))]; [e.dots([(c + s * 8, y) for y in range(f - 16, f - 5, 1)], 'e4843c') for s in (-1, 1)]
    return done(e)
if __name__ == '__main__':
    import sys; P = Image.open(here + '/look/person.png').convert('RGBA'); P = P.resize((P.width * 2, P.height * 2), 0); bits.sheet([globals()[n](int(v)).image() for n, v in (a.split(':') for a in sys.argv[3:])] + [P], sys.argv[1], int(sys.argv[2]), 2000)
