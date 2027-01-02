# What stands on the square for one day: the prize booth, the ice cream cart, the long table, the tub, the pots that sing; and what belongs to the haunted bakery
from rig import *
VIO = ['24103c', '40206c', '5c3494', '7e50b8', 'a67cd8', 'd0b0f0', 'f0e4ff']; VL_ = '170a2a'; SUN = ['6c3014', 'a85c18', 'dc9820', 'f8c83c', 'fce47c', 'fff6bc', 'ffffff']; SNL = '381808'
SUNC = ['7c4014', 'b06c18', 'd89824', 'f0bc3c', 'f8d468', 'fce490', 'fff2c0']; LANT = ['8c1c20', 'c43820', 'ec6428', 'fc9440', 'fcc46c', 'ffeaac', 'fffbe0']; LTL = '3c0c18'
def folds(X, x0, x1, n, seed=0):  # where a hanging cloth is round and where it goes in: every fold has its own width. 0..1 across one fold, and which fold
    g = np.random.default_rng(seed); w = .7 + .6 * g.random(n); s = np.concatenate([[0], np.cumsum(w)]) / w.sum(); u = np.clip((X - x0) / (x1 - x0), 0, .9999); k = np.searchsorted(s, u.ravel(), 'right').reshape(u.shape) - 1; return (u - s[k]) / (s[k + 1] - s[k]), k
def velvet(e, x0, x1, y0, y1, R, line, n=9, seed=1, l=0., wave=1.6, fr=SUN, frl=SNL):  # a heavy cloth over the front of a table: round folds, a hem that is nowhere quite straight, a gold fringe
    X, Y = e.grid(); q, k = folds(X, x0, x1, n, seed); own = np.random.default_rng(seed + 5).random(n + 1)[k]; hem = y1 - 4 + wave * np.sin(q * np.pi) + .8 * own; m = (X > x0) & (X < x1) & (Y > y0) & (Y < hem); t = (Y - y0) / (y1 - y0); deep = np.clip(t * 1.7, .25, 1)
    e.paint(m, .50 + l - .16 * (X - x0) / (x1 - x0) + deep * (.22 * np.sin(np.clip(q * 1.25, 0, 1) * np.pi) - .20 * (q > .86) - .06) + .10 * (own - .5) + .16 * (Y < y0 + 1.6), R, CUT, line=None); e.c[m & (q < 1.0 / ((x1 - x0) / n)) & (k > 0) & (t > .16)] = rgb(R[0])
    z = (X > x0) & (X < x1) & (Y >= hem) & (Y < hem + 4.4 - .9 * ((np.floor(X) % 3) == 0)); e.paint(z, .64 - .2 * (X - x0) / (x1 - x0) + .14 * np.sin(q * np.pi) - .30 * ((np.floor(X) % 3) == 0) + .2 * (Y < hem + 1.2), fr, CUT, line=None); rim(e, m | z, line); return m
def lampion(e, x, y, r=6.4, R=LANT, line=LTL, lit=0):  # a paper lamp with ribs, a black cap, a tassel
    X, Y = e.grid(); e.dots([(x, y - r - k) for k in range(2, 6)], '3c2838'); v = (Y - y) / (r * .92); m = np.hypot((X - x) / r, v) < 1; rib = np.abs(((v * 2.6 + 9) % 1) - .5) > .36; e.paint(m, (.72 if lit else .56) - (.10 if lit else .26) * (X - x) / r - .12 * v - .13 * rib + (.2 * (np.hypot(X - x, Y - y) < r * .5) if lit else 0), R, CUT, line=None); rim(e, m, line)
    for s in (-1, 1): z = (np.abs(X - x) < 2.8) & (np.abs(Y - y - s * (r * .92 + .6)) < 1.2); e.paint(z, .5 - .1 * (X - x), SUN, CUT, line=None); rim(e, z, line)
    e.dots([(x + i, y + r + 2 + k) for i in (-1, 1) for k in range(1, 4)] + [(x, y + r + 2 + k) for k in range(1, 6)], R[3]); e.dots([(x + 1, y + r + 2 + k) for k in range(1, 5)], R[1])
def bow(e, x, y, z=1., R=APP, line='38081c', tails=1):  # a ribbon bow: two full loops with a dark inside, a knot, two tails
    X, Y = e.grid(); M = np.zeros_like(e.a)
    if tails:
        for d in (-1, 1): a = (X - x - d * (1.2 + (Y - y) * .42)) ; m = (np.abs(a) < 1.7 * z) & (Y > y) & (Y < y + 9 * z - d * a * .8); e.paint(m, .50 - .10 * d - .03 * (Y - y), R, CUT, line=None); M |= m
    for d in (-1, 1):
        u, v = (X - x) * d / (7.6 * z), (Y - y + 1.2 * z + .22 * (X - x) * d) / (3.9 * z); m = (u > 0) & (u < 1) & (np.abs(v) < np.sqrt(np.clip(u * 1.9, 0, 1)) * np.sqrt(np.clip((1 - u) * 3.2, 0, 1))); e.paint(m, .66 - .10 * d - .26 * v, R, CUT, line=None); h_ = ((u - .62) / .22) ** 2 + ((v - .12) / .46) ** 2 < 1; e.c[h_ & m] = rgb(R[1]); M |= m
    rim(e, M, line); k = (np.abs(X - x) < 1.9 * z) & (np.abs(Y - y) < 2.1 * z); e.paint(k, .58 - .1 * (X - x), R, CUT, line=None); rim(e, k, line)
def octo(e, x, f, R=ROSEC, line=RCL):  # a plush octopus that waits to be won
    X, Y = e.grid(); M = np.zeros_like(e.a)
    for d in (-3, 3, -2, 2, -1, 1): b = e.c.copy(); m = arm(e, [(x + d * 1.7, f - 6), (x + d * 2.9, f - 2.4), (x + d * 3.9, f - 1.6 - (abs(d) == 3) * 1.6)], 2., 1.4, R, line, -.05 * d); M |= m; e.c[grow1(m) & M & ~m] = rgb(R[1])
    rim(e, M, line); orb(e, x, f - 11, 7.4, R, line, .02, 6.8, hi=1, back=1)
    for d in (-3, 2): e.dots([(x + d + i, f - 12 + j) for i in (0, 1) for j in (0, 1, 2)], '24101c'); e.dots([(x + d, f - 12)], 'ffffff')
    e.dots([(x - 1, f - 9), (x, f - 8), (x + 1, f - 9)], R[0]); e.dots([(x - 5, f - 9), (x - 4, f - 9), (x + 4, f - 9), (x + 5, f - 9)], R[2])
def sweets(e, x, f, w=6.4, h=15):  # a glass full of sweets
    X, Y = e.grid(); m = (np.abs(X - x) < w - 1.6 * (Y < f - h + 4)) & (Y > f - h) & (Y < f); e.paint(m, .62 - .1 * (X - x) / w, GLASSB, CUT, line=None); inn = m & (Y > f - h + 6) & (np.abs(X - x) < w - 1); k = (np.floor((X - x + 40 + (np.floor((Y + 1) / 3) % 2) * 1.5) / 3) * 7 + np.floor((Y + 1) / 3) * 5).astype(int) % 5
    for i, R in enumerate((APP, SUN, ROSEC, MINT if 'MINT' in globals() else TEAL, VIO)): z = inn & (k == i); e.paint(z, .58 - .18 * (X - x) / w + .16 * (((Y + 1) % 3) < 1), R, CUT, line=None)
    rim(e, m, GBL); e.dots([(x - w + 2, f - h + 5 + i) for i in range(6)], 'ffffff'); z = (np.abs(X - x) < w - .6) & (np.abs(Y - f + h + 1) < 1.9); e.paint(z, .66 - .2 * (X - x) / w, SUN, CUT, line=None); rim(e, z, SNL)
def mill(e, x, y, f, r=8):  # a paper windmill on a stick
    X, Y = e.grid(); z = (np.abs(X - x) < .9) & (Y > y) & (Y < f); e.paint(z, .6 - .2 * (X - x), WOODB, CUT, line=None); rim(e, z, WBL); a = np.degrees(np.arctan2(Y - y, X - x)) % 360; d = np.hypot(X - x, Y - y); M = np.zeros_like(z)
    for i, R in enumerate((APP, SUN, TEAL, COBALT)): q = ((a - i * 90 - 12) % 360) / 90; m = (q < 1) & (d < r * (1 - .52 * q)) ; e.paint(m, .72 - .46 * q - .06 * (d / r), R, CUT, line=None); e.c[m & (q < .10) & (d > 1.5)] = rgb(R[1]); M |= m
    rim(e, M, '241420'); e.dots([(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)], SUN[2]); e.dots([(x, y)], SUN[5])
def secret(e, x, f, w=21, h=35):  # under this cloth stands what you can win. Nobody says what. One corner lifts, and something gold is under it
    X, Y = e.grid(); t = np.clip((Y - f + h) / h, 0, 1); hw = 4.6 + (w - 4.6) * t ** .74 + 1.4 * np.sin(t * 7); q = ((X - x) / np.maximum(hw, 1) + 1) / 2; p = q * 5.0 + .18 * np.sin(t * 5); k = np.floor(p).astype(int); s = p - k; hem = f - 1.8 * np.abs(np.sin(s * np.pi + .3)) - 7 * np.clip((X - x - w * .62) / 7, 0, 1) ** 1.3; m = (np.abs(X - x) < hw) & (Y > f - h) & (Y < hem)
    b = (np.abs(X - x) < w - 2) & (Y > f - 9) & (Y < f); e.paint(b, .10, WOODB, CUT, line=None); z = ((X - x - w + 5.5) / 4.4) ** 2 + ((Y - f + 3.6) / 3.2) ** 2 < 1; e.paint(z & b, .52 - .07 * (X - x - w + 5), SUN, CUT, line=None); e.dots([(x + w - 7, f - 5), (x + w - 6, f - 5)], 'ffffff')
    e.paint(m, .74 - .30 * (q - .4) + (.10 + .20 * t) * np.sin(s * np.pi) - .22 * (s > .84) * (t > .2) - .10 - .10 * (t > .93), CANV, CUT, line=None); e.c[m & (s < .10) & (k > 0) & (t > .24)] = rgb(CANV[1]); rim(e, m | z & b, CVL)
    for a, b_ in ((-9, 12), (5, 18), (-2, 26), (12, 28), (-14, 27), (1, 8)): e.dots([(x + a, f - h + b_), (x + a - 1, f - h + b_ + 1), (x + a, f - h + b_ + 1), (x + a + 1, f - h + b_ + 1), (x + a, f - h + b_ + 2)], SUN[2]); e.dots([(x + a, f - h + b_ + 1)], SUN[3])
    y = f - h + 6.4; z = (np.abs(Y - y - .06 * (X - x) ** 2 * .3) < 1.6) & (np.abs(X - x) < hw + .4); e.paint(z, .56 - .05 * (X - x), APP, CUT, line=None); e.c[grow1(z) & ~z & m] = rgb(CANV[1]); bow(e, x, y + 1, 1.15)
def gourd(e, x, f, r, R=CARROT, line=CRL, l=0., face=0):  # a pumpkin: fat ribs, the middle one in front, a bent stalk
    X, Y = e.grid(); y = f - r * .80; ry = r * .80; M = (((X - x) / r) ** 2 + ((Y - y) / ry) ** 2) < 1; n = 2.6; q = np.arcsin(np.clip((X - x) / r / np.sqrt(np.clip(1 - ((Y - y) / ry) ** 2, .02, 1)), -1, 1)) / np.pi * 2; s_ = (q * n + 9.5) % 1
    M |= (np.abs(Y - y + ry * .9) < 1.6) & (np.abs(X - x) < r * .62); e.paint(M, .60 + l - .20 * (X - x) / r - .18 * (Y - y) / ry + .16 * np.sin(s_ * np.pi) - .10, R, CUT, line=None); e.c[M & ((s_ < .09) | (s_ > .93)) & (np.abs(Y - y) < ry * .93)] = rgb(R[1]); rim(e, M, line)
    arm(e, [(x, y - ry + 1), (x + 1, y - ry - 2.4), (x + 3.4, y - ry - 4)], 1.9, 1.3, GREENP, GPL, .06)
def prizebooth(at=0):  # the booth that stands at every festival: violet and gold, a plush octopus, a jar of sweets, a windmill, and in the middle what nobody may see yet
    e = Easel(172, 168); f = 152; c = 86; x0, x1 = 22, 150; X, Y = e.grid()
    q, k = folds(X, x0 + 4, x1 - 4, 13, 4); m = (X > x0 + 4) & (X < x1 - 4) & (Y > f - 96) & (Y < f - 30); e.paint(m, .20 + .12 * np.sin(q * np.pi) - .10 * (X - x0) / (x1 - x0) - .12 * (Y < f - 80) - .06 * (q > .85), VIO, CUT, line=None)
    for a, l in ((x0 + 3, .06), (x1 - 3, -.10)):
        m = (np.abs(X - a) < 3) & (Y > f - 98) & (Y < f); s = ((X - a) * .8 + Y) % 13 < 6; e.paint(m & s, .60 + l - .1 * (X - a), CANV, CUT, line=None); e.paint(m & ~s, .52 + l - .1 * (X - a), VIO, CUT, line=None); rim(e, m, VL_)
        orb(e, a, f - 1, 4.2, SUN, SNL, .04 + l, 3.2, hi=0, back=0)
    top_ = (X > x0 - 2) & (X < x1 + 2) & (Y > f - 38) & (Y < f - 30); e.paint(top_, .74 - .2 * (X - x0) / (x1 - x0) - .2 * (Y > f - 33), VIO, CUT, line=None); rim(e, top_, VL_); velvet(e, x0 - 2, x1 + 2, f - 31, f, VIO, VL_, 10, 3)
    for i in range(5):  # gold cord in bows along the cloth
        a, b = x0 + 2 + i * 25.2, x0 + 2 + (i + 1) * 25.2; C = curve([(a, f - 26), ((a + b) / 2, f - 15), (b, f - 26)], 40); e.dots([(p, q_) for p, q_ in C], SUN[3]); e.dots([(p, q_ + 1) for p, q_ in C], SUN[1])
    for i in range(6): a = x0 + 2 + i * 25.2; e.dots([(a, f - 25 + j) for j in range(7)] + [(a - 1, f - 20), (a - 1, f - 19), (a + 1, f - 20), (a + 1, f - 19)], SUN[2]); orb(e, a, f - 26, 2.6, SUN, SNL, .08, 2.4, hi=0, back=0)
    mill(e, x0 + 12, f - 49, f - 34, 8.6); sweets(e, x0 + 30, f - 34); secret(e, c, f - 33); octo(e, x1 - 30, f - 33); toyship(e, x1 - 13, f - 33)
    M = hood(e, x0 - 10, x1 + 10, f - 128, f - 88, VIO, VL_, 11, SUNC, 10); z = np.zeros_like(M); [z.__ior__(np.roll(M, j, 0)) for j in range(1, 7)]; z &= ~M & (Y < f - 66) & (X > x0 + 5) & (X < x1 - 5); shade(e, z, VIO, 1)
    for a in (x0 + 12, x1 - 12): lampion(e, a, f - 74)
    if at == 3: topsnow(e, Y < f - 88, 9)
    bar(e, c, f - 126, c, f - 142, 1.3, SUN, SNL); w = (X - c) / 15; m = (w > .06) & (w < 1) & (np.abs(Y - f + 138 - 1.2 * np.sin(w * 5)) < 4.4 * (1 - .9 * w) + .3); e.paint(m, .56 - .2 * w + .12 * np.sin(w * 5 + 1), APP, CUT, line=None); rim(e, m, '38081c'); orb(e, c, f - 144, 2.9, SUN, SNL, .06, 2.9, hi=1, back=0)
    if at == 2: gourd(e, x0 + 7, f + 3, 11); gourd(e, x0 + 23, f + 5, 7.4, SUN, SNL, -.1); gourd(e, x1 - 6, f + 4, 9.6, l=-.03)
    if at == 3:
        white(e, [(x0 - 1, x0 + 11, f - 33.5, 2.2), (x1 - 10, x1 + 1, f - 33.5, 2), (x0 - 6, x0 + 12, f + 1.6, 3.4), (x1 - 15, x1 + 7, f + 1.6, 3.2)])
    return e
def prizebooth_2(): return prizebooth(2)
def prizebooth_3(): return prizebooth(3)
def prizebooth_night():
    e = Easel(172, 168); f = 152; [lampion(e, a, f - 74, R=['d85420', 'f07c28', 'fca83c', 'fccc58', 'fce88c', 'fff8c0', 'ffffff'], lit=1) for a in (34, 138)]; return e
def toyship(e, x, f):  # a toy boat cut out of one piece of wood, with a sail from a handkerchief
    X, Y = e.grid(); t = (Y - f + 7) / 7; m = (t > 0) & (t < 1) & (X > x - 10 + 4 * t) & (X < x + 10 - 5 * t); e.paint(m, .56 - .02 * (X - x) - .12 * t + .18 * (t < .24), APP, CUT, line=None); z = m & (np.abs(t - .42) < .12); e.paint(z, .8 - .02 * (X - x), CANV, CUT, line=None); rim(e, m, '38081c')
    z = (np.abs(X - x + .5) < 1) & (Y > f - 25) & (Y < f - 7); e.paint(z, .6, WOODB, CUT, line=None); rim(e, z, WBL); u = (Y - f + 24) / 15; m = (u > 0) & (u < 1) & (X > x + 1) & (X < x + 1 + 9 * u ** .8); e.paint(m, .84 - .04 * (X - x) - .1 * u, CANV, CUT, line=None); rim(e, m, CVL); m = (u > .22) & (u < 1) & (X < x - 2) & (X > x - 2 - 7 * (u - .22)); e.paint(m, .5 - .03 * (X - x), COBALT, CUT, line=None); rim(e, m, '0c1438')
CHOC = ['2c1418', '4c2420', '743c2c', '9c5c3c', 'c48858', 'e8bc8c', 'fce8cc']; CHL = '1c0c10'; WAFER = ['6c3414', '9c5820', 'cc8434', 'ecac54', 'fccc7c', 'fee8b4', 'fffce8']; WFL = '34180c'; BERRY = ['3c2470', '5c3ca0', '8464cc', 'ac90e8', 'd0bcf8', 'ece0ff', 'ffffff']
def brolly(e, c, cy, rx, h, A, AL, B, BL_, n=7):  # an umbrella from the side: cloth between ribs, hanging in bows, a shade under it
    X, Y = e.grid(); u = (X - c) / rx; q = np.arcsin(np.clip(u, -1, 1)) / np.pi + .5; k = np.floor(q * n); s = q * n - k; tp = cy - h * np.sqrt(np.clip(1 - u * u, 0, 1)); edge = cy - 3.4 * np.sin(s * np.pi) ** .8 + 2.6 * np.sqrt(np.clip(1 - u * u, 0, 1)); m = (np.abs(u) < 1) & (Y > tp) & (Y < edge); t = (Y - tp) / np.maximum(edge - tp, 1)
    b = (np.abs(u) < .93) & (Y > cy - 4) & (Y < cy + 2.4 * np.sqrt(np.clip(1 - u * u, 0, 1))); e.paint(b, .16 - .06 * u, A, CUT, line=None); rim(e, b, AL)
    for s_, R in ((0, A), (1, B)): z = m & (k % 2 == s_); e.paint(z, (.60 if s_ == 0 else .70) - .24 * u - .26 * t + .14 * np.sin(s * np.pi) - .10 * (s > .84) + .14 * (np.hypot(u + .34, t - .2) < .2), R, CUT, line=None)
    rim(e, m, AL); e.c[m & (s < .06) & (k > 0) & (t > .12)] = rgb(A[1]); ed = m & ~np.roll(m, -1, 0) & (Y > cy - 6); shade(e, ed, A, 1); shade(e, ed, B, 2); orb(e, c, cy - h - 1.4, 2.6, SUN, SNL, .06, 2.6, hi=0, back=0)
def scoop(e, x, y, r, R, line, sd=0):  # a ball of ice cream: a skirt where the spoon pressed it, small bits in it
    X, Y = e.grid(); sk = (np.hypot((X - x) / (r + 1.3), (Y - y - r * .62) / (r * .42)) < 1 + .12 * np.sin(X * 1.9 + sd)); e.paint(sk, .52 - .2 * (X - x) / r, R, CUT, line=None); rim(e, sk, line); orb(e, x, y, r, R, line, .06, r * .94, hi=1, back=0); e.c[(np.abs(Y - y - r * .9) < .8) & (np.abs(X - x) < r * .8)] = rgb(R[2])
def cone(e, x, f, h=15, w=5, up=1):  # a wafer; up=0: upside down in a stack
    X, Y = e.grid(); t = (f - Y) / h if up else (Y - f + h) / h; m = (t > 0) & (t < 1) & (np.abs(X - x) < w * t ** .9 + .5); g = (((X + Y) % 4) < 1) | (((X - Y + 400) % 4) < 1); e.paint(m, .66 - .30 * (X - x) / w - .22 * g, WAFER, CUT, line=None); rim(e, m, WFL)
def icecart(at=0):  # pink and cream, five kinds under glass, wafers in a stack, a brass bell, and an umbrella so that nothing melts before it is sold
    e = Easel(170, 158); f = 150; x0, x1 = 14, 116; c = 65; X, Y = e.grid(); ux, uy = 88, f - 100
    [rim(e, arm(e, P, 2.2, 2.2, R_, L_, l), L_) for P, R_, L_, l in (([(114, f - 46), (128, f - 50), (146, f - 52)], ZINC, ZCL, 0.), ([(140, f - 52), (154, f - 52.5)], APP, '38081c', .04))]  # the handle
    bar(e, ux, f - 60, ux, uy, 1.6, CANV, CVL)
    wheel_on(e, 92, f - 15, 14.4, 10, R=CANV, line=CVL, fat=1.7, a0=.3)
    m = (X > x0) & (X < x1) & (Y > f - 58) & (Y < f - 17) & ~((Y > f - 24) & ((X < x0 + 7 - (f - 17 - Y)) | (X > x1 - 7 + (f - 17 - Y)))); n = 11; q = (X - x0) / (x1 - x0) * n; k = np.floor(q); s = q - k; u = (X - x0) / (x1 - x0)
    for s_, R in ((0, ROSEC), (1, CANV)): z = m & (k % 2 == s_); e.paint(z, (.60 if s_ == 0 else .72) - .22 * u + .10 * np.sin(s * np.pi) - .10 * (s > .84) - .14 * (Y < f - 54) - .12 * (Y > f - 24), R, CUT, line=None)
    rim(e, m, RCL); z = (X > x0 + 1) & (X < x1 - 1) & (np.abs(Y - f + 25) < 1.5); e.paint(z & m, .66 - .2 * u - .1 * (Y - f + 25), MINT, CUT, line=None); e.c[(np.abs(np.abs(Y - f + 25) - 2) < .6) & m] = rgb(RCL)
    P = (np.hypot((X - c) / 17.5, (Y - f + 41) / 14.6) < 1); e.paint(P, .84 - .12 * (X - c) / 17, CANV, CUT, line=None); rim(e, P, RCL); ring_ = P & (np.hypot((X - c) / 17.5, (Y - f + 41) / 14.6) > .86); e.paint(ring_, .62 - .2 * (X - c) / 17, MINT, CUT, line=None)
    cone(e, c, f - 29.5, 12.6, 4.4); scoop(e, c - 3.2, f - 45, 3.9, ROSEC, RCL); scoop(e, c + 3.4, f - 45, 3.9, MINT, MTL, 2); scoop(e, c, f - 50, 3.9, SUNC, SNL, 1); e.dots([(c + 1, f - 54.4), (c, f - 54.4)], APP[2])
    b = (X > x0 + 1) & (X < x0 + 81) & (Y > f - 84) & (Y < f - 62); e.paint(b & (Y > f - 66), .12, ROSEC, CUT, line=None)
    g = [(x0 + 12 + i * 15.6, R, L) for i, (R, L) in enumerate(((ROSEC, RCL), (MINT, MTL), (CHOC, CHL), (SUNC, SNL), (BERRY, '1c1040')))]
    for i, (x, R, L) in enumerate(g): scoop(e, x + 1, f - 76, 5.6, R, L, i); scoop(e, x + 4, f - 68.6, 5.6, R, L, i); scoop(e, x - 3.4, f - 67.6, 5.6, R, L, i + 2)
    gl = (X > x0) & (X < x0 + 82) & (Y > f - 73) & (Y < f - 61); [e.c.__setitem__(gl, (e.c[gl].astype(float) * .84 + np.array(rgb('c8f0f4')) * .16).astype(e.c.dtype))]; d = gl & ((((X + Y * 1.2) % 26) < 3.4) | (((X + Y * 1.2) % 26 > 5) & ((X + Y * 1.2) % 26 < 6.2))); e.c[d] = (e.c[d].astype(float) * .62 + 97).astype(e.c.dtype); tp = (X > x0 - 1) & (X < x0 + 83) & (np.abs(Y - f + 73) < .6); e.c[tp] = rgb('f4ffff'); e.a |= tp
    for x in (x0 + .5, x0 + 82): bar(e, x, f - 74, x, f - 60, 1.1, BRASS, BRL)
    top_ = (X > x0 - 4) & (X < x1 + 4) & (Y > f - 62) & (Y < f - 55); e.paint(top_, .82 - .2 * u - .34 * (Y > f - 58.4), CANV, CUT, line=None); rim(e, top_, RCL)
    [cone(e, 105, f - 62 - i * 4.4, 11, 4.4, 0) for i in range(3, -1, -1)]; orb(e, x1 + 2, f - 66, 3.6, BRASS, BRL, .04, 3.2, hi=1, back=0); z = (np.abs(X - x1 - 2) < 4.8) & (np.abs(Y - f + 63) < 1); e.paint(z, .5, BRASS, CUT, line=None); rim(e, z, BRL)
    wheel_on(e, 36, f - 15, 14.4, 10, R=CANV, line=CVL, fat=1.7, a0=.1)
    bar(e, ux, f - 62, ux, uy - 2, 1.5, CANV, CVL); brolly(e, ux, uy, 46, 32, ROSEC, RCL, CANV, CVL, 7); return e
def gingham(e, x0, x1, y0, y1, ym, R=APP, line='38081c', sz=6.0, seed=2, n=15):  # a checked table cloth: y0..ym lies, ym..y1 hangs in folds
    X, Y = e.grid(); q, k = folds(X, x0, x1, n, seed); hem = y1 + 1.5 * np.sin(q * np.pi) - .6; m = (X > x0) & (X < x1) & (Y > y0) & (Y < hem); hang = Y > ym; xx = X - x0 - hang * 1.1 * np.sin(q * 2 * np.pi); a = (np.floor(xx / sz) % 2) == 0; b = (np.floor((Y - ym) / np.where(hang, sz, sz * .58) + 40) % 2) == 0; u = (X - x0) / (x1 - x0); l = np.where(hang, .13 * np.sin(q * np.pi) - .14 * (q > .88) - .16, .05) - .16 * u
    e.paint(m & ~a & ~b, .78 + l, CANV, CUT, line=None); e.paint(m & a & b, .46 + l * .8, R, CUT, line=None); z = m & (a ^ b); e.paint(z, .76 + l * .9, R, CUT, line=None); e.c[m & (np.abs(Y - ym) < .6)] = (e.c[m & (np.abs(Y - ym) < .6)] * .74).astype(e.c.dtype); rim(e, m, line)
def plateful(e, x, y, w=8): X, Y = e.grid(); m = np.hypot((X - x) / w, (Y - y) / (w * .34)) < 1; e.paint(m, .80 - .16 * (X - x) / w, CANV, CUT, line=None); rim(e, m, CVL); z = np.hypot((X - x) / w, (Y - y) / (w * .34)) < .66; e.c[z & ~(np.hypot((X - x) / w, (Y - y) / (w * .34)) < .52)] = rgb(CANV[2])
def candle(e, x, f, h=13, lit=1):
    X, Y = e.grid(); z = (np.abs(X - x) < 3.4) & (np.abs(Y - f + .8) < 1.5); e.paint(z, .6 - .1 * (X - x), BRASS, CUT, line=None); rim(e, z, BRL); m = (np.abs(X - x) < 1.5) & (Y > f - h) & (Y < f - 2); e.paint(m, .78 - .18 * (X - x), CANV, CUT, line=None); rim(e, m, CVL); e.dots([(x - 1, f - h + 2), (x - 1, f - h + 3), (x - 1, f - h + 4)], 'ffffff')
    if lit: e.dots([(x, f - h - 1)], '3c2838'); m = np.hypot((X - x) / (1.5 + .24 * (Y - f + h + 3)), (Y - f + h + 3.4) / 2.9) < 1; m &= Y < f - h - .4; e.paint(m, .5 + .12 * (Y - f + h + 3.4), FLAME, CUT, line=None); rim(e, m, FML)
def tart(e, x, f, w=13, h=13):  # a cake: two layers, cream that runs over the edge, strawberries
    X, Y = e.grid(); plateful(e, x, f - 1, w + 3); m = (np.abs(X - x) < w) & (Y > f - h) & (Y < f - 1 - .04 * (X - x) ** 2 * .1); lay = np.abs(Y - f + h * .42) < 1.1; e.paint(m, .60 - .24 * (X - x) / w, WAFER, CUT, line=None); e.paint(m & lay, .74 - .24 * (X - x) / w, ROSEC, CUT, line=None); dr = f - h + 3.6 + 2.0 * np.sin(X * .9) + 1.1 * np.sin(X * .43 + 1); cm = (np.abs(X - x) < w + .4) & (Y > f - h - .5) & (Y < dr); tp = np.hypot((X - x) / (w + .4), (Y - f + h) / 3.8) < 1
    rim(e, m | cm | tp, WFL); e.paint(cm, .76 - .22 * (X - x) / w, CANV, CUT, line=None); b = cm & ~np.roll(cm, -1, 0); e.c[b] = rgb(CANV[1]); e.paint(tp, .92 - .16 * (X - x) / w, CANV, CUT, line=None)
    for a, b_ in ((-7, 0), (0, 1.4), (7, 0), (-3.6, -1.4), (3.8, -1.4)): orb(e, x + a, f - h - 1.6 + b_, 2.7, APP, '38081c', .04, 2.7, hi=1, back=0); e.dots([(x + a, f - h - 4 + b_), (x + a + 1, f - h - 4 + b_)], LEAF[3])
def pancakes(e, x, f, n=5, w=10):  # a tower of pancakes, syrup, a lump of butter
    X, Y = e.grid(); plateful(e, x, f - 1, w + 2.6)
    for i in range(n): y = f - 3 - i * 3.1; m = (np.hypot((X - x - .8 * np.sin(i * 2.3)) / w, (Y - y) / 2.5) < 1); e.paint(m, .60 - .2 * (X - x) / w - .22 * (Y > y + .6), WAFER, CUT, line=None); rim(e, m, WFL)
    y = f - 3 - (n - 1) * 3.1; m = np.hypot((X - x) / (w - 1.6), (Y - y + .6) / 1.9) < 1; [m.__ior__((np.abs(X - x - a) < 1.3) & (Y > y - 1) & (Y < y + d)) for a, d in ((-6, 7), (-1, 4), (4, 9))]; e.paint(m, .48 - .16 * (X - x) / w + .2 * (Y < y - .6), RUST, CUT, line=None); z = (np.abs(X - x - .5) < 2.6) & (np.abs(Y - y + 2) < 1.7); e.paint(z, .74 - .12 * (X - x), SUNC, CUT, line=None); rim(e, z, SNL)
def jug(e, x, f, R=SUN, h=19, w=6):  # lemonade in a glass jug, slices in it
    X, Y = e.grid(); t = (Y - f + h) / h; hw = w * (.80 + .24 * np.sin(np.clip(t, 0, 1) * 2.6)); m = (np.abs(X - x) < hw) & (Y > f - h) & (Y < f); H = np.hypot((X - x - w - 1) / 4.4, (Y - f + h * .56) / 6.2); z = (H < 1) & (H > .52) & (X > x + w - 1); e.paint(z, .66, GLASSB, CUT, line=None); rim(e, z | m, GBL); e.paint(m, .72 - .14 * (X - x) / w, GLASSB, CUT, line=None); e.paint(m & (t > .26), .66 - .26 * (X - x) / w + .1 * (t < .32), R, CUT, line=None)
    for a, b in ((-2, .46), (2.4, .62), (-1, .82)): d = np.hypot(X - x - a, Y - f + h * (1 - b)); e.c[(d < 2.5) & m] = rgb('fff6bc'); e.c[(d < 1.5) & m] = rgb(R[3])
    e.dots([(x - w + 2, f - h + 3 + i) for i in range(9)], 'ffffff')
def bowlof(e, x, f, kinds, R=COBALT, line='0c1440', w=11):  # a glazed bowl full of fruit
    X, Y = e.grid(); e.a |= (b := (np.abs(X - x) < w - 2) & (Y > f - 13) & (Y < f - 6)); e.c[b] = rgb('24101c'); K = {'a': (APP, '38081c'), 'o': (MAR, MRL), 'l': (GOLD, MRL), 'p': (VIO, VL_)}; [(orb(e, a, b_, 4.1, *K[k], .04, 3.9, hi=1, back=1), e.dots([(a, b_ - 4), (a + 1, b_ - 5)], LEAF[2])) for a, b_, k in [(x + (i - 1) * 6.2, f - 14.4, k) for i, k in enumerate(kinds[4:7])] + [(x + (i - 1.5) * 5.8, f - 10, k) for i, k in enumerate(kinds[:4])]]; t = (Y - f + 9) / 9; m = (t > 0) & (t < 1) & (np.abs(X - x) < w * np.sqrt(np.clip(1.06 - t ** 2.2, 0, 1)) * .98 + .0); m |= (np.abs(X - x) < 5) & (Y > f - 2) & (Y < f); e.paint(m, .58 - .28 * (X - x) / w - .12 * t, R, CUT, line=None); z = m & (np.abs(t - .40) < .09); e.paint(z, .8 - .2 * (X - x) / w, CANV, CUT, line=None); rim(e, m, line); l_ = (np.abs(Y - f + 9) < 1.1) & (np.abs(X - x) < w + .6); e.paint(l_, .8 - .2 * (X - x) / w, R, CUT, line=None)
def cup(e, x, f, R): X, Y = e.grid(); m = (np.abs(X - x) < 2.9) & (Y > f - 6) & (Y < f); e.paint(m, .62 - .12 * (X - x), R, CUT, line=None); rim(e, m, '241420'); e.c[m & (Y < f - 4.6)] = rgb(R[1])
def posy(e, x, f):  # a little vase of what grew by the road
    X, Y = e.grid(); [arm(e, [(x, f - 6), (x + d * .6, f - 12), (x + d, f - 15)], .7, .7, LEAF, LL, 0) for d in (-4, 0, 4)]; [lf(e, x, f - 8, 6, 1.7, a, .02, LEAF, LL, None, .2, .5, .6, 0) for a in (-160, -20, -120, -60)]; m = np.hypot((X - x) / 3.7, (Y - f + 4) / 4.2) < 1; m |= (np.abs(X - x) < 2) & (Y > f - 10) & (Y < f - 6); e.paint(m, .6 - .1 * (X - x), COBALT, CUT, line=None); rim(e, m, '0c1440')
    for d, h, R in ((-4.4, 16, ROSEC), (0, 19, CANV), (4.4, 16, SUN)):
        M = np.zeros_like(e.a); [M.__ior__(np.hypot(X - x - d - 2.1 * np.cos(a), Y - f + h - 2 * np.sin(a)) < 1.5) for a in np.arange(5) * 1.257 - 1.57]; e.paint(M, .66 - .08 * (X - x - d), R, CUT, line=None); rim(e, M, '241420'); e.dots([(x + d, f - h), (x + d + 1, f - h)], SUN[2] if R is not SUN else CARROT[1])
def longtable(at=0, lit=1):  # everybody brought something: a cake, pancakes, a bowl of fruit, bread, lemonade; the cloth is the good one
    e = Easel(216, 84); f = 76; x0, x1 = 10, 204; X, Y = e.grid()
    for x in (26, 107, 188): m = (np.abs(X - x) < 3.2) & (Y > f - 14) & (Y < f); e.paint(m, .40 - .09 * (X - x), OAK, CUT, line=None); rim(e, m, OL)
    z = (X > 20) & (X < 194) & (Y > f - 14) & (Y < f - 9); e.paint(z, .10, OAK, CUT, line=None)
    gingham(e, x0, x1, f - 41, f - 10, f - 27); t = f - 33
    candle(e, 20, t - 1, 15, lit); pancakes(e, 38, t + 1); jug(e, 59, t); bowlof(e, 81, t + 1, 'alpoola'); posy(e, 104, t - 1); tart(e, 128, t + 2); candle(e, 150, t - 2, 13, lit); loafs(e, 168, t - 2); loafs(e, 160, t + 2); cup(e, 52, t + 3, TEAL); cup(e, 98, t + 3.5, APP); cup(e, 180, t + 1, COBALT); candle(e, 194, t, 15, lit); return e
def puddle(e, x, y, rx, ry, seed=0): X, Y = e.grid(); m = ((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2 < .8 + .5 * (val(e.w, e.h, 6, seed) - .3); m &= ~e.a; e.paint(m, .58 - .2 * (X - x) / rx, POOL, CUT, line=None); z = m & ~np.roll(m, 1, 0); e.c[z] = rgb(POOL[2]); h_ = m & (np.abs(Y - y - .6) < .6) & (np.sin(X * .5 + seed) > .2); e.c[h_] = rgb(POOL[5]); e.a |= m
def quack(e, x, y, d=1, z=1.):  # a rubber duck
    X, Y = e.grid(); m = (np.hypot((X - x) / (6.2 * z), (Y - y) / (3.9 * z)) < 1) | ((np.hypot((X - x + d * 6 * z) / (2.4 * z), (Y - y + 2.4 * z) / (2.2 * z)) < 1)); m &= Y < y + 2.6 * z; e.paint(m, .66 - .06 * (X - x) - .10 * (Y - y), SUN, CUT, line=None); H = np.hypot(X - x - d * 2.6 * z, Y - y + 5.4 * z) < 3.9 * z; b = (np.abs(Y - y + 4.6 * z) < 1.3) & ((X - x - d * 2.6 * z) * d > 3 * z) & ((X - x - d * 2.6 * z) * d < 6.6 * z); rim(e, m | H | b, SNL); e.paint(H, .74 - .08 * (X - x - d * 2.6) - .08 * (Y - y + 5.4), SUN, CUT, line=None); e.paint(b, .5, CARROT, CUT, line=None); e.dots([(x + d * 3.6 * z, y - 6.4 * z), (x + d * 3.6 * z, y - 5.4 * z)], '24101c'); e.dots([(x - d * 3, y - .6), (x - d * 2, y), (x - d * 1, y - .4)], SUN[2])
def squirt(e, x, y, d, R, line, T, TLN, z=1.5):  # a water pistol from the side: barrel with a gold nose, a grip, a trigger in its ring, the tank on top
    X, Y = e.grid(); u, v = (X - x) * d / z, (Y - y) / z; B = (np.abs(v) < 2.4) & (u > -6) & (u < 7); G_ = (v > 1) & (v < 8) & (np.abs(u + 3.6 + (v - 2) * .26) < 2.1); N = (np.abs(v + .2) < 1.5) & (u >= 7) & (u < 9) | (np.abs(v + .2) < 2.6) & (u >= 8.6) & (u < 10.8); r_ = np.hypot(u - .6, v - 3.2); L = (r_ < 2.9) & (r_ > 1.7) & (v > 2); K = (np.abs((u + .6) / 6.2) ** 3 + np.abs((v + 5) / 3.4) ** 3) < 1; C = (np.abs(u + .6) < 2) & (np.abs(v + 8.6) < 1.1)
    M = B | G_ | N | L | K | C; rim(e, M, line); e.paint(K, .68 - .04 * u - .10 * (v + 4.4), T, CUT, line=None); e.c[K & (v > -4.2) & (v < -3.6)] = rgb(T[5]); e.paint(C, .5, CARROT, CUT, line=None); e.paint(B | G_ | L, .58 - .11 * v * (np.abs(v) < 2.5) - .02 * u - .1 * G_, R, CUT, line=None); e.paint(N, .56 - .14 * v, CARROT, CUT, line=None); e.c[B & (v < -2.4 + 1 / z)] = rgb(R[1]); e.c[(np.abs(u - .2) < .5) & (v > 2.2) & (v < 4.4)] = rgb(SUN[3]); e.dots([(x - d * 4 * z, y), (x - d * 2 * z, y), (x, y)], R[5])
def ball_(e, x, y, r):  # a beach ball
    X, Y = e.grid(); orb(e, x, y, r, CANV, CVL, .0, r, hi=0, back=0); m = np.hypot(X - x, Y - y) < r - .4; a = (np.degrees(np.arctan2(Y - y + r * .5, X - x + r * .36)) + 20) % 360; k = np.floor(a / 60)
    for i, R in ((0, APP), (2, SUN), (4, COBALT)): e.paint(m & (k == i), .60 - .18 * (X - x) / r - .16 * (Y - y) / r, R, CUT, line=None)
    e.dots([(x - r * .36, y - r * .5), (x - r * .36 + 1, y - r * .5), (x - r * .36, y - r * .5 + 1)], 'ffffff')
def tub(at=0):  # the big tub on Splash Day: take a pistol, fill it, run. The duck belongs to nobody
    e = Easel(108, 84); f = 74; c = 50; X, Y = e.grid(); barrel(e, c, f, 44, 29, R=PINE, line=PNL, full='water', hoops=(.22, .80), n=9, seed=4); yc = f - 44 + 29 * .36
    for x, y, r_ in ((38, yc + 2.4, 7), (62, yc - 1, 6)): m = np.abs(np.hypot((X - x) / r_, (Y - y) / (r_ * .36)) - 1) < .16; e.c[m & (np.hypot((X - c) / 22, (Y - yc - 1) / 7.4) < 1)] = rgb(POOL[5])
    quack(e, 38, yc + 1.4, 1, 1.05); ball_(e, 62, yc - 3.4, 8); z = (np.hypot((X - 62) / 14, (Y - yc - 6) / 4) < 1) & (Y > yc + 3) & (np.hypot((X - c) / 23, (Y - yc - 1) / 8) < 1); e.paint(z, .52, POOL, CUT, line=None); e.dots([(54 + i, yc + 3.6) for i in range(0, 12, 2)], POOL[5]); barrel_lip(e, c, f - 44, 29, PINE, PNL)
    for x, n in ((30, 9), (44, 14), (47, 8), (70, 11)): e.dots([(x, f - 27 + k) for k in range(n)], POOL[5]); e.dots([(x + 1, f - 27 + k) for k in range(n)], POOL[3]); e.dots([(x, f - 27 + n), (x + 1, f - 27 + n)], 'ffffff')
    squirt(e, 89, f - 8, -1, LIMEY, '0e2818', POOL, '0c2c48', 1.4); puddle(e, 32, f + 2, 24, 4.4, 2); puddle(e, 74, f + 5, 16, 3.2, 5); [e.dots([(x, y), (x, y + 1)], POOL[4]) for x, y in ((8, f - 8), (14, f - 20), (88, f - 34), (94, f - 24), (26, f - 52))]; return e
COPPER = ['4c1c18', '84341c', 'bc5828', 'e48440', 'fcb06c', 'ffdca8', 'fff8e4']; CPL = '280e10'; FROG = ['1c4020', '34682c', '5c9834', '90c440', 'c4e464', 'ecf8a8', 'fcffe4']; FGL = '0c2414'
def kettle(e, x, f, w, h, R, line, lipR=None, ears=0, arm_=0, belly=.1, drop=0, full=.0, l=0., side=0.):  # a pot that stands out in the rain: you look a little into it, the water in it makes a ring where the last drop fell
    X, Y = e.grid(); ry = w * .30; yt = f - h + ry; yb = f - ry * .62; t = np.clip((Y - yt) / (yb - yt), 0, 1); hw = w * (1 - belly * (1 - np.sin(t * 2.3 + .5)) ); u = (X - x) / np.maximum(hw, 1); m = (np.abs(u) < 1) & (Y > yt) & (Y < yb + ry * .62 * np.sqrt(np.clip(1 - u * u, 0, 1)))
    for d in ((-1, 1) if ears else ()): q = np.hypot((X - x - d * (w + 2)) / 4, (Y - yt - h * .22) / 3.2); z = (q < 1) & (q > .46); e.paint(z, .5 - .1 * d, R, CUT, line=None); rim(e, z, line)
    if arm_: z = (np.abs(Y - yt - 1 + .10 * (X - x - arm_ * w) * arm_) < 1.9) & ((X - x) * arm_ > w - 1) & ((X - x) * arm_ < w + 17); e.paint(z, .5 - .16 * (Y - yt), WOODB, CUT, line=None); rim(e, z, WBL); hx = x + arm_ * (w + 14.5); e.dots([(hx, yt + 1 - 1.4)], WOODB[0])
    e.paint(m, .58 + l - .28 * u - .16 * u * u + .12 * ((u > -.62) & (u < -.42)) - .12 * (t > .86) + side, R, CUT, line=None); rim(e, m, line)
    T = np.hypot((X - x) / (w + .8), (Y - yt) / (ry + .5)) < 1; e.paint(T, .78 + l - .24 * (X - x) / w, lipR or R, CUT, line=None); rim(e, T, line); I = np.hypot((X - x) / (w - 1.3), (Y - yt) / (ry - 1.1)) < 1; e.paint(I, .26 - .1 * (Y > yt), R, CUT, line=None); J = I & (Y > yt - ry * .42 + full); e.paint(J, .48 - .14 * (X - x) / w, POOL, CUT, line=None)
    q = np.hypot((X - x - drop) / (w * .46), (Y - yt - 1) / (ry * .46)); e.c[J & (np.abs(q - 1) < .24)] = rgb(POOL[5]); e.dots([(x + drop, yt + .5)], 'ffffff')
    if drop is not None: dy = yt - 6 - (abs(x * 7) % 9); e.dots([(x + drop, dy), (x + drop, dy + 1)], POOL[4]); e.dots([(x + drop, dy + 2)], POOL[3])
def frog(e, x, y):  # he came for the song
    X, Y = e.grid(); m = (np.hypot((X - x) / 6.6, (Y - y) / 5) < 1) & (Y < y + 2.4); E_ = np.zeros_like(m)
    for d in (-3.4, 3.4): E_ |= np.hypot(X - x - d, Y - y + 4.6) < 2.3
    rim(e, m | E_, FGL); e.paint(m | E_, .64 - .07 * (X - x) - .07 * (Y - y + 2), FROG, CUT, line=None); [e.dots([(x + d, y - 5), (x + d + 1, y - 5), (x + d, y - 4), (x + d + 1, y - 4)], 'fcffe4') or e.dots([(x + d + .6, y - 4.6), (x + d + .6, y - 3.8)], '18141c') for d in (-4, 3)]; e.dots([(x + i, y + (abs(i) < 3) * 1.) for i in range(-4, 5)], FROG[0]); e.dots([(x - 5, y - .6), (x + 5, y - .6)], ROSEC[3])
def songpots(at=0):  # every pot of the village stands out tonight. Copper, enamel, iron, tin: each one has its own note, and a frog has found the lowest
    e = Easel(128, 76); f = 66; X, Y = e.grid(); ENAM = CANV
    kettle(e, 52, f - 9, 12, 31, COBALT, '0c1440', COBALT, ears=1, drop=2); kettle(e, 84, f - 8, 13, 20, IRON, IL, None, arm_=1, drop=-3, belly=.16)
    kettle(e, 23, f - 3, 15, 24, COPPER, CPL, COPPER, ears=1, drop=-6); frog(e, 27, f - 25); z = (np.hypot((X - 23) / 13.6, (Y - f + 22.5) / 3.3) < 1) & (Y > f - 22.6) & (np.abs(X - 27) < 8); e.paint(z, .46, POOL, CUT, line=None); e.dots([(20 + i, f - 21.6) for i in range(0, 14, 2)], POOL[5])
    kettle(e, 70, f + 2, 10.4, 17, SUN, SNL, None, drop=1, belly=.28); z = np.zeros_like(e.a)
    kettle(e, 42, f + 3, 8, 12, ENAM, '24305c', COBALT, drop=0, belly=.02); kettle(e, 97, f + 3, 8.4, 18, CLAY_, CLL, None, drop=-1, belly=.20); kettle(e, 111, f - 3, 5.6, 11, ZINC, ZCL, None, drop=1, belly=0.)
    puddle(e, 24, f + 5, 15, 2.8, 2); puddle(e, 84, f + 6, 9, 2.4, 7); puddle(e, 113, f + 1, 9, 2.2, 4); return e
STRAWB = ['5c3418', '8c5820', 'c08430', 'e4b04c', 'f8d47c', 'fdf0b4', 'fffce4']; SBL = '30180c'
def fbox(at=0):  # the market box by the farm gate: it goes out full and comes back with coins. Two poles to carry it, a slate for the price
    e = Easel(104, 62); f = 54; x0, x1 = 20, 84; X, Y = e.grid(); u = (X - x0) / (x1 - x0)
    [stick(e, [(a, f - 24), (b, f - 25.5)], 2., .1, R=WOODB, line=WBL, ends=(1, 1)) for a, b in ((x0 + 4, 6), (x1 - 4, 98))]
    b = (X > x0 + 2) & (X < x1 - 2) & (Y > f - 40) & (Y < f - 24); e.paint(b & (Y > f - 34), .10, WOODB, CUT, line=None)
    heap(e, [(x0 + 7 + i * 10, f - 36, k) for i, k in enumerate('oamaoc')] + [(x0 + 11 + i * 9.4, f - 31, k) for i, k in enumerate('aocaom')], 4.9); orb(e, x0 + 34, f - 40.5, 4.8, VIO, VL_, .04, 4.6, hi=1, back=1); e.dots([(x0 + 34, f - 45), (x0 + 35, f - 46)], LEAF[2])
    m = (X > x0) & (X < x1) & (Y > f - 27) & (Y < f); k = np.floor((Y - f + 27) / 9).astype(int); q = (Y - f + 27) / 9 - k; own = np.array([.7, .2, .5, .5])[np.clip(k, 0, 3)]; gr = val(e.w, e.h, 1, 7)[np.clip((Y * 1.4).astype(int), 0, e.h - 1), np.clip((X / 6 + k * 9).astype(int), 0, e.w - 1)]; e.paint(m, .58 - .22 * u + .14 * (own - .5) + .14 * (gr - .5) + .12 * (q < .16) - .34 * (q > .88), PINE, CUT, line=None); rim(e, m, PNL)
    for a, l in ((x0 + 2.4, .05), (x1 - 2.4, -.07)): z = (np.abs(X - a) < 3.4) & (Y > f - 30) & (Y < f + 2); e.paint(z, .62 + l - .07 * (X - a), PINE, CUT, line=None); rim(e, z, PNL); nail(e, a, f - 23); nail(e, a, f - 5)
    z = (X > 36) & (X < 68) & (Y > f - 24) & (Y < f - 5); e.paint(z, .58 - .2 * u, WOODB, CUT, line=None); rim(e, z, WBL); z = (X > 38.4) & (X < 65.6) & (Y > f - 21.6) & (Y < f - 7.4); e.paint(z, .30 - .1 * u + .06 * (val(e.w, e.h, 4, 3) - .5), SLATE, CUT, line=None)
    APC = 'e8f0e8'; e.dots([(42 + a, f - 18 + b) for a, b in ((1, 0), (2, 0), (0, 1), (3, 1), (0, 2), (3, 2), (1, 3), (2, 3))] + [(43.5, f - 19)], 'f4a07c'); e.dots([(48 + i, f - 16) for i in (0, 1, 2)], APC); e.dots([(53 + a, f - 18 + b) for a, b in ((1, 0), (2, 0), (0, 1), (3, 1), (0, 2), (3, 2), (1, 3), (2, 3))], 'fcd468'); e.dots([(58 + a, f - 18 + b) for a, b in ((1, 0), (2, 0), (0, 1), (3, 1), (0, 2), (3, 2), (1, 3), (2, 3))], 'fcd468'); e.dots([(43 + i, f - 11) for i in range(18) if i % 5], APC)
    tufts(e, ((x0 + 1, f + 2, 5), (x1 - 1, f + 2, 5), (52, f + 1, 4))); return e
def rattan(at=0):  # the ball they kick at the beach: bands of rattan, over and under, with holes you could put a finger in
    e = Easel(30, 30); c = 14; y = 14; r = 11; X, Y = e.grid(); m = np.hypot(X - c, Y - y) < r; U, V = (X - c) / r, (Y - y) / r; e.paint(m, .66 - .26 * U - .28 * V, STRAWB, CUT, line=None); H = [(0, 0)] + [(.70 * np.cos(a), .70 * np.sin(a)) for a in np.radians(np.arange(5) * 72 - 54)]; R_ = [(1.02 * np.cos(a), 1.02 * np.sin(a)) for a in np.radians(np.arange(5) * 72 - 18)]
    for a, b in H[1:]:  # each band is three strips: two fine lines run along it from hole to hole
        n = np.array([-b, a]) / np.hypot(a, b)
        for k in (-.15, .15): e.dots([(c + r * (a * t + n[0] * k), y + r * (b * t + n[1] * k)) for t in np.linspace(.42, 1.35, 14) if np.hypot(a * t + n[0] * k, b * t + n[1] * k) < .96], STRAWB[2])
    for i_ in range(5):
        (a, b), (p, q) = H[1 + i_], H[1 + (i_ + 1) % 5]
        for k in (.78, 1.16): e.dots([(c + r * k * (a + (p - a) * t), y + r * k * (b + (q - b) * t)) for t in np.linspace(.26, .74, 9) if np.hypot(k * (a + (p - a) * t), k * (b + (q - b) * t)) < .95], STRAWB[2])
    for a, b in H: z = np.hypot(U - a, (V - b)) < (.19 if (a or b) else .22); e.c[z & m] = rgb(STRAWB[0]); e.c[z & m & ~np.roll(z, -1, 0)] = rgb(STRAWB[4])
    rim(e, m, SBL); return e
def towel(R, L, B=CANV, kind=0):  # a towel that somebody has just got up from: stripes, two creases, a fringe at both ends, a rolled one for the head; and what they left on it
    e = Easel(96, 46); X, Y = e.grid(); x0, x1, y0, y1 = 6, 88, 11, 37; sk = (Y - y0) * -.16; u = (X - sk - x0) / (x1 - x0); v = (Y - y0) / (y1 - y0) + .03 * np.sin(X * .16); m = (u > 0) & (u < 1) & (v > 0) & (v < 1); k = np.floor(u * 9); q = u * 9 - k
    cr = .10 * np.sin(u * 9.4 + v * 1.6) - .10 * (np.abs(u - .46 - .05 * np.sin(v * 3)) < .012) - .08 * (np.abs(u - .74 + .04 * v) < .010)
    for s_, C in ((0, R), (1, B)): e.paint(m & (k % 2 == s_), (.56 if s_ == 0 else .78) + cr - .10 * u - .08 * v, C, CUT, line=None)
    e.paint(m & ((v < .10) | (v > .90)), .46 + cr - .1 * u, R, CUT, line=None); rim(e, m, L); b = np.roll(m, 2, 0) & ~m & ~grow1(m); e.c[b] = rgb('8c6c48'); e.a |= b
    for x_, d in ((x0, -1), (x1, 1)): [e.dots([(x_ + sk_ + d * (1 + i), y) for i in range(3)], B[4] if (y % 4) else R[3]) for y in range(y0 + 1, y1, 2) for sk_ in (-(y - y0) * .16,)]
    p = (np.hypot(np.clip(np.abs(Y - 23.4) - 8, 0, None) / 4., (X - 17.5) / 5.6) < 1); cast(e, p, R, by=2, dx=2, dy=1); e.paint(p, .70 - .30 * (X - 17.5) / 5.6 + .0 * Y, B, CUT, line=None); rim(e, p, CVL); z = p & (np.abs((Y - 23.4) % 8 - 4) < 1.2); e.paint(z, .56 - .3 * (X - 17.5) / 5.6, R, CUT, line=None)
    if kind == 0:  # a straw hat with its ribbon
        m = np.hypot((X - 58) / 13, (Y - 22) / 7.4) < 1; cast(e, m, R, by=2, dx=1, dy=2); e.paint(m, .70 - .16 * (X - 58) / 13 - .12 * (((X + Y * 2) % 4) < 1), STRAWB, CUT, line=None); rim(e, m, SBL); m = (np.hypot((X - 57) / 7, (Y - 19) / 6.4) < 1) & (Y < 21 + .03 * (X - 57) ** 2); e.paint(m, .72 - .2 * (X - 57) / 7 - .12 * (((X * 2 + Y) % 4) < 1), STRAWB, CUT, line=None); e.paint(m & (Y > 18.4), .5 - .2 * (X - 57) / 7, APP if R is not APP else COBALT, CUT, line=None); e.c[grow1(m) & ~m & (Y > 12)] = rgb(SBL)
    if kind == 1:  # a book face down, sun glasses
        m = (np.abs(X - 56) < 8) & (np.abs(Y - 23 + .12 * (X - 56)) < 5.6); cast(e, m, R, by=2, dx=1, dy=2); e.paint(m, .56 - .22 * (X - 56) / 8, TEAL, CUT, line=None); z = m & (np.abs(X - 56) < 1); e.paint(z, .76, TEAL, CUT, line=None); z = (np.abs(X - 51) < 2.6) & (np.abs(Y - 22.6) < 1.6); e.c[z] = rgb(CANV[4]); rim(e, m, TL); [(lambda q: (e.paint(q, .2 - .1 * (X - x), IRON, CUT, line=None), rim(e, q, IL), e.dots([(x - 1, 27)], IRON[5])))(np.hypot((X - x) / 3.2, (Y - 28) / 2.5) < 1) for x in (69, 76)]; e.dots([(72, 27), (73, 27)], IL)
    if kind == 2:  # a young coconut with a straw, two sandals beside each other
        orb(e, 57, 21, 6.8, LIMEY, '0e2818', .0, 6.4, hi=1, back=1); z = np.hypot((X - 57) / 4.6, (Y - 16) / 2.1) < 1; e.paint(z, .9, CANV, CUT, line=None); rim(e, z, '0e2818'); bar(e, 58, 16, 61, 8, 1., APP, '38081c')
        for x in (70, 77): m = np.hypot((X - x) / 2.7, (Y - 26) / 5.6) < 1; e.paint(m, .60 - .1 * (X - x), COBALT, CUT, line=None); rim(e, m, '0c1440'); e.dots([(x - 1, 24), (x, 23), (x + 1, 24), (x - 2, 25), (x + 2, 25)], ROSEC[3])
    return e
def mat0(): return towel(APP, '38081c', CANV, 1)
def mat1(): return towel(COBALT, '0c1440', CANV, 0)
def mat2(): return towel(SUN, SNL, CANV, 2)
def quilt(R1, L1, R2, R3, sd=0):  # a quilt of leftover cloth on the grass: every patch is its own little field, the seams are pulled in, one corner is turned over; a fat pillow
    e = Easel(118, 50); X, Y = e.grid(); x0, x1, y0, y1 = 8, 110, 10, 44; g = np.random.default_rng(sd); sk = (Y - y0) * -.12; u = (X - sk - x0) / (x1 - x0); v = (Y - y0) / (y1 - y0) + .025 * np.sin(X * .13 + sd) + .012 * np.sin(X * .4); m = (u > .0) & (u < 1) & (v > 0) & (v < 1); nx, ny = 9, 4; kx, ky = np.floor(u * nx).astype(int), np.floor(v * ny).astype(int); qx, qy = u * nx - kx, v * ny - ky; kind = (kx * 2 + ky * 3 + kx * ky) % 5
    puff = .15 * np.sin(np.clip(qx, 0, 1) * np.pi) ** .6 * np.sin(np.clip(qy, 0, 1) * np.pi) ** .6 - .10; l = puff - .14 * u - .08 * (qx - .5) - .10 * (qy - .5)
    for k, R, b in ((0, R1, .58), (1, CANV, .76), (2, R2, .60), (3, R3, .60), (4, R1, .72)): e.paint(m & (kind == k), b + l, R, CUT, line=None)
    for a in range(nx):  # on the cream ones flowers, on some stripes or dots
        for b in range(ny):
            k = (a * 2 + b * 3 + a * b) % 5; cy = y0 + (b + .5) / ny * (y1 - y0); cx = x0 + (a + .5) / nx * (x1 - x0) - (cy - y0) * .12
            if k == 1: e.dots([(cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)], R1[3]); e.dots([(cx, cy)], SUN[3])
            if k == 2: e.dots([(cx + i, cy + j) for i, j in ((-3, -2), (0, -2), (3, -2), (-2, 1), (1, 1), (-3, 3), (3, 3), (0, 3))], R2[5])
            if k == 4: [e.dots([(cx + i, cy + j) for j in range(-3, 4)], R1[2]) for i in (-3, 0, 3)]
    e.c[m & ((qx < 1.0 / ((x1 - x0) / nx)) | (qy < 1.0 / ((y1 - y0) / ny)))] = (e.c[m & ((qx < 1.0 / ((x1 - x0) / nx)) | (qy < 1.0 / ((y1 - y0) / ny)))] * .74).astype(e.c.dtype)
    ed = m & ((u < .018) | (u > .982) | (v < .07) | (v > .93)); e.paint(ed, .60 - .16 * u, R2, CUT, line=None); rim(e, m, L1); b = np.roll(m, 2, 0) & ~m & ~grow1(m); e.c[b] = rgb('1c3c24'); e.a |= b
    c_ = ((1 - u) * 7 + (1 - v) * 2.6 < 1.2) & (X > x1 - 32); t = (X > x1 - 20) & (X < x1 - 5) & ((1 - u) * 7 + (1 - v) * 2.6 >= 1.2) & (((1 - u) * 7 + (1 - v) * 2.6) < 2.1) & m; e.paint(t, .66 - .1 * (X - x1 + 12) / 8, R3, CUT, line=None); e.a &= ~c_; rim(e, t, L1)
    pq = np.maximum(np.abs((X - 22 - (23 - Y) * .12) / 10.6) * (1 + .10 * np.cos((Y - 23) / 10.6 * 1.5)), np.abs((Y - 23) / 11.6) * (1 + .10 * np.cos((X - 22) / 10.6 * 1.5))); p = pq < 1.02; cast(e, p, R1, by=2, dx=2, dy=2); e.paint(p, .80 - .20 * (X - 23) / 12 - .16 * (Y - 22) / 11 - .10 * (np.hypot((X - 24) / 7, (Y - 23) / 6) < 1), CANV, CUT, line=None); rim(e, p, CVL); z = p & (pq > .88); e.paint(z, .62 - .2 * (X - 23) / 12, R2, CUT, line=None); return e
def quilt0(): return quilt(COBALT, '0c1440', TEAL, VIO, 1)
def quilt1(): return quilt(CARROT, CRL, APP, SUN, 2)
def quilt2(): return quilt(ROSEC, RCL, VIO, SUN, 3)
def quilt3(): return quilt(LIMEY, '0e2818', TEAL, SUN, 4)
def parcel(w, h, R, L, C, seed=0, top_=7):  # something in paper, seen a little from above: its lid, its front, a ribbon both ways and a bow
    e = Easel(w * 2 + 14, h + top_ + 18); f = h + top_ + 13; x = w + 7; X, Y = e.grid(); F = (np.abs(X - x) < w) & (Y > f - h) & (Y < f); T = (np.abs(X - x) < w) & (Y > f - h - top_) & (Y <= f - h)
    pat = (((X - x + 60) % 6 < 1.4) & ((Y + 60) % 6 < 1.4)) if seed == 0 else ((X + Y) % 7 < 2) if seed == 1 else (((X - x + 60) % 8 < 1) | ((Y - f + 60) % 8 < 1)); e.paint(F, .52 - .18 * (X - x) / w - .12 * (Y - f + h) / h, R, CUT, line=None); e.paint(T, .74 - .16 * (X - x) / w, R, CUT, line=None); z = (F | T) & pat; shade(e, z, R, -1) if 0 else e.c.__setitem__(z & F, rgb(R[4])); e.c[z & T] = rgb(R[5])
    rb = (np.abs(X - x + 1) < 2.2) & (F | T) | (np.abs(Y - f + h * .52) < 1.8) & F; e.paint(rb, .60 - .2 * (X - x) / w + .12 * T, C, CUT, line=None); e.c[F & (Y < f - h + 1.2)] = rgb(R[1]); e.c[F & (Y > f - h * .52 + 1.8) & (Y < f - h * .52 + 2.9) & (np.abs(X - x + 1) > 2.2)] = rgb(R[1]); rim(e, F | T, L); bow(e, x - 1, f - h - top_ * .5, .9, C, L, tails=0); return e
def sheet_(k): return ghost_(int(k) // 10, int(k) % 10)
def parcel0(): return parcel(12, 15, CARROT, CRL, APP, 0, 7)
def parcel1(): return parcel(9.5, 21, COBALT, '0c1440', CANV, 1, 6)
def parcel2(): return parcel(15, 11, CANV, CVL, LIMEY, 2, 8)
SHEET = ['5c5080', '8c84b0', 'b8b4d4', 'dcdcec', 'f2f2f8', 'ffffff', 'ffffff']; SHL = '2c2448'
def ghost_(d=0, fr=0):  # somebody in a bed sheet: two holes cut with kitchen scissors, a patch, and shoes that give it away
    e = Easel(48, 92); f = 86; c = 24; X, Y = e.grid(); s = (1 if fr else -1); t = np.clip((Y - f + 80) / 76, 0, 1); hw = np.where(t < .24, 11.6 * np.sqrt(np.clip(1 - (1 - t / .24) ** 2, 0, 1)) + .6, 11.8 + 4.2 * np.clip((t - .24) / .76, 0, 1) ** .9); sw = s * 1.2 * np.clip(t - .5, 0, 1); q = (X - c - sw) / np.maximum(hw, 1)
    for a, up in ((-4.4, fr), (4.4, 1 - fr)): z = (np.abs(X - c - a) < 3.6) & (Y > f - 7 - up * 1.6) & (Y < f - up * 1.6); e.paint(z, .5 - .1 * (X - c - a), OAK, CUT, line=None); rim(e, z, OL)
    hem = f - 4.4 - 1.6 * np.sin(q * 6.5 + (1.4 if fr else 0)) - .8 * np.sin(q * 13); m = (np.abs(q) < 1) & (Y > f - 80) & (Y < hem); k = np.sin(q * 6.5 + .5 * np.sin(t * 5 + s)); e.paint(m, .76 - .26 * q - .10 * q * q + .15 * k * np.clip(t * 1.6 - .36, 0, 1) - .14 * (t > .93) - .12 * (np.abs(t - .30) < .03) * (np.abs(q) > .5), SHEET, CUT, line=None); rim(e, m, SHL)
    if d != 3:
        if d == 0: L = ((-4.6, 3.1, 4.2), (4.8, 2.7, 3.6))
        else: L = ((-7.2 if d == 1 else 7.2, 2.4, 4.),)
        for a, w_, h_ in L: z = np.hypot((X - c - a) / w_, (Y - f + 61) / h_) < 1; e.c[z] = rgb('1c1630'); rim(e, z, SHEET[1]); e.dots([(c + a - 1, f - 63), (c + a, f - 63), (c + a - 1, f - 62)], 'ffffff')
    if d in (0, 3): px_, py_ = (c + 5, f - 28) if d == 0 else (c - 5, f - 36); z = (np.abs(X - px_) < 4.4) & (np.abs(Y - py_) < 4.4); e.paint(z, .6 - .05 * (X - px_), ROSEC if d == 0 else COBALT, CUT, line=None); e.c[z & (((X - px_ + 20) % 3 < 1) & ((Y - py_ + 20) % 3 < 1))] = rgb('ffffff'); e.dots([(px_ + i, py_ + j) for i in range(-5, 6, 2) for j in (-5, 5)] + [(px_ + j, py_ + i) for i in range(-5, 6, 2) for j in (-5, 5)], SHL)
    return e
def ballot(at=0):  # the ballot box: oak with a brass lock, one paper half in, a pencil on a string so that nobody takes it home
    e = Easel(140, 102); f = 94; x0, x1 = 12, 128; c = 70; X, Y = e.grid(); u = (X - x0) / (x1 - x0)
    for x in (22, 118): m = (np.abs(X - x) < 3.2) & (Y > f - 14) & (Y < f); e.paint(m, .40 - .09 * (X - x), OAK, CUT, line=None); rim(e, m, OL)
    t = (X > x0) & (X < x1) & (Y > f - 46) & (Y < f - 30); e.paint(t, .74 - .18 * u - .06 * (Y > f - 34), TEAL, CUT, line=None); rim(e, t, TL); velvet(e, x0, x1, f - 31, f - 7, TEAL, TL, 9, 6, l=.02, fr=CANV, frl=CVL)
    m = np.hypot((X - c) / 11.4, (Y - f + 20) / 9.6) < 1; e.paint(m, .84 - .1 * (X - c) / 11, CANV, CUT, line=None); rim(e, m, TL)  # a round badge with a tick
    for P in ([(c - 5.4, f - 20), (c - 1.6, f - 15.6)], [(c - 1.6, f - 15.6), (c + 6, f - 25.4)]): arm(e, P, 1.5, 1.5, APP, '38081c', .0)
    b0, b1, bt, bb = c - 21, c + 21, f - 80, f - 36; B = (X > b0) & (X < b1) & (Y > bt + 8) & (Y < bb); q = (X - b0) / 8.4; k = np.floor(q).astype(int); gr = val(e.w, e.h, 1, 5)[np.clip((Y / 6 + k * 7).astype(int), 0, e.h - 1), np.clip((X * 1.3).astype(int), 0, e.w - 1)]; e.paint(B, .54 - .24 * (X - b0) / 42 + .16 * (gr - .5) + .1 * (np.array([.5, .1, .8, .3, .6, .4])[np.clip(k, 0, 5)] - .5) - .24 * ((q - k) < .12), OAK, CUT, line=None); rim(e, B, OL)
    L = (X > b0 - 2.5) & (X < b1 + 2.5) & (Y > bt) & (Y < bt + 10); e.paint(L, .80 - .2 * (X - b0) / 42 - .30 * (Y > bt + 6.4), OAK, CUT, line=None); rim(e, L, OL); z = (np.abs(X - c) < 11) & (np.abs(Y - bt - 3.2) < 1.3); e.c[z] = rgb(OL)
    p = (np.abs(X - c - 1) < 7.5) & (Y > bt - 9 + .10 * (X - c)) & (Y < bt + 3.4); e.paint(p, .84 - .12 * (X - c) / 7, CANV, CUT, line=None); rim(e, p, CVL); [e.dots([(c - 3 + i, bt - 5 + j * 3) for i in range(7 - j * 2)], CANV[1]) for j in (0, 1)]
    for a in (b0 + 3.4, b1 - 3.4): z = (np.abs(X - a) < 2.6) & (Y > bt + 10) & (Y < bb); e.paint(z, .58 - .08 * (X - a) - .12 * (a > c), BRASS, CUT, line=None); rim(e, z, BRL); [e.dots([(a, bt + 14 + i * 8)], BRL) for i in range(4)]
    z = np.hypot((X - c) / 6, (Y - bt - 24) / 7) < 1; e.paint(z, .62 - .1 * (X - c) / 3, BRASS, CUT, line=None); rim(e, z, BRL); e.dots([(c - 1, bt + 22), (c, bt + 22), (c - 1, bt + 23), (c, bt + 23), (c - .5, bt + 24), (c - .5, bt + 25), (c - .5, bt + 26)], BRL)
    for i in range(4): m = (np.abs(X - 30 - (i % 2)) < 9) & (np.abs(Y - f + 38 + i * 2) < 1.6); e.paint(m, .80 - .1 * (X - 30) / 9 - .2 * (Y > f - 38 - i * 2 + .6), CANV, CUT, line=None); rim(e, m, CVL)
    e.dots([(25 + i, f - 45.5) for i in range(8)], CANV[1]); bar(e, 42, f - 36, 33, f - 47, 1.3, SUN, SNL); e.dots([(42, f - 36), (43, f - 35)], OL); C = curve([(33, f - 47), (22, f - 52), (16, f - 42), (18, f - 32)], 40); e.dots(C, CARROT[1])
    orb(e, 104, f - 39, 6, BRASS, BRL, .04, 5.4, hi=1, back=1); z = (np.abs(X - 104) < 7.6) & (np.abs(Y - f + 35.4) < 1.6); e.paint(z, .56 - .04 * (X - 104), BRASS, CUT, line=None); rim(e, z, BRL); orb(e, 104, f - 45.6, 1.9, BRASS, BRL, .1, 1.9, hi=0, back=0); posy(e, 120, f - 35); return e
def spadepost(at=0):  # the spade that started it, stuck into a stone with a brass plate, and somebody puts fresh flowers there every week
    e = Easel(66, 104); f = 94; c = 33; X, Y = e.grid()
    for a, b, y0, y1, sd in ((20, 20, f - 12, f, 3), (15, 15, f - 24, f - 11, 5)): m = (np.abs(X - c) < a) & (Y > y0) & (Y < y1); n = val(e.w, e.h, 3, sd); q = ((X - c + 40 + (sd == 5) * 7) % 14) / 14; e.paint(m, .58 - .24 * (X - c) / a + .2 * (n - .5) + .14 * (Y < y0 + 2.4) - .18 * (q < .08), GREY, CUT, line=None); rim(e, m, GL)
    m = (np.abs(X - c) < 10) & (Y > f - 22) & (Y < f - 13.4); e.paint(m, .58 - .02 * (X - c), BRASS, CUT, line=None); rim(e, m, BRL); [e.dots([(c - 7 + i, f - 20 + j * 3) for i in range(14 - j * 4) if (i + j) % 5], BRL) for j in (0, 1)]
    z = np.hypot((X - c) / 9, (Y - f + 24) / 2) < 1; e.c[z] = rgb(GL); t = (Y - f + 47) / 23; hw = 10.6 - 1.4 * (t < .07) - 5.4 * np.clip(t, 0, 1) ** 2.4; m = (np.abs(X - c) < hw) & (t > 0) & (t < 1); v = (X - c) / 10; e.paint(m, .60 - .30 * v + .22 * (np.abs(v + .62) < .12) - .14 * (np.abs(v - .16) < .10) + .12 * (np.abs(v) < .08) - .10 * (t > .8), ZINC, CUT, line=None); rim(e, m, ZCL); z = (t > 0) & (t < .1) & (np.abs(X - c) < 9) & (np.abs(X - c) > 4); e.c[z] = rgb(ZINC[6]); [e.dots([(c + a, f - 32 + i) for i in range(3)], RUST[3]) for a in (5, 6)]
    z = (np.abs(X - c) < 3.4 - 1.2 * np.clip((Y - f + 44) / 10, 0, 1) * 1.6) & (Y > f - 56) & (Y < f - 36); e.paint(z, .44 - .10 * (X - c), ZINC, CUT, line=None); rim(e, z, ZCL); nail(e, c, f - 50); nail(e, c, f - 44)
    m = (np.abs(X - c) < 2.4) & (Y > f - 84) & (Y < f - 55); e.paint(m, .60 - .14 * (X - c), OAK, CUT, line=None); rim(e, m, OL); m = (np.abs(X - c) < 8.6) & (np.abs(Y - f + 86) < 2.5); e.paint(m, .66 - .03 * (X - c) - .06 * (Y - f + 86), OAK, CUT, line=None); rim(e, m, OL); bow(e, c, f - 66, 1.35)
    for x, y, R in ((15, f - 3, SUN), (20, f - 6, ROSEC), (47, f - 6, CANV), (52, f - 3, ROSEC), (43, f - 2, SUN)):
        [lf(e, x, y + 2, 7, 1.9, a, .0, LEAF, LL, None, .2, .5, .6, 0) for a in (-150, -30, 20, 160)]; M = np.zeros_like(e.a); [M.__ior__(np.hypot(X - x - 2.3 * np.cos(a), Y - y - 2.1 * np.sin(a)) < 1.7) for a in np.arange(5) * 1.257 - 1.57]; e.paint(M, .66 - .08 * (X - x), R, CUT, line=None); rim(e, M, '241420'); e.dots([(x, y), (x + 1, y)], SUN[2] if R is not SUN else CARROT[1])
    return e
def mayordesk(at=0):  # the mayor's desk: green leather, brass knobs, a lamp with a glass shade, and a banana for later
    e = Easel(146, 104); f = 96; x0, x1 = 10, 134; X, Y = e.grid(); u = (X - x0) / (x1 - x0)
    m = (X > x0 + 40) & (X < x1 - 40) & (Y > f - 46) & (Y < f - 6); e.paint(m, .14 - .05 * u, OAK, CUT, line=None)
    for a, b in ((x0 + 3, x0 + 42), (x1 - 42, x1 - 3)):
        m = (X > a) & (X < b) & (Y > f - 46) & (Y < f); n = val(e.w, e.h, 1, 9)[np.clip((Y * 1.2).astype(int), 0, e.h - 1), np.clip((X / 7).astype(int), 0, e.w - 1)]; e.paint(m, .42 - .16 * u + .12 * (n - .5), OAK, CUT, line=None); rim(e, m, OL)
        for i in range(3): y = f - 43 + i * 13.6; z = (X > a + 3) & (X < b - 3) & (Y > y) & (Y < y + 11.4); e.paint(z, .58 - .2 * (X - a) / 39 + .12 * (n - .5) + .14 * (Y < y + 1.6) - .16 * (Y > y + 9.6), OAK, CUT, line=None); e.c[grow1(z) & ~z & m] = rgb(OAK[0]); k = np.hypot((X - (a + b) / 2) / 3.4, (Y - y - 5.6) / 2) < 1; e.paint(k, .62 - .1 * (X - (a + b) / 2), BRASS, CUT, line=None); rim(e, k, OAK[0])
    t = (X > x0 - 3) & (X < x1 + 3) & (Y > f - 62) & (Y < f - 44); e.paint(t, .66 - .2 * u - .22 * (Y > f - 48.6), OAK, CUT, line=None); rim(e, t, OL); z = (X > x0 + 3) & (X < x1 - 3) & (Y > f - 60) & (Y < f - 50); e.paint(z, .50 - .18 * u, GREENP, CUT, line=None); ed = z & ~((X > x0 + 5) & (X < x1 - 5) & (Y > f - 58.6) & (Y < f - 51.4)); e.c[ed] = rgb(SUN[2])
    for i in range(7): m = (np.abs(X - 24 - (i % 2) * 1.4 + (i % 3)) < 9) & (np.abs(Y - f + 52 + i * 2.2) < 1.7); e.paint(m, .80 - .1 * (X - 24) / 9 - .2 * (Y > f - 52 - i * 2.2 + .7), CANV, CUT, line=None); rim(e, m, CVL)
    bar(e, 50, f - 53, 50, f - 72, 1.4, BRASS, BRL); z = np.hypot((X - 50) / 6, (Y - f + 53) / 2) < 1; e.paint(z, .6 - .1 * (X - 50), BRASS, CUT, line=None); rim(e, z, BRL); m = (Y > f - 84) & (Y < f - 72) & (np.abs(X - 50) < 6 + 7 * np.clip((Y - f + 84) / 12, 0, 1) ** 1.4); e.paint(m, .58 - .24 * (X - 50) / 12 + .2 * (Y > f - 74), TEAL, CUT, line=None); rim(e, m, TL); e.dots([(50 - 2 + i, f - 86) for i in range(4)], SUN[3])
    p = (np.abs(X - 74 + .3 * (Y - f + 55)) < 9) & (np.abs(Y - f + 55) < 3.4); e.paint(p, .86 - .01 * (X - 74), CANV, CUT, line=None); rim(e, p, CVL); [e.dots([(69 + i + j * .3, f - 57 + j * 2) for i in range(10 - j * 2)], CANV[1]) for j in range(3)]
    m = np.hypot((X - 93) / 4.4, (Y - f + 55.4) / 3.8) < 1; e.paint(m, .46 - .1 * (X - 93), COBALT, CUT, line=None); rim(e, m, '0c1440'); lf(e, 93, f - 58, 19, 3.2, -62, .1, CANV, CVL, None, .25, .5, .6, 1); [lf(e, 112, f - 53, 15, 2.8, a, l, SUN, SNL, None, -.5, .6, .5, 0) for a, l in ((-166, .04), (-150, -.02))]; e.dots([(112, f - 54), (113, f - 54), (113, f - 55)], SNL); z = (np.abs(X - 122) < 4.4) & (Y > f - 62) & (Y < f - 52); e.paint(z, .64 - .07 * (X - 122), CANV, CUT, line=None); rim(e, z, CVL); e.c[z & (Y < f - 60)] = rgb(OAK[1]); z = z & (np.abs(Y - f + 56) < 1); e.c[z] = rgb(APP[2]); return e
LB = [[34 - 86, -73, 0, 96], [138 - 86, -73, 0, 96], [0, -30, 0, 60]]; NIGHT = {'booth': (prizebooth_night, LB), 'booth_2': (prizebooth_night, LB), 'booth_3': (prizebooth_night, LB)}
