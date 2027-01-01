from kit import *
RED = dict(mat=6, A=H('#b3291a'), B=H('#d4512a'), C=H('#e07a3a'), spec=.12); SAUCE = lambda a='#b3291a', b='#d4512a', c='#e07a3a', sp=.14: dict(mat=6, A=H(a), B=H(b), C=H(c), q=(1., .8, .16, .55), spec=sp)
REDOIL = LIQ('#a8240c', '#e2692a', .36, .12); RAWC, YEL, HALF, GLAZE = H('#ecc4ab'), H('#dca22e'), H('#cf8a34'), H('#a92a16'); PST = dict(mat=19, bump=0.)
V4 = lambda x, y, z: np.array([x, y, z, 1.])
DRY = dict(mat=29, A=H('#8e1f18'), B=H('#4a120f'), bump=1.); SOFT = dict(mat=29, A=H('#c5301f'), B=H('#9a2018'), bump=.45)
def wokk(s, t, y=-.62, kit_=True): s.add(wok()); s.add(wok_ear())
def paste(s, y, R_, h, t, col=('#b8301c', '#98240f', '#dc5a30'), sd=0, wob=.03, c=(0, 0)):
    f = lambda x, z: h*np.clip(1-(x*x+z*z)/R_**2, 0, 1)**.55*(1+.55*(noise(np.stack([x*3.2+sd, z*3.2, 0*x+t*.25], -1))-.5))+wob*np.sin(x*9+t*5)*np.cos(z*8-t*4)*np.clip(1-(x*x+z*z)/R_**2, 0, 1); ed = lambda x, z: f(x, z); m = disc(R_, ed, 60, 120, True); v = m['v']; a = np.arctan2(v[:, 2], v[:, 0]); k = 1+.10*np.sin(a*3+sd)+.06*np.sin(a*7+sd*2+t*.4); v[:, 0] *= k; v[:, 2] *= k; s.add(m, T(c[0], y, c[1]), mat=19, A=H(col[0]), B=H(col[1]), C=tuple(lerp(H(col[0]), H(col[2]), .45)), texs=2.4)
def gasring(s, y=-.60): an = np.linspace(0, 6.283, 22)[:-1]; K.flames(s, np.stack([1.1*np.cos(an), 0*an+y, 1.1*np.sin(an)], -1), .2)
def raw(t, D):
    s = scene('stove', t, low=2.1, y=-.62, rad=3.1); wokk(s, t); pool(s, .66, 1.52, t, [(.4, .3, .2+.35*i, .04) for i in range(9)], .014, **dict(LIQ('#d9543a', '#f0937a', .24, .2))); [LEG(s, T(x, .70+.02*np.sin(t*2+r), z)@R('y', r)@Sc(.66), 1, RAWC, H('#e6b99a'), 0, .2, 2) for x, z, r in ((-.45, -.45, .4), (.45, .35, 3.4))]; [s.add(chilli(), T(x, .71, z)@R('y', r+t*.1)@Sc(.38)) for x, z, r in ((.75, -.55, 1.), (-.75, .55, 2.4), (.05, .85, .2))]
    up = ease_io((t-.9)/.9); M = T(.25, .72+1.15*up, .45)@R('y', -.45)@R('x', .42*up)@Sc(1.15); s.add(spoon(), M); s.add(disc(.30, None, 10, 36), M@T(0, -.02, 0)@Sc(1.2, 1, .85), **LIQ('#d9543a', '#f0937a', .24, .1)); lp_ = (M@V4(0, -.06, .27))[:3]; (t > 1.1) and K.stream(s, lp_, (lp_[0], .68, lp_[2]+.04), .055, .03, t, .01, head=min(1, (t-1.1)/.25), tail=.5*smooth(2, D, t), lumps=.12, **ST('#d0482e', '#f5a58e')); K.boilb(s, t, .69, 1.45, 24, 7, (.98, .80, .70), .05, .7); gasring(s); cam(s, t, D, (.30, .0), (5.4, 4.3), (3.6, 3.0), [(0, .75, 0), (.08, 1.0, .1)], 35, 9, (.1, .9, .4)); return s
def soak(t, D):
    s = scene('stove', t, low=2.2, y=-.36, rad=2.9); s.add(pot(), **K.BRASS); k = smooth(1.3, D-.3, t); lv = .98; pool(s, lv, 1.38, t, [(.5*np.cos(i*2.4), .5*np.sin(i*2.4), .15+.07*i, .04) for i in range(14)], .014, **LIQ(*[('#%02x%02x%02x' % tuple(int(255*v) for v in lerp(a, b, k))) for a, b in ((H('#a9c0b4'), H('#c9573a')), (H('#dfe9e0'), H('#eda080')))], .26, .22)); m = {q: (lerp(DRY[q], SOFT[q], k) if q in 'AB' else DRY[q]) for q in DRY}; m['A'], m['B'] = tuple(m['A']), tuple(m['B']); m['bump'] = 1.-.55*k
    for i in range(16):
        t0 = .10+.07*i; y = pop(t, t0, .32, 3.2); a = i*2.4; r = .18+.195*np.sqrt(i); x, z = r*np.cos(a), r*np.sin(a)
        if y is None: continue
        q = t-t0; an = .15*max(0, q); X, Z = x*np.cos(an)-z*np.sin(an), x*np.sin(an)+z*np.cos(an); M = T(X, lv+.03+(y if q < 0 else .015*np.sin(t*3+i)), Z)@R('y', i*1.9+.2*q)@R('x', max(0, -q)*8+i)@Sc(.46, .46*(.72+.38*k), .46*(.72+.38*k)); s.add(chilli(), M, **m); s.draws[-1]['mesh'] = CH2; s.add(chilli_stem(), M)
    K.boilb(s, t, lv+.03, 1.3, 50, 4, (.95, .93, .86), .06, .85); steam(s, t+2, (0, 1.1, 0), 9, 2.2, .8, .7, a=.36); gasring(s, -.42); cam(s, t, D, (-.3, .22), (4.2, 3.2), (4.4, 3.7), [(0, 1.1, 0), (0, .98, 0)], 35, 8, (0, 1., .3)); return s
CH2 = dict(chilli()); BIGSH = None
def blend(t, D):
    s = K.whirl(t*3.33/D+.1, 10/3.); q = t
    for i in range(5):
        h = -.2+.24*i; u = t-h; r = 1.05*np.exp(-max(0, u)*.55); a = i*2.1+1.+2.4*max(0, u)+.8*max(0, u)**1.6; k = float(np.clip(1-.9*smooth(.9, 2.1, u), 0, 1)); y = .98+max(0, -u)*6; (k > .12 and y < 4) and s.add(shallot(), T(r*np.cos(a), y, -r*np.sin(a))@R('y', a)@R('z', 1.3)@Sc(.95*k))
    return s
def rub(t, D):
    s = scene('table', t, rad=3.); board_at(s, .1); k = smooth(.25, D-.25, t); cfg = [((-.25, .46, -.45), .25, .9, 0.), ((.15, .46, .62), 3.35, .86, .18)]
    for (x, y, z), r, sc, lag in cfg: LEG(s, T(x, y, z)@R('y', r)@Sc(sc), float(np.clip(k*1.25-lag, 0, 1)), RAWC, YEL, 0, .05, 2)
    px = -1.1+2.2*ease_io(t/(D*.9)); PW = dict(mat=28, A=H('#e2a828'), B=H('#cc8c1a')); shower(s, t, -.2, D-.1, (0, 4.2, 0), (0, .62, 0), 900, .019, .95, settle=False, **PW); shower(s, t, .35, D*.6, (.1, 4.2, .2), (0, .62, .1), 320, .017, .9, settle=False, sd=6, mat=28, A=H('#ffffff'), B=H('#f4f0e6')); heap(s, (-1.55, .13, .95), .32, .10, 3, **dict(PW, bump=.6)); heap(s, (1.55, .13, -.85), .28, .09, 5, mat=28, A=H('#ffffff'), B=H('#f0ece2'), bump=.5); cam(s, t, D, (-.28, .12), (4.6, 3.9), (3.9, 3.3), (0, .5, .05), 35, 8, (0, .7, .4)); return s
def halffry(t, D):
    def f(tt, d):
        old = K.disc; K.disc = lambda r, *a, **k: disc(1.51 if r == 1.66 else r, *a, **k); so, fr = K.SOY, K.FRY; K.SOY, K.FRY = YEL, HALF; od = K.leg_at.__defaults__; K.leg_at.__defaults__ = (1, 1, 0, 1, YEL, HALF); oc = K.leg_at
        K.leg_at = lambda s, M, x=1, crisp=1, glaze=0, ax=1, a=YEL, b=HALF, **k: oc(s, M, x, .55, .12, ax, YEL, HALF, **k)
        try: return K.frying(tt, d)
        finally: K.disc = old; K.leg_at = oc; oc.__defaults__ = od; K.SOY, K.FRY = so, fr
    return M2.stoved(f, -.62)(t*3.33/D, 10/3.)
def pasteshot(t, D):
    s = scene('stove', t, low=2.1, y=-.62, rad=3.1); wokk(s, t); k = ease_out((t-.35)/1.6, 2); ab = smooth(P('paste', 1)-.1, D, t); pool(s, .50, 1.33, t, [], .010, **K.OIL); q = t-.35; M = T(.15, 2.5-.55*ease_io(t/.5)+1.9*ease_io((t-1.3)/.7), .0)@R('y', .5)@R('z', 1.25*ease_io((t-.05)/.5)); (t < 2.) and s.add(bowl(), M@Sc(.72, .62, .72)@T(0, -.6, 0))
    if q < 0: s.add(ellipsoid(.45, .28, .42, 18, 24), T(-.15, .55+6*(-q)*1.1, 0), mat=19, A=H('#c43420'), B=H('#a32812'), C=H('#e06a3a')) if q > -.35 else None
    else: paste(s, .49, .35+.74*k+.08*ab, .30-.12*k, t, sd=1); K.drops(s, t, .35, (-.1, .55, 0), 26, 1.9, 2.4, .05, 3, floor=.42, **ST('#a3260f', '#e8683a'))
    rb = .35+.98*k; K.boilb(s, t, .53, 1.30, 80, 6, (1., .84, .56), .05, .95, hole=min(1.12, rb*.85)); steam(s, t+1, (0, .6, 0), 8, 2., .9, .7, a=.4*smooth(.3, .9, t)); gasring(s); cam(s, t, D, (-.25, .20), (4.7, 3.7), (4.1, 3.6), [(0, .8, 0), (0, .5, 0)], 35, 8, (0, .6, .3)); return s
def wait_(t, D):
    s = scene('stove', t, low=2.1, y=-.62, rad=3.1); wokk(s, t); k = t/D; paste(s, .51, 1.17-.04*k, .17, t, ('#b8301c', '#9c2812', '#dc5a30'), 1, .05); g = K.rnd(12); n = 26; p = g.random((n, 4)); per = .6+.7*p[:, 3]; cy = t/per+p[:, 2]; c = np.floor(cy); lf = cy-c
    for i in range(n): an = (p[i, 0]+c[i]*.377) % 1*6.283; r = .98*np.sqrt((p[i, 1]+c[i]*.617) % 1); a = np.sin(np.pi*min(1, lf[i]*1.15)) if lf[i] < .87 else 0; (a > .08) and s.add(ellipsoid(.11, .10, .11, 9, 12), T(r*np.cos(an), .62, r*np.sin(an))@Sc(a*(1-.35*k)), mat=11, A=H('#c43a22'), B=H('#a92c16'), spec=.3)
    stir(s, t, (0, .58, 0), .62, 2.1, sc=1.1); steam(s, t+3, (0, .7, 0), 20, 2.8, 1.05, .95, a=.62*(1-.55*k)); gasring(s); cam(s, t, D, (-.45, .30), (4.5, 3.3), (3.6, 3.0), [(0, .75, 0), (0, .55, 0)], 35, 9, (0, .6, .5)); return s
def split(t, D):
    s = scene('stove', t, low=2.1, y=-.62, rad=3.); wokk(s, t); k = smooth(.1, 2.7, t); ro = .70+.65*smooth(0., 1.7, t); pool(s, .52, ro, t, [], .006, **REDOIL); col = [('#%02x%02x%02x' % tuple(int(255*v) for v in lerp(H(a), H(b), k))) for a, b in (('#b8301c', '#8e1e10'), ('#9c2812', '#6c150c'), ('#dc5a30', '#b8401f'))]; paste(s, .50, 1.15-.33*k, .17+.10*k, t, col, 1, .02, (-.08*k, -.05*k)); g = K.rnd(15)
    for i in range(46): a, r, z = g.random()*6.283, .98+.30*g.random(), g.random(); kk = float(np.clip(k*1.5-z*.5, 0, 1))*smooth(r*.98+.04, r*.98+.12, ro); (kk > .05) and s.add(ellipsoid(.085, .02, .085, 8, 14), T(r*np.cos(a)*.98, .528, r*np.sin(a)*.98)@Sc((.25+.65*z)*kk), **dict(LIQ('#c83c16', '#ee8a40', .36, .05)))
    for i in range(10): a = g.random()*6.283; r = .6*g.random()**.5; ph = (t*.5+g.random()) % 1; s.add(ellipsoid(.05, .015, .05, 8, 12), T(r*np.cos(a), .68-.06*ph, r*np.sin(a))@Sc(k*np.sin(np.pi*ph)*1.5+.01), **dict(LIQ('#d8481a', '#f29a4a', .36, .05)))
    sp_ = ease_io((t-.2)/.8); off = .9*ease_io((t-P('split', 1)+.2)/.7); s.add(spoon(), T(.25-.55*np.cos(t*1.2)*(1-off)+.3*off, .55+1.9*off, .25)@R('y', -.45)@R('z', .75)@Sc(1.1)); K.boilb(s, t, .54, max(.96, min(1.26, ro-.06)), 30, 8, (1., .70, .40), .035, .8*k*(ro > 1.05), hole=.95); steam(s, t, (0, .7, 0), 6, 2., .8, .6, a=.20); gasring(s); cam(s, t, D, (.15, -.25), (3.9, 3.0), (3.7, 2.8), [(0, .55, 0), (.18, .46, .25)], 34, 9, (.2, .5, .75)); return s
def tomato(t, D):
    s = scene('stove', t, low=2.1, y=-.62, rad=3.); wokk(s, t); m = smooth(1.0, D, t); pool(s, .52, 1.34, t, [], .006, **REDOIL); paste(s, .51, .86+.24*m, .24-.05*m, t, ('#9a2212', '#74180d', '#c04822'), 1, .02); y = pop(t, .30, .30, 3.); rr = .36+.35*smooth(.5, 1.6, t)
    (y is not None) and s.add(ellipsoid(.42, .22, .38, 18, 24), T(-.18, .66+y-.16*m, .12)@Sc(rr/.36*(1-.1*m), 1-.75*m, rr/.36), mat=19, A=H('#d2301c'), B=H('#bd2413'), C=H('#ea5a34')); h = P('tomato', 1)+.05; shower(s, t, h, D-h-.3, (.35, 4., .1), (.30, .62, .15), 520, .017, .24, sd=8, mat=28, A=H('#ffffff'), B=H('#f3efe6')) if t < D-.05 else None
    (t > 1.0) and stir(s, t, (0, .60+1.3*(1-ease_io((t-1.)/.5)), 0), .60, 2.3, sc=1.1); K.boilb(s, t, .54, 1.28, 26, 8, (1., .70, .40), .04, .8, hole=1.); steam(s, t, (0, .7, 0), 6, 2., .8, .6, a=.22); gasring(s); cam(s, t, D, (-.2, .22), (4.2, 3.5), (4.2, 3.6), [(0, .8, 0), (0, .55, 0)], 35, 8, (0, .6, .3)); return s
LG = [(-.50, -.52, .35), (.52, -.35, 2.3), (-.15, .58, 3.5)]
def back(t, D):
    s = scene('stove', t, low=2.1, y=-.62, rad=3.1); wokk(s, t); k = smooth(P('back', 1)-.2, D+.2, t); pool(s, .56, 1.41, t, [(x, z, .15+.28*i, .07) for i, (x, z, _) in enumerate(LG)], .012, **SAUCE('#a82414', '#cc4a26', '#dd6c34', .16))
    for i, (x, z, r) in enumerate(LG): y = pop(t, .22+.28*i, .30, 2.8); (y is not None) and LEG(s, T(x, .66+y+.02*np.sin(t*3+i), z)@R('y', r+.06*t)@Sc(.68), float(np.clip(.15+1.1*k-.1*i, 0, 1))*(t > .22+.28*i), HALF, GLAZE, .6, .9, 2)
    for i in range(3): K.drops(s, t, .22+.28*i, (LG[i][0], .6, LG[i][1]), 12, 1.3, 1.8, .035, 20+i, floor=.56, **ST('#8c1c0e', '#d8582c'))
    K.boilb(s, t, .59, 1.42, 44, 9, (1., .68, .46), .05, .85); steam(s, t+2, (0, .8, 0), 8, 2., .9, .7, a=.30); gasring(s); cam(s, t, D, (.25, -.15), (4.9, 4.0), (4.3, 3.9), [(0, .9, 0), (0, .62, 0)], 35, 8, (0, .7, .3)); return s
def hug(t, D):
    s = scene('stove', t, low=2.1, y=-.62, rad=3.); wokk(s, t); pool(s, .52, 1.35, t, [], .006, **SAUCE('#98200f', '#b83c1e', '#cf5a2a', .18)); f = .35+.65*smooth(.1, D-.3, t); LEG(s, T(-.25, .76, -.52)@R('y', .5)@Sc(.80), 1, HALF, GLAZE, .55, 1., 2); LEG(s, T(.0, .78, .22)@R('y', .25)@Sc(.92), f, HALF, GLAZE, .55, 1., 2); sx = -.25+.55*t/D; M = T(sx, 1.72, .20)@R('y', -.5)@R('x', .55)@Sc(1.15); s.add(spoon(), M); s.add(disc(.30, None, 10, 36), M@T(0, -.02, 0)@Sc(1.2, 1, .85), **SAUCE('#98200f', '#b83c1e', '#cf5a2a', .18)); lp_ = (M@V4(0, -.06, .27))[:3]; K.stream(s, lp_, (lp_[0], 1.06, lp_[2]-.05), .085, .060, t*.35, .006, head=min(1, t/.2+.5), lumps=.025, **ST('#7e180b', '#cc4522')); cam(s, t, D, (-.1, .12), (3.9, 3.4), (2.4, 2.2), (0, .92, .1), 33, 10, (0, .95, .5)); return s
def hero(t, D):
    s = scene('table', t, rad=3.4); K.banana(s, -.012); s.add(plate(), T(0, .06, 0)); s.add(disc(1.50, lambda x, z: .03*np.sqrt(np.clip(1-(x*x+z*z)/2.25, 0, 1)), 40, 100), T(0, .215, 0), **SAUCE('#98200f', '#b83c1e', '#cf5a2a', .2)); [LEG(s, T(x, y, z)@R('y', r)@R('z', tz)@Sc(.80), 1, HALF, GLAZE, .5, 1., 2) for x, y, z, r, tz in ((-.45, .56, -.35, .55, 0), (.35, .55, .42, .15, 0), (.25, .98, -.18, 2.7, .12))]
    for i, (x, y, z, rx, rz, q) in enumerate([(-.55, .98, .05, .3, .2, .34), (.15, 1.36, .02, .25, -.3, .30), (.75, .92, .50, .5, .3, .28), (-.95, .36, .75, .1, 0, .32), (.95, .32, -.75, .1, .1, .30)]): s.add(ring(), T(x, y, z)@R('x', rx)@R('z', rz)@Sc(q, .07, q), mat=14, A=H('#f1e6ec'), B=H('#e3cfdc'), C=H('#a8588a'), spec=.3)
    g = K.rnd(8).random((16, 3)); s.add(chive(), inst_=inst([T(-.2+1.5*(a-.5), .80+.45*np.exp(-((a-.5)**2+(b-.5)**2)*9), 1.1*(b-.5)+.1)@R('y', c*6)@Sc(.5, .9, .9) for a, b, c in g]), A=H('#6f9a4a'), spec=.2); sub = Scene(); K.ricedome(sub, (0, 0, 0)); sub.add(bowl(), T(0, .0, 0)@Sc(.80, .42, .80)); place(s, sub, T(-1.75, .02, -1.75)@Sc(1.0)); [s.add(d_, M_) for d_, M_ in ()]
    steam(s, t+3, (0, 1.1, 0), 9, 2., .7, .6, a=.34); cam(s, t, D, (-.55, .30), (7.2, 5.0), (3.9, 2.6), [(0, .5, 0), (.05, .68, .1)], 34, 10, (0, .8, .6)); return s
SHOT = dict(raw=raw, soak=soak, blend=blend, rub=rub, halffry=halffry, paste=pasteshot, wait=wait_, split=split, tomato=tomato, back=back, hug=hug, hero=hero)
