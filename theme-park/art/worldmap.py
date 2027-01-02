# The world one can buy: a map in dots, from public domain coastlines (Natural Earth). python3 worldmap.py path/to/naturalearth_lowres.shp
import sys, os, shapefile, numpy as np; from PIL import Image, ImageDraw
from fair import *; import catalog
W_, H_ = 640, 330; LAT0, LAT1 = 83.6, -60.
def xy(lon, lat): return (lon + 180) / 360 * W_, (LAT0 - lat) / (LAT0 - LAT1) * H_
PLOTS = [('carousel', -1.5, 52.5), ('ferris', -87.6, 41.9), ('voladores', -97, 20), ('samba', -43, -22.9), ('cablecar', -68, -16.5), ('pyramid', 31, 30), ('palanquins', -1, 7), ('umbrellas', 39, 9), ('baobab', 47, -19), ('ostrich', 22, -33.6), ('matryoshka', 37.6, 55.7), ('carpet', 33, 39), ('autorick', 77, 28), ('dragoncoaster', 110, 34), ('koinobori', 138, 36), ('wau', 102, 4), ('bullrace', 113, -7.5), ('kangaroo', 134, -25), ('zorb', 175, -39), ('geyser', -19, 65), ('blanket', -150, 62), ('timber', -100, 55), ('landdive', 167, -15.5), ('bananasled', -109.3, -27.1), ('condor', -70, -40), ('tiletower', 65, 41), ('yurts', 105, 47), ('bigwave', -156, 20), ('camels', 45, 9.6), ('duneslide', -13, 24.5), ('bobsled', -77, 18), ('viking', 9, 61)]
def land(path):
    S = Image.new('L', (W_ * 4, H_ * 4)); d = ImageDraw.Draw(S)
    for s in shapefile.Reader(path).shapes():
        P = list(s.parts) + [len(s.points)]
        for a, b in zip(P, P[1:]): d.polygon([(xy(*p)[0] * 4, xy(*p)[1] * 4) for p in s.points[a:b]], fill=255)
    return np.array(S.resize((W_, H_), Image.BOX)) > 110
def main(path):
    M = land(path); e = Fair(W_, H_); W = e.win(0, 0, W_, H_, 0); X, Y = W[1], W[2]; M = M[:X.shape[0], :X.shape[1]]; lat = LAT0 - Y / H_ * (LAT0 - LAT1); w = np.sin(Y * .9 + 1.6 * np.sin(X * .06) + np.sin(X * .17)); e.lay(W[0], np.ones_like(M), .40 + .16 * (w > .93) - .04 * np.abs(Y / H_ - .5), BLUE, 0)
    sh = M.copy()
    for k in (1, 2, 3): sh = grow1(sh); e.c[sh & ~M] = WATER.C[3] if k == 1 else np.where((sh & ~M)[..., None], e.c, 0)[sh & ~M] if k < 3 else e.c[sh & ~M]
    o = grow1(grow1(M)) & ~M; e.c[o] = WATER.C[3]; n = SOFT[:M.shape[0], :M.shape[1]] - .5; f = FINE[:M.shape[0], :M.shape[1]] - .5; t = np.abs(lat) + 9 * n
    LO = X / W_ * 360 - 180 + 34 * n
    dry = ((np.abs(lat - 24 + 8 * n) < 9) & ((LO > -18) & (LO < 62))) | ((np.abs(lat + 25) < 7 + 6 * n) & (LO > 117) & (LO < 145)) | ((np.abs(lat - 42 + 7 * n) < 5) & (LO > 55) & (LO < 112)) | ((np.abs(lat + 24) < 9) & (LO < -67) & (LO > -72)) | ((np.abs(lat - 33 + 5 * n) < 5) & (LO < -103) & (LO > -117)); up = ~np.roll(M, 1, 0) | ~np.roll(M, 1, 1); L = .52 + .24 * n + .2 * f + .16 * up
    for m, R in ((t < 16, GREEN), ((t >= 16) & (t < 46), LIME), ((t >= 46) & (t < 62), LEAF), (t >= 62, ICE)): e.lay(W[0], M & m, L + (.16 if R is ICE else 0), R, 0)
    e.lay(W[0], M & dry & (t < 62), L + .08, SAND, 0); edge = M & ~(np.roll(M, -1, 0) & np.roll(M, 1, 0) & np.roll(M, 1, 1) & np.roll(M, -1, 1)); low = M & ~np.roll(M, -1, 0); e.c[low] = rgb('1c4c3c')
    for i, (k, lon, lat_) in enumerate(PLOTS): x, y = xy(lon, lat_); R = [RED, YEL, PINK, VIOLET, ORANGE][i % 5]; e.ball(x, y - 9, 4.6, 4.6, R, .6); e.poly([(x - 3.4, y - 7), (x + 3.4, y - 7), (x, y)], R, .5, line=0); e.ball(x, y - 9, 1.8, 1.8, WHITE, .8, line=0, spec=0)
    return e
if __name__ == '__main__':
    e = main(sys.argv[1]); d = os.path.dirname(os.path.abspath(__file__)) + '/../assets/map'; os.makedirs(d, exist_ok=True); e.image().save(d + '/world.png', optimize=True); open(d + '/plots.tsv', 'w').write('#ride\tx\ty\n' + ''.join('%s\t%d\t%d\n' % (k, *xy(a, b)) for k, a, b in PLOTS))
