# Chest, campfire, two sprinklers, beehive, shipping box
from bits import *
def chest():  # a travelling chest with a round lid, worn brass at its corners, and a lock somebody polishes
    e = Easel(52, 52); c, f = 26, 47; X, Y = e.grid(); x0, x1 = c - 18, c + 18; boards(e, x0, f - 18, x1, f - 1, 3, OAK, OL, 1, -.05, 3)
    # the lid swells in the middle and falls off at both ends
    up = f - 33 + .055 * (X - c) ** 2 * (.35 + .02 * np.abs(X - c)) * .5; lid = (X > x0 - 1.4) & (X < x1 + 1.4) & (Y < f - 17) & (Y > up); t = np.clip((Y - up) / (f - 17 - up), 0, 1); cast(e, lid, OAK, by=2); e.paint(lid, .96 - .50 * t - .010 * (X - c) + .04 * np.sin(X * .6 + Y) - .07 * (np.abs(X - c) > 15), OAK, CU, line=OL); inn = lid & ~ring(lid)
    for k in (.34, .66): g = [(x, f - 33 + .055 * (x - c) ** 2 * (.35 + .02 * abs(x - c)) * .5 * (1 - k) + 16 * k) for x in np.arange(x0, x1 + 1)]; grain(e, g, OAK, -2, inn); grain(e, [(x, y - 1) for x, y in g if (x * 7 % 13) < 9], OAK, 1, inn)
    for a, y, n in ((-9, 2.4, 9), (2, 3.4, 8), (-6, 8, 7), (4, 7.4, 5), (-7, 13, 12)): grain(e, [(c + a + k, f - 32 + y + (k > n * .6)) for k in range(n)], OAK, -1, inn)
    e.dots([(c - 5, f - 25), (c - 4, f - 25), (c - 4, f - 24)], OAK[1]); e.dots([(c + 6, f - 6), (c + 7, f - 6), (c + 6, f - 5)], OAK[0])  # two knots
    for s in (-1, 1):
        x = c + s * 11.5; k = (np.abs(X - x) < 2.7) & (Y > up - .8) & (Y < f - 17); e.paint(k, .92 - .42 * t - .07 * (X - x), BRASS, CU, line=BRL); e.dots([(x - .5, f - 28), (x - .5, f - 21)], BRASS[6]); e.dots([(x + .5, f - 27), (x + .5, f - 20)], BRASS[1])
        k = (np.abs(X - x) < 2.7) & (Y > f - 17) & (Y < f - .2); e.paint(k, .56 - .07 * (X - x) - .012 * (Y - f + 9), BRASS, CU, line=BRL); e.dots([(x - .5, f - 13), (x - .5, f - 5)], BRASS[5]); e.dots([(x + .5, f - 12), (x + .5, f - 4)], BRASS[0])
        q = (X - c) * s; k = (q > 13.4) & (q < 19.6) & (Y > f - 7) & (Y < f + 1.4) & (q - 13 + (Y - f + 7) * 1.15 > 4.4) & ~((q > 18.6) & (Y > f + .4)); e.paint(k, .62 - .10 * s - .03 * (Y - f + 3), BRASS, CU, line=BRL); e.dots([(c + s * 16.5, f - 3)], BRASS[6]); e.dots([(c + s * 16.5 + 1, f - 2)], BRASS[1])
    box(e, x0 - 1.6, f - 19, x1 + 1.6, f - 16, lambda X, Y: .68 - .012 * (X - c), OAK, OL)
    k = (np.abs(X - c) < 5) & (Y > f - 22.5) & (Y < f - 9.5) & (np.abs(X - c) + np.clip(Y - f + 14, 0, 9) * 1.1 < 6.4) & ~((np.abs(X - c) > 4) & (Y < f - 21.5)); cast(e, k, OAK, by=2); e.paint(k, .78 - .055 * (X - c) - .03 * (Y - f + 16), BRASS, CU, line=BRL); e.dots([(c - 1, f - 17), (c, f - 17), (c - 1, f - 16), (c, f - 16), (c - .5, f - 15), (c - .5, f - 14)], BRL); e.dots([(c - 3, f - 21), (c - 2, f - 21), (c - 3, f - 20)], BRASS[6])
    tuft(e, c - 22, f + 2, (2, 4, 3)); tuft(e, c + 17, f + 2, (3, 5, 2)); return e
def blaze(e, c, y, T, v, line='5c0c24'):  # one fire out of several tongues (x, height, width, lean): one outline round all, hottest low in the middle
    X, Y = e.grid(); heat = np.full(X.shape, -1.)
    for i, (x, h, w, ln) in enumerate(T):
        t = np.clip((y - Y) / h, 0, 1); mid = c + x + ln * t ** 1.5 + np.sin(t * 4.6 + v * 2.1 + i * 1.7) * 1.5 * t; r = w * np.sin(np.pi * np.clip(t * .80 + .22, 0, 1)) ** 1.15; q = np.abs(X - mid) / np.maximum(r, .5); k = (Y < y) & (Y > y - h) & (q < 1); heat = np.where(k, np.maximum(heat, 1.06 - .60 * q - .62 * t * h / 30), heat)
    e.paint(heat > -1, heat + .05 * np.sin(Y * 1.3 + X * .9 + v), FIRE, [.14, .28, .44, .60, .78, .95], line=line)
def fire(v=0):  # stones somebody carried up from the creek, four logs leaning together. Three pictures of the flame
    e = Easel(56, 64); c, f = 28, 57; X, Y = e.grid(); ash = ((X - c) / 17) ** 2 + ((Y - f + 7) / 6.4) ** 2 < 1; e.paint(ash, .5 - .03 * (Y - f + 7) + .1 * np.sin(X * 1.3) * np.sin(Y * 1.7), ['1c141c', '30242c', '4c3c40', '70605c'], [.36, .52, .68]); back = [(-14.5, -9.5, 5, 4), (-6.4, -13, 5.2, 3.5), (3.2, -12.6, 4.6, 4.1), (12.8, -10.4, 5.3, 3.5)]
    for i, (x, y, a, b) in enumerate(back): stones(e, [(c + x - a, f + y - b, c + x + a, f + y + b, -.10 - .03 * (i % 2), 2.6)])
    def log(a, b, w, l, far=0):  # lies from a (near us, we see its cut end) to b
        m, N = round_(e, limb((c + a[0], f + a[1], 2), (c + b[0], f + b[1], 0), w, w - .7), OAK, OL, l, None, 2); inn = m & ~ring(m); d = np.array(b) - a
        for o, p, q in ((-.6, .2, .55), (.8, .4, .75)): grain(e, [(c + a[0] + d[0] * k, f + a[1] + d[1] * k + o) for k in np.linspace(p, q, 14)], OAK, -1, inn)
        k = inn & (np.hypot(X - c - b[0], Y - f - b[1]) < 6); e.paint(k & (np.sin(X * 1.9 + Y * 2.3 + v * 2) > -.3), .35 + .4 * (np.sin(X * 2.9 - Y * 1.3 + v * 2.2) > .2) + 0 * X, ['3c1018', 'b4301c', 'fc9434'], [.3, .7])
        if not far: o = ((X - c - a[0]) / (w - .1)) ** 2 + ((Y - f - a[1]) / (w + .2)) ** 2; e.paint(o < 1, .82 - .34 * ((o > .22) & (o < .5)) - .04 * (X - c - a[0]), END, line=OL)
    log((-8, -11), (4, -9), 2.5, -.2, 1); log((9, -12), (-3, -9), 2.5, -.24, 1)
    blaze(e, c, f - 6, (((0, 33, 7.6, 1), (-6, 17, 4.4, -2), (6.4, 21, 4.6, 2.4)), ((.6, 31, 7.4, -2), (-6.2, 22, 4.6, -1), (6, 15, 4.4, 2.6)), ((-.6, 34, 7.2, 2.6), (-6, 14, 4.2, -2.6), (5.8, 24, 4.8, 0)))[v], v)
    log((-13.4, -4.6), (1, -11), 3.1, .02); log((13.6, -5), (1, -9.4), 2.9, -.06)
    for i, (x, y, a, b) in enumerate(((-19, -4.6, 4.8, 4), (-11, -.6, 5.4, 4.6), (-1.6, 1, 5, 3.8), (7.6, .4, 5.4, 4.3), (17.4, -3, 5.6, 4.9))):
        stones(e, [(c + x - a, f + y - b, c + x + a, f + y + b, .04 - .03 * (i % 3), 2.7)]); n = int(a) - 1; e.dots([(c + x + k, f + y - b + 1 + (abs(k) > 2)) for k in range(-n + (i == 4), n - (i == 0))], 'fcd098'); e.dots([(c + x + k + (1 if x < 0 else -1), f + y - b + 2) for k in range(-1, 2)], 'e8a880')  # the fire shines on their edges
    for a, b in (((-5, 37), (8, 31), (-11, 24)), ((6, 38), (-9, 30), (12, 22)), ((2, 41), (-7, 33), (9, 27)))[v]: e.dots([(c + a, f - 4 - b)], FIRE[4]); e.dots([(c + a, f - 3 - b)], FIRE[2])
    tuft(e, c - 26, f + 2, (3, 5, 3)); tuft(e, c + 20, f + 4, (4, 6, 3)); return e
TIN = ['14303c', '24505c', '3c7c80', '64a8a0', '98d0bc', 'd0f0d8', 'f8fff4']; TNL = '0c1c28'
def hose(e, P, R=('5c1c1c', 'a83c28', 'e0703c', 'fcb070'), line='30101c'):
    e.dots([(x + a, y + b) for x, y in P for a in (-1, 0, 1, 2) for b in (-1, 0, 1, 2)], line); e.dots([(x + 1, y + 1) for x, y in P] + [(x, y + 1) for x, y in P], R[1]); e.dots([(x + 1, y) for x, y in P] + [(x, y) for x, y in P], R[2]); e.dots([p for i, p in enumerate(P) if i % 11 < 6], R[3])
def sprink1():  # an old tin watering can, nailed to a post and never turned off. It drips from everywhere, and that is the idea
    e = Easel(56, 56); c, f = 26, 50; X, Y = e.grid(); hose(e, curve([(c + 1, f - 15), (c + 7, f - 13), (c + 9, f - 6), (c + 12, f - 1), (c + 17, f - 1), (c + 18, f - 4), (c + 14, f - 6), (c + 10, f - 3), (c + 12, f + 1), (c + 20, f + 2)], 160))
    m = (np.abs(X - c) < 3.1 + .5 * (Y > f - 6)) & (Y > f - 27) & (Y < f - .2 * np.abs(X - c)); cast(e, m, OAK, by=2); e.paint(m, .62 - .11 * (X - c) + .05 * np.sin(Y * .5) - .1 * np.clip((Y - f + 6) / 6, 0, 1), LOG, CU, line=LL); inn = m & ~ring(m); grain(e, [(c - 1 + (k > 6), f - 21 + k) for k in range(13)], LOG, -1, inn); grain(e, [(c + 1, f - 12 + k) for k in range(8)], LOG, -1, inn)
    strap(e, c - 4.4, f - 18, c + 4.4, f - 14, IRON, IL)
    # the handle behind, the spout to the right, then the belly
    q = curve([(c - 5, f - 42), (c - 13, f - 44), (c - 15, f - 36), (c - 7, f - 29)], 60); e.dots([(x + a, y + b) for x, y in q for a in (-1, 0, 1, 2) for b in (-1, 0, 1, 2)], TNL); e.dots([(x + a, y + b) for x, y in q for a in (0, 1) for b in (0, 1)], TIN[2]); e.dots(q, TIN[4])
    m, N = round_(e, limb((c + 5, f - 29, 0), (c + 16, f - 40, 0), 3.2, 2), TIN, TNL, -.02, None, 2)
    stamp(e, c + 18, f - 42, ['.kkk.....', 'kwwakk...', 'kwowaak..', '.kaaoabk.', '..kwaabbk', '...kaobbk', '....kbbck', '.....kkk.'], {'k': BRL, 'w': BRASS[6], 'a': BRASS[5], 'b': BRASS[4], 'c': BRASS[2], 'o': BRASS[0]})  # the rose, with its holes
    t = (f - 26 - Y) / 16; m = (t > 0) & (t < 1) & (np.abs(X - c) < 8.8 - 1.6 * t); cast(e, m, OAK, by=2); e.paint(m, .72 - .058 * (X - c) - .08 * (t < .18) + .04 * np.sin(X * .7 + Y * .5), TIN, CU, line=TNL); inn = m & ~ring(m)
    for y in (f - 30, f - 38): grain(e, [(x, y) for x in np.arange(c - 9, c + 9)], TIN, -2, inn); grain(e, [(x, y - 1) for x in np.arange(c - 9, c + 3)], TIN, 1, inn)
    o = ((X - c) / 7.4) ** 2 + ((Y - f + 42) / 2.7) ** 2; e.paint(o < 1, .78 - .04 * (X - c), TIN, CU, line=TNL); e.paint(o < .55, .5 + .10 * (Y - f + 42), ['143c5c', '2c7cac', '7cd0e8'], [.42, .58]); e.dots([(c - 3, f - 43), (c - 2, f - 43)], 'f4fffc')
    stamp(e, c - 1, f - 34, ['.w.w.', 'wrwrw', '.wyw.', 'wrwrw', '.w.w.'], {'w': 'fff8ec', 'r': 'f48c8c', 'y': 'fccc3c'})  # somebody painted a flower on it
    for x, y in ((6, -33), (5, -32), (6, -29)): e.dots([(c + x, f + y)], 'b0602c')  # rust
    tuft(e, c - 9, f + 1, (3, 6, 4, 2)); tuft(e, c - 2, f + 2, (3, 4)); return e
def sprink2():  # the good one: a low brass column with a glass to see the water, two arms, and a fat fish on top
    e = Easel(56, 60); c, f = 28, 54; X, Y = e.grid(); stones(e, [(c - 12, f - 7.4, c + 12, f + 1, .02, 3.8)]); lift(e, [(c - 9 + k, f - 6) for k in range(10)], STONE, 1); tuft(e, c + 3, f - 6, (2, 3))
    for s in (-1, 1):  # the arms go down first, then up, and each ends in a cup that throws the water out
        q = curve([(c, f - 23), (c + s * 8, f - 15), (c + s * 17, f - 17), (c + s * 17, f - 28)], 90); e.dots([(x + a, y + b) for x, y in q for a in (-1, 0, 1, 2) for b in (-1, 0, 1, 2)], BRL); e.dots([(x + a, y + b) for x, y in q for a in (0, 1) for b in (0, 1)], BRASS[2]); e.dots(q, BRASS[5 if s < 0 else 4])
        stamp(e, c + s * 17 + .5, f - 30, ['.kkkkkkk.', 'kwsSsSsck', 'kwaabbbck', '.kwabbck.', '..kkkkk..', '...kak...'], {'k': BRL, 'w': BRASS[6], 'a': BRASS[5], 'b': BRASS[4], 'c': BRASS[2], 's': '4cb0d8', 'S': 'd4f8fc'})
    m = (np.abs(X - c) < 3.6 + 2.6 * np.clip((Y - f + 10) / 4, 0, 1) + 1.2 * np.clip((f - 29 - Y) / 3, 0, 1)) & (Y > f - 34) & (Y < f - 4); cast(e, m, STONE, by=2); e.paint(m, .66 - .10 * (X - c), BRASS, CU, line=BRL)
    k = (np.abs(X - c) < 2.6) & (Y > f - 21) & (Y < f - 11); e.paint(k, .62 - .14 * (X - c) + .9 * (Y < f - 17.5), ['18486c', '2474a4', '40a4cc', '88dce8', 'dcfcf8'], [.28, .46, .66, .96], line=BRL); e.dots([(c - 2, f - 14), (c, f - 15)], 'ecfffc')
    for y, w in ((f - 9.4, 5.6), (f - 23.6, 5.2)): box(e, c - w, y - 1.8, c + w, y + 1.8, lambda X, Y: .78 - .06 * (X - c), BRASS, BRL); e.dots([(c - 3, y - .5)], BRASS[6])
    box(e, c - 6.4, f - 36, c + 6.4, f - 32.4, lambda X, Y: .80 - .05 * (X - c), BRASS, BRL)
    stamp(e, c + 1, f - 41.5, ['........kk....kkk', '.......kabk..kwak', '......kaabk.kwabk', '...kkkkkkkkkkabk.', '.kkwwwwaabbkkabk.', 'kwwwwwaabdbbbbkak', 'kwkkwwadabdbbkkbk', 'pwkkwaaabdbck.kkk', 'kkwwwadabbdck....', '.kaaaaabdbck.....', '..kkabbbcckk.....', '....kkkkkk.......'], {'k': '340f14', 'w': 'feeab0', 'a': 'fcc468', 'b': 'f0943c', 'c': 'c8642c', 'd': 'd87430', 'p': 'f8a8a0'}); e.dots([(c - 6, f - 42)], 'ffffff')
    tuft(e, c - 16, f + 2, (3, 5, 3)); tuft(e, c + 10, f + 2, (4, 7, 4)); return e
HONEY = ['8c3c0c', 'c86c10', 'f09c1c', 'fcc840', 'feec90', 'fffce0']
def hive():  # three boxes that somebody painted with what was left in the tins
    e = Easel(60, 76); c, f = 30, 70; X, Y = e.grid()
    for s in (-1, 1): leg(e, c + s * 12, f - 10, f, 2.6, OAK, OL)
    boards(e, c - 18, f - 13, c + 18, f - 8, 1, OAK, OL, 1, .06, 2); SKY = ['20406c', '3468a0', '5494c4', '84c0dc', 'b8e4ec', 'e8fcf8']; CRM = ['84503c', 'b88454', 'e0b87c', 'f6dca8', 'fef4d4', 'fffdf0']; PNK = ['802c4c', 'b44c64', 'dc7c84', 'f4b0a8', 'fcdcd0', 'fff4ec']; C6 = [.2, .36, .52, .68, .84]
    for i, (y, h, R, ln, d) in enumerate(((f - 26, 14, CRM, '4c2428', 0), (f - 39, 14, SKY, '142448', 1), (f - 50, 12, PNK, '481830', -1))):
        m = (X > c - 15.5 + d) & (X < c + 15.5 + d) & (Y > y) & (Y < y + h); cast(e, m, OAK, by=2); e.paint(m, .66 - .016 * (X - c) - .10 * (Y - y) / h + .05 * np.sin(X * .5 + i) - .14 * (X > c + 11), R, C6, line=ln); inn = m & ~ring(m); grain(e, [(c - 12 + k, y + 5) for k in range(9 + i * 2)], R, -1, inn); grain(e, [(c + 1 + k, y + 9) for k in range(8)], R, -1, inn); grain(e, [(x, y + 1.6) for x in np.arange(c - 14, c + 14)], R, 1, inn)
        k = (np.abs(X - c - d) < 4) & (np.abs(Y - y - 5.4) < 1.8) if i else None
        if i: e.paint(k, .3 + .2 * (Y > y + 5), R, C6, line=ln)
        for s in (-1, 1): e.dots([(c + d + s * 13.5, y + 3), (c + d + s * 13.5, y + h - 4)], ln)
    k = (np.abs(X - c) < 7) & (Y > f - 17.6) & (Y < f - 12.6 + 0); k = ((X - c) / 7.4) ** 2 + ((Y - f + 13) / 5.4) ** 2 < 1; k &= Y < f - 13; e.paint(k, .2 + 0 * X, ['24101c', '481c20'], [.5], line='4c2428'); box(e, c - 10, f - 14, c + 10, f - 11, lambda X, Y: .74 - .01 * (X - c), OAK, OL)
    # honey wells out of the seam between two boxes: a lip along the edge, drops of their own length that grow fat at the end
    hc = {'k': HONEY[0], 'h': HONEY[5], 'w': HONEY[4], 'a': HONEY[3], 'b': HONEY[2], 'c': HONEY[1]}
    stamp(e, c - 9, f - 34.5, ['kwhhwwaawwak', 'kawwaaaawaabk', 'kaaakkaakkaak', 'khaak.kk.khak', 'kwaak....kabk', 'kaabk....kbbk', 'kaabk.....kk.', 'kabbk........', '.kbk.........', '..k..........'], hc)
    stamp(e, c + 11.5, f - 35.5, ['kwhhwaaak', 'kaawaaabk', '.kkabkaak', '...kkkhak', '.....kwbk', '.....kabk', '.....kbbk', '......kk.'], hc)
    roof = (Y > f - 60) & (Y < f - 48) & (np.abs(X - c) < 15 + (Y - f + 60) * .46); t = (Y - f + 60) / 12; cast(e, roof, PNK, by=2, dy=3); e.paint(roof, .84 - .30 * t - .012 * (X - c) + .05 * np.sin(X * .9 + Y * .4) - .2 * (Y > f - 50.6), TEAL, CU, line=TL); inn = roof & ~ring(roof)
    for y, o in ((f - 57, 0), (f - 53, 4)): grain(e, [(x, y) for x in np.arange(c - 20, c + 20)], TEAL, -2, inn); [grain(e, [(x, y - k) for k in range(1, 4)], TEAL, -1, inn) for x in np.arange(c - 18 + o, c + 19, 8)]
    stones(e, [(c - 4, f - 66, c + 7, f - 58, .06, 2.8)])
    stamp(e, c + 6, f - 15, ['..ww..', '.wWwk.', 'kykykk', '.ykyk.'], {'w': 'dcf0f8', 'W': 'ffffff', 'y': 'fccc38', 'k': '3c2018'})  # one has just come home; the others fly in the game
    for x, y, cs in ((-19, -3, 'ffb0c8'), (-22, -7, 'fff8f0'), (18, -2, 'ffe060')): vine(e, [(c + x, f + k) for k in range(y, 2)], ('1c5438', '3c8c40')); stamp(e, c + x, f + y - 1, ['.a.', 'aba', '.a.'], {'a': cs, 'b': 'e8901c'})
    tuft(e, c - 24, f + 2, (3, 6, 4, 7, 3)); tuft(e, c + 14, f + 2, (4, 6, 3, 5)); return e
def shipbox():  # a crate with a slot in its lid, a rope for the hand, a boat on its side
    e = Easel(50, 52); c, f = 25, 47; X, Y = e.grid(); boards(e, c - 16, f - 22, c + 16, f, 4, OAK, OL, 1, -.02, 5)
    for s in (-1, 1): boards(e, c + s * 14 - 3, f - 22, c + s * 14 + 3, f, 1, OAK, OL, 0, .10, 2 + s); [nail(e, c + s * 14, y) for y in (f - 18, f - 4)]
    lid = (Y > f - 35) & (Y < f - 20) & (np.abs(X - c) < 15 + (Y - f + 35) * .28); cast(e, lid, OAK, by=2); e.paint(lid, .84 - .018 * (Y - f + 35) - .01 * (X - c) + .04 * np.sin(Y * .7 + X * .3), OAK, CU, line=OL); inn = lid & ~ring(lid); [e.dots([(c + d * (1 + (y - f + 35) * .02), y) for y in range(f - 34, f - 20)], OAK[1]) for d in (-8, 8)]; [grain(e, [(c + a + (k > 4), f - 33 + b + k) for k in range(8)], OAK, -1, inn) for a, b in ((-12, 2), (-4, 4), (3, 1), (11, 3))]
    box(e, c - 16 - 3.4, f - 22, c + 19.4, f - 19, lambda X, Y: .6 - .01 * (X - c), OAK, OL); k = (np.abs(X - c) < 6.4) & (np.abs(Y - f + 29) < 1.9); e.paint(k, .1 + 0 * X, ['1a0a12', '2e1418'], [.5], line=OAK[1]); e.dots([(c + x, f - 27) for x in range(-6, 7)], OAK[6])
    p = (np.abs(X - c) < 8.4 + .3 * np.sin(Y * .9)) & (Y > f - 16.6 + .5 * np.sin(X * .5)) & (Y < f - 2.6) & ~((X - c) - (Y - f + 3) * -1 > 6.6); e.paint(p, .8 - .02 * (X - c) - .01 * (Y - f + 10), ['c89c70', 'e8cc9c', 'fcf0cc', 'fffdf0'], [.3, .55, .84], line='4a2420'); e.dots([(c + 7, f - 5), (c + 6, f - 4), (c + 6, f - 5), (c + 5, f - 4)], 'c89c70'); e.dots([(c, f - 15)], 'd84838'); e.dots([(c, f - 14)], '7c1c20'); stamp(e, c - .6, f - 8.6, ['....kb...', '...wkbb..', '..wwkbbb.', '.wwwkbbbb', '....k....', 'rrrrrrrrr', '.rRRRRRr.', 'sSsSsSsSs'], {'k': '5a3030', 'b': '3c8cc0', 'w': 'f07048', 'r': 'b44030', 'R': 'e07848', 's': '4cb0d0', 'S': '9ce0e8'})
    for s in (-1, 1): q = curve([(c + s * 17, f - 15), (c + s * 21, f - 11), (c + s * 17, f - 7)], 20); e.dots([(x + a, y + b) for x, y in q for a in (-1, 0, 1) for b in (-1, 0, 1)], '3c2014'); e.dots(q, 'dcb060'); e.dots(q[::3], 'fce4a0')
    tuft(e, c - 21, f + 1, (3, 5, 2)); tuft(e, c + 15, f + 1, (2, 4, 6, 3)); return e
def bee(v=0):
    e = Easel(8, 8); stamp(e, 4, 4, (['.W.w..', '.wW...', '.ykyk.', 'kykykk', '.ykyk.'] if not v else ['......', 'wWw...', '.ykyk.', 'kykykk', '.ykyk.']), {'w': 'c4e0f0', 'W': 'ffffff', 'y': 'fcc430', 'k': '3c2018'}); return e
if __name__ == '__main__': import sys; sheet([i.image() for i in (chest(), fire(0), fire(1), sprink1(), sprink2(), hive(), shipbox())], sys.argv[1], 7)
