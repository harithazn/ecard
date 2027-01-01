# Used by tools/wiki-build.js: turns its PNG pictures into WebP. Sheets of small art stay exact, big map pictures may lose a little.
import json, os, sys
from PIL import Image
out = sys.argv[1]; dims = {}
MINI = {f'map~{m}-{s}' for m in ('farm', 'village', 'beach', 'jungle', 'mountain') for s in range(4)}
for f in sorted(os.listdir(out)):
    if not f.endswith('.png'): continue
    n = f[:-4]; src = os.path.join(out, f); dst = os.path.join(out, n + '.webp'); im = Image.open(src)
    dims[n] = (im.width // 2, im.height // 2) if n in MINI else im.size # the other seasons are only looked at small
    if os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(src): continue
    if n.startswith('sheet'):
        box = im.getbbox(); im.crop((0, 0, im.width, box[3])).save(dst, 'WEBP', lossless=True, quality=90, method=6, exact=False)
    elif n in MINI: im.convert('RGB').resize((im.width // 2, im.height // 2), Image.BOX).save(dst, 'WEBP', quality=50, method=6, use_sharp_yuv=True)
    else: im.convert('RGB').save(dst, 'WEBP', quality=54 if n.startswith(('sc~', 'in~')) else 30, method=6, use_sharp_yuv=True)
json.dump(dims, open(os.path.join(out, 'dims.json'), 'w'))
