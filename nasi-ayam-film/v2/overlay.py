"""overlay.py words | sheet OUT.jpg | video FRAMES OUT.mp4 MIX : word captions on the voice, and label tags with the recipe amounts"""
import os, sys, re, json, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import shots
from script import LINES
TL, N = shots.timeline(); T = {n: (f/30., k/30.) for n, f, k, _ in TL}; CUE = os.environ['CUE']; cue = json.load(open(CUE)); FONT = os.environ['FONT']; WJ = os.path.join(os.path.dirname(CUE), 'words.json'); W, H = 1080, int(os.environ.get('HEIGHT', '1920')); DY = (H-1920)//2
CREAM, DARK, TAG = (253, 248, 234), (28, 44, 36), (30, 72, 54)
# amounts are the ones listed for Che Nom's nasi ayam goreng
TAGS = [('sink', .25, None, "Don't pour this away"), ('pot', .9, None, 'Boil first, fry later'), ('potclose', .2, None, "This is stock"), ('mortar', .5, None, 'Garlic + ginger'), ('marinade', .4, None, '1 tbsp of each sauce'), ('ricefall', .2, None, '3 cups rice'), ('butter', .3, None, '2 tbsp butter'), ('stock', .2, 4.2, '4 cups stock, not water'), ('stock', 4.4, None, '+ pandan'), ('frying', .2, None, 'Fewer bubbles = crisp'), ('soup', .3, None, 'Stock + 1 onion = soup'), ('whirl', .15, None, 'Chili + garlic + lime'), ('honey', .2, None, 'Honey while hot')]
def words():
    """start and end of every spoken word, from the recorded phrases"""
    from faster_whisper import WhisperModel; import soundfile as sf; from scipy.signal import resample_poly
    m = WhisperModel(os.environ['TTS_DIR']+'/wh', device='cpu', compute_type='int8', cpu_threads=4); out = []; est = 0
    for shot, _ in LINES:
        t = T['drop' if shot == 'plunge' else shot][0]+(.1 if shot == 'sink' else 0)
        for k, (d, g, txt) in enumerate(cue[shot]):
            x, sr = sf.read(f'{os.path.dirname(CUE)}/{shot}_{k}.wav'); tok = txt.split(); s, _ = m.transcribe(resample_poly(np.pad(x, (0, 7200)), 2, 3).astype('f4'), language='en', beam_size=5, word_timestamps=True, initial_prompt=txt); ws = [w for q in s for w in q.words]
            if len(ws) == len(tok): tm = [(w.start, w.end) for w in ws]
            else: est += 1; c = np.cumsum([0]+[len(w)+1.5 for w in tok]); c = c/c[-1]*d; tm = list(zip(c[:-1], c[1:]))
            for w, (a, b) in zip(tok, tm): out.append([w, round(t+min(a, d), 3), round(t+min(b, d), 3)])
            t += d+g
    json.dump(out, open(WJ, 'w')); print(len(out), 'words,', est, 'phrases timed by length'); print(all(b[1] >= a[1]-.001 for a, b in zip(out, out[1:])), 'in order')
WEAK = set("the a an of to and in on is are it it's that's there's your you some so if one for with near into something".split()); KEEP = {('strange', 'part'), ('hardest', 'part'), ('come', 'back'), ('drown', 'it'), ('pour', 'it'), ('cook', 'it'), ('still', 'flows'), ('milk', 'next'), ('nasi', 'ayam'), ('star', 'anise'), ('oyster', 'sauce'), ('dark', 'soy'), ('hot', 'oil'), ('give', 'it'), ('still', 'hot'), ('the', 'chicken')}
def chunks():
    """split each spoken phrase into the best-reading groups: short, not ending on a weak word, names kept whole"""
    ws = json.load(open(WJ)); c, i = [], 0; n = lambda w: re.sub(r"[^a-z']", '', w.lower())
    while i < len(ws):
        j = i
        while ws[j][0][-1] not in '.,?!': j += 1
        seg = ws[i:j+1]; best = {0: (0, None)}
        for e in range(1, len(seg)+1):
            for a in range(max(0, e-4), e):
                if a not in best: continue
                tx = ' '.join(w[0] for w in seg[a:e]); dur = (seg[e][1] if e < len(seg) else seg[e-1][2]+.2)-seg[a][1]
                if len(tx) > 20 and e-a > 1: continue
                k = best[a][0]+1+abs(len(tx)-11)*.09+(3 if e < len(seg) and n(seg[e-1][0]) in WEAK else 0)+(9 if e < len(seg) and (n(seg[e-1][0]), n(seg[e][0])) in KEEP else 0)+(4 if dur < .32 else 0)
                if e not in best or k < best[e][0]: best[e] = (k, a)
        e, cut = len(seg), []
        while e: a = best[e][1]; cut.append((a, e)); e = a
        c += [[' '.join(w[0] for w in seg[a:e]), seg[a][1], seg[e-1][2]] for a, e in cut[::-1]]; i = j+1
    for a, b in zip(c, c[1:]): a[2] = b[1] if b[1]-a[2] < .45 else a[2]+.25
    c[-1][2] += .5; return c
F = {}
def font(z): return F.setdefault(z, ImageFont.truetype(FONT, z))
def cap(txt):
    z = 92
    while font(z).getlength(txt) > 900: z -= 4
    f = font(z); w = int(f.getlength(txt))+80; h = 190; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); sh = Image.new('L', (w, h), 0); ImageDraw.Draw(sh).text((w//2, h//2+7), txt, font=f, anchor='mm', fill=170, stroke_width=11); sh = sh.filter(ImageFilter.GaussianBlur(7)); im.paste(DARK+(255,), (0, 0), sh); ImageDraw.Draw(im).text((w//2, h//2), txt, font=f, anchor='mm', fill=CREAM, stroke_width=8, stroke_fill=DARK); return im
def tag(txt):
    f = font(60); w = int(f.getlength(txt))+76; h = 106; k = 3; big = Image.new('L', ((w+40)*k, (h+40)*k), 0); ImageDraw.Draw(big).rounded_rectangle([20*k, 20*k, (w+20)*k, (h+20)*k], 22*k, fill=255); a = big.resize((w+40, h+40), Image.LANCZOS); im = Image.new('RGBA', (w+40, h+40), (0, 0, 0, 0)); sh = a.filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v*.35)); im.paste((20, 24, 18, 255), (0, 5), sh); im.paste(TAG+(255,), (0, 0), a); ImageDraw.Draw(im).text(((w+40)//2, (h+40)//2-1), txt, font=f, anchor='mm', fill=CREAM); return im
def plan():
    ev = [(a, b, cap(x), 1345, 'c') for x, a, b in chunks()]
    for s, a, b, x in TAGS: t0, d = T[s]; ev.append((t0+a, t0+(b or d-.10), tag(x), 300, 't'))
    return ev
def draw(im, t, ev):
    for a, b, o, y, kind in ev:
        if a <= t < b:
            u = min(1, (t-a)/(.10 if kind == 'c' else .22)); e = 1-(1-u)**3; al = min(1, .35+u) if kind == 'c' else e*min(1, (b-t)/.14); sc = (.90+.10*e) if kind == 'c' else 1.; q = o if sc > .999 else o.resize((int(o.width*sc), int(o.height*sc)), Image.BILINEAR)
            if al < .999: q = q.copy(); q.putalpha(q.getchannel('A').point(lambda v: int(v*al)))
            im.paste(q, (W//2-q.width//2, int(DY+y-q.height//2-(0 if kind == 'c' else (1-e)*26))), q)
    return im
if __name__ == '__main__':
    if sys.argv[1] == 'words': words(); print([c[0] for c in chunks()]); d = [c[2]-c[1] for c in chunks()]; print('shortest %.2fs longest %.2fs' % (min(d), max(d)))
    elif sys.argv[1] == 'sheet':
        ev = plan(); fr = sys.argv[3]; pick = [f+int(k*u) for n, f, k, _ in TL for u in (.35, .75)]; im = [np.asarray(draw(Image.open(f'{fr}/{i:05d}.jpg').convert('RGB'), i/30., ev).resize((270, 480), Image.LANCZOS)) for i in pick]; Image.fromarray(np.concatenate([np.concatenate(im[j:j+10], 1) for j in range(0, 40, 10)], 0)).save(sys.argv[2], quality=90)
    elif sys.argv[1] == 'seg': # one part of the film: seg FRAMES OUT from to
        ev = plan(); fr, out, a, b = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); ps = []
        for h, br, o in [(1920, '8M', out)]+([(H, os.environ.get('TALL_RATE', '10M'), out.replace('.mp4', '_tall.mp4'))] if H > 1920 else []): # 9:16 is the middle of the tall picture
            ps.append((h, subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'1080x{h}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '1', '-b:v', br, '-maxrate', '14M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', o], stdin=subprocess.PIPE)))
        for i in range(a, b):
            x = np.asarray(draw(Image.open(f'{fr}/{i:05d}.jpg').convert('RGB'), i/30., ev))
            for h, p in ps: k = (H-h)//2; p.stdin.write(x[k:k+h].tobytes())
        for _, p in ps: p.stdin.close()
        sys.exit(max(p.wait() for _, p in ps))
