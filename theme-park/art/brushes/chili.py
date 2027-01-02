# A chili bush: a small tree with a flat crown of pointed leaves; the fruit hangs under it like lanterns, ripe red beside green ones
from flesh import *
W, H = 54, 62
G = ['0a3434', '12503c', '1e7440', '369c44', '68c44a', 'a4e05e', 'dcf694']; GL = '08242c'
R = ['4e0820', '840e28', 'bc1626', 'e62c28', 'fc5a3c', 'ff9c78', 'ffe0cc']; RL = '320418'
L_ = ['123c28', '1f6030', '3a8c34', '6cb83c', 'a6dc50', 'd8f48c', 'f8ffd8']; LL = '08282a'
def blade(e, x, y, ln, wd, ang, light):  # smooth, long, one fold down the middle and a tip that looks down
    X, Y = e.grid(); a = np.radians(ang); dx, dy = X - x, Y - y; u = (dx * np.cos(a) + dy * np.sin(a)) / ln; v = (-dx * np.sin(a) + dy * np.cos(a)) / wd; t = np.clip(u, 0, 1); s = 1 if np.cos(a) > 0 else -1; v = v - .34 * s * t * t; ed = np.sin(np.pi * t ** .58) ** .9; m = (u > 0) & (u < 1) & (np.abs(v) < ed); nx, ny = -np.sin(a) * np.sign(v), np.cos(a) * np.sign(v); side = -(nx * .5 + ny * .8); q = np.abs(v) / np.maximum(ed, .1)
    sh = (np.roll(np.roll(m, 2, 0), 1, 1) | np.roll(m, 1, 0)) & ~m & e.a; shade(e, sh, G, 2); e.paint(m, .5 + light + .22 * side + .05 * q * np.sign(side) + .06 * (1 - t), G, [.15, .28, .41, .55, .69, .84], line=GL); lift(e, [(x + np.cos(a) * k * ln - np.sin(a) * .34 * s * k * k * wd, y + np.sin(a) * k * ln + np.cos(a) * .34 * s * k * k * wd) for k in np.linspace(.06, .8, 40)], G, 1, m & ~ring(m))
def pod(e, x, y, ln, r, bend, ramp, line, light=0.):  # thick below its cap, thinner and thinner, the tip curls aside
    Q = curve([(x, y), (x - bend * .25, y + ln * .5), (x + bend, y + ln)], 50); D = np.stack([np.hypot(e.grid()[0] - a, e.grid()[1] - b) for a, b in Q], -1); i = D.argmin(-1); t = i / 49; w = r * np.interp(t, [0, .12, .5, .82, 1], [.86, 1, .86, .5, .22]); m = D.min(-1) < w; c = np.array(Q)[i][..., 0]; q = np.clip((e.grid()[0] - c) / np.maximum(w, .6), -1, 1)
    sh = (np.roll(np.roll(m, 1, 0), 2, 1) | np.roll(m, 1, 1)) & ~m & e.a; shade(e, sh, G, 2); shade(e, sh, ramp, 1); e.paint(m, .62 - .36 * q - .28 * np.clip(-q - .55, 0, 1) - .14 * t + light, ramp, [.14, .30, .46, .64, .80, .95], line=line); inn = m & ~ring(m)
    for k in range(int(.14 * 50), int(.62 * 50)): a, b = Q[k]; lift(e, [(px(a - r * .42) , px(b))], ramp, 2 if k < 17 else 1, inn, 1)
    for k in range(int(.3 * 50), int(.8 * 50)): a, b = Q[k]; lift(e, [(px(a + r * .62), px(b))], ramp, 1, inn, 1)
    e.at = (x, y); e.dots([(x - 2, y - 1), (x - 1, y - 2), (x, y - 2), (x + 1, y - 2), (x + 2, y - 1), (x - 2, y), (x - 1, y - 1), (x, y - 1), (x + 1, y - 1), (x + 2, y)], G[2]); e.dots([(x - 1, y - 2), (x - 2, y - 1), (x - 1, y - 1), (x - 2, y)], G[4]); e.dots([(x, y - 3), (x, y - 4)], G[5]); e.dots([(x + 1, y - 3), (x + 1, y - 4)], G[1]); e.at = None
def star(e, x, y):
    e.at = (x, y); M = ['...w...', '.w.w.w.', '..wgw..', 'wwgyOww', '..wow..', '.w.v.w.', '...v...']; c = dict(w='fbfbff', g='d8e8c0', y='f4c838', O='b0882c', o='d8c8e8', v='c4b4dc'); [e.dots([(x - 3 + i, y - 3 + j)], c[k]) for j, r in enumerate(M) for i, k in enumerate(r) if k != '.']; e.at = None
@size(.9)
def draw(v=0):
    e = Easel(W, H); mx = lambda x: 54 - x if v else x; ma = lambda a: 180 - a if v else a; dim = lambda l, x: l - .07 * (mx(x) > 28)
    def leaves(F):
        for x, y, ln, wd, a, l in F: blade(e, mx(x), y, ln, wd, ma(a), dim(l, x + 8 * np.cos(np.radians(a))))
    def twig(Q, w=2): q = curve([(mx(x), y) for x, y in Q], 70); e.dots([(x - 1, y) for x, y in q] + [(x + w, y) for x, y in q], GL); e.dots([(x + w - 1, y) for x, y in q], '3c6a34'); e.dots(q, '86b050')
    leaves([(27, 24, 18, 5, -150, -.2), (28, 24, 18, 5, -32, -.2), (27, 22, 18, 5, -112, -.2), (28, 22, 18, 5, -70, -.2), (20, 26, 15, 5, 160, -.22), (35, 26, 15, 5, 18, -.22), (24, 28, 14, 5, 110, -.24), (32, 28, 14, 5, 66, -.24)])
    twig([(27, 61), (28, 46), (27, 30)], 3); twig([(27, 42), (20, 34), (12, 28)]); twig([(28, 40), (36, 34), (43, 28)]); twig([(28, 34), (26, 24), (22, 16)]); twig([(28, 34), (31, 24), (34, 16)])
    s = -1 if v else 1
    pod(e, mx(37), 34, 15, 3.6, 3 * s, L_, LL, -.02); pod(e, mx(18), 33, 16, 3.7, -2 * s, R, RL, .0)
    leaves([(17, 24, 15, 5.2, -176, .0), (38, 24, 15, 5.2, -2, .0), (22, 17, 15, 5.2, -146, .03), (33, 17, 15, 5.2, -38, .0), (27, 16, 15.5, 5.2, -98, .05), (28, 36, 14, 4.8, 150, -.12), (29, 36, 14, 4.8, 24, -.14)])
    pod(e, mx(8.5), 29, 15, 3.9, -2.5 * s, R, RL, .03); pod(e, mx(46), 29, 15, 3.9, 2.5 * s, R, RL, -.03)
    leaves([(20, 20, 16, 5.4, 150, .07), (35, 20, 16, 5.4, 28, .04), (18, 31, 13, 4.6, 128, -.02), (37, 31, 13, 4.6, 52, -.04)])
    pod(e, mx(33), 36, 17, 4.1, 2 * s, R, RL, -.01); pod(e, mx(22), 35, 18, 4.3, -3 * s, R, RL, .03)
    leaves([(27, 20, 17, 5.6, 118, .08), (29, 21, 16, 5.4, 60, .04), (24, 15, 14, 5, -166, .09), (31, 15, 14, 5, -14, .05)])
    for x, y in ((16, 17), (38, 24), (29, 10)): star(e, int(mx(x)), y)
    return e
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(1).image()], sys.argv[1], 11)
