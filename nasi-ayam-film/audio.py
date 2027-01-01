"""Score + foley for the film. Recorded instrument samples, physically modelled cooking sounds."""
import sys, os, re, glob, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
from pedalboard import Pedalboard, Reverb, Compressor, HighpassFilter, LowpassFilter, HighShelfFilter, LowShelfFilter, PeakFilter, Limiter, Gain, Chorus
from pedalboard.io import AudioFile
import soundfile as sf
SR = 48000; B = 2/3.; BEATS = 93; DUR = BEATS*B; N = int((DUR+4)*SR); SMP = os.environ['SAMPLES']; rng = np.random.default_rng(5)
bus = {k: np.zeros((N, 2)) for k in ('gtr', 'lead', 'harp', 'cello', 'bass', 'flute', 'pad', 'drum', 'sfx', 'sfxwet')}
def put(b, x, t, g=1., pan=0.):
    i = int(t*SR); x = np.asarray(x)
    if x.ndim == 1: a = (pan+1)*np.pi/4; x = np.stack([x*np.cos(a), x*np.sin(a)], 1)*1.2
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N-i)
    if n > 0: bus[b][i:i+n] += g*x[:n]
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def midi(s): m = re.match(r'([A-G])(s|#|b)?(\d)', s); return NOTE[m[1]]+({'s': 1, '#': 1, 'b': -1}.get(m[2], 0))+12*(int(m[3])+1)
# recordings in the sample set that measure more than 18 cents off their label
OFF = {'guitar-nylon': ('D5',), 'harp': ('E1', 'F7', 'G1'), 'cello': ('As4', 'E2', 'Gs3'), 'violin': ('C6', 'E5', 'G6')}
_I = {}
def inst(name):
    if name in _I: return _I[name]
    d = {}
    for f in glob.glob(f'{SMP}/{name}/package/*.mp3'):
        k = os.path.basename(f)[:-4]
        if ' ' in k or k in OFF.get(name, ()): continue
        with AudioFile(f).resampled_to(SR) as a: x = a.read(a.frames).T
        x = x if x.shape[1] == 2 else np.repeat(x, 2, 1); e = np.abs(x).max(1); p = e.max(); i = np.argmax(e > p*.06); x = x[max(0, i-int(.004*SR)):].astype('f8')
        rms = np.sqrt((x[:int(.6*SR)]**2).mean()); d[midi(k)] = x/(rms+1e-9)*.1
    _I[name] = d; return d
def note(name, m, dur, rel=.25, att=0., vib=0.):
    d = inst(name); k = min(d, key=lambda q: abs(q-m)); x = d[k]; n = int((dur+rel)*SR); t = np.arange(n)/SR; r = 2**((m-k)/12); pos = t*r*SR
    if vib: pos += vib*np.sin(2*np.pi*5.1*t)*np.clip(t/.5-.4, 0, 1)*SR*.00022*r
    if len(x) < pos[-1]+2 and name in ('cello', 'flute', 'violin', 'harmonium'): # loop the sustain with a crossfade
        a, b = int(len(x)*.35), int(len(x)*.75); L = b-a; xf = int(L*.3); seg = x[a:b].copy(); w = np.linspace(0, 1, xf)[:, None]; seg[-xf:] = seg[-xf:]*np.sqrt(1-w)+x[a-xf:a]*np.sqrt(w); x = np.concatenate([x[:b-xf], seg[-xf:]]+[seg]*int(pos[-1]/L+2))
    i = np.clip(pos.astype(int), 0, len(x)-2); f = (pos-i)[:, None]; y = np.where((pos < len(x)-2)[:, None], x[i]*(1-f)+x[i+1]*f, 0)
    e = np.ones(n); R = int(rel*SR); e[-R:] *= np.cos(np.linspace(0, np.pi/2, R))**2
    if att: A = min(int(att*SR), n); e[:A] *= np.sin(np.linspace(0, np.pi/2, A))**2
    return y*e[:, None]
def hum(s=.007): return rng.normal(0, s)
bt = lambda b: b*B

# ---------------------------------------------------------------- score, D minor, three in a bar
CH = {'Dm': ('D2', 'A2', 'D3', 'F3', 'A3', 'D4'), 'Dm/C': ('C2', 'A2', 'D3', 'F3', 'A3', 'D4'), 'Bb': ('A#1', 'F2', 'A#2', 'D3', 'F3', 'A#3'), 'A': ('A1', 'E2', 'A2', 'C#3', 'E3', 'A3'), 'Asus': ('A1', 'E2', 'A2', 'D3', 'E3', 'A3'), 'F': ('F2', 'C3', 'F3', 'A3', 'C4', 'F4'), 'Gm': ('G2', 'D3', 'G3', 'A#3', 'D4', 'G4'), 'C': ('C2', 'G2', 'C3', 'E3', 'G3', 'C4'), 'D': ('D2', 'A2', 'D3', 'F#3', 'A3', 'D4'), 'Fmaj7': ('F2', 'C3', 'E3', 'A3', 'C4', 'E4')}
BAR = ['Dm', 'Dm', 'Dm/C', 'Bb', 'A', 'Dm', 'F', 'Gm', 'C', 'F', 'Bb', 'Gm', 'Asus', 'Dm', 'Dm', 'Bb', 'C', 'Dm', 'Gm', 'A', 'Bb', 'Fmaj7', 'Gm', 'A', 'Dm', 'Bb', 'C', 'F', 'Bb', 'C', 'D']
PAT = [0, 2, 4, 3, 5, 4]; PAT2 = [0, 3, 5, 4, 2, 4]; FULL = range(13, 20); FIN = range(25, 31)
for b, c in enumerate(BAR):
    ch = [midi(x) for x in CH[c]]; t0 = b*3
    if b == 0: # the held breath before the cut
        put('cello', note('cello', midi('D2'), 1.95, .05, 1.2), 0, .9, -.2); put('cello', note('cello', midi('A2'), 1.95, .05, 1.3), 0, .7, .2); put('pad', note('harmonium', midi('D3'), 1.95, .05, 1.0), 0, .35)
        for k, m in enumerate(('D4', 'F4', 'A4', 'D5')): put('harp', note('harp', midi(m), 1.5, .5), bt(k*.5+1), .22+.06*k, -.3+.2*k)
        continue
    if b == 24: continue
    den = 2 if b not in (30,) else 1
    for k in range(3*den):
        if b in (22, 23) and k % 2 and b == 23 and k > 3: continue
        m = ch[(PAT if b % 2 else PAT2)[k*(2//den)]]; v = (.95 if k == 0 else .55+.13*(k % 2 == 0))*(1+hum(.06)); put('gtr', note('guitar-nylon', m, 1.5 if k else 1.9, .5), bt(t0+k/den)+abs(hum(.006)), v, -.18)
        if b in FULL or b in FIN: put('harp', note('harp', m+12, 1.1, .5), bt(t0+k/den)+.008+abs(hum()), .20*v, .35)
    if b >= 7 and b not in (22, 23): # low strings under it all
        g = .55 if b < 13 else .72
        for m, p in ((ch[2], -.35), (ch[3], .3), (ch[4], .05)): put('cello', note('cello', m, 3*B-.02, .5, .35, .6), bt(t0), g*.40, p)
    if b >= 5: put('bass', note('contrabass', ch[0] if ch[0] >= 28 else ch[0]+12, (2.6 if b < 13 else 1.3)*B, .25, .03), bt(t0), .75)
    if b in FULL or b in FIN and b < 30: put('bass', note('contrabass', ch[1], 1.0*B, .2, .02), bt(t0+2), .5)
for b0, dur, n in [(0, 3, 'D3'), (39, 21, 'D3'), (75, 18, 'D3')]: put('pad', note('harmonium', midi(n), dur*B, .8, .8), bt(b0), .13); put('pad', note('harmonium', midi(n)+7, dur*B, .8, .8), bt(b0), .08, .3)
def mel(name, b, t, seq, g, pan=0., grace=False, **k):
    for n, d in seq:
        if n: m = midi(n); put(b, note(name, m, d*B*(.98 if name != 'guitar-acoustic' else 1.3), **k), bt(t)+(abs(hum(.006))), g*(1+hum(.05)), pan)
        if n and grace and d >= 1: put(b, note(name, m+(1 if n[0] in 'EA' else 2), .09, .05), bt(t)-.085, g*.45, pan)
        t += d
mel('flute', 'flute', 9, [('A4', 2), ('G4', 1), ('F4', 1.5), ('E4', .5), ('D4', 1), ('E4', 3)], .36, .15, rel=.3, att=.09, vib=1.)
mel('flute', 'flute', 21, [('A#4', 2), ('A4', 1), ('G4', 1.5), ('A4', .5), ('A#4', 1), ('A4', 3), ('F4', 1), ('G4', 1), ('A4', 1), ('A#4', 2), ('D5', 1), ('D5', 1), ('C#5', 1.4)], .46, .12, rel=.3, att=.08, vib=1.)
TH = [('D4', .5), ('E4', .5), ('F4', .5), ('A4', 1.5), ('G4', .5), ('F4', .5), ('E4', .5), ('F4', .5), ('D4', 1), ('D4', .5), ('F4', .5), ('A#4', 1), ('A4', 1), ('G4', 1), ('E4', 1), ('C4', 1), ('A4', .5), ('A#4', .5), ('A4', .5), ('G4', .5), ('F4', 1), ('G4', 1), ('A#4', 1), ('D5', 1), ('C#5', 1.5), ('A#4', .5), ('A4', 1)]
mel('guitar-acoustic', 'lead', 39, TH, .80, .2, True, rel=.35); mel('violin', 'flute', 51, [('A4', 1.5), ('G4', .5), ('F4', 1), ('G4', 1), ('A#4', 1), ('D5', 1), ('C#5', 3)], .22, -.3, rel=.4, att=.15, vib=1.)
for k, n in enumerate(['A#3', 'D4', 'F4', 'A4', 'C5', 'D5', 'F5', 'A5', 'C6', 'D6']): put('harp', note('harp', midi(n), 2., .8), bt(61)+k*.055, .34, -.5+k*.1)
mel('cello', 'lead', 65, [('A3', 1), ('D4', 2), ('C#4', 1.5), ('A#3', .5), ('A3', 1)], .62, -.1, rel=.35, att=.14, vib=1.)
for k, b in enumerate((66, 67.5, 69, 70)): put('harp', note('harp', midi(('D5', 'A#5', 'A5', 'C#6')[k]), 1.6, .8), bt(b), .26, .3)
FT = [('D5', 1.5), ('C5', .5), ('A#4', 1), ('C5', 1.5), ('A#4', .5), ('G4', 1), ('A4', 1), ('C5', 1), ('F5', 1), ('F5', 1.5), ('D5', .5), ('A#4', 1), ('E5', 1.5), ('D5', .5), ('C5', 1), ('D5', 3.2)]
mel('violin', 'flute', 75, FT, .34, -.2, rel=.45, att=.10, vib=1.); mel('flute', 'flute', 75, FT, .26, .25, rel=.3, att=.08, vib=1.); mel('guitar-acoustic', 'lead', 75, FT, .46, .1, True, rel=.4)
mel('cello', 'cello', 75, [('F3', 3), ('E3', 3), ('C4', 3), ('D4', 3), ('G3', 3), ('F#3', 3)], .40, -.3, rel=.5, att=.25, vib=1.)
for k, n in enumerate(['D3', 'A3', 'D4', 'F#4', 'A4', 'D5', 'F#5', 'A5']): put('harp', note('harp', midi(n), 2.4, 1.), bt(90)+k*.07, .32, -.4+k*.1)

# ---------------------------------------------------------------- synthesis helpers
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, min(hi, SR*.47)], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def ns(d): return rng.normal(0, 1, int(d*SR))
def tt(d): return np.arange(int(d*SR))/SR
def modal(fs, ds, gs, d=1.): t = tt(d); return sum(g*np.sin(2*np.pi*f*t+rng.random()*.5)*np.exp(-t/q) for f, q, g in zip(fs, ds, gs))*np.minimum(1, t/.0006)
def dum(g=1., f=62): t = tt(.7); ph = 2*np.pi*np.cumsum(f+46*np.exp(-t*34))/SR; return g*(np.sin(ph)*np.exp(-t*7.5)+.25*np.sin(ph*1.59)*np.exp(-t*14)+.14*lp(ns(.7), 900)*np.exp(-t*60))
def tak(g=1.): t = tt(.22); return g*(.5*bp(ns(.22), 900, 4200)*np.exp(-t*48)+.4*np.sin(2*np.pi*415*t)*np.exp(-t*34)+.25*np.sin(2*np.pi*690*t)*np.exp(-t*42))
def shk(g=1., d=.09): t = tt(d); return g*hp(ns(d), 6200)*np.sin(np.pi*np.minimum(t/d, 1))**1.5*.3
def boom(g=1.): t = tt(1.8); ph = 2*np.pi*np.cumsum(41+50*np.exp(-t*18))/SR; return g*(np.sin(ph)*np.exp(-t*2.9)+.2*lp(ns(1.8), 300)*np.exp(-t*9))
def riser(d): t = tt(d)/d; x = ns(d); return (bp(x, 400, 2600)*t**3*.35+hp(x, 5000)*t**5*.3)
for b in range(3, 93):
    if 65 <= b < 72 or b >= 90: continue
    bar, k = divmod(b, 3); full = 39 <= b < 61 or b >= 75; v = 1. if full else .5
    if 9 <= b: 
        if k == 0: put('drum', dum(.62*v), bt(b)+hum(.003))
        if full and k == 1: put('drum', dum(.30), bt(b+.5)+hum(.003))
        if k in (1, 2): put('drum', tak(.30*v), bt(b)+hum(.004), 1, .25)
        if full and k == 2: put('drum', tak(.18), bt(b+.5)+hum(.004), 1, .3); put('drum', tak(.11), bt(b+.75)+hum(.004), 1, .1)
    if b >= 19:
        for j in range(2): put('drum', shk((.30 if j else .18)*(1 if full else .6)), bt(b+j*.5)+hum(.004), 1, -.4)
put('drum', riser(1.95), .05, .5); put('drum', boom(.55), bt(3)); put('drum', riser(bt(1.9)), bt(37), .32); put('drum', boom(.95), bt(39)+.10); put('drum', boom(.5), bt(42)); put('drum', riser(bt(1.)), bt(71), .28)
for k, h in enumerate((72, 73, 73.5, 74, 74.5)): put('drum', dum(.85 if k in (0, 1, 3) else .55), bt(h)); put('drum', boom(.55 if k == 0 else .25), bt(h)); [put('gtr', note('guitar-nylon', midi(n), .9, .4), bt(h)+i*.012, .62, -.1) for i, n in enumerate(('D2', 'A2', 'D3', 'F3', 'A3'))]
put('drum', boom(.5), bt(75)); put('drum', boom(.45), bt(84)); put('drum', boom(.4), bt(90))

# ---------------------------------------------------------------- foley
def crackle(d, rate, f=(1200, 7000), g=1., dec=(.0006, .004)):
    x = np.zeros(int(d*SR)+2400); n = rng.poisson(rate*d)
    for i in range(n):
        q = int(rng.random()*d*SR); tau = rng.uniform(*dec); L = int(tau*8*SR)+8; t = np.arange(L)/SR; x[q:q+L] += (rng.pareto(2.6)+.15)*np.sin(2*np.pi*rng.uniform(*f)*t+rng.random()*6)*np.exp(-t/tau)*rng.choice([-1, 1])
    return g*np.clip(x, -3, 3)
def sizzle(d, a=1., dense=900): n = int(d*SR); mod = 1+.35*lp(ns(d), 9)*18; return a*(hp(ns(d), 3800)*.20*np.clip(mod, .3, 2)+bp(ns(d), 1500, 5200)*.10+crackle(d, dense, (1800, 9500), .26)[:n]+crackle(d, 26, (900, 3800), .5, (.002, .007))[:n])
def bubbles(d, rate, f=(300, 1600), g=1., up=1.6, sz=(.01, .05)):
    x = np.zeros(int(d*SR)+9600)
    for i in range(rng.poisson(rate*d)):
        q = int(rng.random()*d*SR); tau = rng.uniform(*sz); L = min(int(tau*6*SR), 9000); t = np.arange(L)/SR; f0 = np.exp(rng.uniform(np.log(f[0]), np.log(f[1]))); ph = 2*np.pi*f0*(t+up*t*t*3); x[q:q+L] += (.3+.7*rng.random())*np.sin(ph)*np.exp(-t/tau)*np.minimum(1, t/.002)
    return g*x
def env(x, pts): t = np.arange(len(x))/SR; return x*np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
def pour(d, pitch=1., g=1.): x = bubbles(d, 190, (350*pitch, 2100*pitch), .11, sz=(.004, .018)); n = len(x); return env(g*(x+bp(rng.normal(0, 1, n), 500*pitch, 2600*pitch)*.05), [(0, 0), (.12, 1), (d-.25, 1), (d+.1, 0)])
def fit(x, n): return np.pad(x, (0, max(0, n-len(x))))[:n]
def splash(g=1., d=.9): t = tt(d); return g*(bp(ns(d), 500, 5200)*np.exp(-t*7)*.5*np.minimum(1, t/.008)+fit(bubbles(d-.25, 120, (300, 1500), .22, sz=(.008, .03)), len(t))*np.exp(-t*2.5)+lp(ns(d), 200)*np.exp(-t*13)*1.3)
def crunch(g=1., d=.16, n=150, lo=1400, hi=8500): x = crackle(d, n/d, (lo, hi), .55, (.0005, .003)); t = np.arange(len(x))/SR; return g*x*np.exp(-t/(d*.45))
def knife(g=1., wet=.5): t = tt(.35); return g*(modal((172, 318, 545, 980), (.05, .035, .022, .012), (.9, .6, .4, .25), .35)+.32*hp(ns(.35), 2600)*np.exp(-t*130)+.10*modal((3120, 5230, 7410), (.12, .08, .05), (1, .7, .5), .35))+wet*np.pad(crunch(.55, .07, 60), (0, len(t)))[:len(t)]
def shing(g=1.): d = 1.5; t = tt(d); return g*np.minimum(1, t/.03)*(modal((2310, 3470, 4915, 6650, 8420), (.5, .42, .33, .22, .15), (.5, .6, .5, .35, .2), d)*.16+hp(ns(d), 5200)*np.exp(-t*9)*.10)
def whoosh(d=.5, g=1., lo=300, hi=2600): t = tt(d)/d; return g*bp(ns(d), lo, hi)*np.sin(np.pi*t**.8)**2*.5
def stone(g=1.): t = tt(.5); return g*(modal((148, 322, 861, 1640, 2410), (.07, .06, .035, .02, .012), (1., .7, .45, .28, .15), .5)+lp(ns(.5), 2400)*np.exp(-t*55)*.5+bp(ns(.5), 2000, 6000)*np.exp(-((t-.07)/.03)**2)*.12)
def brass(g=1., q=1.): return g*modal((212, 437, 611, 989, 1422, 2105, 3012), np.array((1.1, .8, .7, .5, .35, .2, .12))*q, (.5, .7, .5, .45, .3, .2, .12), 2.)*.5
def clink(g=1., f=1.): return g*modal((1180*f, 2390*f, 3710*f, 5230*f), (.12, .09, .05, .03), (.6, .5, .3, .2), .5)*.4
def thud(g=1.): t = tt(.3); return g*(modal((118, 205, 390), (.06, .04, .02), (1, .6, .3), .3)+lp(ns(.3), 1100)*np.exp(-t*50)*.35)
def fire(d, g=1.): n = int(d*SR); return g*(lp(ns(d), 240)*1.2*np.clip(1+12*lp(ns(d), 5), .3, 2)+bp(ns(d), 300, 1400)*.10+crackle(d, 15, (700, 4200), .8, (.001, .005))[:n])
def soft(x, a=.25, r=.35): n = len(x); e = np.ones(n); A, R = int(a*SR), int(r*SR); e[:A] = np.linspace(0, 1, A); e[-R:] *= np.linspace(1, 0, R); return x*e
def fx(x, t, g=1., pan=0., wet=.25): put('sfx', x, t, g, pan); put('sfxwet', x, t, g*wet, pan)
def wide(fn_, d, t, g, **k): [fx(soft(fn_(d, **k)), t, g*.7, p, .15) for p in (-.7, .7)]
st = dict(zip('hook ginger mortar pot marinade ricefall butter stock fire plunge frying whirl cucumber reveal honey thecut plating hero'.split(), np.cumsum([0, 3, 5, 5, 6, 6, 4, 5, 5, 3, 5, 5, 5, 4, 4, 6, 5, 8])*B)); hit = [B*i for i in range(5)]
wide(fire, 2.1, 0, .16); wide(sizzle, 1.9, 0, .10); fx(whoosh(1.5, .8, 200, 1800), .4, .5); fx(shing(1.), 1.38, .55, .2, .6)
for h in hit: fx(knife(.9), st['ginger']+h, .62, .1); fx(whoosh(.16, .5, 800, 4000), st['ginger']+h-.15, .3)
for i in range(13): fx(stone(.16)*.6, st['mortar']+.36+.045*i, .5, rng.uniform(-.4, .4))
for h in hit[1:]: fx(stone(1.), st['mortar']+h, .85, 0, .3); fx(crunch(.5, .12, 60, 500, 3000), st['mortar']+h+.01, .5)
S = st['pot']; wide(bubbles, 4.3, S-.1, .16, rate=75, f=(180, 900), sz=(.012, .05)); wide(fire, 4.1, S, .12); fx(splash(1.), S+.55, .55); fx(splash(.9), S+1.08, .5, .2); [fx(bubbles(.1, 30, (500, 1100), .5), S+h, .6, p) for h, p in ((2.05, .3), (2.3, -.4), (2.55, 0), (2.8, .4), (3.05, -.3))]
S = st['marinade']; fx(pour(3.1, .8), S+.3, .75, .1); fx(pour(1.9, .5), S+1.6, .55, -.3); [fx(thud(.2), S+1.9+.14*i, .5, -.2+.07*i) for i in range(7)]
S = st['ricefall']; x = crackle(3.3, 2600, (2400, 9000), .30, (.0005, .0022)); x = env(x, [(0, 0), (.5, .55), (1.4, 1), (2.7, 1), (3.3, 0)]); fx(x, S-.35, .27, -.35, .2); fx(np.roll(x[::-1], 777)*np.linspace(.2, 1, len(x)), S-.35, .20, .35, .2); fx(env(hp(ns(2.9), 3000), [(0, 0), (.8, .1), (2.4, .1), (2.9, 0)]), S, .35)
S = st['butter']; fx(thud(.8), S+.3, .6); wide(sizzle, 3.5, S+.32, .17, dense=700); [fx(clink(.3, .6+.07*i), S+.75+.13*i, .5, rng.uniform(-.6, .6)) for i in range(10)]; wide(bubbles, 3., S+.5, .08, rate=60, f=(500, 1800))
S = st['stock']; fx(pour(1.5, .65), S+.25, .9, .2); wide(sizzle, 1.4, S+.2, .15); fx(splash(.9), S+2.0, .55); wide(bubbles, 3., S+.4, .10, rate=50, f=(200, 900)); fx(brass(1., .35), S+10/3-.22, .75, 0, .35); fx(thud(1.), S+10/3-.22, .6)
S = st['fire']; x = ns(1.3); t = np.arange(len(x))/SR; fx(lp(x, 420)*np.minimum(1, t/.09)*np.exp(-t*2.4)*2.2+bp(x, 300, 2200)*np.minimum(1, t/.12)*np.exp(-t*3.5)*.30, S+.03, .60); wide(fire, 2.3, S+.1, .50)
S = st['plunge']; x = splash(1.3); fx(lp(x, 1400), S+.28, .9); fx(lp(splash(1.), 1200), S+1.35, .6, .4); wide(bubbles, 3.3, S+.3, .30, rate=95, f=(140, 800), sz=(.012, .06)); [fx(soft(lp(sizzle(3.3, 1.), 1700)), S, .30, p) for p in (-.6, .6)]; wide(lambda d: lp(ns(d), 130)*1.3, 3.4, S, .28)
S = st['frying']; wide(sizzle, 3.5, S-.05, .40, dense=1300); wide(bubbles, 3.3, S, .10, rate=90, f=(350, 1700)); fx(brass(.25, .2), S+2.2, .4, -.3)
S = st['whirl']; x = bp(ns(3.4), 250, 1500); t = np.arange(len(x))/SR; sw = (.55+.45*np.sin(2*np.pi*(1.0*t+.16*t*t)))*np.minimum(1, t/.5)*np.minimum(1, (3.4-t)/.3); fx(x*sw, S, .17, -.5); fx(x*np.roll(sw, 9000), S, .17, .5); fx(pour(3.0, .45), S+.1, .45); [fx(bubbles(.1, 30, (350, 800), .5), S+max(.0, -.5+.19*i), .5, rng.uniform(-.5, .5)) for i in range(3, 11)]
for i in range(8): fx(knife(.62, 1.1), st['cucumber']+i*B/2, .58, .1)
fx(bp(ns(1.2), 120, 420)*.2, st['cucumber']+B/2+.1, .2, .6)
S = st['reveal']; fx(brass(.5, .9), S+.02, .50, .2, .6); x = hp(ns(2.5), 2200); fx(env(x, [(0, 0), (.25, .16), (.7, .12), (2.5, 0)]), S, .9, -.2); fx(env(bp(ns(2.5), 500, 2500), [(0, 0), (.3, .16), (2.4, 0)]), S, .8, .3)
S = st['honey']; wide(fire, 4., S, .09); fx(env(bubbles(3.2, 22, (160, 420), .25, .4, (.02, .07)), [(0, 0), (.4, 1), (3, 1), (3.3, 0)]), S+.4, .45); wide(sizzle, 3.6, S, .035)
S = st['thecut']; fx(whoosh(.3, .9, 500, 4200), S+B-.28, .5); fx(shing(.7), S+.25, .35, .2, .6)
for h in (1, 2, 2.5, 3, 3.5): fx(crunch(1.25, .20, 230, 1200, 9000), S+h*B-.012, .95, .05, .2); fx(knife(.9, 0), S+h*B, .55, 0); fx(crunch(.5, .25, 50, 2500, 9000), S+h*B+.08, .4, .3)
wide(sizzle, 2.6, S+.7, .05); wide(fire, 3.3, S, .10)
S = st['plating']; fx(clink(1., .55), S+.0, .6); fx(thud(.6), S, .5); fx(whoosh(.7, .5), S+.30, .35)
for k in range(6): fx(thud(.45), S+2*B+.085*k, .5, -.2+.1*k); fx(crunch(.3, .06, 20), S+2*B+.085*k, .4)
for k in range(7): fx(clink(.16, 1.3)+np.pad(crunch(.3, .03, 12), (0, 24000))[:24000], S+3*B+.095*k, .6, -.5+.05*k)
for k in range(3): fx(crunch(.35, .10, 40, 2500, 9000), S+4*B+.08*k, .5, .4); fx(thud(.3), S+4*B+.1+.1*k, .4, .4)
for h, p, f in ((4.5, .6, .9), (5, -.6, .5), (5.5, -.5, .8)): fx(clink(.7, f), S+h*B-.02, .55, p, .4)
fx(crackle(.6, 220, (2500, 8000), .3), S+6*B-.1, .6, -.1)
S = st['hero']; wide(fire, 6.2, S, .13); fx(pour(1.9, 1.15, .6), S+1.95, .6, .15); wide(sizzle, 5.6, S, .030)

# ---------------------------------------------------------------- mix
def board(x, *p): return Pedalboard(list(p))(x.astype('f4').T, SR).T.astype('f8')
hall = lambda w, r=.82: Reverb(room_size=r, damping=.45, wet_level=w, dry_level=1-w*.6, width=1.)
out = {'gtr': board(bus['gtr'], HighpassFilter(70), PeakFilter(260, -2.5, .9), HighShelfFilter(5200, 2.5), Compressor(-22, 2.2, 12, 140), hall(.24)),
       'lead': board(bus['lead'], HighpassFilter(110), PeakFilter(2400, 1.5, .8), Compressor(-22, 2.5, 8, 120), hall(.30)),
       'harp': board(bus['harp'], HighpassFilter(160), hall(.42, .9)), 'cello': board(bus['cello'], HighpassFilter(55), PeakFilter(420, -2, .8), LowpassFilter(5200), Chorus(.35, .08, 9, 0., .18), hall(.38, .9)),
       'bass': board(bus['bass'], LowpassFilter(1400), Compressor(-22, 3, 10, 150), hall(.08)), 'flute': board(bus['flute'], HighpassFilter(200), LowpassFilter(7200), hall(.42, .9)), 'pad': board(bus['pad'], LowpassFilter(1800), hall(.4, .9)),
       'drum': board(bus['drum'], HighpassFilter(32), hall(.16, .7)), 'sfx': board(bus['sfx'], HighpassFilter(45), Compressor(-16, 2.2, 4, 90)), 'sfxwet': board(bus['sfxwet'], Reverb(room_size=.55, damping=.5, wet_level=1., dry_level=0.))}
music = None
G = dict(gtr=1.0, lead=.95, harp=.9, cello=.95, bass=.80, flute=.85, pad=.8, drum=.52, sfx=.55, sfxwet=.55)
if os.environ.get('STEMS'):
    for k in out: a = out[k]*G[k]; print(k, 'rms %.3f peak %.2f' % (np.sqrt((a**2).mean()), np.abs(a).max()))
sfx = out['sfx']*G['sfx']+out['sfxwet']*G['sfxwet']
music = sum(out[k]*G[k] for k in out if not k.startswith('sfx'))
ride = np.interp(np.arange(N)/SR/B, [0, 3, 8, 21, 37, 39, 47, 60, 63, 65, 71, 72, 75, 78, 84, 90, 93], [.55, .62, .70, .82, .86, 1., 1., .96, .80, .58, .50, .95, .95, 1.06, 1.06, .95, .85]) # the arc: hush, build, fire, hush, bloom
music *= ride[:, None]*.42; sfx *= 1.15
m = np.ones(N); i0, i1 = int((bt(39)-.16)*SR), int((bt(39)+.08)*SR); m[i0:i1] = .12; m = np.convolve(m, np.hanning(1800)/np.hanning(1800).sum(), 'same') # a beat of dark before the fire
mix = music*m[:, None]+sfx; mix = board(mix, LowShelfFilter(90, 1.), HighShelfFilter(9000, 1.5), Compressor(-16, 1.5, 30, 260), Gain(1.0), Limiter(-1.5, 160))
n = int(DUR*SR); mix = mix[:n]; f = int(.7*SR); mix[-f:] *= np.cos(np.linspace(0, np.pi/2, f))[:, None]**1.3
mix *= 10**(-2.8/20)
sf.write(sys.argv[1], mix, SR, subtype='PCM_24'); print('written', len(mix)/SR, 's')
