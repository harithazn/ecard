"""Props and building blocks for the four films, on top of the v2 kitchen."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
import shaders, film                      # v3 shaders must be loaded before the v2 modules ask for them
V2DIR = os.path.join(HERE, '..', 'v2'); import importlib.util
def _load(name, path): s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m
_load('engine', V2DIR+'/engine.py'); _real = sys.modules['script']; sys.modules['script'] = _load('script', V2DIR+'/script.py'); M2 = _load('v2shots', V2DIR+'/shots.py'); sys.modules['script'] = _real
sys.path.insert(0, HERE)
import numpy as np
from engine import *; from assets import *
Vec = sys.modules['engine'].V; K = M2.K; LIQ = M2.LIQ; SAGE, SAGEI, CREAM, OAK, OAKD, TILE = M2.SAGE, M2.SAGEI, M2.CREAM, M2.OAK, M2.OAKD, M2.TILE
kitchen, stove, wokset, place, steam, glide = M2.kitchen, M2.stove, M2.wokset, M2.place, M2.steam, K.glide; FPS = 30; H = hexc
CHOC, CHOCD, MILK = H('#5a3320'), H('#40231a'), H('#f6ecd4'); NOBUMP = dict(bump=0.)

# ---------------------------------------------------------------- meshes
@lru_cache(None)
def marie(): return lathe([(.001, -.07), (.95, -.07), (1., -.03), (1., .03), (.95, .07), (.001, .07)], 180, mod=lambda a, y: 1+.016*np.cos(a*30))
def _shard(k):
    def f(p):
        r = np.hypot(p[..., 0], p[..., 2]); a = np.arctan2(p[..., 2], p[..., 0]); d = np.maximum(r-1-.014*np.cos(a*30), np.abs(p[..., 1])-.07); n = np.stack([p[..., 0]*3, 0*r, p[..., 2]*3], -1); jx = p[..., 0]+.16*(noise(n+3)-.5); jz = p[..., 2]+.16*(noise(n+11)-.5); q = [(-jx, -jz), (jx, -jz), (-jx, jz), (jx, jz)][k]; return np.maximum(d, np.maximum(q[0], q[1])+.012)
    return f
@lru_cache(None)
def shard(k):
    def at(v, n): c = np.ones((len(v), 4)); r = np.hypot(v[:, 0], v[:, 2]); c[(np.abs(n[:, 1]) < .6) & (r < .955), 3] = 0; return None, c
    return mesh_sdf(f'shard{k}', _shard(k), (-1.08, -.11, -1.08), (1.08, .11, 1.08), .022, at)
@lru_cache(None)
def tray(): return merge(xf(box(3.3, .07, 3.3, .02), T(0, .035, 0)), *[xf(box(3.3, .78, .07, .02), R('y', a)@T(0, .39, 1.62)) for a in np.arange(4)*np.pi/2], *[xf(tube([(-1.68, 0, 0), (0, 0, 0), (1.68, 0, 0)], .05, 10), R('y', a)@T(0, .79, 1.64)) for a in np.arange(4)*np.pi/2])
@lru_cache(None)
def eggcup(): a = np.linspace(.02, 1.62, 26); return lathe([(.30*np.sin(x), -.37*np.cos(x)) for x in a]+[(.285*np.sin(x), -.355*np.cos(x)) for x in a[::-1]], 72, 60, mod=lambda a, y: 1+0*a)
@lru_cache(None)
def mould(): return lathe([(.001, 0), (.92, 0), (1.0, .05), (1.14, .95), (1.24, .97), (1.25, 1.01), (1.13, 1.0), (1.10, .95), (.97, .09), (.90, .05), (.001, .05)], 128)
def pudding_mesh(sx=0., sz=0., sq=1., cut=None):
    """turned-out pudding, wide at the base; sx, sz shear the top for the wobble"""
    pr = np.array([(1.10, 0.), (1.085, .10), (1.06, .30), (1.03, .50), (1.0, .70), (.975, .80), (.93, .865), (.85, .895), (.6, .90), (.3, .90), (.001, .90)]); m = lathe([(r, y) for r, y in pr], 110, 80); v = m['v'].copy(); y = v[:, 1]; w = (y/.9)**1.6; v[:, 0] = v[:, 0]*(1+(1-sq)*.35*np.sin(np.pi*y/.9))+sx*w; v[:, 2] = v[:, 2]*(1+(1-sq)*.35*np.sin(np.pi*y/.9))+sz*w; v[:, 1] = y*sq; return dict(v=v, i=m['i'], dyn=True)
def _pudcut(p):
    r = np.hypot(p[..., 0], p[..., 2]); R_ = 1.10-.13*np.clip(p[..., 1]/.9, 0, 1); d = smax(r-R_, np.abs(p[..., 1]-.45)-.45, .07); a = np.maximum(-(p[..., 2]*np.cos(.55)-p[..., 0]*np.sin(.55)), (p[..., 2]*-np.cos(.55)-p[..., 0]*np.sin(.55))*-1); return d
@lru_cache(None)
def pudding_open(): return mesh_sdf('pudopen', lambda p: np.maximum(_pudcut(p), -np.maximum(-p[..., 0]*.52-p[..., 2]*.855, p[..., 0]*.52-p[..., 2]*.855)), (-1.2, -.05, -1.2), (1.2, 1., 1.2), .022)
@lru_cache(None)
def pudding_wedge(): return mesh_sdf('pudwedge', lambda p: np.maximum(_pudcut(p), np.maximum(-p[..., 0]*.52-p[..., 2]*.855, p[..., 0]*.52-p[..., 2]*.855)+.03), (-1.2, -.05, -.1), (1.2, 1., 1.2), .02)
@lru_cache(None)
def sieve():
    R0 = .95; o = [tube(np.stack([R0*np.cos(a), 0*a, R0*np.sin(a)], -1), .05, 10, cap=False) for a in [np.linspace(0, 2*np.pi, 80)]]; f = lambda x, z: -.62*np.sqrt(np.clip(1-(x*x+z*z)/R0**2, 0, 1))
    for c in np.linspace(-.86, .86, 19):
        w = np.sqrt(R0**2-c*c); t = np.linspace(-w, w, 26); o += [tube(np.stack([t, f(t, 0*t+c), 0*t+c], -1), .009, 5, cap=False), tube(np.stack([0*t+c, f(0*t+c, t), t], -1), .009, 5, cap=False)]
    o.append(tube(curve([(R0, 0, 0), (1.5, .10, 0), (2.6, .35, 0), (3.6, .6, 0)], 20), .06, 10)); return merge(*o)
@lru_cache(None)
def prawn():
    a = np.linspace(-.25, 3.7, 70); rr = .40-.03*a; c = np.stack([rr*np.cos(a)*1.15, rr*np.sin(a), 0*a], -1); s = np.linspace(0, 1, 70); m = tube(c, (.155*(1-s)**.55*smooth(-.04, .10, s)+.035)*(1+.07*np.abs(np.sin(s*7*np.pi))), 20, flat=.9); e = c[-1]; d = nrm(c[-1]-c[-4]); ang = np.arctan2(d[1], d[0]); fans = []
    for k in (-.5, 0, .5): f = xf(ellipsoid(.17, .018, .065, 9, 8), T(*e)@R('z', ang)@R('y', k)@T(.13, 0, 0)); f['v'][:, 6] = 1.; fans.append(f)
    return merge(m, *fans)
@lru_cache(None)
def sprout():
    p = curve([(-.5, 0, 0), (-.2, .07, .03), (.15, -.02, .08), (.45, .05, 0)], 20); return merge(xf(tube(p, np.linspace(.018, .045, 20), 8), np.eye(4), col=(.97, .95, .88)), xf(ellipsoid(.10, .065, .06, 8, 8), T(.52, .06, 0), col=(.90, .80, .42)))
@lru_cache(None)
def chive(): return tube([(-.16, 0, 0), (0, .004, 0), (.16, 0, 0)], .032, 8)
@lru_cache(None)
def icecube(): return mesh_sdf('ice', lambda p: np.max(np.abs(p)-.19, -1)-.06-(noise(p*7)-.5)*.03 if False else np.linalg.norm(np.maximum(np.abs(p)-.17, 0), axis=-1)-.075-(noise(p*7)-.5)*.025, (-.32,)*3, (.32,)*3, .016)
def _frit(seed):
    g = np.random.default_rng(seed); n = 9; a = np.arange(n)*6.283/n+g.random(n)*.5; r = .40+.18*g.random(n); z = .16+.10*g.random(n); st = [(r[i]*np.cos(a[i]), r[i]*np.sin(a[i]), z[i]) for i in range(n)]; ex = [((.72+.16*g.random())*np.cos(b), (.72+.16*g.random())*np.sin(b), .05+.05*g.random()) for b in g.random(11)*6.283]
    def f(p):
        d = ell(p, (0, 0, 0), (.58, .20, .55))
        for x, zz, q in st: d = smin(d, ell(p, (x, 0, zz), (q*1.15, .13, q*1.15)), .09)
        for x, zz, q in ex: d = smin(d, ell(p, (x, -.02, zz), (q*1.3, .05, q*1.3)), .05)
        return d-(noise(p*6+seed)-.5)*.10-(noise(p*14+seed)-.5)*.05
    return f
@lru_cache(None)
def fritter(seed=0): return mesh_sdf(f'frit{seed}', _frit(seed), (-1.1, -.34, -1.1), (1.1, .36, 1.1), .019)
@lru_cache(None)
def fritter_half(seed, sg, flat=1.):
    f0 = _frit(seed); f = lambda p: np.maximum(f0(p*np.array([1, 1/flat, 1]))*min(flat, 1.), sg*(p[..., 0]+.07*(noise(p*5)-.5)))
    def at(v, n): c = np.ones((len(v), 4)); c[(np.abs(v[:, 0]) < .05) & (np.abs(n[:, 0]) > .55), 3] = 0; return None, c
    return mesh_sdf(f'frith{seed}_{sg}_{flat}', f, (-1.1, -.40*flat-.05, -1.1), (1.1, .42*flat+.05, 1.1), .017, at)
@lru_cache(None)
def ring(): return lathe([(.80, -.5), (1., -.4), (1., .4), (.80, .5), (.74, .0), (.80, -.5)], 40)
@lru_cache(None)
def mug(): return merge(lathe([(.001, 0), (.42, 0), (.46, .05), (.46, .95), (.44, .97), (.42, .95), (.42, .08), (.001, .06)], 48), tube(curve([(.45, .78, 0), (.72, .76, 0), (.76, .46, 0), (.45, .24, 0)], 24), .05, 10))
@lru_cache(None)
def dot(): return ellipsoid(1, 1, 1, 6, 7)

# ---------------------------------------------------------------- blocks
def scene(where='table', t=0., low=0., y=0., ctr=(0, .7, 0), rad=3., bg=True):
    s = Scene(); M2.mood(s); s.sctr = Vec(*ctr); s.srad = rad; s.own = False
    if where == 'table': s.add(plane(30, 15.6), T(0, y-.02, 2.), mat=1, A=OAK, B=OAKD, q=(0, 0, 0, 0))
    else: stove(s, y)
    if bg: kitchen(s, t, low=low)
    return s
def cam(s, t, D, az, r, h, tg, fov=35, aper=9, focus=None, roll=0.):
    """orbit: az, r, h are (start, end); tg one point or two"""
    u = glide(t/D); a, rr, hh = (x[0]+(x[1]-x[0])*u for x in (az, r, h)); tg = np.array(tg, 'f8'); g = tg if tg.ndim == 1 else lerp(tg[0], tg[1], u); s.tgt = g+Vec(np.sin(t*.9), np.sin(t*1.1+1), 0)*.006*rr; s.eye = Vec(g[0]*0+rr*np.sin(a), hh, rr*np.cos(a))+Vec(np.sin(t*.7), np.cos(t*.9), 0)*.010*rr; s.fov = fov; s.aper = aper; s.focus = np.linalg.norm(s.eye-(g if focus is None else Vec(*focus))); s.roll = roll
def bowl_at(s, M=np.eye(4), sc=1.45): s.add(bowl(), M@Sc(sc, sc*.80, sc))
def board_at(s, ry=.2): s.add(board(), T(0, -.02+.15, 0)@R('y', ry), **K.WOODL)
def shower(s, t, t0, dur, src, dst, n=500, r=.03, spread=.35, mesh=None, g=7., stretch=(1, 1, 1), sd=0, tumble=5., settle=True, **m):
    """loose ingredients falling from src onto dst; grains that land stay for a moment or for good"""
    q = K.rnd(800+sd); te = t0+np.sort(q.random(n))*dur; src, dst = Vec(*src), Vec(*dst); tf = np.sqrt(2*(src[1]-dst[1])/g); a = q.random(n)*6.283; rr = spread*np.sqrt(q.random(n)); M = []; sp = q.random((n, 3))*6.283; z = .7+.6*q.random(n)
    for i in np.where(t > te)[0]:
        x = (t-te[i])/tf
        if x > 1 and not settle: continue
        x = min(x, 1); k = .25+.75*x; p = src*(1-x)+dst*x; p[1] = src[1]+(dst[1]-src[1])*x*x; p = p+Vec(rr[i]*np.cos(a[i])*k, 0, rr[i]*np.sin(a[i])*k); w = (1-x)*tumble; M.append(T(*p)@R('y', sp[i, 0]+w)@R('z', (sp[i, 1]-3.1)*(.15+.85*(x < 1))+w)@Sc(r*z[i]*stretch[0], r*z[i]*stretch[1], r*z[i]*stretch[2]))
    if M: s.add(mesh or dot(), inst_=inst(M), **m)
def heap(s, c, R_, h, seed=0, **m):
    if R_ > .02: s.add(disc(R_, lambda x, z: h*np.clip(1-(x*x+z*z)/R_**2, 0, 1)**1.1*(1+.25*(noise(np.stack([x*4+seed, z*4, 0*x], -1))-.5)), 30, 60, True), T(*c), **m)
def stir(s, t, c, rad=.55, w=3.2, tilt=1.15, sc=1., depth=-.05, a0=0.):
    a = a0-w*t; s.add(spoon(), T(c[0]+rad*np.cos(a), c[1]+depth, c[2]+rad*np.sin(a))@R('y', -.5+.15*np.sin(a))@R('z', tilt+.08*np.cos(a))@Sc(sc)); return c[0]+rad*np.cos(a), c[2]+rad*np.sin(a)
def pool(s, y, R_, t, src=(), base=.008, c=(0, 0), **m): s.add(disc(R_, K.ripple(t, list(src), base), 54, 110, True), T(c[0], y, c[1]), **m)
def swirl(A, B, C, mix, turn=.8, sp=.2, rip=.12, sc=1.): return dict(mat=20, A=A, B=B, C=C, q=(mix, turn, rip, sc), spec=sp)
ST = lambda A, B: dict(mat=18, line=.5, A=H(A), B=H(B))
def knife(s, M): s.add(cleaver(), M); s.add(cleaver_handle(), M); s.add(cleaver_ferrule(), M)
def pop(t, t0, d=.30, h=2.6): # falls in, lands with a small bounce
    q = t-t0; return None if q < -d else (h*(1-ease_in((q+d)/d, 1.8)) if q < 0 else .05*abs(np.sin(q*13))*np.exp(-q*8))
LEG = lambda s, M, x, A, B, crisp=1, glaze=0, ax=1: K.leg_at(s, M, x, crisp, glaze, ax, A, B)

# ---------------------------------------------------------------- timeline
CUE = {}
def P(shot, k=0): return sum(a+b for a, b, _ in CUE[shot][:k])     # when phrase k starts, inside its shot
def build(fns):
    CUE.update(json.load(open(os.environ['CUE']))); out = []; f = 0
    for name, _ in film.LINES: k = int(round(sum(a+b for a, b, _ in CUE[name])*FPS)); out.append((name, f, k, (lambda fn: lambda t, D: M2.dress(fn(t, D)))(fns[name]))); f += k
    return out, f
