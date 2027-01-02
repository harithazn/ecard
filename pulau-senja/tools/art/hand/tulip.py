# Tulips: three cups at three moments. One still shut, one just open, one that has seen the whole day
from green import *
W, H = 46, 56
G = ['0e3a40', '18584c', '2a8058', '4caa60', '80d07c', 'b8ec9c', 'e6fad0']; GL = '08242e'
T = ['5c1038', '981c4c', 'd03058', 'f45870', 'ff8c90', 'ffbcb4', 'fff0dc']; TL = '3c0828'
U = ['7c2418', 'b84420', 'e87430', 'fc9c48', 'ffc46c', 'ffe49c', 'fff8dc']; UL = '4c1418'
def petal(e, x, y, ln, wd, a, l, R, line, bend=0.): return lf(e, x, y, ln, wd, a, l, R, line, None, bend, .52, .5, 0, over=True, others=(G,), cup=.10)
def cup(e, x, y, z, a, op, R, line):  # op: how far it has opened
    for d, ln, wd, l in ((-20 - op * .7, 15, 5.4, -.16), (20 + op * .7, 15, 5.4, -.22), (0, 15.5, 6, -.24)): petal(e, x, y, ln * z, wd * z, a + d, l, R, line)
    if op > 12: e.dots([(x + k, y - 9 * z + abs(k)) for k in (-2, 0, 2)], 'fce074'); e.dots([(x + k, y - 8 * z + abs(k)) for k in (-2, 0, 2)], '4c2430')
    for d, ln, wd, l in ((-15 - op, 14, 5.8, .05), (15 + op, 14, 5.8, -.07), (0, 12.6, 6.4, .04)): m = petal(e, x, y + .5, ln * z, wd * z, a + d, l, R, line)
    lift(e, [(x + np.cos(np.radians(a)) * k, y + np.sin(np.radians(a)) * k) for k in np.arange(2, 9 * z, .5)], R, 1, thin(m, 1)); e.dots([(x - 1, y + 1), (x, y + 1), (x + 1, y + 1)], G[4])
@size(.94)
def draw(v=0):
    e = Easel(W, H); s = Side(46, v); S_ = lambda P: twig(e, s.P(P), 2, (GL, G[2], G[4])); L = lambda P, R, l: plume(e, s.P(P), R, G, GL, l + .06 * (s.x(P[-1][0]) > 24), 50, [.2, .33, .46, .6, .74, .9], 1)
    L([(20, 54), (10, 36), (11, 18)], (2, 4, 3.4, .6), .16); L([(27, 54), (37, 38), (35, 22)], (2, 4, 3.4, .6), .18)
    S_([(21, 54), (14, 42), (11, 30)]); S_([(26, 54), (33, 44), (35, 34)]); S_([(23, 54), (24, 36), (23, 20)])
    cup(e, s.x(11), 30, .84, s.a(-97), 2, U, UL); cup(e, s.x(35), 34, .9, s.a(-82), 16, T, TL); cup(e, s.x(23), 22, 1.2, -90, 6, T, TL)
    L([(22, 55), (12, 50), (3, 34)], (2.2, 4.4, 3.8, .6), .02); L([(25, 55), (35, 50), (44, 37)], (2.2, 4.4, 3.8, .6), .04); L([(22, 55), (17, 44), (18, 31)], (2.2, 4.2, 3.4, .6), -.04); L([(25, 55), (29, 46), (28, 34)], (2.2, 4, 3.2, .6), .0); return e
if __name__ == '__main__': main(draw)
