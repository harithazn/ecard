from kit import *
CAKE = dict(mat=21, A=CHOC, B=H('#d9b077'), q=(0, 0, 0, 0), texs=1., bump=.35)
def chocq(mix=1., **k): return swirl(CHOCD, H('#a9805a'), CHOC, mix, **k)
@lru_cache(None)
def block(w, h, d): return box(w, h, d, .05)
def brick(t, D):
    s = scene('table', t, rad=3.4); board_at(s); hits = [.95, 1.55, 2.0]; M = T(.1, .41, .1)@R('y', -.28); s.add(block(2.5, .78, 1.7), M, **CAKE); K.drops.m
    y = 2.6
    for i, h in enumerate(hits):
        p = hits[i-1] if i else 0.; a = [2.3, .75, .5][i]
        if p <= t < h: u = (t-p)/(h-p); y = a*(1-ease_in(u, 2.1)) if i == 0 else a*4*u*(1-u)
    if t >= hits[-1]: q = t-hits[-1]; y = .03*abs(np.sin(q*30))*np.exp(-q*9)
    tw = sum(.10*np.exp(-(t-h)*7)*np.sin((t-h)*60) for h in hits if t >= h); knife(s, T(.25, .82+y, .1)@R('y', -.28)@R('z', tw)@R('x', .06)@R('y', -np.pi/2)@Sc(1, .8, 1)@T(1.3, .525, 0))
    for i, h in enumerate(hits): K.drops(s, t, h, (.25, .84, .1), 16, 1.7, 1.9, .05, 20+i, floor=.14, mat=21, A=CHOCD, B=H('#d9b077'), texs=.6)
    cam(s, t, D, (.30, .05), (6.4, 4.9), (2.5, 2.2), [(.0, .95, 0), (.1, .62, .1)], 34, 10, (.2, .7, .7)); K.shake(s, t, hits, .035); return s
def melt(t, D):
    s = scene('stove', t, low=2.2, y=-.36, ctr=(0, .6, 0), rad=2.7); s.add(pot(), **K.BRASS); m = smooth(.3, D+.4, t); rp = .02+1.18*smooth(.35, D-.2, t); pool(s, .15, rp, t, **LIQ('#dba23a', '#f3d98c', .24, .16))
    for i, (x, z, r, t0) in enumerate([(-.35, .15, .4, .10), (.42, -.28, 1.2, .34), (.25, .50, 2.3, .58)]): y = pop(t, t0, .25, 3.); (y is not None) and s.add(box(.72, .42, .52, .05), T(x+.10*np.sin(t+i), .14+.21*(1-.8*m)+y, z)@R('y', r+.35*t)@Sc(1-.25*m, 1-.8*m, 1-.25*m), A=H('#f2dc98'), spec=.3)
    K.boilb(s, t, .20, rp*.95, 46, 2, (1., .93, .70), .05, .8*smooth(.5, .9, t)); an = np.linspace(0, 6.283, 22)[:-1]; K.flames(s, np.stack([1.15*np.cos(an), 0*an-.42, 1.15*np.sin(an)], -1), .2); s.add(spoon(), T(.55, .25, .1)@R('y', -.45)@R('z', .95), **{}) if t > 1.2 else None
    cam(s, t, D, (-.3, .25), (3.2, 2.7), (4.9, 4.1), (0, .35, 0), 36, 7); steam(s, t, (0, .5, 0), 5, 1.8, .6, .6, a=.2); return s
def milo(t, D):
    s = scene('stove', t, low=2.2, y=-.36, ctr=(0, .9, 0), rad=2.9); s.add(pot(), **K.BRASS); pool(s, .55, 1.40, t, **LIQ('#dba23a', '#f3d98c', .24, .16)); k = smooth(.25, D-.3, t); P_ = dict(mat=28, A=H('#9a6a42'), B=H('#7c5030'), bump=.8); heap(s, (-.12, .52, .05), .25+.95*k, .12+.52*k, 1, **P_); shower(s, t, -.25, D-.2, (-.1, 4.6, 0), (-.12, .75+.3*k, .05), 1500, .022, .24, settle=False, g=9., **dict(P_, bump=0.))
    c = smooth(P('milo')+1.1, D-.1, t); heap(s, (.42, .60, .28), .48*c, .58*c, 4, mat=28, A=H('#54301f'), B=H('#452518'), bump=.8); (t > 1.) and shower(s, t, 1.0, D-1.2, (.5, 4.6, .3), (.42, .9, .28), 420, .020, .14, settle=False, sd=3, g=9., mat=28, A=H('#54301f'), B=H('#452518'))
    cam(s, t, D, (.35, -.15), (4.6, 4.0), (3.9, 3.3), [(0, 1.1, 0), (0, .95, 0)], 35, 9, (0, .9, .3)); return s
def milk(t, D):
    s = scene('stove', t, low=2.2, y=-.36, ctr=(0, .9, 0), rad=2.9); s.add(pot(), **K.BRASS); m = smooth(.9, D-.2, t); pool(s, .72, 1.42, t, [(.2, .1, .2+.3*i, .03) for i in range(5)], .012, **swirl(H('#6b4128'), MILK, CHOC, m, 1.3, .24)); e = smooth(D*.52, D*.68, t); K.stream(s, (.5, 4.6, -.3), (.25, .74, .05), .12, .07, t*.6, .03, head=min(1, t/.3), tail=e, lumps=.04, **ST('#dccba0', '#fbf3de')); th = np.linspace(0, 12, 50)
    if .3 < t and e < .9: s.add(tube(np.stack([.25+.16*(1-th/15)*np.cos(th-t*6), .745+.008*th, .05+.16*(1-th/15)*np.sin(th-t*6)], -1), .035, 8, dyn=True), **ST('#dccba0', '#fbf3de'))
    stir(s, t, (-.1, .78, .1), .68, 2.6, sc=1.05); cam(s, t, D, (-.25, .25), (4.1, 3.4), (4.3, 3.7), [(0, .9, 0), (0, .78, 0)], 35, 8, (0, .8, .3)); return s
def stop(t, D):
    s = scene('stove', t, low=2.2, y=-.36, ctr=(0, 1.2, 0), rad=3.); s.add(pot(), **K.BRASS); pool(s, .95, 1.36, t, [(.1, .2, .5+.2*i, .03) for i in range(int(D/.2))], .008, **chocq(1., sp=.30)); up = ease_io((t-.05)/1.0); M = T(.12, .95+1.35*up, .2)@R('y', -.35)@R('x', .55*up)@R('z', .05)@Sc(1.25); s.add(spoon(), M); s.add(disc(.30, lambda x, z: .07*np.clip(1-(x*x+z*z)/.09, 0, 1), 16, 40), M@T(0, -.01, 0)@Sc(1.25, 1, .85), **chocq(1., sp=.34)); lp_ = (M@V4(-.02, -.05, .26))[:3]; q = t-.35
    if q > 0: K.stream(s, lp_, (lp_[0], .97, lp_[2]+.06), .11, .06, t*.45, .02, head=min(1, q/.45), tail=.55*smooth(D*.6, D, t), lumps=.07, **ST('#2e1810', '#7a4a30'))
    off = P('stop')+1.55; an = np.linspace(0, 6.283, 22)[:-1]; (t < off) and K.flames(s, np.stack([1.15*np.cos(an), 0*an-.42, 1.15*np.sin(an)], -1), .2); cam(s, t, D, (-.30, .12), (5.6, 4.6), (2.3, 2.7), [(0, 1.15, 0), (.05, 1.35, .1)], 34, 11, (.1, 1.5, .4)); return s
def V4(x, y, z): return np.array([x, y, z, 1.])
def snap(t, D):
    s = scene('table', t, rad=2.8); board_at(s); BI = dict(mat=25, A=H('#dcae70'), B=H('#b98245'), C=CHOC, bump=.9); g = K.rnd(5)
    for i in range(6):
        t0 = .10*i; x, z = [(-.55, -.55), (.62, -.45), (-.75, .55), (.45, .62), (-.05, .02), (1.3, .2)][i]; y = pop(t, t0, .24, 2.8); tb = .95+.16*i; q = t-tb; Mb = T(x, .22+.02*i, z)@R('y', i*1.3)@Sc(.62)
        if y is None: continue
        if q < 0: s.add(marie(), T(0, y, 0)@Mb, **BI)
        else:
            for k in range(4): dx, dz = [(-1, -1), (1, -1), (-1, 1), (1, 1)][k]; o = .30*ease_out(q/.45, 3); hp = .42*max(0, np.sin(np.pi*min(1, q/.42)))*(.6+.4*g.random()); s.add(shard(k), Mb@T(dx*o, hp/.62, dz*o)@R('x', dz*hp*1.6)@R('z', -dx*hp*1.4)@R('y', .5*(k-1.5)*min(1, q/.4)), **BI)
            K.drops(s, t, tb, (x, .3, z), 12, 1.2, 1.6, .035, 60+i, floor=.14, **dict(BI, bump=0.))
    cam(s, t, D, (-.35, .12), (4.0, 3.4), (4.2, 3.3), (.15, .25, .05), 35, 7); return s
def fold(t, D):
    s = scene('table', t, rad=2.8); bowl_at(s, sc=1.7); pool(s, .78, 1.52, t, (), .012, **chocq(1., sp=.28)); k = smooth(.1, D-.2, t); g = K.rnd(9); px, pz = stir(s, t, (0, .86, 0), .62, 2.4, sc=1.15)
    for i in range(34):
        a, r = g.random()*6.283, .98*np.sqrt(g.random()); a = a-1.5*t*(.5+.5*(1-r/1.3)); x, z = r*np.cos(a), r*np.sin(a); d = np.hypot(x-px, z-pz); lift = .22*np.exp(-d*d*6); ro = g.random(3)*6.283; s.add(shard(i % 4), T(x, .80+.07*g.random()+lift+.02*np.sin(t*3+i), z)@R('y', ro[0]-t)@R('x', .9*np.sin(ro[1]+t*1.2)+lift*3)@R('z', .7*np.sin(ro[2]+t))@Sc(.46)@T([.45, -.45, .45, -.45][i % 4], 0, [.45, .45, -.45, -.45][i % 4]), mat=25, A=H('#dcae70'), B=H('#b98245'), C=H('#4d2b1b'), q=(float(np.clip(k*1.5-.5*g.random(), 0, 1)), 0, 0, 0), bump=.7)
    cam(s, t, D, (.25, -.2), (3.8, 3.2), (4.2, 3.6), (0, .8, 0), 35, 7); return s
def press(t, D):
    s = scene('table', t, rad=3.); s.add(tray(), mat=3, A=H('#b6b9b5'), q=(0, 0, 0, 0)); hits = [.35, .95, 1.5, 2.1, 2.7]; n = sum(t >= h for h in hits); fl = 1-.17*sum(smooth(h, h+.12, t) for h in hits); u = np.linspace(-1.57, 1.57, 70); X, Z = np.meshgrid(u, u, indexing='ij'); nz = noise(np.stack([X*3.2, Z*3.2, 0*X+2], -1)); Y = .40+.07*(1-fl)*0+fl*(.34*(nz-.35)+.10*noise(np.stack([X*9, Z*9, 0*X], -1))); s.add(surf(np.stack([X, Y, Z], -1), flip=True, dyn=True), mat=21, A=CHOC, B=H('#c99c66'), q=(0, 2., 0, 0), bump=.8)
    i = max([j for j in range(len(hits)) if t >= hits[j]-.35], default=0); p = [(-.75, -.6), (.75, -.5), (-.65, .65), (.7, .7), (0, 0)][i]; pv = [(-.75, -.6), (-.75, -.6), (.75, -.5), (-.65, .65), (.7, .7)][i]; h = hits[i]; y = 1.0*ease_in(min(1, abs(t-h)/.34), .8) if t < h else min(1.0, .9*ease_io((t-h-.08)/.2)); x, z = lerp(pv, p, ease_io((t-h+.42)/.30)); M = T(x, .46+.05*fl+y, z)@R('y', -.3); s.add(box(1.15, .16, 1.0, .05), M@T(0, .08, 0), mat=1, A=H('#d3a063'), B=H('#b57d45'), texs=1.5); s.add(lathe([(.001, 0), (.10, 0), (.085, .5), (.12, .95), (.001, 1.)], 24), M@T(0, .16, 0), mat=1, A=H('#c98f55'), B=H('#a96c3a'))
    cam(s, t, D, (-.45, -.05), (5.2, 4.6), (4.3, 3.9), (0, .45, 0), 35, 8); K.shake(s, t, hits, .022); return s
def chill(t, D):
    s = Scene(); M2.mood(s); s.own = True; s.sctr = V(0, .8, 0); s.srad = 3.4; k = t/D; nt = np.sin(np.pi*smooth(.25, .95, k))**2; day = V(.72, .74, .70); ni = V(.20, .30, .48); s.keyCol = tuple(day*(1-nt)+ni*nt); s.amb = tuple(V(.56, .58, .58)*(1-nt)+V(.30, .38, .52)*nt); s.gobo = 0.; W_ = dict(A=H('#e8ece8'), spec=.3); s.add(box(7, .14, 5, .03), T(0, -.07, 0), A=H('#cfe0e0'), spec=.5); s.add(box(7, .14, 5, .03), T(0, 3.1, -.3), A=H('#cfe0e0'), spec=.5); s.add(box(7.2, 8, .2, .03), T(0, 2, -2.5), **W_); [s.add(box(.2, 8, 5, .03), T(x, 2, 0), **W_) for x in (-3.3, 3.3)]
    s.add(tray(), T(0, 0, .1)@R('y', .22), mat=3, A=H('#b6b9b5'), q=(0, 0, 0, 0)); s.add(box(3.14, .36, 3.14, .03), T(0, .24, .1)@R('y', .22), mat=21, A=CHOC, B=H('#c99c66'), q=(0, 2., 0, 0), bump=.5); s.add(M2.JAR, T(-2.35, 0, -1.3)@Sc(1.1), A=H('#b86a48'), spec=.4); s.add(M2.JAR, T(2.3, 0, -1.4)@Sc(1.25), A=H('#e9dfc8'), spec=.4); s.add(M2.TIFFIN, T(-1.4, 3.17, -1.2), A=H('#7fb39c'), spec=.5); s.add(bowl(), T(1.5, 3.17, -1.0)@Sc(.7)); [s.add(cuke_whole(), T(1.2+.35*i, .2, -1.9)@R('z', .05)@Sc(.2), mat=8) for i in range(2)]
    steam(s, t*.6, (0, .55, .2), 12, .5, 1.5, .9, a=.5); cam(s, t, D, (-.16, .16), (8.6, 7.0), (3.0, 2.5), [(0, 1.5, 0), (0, .9, 0)], 35, 9, (0, .4, .8)); return s
def cake(s, xs, M0, tops=True):
    for a, b, M in xs: m = box(b-a, .80, 1.7, .02); m['v'][:, 0] += (a+b)/2; s.add(dict(m, dyn=True), M0@M, **CAKE)
def cut(t, D):
    s = scene('table', t, rad=3.2); board_at(s); M0 = T(-.1, .54, .05)@R('y', -.42); h = P('cut')+.55; cuts = [(h, .75), (h+.42, .25), (h+.84, -.25)]; xs = []; edge = 1.25; w = ease_io((t-P('cut', 1)-.1)/.9)
    for i, (tc, x) in enumerate(cuts):
        if t >= tc: f = ease_io((t-tc)/.55); off = .09*f*(3-i)+[.62, .40, .16][i]*w; xs.append((x, edge, T(off, 0, 0)@T(edge, -.4, 0)@R('z', -[1.50, .34, .0][i]*w)@T(-edge, .4, 0)@R('y', 0))); edge = x
    xs.append((-1.25, edge, np.eye(4))); cake(s, xs, M0); i = min(sum(t >= c for c, _ in cuts), 2); tc, x = cuts[i]; prev = cuts[i-1][0] if i else 0.
    if t < cuts[-1][0]: u = (t-prev)/(tc-prev); y = (1.7-.25*ease_io(u/.7)) if i == 0 and u < .72 else (1.45*(1-ease_in((u-.72)/.28, 1.8)) if i == 0 else 1.25*np.sin(np.pi*min(1, u*1.02))**.8); x = x if i == 0 else lerp(cuts[i-1][1], x, ease_io((u-.15)/.5))
    else: y = 3.5*ease_io((t-cuts[-1][0]-.05)/.6); x = cuts[-1][1]
    c = (M0@V4(float(x)+.02, 0, 0))[:3]; (y < 3.3) and knife(s, T(c[0], .16+float(y), c[2])@R('y', -.42)@R('y', -np.pi/2)@Sc(1, .95, 1)@T(1.25, .525, 0)); [K.drops(s, t, a, (M0@V4(b, .3, .3))[:3], 8, .9, 1.2, .028, 90+j, floor=.14, mat=28, A=CHOC, B=CHOCD) for j, (a, b) in enumerate(cuts)]; K.shake(s, t, [a for a, _ in cuts], .02)
    cam(s, t, D, (.20, .98), (6.2, 5.7), (2.4, 3.2), [(.1, .8, 0), (.62, .45, .25)], 34, 9, (.5, .55, .5)); return s
def slices(t, D):
    s = scene('table', t, rad=3.2); board_at(s, 0)
    for i in range(7): x = -3.3+1.15*i; m = box(.24, 1.45, 1.15, .02); s.add(dict(m, dyn=True), T(x, .88+.0*i, -.05+.10*(i % 2))@R('y', -.62)@R('z', .04*np.sin(i*2)), mat=21, A=CHOC, B=H('#d9b077'), q=(float(i*3.7+1), 0, 0, 0), texs=.95, bump=.35)
    u = glide(t/D); s.eye = lerp(V(3.6, 1.7, 4.0), V(1.6, 1.45, 3.9), u); s.tgt = lerp(V(.9, .85, 0), V(-.9, .82, 0), u); s.fov = 33; s.aper = 13; s.focus = np.linalg.norm(s.eye-s.tgt)-.35; return s
def hero(t, D):
    s = scene('table', t, rad=3.2); banana(s); s.add(plate(), T(0, .06, 0)@Sc(.92)); pl = [(-.50, .35, .35, .2), (.42, .35, .30, -.35), (.0, .35, -.62, .9), (-.05, .78, -.05, .35)]
    for i, (x, y, z, r) in enumerate(pl): m = box(1.0, .40, .74, .03); s.add(dict(m, dyn=True), T(x, y+.06, z)@R('y', r), **dict(CAKE, q=(float(i*2.3+.5), 0, 0, 0)))
    s.add(mug(), T(1.45, .0, -1.55)@R('y', .5)@Sc(1.25), mat=12, A=SAGE, B=CREAM, C=CREAM, q=(.55, .93, 0, 0)); s.add(disc(.42, None, 10, 40), T(1.45, 1.05, -1.55)@Sc(1.2), **LIQ('#8a5636', '#b98a62', .22, .1)); BI = dict(mat=25, A=H('#dcae70'), B=H('#b98245'), C=CHOC, bump=.9); [s.add(marie(), T(-1.75+.1*i, .07+.085*i, 1.55)@R('y', i)@Sc(.5), **BI) for i in range(3)]
    k = ease_io((t-(D-1.5))/1.5); steam(s, t+2, (1.45, 1.1, -1.55), 4, 1.3, .2, .4, a=.35); cam(s, t, D, (-.55, .30), (7.0, 5.3), (3.9, 2.6), [(0, .42, 0), (0, .55, .1)], 34, 10, (0, .5, .5)); return s
def banana(s): K.banana(s, .0)
SHOT = dict(brick=brick, melt=melt, milo=milo, milk=milk, stop=stop, snap=snap, fold=fold, press=press, chill=chill, cut=cut, slices=slices, hero=hero)
