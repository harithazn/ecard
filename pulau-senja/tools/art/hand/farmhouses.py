# The houses of the farm, and what the farm builds
from house import *
def home(at=1):  # where you live: a red roof, a gable with your bedroom behind it, a porch to sit on in the rain. The wood is stacked, the barrel is full
    e = Easel(400, 320); ax, f = 44, 300; X, Y = e.grid(); R = TERRA
    # the long part: roof, chimney, wall
    slope(e, ax + 92, ax + 300, f - 216, f - 116, 'barrel', R, lean=5, rh=12, tw=10, seed=4, odd=OLDT, some=.12)
    ridge(e, ax + 98, ax + 296, f - 216)
    chimney(e, ax + 236, ax + 264, f - 248, f - 190 + 0 * X, 'stone', seed=5); shade(e, box_(e, ax + 265, f - 214, ax + 276, f - 188), R, 2)
    W = box_(e, ax + 108, f - 110, ax + 286, f - 24); clap(e, W, ax + 20, ax + 286, f - 110, seed=3); under(e, W, f - 108, 13, WHT); eaves(e, ax + 92, ax + 300, f - 117, lace=0)
    door(e, ax + 176, f - 24, 42, 84); window(e, ax + 222, f - 92, ax + 266, f - 44, ROSEC, nx=2); shutter(e, ax + 207, f - 92, ax + 219, f - 42); shutter(e, ax + 269, f - 92, ax + 281, f - 42); flowerbox(e, ax + 220, ax + 268, f - 40, 'ryp', 9, seed=2); lantern(e, ax + 146, f - 84)
    floor_(e, ax + 118, ax + 292, f - 26, f - 10, 5); S_ = box_(e, ax + 118, f - 10, ax + 292, f); stonew(e, S_, size=12, flat=.7, seed=8, l=-.04)
    # the gable in front
    G_ = (64, f - 196, ax - 12, ax + 140, f - 110); c = ax + 64; fr = gable(e, c, f - 192, ax - 10, c + 74, f - 106, 62, 'barrel', R, rh=11, tw=10, seed=6, odd=OLDT, some=.12)
    M = (X > ax) & (X < ax + 128) & (Y > fr) & (Y < f - 12); clap(e, M, ax, ax + 210, f - 200, seed=7); under(e, M, fr, 15, WHT); Q = box_(e, ax - 2, f - 14, ax + 130, f); stonew(e, Q, size=13, flat=.7, seed=9)
    corner(e, ax, f - 108, f - 14, 4); corner(e, ax + 124, f - 108, f - 14, 4, l=-.1); ridgev(e, c, f - 254, f - 194); barge(e, c, f - 192, ax - 10, c + 74, f - 106, th=7);
    window(e, c - 11, f - 158, c + 11, f - 132, None, arch=11, ny=2, sill=1); window(e, ax + 36, f - 96, ax + 92, f - 40, ROSEC, nx=3, ny=3); shutter(e, ax + 18, f - 96, ax + 33, f - 38); shutter(e, ax + 95, f - 96, ax + 110, f - 38); flowerbox(e, ax + 34, ax + 94, f - 36, 'yor', 10, seed=5); lantern(e, ax + 64, f - 112)
    # the porch: posts, rail, steps, a pot
    for x in (ax + 139, ax + 202, ax + 287): post(e, x, f - 111, f - 15, 3)
    railing(e, ax + 206, ax + 284, f - 15, 24); steps(e, ax + 156, ax + 196, f - 11, 2, 5, 6)
    pad(e, ax + 288, f - 104, 9, 6, IVYG, -.04, 31, ln=5, wd=1.8, step=3.3); creeper(e, [(ax + 292, f - 4), (ax + 290, f - 30), (ax + 293, f - 60), (ax + 286, f - 92), (ax + 270, f - 112), (ax + 246, f - 116)], 7, 12, fl='w')
    # what stands round it
    barrel(e, ax - 20, f + 2, 42, 13); vase(e, ax - 2, f + 8, 11, 19, COBALT, '0c1440'); pad(e, ax - 2, f - 14, 10, 8, IVYG, .0, 40, ln=7, wd=1.6, step=3.6); blooms(e, [(ax - 6, f - 18, 'y'), (ax + 2, f - 20, 'y'), (ax - 1, f - 13, 'o')])
    for i, (x, y) in enumerate(((ax + 304, f - 1), (ax + 317, f), (ax + 330, f - 1), (ax + 310, f - 12), (ax + 323, f - 12), (ax + 317, f - 23))): logs_end(e, x, y - 5, 6.6)
    for x, k, s in ((ax + 22, 'ro', 3), (ax + 60, 'yw', 4), (ax + 104, 'pr', 5), (ax + 226, 'wy', 6), (ax + 262, 'rp', 7)): bushlet(e, x, f + 5, 13, 7, k, s)
    return e
def home_n(): return night(home)()
