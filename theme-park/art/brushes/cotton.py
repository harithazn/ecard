# Cotton: burst pods with snow in them. Each boll is four soft cushions in a brown claw
from green import *
W, H = 54, 58
G = ['12302e', '244c38', '3c6e40', '5e9448', '8cba54', 'bcdc70', 'e8f4ac']; GL = '0a1e26'
C = ['5c5c80', '8c8cac', 'bcbcd0', 'e0dfe6', 'f6f3ee', 'ffffff', 'ffffff']; CL = '2c2c48'
HU = ['2c1410', '50281a', '7c4428', 'a8683c', 'd09858', 'ecc488', 'fce8b8']
def boll(e, x, y, z, l=0.):  # the dry claw lies open behind, the cotton swells out over it, four rooms with soft seams
    for a in (158, 22, 100, 68): lf(e, x, y + 1.5 * z, 9.8 * z, 3.4 * z, a, .0, HU, '200c10', None, .0, .6, .6, 1, others=(G, C))
    f = grow(1.6 * z, ball((x - 3.9 * z, y - .6 * z, 0), (4.7 * z, 4.5 * z, 4 * z)), ball((x + 3.9 * z, y - .4 * z, 0), (4.7 * z, 4.5 * z, 4 * z)), ball((x, y - 4.2 * z, 0), (4.8 * z, 4.3 * z, 4 * z)), ball((x + .2 * z, y + 2 * z, 2 * z), (4.8 * z, 4.4 * z, 4 * z))); m = orb(e, x, y, 6 * z, C, CL, l + .06, behind=(G, HU), hi=0, back=0, cuts=[.12, .26, .42, .58, .74, .95], f=f); inn = m & ~ring(m)
    for P in ([(x - 7 * z, y - 3.4 * z), (x - 3 * z, y - 1.6 * z), (x - 1 * z, y + 1 * z)], [(x + 7 * z, y - 3.2 * z), (x + 3.2 * z, y - 1.6 * z), (x + 1.6 * z, y + .6 * z)], [(x - 4.6 * z, y + 4 * z), (x - 2.6 * z, y + 1.4 * z), (x - .2 * z, y - 1 * z)], [(x + 4.8 * z, y + 4 * z), (x + 3.2 * z, y + 1.4 * z), (x + .6 * z, y - 1 * z)]): lift(e, curve(P, 30), C, -2, inn); lift(e, [(a, b - 1) for a, b in curve(P, 30)], C, 1, inn)
    for dx, dy in ((-4, -2.4), (.4, -6), (3.6, -2.2), (-.6, 1.6)): lift(e, [(x + dx * z, y + dy * z), (x + dx * z + 1, y + dy * z), (x + dx * z, y + dy * z + 1)], C, 1, inn)
@size(.9)
def draw(v=0):
    e = Easel(W, H); s = Side(54, v)
    L = lambda x, y, r, a, l: broad(e, s.x(x), y, r, s.a(a), G, GL, .84, 3, .36, s.dim(x, l), e.a.copy(), G, True, None, .02, 1)
    for q in ((18, 26, 11, 200, -.16), (37, 25, 11, -20, -.18), (27, 22, 11, -90, -.15), (16, 42, 11, 170, -.18), (39, 42, 11, 10, -.19), (27, 36, 11, 90, -.18)): L(*q)
    for P in ([(27, 58), (22, 44), (12, 34)], [(28, 58), (34, 44), (43, 32)], [(27, 58), (28, 36), (25, 16)], [(28, 50), (36, 46), (40, 48)]): twig(e, s.P(P), 2, ('1c1018', '6c4030', 'a87450'))
    for q in ((9, 30, 10, 190, .0), (45, 29, 10, -14, -.03), (19, 17, 10.5, 226, .03), (35, 16, 10.5, -46, .0), (14, 48, 10.5, 150, .0), (41, 50, 10, 40, -.03), (22, 48, 10, 100, .02)): L(*q)
    boll(e, s.x(41), 24, .92, -.05); boll(e, s.x(13), 25, 1, .03); boll(e, s.x(27), 12, 1, .0); boll(e, s.x(40), 42, .88, -.05); boll(e, s.x(15), 43, .82, .0); boll(e, s.x(27), 33, 1.12, .03)
    for q in ((20, 31, 7.6, 160, .06), (34, 30, 7.6, 30, .02), (28, 48, 8.4, 84, .03)): L(*q)
    return e
if __name__ == '__main__': main(draw)
