# The fish on the catch card: the same 51 drawings as in the bag (catch.py), at twice the fineness, 52 x 52 dots. Shapes get their finer edge by themselves; what is set dot by dot
# (eyes, teeth, crowns) becomes a block of four with its corners taken off, so an eye stays round.      python3 bigfish.py OUT.png ZOOM [names]
import numpy as np, easel, harvest, catch
def fine(Q):  # double a set of dots; the corners of blocks are cut
    Q = {(int(x), int(y)) for x, y in Q}; o = []
    for x, y in Q:
        for a in (0, 1):
            for b in (0, 1):
                u, v = 2 * a - 1, 2 * b - 1
                if (x + u, y) not in Q and (x, y + v) not in Q and (x - u, y) in Q and (x, y - v) in Q and (x - u, y - v) in Q and len(Q) > 5: continue
                o.append((2 * x + a, 2 * y + b))
    return o
def dots2(s, P, col):
    for x, y in fine(P):
        if 0 <= x < s.w and 0 <= y < s.h: s.c[y, x] = easel.rgb(col); s.a[y, x] = True
def sticker2(e, x, y, rows, cols, line, part=.85):
    m = np.zeros_like(e.a); C = np.zeros((e.h, e.w, 3), int)
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c not in '. ' and 0 <= x + i < 26 and 0 <= y + j < 26: q = slice(2 * (y + j), 2 * (y + j) + 2), slice(2 * (x + i), 2 * (x + i) + 2); m[q] = 1; C[q] = easel.rgb(cols[c])
    harvest.lay(e, m, .5, ['808080'], line, part=part); e.c[m] = C[m]; return m
def big(k):
    od, os_ = easel.Easel.dots, catch.sticker; easel.Easel.dots, catch.sticker, easel.Z[0] = dots2, sticker2, 2.
    try: return harvest.bag(catch.ALL[k])()
    finally: easel.Easel.dots, catch.sticker, easel.Z[0] = od, os_, 1.
ALL = {k: (lambda k=k: big(k)) for k in catch.ALL}
if __name__ == '__main__':
    import sys; easel.show([ALL[n]() for n in sys.argv[3:] or ALL], sys.argv[1], int(sys.argv[2]), (244, 228, 192), 9)
