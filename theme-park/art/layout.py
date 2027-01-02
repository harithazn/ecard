# A test park with everything in it: streets from left to right, a region a street, the gate and the bus road at the bottom.
# Writes assets/demo.tsv, which the raylib and the Godot program read
import json, os, numpy as np; import catalog
H = os.path.dirname(os.path.abspath(__file__)) + '/../assets'; D = json.load(open(H + '/park.json')); E = {(e['kind'], e['id']): e for e in D['things']}; code = {w['id']: w['code'] for w in D['ways']}; rng = np.random.default_rng(4)
T = 32; WT = 124; W = WT * T; AV = [2, 60, 119]  # avenues, 3 tiles wide
rides = [e for e in D['things'] if e['kind'] == 'ride']; shops = [e for e in D['things'] if e['kind'] in ('shop', 'game', 'house') and e['id'] != 'gate']; small = ['lamp0', 'lamp1', 'lamp2', 'lamp3', 'lamp4', 'lamp5']; trees = [e for e in D['things'] if e['kind'] == 'tree']; deco = [E['deco', k] for k in ('bed1', 'bed2', 'bed3', 'bed4', 'fountain', 'musicfountain', 'statue', 'lilypond', 'clock', 'topiary', 'snowglobe', 'totem_clown', 'signpost', 'umbrella_table', 'benchcroc', 'bench') if ('deco', k) in E]
put, streets = [], []; y = 40; q = rides[:]; si = ti = di = 0; row = 0; kinds = ['cobble', 'brick', 'slabs', 'mosaic', 'crazy', 'wave', 'deck', 'petal', 'glow', 'candy', 'rubber', 'lava', 'cobble', 'brick']
def P(e, x, y):
    if e['kind'] in ('tree', 'deco') and any(a * T - 34 < x < (a + 3) * T + 34 for a in AV): return  # the avenues stay free
    put.append((e['kind'], e['id'], int(x), int(y)))
while q:
    line = []; lo = [(AV[0] + 3) * T + 12, (AV[1] + 3) * T + 12]; hi = [AV[1] * T - 12, AV[2] * T - 12]
    for a, b in zip(lo, hi):
        x = a; n = 0; seg = []
        while q and x + q[0]['w'] < b - (0 if n else 0): e = q.pop(0); seg.append(e); x += e['w'] + 30; n += 1; \
            (x := x + (s := shops[si % len(shops)])['w'] + 22, seg.append(s), (si := si + 1)) if n % 3 == 1 and x + shops[si % len(shops)]['w'] < b else None
        line.append((a, b, seg))
    hmax = max([e['h'] for _, _, s in line for e in s] + [60]); base = y + hmax + 10; base = (base // T + 1) * T
    for a, b, seg in line:
        free = b - a - sum(e['w'] for e in seg); g = free / (len(seg) + 1); x = a + g
        for i, e in enumerate(seg):
            P(e, x + e['footx'], base - 7); xx = x - g / 2
            if g > 26: k = rng.integers(3); d = trees[ti % len(trees)] if k else deco[di % len(deco)]; ti += k > 0; di += k == 0; P(d, xx, base - (34 if k else 14)) if d['w'] < g + 60 else None
            if e['h'] < hmax - 90:  # something green behind what is low
                for j in range(int(e['w'] // 78)): t = trees[int(rng.integers(len(trees)))]; P(t, x + 40 + j * 78 + rng.integers(-10, 10), base - e['h'] * .62 - 34 - rng.integers(0, 24))
            x += e['w'] + g
        for xl in range(int(a) + 50, int(b) - 30, 236): P(E['deco', small[row % 6]], xl, base + 3 * T + 8); P(E['deco', ['bench', 'bin', 'benchcroc'][(xl // 236) % 3]], xl + 70, base + 3 * T + 10)
    streets.append((base // T, kinds[row])); y = base + 3 * T + 4; row += 1
gy = (y + 230) // T + 1; HT = gy + 11; G = [['.'] * WT for _ in range(HT)]
for a in AV:
    for j in range(streets[0][0], gy + 3): [G[j].__setitem__(a + d, code['slabs']) for d in range(3)]
for r, k in streets:
    for j in range(3): [G[r + j].__setitem__(i, code[k]) for i in range(AV[0] + (3 if k != 'slabs' else 0), AV[2] + (0 if k != 'slabs' else 3)) if i not in range(AV[1], AV[1] + 3)]
for j in range(3): [G[gy + j].__setitem__(i, code['slabs']) for i in range(AV[0], AV[2] + 3)]
for j in range(4): [G[gy + 6 + j].__setitem__(i, code['asphalt']) for i in range(WT)]
[G[j].__setitem__(AV[1] + d, code['slabs']) for j in range(gy + 3, gy + 6) for d in range(3)]
cx = (AV[1] + 1.5) * T; P(E['house', 'gate'], cx, gy * T + 6 * T - 40); [P(E['deco', 'busstop'], cx + d, (gy + 6) * T - 8) for d in (-320, 320)]; [P(E['deco', ['bed1', 'bed2', 'bed3', 'bed4'][k % 4]], 200 + k * 170, (gy + 5) * T - 4) for k in range(22) if abs(200 + k * 170 - cx) > 420]; [P(trees[k % 12], 120 + k * 118, gy * T - 30 - (k * 37 % 90)) for k in range(32)]; [P(E['deco', 'fence'], 40 + k * 62, (gy + 5) * T + 26) for k in range(64) if abs(40 + k * 62 - cx) > 190]
with open(H + '/demo.tsv', 'w') as o:
    o.write(f'map\t{WT}\t{HT}\n'); [o.write('row\t' + ''.join(r) + '\n') for r in G]; [o.write(f'street\t{r * T + 48}\t{(AV[0] + 1) * T + 16}\t{(AV[2] + 1) * T + 16}\n') for r, _ in streets + [(gy, '')]]; [o.write(f'avenue\t{(a + 1) * T + 16}\t{streets[0][0] * T + 48}\t{gy * T + 48}\n') for a in AV]; o.write(f'gate\t{int(cx)}\t{(gy + 5) * T + 20}\n'); o.write(f'road\t{(gy + 8) * T - 6}\t{(gy + 9) * T + 24}\n'); [o.write('put\t%s\t%s\t%d\t%d\n' % p) for p in put]
print('park of', WT, 'x', HT, 'tiles,', len(put), 'things,', len(streets), 'streets')
J = dict(rows=[''.join(r) for r in G], streets=[[r * T + 48, (AV[0] + 1) * T + 16, (AV[2] + 1) * T + 16] for r, _ in streets + [(gy, '')]], aves=[[(a + 1) * T + 16, streets[0][0] * T + 48, gy * T + 48] for a in AV], gate=[int(cx), (gy + 5) * T + 20], road=[(gy + 8) * T - 6, (gy + 9) * T + 24], put=[[f'{k}/{i}', x, y] for k, i, x, y in put]); json.dump(J, open(H + '/demo.json', 'w'), separators=(',', ':'))  # the same for the web page
