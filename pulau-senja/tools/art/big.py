# True sizes. A grown-up is 76 dots tall, and everything else is measured against that. This wraps the building kit: a model keeps its own plan,
# and comes out wider, with a ground floor somebody can walk into, while barrels, pots, lamps and cats grow evenly round the spot where they stand
import sys,vx,numpy as np
vx.MX,vx.MY,vx.NX,vx.NY,vx.NZ=64,80,440,260,400
SX,SY,Z0,ZL,ZU=9/7,1.2,64,1.62,1.14
class Id:   # one stretch: numbers go in as drawn on the plan and come out as built
    def __init__(s,sx=1.,sy=1.,zp=None,o=(0,0,0),t=(0,0,0),k=1.): s.sx,s.sy,s.zp,s.o,s.t,s.k=sx,sy,zp,o,t,k
    def x(s,v): return s.t[0]+(v-s.o[0])*s.sx
    def y(s,v): return s.t[1]+(v-s.o[1])*s.sy
    def z(s,v):
        if s.zp is None: return s.t[2]+(v-s.o[2])*s.k
        a,l,u=s.zp;v=np.asarray(v,float);r=np.where(v<a,v*l,a*l+(v-a)*u);return r if r.ndim else float(r)
    def ix(s,v): return s.o[0]+(v-s.t[0])/s.sx
    def iy(s,v): return s.o[1]+(v-s.t[1])/s.sy
    def iz(s,v):
        if s.zp is None: return s.o[2]+(v-s.t[2])/s.k
        a,l,u=s.zp;v=np.asarray(v,float);return np.where(v<a*l,v/l,a+(v-a*l)/u)
HOUSE=Id(SX,SY,(Z0,ZL,ZU),k=SX);ONE=Id();NOW=[ONE]
ri=lambda v:int(np.floor(v+.5))
class Spots(list):
    def append(s,q): W=NOW[-1];list.append(s,(W.x(q[0]),W.y(q[1]),W.z(q[2]))+tuple((r if r=='w' else r*W.k) for r in q[3:]))
B0=vx.B
class B(B0):
    def __init__(s): B0.__init__(s);s.lights=Spots();s.smoke=Spots()
    def box(s,x0,x1,y0,y1,z0,z1):
        W=NOW[-1];a,b,c,d,e,f=ri(W.x(x0)),ri(W.x(x1)),ri(W.y(y0)),ri(W.y(y1)),ri(W.z(z0)),ri(W.z(z1))
        if b<=a and x1>x0: b=a+1
        if d<=c and y1>y0: d=c+1
        if f<=e and z1>z0: f=e+1
        return a,b,c,d,e,f
    def put(s,x0,x1,y0,y1,z0,z1,m,t=0,w=None):
        W=NOW[-1];bx=s.box(x0,x1,y0,y1,z0,z1)
        if W is ONE: return B0.put(s,*bx,m,t,w)
        fl=lambda v,lo,hi:np.clip(np.floor(v),np.floor(lo),max(np.floor(lo),np.ceil(hi)-1)).astype(int)
        back=lambda f:(lambda X,Y,Z:f(fl(W.ix(X+.5),x0,x1),fl(W.iy(Y+.5),y0,y1),fl(W.iz(Z+.5),z0,z1)))
        return B0.put(s,*bx,back(m) if callable(m) else m,back(t) if callable(t) else t,back(w) if w else None)
    def wall(s,x0,x1,y,z0,z1,tex,thick=5,w=None):
        W=NOW[-1]
        if W is ONE: return B0.wall(s,x0,x1,y,z0,z1,tex,thick,w)
        a,b,c,_,e,f=s.box(x0,x1,y,y+1,z0,z1);NOW.append(ONE)
        try: B0.wall(s,a,b,c,e,f,tex,thick,(lambda X,Z:w(np.floor(W.ix(X+.5)).astype(int),np.floor(W.iz(Z+.5)).astype(int))) if w else None)
        finally: NOW.pop()
        return s
    def hf(s,x0,x1,y0,y1,fn,thick=4):
        W=NOW[-1]
        if W is ONE: return B0.hf(s,x0,x1,y0,y1,fn,thick)
        a,b,c,d,_,_=s.box(x0,x1,y0,y1,0,1)
        def f2(X,Y):
            xi=np.clip(np.floor(W.ix(X+.5)),x0,max(x0,x1-1)).astype(int) if float(x0).is_integer() else np.floor(W.ix(X+.5)).astype(int);yi=np.clip(np.floor(W.iy(Y+.5)),y0,max(y0,y1-1)).astype(int) if float(y0).is_integer() else np.floor(W.iy(Y+.5)).astype(int)
            z,m,t,ok=fn(xi,yi)
            try: z=fn(W.ix(X+.5)-.5,W.iy(Y+.5)-.5)[0]
            except Exception: pass
            return W.z(np.asarray(z,float)+0.*X),m,t,ok
        return B0.hf(s,a,b,c,d,f2,max(1,ri(thick*(W.k if W.zp is None else 1.1))))
    def ball(s,x,y,z,rx,ry,rz,m,t=0,f=None):
        W=NOW[-1]
        if W is ONE: return B0.ball(s,x,y,z,rx,ry,rz,m,t,f)
        k=W.k;X0,Y0,Z_=W.x(x+.5)-.5,W.y(y+.5)-.5,W.z(z+.5)-.5;a,b,c=(rx+.3)*k,(ry+.3)*k,(rz+.3)*k
        g=lambda q:(lambda X,Y,Z:q(np.floor(x+(X-X0)/k+.5).astype(int),np.floor(y+(Y-Y0)/k+.5).astype(int),np.floor(z+(Z-Z_)/k+.5).astype(int)))
        T=t if f is None else f
        return B0.put(s,ri(X0-a)-1,ri(X0+a)+2,ri(Y0-b)-1,ri(Y0+b)+2,ri(Z_-c)-1,ri(Z_+c)+2,g(m) if callable(m) else m,g(T) if callable(T) else T,lambda X,Y,Z:((X-X0)/a)**2+((Y-Y0)/b)**2+((Z-Z_)/c)**2<=1)
    def cyl(s,x,y,z0,z1,r,m,t=0,rf=None):
        W=NOW[-1]
        if W is ONE: return B0.cyl(s,x,y,z0,z1,r,m,t,rf)
        k=W.k;X0,Y0=W.x(x+.5)-.5,W.y(y+.5)-.5;e,f=ri(W.z(z0)),ri(W.z(z1));f=max(f,e+1);R=(r+5)*k
        g=lambda q:(lambda X,Y,Z:q(np.floor(x+(X-X0)/k+.5).astype(int),np.floor(y+(Y-Y0)/k+.5).astype(int),np.clip(np.floor(W.iz(Z+.5)),z0,max(z0,z1-1)).astype(int)))
        return B0.put(s,ri(X0-R),ri(X0+R)+1,ri(Y0-R),ri(Y0+R)+1,e,f,g(m) if callable(m) else m,g(t) if callable(t) else t,lambda X,Y,Z:(X-X0)**2+(Y-Y0)**2<=(((r if rf is None else rf((W.iz(Z+.5)-.5-z0)/(z1-z0)))+.3)*k)**2)
vx.B=B
class at:   # work under another stretch for a while
    def __init__(s,W): s.W=W
    def __enter__(s): NOW.append(s.W)
    def __exit__(s,*a): NOW.pop()
def even(fn,k):   # something that keeps its shape: grows by k round the spot it stands on
    def f(b,x,y,z,*a,**o):
        W=NOW[-1]
        if W.zp is None: return fn(b,x,y,z,*a,**o)
        with at(Id(k,k,None,(x,y,z),(W.x(x),W.y(y),W.z(z)),k)): return fn(b,x,y,z,*a,**o)
    f.even=1;return f
GROW=dict(barrel=1.75,crate=1.6,sack=1.6,jar=1.55,pot=1.45,basket=1.5,cat=1.35,kitty=1.35,lantern=1.6,paper=1.5,bench=1.9,table=2.0,stool=2.1,umbrella=1.7,logs=1.45,bananas=1.6,flower=1.3,plant=1.35,rooster=1.5,hb=1.5,surf=1.5,cogw=1.3,shroom=1.4,rock=1.4,wheel=1.4)
def grow(mod):
    for n,k in GROW.items():
        f=mod.__dict__.get(n)
        if f is not None and not hasattr(f,'even'): setattr(mod,n,even(f,k))
grow(vx)
shoot0=vx.shoot
def shoot(b,name,out,foot=0,H=0): NOW.append(ONE);shoot0(b,name,out,440,480);NOW.pop()
vx.shoot=shoot
