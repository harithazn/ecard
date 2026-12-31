# Gus & Son, and the place where lost things go, at their true size, into p3/: python tin2.py [names]. A grown-up is 76 dots tall
import sys;import big,props,farm,farm2,things2,bread2;from props import *;from things2 import *;from big import *;from vx import *;from big import B,at,ONE,Id;from bread2 import candle
shoot=big.shoot
for n,h,k in [('punt','2f7a6c',{}),('punt2','225a54',{}),('awn','f4e8cc',{}),('awn2','e0a03c',{}),('brass','e0a83a',dict(d=.8,l=.6)),('brass2','a8722a',{}),('bark','6a5470',{}),('bark2','4e3c58',{}),('sock1','e8684a',{}),('sock2','4aa0c0',{}),('sock3','f0c84a',{}),('sock4','8a6ac0',{}),('sock5','f4ecdc',{}),('case1','a8623a',{}),('case2','3f7a8a',{}),('case3','8a3a4a',{}),('dial','fff2d0',dict(glow=.35)),('jar','a8e4e0',dict(glow=.5)),('glowm','ffe27a',dict(glow=1.2,d=.3,l=.6)),('glowt','8af0e0',dict(glow=1.1,d=.3,l=.6)),('rope','d8bc88',{}),('tentc','fff0c8',dict(glow=.6))]:
    if n not in M: M[n]=mat(n,h,**k)
F={}
def add(k):
    def d(f): F[k]=f;return f
    return d
@add('ticketboat')
def ticketboat(b):   # flat, slow and very clean. One roof, one bench, one window for tickets
    x0,x1=24,176
    for z in range(4,24):
        k=(24-z)/20.;e=int(18*k**1.6);w=20-int(5*k);b.put(x0+e,x1-e,-w,w,z,z+1,'punt' if z<17 else 'awn' if z<20 else 'punt2',lambda X,Y,Z,e=e:(X<x0+e+7)*1-(X>x1-e-9)*1-((X-x0)%24==0)*(z<17)*2+(Z==16)*1)
    b.dig(x0+8,x1-8,-15,15,12,24);b.put(x0+8,x1-8,-15,15,11,13,'wood',lambda X,Y,Z:(X%9==0)*-2+rt(X//9,0,2));b.put(x0+3,x0+15,-14,14,20,25,'wood2',1);b.put(x1-15,x1-3,-14,14,20,25,'wood2',0)
    b.put(116,150,-6,8,13,24,'wood',lambda X,Y,Z:(Z>21)*1+(X<118)*1)                                            # the bench
    for x in (50,146):
        for y in (-14,12): b.put(x,x+4,y,y+4,12,76,'wood2',lambda X,Y,Z,x=x:(X==x)*1)
    b.put(54,92,-14,10,13,40,'punt2',lambda X,Y,Z:(X%8==0)*-2+(Z>37)*1);b.put(50,96,-18,12,40,44,'wood',lambda X,Y,Z:(Z>42)*1)     # the ticket window
    b.put(58,88,-16,-14,20,33,'awn',lambda X,Y,Z:np.where((Z>23)&(Z<30)&(X%5<3),-6,0)+(Z>31)*1);b.ball(86,-8,47,4,4,3,'brass',1);b.ball(86,-8,51,1,1,1,'brass',2);b.put(60,74,-12,-2,44,46,'awn',1);b.put(62,72,-10,-3,46,47,'cloth2',0)
    for i in range(18): z=74+int(13*np.sin(np.pi*(i+.5)/36));b.put(42,158,-22+i,22-i,z,z+2,lambda X,Y,Z:np.where(((X-42)//12)%2,M['awn'],M['awn2']),lambda X,Y,Z:((X-42)%12<2)*1-((X-42)%12>9)*1)
    [b.put(x,x+11,-24,-22,68+(i%2),76,'awn' if i%2 else 'awn2',lambda X,Y,Z,x=x:(X<x+3)*1) for i,x in enumerate(range(42,152,12))]
    b.put(154,157,-15,-12,60,76,'iron',0);lantern(b,155,-14,52) if 'lantern' in globals() else (b.ball(155,-14,56,4,4,6,'warm',2),b.lights.append((155,-18,56,60)));tube(b,(30,-20,22),(12,-26,4),1,'rope',0)
@add('bellpost')
def bellpost(b):
    b.cyl(100,0,0,74,3.4,'wood2',lambda X,Y,Z:(X<99)*1-(X>101)*1-(Z<8)*1);b.ball(100,0,2,9,6,4,'stone',None,lambda X,Y,Z:rt(X//5,Y//5,1));b.ball(92,-3,2,5,4,3,'stone2',1);b.cyl(100,0,74,78,5,'punt',1)
    b.put(100,124,-1,2,64,68,'wood2',lambda X,Y,Z:(Z>66)*1);tube(b,(102,0,54),(114,0,65),1.4,'wood2',0)
    b.cyl(117,0,46,60,7,'brass',lambda X,Y,Z:(X<114)*1-(X>120)*1+(Z<49)*1,lambda t:7*(1-.55*t**2.2));b.put(116,119,-1,2,60,65,'iron');b.ball(117,0,45,2,2,2,'iron',1);tube(b,(117,0,44),(117,0,32),1,'rope',1)
    b.put(76,102,-6,-3,36,58,'awn',lambda X,Y,Z:(Z>55)*1-(X>99)*1-(Z<38)*1+(X<78)*1);b.put(76,102,-7,-6,55,58,'punt',1)     # a board with a boat on it
    b.put(81,97,-7,-6,43,46,'punt2',0,lambda X,Y,Z:np.abs(X-88.5)<5+(Z-43)*1.4);b.put(84,94,-7,-6,49,51,'awn2',0);b.put(85,86,-7,-6,46,49,'wood2');b.put(92,93,-7,-6,46,49,'wood2');b.put(80,98,-7,-6,40,41,'cobalt',lambda X,Y,Z:(X%4<2)*1)
@add('keytree')
def keytree(b):   # it never had leaves. Somebody hung up the first key, and the others thought that it was the place for it
    R=np.random.default_rng(4);P=[]
    for i in range(7): a=i*.9;tube(b,(100,0,6),(100+np.cos(a)*26,np.sin(a)*13,0),3.4,'bark2',0)
    tube(b,(100,0,0),(96,0,44),8,'bark',0);tube(b,(96,0,44),(104,2,74),6,'bark',0)
    for p,q,r in [((97,0,48),(60,-4,84),4.4),((60,-4,84),(38,-6,92),2.6),((60,-4,84),(58,-2,116),2.6),((104,2,74),(140,0,98),4.4),((140,0,98),(166,-4,98),2.4),((140,0,98),(146,2,130),2.6),((104,2,74),(98,2,126),4),((98,2,126),(80,0,146),2.2),((98,2,126),(116,2,150),2.2),((100,1,100),(126,-3,122),2.2)]: tube(b,p,q,r,'bark',0);P.append((p,q))
    for i in range(44):
        p,q=P[int(R.integers(0,len(P)))];t=.25+R.random()*.75;x,y,z=[int(p[j]+(q[j]-p[j])*t) for j in range(3)];l=int(R.integers(7,20));m=('brass','brass','iron','glowm')[int(R.integers(0,4))];y-=3
        b.put(x,x+1,y,y+1,z-l,z,'rope',0);b.put(x-2,x+3,y,y+1,z-l-5,z-l,m,1,lambda X,Y,Z,x=x,z=z,l=l:np.abs((X-x)**2+(Z-(z-l-2.5))**2-4)<3);b.put(x,x+1,y,y+1,z-l-12,z-l-5,m,0);b.put(x,x+3,y,y+1,z-l-12,z-l-11,m,0);b.put(x,x+2,y,y+1,z-l-10,z-l-9,m,0)
    for x,y,z in ((60,-9,70),(142,-6,84),(100,-6,92)): b.lights.append((x,y,z,70))
@add('sockline')
def sockline(b):   # odd socks. All of them are here
    for x in (34,166): b.cyl(x,0,0,70,3,'wood2',lambda X,Y,Z,x=x:(X<x-1)*1-(X>x+1)*1);b.put(x-8,x+9,-1,2,62,65,'wood2',1);b.ball(x,0,1,6,5,3,'stone',1)
    sag=lambda x:62-int(9*(1-((x-100)/66.)**2))
    for x in range(34,166): b.put(x,x+1,0,1,sag(x),sag(x)+1,'rope',0)
    C=['sock1','sock2','sock3','sock4','sock5','sock1','sock3','sock2','sock4']
    for i,x in enumerate(range(42,156,13)):
        z=sag(x+3);m,n=C[i],C[(i+3)%9];h=[20,26,17,24,21,28,18,23,20][i];st=i%3
        b.put(x,x+8,-1,1,z-h,z,m,lambda X,Y,Z,x=x:(X<x+2)*1-(X>x+6)*1,None);b.put(x,x+8,-2,1,z-4,z,n,1);b.put(x-1 if i%2 else x,x+13 if i%2==0 else x+8,-1,1,z-h-4,z-h+3,m,lambda X,Y,Z,z=z,h=h:(Z>z-h+1)*1);(b.put(x-5,x,-1,1,z-h-4,z-h+3,m,0) if i%2 else 0)
        if st==0: [b.put(x,x+8,-2,-1,z-k,z-k+2,n,0) for k in range(9,h,5)]
        elif st==1: [b.ball(x+2+(k%2)*4,-1,z-8-k*5,1,1,1,n,1) for k in range((h-8)//5)]
        b.put(x+3,x+5,-3,-1,z-1,z+4,'wood',1)
@add('umbrlamp')
def umbrlamp(b):   # an umbrella the wrong way up, with a light in it
    b.cyl(100,0,0,44,1.6,'iron',lambda X,Y,Z:(X<100)*1);b.ball(100,0,1,8,6,3,'stone',1)
    b.cyl(100,0,44,58,29,lambda X,Y,Z:np.where(np.floor((np.arctan2(Y*1.0,X-100.)/6.2832+.5)*8).astype(int)%2,M['tentc'],M['sock1']),lambda X,Y,Z:(X<88)*1-(X>114)*1+(Z>55)*1,lambda t:3+26*np.sqrt(np.clip(t,0,1)))
    b.cyl(100,0,50,58,20,'dark',0,lambda t:12+8*t) if 0 else None;b.ball(100,-1,62,7,6,7,'glowm',2);b.ball(92,-3,60,4,3,4,'warm',2);b.ball(109,-2,60,4,3,4,'warm',2);b.cyl(100,0,58,82,1,'iron',1);tube(b,(100,0,82),(106,0,85),1.2,'wood2',1);b.lights.append((100,-6,62,110))
@add('suitcases')
def suitcases(b):
    def case(x,y,z,w,d,h,m,k): b.put(x,x+w,y-d,y+d,z,z+h,m,lambda X,Y,Z:(X<x+3)*1-(X>x+w-4)*1+(Z>z+h-2)*1);[b.put(q,q+4,y-d-1,y+d+1,z,z+h+1,k,lambda X,Y,Z,q=q:(X==q)*1) for q in (x+7,x+w-11)];b.put(x+w//2-6,x+w//2+7,y-d-2,y-d,z+h//2-2,z+h//2+3,'brass',1);b.put(x+w//2-3,x+w//2+4,y-d-3,y-d-1,z+h//2,z+h//2+2,'dark')
    case(58,2,0,78,13,24,'case1','case2');case(70,3,24,62,11,20,'case3','brass2');case(64,1,44,54,10,17,'case2','case1');case(82,2,61,34,8,13,'wood','sock5');case(136,-4,0,24,10,34,'case2','sock5')
    b.put(74,86,-10,-9,49,57,'sock3',0);b.put(100,110,-14,-13,8,16,'sock5',0);b.put(140,152,-15,-14,18,26,'sock1',0)
@add('lostclock')
def lostclock(b):   # a tall clock. It says ten past something
    b.put(78,122,-10,12,0,10,'bark2',lambda X,Y,Z:(Z>7)*1+(X<82)*1);b.put(82,118,-7,10,10,72,'case1',lambda X,Y,Z:(X<86)*1-(X>113)*1);b.put(88,112,-8,-6,16,66,'dark',0);b.put(76,124,-10,12,72,108,'case1',lambda X,Y,Z:(X<80)*1-(X>119)*1+(Z>105)*1)
    [b.put(74+i,126-i,-11+i//2,13-i//2,108+i,109+i,'bark',(i<2)*1) for i in range(0,14)];b.ball(100,-1,124,4,4,4,'brass',1)
    b.put(82,119,-12,-10,73,107,'dial',lambda X,Y,Z:(np.hypot(X-100,Z-90)>14)*-3+((np.abs(np.hypot(X-100,Z-90)-11.5)<1.2)&((np.round(np.arctan2(Z-90,X-100)*6/np.pi*10)%10)<4))*-6,lambda X,Y,Z:np.hypot(X-100,Z-90)<16.5)
    tube(b,(100,-13,90),(108,-13,95),1,'dark',0);tube(b,(100,-13,90),(94,-13,100),1,'dark',0);tube(b,(100,-9,64),(104,-9,34),1,'brass',1);b.ball(105,-9,30,6,1,6,'brass',1);vine(b,[(80,-9,0),(78,-9,40),(82,-11,80),(90,-11,108)],'white',4,3,'leaf2',.7);b.lights.append((100,-16,88,44))
@add('lightjar')
def lightjar(b):   # marbles, buttons, and the end of a sentence
    b.cyl(100,0,0,40,17,'jar',lambda X,Y,Z:(X<90)*2-(X>112)*1,lambda t:17*np.clip(1.25-np.abs(t-.45)*.9,.6,1));b.cyl(100,0,40,45,10,'wood',lambda X,Y,Z:(X<96)*1);R=np.random.default_rng(2)
    for i in range(46): x=int(88+R.random()*24);z=int(3+R.random()**1.4*28);b.ball(x,-16+abs(x-100)*.5,z,2,2,2,('glowm','sock1','glowt','sock4','sock3','sock2')[i%6],1)
    b.lights.append((100,-18,18,70))
@add('toyboat')
def toyboat(b):
    for z in range(0,8): b.put(84-z,116+z,-6,6,z,z+1,'sock1' if z<5 else 'awn',lambda X,Y,Z:(X<90)*1)
    b.put(99,101,-1,1,8,34,'wood',1);[b.put(101,101+max(1,(34-z)*7//10),-1,0,z,z+1,'awn',1) for z in range(11,34)];[b.put(98-max(1,(30-z)*5//10),98,-1,0,z,z+1,'awn',-1) for z in range(12,30)];b.put(100,106,-1,0,34,37,'sock1',1)
def one(k):
    b=B();F[k](b);shoot(b,k,'p3/');return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=[k for k in (sys.argv[1:] or list(F)) if k in F]
    with Pool(4) as p: print(len(p.map(one,ks,1)))
