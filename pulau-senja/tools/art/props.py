# Every object of the village, built from the same little blocks as the shops, with outlines in a darker shade of its own colour
import sys,inspect,re;import vx;from vx import *
src=inspect.getsource(vx.shoot)
src=src.replace("np.array([50,20,40])*ed;day=day*(1-ed)+np.array([50,20,40])*ed","ink*ed;day=day*(1-ed)+ink*ed").replace("    dd=np.where(hitm,D,999)","    base=np.array(RAMP)[mm,3];ink=base*.40+np.array([64,20,50])*.26\n    dd=np.where(hitm,D,999)")
ns=dict(vx.__dict__);exec(src,ns);shoot=ns['shoot']
for n,h,k in [('water','46b4e8',{}),('amber','ffb02c',dict(glow=.9)),('drift','c89868',{}),('drift2','a87448',{}),('melon','5cb83c',{}),('blush','f88ca0',{}),('naga','22a8a4',{}),('naga2','a8e4b8',{}),('ink','3a2440',{}),('eye','ffd84a',dict(glow=1.45)),('bulb','ffd468',dict(glow=1.4,d=.35,l=.8)),('cream','fff0c8',{}),('rock','b4aeb8',{}),('rock2','9c96a8',{}),('moss','5cac2c',{}),('coco','8a5a34',{}),('dragon','e8488c',{}),('papaya','f0a030',{}),('tyre','4c4858',{}),('seat','ec5c94',{}),('rattan','e8b84c',{})]: M[n]=mat(n,h,**k)
def tube(b,p,q,r,m,t=0,st=.6):
    p=np.array(p,float);q=np.array(q,float);n=max(1,int(np.linalg.norm(q-p)/st))
    for i in range(n+1): a=p+(q-p)*i/n;b.ball(a[0],a[1],a[2],r,r,r,m,t if not callable(t) else None,t if callable(t) else None)
def curve(P,n=14):
    P=[np.array(p,float) for p in P];P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(P)-2):
        for k in range(n): t=k/n;a,c,d,e=P[i-1:i+3];o.append(.5*((2*c)+(d-a)*t+(2*a-5*c+4*d-e)*t*t+(3*c-a-3*d+e)*t**3))
    return o+[P[-2]]
def round_(m,x,z,r):   # light from the upper left, in steps
    return lambda X,Y,Z:(((X-x)*.7-(Z-z)*.8)<-r*.55)*1-(((X-x)*.7-(Z-z)*.8)>r*.62)*1
def fruit(b,x,y,z,r,m,t=0):
    b.ball(x,y,z,r,r,r,m,0,lambda X,Y,Z:t+(((X-x)*.7-(Z-z)*.8)<-r*.5)*1-(((X-x)*.7-(Z-z)*.8)>r*.6)*1+((X==round(x-r*.4))&(Z==round(z+r*.5)))*3-(((X-x)**2+(Z-z)**2>(r-.5)**2)&((X-x)-(Z-z)>0))*2)
def wheel(b,x,y,z,r,m='wood2',hub='gold',sp=8,th=3,wd=3.2,sm=None):
    D=lambda X,Z:np.sqrt((X-x)**2+(Z-z)**2)
    b.put(x-r-1,x+r+2,y+1,y+th-1,z-r-1,z+r+2,sm or m,0,lambda X,Y,Z:(D(X,Z)<r-1)&(np.abs(np.sin((np.arctan2(Z-z,X-x)+.2)*sp/2))*D(X,Z)<sp*.42))
    b.put(x-r-1,x+r+2,y,y+th,z-r-1,z+r+2,m,lambda X,Y,Z:(((X-x)*.7-(Z-z)*.8)<-r*.35)*1-(((X-x)*.7-(Z-z)*.8)>r*.5)*1+(D(X,Z)<r-wd+1.2)*-1,lambda X,Y,Z:(D(X,Z)<=r+.3)&(D(X,Z)>r-wd))
    b.ball(x,y,z,2.6,2,2.6,hub,1)
def ring(b,x,y,z0,z1,r0,r1,m='stone2',h=8,w=11,sd=0,mo='mortar'):
    def q(X,Y,Z): a=np.arctan2(Y-y+.5,X-x+.5);r=np.floor((Z-z0)/h);u=a*r1+(r%2)*w/2+400;c=np.floor(u/w);return u-c*w,Z-z0-r*h,c,r
    inr=lambda X,Y,Z:((X-x+.5)**2+(Y-y+.5)**2<=r1*r1)&((X-x+.5)**2+(Y-y+.5)**2>r0*r0)
    b.put(x-r1-1,x+r1+1,y-r1-1,y+r1+1,z0,z1,lambda X,Y,Z:(lambda u,v,c,r:np.where((u<1.1)|(v<1),M[mo],M[m]))(*q(X,Y,Z)),lambda X,Y,Z:(lambda u,v,c,r:np.where((u<1.1)|(v<1),0,rt(c,r,sd,.3,.7)+(v>=h-2)*1))(*q(X,Y,Z)),inr)
def cap(b,x,y,z,r0,r1,m='stone2',w=12,h=3):
    inr=lambda X,Y,Z:((X-x+.5)**2+(Y-y+.5)**2<=r1*r1)&((X-x+.5)**2+(Y-y+.5)**2>r0*r0)
    b.put(x-r1-1,x+r1+1,y-r1-1,y+r1+1,z,z+h,m,lambda X,Y,Z:(lambda u:rt(u//w,3,2,.3,.7)+1-(u%w<1.2)*3-(Z==z)*1)(np.arctan2(Y-y+.5,X-x+.5)*r1+400),inr)
def pool(b,x,y,z,r):
    b.put(x-r,x+r+1,y-r,y+r+1,z-2,z,'water',lambda X,Y,Z:(vn((X+200)/9.,(Y+200)/4.,3)>.62)*1+(vn((X+200)/7.,(Y+200)/2.6,9)>.76)*2-(Y>y+r*.45)*1-(vn((X+200)/11.,(Y+200)/5.,5)<.25)*1,lambda X,Y,Z:(X-x+.5)**2+(Y-y+.5)**2<=r*r)
def rock(b,x,y,rx,ry,rz,sd=0,m='rock',moss=.0):
    R=np.random.default_rng(sd+11);N=[]
    for i in range(16): v=R.normal(size=3);v[2]=abs(v[2])*.9+.05;v/=np.linalg.norm(v);N.append((v,.80+R.random()*.18))
    def w(X,Y,Z):
        q=np.zeros(np.broadcast(X,Y,Z).shape)-9
        for v,o in N: q=np.maximum(q,((X-x)/rx*v[0]+(Y-y)/ry*v[1]+Z/rz*v[2])-o)
        return q<=0
    def t(X,Y,Z): return ((lambda q:(q<-.36)*2+(q<-.70)*1-(q>-.05)*1-(q>.24)*1-(q>.5)*1)((X-x)/rx*.62-Z/rz*.7))-(h2(X//2,Z//2+Y//4,sd)<.08)*1
    b.put(x-rx-2,x+rx+3,y-ry-2,y+ry+3,0,rz+2,(lambda X,Y,Z:np.where((Z>rz*(.86-.5*moss)+(vn((X+90)/3.,(Y+90)/3.,sd)-.5)*5),M['moss'],M[m])) if moss else m,t,w)
def shroom(b,x,y,z,h=5,r=3,m='red'):
    b.put(x,x+2,y,y+2,z,z+h,'cream',0);b.put(x-r-1,x+r+3,y-r,y+r+2,z+h,z+h+r+1,m,lambda X,Y,Z:(X<x)*1-(X>x+2)*1,lambda X,Y,Z:((X-x-.5)/(r+.6))**2+((Y-y-.5)/(r+.3))**2+((Z-z-h)/(r+.2))**2<=1)
    b.put(x-1,x,y-r-1,y,z+h+1,z+h+2,'white',2);b.put(x+2,x+3,y-r,y,z+h+2,z+h+3,'white',1)
def awn(b,x0,x1,y0,y1,z0,z1,a,c,w=13):   # striped cloth roof with a proper hump, a ridge and a scalloped skirt
    def fn(X,Y):
        t=(Y-y0)/(y1-y0);k=((X-x0)//w)%2;s=np.abs(((X-x0)%w)-w/2+.5)/(w/2);return z0+(z1-z0)*np.clip(t*1.25,0,1)**.72+(1-s*s)*1.6,np.where(k,M[a],M[c]),(t>.80)*-1+(t<.16)*1-(s>.86)*1+((s<.34)&(t<.7)&(t>.16))*1,True
    b.hf(x0,x1,y0,y1,fn,4)
    for i in range(9): b.put(x0,x1,y0-1,y0+1,z0-i,z0+1-i,lambda X,Y,Z:np.where(((X-x0)//w)%2,M[a],M[c]),-1-(i>5)*1+(i<1)*1,lambda X,Y,Z,i=i:np.abs((X-x0)%w-w/2+.5)<=w/2-[0,0,0,0,.6,1.2,2,3,4.4][i])
    b.put(x0-1,x1+1,y1-2,y1+1,z1,z1+3,'wood',lambda X,Y,Z:(Z==z1+2)*1-(X%13==0)*1)
def fruits(b,kind,x0,x1,y0,z,sd):   # a slanted tray of one kind of fruit
    R=np.random.default_rng(sd);w=x1-x0
    b.hf(x0,x1,y0,y0+20,lambda X,Y:(z+(Y-y0)*.62,M['wood2'],-1,True),6)
    for x in (x0,x1-1): b.hf(x,x+1,y0-1,y0+21,lambda X,Y:(z+(Y-y0)*.62+4,M['pale'],0,True),9)
    b.put(x0,x1,y0-2,y0,z-3,z+4,'pale',lambda X,Y,Z:(Z==z+3)*1-(Z==z-3)*1)
    if kind=='pine':
        for i,x in enumerate((x0+5,x0+13)):
            for y in (12,3): zz=z+3+y*.62;b.ball(x,y0+y,zz+5,4,4,6,'papaya',0,lambda X,Y,Z:np.where((X+Z)%3==0,-1,np.where((X-Z)%3==0,-1,1)));[b.put(x+q,x+q+1,y0+y-1,y0+y+1,zz+11,zz+11+h_,'leaf',1-abs(q)//2) for q,h_ in ((-3,3),(-2,6),(-1,4),(0,8),(1,5),(2,7),(3,3))]
        return
    if kind=='banana':
        for y,xs in ((13,(5,15)),(3,(6,16))):
            for x in xs:
                zz=z+1+y*.62
                for q in (-2,2,-1,1,0): tube(b,(x0+x+q*.8,y0+y,zz+10),(x0+x+q*2.3,y0+y-2-(2-abs(q)),zz+3+abs(q)*.8),1.5,'banana',[2,0,1][abs(q)] if q<=0 else -1);b.put(round(x0+x+q*2.3),round(x0+x+q*2.3)+1,y0+y-5,y0+y-3,zz+1+abs(q)*.8,zz+2+abs(q)*.8,'coco',-1)
                b.ball(x0+x,y0+y,zz+11,1.4,1.4,1.6,'melon',-1)
        return
    r,st={'melon':(8,21),'coco':(5,10)}.get(kind,(4,8.5))
    for y in ((12,) if r==8 else (14,7,0) if r==4 else (13,4)):
        for i in range(int((w-3)//st+1)):
            x=round(x0+(w-(int((w-2*r-1)//st))*st)/2+i*st)
            if x+r>x1: continue
            zz=z+1+y*.62+r*.6;fruit(b,x,y0+y,zz,r,kind,int(R.random()*2)*-1*(R.random()<.4))
            if kind=='melon': b.ball(x,y0+y,zz,r,r,r,'melon',0,lambda X,Y,Z:np.where(np.abs(X-x-np.sign(X-x)*3)<1.1,-2,1-(X>x+3)*1)-(X==x)*2)
            elif kind=='dragon': [b.put(x+q,x+q+1,y0+y-r-1,y0+y-r+1,zz+s,zz+s+2,'melon',1) for q,s in ((-2,0),(1,2),(0,-2))]
            elif kind in('red','purple'): b.put(x,x+2,y0+y-2,y0+y-1,zz+r-1,zz+r+1,'leaf',1)
def tag(b,x,y,z): b.put(x,x+7,y-1,y,z,z+6,'cream',lambda X,Y,Z:np.where((Z-z==2)&(X>x)&(X<x+5)|(Z-z==4)&(X>x)&(X<x+6),-4,1));b.put(x+3,x+4,y,y+1,z-3,z,'wood2')
def stall(b,a='red',c='cloth',goods=('red','banana','melon','orange','purple'),k=0):
    x0,x1=46,154
    b.wall(x0,x1,-6,0,28,boards('wood',8,sd=3+k),4);b.put(x0,x1,-6,20,0,28,'dark');b.put(x0,x1,-10,-6,0,4,'wood2',lambda X,Y,Z:(Z==3)*1);b.put(x0-3,x1+3,-11,-6,25,29,'pale',lambda X,Y,Z:(Z==28)*1-(X%27==0)*2)
    # a painted band of cloth over the front
    b.put(x0+3,x1-3,-11,-10,14,25,lambda X,Y,Z:np.where(((X-x0)//17)%2==0,M[a],M[c]),lambda X,Y,Z:((X-x0)%17==0)*-1+(Z>23)*1,lambda X,Y,Z:(Z-14)>=np.abs((X-x0-3)%17-8)*.9)
    w=(x1-x0)/len(goods)
    for i,g in enumerate(goods): fruits(b,g,int(x0+i*w)+1,int(x0+i*w+w)-0,-6,30,i+k*7)
    for x in (x0-2,x1-3): b.put(x,x+5,18,22,0,86,'wood2',lambda X,Y,Z:(X==x)*1-(X==x+4)*1);b.put(x,x+5,-12,-8,28,76,'wood',lambda X,Y,Z:(X==x)*2-(X==x+4)*1-(Z%19==0)*1)
    awn(b,x0-10,x1+10+(4-(x1-x0+20)%13)%13*0,-24,22,76,94,a,c,13)
    for i in (1,3): tag(b,int(x0+i*w)+4,-12,30)
    if k==0: bananas(b,x0+26,-14,72,3);bananas(b,x1-24,-14,72,3);basket(b,x0-10,-14,0,8,'red',3,9);crate(b,x1-8,-26,0,20,13,11,'pale','melon',4)
    else:
        for i,m in enumerate(('leaf','leaf2')): b.put(x0+24+i*52,x0+25+i*52,-14,-13,62,72,'dark');b.ball(x0+24+i*52,-14,58,4,4,5,'coco',0,round_('coco',x0+24+i*52,58,5));[b.ball(x0+24+i*52+q,-15,64-abs(q),1,1,2,m,1) for q in(-4,-2,0,2,4)]
        jar(b,x0-10,-14,0,8,17,'clay','teal');crate(b,x1-8,-26,0,20,13,11,'wood','coco',4)
    lantern(b,100,-20,72,3,r=70)
def statue(b):
    x,y=100,24
    ring(b,x,y,0,13,44,52,'stone2',7,13,2);b.cyl(x,y,0,8,46,'stone',-2);pool(b,x,y,11,45);cap(b,x,y,12,43,53,'stone2',15,3)
    for i in range(8): a=i/8*6.283+.39;X,Y=x+np.cos(a)*49,y+np.sin(a)*49;Y<y+30 and b.ball(round(X),round(Y),16,3,3,2,'gold',1)
    b.put(x-20,x+20,y-14,y+14,6,42,'stone2',lambda X,Y,Z:(X<x-17)*1-(X>x+15)*1-(Z>37)*1);b.put(x-23,x+23,y-17,y+16,40,46,'stone2',lambda X,Y,Z:(Z==45)*1-(X%15==0)*2-(Z==40)*1);b.put(x-24,x+24,y-18,y+14,6,12,'stone2',lambda X,Y,Z:(Z==11)*1-(X%13==0)*2)
    b.put(x-12,x+12,y-18,y-14,19,34,'gold',lambda X,Y,Z:np.where((np.abs(X-x+.5)>10)|(Z<21)|(Z>31),1,np.where((Z%4==1)&((X+Z)%5!=0),-3,0)))
    P=curve([(x+18,y+8,48),(x+2,y-6,49),(x-17,y-2,50),(x-17,y+4,59),(x+4,y+1,65),(x+20,y,72),(x+18,y,83),(x-1,y,88),(x-17,y,95),(x-18,y-1,107),(x-6,y-3,117)],16)
    n=len(P)
    for i,p in enumerate(P):
        r=4+4.6*min(1,i/(n*.45));d=P[min(i+1,n-1)]-P[max(i-1,0)];d/=np.linalg.norm(d)+1e-6
        b.ball(p[0],p[1],p[2],r,r,r,'naga',0,lambda X,Y,Z,p=p,r=r,i=i:(((X-p[0])*.6-(Z-p[2])*.8)<-r*.45)*1-(((X-p[0])*.6-(Z-p[2])*.8)>r*.55)*1-(i%6==0)*((np.abs(X-p[0])+np.abs(Z-p[2]))%5<2)*1)
        u=np.array([-d[2],0,d[0]]);q=p+u*r*.5*(-1 if u[2]>0 else 1)
        b.ball(q[0],q[1]-r*.55,q[2],r*.62,r*.62,r*.62,'naga2',(i%5<2)*-1+1)
    for i in range(int(n*.12),n-8,15):   # golden fins along the back
        p=P[i];d=P[i+1]-P[i-1];d/=np.linalg.norm(d);u=np.array([-d[2],0,d[0]]);u=u if u[2]>0 or abs(u[2])<.2 and u[0]>0 else -u;r=4+4.6*min(1,i/(n*.45))
        for k in range(7): q=p+u*(r+k);b.ball(q[0],q[1],q[2],max(.4,3.2-k*.45),1,max(.4,3.2-k*.45),'gold',1-(k<2)*1)
    hx,hy,hz=x-1,y-6,122
    b.ball(hx,hy,hz,14,12,11,'naga',0,round_('naga',hx,hz,12));b.ball(hx+13,hy-3,hz-4,9,9,7,'naga',0,round_('naga',hx+13,hz-3,9));b.ball(hx+12,hy-5,hz-8,8,8,4,'naga2',0);b.put(hx+8,hx+21,hy-13,hy-8,hz-7,hz-6,'ink',-1)
    for ex in (hx-3,hx+9): b.ball(ex,hy-10,hz+3,4,3,5,'white',1);b.ball(ex+1,hy-12,hz+2,2,2,3,'ink',-1);b.put(ex,ex+1,hy-15,hy-14,hz+4,hz+6,'white',3)
    b.ball(hx-8,hy-9,hz-4,3,2,2,'blush',1);b.put(hx+17,hx+18,hy-12,hy-9,hz-1,hz+1,'ink',0)
    b.put(hx-9,hx+8,hy-6,hy+8,hz+10,hz+15,'gold',lambda X,Y,Z:(Z==hz+14)*1-(Z==hz+10)*1)
    for q in (-8,-1,6): 
        for k in range(6): b.put(hx+q-1+k//3,hx+q+3-k//3,hy-6,hy-3,hz+15+k,hz+16+k,'gold',1)
        b.ball(hx+q+.5,hy-5,hz+21,1,1,1,'red',1)
    for s in (-1,1): tube(b,(hx-11 if s<0 else hx+13,hy,hz+4),(hx-20 if s<0 else hx+20,hy+2,hz+13),1.6,'gold',1)
    for z in range(11,46): b.put(x+31,x+33,y-20,y-18,z,z+1,'water',1+(z%5==0)*1) if 0 else None
    for q,r_ in ((-33,5),(34,4)): b.ball(x+q,y-22,11,r_,r_*1.2,1,'leaf',lambda X,Y,Z:0) if 0 else b.cyl(x+q,y-20,11,12,r_,'leaf',1)
    flower(b,x-33,y-21,15,'pink')
def trishaw(b):
    # a pedal cab seen from the side
    for y in (-4,26): wheel(b,140,y,20,19,'tyre','gold',10,3,3.4,'zinc')
    wheel(b,62,6,23,22,'tyre','gold',10,3,3.4,'zinc')
    for x,y,z,r in ((62,3,23,23),(140,-7,20,20)): b.put(x-r-3,x+r+4,y,y+6,z,z+r+5,'red',lambda X,Y,Z:(X<x)*1-(X>x+9)*1,lambda X,Y,Z:(((X-x)**2+(Z-z)**2)<=(r+3)**2)&(((X-x)**2+(Z-z)**2)>(r+.6)**2)&(Z>z+r*.35))
    tube(b,(62,8,23),(76,8,60),1.6,'red',1);tube(b,(62,8,23),(94,8,28),1.6,'red');tube(b,(74,8,53),(98,8,47),1.8,'red',1);tube(b,(94,8,28),(98,8,48),1.6,'red')
    tube(b,(76,8,58),(75,8,68),1.3,'zinc',1);tube(b,(75,8,68),(63,8,70),1.3,'zinc',1);b.ball(62,8,70,2.4,2,2,'ink',0);b.ball(78,5,66,3,2,3,'gold',2)
    b.ball(94,8,57,8,5,3,'wood2',1);b.put(93,96,7,10,46,56,'zinc',0);b.ball(94,6,28,4,2,4,'gold',0);b.put(86,96,3,5,24,25,'ink')
    # the cab
    b.put(104,172,-2,28,22,50,'red',lambda X,Y,Z:(X<106)*1-(X>168)*1+(Z>47)*1-(Z<25)*1);b.put(102,174,-4,30,48,52,'gold',lambda X,Y,Z:(Z==51)*1-(X%8==0)*1);b.put(104,172,-4,-2,24,27,'gold',lambda X,Y,Z:(X%6<3)*1)
    for x in (120,138,156): b.put(x-8,x+9,-4,-2,29,46,lambda X,Y,Z:np.where(np.abs(X-x)+np.abs(Z-37)<4,M['teal'],M['banana']),lambda X,Y,Z:1-(X>x)*1,lambda X,Y,Z:np.abs(X-x)+np.abs(Z-37)<8)
    b.put(108,168,0,26,52,60,'seat',lambda X,Y,Z:(Z>57)*1-(X%12==0)*1);b.put(108,168,20,28,58,80,'seat',lambda X,Y,Z:(X%12==0)*-2+((X%12==6)&(Z%8==4))*2)
    for x in (105,168): b.put(x,x+3,-2,1,52,92,'gold',lambda X,Y,Z:(X==x)*1-(Z%9==0)*1);b.put(x,x+3,26,29,52,96,'gold',-1)
    def cn(X,Y): t=np.abs(X-138)/40.;return 91+15*np.sqrt(np.clip(1-t*t,0,1)),np.where(((X-98)//10)%2,M['teal'],M['cream']),((X-98)%10==0)*-1+(X<128)*1-(X>158)*1,True
    b.hf(98,179,-9,32,cn,4);b.put(98,179,-10,-8,86,93,'gold',lambda X,Y,Z:(Z==92)*1-(Z<88)*1,lambda X,Y,Z:(Z-86)>=np.abs((X-98)%9-4)*1.0)
    for x,m in ((100,'pink'),(113,'orange'),(126,'pink'),(139,'banana'),(152,'pink'),(165,'orange'),(176,'pink')): flower(b,x,-11,int(94+13*np.sqrt(max(0,1-((x-138)/40.)**2)*.6)*.6),m)
    b.ball(138,2,108,4,4,3,'gold',1);b.ball(138,2,112,2,2,2,'gold',2)
    plant(b,170,-6,52,5,3,7,'pink',seed=4)
def board(b):
    for x in (68,126): b.put(x,x+6,0,6,0,92,'wood2',lambda X,Y,Z:(X==x)*1-(X==x+5)*1-(h2(X,Z//9,2)<.1)*1);b.put(x-1,x+7,-1,7,0,5,'stone2',lambda X,Y,Z:(Z==4)*1)
    b.put(64,136,-3,3,30,92,'wood',lambda X,Y,Z:(Z>89)*1-(Z<32)*1+(X<66)*1-(X>133)*1);b.put(68,132,-4,-2,33,88,'pale',lambda X,Y,Z:(h2(X//2,Z//2,4)<.16)*-1+(h2(X//2,Z//2,9)>.88)*1)
    pins=[(71,58,17,18,'white','red',1),(91,57,16,19,'cream','blue',0),(110,58,19,19,'white','gold',2),(72,36,21,18,'blue','red',3),(96,37,14,17,'pink','gold',4),(113,36,17,18,'cream','red',5)]
    for x,z,w,h,m,p,k in pins:
        pal='sky%d'%k;M[pal]=mat(pal,{'blue':'b8e4f0','pink':'ffc0d0','white':'fffaea','cream':'ffeebc'}[m],d=.34,l=.3)
        def t(X,Y,Z,x=x,z=z,w=w,h=h,k=k):
            u,v=X-x,Z-z;base=(v==0)*-1+(u==0)*1;ln=(v%4==2)&(v<h-5)&(u>1)&(u<w-2-(v%8==2)*3);return np.where(ln,-3,base)
        b.put(x,x+w,-6,-4,z,z+h,pal,t,lambda X,Y,Z,x=x,z=z,w=w,h=h:~((X>=x+w-3)&(Z<z+3)&((X-(x+w-3))+(z+2-Z)>=2)));b.ball(x+w//2,-7,z+h-2,1,1,1,p,2)
        if k==2: b.put(x+5,x+14,-7,-6,z+3,z+11,'leaf',lambda X,Y,Z:(X<x+9)*1,lambda X,Y,Z:np.abs(X-x-9)+np.abs(Z-z-7)<5)
        if k==4: b.put(x+3,x+11,-7,-6,z+3,z+11,'red',1,lambda X,Y,Z:heart(X-x-6.5,Z-z-7,3.6))
    roof(b,56,144,-14,22,97,20,tile_barrel('terra','brick',7,8),ry=6,p=.95,trim='white',cap='red2',flare=2)
    plant(b,66,-4,0,8,4,7,'pink',seed=2);plant(b,133,-4,0,9,4,8,'banana',seed=5);lantern(b,60,-8,92,5,r=58)
def well(b):
    x,y=100,30
    ring(b,x,y,0,20,24,33,'stone2',7,13,4);b.cyl(x,y,0,10,25,'stone',-2);pool(b,x,y,13,25);cap(b,x,y,19,23,35,'stone2',13,4)
    for px in (x-32,x+27): b.put(px,px+5,y-3,y+3,20,76,'wood',lambda X,Y,Z:(X==px)*1-(X==px+4)*1-(Z%17==0)*1);b.put(px-1,px+6,y-4,y+4,22,27,'wood2',1)
    b.put(x-32,x+32,y-2,y+2,62,66,'wood2',lambda X,Y,Z:(Z==65)*1);b.put(x-12,x+10,y-4,y+4,60,68,'rope',lambda X,Y,Z:(X%3==0)*-2+1);b.put(x+32,x+38,y-1,y+1,63,65,'iron',1);b.put(x+36,x+38,y-1,y+1,54,65,'iron');b.put(x+34,x+40,y-2,y+2,51,54,'red',1)
    b.put(x-1,x+1,y-5,y-4,40,62,'rope',lambda X,Y,Z:(Z%3==0)*-1+1);b.cyl(x,y-4,29,42,7,'wood',lambda X,Y,Z:(X<x-3)*1-(X>x+3)*1-(X%4==0)*1,lambda t:5.6+t*1.6);[b.cyl(x,y-4,q,q+2,7,'iron',1,lambda t:7.0) for q in (31,38)];b.cyl(x,y-4,41,42,5,'water',1)
    roof(b,x-42,x+42,y-20,y+22,75,24,tile_barrel('terra','brick',7,9),ry=y+2,p=.92,trim='white',cap='red2',flare=3)
    vine(b,[(x-31,y-8,24),(x-33,y-6,46),(x-31,y-6,68)],'pink',4,6,dens=.7);pot(b,x+38,y-30,0,6,10,'teal2','orange',7,9,seed=3);plant(b,x-34,y-24,0,7,4,6,'pink',seed=9)
def stump(b):
    x,y=100,10;R=np.random.default_rng(4)
    for a,L,h in ((-2.9,44,7),(-.25,44,7),(-2.2,34,5),(-1.0,34,5),(2.6,34,6),(.5,36,6)):
        for i in range(30): t=i/29;b.ball(x+np.cos(a)*(12+L*t*.8),y+np.sin(a)*(10+L*t*.6),h*(1-t)**1.5+1,max(1.2,6.5*(1-t)),max(1.2,5*(1-t)),max(1,6*(1-t)+1),'log',(i%5==0)*-1+(t<.5)*1-(a>-1.4)*1)
    b.cyl(x,y,0,50,22,'log',lambda X,Y,Z:((X+(vn(X/5.,Z/13.,3)*4).astype(int))%6==0)*-2+(X<x-9)*1-(X>x+11)*1+(vn(X/4.,Z/9.,6)>.8)*1,lambda t:22-5.5*np.sqrt(t)+7*(1-t)**5)
    for i in range(12): a=i/12*6.283;H=int(4+h2(i,3)*8);b.ball(x+np.cos(a)*15,y+np.sin(a)*15,50,4,4,H*.6,'log',1-(i%3==0)*2)
    b.cyl(x,y,50,52,14,'logend',lambda X,Y,Z:(np.sqrt((X-x)**2+(Y-y)**2).astype(int)%4==0)*-2+1)
    # a sleepy hollow that hums at night
    mo=lambda X,Z,k=0:((X-x+.5)/(12.5+k))**2+((Z-20)/(8.5+k))**2<=1
    b.put(x-16,x+16,y-26,y-8,9,32,'log',2,lambda X,Y,Z:mo(X,Z,2.4)&~mo(X,Z)&(Y<y-13)&(Y>y-22));b.put(x-14,x+14,y-23,y-14,10,31,'ink',lambda X,Y,Z:-2+(Z<15)*1,lambda X,Y,Z:mo(X,Z))
    for q in range(-9,10,6): b.put(x+q-1,x+q+3,y-24,y-22,23,28,'cream',1,lambda X,Y,Z,q=q:mo(X,Z,0)&(Z>25+abs(X-x-q-.5)*.8-1));b.put(x+q+2,x+q+5,y-24,y-22,11,16,'cream',0,lambda X,Y,Z,q=q:mo(X,Z,0)&(Z<14.5))
    b.ball(x,y-22,14,5,1,2,'blush',1)
    for s in (-9,8):
        b.ball(x+s,y-19,39,4,2,4,'log',-3);b.ball(x+s,y-20,38.6,3,2,3,'eye',0,lambda X,Y,Z:np.where(np.abs(X-x-s)<1,-4,1));b.put(x+s-5,x+s+6,y-23,y-18,42,44,'log',2)
    b.lights.append((x,y-20,38,44))
    for k in range(13): b.put(x+k//5,x+2+k//5,y,y+2,51+k,52+k,'leaf2',0)
    for dx,dz,s in ((-7,66,1),(9,68,-1),(1,73,1)): b.ball(x+dx,y-1,dz,7,3,4,'leaf',0,lambda X,Y,Z,dx=dx,dz=dz:(Z>dz)*1+(Z==dz)*-2+1)
    for X_,Y_,Z_ in ((x-15,y-4,46),(x+14,y-6,44),(x+17,y-12,8)): b.ball(X_,Y_,Z_,6,4,3,'moss',1)
    shroom(b,x-27,y-18,0,6,4);shroom(b,x-21,y-22,0,4,3);shroom(b,x+27,y-16,0,5,4,'orange')
def gate(b):
    dr=lambda X,Y,Z:((X+(Z//7))%5==0)*-1+(h2(X//2,Z//6,3)>.84)*1
    for x,l in ((64,-1),(128,1)):
        for i,p in enumerate(curve([(x+l*5,4,0),(x,4,18),(x+l*2,4,40),(x-l*1,4,62),(x+l*4,4,78),(x+l*11,4,90)],14)): r=7.4-3.2*i/70;b.ball(p[0],p[1],p[2],r,r*.9,r,'drift',None,lambda X,Y,Z,p=p,r=r:dr(X,Y,Z)+(X<p[0]-r*.4)*1-(X>p[0]+r*.45)*1)
    for i,p in enumerate(curve([(48,3,70),(72,3,74),(96,3,68),(120,3,74),(146,3,69)],16)): b.ball(p[0],p[1],p[2],5.4,5,5,'drift',None,lambda X,Y,Z,p=p:((Z+X//9)%4==0)*-1+(Z>p[2]+2)*1-(Z<p[2]-2)*1)
    for i,p in enumerate(curve([(50,-4,4),(80,-6,3),(112,-6,4),(142,-4,3)],16)): b.ball(p[0],p[1],p[2],5,6,4,'drift2',None,lambda X,Y,Z,p=p:((Z+X//11)%4==0)*-1+(Z>p[2]+1)*1)
    for x in (66,127): b.put(x-6,x+7,-5,12,68,77,'rope',lambda X,Y,Z:((X+Z)%4==0)*-2+1)
    b.ball(60,0,94,7,6,7,'amber',0,round_('amber',60,94,6));b.put(57,59,-9,-6,95,99,'amber',4);b.lights.append((60,-4,94,64))
    for x,L in ((80,20),(92,12),(104,24),(114,15)):
        b.put(x,x+1,0,1,66-L,66,'rope',0)
        for k in range(0,L-2,6): b.ball(x,0,64-L+k,2,2,2,['amber','cream','teal'][(k//6+x)%3],1)
        b.ball(x,0,62-L,3,2,3,'amber' if x%3 else 'cream',1)
    vine(b,[(124,-4,4),(131,-4,26),(127,-4,50),(131,-4,72)],'pink',4,8,dens=.7);rock(b,120,-12,12,9,12,3,'rock',.8);rock(b,60,-12,8,7,8,5,'rock',.5);b.ball(74,-14,2,3,2,2,'cream',1);b.ball(81,-15,1,2,2,1,'blush',1)
def cart(b):
    for y in (30,-4): [wheel(b,x,y,14,13,'wood2','gold',8,3,3.4,'wood') for x in (68,110)]
    b.put(48,132,-2,30,20,23,'wood2',0);b.wall(48,132,-3,22,40,planks('wood',5,sd=2),3);b.put(48,132,28,31,22,40,'wood',-1);b.put(48,51,-2,30,22,42,'wood',1);b.put(129,132,-2,30,22,42,'wood',-1)
    for x in (47,88,129): b.put(x,x+4,-6,-3,18,44,'pale',lambda X,Y,Z:(X==x)*1)
    b.put(47,133,-6,-3,40,43,'pale',lambda X,Y,Z:(Z==42)*1-(X%21==0)*1);b.dig(51,129,0,28,36,45);R=np.random.default_rng(3)
    for y in (24,16,8,1):
        for i in range(8):
            x=56+i*9+(y//8)%2*4
            if x>126: continue
            z=40+y*.42+R.random()*2
            if (i//2+y//16)%2: b.ball(x,y,z,6,6,6,'leaf',0,lambda X,Y,Z,x=x,z=z:np.where(np.abs(((X-x)*.8)%4-(Z-z)%4*.3)<.9,-1,1)+((X-x)-(Z-z)<-4)*1);b.ball(x-1,y-4,z+1,3,3,3,'leaf',3)
            else: fruit(b,x,y,z,5,'papaya' if R.random()<.7 else 'orange')
    tube(b,(132,-2,30),(160,-6,20),1.8,'wood',1);tube(b,(132,28,30),(160,24,20),1.8,'wood');tube(b,(159,-6,20),(159,24,20),1.6,'wood2',1);b.put(154,157,-6,-3,0,19,'wood2',0)
    b.put(60,62,30,32,40,70,'wood2') if 0 else None;b.put(98,124,-8,-6,22,40,'cloth2',lambda X,Y,Z:np.where((X+Z)%8<4,1,0),lambda X,Y,Z:(Z-22)>=np.abs(X-111)*.3-1)
def bench_(b):
    for x in (68,126):
        b.put(x,x+4,-12,-9,0,17,'iron',lambda X,Y,Z:(X==x)*1);b.put(x,x+4,6,9,0,38,'iron',lambda X,Y,Z:(X==x)*1);b.put(x,x+4,-12,8,22,25,'iron',1);b.put(x,x+4,-13,-10,16,25,'iron',0);b.ball(x+1.5,-13,25,2.4,2,2,'iron',2)
    for i,y in enumerate((-13,-7,-1)): b.put(64,134,y,y+5,15,19,'wood',lambda X,Y,Z:(Z==18)*(1-(Y<=y)*2*(i>0))-(h2(X//5,i,4)<.14)*1+(i==1)*1-((X==70)|(X==127))*2)
    for z in (23,30): b.put(64,134,4,7,z,z+6,'wood',lambda X,Y,Z:(Z>=z+4)*1-(Z==z)*1-(h2(X//4,z,4)<.12)*1-(((X==70)|(X==127))&(Z==z+3))*3)
    b.put(63,135,4,8,36,39,'pale',lambda X,Y,Z:(Z==38)*1-(X%23==0)*1)
    b.put(76,93,1,5,20,33,'teal',lambda X,Y,Z:np.where(np.abs(X-84)+np.abs(Z-26)<3,3,np.where(np.abs(np.abs(X-84)+np.abs(Z-26)-5)<1,-2,0))+(Z>31)*1-(X>91)*1,lambda X,Y,Z:~(((X<77)|(X>91))&((Z<21)|(Z>31))))
def lamp_(b):
    x=100;b.put(x-7,x+8,-5,8,0,5,'stone2',lambda X,Y,Z:(Z==4)*1-(X%7==0)*1);b.put(x-5,x+6,-3,6,5,9,'stone2',lambda X,Y,Z:(Z==8)*1)
    b.put(x-1,x+3,0,4,9,50,'teal2',lambda X,Y,Z:(X==x-1)*2-(X==x+2)*1);[b.put(x-3,x+5,-2,6,z,z+3,'gold',lambda X,Y,Z:(X<x)*1) for z in (14,46)]
    b.put(x-7,x+9,-6,10,49,52,'teal2',1);b.put(x-5,x+7,-4,8,52,67,'bulb',lambda X,Y,Z:(np.abs(X-x-.5)<3)*1+(np.abs(Z-59)<5)*1);b.put(x-6,x+8,-5,9,52,67,'teal2',0,lambda X,Y,Z:((X==x-6)|(X==x+7)|(X==x))&((Y==-5)|(Y==8)))
    for i in range(9): r=10-i;b.put(x-r+1,x+r+1,-r+2,r+2,67+i,68+i,'cloth2',lambda X,Y,Z:(X<x-1)*1-(X>x+4)*1+(i==0)*1)
    b.ball(x+.5,1,78,2,2,2,'gold',2);tube(b,(x+2,1,41),(x+13,-1,44),1,'teal2',1);b.put(x+12,x+13,-1,0,38,44,'gold');b.cyl(x+12,-1,31,37,5,'rope',lambda X,Y,Z:((X+Z)%3==0)*-1+1,lambda t:3+2.4*t);plant(b,x+12,-2,37,6,4,4,'pink',seed=7);b.ball(x+9,-5,33,2,1,3,'leaf',1);b.ball(x+16,-4,32,2,1,4,'leaf2',1)
def trough(b):
    b.wall(68,132,-8,0,20,lambda X,Z:(M['stone2'],(lambda d:np.where(d<3,2,np.where(d<4.4,-2,0)))(np.abs((X-68)%16-7.5)+np.abs(Z-10)*1.0)+(X<71)*1-(X>128)*1,np.zeros(np.broadcast(X,Z).shape,bool)|True),4);b.put(68,132,-5,16,0,20,'stone2',-1);b.put(65,135,-11,19,18,23,'stone2',lambda X,Y,Z:(Z==22)*1-(X%17==0)*2-(Z==18)*1);b.put(65,135,-10,-7,0,3,'stone2',lambda X,Y,Z:(Z==2)*1);b.dig(69,131,-6,15,20,24);b.put(69,131,-6,15,18,21,'soil',lambda X,Y,Z:(h2(X//2,Y//2)<.3)*-1)
def pole(b):
    x=100;b.put(x-4,x+5,-3,6,0,6,'stone2',lambda X,Y,Z:(Z==5)*1-(X==x)*1);b.cyl(x,1,6,101,2,'straw',lambda X,Y,Z:np.where(Z%17==0,-3,np.where(Z%17==1,2,(X<x)*1-(X>x+1)*1+(vn(Z/9.,0,3)>.7)*-1)),lambda t:2.2);b.cyl(x,1,100,102,1,'cream',1)
    for z in (6,23,40,57,74,91): b.cyl(x,1,z+11,z+12,3,'straw',1,lambda t:2.8)
    b.put(x-4,x+6,-3,-1,86,95,'cloth2',lambda X,Y,Z:(np.abs(X-x-.5)<1)*2,lambda X,Y,Z:np.abs(Z-90)<=np.abs(X-x-.5)*.8+1);b.put(x-3,x-1,-3,-2,80,87,'cloth2',0);b.put(x+2,x+4,-3,-2,78,87,'cloth2',-1)
    for q,z in ((-1,64),(1,44)): [b.ball(x+q*(4+i*2),0,z+3-abs(i-1)*1,2,1,1,'leaf',1+(i==1)*1) for i in range(3)]
    plant(b,x,-4,0,9,4,5,'pink',seed=3)
def pots(b):
    for x,y,r,h,m,f,bd,sp in ((80,4,12,20,'clay','pink','cream',0),(118,6,11,19,'blue',None,'white',11),(100,-12,10,15,'banana','orange','cloth2',0)):
        jar(b,x,y,0,r,h,m,bd)
        if sp: pot(b,x,y,h-4,4,4,m,None,10,17,spike=sp)
        else: plant(b,x,y-1,h,r*1.0,r*.6,11,f,seed=x)
def ball_(b):
    x,z=100,10;D=[np.array(v,float)/np.linalg.norm(v) for v in ((.9,-.5,.35),(-.75,-.5,.6),(.1,-.45,.95))]
    def t(X,Y,Z):
        o=np.zeros(np.broadcast(X,Y,Z).shape)-3
        for i,v in enumerate(D): d=np.abs((X-x)*v[0]+Y*v[1]+(Z-z)*v[2]);o=np.where(d<2.6,np.where(d<.7,0,2),np.where((d<3.6)&(o>-3),-1,o))
        return o+((X-x)*.7-(Z-z)*.8>4)*-1
    b.ball(x,0,z,10,10,10,'rattan',0,t)
def r1(b): rock(b,92,0,13,9,14,1,'rock',.0);rock(b,110,-2,9,7,8,6,'rock2',.0);rock(b,101,-9,5,4,5,9,'rock')
def r2(b): rock(b,100,0,12,9,10,2,'rock',.55);rock(b,114,-3,7,6,7,4,'rock2',.0)
def r3(b): rock(b,98,0,10,8,8,7,'rock2',.0);rock(b,87,-4,7,5,6,8,'rock',.5);b.ball(107,-5,1,3,2,2,'cream',1)
P={'stallr':lambda b:stall(b),'stallt':lambda b:stall(b,'teal','cloth',('dragon','pine','coco','papaya','banana'),1),'statue':statue,'trishaw':trishaw,'board':board,'well':well,'stump':stump,'gate':gate,'cart':cart,'bench':bench_,'lamp':lamp_,'trough':trough,'pole':pole,'pots':pots}
def one(k): b=B();P[k](b);shoot(b,k,'o/');return k
if __name__=='__main__':
    from multiprocessing import Pool;ks=sys.argv[1:] or list(P)
    with Pool(4) as p: print(p.map(one,ks,1))
