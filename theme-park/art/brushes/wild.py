# What grows by itself: ferns first. Every plant has its own way to grow
from bits import *
FERN = ['0c3830', '145a3c', '208048', '3ca44c', '6cc850', 'a8e464', 'dcf890']; FL = '082824'
LIME = ['20482c', '38702c', '5c9c34', '8cc43c', 'bce050', 'e4f480', 'fafcc4']; LML = '142c20'
BLUE = ['103044', '18545c', '247c70', '3ca480', '70cc94', 'b0ecb0', 'e4fcd4']; BLL = '0a2030'
def grow(m): o = m.copy(); o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]; return o
def frond(e, P, w, R, line, n, l=0., tip=.5, rib=5, deep=.5):
    """one leaf of a fern along the curve P: leaflets on both sides, longest at a third, each leaning to the tip. n: how many pairs"""
    X, Y = e.grid(); Q = np.array(curve(P, 120)); d2 = (X[..., None] - Q[:, 0]) ** 2 + (Y[..., None] - Q[:, 1]) ** 2; k = d2.argmin(-1); D = np.sqrt(d2.min(-1)); T = np.gradient(Q, axis=0); T /= np.hypot(*T.T)[:, None] + 1e-9; s = k / 119; side = (X - Q[k, 0]) * T[k, 1] - (Y - Q[k, 1]) * T[k, 0]
    wide = w * np.clip(np.sin(np.pi * np.clip(s * .86 + .14, 0, 1)), 0, 1) ** tip * (s < .995); ph = (s * n - D / max(w, 1) * .9 + (side > 0) * .35) % 1; saw = np.where(ph < .66, 1., 1 - deep); m = (D < wide * saw + .35) & (s > .02)
    up = np.where(T[k, 0] >= 0, -side, side) * -1  # which half looks at the sky
    sky = np.where(T[k, 0] >= 0, side, -side); sky = sky * (np.abs(T[k, 0]) > .15) - (np.abs(T[k, 0]) <= .15) * (X - Q[k, 0]) * .6
    L = .56 + l + .05 * np.clip(sky, -4, 4) + .16 * (ph < .34) - .24 * (ph > .62) + .14 * (s - .4) - .03 * D; b = grow(m) & ~m; e.paint(b, 0 * X, [line, line], [.5]); e.paint(m, L, R, CU); r = m & (D < .62) & (s < .9); e.paint(r, 0 * X + 1, [R[rib], R[rib]], [.5])
def heart_(e, c, f, R, line, n=5):  # the dark middle where all leaves begin
    X, Y = e.grid(); e.paint((((X - c) / n) ** 2 + ((Y - f + 1.5) / 2.6) ** 2) < 1, .5 + 0 * X, [line, R[0]], [.6])
CURL = ['..kkkkk..', '.khhaabk.', 'khakkkabk', 'kakhakkak', 'kakkbakak', 'kbakkkkak', '.kbbbbkak', '..kkkkkak']
TINY = ['.kkkk..', 'khhabk.', 'kakkkbk', 'kakakak', 'kbkkkak', '.kbbkak', '..kkkak']
def coil(e, x, y, h, lean, R, line, small=0):  # a young leaf that is still rolled up: a stem that leans, and a snail shell on top, turned to where it leans
    S_ = [(x + lean * (k / h) ** 1.6, y - k) for k in np.arange(0, h, .5)]; e.dots([(a + i, b) for a, b in S_ for i in (-1, 0, 1, 2)], line); e.dots([(a + 1, b) for a, b in S_], R[3]); e.dots(S_, R[5]); e.dots(S_[6:-8:13], R[1])
    T = TINY if small else CURL; w = len(T[0]); T = T if lean <= 0 else [r[::-1] for r in T]; stamp(e, x + lean + (-1 if lean <= 0 else 1) * (w // 2 - 1) + 1, y - h - 2, T, {'k': line, 'h': R[6], 'a': R[5], 'b': R[3]})
def fern1():  # the big one of the jungle: a bowl of tall leaves that bend at their ends
    e = Easel(84, 66); c, f = 42, 60; R, l = FERN, FL
    for P, w, n, a in (([(c - 1, f), (c - 9, f - 34), (c - 17, f - 46), (c - 25, f - 43)], 5.0, 15, -.16), ([(c + 1, f), (c + 10, f - 36), (c + 19, f - 47), (c + 27, f - 42)], 5.0, 15, -.18), ([(c, f), (c + 1, f - 36), (c - 3, f - 50), (c - 9, f - 55)], 5.0, 15, -.08),
                       ([(c - 2, f), (c - 20, f - 26), (c - 30, f - 30), (c - 38, f - 20)], 5.4, 16, -.02), ([(c + 2, f), (c + 21, f - 27), (c + 31, f - 30), (c + 38, f - 18)], 5.4, 16, -.06), ([(c, f), (c + 5, f - 26), (c + 9, f - 39), (c + 16, f - 43)], 5.0, 13, .04), ([(c - 1, f), (c - 6, f - 22), (c - 13, f - 33), (c - 21, f - 32)], 5.2, 12, .08),
                       ([(c - 1, f - 1), (c - 16, f - 12), (c - 24, f - 12), (c - 31, f - 2)], 4.6, 12, .06), ([(c + 1, f - 1), (c + 15, f - 13), (c + 24, f - 12), (c + 30, f - 1)], 4.6, 12, .02), ([(c, f - 1), (c + 4, f - 15), (c + 9, f - 20), (c + 15, f - 17)], 4.2, 8, .14)): frond(e, P, w, R, l, n, a)
    coil(e, c - 1, f - 2, 24, -3, LIME, LML); return e
def fern3():  # low and thick, in the shade: short leaves that lie almost flat
    e = Easel(56, 40); c, f = 28, 34; R, l = BLUE, BLL
    for P, w, n, a in (([(c, f), (c - 5, f - 18), (c - 9, f - 24), (c - 15, f - 25)], 4.2, 9, -.14), ([(c, f), (c + 7, f - 19), (c + 12, f - 24), (c + 18, f - 22)], 4.2, 9, -.16), ([(c, f), (c, f - 18), (c + 1, f - 25), (c + 5, f - 29)], 4.2, 9, -.02), ([(c - 1, f), (c - 14, f - 13), (c - 20, f - 13), (c - 25, f - 5)], 4.4, 10, .02), ([(c + 1, f), (c + 13, f - 14), (c + 20, f - 13), (c + 25, f - 4)], 4.4, 10, -.02),
                       ([(c, f - 1), (c - 5, f - 11), (c - 9, f - 15), (c - 15, f - 14)], 4, 7, .02), ([(c, f - 1), (c + 5, f - 10), (c + 9, f - 13), (c + 15, f - 10)], 4, 7, -.03), ([(c - 1, f - 1), (c - 7, f - 4), (c - 11, f - 4), (c - 16, f + 2)], 3.4, 6, -.02), ([(c + 1, f - 1), (c + 6, f - 4), (c + 9, f - 3), (c + 13, f + 2)], 3.4, 6, -.06)): frond(e, P, w, R, l, n, a, deep=.55)
    return e
def fern4():  # leans to the light: long leaves to one side, short ones to the other
    e = Easel(70, 50); c, f = 26, 44; R, l = FERN, FL
    for P, w, n, a in (([(c, f), (c + 4, f - 26), (c + 14, f - 38), (c + 26, f - 38)], 4.8, 14, -.16), ([(c, f), (c - 7, f - 22), (c - 12, f - 30), (c - 18, f - 30)], 4.6, 11, -.14), ([(c, f), (c + 12, f - 22), (c + 26, f - 29), (c + 38, f - 22)], 5, 15, -.04), ([(c, f), (c - 1, f - 22), (c + 1, f - 32), (c + 7, f - 37)], 4.6, 11, .02), ([(c - 1, f), (c - 13, f - 14), (c - 18, f - 13), (c - 22, f - 4)], 4.2, 9, .0),
                       ([(c + 1, f), (c + 15, f - 13), (c + 27, f - 14), (c + 34, f - 2)], 4.8, 13, .06), ([(c, f - 1), (c + 5, f - 15), (c + 12, f - 21), (c + 20, f - 19)], 4.4, 9, .14), ([(c, f - 1), (c - 5, f - 8), (c - 9, f - 7), (c - 13, f + 1)], 3.4, 6, .1)): frond(e, P, w, R, l, n, a)
    coil(e, c - 2, f - 2, 13, -2, LIME, LML, 1); return e
def fern5():  # young and light green, with three leaves still rolled up
    e = Easel(50, 42); c, f = 25, 36; R, l = LIME, LML
    for P, w, n, a in (([(c, f), (c - 6, f - 17), (c - 11, f - 23), (c - 17, f - 20)], 4, 9, -.18), ([(c, f), (c + 7, f - 18), (c + 13, f - 23), (c + 18, f - 18)], 4, 9, -.2)): frond(e, P, w, R, l, n, a)
    coil(e, c - 2, f - 4, 23, -2, R, l); coil(e, c + 3, f - 4, 15, 4, R, l, 1)
    for P, w, n, a in (([(c - 1, f), (c - 11, f - 11), (c - 17, f - 11), (c - 21, f - 3)], 4, 8, -.10), ([(c + 1, f), (c + 11, f - 12), (c + 17, f - 11), (c + 21, f - 2)], 4, 8, -.15), ([(c, f - 1), (c - 3, f - 9), (c - 7, f - 13), (c - 12, f - 12)], 3.4, 6, -.02), ([(c, f - 1), (c + 4, f - 7), (c + 8, f - 8), (c + 12, f - 3)], 3.2, 6, -.06)): frond(e, P, w, R, l, n, a)
    return e
if __name__ == '__main__': import sys; sheet([i.image() for i in (fern1(), fern3(), fern4(), fern5())], sys.argv[1], 7)
