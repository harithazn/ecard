"""FILM=name scan.py FRAMES STEP [OUT.jpg]: flags empty starts, stalls and jumps, and makes a strip sheet"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film, shots, numpy as np; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
TL, N = shots.timeline(); D, st = sys.argv[1], int(sys.argv[2]); miss = 0; rows = []
def g(i): im = Image.open(f'{D}/{i:05d}.jpg'); im.draft('RGB', (270, 480)); return np.asarray(im.convert('L').resize((90, 160)), 'f4')
for n, f, k, _ in TL:
    idx = list(range(f, f+k, st))
    with ThreadPoolExecutor(3) as p: A = np.stack(list(p.map(g, idx)))
    d = np.abs(np.diff(A, axis=0)).mean((1, 2)); note = []
    if A.mean((1, 2)).min() < 12: note.append('dark')
    for i in range(1, len(d)-1):
        if d[i] > (9 if st == 1 else 99) and d[i] > 2.4*max(d[i-1], d[i+1]): note.append(f'jump@{(i+1)*st} {d[i]:.0f}')
    run = 0
    for i, x in enumerate(d):
        run = run+st if x < .35*min(st, 3) else 0
        if run >= 18: note.append(f'still@{i*st}'); break
    print(f'{film.FILM:11s}{n:9s}{k/30:5.1f}s', ' '.join('%d' % round(x) for x in d) if st > 1 else '', note or '')
    if len(sys.argv) > 3: rows.append(np.concatenate([np.asarray(Image.open(f'{D}/{idx[j]:05d}.jpg').convert('RGB').resize((108, 192))) for j in np.linspace(0, len(idx)-1, 9).astype(int)], 1))
if rows: Image.fromarray(np.concatenate(rows, 0)).save(sys.argv[3], quality=88)
