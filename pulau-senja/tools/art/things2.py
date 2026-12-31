# the small things that were still missing: stones, wood, wind litter, boats, the beach, the lost place. One tile is 32 dots, middle at x 100
from village2 import *
from props import *
for n,h,k in [('ore0','e08040',{}),('basalt','5c5870',{}),('basalt2','74708c',{}),('goldv','ffd040',dict(d=.3,l=.7)),('starv','8ce0ff',dict(d=.3,l=.7)),('mete','54506c',{}),('lostp','8058a8',{}),('lostp2','5c3c80',{}),('net','c8a870',{}),('ink2','2c2438',{}),('deadw','a08870',{}),('deadw2','7c6858',{})]:
    if n not in M: M[n]=mat(n,h,**k)
def bark(x,s=1): return lambda X,Y,Z:((X+(vn(X/5.,Z/11.,s)*3).astype(int))%5==0)*-2+(X<x-4)*1-(X>x+5)*1
P2={}
def D(f): P2[f.__name__]=f;return f
def add(n,f): P2[n]=f
# ---- stones one swing of the pick can break
add('rocka',lambda b:(rock(b,99,0,15,11,20,3,'rock'),rock(b,112,-7,6,5,8,9,'rock2')))
add('rockb',lambda b:(rock(b,96,2,12,10,22,14,'rock'),rock(b,109,-3,9,8,13,5,'rock'),rock(b,92,-9,5,4,6,2,'rock2')))
add('rockc',lambda b:(rock(b,102,0,15,11,16,21,'rock',.45),rock(b,89,-6,6,6,9,4,'rock2')))
def boulder(m,sd,moss=0,vein=None):
    def f(b):
        rock(b,96,6,26,18,36,sd,m,moss);rock(b,117,-4,14,12,22,sd+4,m,moss*.7);rock(b,76,-6,10,9,14,sd+8,m,0)
        if vein:
            R=np.random.default_rng(sd)
            for i in range(16):
                x=int(78+R.random()*42);z=int(5+R.random()*24);q=np.nonzero(b.m[x+MX,:,z])[0]
                if len(q): y=q[0]-MY;b.ball(x,y,z,2+R.integers(0,2),1,2,vein,int(R.integers(0,3)));b.ball(x+2,y,z+2,1,1,1,vein,2)
    return f
add('boulder0',boulder('rock',5,.35));add('boulder1',boulder('rock',16,.0));add('boulder2',boulder('rock',27,.5));add('basalt',boulder('basalt',8));add('goldrock',boulder('rock',12,0,'goldv'));add('meteor',boulder('mete',22,0,'starv'))
# ---- wood
def loga(L,r,moss=0,sd=1):
    def f(b):
        x0=100-L//2
        for x in range(x0,x0+L): rr=r+int(h2(x//7,sd,3)*2);b.put(x,x+1,-rr,rr+1,0,2*rr+1,'log',lambda X,Y,Z:((Z+(h2(x//9,0,sd)*3).astype(int))%5==0)*-2+(Z>rr*1.3)*1-(Z<rr*.5)*1,lambda X,Y,Z:Y*Y+(Z-rr)**2<=rr*rr)
        b.put(x0-2,x0,-r,r+1,0,2*r+1,'logend',lambda X,Y,Z:(np.hypot(Y,Z-r).astype(int)%3==0)*-2+1,lambda X,Y,Z:Y*Y+(Z-r)**2<=r*r);b.put(x0+L,x0+L+1,-r,r+1,0,2*r+1,'logend',0,lambda X,Y,Z:Y*Y+(Z-r)**2<=r*r)
        tube(b,(100+L*.18,-r*.6,r*1.4),(100+L*.30,-r*.9,r*2+8),2.4,'log',1);tube(b,(100-L*.2,-2,r*1.7),(100-L*.26,-2,r*2+6),2,'log',0)
        if moss:
            R=np.random.default_rng(sd)
            for i in range(int(L*1.1)): x=x0+R.random()*L;b.ball(round(x),round(-r*.5+R.random()*r),round(r*1.75+R.random()*2),2.4,2,1.4,'moss',int(R.integers(-1,3)))
            for i in range(3): shroom(b,int(x0+8+i*L*.28),-r-2,1+i%2*3,3+i,2+i%2,'red')
    return f
add('log0',loga(58,11,1,2));add('log1',loga(54,12,0,5))
@D
def stumpa(b):
    for a in (0,1.2,2.5,3.5,4.5,5.5): tube(b,(100+np.cos(a)*7,np.sin(a)*6,3),(100+np.cos(a)*15,np.sin(a)*11,0),2.2,'log',0)
    b.cyl(100,0,0,16,10,'log',bark(100),lambda t:10+2.4*(1-t)**3);b.cyl(100,0,15,17,9,'logend',lambda X,Y,Z:(np.hypot(X-100,Y).astype(int)%3==0)*-2+1);b.put(92,97,-9,-6,4,12,'log',2)
@D
def stumpb(b): stumpa(b);[b.ball(100+np.cos(a)*9,np.sin(a)*8-2,14-i%3*4,3,2,2,'moss',i%3) for i,a in enumerate(np.arange(3.2,6.4,.35))];shroom(b,111,-9,0,4,3,'red')
@D
def twiga(b): tube(b,(86,-4,2),(114,4,3),2,'log',0);tube(b,(96,-2,3),(104,-10,3),1.4,'log',1);tube(b,(105,2,3),(112,-6,4),1.2,'log',0);b.ball(105,-11,4,3,2,2,'leaf',1);b.ball(114,-7,4,3,2,2,'leaf2',0)
@D
def twigb(b): tube(b,(86,4,2),(113,-6,2),1.8,'log',0);tube(b,(88,-7,2),(112,5,4),1.8,'log',1);tube(b,(98,-1,3),(101,8,8),1.2,'log',0)
@D
def twigc(b): tube(b,(88,0,2),(112,-1,2),2.2,'log',1);tube(b,(106,-1,3),(114,-8,5),1.3,'log',0);tube(b,(94,0,3),(88,8,6),1.3,'log',0);b.ball(115,-9,6,2,2,2,'leaf',1)
def dead(sd):
    def f(b):
        R=np.random.default_rng(sd);P=[(100,0,0),(98+sd%3*2,0,26),(103-sd%4,0,50)];C=curve(P,12)
        for i,p in enumerate(C): b.ball(p[0],p[1],p[2],6.2-i*.16,5-i*.1,3,'deadw',(i%4==0)*-1+0)
        for z,s,L in ((24,1,22),(34,-1,24),(44,1,17),(50,-1,14)):
            for k in range(L): t=k/L;b.ball(100+s*(3+L*t),-1,z+t*t*18+t*6,2.6*(1-t)+.8,2,2.2*(1-t)+.8,'deadw2' if s>0 else 'deadw',int(1-t*2))
            tube(b,(100+s*(3+L*.6),-1,z+10),(100+s*(3+L*.5),-1,z+20),1,'deadw')
        for a in (0,1.6,3.1,4.6): tube(b,(100+np.cos(a)*5,np.sin(a)*4,3),(100+np.cos(a)*13,np.sin(a)*9,0),2,'deadw',0)
    return f
add('dead0',dead(3));add('dead1',dead(8))
# ---- what the wind left behind
def planksy(b,n,sd):
    R=np.random.default_rng(sd)
    for i in range(n): x=100+R.integers(-12,13);y=R.integers(-6,7);a=R.random()*3;L=R.integers(9,17);z=1+i*2;tube(b,(x-np.cos(a)*L,y-np.sin(a)*L*.6,z),(x+np.cos(a)*L,y+np.sin(a)*L*.6,z+R.integers(0,5)),1.8,('pale','oak','red','teal2')[int(R.integers(0,4))],int(R.integers(-1,2)))
@D
def scrap0(b):   # a corner of somebody's roof
    b.hf(80,122,-10,12,lambda X,Y:(4+(X-80)*.44-np.abs(Y)*.2,np.where((X//8+Y//6)%5==0,M['ash'],M['red']),((Y+30)%7<2)*-2+((X%9)<3)*1,True),6);planksy(b,4,4);b.put(78,82,-8,-5,0,3,'pale',1)
@D
def scrap1(b): b.put(84,114,-4,1,0,34,'teal2',lambda X,Y,Z:((X-84)%10==0)*-2+(X<86)*1,lambda X,Y,Z:(Z<34-((X-84)*5//30)*2)&(Z+X*.0>=0));b.put(107,110,-6,-4,16,19,'gold',2);b.put(90,104,-6,-4,22,30,'glass',lambda X,Y,Z:((X+Z)%9<2)*2);planksy(b,3,9)   # a door, still shut
@D
def scrap2(b): [tube(b,(88+i*8,-4 if i%2 else 5,0),(91+i*6,0,15),1.4,'oak') for i in range(4)];b.put(86,114,-6,8,14,17,'oak',lambda X,Y,Z:(Z==16)*1-(X%7==0)*2);tube(b,(112,6,17),(118,6,36),1.6,'oak');tube(b,(92,6,17),(98,6,36),1.6,'oak');tube(b,(97,6,34),(118,6,34),1.6,'oak',1);planksy(b,3,2)   # a chair
@D
def scrap3(b): b.hf(80,122,-9,11,lambda X,Y:(5+7*np.sin((X-80)/9.)+Y*.3,M['zinc'],((X%5)<2)*1-((X%5)==4)*2,True),2);b.cyl(110,-8,0,10,6,'copper',lambda X,Y,Z:(X<108)*1-(X>113)*1);planksy(b,2,6)
@D
def scrap4(b): planksy(b,8,12);b.put(92,104,-9,-3,0,7,'brick',lambda X,Y,Z:(Z==6)*1);b.put(106,117,-8,-2,0,6,'brick',-1);b.put(97,109,-7,-1,7,13,'brick',1)
# ---- yards, streets
@D
def crates(b): crate(b,72,-8,0,26,18,20,'pale','orange',3);crate(b,102,-6,0,26,18,20,'oak',None,5);crate(b,86,-3,20,26,16,18,'pale',None,8)
@D
def barrels(b): barrel(b,90,2,0,9,25,top='blue');barrel(b,110,-3,0,8,21)
@D
def barrel1(b): barrel(b,100,0,0,10,26,top='blue')
@D
def hedge(b): plant(b,100,0,0,16,9,26,None,70,seed=4,big=2.4)
@D
def lantern2(b): b.cyl(100,0,0,4,9,'stone2',1);b.cyl(100,0,4,24,4,'stone2',lambda X,Y,Z:(X<98)*1-(X>102)*1);b.put(91,110,-8,9,24,28,'stone2',1);b.put(93,108,-6,7,28,38,'lit',1);[b.put(x,x+3,y,y+3,28,38,'stone2',0) for x in (92,106) for y in (-7,5)];b.hf(86,115,-14,15,lambda X,Y:(38+12*np.clip(1-np.maximum(np.abs(X-100),np.abs(Y))/15.,0,1)**1.2,M['stone2'],(X<100)*1-1+0,True),5);b.ball(100,0,53,3,3,3,'stone2',1);b.lights.append((100,-8,32,70))
@D
def ladderw(b): [tube(b,(x,0,0),(x,6,60),1.6,'oak') for x in (90,110)];[tube(b,(90,z*.1,z),(110,z*.1,z),1.3,'pale') for z in range(6,60,9)]
# ---- the beach
def para(a,c):
    def f(b): umbrella(b,100,0,56,36,a,c,10);b.cyl(100,0,0,60,1,'white')
    return f
add('parasol0',para('red','cloth'));add('parasol1',para('teal2','cloth'));add('parasol2',para('banana','red'))
def towel(m):
    def f(b): b.hf(72,130,-11,13,lambda X,Y:(2+(h2(X//9,Y//7,3)<.3)*1,np.where(((X-72)//7)%2,M[m],M['cloth']),(Y<-9)*-1+(X>126)*-1,True),2);b.put(118,129,-7,9,2,6,'white',1)
    return f
add('mat0',towel('red'));add('mat1',towel('teal2'));add('mat2',towel('banana'))
def hull(b,m,L=82,w=17,z0=2,h=15,tr='white',oars=1,x=100,inn='oak'):   # a small boat, side on
    for i in range(L):
        t=(i-L/2+.5)/(L/2);ww=w*max(0,1-abs(t)**2.6)**.6+1.2;zz=z0+abs(t)**3*7;X0=x-L//2+i
        for y in range(int(-ww),int(ww)+1): e=abs(y)/ww;b.put(X0,X0+1,y,y+1,zz+(e**4)*0+max(0,(.62-e))*0+ (1-e)*0 + (h*.55*(1-e**.0) if 0 else 0)+(0 if e>.72 else 0),zz+(h if e>.72 else 4),m if e>.72 else inn,lambda X,Y,Z:np.where(Z>=zz+h-3,3,0) if e>.72 else (i%7==0)*-2)
        b.put(X0,X0+1,-ww-1,-ww+1,zz+h-4,zz+h,tr,lambda X,Y,Z:(Z>=zz+h-2)*1);b.put(X0,X0+1,ww-1,ww+1,zz+h-3,zz+h+1,tr,0)
    for q in (-.36,.1,.5): xx=int(x+q*L/2);ww=int(w*.86);b.put(xx,xx+7,-ww,ww,z0+h-7,z0+h-4,inn,1)
    if oars: tube(b,(x-12,-4,z0+h+2),(x+34,-w-6,z0+h-1),1.2,'pale');b.ball(x+36,-w-7,z0+h-2,5,1,2,'pale',1);tube(b,(x-16,5,z0+h+2),(x+26,w+1,z0+h+3),1.2,'pale')
add('rowboat',lambda b:hull(b,'cobalt'));add('boatup0',lambda b:hull(b,'teal2',88,18));add('boatup1',lambda b:hull(b,'red',88,18));add('boatup2',lambda b:hull(b,'green',88,18))
@D
def boat(b):   # Captain Bala's: a wheelhouse, a net, a name he will not explain
    hull(b,'red2',150,28,2,22,'white',0,112,'pale');b.put(70,116,-13,15,20,56,'icing',lambda X,Y,Z:(X==70)*1-(X==115)*1);b.put(64,122,-18,20,56,60,'cobalt',lambda X,Y,Z:(Z==59)*1);b.put(76,92,-15,-12,34,50,'glass',lambda X,Y,Z:((X+Z)%11<3)*2);b.put(97,111,-15,-12,22,50,'wood',lambda X,Y,Z:((X-97)%5==0)*-1);b.put(108,110,-16,-14,34,37,'gold',2)
    b.cyl(80,4,60,82,5,'red',lambda X,Y,Z:(Z>75)*2+(X<78)*1);tube(b,(140,0,18),(140,0,96),1.8,'log');tube(b,(140,0,92),(176,-4,40),.7,'rope');tube(b,(140,0,92),(66,-2,58),.7,'rope');b.put(141,158,-1,1,78,92,'banana',lambda X,Y,Z:np.round(np.sin(X*.7)).astype(int),lambda X,Y,Z:np.abs(Z-85)<=7-(X-141)*.4)
    b.put(144,178,-17,10,20,30,'net',lambda X,Y,Z:((X+Z)%4==0)*-2+((X-Z)%4==0)*1,lambda X,Y,Z:((X-160)/18.)**2+((Y+3)/13.)**2+((Z-20)/10.)**2<1)
    for x,m in ((152,'orange'),(164,'white'),(172,'red')): b.ball(x,-14,30,4,3,4,m,1)
    for x in (56,92,128,164): b.ball(x,-31,12,5,3,6,'ink2',1);b.put(x,x+1,-32,-31,16,24,'rope')
@D
def nets(b):
    for x in (64,136): tube(b,(x,2,0),(x+(2 if x<100 else -2),2,58),2.2,'log');b.ball(x,2,59,3,3,2,'logend',1)
    tube(b,(60,2,52),(140,2,52),1.8,'log',1);b.put(67,134,0,2,8,52,'net',lambda X,Y,Z:((X+Z)%6==0)*1,lambda X,Y,Z:((((X+Z)%6==0)|((X-Z)%6==0))&(Z>16+13*np.cos((X-100)/21.))))
    for x in (74,88,100,113,126): b.ball(x,-1,int(17+13*np.cos((x-100)/21.)),4,3,3,('orange','white','red')[x%3],1)
@D
def castle(b):
    for x,y,h,r in ((84,2,17,9),(116,2,17,9),(100,6,29,11)):
        b.cyl(x,y,0,h,r,'straw',lambda X,Y,Z,x=x:(X<x-3)*1-(X>x+4)*1+rt(X//2,Z//2,3)*1);[b.put(x+a,x+a+4,y-r,y+r,h,h+4,'straw',1) for a in range(-r+1,r-2,6)]
    b.put(80,120,-6,8,0,9,'straw',lambda X,Y,Z:rt(X//2,Z//2,5));b.put(96,105,-8,-4,0,10,'wood',-1);tube(b,(100,6,32),(100,6,50),.7,'wood');b.put(101,113,6,7,41,49,'red',1);b.ball(76,-10,2,4,3,2,'pink',1);b.ball(124,-12,2,3,3,2,'white',1)
def buoy(m):
    def f(b): b.ball(100,0,8,11,10,9,m,None,round_(m,100,8,10));b.cyl(100,0,7,11,11,'white',1,lambda t:11.3);b.cyl(100,0,16,30,2,'iron',1);b.ball(100,0,32,4,4,4,'lit',1);b.lights.append((100,-4,32,30))
    return f
add('buoy0',buoy('red'));add('buoy1',buoy('orange'))
def pole_(b,x,h,rope=0):
    b.cyl(x,0,0,h,5,'log',lambda X,Y,Z:bark(x)(X,Y,Z)-(Z<8)*1);b.cyl(x,0,h-1,h+1,5,'logend',1)
    if rope: [b.cyl(x,0,z,z+2,6,'rope',(z%4==0)*1) for z in (h-18,h-15,h-12)]
add('post0',lambda b:pole_(b,100,40));add('post1',lambda b:pole_(b,100,46,1))
add('searock0',lambda b:(rock(b,98,0,18,13,20,6,'basalt2',.3),rock(b,114,-6,9,8,10,3,'basalt2')));add('searock1',lambda b:(rock(b,102,0,15,11,26,15,'basalt2',.2),rock(b,87,-4,9,8,12,8,'basalt2',.4)))
@D
def crabpot(b):
    b.put(86,115,-10,11,0,16,'wood',lambda X,Y,Z:((X//3)%2)*1,lambda X,Y,Z:((X-86)%28<2)|((Y+10)%20<2)&((X-86)%7<2)|(Z<2)|(Z>13)&((X%4<2)|((Y+10)%20<2)));tube(b,(100,0,16),(100,0,40),1,'rope');b.ball(100,0,42,6,5,6,'orange',None,round_('orange',100,42,6));b.put(94,107,-6,-3,41,43,'white',1);tube(b,(100,0,48),(100,0,58),.8,'wood');b.put(101,111,0,1,51,58,'red',1);b.ball(95,-5,5,4,3,3,'red',1);b.ball(90,-7,7,2,2,2,'red',1)
@D
def tidepole(b):
    b.cyl(100,0,0,86,5,lambda X,Y,Z:np.where((Z//8)%2,M['white'],M['red']),lambda X,Y,Z:(X<97)*1-(X>103)*1-(Z<30)*1);b.put(92,109,-7,-4,58,72,'wood',1);b.put(94,107,-8,-6,60,70,'white',1);b.put(100,102,-9,-7,62,68,'dark');b.put(97,104,-9,-7,62,64,'dark');b.ball(100,0,88,4,4,3,'gold',1);[b.ball(100+np.cos(a)*6,np.sin(a)*5,3+i%4*3,3,2,2,'moss',i%2) for i,a in enumerate(np.arange(0,6,.7))]
@D
def pen(b):   # fish live inside this ring
    for i in range(60):
        a=i/60*6.283;b.ball(112+np.cos(a)*74,8+np.sin(a)*40,3,6,5,4,'white' if (i//4)%2 else 'orange',int(1-(np.sin(a)<-.5)*0-(np.cos(a)>.5)*1))
        if i%6==0: tube(b,(112+np.cos(a)*74,8+np.sin(a)*40,5),(112+np.cos(a)*74,8+np.sin(a)*40,24),1.2,'zinc',1)
        b.put(round(112+np.cos(a)*74)-4,round(112+np.cos(a)*74)+5,round(8+np.sin(a)*40),round(8+np.sin(a)*40)+1,22,24,'zinc',1)
# ---- the place where lost things go
@D
def lostdoor(b):
    b.put(64,136,-6,10,0,6,'stone2',1);b.put(68,132,-2,8,6,112,'lostp2',lambda X,Y,Z:(X<71)*1-(X>129)*1);b.put(75,125,-5,-1,8,104,'lostp',lambda X,Y,Z:((X-75)%25<2)*-2+((Z%24)<2)*-1);b.ball(118,-7,54,3,3,3,'gold',2);b.put(90,111,-7,-5,80,94,'gold',0,lambda X,Y,Z:np.abs((X-100)**2/90.+(Z-87)**2/40.-.8)<.35);R=np.random.default_rng(3)
    for i in range(34): b.ball(70+R.random()*62,-7,10+R.random()*98,1,1,1,'starv',int(R.integers(1,4)))
    vine(b,[(66,-6,4),(64,-6,60),(70,-6,112),(104,-6,118)],'purplej' if 0 else 'pink',5,3,'leaf2',.8);b.lights.append((100,-10,60,90))
def lpile(k):
    def f(b):
        R=np.random.default_rng(k+4)
        for i in range(46):
            t=i/46;x=100+(R.random()-.5)*70*(1-t*.75);y=(R.random()-.5)*26*(1-t*.6);z=t*34;m=('red','teal2','banana','green','pink','white','lostp','orange2')[int(R.integers(0,8))]
            if k==0: b.ball(x,y,z+4,7,5,2,m,1);b.ball(x+2,y,z+7,4,4,3,m,0);b.put(round(x)-6,round(x)+7,round(y)-6,round(y)-4,round(z)+2,round(z)+3,'white',1)     # shoes, always the left one
            elif k==1: umbrella(b,round(x),round(y),round(z)+4,11,m if m!='white' else 'red','cloth',6)
            else: tube(b,(x,y,z+3),(x+R.integers(-7,8),y,z+3+R.integers(-3,4)),1,'gold',1);b.put(round(x)-3,round(x)+4,round(y)-1,round(y)+1,round(z)+1,round(z)+8,'gold',1,lambda X,Y,Z:np.abs((X-round(x))**2+(Z-round(z)-4)**2-8)<5)
    return f
for k in range(3): add(f'lostpile{k}',lpile(k))
@D
def losttable(b):
    b.put(44,156,-14,16,24,30,'lostp',lambda X,Y,Z:(Z==29)*1);[b.put(x,x+8,-15,-13,10,30,'lostp',lambda X,Y,Z,x=x:(X==x)*1-(X==x+7)*1-1+((x//8)%2),lambda X,Y,Z,x=x:Z>10+np.abs(X-x-3.5)) for x in range(44,156,8)];[b.put(x,x+5,-10,-5,0,24,'lostp2') for x in (48,148)]
    b.ball(76,0,40,9,9,9,'starv',None,round_('starv',76,40,9));b.cyl(76,0,29,33,6,'gold',1);b.put(98,116,-6,8,30,44,'wood',1);b.put(97,117,-7,9,42,46,'gold',1);b.cyl(134,0,30,42,6,'teal2',1);[tube(b,(134,0,42),(134+d,0,58),1,'leaf2') or b.ball(134+d,0,60,3,3,3,'pink',1) for d in (-6,0,7)];b.lights.append((76,-6,40,60))
# ---- big stumps, plain and iron
def bigst(m,top,sd):
    def f(b):
        x,y=100,8
        for a,L in ((-2.9,30),(-.25,30),(-2.2,24),(-1.0,24),(2.6,24),(.5,26)):
            for i in range(24): t=i/23;b.ball(x+np.cos(a)*(15+L*t*.6),y+np.sin(a)*(12+L*t*.4),6*(1-t)**1.5+1,max(1.2,6*(1-t)),max(1.2,5*(1-t)),max(1,5*(1-t)+1),m,(i%5==0)*-1+(t<.5)*1)
        b.cyl(x,y,0,30,20,m,lambda X,Y,Z:((X+(vn(X/5.,Z/13.,sd)*4).astype(int))%6==0)*-2+(X<x-8)*1-(X>x+10)*1,lambda t:20+5*(1-t)**4);b.cyl(x,y,29,32,19,top,lambda X,Y,Z:(np.hypot(X-x,Y-y).astype(int)%4==0)*-2+1);b.cyl(x+5,y-3,31,33,3,top,-3)
        if m=='log': [b.ball(x-18+i*3,y-13+abs(i-6),18+i%3*4,3,2,2,'moss',i%3-1) for i in range(7)];shroom(b,x+18,y-20,0,8,4,'red');shroom(b,x+25,y-17,0,5,3,'red')
        else: [b.ball(x-14+i*7,y-17,10+i%2*9,2,1,4,'starv',2) for i in range(5)]
    return f
M['ironlog']=mat('ironlog','787488');M['irontop']=mat('irontop','b4b0c8');add('bigstump',bigst('log','logend',3));add('ironstump',bigst('ironlog','irontop',6))
# ---- the fence, one tile at a time. 1 right, 2 left, 4 up, 8 down
import farm2 as F
def fmask(k):
    def f(b):
        i=k%6
        def railx(x0,x1):
            for j,z in enumerate((14,31)):
                for x in range(x0,x1): Z0=z+int(rng2(x0//16,j)*2)-round(1.3*np.sin(np.pi*(x-x0)/(x1-x0)));b.put(x,x+1,-8,-4,Z0,Z0+8,'wood',lambda X,Y,Z:(Z>=Z0+6)*1-(Z<=Z0+1)*1-(h2(X//7,Z//2,i*5+j)<.18)*1)
        if k&1: railx(100,117)
        if k&2: railx(84,100)
        if not k&3 and not k&12: railx(86,115)
        for bit,y0,y1 in ((4,0,33),(8,-33,0)):
            if k&bit:
                for z in (14,31): b.put(98,102,y0,y1,z,z+8,'wood',lambda X,Y,Z:(Z==z+7)*2-(X==101)*1)
        F.pole(b,100,0,0,47+i%3*2,5,'log',(0,1,-1)[i%3],i);c=100+(0,1,-1)[i%3];h=47+i%3*2;b.put(c-5,c+6,-5,6,h-1,h+1,'logend',lambda X,Y,Z:(np.hypot(X-c,Y)//1.6%2)*-1+1,lambda X,Y,Z:(X-c)**2+Y*Y<=24)
        if k in (3,1,2) and k!=3: plant(b,100+(4 if k==1 else -4),-9,0,6,3,8,'pink' if k==1 else 'banana',12,seed=k)
        for z in (17,34): b.put(99,101,-9,-8,z,z+2,'iron',1) if k&3 else 0
    return f
rng2=lambda i,j:float(TB[i*13%256,j*29%256]*2-1)
for k in range(16): add(f'fence_{k}',fmask(k))
def one(k): b=B();P2[k](b);shoot(b,k,'p2/',260,300);return k
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: print(len(p.map(one,sys.argv[1:] or list(P2),1)))
