# The drone and its station. The round place on top is where it lands; what is in the glass is what it waters with
import machines5; from machines5 import *
ENA = ['5c3c44', '94706c', 'c8a890', 'ecd4b0', 'fcecc8', 'fff8e4', 'ffffff']; EL = '2c1820'  # cream enamel
SEA = ['0c2c4c', '14587c', '2088a0', '44b8b8', '84e0cc', 'c4f8e0', 'f4fff8']; SEL = '081c34'
WA = ['143c8c', '2468bc', '3c98e4', '7cc8f8', 'c0ecfc', 'f4fcff', 'ffffff']
def station(level=0):
    e = world(82, 96); c, f = 47, 80; X, Y = e.grid()  # f is the foot of the tile; the stone goes on a little below it
    ell = lambda y, a, b: np.hypot((X - c) / a, (Y - y) / b) < 1
    def drum(y0, y1, a, b, R, line, l=0., own=0.): m = ell(y0, a, b) | ell(y1, a, b) | ((np.abs(X - c) < a) & (Y > y0) & (Y < y1)); u = (X - c) / a; lay(e, m, .54 + l - .24 * u - .12 * (u > .7) + .22 * (np.abs(u + .55) < .07) + own, R, line, part=.9); return m
    ST_ = ['343040', '5c5864', '848088', 'aca8a8', 'ccc8c0', 'e8e4d8', 'fcfaf0']
    drum(f - 6, f + 3, 25, 7, ST_, GL, -.06, .14 * (val(e.w, e.h, 2.6, 6) - .5)); lay(e, ell(f - 6, 25, 7), .72 - .008 * (X - c) + .1 * (val(e.w, e.h, 2.6, 6) - .5), ST_, GL, part=.7)
    a = np.degrees(np.arctan2((Y - f + 1) / 7, (X - c) / 25)); [line_(e, [(c + np.cos(np.radians(t)) * 25, f - 3 + np.sin(np.radians(t)) * 7), (c + np.cos(np.radians(t)) * 25, f + 2 + np.sin(np.radians(t)) * 7)], ST_[1]) for t in (28, 66, 104, 142)]
    drum(f - 13, f - 8, 20, 5.4, COP, COL, .0); [e.dots([(c + np.cos(np.radians(t)) * 19, f - 7 + np.sin(np.radians(t)) * 5.2)], COP[6]) for t in (35, 70, 105, 140)]
    # the glass and what is in it
    y0, y1 = f - 55, f - 14; G_ = ['5c84a0', '8cb4c4', 'b8d8dc', 'dcf0ec', 'f4fffc']; m = ((np.abs(X - c) < 17) & (Y > y0) & (Y < y1)) | ell(y1, 17, 4.6); u = (X - c) / 17; lay(e, m, .44 - .3 * u - .1 * np.abs(u) ** 3, G_, '14283c', part=.9)
    if level:
        t = y1 - level * 8.6; w = m & (Y > t) & (np.abs(u) < .94); e.paint(w, .56 - .32 * u - .004 * (Y - t) + .07 * np.sin(Y * .7 + X * .5), WA[:6]); s = np.hypot((X - c) / 16, (Y - t) / 3.6) < 1; e.paint(s & m, .7 - .2 * u + .1 * np.sin(X * .9), WA[1:6]); [e.dots([(c + a, y1 - b)], 'c0ecfc') for a, b in ((-3, 6), (4, 12), (2, 20), (-6, 15), (8, 27), (-1, 31)) if b < level * 8.6 - 4]
    [line_(e, [(c - 11, y0 + 6), (c - 11, y1 - 4)], 'ffffff'), line_(e, [(c - 10, y0 + 6), (c - 10, y1 - 10)], 'f4ffff'), line_(e, [(c + 13, y0 + 8), (c + 13, y1 - 6)], 'a4dcec')]
    for s, l in ((-1, .05), (.18, .0), (1, -.1)): x = c + s * 15.4; rod(e, x, y0 + 2, x, y1 + (3.6 if s == .18 else 1.5), 1.3, COP, COL, l)
    for k in range(1, 4): y = y1 - k * 8.6 + 3; e.dots([(c + 7, y), (c + 8, y), (c + 9, y)], '14283c')
    # the landing place: wood from the island, a leaf painted on it, eight little lights
    drum(f - 62, f - 56, 29, 9, ENA, EL, -.1); lay(e, ell(f - 62, 29, 9), .72 - .007 * (X - c) - .01 * (Y - f + 62), ENA, EL, part=.7); k = ell(f - 62, 22, 6.4); lay(e, k, .62 - .008 * (X - c) - .1 * ((X.astype(int) % 6) == 0) + .06 * np.sin((X // 6) * 2.4), OAK, OL, part=.8); k2 = ell(f - 62, 17, 4.8) & ~ell(f - 62, 14.6, 3.9); e.c[k2] = rgb('fcecc8')
    leaves(e, ((c - 8, f - 61, 15, 4.4, -4),)); line_(e, [(c - 9, f - 61), (c + 5, f - 62)], LEAFG[0]) if 0 else None
    for t in range(8): q = np.radians(t * 45 + 22); x, y = c + np.cos(q) * 26, f - 62 + np.sin(q) * 7.6; orb_(e, x, y - 1, 1.9, BRASS, BRL, .1, part=.9, back=0, hi=0); e.dots([(x - .5, y - 2)], 'fffce0')
    # the tap, and the sack with what makes things grow
    x = c + 17; tube(e, [(x - 2, f - 25), (x + 7, f - 25), (x + 11, f - 23), (x + 11, f - 17)], 2, COP, COL, .0, part=.9); rod(e, x + 6, f - 27, x + 6, f - 31, 1, COP, COL, .0); rod(e, x + 2.6, f - 31.4, x + 9.4, f - 31.4, 1.2, ['6c1420', '8c1c1c', 'c0302c', 'e85c4c', 'fc9c84'], '34080c', -.05); e.dots([(x + 10, f - 13 + level % 2), (x + 10, f - 12 + level % 2)], '7cc8f8') if level else 0
    SK = ['6c4830', '94683c', 'bc8c50', 'dcb070', 'f4d49c', 'fce8c0', 'fffae8']; x = c - 31; body(e, [(x - 5, f - 23), (x + 5, f - 23), (x + 11, f - 13), (x + 12, f - 3), (x + 8, f + 2), (x - 8, f + 2), (x - 12, f - 3), (x - 11, f - 13)], SK, '2c1810', -.04, 7, .06 * np.sin(X * 1.6) * np.sin(Y * 1.6), part=.9); body(e, [(x - 7, f - 29), (x - 2, f - 27), (x + 3, f - 30), (x + 7, f - 27), (x + 5, f - 22), (x - 5, f - 22)], SK, '2c1810', .04, 3, part=.9); lay(e, np.hypot((X - x) / 5, (Y - f + 26) / 2) < 1, .2, ['341c14', '5c3820', '8c6038'], '2c1810', part=.6); line_(e, [(x - 6, f - 22), (x, f - 21), (x + 6, f - 22)], 'c83c34'); leaves(e, ((x - 1, f - 4, 10, 4, -70), (x + 1, f - 6, 7, 2.6, -28)))
    return done(e)
def drone_(face='w'):  # a fat little thing with leaves for wings. Ada drew it
    fly = face in 'fbs'; W = 62 if fly else 84; e = world(W, 58); c, f = (31, 54) if fly else (42, 54); X, Y = e.grid(); b = f - 20; side = face == 's'; up = 46; lo = 27; LF = LEAFG
    def leafy(x, y, a, ln=11.6): [blade_(e, x, y, ln, 3, a + k, LF, LGL, .04, .9) for k in (0, 180)]; orb_(e, x, y, 2, BRASS, BRL, .05, part=.9, back=0)
    for s in (-1, 1):  # the far arms go up, the near ones to the side
        tube(e, [(c + s * 9, b - 5), (c + s * 20, b - 11), (c + s * 25, b - 15), (c + s * 25, f - up + 2)], [1.8, 1.5, 1.4, 1.4], COP, COL, -.04 - .05 * s, part=.9)
        if fly: orb_(e, c + s * 25, f - up + 1, 1.9, BRASS, BRL, .0, part=.9, back=0)
        else: leafy(c + s * 25, f - up, -24 * s)
    for s in (-1, 1): block(e, c + s * 9 - 3, f - 7, c + s * 9 + 3, f - .4, COP, COL, .0 - .06 * s, 2.4); line_(e, [(c + s * 9 - 3, f - 1), (c + s * 9 + 2, f - 1)], COP[1])
    block(e, c - 6, f - 7, c + 6, f - 3, BRASS, BRL, -.1, 2); [e.dots([(c + a, f - 3)], BRL) for a in (-4, -1, 2, 4)]  # the rose it waters through
    m = body(e, [(c, b - 15), (c - 9, b - 12.6), (c - 15, b - 4), (c - 15.4, b + 4), (c - 11, b + 11.6), (c, b + 14.6), (c + 11, b + 11.6), (c + 15.4, b + 4), (c + 15, b - 4), (c + 9, b - 12.6)], ENA, EL, -.04, 11, part=.9); y = b + 3.4 + 2.2 * np.sqrt(np.clip(1 - ((X - c) / 15.4) ** 2, 0, 1)); d = depth(m); k = m & (Y > y); e.paint(k, .58 - .02 * (X - c) - .028 * (Y - b - 4) - .14 * (d < 2), SEA); e.own[k] = rgb(SEL); k = m & (Y > y - 1.4) & (Y < y + 1); e.paint(k, .62 - .025 * (X - c), COP); [e.dots([(c + a, b + 5.4 - .01 * a * a)], COP[6]) for a in (-11, -5, 6, 12)]
    e.dots([(c - 8, b - 9), (c - 7, b - 10), (c - 9, b - 8), (c - 6, b - 10)], 'ffffff'); body(e, [(c - 3, b - 14), (c + 3, b - 14), (c + 2, b - 17.6), (c - 2, b - 17.6)], COP, COL, .0, 2, part=.9); orb_(e, c, b - 19.4, 2.4, ['8c1c1c', 'b42c28', 'd83c34', 'f46c54', 'fca48c', 'fcd4c4', 'ffffff'], '34080c', .0, part=.9)
    if face == 'b': body(e, [(c - 6, b - 8), (c + 6, b - 8), (c + 6, b), (c - 6, b)], ENA, EL, .05, 2, part=.5); [line_(e, [(c - 4, b - 6 + i * 2), (c + 4, b - 6 + i * 2)], ENA[1]) for i in range(3)]; [e.dots([(c + s * 5, b - 7)], BRASS[2]) for s in (-1, 1)]
    else:
        for s in ((-1, 1) if not side else (1,)):
            x = c + s * 6 if not side else c + 7
            if face == 'z': e.dots([(x - 2, b - 2), (x - 1, b - 1), (x, b - 1), (x + 1, b - 1), (x + 2, b - 2)], '2c1420')
            else: k = (np.abs(X - x) < 2.6) & (np.abs(Y - b + 2) < 3.6) & ((np.abs(X - x) < 1.6) | (np.abs(Y - b + 2) < 2.6)); lay(e, k, .1, ['1c1024'], EL, part=.5); e.dots([(x - 1, b - 5), (x - 1, b - 4), (x, b - 4), (x, b - 5)], 'ffffff'); e.dots([(x + 1, b - 1)], '5c4c8c')
            e.dots([(x + s * 4, b + 1), (x + s * 4 + 1, b + 1)], 'f49c84') if abs(x + s * 4 - c) < 13 else 0
        q = c if not side else c + 11; e.dots([(q - 1, b + 1), (q, b + 2), (q + 1, b + 1)] if not side else [(q, b + 1), (q + 1, b + 2)], '5c2c2c')
    for s in (-1, 1):
        tube(e, [(c + s * 15, b + 5), (c + s * 21, b + 4), (c + s * 25, b + 1), (c + s * 25, f - lo + 2)], [1.9, 1.7, 1.5, 1.5], COP, COL, .0 - .06 * s, part=.9); rod(e, c + s * 25, f - lo + 8, c + s * 25, f - lo + 2, 1.6, COP, COL, .0 - .05 * s)
        if fly: orb_(e, c + s * 25, f - lo + 1, 2, BRASS, BRL, .0, part=.9, back=0)
        else: leafy(c + s * 25, f - lo, 4 * s, 13)
    if face == 'z': [e.late.append(([(c + 13 + i * 5 + a, b - 20 - i * 6 + d) for a, d in ((0, 0), (1, 0), (2, 0), (3, 0), (2, 1), (1, 2), (0, 3), (1, 3), (2, 3), (3, 3))], 'e8f4ff')) for i in (0, 1)]
    return done(e)
PICS = {**{f'p/dstation{i}': (station, i, 47, 80) for i in range(5)}, 'p/dronew': (drone_, 'w', 42, 54), 'p/dronez': (drone_, 'z', 42, 54), **{f'p/drone{k}': (drone_, k, 31, 54) for k in 'fbs'}}
if __name__ == '__main__':
    import sys; P = Image.open(here + '/look/person.png').convert('RGBA'); P = P.resize((P.width * 2, P.height * 2), 0); bits.sheet([PICS['p/' + n][0](PICS['p/' + n][1]).image() for n in sys.argv[3:]] + [P], sys.argv[1], int(sys.argv[2]), 2000)
