# Everything into the game: one picture a thing (its frames in a grid), and one list that every engine can read.
# python3 export.py            all that changed    |   python3 export.py carousel viking    only these
import sys, os, json, math, hashlib, importlib; from concurrent.futures import ProcessPoolExecutor as Pool
import numpy as np; from PIL import Image
import catalog, people, ground, items
H = os.path.dirname(os.path.abspath(__file__)); OUT = H + '/../assets'
def small(im):  # few colours, clear edges: the file gets four times smaller
    a = np.array(im); al = a[:, :, 3] > 0; f = a[:, :, :3].reshape(-1, 3); u = np.unique(f[al.ravel()], axis=0)
    if len(u) > 255: im.save('/dev/null', 'PNG'); return im
    key = {tuple(c): i + 1 for i, c in enumerate(u)}; code = (f[:, 0].astype(int) << 16) | (f[:, 1].astype(int) << 8) | f[:, 2]; uc = (u[:, 0].astype(int) << 16) | (u[:, 1].astype(int) << 8) | u[:, 2]; idx = np.searchsorted(uc, code).clip(0, len(uc) - 1) + 1; idx = np.where(al.ravel(), idx, 0).reshape(al.shape).astype('uint8'); p = Image.fromarray(idx, 'P'); p.putpalette([0, 0, 0] + [int(v) for c in u for v in c]); p.info['transparency'] = 0; return p
def one(a):
    F = [catalog.fn(a)(k / a['frames']).image() for k in range(a['frames'])]; w0, h0 = F[0].size; M = np.zeros((h0, w0), bool)
    for f in F: M |= np.array(f)[:, :, 3] > 0
    ys, xs = np.nonzero(M); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; w, h = int(x1 - x0), int(y1 - y0); n = len(F); cols = min(n, max(1, 4000 // w)); cols = min(cols, max(1, math.ceil(math.sqrt(n * h / w)))); rows = -(-n // cols); S = Image.new('RGBA', (w * cols, h * rows)); [S.paste(f.crop((x0, y0, x1, y1)), (k % cols * w, k // cols * h)) for k, f in enumerate(F)]
    d = f"{OUT}/{a['kind']}"; os.makedirs(d, exist_ok=True); name = a['fn'].strip('_'); small(S).save(f"{d}/{name}.png", optimize=True); bot = np.array(F[0])[y0:y1, x0:x1, 3] > 0; r = bot[int(h * .8):].any(0); q = np.nonzero(r)[0]; foot = int((q.min() + q.max()) / 2)
    return dict(kind=a['kind'], id=name, file=f"{a['kind']}/{name}.png", w=w, h=h, cols=cols, frames=n, fps=10 if a['kind'] == 'ride' else 8, footx=foot, footy=h - 2, name=a['name'], place=a['place'], tiles=[math.ceil((q.max() - q.min()) / 32), max(1, round(h * .3 / 32)) if a['kind'] in ('ride', 'house', 'shop', 'game') else 1])
def folk(j):
    k, p = j; S = people.sheet_of(lambda d, f, a: people.guest(p, d, f, a)) if not isinstance(p, str) else people.sheet_of(lambda d, f, a: people.mascot(p, d, f, a)); w, h = S.width // 6, S.height // 4; n = (p if isinstance(p, str) else p['name'].lower().replace(' ', '_')); kind = 'mascot' if isinstance(p, str) else 'staff' if k >= len(people.FOLK) else 'guest'; os.makedirs(f'{OUT}/{kind}', exist_ok=True); small(S).save(f'{OUT}/{kind}/{n}.png', optimize=True); return dict(kind=kind, id=n, file=f'{kind}/{n}.png', w=w, h=h, cols=6, frames=24, fps=8, footx=w // 2, footy=h - 3, name=n.replace('_', ' ').title(), place='', tiles=[1, 1])
if __name__ == '__main__':
    only = sys.argv[1:]; A = [a for a in catalog.A if not only or a['fn'] in only]; lst = f'{OUT}/park.json'; old = {e['kind'] + e['id']: e for e in json.load(open(lst))['things']} if only and os.path.exists(lst) else {}
    src = lambda m: hashlib.md5(b''.join(open(p, 'rb').read() for p in (H + '/fair.py', importlib.import_module(m).__file__))).hexdigest()[:10]; cache = H + '/.exported.json'; C = json.load(open(cache)) if os.path.exists(cache) else {}; have = {e['kind'] + e['id']: e for e in json.load(open(lst))['things']} if os.path.exists(lst) else {}; sig = {a['fn']: f"{src(a['mod'])}-{a['frames']}-{a['name']}-{a['place']}-{a['kind']}" for a in A}
    if not only: old = {k: v for k, v in have.items()}; A = [a for a in A if C.get(a['fn']) != sig[a['fn']] or a['kind'] + a['fn'].strip('_') not in have]  # only what changed
    C.update(sig); A = sorted(A, key=lambda a: -a['frames'])
    with Pool(4) as P:
        R = list(P.map(one, A, chunksize=1))
        if not only: R += list(P.map(folk, list(enumerate(people.FOLK + people.STAFF + ['tapir', 'panda', 'hornbill', 'frog'])), chunksize=2))
    json.dump(C, open(cache, 'w')); os.makedirs(f'{OUT}/ground', exist_ok=True); os.makedirs(f'{OUT}/item', exist_ok=True); W = []
    for i, (k, n, f, r) in enumerate(ground.WAYS): ground.atlas(f, r).save(f'{OUT}/ground/{k}.png', optimize=True); W.append(dict(id=k, name=n, file=f'ground/{k}.png', code=chr(97 + i)))
    S = Image.new('RGB', (32 * 5, 32)); [S.paste(ground.im(ground.grass_tile(v)), (v * 32, 0)) for v in range(5)]; S.save(f'{OUT}/ground/grass.png'); S = Image.new('RGB', (128, 32)); [S.paste(ground.im(ground.water_tile(v)), (v * 32, 0)) for v in range(4)]; S.save(f'{OUT}/ground/water.png')
    if not only:
        for k in items.ITEMS: getattr(items, k)().image().save(f'{OUT}/item/{k[2:]}.png'); R.append(dict(kind='item', id=k[2:], file=f'item/{k[2:]}.png', w=26, h=26, cols=1, frames=1, fps=1, footx=13, footy=25, name=k[2:].title(), place='', tiles=[1, 1]))
    for e in R: old[e['kind'] + e['id']] = e
    order = {k: i for i, k in enumerate('ride shop game house tree deco car guest staff mascot item'.split())}; cat = {a['fn'].strip('_'): i for i, a in enumerate(catalog.A)}; T = sorted(old.values(), key=lambda e: (order[e['kind']], cat.get(e['id'], 999))); json.dump(dict(tile=32, things=T, ways=W), open(lst, 'w'), indent=0)
    with open(f'{OUT}/park.tsv', 'w') as o: o.write('#kind\tid\tfile\tw\th\tcols\tframes\tfps\tfootx\tfooty\ttilesw\ttilesh\tname\tplace\n'); [o.write('\t'.join(str(v) for v in (e['kind'], e['id'], e['file'], e['w'], e['h'], e['cols'], e['frames'], e['fps'], e['footx'], e['footy'], *e['tiles'], e['name'], e['place'] or '-')) + '\n') for e in T]
    print(len(T), 'things', {k: sum(e['kind'] == k for e in T) for k in order})
