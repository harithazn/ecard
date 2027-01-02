# one.py MODULE FUNC[,ARG] ...: ONE thing, large, and at its real size (3 times) beside a person and a fence, on grass and on soil.
# Example: python3 tools/art/hand/look/one.py shrub bush      Writes look.png into the temp folder, or to $OUT
import sys, os, importlib, tempfile; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here + '/..'); from PIL import Image; import fence
OUT = os.environ.get('OUT') or os.path.join(tempfile.gettempdir(), 'look.png'); M = importlib.import_module(sys.argv[1]); L = []
for a in sys.argv[2:]: n, *v = a.split(','); L.append(getattr(M, n)(*map(int, v)).image())
L = [i.crop(i.getbbox()) for i in L]; h = max(i.height for i in L); Z = max(4, min(14, 980 // h)); H = max(h * Z + 40, 420); P = Image.open(here + '/person.png').convert('RGBA'); P = P.crop(P.getbbox()); P = P.resize((P.width * 2, P.height * 2), 0)
W = sum(i.width * Z + 30 for i in L); O = Image.new('RGB', (W + 560, max(H, 570)), (146, 190, 92)); x = 15
for i in L: q = i.resize((i.width * Z, i.height * Z), 0); O.paste(q, (x, O.height - 20 - q.height), q); x += q.width + 30
T = Image.new('RGBA', (186, max(H // 3 + 1, 190)), (146, 190, 92, 255)); T.paste((120, 84, 56, 255), (0, T.height // 2, 186, T.height))
for y in (T.height // 2 - 8, T.height - 8):
    X = 6; f = fence.logs(3, 0).image()
    if y > fence.F: T.alpha_composite(f, (X, y - fence.F))
    X += 48; T.alpha_composite(P, (X, max(0, y - P.height))); X += P.width + 6
    for i in L[:2]: T.alpha_composite(i, (max(0, min(X, 186 - i.width)), max(0, y - i.height))) if i.width <= 186 and i.height <= T.height else None; X += i.width + 8
T = T.resize((T.width * 3, T.height * 3), 0).convert('RGB'); O.paste(T, (W, 0)); O.save(OUT); print(OUT, O.size, 'things', [i.size for i in L], 'person', P.size)
