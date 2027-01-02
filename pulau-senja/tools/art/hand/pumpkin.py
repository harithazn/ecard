from easel import *
W, H = 56, 50
G = ['0c3a34', '12523a', '1b7038', '36932f', '66b62c', 'a6d63c']
GL = '0a2c30'
O = ['5e1a28', '8a2a1c', 'b24412', 'd66210', 'ee8414', 'fca528', 'ffcf5c']
OL = '4a1426'
def draw(v=0):
    e = Easel(W, H); X, Y = e.grid(); cx, cy = 27 + v, 26; mx = lambda x: 56 - x if v else x; ma = lambda a: 180 - a if v else a
    broad(e, mx(41), 17, 11, ma(-38), G[:5], GL, .8, light=-.16, vein=G[3], seed=20); broad(e, mx(11), 21, 9.5, ma(205), G[:5], GL, .8, light=-.1, vein=G[3], seed=70)
    tilt = 27; t = np.radians(tilt); oy, oz = cy * np.cos(t), cy * np.sin(t); N_ = 9 + v; ph = .26 * v
    def f(x, y, z):
        x, y, z = x - cx, y - oy, z - oz; a = np.arctan2(x, z); r = np.hypot(x, z); rib = np.abs(np.cos((a + ph) * N_ / 2)) ** .5; R = 20.5 * (.87 + .13 * rib); pole = np.exp(-(r / 6.5) ** 2); h = np.where(y < 0, 14.6 * (1 - .46 * pole), 12.2) * (.93 + .07 * rib)
        return (r / R) ** 2.3 + np.abs(y / h) ** np.where(y < 0, 2.3, 3.2) - 1
    m, N, (x, y, z), _ = clay(W, H, f, tilt); a = np.arctan2(x - cx, z - oz); k = (a + ph) * N_ / (2 * np.pi); u = (k - np.round(k)) * 2; r = np.hypot(x - cx, z - oz)
    far = np.clip(np.abs(a) / 1.6, 0, 1); L = np.clip(N @ SUN, 0, 1) * .62 + .30 - .16 * u - .10 * np.clip((Y - 27) / 12, 0, 1) - .10 * np.clip((X - 30) / 16, 0, 1)
    L = np.where(np.abs(u) > .86, L - .22, L); L = np.where((u > .5), L - .07, L)
    e.paint(m, L, O, [.2, .33, .46, .6, .74, .875], line=OL); seam = m & (np.abs(u) > .88) & (r > 3) & (e.c != rgb(OL)).any(-1); e.c[seam] = rgb('7a2018'); e.c[seam & (L < .18)] = rgb('561626')
    low = m & (Y > 35) & (np.abs(u) < .5) & (e.c == rgb(O[0])).all(-1); e.c[low] = rgb('7c2c3c')
    # the hollow is dark, the stem stands in it: five dots thick, bent to the right, cut at the end
    hole = m & (((X - cx) / 5.6) ** 2 + ((Y - 15.5) / 2.6) ** 2 < 1); e.c[hole] = rgb('8a2a1c'); e.c[hole & (Y < 15)] = rgb('5e1a28')
    stem = '''
...........kkkk.
.........kkyyhkk
........kggyhhyk
.......kggddykk.
......kgGddkk...
.....kggGdk.....
.....kgGddk.....
.....kgGddk.....
....kgyGdddk....
...kgykgGdkdk...
...kkk.kkk.kk...'''.strip('\n').split('\n'); col = dict(k=GL, y='c8d858', h='e8e890', g='66a83a', G='36802f', d='1b5a38')
    if v: stem = [r[::-1] for r in stem]; col = dict(k=GL, y='c8d858', h='e8e890', g='36802f', G='4f9434', d='66a83a')
    for j, row in enumerate(stem):
        for i, c in enumerate(row):
            if c != '.': e.dots([(i + 20 + v, j + 5)], col[c])
    # two leaves in front, one big and one small, lying against the fruit, and the vine with its curl
    vine = [(mx(x), y) for x, y in ((28, 43), (33, 44), (38, 43), (42, 41))]; e.path([(x, y + 1) for x, y in vine], GL); e.path([(x, y - 1) for x, y in vine], GL); e.path(vine, G[3])
    curl = [(mx(x), y) for x, y in ((48, 37), (51, 36), (53, 34), (53, 32), (51, 31), (50, 32), (50, 33))]; e.path(curl, G[2])
    broad(e, mx(13), 37, 13, ma(168), G, GL, .72, over=m, oramp=O, light=.06, seed=10, vein='8ecb38', cut=.2); broad(e, mx(41), 39.5, 9.5, ma(10), G, GL, .7, over=m, oramp=O, light=.0, seed=130, vein='5aab30', cut=.2); broad(e, mx(24), 42, 7.5, ma(100), G, GL, .62, over=m, oramp=O, light=.0, seed=60, pts=3, vein='5aab30', cut=.18)
    # last dots: the wet light on the two ribs nearest the sun, the far rim of the hollow, a scar
    if v: e.dots([(20, 20), (19, 21), (20, 21), (18, 22), (28, 21), (28, 22), (27, 23)], 'fff0b0'); return e
    e.dots([(18, 20), (19, 20), (17, 21), (18, 21), (17, 22), (25, 21), (25, 22), (24, 23), (24, 24), (33, 20), (34, 21)], 'fff0b0'); e.dots([(23, 16), (24, 17), (25, 17), (30, 17), (31, 16)], 'b24412'); e.dots([(21, 30), (20, 32), (36, 28)], 'b24412')
    e.m, e.L, e.u = m, L, u
    return e
if __name__ == '__main__':
    import sys; e = draw(); show([e.image()], sys.argv[1], 18)
