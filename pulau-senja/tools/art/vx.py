# A tiny building kit. Shops are made of little blocks (x right, y away from us, z up), then turned into a pixel picture with its own shape, shade and lights.
import numpy as np
from scipy.ndimage import gaussian_filter
MX,MY,NX,NY,NZ=40,54,304,190,250;K=.5
MATS=['air'];RAMP=[np.zeros((7,3))];GLOW=[0.]
def mat(name,hexc,sat=1.,glow=0.,dark=(58,18,50),light=(255,232,160),d=.74,l=.46):
    b=np.array([int(hexc[i:i+2],16) for i in (0,2,4)],float);g=b.mean();b=g+(b-g)*sat;r=[]
    for i in range(7):
        f=(i-3)/3;r.append(b*(1+f*d)+np.array(dark)*(-f*d) if f<0 else b*(1-f*l)+np.array(light)*(f*l))
    MATS.append(name);RAMP.append(np.clip(np.array(r),0,255));GLOW.append(glow);return len(MATS)-1
M={}
for n,h,*o in [('stone','8c7c68'),('stone2','b4aa98'),('mortar','6c5c54'),('brick','c05838'),('plaster','e4dcf6'),('plaster2','d8c8e8'),('green','38a888'),('green2','1f8a70'),('teal','3fa4bc'),('teal2','2c7c9c'),('wood','a86838'),('wood2','7c4c2c'),('pale','dca858'),('yellow','f8d068'),('white','fbf3dc'),('red','cc3828'),('red2','a82c2c'),('gold','f0b838'),('terra','dc5434'),('slate','5c6080'),('zinc','a8b8c8'),('rust','c47444'),('straw','ecbc50'),('leaf','44ac1c'),('leaf2','1c8c2c'),('pink','f47ca4'),('orange','f08c28'),('banana','f8d430'),('purple','9860c8'),('cloth','fbf3dc'),('cloth2','e0483c'),('blue','3c7cd4'),('iron','5c5c6c'),('dark','40283a'),('floor','e4c698'),('floor2','c06c48'),('coal','44404e'),('clay','d47444'),('sack','d4b478'),('rope','bc9454'),('log','94603a'),('logend','f0cc80'),('maroon','83382e'),('rose','e8bcae'),('soil','6c4428'),('shake','a07430')]: M[n]=mat(n,h)
M['paper']=mat('paper','e8dab4',d=.12,l=.06);M['glass']=mat('glass','5cbcec',glow=.0);M['lit']=mat('lit','ffcf7a',glow=1.,d=.45);M['warm']=mat('warm','c98a4a',glow=.42,d=.6);M['lampion']=mat('lampion','c9523a',glow=.62,d=.5,l=.5);M['fire']=mat('fire','f2701e',glow=1.2,dark=(170,30,16),light=(255,206,84),d=.7,l=.75)
rng=np.random.default_rng(5);TB=rng.random((256,256))
def h2(i,j=0,s=0): return TB[(np.asarray(i).astype(int)*7+s*31)%256,(np.asarray(j).astype(int)*13+s*17+np.asarray(i).astype(int)*3)%256]
def vn(x,y,s=0):
    x=np.asarray(x,float);y=np.asarray(y,float);i=np.floor(x);j=np.floor(y);f=x-i;g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g)
    return (h2(i,j,s)*(1-f)+h2(i+1,j,s)*f)*(1-g)+(h2(i,j+1,s)*(1-f)+h2(i+1,j+1,s)*f)*g
def rt(i,j=0,s=0,a=.18,b=.82):
    v=h2(i,j,s);return np.where(v<a,-1,np.where(v>b,1,0))
class B:
    def __init__(s): s.m=np.zeros((NX,NY,NZ),'uint8');s.t=np.zeros((NX,NY,NZ),'int8');s.lights=[];s.smoke=[]
    def cut(s,x0,x1,y0,y1,z0,z1):
        a,b=max(0,int(x0)+MX),min(NX,int(x1)+MX);c,d=max(0,int(y0)+MY),min(NY,int(y1)+MY);e,f=max(0,int(z0)),min(NZ,int(z1));return (slice(a,b),slice(c,d),slice(e,f)),np.ogrid[a-MX:b-MX,c-MY:d-MY,e:f]
    def put(s,x0,x1,y0,y1,z0,z1,m,t=0,w=None):
        sl,(X,Y,Z)=s.cut(x0,x1,y0,y1,z0,z1);sh=s.m[sl].shape
        if 0 in sh: return s
        mm=m(X,Y,Z) if callable(m) else (M[m] if isinstance(m,str) else m);tt=t(X,Y,Z) if callable(t) else t
        mm=np.broadcast_to(mm,sh);tt=np.broadcast_to(tt,sh);ww=np.broadcast_to(w(X,Y,Z),sh) if w else np.ones(sh,bool)
        s.m[sl]=np.where(ww,mm,s.m[sl]);s.t[sl]=np.where(ww,np.clip(tt,-9,9),s.t[sl]).astype('int8');return s
    def dig(s,*a,w=None): return s.put(*a,0,0,w)
    # a wall you see from the front: the texture says colour, tone and which bits stand proud
    def wall(s,x0,x1,y,z0,z1,tex,thick=5,w=None):
        sl,(X,Y,Z)=s.cut(x0,x1,y,y+thick,z0,z1);m,t,p=tex(X,Z);m=np.broadcast_to(m,(len(X),1,Z.size));t=np.broadcast_to(t,m.shape);p=np.broadcast_to(p,m.shape)
        ff=(lambda A,B_,C:np.broadcast_to(w(A,C),(A.size,1,C.size))) if w else (lambda A,B_,C:np.ones((A.size,1,C.size),bool))
        s.put(x0,x1,y,y+thick,z0,z1,lambda *_:m,lambda *_:np.where(p>0,t,t-1),ff);s.put(x0,x1,y-1,y,z0,z1,lambda *_:m,lambda *_:t,lambda A,B_,C:ff(A,B_,C)&(p>0));return s
    def hf(s,x0,x1,y0,y1,fn,thick=4):
        a,b=max(0,int(x0)+MX),min(NX,int(x1)+MX);c,d=max(0,int(y0)+MY),min(NY,int(y1)+MY);X,Y=np.mgrid[a-MX:b-MX,c-MY:d-MY];zt,m,t,ok=fn(X,Y);zt=np.round(zt).astype(int);Z=np.arange(NZ)[None,None]
        q=(Z<=zt[...,None])&(Z>zt[...,None]-thick)&np.broadcast_to(ok,zt.shape)[...,None];S=(slice(a,b),slice(c,d));s.m[S]=np.where(q,np.broadcast_to(m,zt.shape)[...,None],s.m[S]);s.t[S]=np.where(q,np.clip(np.broadcast_to(t,zt.shape),-9,9)[...,None],s.t[S]).astype('int8');return s
    def ball(s,x,y,z,rx,ry,rz,m,t=0,f=None):
        return s.put(x-rx-1,x+rx+2,y-ry-1,y+ry+2,z-rz-1,z+rz+2,m,t if f is None else f,lambda X,Y,Z:((X-x)/(rx+.3))**2+((Y-y)/(ry+.3))**2+((Z-z)/(rz+.3))**2<=1)
    def cyl(s,x,y,z0,z1,r,m,t=0,rf=None):
        return s.put(x-r-4,x+r+5,y-r-4,y+r+5,z0,z1,m,t,lambda X,Y,Z:(X-x)**2+(Y-y)**2<=((r if rf is None else rf((Z-z0)/(z1-z0)))+.3)**2)
# ---- surfaces
def planks(m,h=7,gap=-2,L=58,sd=0):
    h=max(8,round(h*1.45));L=84
    def f(X,Z): r=Z//h;j=(X+(h2(r,3,sd)*L).astype(int))%L;g=(Z%h==0)|(j==0);return M[m],np.where(g,gap,rt(r,(X+(h2(r,3,sd)*L).astype(int))//L,sd)+(Z%h>=h-2)*1),~g
    return f
def boards(m,h=8,gap=-2,sd=0):
    h=max(8,round(h*1.4))
    def f(X,Z): c=X//h;g=X%h==0;return M[m],np.where(g,gap,rt(c,0,sd,.3,.7)+(X%h==1)*1),~g
    return f
def stones(m='stone',h=8,L=15,sd=0,mo='mortar'):
    h=round(h*1.45);L=round(L*1.35)
    def f(X,Z):
        r=Z//h;o=(h2(r,1,sd)*L).astype(int)+(r%2)*(L//2);w=L+((h2(r,2,sd)*5).astype(int));c=(X+o)//w;j=(X+o)%w;v=Z%h;g=(v==0)|(j==0)|((v==h-1)&((j==1)|(j==w-1)))|((v==1)&((j==1)|(j==w-1)))
        return np.where(g,M[mo],M[m]),np.where(g,-1,rt(r*5+c,c,sd,.3,.72)+(v>=h-2)*1-(v==1)*1),~g
    return f
def bricks(sd=0): return stones('brick',5,10,sd)
def plaster(m='plaster',z0=0,sd=0,chip=.70):
    b=bricks(sd)
    def f(X,Z):
        n=vn(X/17,Z/11,sd)*.65+vn(X/6,Z/5,sd+3)*.35;low=np.clip(1-(Z-z0)/26.,0,1);c=(n+low*.16)>9;e=c;bm,bt,bp=b(X,Z)
        return np.where(c,bm,M[m]),np.where(c,bt-1,np.where(e,-2,0)-(low>.62)*1*(vn(X/9,0,sd+7)>.35)+(n<.26)*1),~c
    return f
# ---- roofs. s is how far up the slope, u is along it
def tile_scale(m,m2=None,w=10,h=9,sd=0):
    w=round(w*.75)*2;h=h*1.45
    def f(u,s):
        r=np.floor(s/h);x=(u+(r%2)*(w/2))%w-w/2+.5;v=s-r*h;low=v<(np.abs(x)/(w/2))**2.2*4.2;r=np.where(low,r-1,r);v=np.where(low,v+h,v);c=np.floor((u+(r%2)*(w/2))/w)
        t=rt(c,r,sd,.10,.84)+(v<3.2+(np.abs(x)/(w/2))**2*4)*1-(v>h-1.5)*2-((np.abs(x)>w/2-1.1)&(v>3))*1;old=h2(c,r,sd+5)>.88
        return 2.2*(1-v/(h+4))-old*1.,np.where(old,M[m2 or m],M[m]),t
    return f
def tile_barrel(m,m2=None,w=8,h=13,sd=0):
    w=round(w*.75)*2;h=h*1.4
    def f(u,s):
        x=u%w-w/2+.5;c=np.floor(u/w);r=np.floor((s+(h2(c,1,sd)*3).astype(int))/h);v=(s+(h2(c,1,sd)*3).astype(int))-r*h;k=np.abs(x)/(w/2)
        t=rt(c,r,sd,.10,.86)+(k<.40)*1-(k>.80)*2-(v>h-1.4)*2+(v<1.4)*1;old=h2(c,r,sd+5)>.90
        return 3.0*np.sqrt(np.clip(1-k*k,0,1))+1.6*(1-v/h),np.where(old,M[m2 or m],M[m]),t
    return f
def tile_zinc(m,sd=0,ru=.62):
    ru=9
    def f(u,s):
        x=u%8;c=np.floor(u/30);r=np.floor(s/44);n=vn(u/15,s/19,sd)*.6+vn(u/5,s/6,sd+1)*.4;rust=n+(s%44<8)*.10>ru;pat=h2(c,r,sd+4)>.86
        return 1.6*(x<4)+1.2*(1-(s%44)/44),np.where(rust,M['rust'],np.where(pat,M['zinc'],M[m])),(x<3)*1-(x==6)*1-(s%44>42.4)*2+(s%44<1.5)*1
    return f
def tile_straw(m='straw',sd=0,h=11):
    h=14
    def f(u,s):
        u=np.asarray(u).astype(int)//2;        o=h2(u,np.floor(s/h),sd)*4.5;r=np.floor((s+o)/h);v=s+o-r*h
        return 2.6*(1-v/h),np.where(h2(u//2,r,sd+2)>2,M['wood'],M[m]),(h2(u,r,sd+1)*2).astype(int)-(v>h-2.6)*2+(v<2)*1-(h2(u//13,r,sd+3)<.2)*1
    return f
def roof(b,x0,x1,y0,y1,z,rise,tex,ry=None,hip=(0,0),p=1.,flare=0,horn=0,trim='white',ext=8,cap=None,scal=1,thick=5):
    ry=(y0+y1)/2 if ry is None else ry;run=ry-y0;xc=(x0+x1)/2;hw=(x1-x0)/2;P=lambda t:np.clip(t,0,1)**p;L=np.hypot(1,rise/run)
    def hh(X,Y):
        zf=rise*P((Y-y0+.5)/run);zb=rise*P((y1-Y)/max(1,y1-ry));z1=np.minimum(zf,zb);face=np.zeros(X.shape,int)
        if hip[0]: q=rise*P((X-x0+.5)/hip[0]);face=np.where(q<z1,1,face);z1=np.minimum(z1,q)
        if hip[1]: q=rise*P((x1-X-.5)/hip[1]);face=np.where(q<z1,2,face);z1=np.minimum(z1,q)
        e=np.clip((np.abs(X-xc)/hw-.55)/.45,0,1)**2;return z1+flare*e*(1-np.clip(z1/rise,0,1))**1.5+horn*(np.abs(X-xc)/hw)**5*np.clip(z1/rise,0,1),face
    def fn(X,Y):
        H,face=hh(X,Y);s=np.where(face==0,(Y-y0+.5)*L,np.where(face==1,(X-x0+.5)*np.hypot(1,rise/max(1,hip[0])),(x1-X-.5)*np.hypot(1,rise/max(1,hip[1]))));u=np.where(face==0,X-x0,Y-y0+200);d,m,t=tex(u,s);return z+H+d,m,t-(face==2)*1,True
    b.hf(x0,x1,y0,y1,fn,thick)
    # board under the edge, cut like lace
    def lace(X,Y): H,_=hh(X,Y*0+y0);return z+H,M[trim],(X%6<3)*1,True
    b.hf(x0,x1,y0,y0+3,lace,5)
    if scal:
        def lace2(X,Y): H,_=hh(X,Y*0+y0);k=np.abs((X-x0)%8-3.5);return z+H-4,M[trim],-1+(k<1)*1,True
        X=np.arange(int(x0),int(x1))
        for i in range(7): b.hf(x0,x1,y0-1,y0+1,lambda X,Y,i=i:(lambda H:(z+H-4-i,M[trim],1-(i>4),np.abs((X-x0)%12-5.5)<[6,6,5.6,5.2,4.6,3.6,2.4][i]))(hh(X,Y*0+y0)[0]),1)
    if not hip[0]: b.hf(x0-1,x0+3,y0,ry,lambda X,Y:(z+hh(X*0+x0+1,Y)[0]+3,M[trim],0,True),6)
    if not hip[1]: b.hf(x1-3,x1+1,y0,ry,lambda X,Y:(z+hh(X*0+x1-2,Y)[0]+3,M[trim],-1,True),6)
    rx0=x0+hip[0]*(1. if hip[0] else 0);rx1=x1-hip[1];c=cap or trim
    b.hf(rx0-1,rx1+1,ry-3,ry+3,lambda X,Y:(z+hh(X,Y*0+ry)[0]+3-np.abs(Y-ry)*.7,M[c],rt((X-x0)//9,0,3)+((X-x0)%9==1)*1-((X-x0)%9==0)*2,True),6)
    for i,(hx,sg) in enumerate(((hip[0],1),(hip[1],-1))):
        if hx:
            for k in range(int(hx*1.0)):
                X0=(x0+k) if sg>0 else (x1-1-k);Y=y0+run*(k+.5)/hx;H=z+hh(np.array([[X0]]),np.array([[Y]]))[0][0,0];b.put(X0-1,X0+2,Y-1,Y+2,H-1,H+3,c,int(k%7==0)*-2+int(k%7==1))
    return lambda x,y:z+hh(np.array([[x]]),np.array([[y]]))[0][0,0]
# a gable that looks at us
def gable(b,xc,hw,y0,y1,z,rise,tex,wall,p=1.,trim='white',oh=6,over=6,cap=None,fin='gold',thick=5):
    L=np.hypot(1,rise/(hw));H=lambda X:rise*np.clip(1-np.abs(X-xc)/(hw+over),0,1)**p
    if wall: b.wall(xc-hw,xc+hw,y0+oh,z-2,z+rise,wall,5,lambda X,Z:Z<z+H(X)-2)
    def fn(X,Y): d,m,t=tex(Y-y0+300,(hw+over-np.abs(X-xc))*L);return z+H(X)+d,m,t-(X>xc)*1,True
    b.hf(xc-hw-over,xc+hw+over+1,y0,y1,fn,thick)
    b.hf(xc-hw-over,xc+hw+over+1,y0-1,y0+3,lambda X,Y:(z+H(X)+2,M[trim],(np.abs(X-xc)%7<1)*-1+(X<xc)*1,True),8)
    b.hf(xc-hw-over,xc+hw+over+1,y0,y0+1,lambda X,Y:(z+H(X)-6,M[trim],-2,np.abs(X-xc)%6<3),2)
    b.hf(xc-2,xc+3,y0,y1,lambda X,Y:(z+rise+3-np.abs(X-xc)*.6,M[cap or trim],((Y-y0)%8==0)*-2,True),5)
    if fin: b.put(xc-1,xc+2,y0-1,y0+2,z+rise+2,z+rise+13,fin,0,lambda X,Y,Z:(np.abs(X-xc)<=1)&((Z-z-rise-2)%5!=4)|(np.abs(X-xc)<1));b.ball(xc,y0,z+rise+7,2,2,2,fin,1)
def tile_shake(m,m2=None,w=8,h=9,sd=0):
    w=w*1.7;h=h*1.45
    def f(u,s):
        r=np.floor(s/h);c=np.floor((u+(h2(r,2,sd)*w))/w);x=(u+(h2(r,2,sd)*w))%w;v=s-r*h;low=v<h2(c,r,sd)*3.2;r=np.where(low,r-1,r);v=np.where(low,v+h,v);c=np.floor((u+(h2(r,2,sd)*w))/w);x=(u+(h2(r,2,sd)*w))%w
        t=rt(c,r,sd,.14,.82)+(v<1.8)*1-(v>h-1.4)*2-(x<1)*2*1;old=h2(c,r,sd+5)>.93
        return 2.4*(1-v/(h+3)),np.where(old,M[m2 or m],M[m]),t
    return f
def umbrella(b,x,y,z,r,a='cloth',c='cloth2',n=8):
    b.put(x-1,x+1,y-1,y+1,0,z+8,'wood',0)
    def fn(X,Y): q=np.sqrt((X-x+.5)**2+((Y-y+.5)*1.15)**2);k=np.floor((np.arctan2(Y-y+.5,X-x+.5)/6.2832+.5)*n).astype(int)%2;ph=np.abs(((np.arctan2(Y-y+.5,X-x+.5)/6.2832+.5)*n)%1-.5);return z+(1-q/r)*11-(q>r-2)*1,np.where(k,M[a],M[c]),(q<r*.35)*1-(q>r-1.6)*1,q<=r-(ph>.42)*1.2
    b.hf(x-r-1,x+r+2,y-r-1,y+r+2,fn,3);b.ball(x,y,z+13,1,1,2,'gold',1)
def stool(b,x,y,z,m='red',h=9): b.cyl(x,y,z+h-2,z+h,3,m,1);[b.put(x+q,x+q+1,y-2,y+2,z,z+h-2,m,-2) for q in (-3,2)]
def table(b,x,y,z,r=10,m='pale',h=13): b.cyl(x,y,z+h-2,z+h,r,m,lambda X,Y,Z:((X+Y)%5==0)*-1+1);b.cyl(x,y,z,z+h-2,1,'wood2');b.cyl(x,y,z,z+1,4,'wood2')
def bulbs(b,a,c,sag=9,n=9):
    (x0,y0,z0),(x1,y1,z1)=a,c;L=int(abs(x1-x0))
    for i in range(L+1): t=i/L;b.put(round(x0+(x1-x0)*t),round(x0+(x1-x0)*t)+1,round(y0+(y1-y0)*t),round(y0+(y1-y0)*t)+1,round(z0+(z1-z0)*t-sag*4*t*(1-t)),round(z0+(z1-z0)*t-sag*4*t*(1-t))+1,'dark')
    for i in range(n):
        t=(i+.5)/n;x,y,z=round(x0+(x1-x0)*t),round(y0+(y1-y0)*t),round(z0+(z1-z0)*t-sag*4*t*(1-t));b.put(x-1,x+2,y-1,y+1,z-4,z,'lit',2);i%3==1 and b.lights.append((x,y,z-2,46))
def logs(b,x,y,z,n=5,rows=3,r=5,d=26):
    for j in range(rows):
        for i in range(n-j): cx=x+r+1+i*(2*r+1)+j*(r+.5);cz=z+r+j*(2*r-1);b.put(cx-r-1,cx+r+2,y,y+d,cz-r-1,cz+r+2,'log',lambda X,Y,Z:rt(X//2,i,3),lambda X,Y,Z,cx=cx,cz=cz:(X-cx)**2+(Z-cz)**2<=(r+.3)**2);b.put(cx-r-1,cx+r+2,y-1,y+1,cz-r-1,cz+r+2,'logend',lambda X,Y,Z,cx=cx,cz=cz:np.where((np.sqrt((X-cx)**2+(Z-cz)**2)).astype(int)%2==0,1,-1),lambda X,Y,Z,cx=cx,cz=cz:(X-cx)**2+(Z-cz)**2<=(r-.8)**2)
def chimney(b,x0,x1,y0,y1,z0,z1,k='brick',cap='stone2'):
    b.wall(x0,x1,y0,z0,z1,stones(k,5 if k=='brick' else 8,10 if k=='brick' else 14,x0),5);b.put(x0,x1,y0+4,y1,z0,z1,k,-1);b.put(x0-3,x1+3,y0-3,y1+3,z1,z1+5,cap,lambda X,Y,Z:(Z==z1+4)*1-(X%11==0)*2);b.put(x0+3,x1-3,y0+3,y1-3,z1+4,z1+5,'dark');b.smoke.append(((x0+x1)/2,(y0+y1)/2,z1+8))
# ---- parts
def post(b,x,y,z0,z1,m='white',w=5,foot='stone',cap=1):
    b.put(x,x+w,y,y+w,z0,z1,m,lambda X,Y,Z:(X==x)*1-(X==x+w-1)*1-(h2(X,Z//7,2)<.08)*1)
    if foot: b.put(x-1,x+w+1,y-1,y+w+1,z0,z0+5,foot,lambda X,Y,Z:(Z==z0+4)*1-(Z==z0)*1)
    if cap:
        b.put(x-1,x+w+1,y-1,y+w+1,z1-9,z1-7,m,1)
        for i in range(8): b.put(x-1-i,x+w+1+i,y+1,y+w-1,z1-7+i if i<7 else z1-1,z1-6+i if i<7 else z1,m,-(i%2),lambda X,Y,Z,i=i:(X<x)&(X>=x-1-i)|(X>=x+w)&(X<=x+w+i))
def beam(b,x0,x1,y,z,m='wood',h=5,d=5): b.put(x0,x1,y,y+d,z,z+h,m,lambda X,Y,Z:(Z==z+h-1)*1-(Z==z)*1-(h2(X//6,Z,4)<.14)*1)
def rail(b,x0,x1,y,z,h=15,m='white',kind=0,skip=()):
    ok=lambda X:~np.any([(X>=a)&(X<c) for a,c in skip],axis=0) if skip else np.ones(X.shape,bool)
    b.put(x0,x1,y-1,y+3,z+h-3,z+h,m,lambda X,Y,Z:(Z==z+h-1)*1-(Z==z+h-3)*1,lambda X,Y,Z:ok(X));b.put(x0,x1,y,y+2,z+2,z+4,m,0,lambda X,Y,Z:ok(X))
    if kind==0: b.put(x0,x1,y,y+2,z+3,z+h-2,m,lambda X,Y,Z:((X-x0)%6==1)*1-1,lambda X,Y,Z:ok(X)&((((X-x0)%6)<2)|((((X-x0)%6)<3)&((Z-z)%6==3))))
    elif kind==1: b.put(x0,x1,y,y+1,z+3,z+h-2,m,0,lambda X,Y,Z:ok(X)&((np.abs((X-x0)%14-7+.5)*(h-5)/7-(Z-z-3)<1.3)&(np.abs((X-x0)%14-7+.5)*(h-5)/7-(Z-z-3)>-1.3)|(np.abs((h-5)-np.abs((X-x0)%14-7+.5)*(h-5)/7-(Z-z-3))<1.3)|((X-x0)%14==0)))
    else: b.put(x0,x1,y,y+2,z+3,z+h-2,m,lambda X,Y,Z:rt(X//5,0,8)-(X%5==0)*2,lambda X,Y,Z:ok(X)&~((np.abs(X%10-5)<2)&(np.abs(Z-z-h/2)<3)))
def heart(x,z,r): x=np.abs(x);return ((x-r*.5)**2+(z-r*.35)**2<=(r*.62)**2)|((z<=r*.4)&(x+(-z)*.86<=r*1.08)&(z>-r*1.15))
def shut(b,x,y,z0,z1,w,m,t=0):
    b.put(x,x+w,y-2,y,z0,z1,m,lambda X,Y,Z:t+np.where((X==x)|(X==x+w-1)|(Z<z0+2)|(Z>=z1-2)|(np.abs(Z-(z0+z1)//2)<1),1,0));zc=(z0+z1)//2+3;b.put(x,x+w,y-4,y-2,zc-6,zc+5,'white',1,lambda X,Y,Z:heart(X-x-w/2+.5,Z-zc,min(3.6,w/2-1.4)));b.put(x,x+w,y-3,y-2,z0,z1,m,lambda X,Y,Z:t+1-(X==x+w-1)*1,lambda X,Y,Z:(X==x)|(X==x+w-1)|(Z<z0+2)|(Z>=z1-2))
def window(b,x0,x1,y,z0,z1,fr='white',sh=None,lit=1,sill=1,sw=9,cols=2,rows=2,arch=0,curt='cloth',box=None):
    xc=(x0+x1)/2-.5;hw=(x1-x0)/2;A=lambda X,Z:(Z<z1-arch)|(((X-xc)/hw)**2+((Z-(z1-arch))/max(arch,1))**2<=1.02) if arch else np.ones(np.broadcast(X,Z).shape,bool)
    b.put(x0-3,x1+3,y-3,y+1,z0-3,z1+3,fr,lambda X,Y,Z:(Z>=z1)*1-(X>=x1)*1,(lambda X,Y,Z:(Z<z1-arch)|(((X-xc)/(hw+2))**2+((Z-(z1-arch))/(arch+2))**2<=1.02)) if arch else None)
    b.dig(x0,x1,y-3,y+6,z0,z1,w=lambda X,Y,Z:A(X,Z));cw=(x1-x0)/cols;rh=(z1-z0)/rows
    def g(X,Y,Z): return np.where((np.abs(X-xc)>hw*.50+((Z-z0)/(z1-z0))*hw*.22),M['cloth'],M['lit'] if lit else M['glass'])
    def gt(X,Y,Z): return np.where(np.abs(X-xc)>hw*.50+((Z-z0)/(z1-z0))*hw*.22,-1-(X%3==0)*1,((X-Z*.6)%13<3)*1+(Z>z1-6)*-1-(h2(X//4,Z//5,6)<.15)*1)
    b.put(x0,x1,y+3,y+5,z0,z1,g,gt,lambda X,Y,Z:A(X,Z));b.put(x0,x1,y,y+3,z0,z1,fr,lambda X,Y,Z:0,lambda X,Y,Z:A(X,Z)&((((X-x0+1)%cw<2)&(X>x0+1)&(X<x1-2))|(((Z-z0+1)%rh<2)&(Z>z0+1)&(Z<z1-2))))
    if sill: b.put(x0-4,x1+4,y-5,y,z0-4,z0-1,fr,lambda X,Y,Z:(Z==z0-2)*1-(Z==z0-4)*2)
    if sh: shut(b,x0-3-sw,y,z0-1,z1-arch//2+1,sw,sh);shut(b,x1+3,y,z0-1,z1-arch//2+1,sw,sh,-1)
    if box: b.put(x0-3,x1+3,y-9,y-3,z0-9,z0-2,'wood',lambda X,Y,Z:(Z==z0-3)*1-(X%8==0)*2);plant(b,(x0+x1)/2,y-6,z0-1,(x1-x0)/2+1,3,5,box)
    if lit: b.lights.append(((x0+x1)/2,y,(z0+z1)/2,'w'))
def door(b,x0,x1,y,z0,z1,m='wood',fr='white',arch=0,two=0,knob='gold',lite=1,top=0):
    xc=(x0+x1)/2-.5;hw=(x1-x0)/2;A=lambda X,Z,k=0:(Z<z1-arch)|(((X-xc)/(hw+k))**2+((Z-(z1-arch))/(max(arch,1)+k))**2<=1.02) if arch else np.ones(np.broadcast(X,Z).shape,bool)
    b.put(x0-3,x1+3,y-2,y+1,z0,z1+3,fr,lambda X,Y,Z:(Z>=z1)*1-(X>=x1)*1,lambda X,Y,Z:A(X,Z,3));b.dig(x0,x1,y-3,y+6,z0,z1,w=lambda X,Y,Z:A(X,Z))
    n=2 if two else 1;w=(x1-x0)/n;u=lambda X:(X-x0)%w
    def dm(X,Y,Z): v=(Z-z0)/(z1-z0);return np.where((v>.60)&(v<.88)&(u(X)>=3)&(u(X)<w-3)&(lite>0),M['lit'],M[m])
    def dt(X,Y,Z): v=Z-z0;H=z1-z0;pan=(u(X)>=3)&(u(X)<w-3)&(((v>4)&(v<H*.28))|((v>H*.34)&(v<H*.55)));e=pan&((u(X)<4)|(v==5)|(v==int(H*.34)+1));return np.where(e,-2,np.where(pan,-1,(u(X)<1)*-3+rt(X//4,Z//11,7)))
    b.put(x0,x1,y+3,y+6,z0,z1,dm,dt,lambda X,Y,Z:A(X,Z));kx=(x0+w-3) if two else x1-6;b.put(kx,kx+2,y+1,y+3,z0+(z1-z0)*.44,z0+(z1-z0)*.44+3,knob,2)
    if two: b.put(x0+w+1,x0+w+3,y+1,y+3,z0+(z1-z0)*.44,z0+(z1-z0)*.44+3,knob,1)
    if lite: b.lights.append(((x0+x1)/2,y,z0+(z1-z0)*.7,'w'))
def steps(b,x0,x1,y1,z1,n=3,d=6,m='stone2',grow=0):
    for i in range(n): z=z1*(n-i)/(n+0.)-z1/n;g=i*grow;b.put(x0-g,x1+g,y1-d*(i+1),y1+1,0,max(2,z),m,lambda X,Y,Z,z=z,i=i:(Z>=max(2,z)-2)*1-(Z<1)*1+rt(X//17,i,9)-((X+i*7)%17==0)*2)
def plinth(b,x0,x1,y0,y1,z,tex=None,top='floor',tt=None):
    b.put(x0,x1,y0,y1,0,z,top,tt or (lambda X,Y,Z:rt(X//12,Y//10,3)-(X%12==0)*2-(Y%10==0)*1));b.wall(x0,x1,y0,0,z-2,tex or stones(),4);b.put(x0-1,x1+1,y0-2,y0+3,z-3,z,'stone2',lambda X,Y,Z:(Z==z-1)*1-(X%19==0)*2-(Z==z-3)*1)
def awning(b,x0,x1,y0,y1,z0,z1,a='cloth',c='cloth2',w=9,pole='wood',sag=2.5):
    def fn(X,Y): t=(Y-y0)/(y1-y0);k=((X-x0)//w)%2;return z0+(z1-z0)*t-sag*np.sin(np.pi*np.clip(t,0,1)),np.where(k,M[a],M[c]),(t>.86)*-1+(t<.12)*1-((X-x0)%w==0)*1,True
    b.hf(x0,x1,y0,y1,fn,4)
    for i in range(6): b.put(x0,x1,y0-1,y0,z0-2-i,z0-1-i,lambda X,Y,Z:np.where(((X-x0)//w)%2,M[a],M[c]),-i//3,lambda X,Y,Z,i=i:np.abs((X-x0)%w-w/2+.5)<w/2-max(0,i-3)*1.3)
    if pole: b.put(x0,x0+2,y0+1,y0+3,0,z0,pole);b.put(x1-2,x1,y0+1,y0+3,0,z0,pole,-1)
def lantern(b,x,y,z,drop=6,m='iron',big=0,r=70):
    b.put(x,x+1,y,y+1,z-drop,z,'iron');z-=drop;w=3+big;b.put(x-w,x+w+1,y-w,y+w+1,z-1,z+1,m,1);b.put(x-w+1,x+w,y-w+1,y+w,z-8-big*2,z-1,'lit',lambda X,Y,Z:(Z>z-5)*1+1);b.put(x-w,x+w+1,y-w,y+w+1,z-8-big*2,z-1,m,0,lambda X,Y,Z:((X==x-w)|(X==x+w))&((Y==y-w)|(Y==y+w)));b.put(x-w,x+w+1,y-w,y+w+1,z-10-big*2,z-8-big*2,m);b.lights.append((x,y-3,z-5,r))
def paper(b,x,y,z,m='lampion',r=5):
    b.put(x,x+1,y,y+1,z,z+5,'dark');b.ball(x,y,z-r,r+1,r+1,r,m,0,lambda X,Y,Z:(X%3==0)*-1+1);b.put(x-2,x+3,y-2,y+3,z-1,z+1,'gold');b.put(x-2,x+3,y-2,y+3,z-2*r-1,z-2*r+1,'gold',-1);b.put(x,x+1,y,y+1,z-2*r-6,z-2*r-1,'gold');b.lights.append((x,y-r-1,z-r,58))
def flower(b,x,y,z,m):
    for dx,dz in ((-2,0),(2,0),(0,2),(0,-2)): b.ball(x+dx,y,z+dz,1,1,1,m,1)
    b.ball(x,y-1,z,1,1,1,'banana' if m!='banana' else 'orange',1)
def plant(b,x,y,z,rx,ry,rz,fl=None,n=None,g='leaf',seed=1,big=2):
    R=np.random.default_rng(abs(int(seed*97+x*13+z)));n=n or int(6+rx*rz*.40);big=big*1.45
    for i in range(n):
        a=R.random()*6.283;q=np.sqrt(R.random());c=R.random();px=x+np.cos(a)*rx*q;py=y+np.sin(a)*ry*q;pz=z+rz*c*np.sqrt(max(0,1-q*q*.8));s=big*(.6+R.random()*.6);b.ball(round(px),round(py),round(pz),s,s*.8,s*.62,g if R.random()<.72 else 'leaf2',int(-1+c*3.4))
    if fl:
        for i in range(int(rx*.55)+2): a=R.random()*6.283;q=np.sqrt(R.random());c=.45+R.random()*.6;flower(b,round(x+np.cos(a)*rx*q),round(y-ry*.6*abs(np.sin(a))-4),round(z+rz*c*np.sqrt(max(0,1-q*q*.7))+1),fl)
def vine(b,pts,fl='pink',w=5,seed=3,g='leaf',dens=.8):
    R=np.random.default_rng(abs(int(seed)))
    for (x0,y0,z0),(x1,y1,z1) in zip(pts,pts[1:]):
        n=int(max(abs(x1-x0),abs(z1-z0),abs(y1-y0))*dens)+1
        for i in range(n):
            t=i/n;x=x0+(x1-x0)*t+R.normal()*w*.5;y=y0+(y1-y0)*t-R.random()*3;z=z0+(z1-z0)*t+R.normal()*w*.42;s=2.4+R.random()*1.8;b.ball(round(x),round(y),round(z),s,s*.7,s*.7,g if R.random()<.7 else 'leaf2',int(R.random()*3)-1)
            if R.random()<.15 and fl: flower(b,round(x+R.normal()*2),round(y-4),round(z+R.normal()*2),fl)
def pot(b,x,y,z,r=5,h=8,m='clay',fl=None,pr=6,ph=9,g='leaf',seed=1,spike=0):
    b.cyl(x,y,z,z+h,r,m,lambda X,Y,Z:(Z>=z+h-2)*1-(X>x+1)*1,lambda t:r*(.72+.28*t)+(t>.76)*1);b.cyl(x,y,z+h-1,z+h,r-1,'soil')
    if spike:
        R=np.random.default_rng(abs(int(seed+x)))
        for i in range(spike):
            a=(i+.5)/spike*np.pi+R.normal()*.15;L=pr+ph*.6*np.sin(a);
            for k in range(int(L*1.3)): t=k/(L*1.3);b.put(round(x+np.cos(a)*L*t),round(x+np.cos(a)*L*t)+2,y-2,y,round(z+h+np.sin(a)*L*1.2*t-5*t*t*abs(np.cos(a))),round(z+h+np.sin(a)*L*1.2*t-5*t*t*abs(np.cos(a)))+2,g,int(t*3)-1+(i%2))
    else: plant(b,x,y,z+h-1,pr,pr*.7,ph,fl,seed=seed,g=g)
def crate(b,x,y,z,w=18,d=12,h=11,m='pale',fruit=None,seed=1):
    b.put(x,x+w,y,y+d,z,z+h,m,lambda X,Y,Z:rt((Z-z)//4,X//w,seed)-((Z-z)%4==0)*2+(Z==z+h-1)*1);b.put(x,x+2,y-1,y+1,z,z+h,m,1);b.put(x+w-2,x+w,y-1,y+1,z,z+h,m,-1)
    if fruit:
        b.dig(x+2,x+w-2,y+2,y+d-2,z+h-3,z+h);R=np.random.default_rng(abs(int(seed)))
        for j in range(3):
            for i in range(int((w-3)/4)): b.ball(x+3+i*4+(j%2)*2,y+3+j*3,z+h+int(R.random()*2)+j//2,2,2,2,fruit,int(R.random()*3),None)
def basket(b,x,y,z,r=7,fruit='orange',seed=1,h=7):
    b.cyl(x,y,z,z+h,r,'rope',lambda X,Y,Z:np.where(((X+Z)//2)%2==0,-1,0)+(Z>=z+h-2)*2,lambda t:r*(.75+.25*t));R=np.random.default_rng(abs(int(seed)))
    for i in range(int(r*2.2)): a=R.random()*6.283;q=np.sqrt(R.random())*(r-2);b.ball(round(x+np.cos(a)*q),round(y+np.sin(a)*q),z+h+round((1-q/r)*3),2,2,2,fruit,int(R.random()*3))
def sack(b,x,y,z,m='sack',fill='white'): b.ball(x,y,z+6,6,5,7,m,0,lambda X,Y,Z:(X<x-2)*1-(X>x+3)*1-(h2(X//3,Z//3,3)<.2)*1);b.cyl(x,y,z+11,z+14,4,m,1);b.cyl(x,y,z+13,z+15,3,fill,1)
def barrel(b,x,y,z,r=6,h=16,m='wood',top=None): b.cyl(x,y,z,z+h,r,m,lambda X,Y,Z:rt(X//3,0,2)-(X>x+3)*1-(X%3==0)*1,lambda t:r-1+1.6*np.sin(t*np.pi));[b.cyl(x,y,z+q,z+q+2,r,'iron',1,lambda t:r+.6) for q in (3,h-5)];b.cyl(x,y,z+h-1,z+h,r-2,top or 'wood2',0)
def jar(b,x,y,z,r=7,h=15,m='clay',band=None): b.cyl(x,y,z,z+h,r,m,lambda X,Y,Z:(X<x-3)*1-(X>x+3)*1+(Z>=z+h-2)*1,lambda t:r*(.55+.62*np.sin(np.clip(t*1.15,0,1)*np.pi*.88))+(t>.88)*.8);b.cyl(x,y,z+h-1,z+h,r*.42,'dark',-1);band and b.cyl(x,y,z+int(h*.5),z+int(h*.5)+3,r,band,0,lambda t:r*1.17+.4)
def bananas(b,x,y,z,n=3):
    b.put(x,x+1,y,y+1,z-3,z+4,'leaf2')
    for r in range(n): [b.ball(x+i*2-(3 if r%2 else 4)+1,y-abs(i-2)*0-1,z-4-r*4-(abs(i-2)==2)*-1,1,1,2,'banana',1-(i%2)) for i in range(5)]
def ic(b,img,x,y,z):
    # the shop's own little sign picture
    a=np.asarray(img.convert('RGBA'));cs={}
    for j in range(a.shape[0]):
        for i in range(a.shape[1]):
            r,g,bb,al=a[j,i]
            if al<120: continue
            k=(r//20*20+8,g//20*20+8,bb//20*20+8)
            if k not in cs: cs[k]=mat('ic','%02x%02x%02x'%tuple(min(255,q) for q in k),d=.3,l=.2)
            b.put(x+i,x+i+1,y-1,y,z+a.shape[0]-1-j,z+a.shape[0]-j,cs[k],0)
def sign(b,img,x,y,z,pad=4,fr='wood2',bg='paper',hang=0,top='gold'):
    w,h=img.size;b.put(x-pad-3,x+w+pad+3,y,y+3,z-pad-3,z+h+pad+3,fr,lambda X,Y,Z:(Z>z+h+pad)*1-(Z<z-pad)*1-(X%11==0)*1);b.put(x-pad,x+w+pad,y-1,y,z-pad,z+h+pad,bg,1);ic(b,img,x,y-1,z)
    for q in (x-pad-3,x+w+pad): b.put(q,q+3,y-1,y,z+h+pad,z+h+pad+3,top,1);b.put(q,q+3,y-1,y,z-pad-3,z-pad,top)
    if hang: b.put(x+2,x+3,y+1,y+2,z+h+pad+3,z+h+pad+3+hang,'iron');b.put(x+w-3,x+w-2,y+1,y+2,z+h+pad+3,z+h+pad+3+hang,'iron')
def bench(b,x,y,z,w=30,m='wood'): b.put(x,x+w,y,y+8,z+8,z+10,m,lambda X,Y,Z:1-(Y%3==0)*2);[b.put(q,q+2,y,y+8,z,z+8,m,-1) for q in (x+2,x+w-4)];b.put(x,x+w,y+8,y+10,z+12,z+19,m,lambda X,Y,Z:((Z-z)%4==0)*-2);[b.put(q,q+2,y+8,y+10,z+8,z+20,m,-1) for q in (x+2,x+w-4)]
def cat(b,x,y,z,m='orange'): b.ball(x,y,z+3,6,3,3,m,0,lambda X,Y,Z:(X%4==0)*-2);b.ball(x-6,y-1,z+4,3,3,3,m,0);b.put(x-8,x-7,y-1,y+1,z+7,z+9,m,1);b.put(x-5,x-4,y-1,y+1,z+7,z+9,m);b.put(x+5,x+11,y-1,y+1,z+1,z+3,m,-1)
# ---- picture
def shoot(b,name,out,foot=240,H=280):
    m=b.m;occ=m>0;nx=NX;D=np.full((nx,H),-1);Zz=np.zeros((nx,H),int);S=foot-np.arange(H)
    todo=np.ones((nx,H),bool)
    for y in range(NY):
        z=np.floor(S-K*(y-MY)).astype(int);ok=(z>=0)&(z<NZ);hit=np.zeros((nx,H),bool);hit[:,ok]=occ[:,y,z[ok]];hit&=todo;D[hit]=y;Zz[hit]=np.broadcast_to(z,(nx,H))[hit];todo&=~hit
    hitm=D>=0;xi,sy=np.nonzero(hitm);yi=D[hitm];zi=Zz[hitm]
    f=gaussian_filter(occ.astype('float32'),1.7);g=lambda ax:[np.clip(v+o,0,n-1) for v,o,n in zip((xi,yi,zi),ax,(NX,NY,NZ))]
    G=lambda d:f[tuple(g(d))]-f[tuple(g(tuple(-q for q in d)))]
    n=-np.stack([G((1,0,0)),G((0,1,0)),G((0,0,1))],-1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-6  # x right, y away, z up
    P=np.stack([xi,yi,zi],-1)+n*1.6+.5
    def see(d,st):
        v=np.ones(len(P),bool)
        for t in st:
            q=np.floor(P+np.array(d)*t).astype(int);ok=(q[:,0]>=0)&(q[:,0]<NX)&(q[:,1]>=0)&(q[:,1]<NY)&(q[:,2]>=0)&(q[:,2]<NZ);w=np.zeros(len(P),bool);w[ok]=occ[q[ok,0],q[ok,1],q[ok,2]];v&=~w
        return v
    R=np.random.default_rng(1);ao=np.zeros(len(P));tot=0
    for i in range(30):
        a=i*2.39996;c=(i+.5)/30;up=.12+.88*c;r=np.sqrt(1-up*up);d=np.array([np.cos(a)*r,np.sin(a)*r-.25,up]);d/=np.linalg.norm(d);w=1.;tot+=w;ao+=w*see(d,(1,2.2,4,6.5,10,15,22,31))
    ao/=tot;sd=np.array([-.62,-.50,.60]);sd/=np.linalg.norm(sd);sun=see(sd,np.arange(1,74,1.25))
    t=b.t[xi,yi,zi].astype(float);mm=m[xi,yi,zi];glow=np.array(GLOW)[mm]
    L=np.clip((ao-.52)*4.0,-2.1,1.1)-.05+(n[:,2]*.30-n[:,1]*.18-n[:,0]*.35);L=np.where(glow>0,np.maximum(L,-.3),L);idx=np.clip(np.round(2.75+t*.86+L),0,6).astype(int);col=np.array(RAMP)[mm,idx];day=np.where((mm==M['lit'])[:,None],np.array(RAMP)[M['glass'],np.clip(idx+1,0,6)],col)
    # ink where one thing stands in front of another
    dd=np.where(hitm,D,999);zz=np.where(hitm,Zz,-99);e=np.zeros((nx,H));
    for ax,o in ((0,1),(0,-1),(1,1),(1,-1)):
        nb=np.roll(dd,o,ax);far=(nb-dd)>5;e=np.maximum(e,np.where(far&hitm,.42,0));e=np.maximum(e,np.where((nb>=900)&hitm,.80,0))
    ed=e[hitm][:,None]*np.where(glow>0,.0,1.)[:,None];col=col*(1-ed)+np.array([50,20,40])*ed;day=day*(1-ed)+np.array([50,20,40])*ed
    ns,nu,nxr=-n[:,1],n[:,2],n[:,0];nz=np.clip(ns/.72,.05,2);qy=(nu-.45*nz)/1.1;qx=nxr/1.3;l=np.sqrt(nz*nz+qy*qy+qx*qx)+1e-6
    A=np.zeros((H,nx,4),'uint8');N=np.zeros((H,nx,4),'uint8');A[sy,xi,:3]=day;A[sy,xi,3]=255;N[sy,xi,0]=np.clip(qx/l*127.5+127.5,0,255);N[sy,xi,1]=np.clip(qy/l*127.5+127.5,0,255)
    N[sy,xi,2]=np.where(glow>0,128+np.clip(glow*.7+t*.05,0,1)*127,np.where(sun,0,110));N[sy,xi,3]=255
    from PIL import Image;import json
    Image.fromarray(A).save(out+name+'.png');Image.fromarray(N).save(out+name+'_n.png');json.dump({'lights':[[float(x+MX),float(foot-z-K*y),float(foot-K*y),r] for x,y,z,r in b.lights],'smoke':[[x+MX,foot-z-K*y] for x,y,z in b.smoke],'foot':foot,'mx':MX},open(out+name+'.json','w'))
    # how it looks with a plain evening sun, to judge the drawing alone
    lit=np.clip(n@np.array([-.55,-.42,.62]),0,1)*sun;c2=col*(np.array([.50,.50,.66])+lit[:,None]*np.array([.86,.66,.42]));pv=np.zeros((H,nx,3))+np.array([74,100,58]);pv[sy,xi]=np.where(glow[:,None]>0,col*.95,c2);Image.fromarray(np.clip(pv,0,255).astype('uint8')).save(out+name+'_pv.png')
