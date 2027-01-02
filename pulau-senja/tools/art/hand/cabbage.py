from flesh import *
W, H = 62, 50
G = ['0c3436', '0f4c3e', '1a6a44', '2e8c46', '58b04a', '8ed05a', 'c4e87e']; GL = '082a30'
I = ['1f6a44', '3f9448', '72b850', 'a4d868', 'cdee90', 'e9fabc', 'f8ffe0']
RIB = 'd8f0b0'
def cup0(e, cx, cy, rx, ry, rot, R, line, seed, light=0, rib=RIB, bow=0, front=0, curl=1.9):
    # one leaf like a bowl: rot = where the tip points (0 up). The rim is wavy and rolls outward, so it is the lightest part
    Y, X = np.mgrid[0:H, 0:W] + .5; a = np.radians(rot); dx, dy = X - cx, Y - cy; u = (dx * np.cos(a) + dy * np.sin(a)) / rx; v = (-dx * np.sin(a) + dy * np.cos(a)) / ry; u = u - bow * (v + 1) * .2
    p = np.arctan2(u, -v); r = np.sqrt(np.abs(u) ** 2.2 + np.abs(v) ** 2.2) ** (1 / 1.1) ** .5 if 0 else (np.abs(u) ** 2.2 + np.abs(v) ** 2.2) ** (1 / 2.2); wav = 1 + .055 * np.sin(p * 7 + seed) + .035 * np.sin(p * 13 + seed * 2.3); q = r / wav; m = q < 1
    wx, wy = np.sin(p + a), -np.cos(p + a); up = -(wx * .5 + wy * .8); s = min(rx, ry)
    L = .47 + light + (.13 * up * (1 - 2 * front)) * np.clip(q * 1.3, 0, 1) - .14 * np.clip(v, 0, 1) + .05 * np.sin(p * 7 + seed + 1.2) * q
    d = (1 - q) * s; roll = (d < curl) & (np.cos(p) > -.35); L = np.where(roll, L + .2 + .1 * up, L); L = np.where((d >= curl) & (d < curl + 1.3) & (np.cos(p) > -.35), L - .16, L)
    e.paint(m, L, R, [.2, .32, .44, .57, .7, .84], line=line); inn = thin(m, 2)
    at = lambda uu, vv: (cx + (uu * rx + bow * (vv + 1) * .2 * rx) * np.cos(a) - vv * ry * np.sin(a), cy + (uu * rx + bow * (vv + 1) * .2 * rx) * np.sin(a) + vv * ry * np.cos(a)); free = inn & ~roll
    for k in (-2, -1, 1, 2):
        j = abs(k); sg = np.sign(k); P = curve([at(0, .5 - .5 * (j - 1)), at(sg * .4, .2 - .5 * (j - 1)), at(sg * .74, -.3 - .32 * (j - 1))]); lift(e, [(x + 1, y + 1) for x, y in P], R, -1, free); lift(e, P, R, 1, free)
    M_ = [at(0, .95 - 1.5 * t) for t in np.linspace(0, 1, 60)]; lift(e, [(x + 1.2 * np.cos(a) + .5, y + 1.2 * np.sin(a) + .5) for x, y in M_], R, -1, free); lift(e, M_, R, 2, free); lift(e, [(x + .9, y) for x, y in M_[:34]], R, 2, free)
    return m
def under(e, m, R, by=2, dx=1, dy=2):  # the shade this leaf throws on what lies under it: call before painting it
    s = np.zeros_like(m)
    for i in range(1, 3): s |= np.roll(np.roll(m, dy * i // 2, 0), dx * i // 2, 1)
    shade(e, s & ~m & e.a, R, by)
def draw(alt=0):
    e = Easel(W, H); cx, cy = 31, 23 + alt; K = .76; X_ = lambda x: 31 + (x - 31) * K; Y_ = lambda y: 46 + (y - 46) * K; mx = lambda x: X_(62 - x if alt else x); ma = lambda a: -a if alt else a; cup = (lambda e, x, y, rx, ry, rot, *a, **k: cup0(e, mx(x), Y_(y), rx * K, ry * K, ma(rot), *a, **k))
    # behind: two big leaves standing up, two lying out to the sides
    cup(e, 20, 14, 14, 13, -32, G, GL, 1, -.03); cup(e, 43, 14, 14, 13, 30, G, GL, 4, -.12)
    cup(e, 11, 29, 12.5, 11.5, -84, G, GL, 3, .02); cup(e, 51, 29, 12.5, 11.5, 84, G, GL, 5.1, -.08)
    cup(e, 32, 38, 15, 10.5, 176, G, GL, 2.9, .03, front=1)
    # the heart: a ball with three leaves wrapped over each other
    Y, X = np.mgrid[0:H, 0:W] + .5; B = ball((cx, Y_(cy), 0), (16.2 * K, 15 * K, 15 * K)); m, N = model(W, H, B, 0, 16); hm = np.roll(m, 2, 0) | np.roll(m, 2, 1); shade(e, hm & e.a & ~m, G, 2); cu = [.17, .3, .44, .59, .75, .92]; L0 = lit(N, .14, .12) * .96 - .03; e.paint(m, L0, I, cu, line='0f4c3e'); inn = m & ~ring(m)
    def wrap(cxw, cyw, rx, ry, rot, seed, li, V):
        cxw, cyw, rx, ry, rot, V = mx(cxw), Y_(cyw + alt), rx * K, ry * K, ma(rot), [[(mx(x), Y_(y + alt)) for x, y in P] for P in V]
        a = np.radians(rot); u = ((X - cxw) * np.cos(a) + (Y - cyw) * np.sin(a)) / rx; v = (-(X - cxw) * np.sin(a) + (Y - cyw) * np.cos(a)) / ry; p = np.arctan2(v, u); q = np.hypot(u, v) / (1 + .035 * np.sin(p * 7 + seed)); mm = inn & (q < 1); s = min(rx, ry); edge = mm & ((1 - q) * s < 1.1); sh = inn & ~mm & ((q - 1) * s < 1.7); shade(e, sh, I, 2); sh2 = inn & ~mm & ((q - 1) * s < 2.6); shade(e, sh2 & ~sh, I, 1)
        k = np.digitize(L0 + li - .03 * np.clip(q, 0, 1), cu); C = np.array([rgb(c) for c in I]); e.c[mm] = C[k][mm]; e.c[edge] = C[np.clip(k + 1, 0, 6)][edge]; fr = mm & ~edge
        for P in V: Q = curve(P); lift(e, [(x + 1, y + .6) for x, y in Q], I, -1, fr); lift(e, Q, I, 1, fr)
    wrap(45, 19, 15, 19, 12, 1, -.04, [[(44, 37), (41, 26), (37, 12)], [(42, 27), (45, 24), (46, 18)], [(40, 20), (43, 17), (43, 13)]])
    wrap(18, 27, 17.5, 19, -18, 3, .0, [[(21, 38), (22, 25), (28, 11)], [(22, 29), (18, 26), (16, 21)], [(24, 22), (21, 19), (20, 14)], [(22, 31), (27, 28), (31, 27)], [(24, 22), (28, 20), (31, 19)]])
    wrap(35, 39, 15.5, 14, 0, 5, -.03, [[(34, 39), (35, 33), (38, 27)], [(34, 36), (30, 33), (26, 32)], [(36, 32), (41, 32), (44, 33)]])
    # in front: two leaves lean against the heart, their rims rolled toward us
    for cx_, cy_, rx, ry, rot, sd, li in ((14.5, 37, 9.5, 12, -104, 2.2, -.05 if alt else .05), (49, 37.5, 9, 11.5, 103, 1.1, .05 if alt else -.05)):
        probe = Easel(W, H); mm = cup(probe, cx_, cy_, rx, ry, rot, G, GL, sd); under(e, np.roll(mm, -2, 0), I, 2, 0, 0); cup(e, cx_, cy_, rx, ry, rot, G, GL, sd, li, front=1)
    return e
if __name__ == '__main__':
    import sys; show([draw().image()], sys.argv[1], 16)
