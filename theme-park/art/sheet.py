# a sheet for the owner: python3 sheet.py OUT 'TITLE' cols scale cellw cellh fn fn ...   OUT ends with .png or .gif (gif moves)
import sys; from concurrent.futures import ProcessPoolExecutor as Pool
from PIL import Image
import numpy as np
from fair import word, Fair
import catalog
BG = (36, 44, 52); GROUND = (150, 198, 104)
def text(t, c, z):
    e = Fair(len(t) * 4 + 2, 9)
    for a, b in (('É', 'E'), ("'", ''), (',', '.')): t = t.replace(a, b)
    word(e, 0, 1, t, c); i = e.image(); return i.resize((i.width * z, i.height * z), 0)
def draw(a): n, k, N = a; return catalog.fn(catalog.pick([n])[0])(k / N).image()
def main(out, title, cols, z, cw, ch, names, N=12):
    gif = out.endswith('.gif'); N = N if gif else 1; cols, z, cw, ch = map(int, (cols, z, cw, ch)); D = catalog.pick(names)
    with Pool(4) as P: I = list(P.map(draw, [(n, k, N) for k in range(N) for n in names], chunksize=2))
    rows = -(-len(names) // cols); W, H = cols * (cw * z + 12) + 12, 40 + rows * (ch * z + 42); F = []
    for k in range(N):
        S = Image.new('RGB', (W, H), BG); t = text(title, 'fdee9c', 3); S.paste(t, (14, 8), t)
        for j, d in enumerate(D):
            i = I[k * len(names) + j]; C = Image.new('RGB', (cw, ch), GROUND); C.paste(i, ((cw - i.width) // 2, ch - 4 - i.height), i); x, y = 12 + j % cols * (cw * z + 12), 40 + j // cols * (ch * z + 42); S.paste(C.resize((cw * z, ch * z), 0), (x, y)); t = text(d['name'], 'fff6e0', 2); S.paste(t, (x + 2, y + ch * z + 2), t); t = text(d['place'], '8cc838', 2); S.paste(t, (x + 2, y + ch * z + 20), t)
        F.append(S)
    if gif: P = F[0].quantize(255, dither=0); F = [f.quantize(palette=F[0].quantize(200, method=2), dither=0) for f in F]; F[0].save(out, save_all=True, append_images=F[1:], duration=90, loop=0, optimize=True)
    else: F[0].save(out)
    print(out, S.size)
def plain(out, title, draws, z=2, N=8):  # a strip sheet of ready drawings that move
    F = []
    for k in range(N):
        I = [d(k / N).image() for d in draws]; w = max(i.width for i in I) * z + 24; S = Image.new('RGB', (w, 44 + sum(i.height * z + 22 for i in I)), BG); t = text(title, 'fdee9c', 3); S.paste(t, (12, 10), t); y = 44
        for i in I: C = Image.new('RGB', (i.width, i.height + 5), GROUND); C.paste(i, (0, 1), i); S.paste(C.resize((C.width * z, C.height * z), 0), (12, y)); y += i.height * z + 22
        F.append(S)
    F = [f.quantize(palette=F[0].quantize(220, method=2), dither=0) for f in F]; F[0].save(out, save_all=True, append_images=F[1:], duration=130, loop=0, optimize=True) if N > 1 else F[0].save(out); print(out, F[0].size)
if __name__ == '__main__': a = sys.argv[1:]; main(*a[:6], a[6:])
