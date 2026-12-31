# The sea farm: a boat house, its floating yard, the pens and lines around it, and the oil rig far away. Same little blocks as the shops.
import sys,numpy as np,vx
from farm import *
from vx import *
for n,h,k in [('hull','e2553a',{}),('hull2','a83430',{}),('kelp','8a9a2c',dict(d=.6)),('kelp2','b8a83c',dict(d=.6)),('kelp3','5c8434',dict(d=.6)),('nori','a8385c',dict(d=.6)),('nori2','d4587c',dict(d=.6)),('mus','343c6c',dict(d=.5,l=.55)),('mus2','4c5c94',dict(d=.5,l=.6)),('shell','e4dccc',dict(d=.5,l=.3)),('shell2','c8b8b4',dict(d=.5,l=.4)),('float','ff9a34',{}),('float2','fff2d8',{}),('net','5c7c84',dict(d=.4)),('deck','d8a868',{}),('deck2','c08c50',{}),('mustard','f0b03c',{}),('mustard2','d88c30',{}),('rigy','f4b83c',{}),('rigr','dc4c3c',{}),('rigg','8c98a8',{}),('rigd','5c6478',{}),('flame','ffb028',dict(glow=1.4,dark=(230,60,20),light=(255,250,190),d=.9,l=.9))]:
    if n not in M: M[n]=mat(n,h,**k)
def size(nx,ny,nz,my): vx.NX,vx.NY,vx.NZ,vx.MY=nx,ny,nz,my
def ln(b,p,q,r=0,m='rope',t=0,sag=0,ev=0):   # a thin line of blocks from p to q
    n=int(max(abs(q[i]-p[i]) for i in range(3)))+1
    for i in range(n+1):
        u=i/n;x,y,z=(p[j]+(q[j]-p[j])*u for j in range(3));z-=sag*4*u*(1-u);x,y,z=round(x),round(y),round(z);b.put(x,x+1+r,y,y+1+r,z,z+1+r,m,(t if not ev else t+(i//ev%2)))
def plk(L=46,w=8,sd=0): return lambda X,Y,Z:rt((X+(Y//w)*17)//L,Y//w,sd)-(Y%w==0)*2-((X+(Y//w)*17)%L==0)*2
def coil(b,x,y,z,r=6,n=3,m='rope'):
    for i in range(n): b.put(x-r-1,x+r+2,y-r-1,y+r+2,z+i*2,z+i*2+2,m,lambda X,Y,Z,i=i:((X+Y+i*3)%5==0)*-2+(i==n-1)*1,lambda X,Y,Z:((X-x)**2+(Y-y)**2<=r*r+1)&((X-x)**2+(Y-y)**2>=(r-3.4)**2))
def tyre(b,x,y,z,r=8):
    b.put(x-r-1,x+r+2,y-4,y,z-r-1,z+r+2,'tyre',lambda X,Y,Z:(X+Z<x+z-4)*1-(X+Z>x+z+6)*1,lambda X,Y,Z:((X-x)**2+(Z-z)**2<=r*r+2)&((X-x)**2+(Z-z)**2>=(r-4.2)**2));ln(b,(x,y-2,z+r),(x,y-1,z+r+12),0,'rope')
def cage(b,x,y,z,w=26,d=18,h=12,m='net',inn='shell',sd=1):   # a wire box with oysters in it
    b.put(x+1,x+w-1,y+1,y+d-1,z+1,z+h-3,inn,lambda X,Y,Z:rt(X//3,(Y+Z)//3,sd,.35,.65));g=lambda X,Y,Z:((X==x)|(X==x+w-1)|(Y==y)|(Y==y+d-1)|(Z==z)|(Z==z+h-1))&((((X-x)%5==0)&((Y==y)|(Z==z+h-1)))|((Z-z)%5==0)&(Y==y)|((Y-y)%5==0)&(Z==z+h-1)|(((X==x)|(X==x+w-1))&((Y==y)|(Y==y+d-1)))|((Z==z+h-1)&((Y==y)|(X==x)|(X==x+w-1))))
    b.put(x,x+w,y,y+d,z,z+h,m,lambda X,Y,Z:(Z==z+h-1)*2-(X==x+w-1)*1,g)
def bob(b,x,y,z,r=5,m='float',band='float2'): b.ball(x,y,z,r,r,r,m,0,lambda X,Y,Z:np.round(((x-X)*.35+(Z-z)*.45-(Y-y)*.15)/2+.3).astype(int));band and b.put(x-r-1,x+r+2,y-r-1,y+r+2,z-1,z+2,band,lambda X,Y,Z:(X<x-1)*1-(X>x+2)*1,lambda X,Y,Z:(X-x)**2+(Y-y)**2+(Z-z)**2<=(r+.5)**2)
def weed(b,x,y,z,L,m='kelp',sd=1,w=3):   # one long leaf hung up to dry
    for k in range(L): s=round(1.1*np.sin(k*.17+sd));ww=w-(k>L-6)*2-(k<2)*2+(k%7<3)*1;b.put(x+s-ww//2,x+s-ww//2+ww,y-1,y+1,z-k-1,z-k,m,int(1-(k%6==0)*1-(k>L*.6)*1+(sd%3==0)*1))
def lifebuoy(b,x,y,z,r=8): b.put(x-r,x+r+1,y-3,y,z-r,z+r+1,lambda X,Y,Z:np.where((np.floor((np.arctan2(Z-z,X-x)/6.2832+.5)*8).astype(int))%2,M['red'],M['white']),lambda X,Y,Z:(Z>z+2)*1-(Z<z-4)*1,lambda X,Y,Z:((X-x)**2+(Z-z)**2<=r*r+1)&((X-x)**2+(Z-z)**2>=(r-3.6)**2))
def port(b,x,y,z,r=8,lit=1):   # a round window
    b.put(x-r-2,x+r+3,y-3,y+1,z-r-2,z+r+3,'gold',lambda X,Y,Z:(Z>z+3)*1-(Z<z-4)*1,lambda X,Y,Z:(X-x)**2+(Z-z)**2<=(r+2)**2+1);b.put(x-r,x+r+1,y-4,y-2,z-r,z+r+1,'lit',lambda X,Y,Z:((X-Z*.6)%13<3)*1,lambda X,Y,Z:(X-x)**2+(Z-z)**2<=r*r+1);b.put(x-r,x+r+1,y-5,y-3,z,z+1,'gold');b.put(x,x+1,y-5,y-3,z-r,z+r+1,'gold');b.lights.append((x,y,z,'w'))
HL=300
def hw(X,Z=30,D=30):   # half as wide as the boat is, there
    X=np.asarray(X,float);f=np.where(X<205,45-5*np.clip((40-X)/40,0,1)**2,45*np.sqrt(np.clip(1-((X-205)/96.)**2,0,1)));return f*(.80+.20*np.clip(np.asarray(Z)/D,0,1))
sheer=lambda X:26+13*np.clip((np.asarray(X,float)-150)/150,0,1)**1.7+5*np.clip((60-np.asarray(X,float))/60,0,1)**2
def boat(b):
    yc=48
    def m_(X,Y,Z): s=sheer(X);return np.where(Z<7,M['hull2'],np.where((Z>=s-9)&(Z<s-4),M['white'],np.where(Z>=s-4,M['wood'],M['hull'])))
    def t_(X,Y,Z): s=np.floor(sheer(X));r=(Z-(s-9))//6;return np.where(Z>=s-4,(Z>=s-1)*1-(X%37==0)*2,np.where(Z>=s-9,(X%53<1)*-2,rt((X+r*29)//44,r,3)-(((Z-(s-9))%6)==0)*2-((X+r*29)%44==0)*1-(h2(X//5,Z//2,9)<.05)*2))
    b.put(-2,HL+2,0,yc*2,0,44,m_,t_,lambda X,Y,Z:(np.abs(Y-yc)<=hw(X,Z,sheer(X)))&(Z<sheer(X))&(X>=0))
    b.put(4,HL-6,0,yc*2,22,44,0,0,lambda X,Y,Z:(np.abs(Y-yc)<=hw(X,30)-4)&(Z>=sheer(X)-9)&(X<290))   # hollow, then a floor
    b.put(4,HL-6,0,yc*2,14,40,'deck',lambda X,Y,Z:rt((X+(Y//7)*17)//46,Y//7,2)-(Y%7==0)*2-((X+(Y//7)*17)%46==0)*1,lambda X,Y,Z:(np.abs(Y-yc)<=hw(X,30)-3)&(Z<sheer(X)-9)&(X<290))
    b.put(HL-14,HL+10,yc-2,yc+3,4,50,'wood2',lambda X,Y,Z:(X>HL)*1,lambda X,Y,Z:np.abs(X-(HL-6+Z*.16))<4)   # the nose
    F=17
    # the cabin
    x0,x1,y0,y1=62,196,22,78;b.put(x0,x1,y0+5,y1,F,F+60,'dark');b.wall(x0,x1,y0,F,F+18,planks('hull',6,sd=4),5);b.wall(x0,x1,y0,F+18,F+60,planks('cream2',7,sd=1),5);b.put(x0-1,x1+1,y0-2,y0+1,F+17,F+20,'white',1)
    for x in (x0-1,x1-4): b.put(x,x+5,y0-3,y0+1,F,F+60,'white',lambda X,Y,Z,x=x:(X==x)*1-(X==x+4)*1)
    door(b,116,140,y0,F,F+47,'teal2','white',arch=8);window(b,74,98,y0,F+25,F+46,'white','teal',cols=2,rows=2,sw=8,box='pink');port(b,170,y0,F+37,9)
    lantern(b,107,y0-6,F+56,4,r=58);lifebuoy(b,150,y0-2,F+33,6)
    roof(b,x0-10,x1+10,y0-14,y1+10,F+56,34,tile_shake('mustard','mustard2'),ry=52,trim='white',cap='wood',scal=0,p=.92)
    for X0,Z0,mm in ((86,.35,'zinc'),(150,.2,'red')):   # two patches, nobody had the right shingles
        b.hf(X0,X0+24,18,34,lambda X,Y:(F+56+34*np.clip((Y-(y0-14)+.5)/(52-(y0-14)),0,1)**.92+4,M[mm],(X%8<3)*1-(X%8==6)*1-((X==X0)|(Y==18))*1,True),3)
    # the wheelhouse on top
    wx0,wx1,wy0,wy1,Q=140,196,34,72,F+80;b.put(wx0,wx1,wy0+4,wy1,Q-18,Q+34,'dark');b.wall(wx0,wx1,wy0,Q-20,Q+10,planks('teal',6,sd=7),5);b.wall(wx0,wx1,wy0,Q+10,Q+34,planks('white',7,sd=8),5)
    b.put(wx0+4,wx1-4,wy0-2,wy0+3,Q+12,Q+29,'wood2',lambda X,Y,Z:(Z>Q+26)*1)
    for i in range(3): xx=wx0+6+i*15;b.put(xx,xx+14,wy0-3,wy0+2,Q+14,Q+27,'lit',lambda X,Y,Z:((X-Z*.6)%13<3)*1-(Z>Q+24)*1);b.lights.append((xx+7,wy0,Q+20,'w'))
    b.put(wx0-1,wx0+4,wy0-2,wy0+1,Q-20,Q+34,'white',lambda X,Y,Z:(X==wx0-1)*1);b.put(wx1-4,wx1+1,wy0-2,wy0+1,Q-20,Q+34,'white',-1)
    b.put(wx0-8,wx1+8,wy0-10,wy1+6,Q+33,Q+38,'teal2',lambda X,Y,Z:(Z==Q+37)*(1+(X%12<2)*-2)-(Z==Q+33)*1);b.put(wx0-8,wx1+8,wy0-11,wy0-8,Q+32,Q+38,'white',lambda X,Y,Z:(Z==Q+37)*1)
    # mast, radar, flag, horn, chimney
    b.put(176,179,50,53,Q+38,Q+74,'white',lambda X,Y,Z:(X==176)*1-(X==178)*1);b.put(164,191,50,53,Q+56,Q+59,'white',1);b.cyl(168,48,Q+38,Q+42,3,'white',1);b.put(157,180,45,52,Q+43,Q+47,'red',lambda X,Y,Z:(Z>Q+45)*1);b.ball(177,51,Q+76,2,2,2,'eye',2);b.lights.append((177,48,Q+76,46))
    for i in range(22): z=Q+66+round(1.6*np.sin(i*.45));b.put(180+i,181+i,51,52,z-(11-i//5),z,'float' if i%99<99 else 'white',int(np.sin(i*.45)*1.4))
    tube(b,(82,62,F+80),(82,62,F+108),4,'iron',0);b.cyl(82,62,F+108,F+111,7,'iron',1);b.cyl(82,62,F+113,F+115,6,'iron',1);b.cyl(82,62,F+110,F+114,2,'iron');b.smoke.append((82,62,F+118))
    # stern: an old rowing boat, upside down, is the roof of the work corner
    for x,y in ((6,14),(50,14),(6,80),(50,80)): post(b,x,y,F,F+44,'wood',4,foot=None,cap=0)
    def up(X,Y): u=(X-29)/38.;v=(Y-47)/(40*np.sqrt(np.clip(1-np.abs(u)**2.4,0,1))+.01);q=np.clip(1-v*v,0,1)**.5;r=np.floor(np.abs(v)*5);return F+43+24*q*np.clip(1-np.abs(u)**3.2,0,1)**.5,np.where(np.abs(v)>.80,M['white'],np.where(np.abs(v)>.62,M['red'],M['bslate'])),(np.abs(v)*5%1<.18)*-2+rt((X+r*13)//21,r,5)+(np.abs(v)<.12)*1,(np.abs(u)<1)&(np.abs(v)<=1)
    X,Y=np.mgrid[-10:69,4:92];zt,mm,tt,ok=up(X,Y);zt=np.round(zt).astype(int)
    for z in range(F+40,F+70): 
        q=ok&(z<=zt)
        if q.any(): a_,c_=np.nonzero(q);k=(zt[q]-z)>8;b.m[X[q]+vx.MX,Y[q]+vx.MY,z]=np.where((z<F+46),M['white'],mm[q]);b.t[X[q]+vx.MX,Y[q]+vx.MY,z]=np.where(z<F+46,(z==F+45)*1-(z==F+40)*2,tt[q])
    b.put(-6,64,45,50,F+66,F+70,'wood',lambda X,Y,Z:(Z==F+69)*1,lambda X,Y,Z:np.abs(X-29)<33)
    crate(b,10,30,F,20,14,12,'pale','shell2',3);crate(b,31,34,F,18,12,11,'wood','mus2',5);crate(b,14,46,F+0,20,12,22,'pale','red',7);lantern(b,29,16,F+42,3,r=54)
    # bow: mast, laundry, pots, barrel, net, anchor
    b.put(252,256,46,50,F+4,F+84,'wood',lambda X,Y,Z:(X==252)*1-(X==255)*1-(Z%17==0)*1);b.ball(254,48,F+86,3,3,3,'gold',1);ln(b,(198,40,F+80),(253,47,F+78),0,'rope',1,sag=5)
    for x,w,h,m,k in ((204,11,15,'red',0),(217,9,18,'denim',1),(228,12,13,'white',0),(242,8,12,'mustard',0)):
        for i in range(w): zt=F+75-round(5*4*((x+i-198)/55)*(1-(x+i-198)/55));b.put(x+i,x+i+1,43,45,zt-h+round(np.sin(i*.8)),zt,m,int((i%5==0)*-1+(i<2)*1),(lambda X,Y,Z,zt=zt,i=i,w=w:~((np.abs(i-w/2+.5)<1.2)&(Z<zt-9))) if k else None)
    ln(b,(254,48,F+82),(299,48,48),0,'rope',0);bulbs(b,(255,44,F+60),(198,24,F+58),7,6)
    barrel(b,214,58,F+1,8,22,top='blue');pot(b,206,20,F,5,8,'clay','orange',7,10,seed=4);pot(b,224,24,F,6,9,'teal2',None,8,11,g='greenl',seed=6);pot(b,53,20,F,4,7,'clay','banana',6,8,seed=9);coil(b,240,30,F+2,7,3);crate(b,262,40,F+8,18,16,10,'pale','kelp2',2)
    for x in (22,96,160,222): tyre(b,x,yc-round(float(hw(x,14,30)))+0,15,8)
    b.put(268,284,0,40,0,40,'net',lambda X,Y,Z:((X+Z)%4==0)*2-1,lambda X,Y,Z:(np.abs((yc-Y)-hw(X,Z,sheer(X))-1)<1.2)&(Z<sheer(X)-1)&(Z>sheer(X)-22+((X*3)%7))&(((X+Z)%4==0)|((X-Z)%4==0)))
    ln(b,(292,38,40),(296,24,16),0,'iron',1,ev=2);b.put(290,303,22,25,8,11,'iron',1,lambda X,Y,Z:np.abs(Z-9-(np.abs(X-296)*.5))<1.6);b.put(295,298,22,25,8,20,'iron',1)
    # a sign with a fish on the cabin and a fish on the roof ridge that turns with the wind
    b.put(103,133,51,53,F+94,F+96,'iron',0) if 0 else None
    tube(b,(112,52,F+90),(112,52,F+104),1,'iron',1);b.put(98,128,51,53,F+100,F+114,'gold',lambda X,Y,Z:(Z>F+108)*1-(Z<F+104)*1,lambda X,Y,Z:(((X-109)/9.)**2+((Z-F-107)/4.6)**2<=1)|((X>116)&(X<124)&(np.abs(Z-F-107)<=(X-116)*.75)));b.put(103,105,50,51,F+108,F+110,'ink')
def kitty(b,x,y,z):   # a cat that sits and waits for fish
    b.ball(x,y+2,z+5,5,4,5,'orange',0,lambda X,Y,Z:(X<x-2)*1-(X>x+2)*1-(Z%4==0)*1);b.ball(x,y-2,z+5,2,2,4,'cream',1);b.ball(x,y-1,z+13,5,4,4,'orange',0,lambda X,Y,Z:(Z>z+14)*1-(X>x+3)*1);b.ball(x,y-4,z+11,2,1,1,'cream',1)
    for q in (-4,3): b.put(x+q,x+q+2,y-2,y+1,z+16,z+20,'orange',(q<0)*1);b.put(x+q+(q<0)*1,x+q+1+(q<0)*1,y-3,y-2,z+16,z+18,'pink')
    for q in (-3,2): b.put(x+q,x+q+2,y-6,y-4,z+13,z+15,'ink')
    b.put(x,x+1,y-6,y-5,z+12,z+13,'pink')
    for k in range(10): b.ball(x+5+round(3*np.sin(k*.3)),y+3,z+1+k,1,1,1,'orange',int(k%3==0)*-1)
def yard(b):   # the floating yard: planks on drums
    def pad(x0,x1,y0,y1,z=11,sd=0,al=0):
        w=(lambda X,Y,Z:rt((Y+(X//8)*17)//46,X//8,sd)-(X%8==0)*2-((Y+(X//8)*17)%46==0)*2) if al else plk(46,8,sd)
        b.put(x0,x1,y0,y1,z-4,z,'deck',w);b.put(x0,x1,y0-1,y0+2,z-6,z,'deck2',lambda X,Y,Z:(Z==z-1)*2-(Z<z-4)*1-(X%46==0)*2)
        for x in range(x0+10,x1-6,30): b.put(x-8,x+9,y0+3,y1-3,-8,z-4,'blue',lambda X,Y,Z:(X<x-3)*1-(X>x+4)*1+(Z>4)*1,lambda X,Y,Z,x=x:(X-x)**2+(Z-0)**2<=64)
    def bol(x,y): b.cyl(x,y,11,22,3,'wood2',lambda X,Y,Z:(X<x)*1);b.cyl(x,y,19,22,4,'white',1);b.put(x-4,x+5,y-4,y+5,13,16,'rope',lambda X,Y,Z:((X+Y)%3==0)*-1+1,lambda X,Y,Z:(X-x)**2+(Y-y)**2<=18)
    pad(0,430,0,54,sd=1);pad(250,430,54,176,sd=2);pad(66,112,-150,0,sd=3,al=1)
    for x,y in ((4,6),(150,5),(246,5),(425,5),(68,-144),(108,-144),(426,170),(68,-70)): bol(x,y)
    # the drying rack: two rows of poles, full of seaweed
    for yy,mm,sd in ((150,('nori','nori2','nori'),1),(112,('kelp','kelp2','kelp3'),2)):
        for x in (262,316,370): post(b,x,yy,11,72,'wood',4,foot=None,cap=0)
        for z in (68,):
            b.put(256,382,yy,yy+3,z,z+3,'bam',lambda X,Y,Z:(X%19==0)*-2+(Z==z+2)*1);R=np.random.default_rng(sd)
            for i,x in enumerate(range(264,378,6)): 
                if abs(x-318)<3: continue
                weed(b,x,yy-2,z+1,int(30+R.integers(0,14)),mm[int(R.integers(0,3))],sd*7+i,5)
    # the crane, lifting a string of oyster baskets
    b.cyl(408,34,11,16,10,'iron',lambda X,Y,Z:(X<404)*1-(X>412)*1);b.put(405,412,31,38,16,92,'mustard',lambda X,Y,Z:(X==405)*1-(X>=410)*1-(Z%24==0)*2);tube(b,(408,34,88),(472,10,116),3,'mustard',0,.5);ln(b,(408,34,92),(440,22,112),1,'iron',1);ln(b,(408,34,40),(438,22,99),2,'mustard2',0)
    ln(b,(472,10,113),(472,10,72),0,'iron',1);b.ball(472,10,72,2,2,2,'iron',1)
    for i in range(4): z=66-i*13;b.cyl(472,10,z,z+2,10,'net',2);b.cyl(472,10,z-9,z,9,'net',lambda X,Y,Z:((X+Z)%4==0)*2-1);b.put(463,482,0,10,z-8,z-3,'shell',lambda X,Y,Z:rt(X//3,Z//2,i,.35,.6),lambda X,Y,Z:((X-472)**2+(Y-10)**2<=100)&((X-472)**2+(Y-10)**2>=60)&(h2(X//3,Z//3,i)<.62))
    b.cyl(400,20,30,34,5,'iron',1);b.put(394,396,16,24,28,42,'red',1)
    # the sorting table under an umbrella
    b.put(300,356,66,92,27,30,'pale',plk(28,7,5));[b.put(x,x+3,y,y+3,11,27,'wood2',-1) for x in (302,351) for y in (68,88)]
    for x,m in ((303,'shell'),(321,'mus2'),(339,'shell2')): b.put(x,x+15,69,89,30,33,'wood',lambda X,Y,Z:1);R=np.random.default_rng(x);[b.ball(int(x+3+R.random()*10),int(72+R.random()*14),34+int(R.random()*2),2,2,1,m,int(R.random()*3)) for _ in range(22)]
    # stacks of cages, floats, ropes, baskets, crates
    for i,(x,y,z) in enumerate(((186,28,11),(214,28,11),(200,29,23),(230,34,11),(186,28,23) if 0 else (214,28,23))): cage(b,x,y,z,26,18,12,sd=i,inn=('shell','shell2','mus2')[i%3])
    R=np.random.default_rng(6)
    for i,(x,y,z) in enumerate(((274,20,17),(288,18,17),(281,29,17),(281,20,27),(296,28,17),(266,30,17))): bob(b,x,y,z,6,('float','float2','float','red','float2','float')[i],('float2','float','float2','white','red','float2')[i])
    coil(b,318,22,11,8,4);coil(b,334,30,11,6,3,'denim');basket(b,352,24,11,9,'kelp',4,9);basket(b,372,30,11,8,'nori2',5,9);crate(b,268,72,11,22,15,12,'pale','float',3) if 0 else None
    sack(b,284,74,11);sack(b,268,80,11,'sack');barrel(b,372,72,11,7,18,top='teal');barrel(b,388,80,11,7,18,'teal2',top='teal')
    crate(b,24,30,11,24,16,13,'pale','shell2',11);crate(b,50,32,11,22,15,12,'wood','mus2',12);b.put(26,46,20,30,11,12,'net',lambda X,Y,Z:((X+Y)%3==0)*2)
    for x,y in ((140,46),(424,96)): b.put(x,x+4,y,y+4,11,62,'white',lambda X,Y,Z,x=x:(X==x)*1-(X==x+3)*1);b.put(x-1,x+5,y-1,y+5,11,16,'iron');lantern(b,x+2,y+1,70,0,'iron',1,r=84);b.put(x,x+4,y,y+4,62,64,'iron',1)
    kitty(b,128,16,11);b.put(80,100,-116,-100,11,12,'net',lambda X,Y,Z:((X+Y)%3==0)*2-1);basket(b,76,-40,11,7,'mus2',8,8);coil(b,102,-24,11,6,3)
    for k in range(27): b.put(78,97,50+k,51+k,round(11+k*1.1)-3,round(11+k*1.1),'pale',lambda X,Y,Z,k=k:(k%6==0)*2-(k%6==1)*2+(X==78)*1-(X==96)*1)   # the plank up to the boat
    ln(b,(4,8,20),(24,84,36),1,'rope',1,sag=5,ev=3);ln(b,(150,8,20),(170,84,44),1,'rope',1,sag=6,ev=3);b.ball(332,78,11,1,1,1,'iron');umbrella(b,328,96,62,34,'float2','float',8)
def pen(b):   # a round fish pen
    x,y,r=90,0,78
    for rr,z,m in ((r,3,'tyre'),(r-9,3,'tyre')): b.put(x-r-6,x+r+7,y-r-6,y+r+7,-1,8,m,lambda X,Y,Z:(Z>5)*1-(Z<2)*1+((np.floor(np.arctan2(Y-y,X-x)*9)%2==0)&(Z>5))*1,lambda X,Y,Z,rr=rr,z=z:(np.sqrt((X-x)**2+(Y-y)**2)-rr)**2+(Z-z)**2<=17)
    n=14
    for i in range(n):
        a=(i+.5)/n*6.2832;px,py=x+np.cos(a)*(r-4),y+np.sin(a)*(r-4);ln(b,(px,py,5),(px,py,28),2,'float',1-(i%2));c=a+6.2832/n;qx,qy=x+np.cos(c)*(r-4),y+np.sin(c)*(r-4)
        for z in (16,27): ln(b,(px,py,z),(qx,qy,z),1,'float2',1)
        for k in range(0,14): t=k/14;ux,uy=px+(qx-px)*t,py+(qy-py)*t;ln(b,(ux,uy,26),(ux,uy,7),0,'net',(k%2),0) if k%3==0 else None
def skiff(b):
    y=0;L=104;W=lambda X:np.where(X<66,20,20*np.sqrt(np.clip(1-((X-66)/40.)**2,0,1)));S=lambda X:15+6*np.clip((X-50)/54,0,1)**2
    b.put(0,L+2,-22,23,0,24,lambda X,Y,Z:np.where(Z>=S(X)-3,M['wood'],np.where(Z>=S(X)-7,M['teal'],M['white'])),lambda X,Y,Z:(Z>=S(X)-1)*1-(Z<4)*1-(X%33==0)*1,lambda X,Y,Z:(np.abs(Y)<=W(X)*(.8+.2*Z/18))&(Z<S(X)))
    b.put(4,L-6,-22,23,7,24,0,0,lambda X,Y,Z:np.abs(Y)<=W(X)-3);b.put(4,L-6,-22,23,5,7,'deck',plk(30,6,3),lambda X,Y,Z:np.abs(Y)<=W(X)-3)
    b.put(58,63,-18,19,12,15,'wood',1);R=np.random.default_rng(3)
    for i in range(46): b.ball(int(68+R.random()*22),int(-10+R.random()*20),int(8+R.random()*9),3,3,2,('kelp','kelp2','kelp3')[i%3],int(R.random()*3)-1)
    b.put(-9,3,-5,6,8,27,'iron',lambda X,Y,Z:(X<-5)*1+(Z>24)*1);b.put(-10,4,-6,7,18,28,'red',lambda X,Y,Z:(Z>25)*1-(X>0)*1);b.put(-5,-2,-2,2,-4,8,'iron')
def bell(b):   # a red buoy with a bell in a cage
    x=40;b.put(x-22,x+23,-22,23,0,14,'red',lambda X,Y,Z:(Z>11)*1-(Z<3)*1+(X<x-8)*1-(X>x+10)*1,lambda X,Y,Z:(X-x)**2+Y*Y<=21**2);b.put(x-22,x+23,-22,23,5,9,'white',lambda X,Y,Z:(X<x-8)*1-(X>x+10)*1,lambda X,Y,Z:((X-x)**2+Y*Y<=22**2)&((X-x)**2+Y*Y>=19**2))
    for sx,sy in ((-1,-1),(1,-1),(-1,1),(1,1)): ln(b,(x+sx*15,sy*13,14),(x+sx*5,sy*4,56),2,'red',(sx<0)*1)
    for z,w in ((26,13),(42,9)): b.put(x-w,x+w+1,-w+2,w-1,z,z+2,'red',1,lambda X,Y,Z,w=w:(np.abs(X-x)>=w-2)|(np.abs(Y)>=w-4))
    b.cyl(x,0,56,59,8,'red',1);b.cyl(x,0,59,66,4,'eye',2);b.cyl(x,0,66,69,5,'red',1);b.lights.append((x,-3,62,60));b.ball(x,0,36,5,5,5,'gold',None,round_('gold',x,36,5));b.cyl(x,0,28,33,7,'gold',lambda X,Y,Z:(X<x-2)*1-(X>x+3)*1)
def rig(b):   # the oil rig, small: it stands far away
    def leg(x,y): b.put(x,x+9,y,y+9,0,64,'rigy',lambda X,Y,Z:(X<x+3)*1-(X>x+6)*1-(Z<8)*2)
    L=[(18,8),(130,8),(18,60),(130,60),(74,8)]
    for x,y in L: leg(x,y)
    for a,c in ((22,78),(78,134)):
        for s in (0,1): ln(b,(a,10,8 if s else 58),(c,10,58 if s else 8),2,'rigy',0)
    for z in (30,): b.put(18,139,9,14,z,z+4,'rigy',1)
    b.put(2,156,-4,76,62,70,'rigd',lambda X,Y,Z:(Z==69)*1-(X%13==0)*1);b.put(2,156,-5,-3,66,72,'rigy',1)
    b.put(10,60,8,64,70,96,'rigg',lambda X,Y,Z:((X-10)%9==0)*-1+(Z==95)*1);b.put(12,58,6,8,76,80,'lit',lambda X,Y,Z:(X%6<4)*1,lambda X,Y,Z:X%6<4);b.put(12,58,6,8,86,90,'lit',1,lambda X,Y,Z:X%6<4)
    b.put(8,64,4,68,96,99,'rigr',lambda X,Y,Z:(Z==98)*1);b.cyl(26,34,99,103,24,'rigg',lambda X,Y,Z:np.where(((X-26)**2+(Y-34)**2<200)&((X-26)**2+(Y-34)**2>120),2,0));b.lights.append((36,0,80,60))
    b.put(104,150,14,60,70,86,'teal2',lambda X,Y,Z:((X-104)%11==0)*-1+(Z==85)*1);b.put(112,142,20,50,86,94,'rigr',lambda X,Y,Z:(Z==93)*1);b.cyl(98,20,70,90,6,'white',lambda X,Y,Z:(X<96)*1-(X>101)*1)
    # the drilling tower
    x,y=82,40
    for i in range(96):
        w=15-i*.115
        for sx in (-1,1): 
            for sy in (-1,1): b.put(round(x+sx*w)-1,round(x+sx*w)+1,round(y+sy*w)-1,round(y+sy*w)+1,86+i,87+i,'rigr' if (i//16)%2 else 'white',(sx<0)*1)
        if i%16==0: b.put(round(x-w),round(x+w)+1,round(y-w)-1,round(y-w)+1,86+i,88+i,'rigr' if (i//16)%2 else 'white',1)
        k=(i%16)/16*2*w;[b.put(round(x+s*(k-w)),round(x+s*(k-w))+1,round(y-w)-1,round(y-w),86+i,87+i,'rigg',1) for s in (-1,1)]
    b.put(66,99,24,57,70,86,'rigd',lambda X,Y,Z:(X%8==0)*-1+(Z==85)*1);b.put(76,89,34,47,180,186,'rigy',1);b.ball(82,38,190,2,2,2,'eye',2);b.lights.append((82,36,190,40))
    # the crane and the arm with the flame
    b.put(118,123,30,35,94,124,'rigy',lambda X,Y,Z:(X<120)*1);tube(b,(120,32,122),(84,20,150),1.4,'rigy',1) if 0 else tube(b,(120,32,122),(156,16,146),1.4,'rigy',1);ln(b,(156,16,145),(156,16,112),0,'rigd')
    tube(b,(150,40,72),(202,36,122),2,'rigg',1);ln(b,(150,40,84),(202,36,124),1,'rigg',0);b.cyl(203,36,120,128,3,'rigd',1);b.lights.append((203,30,138,120))
def spec(k): return {'boat':(boat,(420,170,220,30),224),'yard':(yard,(560,410,150,190),160),'pen':(pen,(260,200,60,100),90),'skiff':(skiff,(190,90,60,44),70),'bell':(bell,(130,80,90,40),100),'rig':(rig,(300,130,230,30),236)}[k]
def build(k):
    f,s,foot=spec(k);size(*s);b=B();f(b);H=foot+{'yard':100,'pen':52,'skiff':24,'bell':24,'boat':16,'rig':16}[k];shoot(b,k,'sea/m/',foot,H);return b
if __name__=='__main__':
    for k in sys.argv[1:]: build(k);print(k,'ok')
