"""audio.py OUT.wav : narration, a light acoustic bed that ducks under it, and foley on the picture's timing."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..')]
import shots
TL, NF = shots.timeline(); SECS = NF/30.
src = open(os.path.join(HERE, '..', 'audio.py')).read(); cut = lambda a, b: src[src.index(a):src.index(b)]
head = src[:src.index('# ---------------------------------------------------------------- score')].replace('BEATS = 93', f'BEATS = {SECS*1.5!r}'); exec(head)
exec(cut('def bp(x, lo', 'for b in range(3, 93)')); exec(cut('def crackle(', 'st = dict('))
NARR = os.path.dirname(os.environ['CUE']); cue = json.load(open(os.environ['CUE']))
ST = {n: f/30. for n, f, k, _ in TL}; DU = {n: k/30. for n, f, k, _ in TL}

# ------------------------------------------------- voice
voice = np.zeros((N, 2)); t = 0.; gapat = {}
for shot, _ in shots.LINES:
    t = ST['drop' if shot == 'plunge' else shot]+(.10 if shot == 'sink' else 0.) # the plunge lines begin over the shot before it
    for k, (d, g, txt) in enumerate(cue[shot]):
        x, sr = sf.read(f'{NARR}/{shot}_{k}.wav'); x = resample_poly(x, 2, 1); i = int(t*SR); x = x[:N-i]; voice[i:i+len(x)] += x[:, None]; gapat[(shot, k)] = t; t += d+g
def board(x, *p): return Pedalboard(list(p))(x.astype('f4').T, SR).T.astype('f8')
voice = board(voice, HighpassFilter(75), PeakFilter(240, 1.2, .8), PeakFilter(3200, 1.8, .9), HighShelfFilter(8500, 2.), Compressor(-22, 2.6, 6, 110), Reverb(room_size=.14, damping=.7, wet_level=.035, dry_level=.97, width=.7)); voice *= .115/np.sqrt((voice[np.abs(voice).max(1) > .02]**2).mean())
env_ = np.convolve(np.abs(voice).max(1), np.hanning(int(.16*SR))/np.hanning(int(.16*SR)).sum(), 'same'); talk = np.clip(env_/.045, 0, 1); hold = int(.22*SR); from scipy.ndimage import maximum_filter1d, uniform_filter1d
talk = uniform_filter1d(maximum_filter1d(talk, hold), int(.18*SR))

# ------------------------------------------------- bed: 100 bpm, easy and a little sly
Q = .6; bars = int(SECS/(4*Q))+1
A_ = [('F2', 'A3', 'C4', 'E4'), ('D2', 'A3', 'C4', 'F4'), ('G2', 'A#3', 'D4', 'F4'), ('C2', 'A#3', 'D4', 'E4')]; B_ = [('A#1', 'A3', 'D4', 'F4'), ('A1', 'G3', 'C4', 'E4'), ('G2', 'A#3', 'D4', 'F4'), ('C2', 'G3', 'A#3', 'E4')]
hush0, hush1 = ST['honey']+DU['honey']*.35, ST['thecut']+2.35; intro = ST['ginger']; end = SECS
LICK = [[(0, 'C5'), (.5, 'A4'), (1.5, 'F4')], [(2, 'A4'), (2.5, 'C5'), (3.5, 'D5')], [(0, 'D5'), (1, 'A#4'), (1.5, 'G4')], [(2, 'E4'), (2.5, 'G4'), (3, 'A#4')]]
for b in range(bars):
    t0 = b*4*Q; ch = (A_ if (b//4) % 3 != 2 else B_)[b % 4]
    if t0 > end-3.2: continue
    quiet = hush0 <= t0+.3 < hush1; thin = t0 < intro-.2
    if quiet: continue
    bass = midi(ch[0]); up = [midi(x) for x in ch[1:]]
    for q, m, v in ((0, bass, 1.), (1.5, bass+12, .45), (2, bass+7 if bass < 40 else bass-5, .8), (3.5, bass+12, .35)):
        if t0+q*Q < end-2.6 and not hush0 <= t0+q*Q < hush1: put('bass', note('contrabass', max(m, 31), .42 if q != 0 else .6, .14, .006), t0+q*Q+hum(.004), v*.8)
    for q, v in ((.5, .6), (1.5, .8), (2.5, .55), (3, .35)) if not thin else ((1.5, .5), (3.5, .4)):
        if hush0 <= t0+q*Q < hush1: continue
        for j, m in enumerate(up): put('gtr', note('guitar-nylon', m, .34, .16), t0+q*Q+j*.009+hum(.004), v*(.62 if j else .5)*(1+hum(.08)), -.25)
    if not thin:
        for j in range(8): put('drum', shk(.16 if j % 2 else .09), t0+j*.5*Q+hum(.004), 1, .35)
        put('drum', dum(.30, 74), t0, 1, 0); put('drum', tak(.14), t0+1*Q, 1, .2); put('drum', tak(.17), t0+3*Q, 1, .2); put('drum', dum(.18, 74), t0+2.5*Q)
        if b % 4 in (1, 3) or t0 > ST['plating']-.5:
            for q, n in LICK[b % 4]: put('lead', note('xylophone' if os.path.isdir(SMP+'/xylophone') else 'harp', midi(n), .5, .5), t0+q*Q+hum(.004), .42, .3); put('harp', note('harp', midi(n)-12, .8, .5), t0+q*Q, .30, .15)
for m, o in zip(('F2', 'C3', 'A3', 'E4', 'G4', 'C5'), (0, .05, .1, .15, .2, .25)): put('gtr', note('guitar-nylon', midi(m), 1.9, .6), end-2.15+o, .62, -.15); put('harp', note('harp', midi(m)+12, 1.9, .6), end-2.15+o, .22, .2)
for m, p in (('F3', -.3), ('C4', .3), ('A3', 0)): put('cello', note('cello', midi(m), ST['hero']+DU['hero']-ST['plating']-2.3, .7, 1.1, .6), ST['plating']+.05, .20, p)
put('cello', note('cello', midi('A4'), hush1-hush0+.1-1.7, .2, .5, .5), hush0, .16)

# ------------------------------------------------- foley
def at(shot, old, D0=None): return ST[shot]+(old if D0 is None else old*DU[shot]/D0)
def wide(fn_, d, t, g, **k): [fx(soft(fn_(d, **k)), t, g*.7, p, .15) for p in (-.7, .7)]
d = DU['sink']; fx(pour(d-.5, .62), 0, .95, .1); wide(bubbles, d-.6, .2, .16, rate=70, f=(140, 600), sz=(.015, .06)); fx(splash(.5), .05, .35); gl = bubbles(.9, 34, (110, 320), .8, 2.5, (.03, .08)); fx(gl, d-1.05, .55); fx(clink(.5, .7), 2.35, .4, .2)
for i in range(5): fx(knife(.9), at('ginger', B*i, 10/3.), .50, .1)
S = ST['pot']; k = DU['pot']/3.45; S -= .45*k; wide(bubbles, DU['pot']+.3, ST['pot']-.1, .13, rate=65, f=(180, 900), sz=(.012, .05)); fx(splash(.8), S+.55*k, .45); fx(splash(.7), S+1.1*k, .4, .2); [fx(bubbles(.1, 30, (500, 1100), .5), S+h*k, .5, p) for h, p in ((2.05, .3), (2.3, -.4), (2.55, 0), (2.8, .4), (3.05, -.3))]
S = ST['potclose']; wide(bubbles, DU['potclose'], S, .11, rate=55, f=(180, 900), sz=(.012, .05)); fx(pour(DU['potclose']-1.6, 1.0, .7), S+1.65, .6, .1)
for i in (1, 2, 3, 4): fx(stone(1.), at('mortar', B*i, 10/3.), .70, 0, .25); fx(crunch(.5, .12, 60, 500, 3000), at('mortar', B*i, 10/3.)+.01, .4)
for i in range(13): fx(stone(.16)*.6, at('mortar', .36+.045*i, 10/3.), .4, rng.uniform(-.4, .4))
S = ST['marinade']; fx(pour(DU['marinade']-.9, .8), S+.3, .55, .1); fx(pour(1.9, .5), S+1.6, .4, -.3)
S = ST['ricefall']; dd = DU['ricefall']; x = env(crackle(dd+.3, 2400, (2400, 8000), .30, (.0005, .0022)), [(0, 0), (.5, .55), (1.4, 1), (dd-.3, 1), (dd+.3, 0)]); fx(x, S-.2, .20, -.35, .2); fx(np.roll(x[::-1], 777), S-.2, .13, .35, .2)
S = ST['butter']; fx(thud(.8), at('butter', .3, 10/3.), .5); wide(sizzle, DU['butter']-.3, S+.34, .13, dense=650); [fx(clink(.25, .6+.07*i), at('butter', .75+.13*i, 10/3.), .4, rng.uniform(-.6, .6)) for i in range(10)]
S, dd = ST['stock'], DU['stock']; fx(pour(3.3, .7), S+.25, .62, .2); wide(sizzle, 1.2, S+.2, .09); fx(splash(.7), S+4.45, .45); wide(bubbles, dd, S, .07, rate=45, f=(200, 900)); fx(brass(.55, .2), S+dd-1.15, .5, 0, .3); fx(thud(1.), S+dd-1.15, .55)
S, dd = ST['drop'], DU['drop']; wide(sizzle, dd, S, .05); fx(whoosh(.5, .4), S+dd-.6, .25); S, dd = ST['plunge'], DU['plunge']; x = splash(1.2); fx(lp(x, 1800), S-.06, .6); wide(bubbles, dd+.1, S, .13, rate=90, f=(140, 800), sz=(.012, .06)); [fx(soft(lp(sizzle(dd, 1.), 2400)), S, .13, p) for p in (-.6, .6)]; fx(hp(sizzle(.9, 1.), 2500)*np.exp(-tt(.9)*4), S-.03, .35)
S, dd = ST['frying'], DU['frying']; n = int((dd+.1)*SR); calm = np.interp(np.arange(n)/SR, [0, dd*.3, dd*.8, dd+.1], [1, .8, .28, .12]); x = sizzle(dd+.1, 1., 1100); fx(x[:n]*calm[:len(x)], S-.05, .17, -.5, .15); x = sizzle(dd+.1, 1., 1100); fx(x[:n]*calm[:len(x)], S-.05, .17, .5, .15)
S, dd = ST['soup'], DU['soup']; fx(pour(dd*.68, .95, .8), S+.1, .55, .1); fx(splash(.35), S+1.05, .35); [fx(bubbles(.07, 30, (700, 1500), .4), S+dd*.66+.04*i, .35, rng.uniform(-.5, .5)) for i in range(12)]
S, dd = ST['whirl'], DU['whirl']; x = bp(ns(dd), 250, 1500); tq = np.arange(len(x))/SR; sw = (.55+.45*np.sin(2*np.pi*(1.1*tq+.2*tq*tq)))*np.minimum(1, tq/.3)*np.minimum(1, (dd-tq)/.25); fx(x*sw, S, .11, -.5); fx(x*np.roll(sw, 9000), S, .11, .5); fx(pour(dd-.2, .45), S+.1, .30)
for i in range(8): fx(knife(.62, 1.1), at('cucumber', i*B/2, 8/3.), .46, .1)
S, dd = ST['reveal'], DU['reveal']; fx(brass(.35, .5), S+.03, .35, .2, .5); fx(env(hp(ns(2.4), 2400), [(0, 0), (.3, .10), (.9, .07), (2.4, 0)]), S+.1, .8, -.2); fx(crunch(.5, .5, 120, 900, 4000), S+2.35, .25, .2)
S, dd = ST['honey'], DU['honey']; fx(env(bubbles(dd, 18, (160, 420), .25, .4, (.02, .07)), [(0, 0), (.4, 1), (dd-.5, 1), (dd, 0)]), S, .4)
S = ST['thecut']
for i, h in enumerate(shots.CUT): fx(crunch(1.35, .22, 240, 1100, 9000), S+h-.012, 1.15, .05, .22); fx(knife(.95, 0), S+h, .62, 0); fx(crunch(.5, .25, 50, 2500, 9000), S+h+.08, .45, .3)
S = ST['plating']; w = shots.WORDS['plating']; fx(clink(1., .55), S, .45); fx(whoosh(.7, .5), S+.25, .25)
for k in range(6): fx(thud(.45), S+w[1]+.085*k, .38, -.2+.1*k); fx(crunch(.3, .06, 20), S+w[1]+.085*k, .4)
for k in range(7): fx(clink(.16, 1.3), S+w[2]+.11*k, .5, -.5+.05*k)
for k in range(3): fx(crunch(.35, .10, 40, 2500, 9000), S+w[3]+.06*k, .45, .4)
for h, p, f in ((.25, .6, .9), (.45, -.6, .5), (.65, -.5, .8)): fx(clink(.6, f), S+w[3]+h, .42, p, .35)
fx(pour(2., 1.15, .6), at('hero', 1.95, 6.), .42, .15)

# ------------------------------------------------- mix
R_ = lambda w, r=.5: Reverb(room_size=r, damping=.5, wet_level=w, dry_level=1-w*.5, width=1.)
mus = board(bus['gtr'], HighpassFilter(110), HighShelfFilter(5000, 1.5), R_(.14))*.62+board(bus['bass'], LowpassFilter(1100), Compressor(-22, 3, 10, 120))*.60+board(bus['lead'], HighpassFilter(200), R_(.22))*.30+board(bus['harp'], R_(.25))*.42+board(bus['cello'], LowpassFilter(4200), R_(.3, .8))*.8+board(bus['drum'], HighpassFilter(45), R_(.08))*.34
sfx = board(bus['sfx'], HighpassFilter(50), Compressor(-18, 2.2, 3, 80))+board(bus['sfxwet'], Reverb(room_size=.35, damping=.6, wet_level=1., dry_level=0.))*.5
mus *= .54; sfx *= 1.08; duck = 10**(-6.0*talk/20); ducks = 10**(-5.0*talk/20); mix = voice+mus*duck[:, None]+sfx*ducks[:, None]
n = int(SECS*SR)
if os.environ.get('STEMS'):
    on = talk[:n] > .6; r = lambda x, m: 20*np.log10(np.sqrt((x[:n][m]**2).mean())+1e-9); print('while speaking: voice %.1f  music %.1f  cooking %.1f dB | in the gaps: music %.1f  cooking %.1f dB' % (r(voice, on), r(mus*duck[:, None], on), r(sfx*ducks[:, None], on), r(mus, ~on), r(sfx, ~on)))
mix = board(mix, Compressor(-14, 1.6, 20, 200), Limiter(-1.6, 120))[:n]; f = int(.25*SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]; mix *= 10**(float(os.environ.get('TRIM', 0))/20); sf.write(sys.argv[1], mix, SR, subtype='PCM_24'); print('written', round(len(mix)/SR, 2), 's')
