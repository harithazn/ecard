# Puts everything that stands or hangs inside into the game: python pack_rooms.py. Writes art/two/handr.png and its places in map.json.
# x/NAME takes the two colours of its house (its dots are written down as codes, see indoors.py); r/NAME belongs to one of the six shops and has its colours already; a star at the end is what shines there after dark
import json, os, numpy as np
from PIL import Image
import shopkit, hole, roomwalls, seats, beds, tables, shelves, stoves, tall, store2, wallart
from indoors import raw, dyed
from stoves import lit
here = os.path.dirname(os.path.abspath(__file__)); OUT = here + '/../../../art/two/'; d = json.load(open(OUT + 'map.json')); P = {}
def put_in(k, a, ax, ay, whole=0):
    ys, xs = np.nonzero(a[..., 3]); x0, y0, x1, y1 = (0, 0, a.shape[1], a.shape[0]) if whole else (int(xs.min()) & ~1, int(ys.min()) & ~1, int(xs.max()) + 1, int(ys.max()) + 1); P[k] = a[y0:y1, x0:x1], round(ax + .5 - x0, 1), round(ay + 1 - y0, 1); return x0, y0
def run(f, v): return f(*v) if isinstance(v, tuple) else f(v)
# how high above the floor the upper edge of a thing on the wall hangs
HIGH = dict(window=116, banner=122, guitar=120, paddles=112, net=116, mirror=118, oldmap=114, chalk=112, clock=108, trophy=116, bigpaint=112, plates=112, picture0=112, picture1=112, picture2=112, picture3=112, toolrack=106, calendar=110, album=108, porthole=104, herbs=118, hangfern=122, fairylights=108, hatpegs=106)
def job(j):
    kind, k = j
    if kind == 'x': f, v, ax, ay = X_[k]; e = run(f, v); return np.array(raw(e)), lit(e), ax, ay
    if kind == 'w': return np.array(raw(roomwalls.strip(k))), None, 15.5, 139
    if kind == 's': p, n = roomwalls.shopwall(k); return np.array(p), None if n is None else np.array(n), 116, 139
    if kind == 'r': f, a, b, ax, ay = shopkit.SHOP[k]; e = f(); return np.array(dyed(e, a, b)), lit(e), ax, ay
X_ = {}; shopkit.SHOP.update(hole.SHOP)
for M in (seats, beds, tables, shelves, stoves, tall, store2, wallart): X_.update(getattr(M, 'PICS', {}))
X_.update(wallart.HANG)
J = [('x', k) for k in X_] + [('w', k) for k in roomwalls.KINDS] + [('s', k) for k in roomwalls.SHOPW] + [('r', k) for k in shopkit.SHOP]
from multiprocessing import get_context
with get_context('fork').Pool(4) as pool: R = pool.map(job, J, 2)
for (kind, k), (a, l, ax, ay) in zip(J, R):
    if kind == 'w': put_in('x/w_' + k, a, ax, ay, 1); continue
    if kind == 's':
        put_in('r/' + k, a, ax, ay, 1)
        if l is not None: put_in('r/' + roomwalls.NIGHTW[k], l, ax, ay)
        continue
    key = ('x/' if kind == 'x' else 'r/') + k
    if k in HIGH and kind == 'x': ys = np.nonzero(a[..., 3].any(1))[0]; ay = (int(ys.min()) & ~1) + HIGH[k] - 1
    if k == 'post': ay += 2
    if k == 'window': g = np.array(roomwalls.glass_()); put_in('x/windownight', g, ax, ay)
    put_in(key, a, ax, ay)
    if l is not None and l[..., 3].any(): put_in(key + '*', l, ax, ay)
old = {k for k in d['m'] if k[:2] in ('x/', 'r/')}; print('not drawn:', sorted(k for k in old - set(P) if not k.endswith('*'))); print('new:', sorted(set(P) - old)); size = []
for k in old: del d['m'][k]
def sheet(name, K, W, part=0):
    x = y = row = 0; at = {}; rest = []; first = name; name += str(part or '')
    for k in sorted(K, key=lambda k: -P[k][0].shape[0]):
        h, w = P[k][0].shape[:2]
        if x + w > W: x = 0; y += row + 1; row = 0
        if rest or y + h > 4000: rest.append(k); continue
        at[k] = x, y; row = max(row, h); x += w + 1
    S = np.zeros((y + row, W, 4), np.uint8)
    for k, (x, y) in at.items(): a = P[k][0]; S[y:y + a.shape[0], x:x + a.shape[1]] = a
    S[S[..., 3] == 0] = 0; Image.fromarray(S, 'RGBA').save(OUT + name + '.png', optimize=True); size.append((name, len(at), S.shape[:2], os.path.getsize(OUT + name + '.png')))
    if name not in d['a']: d['a'].append(name)
    n = d['a'].index(name)
    for k, (x, y) in at.items(): a, ax, ay = P[k]; d['m'][k] = [n, x, y, a.shape[1], a.shape[0], ax, ay]
    if rest: sheet(first, rest, W, part + 1)
sheet('handr', P, 1000); used = sorted({v[0] for v in d['m'].values()}); gone = [a for i, a in enumerate(d['a']) if i not in used]; d['a'] = [d['a'][i] for i in used]; d['m'] = {k: [used.index(v[0])] + v[1:] for k, v in d['m'].items()}
json.dump(d, open(OUT + 'map.json', 'w'), separators=(',', ':')); print(len(P), 'pictures', size, 'no longer needed:', gone)
