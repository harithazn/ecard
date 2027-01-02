# The singing bellflower: silver arches, and on each a row of glass bells in the colour of the sky before rain. Small rings in the air where one of them hums
from green import *
W, H = 60, 66
G = ['142c4c', '1e4c68', '2c7480', '44a094', '78ccac', 'b0eccc', 'e6fff0']; GL = '0a1a34'
B = ['142468', '2444a0', '3478d0', '4cb0ec', '84dcf8', 'c4f6ff', 'ffffff']; BL = '0c1440'
def bell(e, x, y, z, l=0., lean=0):  # hangs from a hook: shoulders round, the mouth flares into five points, the clapper is a spark
    X, Y = e.grid(); t = (Y - y) / (12 * z); w = z * np.interp(t, [0, .12, .5, .8, 1], [1.6, 3.6, 4.4, 5.4, 7.2]); c = x + lean * t * 2; q = (X - c) / w; m = (t > 0) & (t < 1 - .16 * np.abs(np.cos(q * np.pi * 1.25)) ** .6) & (np.abs(q) < 1); cast(e, m, G, B, by=2); e.paint(m, .60 - .30 * q - .22 * np.clip(-q - .55, 0, 1) + .12 * (t - .5) + l, B, [.14, .28, .42, .58, .76, .94], line=BL); inn = m & ~ring(m); lift(e, [(c_ - w_ * .4, yy) for yy in np.arange(y + 2.5 * z, y + 8 * z, .5) for c_, w_ in ((x, 4.2 * z),)], B, 2, inn); lift(e, [(x + 2.2 * z + k * .1, y + 3 * z + k) for k in np.arange(0, 6 * z, .5)], B, -1, inn)
    e.at = (x, y); e.dots([(x - 1, y), (x, y), (x + 1, y), (x, y - 1)], G[4]); e.at = None; cy = y + 12.4 * z; e.at = (x + lean * 2, cy); e.dots([(x + lean * 2, cy - 1), (x + lean * 2, cy)], 'ffe88c'); e.dots([(x + lean * 2, cy + 1)], 'e0a030'); e.at = None
@size(.9)
def draw(v=0):
    e = Easel(W, H); s = Side(60, v); ST = (GL, G[2], G[5])
    L = lambda P, R, l: plume(e, s.P(P), R, G, GL, l + .06 * (s.x(P[-1][0]) > 31), 50, CUT, 1)
    for P, l in (([(28, 64), (16, 46), (6, 42)], .14), ([(32, 64), (44, 46), (54, 42)], .17)): L(P, (1.6, 3.4, 3, .5), l)
    def arch(P, hangs, w=2):
        q = curve(s.P(P), 120); twig(e, q, w, ST, raw=1); X, Y = q[-1]; e.dots([(X + a, Y + b) for a, b in ((0, 1), (-1 * s.s, 2), (-2 * s.s, 2), (-3 * s.s, 1))], G[5])
        for t, z, l in hangs: x, y = q[int(t * 119)]; e.dots([(x, y + 1), (x, y + 2)], G[4]); bell(e, x, y + 3, z * 1.16, l, .4 * s.s)
    arch([(31, 64), (34, 16), (44, 0), (57, 16)], ((.62, .8, -.05), (.8, .9, -.03), (.97, .74, -.05)))
    arch([(29, 64), (26, 18), (16, 2), (3, 18)], ((.60, .8, .0), (.78, .9, .03), (.96, .74, .02)))
    arch([(30, 65), (34, 32), (40, 20), (46, 30)], ((.66, .84, -.02), (.95, .8, -.04)), 1); arch([(30, 65), (24, 34), (18, 22), (12, 32)], ((.66, .86, .03), (.95, .8, .02)), 1); arch([(30, 65), (30, 20), (31, 8), (32, 16)], ((.84, 1.06, .04),), 2)
    for P, l in (([(28, 65), (20, 54), (8, 56)], .0), ([(32, 65), (40, 54), (52, 56)], .03), ([(29, 65), (24, 52), (18, 46)], -.05), ([(31, 65), (37, 52), (43, 47)], -.02), ([(30, 65), (29, 54), (32, 44)], -.06)): L(P, (1.6, 3.6, 3.1, .5), l)
    for cx, cy, r in ((31.5, 32, 11), (31.5, 32, 14)):  # the hum: two broken rings round the middle bell
        for a in np.linspace(.35, .95, 9) * np.pi if r < 12 else np.linspace(.42, .86, 9) * np.pi:
            x, y = cx + np.cos(a) * r * 1.0, cy - 6 + np.sin(a) * r
            if not e.has(x, y): e.dots([(x, y)], 'd8fbff' if r < 12 else '9ce4f4')
    return e
if __name__ == '__main__': main(draw)
