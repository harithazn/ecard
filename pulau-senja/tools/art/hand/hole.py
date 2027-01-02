# The square of sea in Elder Marlin's floor: a hatch sawn into the boards, two of the legs his house stands on, a ladder, and something that swims by. python hole.py OUT.png ZOOM
import sys
from shopkit import *
SEAW = ['0c2c4c', '124a70', '1a6c90', '2c94ac', '58bcc0', '98e0d4', 'dcfcec']; SEAL = '081c34'; FR = BK['c89c64']; CUT = BK['8a5a34']
def hole(q):  # q: 0 to 3, the water moves on and the fish with it
    e = room(152, 96); X, Y = e.grid(); x0, y0, x1, y1 = 12, 14, 140, 78; M = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); t = q * np.pi / 2
    # the sea: dark under the boards, lighter where the lamp reaches it
    L = .2 + .0075 * (Y - y0) + .05 * np.sin(X * .05 + 1); w = np.sin(X * .16 + np.sin(Y * .35) * 1.4 + t) + .7 * np.sin(X * .07 - Y * .5 - t * 1 + 2); L = L + .07 * (w > .75) - .05 * (w < -1.05); lay(e, M, L, SEAW, SEAL, part=.9)
    # a fish goes round and round down there
    fx, fy = (48, 76, 104, 76)[q], (56, 60, 56, 50)[q]; d = (1, 1, -1, -1)[q]; f = np.hypot((X - fx) / 9, (Y - fy) / 2.6) < 1; f |= (np.abs(Y - fy) < (-(X - fx) * d - 7) * .62) & ((X - fx) * d < -7) & ((X - fx) * d > -14); e.paint(f & M, .12 + .02 * (Y - fy), SEAW)
    # light on the water: short strokes, longer in front
    r = np.random.default_rng(5)
    for i in range(15):
        y = y0 + 20 + i * 2.9; n = 4 + i * .55; x = x0 + 8 + (r.uniform(0, 108) + 6 * np.sin(t + i)) % 108; line_(e, [(x, y), (min(x + n, x1 - 3), y)], SEAW[4 + (i % 4 == 0)]); 
        if i % 3 == 0: line_(e, [(x + 3, y + 1), (min(x + n + 3, x1 - 3), y + 1)], SEAW[1])
    sea = e.c.copy()
    # the boards, sawn through: you look at their ends, and at the beam that carries them
    planks(e, x0, y0, x1, y0 + 7, 1, *CUT, 1, -.06, 4, g=1); [line_(e, [(x0 + 15.5 + i * 17, y0 + 1), (x0 + 15.5 + i * 17, y0 + 6)], CUT[1]) for i in range(7)]; planks(e, x0, y0 + 7, x1, y0 + 13, 1, *BK['6a4428'], 1, -.14, 5, g=1); e.paint(M & (Y > y0 + 13) & (Y < y0 + 17), .1, SEAW)
    # two legs of the house, green up to where the tide stands
    for x in (40, 102): rod(e, x, y0 + 9, x, y0 + 27, 4.4, *BK['7a5a3c'], -.1); k = (np.abs(X - x) < 4.6) & (Y > y0 + 19) & (Y < y0 + 27.5) & M; lay(e, k, .42 - .05 * (X - x) + .05 * np.sin(Y * 2 + X), ['16342c', '265034', '3c7038', '6c9840', 'a0bc50'], SEAL, part=.9)
    # the frame, worn smooth by four generations of elbows
    planks(e, x0 - 7, y0 - 7, x1 + 7, y0, 1, *FR, 1, .02, 7, g=1); [planks(e, a, y0 - 5, a + 6, y1 + 4, 1, *FR, 0, .0, 8, g=1) for a in (x0 - 6, x1)]; planks(e, x0 - 7, y1, x1 + 7, y1 + 9, 1, *FR, 1, .05, 9, g=1); [e.dots([(a, b), (a + 1, b)], FR[1]) for a in (x0 - 4, x1 + 2) for b in (y0 - 4, y1 + 4)]
    for a in (64, 79): rod(e, a, y0 - 11, a, y0 + 31, 1.8, *BK['e0b070'], .0); orb_(e, a, y0 - 11, 2.5, *BK['e0b070'], .05, part=.9, back=0, hi=0)
    for b in (4, 12, 20, 28): rod(e, 64, y0 + b, 79, y0 + b, 1.5, *BK['e0b070'], .05 - .004 * b)
    k = M & (Y > y0 + 26.5 + .7 * np.sin(X * .9 + t)) & (Y < y0 + 40) & (np.abs(X - 71) < 42); e.c[k] = sea[k]
    for a, b in ((40, 7), (102, 7), (64, 4), (79, 4)): b += q % 2; line_(e, [(a - b, y0 + 26), (a - b + 2, y0 + 28), (a, y0 + 29), (a + b - 2, y0 + 28), (a + b, y0 + 26)], SEAW[5 + (b > 5)]); line_(e, [(a - 3, y0 + 31), (a + 3, y0 + 31)], SEAW[1])
    # a ladder down, a cleat with a line, a float that has drifted in
    y = y1 + 4; rod(e, 26, y, 38, y, 1.7, IRON, IRL, .05); rod(e, 32, y - 2, 32, y + 2, 1.5, IRON, IRL, .0); tube(e, [(32, y - 1), (35, y1 - 8), (44, y1 - 15), (58, y1 - 17 + q % 2)], .9, *BK['e8d4a0'], .05, part=.9)
    fy = y1 - 18 + q % 2; orb_(e, 62, fy, 4.6, *BK['d84838'], .0, part=.9, back=0); e.paint(np.hypot((X - 62) / 4.6, (Y - fy) / 4.6) < .96 * (np.abs(Y - fy - .6) < 1.3), .8 - .05 * (X - 62), LINEN); e.paint(M & (np.abs(np.hypot((X - 62) / 7.5, (Y - fy - 4.4) / 2) - 1) < .25) & (Y > fy + 4), .8, SEAW)
    return done(e)
SHOP = {f'hole{q}': (R_(hole, q), 'c89c64', '3a7a8a', 11.5, 13) for q in range(4)}
if __name__ == '__main__':
    z = int(sys.argv[2]); L = [dyed(hole(q), 'c89c64', '3a7a8a') for q in (0, 1)]; O = Image.new('RGBA', (L[0].width, L[0].height * 2), (0xb8, 0x90, 0x60, 255)); [O.alpha_composite(p, (0, i * p.height)) for i, p in enumerate(L)]; O.resize((O.width * z, O.height * z), 0).save(sys.argv[1])
