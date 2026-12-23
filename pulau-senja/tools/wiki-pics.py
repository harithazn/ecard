# Used by tools/wiki-build.js: turns its PNG pictures into WebP. Sheets of small art stay exact, big map pictures may lose a little.
import json, os, sys
from PIL import Image
out = sys.argv[1]; dims = {}
MINI = {'map~farm-0', 'map~farm-2', 'map~farm-3', 'map~village-0', 'map~village-2', 'map~village-3', 'map~city-0', 'map~city-10', 'map~city-22', 'map~city-38', 'map~city-56', 'map~city-76'}
for f in sorted(os.listdir(out)):
    if not f.endswith('.png'): continue
    n = f[:-4]; src = os.path.join(out, f); dst = os.path.join(out, n + '.webp'); im = Image.open(src)
    dims[n] = im.size
    if os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(src): continue
    if n.startswith('sheet'):
        box = im.getbbox(); im.crop((0, 0, im.width, box[3])).save(dst, 'WEBP', lossless=True, quality=90, method=6, exact=False)
    else: im.convert('RGB').save(dst, 'WEBP', quality=60 if n.startswith(('sc~', 'in~')) else 40 if n in MINI else 50, method=6, use_sharp_yuv=True)
json.dump(dims, open(os.path.join(out, 'dims.json'), 'w'))
