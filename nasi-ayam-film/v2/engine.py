"""Small OpenGL renderer. A shot builds a Scene; Renderer.frame() turns it into pixels."""
import os, numpy as np, moderngl
import shaders as S
SS = float(os.environ.get('SS', '1.5'))
W0, H0 = 1080, int(os.environ.get('HEIGHT', '1920')) # taller than 1920 adds picture above and below, the width never changes

def V(*a): return np.array(a, 'f8')
def nrm(v): v = np.asarray(v, 'f8'); return v/ (np.linalg.norm(v, axis=-1, keepdims=True)+1e-12)
def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))
def smooth(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def ease_io(x): x = np.clip(x, 0, 1); return x*x*x*(x*(6*x-15)+10)
def ease_out(x, p=3): return 1-(1-np.clip(x, 0, 1))**p
def ease_in(x, p=3): return np.clip(x, 0, 1)**p
def lerp(a, b, t): return np.asarray(a, 'f8')*(1-t)+np.asarray(b, 'f8')*t
def back(x, s=1.6): x = np.clip(x, 0, 1)-1; return x*x*((s+1)*x+s)+1

def T(x=0, y=0, z=0): m = np.eye(4); m[:3, 3] = (x, y, z); return m
def Sc(x, y=None, z=None): y = x if y is None else y; z = x if z is None else z; return np.diag([x, y, z, 1.])
def R(ax, a):
    a = float(a); c, s = np.cos(a), np.sin(a); m = np.eye(4); i, j = {'x': (1, 2), 'y': (2, 0), 'z': (0, 1)}[ax]
    m[i, i] = c; m[j, j] = c; m[i, j] = -s; m[j, i] = s; return m
def inst(mats, tint=None, seed=None):
    m = np.asarray(mats, 'f8').reshape(-1, 4, 4); n = len(m); o = np.ones((n, 16), 'f4'); o[:, :12] = m[:, :3].reshape(n, 12)
    if tint is not None: o[:, 12:15] = tint
    o[:, 15] = np.arange(n) % 997/997. if seed is None else seed
    return o

MATD = dict(mat=0, A=(1, 1, 1), B=(1, 1, 1), C=(1, 1, 1), spec=.25, gloss=20., rim=1., ink=1., emis=0., line=1., q=(0, 0, 0, 0), hatch=1., texs=1., bump=0., gate=1., objid=None, shadow=True)
class Scene:
    def __init__(s):
        s.draws = []; s.fx = []
        s.eye = V(0, 2, 5); s.tgt = V(0, 0, 0); s.fov = 35; s.roll = 0
        s.L = nrm(V(-.5, .8, .45)); s.keyCol = (1.08, .92, .74); s.RL = nrm(V(.7, .25, -.7)); s.rimCol = (.1, .75, .7)
        s.amb = (.34, .17, .30); s.ink = (.045, .02, .045); s.fog = ((.06, .02, .05), 9., 26.)
        s.focus = None; s.aper = 0.; s.bloom = .55; s.thr = .78; s.lift = (.0, .0, .0); s.gain = (1, 1, 1); s.sat = 1.08
        s.fade = 1.; s.vig = .62; s.wipe = 0.; s.heat = 0.; s.ao = .05; s.srad = 4.; s.sctr = V(0, 0, 0); s.time = 0.; s.bg = (.62, .58, .44); s.shadow = 1.; s.gobo = 1.
    def add(s, mesh, m=None, inst_=None, **kw):
        d = dict(MATD); d.update(kw); d['mesh'] = mesh
        d['inst'] = inst_ if inst_ is not None else inst([np.eye(4) if m is None else m])
        if d['objid'] is None: d['objid'] = float(len(s.draws)*200+1)
        if len(d['inst']): s.draws.append(d)
    def fxadd(s, pos, typ, sx, sy=None, rot=0., seed=0., col=(1, 1, 1), a=1.):
        pos = np.atleast_2d(np.asarray(pos, 'f4')); n = len(pos); o = np.zeros((n, 12), 'f4'); o[:, :3] = pos; o[:, 3] = typ; o[:, 4] = sx; o[:, 5] = sx if sy is None else sy
        o[:, 6] = rot; o[:, 7] = seed; o[:, 8:11] = col; o[:, 11] = a; len(o) and s.fx.append(o)

def look(eye, tgt, roll=0.):
    f = nrm(tgt-eye); up = V(0, 1, 0)
    if abs(f[1]) > .999: up = V(0, 0, -1)
    r = nrm(np.cross(f, up)); u = np.cross(r, f); c, s_ = np.cos(roll), np.sin(roll); r, u = r*c+u*s_, u*c-r*s_
    m = np.eye(4); m[0, :3] = r; m[1, :3] = u; m[2, :3] = -f; m[:3, 3] = -m[:3, :3]@eye; return m, r, u
def persp(fov, asp, n, f):
    t = 1/np.tan(np.radians(fov)/2); m = np.zeros((4, 4)); m[0, 0] = t/asp; m[1, 1] = t; m[2, 2] = (f+n)/(n-f); m[2, 3] = 2*f*n/(n-f); m[3, 2] = -1; return m

class Renderer:
    def __init__(s, ss=SS, out=None):
        s.ss = ss; s.w, s.h = int(W0*ss)//2*2, int(H0*ss)//2*2; c = s.c = moderngl.create_context(standalone=True, backend='egl', require=430)
        mk = lambda v, f: c.program(vertex_shader=v, fragment_shader=f)
        s.pg = mk(S.VS, S.FS); s.ps = mk(S.PRE_VS, S.SHADOW_FS); s.pink = mk(S.QUAD, S.INK); s.pdof = mk(S.QUAD, S.DOF); s.pfx = mk(S.FXV, S.FXF); s.pbr = mk(S.QUAD, S.BRIGHT); s.pbl = mk(S.QUAD, S.BLUR); s.pfin = mk(S.QUAD, S.FINAL)
        q = c.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4').tobytes()); s.q = {p: c.vertex_array(p, [(q, '2f', 'p')]) for p in (s.pink, s.pdof, s.pbr, s.pbl, s.pfin)}
        s.qb = c.buffer(np.array([-1, -1, 1, -1, -1, 1, 1, 1], 'f4').tobytes())
        sz = (s.w, s.h); tx = lambda z, d='f2': c.texture(z, 4, dtype=d)
        s.g = [tx(sz), tx(sz, 'f4'), tx(sz, 'f4')]; s.dt = c.depth_texture(sz); s.gb = c.framebuffer(s.g, s.dt)
        for t in s.g: t.filter = (moderngl.NEAREST,)*2
        s.t1 = tx(sz, 'f4'); s.f1 = c.framebuffer([s.t1]); s.t2 = tx(sz, 'f4'); s.f2 = c.framebuffer([s.t2])
        h = (s.w//4, s.h//4); k = (s.w//16, s.h//16); s.b = [tx(h), tx(h), tx(k), tx(k)]; s.bf = [c.framebuffer([t]) for t in s.b]
        for t in s.b+[s.t1, s.t2]: t.repeat_x = t.repeat_y = False
        s.fo = c.framebuffer([c.texture(sz, 4)]); s.sm = c.depth_texture((4096, 4096)); s.sm.compare_func = ''; s.sm.filter = (moderngl.NEAREST,)*2; s.sf = c.framebuffer([], s.sm); s.cache = {}
    def set(s, p, **k):
        for n, v in k.items():
            if n in p:
                p[n].value = tuple(float(x) for x in v) if np.ndim(v) else (int(v) if n in ('mat', 'g0', 'g1', 'g2') else float(v))
    def vbo(s, mesh):
        k = id(mesh)
        if mesh.get('dyn') or k not in s.cache:
            b = s.c.buffer(mesh['v'].astype('f4').tobytes()); i = s.c.buffer(mesh['i'].astype('i4').tobytes())
            if mesh.get('dyn'): return b, i, True
            s.cache[k] = (b, i, mesh)
        return s.cache[k][0], s.cache[k][1], False
    def frame(s, sc, frame=0):
        c = s.c; c.disable(moderngl.BLEND); c.enable(moderngl.DEPTH_TEST)
        vw, r, u = look(sc.eye, sc.tgt, sc.roll); VP = (persp(2*np.degrees(np.arctan(np.tan(np.radians(sc.fov)/2)*H0/1920.)), W0/H0, .05, 80)@vw)
        le = sc.sctr+sc.L*12; lv, _, _ = look(le, sc.sctr); o = np.diag([1/sc.srad, 1/sc.srad, -2/24., 1.]); o[2, 3] = -1.; SVP = o@lv
        objs = []
        for d in sc.draws:
            b, i, dyn = s.vbo(d['mesh']); ib = c.buffer(d['inst'].tobytes()); fm = [(b, '3f 3f 2f 4f', 'p', 'n', 'uv', 'col'), (ib, '4f 4f 4f 4f/i', 'i0', 'i1', 'i2', 'tint')]
            objs.append((d, b, i, ib, dyn, c.vertex_array(s.pg, fm, i), c.vertex_array(s.ps, [(b, '3f 36x', 'p'), (ib, '4f 4f 4f 16x/i', 'i0', 'i1', 'i2')], i)))
        s.sf.use(); c.viewport = (0, 0, 4096, 4096); s.sf.clear(depth=1.); s.ps['VP'].write(SVP.T.astype('f4').tobytes())
        for ob in objs:
            if ob[0]['shadow']: ob[6].render(instances=len(ob[0]['inst']))
        s.gb.use(); c.viewport = (0, 0, s.w, s.h); s.gb.clear(depth=1.); 
        s.g[0].write(np.broadcast_to(np.array([*sc.bg, 0], 'f2'), (s.h, s.w, 4)).tobytes()); s.g[2].write(np.broadcast_to(np.array([60, 0, 0, 1], 'f4'), (s.h, s.w, 4)).tobytes())
        s.sm.use(0); p = s.pg; p['VP'].write(VP.T.astype('f4').tobytes()); p['SVP'].write(SVP.T.astype('f4').tobytes()); p['smap'].value = 0
        s.set(p, eye=sc.eye, L=sc.L, keyCol=sc.keyCol, RL=sc.RL, rimCol=sc.rimCol, amb=sc.amb, inkCol=sc.ink, fogCol=sc.fog[0], fogNear=sc.fog[1], fogFar=sc.fog[2], time=sc.time, shadowOn=sc.shadow, gobo=sc.gobo, srad=sc.srad)
        s.ps['VP'].write(VP.T.astype('f4').tobytes()); s.gb.color_mask = ((False,)*4,)*3
        for ob in objs: ob[6].render(instances=len(ob[0]['inst']))
        s.gb.color_mask = ((True,)*4,)*3; c.depth_func = '<='
        for ob in objs:
            s.set(p, **{k: v for k, v in ob[0].items() if k not in ('mesh', 'inst', 'shadow')}); ob[5].render(instances=len(ob[0]['inst']))
        c.disable(moderngl.DEPTH_TEST); c.depth_func = '<'
        for n, t in enumerate(s.g): t.use(n)
        s.f1.use(); s.set(s.pink, g0=0, g1=1, g2=2, boil=int(sc.time*8) % 7, scl=s.ss, inkCol=sc.ink, ao=sc.ao*1920./H0); s.q[s.pink].render()
        s.f2.use(); s.t1.use(0); s.set(s.pdof, focus=sc.focus or np.linalg.norm(sc.tgt-sc.eye), aper=sc.aper, scl=s.ss); s.q[s.pdof].render()
        if sc.fx:
            a = np.concatenate(sc.fx); dist = np.linalg.norm(a[:, :3]-sc.eye, axis=1); a = a[np.argsort(-dist)]; ib = c.buffer(a.tobytes())
            va = c.vertex_array(s.pfx, [(s.qb, '2f', 'p'), (ib, '4f 4f 4f/i', 'a0', 'a1', 'a2')]); c.enable(moderngl.BLEND); c.blend_func = moderngl.ONE, moderngl.ONE_MINUS_SRC_ALPHA
            s.pfx['VP'].write(VP.T.astype('f4').tobytes()); s.set(s.pfx, cr=r, cu=u, eye=sc.eye, time=sc.time, inkCol=sc.ink, keyCol=sc.keyCol); s.t1.use(0); va.render(moderngl.TRIANGLE_STRIP, instances=len(a)); c.disable(moderngl.BLEND); va.release(); ib.release()
        s.bf[0].use(); s.t2.use(0); s.set(s.pbr, thr=sc.thr); s.q[s.pbr].render()
        def bl(src, dst, d): s.bf[dst].use(); s.b[src].use(0); s.set(s.pbl, d=d); s.q[s.pbl].render()
        bl(0, 1, (1, 0)); bl(1, 0, (0, 1)); bl(0, 2, (1, 0)); bl(2, 3, (0, 1.)); bl(3, 2, (1.5, 0)); bl(2, 3, (0, 1.5))
        s.fo.use(); s.t2.use(0); s.b[0].use(1); s.b[3].use(2); s.pfin['b1'].value = 1; s.pfin['b2'].value = 2
        s.set(s.pfin, bloom=sc.bloom, scl=s.ss, frame=frame % 97, lift=sc.lift, gain=sc.gain, sat=sc.sat, fade=sc.fade, vig=sc.vig, wipe=sc.wipe, heat=sc.heat, time=sc.time); s.q[s.pfin].render()
        im = np.frombuffer(s.fo.read(components=3), 'u1').reshape(s.h, s.w, 3)[::-1]
        for ob in objs:
            ob[5].release(); ob[6].release(); ob[3].release()
            if ob[4]: ob[1].release(); ob[2].release()
        return im
