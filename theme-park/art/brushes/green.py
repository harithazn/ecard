# Brushes for plants. Only brushes: where a leaf sits, how it bends and what grows under it is decided in each drawing, never here
from flesh import *
class Side:  # the same plant drawn a second time, turned round: places are mirrored, the light is not
    def __init__(s, w, v): s.w, s.v = w, v; s.s = -1 if v else 1
    def x(s, x): return s.w - x if s.v else x
    def a(s, a): return 180 - a if s.v else a
    def P(s, P): return [(s.x(x), y) for x, y in P]
    def dim(s, x, l=0., by=.07, mid=None): return l - by * (s.x(x) > (mid or s.w / 2) + 1)
def cast(e, m, *ramps, by=2, dx=1, dy=2):  # the shade a part throws on what lies behind it
    sh = (np.roll(np.roll(m, dy, 0), dx, 1) | np.roll(m, 1, 0)) & ~m & e.a
    for r in ramps: shade(e, sh, r, by)
CUT = [.16, .29, .42, .56, .70, .86]
# one leaf. edge: ('wave'|'saw'|'lobe', how many, how deep). bend: the tip looks down by this much of its width. puff: the cushions between its veins
def lf(e, x, y, ln, wd, ang, light, G, line, edge=None, bend=.3, fat=.62, pw=.7, rib=1, puff=.0, vn=4., seed=0., over=True, others=(), cup=0., stem=None, ribc=None):
    X, Y = e.grid(); a = np.radians(ang); ca, sa = np.cos(a), np.sin(a); dx, dy = X - x, Y - y; u = (dx * ca + dy * sa) / ln; v = (-dx * sa + dy * ca) / wd; t = np.clip(u, 0, 1); s = 1 if ca >= 0 else -1; v = v - bend * s * t * t; ed = np.sin(np.pi * t ** fat) ** pw
    if edge:
        k, n, d = edge; f = (t * n + seed) % 1; ed = ed * (1 - d * ((.5 + .5 * np.cos(f * 2 * np.pi)) if k == 'wave' else (1 - f) if k == 'saw' else np.abs(f - .5) ** 1.4 * 2.6))
    m = (u > 0) & (u < 1) & (np.abs(v) < ed); nx, ny = -sa * np.sign(v), ca * np.sign(v); side = -(nx * .5 + ny * .8); q = np.abs(v) / np.maximum(ed, .1); L = .5 + light + .19 * side + .05 * (1 - 2 * t) + cup * (q - .5) * np.sign(side)
    if puff: L = L + puff * (np.sin(((t * vn - q * .9 + seed) % 1) * np.pi) - .55)
    if over: cast(e, m, G, *others)
    e.paint(m, L, G, CUT, line=line); R = [(x + ca * k * ln - sa * bend * s * k * k * wd, y + sa * k * ln + ca * bend * s * k * k * wd) for k in np.linspace(.03, .82, 50)]
    if rib: lift(e, R, G, rib, m & ~ring(m))
    if ribc: e.dots([p for p in R if m[min(e.h - 1, max(0, px(p[1]) - 1)), min(e.w - 1, max(0, px(p[0]) - 1))]], ribc)
    if stem: e.dots(R[:stem[0]], stem[1])
    return m
def twig(e, Q, w, cols, n=80, raw=0):  # cols: line, dark, light
    q = Q if raw else curve(Q, n); e.dots([(x - 1, y) for x, y in q] + [(x + w, y) for x, y in q], cols[0]); [e.dots([(x + k, y) for x, y in q], cols[1]) for k in range(1, w)]; e.dots(q, cols[2])
def vine(e, q, cols): e.dots([(x, y - 1) for x, y in q] + [(x, y + 1) for x, y in q] + [(x - 1, y) for x, y in q] + [(x + 1, y) for x, y in q], cols[0]); e.dots(q, cols[1])
def orb(e, x, y, r, ramp, line, light=0., ry=None, behind=(), hi=1, back=1, cuts=None, f=None, tall=12):  # a fruit: cushion light, a spark upper left, light thrown back lower right
    ry = ry or r; m, N = model(e.W, e.H, f or ball((x, y, 0), (r, ry, r)), 0, tall); cast(e, m, ramp, *behind, by=1); e.paint(m, lit(N, .14, .15) + light, ramp, cuts or [.17, .33, .50, .70, .88, .97], line=line); inn = m & ~ring(m); X, Y = e.grid()
    if back: b = inn & (np.hypot((X - x + 1.1) / r, (Y - y + 1.3) / ry) > .96) & (X > x) & (Y > y); lift(e, [(p, q) for q, p in zip(*np.nonzero(b))], ramp, 1, inn, 1)
    if hi: hx, hy = px(x - r * .45) , px(y - ry * .4); lift(e, [(hx, hy), (hx + 1, hy), (hx, hy + 1)], ramp, 1, inn, 1); e.at = (x - r * .45, y - ry * .4); e.dots([(x - r * .45, y - ry * .4)], ramp[-1]); e.at = None
    return m
def stamp(e, x, y, rows, cols):  # set dot by dot; x, y is its middle and its dots always stay together
    w, h = max(map(len, rows)) // 2, len(rows) // 2; x0, y0 = px(x) - 1 - w, px(y) - 1 - h
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c not in '. ' and 0 <= x0 + i < e.w and 0 <= y0 + j < e.h: e.c[y0 + j, x0 + i] = rgb(cols[c]); e.a[y0 + j, x0 + i] = True
EARTH = ['24141c', '3c2226', '583430', '78503c', '98704e']
def earth(e, x0, x1, y, h, seed=2):  # a low heap of opened soil with crumbs
    X, Y = e.grid(); c, w = (x0 + x1) / 2, (x1 - x0) / 2; d = np.sqrt(np.clip(1 - ((X - c) / w) ** 2, 0, 1)); top = y - h * .55 * d + .9 * np.sin(X * 1.1 + seed) + .5 * np.sin(X * 2.7); m = (Y > top) & (Y < y + h * .5 * d + .6 * np.sin(X * 1.7)) & (np.abs(X - c) < w); L = .72 - .13 * (Y - top) + .2 * np.random.default_rng(seed).uniform(-1, 1, (e.h, e.w)); e.paint(m, L, EARTH, [.16, .36, .58, .8], line='180c14'); return m
WOOD = ['3a1c20', '5e3428', '885038', 'ae7448', 'd09a5e', 'e8c084']
def pole(e, x0, y0, x1, y1, w=2.3, ramp=WOOD, line='28101a'):
    X, Y = e.grid(); t = (Y - y0) / (y1 - y0); c = x0 + (x1 - x0) * t; m = (Y > y0) & (Y < y1) & (np.abs(X - c) < w); q = (X - c) / w; cast(e, m, ramp, dy=1); e.paint(m, .62 - .34 * q + .12 * np.sin(Y * .55 + q) * (np.sin(Y * 1.7 + x0) > -.3), ramp, [.2, .36, .52, .68, .86], line=line); k = px(x0) - 1; j = px(y0) + 1; [e.c.__setitem__((j, min(e.w - 1, k + d)), rgb(ramp[5])) for d in (-1, 0, 1) if e.a[j, min(e.w - 1, k + d)]]
def main(draw):
    import sys; show([draw(0).image(), draw(1).image()], sys.argv[1], 11)
