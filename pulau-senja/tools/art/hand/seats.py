# What you sit on. A: the wood, B: the cloth; the house gives both their colour
import indoors; from indoors import *
WHITE = ['6c6480', '9c98b0', 'ccc8d4', 'ece8e4', 'fcf8ec', 'ffffff', 'ffffff']; WHL = '2c2438'
GOLDC = ['6c3c14', 'a8641c', 'd89428', 'f4c044', 'fcdc78', 'fff0b4', 'ffffff']; GCL = '341808'
def pad_(e, x0, y0, x1, y1, R, line, l=0., r=4, k=3., own=0.):  # a stuffed cushion: its edges bulge, its corners are pulled in
    X, Y = e.grid(); u, v = (X - (x0 + x1) / 2) / ((x1 - x0) / 2), (Y - (y0 + y1) / 2) / ((y1 - y0) / 2); m = np.abs(u) ** (k + 2) + np.abs(v) ** k < 1; return body(e, None, R, line, l, r, own, part=.9, m=m)
def seam(e, P, c, on=2, off=1):  # a line of stitches
    Q = smooth(P, 16, 0); q = [Q[0]]
    for x, y in Q: q.append((x, y)) if max(abs(int(x) - int(q[-1][0])), abs(int(y) - int(q[-1][1]))) >= 1 else 0
    e.dots([p for i, p in enumerate(q) if i % (on + off) < on], c)
def button(e, x, y, R, light=5): e.dots([(x, y), (x - 1, y)], R[1]); e.dots([(x - 1, y - 1)], R[light]); e.dots([(x - 2, y - 1), (x + 1, y - 1), (x - 2, y + 1), (x + 1, y + 1)], R[2])
def bead(e, x, y, r, R=None, l=0.): orb_(e, x, y, r, R or A, AL, l, part=.9, back=0, hi=0)
def turned(e, x, y0, y1, w, l=0., R=None, line=None):  # a leg from the lathe: thick, a ring, thin, a foot
    R, line = R or A, line or AL; n = y1 - y0; tube(e, [(x, y0 + n * i / 12) for i in range(13)], [w, w * 1.05, w, w * .7, w * 1.15, w * .7, w * .8, w * .85, w * .8, w * .72, w * .66, w * 1.05, w * .95], R, line, l, soft=24, part=.9)
def chair(v=0):
    e = room(40, 72); c, f = 19, 66; X, Y = e.grid()
    # the back: two posts that lean out a little, three rails, each with its own bow
    for y, h in ((f - 50, 3.2), (f - 43, 2.2), (f - 36, 2.2)): m = (np.abs(X - c) < 9.6) & (np.abs(Y - y - .018 * (X - c) ** 2) < h); lay(e, m, .58 - .012 * (X - c) - .1 * (Y - y) / h + .05 * np.sin(X * .8 + y), A, AL, part=.9)
    for s in (-1, 1): rod(e, c + s * 10, f - 24, c + s * 10.8, f - 54, 1.9, A, AL, .02 - .05 * s); bead(e, c + s * 10.9, f - 56, 2.4, l=.04 - .04 * s); e.dots([(c + s * 10.9 - 1, f - 57)], A[6])
    e.dots([(c + a, f - 50 + b) for a, b in ((-2, -1), (1, -1), (-2, 0), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1))], B[3]); e.dots([(c - 2, f - 51)], B[5]); [e.dots([(c + a, f - 50), (c + a + 1, f - 51)], A[0]) for a in (-7, 5)]  # a heart somebody carved and painted
    # legs, and the bar you hook your feet on
    for s in (-1, 1): rod(e, c + s * 8.4, f - 18, c + s * 8.6, f - 6, 1.5, A2, A2L, -.06)
    for s in (-1, 1): turned(e, c + s * 10.4, f - 19, f, 2.1, .03 - .05 * s)
    rod(e, c - 9, f - 8, c + 9, f - 8, 1.2, A, AL, -.06)
    m = inside(e, [(c - 11, f - 26), (c + 11, f - 26), (c + 13, f - 20), (c - 13, f - 20)]); lay(e, m, .66 - .008 * (X - c), A, AL, part=.9); m = (np.abs(X - c) < 13) & (Y > f - 20.6) & (Y < f - 16.6); lay(e, m, .5 - .01 * (X - c) + .04 * np.sin(X * .7), A, AL, part=.9)
    pad_(e, c - 11, f - 29, c + 11, f - 19.6, B, BL, .0, 4); seam(e, [(c - 9, f - 21.6), (c, f - 20.8), (c + 9, f - 21.6)], B[6]); button(e, c, f - 25, B)
    [body(e, [(c + s * 10, f - 22), (c + s * 13, f - 19), (c + s * 12, f - 15), (c + s * 10.6, f - 18)], B, BL, .0, 2, part=.9) for s in (-1, 1)]; return done(e)
def stool(v=0):
    e = room(32, 34); c, f = 15, 28; X, Y = e.grid(); rod(e, c, f - 13, c, f - 2, 1.5, A2, A2L, -.05)
    for s in (-1, 1): tube(e, [(c + s * 5, f - 14), (c + s * 7.4, f - 6), (c + s * 9, f)], [1.9, 1.6, 2], A, AL, .03 - .05 * s, part=.9)
    hoop(e, c - 7.6, c + 7.6, f - 8, 2, A, AL, .0, .9)
    m = (np.abs(X - c) < 10) & (Y > f - 17) & (Y < f - 13 + 1.5 * np.sqrt(np.clip(1 - ((X - c) / 10) ** 2, 0, 1))); lay(e, m, .5 - .014 * (X - c), A, AL, part=.9)
    pad_(e, c - 11, f - 24, c + 11, f - 14.6, B, BL, .0, 5, 2.4); seam(e, [(c - 9.6, f - 18), (c - 5, f - 16.6), (c, f - 16), (c + 5, f - 16.6), (c + 9.6, f - 18)], B[6]); button(e, c, f - 20, B); [line_(e, [(c + a * .3, f - 20 + b * .3), (c + a, f - 20 + b)], B[2]) for a, b in ((-6, -1), (6, -1), (-4, 2), (4, 2))]; return done(e)
def seat(v=0):  # a drum of woven cane with a cushion tied on
    e = room(40, 42); c, f = 19, 36; X, Y = e.grid(); u = (X - c) / 12; hh = 12.6 - 2.4 * np.cos((Y - f + 12) / 12 * 1.5); m = (np.abs(X - c) < hh) & (Y > f - 24) & (Y < f - 1 + 2.4 * np.sqrt(np.clip(1 - u * u, 0, 1)))
    ww = np.arcsin(np.clip(u, -1, 1)) * 5 + 50; w = (ww.astype(int) + Y.astype(int) // 4) % 2; lay(e, m, .56 - .22 * u + .2 * (w - .5) + .1 * np.sin((Y % 4) / 4 * np.pi) - .05, A, AL, part=.9); put(e, m & (Y.astype(int) % 4 == 3) & (w > 0), A[1]); hoop(e, c - 11.4, c + 11.4, f - 4, 3, A, AL, .05, 2.2); hoop(e, c - 10.4, c + 10.4, f - 13, 2, B, BL, .0, 2)
    pad_(e, c - 13, f - 30, c + 13, f - 18, B, BL, .0, 6, 2.4); seam(e, [(c - 11, f - 22), (c - 6, f - 20), (c, f - 19.4), (c + 6, f - 20), (c + 11, f - 22)], B[6]); k = np.hypot((X - c) / 4.6, (Y - f + 25) / 2.4) < 1; lay(e, k, .6 - .06 * (X - c), GOLDC, BL, part=.5); e.dots([(c, f - 25), (c - 1, f - 25)], GOLDC[1]); return done(e)
def zabuton(v=0):  # for the floor: four tassels, one knot
    e = room(44, 34); c, f = 20, 28; X, Y = e.grid(); [(tube(e, [(c + s * 14, y), (c + s * 17, y + (2 if y > f - 12 else 0))], [1.2, 2], GOLDC, GCL, .0, part=.9), e.dots([(c + s * 17, y + 3), (c + s * 18, y + 2)], GOLDC[2])) for s in (-1, 1) for y in (f - 19, f - 3)]
    m = body(e, [(c - 15, f - 20), (c, f - 19), (c + 15, f - 20), (c + 14.4, f - 11), (c + 15.6, f - 1), (c, f + .6), (c - 15.6, f - 1), (c - 14.4, f - 11)], B, BL, .02, 6, part=.9)
    for a, b in ((-1, -1), (1, -1), (-1, 1), (1, 1)): line_(e, [(c + a * 2, f - 10 + b), (c + a * 8, f - 10 + b * 5)], B[2])
    [blade_(e, c, f - 10, 7, 1.9, t, B, BL, .24, .3) for t in (0, 90, 180, 270)]; orb_(e, c, f - 10, 2, GOLDC, BL, .05, part=.9, back=0); seam(e, [(c - 13, f - 2), (c, f - .8), (c + 13, f - 2)], B[6]); return done(e)
def bench(v=0):  # three can sit, two can lie
    e = room(106, 62); c, f = 52, 56; X, Y = e.grid(); W = 46
    for x, l in ((-W + 2, .05), (0, .0), (W - 2, -.06)): rod(e, c + x, f - 18, c + x, f - 46, 2, A, AL, l); bead(e, c + x, f - 48, 2.6, l=.03)
    for x in range(-36, 40, 9): planks(e, c + x - 1.6, f - 40, c + x + 1.6, f - 30, 1, A2, A2L, 0, .0, 30 + x, g=0) if abs(x) > 2 else 0
    planks(e, c - W, f - 44, c + W, f - 37, 1, A, AL, 1, .06, 4, g=2); planks(e, c - W, f - 33, c + W, f - 29, 1, A, AL, 1, .0, 8, g=1)
    for x in (-27, 27): e.dots([(c + x + a, f - 42 + b) for a, b in ((-2, -1), (-1, -1), (1, -1), (2, -1), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (0, 2))], A[0])  # hearts, cut with a fretsaw
    for x, l in ((-W + 3, .03), (0, -.02), (W - 3, -.08)): turned(e, c + x, f - 16, f, 2.5, l)
    rod(e, c - W + 4, f - 6, c + W - 4, f - 6, 1.3, A2, A2L, -.02); planks(e, c - W - 1, f - 19, c + W + 1, f - 13, 1, A, AL, 1, .0, 12, g=1)
    for i, x in enumerate((-30.4, 0, 30.4)):
        pad_(e, c + x - 15.6, f - 27, c + x + 15.6, f - 17, B, BL, .02 - .03 * i, 5); seam(e, [(c + x - 13, f - 19), (c + x, f - 18.2), (c + x + 13, f - 19)], B[6]); [button(e, c + x + a, f - 23, B) for a in (-7, 7)]
    return done(e)
def sofa(v=0):  # it has been sat in by everybody
    e = room(108, 78); c, f = 52, 72; X, Y = e.grid(); [turned(e, c + s * 38, f - 7, f, 3, -.03 * s) for s in (-1, 1)]
    m = body(e, [(c - 38, f - 56), (c - 20, f - 61), (c, f - 58), (c + 20, f - 61), (c + 38, f - 56), (c + 40, f - 20), (c - 40, f - 20)], B, BL, .0, 8, part=.9)
    for s in (-1, 1): pad_(e, c + s * 18.6 - 18, f - 55, c + s * 18.6 + 18, f - 27, B, BL, .03 - .03 * s, 7, 2.6); [(button(e, c + s * 18.6 + a, f - 45 + b, B), line_(e, [(c + s * 18.6 + a, f - 43 + b), (c + s * 18.6 + a * .9, f - 35 + b)], B[2]) if b == 0 else 0) for a, b in ((-9, 0), (9, 0), (0, 5))]
    block(e, c - 36, f - 19, c + 36, f - 5, B, BL, -.16, 3); seam(e, [(c - 34, f - 8), (c + 34, f - 8)], B[4]); line_(e, [(c, f - 17), (c, f - 6)], B[0])
    for s in (-1, 1): pad_(e, c + s * 17.4 - 17.6, f - 31, c + s * 17.4 + 17.6, f - 15, B, BL, .08 - .03 * s, 7, 2.8); seam(e, [(c + s * 17.4 - 15, f - 18), (c + s * 17.4, f - 16.6), (c + s * 17.4 + 15, f - 18)], B[6])
    for s in (-1, 1):  # the arms roll outwards
        body(e, [(c + s * 34, f - 34), (c + s * 46, f - 34), (c + s * 46.6, f - 12), (c + s * 45, f - 5), (c + s * 36, f - 4), (c + s * 34, f - 6)], B, BL, -.08 - .04 * s, 5, raw=1, part=.9); D = disc(e, c + s * 40, f - 35, 8, 7, B, BL, .04 - .05 * s, 0, part=.9); put(e, (D < .62) & (D > .44), B[2]); put(e, D < .22, B[1]); seam(e, [(c + s * 40, f - 27), (c + s * 40, f - 7)], B[5])
    pad_(e, c - 33, f - 42, c - 17, f - 26, GOLDC, GCL, .0, 5, 2.6); k = [blade_(e, c - 25, f - 34, 5, 1.5, t, B, BL, .05, .3) for t in range(0, 360, 60)]; e.dots([(c - 25, f - 34), (c - 26, f - 34)], GOLDC[1])
    orb_(e, c + 24, f - 34, 7, WHITE, WHL, .0, part=.9, back=0); [line_(e, [(c + 24 + a, f - 40 + abs(a) * .3), (c + 24 + a * 1.6, f - 34), (c + 24 + a, f - 28 - abs(a) * .3)], WHITE[2]) for a in (-3, 0, 3)]
    # a crocheted blanket hangs over the left arm
    K = ('d84838', 'f0b83c', '40a8b0', 'fcf0d4', '58a850'); k = inside(e, [(c - 47, f - 41), (c - 35, f - 42), (c - 34, f - 24), (c - 47, f - 22)]); lay(e, k, .5, ['fcf0d4'], WHL, part=.9); j = ((Y + 1.4 * np.abs(((X + 40) % 6) - 3)).astype(int) // 3) % 5; [put(e, k & (j == i), h) for i, h in enumerate(K)]; e.shadow(k & (X > c - 37.4), .78); e.shadow(k & (Y > f - 27), .86); [e.dots([(c - 46 + i * 2, f - 21 - (i > 4)), (c - 46 + i * 2, f - 20 - (i > 4))], K[i % 5]) for i in range(6)]; return done(e)
def wing(v=0):  # the good chair. Everyone knows whose it is
    e = room(58, 78); c, f = 27, 72; X, Y = e.grid(); [turned(e, c + s * 15, f - 8, f, 2.6, -.04 * s) for s in (-1, 1)]
    for s in (-1, 1): body(e, [(c + s * 12, f - 58), (c + s * 18, f - 60), (c + s * 21, f - 50), (c + s * 20, f - 32), (c + s * 12, f - 30)], B, BL, -.03 - .05 * s, 5, part=.9)
    body(e, [(c - 13, f - 58), (c - 7, f - 64), (c, f - 66), (c + 7, f - 64), (c + 13, f - 58), (c + 14, f - 26), (c - 14, f - 26)], B, BL, .02, 8, part=.9)
    for j, L in enumerate(((-5, 5), (-9, 0, 9), (-5, 5))): [button(e, c + a, f - 55 + j * 8, B) for a in L]
    [line_(e, [(c + a, f - 55 + b), (c + a2, f - 55 + b2)], B[2]) for a, b, a2, b2 in ((-5, 2, -8, 6), (-5, 2, -1, 6), (5, 2, 1, 6), (5, 2, 8, 6), (-8, 10, -5, 14), (0, 10, -4, 14), (0, 10, 4, 14), (8, 10, 5, 14))]
    block(e, c - 15, f - 19, c + 15, f - 6, B, BL, -.16, 3); seam(e, [(c - 13, f - 9), (c + 13, f - 9)], B[4]); pad_(e, c - 15, f - 32, c + 15, f - 17, B, BL, .09, 7, 2.7); seam(e, [(c - 12, f - 20), (c, f - 18.6), (c + 12, f - 20)], B[6])
    for s in (-1, 1): body(e, [(c + s * 13, f - 34), (c + s * 21, f - 34), (c + s * 21.4, f - 12), (c + s * 20, f - 6), (c + s * 14, f - 5), (c + s * 13, f - 7)], B, BL, -.07 - .05 * s, 4, raw=1, part=.9); D = disc(e, c + s * 17.4, f - 35, 6, 5, B, BL, .05 - .05 * s, 0, part=.9); put(e, D < .28, GOLDC[3] if s < 0 else GOLDC[2]); put(e, (D < .74) & (D > .56), B[2])
    if v == 0:  # a small cushion with a fish on it
        pad_(e, c - 9, f - 40, c + 9, f - 26, WHITE, WHL, -.06, 5, 2.6); body(e, [(c - 5, f - 33), (c, f - 36), (c + 4, f - 33), (c + 7, f - 35), (c + 7, f - 31), (c + 4, f - 33), (c, f - 30)], ['1c5c84', '3c9cc4', '84d4e4'], WHL, .0, 2, raw=1, part=.5); e.dots([(c - 3, f - 34)], 'ffffff')
    else:  # a book left open, and the blanket for cold knees
        k = inside(e, [(c + 2, f - 31), (c + 15, f - 29), (c + 16, f - 8), (c + 4, f - 9)]); j = (Y.astype(int) // 3) % 4; lay(e, k, .5, ['f4e4c0'], WHL, part=.9); [put(e, k & (j == i), h) for i, h in enumerate(('3c78c0', 'f4e4c0', '3c78c0', 'a8d8e8'))]; put(e, k & ((X.astype(int) + 1) % 5 == 0), 'f4e4c0'); e.shadow(k & (X > c + 13), .8); [e.dots([(c + 5 + i * 2, f - 8), (c + 5 + i * 2, f - 7)], 'f4e4c0') for i in range(6)]
        stone_(e, (([(c - 11, f - 29), (c - 4, f - 31), (c - 3, f - 25), (c - 10, f - 23)], .8), ([(c - 4, f - 31), (c + 4, f - 30), (c + 5, f - 24), (c - 3, f - 25)], .55)), ['c8b48c', 'ecdcb4', 'fff8e0'], '5c2c1c', part=.9); [line_(e, [(c - 9 + i * .2, f - 28 + i * 2), (c - 5 + i * .2, f - 29 + i * 2)], '9c8c84') for i in range(2)]; line_(e, [(c - 4, f - 31), (c - 3, f - 25)], '7c3c24')
    return done(e)
def beanbag(v=0):
    e = room(46, 44); c, f = 22, 38; X, Y = e.grid(); body(e, [(c, f - 31), (c - 4, f - 28), (c - 9, f - 21), (c - 16, f - 10), (c - 16, f - 2), (c - 8, f + .6), (c + 8, f + .6), (c + 16, f - 2), (c + 16, f - 10), (c + 9, f - 21), (c + 4, f - 28)], B, BL, .0, 11, part=.9)
    [line_(e, P, B[1]) for P in ([(c - 1, f - 28), (c - 5, f - 18), (c - 6, f - 6), (c - 5, f)], [(c + 1, f - 28), (c + 7, f - 18), (c + 9, f - 6), (c + 8, f)])]; seam(e, [(c - 3, f - 27), (c - 7, f - 18), (c - 8, f - 6)], B[6]); seam(e, [(c + 3, f - 27), (c + 9, f - 18), (c + 11, f - 7)], B[4]); body(e, [(c - 2.6, f - 29), (c + 2.6, f - 29), (c + 4, f - 34), (c, f - 33), (c - 4, f - 34)], B, BL, .05, 2, part=.9); block(e, c - 3, f - 30, c + 3, f - 27.6, GOLDC, GCL, .0, 1.5); body(e, [(c - 10, f - 14), (c - 3, f - 17), (c + 4, f - 15), (c + 6, f - 10), (c - 3, f - 8), (c - 11, f - 10)], B, BL, -.12, 4, part=.25); return done(e)
# name: (drawing, what is different, middle, foot)
PICS = dict(chair=(chair, 0, 19, 66), stool=(stool, 0, 15, 28), seat=(seat, 0, 19, 36), zabuton=(zabuton, 0, 20, 28), bench=(bench, 0, 52, 56), sofa=(sofa, 0, 52, 72), wingchair=(wing, 0, 27, 72), wingchair1=(wing, 1, 27, 72), beanbag=(beanbag, 0, 22, 38))
if __name__ == '__main__':
    import sys; look(globals(), sys.argv)
