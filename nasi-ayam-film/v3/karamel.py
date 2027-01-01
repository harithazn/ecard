from kit import *
CUS, CAR = H('#f0cf86'), H('#a34f14'); AMB = LIQ('#9a4512', '#c8752c', .30, .10); TOPA = LIQ('#a34f14', '#bf6a24', .13, .08)
V4 = lambda x, y, z: np.array([x, y, z, 1.])
STEEL = dict(mat=3, A=H('#c6c9c5'), q=(0, 0, 0, 0))
def CUST(h=0.): return dict(mat=23, A=CUS, B=CAR, q=(h, .80, 0, 0), bump=.9 if h else 0.)
def puddle(s, R_, t, y=.13): pool(s, y, R_, t, (), .003, **AMB)
def onplate(s, t, R_=1.55): s.add(plate(), T(0, .0, 0)); puddle(s, R_, t)
def sponge(t, D):
    s = scene('table', t, rad=3.); onplate(s, t, 1.45); hits = [.7, 1.5, P('sponge', 1)+.55, P('sponge', 1)+1.35, P('sponge', 1)+2.05]; c = max([np.exp(-((t-h)/.16)**2) for h in hits]); M = T(0, .13, 0)@Sc(1+.10*c, 1-.34*c, 1+.10*c); s.add(pudding_open(), M, **CUST(1.)); s.add(spoon(), T(-.35, 1.34-.33*c+.10*(1-c), -.15)@R('y', -.5)@R('z', .10)@R('x', np.pi)@Sc(1.05))
    for h in hits: K.drops(s, t, h, (0, .35, .55), 7, 1.1, .8, .03, int(h*10), floor=.12, **ST('#8f3f0e', '#d98a34'))
    cam(s, t, D, (-.15, .18), (6.0, 4.6), (2.9, 2.3), [(0, .7, 0), (0, .55, .1)], 34, 9, (0, .5, .4)); return s
def panset(s, t): s.add(wok(), T(0, 0, 0)); s.add(wok_ear())
def sugar(t, D):
    s = scene('stove', t, low=2.1, y=-.62, rad=3.); panset(s, t); k = smooth(0, D*.55, t); SU = dict(mat=28, A=H('#fbf8f0'), B=H('#efe9dc'), bump=.8); heap(s, (0, .10, 0), .35+.85*k, .18+.50*k, 2, **SU); shower(s, t, -.3, D*.62, (.1, 4.4, 0), (0, .5+.3*k, 0), 2200, .016, .22, settle=False, g=9., **dict(SU, bump=0.))
    m = smooth(D*.55, D+.2, t); (m > 0) and s.add(disc(.5+.85*m, lambda x, z: .004*np.sin(x*20), 30, 80), T(0, .20, 0), mat=22, q=(.10+.35*m, 0, 0, 0)); cam(s, t, D, (.35, -.1), (4.6, 3.9), (3.9, 3.5), [(0, .9, 0), (0, .45, 0)], 35, 9, (0, .5, .3)); an = np.linspace(0, 6.283, 22)[:-1]; K.flames(s, np.stack([1.1*np.cos(an), 0*an-.60, 1.1*np.sin(an)], -1), .2); return s
def amber(t, D):
    s = scene('stove', t, low=2.1, y=-.62, rad=3.); panset(s, t); k = smooth(-.4, D-.3, t); s.add(disc(1.28, K.ripple(t, [], .010), 50, 110, True), T(0, .36, 0), mat=22, q=(.30+.70*k, 0, 0, 0)); K.boilb(s, t, .39, 1.15, 70, 3, (1., .80, .45), .055, .9); stir(s, t, (0, .44, 0), .55, 2.2, sc=1.05); steam(s, t+2, (0, .6, 0), 7, 2., .8, .6, a=.32); cam(s, t, D, (-.25, .2), (3.4, 2.9), (4.9, 4.1), (0, .40, 0), 35, 7); return s
def coat(t, D):
    s = scene('table', t, rad=3.); s.add(mould(), Sc(1.15), **STEEL); R_ = .15+.90*smooth(.2, D*.55, t); pool(s, .085, R_, t, (), .004, **AMB); e = smooth(D*.45, D*.62, t); K.stream(s, (.9, 3.9, -.5), (.1, .10, .05), .095, .055, t*.7, .02, head=min(1, t/.25+.2), tail=e, lumps=.05, **ST('#7d340b', '#e29a40')); q = ease_io((t-D*.58)/(D*.3)); u = np.sin((t-D*.58)*5)*(t > D*.58)*np.exp(-(t-D*.58)*1.2); s.add(wok(), T(2.15, 3.5+1.6*q, -1.1)@R('z', 1.05)@Sc(.72)@T(0, -.4, 0)) if q < .95 else None
    cam(s, t, D, (-.1, .30), (4.4, 3.2), (4.4, 3.5), [(0, .8, 0), (0, .35, 0)], 35, 8, (0, .3, .2)); return s
def shells(s, t, t0, x, z):
    q = t-t0
    if -.45 < q < .5: o = .35*ease_out((q+.10)/.3); y = 2.1+.9*ease_io((q-.1)/.4); [s.add(eggcup(), T(x+sg*(.02+o), y, z)@R('z', sg*(.15+1.6*o)+(np.pi if sg < 0 else 0)*0)@R('z', sg*np.pi/2)@Sc(.95), A=H('#dcb08c'), spec=.25) for sg in (1, -1)]
YOLK = dict(mat=11, A=H('#eda32a'), B=H('#e2901c'), spec=.4); WHITE = LIQ('#e9dfae', '#f8f3d8', .30, .10)
def eggs(t, D):
    s = scene('table', t, rad=2.9); bowl_at(s, sc=1.55); pos = [(-.45, .30), (.42, .35), (.02, -.45), (-.62, -.30), (.62, -.22)]; ts = [.15+.30*i for i in range(5)]; n = sum(smooth(a, a+.3, t) for a in ts); mx = smooth(P('eggs', 1)+.1, D+.3, t); pool(s, .40+.045*n, .55+.16*n+.1*mx, t, [(x, z, a, .03) for (x, z), a in zip(pos, ts)], .006, **(WHITE if mx <= 0 else swirl(H('#f2e6b4'), H('#eda32a'), H('#f0c763'), mx, 1.0, .28)))
    for i, ((x, z), a) in enumerate(zip(pos, ts)):
        shells(s, t, a-.12, x, z); q = t-a; y = .50+.045*n+(6.*(-q)*(1+.0) if q < 0 else -.04*np.exp(-q*5)*np.sin(q*16)); sq = 1-.25*np.exp(-max(0, q)*6)*(q > 0); an = np.arctan2(z, x)-2.2*max(0, t-P('eggs', 1)); rr = np.hypot(x, z); (-.28 < q and mx < .85) and s.add(ellipsoid(.27, .17, .27, 16, 22), T(rr*np.cos(an), y-.16*mx, rr*np.sin(an))@Sc(1/sq, sq*(1-.5*mx), 1/sq), **YOLK)
    (t > P('eggs', 1)-.2) and stir(s, t, (0, .52+1.5*(1-ease_io((t-P('eggs', 1)+.2)/.4)), 0), .55, 2.2); cam(s, t, D, (.25, -.15), (4.0, 3.3), (4.5, 3.9), [(0, .85, 0), (0, .5, 0)], 35, 7, (0, .6, .2)); return s
def whisked(t, D): # beaten hard, so the top fills with froth
    s = scene('table', t, rad=2.9); bowl_at(s, sc=1.55); pool(s, .68, 1.34, t, [(.5*np.cos(i*2.4), .5*np.sin(i*2.4), -.2+.09*i, .07) for i in range(20)], .03, **swirl(H('#f2e6b4'), H('#eda32a'), H('#f0c763'), .9, 2.6, .28)); stir(s, t, (0, .74, 0), .58, 13., sc=1.1); K.boilb(s, t, .73, 1.25, int(40+190*smooth(-.2, 1.1, t)), 4, (1., .95, .78), .085, 1.)
    for i in range(7): K.drops(s, t, .05+.17*i, (.5*np.cos(i*2.1), .7, .5*np.sin(i*2.1)), 7, 1.3, 1.9, .035, 60+i, floor=.68, **ST('#e0ab45', '#f8e0a0'))
    cam(s, t, D, (.15, -.1), (3.6, 3.1), (4.2, 3.8), (0, .68, 0), 35, 7); K.shake(s, t, [.1*i for i in range(14)], .006); return s
def why(t, D): # inside the custard: trapped air swelling in the heat, then the holes it leaves
    cutin = 1.28
    if t < cutin: return whisked(t, cutin)
    s = Scene(); M2.mood(s); s.own = True; s.gobo = 0.; s.keyCol, s.amb = (.52, .44, .28), (.66, .56, .38); s.bg = H('#e7bf6c'); s.fog = (s.bg, 5., 11.); s.sctr = V(0, 0, 0); k = P('why', 1)+.25; f = smooth(k, k+.9, t); g = K.rnd(31); n = 130; p = g.random((n, 5)); gr = smooth(cutin-.2, k, t); x = (p[:, 0]-.5)*4.2; y = ((p[:, 1]+(.10+.16*p[:, 3])*(t-cutin)) % 1-.5)*5.8; z = -p[:, 2]*3.2; r = (.07+.30*p[:, 4]**2.2*gr+.03*gr)*(1+.05*np.sin(t*6+p[:, 0]*20))
    if f < .98: s.fxadd(np.stack([x+.03*np.sin(t*2+p[:, 1]*9), y, z], -1), 3, r, None, 0, p[:, 0], (1., .90, .62), 1-f)
    s.add(box(6, 8, .4, .02), T(0, 0, -4.2), A=H('#e7bf6c'), spec=0.)
    if f > 0: s.add(pudding_open(), T(0, -.95, 0)@R('y', .25*(1-f))@Sc(1.55+.0*f, 1.75, 1.55)@T(0, .0, 2.2*(1-f)-.4), **CUST(1.)); s.add(plate(), T(0, -1.10, -.6)@Sc(1.35))
    cam(s, t, D, (-.10, .10), (5.6, 4.6), (.3, .9), (0, .0, -.4), 36, 5); return s
def milk(t, D):
    s = scene('table', t, rad=2.9); bowl_at(s, sc=1.55); k = smooth(.1, D-.2, t); lv = .48+.34*k; pool(s, lv, 1.18+.24*k, t, [(.2, .05, .1+.2*i, .035) for i in range(int(D/.2))], .010, **swirl(H('#eeb645'), H('#fbf4e0'), H('#f6e0a6'), k, 1.5, .26)); K.stream(s, (.55, 4.5, -.3), (.2, lv, .05), .11, .07, t, .03, head=min(1, t/.25+.1), tail=smooth(D*.68, D*.85, t), lumps=.05, **ST('#e6dcc0', '#fffaf0')); [K.drops(s, t, .3+.28*i, (.2, lv, .05), 8, .9, 1.4, .026, 40+i, floor=lv, **ST('#e6dcc0', '#fffaf0')) for i in range(6)]
    (t > D*.42) and shower(s, t, D*.45, D*.35, (-.55, 3.6, .3), (-.45, lv, .25), 420, .016, .16, settle=False, sd=5, mat=28, A=H('#ffffff'), B=H('#f2eee4')); stir(s, t, (-.1, lv+.06, .1), .66, 2.5); cam(s, t, D, (-.3, .2), (4.1, 3.4), (4.3, 3.8), [(0, .9, 0), (0, .68, 0)], 35, 8, (0, .7, .3)); return s
def sieveshot(t, D):
    s = scene('table', t, rad=3.); s.add(pot(), T(0, -.02, 0)@Sc(.86), **K.BRASS); lv = .42+.38*smooth(.3, D, t); BC = swirl(H('#f6e0a6'), H('#f0d28c'), H('#f6e0a6'), 1., .6, .26); pool(s, lv, 1.12, t, [(.3*np.cos(i*2.4), .3*np.sin(i*2.4), .3+.12*i, .03) for i in range(int(D/.12))], .008, **BC); sv = T(0, 1.72+.03*np.sin(t*7), 0)@R('y', -.45); s.add(sieve(), sv, mat=3, A=H('#aeb2ae'), q=(0, 0, 0, 0)); e = smooth(D*.62, D*.78, t); K.stream(s, (.35, 4.6, -.3), (.05, 1.42, .0), .13, .085, t, .025, head=min(1, t/.25+.15), tail=e, lumps=.04, **ST('#dcb55e', '#fbe9b4'))
    lvl = smooth(.2, .7, t)*(1-.8*smooth(D*.7, D, t)); (lvl > .05) and s.add(disc(.62*lvl, None, 16, 40), sv@T(0, -.48+.10*lvl, 0), **BC)
    for i in range(9): a = i*2.4; r = .10+.055*i; x, z = r*np.cos(a), r*np.sin(a); (lvl > .1) and K.stream(s, (x, 1.72-.62*np.sqrt(max(0, 1-(r/.95)**2)), z), (x, lv, z), .030*(.5+.5*lvl), .020, t+i, .004, tail=(.6 if t > D*.85 else None), lumps=.10, **ST('#dcb55e', '#fbe9b4'))
    g = K.rnd(44)
    for i in range(9): a, r = g.random()*6.283, .42*np.sqrt(g.random()); (t > .5+.1*i) and s.add(ellipsoid(.075, .04, .055, 8, 9), sv@T(r*np.cos(a), -.56+.35*r*r, r*np.sin(a))@R('y', i), mat=19, A=H('#f7efd6'), B=H('#efe0b4'), C=H('#fffaf0'))
    cam(s, t, D, (-.35, .15), (5.4, 4.5), (2.9, 3.0), [(0, 1.5, 0), (0, 1.35, 0)], 34, 10, (0, 1.5, .5)); return s
def fill(t, D):
    s = scene('table', t, rad=3.); s.add(mould(), Sc(1.15), **STEEL); k = ease_io((t+.1)/(D-.1)); lv = .10+.82*k; pool(s, .085, 1.05, t, **AMB); (k > .03) and pool(s, lv, (.98+.20*k)*min(1, .35+k*4)*1.06, t, [(.1, .05, .1+.15*i, .03) for i in range(int(D/.15))], .007, **swirl(H('#f6e0a6'), H('#e0a850'), H('#f6e0a6'), min(1, k*2.2), .9, .26)); K.stream(s, (.5, 4.3, -.3), (.1, lv, .05), .12, .075, t, .03, head=min(1, t/.2+.3), tail=smooth(D*.8, D, t), lumps=.05, **ST('#dcb55e', '#fbe9b4')); cam(s, t, D, (.25, -.1), (4.0, 3.3), (4.3, 3.7), [(0, .8, 0), (0, .6, 0)], 35, 8, (0, .7, .3)); return s
def steamshot(t, D):
    s = scene('stove', t, low=2.2, y=-.36, rad=3.); s.add(pot(), T(0, 0, 0)@Sc(1.12), **K.BRASS); wild = smooth(P('steam', 1)+.1, P('steam', 1)+.9, t); WT = LIQ('#a9c4bd', '#dcebe4', .34, .3); pool(s, .62, 1.5, t, [], .010+.035*wild, **WT); M = T(0, .46+.03*wild*np.sin(t*23), 0)@R('z', .03*wild*np.sin(t*17))@Sc(.92); s.add(mould(), M, **STEEL); s.add(disc(1.08, None, 20, 60), M@T(0, .93, 0), **CUST(.0) if wild < .5 else CUST(.9)); K.boilb(s, t, .66, 1.45, int(26+110*wild), 5, (.92, .97, .95), .05+.07*wild, .9, hole=1.02)
    for i in range(int(10*wild)): K.drops(s, t, P('steam', 1)+.4+.16*i, (1.2*np.cos(i*2.4), .7, 1.2*np.sin(i*2.4)), 6, .7, 2., .035, 70+i, **ST('#a9c4bd', '#eef6f2'))
    steam(s, t+3, (0, 1.2, 0), int(9+9*wild), 2.4, .9, .75, a=.32+.2*wild); an = np.linspace(0, 6.283, 22)[:-1]; K.flames(s, np.stack([1.15*np.cos(an), 0*an-.42, 1.15*np.sin(an)], -1), .2); cam(s, t, D, (-.25, .22), (4.6, 3.9), (4.1, 3.5), (0, .95, 0), 35, 8, (0, 1.2, .3)); return s
def cool(t, D):
    s = scene('table', t, rad=3.); s.L = nrm(V(-.75+1.15*t/D, .72, .30)); m = smooth(D*.45, D, t); s.add(mould(), Sc(1.15), **STEEL); s.add(disc(1.245, lambda x, z: -.02*np.exp(-((np.hypot(x, z)-1.2)/.1)**2), 30, 80), T(0, .98, 0), **CUST(0.)); (m > 0) and [s.add(ellipsoid(.07, .02, .05, 8, 10), T(1.17*np.cos(a), .995, 1.17*np.sin(a))@R('y', -a+1.57)@Sc(m*(1.5+np.sin(a*5)), 1, m), **AMB) for a in np.linspace(0, 6.283, 22)]
    s.add(plane(2.9, 2.9), T(0, .003, 0)@R('y', .5), mat=13, A=H('#4f8078'), B=H('#ead9b0'), q=(.55, 0, 0, 0)); s.add(spoon(), T(2., .12, .9)@R('y', -.9)); steam(s, t+2, (0, 1.05, 0), 9, 1.8, .7, .6, a=.5*(1-smooth(.2, D*.75, t))); cam(s, t, D, (-.5, .30), (5.2, 4.5), (3.2, 2.9), (0, .55, 0), 34, 9, (0, .9, .6)); return s
def flip(t, D):
    s = scene('table', t, rad=3.4); a = .0; f0 = D-1.42; pl = ease_in(np.clip(t/.55, 0, 1), 1.8); f = ease_io((t-f0)/.62); up = np.sin(np.pi*np.clip((t-f0+.25)/1.15, 0, 1)); hit = f0+.9; sh = .05*np.exp(-(t-hit)*9)*np.sin((t-hit)*40) if t > hit else 0; breath = .03*np.sin((t-.7)*5)*(.6 < t < f0)
    C = T(0, .58+1.25*up+breath+sh, 0)@R('x', np.pi*f)@T(0, -.58, 0); s.add(mould(), C@Sc(1.15), **STEEL); (pl < 1 or t < f0) and s.add(disc(1.245, None, 20, 60), C@T(0, .98, 0), **CUST(0.)); s.add(plate(), C@T(0, 1.18+2.8*(1-pl)+.33, 0)@R('x', np.pi)@T(0, .33-.16, 0)@Sc(1, 1, 1)); cam(s, t, D, (-.2, .1), (7.6, 6.6), (3.1, 2.8), [(0, .95, 0), (0, .85, 0)], 35, 8, (0, .8, .6)); return s
def wob(q, amp=.16): return amp*np.exp(-q*1.5)*np.sin(q*15.), .6*amp*np.exp(-q*1.5)*np.cos(q*13.)
def turned(s, t, sx=0., sz=0., sq=1., R_=1.6, drip=1.): onplate(s, t, R_); s.add(pudding_mesh(sx, sz, sq), T(0, .13, 0)@Sc(1.0), **CUST(0.)); s.add(disc(.93, lambda x, z: .034*np.clip(1-(x*x+z*z)/.865, 0, 1)**.6+.002*np.sin(x*9+t*2), 30, 90, True), T(sx, .13+.872*sq, sz), **TOPA)
def drips(s, t, k, sx=0., sz=0.):
    for i in range(13):
        a = i*.4833+.1; L = np.clip(k*(1.1+.5*np.sin(i*2.7))-.1*(i % 3), 0, 1)
        if L > .05: y = np.linspace(.84, .84-.83*L, 14); r = .975+.125*(1-y/.9); w = (y/.9)**1.6; s.add(tube(np.stack([r*np.cos(a)+sx*w, .13+y, r*np.sin(a)+sz*w], -1), np.linspace(.10, .055, 14)+.035*np.exp(-((np.arange(14)-12)/1.4)**2), 12, dyn=True, flat=.42, up=(np.cos(a), 0, np.sin(a))), **dict(TOPA, shadow=False))
def wobble(t, D):
    s = scene('table', t, rad=3.2); l = ease_io((t-.05)/.55); q = max(0, t-.38); sx, sz = wob(q, .17) if t > .38 else (0, 0); q2 = t-1.15; sx += .10*np.exp(-q2*2)*np.sin(q2*15) if q2 > 0 else 0; turned(s, t, sx, sz, 1-.05*np.exp(-q*3)*np.sin(q*18)*(t > .38), .95+.70*smooth(.3, D, t)); drips(s, t, smooth(.2, D*.8, t), sx, sz); (l < .97) and s.add(mould(), T(.0, 1.24+3.2*l, 0)@R('z', .25*l)@R('x', np.pi)@Sc(1.15), **STEEL); cam(s, t, D, (-.25, .15), (5.8, 4.8), (2.5, 2.2), [(0, .85, 0), (0, .6, 0)], 34, 9, (0, .6, .8)); return s
def spoonshot(t, D):
    s = scene('table', t, rad=3.); k = ease_io((t-.25)/.55); up = ease_io((t-.85)/1.0); onplate(s, t, 1.62); s.add(pudding_open(), T(0, .13, 0), **CUST(0.)); wv = .03*np.sin(t*14)*np.exp(-max(0, t-.8)*2)*(t > .8); M = T(.12*up, .13+1.0*up, .0+.45*up)@T(0, 0, .6)@R('y', -.95*up)@T(0, 0, -.6)@R('z', wv); s.add(pudding_wedge(), M@Sc(1-.0*up), **CUST(0.)); s.add(spoon(), T(.05+.12*up, 1.6-1.42*k+1.0*up, .62+.45*up)@R('y', -.55)@R('z', .18*(1-k)+.03)@Sc(1.35)); (up > .3) and K.drops(s, t, 1.3, (0, .9, 1.1), 4, .2, .1, .035, 7, floor=.14, **ST('#8f3f0e', '#d98a34')); cam(s, t, D, (.25, .05), (5.6, 5.0), (2.6, 2.4), [(0, .6, 0), (0, .95, .1)], 34, 9, (0, .6, .5)); return s
def hero(t, D):
    s = scene('table', t, rad=3.3); K.banana(s, -.012); wx, wz = .035*np.sin(t*9)*np.exp(-(t % 1.6)*1.8), .0; turned(s, t, wx, wz, 1., 1.62); drips(s, t, .9, wx, wz); s.add(mould(), T(-1.9, 0, -1.9)@Sc(.7), **STEEL); s.add(ellipsoid(.36, .27, .27, 18, 24), T(1.75, .25, -1.35)@R('y', .6), A=H('#dcb08c'), spec=.2); s.add(ellipsoid(.35, .27, .27, 18, 24), T(2.25, .25, -.75)@R('y', 2.), A=H('#e4bf9e'), spec=.2); s.add(spoon(), T(1.5, .12, 1.75)@R('y', -.35)); cam(s, t, D, (-.6, .28), (7.0, 5.0), (3.6, 2.4), [(0, .45, 0), (0, .62, .1)], 34, 10, (0, .6, .8)); return s
SHOT = dict(sponge=sponge, sugar=sugar, amber=amber, coat=coat, eggs=eggs, why=why, milk=milk, sieve=sieveshot, fill=fill, steam=steamshot, cool=cool, flip=flip, wobble=wobble, spoon=spoonshot, hero=hero)
