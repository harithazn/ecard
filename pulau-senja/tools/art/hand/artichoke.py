# The artichoke: silver leaves cut like feathers, and on a thick stalk a bud of scales, violet at every tip
from green import *
W, H = 58, 68
G = ['1c3c48', '30605e', '50846e', '7cac88', 'a8ceA0'.lower(), 'd2e8be', 'f2f8e0']; GL = '102c38'
A = ['1e3c34', '2e6044', '4c8a50', '78b45e', 'a8d674', 'd6f09c', 'f8ffd8']; AL = '0e2a2c'
def scale(e, x, y, ln, wd, a, l):
    m = lf(e, x, y, ln, wd, a, l, A, AL, None, 0, .62, .5, 0, over=True, others=(G,), cup=.06); r = np.radians(a); X, Y = e.grid(); u = ((X - x) * np.cos(r) + (Y - y) * np.sin(r)) / ln; w = ((X - x) * -np.sin(r) + (Y - y) * np.cos(r)) / wd; inn = m & ~ring(m); t = inn & (u > .72); e.c[t] = rgb('a064b0'); e.c[t & (w * np.sign(np.sin(r)) * -1 * 1 < -.1)] = rgb('c890d4'); lift(e, [(x + np.cos(r) * ln * k, y + np.sin(r) * ln * k) for k in np.arange(.25, .72, .04)], A, 1, inn)
def bud(e, x, y, z, light=0.):  # round like a fist, pointed at the top; each scale lies over the one above it
    for dx, dy, a, l in ((0, -2, -90, -.12), (-3.6, -1, -104, -.05), (3.6, -1, -76, -.14), (0, 1, -90, .0), (-6.6, 1.5, -116, .0), (6.6, 1.5, -64, -.12), (-3.2, 4, -98, .05), (3.4, 4, -82, -.05), (-8, 5.5, -128, .0), (8, 5.5, -52, -.13), (0, 7, -90, .05), (-5.4, 8, -110, .06), (5.4, 8, -70, -.07), (-8, 9.5, -142, -.02), (8, 9.5, -38, -.14), (-2.8, 11, -96, .02), (3, 11, -84, -.05)): scale(e, x + dx * z, y + dy * z, 12 * z, 5.6 * z, a, light + l)
def cut(e, s, P, by, n=4, z=1.):  # a leaf like a feather: the rib pale and thick, a few broad lobes that point forward
    Q = curve(s.P(P), 60)
    for k in range(n):
        i = int(60 * (.24 + .56 * k / (n - 1))); x, y = Q[i]; t = np.array(Q[min(59, i + 3)]) - np.array(Q[i - 3]); a = np.degrees(np.arctan2(t[1], t[0])); l = z * 12 * np.sin(np.pi * (.28 + .5 * k / (n - 1)))
        for d in (-50, 50): lf(e, x, y, l, l * .42, a + d, .06 - by - .02 * (d * np.cos(np.radians(a)) > 0), G, GL, None, .15, .42, .66, 1)
    lf(e, *Q[44], 13 * z, 5.2 * z, a, .06 - by, G, GL, None, .2, .42, .66, 1); e.dots([(x, y + 1) for x, y in Q[:50]], G[2]); e.dots(Q[:52], G[6]); e.dots([(x + 1, y) for x, y in Q[:30]], G[5])
@size(.9)
def draw(v=0):
    e = Easel(W, H); s = Side(58, v)
    for P, b in (([(28, 62), (17, 44), (11, 38)], .12), ([(30, 62), (41, 44), (47, 38)], .16)): cut(e, s, P, b, 5)
    twig(e, s.P([(29, 66), (30, 46), (29, 26)]), 4, (GL, G[2], G[4])); twig(e, s.P([(30, 56), (39, 50), (43, 41)]), 2, (GL, G[2], G[4]))
    lf(e, s.x(29), 42, 12, 4, s.a(214), .0, G, GL, ('saw', 4, .2), .3); lf(e, s.x(31), 46, 12, 4, s.a(-26), -.05, G, GL, ('saw', 4, .2), .3)
    bud(e, s.x(29), 14, 1.1); bud(e, s.x(44), 34, .66, -.03)
    for P, b in (([(27, 64), (15, 52), (9, 55)], -.02), ([(31, 64), (43, 52), (49, 56)], .02), ([(28, 65), (20, 54), (17, 46)], -.08), ([(30, 65), (38, 56), (41, 48)], -.04)): cut(e, s, P, b, 5)
    return e
if __name__ == '__main__': main(draw)
