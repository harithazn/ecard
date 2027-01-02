# Carpenter's, smith's and potter's brushes: boards, bands, table tops, pots, glass. What is built from them is decided in each drawing
from yard import *
IRON = ['1c1c2a', '34364a', '54586c', '7c8294', 'a8b0bc', 'd4dce0', 'f8fcfc']; IL = '12121e'
BRASS = ['4c2814', '84501c', 'b87c20', 'e0a82c', 'f8d050', 'fdee9c', 'fffce0']; BRL = '2e1610'
BRICK = ['3c1420', '682028', '94342c', 'bc5034', 'dc7844', 'f2a868', 'fcd8a4']; BKL = '260c18'
CLAY = ['4c1c1c', '80342a', 'b05434', 'd47c48', 'eca868', 'fad09c', 'fff0d0']; CLL = '301014'
OAK = ['2e1418', '502622', '784030', 'a0603c', 'c48850', 'e4b472', 'f8dca4']; OL = '1e0c14'
TEAL = ['0c2c3c', '145058', '1e7c74', '34a88c', '68cca0', 'a8ecc0', 'e4fce8']; TL = '081c28'
GLASS = ['24506c', '3c7c98', '68b0c4', 'a4dce0', 'dcf8f4']
def boards(e, x0, y0, x1, y1, n, R, line, flat=0, l=0., seed=0, edge=1):  # boards side by side. flat: they lie, otherwise they stand. No two the same width or light
    X, Y = e.grid(); rng = np.random.default_rng(seed + 7); cut = np.cumsum(rng.uniform(.85, 1.15, n)); cut = np.concatenate([[0], cut / cut[-1]]); m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1); cast(e, m, R, by=1); k = (Y - y0) / (y1 - y0) if flat else (X - x0) / (x1 - x0); i = np.clip(np.digitize(k, cut) - 1, 0, n - 1); w = (k - cut[i]) / (cut[i + 1] - cut[i]); t = rng.uniform(-.06, .06, n)[i]
    L = .58 + l + t - (.16 * (w - .4) if flat else .12 * (w - .4) + .10 * ((X - x0) / (x1 - x0) - .4)) - .12 * np.clip((Y - y1 + 6) / 6, 0, 1) * (not flat); e.paint(m, L, R, CU, line=line if edge else None); inn = m & ~ring(m)
    for j in range(1, n): p = cut[j]; e.dots([(x, y0 + p * (y1 - y0)) for x in np.arange(x0 + 1, x1 - .5)] if flat else [(x0 + p * (x1 - x0), y) for y in np.arange(y0 + 1, y1 - .5)], R[0] if edge else R[1])
    for j in range(n):
        a = (cut[j] + cut[j + 1]) / 2
        for q in range(2): s, ln = rng.uniform(.06, .6), rng.uniform(.18, .36); g = [(x0 + (s + d * ln) * (x1 - x0), y0 + a * (y1 - y0) + (q - .5) * 2 + (d > .5)) if flat else (x0 + a * (x1 - x0) + (q - .5) * 2 + (d > .5) * .9, y0 + (s + d * ln) * (y1 - y0)) for d in np.linspace(0, 1, 24)]; grain(e, g, R, -1, inn)
    return m
def nail(e, x, y, c='5c5060', h='d8d4e0'): e.dots([(x, y)], c); e.dots([(x - 1, y - 1)], h)
def strap(e, x0, y0, x1, y1, R=IRON, line=IL, l=0.):  # a band of metal with its rivets
    X, Y = e.grid(); up = (y1 - y0) > (x1 - x0); k = (X - x0) / (x1 - x0) if up else (Y - y0) / (y1 - y0); m = box(e, x0, y0, x1, y1, lambda X, Y: .64 + l - .30 * k + .10 * np.sin((Y if up else X) * .5), R, line); n = int((y1 - y0 if up else x1 - x0) // 7)
    for i in range(n): t = (i + .5) / n; p = ((x0 + x1) / 2 - .5, y0 + t * (y1 - y0)) if up else (x0 + t * (x1 - x0), (y0 + y1) / 2 - .5); e.dots([p], R[6]); e.dots([(p[0] + 1, p[1] + 1)], R[1])
    return m
def top(e, x0, x1, y, d, h, R=OAK, line=OL, n=3, l=0.):  # a table top seen a little from above: its face d deep, its edge h high
    boards(e, x0, y - d, x1, y, n, R, line, 1, .14 + l, int(x0 + y)); X, Y = e.grid(); m = (X > x0) & (X < x1) & (Y > y - 1) & (Y < y + h); e.paint(m, .50 + l - .1 * (Y - y) / h + .04 * np.sin(X * .8), R, CU, line=line)
def leg(e, x, y0, y1, w, R=OAK, line=OL, l=0.): box(e, x - w, y0, x + w, y1, lambda X, Y: .54 + l - .18 * (X - x) / w - .18 * np.clip((y0 + 6 - Y) / 6, 0, 1), R, line)
def jar(e, x, foot, w, h, R, line, neck=.6, lid=None, fill=None, gl=None):  # a bottle or a jar; gl: glass you look through, fill: how high
    X, Y = e.grid(); t = (foot - Y) / h; r = np.where(t < .62, w * (1 - .22 * np.clip(.12 - t, 0, 1) * 6), w * np.where(t < .78, 1 - (1 - neck) * np.sin((t - .62) / .16 * np.pi / 2), neck)); m = (t > 0) & (t < 1) & (np.abs(X - x) < r); q = (X - x) / np.maximum(r, .5); cast(e, m, R, by=2); L = .62 - .34 * q + .06 * (t - .5); e.paint(m, L, R, [(i + 1) / len(R) for i in range(len(R) - 1)], line=line)
    if gl and fill is not None: k = m & ~ring(m) & (t > fill); e.paint(k, .7 - .3 * q, gl, [(i + 1) / len(gl) for i in range(len(gl) - 1)])
    e.dots([(x - w * .45, foot - h * .5), (x - w * .45, foot - h * .5 + 1), (x - w * .45, foot - h * .5 + 2)], 'ffffff')
    if lid: box(e, x - w * neck - 1, foot - h - 2, x + w * neck + 1, foot - h + 1.6, .6, lid, line, [(i + 1) / len(lid) for i in range(len(lid) - 1)])
    return m
def sheet(L, path, z=7, W=1400, bg=(146, 190, 92)):
    rows, x, row = [], 4, []
    for i in L:
        if x + i.width * z > W: rows.append(row); row = []; x = 4
        row.append((x, i)); x += i.width * z + z * 2
    rows.append(row); H = sum(max(i.height for _, i in r) * z + 8 for r in rows); O = Image.new('RGB', (W, H), bg); y = 0
    for r in rows:
        h = max(i.height for _, i in r) * z
        for x, i in r: q = i.resize((i.width * z, i.height * z), 0); O.paste(q, (x, y + h - q.height), q)
        y += h + 8
    O.save(path); print(O.size)
