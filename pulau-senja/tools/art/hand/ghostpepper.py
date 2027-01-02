# The ghost pepper lantern: pale fruit folded like paper lanterns, and somebody has cut two eyes and a small mouth in each. Nobody knows who
from green import *
W, H = 58, 68
G = ['141c34', '24384c', '3c5c5c', '64886c', '98b084', 'c8d4a4', 'f0f4d0']; GL = '0a0e20'
O = ['6c1c14', 'a83c18', 'dc681c', 'f89834', 'ffc464', 'ffe8a4', 'fffbe0']; OL = '300c14'
def lantern(e, x, y, r, l, face=0):
    X, Y = e.grid(); t = (Y - y) / (r * 2.5); w = r * np.interp(t, [0, .08, .3, .55, .8, .94, 1], [.35, .8, 1.06, 1, .66, .3, .08]); m = (t > 0) & (t < 1) & (np.abs(X - x) < w); q = (X - x) / np.maximum(w, .5); cast(e, m, G, O, by=2); rib = np.abs(((np.arcsin(np.clip(q, -1, 1)) / np.pi + .5) * 5) % 1 - .5); glow = np.hypot((X - x) / r, (Y - y - r * 1.15) / r / 1.15); e.paint(m, .96 - .42 * glow - .10 * q + l - .16 * (rib > .40), O, [.18, .34, .50, .66, .82, .97], line=OL); inn = m & ~ring(m)
    for i, j in zip(*np.nonzero(inn & (t < .12))): e.c[i, j] = rgb(G[4] if q[i, j] < .1 else G[2])
    cy = y + r * 1.0; e.at = (x, cy); F = [[(-3, 0), (-2, -1), (-2, 0), (-2, 1), (3, 0), (2, -1), (2, 0), (2, 1), (-1, 4), (0, 3), (1, 4), (0, 4)], [(-3, -1), (-2, 0), (-3, 0), (3, -1), (2, 0), (3, 0), (-2, 3), (-1, 4), (0, 4), (1, 4), (2, 3)], [(-2, -1), (-2, 0), (-3, -1), (-3, 0), (2, -1), (2, 0), (3, -1), (3, 0), (-1, 3), (0, 3), (0, 4), (-1, 4), (1, 3), (1, 4)]][face]; e.dots([(x + a, cy + b) for a, b in F], '3c0c18'); e.dots([(x + a, cy + b) for a, b in F[:1] + F[len(F) // 2:len(F) // 2 + 1]], 'fffbd8') if False else None; e.at = (x, y); e.dots([(x, y - k) for k in range(1, 4)], G[3]); e.at = None
@size(.92)
def draw(v=0):
    e = Easel(W, H); s = Side(58, v); ST = (GL, '34444c', '84987c')
    L = lambda x, y, ln, a, l: lf(e, s.x(x), y, ln, ln * .44, s.a(a), s.dim(x + 6 * np.cos(np.radians(a)), l), G, GL, ('lobe', 2.6, .26), .35, .5, .6, 1, .08, 3, .1)
    for q in ((20, 22, 15, 206, -.14), (38, 21, 15, -24, -.16), (29, 16, 14, -92, -.12), (20, 36, 14, 176, -.16), (39, 36, 14, 6, -.17)): L(*q)
    for P in ([(29, 68), (25, 44), (29, 12)], [(28, 56), (18, 34), (7, 24)], [(28, 54), (40, 34), (50, 23)], [(28, 44), (22, 24), (17, 14)], [(28, 42), (37, 22), (41, 12)]): twig(e, s.P(P), 2, ST)
    for q in ((10, 24, 13, 196, .02), (48, 23, 13, -14, -.01), (17, 14, 13.5, 220, .04), (40, 13, 13.5, -38, .02), (29, 12, 13, -94, .06)): L(*q)
    lantern(e, s.x(46.5), 29, 6, -.05, 1); lantern(e, s.x(11), 30, 6.2, .0, 0); lantern(e, s.x(29), 19, 6.4, .0, 2); lantern(e, s.x(20.5), 40, 6.4, .0, 1); lantern(e, s.x(38), 42, 6.4, -.03, 0)
    for q in ((20, 24, 11.5, 160, .07), (37, 24, 11.5, 20, .05), (28, 44, 11, 60, .03)): L(*q)
    for x, y in ((3, 46), (54, 50), (29, 60), (4, 12)): stamp(e, s.x(x), y, ['.w.', '.w.', 'w..'], dict(w='ffd488'))
    return e
if __name__ == '__main__': main(draw)
