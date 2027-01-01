"""The narrated film: the same kitchen craft as the first film, re-dressed as a daylight illustration and cut to the voice."""
import os, sys, json, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..')]
import numpy as np
from engine import *; from assets import *
_s = importlib.util.spec_from_file_location('inkshots', os.path.join(HERE, '..', 'shots.py')); K = importlib.util.module_from_spec(_s); _s.loader.exec_module(K)
coin_ring = K.coin_ring
from script import LINES
FPS, B, H = 30, 2/3., hexc
OAK, OAKD, SAGE, SAGEI, CREAM, LINE, TILE, GROUT, CAB = map(H, ('#d08a57', '#b06c42', '#82b3a0', '#94bfab', '#efe7d4', '#5c9a80', '#adb07c', '#cdc8a2', '#668f62'))
K.RAW, K.BOIL, K.SOY, K.FRY, K.GLZ = H('#ecc4ab'), H('#e9d2ab'), H('#63341f'), H('#b9692d'), H('#a04f1e')
K.WOODL = dict(mat=1, A=H('#dcae72'), B=H('#c08a50'), q=(0, 0, 0, 0)); K.STONE = dict(mat=4, A=H('#9b9a96'), bump=.9); K.BRASS = dict(mat=12, A=SAGE, B=CREAM, C=CREAM, q=(1.45, 1.40, 0, 0))
LIQ = lambda A, B, sp=.2, z=.18, w=0.: dict(mat=6, A=H(A), B=H(B), q=(1., .45, z, w), spec=sp)
K.SOYL = LIQ('#3a1f16', '#6b4029', .22, .10); K.HONEY = LIQ('#d18a22', '#eec065', .25, .08); K.OIL = LIQ('#8a5c22', '#cf9c48', .26, .30); K.BROTH = LIQ('#d4ad62', '#ecd9a4', .22, .16, -1.)
_st = dict(mat=18, line=.5); K.BROTHS, K.HONEYS, K.SOYS = dict(_st, A=H('#cf9a48'), B=H('#f2d695')), dict(_st, A=H('#c47a16'), B=H('#f3bd4c')), dict(_st, A=H('#33190f'), B=H('#6a3a22'))

def mood(s, k=None):
    s.keyCol, s.rimCol, s.amb = (.80, .74, .59), (.95, .88, .70), (.50, .475, .46); s.L = nrm(V(-.52, .80, .30)); s.RL = nrm(V(.5, .5, -.7)); s.bg = TILE; s.fog = (TILE, 30., 60.); s.bloom = .5; s.thr = .9; s.sat = .95; s.vig = .5; s.ao = .055
def table(s, y=0, **k): s.add(plane(30, 15.6), T(0, y, 2.0), mat=1, A=OAK, B=OAKD, q=(0, 0, 0, 0), texs=1.)
def stove(s, y=0.):
    s.add(plane(14, 9), T(0, y, 0), A=H('#a3a6a0'), spec=.35, gloss=18.); D = dict(A=H('#34363a'), spec=.35, gloss=18.)
    for cx, cz in ((0, 0), (3.9, -.2), (-3.9, -.2), (1.9, -3.4), (-2.1, -3.4)):
        s.add(GR['ring'], T(cx, y, cz), **D); s.add(GR['bars'], T(cx, y, cz), **D)
GR = dict(ring=lathe([(.001, .0), (1.0, 0), (1.02, .05), (.95, .10), (.55, .11), (.50, .17), (.001, .18)], 64),
          bars=merge(*[xf(box(1.15, .09, .13, .03), R('y', a)@T(1.18, .30, 0)) for a in np.arange(8)*np.pi/4], *[xf(box(.10, .30, .10, .02), R('y', a)@T(1.72, .15, 0)) for a in np.arange(8)*np.pi/4]))
def wallplane(w, h): return xf(plane(w, h), R('x', np.pi/2))
WALL = wallplane(26, 13)
JAR = lathe([(.001, 0), (.36, 0), (.40, .05), (.40, .75), (.36, .82), (.38, .84), (.38, .98), (.34, 1.02), (.001, 1.03)], 40); KNOB = xf(lathe([(.001, 0), (.24, 0), (.24, .06), (.17, .09), (.16, .26), (.001, .27)], 32), R('x', np.pi/2))
TIFFIN = lathe([(.001, 0), (.5, 0), (.52, .03), (.52, .42), (.56, .45), (.52, .48), (.52, .90), (.56, .93), (.52, .96), (.52, 1.38), (.56, 1.41), (.50, 1.5), (.2, 1.58), (.08, 1.62), (.10, 1.72), (.001, 1.74)], 48)
def kitchen(s, t=0, z=-7, y=-2.2, *a, low=0., **k):
    """counter, stove and tiled wall behind the table; low shifts it down for stove-top shots"""
    z = -6.9; top = 1.55-low; s.add(WALL, T(0, top+4.4, z-2.2), mat=15, A=TILE, B=GROUT, q=(9., 0, 0, 0))
    s.add(box(26, .22, 2.6, .04), T(0, top, z-1.0), A=H('#e6dcc4'), spec=.3); s.add(box(26, 5, 2.4, .02), T(0, top-2.6, z-1.15), A=CAB, spec=.2)
    for x in (-9.2, -6.4, 5.0, 7.8, 10.6): s.add(box(2.5, 1.0, .10, .04), T(x, top-.85, z+.08), A=tuple(1.10*V(*CAB)), spec=.2); s.add(box(.7, .10, .16, .04), T(x, top-.85, z+.20), A=H('#c79d55'), spec=.5)
    s.add(box(6.6, 5, 2.6, .05), T(-.7, top-2.42, z-.96), A=H('#9ea29c'), spec=.35); s.add(box(6.6, .10, .2, .03), T(-.7, top-1.55, z+.5), A=H('#c79d55'), spec=.5)
    for i in range(6): s.add(KNOB, T(-3.2+i, top-.72, z+.36), A=H('#c9a052'), spec=.6)
    for x in (-2.2, .9): s.add(GR['bars'], T(x, top+.1, z-1.)@Sc(.6), A=H('#34363a'), spec=.3)
    for x, c, sc in ((4.1, '#e9dfc8', 1.15), (5.2, '#b86a48', .9), (-5.5, '#e9dfc8', 1.1), (8.2, '#e9dfc8', 1.3)): s.add(JAR, T(x, top+.1, z-1.2)@Sc(sc), A=H(c), spec=.4)
    s.add(TIFFIN, T(-6.9, top+.1, z-1.1)@Sc(1.15), A=H('#7fb39c'), spec=.5)
def gas(s, pos, h, w=None, col=None, a=1., sd=0): # small blue burner flames only
    pos = np.atleast_2d(pos)
    if pos[0][2] < -2: return
    n = len(pos); g = K.rnd(300+sd); s.fxadd(pos+V(0, .12, 0), 2, .15, .22*(.8+.4*g.random(n)), 0, g.random(n)*9, (1, 1, 1), .85)
_rb = K.rice_bed
def rice_bed(s, *a, **k): _rb(s, *a, **k); s.draws[-1]['A'] = tuple(.90*V(*k.get('col', (.95, .9, .8))))
K.rice_bed = rice_bed
_drops = K.drops; K.drops = lambda s, t, t0, c, n=18, sp=1.8, up=2.2, r=.03, sd=0, *a, **k: _drops(s, t, t0, c, n, sp, up, r*.58, sd, *a, **k); K.drops.m = _drops.m
def steam(s, t, c, n=10, rise=1.6, spread=.5, size=.55, col=None, a=.5, sd=0, sp=.45, start=None): _steam(s, t*.8, c, n, rise, spread, size*.95, (.97, .95, .90), min(a*1.25, .8), sd, sp, start)
_steam = K.steam; nop = lambda *a, **k: None
K.mood, K.table, K.hall, K.embers, K.glow, K.flames, K.steam, K.jadehall = mood, table, kitchen, nop, nop, gas, steam, lambda s, t: kitchen(s, t)
MESH = {}
def _dress_rules():
    st = dict(mat=17, A=H('#b9bcb8'), B=(1, 1, 1)); wood = dict(mat=1, A=H('#b87a48'), B=H('#94592f'), texs=2.)
    return {id(bowl()): dict(mat=12, A=SAGE, B=SAGEI, C=CREAM, q=(1.02, .895, 0, 0), spec=.25), id(plate()): dict(mat=12, A=CREAM, B=LINE, q=(1.90, 1.80, 0, 1)), id(saucer()): dict(mat=12, A=CREAM, B=LINE, q=(.655, .61, 0, 1)),
            id(pot()): dict(mat=12, A=SAGE, B=H('#e9e0cb'), C=CREAM, q=(1.45, 1.40, 0, 0)), id(pot_lid()): dict(mat=12, A=SAGE, B=SAGE, C=H('#c79d55'), q=(0, .575, 0, 0)),
            id(wok()): dict(mat=12, A=H('#5b5e5e'), B=H('#4a4d4c'), C=H('#c3c5c0'), q=(2.0, .985, 0, 0), spec=.3), id(wok_ear()): dict(mat=3, A=H('#a9aca8'), q=(0, 0, 0, 0)),
            id(cleaver()): st, id(cleaver_handle()): wood, id(cleaver_ferrule()): dict(mat=3, A=H('#a9aca8'), q=(0, 0, 0, 0)), id(spoon()): dict(mat=1, A=H('#c98f55'), B=H('#a96c3a'), q=(0, 0, 0, 0), texs=1.5), id(skimmer()): dict(mat=3, A=H('#b4b7b2'), q=(0, 0, 0, 0)),
            id(pestle()): dict(mat=4, A=H('#a5a4a0'), bump=.7), id(chilli()): dict(mat=11, A=H('#c5301f'), B=H('#a3231b')), id(chilli_stem()): dict(A=H('#6f9150')), id(anise()): dict(mat=14, A=H('#8a5030'), B=H('#6b3a22'), C=H('#a86a40'), spec=.3), id(cinnamon()): dict(mat=14, A=H('#a8693c'), B=H('#8a512c'), C=H('#c08a58'), spec=.1, bump=.8), id(cardamom()): dict(mat=14, A=H('#a9b070'), B=H('#8c9656'), C=H('#c5c890'), spec=.1),
            id(clove()): dict(mat=14, A=H('#f3e8d2'), B=H('#e6d2b4'), C=H('#f9f2e2'), spec=.3), id(bulb()): dict(mat=14, A=H('#f0e6d4'), B=H('#dcc8ba'), C=H('#c9a0a4'), spec=.1, bump=.5), id(shallot()): dict(mat=14, A=H('#a8506a'), B=H('#8a3c58'), C=H('#c98098'), spec=.3), id(pandan_knot()): dict(mat=7, A=H('#4f8442'), B=H('#7ba35a'), C=H('#a9c080'), q=(18, 0, 0, 0)),
            id(tomato_wedge()): dict(mat=11, A=H('#c8402c'), B=H('#b83424'), spec=.3), id(grain()): dict(mat=5, spec=.3)}
def dress(s):
    if not MESH: MESH.update(_dress_rules()); MESH.update({id(lettuce(k)): dict(mat=16, A=H('#5f9446'), B=H('#8fb865'), C=H('#d3deaa')) for k in range(3)})
    for d in s.draws:
        r = MESH.get(id(d['mesh']))
        if r: keep = tuple(lerp(d['A'], V(.99, .97, .91), .62)) if d['mesh'] is grain() else None; d.update(r); d['A'] = keep or d['A']
        if d['mat'] == 10: d['A'], d['B'] = H('#cda678'), H('#b58a5c')
        if d['mat'] == 7 and id(d['mesh']) not in MESH: d['A'], d['B'], d['C'] = H('#4f8a52'), H('#6fa468'), H('#b4c98a')
        if d['mat'] == 13: d['A'], d['B'] = H('#4f8078'), H('#ead9b0')
        if d['mat'] == 2: d['bump'] = (.95-.28*d['q'][2]) if d['q'][1] > .5 else .75
        if d['mat'] == 14 and d['mesh'].get('dyn'): d.update(mat=19, A=H('#efe0b4'), B=H('#dcc68c'), C=H('#faf3dc'), bump=0.)
    if not getattr(s, 'own', False): s.keyCol, s.rimCol, s.amb = (.80, .74, .59), (.95, .88, .70), (.50, .475, .46)
    s.aper = min(s.aper, 13.); s.roll *= .5; s.heat = 0; s.wipe = 0; s.fade = 1.
    return s
def warp(fn, D0): return lambda t, D: fn(t*D0/D, D0)

# ---------------------------------------------------------------- new: the sink
def place(s, sub, M):
    for d in sub.draws:
        i = d['inst'].copy(); n = len(i); m = np.zeros((n, 4, 4)); m[:, :3] = i[:, :12].reshape(n, 3, 4); m[:, 3, 3] = 1; i[:, :12] = (M@m)[:, :3].reshape(n, 12); e = dict(d); e['inst'] = i; e['objid'] = None; e.pop('mesh'); ins = e.pop('inst'); s.add(d['mesh'], inst_=ins, **e)
def _sink():
    n = 60; u = np.linspace(-1, 1, n); X, Z = np.meshgrid(u*3.4, u*2.9, indexing='ij'); d = np.maximum(np.abs(X)/3.4, np.abs(Z)/2.9); y = 1.9*smooth(.80, 1.0, d)**1.2-.10*np.exp(-(X**2+Z**2)*1.2); return surf(np.stack([X, y, Z], -1), flip=True)
SINK = _sink(); DRAIN = lathe([(.001, .015), (.30, .015), (.33, .0), (.36, .05), (.46, .07), (.52, .03), (.53, 0)], 64); HOLES = merge(*[xf(disc(.045, None, 3, 16), T(r*np.cos(a), .021, r*np.sin(a))) for r, k in ((0, 1), (.10, 6), (.21, 12)) for a in np.arange(k)*6.2832/k])
def sink(t, D):
    t, D = t+.35, D+.35
    s = Scene(); mood(s); s.sctr = V(0, .8, 0); s.srad = 4.2; s.add(SINK, mat=3, A=H('#b3b7b4'), q=(0, 0, 0, 0)); s.add(box(26, .5, 6, .03), T(0, 1.68, -5.9), A=H('#e6dcc4'), spec=.3); s.add(box(26, .5, 6, .03), T(0, 1.68, 5.9), A=H('#e6dcc4'), spec=.3); [s.add(box(9, .5, 6, .03), T(x, 1.68, 0), A=H('#e6dcc4'), spec=.3) for x in (-7.9, 7.9)]; s.add(WALL, T(0, 6, -8.9), mat=15, A=TILE, B=GROUT, q=(9., 0, 0, 0))
    s.add(DRAIN, T(.1, -.09, .35), mat=3, A=H('#a2a6a3'), q=(0, 0, 0, 0)); s.add(HOLES, T(.1, -.075, .35), A=H('#26282a'), spec=0.)
    k = ease_io((t+.5)/1.1); M = T(1.55, 3.45-.15*k, -.45)@R('y', .35)@R('z', .55+.72*k+.05*np.sin(t*1.3))@Sc(.92)@T(0, -.75, 0); s.add(pot(), M, **K.BRASS); lip = (M@V(-1.42, 1.40, 0, 1))[:3]; out = smooth(D-.9, D-.2, t)
    s.add(disc(1.32, None, 20, 60), M@T(-.12, .98-.30*t/D, 0)@R('z', -(.55+.72*k)*.55), **K.BROTH)
    bot = V(.05, -.02, .30); th = (1-out)**.7
    if t > .0: # wide sheet of broth falling in an arc
        u = np.linspace(0, 1, 46); p = lip+(bot-lip)*np.stack([u**.72, u**1.9, u**.72], -1); p[:, 0] += .03*np.sin(u*9-t*9)*u; r = (.20*(1-u)+.085+.02*np.sin(u*14-t*15))*(.25+.75*th); r[-5:] *= [1.05, 1.2, 1.45, 1.9, 2.6]; s.add(tube(p, r, 16, dyn=True, up=(0, 0, 1)), **K.BROTHS)
    pr = .55+.75*smooth(0, 1.2, t)-.85*out; f = K.ripple(t, [(0, 0, .15*i, .05) for i in range(int(D/.15))], .012); s.add(disc(pr, lambda x, z: f(x, z)*1.0-.06*np.exp(-(x*x+z*z)*9)+.03*np.sqrt(np.clip(1-(x*x+z*z)/pr**2, 0, 1))+.016*np.sin(np.arctan2(z, x)*2+np.hypot(x, z)*9+t*8), 50, 100, True), T(.1, -.055, .35)@Sc(1, 1, .9), **K.BROTH)
    for i in range(9): K.drops(s, t, .1+.42*i, (.05, .05, .35), 12, 1.9, 2.0, .035, 700+i, floor=-.05, **K.BROTHS)
    t0 = 1.15; q = (t-t0)/(D-t0-.15) # the plate of nasi ayam leaves with the water
    if q > 0:
        sub = Scene(); K.leafplate(sub, 0); K.dish(sub, 0.); a = ease_in(min(1, q*2.2), 1.6); pth = lerp(lip+V(-.05, .18, 0), V(.55, .28, .30), a); pth[1] = lip[1]+.18+(.28-lip[1])*a*a; w = np.clip((q-.45)/.50, 0, 1); ang = 5.5*w*w; rad = .55*(1-w)
        if w > 0: pth = V(.1+rad*np.cos(ang), .22-.35*ease_in(w, 2.5), .35-rad*np.sin(ang)*.9)
        place(s, sub, T(*pth)@R('y', .5+ang)@R('z', .7*(1-a)+.25*w*np.cos(ang))@R('x', .25*w)@Sc(.44*(1-.80*ease_in(w, 2.2))))
    steam(s, t+3, (.1, .5, .2), 9, 2.4, .8, .7, a=.35); u = K.glide(t/D); s.eye = lerp(V(-1.2, 5.6, 5.9), V(-.5, 5.1, 4.1), u); s.tgt = lerp(V(.35, 1.25, 0), V(.15, .45, .2), u); s.fov = 40; s.aper = 7; s.focus = np.linalg.norm(s.eye-V(.1, .4, .3)); return s

# ---------------------------------------------------------------- new: stock close-up
def stockclose(t, D):
    s = Scene(); mood(s); stove(s, -.36); s.sctr = V(0, .9, 0); s.srad = 3.; s.add(pot(), T(0, 0, 0), **K.BRASS); lev = 1.10; up = ease_io((t-.25)/1.1); tip = ease_io((t-1.55)/.6); f = K.ripple(t, [(.25, .25, 1.75+.18*i, .05) for i in range(6)], .012); s.add(disc(1.33, f, 60, 120, True), T(0, lev, 0), **K.BROTH)
    for x, z, r in ((-.45, -.35, .7), (.35, -.62, 2.9)): K.leg_at(s, T(x, lev-.10+.02*np.sin(t*2+r), z)@R('y', r)@Sc(.72), 1, 0, .25, 2, K.RAW, K.BOIL)
    for x, z in ((-.9, .35), (.1, -.05), (.9, -.1)): s.add(ginger(K.GC[1], K.GC[0]), T(x, lev+.03, z)@R('y', x*5+t*.2)@R('z', 1.5)@Sc(.55)@T(-.8, 0, 0), mat=10)
    M = T(.30, lev-.05+.95*up, .28)@R('y', -.45)@R('x', .95*tip); s.add(LADLE, M, mat=3, A=H('#b4b7b2'), q=(0, 0, 0, 0)); s.add(disc(.36*(1-.25*tip), None, 12, 40), M@T(0, -.06-.06*tip, 0), **K.BROTH)
    if t > 1.7: lp_ = (M@V(-.02, -.02, .42, 1))[:3]; K.stream(s, lp_, (lp_[0], lev, lp_[2]+.10), .075, .05, t, .012, head=min(1, (t-1.7)/.18), lumps=.05, **K.BROTHS)
    for i in range(4): K.drops(s, t, 1.9+.3*i, (.30, lev, .75), 8, .9, 1.3, .022, 730+i, floor=lev-.02, **K.BROTHS)
    K.boilb(s, t, lev+.03, 1.25, 34, 1, (.96, .84, .58), .05, .7); steam(s, t+3, (0, lev+.1, 0), 9, 2., .8, .7, a=.35); u = K.glide(t/D); s.eye = lerp(V(-.9, 3.9, 3.7), V(.2, 3.2, 3.6), u); s.tgt = lerp(V(0, 1.15, 0), V(.15, 1.35, .15), u); s.fov = 34; s.aper = 10; s.focus = np.linalg.norm(s.eye-V(.25, 1.4, .3)); return s
LADLE = merge(lathe([(.001, -.30)]+[(.44*np.sin(a), -.30*np.cos(a)) for a in np.linspace(.1, np.pi/2, 14)]+[(.455, .01)]+[(.42*np.sin(a), -.27*np.cos(a)) for a in np.linspace(np.pi/2, .1, 14)]+[(.001, -.27)], 48), tube(curve([(.43, 0, 0), (.62, .22, 0), (.95, 1.0, 0), (1.5, 2.7, 0)], 30), .045, 12, flat=.6))

# ---------------------------------------------------------------- new: into the oil
def wokset(s, t, lv=.62): stove(s, -.62); s.add(wok(), A=(1, 1, 1)); s.add(wok_ear(), A=(1, 1, 1)); s.add(disc(1.51, K.ripple(t, [], .010), 50, 120, True), T(0, lv, 0), **K.OIL)
TONG = merge(*[tube(curve([(s*.16, 2.7, 0), (s*.34, 1.5, 0), (s*.40, .6, 0), (s*.24, 0, 0)], 30), np.linspace(.05, .075, 30), 10, flat=.45) for s in (1, -1)])
def intooil(t, D):
    s = Scene(); mood(s); wokset(s, t); kitchen(s, t, low=2.1); s.sctr = V(0, 1., 0); s.srad = 3.1; k = ease_io(t/(D*.92)); y = 2.75-1.72*k-.35*ease_in((t-D*.72)/(D*.28), 2); M = T(.0, y, .1)@R('y', .25)@R('z', -.42+.25*k)@Sc(.80); K.leg_at(s, M, 0, 0, .9, 2, K.SOY, K.SOY); s.add(TONG, T(-.48, y+.06, .1)@R('y', .25+np.pi/2)@R('x', .10), mat=3, A=H('#b4b7b2'), q=(0, 0, 0, 0)); K.boilb(s, t, .655, 1.5, 26, 3, (.95, .80, .45), .035, .7)
    for i in range(3): q = (t*1.3+i*.37) % 1; yy = y-.35-q*q*2.; (yy > .62) and s.add(K.drops.m, T(.1+.25*(i-1), yy, .1)@Sc(.022, .036, .022), **K.SOYS)
    u = K.glide(t/D); s.eye = lerp(V(-.9, 2.9, 5.4), V(-.5, 2.5, 4.6), u); s.tgt = lerp(V(0, 1.55, 0), V(0, 1.10, 0), u); s.fov = 37; s.aper = 11; s.focus = np.linalg.norm(s.eye-V(0, y, .3)); steam(s, t+2, (0, .8, 0), 6, 2., .8, .6, a=.25); return s

# ---------------------------------------------------------------- new: soup
def soup(t, D):
    s = Scene(); mood(s); table(s, -.02); kitchen(s, t); s.sctr = V(0, .7, 0); s.srad = 2.8; BW = Sc(1.45, 1.15, 1.45); s.add(bowl(), BW); on = 1.05
    lv = .30+.52*ease_io((t-.15)/(D*.62)); src = [(.18, .05, .25+.16*i, .035) for i in range(int(D*.55/.16))]; f = K.ripple(t, src, .008); R_ = 1.02+.42*smooth(.3, .82, lv)
    pu = ease_out((t-on)/.5) if t > on else 0; fall = max(0, on-t)*6
    s.add(disc(R_, f, 50, 110, True), T(0, lv, 0), **K.BROTH)
    if t > on-.55: rr = .34+.55*ease_out((t-on)/1.6, 2)*(t > on); hh = .30*(1-.90*ease_out((t-on)/1.3, 2)*(t > on)); sk = .05*smooth(on+.9, on+1.9, t); s.add(disc(rr, lambda x, z: hh*np.sqrt(np.clip(1-(x*x+z*z)/rr**2, 0, 1))+.02*noise(np.stack([x*8, z*8, 0*x], -1))*(hh+.2), 40, 80, True), T(-.28, lv+fall+.004-sk, .10), mat=19, A=H('#ecdcae'), B=H('#dfc88c'), C=H('#f5ebc8'))
    K.stream(s, (.34, 4.4, -.25), (.18, lv, .05), .085, .052, t, .03, head=min(1, .4+t/.3), tail=smooth(D*.55, D*.72, t), lumps=.06, **K.BROTHS)
    for i in range(6): K.drops(s, t, .25+.3*i, (.18, lv, .05), 9, 1., 1.5, .024, 760+i, floor=lv, **K.BROTHS)
    K.drops(s, t, on, (-.28, lv, .1), 14, 1.2, 1.7, .03, 770, floor=lv, **K.BROTHS); g = K.rnd(51).random((22, 4)); h = D*.66
    M = []
    for a, b, c, d in g: ti = h+.45*d; an = a*6.283; r = 1.05*np.sqrt(b); q = t-ti; M.append(T(r*np.cos(an), lv+.03+(0 if q > 0 else min(4, -q*9)), r*np.sin(an))@R('y', c*6)@R('x', 0 if q > 0 else q*8)@Sc(.066, .05, .066))
    s.add(coin_ring(), inst_=inst(M), A=H('#7fab55'), spec=.3); s.add(xf(bulb(), np.eye(4)), T(1.9, .30, -1.15)@R('z', -.9)@Sc(1.35), mat=14, A=H('#c98a4a'), B=H('#b5713a'), C=H('#dca868'), spec=.4); s.add(shallot(), T(-1.95, .22, -1.0)@R('z', 1.3))
    steam(s, t+3, (0, lv+.1, 0), 9, 2., .7, .65, a=.38); u = K.glide(t/D); a = -.35+.6*u; r = 4.5-.7*u; s.eye = V(r*np.sin(a), 3.9-.5*u, r*np.cos(a)*.92); s.tgt = V(0, .70, 0); s.fov = 36; s.aper = 9; s.focus = np.linalg.norm(s.eye-V(0, .8, .4)); return s

# ---------------------------------------------------------------- re-dressed shots that need their own timing
def stoved(fn, y=-.36, low=2.2, wall=True):
    def g(t, D):
        old = K.table, K.hall; K.table = lambda s, yy=0, **k: stove(s, y); K.hall = lambda s, t, *a, **k: kitchen(s, t, low=low) if wall else None
        try: return fn(t, D)
        finally: K.table, K.hall = old
    return g
CUT = [1.02, 1.42, 1.62, 1.82, 2.02]
def thecut(t, D): # the voice says "listen", then only the knife speaks
    old = [B*i for i in (1, 2, 2.5, 3, 3.5)]; x = np.interp(t, [0]+CUT+[CUT[-1]+1.0, D], [0]+old+[3.18, 3.33]); s = K.thecut(float(x), 10/3.); u = ease_io((t-CUT[-1]-.2)/(D-CUT[-1]-.4)); v = max(0, t-CUT[-1]-.5); s.eye = s.eye+V(-.25, .15, -.75)*u+V(-.16, .05, -.07)*v; s.tgt = s.tgt+V(-.05, 0, .02)*v; s.focus = np.linalg.norm(s.eye-V(.1, .5, .4)); return s
def plating(t, D):
    w = WORDS.get('plating', [0, 1, 2.1, 3.3]); o = np.array([0, 2*B, 3*B, 4*B, 4.5*B, 5*B, 5.5*B, 6*B, 8*B]); n = np.array([0, w[1], w[2], w[3], w[3]+.25, w[3]+.45, w[3]+.65, w[3]+.55, D]); s = K.plating(float(np.interp(t, n, o)), 16/3.); u = K.glide(t/D); s.eye = lerp(V(.1, 7.8, 3.6), V(-.2, 11.9, 6.0), u); s.tgt = lerp(V(-.35, .2, -.2), V(0, .1, .1), u); s.roll = -.25+.30*u; return s
def reveal(t, D):
    s = stoved(K.reveal)(t*.62 if t < 2.2 else 1.364+(t-2.2)*.45, 8/3.); q = t-2.0
    if q > 0: # a wooden spoon turns the rice over
        up = ease_io((q-.55)/1.1); d = ease_io(q/.6); M = T(.42, 2.9-1.55*d+1.05*up, .62)@R('y', -.35)@R('z', -.18+.10*up)@Sc(1.05); s.add(spoon(), M); g = K.rnd(61); n = 420; r = np.sqrt(g.random(n)); a = g.random(n)*6.283; gm = []
        if up > .02:
            for i in range(n): x, z = .40*r[i]*np.cos(a[i]), .26*r[i]*np.sin(a[i]); y = .02+.24*(1-r[i]**2)*g.random()**.4; gm.append(M@T(x, y, z)@R('y', g.random()*6.28)@R('z', (g.random()-.5)*1.3)@Sc(.075))
            s.add(grain(), inst_=inst(gm), A=(.93, .88, .76))
    u = K.glide(t/D); s.eye = lerp(V(-.9, 2.5, 5.2), V(.35, 3.25, 3.7), u); s.tgt = lerp(V(0, 1.65, 0), V(.1, 1.55, .1), u); s.focus = np.linalg.norm(s.eye-V(.2, 1.4, .6)); return s
def stockpour(t, D): # stock in, pandan, lid
    s = Scene(); mood(s); stove(s, -.36); kitchen(s, t, low=2.2); s.sctr = V(0, .9, 0); s.srad = 2.8; s.add(pot(), **K.BRASS); K.rice_bed(s, .74, 1.36, 4600, 1, col=(.93, .84, .62)); K.spices(s, t, .84, None, 1.05); hp, hl = 4.45, D-1.15
    e = 3.35; lv = .66+.33*ease_io((t-.2)/e); src = [(.3, .05, .3+.22*i, .045) for i in range(15)]+[(0, 0, hp, .13)]
    if t > .2: s.add(disc(1.36, K.ripple(t, src, .010), 60, 120, True), T(0, lv, 0), **K.BROTH)
    K.stream(s, (.62, 4.8, -.35), (.3, lv, .05), .085, .050, t, .035, head=min(1, t/.3), tail=smooth(e-.4, e+.1, t), lumps=.06, **K.BROTHS)
    for i in range(13): K.drops(s, t, .32+.24*i, (.3, lv, .05), 9, 1.1, 1.6, .028, 50+i, floor=lv, **K.BROTHS)
    f = max(0, hp-t); y = lv+.10+4.2*f+(0 if t < hp else -.14*np.exp(-(t-hp)*4)*np.sin((t-hp)*10)); (f < .9) and s.add(pandan_knot(), T(0, y, .05)@R('y', .5+f*2.5)@R('x', f*1.5)@Sc(.72)); K.drops(s, t, hp, (0, lv, 0), 24, 1.8, 2.3, .036, 60, floor=lv, **K.BROTHS)
    g = hl-t; y = 1.44+(3.6*ease_in(np.clip(g/.7, 0, 1), 1.7) if g > 0 else .03*abs(np.sin(g*22))*np.exp(g*8)); (g < .7) and s.add(pot_lid(), T(0, y, 0)@R('z', .18*np.clip(g/.7, 0, 1)))
    u = K.glide(t/D); s.eye = lerp(V(-1.7, 3.7, 4.6), V(.9, 4.3, 4.3), u); s.tgt = lerp(V(0, 1.0, 0), V(0, 1.12, 0), u); s.fov = 36; s.focus = np.linalg.norm(s.eye-V(0, 1., .3)); s.aper = 9; steam(s, t+2, (0, 1.1, 0), 8, 1.8, .8, .65, a=.33*(g > .3)); return s
def plunge(t, D):
    s = K.plunge(.34+t*.60, 10/3.); s.keyCol, s.amb = (.80, .66, .38), (.60, .44, .22); s.bg = H('#c98f38'); s.fog = (H('#c98f38'), 4.4, 9.5); s.gobo = 0.; s.vig = .7
    s.own = True; s.draws[0].update(A=H('#d9a548'), B=H('#f5dc9a'), spec=.3); return s
def honey(t, D):
    return K.honey(t*4./D, 4.)
def hero(t, D):
    s = K.hero(t*6./D, 6.); return s

WARP = lambda f, d: warp(f, d)
def friedset(t, D):
    old = K.disc; K.disc = lambda r, *a, **k: disc(1.51 if r == 1.66 else r, *a, **k)
    try: return K.frying(t, D)
    finally: K.disc = old
def butterset(t, D):
    s = K.butter(t, D)
    for d in s.draws:
        if d['mat'] == 4: d.update(mat=0, A=H('#e9e0cb'), spec=.3)
        if d['mat'] == 6: d.update(A=H('#dba23a'), B=H('#f3d98c'), spec=.24, q=(1., .6, .16, 0))
        if d['mat'] == 0 and abs(d['A'][0]-1) < .01: d.update(A=H('#f2dc98'), spec=.3)
    return s
def ricebg(t, D): s = K.ricefall(t, D); kitchen(s, t); s.L = nrm(V(-.45, .8, .40)); return s
SHOTFN = dict(sink=sink, ginger=WARP(K.gingershot, 10/3.), mortar=WARP(K.mortarshot, 10/3.), marinade=WARP(K.marinade, 4.), ricefall=WARP(ricebg, 8/3.), butter=stoved(WARP(butterset, 10/3.)), stock=stockpour, frying=stoved(WARP(friedset, 10/3.), -.62), soup=soup, whirl=WARP(K.whirl, 10/3.), cucumber=WARP(K.cucumber, 8/3.), reveal=reveal, honey=honey, thecut=thecut, plating=plating, hero=hero,
              pot=stoved(lambda t, D: K.potshot(.45+t*3.45/D, 4.)), potclose=stockclose, drop=intooil, plunge=plunge)
WORDS = {}
def timeline(cue=None):
    """frames for each picture shot, from the recorded voice"""
    cue = cue or json.load(open(os.environ['CUE'])); WORDS.update(cue.get('_words', {})); out = []; f = 0
    for name, _ in LINES:
        ph = cue[name]; d = [a+b for a, b, _ in ph]; parts = [(name, sum(d))]
        if name == 'pot': parts = [('pot', sum(d[:-1])), ('potclose', d[-1])]
        if name == 'plunge': parts = [('drop', sum(d[:-1])*.72), ('plunge', sum(d)-sum(d[:-1])*.72)]
        for n, x in parts: k = int(round(x*FPS)); out.append((n, f, k, (lambda fn: lambda t, D: dress(fn(t, D)))(SHOTFN[n]))); f += k
    return out, f
