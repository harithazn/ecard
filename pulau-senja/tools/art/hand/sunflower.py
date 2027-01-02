# The sunflower: one head, heavy enough to bend its neck, two rows of petals that do not all behave, heart leaves on a hairy stalk
from green import *
W, H = 64, 92
G = ['0e343a', '165040', '267440', '429a42', '74c04a', 'aedc5a', 'e0f08c']; GL = '08242c'
Y_ = ['7c2c10', 'b4560e', 'e08a10', 'f8b81c', 'ffd93c', 'ffee84', 'fffbd0']; YL = '4a1812'
B = ['200c14', '3c1a18', '5e2e1c', '88481e', 'b46c24', 'dc9a38', 'f8cc68']; BL = '180810'
def petal(e, cx, cy, a, r0, r1, wd, light, curl=0.):
    X, Y = e.grid(); ca, sa = np.cos(a), np.sin(a) * .97; x, y = cx + ca * r0, cy + sa * r0; lf(e, x, y, r1 - r0, wd, np.degrees(np.arctan2(sa, ca)), light, Y_, YL, None, curl, .8, .62, 1, over=True, others=(G,))
def draw0(v=0):
    e = Easel(W, H); s = Side(64, v); cx, cy = s.x(31), 25
    twig(e, s.P([(33, 92), (35, 70), (30, 52), (32, 34)]), 4, (GL, G[2], G[4])); q = curve(s.P([(33, 92), (35, 70), (30, 52), (32, 34)]), 90); e.dots([(x + 3, y) for x, y in q], G[1]); e.dots([(x + 1, y) for x, y in q[::3]], G[5])
    for x, y, ln, wd, a, l in ((34, 76, 22, 10, -8, -.1), (31, 66, 23, 11, 192, .02), (33, 56, 19, 9, -24, -.06), (31, 83, 18, 8, 170, .03)):
        lf(e, s.x(x), y, ln, wd, s.a(a), s.dim(x + 9 * np.cos(np.radians(a)), l + .04), G, GL, ('saw', 6, .14), .42, .5, .6, 1, .16, 4.4, .2)
    for k in range(17): a = 2 * np.pi * (k + .2) / 17 + v * .1; petal(e, cx, cy, a, 9, 23.5 + (k * 7 % 5) * .55, 3.6, -.15 - .09 * np.sin(a), .25 * (1 if k % 3 else -1))
    for k in sorted(range(15), key=lambda k: -abs(np.sin(2 * np.pi * k / 15))): a = 2 * np.pi * (k + .7) / 15 + v * .2; petal(e, cx, cy, a, 8.4, 20.5 + (k * 5 % 4) * .7, 3.7, .08 - .12 * np.sin(a + .4), .2 * (1 if k % 2 else -1))
    X, Y = e.grid(); dx, dy = X - cx, (Y - cy) * 1.03; r = np.hypot(dx, dy); m = r < 10.6; cast(e, m, Y_, by=2); th = np.arctan2(dy, dx); L = .40 - .018 * (dx * .6 + dy * .8) + .22 * (r > 7.6) - .14 * (r < 4.2); e.paint(m, L, B, CUT, line=BL); inn = m & ~ring(m)
    for i in range(1, 150):  # the seeds stand in two sets of spirals, as in a real one
        rr = .86 * np.sqrt(i); a = i * 2.39996; x, y = cx + rr * np.cos(a), cy + rr * np.sin(a) / 1.03; lift(e, [(px(x) - 1, px(y) - 1)], B, 2 if i % 3 else 1, inn, 1); lift(e, [(px(x), px(y))], B, -1, inn, 1)
    for k in range(26): a = k * 2 * np.pi / 26; x, y = cx + 9.6 * np.cos(a), cy + 9.4 * np.sin(a); e.dots([(x, y)], 'f0a828' if np.sin(a + .7) < .2 else 'b46c24')
    return e
draw = size(.94)(draw0)
if __name__ == '__main__': main(draw)
