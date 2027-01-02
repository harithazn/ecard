# Long beans: one tall pole, the vine goes round and round it, and the beans hang down in pairs nearly to the ground
from green import *
W, H = 50, 84
G = ['0e3430', '1a5438', '2e7c3c', '4fa642', '86cc4e', 'bce66a', 'e8f8a8']; GL = '08242a'
B = ['123c24', '22602c', '3c8c34', '6cb83c', 'a8dc54', 'dcf48c', 'f8ffd0']; BL = '0a2420'
def bean(e, x, y, ln, sway, light):
    Q = curve([(x, y), (x + sway * .2, y + ln * .5), (x + sway, y + ln)], 80); D = np.stack([np.hypot(e.grid()[0] - a, e.grid()[1] - b) for a, b in Q], -1); i = D.argmin(-1); t = i / 79; w = np.interp(t, [0, .06, .9, 1], [.8, 2.1, 1.95, .7]); m = D.min(-1) < w; q = (e.grid()[0] - np.array(Q)[i][..., 0]) / w; cast(e, m, G, B, by=1, dy=1); e.paint(m, .66 - .34 * q + light - .1 * t, B, CUT, line=BL)
    for k in range(6, 78, 7): a, b = Q[k]; lift(e, [(a - .4, b), (a - .4, b + 1)], B, 1, m & ~ring(m)); lift(e, [(a, b + 2.6)], B, -1, m & ~ring(m))
def bloom(e, x, y): stamp(e, x, y, ['.pPp.', 'pPwPp', '.vyv.', '..v..'], dict(p='b890e4', P='dcc0fa', w='fbf2ff', y='f8dc70', v='7c54b4'))
@size(.9)
def draw(v=0):
    e = Easel(W, H); s = Side(50, v); D = 4
    def tri(x, y, ln, a, l):  # three heart leaves on one stalk, the middle one the longest
        y += D; x = s.x(x); a = s.a(a); r = np.radians(a); tx, ty = x + np.cos(r) * ln * .4, y + np.sin(r) * ln * .4; vine(e, curve([(x, y), (tx, ty)], 20), (GL, G[4]))
        for d, z, dl in ((-58, .8, .0), (58, .8, -.04), (0, 1, .03)): lf(e, tx, ty, ln * z, ln * .43 * z, a + d, s.dim(tx - 0 if not v else tx, l + dl) if not v else l + dl - .07 * (tx > 26), G, GL, None, .35, .46, .74, 1, .12, 3.4, .2)
    for x, y, ln, a, l in ((25, 26, 11, 200, -.18), (25, 28, 11, -18, -.18), (25, 46, 11, 190, -.18), (25, 50, 11, -8, -.18)): tri(x, y, ln, a, l)
    for x, y, ln, sw in ((17, 40, 26, -2), (33, 38, 30, 2)): bean(e, s.x(x), y + D, ln, sw * s.s, s.dim(x, -.1))
    pole(e, s.x(25), 1, s.x(25.5), 83, 2.3); vine(e, [(25.3 + 4.4 * np.sin(y / 5.2 + v), y) for y in np.arange(12, 82, .4)], (GL, G[4]))
    for x, y, ln, a, l in ((24, 20, 12, 208, .0), (26, 17, 12, 16, .0), (25, 31, 13, 158, .0), (26, 35, 13, -24, -.02), (25, 12, 10.5, 238, .05), (26, 11, 10.5, -46, .02)): tri(x, y, ln, a, l)
    for x, y, ln, sw in ((10, 37, 34, -3), (20, 41, 33, -1), (30, 42, 32, 1), (41, 38, 35, 3)): bean(e, s.x(x), y + D, ln, sw * s.s, s.dim(x, .03))
    for x, y, ln, a, l in ((22, 30, 12, 160, .06), (29, 30, 12, 22, .03), (25, 24, 12, 110, .07)): tri(x, y, ln, a, l)
    for x, y in ((13, 24), (38, 20), (27, 13)): bloom(e, s.x(x), y + D)
    return e
if __name__ == '__main__': main(draw)
