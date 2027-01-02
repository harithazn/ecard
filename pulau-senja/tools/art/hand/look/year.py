# year.py COMMIT TITLE COLUMNS SCALE CELLW CELLH name:Name ...: a plant before, and then in spring, summer, autumn and winter, all at the same scale. COMMIT: where the old pictures are
# Example: python3 tools/art/hand/look/year.py 3504217 "16 Bushes through the year" 1 3 260 210 p/bush:Bush      Run pack_hand.py first
import io, json, os, subprocess, sys, tempfile; from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__)); V = here + '/../../../../art/two/'; OUT = os.environ.get('OUT') or os.path.join(tempfile.gettempdir(), 'look.png'); com, title, cols, z, cw, ch, *N = sys.argv[1:]; cols, z, cw, ch = map(int, (cols, z, cw, ch)); hexa = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
def F(s):
    try: return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
    except OSError: return ImageFont.load_default()
old = lambda f: subprocess.run(['git', '-C', here, 'show', f'{com}:pulau-senja/art/two/{f}'], capture_output=True, check=True).stdout; A = json.loads(old('map.json')); B = json.load(open(V + 'map.json')); im = {}
def get(d, k, was):
    if k not in d['m']: return None
    m = d['m'][k]; f = d['a'][m[0]] + '.png'; q = (f, was)
    if q not in im: im[q] = Image.open(io.BytesIO(old(f)) if was else V + f).convert('RGBA')
    i = im[q].crop((m[1], m[2], m[1] + m[3], m[2] + m[4])); return i.resize((i.width * z, i.height * z), 0)
rows = -(-len(N) // cols); RW = cw * 5 + 24; O = Image.new('RGB', (cols * RW + 24, rows * (ch + 34) + 122), (36, 44, 52)); D = ImageDraw.Draw(O); D.text((22, 20), title, font=F(34), fill=(250, 232, 190)); BG = ('6e9a48', '84b054', '84b054', 'b88c34', 'd8e2f2')
for c in range(cols): [D.text((24 + c * RW + j * cw + 6, 76), t, font=F(18), fill=(150, 164, 172)) for j, t in enumerate(('before', 'spring', 'summer', 'autumn', 'winter'))]
for i, a in enumerate(N):
    k, t = a.split(':'); x = 20 + (i % cols) * RW; y = 102 + (i // cols) * (ch + 34)
    for j in range(5):
        q = get(A, k, 1) if j == 0 else get(B, f'{k}_{j - 1}', 0) or get(B, k, 0); X = x + j * cw; D.rectangle((X, y, X + cw - 5, y + ch), fill=hexa(BG[j]))
        if q: O.paste(q, (X + (cw - 5 - q.width) // 2, y + ch - 8 - q.height), q)
    D.text((x + 4, y + ch + 4), t.replace('_', ' '), font=F(20), fill=(250, 232, 190))
O.save(OUT); print(OUT, O.size)
