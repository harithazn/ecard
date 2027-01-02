# family.py MODULE COLUMNS SCALE BACKGROUND [name ...]: many drawings of one file side by side, to see whether they are a family and no two are the same.
# Example: python3 tools/art/hand/look/family.py shrub 5 5 92be5c      Background: 92be5c grass, dfe7f4 snow, b08830 autumn, 2c6098 sea
import sys, os, importlib, tempfile; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here + '/..'); from PIL import Image
OUT = os.environ.get('OUT') or os.path.join(tempfile.gettempdir(), 'look.png'); M = importlib.import_module(sys.argv[1]); cols, z = int(sys.argv[2]), int(sys.argv[3]); bg = tuple(int(sys.argv[4][i:i + 2], 16) for i in (0, 2, 4)); N = sys.argv[5:] or [f.__name__ for f in M.ALL]
L = [getattr(M, n)().image() for n in N]; R = [L[i:i + cols] for i in range(0, len(L), cols)]; W = max(sum(i.width * z + 14 for i in r) for r in R) + 14; H = sum(max(i.height for i in r) * z + 14 for r in R) + 10; O = Image.new('RGB', (W, H), bg); y = 8
for r in R:
    h = max(i.height for i in r) * z; x = 10
    for i in r: j = i.resize((i.width * z, i.height * z), 0); O.paste(j, (x, y + h - j.height), j); x += j.width + 14
    y += h + 14
O.save(OUT); print(OUT, O.size)
