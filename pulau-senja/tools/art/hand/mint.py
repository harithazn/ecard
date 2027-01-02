# Mint: stems standing close, leaves in crossed pairs, each pair smaller than the one under it, and lilac spires for the bees
from green import *
W, H = 46, 50
G = ['06303c', '0c4c48', '14705a', '24966a', '4cbe80', '8ce09c', 'd0f6c4']; GL = '041e2a'
F = ['4c3484', '7c5cc0', 'ae90e8', 'd8c6fc', 'f6eeff']
def leaf_(e, x, y, ln, a, l, w=.5): lf(e, x, y, ln, ln * w, a, l, G, GL, ('saw', 5, .15), .22, .52, .58, 1, .17, 3.2, .2)
def spire(e, x, y, n):  # whorls of tiny flowers, one over the other, smaller toward the tip
    X0, Y0 = e.grid()
    for k in range(n): w = 4.2 - k * .62; yy = y - k * 3.1; m = ((X0 - x) / w) ** 2 + ((Y0 - yy) / 2.3) ** 2 < 1; e.paint(m, .58 - .22 * (X0 - x) / w - .25 * (Y0 - yy) / 2, F, [.25, .45, .65, .85], line='2c1c58'); e.dots([(x - w * .45, yy - .6)], F[4]); e.dots([(x + w * .3, yy + .4)], F[1])
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(46, v)
    for x, y, n in ((13, 20, 5), (33, 21, 5), (23, 15, 5)): twig(e, [(s.x(x), 44), (s.x(x), y)], 2, (GL, '2c6c5c', '7cac84')); spire(e, s.x(x), y, n)
    for x, y, ln, a, l in ((13, 26, 12, 222, -.18), (13, 23, 11, -34, -.2), (33, 24, 11, 212, -.2), (33, 27, 12, -44, -.2), (23, 20, 12, 218, -.12), (23, 19, 12, -40, -.14), (13, 30, 14, 184, -.1), (33, 30, 14, -4, -.12), (23, 26, 13, 214, -.06), (23, 26, 13, -34, -.08),
                           (14, 33, 15, 150, .02), (32, 33, 15, 30, -.02), (16, 29, 14, 232, .03), (30, 29, 14, -52, -.02), (23, 29, 15, 176, .05), (23, 29, 15, 4, .02), (14, 37, 15, 168, -.02), (32, 37, 15, 12, -.04), (18, 36, 15.5, 140, .07), (28, 36, 15.5, 40, .03), (23, 33, 15, 96, .1), (20, 31, 11, 228, .08), (26, 31, 11, -48, .05)): leaf_(e, s.x(x), y, ln, s.a(a), s.dim(x + 7 * np.cos(np.radians(a)), l))
    return e
if __name__ == '__main__': main(draw)
