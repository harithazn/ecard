# The farm things that had to be made again, and a way to break or rebuild any shop
import numpy as np,sys
from vx import *;import vx
from farm import tube,round_,B
def pole(b,x,y,z0,z1,r,m,lean=0,sd=1):   # a post that never stands quite straight
    for z in range(z0,z1):
        cx=round(x+lean*(z-z0)/(z1-z0));b.put(cx-r,cx+r+1,y-r,y+r+1,z,z+1,m,lambda X,Y,Z:(X<cx-r+2)*1-(X>cx+r-2)*1-(h2(X+z//9,z//4,sd)<.13)*2+(h2(X,z//11,sd+3)>.86)*1,lambda X,Y,Z:(X-cx)**2+(Y-y)**2<=r*r+1.2)
def fence(b):
    X_=[(-22,46,2),(26,50,-2),(74,45,1),(122,51,2),(170,46,-3),(218,49,1)]
    for i,(x,h,l) in enumerate(X_): pole(b,x,0,0,h,5,'log',l,i);b.put(x+l-5,x+l+6,-5,6,h-1,h+1,'logend',lambda X,Y,Z,c=x+l:(np.hypot(X-c,Y)//1.6%2)*-1+1,lambda X,Y,Z,c=x+l:(X-c)**2+Y*Y<=24)
    for i in range(5):
        a,c=X_[i],X_[i+1]
        for j,(z,sg) in enumerate(((14,1),(31,-1))):
            z0=z+rng_(i,j)*3;z1=z+rng_(i+7,j)*3;x0,x1=a[0]-9+3*j,c[0]+9-2*j
            for x in range(x0,x1):
                u=(x-x0)/(x1-x0);Z0=round(z0+(z1-z0)*u-1.6*np.sin(np.pi*u));y0=-9 if (i+j)%2 else -7;hh=8-(x<x0+2 or x>x1-3)*2;b.put(x,x+1,y0,y0+4,Z0+(8-hh)//2,Z0+(8-hh)//2+hh,'wood',lambda X,Y,Z:(Z>=Z0+6)*1-(Z<=Z0+1)*1-(h2(X//7,Z//2,i*5+j)<.18)*1+(h2(X//11,Z,i+j*3)>.88)*1-(x in(x0,x1-1))*1)
        for z in (18,35): b.put(a[0]-1,a[0]+1,-10,-9,z,z+2,'iron',1)
    vine(b,[(26,-10,2),(28,-10,20),(40,-11,36),(58,-11,37),(74,-10,46),(92,-11,36),(110,-11,30)],'pink',5,16);vine(b,[(170,-10,2),(168,-10,24),(172,-10,44),(190,-11,36)],'banana',5,9)
rng_=lambda i,j:float(TB[i*13%256,j*29%256]*2-1)
def hive(b):
    for x in (76,120):
        for y in (-9,11): b.put(x,x+6,y,y+6,0,12,'log',lambda X,Y,Z,x=x:(X==x)*1-(X==x+5)*1)
    b.put(70,132,-15,21,11,17,'wood',lambda X,Y,Z:(Z==16)*1-(X%16==0)*2);
    for i,(z,h,m) in enumerate(((17,21,'banana'),(38,18,'yellow'),(56,12,'banana'))):
        g=i%2;b.put(75+g,127-g,-11+g,17,z,z+h,m,lambda X,Y,Z,z=z,h=h:(Z>=z+h-2)*1-(Z==z)*3-(X>124)*1+(X<78)*1-((Z-z)%6==3)*(h2(X//9,Z,i)<.6)*1)
        for x in (75+g,122-g): b.put(x,x+5,-12+g,-11+g,z+1,z+h-1,'pale',lambda X,Y,Z,x=x:(X==x)*1)
    b.put(93,110,-13,-9,45,49,'wood2',lambda X,Y,Z:(Z==50)*1)
    b.put(90,112,-16,-10,18,21,'wood2',lambda X,Y,Z:(Z==20)*1);b.put(92,110,-13,-11,21,31,'wood2',1,lambda X,Y,Z:((X-100.5)/9)**2+((Z-21)/9.6)**2<=1);b.put(94,108,-14,-11,21,29,'ink',-1,lambda X,Y,Z:((X-100.5)/6.6)**2+((Z-21)/7)**2<=1)
    roof(b,68,134,-15,20,68,9,tile_scale('green','green2',10,9,2),ry=3,trim='white',cap='green2',scal=0,p=1.1)
    for x,l in ((80,8),(83,15),(86,25),(89,13),(92,6),(110,7),(113,16),(116,29),(119,14),(122,8)): b.put(x-1,x+3,-15,-11,67-l,68,'honey',lambda X,Y,Z,x=x,l=l:(X==x)*2-(X==x+2)*1);b.ball(x+1,-14,67-l,2,1,2,'honey',1);b.put(x,x+1,-16,-15,66-l,69-l,'honey',3)
    for x,y,f,s in ((66,-19,'pink',1),(138,-17,'purple',2),(142,8,'pink',5)): plant(b,x,y,0,9,5,13,f,26,seed=s)
def ramp_(h):
    if 'honey' not in M: M['honey']=mat('honey',h,d=.55,l=.6)
def sprink(b):
    b.cyl(100,0,0,4,13,'stone2',lambda X,Y,Z:rt(X//6,Y//5,3)+(Z==3)*1);b.cyl(100,0,4,8,9,'stone',lambda X,Y,Z:(Z==7)*1);b.cyl(100,0,8,34,4,'copper',lambda X,Y,Z:(X<99)*1+(X<98)*1-(X>102)*1);
    for z in (9,20,31): b.cyl(100,0,z,z+3,6,'gold',lambda X,Y,Z:(X<98)*1-(X>103)*1)
    for i in sorted(range(6),key=lambda i:-np.sin(i/6*2*np.pi+.52)):   # a copper flower, open to the sky
        a=i/6*2*np.pi+.52
        for k in range(16): t=k/15;r=4+t*14;w=1+3.2*np.sin(np.pi*min(1,t*.8+.12));b.ball(round(100+np.cos(a)*r),round(np.sin(a)*r),round(35+t*t*9),round(w),round(w),1,'copper',int(1-(t<.3)*2+(t>.8)*1-(np.cos(a)>.4)*1+(np.cos(a)<-.4)*1))
    b.ball(100,0,41,5,5,4,'gold',None,round_('gold',100,41,5)) if 0 else b.ball(100,0,41,5,5,4,'gold',1);b.ball(98,-3,43,1,1,1,'gold',3)
    b.put(108,122,-3,1,4,8,'copper',lambda X,Y,Z:(Z==7)*1);tube(b,(122,-1,6),(128,-1,2),2,'copper',0)
def nest(b):
    R=np.random.default_rng(8)
    for z in range(0,14):
        r1=13+6*np.sin(min(1,z/9)*1.57);r0=0 if z<5 else 9+(z-5)*.75
        b.put(74,127,-26,27,z,z+1,'hay',lambda X,Y,Z:((((np.arctan2(Y,X-100)*11+(z%4)*2.4).astype(int))%4==0)*-2+(((np.arctan2(Y,X-100)*11-(z%5)*2).astype(int))%5==0)*2),lambda X,Y,Z:((X-100)**2+(Y*1.15)**2<=r1*r1)&((X-100)**2+(Y*1.15)**2>=r0*r0))
    b.put(86,115,-12,13,4,6,'hay2',lambda X,Y,Z:rt(X//2,Y,3)*2-1,lambda X,Y,Z:(X-100)**2+(Y*1.15)**2<=140)
    for i in range(46):
        a=R.random()*6.28;r=15+R.random()*4;z=R.integers(2,14);d=a+1.2+R.random()*.7;L=R.integers(6,13);p=(100+np.cos(a)*r,np.sin(a)*r*.87,z);tube(b,p,(p[0]+np.cos(d)*L,p[1]+np.sin(d)*L*.87,max(0,z+R.integers(-3,5))),.5,('hay','hay2','straw')[i%3],int(R.integers(-1,3)))
    for i in range(16): a=R.random()*6.28;r=21+R.random()*8;x,y=100+np.cos(a)*r,np.sin(a)*r*.8;tube(b,(x,y,1),(x+R.integers(-8,9),y+R.integers(-3,4),1),1,'hay',int(R.integers(1,4)))
    for x,y,m in ((92,3,'eggs'),(108,3,'terra2'),(100,-5,'eggs')): b.put(x-6,x+7,y-6,y+7,5,22,m,lambda X,Y,Z,x=x,y=y:np.round(((x-X)*.32+(Z-12)*.30-(Y-y)*.1)/2.0+.6).astype(int),lambda X,Y,Z,x=x,y=y:((X-x)/5.4)**2+((Y-y)/5.4)**2+((Z-12)/(7.6 if 0 else 7.0))**2<=1)
def nameb(b):
    for x,l in ((68,1),(132,-1)): pole(b,x,2,0,62,5,'log',l,x);b.put(x+l-5,x+l+6,-3,8,61,63,'logend',lambda X,Y,Z,c=x+l:(np.hypot(X-c,Y-2)//1.6%2)*-1+1,lambda X,Y,Z,c=x+l:(X-c)**2+(Y-2)**2<=24)
    b.put(56,145,-8,-2,20,56,'wood',lambda X,Y,Z:rt((X+(Z-20)//12*23)//37,(Z-20)//12,4)-((Z-20)%12==0)*3+((Z-20)%12==11)*1-(((X+(Z-20)//12*23)%37==0)*2)-(h2(X//8,Z//2,3)<.12)*1,lambda X,Y,Z:(X>=56+((Z-20)//12%2)*4)&(X<145-(((Z-20)//12+1)%2)*4))
    CR=lambda k:(lambda X,Y,Z:(np.abs(X-100)+np.abs(Z-38)*1.0<=26+14-6-k*1.5)&(np.abs(X-100)<=26-k)&(np.abs(Z-38)<=14-k))
    b.put(72,129,-10,-7,22,55,'white',lambda X,Y,Z:(Z>50)*1-(Z<26)*1,CR(0));b.put(72,129,-11,-9,22,55,'green2',lambda X,Y,Z:(h2(X//5,Z//2,8)>.9)*1-1,CR(3))
    for z in (26,48):
        for x in (62,137): b.put(x,x+2,-9,-8,z,z+2,'iron',2)
    for i,dx in enumerate((-15,-6,3)):
        for k in range(19): t=k/18;b.ball(round(103+dx+(t*t*7 if 1 else 0)-4*np.sin(t*3)),-12,round(47-t*17+(i-1)*(-.6)),3 if .12<t<.85 else 2,1,2,'banana',int(2-(t>.88)*4-(i%2)*1+(t<.1)*-2+(.2<t<.5)*1))
    b.put(89,106,-14,-11,45,49,'wood2',lambda X,Y,Z:(Z==48)*1);b.put(95,100,-14,-11,48,51,'wood2',1)
    vine(b,[(68,-4,2),(66,-8,20),(60,-10,40),(66,-9,58)],'pink',5,9)
for n,h in (('copper','d8763a'),('terra2','d89468'),('mossy','5c8c34'),('ash','6c5450')):
    if n not in M: M[n]=mat(n,h)
ramp_('ec8c10')
# ---- any shop, broken: the same walls and the same roof, with what time and rain did to them
ROOF=lambda mats:np.isin
def top(b): z=np.arange(NZ)[None,None];return np.where(b.m>0,z,-1).max(-1)
def blob(X,Y,x,y,r,sd,k=.45): return np.hypot(X-x,(Y-y)*1.25)<r*(1-k/2+k*vn(X/7.+sd*9,Y/6.,60+sd)*1.6)
def ruin(b,rm,holes,zroof=86,boards_=(),door=None,cols=(),foot=(0,224,-24),rub=(),weeds=(),sd=1):
    m,t=b.m,b.t;H=top(b);R=np.isin(m,[M[k] for k in rm]);X,Y=np.mgrid[0:NX,0:NY];Xw,Yw=X-MX,Y-MY;Zg=np.arange(NZ)[None,None]
    hole=np.zeros((NX,NY),bool)
    for x,y,r in holes: hole|=blob(Xw,Yw,x,y,r,sd+int(x)%7)
    hi=(Zg>=zroof)&(Zg>=H[...,None]-14);raf=hole&(H>=zroof)
    m[(hole[...,None])&hi]=0
    ring=hole.copy();from_=lambda a:np.roll(a,3,0)|np.roll(a,-3,0)|np.roll(a,3,1)|np.roll(a,-3,1);edge=from_(hole)&~hole
    for ok,mm,dz,tt in ((raf&(Xw%17<4)&(vn(Yw/9.,Xw//17,31)>.22),M['log'],9,1),(raf&(Yw%13<2)&(vn(Xw/12.,Yw//13,32)>.45),M['wood2'],7,1)):
        for k in range(4): q=np.nonzero(ok);m[q[0],q[1],np.clip(H[q]-dz-k,0,NZ-1)]=mm;t[q[0],q[1],np.clip(H[q]-dz-k,0,NZ-1)]=tt-(k>1)*1
    surf=(Zg>=H[...,None]-2)&(Zg>=zroof)&np.isin(m,[M[k] for k in rm])      # tiles gone, moss come
    gone=(h2(Xw//11+Yw//9*3,Yw//9,sd+5)<.13)[...,None]&surf;m[gone]=M['ash'];t[gone]=-1;mo=(vn(Xw/13.,Yw/9.,sd+44)>.66)[...,None]&surf&~gone;m[mo]=M['mossy'];t[mo]=np.broadcast_to((rt(Xw//2,Yw//2,7))[...,None],t.shape)[mo];ed=edge[...,None]&surf;t[ed]=-2;t[surf&~mo]=np.clip(t[surf&~mo]-(np.broadcast_to((vn(Xw/20.,Yw/15.,sd+9)>.45)[...,None],t.shape)[surf&~mo])*1,-9,9)
    for a in ('lit','lampion','fire','warm'): k=m==M[a];m[k]=M['dark'];t[k]=0
    b.lights=[];b.smoke=[]
    for x,y,z0,z1 in cols: b.dig(x-3,x+10,y-10,y+10,z0,z1,w=lambda X,Y,Z:Z>=z0+(h2(X,Y//3,3)*5).astype(int))
    F=foot[2]
    for x0,x1,y,z0,z1,k in boards_:   # planks nailed over
        for i in range(k):
            zc=z0+(z1-z0)*(i+.5)/k;sl=(rng_(i+x0,k)*.35)
            for x in range(x0,x1): Z0=round(zc+(x-(x0+x1)/2)*sl);b.put(x,x+1,y-2-i%2,y,Z0-4,Z0+4,'pale' if i%2 else 'wood',lambda X,Y,Z:(Z==Z0+3)*1-(Z==Z0-4)*2-(h2(X//6,Z,i)<.15)*1+(x-x0<1)*1);x+3 in (x0+6,x1-2) and b.put(x+3,x+5,y-4-i%2,y-2,Z0-1,Z0+1,'iron',2)
    Q=np.random.default_rng(sd+3)
    for x,y,n in rub:
        for i in range(n): a=Q.random()*6.28;r=np.sqrt(Q.random());k=(rm[0],rm[1],'stone2','rose' if i%2 else 'stone','log')[int(Q.integers(0,5))];px,py=int(x+np.cos(a)*r*17),int(y+np.sin(a)*r*8);s=int(Q.integers(3,7));b.put(px-s,px+s,py-3,py+3,0,int(max(3,s*1.5*(1.3-r))),k,lambda X,Y,Z:(X<px-s+2)*1-(X>px+s-3)*1+(Z>3)*1)
    for x,y,s in weeds: plant(b,x,y,0,8,5,12+s*4,(None,'banana',None,'pink')[int(x)%4],24,('leaf','leaf2')[int(x)%2],seed=int(x)+50)
    return b
def lying(b,x0,x1,y,r,m='white'): b.put(x0,x1,y-r-1,y+r+2,0,2*r+2,m,lambda X,Y,Z:((Z//2)%2)*-1+(Z>r)*1-(X==x0)*1,lambda X,Y,Z:((Y-y)**2+(Z-r)**2<=r*r+1)&(X>x0+(h2(Z,Y,2)*4).astype(int)));b.put(x0-3,x0+1,y-r-2,y+r+3,0,2*r+4,'gold',lambda X,Y,Z:(Z>r)*1-1) if m=='white' else 0
def bang(b,x0,x1,y,z0,z1,sd=1,n=3):   # a bite out of a wall
    b.dig(x0,x1,y-3,y+7,z0,z1,w=lambda X,Y,Z:((X-(x0+x1)/2)/((x1-x0)/2))**2+((Z-(z0+z1)/2)/((z1-z0)/2))**2<.55+vn(X/4.,Z/4.,sd)*.7)
def museum0(b):
    import shops;shops.museum(b)
def mus_broken(b):
    museum0(b);cols=[(137,-14,52,81),(217,-14,60,90)]
    for x in (66,146): b.dig(x-6,x+20,-46,-22,30,70)
    b.dig(-30,-8,-40,0,12,60);b.dig(232,260,-40,0,12,60);b.dig(150,190,-40,-25,7,60)
    ruin(b,('maroon','brick'),[(70,4,24),(176,40,34),(228,20,30),(126,30,13),(20,-18,17),(206,-30,16)],80,sd=3,
        boards_=((18,48,14,40,70,3),(140,168,14,42,70,2),(90,134,13,30,68,4)),cols=cols,rub=((40,-44,9),(186,-46,13),(236,-20,8),(-6,-30,6)),weeds=[(x,-28-(x*7)%9,(x%3)) for x in (-10,8,24,52,152,168,204,222,240)])
    bang(b,186,204,18,38,72,4);bang(b,60,74,18,26,50,6)
    for x0,x1 in ((58,73),(182,197)): b.dig(x0-1,x1+1,-18,-14,40,84,w=lambda X,Y,Z,x0=x0:Z<66+((X-x0)*7%11)*(1 if x0>100 else -1)+(8 if x0>100 else 0))
    lying(b,150,196,-46,4);b.put(140,150,-52,-42,0,7,'stone2',1)
    for x,y,s in ((70,-34,3),(150,-34,5)): plant(b,x+2,y,30,7,4,10,None,18,'leaf2',seed=s)
    vine(b,[(8,-22,0),(5,-23,40),(4,-24,78),(20,-39,92)],'pink',9,16);vine(b,[(176,-22,22),(178,-23,60),(174,-24,84)],None,8,14)
    for x,l,y in ((60,70,-30),(196,-60,-10)):   # beams that slid down
        for k in range(46): b.put(int(x+l*k/46),int(x+l*k/46)+5,y-3,y+2,int(92+k*(.9 if l>0 else 1.2)),int(92+k*(.9 if l>0 else 1.2))+5,'log',lambda X,Y,Z:rt(X//5,0,3))
    for x in range(84,142,7): plant(b,x,-24+(x%3),2+(x%4)*5,3,2,5,None,6,'leaf',seed=x)
# ---- any shop, half way: bare frame, half the tiles on, bamboo all round
def frame_(b,rm,zroof=86,done=lambda X,Y:X<90,sd=1,box=(-10,234,-40),lift=(96,150),ladder=30,deck=((0,1),(0,1))):
    m,t=b.m,b.t;H=top(b);X,Y=np.mgrid[0:NX,0:NY];Xw,Yw=X-MX,Y-MY;Zg=np.arange(NZ)[None,None];dn=done(Xw+(h2(Yw//9,0,sd)*3).astype(int)*9,Yw);roofy=np.isin(m[X,Y,np.clip(H,0,NZ-1)],[M[k] for k in rm]+[M['gold'],M['white']])&(H>=zroof);bare=roofy&~dn
    hi=(Zg>=zroof)&(Zg>=H[...,None]-16);m[bare[...,None]&hi]=0;dk=(m==M['dark'])&(Zg>zroof-2);m[dk]=0
    for ok,mm,dz,tt in ((bare&(Yw%12<3),M['oak'],3,0),(bare&(Xw%15<4),M['pale'],0,1)):
        q=np.nonzero(ok)
        for k in range(4): z=np.clip(H[q]-dz-k,0,NZ-1);m[q[0],q[1],z]=mm;t[q[0],q[1],z]=tt-(k>0)*1
    for a in ('lit','lampion','fire','warm'): k=m==M[a];m[k]=M['dark'];t[k]=0
    b.lights=[];b.smoke=[];x0,x1,y0=box
    BAMB=lambda X,Y,Z:(Z%15==0)*-2+(Z%15==14)*1
    P=np.linspace(x0,x1,6).round().astype(int);tp=lift[1]+18
    for i,x in enumerate(P): b.put(x-1,x+2,y0-2,y0+1,0,tp-(i%3)*7,'bam',lambda X,Y,Z,x=x:BAMB(X,Y,Z)+(X==x-1)*1-(X==x+1)*1)
    for j,z in enumerate((26,lift[0]-1,lift[1]-1)):
        b.put(x0-9,x1+9,y0-4,y0-2,z,z+3,'bam',lambda X,Y,Z:(X%19==0)*-2+(X%19==18)*1+(Z==z+2)*1-(Z==z)*1)
        for x in P: b.put(x-2,x+3,y0-5,y0-3,z-1,z+4,'rope',lambda X,Y,Z:(Z%2)*1-1)
    for z,(u0,u1) in zip(lift,deck): b.put(x0-5+(x1-x0+10)*u0,x0-5+(x1-x0+10)*u1,y0-12,y0-2,z+2,z+5,'pale',lambda X,Y,Z:(X%43==0)*-3+rt(X//43,Y//4,sd)-(Y%4==0)*2)
    for x in P: b.put(x-1,x+2,y0-13,y0-10,0,lift[1]+3,'bam',lambda X,Y,Z,x=x:BAMB(X,Y,Z)+(X==x-1)*1-(X==x+1)*1)
    for s in (-1,1):
        for k in range(60): u=k/60;xx=int((x0+x1)/2+s*((x1-x0)/2-(P[1]-P[0])*u));zz=int(30+u*(lift[0]-30));b.put(xx-1,xx+2,y0-6,y0-4,zz,zz+3,'bam',int(k%9==0)*-2+1)
    for k in range(0,lift[0]+8): b.put(ladder,ladder+3,-54,-51,k,k+1,'wood',1);b.put(ladder+13,ladder+16,-54,-51,k,k+1,'wood',-1);k%8==4 and b.put(ladder+2,ladder+14,-53,-51,k,k+3,'pale',lambda X,Y,Z:(Z==k+2)*1)
def pile(b,x,y,m='maroon',n=4):
    for r in range(n):
        for i in range(n+1-r): xx=x+i*9+r*4;b.put(xx,xx+9,y,y+13,r*4,r*4+4,m,lambda X,Y,Z:(np.abs(X-xx-4)<2)*1-(X==xx)*2-(Z==r*4)*1)
def timber(b,x,y,L=46):
    for r in range(3):
        for i in range(4-r): z=r*6;yy=y+i*7+r*3;b.put(x+r*2,x+L-r*3,yy,yy+6,z,z+6,'pale' if (r+i)%2 else 'oak',lambda X,Y,Z:(Z==z+5)*1-(Z==z)*1-(h2(X//8,Y//3,r)<.12)*1+(X>x+L-r*3-2)*1)
def sandp(b,x,y,r=15): b.hf(x-r,x+r+1,y-r,y+r+1,lambda X,Y:(np.maximum(0,(1-np.hypot(X-x,(Y-y)*1.25)/r))*r*.75,M['straw'],rt(X//2,Y//2,4)+(X<x-3)*1-(X>x+5)*1,np.hypot(X-x,(Y-y)*1.25)<r),30)
def mus_build(b):
    museum0(b)
    for x in (66,146): b.dig(x-6,x+20,-46,-22,30,70)
    b.dig(-30,-8,-40,0,12,60);b.dig(232,260,-40,0,12,60)
    b.dig(-6,232,-22,-13,40,90,w=lambda X,Y,Z:(Y<-14)&(np.isin(0,[1])|(X>0)*(((X>=22)&(X<75))|((X>=146)&(X<198)))))
    frame_(b,('maroon','brick'),80,done=lambda X,Y:X<104,sd=2,box=(-16,240,-40),lift=(92,146),ladder=196,deck=((.58,1),(.42,.86)))
    pile(b,-30,-52,'maroon',4);timber(b,222,-52,36);sandp(b,54,-40,13)
    b.cyl(74,-48,0,9,5,'zinc',lambda X,Y,Z:(X<90)*1+(Z>7)*1);b.cyl(74,-48,8,9,4,'straw',1)
BP={'fence2':fence,'hive2':hive,'sprink2':sprink,'nest2':nest,'nameb2':nameb,'museum_broken':mus_broken,'museum_build':mus_build}
def one(k): b=B();BP[k](b);shoot(b,k,'f/',260,300);return k
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: print(p.map(one,sys.argv[1:] or list(BP),1))
