# The faces in the talk window, made to fit the new people: other hats, other hair, other clothes, and three new persons.
# Reads art/npc/FROM/FROM_portrait.png (first drawings, never changed) and writes art/npc/ID/ID_new.png + ID.json. Then: node build.js
# uv run -q --offline --with pillow --with numpy python tools/art/faces.py [names]
import sys, os, json, numpy as np
from PIL import Image, ImageDraw
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../art/npc/')
hx = lambda s: np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], float)
lum = lambda c: c[..., 0] * .3 + c[..., 1] * .59 + c[..., 2] * .11
load = lambda i: np.array(Image.open(D + f'{i}/{i}_portrait.png').convert('RGBA'))
def cells(a): return [(r, c) for r in range(a.shape[0] // 80) for c in range(3)]
def poly(*pts):
    im = Image.new('L', (80, 80)); ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=255, outline=255); return np.array(im) > 0
ALL = np.ones((80, 80), bool)
def of(a, cols): # where a picture has one of these colours
    m = np.zeros(a.shape[:2], bool)
    for c in cols.split(): m |= (a[..., :3] == hx(c)).all(-1) & (a[..., 3] > 0)
    return m
def ramp(a, m, cols, to): # dark to light: the colours that are there, and the ones that take their place
    src = [hx(c) for c in cols.split()]; dst = [hx(c) for c in to.split()]; L = np.array([lum(c) for c in src]); lo, hi = L.min(), max(L.max(), L.min() + 1)
    for c, l in zip(src, L):
        t = (l - lo) / (hi - lo) * (len(dst) - 1); k = min(len(dst) - 2, int(t)) if len(dst) > 1 else 0; f = t - k
        f = 0 if f < .34 else 1 if f > .66 else .5 # few colours, like the rest of the drawing
        v = dst[k] * (1 - f) + dst[min(k + 1, len(dst) - 1)] * f; a[m & (a[..., :3] == c).all(-1) & (a[..., 3] > 0), :3] = v.round()
def dots(a, rows, x, y, pal):
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in pal: a[y + j, x + i] = [*hx(pal[ch]), 255]
def wool(a, m, to): # a knitted scarf: light on top, dark below, with slanting stitches
    R = [hx(c) for c in to.split()]
    for x in range(80):
        ys = np.where(m[:, x])[0]
        if not len(ys): continue
        n = ys.max() - ys.min() + 1
        for y in ys: k = (y - ys.min()) / n; t = 0 if y in (ys.min(), ys.max()) else 3 if k < .36 else 2 if k < .74 else 1; t = max(1, t - 1) if t and (x + (y - ys.min()) * 2) % 6 == 0 else t; a[y, x] = [*R[t], 255]
def pal(a, m, pairs): # one colour for one colour
    b = a.copy()
    for p in pairs.split(): f, t = p.split('>'); b[m & of(a, f), :3] = hx(t)
    a[:] = b
def outline(a, col='200c14'): # a dark line where the new edge has none
    f = a[..., 3] > 0; n = f.copy(); n[1:] |= f[:-1]; n[:-1] |= f[1:]; n[:, 1:] |= f[:, :-1]; n[:, :-1] |= f[:, 1:]; e = n & ~f; a[e] = [*hx(col), 255]
def save(i, fn, src=None, rows=None, flip=0):
    a = load(src or i).copy()
    for r, c in cells(a):
        q = a[r * 80:r * 80 + 80, c * 80:c * 80 + 80]; n = fn(q.copy(), r, c); q[:] = n[:, ::-1] if flip else n
    os.makedirs(D + i, exist_ok=True); Image.fromarray(a).quantize(200, method=2 if 0 else Image.Quantize.FASTOCTREE).convert('RGBA') if 0 else None
    Image.fromarray(a).save(D + f'{i}/{i}_new.png', optimize=True)
    p = D + f'{i}/{i}.json'; j = json.load(open(p)) if os.path.exists(p) else {'portrait': dict(json.load(open(D + f'{src}/{src}.json'))['portrait'])}
    j['portrait']['file'] = f'{i}_new.png'
    if rows: j['portrait']['rows'] = rows
    json.dump(j, open(p, 'w'), indent=1); print(i)

# ---- Otto: the man in the tent. Grey beard, a blue scarf
def otto(a, r, c):
    hat = of(a, '5e5148 76664e 674d51 635d47 362233 472c38 503738 ad6a47 af7a4f 2f1926 d1ab6c 201319 5f4248 504042') & poly((0, 0), (72, 0), (72, 26), (52, 13), (40, 17), (24, 30), (10, 38), (0, 42))
    hair = ~hat & of(a, '674d51 503738 5f4248 504042 472c38 362233') & poly((0, 30), (24, 24), (44, 12), (70, 20), (78, 60), (50, 61), (34, 50), (22, 50), (0, 62))
    skin = ~hat & of(a, '9a7a5a ad6a47 994535 d1ab6c af7a4f 846a4e 582a2e') & poly((20, 28), (40, 14), (66, 20), (66, 46), (52, 64), (62, 80), (44, 80), (22, 54))
    coat = ~hat & ~hair & poly((0, 56), (24, 50), (80, 56), (80, 80), (0, 80))
    ramp(a, skin, '582a2e 994535 846a4e ad6a47 9a7a5a af7a4f d1ab6c', '6a3030 b06a50 c89474 e0ac88 f0c8a4')
    ramp(a, hair, '362233 472c38 503738 504042 5f4248 674d51', '4a4656 6e6a78 938e98 b4aeb2 d0cac8')
    ramp(a, hat, '362233 472c38 503738 504042 5f4248 674d51 635d47 5e5148 76664e ad6a47 af7a4f d1ab6c', '3a3e3a 4c5648 62725e 7c8c70 a0ac84')
    ramp(a, coat, '362233 472c38 503738 504042 5f4248 674d51 635d47 5e5148 76664e 846a4e 9a7a5a ad6a47 af7a4f d1ab6c', '3c3236 544844 6e6054 8a7a66 a89678')
    wool(a, poly((23, 50), (30, 55), (42, 61), (57, 63), (62, 66), (58, 73), (44, 72), (31, 66), (22, 59)) & ~hair, '33485c 4e6e88 7a9ab0 a8c4d2')
    return a

# ---- Nell: the baker of the old house. Cream hair, a clay-red dress, a white apron
def nell(a, r, c):
    dress = poly((0, 58), (34, 56), (46, 80), (80, 80), (0, 80)) | poly((46, 62), (80, 62), (80, 80), (46, 80))
    ramp(a, ALL, 'c98d5e', 'f0c49c'); ramp(a, ALL & ~dress, 'c46c4b b0573d 884334 b2868d', 'a85844 d08a68 e0a080'); ramp(a, ~dress, 'd3a896', 'f8dcc0')
    ramp(a, dress, '1f2119 502930 677964 79846d a5828b d3a896 fbbe82', '4a2228 7a3a3a a85850 c87a6a d88e7a e8a48c')
    wool(a, (poly((15, 64), (20, 62), (27, 80), (20, 80)) | poly((57, 64), (62, 66), (60, 80), (53, 80))) & ~of(a, '1b0611 2e0e19') & (a[..., 3] > 0), 'c8a898 e4d0c0 fbf2e6 fffaf2')
    return a

# ---- Mayor Barnaby: grey hair, the big moustache, a blue suit and a red tie
def barnaby(a, r, c):
    face = poly((12, 24), (20, 8), (42, 8), (64, 22), (62, 46), (58, 57), (46, 80), (30, 60), (16, 46)); low = poly((0, 62), (18, 62), (36, 52), (47, 80), (58, 52), (80, 62), (80, 80), (0, 80))
    pal(a, face & ~low, '8a5434>f0b48e 773d34>cc7e60 7b2c25>b4604e bb3534>e0946e 523845>a86050 da8a63>f8ccaa f9c88c>ffe2c0 fcd7a0>ffe2c0 510e17>7a3436 57272c>7a3436')
    pal(a, face & low, '8a5434>f0b48e 773d34>cc7e60 7b2c25>b4604e bb3534>cc7e60')
    ramp(a, ~low, '250f28 321425 342329 483d3e 4b2631 57272c 6d4c38', '2c2a3a 3c3a4c 504e62 6a687c 8a889a')
    pal(a, ~low & ~face, 'bb3534>504e62 7b2c25>504e62 fcd7a0>a8a6b4 fde8af>c0bec8 f9c88c>8a889a 773d34>3c3a4c da8a63>8a889a 510e17>2c2a3a')
    col = poly((24, 58), (36, 54), (46, 78), (34, 72), (26, 76)) | poly((47, 78), (58, 54), (67, 60), (68, 74), (56, 72)); inner = poly((34, 60), (46, 80), (58, 56)); body = low & ~col & ~of(a, '220a14 13030b') & ~(inner & of(a, '8a5434 f0b48e cc7e60 b4604e'))
    ramp(a, col & ~of(a, 'f0b48e'), '510e17 7b2c25 cc7e60 b4604e e0946e 773d34 da8a63 bb3534 f9c88c fcd7a0 fde8af', 'a8b0cc d4d8e8 ffffff ffffff')
    ramp(a, body & ~col, '250f28 321425 342329 483d3e 4b2631 57272c 523845 510e17 7b2c25 bb3534 f9c88c fcd7a0 fde8af 6d4c38 773d34 da8a63 cc7e60 b4604e e0946e 8a5434', '28305e 313c76 3d4a8e 4a58a2 5c6cb8')
    v = poly((36, 66), (56, 65), (47, 79), (45, 79)) & ~of(a, '220a14 13030b'); a[v, :3] = hx('eef0f8')
    dots(a, ['.kkkkkk.', 'krrRRrrk', 'krRRrrdk', '.krrrdk.', '.krRrdk.', 'krRRrrdk', 'krRrrrdk', 'krRrrrdk', 'krrrrddk', 'krrrrddk', 'krrrrddk'], 43, 68, {'k': '5a1426', 'r': 'd8363c', 'R': 'f4685c', 'd': 'a8242e'})
    return a

# ---- Captain Bala: his own face and beard, gone grey, under a white captain's cap, in a dark blue coat
def bala(a, r, c):
    u = load('ujang')[:80, :80].copy(); cap = of(u, '4d466c 614f7a 3d2d4b f6b255 2b1d3e 50405e 675e74 2e101b 200814 30182a 323946 915244 5a323a 3c2738 1f171f') & poly((0, 0), (66, 0), (66, 33), (58, 35), (50, 30), (42, 24), (30, 21), (18, 22), (8, 28), (3, 25))
    low = poly((0, 60), (20, 62), (36, 64), (50, 60), (56, 56), (80, 62), (80, 80), (0, 80)) & ~of(u, 'b5784e a76151 9e4935 884334')
    keep = poly((16, 35), (18, 24), (30, 19), (44, 23), (49, 30), (50, 52), (42, 62), (36, 66), (16, 64))
    ramp(u, low & ~of(u, 'f6b255 915244'), '2b1d3e 30182a 3d2d4b 50405e 4d466c 614f7a 675e74 9d7873', '1c2c4c 27466e 27466e 34588a 4a72a4')
    pal(u, ~cap & ~low, 'b5784e>8a5434 a76151>773d34 9e4935>773d34 884334>57213a 451a1f>320d14 9d7873>956964')
    ramp(u, ~cap & ~low & (poly((44, 20), (52, 34), (56, 60), (70, 60), (70, 20)) | poly((4, 22), (40, 18), (30, 30), (18, 46), (4, 46))), '2e101b 451a1f 3c2738 5a323a', '3c3846 5a5666 7c7888')
    ramp(u, cap & ~of(u, 'f6b255'), '200814 2e101b 2b1d3e 30182a 1f171f 3d2d4b 50405e 4d466c 614f7a 675e74', '2a2a42 b0aebe d8d4da f4f0e6 ffffff')
    beard = of(a, '382b3a 49313c 381f2a 5c3e49 2b2d53 6d5a6a 28152b') & (poly((16, 42), (50, 36), (52, 66), (16, 68)) | poly((14, 20), (50, 20), (52, 40), (44, 40), (40, 26), (14, 34)))
    ramp(a, beard, '28152b 381f2a 382b3a 49313c 5c3e49 6d5a6a', '4c4858 6c6878 8c8898 aaa6b2 c4c0c8')
    face = keep & (a[..., 3] > 0) & ~of(a, 'bc8f77 b48673 e7ba96 f7d5b0 bf9e91 2a6a9a 2e5a8c 2b2d53 887e8a') & ~cap
    u[face] = a[face]
    for y, x in ((66, 34), (72, 36)): dots(u, ['yY', 'dy'], x, y, {'y': 'f6b255', 'Y': 'ffe08a', 'd': 'a86a30'})
    return u

# ---- Elder Henry: no hat, white hair combed back, a blue-green cardigan and an amber bow tie
def harun(a, r, c):
    u = np.zeros_like(a); u[9:] = load('raju')[:71, :80]; hat = of(a, '1c151d 110d10 3c2028 23050c 722f27 562630 391218 6c4436') & poly((18, 0), (72, 0), (72, 38), (50, 29), (40, 24), (18, 24))
    brow = poly((19, 22), (38, 21), (40, 36), (17, 36)) & (u[..., 3] > 0); u[brow] = [*hx('8a5434'), 255]; hairy = '250f28 321425 342329 483d3e 4b2631 57272c 6d4c38 7b2c25 bb3534 fcd7a0 fde8af f9c88c'
    ramp(u, ~of(u, '8a5434 da8a63'), hairy, 'b09cac d0bcc4 ecd8d6 f8ece4 ffffff'); brow = poly((27, 17), (41, 15), (46, 33), (20, 33)); pal(u, brow, '8a5434>b97a50 773d34>b97a50 523845>b97a50 da8a63>d89a6c 510e17>9c462f'); pal(u, ~brow, '8a5434>d0bcc4 773d34>b09cac 523845>b09cac da8a63>ecd8d6 510e17>7c6c78')
    ramp(a, ~hat & ~poly((0, 72), (12, 72), (40, 70), (54, 58), (80, 62), (80, 80), (0, 80)), '675057 866980 9c6f75 a18393 c59e9d cfb4b9 e1bfb5 ecd0c2 eddbda', '7c6c78 a8929c c8b2b6 e6d4d0 fbf0e8')
    a[hat] = 0; a[:24][~poly((0, 20), (26, 20), (26, 24), (0, 24))[:24]] = 0; top = (u[..., 3] > 0) & poly((8, 0), (66, 0), (66, 31), (56, 32), (47, 29), (40, 28), (26, 27), (12, 26)) & ~((a[..., 3] > 0) & poly((8, 24), (26, 21), (26, 34), (8, 36))); a[top] = u[top]
    body = poly((0, 72), (12, 70), (36, 71), (42, 80), (0, 80)) | poly((42, 80), (43, 70), (54, 59), (80, 62), (80, 80)); collar = poly((43, 70), (55, 58), (60, 63), (50, 72), (46, 80), (42, 80)) | poly((28, 71), (34, 70), (39, 80), (30, 80))
    cl = 'a18393 ac96af cfb4b9 e0d7e8 ecd0c2 eddbda fff3de'; sk = of(a, 'b97a50 9c462f ac5740 562630 935445 884334')
    ramp(a, body & ~collar & ~sk, cl, '28525c 3f7a86 4f909c 74b4bc'); ramp(a, collar & ~sk, cl, 'c8b8b0 f0e6d6 fffaf0')
    dots(a, ['kk....kk', 'kakkkkak', 'kaaAbaak', 'kaaAbaak', 'kakkkkak', 'kk....kk'], 36, 72, {'k': '6a3a1a', 'a': 'e8a83a', 'A': 'ffd878', 'b': 'c07a24'})
    return a

# ---- small changes of colour, so that the face and the little figure wear the same things
def teo(a, r, c): # the purple turban of the stall, with its stone
    t = poly((10, 0), (72, 0), (72, 47), (58, 42), (50, 28), (36, 20), (20, 20), (14, 28), (8, 24))
    ramp(a, t & ~of(a, 'e0ac80'), '835351 c27867 cc9580 e1a277 e9b595 ebbe8b f5be98 f4dbb5 fce6c8 eabea6', '5a2a7e 7a3ca2 8f50ba a868d2 c890ea')
    dots(a, ['.kkkk.', 'ktTttk', 'kTWttk', 'kttttk', 'ktttdk', '.kkkk.'], 27, 12, {'k': '8a5a1a', 't': '6ae0c8', 'T': 'b0fff0', 'W': 'ffffff', 'd': '2a9a8a'}); return a
def suri(a, r, c): # the sky-blue pinafore
    ramp(a, ALL, '6c77a9 8f8ed6 a3a0df ccc0db', '3488ac 58b4d8 84d0ea d4f2fa'); return a
def jaya(a, r, c): # a cream shirt under orange overalls
    low = poly((0, 66), (22, 62), (34, 64), (44, 78), (54, 62), (80, 68), (80, 80), (0, 80)); m = low & ~of(a, 'a56a44 884334 1e060c')
    ramp(a, m, '431f1f 562823 612d27 6e3027 803c2c 874a3e 9c4a2e b35931 f0a036 f9bf4e', 'a89880 d8c8ac f4ead4 fffaf0')
    for q in (poly((14, 66), (21, 63), (30, 80), (21, 80)), poly((60, 64), (67, 66), (64, 80), (56, 80))): wool(a, q & m, '7a3e1c a85a28 c8743a e89a58')
    return a

if __name__ == '__main__':
    W = sys.argv[1:]; J = {
        'teo': lambda: save('teo', teo),
        'suri': lambda: save('suri', suri),
        'jaya': lambda: save('jaya', jaya),
        'harun': lambda: save('harun', harun),
        'bala': lambda: save('bala', bala),
        'otto': lambda: save('otto', otto, 'tempang', ['calm', 'happy', 'glad', 'sad', 'deadpan', 'bare']),
        'nell': lambda: save('nell', nell, 'puteh', ['grave', 'calm', 'glad', 'sad', 'cantankerous', 'happy']),
        'barnaby': lambda: save('barnaby', barnaby, 'raju', ['calm', 'happy', 'glad', 'sad', 'horrified', 'dignified'], 1),
    }
    for k in W or J: J[k]()
