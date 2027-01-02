# The silkworm. A string of soft cushions in cream, a brown smiling face, little feet; a wave runs through it when it walks
from flesh import *
W, H = 60, 32
CO = ['6a5a78', '9c8c9c', 'c6b8ba', 'e6dcd0', 'f8f0de', 'fffcf0', 'ffffff']; CL = '40304c'; BR = ['6a3c34', '98604a', 'c48a68', 'e4b48c', 'f6d6b2']; cu = [.15, .28, .41, .55, .71, .89]
@size(.66)
def draw(fr=0):
    e = Easel(W, H); Y, X = G(H, W); ph = {2: 0, 3: 1, 4: 2, 5: 3}.get(fr); gr = 29; n = 6
    wave = lambda i: 0 if ph is None else -2.2 * max(0, np.sin(i * 1.05 - ph * np.pi / 2))
    for i in range(n):  # feet first
        x = 7 + i * 7.5; up = wave(i); 
        if i not in (0,): e.at = int(x), int(gr - 3 + up); e.dots([(int(x) + a, int(gr - 3 + up) + c) for a in range(-1, 2) for c in range(0, 2)], BR[1]); e.dots([(int(x) + a, int(gr - 3 + up) + c) for a in (-2, 2) for c in range(0, 2)], CL); e.dots([(int(x) - 1, int(gr - 3 + up))], BR[2]); e.dots([(int(x) + a, int(gr - 1 + up)) for a in range(-1, 2)], CL)
    for i in range(n + 1):
        e.at = None; x = 6.5 + i * 7.5; r = [5.2, 6.2, 6.8, 7, 6.9, 6.8, 7.4][i]; y = gr - 2.2 - r + wave(i); hd = i == n
        f = ball((x, y, 0), (r * (.96 if hd else .76), r, r)); m, N = model(W, H, f, 6, 9); L = lit(N, .2, .14) - .14 - .1 * np.clip((X - x) / r, 0, 1); ov = m & e.a
        shade(e, np.roll(m, 1, 1) & ~m & e.a, CO, 1); e.paint(m, L, CO, cu, line=CO[1]); q = ring(m) & ov; e.c[q] = rgb(CO[2])
        if not hd: e.dots([(int(x), int(y) + 1), (int(x) + 1, int(y) + 1), (int(x), int(y) + 2)], 'd8a89c'); e.dots([(int(x), int(y) + 1)], 'f0c8b4')  # breathing holes
        if i in (2, 4): e.dots([(int(x) - 1, int(y - r * .55)), (int(x), int(y - r * .7)), (int(x) + 1, int(y - r * .55))], 'e0b4a0')
    outline(e, [CO[1], CO[0], CO[2]], CL)
    fa = (((X - x - 1.4) / 5) ** 2 + ((Y - y - .6) / 4.6) ** 2 < 1) & thin(m, 1); e.c[fa] = A_(BR)[np.digitize(L - .02, [.28, .46, .64, .82])][fa]; ex, ey = int(x), int(y); e.at = ex, ey
    if fr == 1: e.dots([(ex - 2, ey), (ex - 1, ey + 1), (ex, ey), (ex + 3, ey), (ex + 4, ey + 1)], CL)
    else: e.dots([(ex - 1, ey - 1), (ex, ey - 1), (ex - 1, ey), (ex, ey), (ex - 1, ey + 1), (ex, ey + 1), (ex + 4, ey - 1), (ex + 4, ey), (ex + 4, ey + 1), (ex + 3, ey), (ex + 3, ey - 1), (ex + 3, ey + 1)], '1c0e18'); e.dots([(ex - 1, ey - 1), (ex + 3, ey - 1)], 'fffbee')
    e.dots([(ex + 1, ey + 3), (ex + 2, ey + 3), (ex, ey + 2), (ex + 3, ey + 2)], '5a2a2a')
    e.at = None
    for a in ((ex - 1, y - r), (ex + 3, y - r + .6)): e.path([a, (a[0] + 1, a[1] - 3)], CL); e.dots([(int(a[0] + 1), int(a[1] - 4)), (int(a[0] + 2), int(a[1] - 4))], BR[2])
    return e
def A_(R): return np.array([rgb(c) for c in R])
if __name__ == '__main__':
    import sys; show([draw(0).image(), draw(3).image()] if len(sys.argv) > 2 else [draw(k).image() for k in range(6)], sys.argv[1], 10 if len(sys.argv) > 2 else 3, cols=2 if len(sys.argv) > 2 else 6)
