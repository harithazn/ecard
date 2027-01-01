"""render.py sheet OUT [shot ...] | frames DIR k n [shot ...]"""
import sys, os, time, subprocess, traceback
from PIL import Image
from shots import *
from shots import timeline
TL, N = timeline()
def one(r, name, f0, n, fn, k):
    D = n/FPS; s = fn(k/FPS, D); s.time = (f0+k)/FPS+.01; s.fade = min(s.fade, 1.); return r.frame(s, f0+k)
if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        r = Renderer(ss=float(os.environ.get('SS', '.5'))); names = sys.argv[3:]; cols = int(os.environ.get('COLS', '6')); tiles = []
        for name, f0, n, fn in TL:
            if names and name not in names: continue
            t = time.time(); row = []
            for c in range(cols):
                k = int(round((n-1)*c/(cols-1)))
                try: row.append(one(r, name, f0, n, fn, k))
                except Exception: traceback.print_exc(); row.append(np.zeros((r.h, r.w, 3), 'u1')); 
            tiles.append(np.concatenate(row, 1)); print(name, round((time.time()-t)/cols, 2), 's/frame', flush=True)
        Image.fromarray(np.concatenate(tiles, 0)).save(sys.argv[2], quality=90)
    else:
        d, k, m = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); names = sys.argv[5:]; os.makedirs(d, exist_ok=True); r = Renderer()
        st = int(os.environ.get('STEP', '1')); jobs = [(name, f0, n, fn, i) for name, f0, n, fn in TL if not names or name in names for i in range(0, n, st)]
        for j, (name, f0, n, fn, i) in enumerate(jobs):
            if j % m != k: continue
            p = f'{d}/{f0+i:05d}.jpg'
            if os.path.exists(p): continue
            im = Image.fromarray(one(r, name, f0, n, fn, i)); im = im.resize((1080, 1920), Image.LANCZOS) if r.w > 1080 else im; im.save(p+'.tmp', 'JPEG', quality=96, subsampling=0); os.replace(p+'.tmp', p)
