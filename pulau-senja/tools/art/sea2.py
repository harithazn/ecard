# the sea in winter and the rig, at their true size, into p3/: python sea2.py [names]. A grown-up is 76 dots tall
import sys;import big,props,farm,farm2,things2;from props import *;from things2 import *;from big import *;from vx import *;from big import B,at,ONE,Id
shoot=big.shoot
for n,h,k in [('berg','eaf8ff',dict(dark=(60,110,180),d=.55,l=.2)),('bergs','a4dcf2',dict(dark=(40,90,170))),('bergd','58b0dc',dict(dark=(30,80,160))),('snowc','f4faff',dict(dark=(90,120,190),d=.4,l=.2)),('rigy','f2b02c',{}),('rigr','d8482e',{}),('rigw','eceae4',{}),('rigb','2e6e9e',{}),('rigd','4a5462',{}),('rigg','8a96a2',{}),('kelpa','4e7a34',{}),('kelpb','2f5a30',{}),('kelpr','a8443c',{}),('flameo','ff9a2c',dict(glow=1)),('flamey','ffe87a',dict(glow=1)),('ropey','d8b878',{})]:
    if n not in M: M[n]=mat(n,h,**k)
F={}
def add(k):
    def d(f): F[k]=f;return f
    return d
def berg(b,x0,y0,peaks,w,d,sd):   # an iceberg is a few flat cuts: every place is as high as the lowest cut above it
    R=np.random.default_rng(sd)
    P=[]
    for px,py,h in peaks:
        n=5+int(R.integers(0,3));a=R.random()*6.28
        P.append((px,py,h,[(np.cos(a+i*6.283/n+R.random()*.5),np.sin(a+i*6.283/n+R.random()*.5),.7+R.random()*1.1) for i in range(n)]))
    def fn(X,Y):
        best=np.full(np.broadcast(X,Y).shape,-9.);tone=best*0;
        for px,py,h,cuts in P:
            z=np.full(best.shape,h*1.);t=np.full(best.shape,1.)
            for cx,cy,s in cuts:
                q=h+4-((X-px)*cx+(Y-py)*cy*1.3)*s*h/w*1.5;t=np.where(q<z,np.round(-cx*1.6+cy*.4-.2),t);z=np.minimum(z,q)
            tone=np.where(z>best,t,tone);best=np.maximum(best,z)
        ok=best>2;m=np.where(best>14,M['berg'],np.where(best>6,M['bergs'],M['bergd']));return best,m,(tone+(h2(X//5,Y//4,sd)>.86)*1).astype(int),ok
    b.hf(x0,x0+w*2,y0-d,y0+d,fn,60)
    [b.put(x0+w+int(np.cos(a)*w*.92)-5,x0+w+int(np.cos(a)*w*.92)+6,y0+int(np.sin(a)*d*.8)-1,y0+int(np.sin(a)*d*.8)+2,0,1,'white',1) for a in np.arange(3.3,6.1,.45)]
add('berg0')(lambda b:berg(b,58,0,[(94,0,52),(118,6,34),(76,-4,22)],42,24,5))
add('berg1')(lambda b:berg(b,74,0,[(98,0,30),(112,3,22)],27,16,9))
add('berg2')(lambda b:berg(b,38,0,[(72,2,38),(108,0,74),(138,4,30)],64,32,14))
def srock(k):
    def f(b):
        rock(b,100,0,17+k*3,12,18+k*6,6+k,'basalt2',.3);rock(b,82+k*36,-5,9,7,9,3+k,'basalt2',.4)
        for x,y,z,r in ((100,2,17+k*6,15),(82+k*36,-3,8,8)): b.ball(x,y,z,r,8,4+k,'snowc',0,lambda X,Y,Z,x=x,r=r:(X<x-r*.3)*1-(X>x+r*.5)*1)
    return f
add('snowrock0')(srock(0));add('snowrock1')(srock(1))
@add('kelp')
def kelp(b):   # a rope between two floats; what grows on it lies on the water
    for i in range(36,166): z=3+abs(np.sin(i*.09))*1.6;b.put(i,i+1,0,2,int(z),int(z)+2,'ropey',(i%4<2)*1)
    R=np.random.default_rng(4)
    for i in range(22):
        x=int(42+i*5.5)+int(R.integers(-2,3));m=('kelpa','kelpb','kelpa','kelpr')[int(R.integers(0,4))];L=int(R.integers(16,34));s=R.random()*6
        for j in range(L): b.put(int(x+np.sin(j*.35+s)*3.4)-3,int(x+np.sin(j*.35+s)*3.4)+3-(j>L-6)*2,-3-j,-2-j,0,3,m,int((j%5<2)*1-(j>L-4)*1))
    for x,m in ((36,'orange'),(80,'white'),(122,'white'),(164,'orange')): b.ball(x,0,6,7 if m=='orange' else 5,6,7 if m=='orange' else 5,m,None,round_(m,x,6,6))
@add('wreck')
def wreck(b):   # Captain Bala's boat after the wind, on its side on two logs
    for y in (-12,14): b.put(22,182,y,y+7,0,8,'log',lambda X,Y,Z:rt(X//9,Z//3,4)-(Z<2)*1)
    def hull_(X,Y):
        t=np.abs(X-102)/82.;w=30*np.clip(1-t**2.4,0,1)**.7;e=np.abs(Y-2)/np.maximum(w,.1);z=8+40*np.sqrt(np.clip(1-e**2,0,1))*(1-t**4*.5);return z,np.where((z//7).astype(int)%5==4,M['white'],M['red2']),((z//5).astype(int)%2==0)*-1+(Y<-10)*0+(X<60)*1,e<1
    b.hf(18,186,-30,34,hull_,40);b.put(24,180,0,4,46,50,'white',1,lambda X,Y,Z:Z<50-np.abs(X-102)/18)
    b.dig(116,146,-32,-4,14,40,w=lambda X,Y,Z:((X-131)/15.)**2+((Z-27)/12.)**2+(h2(X//3,Z//3,3)-.5)*.5<1);b.put(112,150,-6,-4,12,42,'dark')
    for q,(x,z) in enumerate(((112,36),(140,18))): b.put(x-8,x+14,-30,-27,z,z+5,'pale',1)
    for i,(x,y,m) in enumerate(((60,-34,'red2'),(150,-36,'white'),(84,-38,'pale'))): b.put(x,x+26,y,y+4,0,3,m,1)
    b.put(38,56,-40,-28,0,9,'wood',lambda X,Y,Z:(Z>7)*1);b.put(46,48,-34,-32,9,17,'steel',1);b.ball(170,-34,3,6,4,3,'ropey',0,lambda X,Y,Z:((X+Z)%3==0)*-1)
@add('rigtower')
def rigtower(b):   # the drill: four legs that lean together, and a small yellow engine house
    for x,y in ((40,-26),(150,-26),(40,26),(150,26)): b.put(x-5,x+7,y-5,y+7,0,10,'rigd',1)
    H=196
    def P(s,z): t=z/H;return 96+s*(54-42*t)
    for y in (24,-24):
        for s in (-1,1):
            for z in range(6,H,1): x=P(s,z);yy=int(y*(1-z/H*.72));b.put(int(x)-3,int(x)+3,yy-2,yy+3,z,z+1,'rigw' if (z//22)%2 else 'rigr',1 if s<0 else -1)
        for i in range(7):
            z0,z1=8+i*26,34+i*26;y0=int(y*(1-z0/H*.72));tube(b,(P(-1,z0),y0,z0),(P(1,z1),y0,z1),1.3,'rigg');tube(b,(P(1,z0),y0,z0),(P(-1,z1),y0,z1),1.3,'rigg',-1);b.put(int(P(-1,z1)),int(P(1,z1)),y0-1,y0+2,z1,z1+3,'rigg',1)
    b.put(80,113,-12,14,H,H+7,'rigy',lambda X,Y,Z:((X//5)%2)*-2);b.cyl(96,0,H+7,H+22,2,'rigr');b.ball(96,0,H+24,3,3,3,'lit',1);b.lights.append((96,-6,H+22,70))
    b.cyl(96,0,0,H,2,'steel',lambda X,Y,Z:(X<96)*1-(Z%24<2)*2);b.put(86,107,-6,8,96,114,'rigy',lambda X,Y,Z:(Z>110)*1-(X>103)*1);tube(b,(96,0,120),(96,0,H),.8,'dark')
    b.put(112,176,-40,-8,6,44,'rigy',lambda X,Y,Z:(X<115)*1-(X>172)*1+(Z>41)*1-((X-112)%16==0)*1);b.put(120,140,-43,-39,22,36,'lit',0);b.put(148,166,-42,-39,8,38,'rigd',lambda X,Y,Z:(X<150)*1);b.put(108,180,-44,-4,44,49,'rigr',lambda X,Y,Z:(Z>47)*1);b.lights.append((130,-46,28,60))
    b.put(20,180,-46,-42,0,6,'rigy',lambda X,Y,Z:np.where(((X+Z)//7)%2,-6,1))
@add('rigflare')
def rigflare(b):
    b.put(90,112,-10,12,0,6,'rigd',1);tube(b,(101,0,6),(101,0,120),3,'rigg');[b.cyl(101,0,z,z+4,5,'rigr',1) for z in (30,64,98)];b.cyl(101,0,118,128,6,'rigd',1)
    b.ball(101,0,138,7,5,12,'flameo',1);b.ball(102,-3,134,4,3,8,'flamey',2);b.ball(105,0,152,3,3,8,'flameo',1);b.lights.append((101,-6,138,130))
@add('rigvalve')
def rigvalve(b):   # the big tap that never did any harm
    b.put(66,136,-10,12,0,6,'rigd',1);tube(b,(40,0,14),(162,0,14),9,'rigg',lambda X,Y,Z:(Z>18)*1-(Z<9)*1-(X%30<3)*2);b.cyl(101,0,14,40,6,'rigb',lambda X,Y,Z:(X<99)*1-(X>104)*1)
    for i in range(40): a=i/40*6.283;b.ball(101+np.cos(a)*20,-6,48+np.sin(a)*20,3,3,3,'rigr',int(1-(np.sin(a)<0)*1))
    for a in (0,1.047,2.094): tube(b,(101-np.cos(a)*18,-6,48-np.sin(a)*18),(101+np.cos(a)*18,-6,48+np.sin(a)*18),1.6,'rigr');
    b.ball(101,-8,48,5,4,5,'gold',1);b.put(56,76,-14,-12,18,30,'rigw',lambda X,Y,Z:np.where((Z%5==2)&(X>58)&(X<74),-4,1))
@add('rigcrane')
def rigcrane(b):
    b.put(78,122,-18,20,0,16,'rigd',lambda X,Y,Z:(Z>13)*2);b.put(82,118,-14,16,16,52,'rigy',lambda X,Y,Z:(X<85)*1-(X>114)*1);b.put(86,102,-17,-13,28,46,'lit',0);tube(b,(100,4,52),(180,4,132),3,'rigy',lambda X,Y,Z:((X//6)%2)*-2);tube(b,(100,4,64),(178,4,136),1.4,'rigy',1);tube(b,(100,4,52),(92,4,86),2,'rigy');tube(b,(92,4,86),(180,4,134),.7,'dark')
    tube(b,(180,4,132),(180,4,62),.7,'dark');b.put(175,186,0,9,54,62,'rigr',1);b.ball(180,3,50,4,2,4,'steel',1);b.lights.append((94,-18,36,56))
@add('tyrefender')
def tyrefender(b): [b.ball(60+i*40,0,8,11,4,11,'ink',0,lambda X,Y,Z,i=i:((X-60-i*40)**2+(Z-8)**2<26)*2) for i in range(3)]
def one(k):
    b=B();F[k](b);shoot(b,k,'p3/');return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=[k for k in (sys.argv[1:] or list(F)) if k in F]
    with Pool(4) as p: print(len(p.map(one,ks,1)))
