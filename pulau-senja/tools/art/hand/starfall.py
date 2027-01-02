# The starfall pumpkin: night inside a pumpkin. Deep blue ribs full of stars, a glowing crack from top to foot, and the burnt earth where it came down
from green import *
W, H = 68, 58
G = ['141c3c', '20385c', '305c74', '4c8c88', '80bc9c', 'bce4b8', 'ecfcdc']; GL = '0a0e28'
B = ['0c0c34', '181c5c', '2a3490', '4454c0', '6c84e4', 'a4bcfc', 'e8f2ff']; BL = '06061e'; Y_ = ['b46c1c', 'f0b030', 'ffe06c', 'fffad0']
@size(.94)
def draw(v=0):
    e = Easel(W, H); s = Side(68, v); X, Y = e.grid()
    cr = ((X - 34) / 31) ** 2 + ((Y - 49) / 8) ** 2; m = cr < 1 + .1 * np.sin(X * .9) + .05 * np.sin(X * 2.3); e.paint(m, .8 - .5 * np.abs(cr - .9) - .05 * (Y - 49) + .1 * np.sin(X * 1.7 + Y), ['180c14', '30181c', '4c2a24', '6c4030', '8c5c3c'], [.25, .42, .6, .78], line='100810')
    for x, y in ((8, 50), (14, 54), (52, 55), (60, 51), (26, 56)): e.dots([(x, y), (x + 1, y)], 'f08020'); e.dots([(x, y + 1)], 'a03818')
    L = lambda x, y, r, a, l: broad(e, s.x(x), y, r, s.a(a), G, GL, .72, 5, .3, s.dim(x, l), e.a.copy(), G, True, G[6], .05, 1)
    for q in ((14, 30, 11, 200, -.1), (55, 29, 11, -20, -.13)): L(*q)
    cx, cy = s.x(34), 33
    for p, w in ((-1, 8.6), (1, 8.6), (-.66, 9.6), (.66, 9.6), (-.3, 9.6), (.34, 9.6), (0, 9)):  # the ribs, from the outside in
        x = cx + p * 15.4; h = 17.4 - 3.4 * abs(p); rib = orb(e, x, cy + .8 * abs(p), h, B, BL, -.01 - .05 * p, behind=(B, G), ry=h, f=ball((x, cy + .8 * abs(p), 6 - 6 * abs(p)), (w * .82, h, 9)), hi=0, tall=18, cuts=[.18, .32, .48, .66, .84, .98])
    rng = np.random.default_rng(4); body = (((X - cx) / 23) ** 2 + ((Y - cy) / 16.4) ** 2 < .92)
    for k in range(46):
        x, y = cx + rng.uniform(-21, 21), cy + rng.uniform(-14, 14)
        if body[min(e.h - 1, px(y)), min(e.w - 1, px(x))]: lift(e, [(x, y)], B, 3)
    for x, y, c in ((-15, -5, 'ffe89c'), (-8, 6, 'ffffff'), (12, -8, 'ffe89c'), (17, 4, 'ffffff'), (-3, -11, 'ffffff')): stamp(e, cx + x * s.s, cy + y, ['.w.', 'wWw', '.w.'], dict(w='8ca4f4', W=c))
    P = [(3, -16), (1, -11), (5, -7), (2, -2), (6, 3), (3, 7), (6, 12), (4, 16)]; Q = [(cx + a * s.s, cy + b) for a, b in P]; e.path([(x - 1, y) for x, y in Q], Y_[0]); e.path([(x + 1, y) for x, y in Q], Y_[0]); e.path(Q, Y_[2]); e.dots([Q[2], Q[4], Q[6]], Y_[3]); [lift(e, [(x + d, y + k) for x, y in Q[1:-1] for k in (-1, 0, 1)], B, 2) for d in (-3, 3)]
    for a, b in (((5, -7), (9, -9)), ((6, 3), (10, 4)), ((2, -2), (-2, 0))): e.path([(cx + a[0] * s.s, cy + a[1]), (cx + b[0] * s.s, cy + b[1])], Y_[1])
    twig(e, curve([(cx, cy - 15), (cx - 1 * s.s, cy - 21), (cx + 5 * s.s, cy - 25)], 30), 3, (GL, G[2], G[4]), raw=1)
    for q in ((20, 17, 9.6, 210, .03), (46, 16, 9.6, -30, .0), (11, 45, 11, 168, .02), (57, 46, 11, 12, -.01), (24, 49, 8.6, 150, .05)): L(*q)
    stamp(e, s.x(12), 9, ['...w...', '...w...', '..wWw..', 'wwWWWww', '..wWw..', '...w...', '...w...'], dict(w='ffe48c', W='fffbe0')); stamp(e, s.x(60), 20, ['.w.', 'wWw', '.w.'], dict(w='ffe48c', W='fffbe0')); return e
if __name__ == '__main__': main(draw)
