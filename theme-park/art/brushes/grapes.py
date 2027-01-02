# Grapes: an old twisted stock on a low wire, vine leaves like hands, three bunches with the morning still grey on them
from green import *
W, H = 60, 66
G = ['12323a', '1e5440', '30783e', '509e44', '88c650', 'c0e66e', 'eef8b0']; GL = '0a222a'
V = ['1c0c40', '34186c', '54309c', '7c50c4', 'a880e4', 'd0b4f8', 'f8f0ff']; VL = '100628'
def bunch(e, x, y, z, l, sway=0):
    R = [(0, 4), (1, 5), (2, 4), (3, 4), (4, 3), (5, 2), (6, 1)]; P = [(x + (k - (n - 1) / 2) * 4.5 * z + (.5 if j % 2 else -.3) + sway * j * .5, y + j * 3.7 * z, j) for j, n in R for k in range(n)]
    for a, b, j in P[::-1] if False else sorted(P, key=lambda p: (p[1], -abs(p[0] - x))):
        d = l - .035 * (a - x) / z * (a > x) * .6 - .02 * j; orb(e, a, b, 3.05 * z, V, VL, d, behind=(G,), hi=0, back=1, cuts=[.2, .36, .52, .70, .88, 1.0]); e.at = (a, b); e.dots([(a - 1.2 * z, b - 1.2 * z)], V[6]); e.dots([(a - .2 * z, b - 1.3 * z)], V[5]); e.at = None
@size(.9)
def draw(v=0):
    e = Easel(W, H); s = Side(60, v); pole(e, s.x(6), 8, s.x(5), 65, 2.1); pole(e, s.x(54), 8, s.x(55), 65, 2.1); e.dots([(x, 15 + .8 * np.sin(x / 9)) for x in np.arange(5, 56, .5)], '8c8c9c'); e.dots([(x, 16 + .8 * np.sin(x / 9)) for x in np.arange(5, 56, .5)], '343448')
    X, Y = e.grid(); c = s.x(30) + s.s * 2.6 * np.sin((Y - 14) / 8.5); w = 2.8 + 1.5 * np.clip((Y - 40) / 25, 0, 1); m = (Y > 14) & (np.abs(X - c) < w); q = (X - c) / w; e.paint(m, .58 - .32 * q + .16 * np.sin(X * 1.3 - Y * .5) * .7, ['24141a', '44282a', '6c4438', '966450', 'bc8c6c', 'dcb490'], [.2, .36, .52, .68, .84], line='180c14')
    for P in ([(30, 18), (20, 8), (7, 14)], [(30, 18), (40, 8), (53, 14)]): twig(e, s.P(P), 2, ('180c14', '5c3a30', 'a87858'))
    L = lambda x, y, r, a, l: broad(e, s.x(x), y, r, s.a(a), G, GL, .9, 5, .34, s.dim(x, l), e.a.copy(), G, True, G[5], .07, 1)
    for q in ((14, 20, 10.4, 130, -.17), (46, 20, 10.4, 50, -.19), (30, 14, 10.4, 90, -.16), (22, 30, 9, 110, -.19), (39, 30, 9, 70, -.2), (7, 30, 8, 120, -.18), (53, 30, 8, 60, -.19)): L(*q)
    bunch(e, s.x(46), 27, .92, -.04, -.5 * s.s); bunch(e, s.x(14.5), 26, .96, .03, .5 * s.s)
    for q in ((9, 14, 10, 160, .03), (51, 14, 10, 20, .0), (21, 11, 10.4, 200, .06), (39, 11, 10.4, -20, .03), (30, 8, 9.4, 270, .05)): L(*q)
    bunch(e, s.x(30), 28, 1.06, .02)
    for q in ((22, 21, 9.6, 120, .07), (38, 21, 9.6, 56, .03), (30, 17, 9.4, 86, .1)): L(*q)
    for P in ([(8, 22), (3, 26), (4, 31), (7, 30)], [(50, 24), (57, 26), (56, 33), (53, 31)]): e.dots(curve(s.P(P), 50), G[5])
    return e
if __name__ == '__main__': main(draw)
