"""Procedural models. Everything is a dict(v=vertex array [pos,normal,uv,col], i=indices)."""
import os, numpy as np
from functools import lru_cache
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
from engine import V, nrm, smooth, T, Sc, R, lerp
CACHE = os.environ.get('MESH_CACHE', '/tmp/nasi_cache'); os.makedirs(CACHE, exist_ok=True)

def pack(p, n, uv=None, col=None, i=None, dyn=False):
    p = np.asarray(p, 'f4'); N = len(p); v = np.ones((N, 12), 'f4'); v[:, :3] = p; v[:, 3:6] = n; v[:, 6:8] = 0 if uv is None else uv
    if col is not None: v[:, 8:12] = col
    return dict(v=v, i=np.asarray(i, 'i4').reshape(-1, 3), dyn=dyn)
def merge(*ms):
    v, i, o = [], [], 0
    for m in ms: v.append(m['v']); i.append(m['i']+o); o += len(m['v'])
    return dict(v=np.concatenate(v), i=np.concatenate(i), dyn=False)
def xf(m, M, col=None):
    v = m['v'].copy(); v[:, :3] = v[:, :3]@M[:3, :3].T+M[:3, 3]; v[:, 3:6] = nrm(v[:, 3:6]@np.linalg.inv(M[:3, :3]))
    if col is not None: v[:, 8:8+len(col)] = col
    return dict(v=v, i=m['i'], dyn=False)
def gridi(a, b, wrap=False):
    r = np.arange(a-1)[:, None]*b; c = np.arange(b-1)[None]; q = (r+c).ravel(); return np.stack([q, q+1, q+b, q+1, q+b+1, q+b], 1).reshape(-1, 3)
def surf(P, uv=None, col=None, dyn=False, flip=False):
    a, b = P.shape[:2]; du = np.gradient(P, axis=0); dv = np.gradient(P, axis=1); n = nrm(np.cross(du, dv))*(-1 if flip else 1)
    if uv is None: u, w = np.meshgrid(np.linspace(0, 1, a), np.linspace(0, 1, b), indexing='ij'); uv = np.stack([u, w], -1)
    return pack(P.reshape(-1, 3), n.reshape(-1, 3), uv.reshape(-1, 2), None if col is None else col.reshape(-1, 4), gridi(a, b), dyn)

def lathe(prof, seg=96, sharp=32, mod=None):
    """prof: (r,y) points from outside-bottom round to inside. Sharp corners are split."""
    pr = np.asarray(prof, 'f8'); d = nrm(np.diff(pr, axis=0)); pts, nr = [], []
    nn = np.stack([d[:, 1], -d[:, 0]], 1)
    for k in range(len(pr)):
        if k == 0: pts.append(pr[0]); nr.append(nn[0])
        elif k == len(pr)-1: pts.append(pr[k]); nr.append(nn[-1])
        elif np.degrees(np.arccos(np.clip(d[k-1]@d[k], -1, 1))) > sharp: pts += [pr[k]]*2; nr += [nn[k-1], nn[k]]
        else: pts.append(pr[k]); nr.append(nrm(nn[k-1]+nn[k]))
    pts, nr = np.array(pts), np.array(nr); a = np.linspace(0, 2*np.pi, seg+1); ca, sa = np.cos(a), np.sin(a)
    P = np.stack([pts[:, :1]*ca, np.repeat(pts[:, 1:], seg+1, 1), pts[:, :1]*sa], -1); N = np.stack([nr[:, :1]*ca, np.repeat(nr[:, 1:], seg+1, 1), nr[:, :1]*sa], -1)
    if mod is not None: f = mod(a, pts[:, 1:]); P[..., 0] *= f; P[..., 2] *= f; m = surf(P); return m
    u, w = np.meshgrid(np.linspace(0, 1, len(pts)), a/6.2832, indexing='ij')
    return pack(P.reshape(-1, 3), N.reshape(-1, 3), np.stack([u, w], -1).reshape(-1, 2), None, gridi(len(pts), seg+1))
def curve(pts, n=60):
    from scipy.interpolate import CubicSpline
    pts = np.asarray(pts, 'f8'); return CubicSpline(np.linspace(0, 1, len(pts)), pts)(np.linspace(0, 1, n))
def tube(path, rad, seg=20, flat=1., cap=True, dyn=False, up=(0, 1, 0), uvs=1.):
    path = np.asarray(path, 'f8'); n = len(path); rad = np.broadcast_to(rad, n).astype('f8'); t = nrm(np.gradient(path, axis=0)); u = np.zeros((n, 3)); ref = V(*up) if abs(t[0]@V(*up)) < .95 else V(1, 0, 0)
    u[0] = nrm(np.cross(t[0], np.cross(ref, t[0])))
    for k in range(1, n): x = u[k-1]-t[k]*(u[k-1]@t[k]); u[k] = nrm(x)
    b = np.cross(t, u); a = np.linspace(0, 2*np.pi, seg+1)
    if cap: path = np.concatenate([path[:1], path, path[-1:]]); rad = np.concatenate([[1e-4], rad, [1e-4]]); u = np.concatenate([u[:1], u, u[-1:]]); b = np.concatenate([b[:1], b, b[-1:]])
    P = path[:, None]+rad[:, None, None]*(u[:, None]*np.cos(a)[None, :, None]*flat+b[:, None]*np.sin(a)[None, :, None])
    Nn = nrm(u[:, None]*np.cos(a)[None, :, None]/max(flat, .05)+b[:, None]*np.sin(a)[None, :, None]); uu, w = np.meshgrid(np.linspace(0, uvs, len(path)), np.linspace(0, 1, seg+1), indexing='ij')
    return pack(P.reshape(-1, 3), Nn.reshape(-1, 3), np.stack([uu, w], -1).reshape(-1, 2), None, gridi(len(path), seg+1), dyn)
def box(x, y, z, bev=.04):
    h = V(x, y, z)/2; fs = []; 
    for ax in range(3):
        for s in (-1, 1):
            o = [(ax+1) % 3, (ax+2) % 3]; g = []
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)): p = np.zeros(3); p[ax] = s*h[ax]; p[o[0]] = a*(h[o[0]]-bev); p[o[1]] = b*(h[o[1]]-bev); g.append(p)
            n = np.zeros(3); n[ax] = s; fs.append((g, n))
    for a1 in range(3):
        a2, a3 = (a1+1) % 3, (a1+2) % 3
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                g = []
                for e, w in ((-1, 0), (1, 0), (1, 1), (-1, 1)): p = np.zeros(3); p[a3] = e*(h[a3]-bev); p[a1] = s1*(h[a1]-(0 if w == 0 else bev)); p[a2] = s2*(h[a2]-(bev if w == 0 else 0)); g.append(p)
                n = np.zeros(3); n[a1] = s1; n[a2] = s2; fs.append((g, nrm(n)))
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1): # corner caps
                S3 = V(sx, sy, sz); g = [S3*(h-bev+bev*np.eye(3)[k]) for k in range(3)]; fs.append((g+[g[2]], nrm(S3)))
    P = np.array([p for g, _ in fs for p in g]); N = np.array([n for g, n in fs for _ in g]); q = np.arange(len(fs))[:, None]*4; return pack(P, N, np.tile([[0, 0], [1, 0], [1, 1], [0, 1]], (len(fs), 1)), None, (q+np.array([[0, 1, 2, 0, 2, 3]])).reshape(-1, 3))
def ellipsoid(a, b, c, nu=10, nv=8):
    t = np.linspace(0, np.pi, nu); f = np.linspace(0, 2*np.pi, nv+1); x = np.cos(t)[:, None]*np.ones(nv+1); y = np.sin(t)[:, None]*np.cos(f); z = np.sin(t)[:, None]*np.sin(f); d = np.stack([x, y, z], -1)
    return pack((d*[a, b, c]).reshape(-1, 3), nrm(d/[a, b, c]).reshape(-1, 3), None, None, gridi(nu, nv+1))
def disc(r, hf=None, nr=60, na=120, dyn=False, al=None):
    rr = np.sqrt(np.linspace(1e-5, 1, nr))*r; a = np.linspace(0, 2*np.pi, na+1); x = rr[:, None]*np.cos(a); z = rr[:, None]*np.sin(a); y = np.zeros_like(x) if hf is None else hf(x, z)
    e = 1e-2; 
    if hf is None: n = np.zeros(x.shape+(3,)); n[..., 1] = 1
    else: n = nrm(np.stack([-(hf(x+e, z)-y)/e, np.ones_like(x), -(hf(x, z+e)-y)/e], -1))
    return pack(np.stack([x, y, z], -1).reshape(-1, 3), n.reshape(-1, 3), np.stack([x, z], -1).reshape(-1, 2), None, gridi(nr, na+1), dyn)
def plane(x, z, nx=2, nz=2):
    a, b = np.meshgrid(np.linspace(-.5, .5, nx), np.linspace(-.5, .5, nz), indexing='ij'); P = np.stack([a*x, 0*a, b*z], -1); m = surf(P, np.stack([a+.5, b+.5], -1), flip=True); m['v'][:, 3:6] = (0, 1, 0); return m

# ---------- SDF tools
_rng = np.random.default_rng(3); _NT = _rng.random((32, 32, 32))
def noise(p): q = np.moveaxis(np.asarray(p), -1, 0) % 32; return map_coordinates(_NT, q.reshape(3, -1), order=1, mode='grid-wrap').reshape(q.shape[1:])
def smin(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a, b, k): return -smin(-a, -b, k)
def sph(p, c, r): return np.linalg.norm(p-np.array(c), axis=-1)-r
def ell(p, c, r, ry=0., rz=0.):
    q = p-np.array(c)
    if ry or rz: q = q@(R('z', rz)@R('y', ry))[:3, :3]
    r = np.array(r); k0 = np.linalg.norm(q/r, axis=-1); k1 = np.linalg.norm(q/(r*r), axis=-1)+1e-9; return k0*(k0-1)/k1
def cone(p, a, b, ra, rb):
    a, b = V(*a), V(*b); h = np.clip(((p-a)@(b-a))/((b-a)@(b-a)), 0, 1); return np.linalg.norm(p-a-h[..., None]*(b-a), axis=-1)-(ra+(rb-ra)*h)
def mesh_sdf(name, f, lo, hi, res, attr=None):
    fn = f'{CACHE}/{name}.npz'
    if os.path.exists(fn): d = np.load(fn); return dict(v=d['v'], i=d['i'], dyn=False)
    lo, hi = V(*lo), V(*hi); ax = [np.arange(lo[k], hi[k]+res, res) for k in range(3)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1); D = f(G)
    v, t, _, _ = marching_cubes(D, 0, spacing=(res,)*3); v = v+lo; e = res*.6
    n = nrm(np.stack([f(v+np.eye(3)[k]*e)-f(v-np.eye(3)[k]*e) for k in range(3)], -1)); uv, col = attr(v, n) if attr else (None, None); m = pack(v, n, uv, col, t); np.savez(fn+'.tmp.npz', v=m['v'], i=m['i']); os.replace(fn+'.tmp.npz', fn); return m

# ---------- the chicken: a whole leg quarter, drumstick toward +x
def leg_sdf(p):
    w = p+np.stack([noise(p*2.2+k*9)-.5 for k in range(3)], -1)*.07
    th = ell(w, (-.50, .0, .10), (.64, .34, .50), .35); dr = cone(w, (.22, .0, -.02), (.98, .06, -.10), .335, .115); d = smin(th, dr, .16)
    fl = ell(w, (-.86, -.10, .22), (.34, .13, .42), .3); d = smin(d, fl, .10)
    an = np.arctan2(w[..., 2], w[..., 0]+.1); d = d+.018*np.sin(an*9+noise(p*3)*5)*smooth(-.1, -.7, p[..., 0])
    cu = ell(p, (1.03, .065, -.105), (.07, .15, .15)); d = smin(d, cu, .05)
    return d-(noise(p*7)-.5)*.045-(noise(p*16)-.5)*.02
def bone_sdf(p): return smin(cone(p, (-.55, .0, .06), (1.30, .085, -.13), .060, .062), smin(sph(p, (1.36, .13, -.10), .085), sph(p, (1.36, .05, -.17), .085), .05), .06)
def leg_all(p): return smin(leg_sdf(p), bone_sdf(p), .012)
def leg_attr(v, n):
    col = np.ones((len(v), 4)); col[:, 3] = np.where(leg_sdf(v) > .016, 0., 1.); return np.stack([-leg_sdf(v), bone_sdf(v)], -1), col
@lru_cache(None)
def leg(): return mesh_sdf('leg', leg_all, (-1.35, -.55, -.75), (1.6, .6, .85), .017, leg_attr)
CUTS = [-1.3, -.78, -.50, -.22, .06, .36, 1.6]
@lru_cache(None)
def leg_piece(k):
    a, b = CUTS[k], CUTS[k+1]; f = lambda p: np.maximum(leg_all(p), np.abs(p[..., 0]-(a+b)/2)-(b-a)/2+.004)
    def at(v, n):
        uv, col = leg_attr(v, n); cut = (np.abs(n[:, 0]) > .8) & (np.minimum(np.abs(v[:, 0]-a), np.abs(v[:, 0]-b)) < .02); col[cut, 3] = 2.; return uv, col
    return mesh_sdf(f'leg_p{k}', f, (max(a, -1.3)-.05, -.55, -.75), (min(b, 1.5)+.05, .6, .85), .014, at)

# ---------- ginger
def ginger_sdf(p):
    w = p+(noise(p*3)[..., None]-.5)*.06; d = ell(w, (-.5, 0, 0), (.55, .26, .30)); d = smin(d, ell(w, (.25, .03, .02), (.50, .24, .27)), .09); d = smin(d, ell(w, (.85, .0, .08), (.34, .20, .22), -.5), .08)
    d = smin(d, ell(w, (-.25, .18, .30), (.20, .20, .28), .3), .08); d = smin(d, ell(w, (.45, .24, -.08), (.16, .26, .17)), .07); d = smin(d, ell(w, (-.95, .10, .12), (.22, .24, .2)), .08)
    return d-(noise(p*9)-.5)*.03+.008*np.sin(p[..., 0]*30)
def _gat(a=None, b=None):
    def at(v, n):
        col = np.ones((len(v), 4))
        if a is not None: col[(np.abs(n[:, 0]) > .8) & (np.minimum(np.abs(v[:, 0]-a), np.abs(v[:, 0]-b)) < .02), 3] = 0
        return None, col
    return at
@lru_cache(None)
def ginger(a=None, b=None):
    if a is None: return mesh_sdf('ginger', ginger_sdf, (-1.3, -.5, -.6), (1.3, .6, .75), .018, _gat())
    return mesh_sdf(f'ginger_{a:.2f}_{b:.2f}', lambda p: np.maximum(ginger_sdf(p), np.abs(p[..., 0]-(a+b)/2)-(b-a)/2), (max(a, -1.25)-.04, -.5, -.6), (min(b, 1.25)+.04, .6, .75), .014, _gat(a, b))

# ---------- small aromatics
@lru_cache(None)
def clove(): return mesh_sdf('clove', lambda p: smax(smin(ell(p, (0, 0, 0), (.20, .16, .15)), cone(p, (.1, .02, 0), (.30, .07, 0), .09, .018), .07), -(p[..., 2]+.10), .03), (-.3, -.25, -.25), (.4, .25, .25), .013)
@lru_cache(None)
def anise():
    def f(p):
        a = np.arctan2(p[..., 2], p[..., 0]); k = np.round(a/(np.pi/4))*(np.pi/4); x = p[..., 0]*np.cos(k)+p[..., 2]*np.sin(k); z = -p[..., 0]*np.sin(k)+p[..., 2]*np.cos(k); q = np.stack([x, p[..., 1], z], -1)
        d = ell(q, (.24, 0, 0), (.21, .09, .075)); d = np.maximum(d, -ell(q, (.25, .085, 0), (.16, .075, .035))); return np.minimum(smin(d, sph(p, (0, 0, 0), .06), .03), ell(q, (.25, .035, 0), (.055, .035, .03)))
    return mesh_sdf('anise', f, (-.5, -.13, -.5), (.5, .13, .5), .0095)
@lru_cache(None)
def cinnamon():
    s = np.linspace(0, 1, 50); out = []
    for sg in (1, -1): th = s*6.5; r = .035+.085*s; x = sg*(.11-.0*s)+sg*0-np.cos(th)*r*sg; y = np.sin(th)*r; L = np.linspace(-.8, .8, 12); P = np.stack([np.repeat(L[:, None], 50, 1), np.repeat(y[None], 12, 0), np.repeat(x[None], 12, 0)], -1); out += [surf(P)]
    return merge(*out)
@lru_cache(None)
def cardamom(): return mesh_sdf('cardamom', lambda p: ell(p, (0, 0, 0), (.15, .075, .075))+.008*np.cos(np.arctan2(p[..., 1], p[..., 2])*9), (-.2, -.1, -.1), (.2, .1, .1), .008)
def blade(path, w, curl=.25, twist=0., n=70):
    """pandan leaf: long folded ribbon"""
    path = curve(path, n); t = nrm(np.gradient(path, axis=0)); s = np.linspace(0, 1, n); wd = w*np.minimum(1, smooth(-.02, .12, s)*1.)*(1-s**4)**.8+1e-4; up = V(0, 1, 0); sd = nrm(np.cross(t, up)+1e-6); n_ = np.cross(sd, t); c, sn = np.cos(twist*s), np.sin(twist*s); sd2 = sd*c[:, None]+n_*sn[:, None]; n2 = -sd*sn[:, None]+n_*c[:, None]
    a = np.linspace(-1, 1, 9); P = path[:, None]+sd2[:, None]*(a*1.)[None, :, None]*wd[:, None, None]+n2[:, None]*(np.abs(a)*curl)[None, :, None]*wd[:, None, None]; uu, aa = np.meshgrid(s, a, indexing='ij'); return surf(P, np.stack([uu, aa], -1))
@lru_cache(None)
def pandan_knot():
    th = np.linspace(0, 2*np.pi, 90); k = np.stack([np.sin(th)+2*np.sin(2*th), -np.sin(3*th)*.9, np.cos(th)-2*np.cos(2*th)], -1)*.16; o = [tube(k+V(0, .0, 0), .13, 14, flat=.16, cap=False, uvs=6)]
    for j, (dx, dz) in enumerate([(1, .3), (1.05, .05), (.95, -.25), (-1, .25), (-1.0, -.1)]): o.append(blade([(dx*.15, .02*j, dz*.2), (dx*.6, .14+.03*j, dz*.7), (dx*1.1, .05, dz*1.2), (dx*1.55, -.12, dz*1.7)], .11))
    m = merge(*o); uv = m['v'][:, 6:8]; n0 = len(o[0]['v']); uv[:n0, 1] = uv[:n0, 1]*4 % 2-1; return m
@lru_cache(None)
def chilli(): p = curve([(-.8, .05, 0), (-.4, .0, .05), (.1, -.02, .12), (.55, .03, .08), (.85, .12, -.08)], 50); s = np.linspace(0, 1, 50); return tube(p, .13*np.sqrt(np.clip(1-s**2.2, 0, 1))*(.78+.22*smooth(0, .15, s))+.004, 18)
@lru_cache(None)
def chilli_stem(): p = curve([(-.76, .05, 0), (-.95, .09, -.01), (-1.08, .18, -.03)], 16); s = np.linspace(0, 1, 16); return tube(p, .035+.085*np.exp(-s*9), 12)
@lru_cache(None)
def shallot(): r = np.linspace(0, np.pi, 30); return lathe([(.005, -.24)]+[(.20*np.sin(a)**.9+.004, -.2*np.cos(a)-.02) for a in r[1:-3]]+[(.03, .26), (.012, .34)], 40)
@lru_cache(None)
def bulb(): r = np.linspace(.05, np.pi*.9, 30); return lathe([(.32*np.sin(a)**.8+.01, -.23*np.cos(a)) for a in r]+[(.05, .33), (.045, .48), (.01, .5)], 90, mod=lambda a, y: 1+.075*np.abs(np.sin(a*4.5))*smooth(.35, .05, np.abs(y)))
@lru_cache(None)
def grain(): return ellipsoid(1., .32, .30, 9, 7)
@lru_cache(None)
def coin(): return lathe([(.001, -.5), (.94, -.5), (1., -.42), (1., .42), (.94, .5), (.001, .5)], 48)
@lru_cache(None)
def cuke_whole(): s = np.linspace(0, 1, 26); return lathe([(.001, -4.3)]+[(np.sqrt(1-(1-x)**2)*1. if x < 1 else 1., -4.3+.7*x) for x in s[1:]]+[(1., .46), (.95, .5), (.001, .5)], 48)
@lru_cache(None)
def lettuce(seed=0):
    r = np.linspace(.02, 1, 34); a = np.linspace(-2.6, 2.6, 150); rr, aa = np.meshgrid(r, a, indexing='ij'); R_ = rr*(1+.10*np.sin(aa*3+seed)); y = .10*rr**2.5*np.sin(aa*11+seed*2)+.05*rr**4*np.sin(aa*27+seed)+.16*rr**2
    return surf(np.stack([R_*np.cos(aa), y, R_*np.sin(aa)], -1), np.stack([rr, aa/5.2+.5], -1), flip=True)
@lru_cache(None)
def tomato_wedge():
    o = np.array([.5, .42, .5])
    def f(p): x, z = p[..., 0], np.abs(p[..., 2]); return np.maximum(ell(p, (0, 0, 0), o), z*np.cos(.55)-x*np.sin(.55))
    def at(v, n):
        k = np.linalg.norm(v/o, axis=1); c = np.ones((len(v), 4)); c[k < .93, :3] = (1.05, 1.5, 1.3); c[k < .80, :3] = (.92, .8, .8); c[(k < .7) & (np.abs(v[:, 1]) < .22), :3] = (1.05, 2.5, 1.5); return None, c
    return mesh_sdf('tomw3', f, (-.1, -.5, -.35), (.55, .5, .35), .012, at)

# ---------- tools and vessels
@lru_cache(None)
def cleaver():
    """edge along -y, spine +y, handle toward +x. uv for engraving."""
    L, H, t = 2.3, 1.05, .035; pr = [(-H/2, .002), (-H/2+.12, .016), (H/2, t)]; fs = []
    for sg in (1, -1):
        for (y0, z0), (y1, z1) in zip(pr[:-1], pr[1:]):
            q = np.array([(-L, y0, sg*z0), (0, y0, sg*z0), (0, y1, sg*z1), (-L, y1, sg*z1)]); n = nrm(np.cross(q[1]-q[0], q[2]-q[0]))*sg; fs.append((q, n, np.array([(x/L+1, (y+H/2)/H) for x, y, _ in q])))
    q = np.array([(-L, H/2, -t), (0, H/2, -t), (0, H/2, t), (-L, H/2, t)]); fs.append((q, V(0, 1, 0), np.tile([.5, .2], (4, 1))))
    for x, s in ((-L, -1), (0, 1)): q = np.array([(x, -H/2+.0, .001), (x, H/2, t), (x, H/2, -t), (x, -H/2, -.001)]); fs.append((q, V(s, 0, 0), np.tile([.5, .2], (4, 1))))
    P = np.concatenate([f[0] for f in fs]); N = np.concatenate([np.tile(f[1], (4, 1)) for f in fs]); U = np.concatenate([f[2] for f in fs]); k = np.arange(len(fs))[:, None]*4; return pack(P, N, U, None, (k+np.array([[0, 1, 2, 0, 2, 3]])).reshape(-1, 3))
@lru_cache(None)
def cleaver_handle(): return xf(lathe([(.001, 0), (.10, 0), (.115, .1), (.095, .35), (.12, .8), (.13, 1.05), (.11, 1.22), (.05, 1.28), (.001, 1.28)], 28, 50), T(.18, .28, 0)@R('z', -np.pi/2))
@lru_cache(None)
def cleaver_ferrule(): return xf(lathe([(.001, 0), (.075, 0), (.10, .03), (.13, .08), (.13, .16), (.105, .2), (.13, .24), (.12, .30), (.001, .3)], 28), T(-.05, .28, 0)@R('z', -np.pi/2))
@lru_cache(None)
def mortar(): return lathe([(.001, 0), (.66, 0), (.72, .06), (.70, .16), (.56, .26), (.60, .38), (.86, .62), (1.02, .95), (1.08, 1.25), (1.13, 1.30), (1.13, 1.42), (1.08, 1.47), (.96, 1.46), (.92, 1.38), (.84, 1.05), (.68, .74), (.40, .54), (.001, .48)], 96)
@lru_cache(None)
def pestle(): return lathe([(.001, 0), (.14, .015), (.24, .08), (.28, .2), (.26, .36), (.18, .62), (.15, 1.0), (.155, 1.5), (.19, 1.8), (.20, 2.0), (.14, 2.1), (.001, 2.12)], 48)
@lru_cache(None)
def pot(): # brass periuk
    return lathe([(.001, 0), (.9, 0), (1.15, .06), (1.38, .28), (1.50, .62), (1.48, .95), (1.36, 1.2), (1.33, 1.3), (1.44, 1.38), (1.58, 1.42), (1.60, 1.46), (1.56, 1.50), (1.40, 1.46), (1.27, 1.34), (1.27, 1.2), (1.38, .95), (1.40, .62), (1.28, .32), (1.08, .13), (.85, .08), (.001, .08)], 128)
@lru_cache(None)
def pot_lid(): return lathe([(1.50, 0), (1.53, .03), (1.50, .07), (1.30, .16), (1.0, .34), (.6, .48), (.25, .54), (.16, .56), (.10, .62), (.11, .68), (.19, .74), (.21, .82), (.15, .90), (.001, .93)], 128)
@lru_cache(None)
def wok(): a = np.linspace(0, 1.05, 22); o = [(1.9*np.sin(x)*1.15, -1.9*np.cos(x)+1.9) for x in a]; i = [(r*.965, y+.06) for r, y in o[::-1]]; return lathe([(.001, 0)]+o[1:]+[(o[-1][0]+.07, o[-1][1]+.03), (o[-1][0]+.05, o[-1][1]+.08)]+i[:-1]+[(.001, .06)], 128)
@lru_cache(None)
def wok_ear():
    a = np.linspace(-.5, np.pi+.5, 40); p = np.stack([1.90+.34*np.sin(a), .98+.05*np.sin(a), .34*np.cos(a)], -1); m = tube(p, .055, 14); return merge(m, xf(m, R('y', np.pi)))
@lru_cache(None)
def bowl(): return lathe([(.001, 0), (.42, 0), (.44, .08), (.46, .1), (.80, .32), (1.0, .66), (1.06, .92), (1.04, .95), (1.01, .93), (.95, .68), (.76, .38), (.45, .18), (.001, .14)], 96)
@lru_cache(None)
def plate(): return lathe([(.001, 0), (.9, 0), (.95, .06), (1.35, .10), (1.95, .26), (2.0, .30), (1.96, .33), (1.38, .17), (1.25, .12), (.001, .10)], 128)
@lru_cache(None)
def saucer(): return lathe([(.001, 0), (.35, 0), (.5, .05), (.68, .26), (.70, .30), (.66, .30), (.50, .12), (.3, .07), (.001, .07)], 80)
@lru_cache(None)
def board(): return box(5.2, .30, 2.9, .05)
@lru_cache(None)
def spoon():
    u = np.linspace(-1, 1, 30); a = np.linspace(-1, 1, 24); uu, aa = np.meshgrid(u, a, indexing='ij'); w = np.sqrt(np.clip(1-uu**2, 0, 1)); x = uu*.42; z = aa*w*.28; y = -.13*(1-uu**2)*(1-aa**2); m = surf(np.stack([x, y, z], -1), flip=True); m2 = surf(np.stack([x, y-.015, z], -1)); h = tube(curve([(.38, 0, 0), (.7, .08, 0), (1.4, .22, 0), (2.6, .32, 0)], 40), np.linspace(.045, .06, 40), 12, flat=.5); return merge(m, m2, h)
@lru_cache(None)
def brush_handle(): return lathe([(.001, 0), (.09, 0), (.10, .1), (.07, .3), (.06, .9), (.08, 2.2), (.001, 2.3)], 24)
@lru_cache(None)
def brush_hair():
    o = []; r = np.random.default_rng(1)
    for k in range(70): a = r.uniform(0, 6.28); d = .085*np.sqrt(r.random()); x, z = d*np.cos(a), d*np.sin(a)*1.6; o.append(tube(curve([(x, .02, z), (x*1.3, -.22, z*1.25), (x*1.5+.05, -.44-r.random()*.05, z*1.35)], 7), [.016]*5+[.011, .003], 5))
    return merge(*o)
@lru_cache(None)
def skimmer(): # spider ladle: ring, spokes, handle
    a = np.linspace(0, 2*np.pi, 60); o = [tube(np.stack([r*np.cos(a), np.full(60, -.16*(1-(r/.95)**2)), r*np.sin(a)], -1), .035 if r > .9 else .018, 8, cap=False) for r in (.95, .7, .45, .2)]
    for k in range(8): t = np.linspace(0, .95, 12); an = k*np.pi/4; o.append(tube(np.stack([t*np.cos(an), -.16*(1-(t/.95)**2), t*np.sin(an)], -1), .018, 6))
    o.append(tube(curve([(.95, 0, 0), (1.5, .35, 0), (2.6, 1.2, 0), (4., 2.4, 0)], 30), .06, 10)); return merge(*o)
@lru_cache(None)
def pillar(): return lathe([(.62, 0), (.62, .25), (.5, .32), (.5, .5), (.38, .62), (.36, 3.2), (.34, 5.4), (.46, 5.6), (.46, 5.75), (.62, 5.95), (.62, 6.3)], 40)
@lru_cache(None)
def lantern(): return lathe([(.001, 0), (.10, .02), (.16, .1), (.30, .16), (.33, .22), (.12, .24)], 32), lathe([(.14, .24), (.24, .42), (.24, .62), (.14, .84)], 32), lathe([(.16, .82), (.36, .86), (.30, .96), (.12, 1.12), (.05, 1.2), (.03, 1.34), (.001, 1.36)], 32)
@lru_cache(None)
def arch(): # pointed arch screen with a cut opening
    n = 60; t = np.linspace(0, 1, n); x = np.where(t < .5, -1, 1)*np.abs(1-2*t)**.62*1.25; y = 2.3+1.5*(1-np.abs(1-2*t))**.75; inn = np.concatenate([[(-1.25, 0)], np.stack([x, y], 1), [(1.25, 0)]]); s = np.linspace(0, 1, n); out = np.concatenate([[(-2.4, 0)], np.stack([np.interp(s, [0, .25, .75, 1], [-2.4, -2.4, 2.4, 2.4]), np.interp(s, [0, .25, .75, 1], [2.3, 6, 6, 2.3])], 1), [(2.4, 0)]])
    P = np.stack([np.stack([inn[:, 0], inn[:, 1], 0*inn[:, 0]], -1), np.stack([out[:, 0], out[:, 1], 0*out[:, 0]], -1)], 1); m = surf(P, P[..., :2]/4.); m['v'][:, 3:6] = (0, 0, 1)
    Q = np.stack([np.stack([inn[:, 0], inn[:, 1], 0*inn[:, 0]], -1), np.stack([inn[:, 0], inn[:, 1], 0*inn[:, 0]-.45], -1)], 1); return merge(m, surf(Q), tube(np.stack([inn[1:-1, 0], inn[1:-1, 1], 0*inn[1:-1, 0]+.03], -1), .07, 10))
