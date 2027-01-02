# pairs.py COMMIT TITLE COLUMNS SCALE CELLW CELLH BACKGROUND key:Name[:background] ...: before and after, ALWAYS at the same scale. COMMIT: where the old pictures are
# Example: python3 tools/art/hand/look/pairs.py 6acf3b9 "15 Stones" 4 3 480 240 84b054 p/boulder1:Boulder p/searock0:Sea_rock:2c6098      Run pack_hand.py first
import io, json, os, subprocess, sys, tempfile; from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__)); V = here + '/../../../../art/two/'; OUT = os.environ.get('OUT') or os.path.join(tempfile.gettempdir(), 'look.png'); com, title, cols, z, cw, ch, bg, *N = sys.argv[1:]; cols, z, cw, ch = map(int, (cols, z, cw, ch)); hexa = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
def F(s):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'arialbd.ttf', 'Arial Bold.ttf'):
        try: return ImageFont.truetype(p, s)
        except OSError: pass
    return ImageFont.load_default()
old = lambda f: subprocess.run(['git', '-C', here, 'show', f'{com}:pulau-senja/art/two/{f}'], capture_output=True, check=True).stdout; A = json.loads(old('map.json')); B = json.load(open(V + 'map.json')); im = {}
def get(d, k, was):
    if k not in d['m']: return None
    m = d['m'][k]; f = d['a'][m[0]] + '.png'; q = (f, was)
    if q not in im: im[q] = Image.open(io.BytesIO(old(f)) if was else V + f).convert('RGBA')
    i = im[q].crop((m[1], m[2], m[1] + m[3], m[2] + m[4])); return i.resize((i.width * z, i.height * z), 0)
rows = -(-len(N) // cols); O = Image.new('RGB', (cols * cw + 30, rows * ch + 96), (36, 44, 52)); D = ImageDraw.Draw(O); D.text((26, 24), title, font=F(34), fill=(250, 232, 190))
for i, a in enumerate(N):
    k, t, *g = a.split(':'); x = 20 + (i % cols) * cw; y = 88 + (i // cols) * ch; W = cw - 16; D.rectangle((x, y, x + W, y + ch - 50), fill=hexa(g[0] if g else bg)); p, q = get(A, k, 1), get(B, k, 0); pw = p.width if p else 0; gap = (W - pw - q.width) // 3; f = y + ch - 60
    if p: O.paste(p, (x + gap, f - p.height), p); D.text((x + 4, y + ch - 44), 'before', font=F(18), fill=(150, 164, 172))
    O.paste(q, (x + gap * 2 + pw, f - q.height), q); t = t.replace('_', ' '); D.text((x + W - D.textlength(t, font=F(22)) - 6, y + ch - 45), t, font=F(22), fill=(250, 232, 190))
O.save(OUT); print(OUT, O.size)
