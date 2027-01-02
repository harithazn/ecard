# An eggplant bush: wide soft leaves with a wavy edge on violet stems, heavy fruit that pulls the branches down, one flower still open
from flesh import *
W, H = 56, 66
G = ['102c3c', '17464a', '276650', '428a54', '6cae5c', 'a0cc6c', 'd4e88c']; GL = '0a2030'
P = ['160828', '2c1048', '481c70', '6c2e9c', '9a50c4', 'c88ae6', 'f2d4fc']; PL = '0e0420'
V = ['2c1438', '54285c', '84447c', 'b06c98']
def leaf_(e, x, y, ln, wd, ang, light, seed=0., over=True):  # broad, soft, five slow waves along its edge, hanging at the tip
    X, Y = e.grid(); a = np.radians(ang); dx, dy = X - x, Y - y; u = (dx * np.cos(a) + dy * np.sin(a)) / ln; v = (-dx * np.sin(a) + dy * np.cos(a)) / wd; t = np.clip(u, 0, 1); v = v - .22 * t * t * (1 if np.cos(a) > 0 else -1); ed = np.sin(np.pi * t ** .68) ** .62 * (1 - .13 * (.5 + .5 * np.cos((t * 2.8 + seed) * 2 * np.pi))); m = (u > 0) & (u < 1) & (np.abs(v) < ed)
    nx, ny = -np.sin(a) * np.sign(v), np.cos(a) * np.sign(v); side = -(nx * .5 + ny * .8); q = np.abs(v) / np.maximum(ed, .1); vp = (t * 3.6 - q * 1.0 + seed) % 1; puff = np.sin(vp * np.pi) ; L = .47 + light + .16 * side + .12 * (puff - .5) - .08 * (q > .86) * (side < 0) + .07 * (1 - t)
    sh = (np.roll(np.roll(m, 2, 0), 1, 1) | np.roll(m, 1, 0)) & ~m & e.a
    if over: shade(e, sh, G, 2); shade(e, sh, P, 1)
    e.paint(m, L, G, [.16, .28, .41, .55, .69, .84], line=GL); rib = [(x + np.cos(a) * k * ln - np.sin(a) * .22 * k * k * wd * (1 if np.cos(a) > 0 else -1), y + np.sin(a) * k * ln + np.cos(a) * .22 * k * k * wd * (1 if np.cos(a) > 0 else -1)) for k in np.linspace(.03, .84, 46)]; lift(e, rib, G, 1, m & ~ring(m)); e.dots([(int(p), int(q)) for p, q in rib[:9]], V[3]); return m
def fruit(e, x, y, ln, r, lean=0., light=0.):  # hangs from its cap; light falls on the left shoulder as a long streak
    f = grow(4, ball((x, y + r * .8, 0), (r * .74, r * .9, r * .74)), ball((x + lean * .6, y + ln * .58, 0), (r * .92, ln * .36, r * .92)), ball((x + lean, y + ln - r, 0), (r, r * 1.02, r))); m, N = model(W, H, f, 0, 11); sh = (np.roll(np.roll(m, 2, 0), 2, 1) | np.roll(m, 1, 1)) & ~m & e.a; shade(e, sh, G, 2)
    e.paint(m, lit(N, .06, .12) + light, P, [.22, .42, .58, .74, .90, 1.02], line=PL); X, Y = e.grid(); inn = m & ~ring(m); back = inn & ~np.roll(inn, -1, 1) & (Y > y + ln * .4); lift(e, [(b, a) for a, b in zip(*np.nonzero(back))], P, 2, inn, 1)
    hx, hy, n = px(x - r * .46), px(y + 7), px(ln * .46); [lift(e, [(hx, hy + k)], P, 2 if k in (1, 2, 3, 4) else 1, inn, 1) for k in range(n) if k != 6]; lift(e, [(hx + 1, hy + 2), (hx + 1, hy + 3)], P, 1, inn, 1)
    w = int(r * .95); cap = [(dx, dy) for dx in range(-w, w + 1) for dy in range(-2, 5) if abs(dx) * .8 + max(0, dy) * (1.15 if (dx + 9) % 3 else .62) < w * .92 and dy >= -2 + abs(dx) * .5]
    e.at = (x, y + 1); C = set(cap); col = lambda dx, dy: GL if (dx, dy + 1) not in C else G[5] if dx < -w * .2 and dy < 2 else G[4] if dx < w * .3 else G[2]; [e.dots([(int(x) + dx, int(y) + 1 + dy)], col(dx, dy)) for dx, dy in cap]; e.at = None
def bloom(e, x, y):
    e.at = (x, y); M = ['..vv...', '.vwwvv.', 'vwvyvwv', '.vyYywv', 'vwvyvvv', 'vvwwv..', '..vv...']; c = dict(v='a874dc', w='d8b8f8', y='f0b428', Y='ffe070'); [e.dots([(x - 3 + i, y - 3 + j)], c[k]) for j, r in enumerate(M) for i, k in enumerate(r) if k != '.']; e.dots([(x - 2, y + 4), (x - 1, y + 4), (x + 3, y + 2)], '5c3494'); e.at = None
@size(.86)
def draw(v=0):
    e = Easel(W, H); mx = lambda x: 56 - x if v else x; ma = lambda a: 180 - a if v else a; dim = lambda l, x: l - .06 * (mx(x) > 30)
    def leaves(F):
        for x, y, ln, wd, a, l, s in F: leaf_(e, mx(x), y, ln, wd, ma(a), dim(l, x + 8 * np.cos(np.radians(a))), s)
    def twig(Q, w=2): q = curve([(mx(x), y) for x, y in Q], 70); e.dots([(x - 1, y) for x, y in q] + [(x + w, y) for x, y in q], '1c0c28'); e.dots([(x + w - 1, y) for x, y in q], V[1]); e.dots(q, V[3])
    leaves([(24, 26, 19, 9, -136, -.2, .2), (33, 26, 19, 9, -42, -.2, .6), (22, 36, 17, 9, 172, -.2, .1), (35, 37, 17, 9, 12, -.2, .5), (28, 24, 18, 9, -92, -.16, .4)])
    twig([(28, 66), (29, 50), (27, 40), (28, 24)], 3); twig([(28, 46), (20, 38), (12, 32)]); twig([(28, 44), (37, 36), (45, 34)]); twig([(28, 34), (24, 24), (20, 18)]); twig([(28, 32), (34, 24), (38, 18)])
    leaves([(21, 19, 18, 9, -164, .0, .3), (37, 18, 18, 9, -18, .0, .1), (27, 20, 19, 9.6, -106, .05, .5), (31, 22, 16, 8.6, -58, -.02, .8)])
    fruit(e, mx(44), 34, 23, 5.8, 1 if not v else -1, -.03)
    leaves([(36, 27, 18, 8.6, 4, .03, .4), (20, 27, 19, 9, 178, .06, .6)])
    fruit(e, mx(12), 34, 23, 6, -1 if not v else 1, .02); fruit(e, mx(28), 36, 26, 6.8, .5, .02)
    leaves([(27, 22, 20, 8.4, 142, .05, .2), (31, 23, 21, 8, 40, .02, .9)]); bloom(e, int(mx(33)), 23); 
    return e
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(1).image()], sys.argv[1], 11)
