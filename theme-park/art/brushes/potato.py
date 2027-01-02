from flesh import *
W, H = 50, 46
G = ['0b3436', '11503c', '1f7440', '3a9640', '68bc40', '9fd850', 'd0f080']; GL = '082830'
PO = ['4a2420', '744030', 'a0663c', 'c88c50', 'e2b06a', 'f2d092', 'fdeab8']; PL = '321420'
SO = ['24141c', '3c2226', '583430', '78503c', '98704e']
def leaf1(e, cx, cy, ln, wd, ang, light, flat=.9):  # a potato leaflet: round, smooth, quilted between its veins
    Y, X = np.mgrid[0:H, 0:W] + .5; a = np.radians(ang); dx, dy = X - cx, (Y - cy) / flat; u = (dx * np.cos(a) + dy * np.sin(a)) / ln; v = (-dx * np.sin(a) + dy * np.cos(a)) / wd; t = np.clip(u, 0, 1); ed = np.sin(np.pi * t ** .7) ** .58; m = (u > 0) & (u < 1) & (np.abs(v) < ed); side = np.sign(v) * np.where(np.sin(a) * .55 - np.cos(a) * .75 > 0, 1, -1); f = np.abs(v) / np.maximum(ed, .1); puff = np.abs(np.sin((t * 3.4 - f * .7) * np.pi)); L = .46 + light + .11 * side + .15 * puff - .1 * f - .03; e.paint(m, L, G, [.2, .32, .44, .56, .68, .82], line=GL); inn = m & ~ring(m); lift(e, [(cx + np.cos(a) * k * ln, cy + np.sin(a) * k * ln * flat) for k in np.linspace(.02, .84, 40)], G, 2, inn); return m
def spray(e, x, y, ln, ang, light, n=2, s=1):  # one big leaf is made of five or seven small ones on a stalk
    a = np.radians(ang); tx, ty = x + np.cos(a) * ln, y + np.sin(a) * ln
    for k in range(n): q = .3 + .42 * k; bx, by = x + np.cos(a) * ln * q, y + np.sin(a) * ln * q; leaf1(e, bx, by, 9.4 * s, 4 * s, ang + 66, light - .06); leaf1(e, bx, by, 9.4 * s, 4 * s, ang - 66, light)
    e.dots([(int(p), int(q)) for p, q in curve([(x, y), (tx, ty)])], G[5]); leaf1(e, tx - np.cos(a) * 2, ty - np.sin(a) * 2, 11 * s, 5 * s, ang, light + .03)
def tater(e, x, y, rx, ry, rot, light, eyes): tater0(e, 25 + (x - 25) * .86, 40 + (y - 38) * .8, rx * .86, ry * .86, rot, light, [(a * .86, b * .86) for a, b in eyes])
def tater0(e, x, y, rx, ry, rot, light, eyes):
    f = grow(3, ball((x, y, 0), (rx, ry, ry), rot), ball((x + rx * .35, y + ry * .15, 0), (rx * .62, ry * .95, ry), rot)); m, N = model(W, H, f, 0, 9); L = lit(N, .16, .12) + light + .03 * hair((H, W), (1, .2), 3, 9); e.paint(m, L, PO, [.16, .3, .44, .58, .74, .92], line=PL)
    for dx, dy in eyes: e.dots([(int(x + dx), int(y + dy)), (int(x + dx) + 1, int(y + dy))], PO[1]); e.dots([(int(x + dx), int(y + dy) + 1), (int(x + dx) + 1, int(y + dy) + 1)], PO[5])
FLOWER = ['...w...', '.lwvwl.', 'wwvyvww', 'lwyYyvl', '.wvovw.', '.ww.wl.', '.l...l.']
def flower(e, x, y): col = dict(l='c4b0f0', w='f2eaff', v='9a7cd8', y='fbc834', Y='ffe888', o='c07c1c'); [e.dots([(x - 3 + i, y - 3 + j)], col[c]) for j, r in enumerate(FLOWER) for i, c in enumerate(r) if c != '.']
def draw(v=0):
    e = Easel(W, H); Y, X = np.mgrid[0:H, 0:W] + .5
    bush = ((X - 25) / 11) ** 2 + ((Y - 28) / 7.5) ** 2 < 1; e.c[bush] = rgb(G[0]); e.a |= bush
    # leaves put down one by one, from behind to the front; the ones at the back are small and dark, the ones in front broad and light
    mx = lambda x: 25 + ((51 - x if v else x) - 25) * .8; my = lambda y: 43 + (y - 43) * .8; ma = lambda a: 180 - a if v else a
    for x, y, ln, wd, a, l in ((20, 15, 11, 5, -118, -.13), (31, 15, 11, 5, -66, -.19), (26, 14, 12, 5.4, -94, -.08), (14, 19, 11.5, 5.2, -152, -.08), (37, 19, 11.5, 5.2, -24, -.18), (19, 20, 11, 5.4, -130, .0), (33, 20, 11, 5.4, -44, -.1), (26, 20, 11.5, 5.8, -84, .04),
                              (13, 26, 12, 5.4, 176, .01), (38, 26, 12, 5.4, 6, -.12), (18, 25, 12, 5.8, -164, .07), (34, 25, 12, 5.8, -12, -.03), (20, 21, 11, 5.6, 20, -.1), (33, 21, 10, 5.2, 158, -.16), (26, 20, 11, 5.8, 84, -.02), (22, 26, 11, 5.4, 138, .03), (30, 26, 11, 5.4, 44, -.08), (26, 24, 12.5, 6.2, 96, .09)): leaf1(e, mx(x), my(y), ln * .84, wd * .86, ma(a), (l - .06 * np.sign(mx(x) - 25) - .03 if v and abs(x - 25) > 3 else l))
    # opened soil with the crop showing
    hum = ((X - 25) / 16.5) ** 2 + ((Y - 41) / 4) ** 2 + .1 * np.sin(X * 1.3) + .07 * np.sin(X * 2.9 + 1) < 1; L = .62 - .1 * (Y - 38) + .14 * np.random.default_rng(2).uniform(-1, 1, (H, W)); e.paint(hum, L, SO, [.16, .36, .58, .8], line='180c14')
    if v: tater(e, 37, 37, 6.8, 5.2, 10, -.07, ((-3, -1), (2, 1), (0, 3))); tater(e, 12.5, 38, 6, 4.5, -10, .0, ((-2, 0), (2, -2))); tater(e, 24, 38, 7.4, 5.5, -8, .05, ((-3, 1), (1, -2), (4, 1)))
    else: tater(e, 13, 37, 6.6, 5, -14, .0, ((-2, -1), (2, 1), (1, -3))); tater(e, 37.5, 37.5, 6.4, 4.8, 12, -.08, ((-3, 0), (1, -2), (2, 2))); tater(e, 25.5, 38.5, 7.6, 5.6, 6, .05, ((-4, 0), (0, -2), (3, 1), (-1, 3)))
    for x0, y0 in ((11, 42), (18, 43), (31, 43), (38, 42), (25, 44)): e.dots([(x0, y0)], SO[3]); e.dots([(x0 + 1, y0)], SO[1])
    [flower(e, x, y) for x, y in (((23, 15), (36, 20), (14, 24)) if v else ((16, 19), (29, 15), (36, 23)))]; return e
if __name__ == '__main__':
    import sys; show([draw().image()], sys.argv[1], 16)
