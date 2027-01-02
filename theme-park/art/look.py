# look at drawings alone, large: python3 look.py rides/europe.py carousel viking [-z 3] [-f 1]   -> scratch/look.png
import sys, importlib.util, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/rides'); sys.path.insert(0, H + '/park')
from PIL import Image
a = sys.argv[1:]; z = 3; fr = 1; out = os.environ.get('OUT', '/tmp/look.png')
if '-z' in a: i = a.index('-z'); z = int(a[i + 1]); del a[i:i + 2]
if '-f' in a: i = a.index('-f'); fr = int(a[i + 1]); del a[i:i + 2]
sp = importlib.util.spec_from_file_location('m', a[0]); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
ims = [getattr(M, n)(k / fr * (1 if fr > 1 else 0)).image() for n in a[1:] for k in range(fr)]
W = sum(i.width + 8 for i in ims); Hh = max(i.height for i in ims) + 8; S = Image.new('RGB', (W, Hh), (150, 198, 104)); x = 4
for i in ims: S.paste(i, (x, Hh - 4 - i.height), i); x += i.width + 8
S.resize((S.width * z, S.height * z), 0).save(out); print(S.size)
