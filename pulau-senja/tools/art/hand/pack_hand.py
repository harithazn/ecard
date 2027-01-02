# Puts everything drawn by hand into the game: python pack_hand.py. Writes art/two/hand.png and its places in map.json, and hangs the new sign on the clinic.
# Runs after ../pack.py. A picture drawn here takes the place of the older one with the same name.
import json, os, numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); OUT = here + '/../../../art/two/'
import pumpkin, cabbage, strawberry, potato, melon, wheat, sheep, goat, cow, donkey, meteor, sign, table
P = {}
def put(k, im, ax=None, ay=None, whole=0):
    a = np.array(im)
    if not whole: ys, xs = np.nonzero(a[..., 3]); x0, y0 = int(xs.min()) & ~1, int(ys.min()) & ~1; x1, y1 = int(xs.max()) + 1, int(ys.max()) + 1; a = a[y0:y1, x0:x1]; ax = (ax if ax is not None else (x0 + x1) / 2) - x0; ay = (ay if ay is not None else y1) - y0
    P[k] = a, round(ax, 1), round(ay, 1)
for name, m, ax in (('pump', pumpkin, 27), ('cabb', cabbage, 31), ('straw', strawberry, 25), ('potato', potato, 25.5), ('wheat', wheat, 28)):
    for v in (0, 1): put(f'c/{name}{v}', m.draw(v).image(), ax + (v if name == 'pump' else 0))
for v in (0, 1): put(f'd/melon{v}', melon.draw(v).image(), 32)
for name, m, ax, ay in (('sheep', sheep, 58.7, 68.5), ('goat', goat, 49.6, 68.2), ('donkey', donkey, 58.3, 74.5), ('cow', cow, 57, 72)):
    for k in range(6): put(f'a/{name}/{k}', m.draw(k).image(), ax, ay, 1)
put('p/meteor', meteor.draw().image(), 38, 48)
for k, f in table.ALL.items(): put('i/' + k, f(), 13, 26, 1)
# one sheet, rows by height
W = 1000; x = y = row = 0; at = {}
for k in sorted(P, key=lambda k: -P[k][0].shape[0]):
    h, w = P[k][0].shape[:2]
    if x + w > W: x = 0; y += row + 1; row = 0
    at[k] = x, y; row = max(row, h); x += w + 1
S = np.zeros((y + row, W, 4), np.uint8)
for k, (x, y) in at.items(): a = P[k][0]; S[y:y + a.shape[0], x:x + a.shape[1]] = a
S[S[..., 3] == 0] = 0; Image.fromarray(S, 'RGBA').save(OUT + 'hand.png', optimize=True)
d = json.load(open(OUT + 'map.json'))
if 'hand' not in d['a']: d['a'].append('hand')
n = d['a'].index('hand')
for k, (x, y) in at.items(): a, ax, ay = P[k]; d['m'][k] = [n, x, y, a.shape[1], a.shape[0], ax, ay]
json.dump(d, open(OUT + 'map.json', 'w'), separators=(',', ':'))
# the clinic's sign, also where a pole of the scaffold or a fallen plank hangs in front of it: only dots that showed the old sign change
old = here + '/clinic-old-sign.png'; SH = {q: Image.open(OUT + q + '.png').convert('RGBA') for q in ('builds', 'broken')}; X0, Y0 = 105, 125; BW, BH = 47, 49
def spot(k): m = d['m'][k]; return d['a'][m[0]], m[1], m[2]
q, bx, by = spot('b/clinic')
if not os.path.exists(old): SH[q].crop((bx + X0, by + Y0, bx + X0 + BW, by + Y0 + BH)).save(old)
O = np.array(Image.open(old).convert('RGBA')).astype(int); a = sign.draw().image(); a = np.array(a.crop(a.getbbox())); N = O.copy(); oy, ox = (BH - a.shape[0]) // 2 + 1, (BW - a.shape[1]) // 2
N[oy:oy + a.shape[0], ox:ox + a.shape[1]] = np.where(a[..., 3:] > 0, a, N[oy:oy + a.shape[0], ox:ox + a.shape[1]])
for k, dy in (('b/clinic', 0), ('b/clinic!1', 0), ('b/clinic!0', -10)):
    q, bx, by = spot(k); R = np.array(SH[q]); s = np.s_[by + Y0 + dy:by + Y0 + dy + BH, bx + X0:bx + X0 + BW]; c = R[s].astype(int); f = np.clip(c[..., :3].sum(-1) / np.maximum(1, O[..., :3].sum(-1)), .3, 1.15); same = (np.abs(c[..., :3] - O[..., :3] * f[..., None]).max(-1) < (999 if k == 'b/clinic' else 34)); f = np.where((np.abs(f - 1) < .12) | (k == 'b/clinic'), 1, f)[..., None]; M = np.concatenate([np.clip(N[..., :3] * f, 0, 255), N[..., 3:]], -1).astype(int); print(k, 'dots of the old sign found:', int(same.sum()), 'of', same.size); c[same] = M[same]; R[s] = c; SH[q] = Image.fromarray(R.astype(np.uint8), 'RGBA')
for q, i in SH.items(): i.save(OUT + q + '.png', optimize=True)
print(len(P), 'pictures', S.shape, os.path.getsize(OUT + 'hand.png'))
