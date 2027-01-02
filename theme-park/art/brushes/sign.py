from flesh import *
W, H = 46, 50
def draw():
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5; WD = ['4a2418', '74401e', 'a0622c', 'c8893e', 'e8b45e']; PN = ['b8a88c', 'd8cbb0', 'eee4cc', 'fbf6e6']
    box = (X > 1) & (X < 45) & (Y > 3) & (Y < 49) & ~((np.minimum(X - 1, 45 - X) + np.minimum(Y - 3, 49 - Y)) < 2.5); g = np.sin(Y * 1.1 + .6 * np.sin(X * .3)); L = .62 - .008 * (X - 22) - .1 * (Y > 44) + .08 * (g > .6); e.paint(box, L, WD, [.2, .42, .58, .68], line='2a1214')
    pan = (X > 6) & (X < 40) & (Y > 8) & (Y < 44); L = .8 - .006 * (X - 6) - .006 * (Y - 8); L = np.where((Y < 11) | (X < 8.5), .25, L); L = np.where(np.isin(np.round(Y), (20, 32)) & (Y > 11), L - .2, L); e.paint(pan, L, PN, [.3, .5, .66], line='5a3420')
    for x, y in ((4, 6), (42, 6), (4, 46), (42, 46)): e.dots([(x - 1, y - 1), (x, y - 1), (x - 1, y), (x, y)], '8a8a98'); e.dots([(x - 1, y - 1)], 'e8e8ee'); e.dots([(x, y)], '444456')
    # a heart, full and round, with a light cross cut out of it, and two healing leaves under it
    LF = ['0f4438', '1c6a44', '38944a', '70bc50', 'aede70']
    for sd in (-1, 1):
        for cx, cy, a, ln in ((23 + sd * 1, 39, 90 - sd * 70, 12), (23 + sd * 4, 37, 90 - sd * 112, 9)):
            r = np.radians(a); u = ((X - cx) * np.cos(r) + (Y - cy) * np.sin(r)) / ln; v = (-(X - cx) * np.sin(r) + (Y - cy) * np.cos(r)) / 3.4; m = (u > 0) & (u < 1) & (np.abs(v) < np.sin(np.pi * np.clip(u, 0, 1) ** .8) ** .7); e.paint(m, .55 - .22 * np.sign(v) * sd + .1 * (1 - u) + (.06 if sd < 0 else -.04), LF, [.2, .38, .55, .76], line='0a2c2a'); lift(e, [(cx + np.cos(r) * t * ln, cy + np.sin(r) * t * ln) for t in np.linspace(.05, .8, 20)], LF, 1, m & ~ring(m))
    q = (X - 23) / 11.4; p = -(Y - 24.5) / 11; he = (q * q + p * p - 1 + .0) ** 3 - 1.15 * q * q * p ** 3 < 0; z = np.sqrt(np.clip(1.25 - q * q - (p - .1) ** 2, 0, 1)); L = .5 - .26 * q + .26 * p + .2 * (z - .7); RD = ['6a1030', 'a01c3a', 'd03446', 'ee5c5c', 'fb9484', 'ffd2c0']; e.paint(he, L, RD, [.16, .34, .56, .78, .97], line='420a24')
    cr = ((np.abs(X - 23) < 2.1) & (np.abs(Y - 23) < 6.1)) | ((np.abs(Y - 23) < 2.1) & (np.abs(X - 23) < 6.1)); sh = np.roll(np.roll(cr, 1, 0), 1, 1) & ~cr & he; e.c[sh] = rgb('8a1634'); e.c[cr] = rgb('fffaf0'); e.c[cr & (np.roll(~cr, -1, 0))] = rgb('e4d4d4'); e.dots([(15, 18), (16, 17), (15, 19), (17, 17)], 'ffe8dc')
    return e
if __name__ == '__main__':
    import sys; show([draw().image()], sys.argv[1], 12)
