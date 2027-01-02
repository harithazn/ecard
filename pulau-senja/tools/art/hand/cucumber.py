# Cucumbers on a frame of two sticks and string: big soft leaves above, the fruit cool and bumpy in their shade
from green import *
W, H = 60, 76
G = ['0c3434', '18543c', '2c7c40', '4ca246', '86cc52', 'bee870', 'ecf8b0']; GL = '082428'
C = ['08261e', '124028', '1e6034', '348840', '60b050', '98d470', 'e0f8b4']; CL = '041a18'
def cuke(e, x, y, ln, r, sway, l):
    Q = curve([(x, y), (x - sway * .6, y + ln * .5), (x + sway, y + ln)], 70); X, Y = e.grid(); D = np.stack([np.hypot(X - a, Y - b) for a, b in Q], -1); i = D.argmin(-1); t = i / 69; w = r * np.interp(t, [0, .1, .5, .9, 1], [.72, .96, 1, .92, .74]); m = D.min(-1) < w; q = np.clip((X - np.array(Q)[i][..., 0]) / np.maximum(w, .5), -1, 1); cast(e, m, G, C, by=2); e.paint(m, .60 - .36 * q - .26 * np.clip(-q - .5, 0, 1) - .1 * t + l, C, [.14, .28, .44, .62, .80, .95], line=CL); inn = m & ~ring(m)
    for k, d in ((-.45, 1), (.05, 1), (.5, 1)): lift(e, [(a + k * r, b) for a, b in Q[8:60]], C, d if k < .4 else 1, inn & ((Y + k * 9).astype(int) % 7 > 1))
    for j, yy in enumerate(np.arange(y + 3, y + ln - 1, 3.6)):
        for kx in (-.55, .15, .7): a = np.interp(yy, [b for _, b in Q], [a for a, _ in Q]) + (kx + .14 * (j % 2)) * r; e.at = (a, yy); inn[min(e.h - 1, px(yy)), min(e.w - 1, px(a))] and (e.dots([(a, yy)], C[6] if kx < .5 else C[4]), e.dots([(a + 1, yy + 1)], C[1])); e.at = None
    X0, Y0 = Q[-1]; e.at = (X0, Y0); e.dots([(X0 - 1, Y0 + r * .5), (X0, Y0 + r * .5), (X0 + 1, Y0 + r * .5)], 'f4d850'); e.dots([(X0, Y0 + r * .5 + 1)], 'd09c28'); e.at = None; e.dots([(x, y - r * .8 - k) for k in range(3)], G[4])
def bloom(e, x, y): stamp(e, x, y, ['..y.y..', '.yYyYy.', 'yYYOYYy', '.yOoOy.', 'yYYOYyo', '.yyYyo.', '..o.o..'], dict(y='f4c028', Y='ffe45c', O='e89818', o='b8701c'))
@size(.88)
def draw(v=0):
    e = Easel(W, H); s = Side(60, v); pole(e, s.x(10), 5, s.x(8), 75, 2.3); pole(e, s.x(49), 4, s.x(52), 75, 2.3); X, Y = e.grid(); m = (np.abs(Y - 11 - (X - 30) * .04 * s.s) < 1.9) & (X > 4) & (X < 56); e.paint(m, .66 - .2 * (Y - 11) / 1.9 + .1 * np.sin(X * .7), WOOD, [.2, .36, .52, .68, .86], line='28101a')
    for x in (20, 30, 40): e.dots([(s.x(x), y) for y in np.arange(13, 74, .5)], 'c8b48c')
    for P_ in ([(30, 75), (20, 52), (38, 34), (16, 10)], [(30, 75), (42, 54), (24, 36), (46, 9)]): vine(e, curve(s.P(P_), 150), (GL, G[3]))
    L = lambda x, y, r, a, l, f=.8: broad(e, s.x(x), y, r, s.a(a), G, GL, f, 5, .3, s.dim(x, l), None, None, True, G[5], .06, 1)
    for x, y, r, a, l in ((18, 30, 10, 120, -.16), (42, 32, 10, 60, -.18), (30, 30, 10, 90, -.16), (16, 54, 9, 130, -.16), (44, 56, 9, 50, -.18), (30, 56, 9, 90, -.18)): L(x, y, r, a, l)
    cuke(e, s.x(39), 32, 27, 4.1, 1.5 * s.s, -.06)
    for x, y, r, a, l in ((46, 24, 11, 40, .0), (13, 26, 11, 140, .04)): L(x, y, r, a, l)
    cuke(e, s.x(16), 34, 30, 4.7, -1.5 * s.s, .03); cuke(e, s.x(29), 36, 31, 4.9, 1 * s.s, .01)
    for x, y, r, a, l in ((22, 15, 11.4, 110, .07), (38, 14, 11.4, 66, .03), (30, 24, 11.4, 92, .09), (48, 50, 8.4, 40, -.02), (8, 52, 8, 150, .0), (43, 66, 8, 50, -.03)): L(x, y, r, a, l)
    for x, y in ((16, 30), (46, 34), (34, 11)): bloom(e, s.x(x), y)
    return e
if __name__ == '__main__': main(draw)
