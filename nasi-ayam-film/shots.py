"""The film. 90 BPM in three: one beat = 2/3 s = 20 frames at 30 fps. Each shot is a function of its own time."""
import numpy as np
from engine import *; from assets import *
FPS = 30; B = 2/3.
H = hexc
RAW, BOIL, SOY, FRY, GLZ = H('#eeb79a'), H('#e6c294'), H('#5b2013'), H('#bd5c1b'), H('#b04312')
WOODL = dict(mat=1, A=H('#c07a3c'), B=H('#8a4a24'), q=(0, 0, 0, 0), hatch=0, spec=.3, rim=.25)
WOODD = dict(mat=1, A=H('#6e3226'), B=H('#3f1a20'), q=(1.1, 0, 0, 0), hatch=0, rim=0, spec=.2)
BRASS = dict(mat=3, A=H('#a8652a'), q=(1, 1, 36, .62), spec=1.)
STONE = dict(mat=4, A=H('#8b8794'), bump=.8, spec=.2)
STEEL = dict(mat=3, A=H('#77737f'), q=(0, 0, 0, 0))

def mood(s, k):
    P = dict(ember=((1.10, .88, .64), (.10, .78, .74), (.36, .14, .24), (.10, .022, .045), (-.5, .8, .5), (.75, .2, -.65)),
             jade=((1.12, 1.0, .74), (1.0, .36, .16), (.08, .27, .27), (.012, .06, .06), (-.55, .8, .35), (.7, .25, -.7)),
             gold=((1.12, .94, .62), (.46, .25, .74), (.26, .13, .36), (.05, .025, .095), (.5, .85, .35), (-.7, .2, -.7)),
             inferno=((1.18, .70, .36), (1.1, .62, .12), (.36, .07, .10), (.13, .018, .02), (.35, .75, .55), (-.7, -.1, -.7)),
             night=((1.05, .86, .66), (.20, .55, 1.0), (.17, .12, .34), (.03, .02, .08), (-.6, .75, .3), (.7, .2, -.7)))[k]
    s.keyCol, s.rimCol, s.amb, fog, L, RL = P; s.keyCol = tuple(.90*V(*s.keyCol)*V(.97, 1., 1.20)); s.L = nrm(V(*L)); s.RL = nrm(V(*RL)); s.fog = (fog, 9., 24.); s.bg = fog
def cam(s, t, e0, e1, a0, a1, f0=36, f1=None, D=1., ez=ease_io, roll=(0, 0), drift=.012):
    u = ez(t/D) if ez else t/D; s.eye = lerp(e0, e1, u); s.tgt = lerp(a0, a1, u); s.fov = f0+(0 if f1 is None else (f1-f0)*u); s.roll = roll[0]+(roll[1]-roll[0])*u
    d = drift*np.linalg.norm(s.eye-s.tgt); s.eye = s.eye+d*V(np.sin(t*.9), np.sin(t*1.23+1), np.cos(t*.7)); s.focus = np.linalg.norm(s.eye-s.tgt)
def glide(u): return .5*u+.5*ease_io(u)  # never stops, never jerks
def shake(s, t, hits, amp=.035):
    for h in hits:
        x = t-h
        if 0 <= x < .5: k = amp*np.exp(-x*11); s.eye = s.eye+V(.3*np.sin(x*60), np.cos(x*75), 0)*k; s.tgt = s.tgt+V(0, np.cos(x*75), 0)*k
def rnd(n): return np.random.default_rng(n)
def embers(s, t, n=40, c=(0, 1, 0), size=(5, 4, 4), sd=0, sp=.5, col=(1., .42, .10), r=.018, a=1.):
    g = rnd(100+sd); p = g.random((n, 3)); v = .5+g.random(n); life = (p[:, 1]+t*sp*v/size[1]) % 1; x = V(*c)+np.stack([(p[:, 0]-.5)*size[0]+.18*np.sin(t*1.7*v+p[:, 2]*20), (life-.5)*size[1], (p[:, 2]-.5)*size[2]+.15*np.cos(t*1.3*v+p[:, 0]*20)], -1)
    s.fxadd(x, 0, r*(.5+1.3*g.random(n)), None, 0, 0, col, a*np.sin(np.pi*life)*(.7+.3*np.sin(t*9*v+p[:, 0]*50)))
def steam(s, t, c, n=10, rise=1.6, spread=.5, size=.55, col=(.95, .86, .80), a=.5, sd=0, sp=.45, start=None):
    g = rnd(200+sd); p = g.random((n, 4)); life = (p[:, 0]+t*sp*(.7+.6*p[:, 3])) % 1
    al = a*np.sin(np.pi*life)**.8
    if start is not None: al = al*(t-life/(sp) > start-.6)
    x = V(*c)+np.stack([(p[:, 1]-.5)*2*spread*(1+life)+.12*np.sin(life*5+p[:, 2]*9), life*rise, (p[:, 2]-.5)*2*spread], -1); z = size*(.5+life*1.1); s.fxadd(x, 1, z, z*1.5, (p[:, 3]-.5)*.8, p[:, 1]*9, col, al)
def flames(s, pos, h, w=None, col=(1., .36, .07), a=1., sd=0):
    pos = np.atleast_2d(pos); g = rnd(300+sd); n = len(pos); k = .7+.6*g.random(n); hh = np.broadcast_to(h, n)*k; s.fxadd(pos+np.stack([0*hh, hh*.5-.03, 0*hh], -1), 2, (hh*.42 if w is None else w*k), hh*.55, 0, g.random(n)*9, col, a)
def glow(s, p, r, col=(1., .40, .10), a=.5): s.fxadd(p, 5, r, None, 0, 0, col, a)
def drops(s, t, t0, c, n=18, sp=1.8, up=2.2, r=.03, sd=0, g=6.5, floor=None, **m):
    x = t-t0
    if x < 0 or x > 1.6: return
    q = rnd(400+sd); a = q.random(n)*6.283; v = np.stack([np.cos(a)*sp*q.random(n), up*(.35+.75*q.random(n)), np.sin(a)*sp*q.random(n)], -1); p = V(*c)+v*x-V(0, .5*g*x*x, 0); rr = r*(.4+q.random(n))*(1-.5*smooth(.5, 1.5, x)); m = dict(dict(line=.5), **m)
    k = np.ones(n, bool) if floor is None else p[:, 1] > floor
    if k.any(): s.add(ellipsoid(1, 1, 1, 7, 8) if not hasattr(drops, 'm') else drops.m, inst_=inst([T(*p[i])@Sc(rr[i]) for i in np.where(k)[0]]), **m)
drops.m = ellipsoid(1, 1, 1, 7, 8)
def stream(s, top, bot, r0, r1, t, wob=.02, head=None, tail=None, lumps=.12, **m):
    """falling ribbon of liquid; head/tail are 0..1 positions so it can arrive and leave"""
    thin = 1. if tail is None else (1-tail)**.75 # a pour ends by thinning out
    u = np.linspace(0, 1 if head is None else head, 46)
    if u[-1] < .02 or thin < .06: return
    p = lerp(top, bot, 0)+(V(*bot)-V(*top))*np.stack([u**.8, u, u**.8], -1); p[:, 0] += wob*np.sin(u*9-t*7)*u; p[:, 2] += wob*np.cos(u*8-t*6)*u
    r = (r0+(r1-r0)*u**.5)*(1+lumps*np.sin(u*16-t*13)+lumps*.6*np.sin(u*31-t*21))
    if head is not None and head < 1: r[-4:] *= [1.25, 1.5, 1.35, .6]
    if head is None or head >= 1: r[-5:] *= [1.05, 1.15, 1.35, 1.75, 2.4]
    r = r*thin
    s.add(tube(p, r, 14, dyn=True), **m)
SOYL = dict(mat=6, A=(.085, .024, .02), B=(.34, .11, .04), q=(1., .5, .12, 0), spec=.14)
HONEY = dict(mat=6, A=(.84, .38, .04), B=(1., .72, .22), q=(1., .3, .08, 0), spec=.2)
OIL = dict(mat=6, A=(.80, .42, .07), B=(1., .76, .28), q=(1., .5, .5, 0), hatch=0)
BROTH = dict(mat=6, A=(.78, .47, .13), B=(.95, .76, .40), q=(1., .45, .22, 0), hatch=0, spec=.17)
_ST = dict(mat=18, ink=0., hatch=0, line=.55)
BROTHS, HONEYS = dict(_ST, A=(.74, .42, .09), B=(1., .86, .50)), dict(_ST, A=(.74, .30, .02), B=(1., .62, .10)); SOYS = dict(_ST, A=(.07, .018, .012), B=(.34, .10, .03))
def jadehall(s, t): hall(s, t, -6.5, -2.0, (.9, .5, .16), '#1d4a45', '#b07a30', lan=.85); s.fog = (s.fog[0], 8., 17.)
def cleaver_at(s, M):
    s.add(cleaver(), M, mat=17, A=(.70, .67, .70), B=H('#f6b43c'), hatch=0, ink=.0); s.add(cleaver_handle(), M, A=H('#7a2a1c'), spec=.6); s.add(cleaver_ferrule(), M, mat=3, A=H('#d8952e'), q=(0, 0, 0, 0))
def cut_blade(x, y, z, sc=1., tilt=0.): return T(x, y, z)@R('x', tilt)@R('y', -np.pi/2)@Sc(sc, sc*.82, sc)@T(1.35, .525, 0)
def chop(ph, hi=1.1): # 0 = contact
    ph = ph % 1; return hi*(ease_io((ph-.10)/.45) if ph < .72 else 1-ease_in((ph-.72)/.28, 2.2))
def leg_at(s, M, x=1, crisp=1, glaze=0, ax=1, a=SOY, b=FRY, **k): s.add(leg(), M, mat=2, A=a, B=b, q=(x, crisp, glaze, ax), bump=k.pop('bump', .9), **k)
def hall(s, t, z=-7, y=-2.2, glowc=(1., .36, .08), wall='#4a1b22', wall2='#a8641f', n=3, lan=1.):
    for k in range(-n//2, n//2+1):
        s.add(arch(), T(k*4.8+2.4, y, z), mat=15, A=H(wall), B=H(wall2), q=(4., 0, 0, 0), hatch=0, rim=.3, line=.7); s.add(pillar(), T(k*4.8, y, z+.5), A=H('#7a2b20'), spec=.5, rim=.8, line=.7)
        for dx, zz, yy in ((1.3, z+2.2, 2.3), (3.3, z+1.4, 3.1)):
            M = T(k*4.8+dx, y+yy+.9+.03*np.sin(t*1.1+k+dx), zz)@R('z', .05*np.sin(t*.9+k*2+dx)); a, b, c = lantern(); s.add(a, M, mat=3, A=H('#b87a2a')); s.add(c, M, mat=3, A=H('#b87a2a')); s.add(b, M, A=(1.0*lan, .62*lan, .22*lan), emis=1.); glow(s, V(k*4.8+dx, y+yy+1.45, zz+.3), 1.3, (1., .45, .12), .38*lan*(.9+.1*np.sin(t*7+k)))
        glow(s, V(k*4.8+2.4, y+1., z-.2+.5), 3.2, glowc, .5)
def table(s, y=0, **k): d = dict(WOODD); d.update(k); s.add(plane(30, 30), T(0, y, 0), **d)

# ------------------------------------------------------------------ 1 hook
LA = -.78
LEGH = T(-.12, .42, 0)@R('y', LA)@R('x', -.10)
def hook(t, D):
    s = Scene(); mood(s, 'ember'); s.L = nrm(V(.06, .78, .62)); s.RL = nrm(V(-.75, .25, -.6)); table(s, -.3); hall(s, t); s.add(board(), T(0, -.15, 0)@R('y', .25), **WOODL); s.sctr = V(0, .5, 0); s.srad = 3.4
    leg_at(s, LEGH, 1, 1, 1, a=FRY, b=GLZ); u = ease_out(t/D, 2.2); cam(s, t, V(.95, 1.25, 2.9), V(1.9, 1.75, 6.6), V(.10, .46, .2), V(.02, .98, 0), 34, 36, D, ez=lambda x: ease_out(x, 2.4)); s.aper = 22
    y = 3.9-(3.9-.90)*ease_out((t-.12)/(D-.12), 2.6)-.10*t/D; cleaver_at(s, T(.02, y, .1)@R('y', LA)@R('x', .05)@R('y', -np.pi/2)@T(1.25, .525, 0))
    flames(s, [(x, -.3, -3.2-.4*abs(x)) for x in np.linspace(-2.6, 2.6, 9)], 1.9, .95); glow(s, V(0, .4, -3), 3.0, a=.4); embers(s, t+3, 70, (0, 1.4, 0), (5, 5, 5), 1, 1.0); steam(s, t+4, (0, .8, -.2), 8, 1.9, .7, .6, a=.35)
    g = np.exp(-((t-1.5)/.14)**2); s.fxadd(V(.35, y+.12, .55), 6, .30*g+.01, None, .3, 0, (1, .8, .45), g); s.bloom = .6; return s

# ------------------------------------------------------------------ 2 ginger
GC = [.92, .70, .48, .26, .04]
def gingershot(t, D):
    s = Scene(); mood(s, 'jade'); s.L = nrm(V(.55, .80, .55)); s.RL = nrm(V(-.8, .25, -.5)); table(s, -.3, A=H('#2c4a44'), B=H('#16302f')); jadehall(s, t); s.add(board(), T(0, -.15, 0), **WOODL); s.sctr = V(.4, .3, 0); s.srad = 2.8; b = t/B; k = min(int(b+1e-6), 4); ph = b-k
    GI = dict(mat=10, A=H('#cf9a5a'), B=H('#a8703c'), bump=.8, spec=.35)
    s.add(ginger(-1.3, GC[k]), T(-.15, .27, 0), **GI); s.add(ginger(GC[0], 1.3), T(.52, .27, .12)@R('y', -.35*ease_out(t/.5))@T(.06, 0, 0), **GI)
    for j in range(k):
        a, c = GC[j+1], GC[j]; x = t-(j+1)*B; f = back(x/.38, 1.1); th = -1.32*f*(.92+.05*j); s.add(ginger(a, c), T(c-.15+.02, .02+.05*f, .02*j)@T(.13*f, 0, 0)@R('z', th)@T(-c, .25, 0), **GI)
    y = .0+chop(ph, 1.05); xb = GC[k]-.15+(0 if k == 4 else (GC[k+1]-GC[k])*ease_io((ph-.2)/.45)); cleaver_at(s, cut_blade(xb, y+.02, .1, .95, .06*chop(ph, 1)))
    u = glide(t/D); s.eye = lerp(V(2.9, 1.5, 4.0), V(2.0, 2.3, 4.3), u); s.tgt = lerp(V(.62, .42, 0), V(.25, .36, 0), u); s.fov = 33; s.focus = np.linalg.norm(s.eye-V(xb+.1, .3, .3)); s.aper = 24; shake(s, t, [i*B for i in range(5)], .03)
    for i in range(5): drops(s, t, i*B, (GC[i]-.15, .35, .1), 14, 1.2, 1.9, .022, i, floor=0, **HONEYS)
    for i, (x, z, r) in enumerate([(-1.5, -1.0, .5), (1.6, -1.05, 1.9), (.9, -1.15, 2.6)]): s.add(bulb(), T(x, .25, z)@R('y', r)@Sc(1.0), mat=14, A=H('#f4e4cf'), B=H('#d9b9a6'), C=H('#a0607a'))
    s.add(shallot(), T(.2, .22, -1.1)@R('z', 1.3), mat=14, A=H('#a0344e'), B=H('#7a2040'), C=H('#d8808a')); embers(s, t, 26, (.5, 1, 0), (4, 3, 3), 2, .25, (1., .8, .35), .012); return s

# ------------------------------------------------------------------ 3 mortar
def mortarshot(t, D):
    s = Scene(); mood(s, 'night'); table(s, 0, A=H('#4a2f52'), B=H('#271b3c')); s.sctr = V(0, .8, 0); s.srad = 2.6; s.add(mortar(), T(0, 0, 0), **STONE); hits = [B*i for i in (1, 2, 3, 4)]
    n = sum(t >= h for h in hits); last = max([h for h in hits if t >= h], default=-9); prog = sum(smooth(h, h+.10, t) for h in hits)/4
    lev = .60+.26*prog; hf = lambda x, z: .05*noise(np.stack([x*9, z*9+n*3, 0*x+n], -1))*(1+prog)+.10*smooth(.15, .7, np.hypot(x, z)); s.add(disc(.25+.62*smooth(0, .8, prog), hf, 40, 80, True), T(0, lev-.05, 0), mat=14, A=H('#f2d98a'), B=H('#d9a646'), C=H('#fff0c0'), bump=1.3, hatch=0, spec=.9)
    g = rnd(7)
    for i in range(13):
        a, r = i*2.4, .16+.42*np.sqrt((i+.5)/13); arr = .02+.045*i; x = (t-arr)/.34; y = lev+.06+(3.2*(1-ease_in(x, 1.8)) if x < 1 else .10*abs(np.sin((t-arr-.34)*9))*np.exp(-(t-arr-.34)*6)); tl = t-last; y += (.16+.25*g.random())*max(0, np.sin(np.pi*min(tl/.30, 1)))*(n > 0); sq = 1-.80*smooth(0, 1, prog*1.5-.06*i); rr = g.random(3)*6
        if sq > .24:
            if i % 3 == 2: s.add(ginger(GC[1], GC[0]) if i % 2 else ginger(GC[2], GC[1]), T(r*np.cos(a), y-.02, r*np.sin(a))@R('y', rr[1]+t*.2)@R('z', 1.2)@Sc(.72*(.5+.5*sq))@T(-.7, 0, 0), mat=10, A=H('#cf9a5a'), B=H('#a8703c'))
            else: s.add(clove(), T(r*np.cos(a), y, r*np.sin(a))@R('y', rr[0])@Sc(1.05, 1.05*sq, 1.05)@R('x', rr[2]*.3), mat=14, A=H('#fbeed6'), B=H('#ecd0b0'), C=H('#e0a8a8'), spec=.8)
    b = t/B; ph = b % 1; py = lev-.02+(2.6*(1-ease_io((b-.25)/.6)) if b < .72 else 0)+(0 if b < .72 else .0); py = lev-.02+(chop(ph, .95) if b >= 1 else 3.4-2.45*ease_io(b/.72) if b < .72 else .95*(1-ease_in((b-.72)/.28, 2.2))); w = b*1.1
    s.add(pestle(), T(.16*np.cos(w), py, .16*np.sin(w))@R('z', .16*np.cos(w+.6))@R('x', .22+.10*np.sin(w)), mat=4, A=H('#a39fb0'), bump=.5, spec=.5)
    u = glide(t/D); a = .9-.7*u; r = 4.3-.75*u; s.eye = V(r*np.sin(a)*.72, 4.35-.55*u, r*np.cos(a)*.78); s.tgt = V(0, .95, 0); s.fov = 35; s.focus = np.linalg.norm(s.eye-V(0, 1.0, .2)); s.aper = 16; shake(s, t, hits, .05)
    for i, h in enumerate(hits): drops(s, t, h, (0, lev+.1, 0), 16, 1.5, 2.6, .030, 20+i, mat=14, A=H('#f8e3a0'), B=H('#e0b050'), C=H('#ffffff'))
    for i, (x, z) in enumerate([(-1.7, .9), (-1.9, -.6), (1.75, -1.1), (1.8, 1.0)]): s.add((shallot, bulb)[i % 2](), T(x, .2, z)@R('y', i*2.)@R('z', 1.35*(1-i % 2)), mat=14, A=H(('#b03a58', '#f4e4cf')[i % 2]), B=H(('#7a2040', '#d0a8a8')[i % 2]), C=H('#d8808a'))
    return s

# ------------------------------------------------------------------ 4 pot, crane over
def ripple(t, src, base=.018):
    def f(x, z):
        y = base*np.sin(x*7+t*5)*np.cos(z*6-t*4)+base*.7*np.sin(x*13-z*9+t*8)
        for (cx, cz, t0, am) in src:
            q = t-t0
            if q > 0: r = np.hypot(x-cx, z-cz); y = y+am*np.exp(-q*2.2)*np.sin(r*13-q*15)*np.exp(-(r-q*1.15)**2*6)
        return y
    return f
def boilb(s, t, y, R_, n=60, sd=0, col=(1., .85, .5), r=.07, a=1., hole=0., c=(0, 0)):
    g = rnd(500+sd); p = g.random((n, 4)); per = .5+.7*p[:, 3]; cyc = t/per+p[:, 2]; k = np.floor(cyc); life = cyc-k; an = (p[:, 0]+k*.377) % 1*6.283; rr = hole+(R_-hole)*np.sqrt((p[:, 1]+k*.617) % 1)
    sz = r*(.35+p[:, 2])*ease_out(life/.8); s.fxadd(np.stack([c[0]+rr*np.cos(an), np.full(n, y), c[1]+rr*np.sin(an)], -1), 11, sz, None, 0, p[:, 0], col, a*(1-smooth(.88, 1., life)))
def potshot(t, D):
    s = Scene(); mood(s, 'ember'); table(s, -.55); s.sctr = V(0, .9, 0); s.srad = 3.; hall(s, t, -8, -2.6); s.add(pot(), T(0, 0, 0), **BRASS); lev = 1.10; L0 = [(.25, -.35, .5, .62), (-.15, .42, 2.5, 1.15)]
    src = [(x, z, h, .11) for x, z, _, h in L0]+[(.55, .55, 2.05, .05), (-.75, -.2, 2.3, .05), (.15, .8, 2.55, .05), (.8, -.15, 2.8, .05), (-.4, .75, 3.05, .05)]
    s.add(disc(1.33, ripple(t, src), 60, 120, True), T(0, lev, 0), **BROTH)
    for i, (x, z, r, h) in enumerate(L0): q = (t-h)/.55; y = lev-.06+(2.9*(1-ease_io((t-h+.9)/.95)) if t < h+.05 else -.14*np.exp(-(t-h)*3)*np.sin((t-h)*8)+.02*np.sin(t*3+i)); leg_at(s, T(x, y, z)@R('y', r+.06*t)@R('z', .5*(1-ease_io((t-h+.5)/.6)))@Sc(.78), smooth(h+.3, D+.2, t), 0, .25, 2, RAW, BOIL, bump=.35)
    it = [(.55, .55, 2.05), (-.75, -.2, 2.3), (.15, .8, 2.55), (.8, -.15, 2.8), (-.4, .75, 3.05)]
    for i, (x, z, h) in enumerate(it):
        y = lev+.04+max(0, (h-t))*4.2*(h-t < 1)+(9 if h-t >= 1 else 0)+(0 if t < h else -.12*np.exp(-(t-h)*4)*np.sin((t-h)*10)); M = T(x, y, z)@R('y', i+t*.6)@R('x', max(0, h-t)*7)
        if i in (0, 3): s.add(anise(), M@Sc(.55), A=H('#8a3a1c'), spec=.6)
        else: s.add(ginger(GC[1], GC[0]), M@R('z', 1.5)@Sc(.7)@T(-.8, 0, 0), mat=10, A=H('#cf9a5a'), B=H('#a8703c'))
    for _, _, _, h in L0: drops(s, t, h-.02, (.1, lev, 0), 30, 2.0, 3.0, .045, int(h*10), **BROTHS)
    an = np.linspace(0, 6.283, 22)[:-1]; flames(s, np.stack([1.12*np.cos(an), 0*an-.52, 1.12*np.sin(an)], -1), .95, .26, sd=3); glow(s, V(0, -.2, 1.3), 1.7, a=.55); boilb(s, t, lev+.03, 1.25, 60, 1, a=.8)
    u = ease_io(t/(D*.80))*.93+.07*t/D; s.eye = lerp(V(-.6, .35, 6.0), V(.5, 6.0, 2.3), u)+V(0, .0, 1.2*np.sin(np.pi*u)); s.tgt = lerp(V(0, .75, 0), V(0, .98, .02), u); s.fov = 37; s.roll = .18*u; s.focus = np.linalg.norm(s.eye-V(0, 1.1, .6)); s.aper = 14
    steam(s, t+3, (0, lev+.1, 0), 12, 2.0, .9, .7, a=.30); embers(s, t, 50, (0, 1, 0), (5, 5, 5), 4, .8); s.heat = .35*(1-u); return s

# ------------------------------------------------------------------ 5 marinade
def marinade(t, D):
    s = Scene(); mood(s, 'jade'); table(s, -.02, A=H('#25443f'), B=H('#132a2a')); jadehall(s, t); s.sctr = V(0, .6, 0); s.srad = 2.4; BW = Sc(1.75, 1.15, 1.75); s.add(bowl(), BW, mat=12, A=H('#173c3e'), B=H('#0e2428'), C=H('#e2a23a'), q=(.90, 1.03, 40, 0), spec=.9, rim=.25)
    lv = .42+.20*smooth(.5, D, t); s.add(disc(1.52, ripple(t, [(.15, .1, .45+i*.28, .03) for i in range(11)], .008), 50, 100, True), T(0, lv, 0), **SOYL)
    f = smooth(.35, D-.35, t)*.9+.1*smooth(.3, .5, t); leg_at(s, T(.02, .78, -.28)@R('y', .55)@R('x', -.15)@Sc(.92), f, 0, 1.0, 2, BOIL, SOY, bump=.45); leg_at(s, T(-.1, .74, .42)@R('y', 3.5)@R('x', .2)@Sc(.86), smooth(.9, D, t), 0, 1.0, 2, BOIL, SOY, bump=.45)
    e = smooth(D-.55, D-.1, t); stream(s, (.25+.25*np.sin(t*1.1), 4.2, -.1), (.05+.35*np.sin(t*1.1), 1.10, -.22), .060, .036, t, .03, head=min(1, t/.38), tail=e, **SOYS)
    if t > 1.2: q = t-1.2; OY = dict(SOYS); OY.update(A=(.26, .08, .02), B=(.72, .34, .09)); stream(s, (-.45, 4.2, .5), (-.22+.25*np.sin(t*1.4), .98, .45), .085, .05, t*.8, .05, head=min(1, q/.5), tail=smooth(D-.75, D-.3, t), **OY)
    for i in range(7): h = 1.9+.14*i; x = t-h; y = 1.0+max(0, -x)*4+(8 if x < -.8 else 0); s.add(clove(), T(-.3+.14*i, y-.03*i, .05+.33*np.sin(i*2.1))@R('y', i)@R('x', min(0, x)*8)@Sc(.45), mat=14, A=H('#fbeed6'), B=H('#e8c890'), C=H('#ffffff'))
    u = glide(t/D); a = -.80+.62*u; r = 4.4-.9*u; s.eye = V(r*np.sin(a), 2.9-.55*u, r*np.cos(a)); s.tgt = V(0, .86, 0); s.fov = 35; s.focus = np.linalg.norm(s.eye-V(0, .95, .2)); s.aper = 26
    for i in range(5): drops(s, t, .42+.55*i, (.1, 1.1, -.1), 8, .9, 1.5, .022, 30+i, **SOYS)
    for i, (x, z) in enumerate([(-2.1, -.9), (2.1, -1.2), (.4, -2.3)]): s.add(bowl(), T(x, 0, z)@Sc(.55), mat=12, A=H('#7a1f1c'), B=H('#4a1016'), C=H('#e2a23a'), q=(.9, 1.03, 24, 0), spec=.5, rim=.25); s.add(disc(.5, None, 8, 30), T(x, .42, z), **(HONEY if i else SOYL))
    embers(s, t, 26, (0, 1.4, 0), (4, 3, 3), 5, .2, (1., .75, .3), .012); return s

# ------------------------------------------------------------------ 6 rice falls
def ricefall(t, D):
    s = Scene(); mood(s, 'gold'); s.L = nrm(V(.45, .7, -.15)); table(s, -.02, A=H('#4a2c5c'), B=H('#241838')); s.sctr = V(0, .6, 0); s.srad = 2.3; s.add(bowl(), Sc(1.5, 1.05, 1.5), mat=12, A=H('#3b1f5e'), B=H('#24123e'), C=H('#f0b040'), q=(.90, 1.03, 36, 0), spec=.5, rim=.25)
    s.L = nrm(V(.45, .75, .50)); s.rimCol = (1., .62, .22); fl = smooth(-.9, D+.2, t); hb, dm, Rb = .42+.42*fl, .12+.42*fl, .82+.50*fl
    rice_bed(s, hb, Rb, 5200, 9, .064, (.88, .82, .70), dm, .5, .03)
    g = rnd(11); n = 3600; T0 = -1.; te = T0+np.sort(g.random(n))*(D+1.); k = te < t; a = g.random(n)*6.283; rf = g.random(n); top = 4.3; G = 4.6; rl = .10+.34*np.sqrt(rf); yl = hb+dm*(1-(rl/Rb)**2)+.05; tf = np.sqrt(2*(top-yl)/G); x = np.clip((t-te)/tf, 0, 1); hit = np.clip((t-te-tf)/.42, 0, 1); k &= hit < 1
    sw = .05*np.sin(te*3); j = np.stack([np.cos(a), np.sin(a)], -1)*(.03+.09*rf+.10*x*rf)[:, None]; out = (.9*rf*hit)[:, None]*np.stack([np.cos(a), np.sin(a)], -1); pos = np.stack([sw+j[:, 0]+out[:, 0], np.where(x < 1, top+(yl-top)*x*x, yl+(.05+.30*rf*g.random(n)**2)*np.sin(np.pi*np.minimum(hit*1.05, 1))-dm*.5*hit*rf), j[:, 1]+out[:, 1]], -1)
    sp = g.random((n, 3))*6.283; spin = (t-te)*6; ya, za = sp[:, 0]+spin*.6, 1.1+sp[:, 1]*.25+spin*.35+hit*(2+5*g.random(n)); c, d, e, f = np.cos(ya), np.sin(ya), np.cos(za), np.sin(za); z = .064*(.85+.3*rf); M = np.zeros((n, 4, 4)); M[:, 0] = np.stack([c*e*z, -c*f*z, d*z, pos[:, 0]], -1); M[:, 1] = np.stack([f*z, e*z, 0*z, pos[:, 1]], -1); M[:, 2] = np.stack([-d*e*z, d*f*z, c*z, pos[:, 2]], -1); M[:, 3, 3] = 1
    s.add(grain(), inst_=inst(M[k]), mat=5, A=(.92, .87, .76), line=.42, spec=.5, hatch=0)
    u = glide(t/D); s.eye = lerp(V(-.5, 1.25, 4.5), V(.55, 2.15, 3.55), u); s.tgt = lerp(V(0, 1.75, 0), V(0, 1.02, 0), u); s.fov = 35; s.focus = np.linalg.norm(s.eye-V(0, 1.1, .3)); s.aper = 30
    for x_, z_, r_ in ((-2.2, -3, 1.3), (2., -3.4, 1.7), (.3, -4.5, 2.2)): glow(s, V(x_, 1.9, z_), r_, (1., .55, .2), .5)
    embers(s, t, 60, (0, 1.6, 0), (4, 4, 3), 6, .18, (1., .8, .4), .012); return s

# ------------------------------------------------------------------ 7 butter and spice
SPICE = [(.62, .25, 0), (-.55, .55, 1), (-.7, -.35, 2), (.35, -.72, 1), (.05, .80, 3), (.82, -.25, 3), (-.2, -.85, 3), (-.92, .15, 4), (.55, .68, 4), (-.1, -.45, 4)]
def spices(s, t, y, t0=None, sc=1., swirl=0., bob=0.):
    for i, (x, z, k) in enumerate(SPICE):
        h = -9 if t0 is None else t0+.13*i; f = max(0, h-t); q = max(0, t-h); yy = y+f*5+(20 if f > .9 else 0)+(0 if t0 is None else .22*abs(np.sin(q*7.5))*np.exp(-q*4.5))+bob*np.sin(t*4+i); a = swirl*t; X, Z = x*np.cos(a)-z*np.sin(a), x*np.sin(a)+z*np.cos(a); M = T(X*sc, yy, Z*sc)@R('y', i*1.3+swirl*t*1.4+f*5)@R('x', f*6)
        if k == 0: s.add(cinnamon(), M@Sc(.62), A=H('#a8521f'), spec=.3)
        elif k == 1: s.add(anise(), M@Sc(.62), A=H('#8a3a1c'), spec=.7)
        elif k == 2: s.add(cinnamon(), M@Sc(.55), A=H('#a8521f'), spec=.3)
        elif k == 3: s.add(cardamom(), M@Sc(1.0), A=H('#9fb04a'), spec=.5)
        else: s.add(clove(), M@Sc(.62), mat=14, A=H('#fbe6b8'), B=H('#e8b868'), C=H('#d08a3a'))
def butter(t, D):
    s = Scene(); mood(s, 'inferno'); s.L = nrm(V(-.45, .9, .25)); s.rimCol = (.25, .7, .75); table(s, -.5, A=H('#4a1c18'), B=H('#2a1014')); s.sctr = V(0, .5, 0); s.srad = 2.4; s.add(pot(), **dict(BRASS, A=H('#7c4226'))); s.add(disc(1.24, None, 20, 80), T(0, .10, 0), mat=4, A=H('#4a2420'), hatch=0)
    m = smooth(.35, D+.5, t); rp = .01+.50*smooth(.27, .5, t)+.69*smooth(.35, D-.5, t); s.add(disc(rp, lambda x, z: .03*np.sqrt(np.clip(1-(x*x+z*z)/rp**2, 0, 1))+.010*np.sin(x*11+t*7)*np.cos(z*9-t*6), 50, 100, True), T(0, .11, 0), mat=6, A=(.88, .55, .09), B=(1., .82, .36), q=(1., .6, .25, 0), hatch=0, spec=.14)
    y0 = 3.5*(1-ease_in(t/.30, 2)) if t < .3 else .10*abs(np.sin((t-.3)*10))*np.exp(-(t-.3)*6); th = 2.3*ease_out(t/D, 1.6); x, z = .42*np.cos(th*1.3+2)*ease_out(t/1.5), .42*np.sin(th*1.3+2)*ease_out(t/1.5); s.add(box(.85, .48, .62, .07), T(x, .14+.24*(1-.75*m)+y0, z)@R('y', th*1.5)@Sc(1+.06*m-.35*m*m, 1-.75*m, 1+.06*m-.35*m*m), A=H('#ffe08a'), spec=.9, gloss=14)
    spices(s, t, .22, .75, 1.0, .12, .006); boilb(s, t, .17, rp*.97, 90, 2, (1., .85, .4), .055, smooth(.3, .8, t)); drops(s, t, .3, (0, .15, 0), 18, 1.4, 2.0, .03, 40, **HONEYS)
    u = glide(t/D); s.eye = lerp(V(.5, 5.1, 1.9), V(-.25, 3.55, 1.0), u); s.tgt = V(0, .15, 0); s.fov = 36; s.roll = -.55+.95*u; s.focus = np.linalg.norm(s.eye-V(0, .2, 0)); s.aper = 10; shake(s, t, [.3], .03); steam(s, t+2, (0, .4, 0), 8, 1.5, .6, .6, a=.28); an = np.linspace(0, 6.283, 26)[:-1]; flames(s, np.stack([1.75*np.cos(an), 0*an-.45, 1.75*np.sin(an)], -1), .8, .3, sd=5); embers(s, t, 30, (0, 1, 0), (4, 3, 4), 7, .7); return s

# ------------------------------------------------------------------ 8 stock, pandan, lid
def rice_bed(s, y, R_, n=5200, sd=0, size=.062, col=(.99, .93, .80), dome=0., tilt=.35, lift=0., key=''):
    g = rnd(600+sd); r = R_*np.sqrt(g.random(n)); a = g.random(n)*6.283; x, z = r*np.cos(a), r*np.sin(a); yy = y+dome*(1-(r/R_)**2)+(.05*noise(np.stack([x*3, z*3, 0*x], -1)))+lift*g.random(n); ya = g.random(n)*6.283; za = (g.random(n)-.5)*2*tilt; c, d, e, f = np.cos(ya), np.sin(ya), np.cos(za), np.sin(za); q = size*(.85+.3*g.random(n)); M = np.zeros((n, 4, 4)); M[:, 0] = np.stack([c*e*q, -c*f*q, d*q, x], -1); M[:, 1] = np.stack([f*q, e*q, 0*q, yy], -1); M[:, 2] = np.stack([-d*e*q, d*f*q, c*q, z], -1); M[:, 3, 3] = 1
    s.add(grain(), inst_=inst(M), mat=5, A=col, line=.40, spec=.7, hatch=0); s.add(disc(R_, lambda X, Z: dome*(1-(np.hypot(X, Z)/R_)**2), 20, 50, True), T(0, y-.045, 0), A=tuple(.68*V(*col)*V(1, .92, .8)), line=0, hatch=0)
def stock(t, D):
    s = Scene(); mood(s, 'gold'); table(s, -.5, A=H('#4a2c5c'), B=H('#241838')); hall(s, t, -8, -2.6, (.9, .4, .2), '#33204a', '#b07a30'); s.sctr = V(0, .9, 0); s.srad = 2.8; s.add(pot(), **BRASS); rice_bed(s, .74, 1.36, 4600, 1, col=(.90, .78, .50)); spices(s, t, .84, None, 1.05)
    lv = .66+.33*ease_io((t-.2)/1.7); src = [(.3, .05, .3+.22*i, .05) for i in range(8)]+[(0, .0, 2.02, .13)]
    if t > .2: s.add(disc(1.36, ripple(t, src, .012), 60, 120, True), T(0, lv, 0), **BROTH)
    stream(s, (.62, 4.8, -.35), (.3, lv, .05), .085, .050, t, .035, head=min(1, t/.3), tail=smooth(1.35, 1.75, t), lumps=.06, **BROTHS)
    for i in range(5): drops(s, t, .32+.24*i, (.3, lv, .05), 10, 1.2, 1.8, .03, 50+i, **BROTHS)
    h = 2.0; f = max(0, h-t); y = lv+.10+4.2*f+(0 if t < h else -.16*np.exp(-(t-h)*4)*np.sin((t-h)*10)); s.add(pandan_knot(), T(0, y+(9 if f > .9 else 0), .05)@R('y', .5+f*2.5)@R('x', f*1.5)@Sc(.72), mat=7, A=H('#2f7a34'), B=H('#7cb84a'), C=H('#c8e07a'), q=(18, 0, 0, 0)); drops(s, t, h, (0, lv, 0), 26, 1.9, 2.5, .04, 60, **BROTHS)
    hl = D-.22; f = (hl-t); y = 1.44+(3.6*ease_in(np.clip(f/.62, 0, 1), 1.7) if f > 0 else .03*abs(np.sin(f*22))*np.exp(f*8))
    if f < .62: s.add(pot_lid(), T(0, y, 0)@R('z', .18*np.clip(f/.62, 0, 1)), mat=3, A=H('#a8652a'), q=(1, 1, 48, .05))
    u = glide(t/D); s.eye = lerp(V(-1.6, 3.5, 4.3), V(.7, 4.7, 3.5), u); s.tgt = lerp(V(0, 1.0, 0), V(0, 1.12, 0), u); s.fov = 36; s.focus = np.linalg.norm(s.eye-V(0, 1., .3)); s.aper = 14; shake(s, t, [hl], .05); steam(s, t+2, (0, 1.1, 0), 8, 1.8, .8, .65, a=.33*(f > .3)); embers(s, t, 40, (0, 1.5, 0), (5, 4, 5), 8, .35); return s

# ------------------------------------------------------------------ 9 fire
def fire(t, D):
    s = Scene(); mood(s, 'inferno'); k = smooth(.05, .55, t); s.keyCol = tuple(V(1.2, .66, .30)*(.12+.88*k)); s.rimCol = tuple(V(1.15, .5, .08)*(.15+.85*k)); s.L = nrm(V(.3, -.35, .8)); s.shadow = 0; s.bg = (.05*k+.01, .008, .012); s.fog = (s.bg, 7, 18)
    table(s, -1.5, A=H('#3a1a18'), B=H('#1c0c10')); s.add(wok(), T(0, .35, 0), mat=3, A=H('#5a4a50'), q=(1, 0, 0, 0), spec=.8); s.add(wok_ear(), T(0, .35, 0), A=H('#3c2c34'), spec=.8)
    g = rnd(3)
    for i in range(9): a = i*.7+.2; s.add(xf(lathe([(.001, 0), (.15, 0), (.17, .1), (.15, 1.5), (.13, 1.9), (.001, 1.9)], 12), T(0, -.95, 0), col=(1, 1, 1)), T(.35*np.cos(a), -1.32+.13*(i % 3), .35*np.sin(a))@R('y', -a)@R('z', 1.45), mat=14, A=H('#3a1a18'), B=H('#1a0c0c'), C=H('#e8521a'), spec=0)
    n = 20; a = g.random(n)*6.283; r = 1.45*np.sqrt(g.random(n)); hgt = (1.3+1.3*g.random(n)**2)*(1+.5*np.exp(-((t-.42)/.16)**2)); gate = np.clip((t-.02-r*.18)/.28, 0, 1); flames(s, np.stack([r*np.cos(a), np.full(n, -1.4), r*np.sin(a)], -1), hgt*gate+.01, (.42+.35*g.random(n))*gate+.01, sd=9)
    u = ease_out(t/D, 2.); s.eye = lerp(V(-.5, -1.05, 4.6), V(.5, .7, 5.9), u); s.tgt = lerp(V(0, -.75, 0), V(0, .30, 0), u); s.fov = 38; s.roll = -.06+.06*u; s.aper = 8; glow(s, V(0, -.6, 1.2), 2.6, a=.22*k); embers(s, t*1.6, 120, (0, .6, .5), (5, 6, 5), 9, 1.6, r=.022, a=k); s.fxadd(V(0, -1.1, .8), 6, .5*np.exp(-((t-.06)/.05)**2)+.01, None, 0, 0, (1, .7, .3), np.exp(-((t-.06)/.05)**2)); s.heat = .8*k; s.bloom = .42; return s

# ------------------------------------------------------------------ 10 under the oil
def plunge(t, D):
    s = Scene(); mood(s, 'inferno'); s.keyCol = (1.25, .92, .45); s.amb = (.50, .20, .05); s.rimCol = (1.15, .85, .32); s.L = nrm(V(.25, .9, .3)); s.RL = nrm(V(-.6, .3, -.7)); s.bg = (.56, .24, .03); s.fog = ((.56, .24, .03), 4.6, 10.); s.ink = (.16, .035, .01); s.sctr = V(0, 0, 0); s.srad = 3; s.shadow = 1; s.vig = .8
    sy = 1.75; src = [(0, 0, .28, .16), (.7, -.6, 1.35, .12)]; m = disc(7, ripple(t, src, .035), 80, 140, True); m['v'][:, 3:6] *= -1; s.add(m, T(0, sy, 0), mat=6, A=(1.0, .66, .16), B=(1.2, .98, .55), q=(1.3, .9, 1.1, 0), shadow=False, hatch=0, line=.8)
    def dive(t0, x, z, yend, r, k):
        q = t-t0; y = sy+1.6-(sy+1.6-yend)*(1-np.exp(-max(0, q+.28)*2.3))+.05*np.sin(t*2.2+k); return T(x, y, z)@R('y', r+.25*q)@R('z', -.95*np.exp(-max(0, q)*1.3)+.12*np.sin(t*1.5+k)+.1)@Sc(.95 if k == 0 else .8), y, q
    for k, (t0, x, z, ye, r) in enumerate([(.28, .0, .1, -.15, .5), (1.35, .72, -1.1, .35, 2.6)]):
        M, y, q = dive(t0, x, z, ye, r, k); leg_at(s, M, smooth(.5, D+.6, q+.2), 1, .25, 1, SOY, FRY)
        if q > 0:
            g = rnd(70+k); n = 430 if k == 0 else 200; p = g.random((n, 5)); per = .8+.6*p[:, 3]; cy = q/per-p[:, 2]; ok = cy > 0; c = np.floor(cy); lf = cy-c; lx = (p[:, 0]*2.2-1.05); rad = .36*(1-.5*np.clip(lx, 0, 1)); an = (p[:, 1]+c*.31)*6.283; L = np.stack([lx, rad*np.sin(an)*.8, rad*np.cos(an), np.ones(n)], -1)@M.T; w = .10+.35*lf; pos = L[:, :3]+np.stack([w*np.sin(p[:, 4]*40+lf*7)*.35, lf**1.2*(sy-L[:, 1]+.1), w*np.cos(p[:, 3]*40+lf*6)*.35], -1); ok &= pos[:, 1] < sy; sz = (.015+.065*p[:, 4]**2.2)*(.5+.9*lf)*(1+.8*np.exp(-q*3)); s.fxadd(pos[ok], 3, sz[ok], None, 0, p[ok, 0], (1., .70, .22), .95)
    g = rnd(77); p = g.random((90, 4)); s.fxadd(np.stack([(p[:, 0]-.5)*5, -2+((p[:, 1]+t*.35*(.5+p[:, 3])) % 1)*3.8, (p[:, 2]-.5)*4-1], -1), 3, .012+.03*p[:, 3]**2, None, 0, p[:, 0], (1., .72, .26), .7)
    for i in range(5): s.fxadd(V(-1.6+.9*i+.1*np.sin(t+i), .6, -2.6), 5, .5, 3.4, .22, 0, (1., .62, .15), .28+.06*np.sin(t*2+i*2))
    u = glide(t/D); s.eye = lerp(V(-.9, .30, 4.9), V(.75, -.75, 4.0), u); s.tgt = lerp(V(0, .75, 0), V(.05, .15, 0), u); s.fov = 38; s.roll = .08-.14*u; s.focus = np.linalg.norm(s.eye-V(0, 0, .3)); s.aper = 14; s.heat = .5; s.bloom = .55; return s

# ------------------------------------------------------------------ 11 frying from above
def frying(t, D):
    s = Scene(); mood(s, 'inferno'); s.keyCol = (1.18, .86, .52); s.rimCol = (.15, .75, .72); s.L = nrm(V(-.5, .8, .3)); table(s, -.6, A=H('#3a1a18'), B=H('#1c0c10')); s.sctr = V(0, .8, 0); s.srad = 2.9; s.add(wok(), mat=3, A=H('#6a5660'), q=(1, 0, 0, 0)); s.add(wok_ear(), A=H('#3c2c34')); lv = .62
    s.add(disc(1.66, ripple(t, [], .016), 50, 120, True), T(0, lv, 0), **OIL); cook = smooth(-.2, D-.8, t); P = [(.05, -.68, .25), (-.35, .62, 2.55), (.72, .30, 4.5)]; up = ease_io((t-(D-1.15))/1.1)
    for i, (x, z, r) in enumerate(P):
        a = .22*t; X, Z = x*np.cos(a)-z*np.sin(a), x*np.sin(a)+z*np.cos(a); l = up if i == 1 else 0; M = T(X*(1-l), lv+.06+.03*np.sin(t*5+i*2)+1.9*l, Z*(1-l)+.15*l)@R('y', r-a+.10*np.sin(t*2+i))@R('z', .04*np.sin(t*6+i))@Sc(.74); leg_at(s, M, np.clip(cook*1.15-.08*i, 0, 1), 1, .35, 1, SOY, FRY)
        g = rnd(90+i); n = 210; p = g.random((n, 4)); per = .25+.4*p[:, 3]; cy = t/per+p[:, 2]; c = np.floor(cy); lf = cy-c; an = (p[:, 0]+c*.37) % 1*6.283; e = 1+.30*p[:, 1]; L = np.stack([.05+1.18*np.cos(an)*e, 0*an, .05+(.56-.20*np.cos(an))*np.sin(an)*e, np.ones(n)], -1)@(T(X, 0, Z)@R('y', r-a)@Sc(.74)).T
        if l < .05: s.fxadd(np.stack([L[:, 0], np.full(n, lv+.035), L[:, 2]], -1), 11, (.018+.05*p[:, 2]**1.5)*ease_out(lf/.7), None, 0, p[:, 0], (1., .84, .42), 1-smooth(.85, 1, lf))
        if i == 1 and l > .02:
            s.add(skimmer(), T(0, lv-.12+1.9*l, .15)@R('y', -.75), mat=3, A=H('#b87a2a'), q=(0, 0, 0, 0)); q = rnd(95).random((16, 3))
            for j in range(16): f = (t*1.5+q[j, 0]) % 1; yy = lv-.25+1.9*l-f*f*2.2; (yy > lv) and s.add(drops.m, T(.9*(q[j, 1]-.5), yy, .15+.8*(q[j, 2]-.5))@Sc(.022, .04, .022), line=.5, **OIL)
    boilb(s, t, lv+.03, 1.55, 110, 5, (1., .80, .34), .05, .9); u = glide(t/D); s.eye = lerp(V(.2, 6.3, 1.6), V(-.3, 5.4, 2.9), u); s.tgt = lerp(V(0, .6, 0), V(0, 1.1, .05), u); s.fov = 35; s.roll = .45-.75*u; s.focus = np.linalg.norm(s.eye-V(0, .7+1.8*up, .1)); s.aper = 13
    an = np.linspace(0, 6.283, 30)[:-1]; flames(s, np.stack([1.85*np.cos(an), 0*an-.25, 1.85*np.sin(an)], -1), 1.1, .32, sd=12); steam(s, t+2, (0, .9, 0), 9, 2., .9, .7, a=.26); embers(s, t, 60, (0, 1.5, 0), (5, 4, 5), 11, 1.0); return s

# ------------------------------------------------------------------ 12 chilli whirl
def whirl(t, D):
    s = Scene(); mood(s, 'jade'); s.L = nrm(V(-.5, .8, -.25)); table(s, -.02, A=H('#1e4a48'), B=H('#0f2a2e')); s.sctr = V(0, .7, 0); s.srad = 2.5; s.add(bowl(), Sc(1.75, 1.2, 1.75), mat=12, A=H('#123a3c'), B=H('#0b2428'), C=H('#e2a23a'), q=(.90, 1.03, 44, 0), spec=.5, rim=.25); w = 4.4*smooth(-.3, 1.4, t)+.8; ph = w*t*.55
    dp = .44*smooth(0, 1.3, t); hf = lambda x, z: -dp*np.exp(-(x*x+z*z)*3.4)+.03*np.sin(np.arctan2(z, x)*3+np.hypot(x, z)*9-ph*2.4)*np.hypot(x, z)
    s.add(disc(1.62, hf, 80, 140, True), T(0, .84, 0), mat=6, A=(.66, .05, .03), B=(.80, .14, .05), C=(.95, .30, .09), q=(1., 1.2, .12, 1.0), hatch=0, spec=.07)
    for i in range(11):
        h = -.5+.19*i; q = t-h; f = max(0, -q); r = 1.15*np.exp(-max(0, q)*.62)+.05; a = i*2.4+(2.6*max(0, q)+.9*max(0, q)**1.6); x, z = r*np.cos(a), -r*np.sin(a); y = .88+float(hf(np.array(x), np.array(z)))+f*5+(9 if f > .8 else 0); k = np.clip(1-.9*smooth(.9, 2.3, q), .0, 1)
        if k > .12: M = T(x, y, z)@R('y', a+1.57)@R('x', f*7)@R('z', f*4)@Sc(.55*k); (s.add(chilli(), M, mat=11, A=H('#d81f12'), B=H('#a80f14')), s.add(chilli_stem(), M, A=H('#5f9a34'))) if i % 4 != 3 else s.add(clove(), M@Sc(1.5), mat=14, A=H('#fbeed6'), B=H('#e8c890'), C=H('#ffffff'))
    u = glide(t/D); s.eye = lerp(V(.3, 5.3, 2.5), V(-.1, 4.1, .9), u); s.tgt = V(0, .72, 0); s.fov = 36; s.roll = .5-1.0*u; s.focus = np.linalg.norm(s.eye-V(0, .85, .4)); s.aper = 8
    if t > 1.9:
        for i in range(6): q = (t-1.9-.14*i); y = 3.2-4.5*q*abs(q); (0 < q and y > .8) and s.add(drops.m, T(.35+.05*i, y, .1)@Sc(.05, .075, .05), mat=6, A=(.75, .95, .35), B=(.95, 1., .7))
    embers(s, t, 24, (0, 1.5, 0), (4, 3, 4), 12, .25, (1., .6, .3), .012); return s

# ------------------------------------------------------------------ 13 cucumber
def cucumber(t, D):
    s = Scene(); mood(s, 'jade'); s.L = nrm(V(.60, .75, .50)); s.RL = nrm(V(-.8, .25, -.5)); table(s, -.3, A=H('#5a2030'), B=H('#33121f')); jadehall(s, t); s.add(board(), T(0, -.15, 0), **WOODL); s.sctr = V(.3, .4, 0); s.srad = 2.6; e = B/2; b = t/e; n = 8; k = min(int(b+1e-6), n-1); ph = b-k; w = .13; R0 = .46; x0 = .05; CU = dict(mat=8, hatch=1)
    adv = w*(k+ease_io((ph-.15)/.5)*(k < n-1)); s.add(cuke_whole(), T(x0-.5*w, R0, 0)@R('x', t*.25)@R('z', -np.pi/2)@Sc(R0, .30, R0)@T(0, -.5, 0), **CU)
    for j in range(k+1):
        q = t-j*e; f = back(q/.30, .9); i = k-j; lean = 1.22-.02*j; x = x0+.08+.02+.235*(t/e-j)*.9*(1 if t/e-j < 1e9 else 1); x = x0+.06+.20*(1-np.exp(-q*9))+.20*(b-j-(1-np.exp(-q*9)))*.95
        if j == 1: rl = max(0, q-.03); x += .42*smooth(0, .25, q)+1.2*rl+.9*rl*rl; z = .3*smooth(0, .25, q)+.35*rl+.9*rl*rl*.7; s.add(coin(), T(x, R0*.97, z)@R('y', -.55*smooth(0, .8, rl))@R('z', -x*2.1)@R('x', np.pi/2)@Sc(R0, .11, R0), **CU); continue
        s.add(coin(), T(x, 0, .02*np.sin(j*3))@R('z', lean*f)@T(0, R0, 0)@R('z', np.pi/2)@R('y', j*1.1)@Sc(R0, .11, R0), **CU)
    cleaver_at(s, cut_blade(x0, .02+chop(ph, .98), .05, .95, .05*chop(ph, 1))); u = glide(t/D); s.eye = lerp(V(3.3, 1.35, 3.1), V(3.0, 1.0, 3.9), u); s.tgt = lerp(V(.45, .45, 0), V(.72, .42, .1), u); s.fov = 32; s.focus = np.linalg.norm(s.eye-V(.35, .5, .3)); s.aper = 22; shake(s, t, [i*e for i in range(n)], .018)
    for i in range(n): drops(s, t, i*e, (x0, .5, .1), 10, 1.1, 1.8, .022, 80+i, floor=0, mat=6, A=(.7, .95, .6), B=(.95, 1., .9))
    for i in range(3): s.add(tomato_wedge(), T(-.9+.55*i, .3, -1.15)@R('y', 1.2+i)@Sc(.8), A=H('#d8281a'), spec=.3); 
    embers(s, t, 20, (.5, 1, 0), (4, 3, 3), 13, .25, (1., .8, .35), .012); return s

# ------------------------------------------------------------------ 14 lid lifts
def reveal(t, D):
    s = Scene(); mood(s, 'gold'); table(s, -.5, A=H('#4a2c5c'), B=H('#241838')); hall(s, t, -8, -2.6, (.9, .4, .2), '#33204a', '#b07a30'); s.sctr = V(0, 1.1, 0); s.srad = 2.9; s.add(pot(), **BRASS); rice_bed(s, 1.10, 1.28, 6500, 2, .070, (.88, .82, .66), .20, .9, .05); s.add(pandan_knot(), T(.1, 1.36, -.1)@R('y', .5)@R('x', .12)@Sc(.66), mat=7, A=H('#3f6a30'), B=H('#7a9a48'), C=H('#b8c870'), q=(18, 0, 0, 0))
    for x, z, k in ((.7, .45, 0), (-.72, .5, 1), (-.5, -.6, 0)): s.add((anise, cardamom)[k](), T(x, 1.28, z)@R('y', x*9)@R('x', .3)@Sc(.55+.4*k), A=H(('#8a3a1c', '#9fb04a')[k]))
    l = ease_io((t+.12)/1.25); s.add(pot_lid(), T(2.3*l**1.6, 1.44+2.7*l, -.5*l)@R('z', -.95*l), mat=3, A=H('#a8652a'), q=(1, 1, 48, .05)); u = glide(t/D); s.eye = lerp(V(-.9, 1.75, 5.4), V(.35, 3.0, 2.7), u); s.tgt = lerp(V(0, 1.55, 0), V(0, 1.22, 0), u); s.fov = 36; s.focus = np.linalg.norm(s.eye-V(0, 1.3, .5)); s.aper = 18
    k = np.exp(-((t-.55)/.55)**2); steam(s, t*1.15, (0, 1.35, 0), 34, 3.0, 1.1, 1.05, (1., .90, .78), .58*k+.24, 14, .62); glow(s, V(0, 1.5, 0), 2.1, (1., .75, .35), .45*k+.12); embers(s, t, 50, (0, 2, 0), (5, 4, 4), 14, .35, (1., .8, .4)); return s

# ------------------------------------------------------------------ 15 honey
def honey(t, D):
    s = Scene(); mood(s, 'ember'); s.keyCol = (1.16, .90, .58); s.amb = (.30, .11, .20); table(s, -.3); hall(s, t); s.add(board(), T(0, -.15, 0)@R('y', .25), **WOODL); s.sctr = V(0, .5, 0); s.srad = 2.3; M = LEGH; f = .10*smooth(.35, .7, t)+.95*smooth(.55, D-.5, t); leg_at(s, M, min(f, 1), 1, 1., 2, FRY, GLZ); px = -.62+1.35*ease_io((t-.3)/(D-1.2)); P = (M@V(px, 0, 0, 1))[:3]; top = P+V(0, .31-.17*max(0, px), 0); c = .05
    w = V(c*np.sin(t*8), 0, c*np.cos(t*8)); stream(s, P+V(.05, 4.0, 0), top+w, .075, .026, t*.5, .012, head=min(1, t/.45), tail=smooth(D-1.15, D-.65, t), lumps=.04, **HONEYS)
    if .4 < t < D-.5:
        th = np.linspace(0, 11, 50); r = .09*(1-th/15); s.add(tube(np.stack([top[0]+r*np.cos(th-t*8), top[1]+.012*th*.5-.01, top[2]+r*np.sin(th-t*8)], -1), .024, 8, dyn=True), **HONEYS)
    u = glide(t/D); a = -.55+.75*u; r = 3.5-.55*u; a = .62-.55*u; r = 4.3-.6*u; s.eye = V(r*np.sin(a), 1.75-.35*u, r*np.cos(a)); s.tgt = lerp(V(-.05, .56, .05), V(.05, .50, .2), u); s.fov = 33; s.focus = np.linalg.norm(s.eye-P-V(0, .1, .25)); s.aper = 32
    flames(s, [(x, -.3, -3.4-.3*abs(x)) for x in np.linspace(-2.4, 2.4, 7)], 1.3, .5); glow(s, V(0, .2, -3), 2.8, a=.4); embers(s, t, 46, (0, 1.2, 0), (4, 4, 4), 15, .28); steam(s, t+3, (0, .8, -.3), 6, 1.6, .6, .5, a=.25)
    for i, (h, x, y, z) in enumerate([(1.1, -.5, .78, .25), (2.1, .1, .74, .2), (3.0, .5, .62, .15)]): g = np.exp(-((t-h)/.13)**2); s.fxadd(V(x, y, z), 6, .22*g+.01, None, .2, 0, (1, .8, .4), g)
    return s

# ------------------------------------------------------------------ 16 the cut, finally
def thecut(t, D):
    s = Scene(); mood(s, 'ember'); table(s, -.3); hall(s, t); s.add(board(), T(0, -.15, 0)@R('y', .25), **WOODL); s.sctr = V(0, .5, 0); s.srad = 3.; hits = [B*i for i in (1, 2, 2.5, 3, 3.5)]; cuts = [4, 3, 2, 1, 0] # cut plane between piece k and k+1
    G = T(-.12, .42, 0)@R('y', LA); sep = np.zeros(6)
    for h, c in zip(hits, cuts):
        o = ease_out((t-h)/.35)
        sep[c+1:] += .085*o
    f = ease_io((t-hits[-1]-.10)/.75); sep += (np.arange(6)-2.)*.17*f; tip = np.zeros(6)
    for k in range(6): tip[k] = -.0
    for k in range(6): x = sep[k]-.22; a, b = CUTS[k], CUTS[k+1]; ln = .62*f*(k > 0); M = G@T(x, 0, 0)@T(a, -.33, 0)@R('z', ln)@T(-a, .33, 0)@R('x', -.10); s.add(leg_piece(k), M, mat=2, A=FRY, B=GLZ, q=(1, 1, 1, 1), bump=.9)
    hs = [0.]+hits; i = max([j for j in range(6) if t >= hs[j]]); nx = hs[i+1] if i < 5 else None
    def cx(j): c = cuts[min(j, 4)]; return CUTS[c+1]-.22+sep[c]+.04
    rest = .46; surf_ = .87
    if i == 0: y = .90+.16*ease_io(t/(B*.62))-(1.06-.0)*ease_in((t-B*.72)/(B*.28), 2.4); xb = cx(0)
    elif nx is not None: q = (t-hs[i])/(nx-hs[i]); y = chop(q, .95); xb = lerp(cx(i-1), cx(i), ease_io((q-.2)/.45))
    else: q = t-hs[i]; y = 3.6*ease_io((q-.08)/.7); xb = cx(4)
    c = (G@V(float(xb), 0, 0, 1))[:3]; cleaver_at(s, T(c[0], .02+float(y), c[2])@R('y', LA)@R('x', .05)@R('y', -np.pi/2)@Sc(1, .86, 1)@T(1.25, .525, 0))
    u = ease_io((t-.45)/(D-.55)); a = lerp(.30, .16, u); r = lerp(6.0, 4.7, u); s.eye = V(r*np.sin(a), lerp(1.7, 2.9, u), r*np.cos(a)); s.tgt = lerp(V(.05, .70, 0), V(.02, .40, .10), u); s.L = nrm(V(.06, .78, .62)); s.RL = nrm(V(-.75, .25, -.6)); s.fov = 35; s.focus = np.linalg.norm(s.eye-V(0, .5, .3)); s.aper = 20; shake(s, t, hits, .05)
    for j, h in enumerate(hits): p = (G@V(cx(j), .3, 0, 1))[:3]; drops(s, t, h, p, 26, 1.7, 2.3, .032, 160+j, floor=0, mat=2, A=FRY, B=H('#d87a24'), q=(1, 1, .5, 1))
    flames(s, [(x, -.3, -3.4-.3*abs(x)) for x in np.linspace(-2.4, 2.4, 7)], 1.7, .55); glow(s, V(0, .3, -3), 3., a=.5); embers(s, t, 60, (0, 1.2, 0), (5, 4, 4), 16, .6); steam(s, t+2, (0, .7, 0), 12, 1.7, .8, .5, a=.16+.10*f); g = np.exp(-((t-.36)/.12)**2); s.fxadd(V(.3, 1.3, .5), 6, .28*g+.01, None, .3, 0, (1, .8, .45), g); return s

# ------------------------------------------------------------------ plated dish
def leafplate(s, y=0.):
    s.add(plate(), T(0, y, 0), mat=12, A=H('#dccaa8'), B=H('#7d181c'), C=H('#e0a040'), q=(1.52, 1.90, 48, 0), spec=.5, rim=0)
def banana(s, y=.0):
    u = np.linspace(-1, 1, 40); v = np.linspace(-1, 1, 15); U, V_ = np.meshgrid(u, v, indexing='ij'); w = 1.55*np.sqrt(np.clip(1-np.abs(U)**3.2, 0, 1)); P = np.stack([U*3.3, .03+.05*np.abs(V_)+.03*np.sin(U*9)*np.abs(V_), V_*w], -1); s.add(surf(P, np.stack([(U+1)/2, V_], -1), flip=True), T(0, y, 0)@R('y', .9), mat=7, A=H('#1f6a3a'), B=H('#3f9a48'), C=H('#a8d06a'), q=(34, 0, 0, 0), hatch=0, rim=.3)
def ricedome(s, c, lift=0, y0=.14):
    g = rnd(21); n = 2600; u = g.random(n); ph = g.random(n)*6.283; el = np.arcsin(u)*1.0; r = .70; d = np.stack([np.cos(el)*np.cos(ph), np.sin(el)*.88, np.cos(el)*np.sin(ph)], -1); p = d*r*(1+.03*g.random(n)[:, None])+V(*c)+V(0, y0, 0); nn = nrm(d); tg = nrm(np.cross(nn, nrm(g.random((n, 3))-.5))); b = np.cross(nn, tg); q = .066*(.85+.3*g.random(n)); M = np.zeros((n, 4, 4)); M[:, :3, 0] = tg*q[:, None]; M[:, :3, 1] = nn*q[:, None]; M[:, :3, 2] = -b*q[:, None]; M[:, :3, 3] = p; M[:, 3, 3] = 1
    s.add(grain(), inst_=inst(M), mat=5, A=(1., .92, .74), line=.40, spec=.6, hatch=0); s.add(drops.m, T(*c)@T(0, y0, 0)@Sc(.69, .60, .69), A=(.74, .64, .50), line=.0, hatch=1)
RC = (-.52, .0, -.48)
def dish(s, t, tm=None, kuah=0.):
    """tm: arrival times for each element, None = all there"""
    z = lambda i: 9. if tm is None else t-tm[i]; fall = lambda q, h=3.2, d=.30: (h*(1-ease_in((q+d)/d, 1.8)) if q < 0 else .06*abs(np.sin(q*13))*np.exp(-q*8))
    if z(0) > -.3: ricedome(s, RC)
    for i, (a, r, k) in enumerate([(.1, 1.18, 0), (.75, 1.25, 1), (-.55, 1.2, 2)]):
        q = z(3)-.08*i
        if q > -.3: s.add(lettuce(k), T(r*np.cos(a), .30+fall(q), -r*np.sin(a)-.12)@R('y', a+.2*i)@Sc(.66), mat=16, A=H('#2f8234'), B=H('#62ac3c'), C=H('#a8d070'), hatch=0, rim=.2)
    for k in range(6):
        q = z(1)-.085*k
        if q > -.3: a = .98-.34*k; M = T(.25+.085*k*1.1-.24+.05, .40+fall(q), .36+.20*(k-2.5)*.62+.18)@R('y', .62)@R('z', -.36)@T(-(CUTS[k]+CUTS[k+1])/2*.66, 0, 0)@T((k-2.5)*.25, 0, 0)@Sc(.88); s.add(leg_piece(k), M, mat=2, A=FRY, B=GLZ, q=(1, 1, 1, 1), bump=.9)
    for k in range(7):
        q = z(2)-.095*k
        if q > -.3: a = 2.35+.20*k; r = 1.06; s.add(coin(), T(r*np.cos(a), .22+.018*k+fall(q), r*np.sin(a)*1.0)@R('y', -a)@R('z', .42)@Sc(.27, .065, .27), mat=8)
    for k in range(3):
        q = z(3)-.1-.1*k
        if q > -.3: s.add(tomato_wedge(), T(.72+.20*k, .33+fall(q), -.92+.27*k)@R('y', 2.2-.5*k)@R('x', .9)@Sc(.66), A=H('#d8281a'), spec=.3)
    q = z(6)
    if q > -.5:
        g = rnd(33); n = 46; x = g.random((n, 4)); tt = q-.35*x[:, 3]; Ms = [T(RC[0]+(x[j, 0]-.5)*.85, .80-.40*((x[j, 0]-.5)**2+(x[j, 1]-.5)**2)*1.7+(0 if tt[j] > 0 else min(3.5, -tt[j]*9)), RC[2]+(x[j, 1]-.5)*.85)@R('y', x[j, 2]*6)@R('x', x[j, 3]*2)@Sc(.055, .014, .042) for j in range(n)]; s.add(coin_ring(), inst_=inst(Ms), A=H('#b5601c'), B=H('#7a3410'), spec=.6, line=.6)
@lru_cache(None)
def coin_ring(): return lathe([(.55, -.5), (1., -.5), (1., .5), (.55, .5), (.55, -.5)], 14)
def side_bowls(s, t, q1=9., q2=9., q3=9.):
    sl = lambda q: 3.4*(1-ease_out((q+.35)/.42, 3)) if q < .07 else 0.
    if q1 > -.35: M = T(1.55+sl(q1), .0, 1.75+.4*sl(q1)); s.add(saucer(), M@Sc(.92, 1.15, .92), mat=12, A=H('#143c40'), B=H('#0d282c'), C=H('#f0b040'), q=(.52, .67, 24, 0), spec=.5, rim=.25); s.add(disc(.49, lambda x, z: .012*np.sin(x*18+t)*np.cos(z*17), 16, 50), M@T(0, .245, 0), mat=6, A=(.80, .09, .03), B=(1., .36, .10), C=(1., .5, .2), q=(1., .1, .2, .6), hatch=0)
    if q2 > -.35:
        M = T(-1.55-sl(q2), 0., -2.0-.3*sl(q2)); s.add(bowl(), M@Sc(.92, .85, .92), mat=12, A=H('#f3e3c4'), B=H('#143c40'), C=H('#f0b040'), q=(.90, 1.03, 28, 0), spec=.5, rim=.25); s.add(disc(.88, ripple(t, [(0, 0, t-.3, .02)], .006), 30, 60, True), M@T(0, .58, 0), **BROTH)
        g = rnd(41).random((15, 3)); s.add(coin_ring(), inst_=inst([M@T(.62*(a-.5)*2*.8, .605, .62*(b-.5)*2*.8)@R('y', c*6+t*.1)@Sc(.07, .05, .07) for a, b, c in g]), A=H('#5faa3a'), line=.7)
    if q3 > -.35: M = T(-1.75-sl(q3), 0., 1.95+.3*sl(q3)); s.add(saucer(), M@Sc(.80, 1.1, .80), mat=12, A=H('#8f1d1e'), B=H('#5a1016'), C=H('#f0b040'), q=(.52, .67, 24, 0), spec=.5, rim=.25); s.add(disc(.43, None, 10, 40), M@T(0, .235, 0), **SOYL)
def cloth(s): s.add(plane(3.0, 12), T(0, .004, 0)@R('y', -.35), mat=13, A=H('#7a1226'), B=H('#eab04a'), q=(1.0, 0, 0, 0), hatch=0, rim=0)

def plating(t, D):
    s = Scene(); mood(s, 'gold'); s.rimCol = (.12, .62, .60); s.L = nrm(V(-.55, .85, -.35)); table(s, -.02, A=H('#5a2230'), B=H('#33121f')); s.sctr = V(0, .4, 0); s.srad = 3.6; m = plane(2.9, 12, 2, 2); m['v'][:, 6:8] = m['v'][:, 6:8][:, ::-1]*[4, 1]; s.add(CL.setdefault('c', m), T(0, .0, 0)@R('y', -.42), mat=13, A=H('#7a1226'), B=H('#eab04a'), q=(1., 0, 0, 0), hatch=0, rim=0); banana(s, .01); leafplate(s, .10)
    tm = [0, 2*B, 3*B, 4*B, 5*B, 6*B, 7*B]; s2 = Scene(); dish(s, t, tm)
    for d in s.draws[3+0:]: pass
    l = ease_io((t-B*.28)/.95); wig = .05*np.sin(t*30)*smooth(.0, .1, t)*smooth(.42, .3, t); y = 3.2*(1-ease_in((t+.25)/.25, 2)) if t < 0 else 9.5*l**1.35
    if l < .97: s.add(bowl(), T(RC[0]+.5*l, .24+.72+y, RC[2])@R('y', wig*4)@R('x', np.pi+.35*l)@Sc(.76, .78, .76), mat=12, A=H('#143c40'), B=H('#0d282c'), C=H('#f0b040'), q=(.90, 1.03, 28, 0), spec=.5, rim=.25)
    side_bowls(s, t, t-4.5*B, t-5*B, t-5.5*B); u = glide(t/D); s.eye = lerp(V(.1, 7.6, 1.5), V(-.2, 14.2, 1.5), u); s.tgt = lerp(V(-.35, .2, -.3), V(0, .1, 0), u); s.fov = 33; s.roll = -.50+.62*u; s.aper = 5; s.focus = np.linalg.norm(s.eye-V(0, .4, 0)); shake(s, t, [2*B, 3*B, 4*B], .02)
    steam(s, t+2, (-.5, .8, -.4), 7, 1.6, .6, .7, a=.22*smooth(.8, 1.6, t)); embers(s, t, 40, (0, 2, 0), (5, 4, 6), 17, .3, (1., .8, .4), .014); return s
CL = {}

# ------------------------------------------------------------------ 18 hero
def hero(t, D):
    s = Scene(); mood(s, 'ember'); s.keyCol = (1.16, .92, .62); table(s, -.02); hall(s, t, -8.5, -1.6, n=6); s.fog = (s.fog[0], 15., 34.); s.sctr = V(0, .4, 0); s.srad = 3.5; m = CL.get('c') or plane(2.9, 12, 2, 2)
    if 'c' not in CL: m['v'][:, 6:8] = m['v'][:, 6:8][:, ::-1]*[4, 1]; CL['c'] = m
    s.add(m, T(0, .0, 0)@R('y', -.42), mat=13, A=H('#7a1226'), B=H('#eab04a'), q=(1., 0, 0, 0), hatch=0, rim=0); banana(s, .01); leafplate(s, .10); dish(s, t); side_bowls(s, t)
    a0, a1 = -.62, .40; w = glide(min(1, t/(D-1.1))); k = ease_io((t-(D-2.0))/2.0); a = lerp(a0, a1, w); r = lerp(10.5, 7.4, w); P = V(r*np.sin(a), lerp(5.2, 3.2, w), r*np.cos(a)); F = V(0, .50, .15); foc = V(.10, .60, .55); s.eye = lerp(P, foc+V(.45, .85, 2.15), k); s.tgt = lerp(F, foc, k); s.fov = lerp(35, 30, k); s.focus = np.linalg.norm(s.eye-lerp(V(0, .45, .6), foc+V(0, .1, .2), k)); s.aper = lerp(15, 26, k)
    t0 = 1.7; q = t-t0; out = ease_io((t-4.0)/.7); inn = ease_out((t-(t0-.7))/.8); sp = V(.25+.38*ease_io(q/2.2), 2.0+2.6*(1-inn)+2.6*out, .52+.05*np.sin(t*2))
    if inn > 0 and out < 1: s.add(spoon(), T(*sp)@R('y', -.5)@R('x', -.55*smooth(0, .4, q)*(1-out))@Sc(.95), mat=3, A=H('#d8952e'), q=(0, 0, 0, 0)); s.add(disc(.25, None, 10, 30), T(*sp)@T(0, -.02, 0)@Sc(1.3, 1, .9), **SOYL)
    if q > .15: stream(s, sp+V(-.02, -.06, .26), V(sp[0]-.05, .62, .66), .045, .028, t, .012, head=min(1, (q-.15)/.25), tail=smooth(1.9, 2.25, q), **SOYS)
    for i in range(4): drops(s, t, t0+.42+.4*i, (sp[0], .65, .62), 7, .7, 1.1, .018, 180+i, **SOYS)
    flames(s, [(x, .06, -5.0-.2*abs(x)) for x in np.linspace(-3.4, 3.4, 9)], 1.5, .55, a=1.); glow(s, V(0, .5, -4.6), 3.6, a=.4); steam(s, t+3, (-.45, .8, -.4), 9, 2.2, .5, .6, a=.34*(1-.5*k)); steam(s, t+5, (.2, .7, .4), 6, 1.5, .5, .45, a=.24, sd=3); embers(s, t, 90, (0, 1.6, 0), (7, 5, 7), 18, .42)
    for h, p in ((1.0, V(.5, .72, .5)), (4.7, V(.1, .74, .55)), (D-.35, V(.2, .70, .62))): g = np.exp(-((t-h)/.13)**2); s.fxadd(p, 6, .24*g+.01, None, .2, 0, (1, .8, .4), g)
    return s

SHOTS = [('hook', 3, hook), ('ginger', 5, gingershot), ('mortar', 5, mortarshot), ('pot', 6, potshot), ('marinade', 6, marinade), ('ricefall', 4, ricefall), ('butter', 5, butter), ('stock', 5, stock), ('fire', 3, fire), ('plunge', 5, plunge), ('frying', 5, frying), ('whirl', 5, whirl), ('cucumber', 4, cucumber), ('reveal', 4, reveal), ('honey', 6, honey), ('thecut', 5, thecut), ('plating', 8, plating), ('hero', 9, hero)]
def timeline():
    f = 0; out = []
    for n, b, fn in SHOTS: out.append((n, f, b*20, fn)); f += b*20
    return out, f
