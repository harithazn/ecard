# Seeds as you buy them. Every family has its own wrapping: vegetables a folded paper bag, fruit a linen pouch, grain an open sack, spices a jar, flowers an envelope, magic a velvet purse, roots a small crate.
# The ribbon has the colour of the season in which you sow: pink spring, yellow summer, red autumn, blue winter, green all the year. In front lie the seeds themselves. On the label: the harvest, drawn small
import harvest; from harvest import *
SEAS = dict(B=('7c2850', 'd05c90', 'f8a8c4', 'ffdce8'), S=('8c5410', 'e0a01c', 'fcd444', 'fff4a4'), M=('6c1c18', 'b8401c', 'ec7c34', 'fcb878'), H=('24508c', '4c90cc', '94ccf0', 'e0f8ff'), A=('1c5034', '3c9048', '88cc5c', 'd4f49c'))
KR = ['5c3820', '8c5c30', 'b88448', 'd8a868', 'ecc88c', 'f8e0b0']; LIN = ['6c5c58', '98887c', 'c0b09c', 'dccfb8', 'f0e6d0', 'fffaea']; JUTE = ['4c3018', '7c5428', 'a87c3c', 'cca058', 'e4c480', 'f8e4b0']; PAST = ['8c6c8c', 'c0a0b8', 'e4ccd8', 'f6e8ec', 'fffaf8', 'ffffff']; VEL = ['120c34', '201858', '34288c', '5040b8', '7c6cdc', 'b4a8f8']; GLASS = ['3c6474', '6ca0ac', 'a4d0d4', 'd0ecec', 'f0ffff', 'ffffff']; CORK = ['5c341c', '8c5c34', 'bc8850', 'e0b47c', 'f8dcac']; LABEL = 'fcf4dc'
def print_(name, w=14):  # the harvest picture made small, in its own colours only
    a = bag(harvest.ALL[name])(); A = np.array(a).astype(int); ys, xs = np.nonzero(A[..., 3]); a = a.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); q = w / max(a.size); b = np.array(a.resize((max(1, round(a.width * q)), max(1, round(a.height * q))), Image.BOX)).astype(int); pal = np.unique(A[A[..., 3] > 0][:, :3], axis=0); pal = pal[pal.sum(-1) > 150]
    m = b[..., 3] > 120; c = b[..., :3]; d = ((c[..., None, :] - pal) ** 2).sum(-1); return pal[d.argmin(-1)], m
def paste(e, name, x, y, w=14, part=.0):  # x, y: its middle
    C, m = print_(name, w); h, w = m.shape; x0, y0 = int(round(x - w / 2)), int(round(y - h / 2)); M = np.zeros_like(e.a); K = np.zeros((e.h, e.w, 3), int); M[y0:y0 + h, x0:x0 + w] = m; K[y0:y0 + h, x0:x0 + w][m] = C[m]
    if part: b = grow1(M) & ~M & e.a; e.c[b] = (e.c[b] * (1 - part) + np.array((40, 24, 40)) * part).astype(int)
    e.c[M] = K[M]; e.a |= M
def knot(e, x, y, C): sticker(e, x - 3, y - 1, ['bb...bb', 'bcbabcb', '.bbabb.', '..b.b..', '.cb.bc.'], {'a': C[3], 'b': C[2], 'c': C[1]}, C[0], .6)
def paper(e, C):  # brown paper, the top folded over twice and tied; its foot is creased
    X, Y = e.grid(); cr = .07 * np.sin(X * .9 + Y * .5) * np.sin(Y * .7 - X * .3); body(e, [(3.4, 5), (4, 3), (22, 3), (22.6, 5), (22, 12), (23, 23), (21.6, 24.6), (4.4, 24.6), (3, 23), (4, 12)], KR, '341c14', .0, 3, cr, raw=1); body(e, [(3.6, 2), (5, 1.2), (21, 1.2), (22.4, 2), (22, 6), (4, 6)], KR, '341c14', .06, 2, raw=1, part=.5); lay(e, (np.abs(Y - 6.6) < 1.1) & e.a, .5, [C[1]], C[0], part=.4); e.c[(np.abs(Y - 6) < .6) & (X < 21) & e.a] = rgb(C[2]); knot(e, 13, 6, C); return 13, 16
def pouch(e, C):  # undyed linen with a drawstring, fat at the foot
    X, Y = e.grid(); wv = .05 * ((X.astype(int) + Y.astype(int)) % 2) - .02; body(e, [(7, 1.4), (10, 2.4), (13, 1.2), (16, 2.4), (19, 1.4), (18, 6), (8, 6)], LIN, '342c34', .0, 2.4, wv); body(e, [(9, 6), (17, 6), (21.6, 9.6), (24, 15), (23.4, 21), (20, 24.6), (6, 24.6), (2.6, 21), (2, 15), (4.4, 9.6)], LIN, '342c34', .02, 6, wv); [line_(e, [(13 + d, 7), (13 + d * 1.6, 10)], LIN[1]) for d in (-4, -1.6, 2, 4.4)]
    lay(e, (np.abs(Y - 6.2) < 1.1) & (np.abs(X - 13) < 5.6), .5, [C[1]], C[0], part=.5); e.c[(np.abs(Y - 5.6) < .6) & (np.abs(X - 13) < 5)] = rgb(C[2]); knot(e, 13, 6, C); return 13, 16.4
def sack(e, C):  # coarse jute, open, rolled down at the top, full to the edge
    X, Y = e.grid(); wv = .08 * (((X.astype(int)) + 2 * Y.astype(int)) % 3 == 0) - .03; body(e, [(4, 7), (22, 7), (23.4, 13), (23.6, 20), (21.6, 24.6), (4.4, 24.6), (2.4, 20), (2.6, 13)], JUTE, '2c1810', .0, 5, wv); body(e, [(3.6, 5.6), (7, 4.4), (19, 4.4), (22.4, 5.6), (22.6, 8), (19, 9.4), (7, 9.4), (3.4, 8)], JUTE, '2c1810', .08, 2.4, wv, part=.7); lay(e, (np.abs(Y - 11.2) < 1.1) & e.a, .5, [C[1]], C[0], part=.3); e.c[(np.abs(Y - 10.6) < .6) & e.a & (X < 21)] = rgb(C[2]); return 13, 18
def envel(e, C):  # a letter with flowers in it: the flap has a scalloped edge, the ribbon goes round
    X, Y = e.grid(); body(e, [(3, 2.6), (23, 2.6), (23.4, 24), (2.6, 24)], PAST, '4c344c', .02, 2.4, raw=1); f = (Y > 2) & (Y < 7.4 - .55 * np.abs(X - 13) * .4 + .9 * np.abs(np.sin((X - 3) * .785))) & (np.abs(X - 13) < 10); lay(e, f, .58 - .02 * (X - 13) - .05 * (Y - 2), [C[1], C[2], C[2], C[3], C[3]], C[0], part=.4); lay(e, (np.abs(X - 4.4) < .9) & (Y > 7) & (Y < 24), .5, [C[2]], C[0], part=.12); lay(e, (np.abs(X - 21.6) < .9) & (Y > 7) & (Y < 24), .5, [C[1]], C[0], part=.12); orb_(e, 13, 6.6, 2, [C[0], C[0], C[1], C[1], C[2], C[3], C[3]], C[0], .05, back=0, hi=0); return 13, 16
def jar(e, C):  # a glass with a cork, tied with the season's ribbon
    X, Y = e.grid(); body(e, [(8, 1.4), (18, 1.4), (17.4, 5.4), (8.6, 5.4)], CORK, '2c1810', .08, 2, raw=1); m = body(e, [(7.6, 5), (18.4, 5), (18.6, 7.4), (21.6, 9.6), (22.6, 13), (22.6, 22), (20.6, 24.6), (5.4, 24.6), (3.4, 22), (3.4, 13), (4.4, 9.6), (7.4, 7.4)], GLASS, '1c3444', -.02, 3.4); lay(e, (np.abs(Y - 7.2) < 1.1) & (np.abs(X - 13) < 6.2), .5, [C[1]], C[0], part=.3); e.c[(np.abs(Y - 6.6) < .6) & (np.abs(X - 13) < 5.6)] = rgb(C[2]); e.dots([(5, y) for y in range(12, 20)], 'ffffff'); knot(e, 18, 7, C); return 13, 16.6
def purse(e, C):  # midnight velvet, gold cord, a star; something inside gives a little light
    X, Y = e.grid(); body(e, [(6.6, 1.6), (9.6, 3), (13, 1.2), (16.4, 3), (19.4, 1.6), (18, 6.4), (8, 6.4)], VEL, '080420', .05, 2.4); body(e, [(9, 6.4), (17, 6.4), (22, 10), (24.4, 15.6), (23.6, 21.4), (20, 24.6), (6, 24.6), (2.4, 21.4), (1.6, 15.6), (4, 10)], VEL, '080420', .03, 6); [line_(e, [(13 + d, 7.6), (13 + d * 1.6, 10)], VEL[1]) for d in (-4, 4.4)]
    lay(e, (np.abs(Y - 6.4) < 1.1) & (np.abs(X - 13) < 5.6), .5, ['d89c24'], '5c3410', part=.5); e.c[(np.abs(Y - 5.8) < .6) & (np.abs(X - 13) < 5)] = rgb('fce070'); knot(e, 13, 6, ('5c3410', 'd89c24', 'fccc48', 'fff4b0')); q = np.hypot(X - 13, (Y - 16.4) * 1.02); e.c[q < 8.3] = rgb(VEL[4]); e.c[q < 7.6] = rgb('e6e0ff'); e.c[(q < 7.6) & (Y > 21)] = rgb('c8c0fc'); spark(e, (3, 5, 'fff4b0'), (23, 4, 'fff4b0'), (24, 7, C[2])); [e.dots([p], 'fff4b0') for p in ((4, 13), (22, 19), (5, 21), (20, 11))]; return 13, 16.4
def crate(e, C):  # roots are not sown, they are planted: a small box of earth, and something already looks out
    X, Y = e.grid(); body(e, [(3, 12), (7, 10.6), (19, 10.6), (23, 12), (23, 15), (3, 15)], ['24141c', '3c2226', '583430', '78503c', '98704e'], '180c14', .0, 3); return 13, 9
def seedsof(e, K, R, line, P=((9.4, 22.8), (5.2, 23.2), (4, 19.6))):  # left: the bag writes the number at the right. K: round, flat, long, big, fluff, glow
    if K in ('flat', 'long', 'glow'): P = ((8.6, 23), (4.6, 20.4))
    for i, (x, y) in enumerate(P):
        l = .05 - .05 * i
        if K == 'round': orb_(e, x, y, 1.75, [R[0], R[0], R[1], R[1], R[2], R[2], 'ffffff'], line, l + .1, part=.8, back=0)
        elif K == 'flat': a = (-20, 30, 70)[i]; X, Y = e.grid(); u = (X - x) * np.cos(np.radians(a)) + (Y - y) * np.sin(np.radians(a)); v = -(X - x) * np.sin(np.radians(a)) + (Y - y) * np.cos(np.radians(a)); m = (u / 2.5) ** 2 + (v / (1.1 + .25 * u)) ** 2 < 1; lay(e, m & (np.abs(u) < 2.5), .6 + l - .2 * v, R, line, [.4, .7], part=.8)
        elif K == 'long': blade_(e, x - 1.8, y + .6, 4.4, 1.05, (14, -24, -50)[i], R, line, l + .1, part=.8)
        elif K == 'big': orb_(e, x, y, 2.3, [R[0], R[0], R[1], R[1], R[2], R[2], 'ffffff'], line, l + .1, 1.9, part=.8, back=0); e.dots([(x, y + 1), (x - 1, y + 1)], R[0])
        elif K == 'fluff': orb_(e, x, y, 2.1, ['8c8cac', 'bcbcd0', 'e0dfe6', 'f6f3ee', 'ffffff', 'ffffff', 'ffffff'], line, l + .1, part=.8, back=0); e.dots([(x, y)], R[0])
        elif K == 'glow': orb_(e, x, y, 2.1, [R[0], R[0], R[1], R[1], R[2], 'ffffff', 'ffffff'], line, l + .12, part=.8, back=0)
WRAP = dict(V=paper, F=pouch, G=sack, S=jar, L=envel, X=purse)
# wrapping, season, kind of seed, its colours from dark to light
SEED = dict(bok_choy='V B round 3c2018 6c3c2c a86c50', long_bean='V B big 6c1c20 a83c34 dc7c60', okra='V S round 2c3c30 54685c 90a494', red_chili='V S flat b88430 e4b854 fce89c', eggplant='V M flat a87c38 d8ac5c f4d898', cucumber='V S long b8a478 e8dcb0 fffae0', pumpkin='V M flat b89c68 ecdca8 fffce8', sweet_corn='V S big b86c14 f0b02c fce47c', tomato='V S flat b08c50 dcbc80 f8e8b8', carrot='V B long 6c5430 a0844c d4b87c', cabbage='V M round 2c1c28 543848 8c6c7c',
    soybean='V M big a88038 dcb85c f8e49c', peanut='V M big 7e2420 b44030 f09c74', rice='G M long a87828 e0b448 fce898', pineapple='F S flat 3c1c14 6c3820 a46c40', watermelon='F S flat 180c14 3c2428 7c5c58', strawberry='F B round b08428 e8c04c fcec98', passion_fruit='F S flat 180c1c 3c2440 745c7c', banana='F A round 1c1418 3c3038 746870', roselle='F M big 3c1c24 6c3840 a87078', grapes='F M flat 4c2c1c 84583c bc9068', sugarcane='G A long 6c5030 ac8850 e4c88c', coffee_bean='S A big 40201a 90563a d8a478', tea_leaf='S A big 34201c 6c4838 a88468', vanilla_pod='S A round 140c10 2c1c20 5c484c', mint='S B round 2c2420 584c44 948878',
    hibiscus='L S big 2c1820 5c3c48 94747c', sunflower='L S long 241c28 6c6470 f0ece4', butterfly_pea='L A big 141c28 2c4454 64848c', cosmos='L M long 201814 54402c 947858', cotton='F S fluff 5c3c24 8c6440 bc9468', moonfruit='X A glow 5c74ac b8ccec fffcf0', emberfruit='X S glow a01c10 ff7c14 ffe468', stormberry='X B glow 3c20a8 7c80fc ffe044', ghost_pepper_lantern='X M glow a83c18 f89834 ffe8a4', first_seed_fruit='X A glow 188468 7cf0b0 f0fff4', wheat='G A long a86820 dc9c2e fbdc74', blueberry='F B round 5c3c20 98703c d4b078', lavender='L B long 2c1c2c 54405c 8c7898', tulip='L B big 8c5c30 cc9858 f4d4a0', artichoke='V B long 5c5044 948474 d0c4b0',
    snow_lotus='X H glow 7c98c8 d0e4f6 ffffff', singing_bellflower='X B glow 2444a0 4cb0ec c4f6ff', glass_pear='X M glow 64a0b8 bce6ec ffffff', candy_cloud='X A glow e088c4 acd8f8 ffffff', clockwork_melon='X A glow 6c381c d08c2c fcdc80', starfall_pumpkin='X M glow 2a3490 6c84e4 ffe06c')
ROOT = dict(sweet_potato='M', purple_yam='M', garlic='B', ginger='M', potato='B')
def packet(name):
    def f(e):
        w, s, k, *R = SEED[name].split(); x, y = WRAP[w](e, SEAS[s])
        if w in 'VGF': q = np.zeros_like(e.a); X, Y = e.grid(); q = (np.abs(X - x) < 7.6) & (np.abs(Y - y) < (7 if w != 'G' else 6)) & (np.abs(X - x) + np.abs(Y - y) < (13 if w != 'G' else 12)); lay(e, q, .5, [LABEL], '5c3820', part=.35); e.c[q & (Y > y + (5.4 if w != 'G' else 4.4))] = rgb('e8d8b0')
        if w == 'S': X, Y = e.grid(); q = (np.abs(X - x) < 7.4) & (np.abs(Y - y) < 6.6); lay(e, q, .5, [LABEL], '3c5c68', part=.35)
        if w == 'G': [orb_(e, 6.4 + i * 2.2, 5 - (i % 2) * 1.1 - 1.3 * np.sin(i / 6 * 3.14), 1.5, [R[0], R[0], R[1], R[1], R[2], R[2], 'fffbe8'], '2c1810', .06 - .02 * i, 1.15, part=.5, back=0, hi=0) for i in range(7)]
        paste(e, name, x - .4, y - .2, dict(V=13, F=12, G=11, S=12, L=13, X=13)[w], .0)
        seedsof(e, k, R, '201418' if w != 'X' else '140c34')
        if k == 'glow': spark(e, (1, 17, R[2]), (11, 25, R[1]))
    return f
def starter(name):
    def f(e):
        C = SEAS[ROOT[name]]; crate(e, C); G, GL = potato.G, potato.GL
        HOWR = dict(sweet_potato=(sweetpotato.R, sweetpotato.RL), purple_yam=(yam.B, yam.BL), garlic=(garlic.C, garlic.CL), ginger=(ginger.N, ginger.NL), potato=(potato.PO, potato.PL)); R, L_ = HOWR[name]
        if name == 'garlic':
            for x, y, l in ((8, 12, .04), (18, 12, -.1), (13, 13, .02)): tube(e, [(x, y - 5), (x + (x - 13) * .1, y - 9), (x + (x - 13) * .3, y - 11.6)], [1.2, 1, .6], garlic.G, garlic.GL, .1 + l); body(e, [(x, y - 6.4), (x + 1.4, y - 4), (x + 3.6, y - 1), (x + 3, y + 2.4), (x - 3, y + 2.4), (x - 3.6, y - 1), (x - 1.4, y - 4)], R, L_, l, 3); line_(e, [(x + .6, y - 4), (x + 1.4, y + 1)], R[2])
        elif name == 'potato':
            for x, y, l in ((7.6, 11.6, .05), (18.4, 11.4, -.1), (13, 12, .0)): [blade_(e, x + d, y - 3.6, n, 1.3, a, G, GL, l + .12) for d, n, a in ((-.6, 5, -120), (.8, 5.4, -66), (0, 6, -92))]; body(e, [(x - 4, y), (x - 2.4, y - 3.6), (x + 1.6, y - 4), (x + 4, y - 1), (x + 3, y + 3), (x - 3, y + 3)], R, L_, l, 3.4); e.dots([(x - 1, y - 1), (x + 1, y + 1)], R[1]); e.dots([(x - 2, y - 2)], R[6])
        elif name == 'ginger':
            body(e, [(3.6, 11), (5, 7.6), (8.4, 8), (10, 5.6), (13, 6), (14.6, 8.6), (18, 7), (21, 8), (22.4, 11.4), (20, 14), (6, 14)], R, L_, .03, 3.4); [tube(e, [(x, y), (x + b, y - 3), (x + b * 1.6, y - n)], [1.1, 1, .6], G, GL, .12 - .01 * x) for x, y, n, b in ((6.6, 8, 5, -.6), (11.4, 6, 4.6, .3), (19, 7.6, 6, .8))]; e.dots([(7, 7), (11, 5), (19, 7), (8, 8), (12, 6)], 'e890a0')
        else:
            n = 2 if name == 'sweet_potato' else 1
            for x, y, l in (((8.4, 11.4, .04), (18, 11.6, -.09)) if n == 2 else ((13, 11, .0),)):
                w = 4.8 if n == 2 else 8.4; tube(e, [(x, y - 3), (x + .3, y - 6.6)], .8, yam.G, yam.GL, .12); [blade_(e, x + d, y - h, k, 2, a, yam.G, yam.GL, l + .1, mid=yam.G[5]) for d, h, a, k in (((-.2, 5, -162, 5), (.4, 5, -18, 5), (-.2, 6, -118, 5.6), (.4, 6, -62, 5.6)) if n == 2 else ((-.4, 5, -166, 9), (.4, 5, -14, 9), (-.4, 6, -138, 7.6), (.4, 6, -42, 7.6), (0, 6, -90, 6)))]; body(e, [(x - w, y), (x - w * .6, y - 3.8), (x + w * .3, y - 4.4), (x + w, y - 1), (x + w * .8, y + 3), (x - w * .8, y + 3)], R, L_, l, 3.6, .07 * np.sin(e.grid()[0] * 1.9 + e.grid()[1])); e.dots([(x - w * .5, y - 2), (x - w * .5 + 1, y - 2)], R[5])
        X, Y = e.grid(); body(e, [(2, 13.6), (24, 13.6), (23, 24.6), (3, 24.6)], KR, '341c14', .02, 2.4, .05 * np.sin(X * 1.1 + np.floor(Y / 3.7) * 2), raw=1, part=.8); e.c[(np.abs(Y - 17.5) < .6) & e.a] = rgb(KR[0]); e.c[(np.abs(Y - 21.5) < .6) & e.a & (Y > 14)] = rgb(KR[0]); [e.dots([(x, y)], KR[0]) for x in (4, 21) for y in (15, 19, 23)]
        lay(e, (np.abs(X - 13) < 5.6) & (np.abs(Y - 19.4) < 4.4), .5, [LABEL], '5c3820', part=.5); lay(e, (np.abs(X - 13) < 5.6) & (Y > 14.6) & (Y < 16.4), .5, [C[2]], C[0], part=.1); paste(e, name, 13, 20, 8)
    return f
# young trees: the root sits in a ball of earth, wrapped in sacking and tied. Each has the leaf, the stem and the way of growing of its own kind
def rootball(e, C=JUTE):
    X, Y = e.grid(); wv = .08 * (((X.astype(int)) + 2 * Y.astype(int)) % 3 == 0) - .03; body(e, [(9, 18.4), (17, 18.4), (19, 20.6), (18.4, 23.4), (16.4, 24.8), (9.6, 24.8), (7.6, 23.4), (7, 20.6)], C, '2c1810', .0, 3.4, wv, part=.8); body(e, [(9.4, 19), (8, 16.6), (11, 17.4), (13, 16), (15, 17.4), (18, 16.6), (16.6, 19)], C, '2c1810', .1, 2, wv, part=.5); line_(e, [(9, 19), (13, 19.8), (17, 19)], 'c84c3c'); e.dots([(13, 20), (12, 21), (14, 21)], 'c84c3c')
def stem(e, P, w, R, l=.05): tube(e, P, w, R, '28141c', l)
BARK_ = ['4c2c20', '7c4c30', 'ac7444', 'd4a064', 'ecc890']
def s_coconut(e):  # out of its own nut
    O = orchard; G = O.PALM
    for a, n, b, l in ((-176, 10.6, -2.6, .04), (-4, 10.6, 2.6, -.1), (-146, 11, -2.6, .06), (-34, 11, 2.6, -.07), (-116, 10.6, -1.6, .02), (-64, 10.6, 1.6, -.03)): blade_(e, 13, 12.6, n, 1.7, a, G, '082428', l + .04, mid=G[5], bend=b)
    stem(e, [(13, 18), (13, 11.4)], [1.6, 1.1], ['5c7c2c', '8cac3c', 'c4d468', 'ecf0a8'])
    X, Y = e.grid(); fb = .09 * np.sin(X * 2.4 + Y * .8) + .05 * np.sin(X * .7 - Y * 2.9); body(e, [(8, 16.6), (13, 15.4), (18, 16.6), (20.4, 19.8), (18.6, 23.6), (13, 24.8), (7.4, 23.6), (5.6, 19.8)], O.NUT, '2a1214', .02, 5, fb, part=.8); e.dots([(10, 19), (14, 18), (13, 21)], '2a1214'); e.dots([(8, 18), (9, 17)], O.NUT[6])
def s_mango(e):  # long leaves that hang, the young ones red
    O = orchard; G = O.MANGOL; RD = ['5c1c20', '8c3428', 'bc5838', 'e4885c', 'f8c094', 'ffe4c8']; stem(e, [(13, 18), (12.6, 12), (13, 7)], [1.3, 1.1, .9], BARK_)
    for x, y, a, n, l in ((13, 11, 176, 9, .03), (13, 11, 4, 9, -.1), (13, 8, -160, 10, .05), (13, 8, -20, 10, -.07), (13, 7, -130, 7.4, .07), (13, 7, -50, 7.4, -.04)): blade_(e, x, y, n, 1.8, a, G, '08242a', l, mid=G[5], bend=2.6 * (1 if abs(a) < 90 else -1))
    for a, n in ((-108, 5), (-72, 5)): blade_(e, 13, 6.6, n, 1.4, a, RD, '3c1018', .08, mid=RD[4])
    rootball(e)
def s_lychee(e):  # leaves in pairs, two early fruit
    O = orchard; G = O.LYCH; stem(e, [(13, 18), (13.4, 11), (12.8, 6)], [1.3, 1.1, .8], BARK_)
    for x, y, d, n, l in ((13.2, 11, 1, 8.6, -.08), (13.2, 11, -1, 8.6, .04), (13, 7, 1, 8.4, -.05), (13, 7, -1, 8.4, .07)): a = -14 if d > 0 else 194; blade_(e, x, y, n, 2.1, a, G, '0a201c', l, mid=G[5])
    blade_(e, 12.8, 7, 5.6, 1.9, -90, G, '0a201c', .1, mid=G[5]); line_(e, [(13, 12), (17, 12)], BARK_[1]); line_(e, [(13, 13), (9, 13)], BARK_[2]); [(orb_(e, x, y, 2.5, O.LYCF, '2c0814', l, part=.85), e.dots([(x, y), (x + 1, y + 1), (x - 1, y + 1)], O.LYCF[1])) for x, y, l in ((18.6, 14, -.04), (7.6, 14.6, .06))]; rootball(e)
def s_starfruit(e):  # feathered leaves that fold at night, a few pink flowers
    O = orchard; G = O.STARL; stem(e, [(13, 18), (12.4, 11), (13.2, 5)], [1.3, 1, .8], BARK_)
    for x, y, a, n, l in ((12.8, 12, -172, 10.4, .03), (12.8, 11, -10, 10.4, -.09), (13, 7, -128, 7.4, .08), (13, 7, -48, 7.4, -.03)):
        c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); [blade_(e, x + c * k, y + s_ * k, 3.8, 1.35, a + d * 64, G, '14301c', l + .06 * d, part=.5) for k in np.arange(2, n - 1, 3) for d in (1, -1)]; blade_(e, x + c * (n - 2.4), y + s_ * (n - 2.4), 3.8, 1.4, a, G, '14301c', l + .06, part=.5); e.dots([(x + c * k, y + s_ * k) for k in np.arange(0, n - 1, .8)], G[5])
    [sticker(e, x, y, ['.p.', 'pwp', '.p.'], {'p': 'f098bc', 'w': 'fff0d0'}, 'a83c6c', .5) for x, y in ((8, 14), (15, 13))]; rootball(e)
def s_lime(e):  # round and thorny, shining leaves, two small limes
    O = orchard; G = O.LIMEG; stem(e, [(13, 18), (13, 9)], [1.3, 1.1], BARK_)
    for x, y, a, n, l in ((13, 10.6, 180, 8, .0), (13, 10.6, 0, 8, -.12), (13, 9, -150, 8.6, .05), (13, 9, -30, 8.6, -.08), (13, 8, -116, 7, .07), (13, 8, -64, 7, -.04)): blade_(e, x, y, n, 2.3, a, G, '0c2420', l, mid=G[5])
    e.dots([(11, 15), (16, 14)], 'd4a064'); orb_(e, 8.4, 13.4, 2.5, O.LIMEF, '14301c', .04, part=.85); orb_(e, 17.8, 12.8, 2.5, O.LIMEF, '14301c', -.06, part=.85); rootball(e)
def s_mandarin(e):  # a little ball on a stick, full of suns already
    O = orchard; G = O.LIMEG; stem(e, [(13, 18), (13, 11)], [1.2, 1.1], BARK_); X, Y = e.grid(); body(e, [(13 + 8.4 * np.cos(a) * (1 + .07 * np.sin(a * 7)), 7.6 + 5.8 * np.sin(a) * (1 + .09 * np.sin(a * 6 + 1))) for a in np.linspace(0, 2 * np.pi, 26)[:-1]], G, '0c2420', -.1, 5)
    for x, y, a, l in ((6, 8, 184, .0), (8.6, 4.6, 226, .05), (13, 3, -90, .02), (17.4, 4.6, -46, -.04), (20, 8, -4, -.1), (11, 7, 220, .07), (16, 7.6, -30, -.04), (12.6, 11, 130, .0)): blade_(e, x - 1.6 * np.cos(np.radians(a)), y - 1.6 * np.sin(np.radians(a)), 4.8, 1.7, a, G, '0c2420', l + .06, part=.5)
    for x, y, l in ((7.6, 10.6, .05), (13.6, 9, .02), (18.4, 11, -.07), (10.6, 4.6, .04), (17, 5.4, -.04)): orb_(e, x, y, 2, O.MANDF, '4c1810', l + .06, part=.7)
    rootball(e)
def s_cacao(e):  # big hanging leaves; a tiny pod straight out of the stem
    O = orchard; G = O.JUNG; stem(e, [(13, 18), (13.4, 10), (13, 6)], [1.6, 1.3, .9], ['341c1c', '5c342c', '8c5440', 'bc8060', 'e4b490'])
    for x, y, a, n, w, l in ((13.2, 9.6, 166, 9.6, 2.7, .0), (13.2, 9.6, 14, 9.6, 2.7, -.12), (13, 6.6, -160, 9.4, 2.7, .07), (13, 6.6, -20, 9.4, 2.7, -.05)): blade_(e, x, y, n, w, a, G, '08202a', l, mid=G[5], bend=2.2 * (1 if abs(a) < 90 else -1))
    blade_(e, 12.6, 6.6, 5.4, 1.7, -104, O.REDT, '380c20', .12, mid=O.REDT[5]); blade_(e, 13.4, 6.6, 5, 1.6, -70, O.REDT, '380c20', .04, mid=O.REDT[4]); tube(e, [(15, 11.6), (16.4, 13.6), (17, 16.4)], [1, 1.9, .6], O.CACF, '340c14', .05, part=.85); rootball(e)
def s_island_fig(e):  # leaves like hands and a stem as grey as an elephant
    O = orchard; G = O.FIGG; stem(e, [(13, 18), (12.4, 11), (13, 7)], [1.9, 1.5, 1], ['4c4450', '7c7078', 'a89c98', 'd0c8bc', 'f0ecdc'])
    def hand_(x, y, a, z, l): c, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); q = lambda P: [(x + (u * c - v * s_) * z, y + (u * s_ + v * c) * z) for u, v in P]; body(e, q([(0, 0), (-1, -3), (2, -5), (3.4, -2.4), (6, -4), (6.6, -1.6), (9.4, 0), (6.6, 1.6), (6, 4), (3.4, 2.4), (2, 5), (-1, 3)]), G, '081c24', l, 2.6, part=.7, soft=4); line_(e, q([(0, 0), (7.6, 0)]), G[5]); line_(e, q([(2, 0), (4.6, -2.6)]), G[4]); line_(e, q([(2, 0), (4.6, 2.6)]), G[4])
    for P in ([(13, 11), (9, 11)], [(13, 11), (17, 10.6)], [(13, 8), (13, 5)]): tube(e, P, .8, ['7c7078', 'a89c98', 'd0c8bc'], '2c2430', .0)
    hand_(10, 10.6, 190, 1, .05); hand_(16, 10.2, -8, 1, -.1); hand_(13, 8.6, -90, .8, .05); orb_(e, 9.6, 15, 2, O.FIGF, '1c0c28', .08, 2.3, part=.85); orb_(e, 17, 14.6, 2.1, O.FIGF, '1c0c28', .02, 2.4, part=.85); rootball(e)
SAPL = dict(coconut=s_coconut, mango=s_mango, lychee=s_lychee, starfruit=s_starfruit, lime=s_lime, mandarin=s_mandarin, cacao=s_cacao, island_fig=s_island_fig)
ALL = {**{n + '_seeds': packet(n) for n in SEED}, **{n + '_seeds': starter(n) for n in ROOT}, **{n + '_sapling': f for n, f in SAPL.items()}}
if __name__ == '__main__':
    import sys; N = sys.argv[3:] or list(ALL); show([bag(ALL[n])() for n in N], sys.argv[1], int(sys.argv[2]), (214, 184, 140), 6 if len(N) < 20 else 12)
