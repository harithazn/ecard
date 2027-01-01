from kit import *
BAT, BATD, GOLD = H('#f0dc98'), H('#e6c874'), H('#cf8a2c'); BL = lambda m=1., sp=.2: swirl(H('#f6efda'), H('#e8c25a'), BAT, m, .8, sp); V4 = lambda x, y, z: np.array([x, y, z, 1.])
RAWP, CKP = dict(mat=27, A=H('#d9c2b4'), B=H('#b8a7a4'), C=H('#c88a6e'), q=(7, 0, 0, 0), bump=.35), dict(mat=27, A=H('#f2a071'), B=H('#dc6a3c'), C=H('#c84a28'), q=(7, 0, 0, 0), bump=.35)
def pr(k): return dict(RAWP, **{c: tuple(lerp(RAWP[c], CKP[c], k)) for c in 'ABC'})
def FR(k, **o): return dict(dict(mat=26, A=BAT, B=GOLD, q=(float(k), 1., 0, 0), bump=.35+.75*k), **o)
def topped(s, M, seed, k, n=1, **o):
    s.add(fritter(seed), M, **FR(k, **o)); pl = [[(0, .26, 0, .3)], [(-.25, .25, .1, .3), (.28, .25, -.12, 2.6)]][n-1]; [s.add(prawn(), M@T(x, y, z)@R('y', r)@R('x', -np.pi/2+.15)@T(0, -.15, 0)@Sc(.66), **pr(k)) for x, y, z, r in pl]
def bits(s, t, y, t0=-9, n=26, sd=0, R_=1.15, sink=.0, spin=.25):
    g = K.rnd(300+sd); A_, B_ = [], []
    for i in range(n):
        a, r, c, d = g.random()*6.283+spin*t, R_*np.sqrt(g.random()), g.random()*6, g.random(); ti = t0+.9*d; q = t-ti
        if q < -.5: continue
        M = T(r*np.cos(a), y+.02-sink*d+(0 if q > 0 else q*q*13), r*np.sin(a))@R('y', c+t*.1)@R('x', 0 if q > 0 else q*9); (A_ if i % 5 < 3 else B_).append(M@Sc(.95 if i % 5 < 3 else .62))
    if A_: s.add(chive(), inst_=inst(A_), A=H('#5f9440'), spec=.3)
    if B_: s.add(sprout(), inst_=inst(B_), spec=.3)
def limp(t, D):
    s = scene('table', t, rad=3.); s.add(plate(), T(0, .0, 0)); f0 = fritter(2); dr = smooth(.3, 1.6, t); up = ease_io(t/.9); m = dict(v=f0['v'].copy(), i=f0['i'], dyn=True); v = m['v']; kp = 1.45*dr+.10*np.sin(t*5)*np.exp(-t*.5)+1e-3; x0 = -.35; u_ = np.clip(v[:, 0]-x0, 0, None); th = kp*u_; y_ = v[:, 1].copy(); hot = v[:, 0] > x0 # a true bend, so the crust folds instead of tearing
    v[hot, 0] = (x0+np.sin(th)/kp+y_*np.sin(th))[hot]; v[hot, 1] = (-(1-np.cos(th))/kp+y_*np.cos(th))[hot]; nx, ny = v[:, 3].copy(), v[:, 4].copy(); v[:, 3] = nx*np.cos(th)+ny*np.sin(th); v[:, 4] = -nx*np.sin(th)+ny*np.cos(th); M = T(-.25, .42+1.05*up, .1)@R('y', -.25)@Sc(1.05); s.add(m, M, **FR(.50, B=H('#c79a52'), bump=.5)); s.add(prawn(), M@T(-.50, .24, .12)@R('x', -np.pi/2+.15)@T(0, -.15, 0)@Sc(.62), **pr(.8)); s.add(M2.TONG, M@T(-.72, .02, 0)@R('z', .95)@R('x', .0)@Sc(.9), mat=3, A=H('#b4b7b2'), q=(0, 0, 0, 0)); [topped(s, T(x_, .30, z_)@R('y', r)@Sc(.72, .5, .72), sd, .5, 1, B=H('#b98a48')) for x_, z_, r, sd in ((-.55, -.55, 1., 0), (.75, .35, 2.5, 1))]; s.add(disc(1.15, None, 20, 60), T(.1, .135, 0), **LIQ('#b98a3a', '#e6c988', .34, .05))
    for i in range(5): q = (t*.9+i*.21) % 1; p = (M@V4(x0+np.sin(1.2*kp)/kp, -(1-np.cos(1.2*kp))/kp, .1*(i % 3-1)))[:3]; yy = p[1]-.1-q*q*2; (yy > .16 and t > .8) and s.add(dot(), T(p[0], yy, p[2])@Sc(.028, .05, .028), **ST('#b98a3a', '#f0d494'))
    cam(s, t, D, (-.2, .15), (5.6, 4.8), (2.5, 2.2), [(0, .8, 0), (0, .95, 0)], 34, 9, (0, 1., .3)); return s
def flour(t, D):
    s = scene('table', t, rad=2.9); bowl_at(s, sc=1.6); k = smooth(-.2, D*.6, t); FL = dict(mat=28, A=H('#fbf7ec'), B=H('#efe8d8'), bump=.6); heap(s, (0, .44, 0), .50+.60*k, .20+.36*k, 1, **FL); shower(s, t, -.4, D*.7, (0, 4.6, 0), (0, .6+.35*k, 0), 2400, .016, .26, settle=False, g=9., **dict(FL, bump=0.)); c = smooth(D*.38, D, t); heap(s, (.20, .78, .22), .40*c, .20*c, 4, mat=28, A=H('#e2a828'), B=H('#cc8c1a'), bump=.5); (t > D*.3) and shower(s, t, D*.34, D*.6, (.25, 4.6, .25), (.2, .95, .22), 420, .018, .13, settle=False, sd=3, g=9., mat=28, A=H('#e2a828'), B=H('#cc8c1a')); cam(s, t, D, (.3, -.05), (4.3, 3.7), (4.0, 3.5), [(0, 1.0, 0), (0, .75, 0)], 35, 8, (0, .8, .3)); return s
def batter(t, D):
    s = scene('table', t, rad=2.9); bowl_at(s, sc=1.6); k = smooth(.1, D*.62, t); lv = .55+.27*k; pool(s, lv, 1.25+.20*k, t, [(.2, .05, .1+.2*i, .03) for i in range(int(D*.5/.2))], .009, **BL(k)); e = smooth(D*.38, D*.52, t); K.stream(s, (.6, 4.5, -.3), (.2, lv, .05), .10, .065, t, .03, head=min(1, t/.22+.2), tail=e, lumps=.06, **ST('#b9d0cc', '#f2faf8')); u = ease_io((t-D*.62)/.7)
    if u <= 0: stir(s, t, (-.1, lv+.06, .1), .66, 2.8)
    else:
        M = T(.0, lv+.05+1.35*u, .2)@R('y', -.4)@R('x', .5*u)@Sc(1.2); s.add(spoon(), M); s.add(disc(.30, None, 10, 36), M@T(0, -.02, 0)@Sc(1.2, 1, .85), **BL(1.)); lp_ = (M@V4(0, -.06, .27))[:3]; K.stream(s, lp_, (lp_[0], lv, lp_[2]+.05), .11, .055, t*.6, .015, head=min(1, u*1.6), lumps=.06, **ST('#d9b964', '#fbecb8'))
    cam(s, t, D, (-.25, .15), (4.5, 4.1), (3.9, 3.1), [(0, .9, 0), (0, 1.15, 0)], 35, 8, (0, 1., .3)); return s
def greens(t, D):
    s = scene('table', t, rad=2.9); bowl_at(s, sc=1.6); pool(s, .82, 1.45, t, [(.5*np.cos(i*2.4), .5*np.sin(i*2.4), .2+.1*i, .025) for i in range(12)], .007, **BL()); bits(s, t, .84, .0, 70, 1, 1.2); cam(s, t, D, (.25, -.12), (4.0, 3.2), (4.4, 3.9), [(0, 1.0, 0), (0, .82, 0)], 35, 7, (0, .85, .2)); return s
ICEP = [(-.45, -.35, 0.), (.40, -.45, .16), (.55, .35, .30), (-.25, .50, .42), (.05, .0, .56), (-.75, .15, .70), (.10, -.78, .82), (.15, .80, .95)]
def ice(t, D):
    s = scene('table', t, rad=2.9); bowl_at(s, sc=1.6); h = P('ice', 1)-.08; ts = [h+q for _, _, q in ICEP]; pool(s, .82, 1.45, t, [(x, z, a, .09) for (x, z, _), a in zip(ICEP, ts)], .006, **BL()); bits(s, t, .84, -9, 46, 1, 1.25)
    for i, ((x, z, _), a) in enumerate(zip(ICEP, ts)):
        q = t-a
        if q < -.55: continue
        y = .86+(0 if q > 0 else q*q*11)-(.22*np.exp(-q*4)*np.sin(q*11) if q > 0 else 0); s.add(icecube(), T(x, y, z)@R('y', i*1.7+.15*t)@R('x', .3*i+(max(0, -q)*6))@R('z', .25*i)@Sc(1.0), mat=24)
        K.drops(s, t, a, (x, .84, z), 15, 1.4, 2.2, .045, 200+i, floor=.82, **ST('#d9b964', '#fbecb8'))
    k = smooth(h+.8, D, t); steam(s, t*.5, (0, .9, 0), 8, .35, 1.0, .6, a=.5*k); cam(s, t, D, (-.2, .2), (4.6, 3.6), (3.6, 3.1), [(0, 1.1, 0), (0, .9, 0)], 35, 8, (0, .95, .3)); return s
def why(t, D): # under the oil: cold batter lands, water flashes to steam, the crust opens up
    s = Scene(); M2.mood(s); s.own = True; s.gobo = 0.; s.keyCol, s.amb = (.80, .66, .38), (.60, .46, .24); s.L = nrm(V(.25, .9, .3)); s.bg = H('#c98f38'); s.fog = (s.bg, 4.6, 9.8); s.srad = 3.; s.sctr = V(0, 0, 0); s.vig = .7; sy = 1.75; t0 = .80; m = disc(7, K.ripple(t, [(0, 0, t0-.35, .16)], .03), 80, 140, True); m['v'][:, 3:6] *= -1; s.add(m, T(0, sy, 0), mat=6, A=H('#d9a548'), B=H('#f5dc9a'), q=(1.3, .9, .5, 0), shadow=False, spec=.3); q = t-t0+.35; y = sy+1.7-(sy+1.7-.0)*(1-np.exp(-max(0, q+.25)*2.6))+.05*np.sin(t*2.2); k = smooth(t0+.1, D-.3, t); pf = smooth(t0, t0+1.1, t); M = T(0, y, 0)@R('x', .38)@R('y', .3+.18*t)@Sc(.95+.25*pf, .75+.60*pf, .95+.25*pf); s.add(fritter(0), M, **FR(k, bump=.3+1.0*k))
    if q > 0:
        g = K.rnd(70); n = 560; p = g.random((n, 5)); per = .6+.6*p[:, 3]; cy = (t-t0)/per-p[:, 2]*.6; ok = cy > 0; c = np.floor(cy); lf = cy-c; an = (p[:, 1]+c*.31)*6.283; r = (.85*np.sqrt((p[:, 0]+c*.47) % 1)); L = np.stack([r*np.cos(an), 0*r+.05, r*np.sin(an), np.ones(n)], -1)@M.T; burst = np.exp(-np.maximum(0, t-t0)*1.1); pos = L[:, :3]+np.stack([(.15+.9*burst)*lf*np.cos(an)*r*1.3+.05*np.sin(p[:, 4]*40+lf*7), lf**1.1*(sy-L[:, 1]+.1), (.15+.9*burst)*lf*np.sin(an)*r*1.3], -1); ok &= pos[:, 1] < sy; s.fxadd(pos[ok], 3, ((.014+.075*p[:, 4]**2.)*(.5+.9*lf)*(1+.9*burst))[ok], None, 0, p[ok, 0], (1., .84, .50), .95)
    cam(s, t, D, (-.18, .22), (4.9, 3.5), (.5, -.15), [(0, .7, 0), (0, .15, 0)], 37, 6, (0, .0, .3)); return s
def compare(t, D):
    s = scene('table', t, rad=3.); board_at(s, 0.); o = ease_io((t-.35)/.6); dk = smooth(.3, D, t)
    for x0, seed, flat, kw in ((-.72, 2, .55, dict(B=H('#a8773a'), q=(1., .0, 0, 0))), (.72, 1, 1.5, dict(q=(1., 1., 0, 0)))):
        for sg in (1, -1): s.add(fritter_half(seed, sg, flat), T(x0, .15+.20*flat+.03, .1)@R('y', -.12*np.sign(x0))@T(-sg*(.04+.13*o), 0, 0)@R('y', -sg*1.05*o)@R('z', sg*.10*o)@Sc(.72), **FR(1., **kw))
    rr = .25+.50*dk; s.add(disc(rr, lambda x, z: .012*np.sqrt(np.clip(1-(x*x+z*z)/rr**2, 0, 1))+.0*x, 24, 70, True), T(-.72, .139, .35)@Sc(1.15, 1, .85), **LIQ('#a87a2c', '#e2c27e', .36, .05)); steam(s, t+2, (.72, .6, .1), 5, 1.3, .3, .4, a=.4); cam(s, t, D, (-.08, .08), (8.0, 7.0), (4.0, 3.3), [(0, .5, 0), (0, .42, .1)], 34, 7, (0, .5, .4)); return s
def prawns(t, D):
    s = scene('table', t, rad=2.9); k = smooth(P('prawns')+1.35, D-.05, t); s.L = nrm(V(-.62+1.35*k, .78, .30)); bowl_at(s, sc=1.6); ps = [(-.45, -.30, .4), (.45, -.35, 2.1), (.50, .42, 3.9), (-.35, .50, 5.2), (.02, .05, 1.1), (-.85, .12, 2.9), (.05, -.85, .2)]; ts = [.10+.14*i for i in range(7)]; pool(s, .82, 1.45, t, [(x, z, a, .06) for (x, z, _), a in zip(ps, ts)], .006, **BL()); bits(s, t, .84, -9, 46, 1, 1.25, spin=.05)
    for i, ((x, z, r), a) in enumerate(zip(ps, ts)): y = pop(t, a, .32, 3.); (y is not None) and s.add(prawn(), T(x, .88+y, z)@R('y', r)@R('x', -np.pi/2+.2+max(0, a-t)*7)@T(0, -.15, 0)@Sc(.92), **RAWP)
    for i, a in enumerate(ts): K.drops(s, t, a, (ps[i][0], .84, ps[i][1]), 9, 1.1, 1.6, .035, 240+i, floor=.82, **ST('#d9b964', '#fbecb8'))
    cam(s, t, D, (.25, -.2), (4.2, 3.6), (4.2, 3.7), [(0, 1.0, 0), (0, .82, 0)], 35, 7, (0, .9, .2)); return s
FP = [(-.62, -.42, 0, .1), (.60, -.38, 1, .75), (.0, .62, 2, 1.4)]
def drop(t, D):
    s = Scene(); M2.mood(s); wokset(s, t); kitchen(s, t, low=2.1); s.sctr = V(0, .8, 0); s.srad = 3.1; cur = min(sum(t >= a+.42 for *_, a in FP), 2)
    for i, (x, z, sd, a) in enumerate(FP):
        q = t-a; k = ease_out(q/.9, 2)
        if 0 < q: topped(s, T(x, .665+.02*np.sin(t*4+i), z)@R('y', i*2.+.10*np.sin(t*2+i))@Sc((.30+.42*k), .55, (.30+.42*k)), sd, .28*smooth(.3, 2.2, q)); g = K.rnd(90+i); n = 120; p = g.random((n, 4)); per = .25+.4*p[:, 3]; cy = t/per+p[:, 2]; c = np.floor(cy); lf = cy-c; an = (p[:, 0]+c*.37) % 1*6.283; r = (.68+.26*p[:, 1])*(.35+.65*k); s.fxadd(np.stack([x+r*np.cos(an), np.full(n, .66), z+r*np.sin(an)], -1), 11, (.02+.05*p[:, 2]**1.5)*ease_out(lf/.7), None, 0, p[:, 0], (1., .88, .56), 1-smooth(.85, 1, lf)); K.drops(s, t, a, (x, .66, z), 12, 1.1, 1.8, .03, 300+i, floor=.64, **K.HONEYS)
    x, z, _, a = FP[cur]; px, pz = (FP[cur-1][0], FP[cur-1][1]) if cur else (x, z+.6); w = ease_io((t-(FP[cur-1][3]+.42 if cur else -.4))/.28); X, Z = lerp((px, pz), (x, z), w); ou = ease_io((t-FP[2][3]-.35)/.6); tip = np.clip(1-abs(t-a-.05)/.34, 0, 1); M = T(X+.10, 1.42+1.9*ou, Z-.25)@R('y', -.3)@R('x', 1.05*tip)@Sc(.95); s.add(M2.LADLE, M, mat=3, A=H('#b4b7b2'), q=(0, 0, 0, 0)); (ou < .3) and s.add(disc(.37, None, 12, 40), M@T(0, -.05, 0), **BL()); (tip > .1) and K.stream(s, (M@V4(0, -.02, .42))[:3], (x, .68, z), .17*tip, .15*tip, t, .01, head=1, lumps=.10, **ST('#d9b964', '#fbecb8')); cam(s, t, D, (.2, -.15), (4.6, 3.8), (5.0, 4.5), (0, .72, .05), 35, 7, (0, .8, .2)); return s
def golden(t, D):
    s = Scene(); M2.mood(s); wokset(s, t); kitchen(s, t, low=2.1); s.sctr = V(0, .9, 0); s.srad = 3.1; up = ease_io((t-.55)/.95); k = .55+.45*smooth(-.2, .7, t)
    for i, (x, z, sd, _) in enumerate(FP):
        l = up if i == 2 else 0; M = T(x, .665+.02*np.sin(t*4+i)+1.55*l, z*(1-.5*l))@R('y', i*2.)@R('x', -.12*l)@Sc(.72, .62, .72); topped(s, M, sd, k); g = K.rnd(90+i); n = 130; p = g.random((n, 4)); cy = t/(.25+.4*p[:, 3])+p[:, 2]; c = np.floor(cy); lf = cy-c; an = (p[:, 0]+c*.37) % 1*6.283; r = .68+.26*p[:, 1]
        if l < .05: s.fxadd(np.stack([x+r*np.cos(an), np.full(n, .66), z+r*np.sin(an)], -1), 11, (.016+.04*p[:, 2]**1.5)*ease_out(lf/.7), None, 0, p[:, 0], (1., .88, .56), (1-smooth(.85, 1, lf))*.8)
        if i == 2 and up > .01: s.add(skimmer(), T(x, .50+1.55*l, z*(1-.5*l))@R('y', -.8)@Sc(.95)); [s.add(dot(), T(x+.5*(j/4-.5), yy, .3+.1*(j % 2))@Sc(.022, .04, .022), **K.HONEYS) for j in range(5) for yy in [.40+1.55*l-((t*1.6+j*.23) % 1)**2*1.8] if yy > .66]
    steam(s, t+2, (0, .9, 0), 8, 2., .8, .6, a=.28); cam(s, t, D, (-.1, .12), (4.6, 4.2), (4.6, 3.9), [(0, .72, .05), (0, 1.15, .1)], 35, 8, (0, .8+1.2*up, .4)); return s
def crack(t, D):
    s = scene('table', t, rad=2.8); board_at(s, .1); h = P('crack')+.95; o = ease_out((t-h)/.5); pre = .05*smooth(h-.5, h, t)*np.sin(t*55)*.25
    for sg in (1, -1): s.add(fritter_half(0, sg, 1.35), T(0, .72+.10*o, .2)@T(-sg*(.0+.36*o), 0, 0)@R('z', sg*(.10*smooth(h-.6, h, t)+.26*o)+pre)@R('y', -sg*.95*o)@Sc(1.05), **FR(1.))
    for j in range(3): K.drops(s, t, h+.05*j, (0, .80, .25), 26, 1.7, 1.9, .07, 400+j, floor=.14, **FR(1., bump=0.))
    steam(s, t+1, (0, .9, .2), 10, 1.7, .35, .5, a=.65*smooth(h, h+.3, t)); cam(s, t, D, (-.12, .10), (5.4, 4.5), (2.3, 2.1), (0, .75, .1), 33, 9, (0, .8, .5)); K.shake(s, t, [h], .03); return s
def dip(t, D):
    s = scene('table', t, rad=2.9); bowl_at(s, sc=1.15); PN = dict(mat=6, A=H('#b57a40'), B=H('#d29c5c'), C=H('#e8bf86'), q=(1., .25, .12, .50), spec=.16); h = .55; dn = ease_io((t-.1)/.45); up = ease_io((t-.95)/.8); pool(s, .66, 1.05, t, [(0, .1, h, .07)], .005, **PN); y = 2.2-1.45*dn+1.15*up; M = T(.0, y, .05)@R('y', .5)@R('z', -1.05+.35*up)@Sc(.72); s.add(fritter(1), M, **FR(1.)); c = smooth(.5, .6, t)
    if c > 0: m = fritter(1); keep = m['v'][:, 0] > .12; v = m['v'].copy(); v[:, :3] += v[:, 3:6]*.045; ii = m['i'][keep[m['i']].all(1)]; s.add(dict(v=v, i=ii, dyn=True), M, mat=19, A=H('#cf9450'), B=H('#b97b3a'), C=H('#ecc48a'))
    s.add(prawn(), M@T(-.15, .26, 0)@R('y', .3)@R('x', -np.pi/2+.15)@T(0, -.15, 0)@Sc(.62), **pr(1.)); p = (M@V4(.86, -.03, 0))[:3]; (up > .15) and K.stream(s, p, (p[0], .67, p[2]), .065*(1-.5*up), .035, t*.5, .008, head=1, tail=.7*smooth(1.3, D, t), lumps=.10, **ST('#8c5222', '#d9a05e')); K.drops(s, t, h, (0, .68, .1), 12, 1.1, 1.5, .035, 9, floor=.66, **ST('#8c5222', '#d9a05e')); K.banana(s, -.012); cam(s, t, D, (-.15, .15), (5.0, 4.2), (2.9, 2.4), [(0, .95, 0), (0, 1.15, 0)], 34, 9, (0, 1.1, .3)); return s
def hero(t, D):
    s = scene('table', t, rad=3.3); K.banana(s, -.012); s.add(plate(), T(0, .06, 0)); [topped(s, T(x, y, z)@R('y', r)@R('x', a)@Sc(.74), sd, 1., n) for x, y, z, r, a, sd, n in ((-.72, .40, -.38, .3, 0, 0, 1), (.68, .40, -.45, 1.9, .05, 1, 1), (-.05, .40, .72, 3.4, 0, 2, 1), (.02, .78, .02, 5.0, .10, 0, 2))]; M = T(1.75, .0, 1.35); s.add(bowl(), M@Sc(.62, .5, .62)); s.add(disc(.57, None, 14, 40), M@T(0, .36, 0), mat=6, A=H('#b57a40'), B=H('#d29c5c'), C=H('#e8bf86'), q=(1., .1, .1, .5), spec=.16); [s.add(chilli(), T(-1.75+.2*i, .08, 1.35+.25*i)@R('y', .5+.4*i)@Sc(.5)) for i in range(2)]; [s.add(chilli_stem(), T(-1.75+.2*i, .08, 1.35+.25*i)@R('y', .5+.4*i)@Sc(.5)) for i in range(2)]
    M = T(-1.85, 0, -1.5); s.add(mug(), M@Sc(1.2), mat=24); [s.add(icecube(), M@T(.16*np.cos(i*2.4), .85+.12*(i % 2), .16*np.sin(i*2.4))@R('y', i)@R('x', i)@Sc(.62), mat=24) for i in range(4)]; steam(s, t+3, (0, .9, 0), 7, 1.8, .7, .55, a=.34); cam(s, t, D, (-.5, .28), (7.2, 5.1), (4.0, 2.6), [(0, .45, 0), (.0, .58, .1)], 34, 10, (0, .7, .6)); return s
SHOT = dict(limp=limp, flour=flour, batter=batter, greens=greens, ice=ice, why=why, compare=compare, prawns=prawns, drop=drop, golden=golden, crack=crack, dip=dip, hero=hero)
