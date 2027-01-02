# The ground: 32 by 32 tiles that join on all sides. A path knows its neighbours: 16 pictures a kind, edge bits 1 north, 2 east, 4 south, 8 west
from fair import *
from deco import BLOSSOM
T = 32
def per(w, z, seed):  # soft noise that joins at its edges
    r = np.random.default_rng(seed); n = int(w / z); g = r.random((n, n)); y, x = np.mgrid[0:w, 0:w] / z; i, j = y.astype(int), x.astype(int); a, b = y - i, x - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); return (g[i % n, j % n] * (1 - b) + g[i % n, (j + 1) % n] * b) * (1 - a) + (g[(i + 1) % n, j % n] * (1 - b) + g[(i + 1) % n, (j + 1) % n] * b) * a
def paint(L, R): k = np.digitize(L, CUT); return R.C[k]
GR = Ramp('3c7c3c 58983c 74ac44 8cbc50 9cc85c acd468 c4e47c', '2c6434')
def grass_tile(v=0, R=GR):
    n = per(T, 8, v) * .6 + per(T, 4, v + 9) * .4; C = paint(.50 + .26 * (n - .5), R).copy(); g = np.random.default_rng(v)
    for _ in range(5 if v else 2): x, y = g.integers(2, 29), g.integers(5, 30); C[y, x] = R.C[2]; C[y - 1, x] = R.C[2]; C[y - 2, x + 1 if x < 31 else x] = R.C[5]; C[y - 1, x - 1] = R.C[5]
    if v == 3: [C.__setitem__((y + b, x + a), rgb(c)) for x, y in ((8, 9), (22, 20)) for a, b, c in ((0, -1, 'fffdf4'), (-1, 0, 'fffdf4'), (1, 0, 'fffdf4'), (0, 1, 'fffdf4'), (0, 0, 'f8c430'))]
    if v == 4: [C.__setitem__((y + b, x + a), rgb(c)) for x, y in ((20, 8), (9, 22)) for a, b, c in ((0, -1, 'fc94b8'), (-1, 0, 'f0649c'), (1, 0, 'fc94b8'), (0, 1, 'f0649c'), (0, 0, 'fce058'))]
    return C
def xy(): y, x = np.mgrid[0:T, 0:T]; return x, y
def cobble(R=STONE, s=8):
    x, y = xy(); r = y // s; q = (x + (r % 2) * (s // 2)) % s; k = ((x + (r % 2) * (s // 2)) // s) % (T // s); own = ((k * 7 + r * 13) % 9) / 9 - .5; v = y % s; c = np.hypot((q - s / 2 + .5) / (s * .56), (v - s / 2 + .5) / (s * .54)); return paint(.66 + .2 * own - .38 * (c > .96) + .12 * ((q < s / 2) & (v < s / 2) & (c > .5) & (c < .9)) - .1 * ((q > s / 2) & (v > s / 2) & (c > .6)), R)
def slabs(R=CREAM, s=16):
    x, y = xy(); k = (x // s + y // s) % 2; q, v = x % s, y % s; n = per(T, 4, 3); return paint(.66 + .06 * k + .12 * (n - .5) - .24 * ((q == s - 1) | (v == s - 1)) + .12 * ((q == 0) | (v == 0)), R)
def brickway(R=Ramp('5c2028 84343c ac5044 cc7454 e49870 f4bc90 fcdcb8', '3c1420')):  # herringbone
    x, y = xy(); a = (x + y) // 8 % 2; h = ((x // 8 + y // 8) % 2 == 0); q = np.where(h, y % 4, x % 4); e_ = np.where(h, x % 8, y % 8); own = (((x // 8) * 5 + (y // 8) * 3 + np.where(h, y // 4, x // 4)) % 5) / 5 - .5; return paint(.56 + .16 * own - .26 * ((q == 3) | (e_ == 7)) + .1 * (q == 0), R)
def deckway(R=PINE): x, y = xy(); k = y // 8; own = ((k * 5) % 4) / 4 - .4; g = np.sin(x * .39 * 1. + k * 2 + np.sin(y * 1.3) * 1.5) > .88; return paint(.60 + .12 * own - .3 * (y % 8 == 7) + .1 * (y % 8 == 0) - .1 * g - .3 * (((x + k * 16) % 32 == 15)) - .2 * ((((x + k * 16) % 32 == 12) | ((x + k * 16) % 32 == 18)) & (y % 8 == 3)), R)
def mosaic(R=BLUE, R2=WHITE, R3=GOLD):  # eight pointed stars, as in Morocco and Persia
    x, y = xy(); u, v = np.abs((x % 16) - 7.5), np.abs((y % 16) - 7.5); s = (np.maximum(u, v) < 4.6) | (u + v < 6.4); C = paint(.5 + .0 * x, R).copy(); C[s] = paint(.7 + .0 * x, R2)[s]; c = np.maximum(u, v) < 2; C[c] = paint(.6 + .0 * x, R3)[c]; e_ = s & ~(np.roll(s, 1, 0) & np.roll(s, -1, 0) & np.roll(s, 1, 1) & np.roll(s, -1, 1)); C[e_] = R.C[1]; return C
def wave(R=DARK, R2=WHITE):  # black and white waves, as on the squares of Lisbon and Rio
    x, y = xy(); w = ((y + 5 * np.sin(x / 32 * TAU)) % 16) < 8; n = (((x % 3) == 2) | ((y % 3) == 2)) * .07; C = paint(.7 - n, R2).copy(); C[w] = paint(.42 - n, R)[w]; return C
def sand(R=SAND): x, y = xy(); n = np.random.default_rng(5).random((T, T)); w = np.sin(y / T * TAU * 3 + 1.1 * np.sin(x / T * TAU)) > .9; return paint(.66 - .14 * w * (n > .3) - .12 * (n > .985), R)
def asphalt(R=DARK): n = np.random.default_rng(4).random((T, T)); return paint(.42 + .10 * (n - .5), R)
def candy(R=PINK, R2=WHITE): x, y = xy(); w = ((x + y) % 16) < 8; C = paint(.72 - .0 * x, R2).copy(); C[w] = paint(.62 - .0 * x, R)[w]; e_ = ((x + y) % 8) == 0; C[e_] = R.C[4]; return C
def snowy(R=WHITE): n = np.random.default_rng(15).random((T, T)); return paint(.8 + .1 * (n > .97) - .14 * (n < .012), ICE)
def petals(): C = cobble(CREAM).copy(); g = np.random.default_rng(6); [C.__setitem__((int(y), int((x + a) % T)), BLOSSOM.C[4 + int(k % 2)]) for k in range(14) for x, y in [g.integers(0, 32, 2)] for a in (0, 1)]; return C
def glowway(): x, y = xy(); C = slabs(VIOLET, 16).copy(); c = np.hypot((x % 16) - 7.5, (y % 16) - 7.5); C[c < 3.4] = rgb('fff29c'); C[c < 1.8] = rgb('fffef0'); C[(c >= 3.4) & (c < 4.6)] = VIOLET.C[1]; return C
def rubber(R=TEAL): x, y = xy(); g = np.random.default_rng(3).random((T, T)); return paint(.58 + .16 * (g > .86) - .14 * (g < .1) - .22 * ((x % 16 == 15) | (y % 16 == 15)), R)
def lava(): n = per(T, 8, 25); m = np.abs(n - .5) < .07; C = paint(.34 + .2 * (per(T, 4, 8) - .5), STONE).copy(); C[m] = rgb('f48c2c'); C[np.abs(n - .5) < .03] = rgb('fce058'); return C
def crazy(R=SAND):  # broken stone, laid by eye
    g = np.random.default_rng(12); P = g.random((9, 2)) * T; x, y = xy(); D = np.stack([np.hypot((x - a + 16) % T - 16, (y - b + 16) % T - 16) for a, b in P]); s = np.sort(D, 0); k = D.argmin(0); return paint(.64 + .18 * ((k * 5 % 9) / 9 - .5) - .34 * (s[1] - s[0] < 1.6), R)
WAYS = [('cobble', 'Old cobbles', cobble, STONE), ('slabs', 'Cream slabs', slabs, CREAM), ('brick', 'Herringbone', brickway, CLAY), ('deck', 'Boardwalk', deckway, PINE), ('mosaic', 'Star mosaic', mosaic, BLUE), ('wave', 'Wave stones', wave, WHITE), ('candy', 'Candy stripes', candy, PINK), ('petal', 'Petal path', petals, CREAM), ('glow', 'Night lights', glowway, VIOLET), ('rubber', 'Play floor', rubber, TEAL), ('crazy', 'Broken stone', crazy, SAND), ('lava', 'Lava crack', lava, STONE), ('sand', 'Sand', sand, SAND), ('asphalt', 'Road', asphalt, DARK), ('snow', 'Snow', snowy, ICE)]
def tileset(f, R):  # sixteen pictures: where no neighbour is, a crooked kerb
    base_ = f(); out = []; x, y = xy(); g = np.random.default_rng(7); J = [np.round(np.cumsum(g.choice([-1, 0, 0, 1], T)) * .5).clip(-1, 1).astype(int) for _ in range(4)]; J = [np.where((np.arange(T) < 4) | (np.arange(T) > 27), 0, j) for j in J]
    for b in range(16):
        d = np.full((T, T), 99); d = np.minimum(d, np.where(b & 1, 99, y - J[0][x])); d = np.minimum(d, np.where(b & 2, 99, T - 1 - x - J[1][y])); d = np.minimum(d, np.where(b & 4, 99, T - 1 - y - J[2][x])); d = np.minimum(d, np.where(b & 8, 99, x - J[3][y]))
        for (bit1, bit2), (cx, cy) in zip(((1, 8), (1, 2), (4, 2), (4, 8)), ((8, 8), (23, 8), (23, 23), (8, 23))):  # round the corners
            if not b & bit1 and not b & bit2: m = (np.sign(x - 15.5) == np.sign(cx - 15.5)) & (np.sign(y - 15.5) == np.sign(cy - 15.5)) & (np.abs(x - 15.5) > abs(cx - 15.5)) & (np.abs(y - 15.5) > abs(cy - 15.5)); d = np.where(m, np.minimum(d, 8 - np.hypot(x - cx, y - cy)), d)
        C = base_.copy(); k = (d >= 3) & (d < 5); C[k] = (C[k] * .8).astype(int); k = (d >= 1) & (d < 3.5); up = (d >= 1) & (d < 2); C[k] = R.C[4]; C[up] = R.C[5]; seg = ((x + y) % 9 == 0) & k; C[seg] = R.C[2]; C[(d >= 0) & (d < 1)] = rgb(R.line); A = d >= 0; out.append(Image.fromarray(np.dstack([C, np.where(A, 255, 0)]).astype('uint8'), 'RGBA'))
    return out
def atlas(f, R): S = Image.new('RGBA', (T * 16, T)); [S.paste(i, (k * T, 0)) for k, i in enumerate(tileset(f, R))]; return S
def water_tile(k, N=4): x, y = xy(); a = k / N * TAU; w = np.sin(y / T * TAU * 4 + 1.3 * np.sin(x / T * TAU + a) + np.sin(x / T * TAU * 2 - a)); return paint(.44 + .22 * (w > .86) - .08 * (w < -.9), WATER)
def im(C): return Image.fromarray(C.astype('uint8'), 'RGB')
def patch(t=0):  # all ways on one meadow, to look at
    n = len(WAYS); cols = 5; W, H = cols * 5 * T + T, -(-n // cols) * 5 * T + T; S = Image.new('RGBA', (W, H)); [S.paste(im(grass_tile([0, 1, 2, 0, 3, 1, 4, 0][(i * 5 + j * 3) % 8])), (i * T, j * T)) for i in range(W // T) for j in range(H // T)]; shape = ['.##.', '####', '.###', '.#..']
    for k, (_, _, f, R) in enumerate(WAYS):
        ts = tileset(f, R); ox, oy = (k % cols) * 5 * T + T, (k // cols) * 5 * T + T; at = lambda i, j: 0 <= i < 4 and 0 <= j < 4 and shape[j][i] == '#'
        for j in range(4):
            for i in range(4):
                if at(i, j): b = at(i, j - 1) * 1 | at(i + 1, j) * 2 | at(i, j + 1) * 4 | at(i - 1, j) * 8; S.alpha_composite(ts[b], (ox + i * T, oy + j * T))
    e = Fair(W, H); p = np.array(S); e.c = p[:, :, :3].astype(int); e.a = p[:, :, 3] > 0; return e
