# The farm: home, glasshouse, coop, barn, rice store, windmill and the small things around them. Same little blocks as the shops
from props import *
for n,h,k in [('cream2','fff0cc',dict(d=.5,l=.2)),('butter','ffdc8c',{}),('pane','9cdcf0',dict(d=.5,l=.75)),('pleaf','58b85c',dict(d=.5,l=.4)),('pleaf2','2f9058',dict(d=.5,l=.4)),('barn','d44838',{}),('barn2','b03430',{}),('bslate','5a86c4',{}),('bslate2','4468a8',{}),('tealr','30a8a0',{}),('tealr2','1f8488',{}),('hay','f4cc50',{}),('hay2','dca838',{}),('bam','e4c060',{}),('bam2','c08a40',{}),('oak','cc8844',{}),('oak2','a4602c',{}),('sail','fff4dc',dict(d=.4,l=.15)),('denim','4878c8',{}),('milk','dce8f0',{}),('honeyc','ffb428',{}),('mud','8a5a38',{}),('eggs','fff6e4',dict(d=.4,l=.1)),('orange2','f08838',{}),('greenl','8cd850',{})]:
    if n not in M: M[n]=mat(n,h,**k)
def zl(k): return lambda X,Y,Z:(Z==k)*1
def home(b):
    plinth(b,-2,226,-22,92,9,stones('stone2',8,14,3),tt=lambda X,Y,Z:rt(X//24,(Y+40)//7,3)-((Y+40)%7==0)*2-((X+((Y+40)//7)*9)%24==0)*1)
    # the wing on the left, the porch on the right
    b.put(4,100,6,88,9,86,'dark');b.wall(4,100,0,9,86,planks('cream2',7,sd=1),5);b.put(100,221,30,88,9,84,'dark');b.wall(100,221,26,9,84,planks('butter',7,sd=5),5)
    b.put(100,104,0,28,9,86,'cream2',lambda X,Y,Z:-1-(Z%10==0)*1)
    for x in (2,97): b.put(x,x+5,-3,1,9,86,'white',lambda X,Y,Z,x=x:(X==x)*1-(X==x+4)*1)
    window(b,30,72,0,28,62,'white','red',cols=3,rows=2,sw=12,box='pink');lantern(b,51,-5,90,4,r=60)
    door(b,121,149,26,9,64,'red2','white',arch=9);b.put(118,152,8,25,9,10,'teal',lambda X,Y,Z:((X//4)%2)*-1+(np.abs(Y-16)<2)*2)
    window(b,172,204,26,28,58,'white','red',cols=2,rows=2,sw=10,box='banana')
    # porch posts, rail and roof over everything
    for x in (106,158,215): post(b,x,-16,9,76,'white',6)
    beam(b,100,226,-17,74,'red2',6,6);b.put(100,226,-19,-17,72,77,'white',lambda X,Y,Z:((X%9)<1)*-2+(Z==76)*1,lambda X,Y,Z:np.abs(X%9-4)*1.0<(Z-70))
    rail(b,164,216,-15,9,17,'white',0)
    roof(b,88,236,-26,94,80,60,tile_barrel('red','red2'),ry=42,p=.92,horn=6,flare=3,cap='red2')
    gable(b,51,50,-18,78,86,48,tile_barrel('red','red2',7,10,4),planks('cream2',7,sd=8),trim='white',oh=16,over=10,cap='red2')
    window(b,42,61,-2,100,118,'white','red',cols=2,rows=2,arch=8,sw=0,sill=1)
    chimney(b,184,204,42,58,112,164,'stone2',cap='stone')
    # a chair, pots, logs, things left on the porch
    table(b,188,4,9,8,'oak',12);b.ball(187,3,24,4,3,3,'teal',1);b.put(191,194,2,4,24,26,'teal',1);b.put(183,184,1,3,24,26,'teal',1);b.ball(187,3,28,1,1,1,'gold',1);stool(b,172,4,9,'red',9);stool(b,204,4,9,'red',9)
    pot(b,112,-9,9,5,9,'teal2','pink',7,11,seed=2);pot(b,153,2,9,5,8,'clay',None,9,14,spike=9);pot(b,212,-8,9,4,7,'clay','orange',6,8,seed=6)
    steps(b,116,154,-22,9,2,7);logs(b,229,0,0,3,4,5,34);b.put(228,262,-3,36,0,2,'wood2',-1)
    for x in (14,86): plant(b,x,-31,0,11,6,13,'pink' if x<50 else 'banana',seed=x)
    plant(b,170,-30,0,9,5,9,'pink',seed=5);plant(b,206,-30,0,11,6,12,'orange',seed=7);jar(b,-12,-14,0,8,17,'clay','teal')
    vine(b,[(100,-5,10),(102,-6,52),(96,-20,84),(74,-22,96)],'pink',6,8,dens=.75);barrel(b,-13,16,0,8,24,top='blue')
def inside(u,s,sd,top):   # what grows behind the glass
    u=np.asarray(u,float);s=np.asarray(s,float);u,s=np.broadcast_arrays(u,s);m=np.full(u.shape,-1);t=np.zeros(u.shape,int);R=np.random.default_rng(sd)
    for i in range(-1,18):
        c=i*15+R.integers(-2,3);h=top*(.62+.38*R.random());kind=(i*5+sd)%4;FR=['red','banana','orange2','pink'][kind]
        for k in range(9):
            a=np.pi/2+(k-4)*.34;L=h*(.72+.28*np.cos((k-4)*.4));x1=c+np.cos(a)*L*.62;z1=np.sin(a)*L;q=np.clip(((u-c)*(x1-c)+s*z1)/((x1-c)**2+z1**2+1e-6),0,1);d=np.hypot(u-(c+(x1-c)*q),s-z1*q);w=.8+3.4*np.sin(np.pi*np.clip(q*.86+.1,0,1));on=d<w;m=np.where(on,M['pleaf'] if k%2 else M['pleaf2'],m);t=np.where(on,(d<1)*2+(q>.7)*1-((d>w-1.1)&(u>c))*1,t)
        for k in range(4): x=c+R.integers(-6,7);z=h*(.25+.5*R.random());on=(np.abs(u-x)+np.abs(s-z)<2.6);m=np.where(on,M[FR],m);t=np.where(on,1+((u<x)&(s>z))*1,t)
    return m,t
def glasst(sd,rows=22,cols=18,off=0,top=0):
    def f(u,s):
        fr=(((u+off)%cols)<2)|((s%rows)<2);pm,pt=inside(u,s,sd,top) if top else (np.full(np.broadcast(u,s).shape,-1),0);q=(u*1.+s*1.1)%58;g=(q<8)|((q>11)&(q<14));L=pm>=0
        t=np.where(fr,1-(((u+off)%cols)==1)*1,np.where(L,pt+g*1,np.where(g,2,((s%rows)>rows-5)*-1+((u+s)%cols<cols//2)*0)));return 1.4*fr,np.where(fr,M['white'],np.where(L,pm,M['pane'])),t
    return f
def glass(b):
    b.put(0,224,-6,92,0,6,'stone2',lambda X,Y,Z:rt(X//14,Y//10,3)-(X%14==0)*2);b.wall(4,220,0,4,28,bricks(3),5);b.put(4,220,5,88,4,28,'brick',-1);b.put(2,222,-3,4,26,30,'stone2',lambda X,Y,Z:(Z==29)*1-(X%17==0)*2)
    g=glasst(3,top=38)
    def tex(X,Z): d,m,t=g(X-4,Z-30);d=np.broadcast_to(d,np.broadcast(X,Z).shape);return m,t,d>0
    b.put(4,220,4,88,30,76,'pleaf2',-2);b.wall(4,220,0,30,76,tex,4)
    for x in (2,74,144,217): b.put(x,x+5,-3,2,28,78,'white',lambda X,Y,Z,x=x:(X==x)*1-(X==x+4)*1)
    b.put(0,224,-4,2,74,79,'white',lambda X,Y,Z:(Z==78)*1-(Z==74)*1)
    g2=glasst(8,24,18,4,top=26);roof(b,-4,228,-8,92,78,50,lambda u,s:g2(u,s),ry=42,trim='white',cap='white',scal=0,p=.94)
    for x in range(6,226,30): b.ball(x,42,131,2,2,3,'gold',1);b.put(x,x+1,42,43,133,137,'gold',1)
    # the way in
    b.put(82,142,-18,0,0,8,'stone2',lambda X,Y,Z:rt(X//12,Y//8,2)-(X%12==0)*2);b.put(84,140,-13,2,8,72,'pleaf2',-2);b.wall(84,140,-16,8,72,lambda X,Z:(lambda d,m,t:(m,t,np.broadcast_to(d,np.broadcast(X,Z).shape)>0))(*glasst(5,16,14,top=30)(X-84,Z-8)),4)
    for x in (82,137): b.put(x,x+5,-19,-14,8,76,'white',lambda X,Y,Z,x=x:(X==x)*1-(X==x+4)*1)
    door(b,98,126,-16,8,62,'teal2','white',two=1,lite=1);gable(b,112,28,-24,34,74,28,lambda u,s:glasst(2,13,12)(u,s),lambda X,Z:(lambda d,m,t:(m,t,np.broadcast_to(d,np.broadcast(X,Z).shape)>0))(*glasst(7,12,14)(X-84,Z-74)),trim='white',oh=8,over=7,fin='gold')
    steps(b,96,128,-18,8,2,6)
    pot(b,70,-14,0,8,13,'clay','pink',10,13,seed=4);pot(b,154,-14,0,8,13,'clay','orange',10,13,seed=8);b.put(168,206,-16,-4,0,10,'oak',lambda X,Y,Z:((Z)%5==0)*-2+(Z==9)*1);b.put(170,204,-14,-6,9,11,'soil');[plant(b,x,-10,10,5,3,6,f,seed=x) for x,f in ((176,None),(187,'red'),(198,None))]
    b.cyl(24,-12,0,14,7,'zinc',lambda X,Y,Z:(X<21)*1-(X>28)*1+(Z>11)*1);tube(b,(31,-12,4),(40,-12,13),1.6,'zinc',1);b.ball(41,-12,14,3,2,2,'zinc',1);b.put(19,30,-13,-11,14,20,'zinc',1,lambda X,Y,Z:((X-24)**2+(Z-14)**2<=30)&((X-24)**2+(Z-14)**2>14))
    for x in (44,196): b.lights.append((x,-2,52,'w'))
    b.lights.append((112,-20,44,'w'));vine(b,[(3,-6,6),(2,-6,60),(10,-8,86)],'pink',5,3,dens=.7)
RO=['......rr....','.....rrr....','g....gggo...','gg...ggg....','ggg.gggr....','.gggggggg...','.ggggggg....','..ggggg.....','....g.......']
def rooster(b,x,y,z):
    b.put(x,x+2,y,y+2,z,z+16,'iron',1);b.put(x-9,x+11,y,y+1,z+5,z+7,'iron',1);b.put(x+9,x+13,y,y+1,z+4,z+8,'gold',1)
    for j,r in enumerate(RO):
        for i,c in enumerate(r):
            if c!='.': b.put(x-10+i*2,x-8+i*2,y,y+2,z+32-j*2,z+34-j*2,{'g':'gold','r':'red','o':'orange'}[c],1+(j<5)*1-(i<4)*1)
def coop(b):
    b.put(0,160,-6,76,0,4,'stone',lambda X,Y,Z:rt(X//13,Y//9,4)-(X%13==0)*2)
    for x in (8,52,100,146):
        for y in (0,66): b.put(x,x+7,y,y+7,0,15,'stone2',lambda X,Y,Z,x=x:(X==x)*1-(X==x+6)*1)
    b.put(6,154,2,72,4,15,'dark');b.put(4,156,-4,74,14,18,'oak',lambda X,Y,Z:(Z==17)*1-(X%11==0)*1);b.put(8,152,4,72,18,68,'dark');b.wall(8,152,2,18,70,planks('cream2',7,sd=2),5)
    for x in (6,68,148): b.put(x,x+6,-1,3,18,70,'tealr2',lambda X,Y,Z,x=x:(X==x)*2-(X==x+5)*1)
    door(b,82,108,2,18,62,'tealr2','white',arch=8);window(b,120,140,2,34,54,'white','tealr2',cols=2,rows=2,sw=0,box='banana')
    # the hens' own little door with a ramp, and the nests behind wire
    b.dig(16,36,-1,8,18,42,w=lambda X,Y,Z:(Z<34)|((X-25.5)**2/100.+(Z-34)**2/64.<=1));b.put(16,36,7,9,18,42,'dark');b.put(13,39,-1,2,18,46,'white',1,lambda X,Y,Z:~((Z<34)&(X>=16)&(X<36)|((X-25.5)**2/100.+(Z-34)**2/64.<=1))&((Z<34)|((X-25.5)**2/169.+(Z-34)**2/121.<=1)))
    b.put(17,35,4,6,18,26,'hay',lambda X,Y,Z:rt(X,Z,4)+1)
    for i in range(30): b.put(15,37,-4-i,-3-i,max(1,17-i*.6),max(3,19-i*.6),'oak',1-(i%6==0)*3)
    b.dig(43,65,-1,8,26,54);b.put(43,65,6,9,26,54,'dark');b.put(43,65,5,7,26,34,'hay',lambda X,Y,Z:rt(X,Z,7)+1);b.ball(54,5,38,7,3,6,'white',1);b.ball(50,2,45,4,3,4,'white',2);b.put(46,48,-1,1,44,46,'orange',1);b.put(49,50,-1,0,46,47,'ink',-2);b.put(48,53,1,3,49,52,'red',1)
    b.put(43,65,1,2,26,54,'milk',1,lambda X,Y,Z:((X+Z)%7==0)|((X-Z)%7==0));b.put(40,68,-1,2,23,57,'white',1,lambda X,Y,Z:(X<43)|(X>=65)|(Z<26)|(Z>=54))
    roof(b,-6,166,-18,78,70,50,tile_scale('tealr','tealr2',10,9,4),ry=32,p=.94,trim='white',cap='tealr2',flare=3)
    b.put(66,96,20,46,108,132,'cream2',0);b.wall(66,96,17,108,132,planks('cream2',6,sd=5),3);b.put(74,88,15,18,112,128,'dark',lambda X,Y,Z:(Z%4<2)*3);b.put(72,90,14,16,110,130,'white',1,lambda X,Y,Z:(X<74)|(X>=88)|(Z<112)|(Z>=128));roof(b,60,102,12,52,131,18,tile_scale('tealr','tealr2',8,7,5),ry=32,trim='white',cap='tealr2',scal=0);rooster(b,80,30,148)
    b.put(80,110,-22,-19,66,92,'wood2',lambda X,Y,Z:(Z>89)*1);b.put(83,107,-24,-22,69,89,'paper',1);b.ball(95,-24,78,6,2,8,'eggs',0,lambda X,Y,Z:((X-95)*.7-(Z-78)*.8<-3)*1-((X-95)*.7-(Z-78)*.8>4)*2)
    b.put(118,146,-14,-2,0,9,'oak',lambda X,Y,Z:(Z==8)*1-(X%9==0)*1);b.dig(120,144,-12,-4,6,9);b.put(120,144,-12,-4,5,8,'hay',lambda X,Y,Z:rt(X,Y,3)+1);[b.ball(x,-8,9,2,2,3,'eggs',0) for x in (126,132,138)]
    lantern(b,113,-8,66,4,r=64);plant(b,64,-14,0,9,5,9,'pink',seed=3);sack(b,-4,-4,0,'sack','banana');sack(b,152,-10,0);plant(b,164,-2,0,8,5,9,'banana',seed=9)
def hb(b,x,y,z,w=26,d=16,h=14):   # a bale of hay with two strings
    b.put(x,x+w,y,y+d,z,z+h,'hay',lambda X,Y,Z:rt(X//2,(Z+Y//2)//2,3,.26,.74)+(Z==z+h-1)*1-(Z==z)*1);[b.put(q,q+2,y-1,y+d,z,z+h+1,'red2',1) for q in (x+6,x+w-8)]
    for i in range(5): b.put(x+int(h2(i,x)*w),x+int(h2(i,x)*w)+2,y-2,y,z+int(h2(i,x+3)*h),z+int(h2(i,x+3)*h)+1,'hay',2)
def barn(b):
    b.put(-2,194,-6,104,0,5,'stone',lambda X,Y,Z:rt(X//15,Y//10,6)-(X%15==0)*2);b.put(6,186,6,100,5,76,'dark');b.wall(4,188,0,5,20,stones('stone2',8,14,9),5);b.wall(4,188,0,20,76,boards('barn',8,sd=3),5)
    H=lambda d:np.where(d<62,156-34*d/62.,122-56*(d-62)/40.);xc=96
    b.wall(0,192,0,74,156,boards('barn',8,sd=3),5,lambda X,Z:Z<H(np.abs(X-xc)));b.put(8,184,6,96,74,150,'dark',0,lambda X,Y,Z:Z<H(np.abs(X-xc))-4)
    tx=tile_scale('bslate','bslate2',10,9,7)
    def fn(X,Y): q=np.abs(X-xc);s=np.where(q<62,q*1.14,70.7+(q-62)*1.72);d,m,t=tx(Y+300,170-s);return H(q)+4+d,m,t-(X>xc)*1-(q>62)*1,True
    b.hf(xc-104,xc+105,-14,104,fn,6)
    b.hf(xc-104,xc+105,-16,-12,lambda X,Y:(H(np.abs(X-xc))+6,M['white'],(np.abs(X-xc)%9<1)*-1+(X<xc)*1,True),9);b.hf(xc-3,xc+4,-15,104,lambda X,Y:(163-np.abs(X-xc)*.6,M['bslate2'],((Y+20)%9==0)*-2+1,True),6)
    for q in (-62,62): b.hf(xc+q-2,xc+q+3,-15,104,lambda X,Y:(H(np.abs(X-xc))+8,M['bslate2'],1-((Y+20)%9==0)*2,True),4)
    for x in (4,183): b.put(x,x+5,-3,1,5,76,'white',lambda X,Y,Z,x=x:(X==x)*1-(X==x+4)*1)
    b.put(4,188,-3,1,74,79,'white',lambda X,Y,Z:(Z==78)*1-(Z==74)*1)
    # the big doors
    b.put(56,136,-3,2,5,66,'white',lambda X,Y,Z:(Z>62)*1);
    for x in (60,97):
        w=35;b.put(x,x+w,-5,-2,5,62,'barn2',lambda X,Y,Z,x=x:rt((X-x)//6,0,x)-((X-x)%6==0)*2)
        b.put(x,x+w,-6,-4,5,62,'white',1,lambda X,Y,Z,x=x:(X<x+4)|(X>=x+w-4)|(Z<9)|(Z>=58)|(np.abs((Z-9)-(X-x)*49/w)<3)|(np.abs((58-Z)-(X-x)*49/w)<3))
    b.put(93,95,-8,-5,28,36,'gold',1);b.put(97,99,-8,-5,28,36,'gold',1)
    for x0 in (20,150): window(b,x0,x0+22,0,34,54,'white','bslate2',cols=2,rows=2,sw=0,box='pink' if x0<50 else 'banana')
    # hay loft with its beam and rope
    b.dig(80,112,-3,8,94,126);b.put(80,112,6,10,94,126,'dark');b.put(80,112,0,8,94,110,'hay',lambda X,Y,Z:rt(X//2,Z//2,5)+1);[b.ball(x,-1,110,5,3,4,'hay',1) for x in (84,92,101,108)];b.put(76,116,-3,1,90,130,'white',1,lambda X,Y,Z:(X<80)|(X>=112)|(Z<94)|(Z>=126))
    b.put(94,98,-30,0,136,141,'oak2',lambda X,Y,Z:(Z==140)*1);b.put(95,97,-29,-27,112,136,'rope',lambda X,Y,Z:(Z%3==0)*-1+1);b.put(92,100,-30,-26,106,112,'iron',1,lambda X,Y,Z:(X<94)|(X>97)|(Z<108))
    lantern(b,48,-10,72,5,r=74);lantern(b,144,-10,72,5,r=74);rooster(b,95,20,164)
    hb(b,-22,-6,0);hb(b,-20,-4,14,24,15,13);hb(b,192,-8,0);hb(b,164,-24,0,24,14,12)
    for x in (32,45): b.cyl(x,-14,0,15,6,'milk',lambda X,Y,Z,x=x:(X<x-2)*1-(X>x+3)*2+(Z%7==0)*-1,lambda t:6-np.clip(t-.72,0,1)*9);b.cyl(x,-14,15,18,4,'milk',1)
    plant(b,12,-13,0,9,5,9,'pink',seed=2);plant(b,214,-14,0,8,5,9,'pink',seed=4)
def silo(b):
    x,y=48,32
    for i in range(8): a=i/8*6.283+.2;b.ball(round(x+np.cos(a)*30),round(y+np.sin(a)*26),5,7,6,8,'stone2',(i%2)*1-1)
    b.cyl(x,y,12,17,38,'oak',lambda X,Y,Z:(Z==16)*1-(X%9==0)*1)
    def tw(X,Y,Z): a=np.arctan2(Y-y+.5,X-x+.5)*35;q=np.floor(a/6);r=Z//4;hoop=((Z-17)%24<4);e=((q+r)%2==0);return np.where(hoop,((Z-17)%24==3)*2-((Z-17)%24==0)*2,np.where(e,1,-1)-((Z%4)==0)*1)
    b.cyl(x,y,17,92,36,lambda X,Y,Z:np.where((Z-17)%24<4,M['bam2'],M['bam']),tw,lambda t:34+3*np.sin(np.pi*t))
    ts=tile_straw('straw',4,11)
    def cone(X,Y): q=np.sqrt((X-x+.5)**2+((Y-y+.5)*1.02)**2);d,m,t=ts((np.arctan2(Y-y+.5,X-x+.5)+4)*40,(54-q)*1.75);return 86+78*(1-q/54.)**1.0+d,m,t,q<=53+h2((np.arctan2(Y-y+.5,X-x+.5)+4)*14,1,3)*4-2
    b.hf(x-56,x+57,y-56,min(y+57,130),cone,7);b.cyl(x,y,160,168,5,'red2',1,lambda t:5-2*t);b.ball(x,y,170,3,3,4,'gold',1)
    b.put(x-13,x+13,y-40,y-30,40,80,'oak2',lambda X,Y,Z:(Z>77)*1);b.put(x-10,x+10,y-42,y-36,42,76,'oak',lambda X,Y,Z:rt((X-x)//5,0,3)-((X-x)%5==0)*2);[b.put(x-10,x+10,y-43,y-41,z,z+3,'oak2',1) for z in (49,66)];b.put(x+5,x+7,y-45,y-42,56,60,'gold',2)
    for s in (-10,8): tube(b,(x+s,y-44,42),(x+s,y-62,0),1.7,'oak',1)
    for i in range(7): b.put(x-9,x+10,int(y-44-i*2.6)-1,int(y-44-i*2.6)+2,37-i*6,40-i*6,'oak',lambda X,Y,Z:1-(X%7==0)*1)
    sack(b,86,-8,0,'sack','rice' if 'rice' in M else 'white');sack(b,96,-14,0);sack(b,90,-12,13);plant(b,4,-14,0,9,5,9,'banana',seed=2);basket(b,14,-20,0,7,'banana',3,8);lantern(b,x-22,y-44,80,4,r=60)
def mill(b):
    x,y=64,40
    b.cyl(x,y,0,4,50,'stone',lambda X,Y,Z:rt(X//13,Y//9,2)-(X%13==0)*2);ring(b,x,y,4,50,30,43,'stone2',9,16,3);b.cyl(x,y,4,50,34,'dark')
    door(b,x-12,x+12,y-45,4,42,'oak2','stone2',arch=8,lite=1);b.dig(x-12,x+12,y-52,y-46,0,4) if 0 else steps(b,x-15,x+15,y-46,4,1,6)
    # balcony
    b.cyl(x,y,50,54,54,'oak',lambda X,Y,Z:(Z==53)*1-((np.arctan2(Y-y+.5,X-x+.5)*54).astype(int)%9==0)*2)
    def rl(X,Y,Z): q=np.sqrt((X-x+.5)**2+(Y-y+.5)**2);a=np.arctan2(Y-y+.5,X-x+.5)*52;return (q>50)&(q<=53.5)&((Z>=65)|(Z<57)|((a%9)<3))
    b.put(x-55,x+56,y-55,y+56,54,68,'white',lambda X,Y,Z:(Z==67)*1-(Z==65)*1,rl)
    for s in (-1,1): tube(b,(x+s*40,y-34,36),(x+s*49,y-40,51),2,'oak2')
    # the tower: pale boards that lean in
    r=lambda t:37-11*t
    b.cyl(x,y,54,150,38,'cream2',lambda X,Y,Z:(lambda a:rt(a//.27,0,4)-((a%.27)<.05)*2)(np.arctan2(Y-y+.5,X-x+.5)+4)-((Z-54)%33==0)*2,r)
    for z in (54,118): b.cyl(x,y,z,z+5,40,'red',lambda X,Y,Z,z=z:(Z==z+4)*1,lambda t,z=z:r((z-54)/96)+1.6)
    window(b,x-9,x+9,y-33,78,98,'white','red',cols=2,rows=2,arch=8,sw=7,sill=1,box='pink')
    def dome(X,Y): q=np.sqrt((X-x+.5)**2+(Y-y+.5)**2);d,m,t=tile_scale('red','red2',8,8,3)((np.arctan2(Y-y+.5,X-x+.5)+4)*26,(33-q)*1.6);return 148+40*np.clip(1-(q/33.)**1.7,0,1)**.8+d,m,t,q<=32.5
    b.hf(x-35,x+36,y-35,y+36,dome,8);b.cyl(x,y,146,150,33,'white',lambda X,Y,Z:(Z==149)*1);b.ball(x,y,191,3,3,4,'gold',1);b.put(x,x+1,y,y+1,194,202,'gold');b.put(x+1,x+9,y,y+1,196,202,'red',1,lambda X,Y,Z:(X-x)<=9-(np.abs(Z-199)*1))
    b.put(x-4,x+5,y-44,y-20,146,155,'oak2',lambda X,Y,Z:(Z==154)*1-(X==x+4)*1)
    jar(b,14,-20,0,9,18,'clay','cream2');sack(b,110,-14,0);sack(b,121,-18,0,'sack','white');sack(b,115,-17,13);pot(b,96,-22,0,6,9,'clay','pink',8,10,seed=4);plant(b,28,-22,0,8,5,8,'banana',seed=6);lantern(b,x+20,y-49,50,4,r=66)
def scare(b):
    b.put(98,103,0,5,0,60,'oak2',lambda X,Y,Z:(X==98)*1);b.put(72,129,0,4,46,50,'oak2',1)
    b.cyl(100,2,20,46,11,'denim',lambda X,Y,Z:(X<95)*1-(X>106)*1+((X//5+Z//6)%2)*1,lambda t:11-2.5*t);b.put(96,105,-11,-7,26,34,'orange2',lambda X,Y,Z:((X==96)|(X==104)|(Z==26)|(Z==33))*-2+1)
    for s in (-1,1): tube(b,(100+s*8,1,44),(100+s*22,0,46),4,'denim',lambda X,Y,Z:((X//4)%2)*1);[tube(b,(100+s*24,0,46+k),(100+s*30,-1,46+k*2.4),1,'hay',1) for k in (-1,0,1)]
    for i in range(9): b.put(90+i*2,92+i*2,-6,-3,14+int(h2(i,3)*5),22,'hay',i%2)
    b.ball(100,0,58,11,9,10,'sack',0,round_('sack',100,58,9));b.put(94,97,-10,-7,58,62,'ink',-1);b.put(104,107,-10,-7,58,62,'ink',-1);b.put(94,95,-11,-9,61,62,'white',3);b.put(104,105,-11,-9,61,62,'white',3);b.ball(92,-6,55,2,2,1,'blush',1);b.ball(109,-6,55,2,2,1,'blush',1);[b.put(q,q+2,-10,-7,53-(q in(98,102))*1-(q==100)*1,54-(q in(98,102))*1-(q==100)*1+1,'ink',-1) for q in (96,98,100,102,104)];b.ball(100,-10,57,1,1,1,'orange',1)
    b.put(88,113,-8,9,46,50,'red',lambda X,Y,Z:(Z==49)*1+(X%6==0)*1);b.put(104,109,-10,-7,36,47,'red',1)
    b.cyl(100,5,68,71,20,'straw',lambda X,Y,Z:rt(X//3,Y//3,4)+1);b.cyl(100,5,71,86,12,'straw',lambda X,Y,Z:rt(X//2,Z//3,6)+(X<96)*1-(X>106)*1,lambda t:12-6*t*t);b.cyl(100,5,71,75,12,'red',lambda X,Y,Z:(X<96)*1,lambda t:12.4)
    flower(b,108,-8,74,'banana');b.ball(112,-2,49,3,2,3,'ink',1) if 0 else None
def fpost(b): b.put(97,104,-3,4,0,30,'cream2',lambda X,Y,Z:(X==97)*1-(X>=102)*1-(h2(X,Z//7,2)<.10)*1);[b.put(97+i,104-i,-3+i,4-i,30+i,31+i,'cream2',1) for i in range(3)];b.ball(94,-3,1,4,2,3,'leaf',1);b.ball(107,-3,1,3,2,2,'leaf2',1)
def frail(b):
    for z in (10,20): b.put(84,116,-1,2,z,z+5,'cream2',lambda X,Y,Z,z=z:(Z==z+4)*1-(Z==z)*1-(h2(X//6,z,4)<.16)*1)
def fside(b):   # a fence that runs away from us, one tile long
    for z in (10,20): b.put(99,102,-16,16,z,z+5,'cream2',lambda X,Y,Z,z=z:(Z==z+4)*1-(h2(Y//6,z,4)<.16)*1)
def gate2(b):
    for x in (66,128): b.put(x,x+8,-4,5,0,40,'oak',lambda X,Y,Z,x=x:(X==x)*1-(X>=x+6)*1-(h2(X,Z//8,5)<.1)*1);b.put(x-1,x+9,-5,6,40,43,'red2',1);b.ball(x+3.5,0,46,3,3,3,'gold',1)
    b.put(60,142,-2,3,56,60,'oak2',1) if 0 else None
def sellbox(b):
    b.put(66,134,-12,18,0,4,'oak2',-1);b.put(68,132,-14,16,3,26,'oak',lambda X,Y,Z:rt((Z-3)//6,X//21,3)-((Z-3)%6==0)*2)
    for x in (68,97,128): b.put(x,x+4,-16,-13,3,27,'oak2',lambda X,Y,Z,x=x:(X==x)*1)
    b.put(66,134,-17,-13,24,28,'oak2',lambda X,Y,Z:(Z==27)*1);b.hf(66,134,-16,20,lambda X,Y:(28+(Y+16)*.34,M['red'],((X-66)//8%2)*1-((X-66)%8==0)*1-(Y<-13)*1,True),4);b.put(66,134,18,21,24,42,'red2',0);b.put(96,105,-19,-16,18,27,'gold',lambda X,Y,Z:((X==100)&(Z<24)&(Z>20))*-4+1)
    b.put(76,90,-17,-14,9,20,'paper',1);b.cyl(83,-17,11,12,1,'gold') if 0 else b.put(79,87,-18,-16,11,19,'gold',1,lambda X,Y,Z:(X-82.5)**2+(Z-14.5)**2<15)
def mailbox(b):
    b.put(98,102,0,4,0,26,'oak2',lambda X,Y,Z:(X==98)*1);b.put(88,113,-7,11,26,34,'red',lambda X,Y,Z:(X==88)*1-(X==112)*1);b.put(88,113,-7,11,34,42,'red',lambda X,Y,Z:(Z>39)*1-(X>108)*1,lambda X,Y,Z:((X-100)/12.6)**2+((Z-34)/8.)**2<=1);b.put(90,111,-8,-6,28,38,'red2',0,lambda X,Y,Z:((X-100)/10.6)**2+((Z-33)/6.5)**2<=1);b.put(98,103,-9,-7,33,35,'gold',2);b.put(113,115,0,2,32,46,'cream2',0);b.put(115,121,0,2,41,46,'banana',1);b.put(94,106,-10,-7,27,32,'white',lambda X,Y,Z:(np.abs(X-100)==(32-Z))*-2+1)
    plant(b,92,-6,0,7,4,7,'pink',seed=2);plant(b,109,-5,0,6,4,6,'banana',seed=4)
def hive(b):
    for x in (84,112): b.put(x,x+4,-6,10,0,10,'oak2',lambda X,Y,Z,x=x:(X==x)*1)
    for i,(z,m) in enumerate(((10,'cream2'),(22,'honeyc'),(34,'cream2'))): b.put(82,118,-9,13,z,z+12,m,lambda X,Y,Z,z=z:(Z==z+11)*1-(Z==z)*2-(X>115)*1);b.put(94,106,-11,-9,z+5,z+8,'oak2',1)
    b.put(88,112,-12,-8,11,14,'oak',1);b.put(93,107,-11,-9,14,17,'ink',-1);roof(b,77,123,-14,18,46,9,tile_scale('red','red2',8,7,2),ry=2,trim='white',cap='red2',scal=0);b.ball(100,-10,28,4,1,4,'orange2',1)
    plant(b,80,-12,0,7,4,7,'pink',seed=1);plant(b,120,-10,0,7,4,7,'violet' if 0 else 'banana',seed=2)
def sprink(b): b.cyl(100,0,0,3,8,'stone2',1);b.cyl(100,0,3,16,3,'zinc',lambda X,Y,Z:(X<100)*1-(X>101)*1);b.ball(100,0,17,4,4,3,'teal',1);[tube(b,(100,0,18),(100+s*10,-1,21),1.2,'gold',1) for s in (-1,1)]
def bales(b): hb(b,72,-4,0,30,18,16);hb(b,104,-2,0,30,18,16);hb(b,88,0,16,30,18,16);[b.put(68+i*5,70+i*5,-8+i%3,-6+i%3,0,2,'hay',2) for i in range(14)]
def roll(b):   # a round bale, end on
    b.put(80,121,-6,16,0,41,'hay',lambda X,Y,Z:rt(X//3,Y//2+Z//3,5)+1,lambda X,Y,Z:(X-100)**2+(Z-20)**2<=20.3**2);b.put(80,121,-8,-5,0,41,'hay',lambda X,Y,Z:(lambda q,a:np.where(((q*1.+a*.8)%5)<1.6,-2,1))(np.hypot(X-100,Z-20),np.arctan2(Z-20,X-100)),lambda X,Y,Z:(X-100)**2+(Z-20)**2<=20**2);[b.put(76+i*7,79+i*7,-11+i%3,-9+i%3,0,2,'hay2',2) for i in range(7)]
def wtrough(b):
    b.put(66,134,-8,10,3,18,'stone2',lambda X,Y,Z:rt(X//15,Z//8,4)-((X-66)%15==0)*2+(Z==17)*1);b.dig(69,131,-5,7,12,18);b.put(69,131,-5,7,11,15,'water',lambda X,Y,Z:(vn((X+90)/7.,(Y+90)/2.2,3)>.6)*2);[b.put(x,x+6,-9,11,0,5,'stone',0) for x in (68,126)]
    b.put(138,142,0,4,0,40,'teal2',lambda X,Y,Z:(X==138)*2);b.put(128,142,0,3,34,38,'teal2',1);b.put(128,131,0,3,28,36,'teal2',1);b.put(129,130,1,2,15,28,'water',2);tube(b,(141,1,40),(150,1,30),1.4,'red',1);b.put(135,145,-3,7,0,5,'stone',1)
def htrough(b):
    for x in (68,126): b.put(x,x+5,-6,8,0,20,'oak2',lambda X,Y,Z,x=x:(X==x)*1)
    b.put(64,136,-8,10,8,20,'oak',lambda X,Y,Z:rt(X//24,Z//6,2)-(Z%6==0)*1+(Z==19)*1);b.dig(67,133,-5,7,14,20);R=np.random.default_rng(3);[b.ball(70+R.integers(0,60),int(R.integers(-3,6)),18+R.integers(0,3),4,3,2,'hay',int(R.integers(0,3))) for i in range(34)];[b.put(q,q+2,-9,-7,14+int(h2(q)*5),22,'hay',2) for q in range(70,130,7)]
def barrow(b):
    wheel(b,72,0,11,10,'tyre','red',8,4,3);b.put(80,124,-9,10,14,28,'teal',lambda X,Y,Z:(Z==27)*1-(X>120)*1+(X<84)*1,lambda X,Y,Z:(X>=80+(28-Z)*.5)&(X<=124-(28-Z)*.4));tube(b,(72,-6,11),(144,-6,24),1.7,'oak',1);tube(b,(72,8,11),(144,8,24),1.7,'oak');b.put(112,115,-8,-5,0,16,'oak2',0)
    R=np.random.default_rng(5)
    for i in range(16): x,y=86+R.integers(0,34),R.integers(-6,8);k=i%3;fruit(b,x,y,29+R.integers(0,4),4+(k==0),['orange2','melon','red'][k])
    [b.ball(x,-7,33,3,2,3,'leaf',2) for x in (90,104,117)]
def harvest(b):
    crate(b,70,-2,0,30,20,14,'pale','red',3);crate(b,102,0,0,30,20,14,'pale','orange2',5);crate(b,86,4,14,30,16,13,'oak','banana',7);basket(b,76,-13,0,9,'purple',4,9)
def nest(b):
    b.cyl(100,0,0,6,12,'hay',lambda X,Y,Z:rt(X//2,Z+Y//2,3)+1,lambda t:10+2.5*t);b.cyl(100,0,4,7,8,'hay2',-1);[b.ball(x,y,8,3,3,4,m,0,round_(m,x,8,3)) for x,y,m in ((96,2,'eggs'),(103,2,'terra'),(100,-3,'eggs'))]
def clothes(b):
    for x in (56,142): b.put(x,x+4,0,4,0,60,'oak2',lambda X,Y,Z,x=x:(X==x)*1);b.put(x-5,x+9,0,3,54,58,'oak2',1)
    for i in range(86): z=57-round(5*(1-((i-43)/43.)**2));b.put(57+i,58+i,1,2,z,z+1,'cream2',1)
    def hang(x,w,h,m,t,k=None): b.put(x,x+w,0,3,54-h-(4 if 70<x<120 else 2),54-(4 if 70<x<120 else 2),m,t,k);[b.put(q,q+2,-2,0,50-(2 if 70<x<120 else 0),55-(2 if 70<x<120 else 0),'pale',2) for q in (x+1,x+w-3)]
    hang(63,16,24,'white',lambda X,Y,Z:((X-63)%5==0)*-1+(Z<34)*(-1));hang(84,20,18,'teal',lambda X,Y,Z:((Z//4)%2)*1,lambda X,Y,Z:(Z>41)|((X>=88)&(X<100)));hang(108,14,22,'denim',lambda X,Y,Z:(X==115)*-2+(Z>46)*1,lambda X,Y,Z:~((np.abs(X-115)<1)&(Z<40)));hang(126,13,14,'orange2',lambda X,Y,Z:((X-126)%4<2)*2)
def nameb(b):
    for x in (74,122): b.put(x,x+5,0,5,0,44,'oak2',lambda X,Y,Z,x=x:(X==x)*1)
    b.put(66,136,-3,2,22,46,'oak',lambda X,Y,Z:rt(X//20,(Z-22)//8,4)-((Z-22)%8==0)*2+(Z==45)*1);b.put(64,138,-4,2,45,49,'red2',1);b.ball(101,-5,34,0,0,0,'gold')
    P={(5,0),(6,0)}
    for i,(dx,h) in enumerate(((-13,0),(-6,-2),(1,-3),(8,-2))):   # a hand of bananas
        for k in range(13): t=k/12;b.ball(round(94+dx*.9+t*2+np.sin(t*2)*4),-4,round(41+h*.3-t*13),2,1,2,'banana',1-(t>.8)*2+(i%2)*1-(t<.1)*2)
    b.put(88,106,-5,-3,41,44,'leaf2',0);plant(b,78,-6,0,8,4,7,'pink',seed=3);plant(b,124,-6,0,8,4,7,'orange',seed=8)
PR={'scare':scare,'fpost':fpost,'frail':frail,'fside':fside,'gate2':gate2,'sellbox':sellbox,'mailbox':mailbox,'hive':hive,'sprink':sprink,'bales':bales,'roll':roll,'wtrough':wtrough,'htrough':htrough,'barrow':barrow,'harvest':harvest,'nest':nest,'clothes':clothes,'nameb':nameb}
BD={'home':home,'glass':glass,'coop':coop,'barn':barn,'silo':silo,'mill':mill}
BP={**BD,**PR}
def one(k): b=B();BP[k](b);shoot(b,k,'f/',260,300);return k
if __name__=='__main__':
    from multiprocessing import Pool;ks=[k for k in BP if not sys.argv[1:] or k in sys.argv[1:] or ('big' in sys.argv and k in BD) or ('small' in sys.argv and k in PR)]
    with Pool(4) as p: print(p.map(one,ks,1))
    from PIL import Image
    x=y=rh=0;im=Image.new('RGB',(1900,1500),(74,140,58))
    for k in ks:
        a=Image.open(f'f/{k}.png').convert('RGBA');v=Image.open(f'f/{k}_pv.png').convert('RGBA');v.putalpha(a.split()[3]);a=v.crop(a.getbbox());a=a.resize((a.size[0]*2,a.size[1]*2),0)
        if x+a.size[0]>1900: x=0;y+=rh+10;rh=0
        im.paste(a,(x,y),a);x+=a.size[0]+20;rh=max(rh,a.size[1])
    im.crop((0,0,1900,min(1500,y+rh+8))).save('ch/fb.png')
