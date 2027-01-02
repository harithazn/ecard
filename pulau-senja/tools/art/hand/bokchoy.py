# Bok choy: thick white spoons packed round a heart, each opening into a dark, blistered, shining leaf
from green import *
W, H = 46, 44
G = ['082c34', '0e4438', '18643c', '2c8a42', '58b44a', '98d85c', 'dcf49a']; GL = '061e28'
C = ['5c7c74', '8ca894', 'b8ccac', 'dce6c8', 'f2f6e2', 'ffffff', 'ffffff']; CL = '28443e'
def spoon(e, x, y, tx, ty, w, light, leaf=(15, 8)):
    a = np.degrees(np.arctan2(ty - y, tx - x)); L = np.hypot(tx - x, ty - y); ca, sa = np.cos(np.radians(a)), np.sin(np.radians(a)); lx, ly = x + ca * L * .42, y + sa * L * .42
    m = lf(e, lx, ly, leaf[0], leaf[1], a, light, G, GL, ('wave', 2.6, .09), .18, .58, .5, 0, .2, 3.6, .3, others=(C,)); plume(e, [(x, y), (x + ca * L * .5 - sa * 1, y + sa * L * .5 + ca * 1), (x + ca * L * .86, y + sa * L * .86)], (w, w * .86, w * .34, .5), C, CL, -light * .5, 40, [.2, .34, .48, .62, .76, .9], 1)
    e.dots([(x + ca * L * k, y + sa * L * k) for k in np.linspace(.84, 1.3, 20) if thin(m, 2)[min(e.h - 1, max(0, px(y + sa * L * k) - 1)), min(e.w - 1, max(0, px(x + ca * L * k) - 1))]], 'c8e0a4')
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(46, v)
    for x, y, tx, ty, w, l, lf_ in ((21, 36, 13, 9, 3.6, -.18, (20, 10)), (25, 36, 33, 9, 3.6, -.2, (20, 10)), (20, 38, 5, 18, 4, -.02, (19, 9.4)), (26, 38, 41, 18, 4, -.06, (19, 9.4)), (23, 37, 24, 6, 4, -.08, (22, 11)),
                                   (18, 40, 5, 31, 4, .05, (16, 8)), (28, 40, 41, 31, 4, .0, (16, 8)), (21, 41, 15, 17, 4.8, .1, (19, 9.6)), (26, 41, 32, 18, 4.8, .05, (18, 9.2))): spoon(e, s.x(x), y, s.x(tx), ty, w, s.dim(tx, l), lf_)
    return e
if __name__ == '__main__': main(draw)
