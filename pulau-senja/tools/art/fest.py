# what the ten festivals need, at its true size, into p3/: python fest.py [names]. A grown-up is 76 dots tall
import sys;import big,props,farm,farm2,things2;from props import *;from things2 import *;from big import *;from vx import *;from big import B,at,ONE,Id
shoot=big.shoot
for n,h,k in [('drape','6a3c9c',{}),('drape2','8a58bc',{}),('snow','eef4ff',dict(dark=(70,90,170),d=.5,l=.3)),('ice1','f8c0d4',{}),('ice2','8a5236',{}),('ice3','a8e4c0',{}),('ice4','f8f0d8',{}),('ice5','b89aff',{}),('ice6','f8d050',{}),('sheet','f2eee4',dict(dark=(80,80,150),d=.5,l=.3)),('cone','d89a4c',{}),('kraft','c89a5c',{}),('steel','a8b4c4',{}),('bluep','4a8ae0',{})]: M[n]=mat(n,h,**k)
F={}
def add(k):
    def d(f): F[k]=f;return f
    return d
def tcloth(b,x0,x1,y0,y1,z,a='cloth',c='cloth2',drop=16,w=12):   # a table with a cloth that hangs in soft folds
    for x in (x0+4,x1-9): b.put(x,x+5,y0+3,y0+8,0,z,'wood2',lambda X,Y,Z,x=x:(X==x)*1);b.put(x,x+5,y1-8,y1-3,0,z,'wood2',-1)
    b.put(x0,x1,y0,y1,z-3,z,lambda X,Y,Z:np.where(((X-x0)//w+(Y-y0)//w)%2,M[a],M[c]),lambda X,Y,Z:(Z==z-1)*1)
    b.put(x0-1,x1+1,y0-2,y0,z-drop-4,z,lambda X,Y,Z:np.where(((X-x0)//w)%2,M[a],M[c]),lambda X,Y,Z:((X-x0)%w<3)*1-((X-x0)%w>w-4)*1-(Z<z-drop)*1+(Z>z-3)*1,lambda X,Y,Z:Z>z-drop-2.2*np.abs(np.sin((X-x0)*np.pi/w)))
def plate(b,x,y,z,r,m,food,h=3): b.cyl(x,y,z,z+1,r+2,'white',1);b.ball(x,y,z+h//2,r,r*.8,h,food,0,round_(food,x,z+h//2,h)) if m is None else b.cyl(x,y,z+1,z+h+1,r,m,lambda X,Y,Z:(X<x-1)*1-(X>x+r*.5)*1)
@add('booth')
def booth(b):
    x0,x1=40,160;awn(b,x0-8,x1+8,-26,22,84,100,'drape','banana',16)
    for x in (x0-2,x1-3): b.put(x,x+5,16,20,0,92,'wood2',lambda X,Y,Z:(X==x)*1-(X==x+4)*1);b.put(x,x+5,-14,-10,0,84,'wood',lambda X,Y,Z,x=x:(X==x)*2-(X==x+4)*1-(Z%19==0)*1)
    b.put(x0,x1,-6,18,0,28,'dark');tcloth(b,x0,x1,-14,14,30,'drape2','drape',24,15)
    # the thing that nobody may look at yet
    def bump(X,Y): r=np.hypot((X-100)/19.,(Y+1)/12.);f=np.sin(np.arctan2(Y+1,X-100)*7);return 30+24*np.clip(1.02-r*.86,0,1)**.55+f*np.clip(r-.45,0,1)*2.4,M['white'],((X-100)*.6+(Y+1)*.4<-6)*1-((X-100)*.6>7)*1-(f<-.55)*(r>.4)*1,r<1.12+f*.07
    b.hf(76,125,-16,14,bump,26)
    for i,(x,m) in enumerate(((48,'melon'),(60,'gold'),(138,'pink'),(150,'teal'))): jar(b,x,-3,30,5,12+i%2*4,m,'cream')
    b.put(50,66,-13,-11,44,58,'paper',lambda X,Y,Z:np.where((Z%4==1)&(X>51)&(X<64),-4,0)) if 0 else None
    paper(b,58,-22,84,'lampion',6);paper(b,142,-22,84,'lampion',6);b.lights.append((100,-20,66,110))
    [b.put(q,q+6,-27,-26,86-abs(q-100)%14//3,93,'banana' if q//8%2 else 'pink',0,lambda X,Y,Z,q=q:np.abs(X-q-2.5)<=(Z-84)*.4) for q in range(38,162,8)]
@add('longtable')
def longt(b):
    x0,x1=0,200;tcloth(b,x0,x1,-20,16,32,'cloth','cloth2',18,13)
    G=[(12,'red'),(38,'banana'),(64,'melon'),(90,'orange'),(116,'papaya'),(142,'purple'),(168,'leaf'),(190,'pink')]
    for i,(x,m) in enumerate(G):
        y=-10 if i%2 else 4
        if i%4==0: basket(b,x,y,32,9,m,i+2,8)
        elif i%4==1: plate(b,x,y,32,9,None,m,6)
        elif i%4==2: b.cyl(x,y,32,42,8,'clay',lambda X,Y,Z,x=x:(X<x-2)*1-(X>x+3)*1);b.cyl(x,y,41,43,7,m,1);[b.ball(x+q,y,43,2,2,2,m,1) for q in (-3,0,3)]
        else: b.put(x-9,x+9,y-6,y+6,32,40,'pale',lambda X,Y,Z:(Z>38)*1-(X%6==0)*1);b.ball(x,y,41,8,5,4,m,0,round_(m,x,41,5))
    for x in (25,77,129,180): b.cyl(x,-1,32,48,3,'white',lambda X,Y,Z,x=x:(X<x)*1);b.put(x,x+1,-1,0,48,51,'fire',1);b.lights.append((x,-3,50,46))
@add('icecart')
def icecart(b):
    [wheel(b,x,-2,13,12,'wood2','gold',8,3,3,'red') for x in (66,134)];b.wall(50,150,-14,16,52,lambda X,Z:(np.where((X//10)%2==0,M['cloth'],M['ice1']),(Z>49)*1-(X%10==0)*1,np.ones(np.broadcast(X,Z).shape,bool)),5);b.put(50,150,-10,18,16,52,'dark');b.put(47,153,-17,20,50,55,'white',lambda X,Y,Z:(Z==54)*1-(Z==50)*1)
    b.dig(54,146,-12,14,51,55)
    for i,m in enumerate(('ice1','ice2','ice3','ice4','ice5','ice6')):
        x=61+i*15.6;b.put(round(x)-7,round(x)+7,-12,14,48,53,'steel',-1);[b.ball(x+q,y,54,5,5,4,m,0,round_(m,x+q,54,4)) for q,y in ((-2,6),(3,-1),(-2,-7))]
    b.put(84,117,-16,-14,22,46,'white',1);[b.ball(100+q,-17,38-abs(q)*.4,4,1,4,m,1) for q,m in ((-5,'ice1'),(5,'ice3'),(0,'ice4'))];b.put(93,108,-18,-15,24,36,'cone',lambda X,Y,Z:((X+Z)%4==0)*-1,lambda X,Y,Z:np.abs(X-100)<=(Z-23)*.55)
    b.cyl(140,8,55,96,2,'white',lambda X,Y,Z:(X<140)*1);umbrella(b,122,2,92,44,'cloth','ice1',10);b.lights.append((112,-14,72,90))
    for i in range(4): b.cyl(66+i*7,10,55,63+i%2*3,3,'cone',lambda X,Y,Z:((X+Z)%3==0)*-1,lambda t:1.4+2.2*t)
    tube(b,(150,8,44),(172,8,50),1.8,'wood',1);b.cyl(172,8,46,54,2,'red',1)
@add('songpots')
def songpots(b):
    def pan(x,y,r,h,m,z=0): b.cyl(x,y,z,z+h,r,m,lambda X,Y,Z:(X<x-r*.35)*2-(X>x+r*.45)*1+(Z>=z+h-2)*1,lambda t:r*(.86+.14*t));b.cyl(x,y,z+h-2,z+h,r-2,'water',1);[b.ball(x+q,y-r*.2,z+h,1,1,1,'white',2) for q in (-3,2)]
    pan(66,4,15,14,'steel');pan(98,-8,12,20,'clay');pan(126,6,17,10,'rust');pan(108,16,9,26,'blue');pan(80,-16,8,8,'gold');pan(144,-12,9,15,'zinc')
    tube(b,(141,8,8),(162,4,11),1.6,'dark',1)
@add('tub')
def tub(b):
    b.cyl(100,2,0,26,34,'wood',lambda X,Y,Z:rt(X//6,0,2)-(X>118)*1-(X%6==0)*1,lambda t:30+4*t);[b.cyl(100,2,z,z+3,34,'iron',1,lambda t,z=z:31+z*.15) for z in (5,18)];b.cyl(100,2,22,24,31,'water',lambda X,Y,Z:((X+Y*2)%13<3)*1)
    for x,y,m,c in ((84,-6,'red','banana'),(104,4,'melon','orange'),(120,-8,'pink','teal')): b.put(x-9,x+7,y-3,y+3,27,33,m,lambda X,Y,Z:(Z==32)*1);b.put(x-13,x-9,y-2,y+2,29,32,c,1);b.put(x+2,x+7,y-2,y+2,20,27,m,-1);b.ball(x+1,y,36,5,4,4,c,0,round_(c,x+1,36,4))
@add('fbox')
def fbox(b):
    x0,x1=72,130;b.wall(x0,x1,-14,3,26,planks('wood',5,sd=6),4);b.put(x0,x1,-10,14,3,26,'wood2');b.put(x0-2,x1+2,-16,16,24,28,'pale',lambda X,Y,Z:(Z==27)*1-(X%19==0)*1);b.dig(x0+3,x1-3,-11,11,20,28);[b.put(x,x+4,-17,-14,0,30,'pale',lambda X,Y,Z,x=x:(X==x)*1) for x in (x0-2,x1-2)]
    R=np.random.default_rng(4)
    for i in range(16): fruit(b,x0+7+i%6*9,-7+i//6*8,24+R.random()*2,5,('red','orange','leaf','papaya','purple')[i%5])
    b.put(86,116,-18,-15,8,21,'dark',lambda X,Y,Z:np.where(((Z==17)|(Z==13))&(X>88)&(X<113)&(X%5!=0),6,1));b.put(84,118,-17,-14,6,8,'pale',1);b.put(84,118,-17,-14,21,23,'pale',1)
    [tube(b,(x,-2,18),(x+s*9,-2,15),1.6,'rope',1) for x,s in ((x0-1,-1),(x1+1,1))]
@add('fishtable')
def fishtable(b):
    b.put(42,158,-14,14,30,35,'wood',lambda X,Y,Z:(Z==34)*1-(Y%9==0)*1);[b.put(x,x+6,y,y+6,0,30,'wood2',lambda X,Y,Z,x=x:(X==x)*1) for x in (46,148) for y in (-12,6)]
    def fsh(x,y,z,L,m,t=0): b.ball(x,y,z,L,L*.34,L*.36,m,0,lambda X,Y,Z:np.where(Z<z-1,2,0)-(X%4==0)*1+(Z>z+L*.2)*-1);b.put(round(x+L*.8),round(x+L*1.35),y-1,y+1,round(z-L*.4),round(z+L*.4),m,-1,lambda X,Y,Z:np.abs(Z-z)<=(X-x-L*.7)*.8);b.put(round(x-L*.66),round(x-L*.66)+2,y-round(L*.34)-1,y+1,round(z)+1,round(z)+3,'dark')
    fsh(74,-2,41,20,'bluep');fsh(112,2,38,8,'orange');fsh(108,-9,37,5,'pink')
    b.put(130,152,-6,8,35,39,'iron',1);b.put(139,143,0,3,39,64,'iron',lambda X,Y,Z:(X==139)*1);b.cyl(141,0,62,64,13,'gold',1);b.cyl(141,-2,66,92,12,'white',0) if 0 else b.put(129,154,-1,3,66,90,'white',lambda X,Y,Z:np.where(np.abs(np.hypot(X-141,Z-78)-9)<1,-4,np.where((np.abs((X-141)-(Z-78)*.6)<1.1)&(Z>78)&(Z<86),-6,1)),lambda X,Y,Z:np.hypot(X-141.5,Z-78)<=12.4)
    b.put(48,51,8,11,35,104,'pale',lambda X,Y,Z:np.where(Z%10<1,-4,1));b.put(48,84,8,10,88,104,'cloth2',lambda X,Y,Z:np.where(np.abs(X-66)+np.abs(Z-96)*1.6<9,3,0)-(X%12==0)*1)
def quilt(a,c,d):
    def f(b):
        def fn(X,Y): u=(X-48)//13;v=(Y+22)//11;k=(u+v)%3;e=((X-48)%13==0)|((Y+22)%11==0);return 2+1.6*np.sin(X*.16)*np.sin(Y*.2)+(np.hypot((X-100)/52,(Y)/22)<.5)*1,np.choose(k,[M[a],M[c],M[d]]),(e*-2+(((X-48)%13==6)&((Y+22)%11==5))*2),(np.abs(X-100)<50+2*np.sin(Y*.6))&(np.abs(Y)<21+2*np.sin(X*.3))
        b.hf(46,155,-24,24,fn,4);b.ball(64,14,7,15,7,5,'white',0,round_('white',64,7,5));b.ball(100,13,6,13,7,4,d,0,round_(d,100,6,4)) if d!='white' else None
        [b.put(x,x+4,y,y+2,z,z+1,m,1) for x,y,z,m in ((58,-20,5,'orange'),(120,-12,5,'red'),(140,6,5,'gold'),(88,-4,6,'orange'),(110,18,6,'cloth2'))]
    return f
F['quilt0']=quilt('blue','cream','teal');F['quilt1']=quilt('red','cream','orange');F['quilt2']=quilt('purple','banana','pink');F['quilt3']=quilt('leaf2','cream','melon')
# ---- somebody made of snow, in layers that all stand on the same spot
sn=lambda x,z,r:(lambda X,Y,Z:round_('snow',x,z,r)(X,Y,Z)-(vn(X/3.,Z/3.,2)>.8)*1)
@add('sn_body')
def snb(b): b.ball(100,0,14,24,18,18,'snow',0,sn(100,14,20));b.ball(100,0,38,18,14,15,'snow',0,sn(100,38,16));[b.ball(100,-14,z,2,2,2,'dark',1) for z in (34,43)];b.ball(82,-9,3,7,5,4,'snow',0);b.ball(121,-6,3,6,5,3,'snow',-1)
@add('sn_head0')
def h0(b): b.ball(100,0,59,13,12,12,'snow',0,sn(100,59,13));[b.ball(100+q,-12,63,1.6,1,2,'dark') for q in (-5,5)];[b.ball(100+q,-12,54+abs(q)*.4,1,1,1,'dark') for q in (-4,-2,0,2,4)]
@add('sn_head1')
def h1(b): b.put(87,114,-11,11,49,72,'snow',lambda X,Y,Z:(X<92)*1-(X>109)*1+(Z>69)*1,lambda X,Y,Z:~(((X<89)|(X>111))&((Z<51)|(Z>69))));[b.put(100+q-1,100+q+2,-13,-10,61,65,'dark') for q in (-6,6)];b.put(95,106,-13,-10,53,55,'dark')
@add('sn_head2')
def h2_(b): b.cyl(100,0,49,82,13,'snow',sn(100,64,14),lambda t:13*np.sqrt(np.clip(1-t**2.2,0.02,1)));[b.ball(100+q,-11,64,2,1,1.4,'dark') for q in (-5,5)];b.ball(100,-12,55,2.4,1,2,'dark')
@add('sn_hat0')
def t0(b): b.cyl(100,0,70,72,17,'dark',1);b.cyl(100,0,72,88,11,'dark',lambda X,Y,Z:(X<96)*1);b.cyl(100,0,73,76,11.6,'red',1)
@add('sn_hat1')
def t1(b): b.cyl(100,0,70,72,22,'straw',lambda X,Y,Z:((X+Y)%3==0)*-1+1);b.cyl(100,0,72,81,11,'straw',lambda X,Y,Z:(Z%3==0)*-1+(X<97)*1,lambda t:11-3*t*t);b.cyl(100,0,72,75,11.6,'melon',1)
@add('sn_hat2')
def t2(b): b.cyl(100,0,69,86,12,'steel',lambda X,Y,Z:(X<94)*2-(X>107)*1+(Z>84)*1,lambda t:13-3*t);b.cyl(100,0,69,71,14.5,'steel',1);tube(b,(87,0,72),(100,-9,56),.8,'iron',1) if 0 else None
@add('sn_hat3')
def t3(b): b.cyl(100,0,67,82,14,'red',lambda X,Y,Z:np.where(X%4<2,0,-1)+(X<96)*1,lambda t:14*np.sqrt(np.clip(1-t*t*.9,0.03,1)));b.cyl(100,0,66,70,14.4,'white',1);b.ball(100,0,85,4,4,4,'white',1)
@add('sn_hat4')
def t4(b): b.cyl(100,0,68,72,13,'gold',1);[b.put(100+q-2,100+q+3,-13+abs(q)*.5,-10+abs(q)*.5,72,79,'gold',1,lambda X,Y,Z,q=q:np.abs(X-100-q)<=(79-Z)*.45) for q in (-11,-5,1,7,12)];[b.ball(100+q,-13,70,1,1,1,m,2) for q,m in ((-7,'red'),(0,'blue'),(7,'melon'))]
@add('sn_nose0')
def n0(b): [b.ball(100+i*.5,-12-i*.6,59-i*.25,2.4-i*.16,2,2.2-i*.15,'orange',(i%4==0)*-1+1) for i in range(13)]
@add('sn_nose1')
def n1(b): b.ball(100,-13,59,3.4,3,3,'rock2',0,round_('rock2',100,59,3))
@add('sn_nose2')
def n2(b): [b.ball(100+i*.7,-12-i*.4,59+np.sin(i*.4)*1.6,2-i*.12,1.6,1.8-i*.1,'red',1) for i in range(13)];b.ball(99,-12,59,2,1,2.2,'leaf2')
@add('sn_arms0')
def a0(b): [(tube(b,(100+s*16,0,40),(100+s*36,0,54),1.4,'wood2',1),tube(b,(100+s*28,0,48),(100+s*30,0,58),1,'wood2'),tube(b,(100+s*32,0,51),(100+s*40,0,50),1,'wood2')) for s in (-1,1)]
@add('sn_arms1')
def a1(b): tube(b,(84,0,40),(66,-2,50),1.4,'pale',1);b.ball(63,-2,54,5,2,6,'pale',0,round_('pale',63,54,5));tube(b,(116,0,40),(134,-2,50),1.2,'steel',1);[tube(b,(134+q,-2,51),(134+q+1,-2,60),.7,'steel',1) for q in (-3,0,3)]
@add('sn_arms2')
def a2(b): [(tube(b,(100+s*15,0,38),(100+s*28,-4,30),3,'snow',0),b.ball(100+s*30,-5,28,5,4,5,'red',0,round_('red',100+s*30,28,5)),b.ball(100+s*30-s*4,-7,31,2,2,2,'red',1),b.cyl(100+s*28,-4,31,34,4.4,'white',1)) for s in (-1,1)]
@add('sn_melt')
def melt(b): b.ball(100,0,4,30,20,8,'snow',0,sn(100,4,16));b.ball(108,2,10,14,10,9,'snow',0,sn(108,10,10));b.ball(82,-15,2,9,5,3,'water',1);b.ball(122,-13,2,8,4,2,'water',1);b.put(94,96,-18,-16,3,6,'dark');b.ball(112,-19,3,2,2,2,'dark',1)
@add('sn_wet')
def wet(b): b.ball(100,0,0,32,20,2,'water',lambda *_:0,None) if 0 else b.hf(66,135,-22,22,lambda X,Y:(1+0*X,M['water'],((X+Y*2)%17<3)*2-(np.hypot((X-100)/33.,Y/20.)>.86)*1,np.hypot((X-100)/33.,Y/20.)<1+.08*np.sin(X*.7+Y)),2);b.ball(92,4,2,9,6,2,'snow',0)
def parcel(m,r,w,h):
    def f(b): b.put(100-w,100+w,-9,9,0,h,m,lambda X,Y,Z:(Z==h-1)*1+(X==100-w)*1-(X>100+w-3)*1);b.put(98,102,-10,-8,0,h,r,1);b.put(98,102,-10,9,h-1,h+1,r,1);b.put(100-w,100+w,-1,2,h-1,h+1,r,0);[b.ball(100+s*4,-2,h+3,3,2,2.4,r,1) for s in (-1,1)]
    return f
F['parcel0']=parcel('kraft','red',12,15);F['parcel1']=parcel('teal','cream',9,20);F['parcel2']=parcel('cream','melon',15,10)
def ghost(k):
    def f(b):
        def tn(X,Y,Z): return np.where(X<98,1,np.where(X>108,-1,0))-(np.sin(X*.9)>.7)*(Z<9)*1
        b.cyl(100,0,4,26,10,'sheet',tn,lambda t:10.5-.4*np.sin(t*9)-3*max(0,1)*0+0*t);b.ball(100,0,26,10,10,9,'sheet',0,tn);[b.put(x,x+4,-9,9,0+(i+k)%2*2,5,'sheet',(i%2)*-1) for i,x in enumerate(range(90,110,5))]
        [b.ball(100+q+k,-9,26,2,3,3,'dark') for q in (-4,4)];b.ball(100+k,-10,20,1.4+k,2,1.5+k,'dark');[b.ball(100+s*11,-3,17+k*3,3,3,3,'sheet',s*-1) for s in (-1,1)]
    return f
F['ghost0']=ghost(0);F['ghost1']=ghost(1)
def sheet(d,k):   # somebody under a bed sheet with two holes. The shoes give them away
    def f(b):
        s=(-1)**k
        for q in (-6,6): b.put(100+q-4,100+q+4,(-6 if d==0 else 0 if d!=3 else -2)+(3*s if q>0 else -3*s),(4 if d!=3 else 6)+(3*s if q>0 else -3*s),0,5+(k and (q>0)==(s>0))*2,'wood2',lambda X,Y,Z:(Z>3)*1)
        def rf(t): return 17.5-4*t+1.2*np.sin(t*5)
        def tn(X,Y,Z): a=np.arctan2(Y-.01,X-100);fo=np.sin(a*7+Z*.03);return (X<95)*1-(X>108)*1-(fo<-.6)*(Z<44)*1+(fo>.7)*(Z<40)*1-(Z<8)*1
        b.put(78,123,-20,20,4,54,'sheet',tn,lambda X,Y,Z:((X-100)/rf((Z-4)/50.))**2+(Y/(rf((Z-4)/50.)*.78))**2<=1+.05*np.sin(X*1.1)*(Z<10)-(Z<6)*.12*(np.sin(X*1.3)>0))
        b.ball(100,0,58,15.5,13.5,16,'sheet',0,lambda X,Y,Z:(X<95)*1-(X>108)*1+(Z>70)*1)
        if d==0: [b.ball(100+q,-13,60,3,3,4,'dark') for q in (-6,6)];[b.put(100+q-1,100+q+1,-17,-15,61,63,'white',2) for q in (-7,5)]
        if d in (1,2): e=-1 if d==1 else 1;b.ball(100+e*9,-10,60,2.4,4,4,'dark');b.ball(100+e*15,-1,60,1,3,3,'dark')
    return f
for d in range(4):
    for k in range(2): F[f'sheet{d}{k}']=sheet(d,k)
def one(k):
    b=B();F[k](b);shoot(b,k,'p3/');return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=[k for k in (sys.argv[1:] or list(F)) if k in F]
    with Pool(4) as p: print(len(p.map(one,ks,1)))
