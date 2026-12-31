# the rest of the pieces of room3.py: seats, tables, lamps, tools, plants, and what hangs on the walls
from room3 import *
@add('zabuton')
def _(b): cush(b,84,116,2,28,0,7,'mB');b.ball(100,15,7,2,2,1,'gold',2)
@add('beanbag')
def _(b): b.ball(100,16,11,17,14,12,'mB',0,lambda X,Y,Z:((X-100)*.7-(Z-11)*.8<-7)*1-((X-100)*.7-(Z-11)*.8>9)*1-(np.abs(X-100-(Z-11)*.3)<.8)*1);b.ball(100,20,21,9,8,5,'mB',0,lambda X,Y,Z:(X<98)*1-1);b.ball(100,18,26,2,2,2,'gold',1)
@add('wingchair','wingchair1')
def _(b):
    x0,x1=78,122;[b.put(x,x+4,-3,2,0,7,'mA2',0) for x in (x0+2,x1-6)];b.put(x0+6,x1-6,0,24,6,15,'mB2',0);b.put(x0+4,x1-4,22,31,6,50,'mB',lambda X,Y,Z:(Z>47)*1+(X<x0+7)*1-(((X-100)%11==0)&(Z%9==4))*4-1,lambda X,Y,Z:(((np.abs(X-99.5)-10)/8.)**2+((Z-42)/8.)**2<1)|(np.abs(X-99.5)<10)|(Z<42))
    b.put(x0+8,x1-8,-4,22,15,23,'mB',lambda X,Y,Z:(Z>20)*2+(X<x0+11)*1-(X>x1-12)*1-(Z==15)*1,lambda X,Y,Z:~(((X==x0+8)|(X==x1-9))&((Z==22)|(Y==-4))))
    for x in (x0,x1-9): b.cyl(x+4,0,8,30,4,'mB',lambda X,Y,Z:(X<x+3)*1-(X>x+6)*1);b.put(x,x+9,0,28,7,29,'mB',lambda X,Y,Z:(X<x+2)*1-(X>x+6)*1+(Z>26)*2);b.ball(x+4,-1,28,5,4,4,'mB',1);b.ball(x+4,-5,28,1.6,1,1.6,'gold',1)
@add('seat')
def _(b): b.cyl(100,13,0,16,12,'honey',lambda X,Y,Z:np.where(((X//2+Z//2)%2)==0,-1,0)+(X<94)*1-(X>107)*1,lambda t:10+3*np.abs(t-.5)*2);b.cyl(100,13,15,21,12,'mB',lambda X,Y,Z:(Z==20)*1+(X<95)*1-(X>107)*1,lambda t:12.5-t*2);b.ball(100,13,21,1.6,1.6,1,'gold',2)
@add('lowtable')
def _(b):
    legs(b,72,128,2,24,10);top(b,69,131,0,26,10,14);b.cyl(88,13,14,15,9,'pale',1);b.cyl(86,14,15,23,5,'mB',lambda X,Y,Z:(X<84)*2-(X>89)*1,lambda t:5.4-1.6*t);b.ball(86,14,24,1.6,1.6,1.4,'gold',1);tube(b,(91,13,18),(95,12,22),1,'mB',1);[ (b.cyl(x,y,14,19,3,'cream2',1),b.cyl(x,y,18,19,2,'leaf2',0)) for x,y in ((106,8),(117,16))]
@add('coffee')
def _(b):
    legs(b,71,129,0,26,14);top(b,68,132,-2,28,14,18);b.put(94,118,4,16,18,20,'mB',1);b.put(96,116,3,14,20,22,'cream',lambda X,Y,Z:(Z==20)*-1);b.cyl(82,14,18,25,4,'cream2',lambda X,Y,Z:(X<81)*1);b.cyl(82,14,24,25,3,'choc');pot(b,124,18,18,4,6,'aqua','pink',5,6,seed=3)
@add('dining0','dining1','dining2')
def din(b,k=0):
    b.cyl(100,16,0,3,11,'mA2',1);b.cyl(100,16,3,24,4,'mA2',lambda X,Y,Z:(X<99)*1);b.put(68,132,-2,34,24,28,'mA',lambda X,Y,Z:(Z==27)*1,lambda X,Y,Z:~(((X<71)|(X>128))&((Y<1)|(Y>30))));b.put(71,129,-1,33,28,29,'mB',lambda X,Y,Z:(((X+80)//6+(Y+80)//6)%2)*2-1);b.put(71,129,-4,-2,18,29,'mB',lambda X,Y,Z:(((X+80)//6+Z//6)%2)*2-1,lambda X,Y,Z:np.abs((X-71)%10-4.5)<=(Z-17)*1.5+1);z=29
    if k==0: plate(b,85,12,z,9,'noodle');plate(b,115,12,z,9,'curry');b.cyl(100,22,z,z+9,3,'aqua',1);[b.ball(100+q,22,z+11+abs(q),2,2,2,m,1) for q,m in ((-2,'pink'),(2,'sun'))]
    if k==1: b.cyl(100,14,z,z+7,13,'mA2',lambda X,Y,Z:(X<96)*1,lambda t:8+5*t);[fruit(b,x,y,z+h,4.6,m) for x,y,h,m in ((92,16,9,'red'),(104,18,9,'orange'),(99,10,9,'melon'),(109,11,8,'banana'))]
    if k==2: plate(b,86,14,z,9,'cake');b.cyl(112,16,z,z+10,6,'cloud',lambda X,Y,Z:(X<109)*1-(X>115)*1,lambda t:6.6-2*t);b.ball(112,16,z+11,1.6,1.6,1.4,'mB',1);b.cyl(101,6,z,z+5,3,'mB',1)
X3['dining1']=lambda b:din(b,1);X3['dining2']=lambda b:din(b,2)
@add('console')
def _(b):
    x0,x1=54,146;bx(b,x0,x1,2,24,6,34,'mA2',7);top(b,x0-2,x1+2,-1,26,34,38);[b.put(x,x+5,0,4,0,6,'mA2',-1) for x in (x0+2,x1-7)]
    for i in range(3): x=x0+3+i*29;b.put(x,x+28,0,2,9,31,'mA',lambda X,Y,Z:np.where((X==x)|(Z==30),2,np.where((X==x+27)|(Z==9),-2,0)));b.put(x+10,x+18,-2,0,19,21,'gold',1)
    z=38;pot(b,70,12,z,6,9,'mB','pink',9,10,seed=4);[ (bx(b,x,x+w,12,15,z,z+h,'gold'),b.put(x+2,x+w-2,11,12,z+2,z+h-2,m,lambda X,Y,Z:(Z>z+h//2)*1)) for x,w,h,m in ((90,14,17,'aqua'),(107,11,14,'peach'))];candle(b,130,12,z,10);candle(b,138,10,z,7)
@add('shoerack')
def _(b):
    x0,x1=69,131;[bx(b,x,x+4,0,20,0,28,'mA2') for x in (x0,x1-4)];[top(b,x0+2,x1-2,0,20,z,z+3) for z in (4,24)]
    for x,m in ((76,'red3'),(94,'sun'),(112,'aqua')): [ (b.ball(x+q*7,5,10,3,7,3,m,0),b.cyl(x+q*7,11,8,19,3,m,lambda X,Y,Z:(Z>16)*1)) for q in (0,1)]
    [b.ball(80+q*8,8,30,3.4,8,3,'mB',1) for q in (0,1)];pot(b,118,10,27,5,7,'clay',None,6,8,seed=3,spike=7)
@add('trunk')
def _(b):
    x0,x1=69,131;bx(b,x0,x1,0,30,0,22,'mA2',7);b.hf(x0-1,x1+1,-2,32,lambda X,Y:(24+9*np.sqrt(np.clip(1-((Y-15)/17.)**2,0,1)),M['mA'],(X<x0+2)*1-(X%9==0)*1,True),10);b.put(x0-1,x1+1,-2,32,21,24,'mA2',1)
    for x in (x0+7,x1-12): b.put(x,x+5,-2,0,0,24,'gold',lambda X,Y,Z:(X==x)*1);b.hf(x,x+5,-3,33,lambda X,Y:(25.4+9*np.sqrt(np.clip(1-((Y-15)/17.8)**2,0,1)),M['gold'],(X==x)*1,True),2)
    b.put(95,106,-4,-2,15,26,'gold',lambda X,Y,Z:(X<98)*1);b.put(99,102,-5,-4,17,21,'dark')
@add('basket')
def _(b): b.cyl(100,14,0,20,14,'rope',lambda X,Y,Z:np.where(((X+Z)//2)%2==0,-1,0)+(X<94)*1-(X>107)*1+(Z>17)*1,lambda t:11.5+3*t);[b.ball(x,y,z,6,5,5,m,0,round_(m,x,z,6)) for x,y,z,m in ((93,16,22,'mB'),(107,16,22,'cream'),(100,9,23,'sun'),(100,20,25,'aqua'))];tube(b,(112,8,24),(120,2,34),.8,'steel',1)
@add('stairs')
def _(b):   # up to the loft, against the back wall
    n=8
    for i in range(n): x=54+i*11;z=(i+1)*9;b.put(x,x+12,12,48,0,z,'mA2',lambda X,Y,Z:(X==x)*1-((Z%9)==0)*1);b.put(x-1,x+13,9,49,z,z+3,'mA',lambda X,Y,Z:(Z==z+2)*1-(X>x+11)*1)
    for i in range(n): x=59+i*11;z=(i+1)*9+3;b.put(x,x+2,10,12,z,z+22,'mA2',lambda X,Y,Z:(X==x)*1)
    tube(b,(56,11,33),(142,11,103),2.2,'mA',1);bx(b,50,56,8,14,0,36,'mA');b.ball(53,11,38,4,4,4,'gold',1)
@add('hatch')
def _(b):
    b.put(70,130,0,56,0,3,'mA2',lambda X,Y,Z:(X<72)*1);b.put(74,126,4,52,1,4,'dark');[b.put(80,120,y,y+5,3-i,5-i if 0 else 4,'mA',lambda X,Y,Z:1-i) for i,y in enumerate((8,22,36))];b.put(70,130,52,58,0,44,'mA',lambda X,Y,Z:(X%10==0)*-2+(Z>41)*1);[b.put(x,x+4,50,52,0,40,'gold',0) for x in (78,118)];b.ball(100,50,30,4,2,4,'gold',0,lambda X,Y,Z:-1)
@add('pole')
def _(b): b.cyl(100,14,0,116,8,'mA2',lambda X,Y,Z:(X<96)*1-(X>104)*1-(h2(X//2,Z//11,2)<.12)*1);[b.cyl(100,14,z,z+h,10,'rope',lambda X,Y,Z:(Z%2)*-1+1) for z,h in ((30,10),(78,8))];b.cyl(100,14,0,6,11,'mA2',1);b.put(94,107,2,5,52,66,'mB',lambda X,Y,Z:(X<99)*1,lambda X,Y,Z:np.abs(X-100)<=(66-Z)*.5+1)
@add('ladder')
def _(b): [tube(b,(x,6,0),(x+3,26,112),2.2,'mA',1) for x in (87,110)];[tube(b,(88+z*.026,6+z*.18,z),(111+z*.026,6+z*.18,z),1.7,'mA2',1) for z in range(10,110,12)]
@add('hammock')
def _(b):
    for x in (42,154): bx(b,x,x+7,12,19,0,58,'mA',7);b.put(x-3,x+10,9,22,0,4,'mA2',0);b.ball(x+3,15,60,4,4,3,'mA2',1)
    for i in range(3): tube(b,(49,15,50-i*3),(68,6+i*9,33),.8,'rope',1);tube(b,(153,15,50-i*3),(133,6+i*9,33),.8,'rope',1)
    b.hf(66,136,2,30,lambda X,Y:(34-13*np.sqrt(np.clip(1-((X-101)/35.)**2,0,1))*np.clip(1-((Y-16)/20.)**2,.3,1)-3,np.where(((X-66)//6)%2==0,M['mB'],M['cream2']),0*X+(Y<5)*1,True),4);b.put(66,136,0,3,12,36,lambda X,Y,Z:np.where(((X-66)//6)%2==0,M['mB'],M['cream2']),lambda X,Y,Z:-1+(X%6==0)*0,lambda X,Y,Z:(Z<=33-9*np.sqrt(np.clip(1-((X-101)/35.)**2,0,1)))&(Z>=30-17*np.sqrt(np.clip(1-((X-101)/35.)**2,0,1))));b.ball(78,18,32,8,7,5,'cloud',0,lambda X,Y,Z:(X<76)*1)
# ---- lights
@add('lantern')
def _(b): b.put(88,113,4,24,0,4,'mA2',1);b.put(90,111,6,22,4,30,'plamp',lambda X,Y,Z:((Z-4)%9==0)*-1+(X<96)*1);[b.put(x,x+3,y,y+3,4,30,'mA2',0) for x in (89,109) for y in (5,20)];b.put(87,114,3,25,30,33,'mA2',1);b.put(92,109,8,20,33,36,'mA',1);tube(b,(94,14,36),(100,14,44),1.2,'mA2',1);tube(b,(106,14,36),(100,14,44),1.2,'mA2',1)
@add('candelabra')
def _(b):
    b.cyl(100,10,0,3,10,'gold',1);b.cyl(100,10,3,50,2,'gold',lambda X,Y,Z:(X<100)*1);[b.ball(100,10,z,3.4,3.4,2.6,'gold',1) for z in (16,34)]
    for q in (-15,-8,0,8,15): h=54+(15-abs(q))*.5;tube(b,(100,10,46-abs(q)*.2),(100+q,10,h-8+abs(q)*.1),1.3,'gold',1);tube(b,(100+q,10,h-8),(100+q,10,h),1.3,'gold',1);b.cyl(100+q,10,h,h+2,3,'gold',1);candle(b,100+q,10,int(h)+2,9)
@add('arclamp')
def _(b): b.cyl(76,12,0,4,10,'mA2',1);P=curve([(76,12,4),(74,12,50),(90,12,84),(112,12,84),(122,12,70)],16);[tube(b,p,q,1.3,'gold',lambda X,Y,Z:0*X+1) for p,q in zip(P,P[1:])];b.cyl(122,12,54,70,13,'shade',lambda X,Y,Z:(X<117)*1-(X>128)*1,lambda t:14-9*t);b.cyl(122,12,53,55,15,'mB',1)
# ---- tools and machines
@add('engine')
def _(b):
    bx(b,54,146,2,28,0,7,'coal');bx(b,58,116,4,26,7,36,'orange2',9);[b.put(62+i*13,72+i*13,2,4,11,31,'red3',lambda X,Y,Z:(Z%4==0)*-2+1) for i in range(4)]
    for i in range(4): b.cyl(67+i*13,14,36,50,5,'steel',lambda X,Y,Z:(X<65+i*13)*2-(X>69+i*13)*1);b.cyl(67+i*13,14,50,53,3,'gold',1);b.cyl(67+i*13,14,53,58,1.6,'red3',1)
    b.put(118,146,2,8,2,34,'coal',lambda X,Y,Z:(((X-132)*.7-(Z-18)*.8)<-7)*2,RD(132,18,14));b.put(120,144,0,2,4,32,'steel',lambda X,Y,Z:((X-132)**2+(Z-18)**2<20)*2,lambda X,Y,Z:((X-132)**2+(Z-18)**2<=100)&(((X-132)**2+(Z-18)**2<20)|(np.abs(np.sin(np.arctan2(Z-18,X-132)*2.5))<.4)));tube(b,(112,20,40),(112,20,66),2.6,'iron',1);b.cyl(112,20,66,69,4,'iron',1);b.cyl(98,1,22,24,1,'gold') if 0 else b.put(97,108,1,3,20,31,'cream',lambda X,Y,Z:(X==Z+78)*-5+1,RD(102,25,5))
@add('lab')
def _(b):
    legs(b,56,144,2,28,28);bx(b,58,142,24,27,6,28,'mA2');top(b,53,147,-1,30,28,32);z=32;b.cyl(68,14,z,z+4,5,'coal',1);b.ball(68,14,z+13,8,7,8,'flask1',0,lambda X,Y,Z:(Z>z+14)*0+(X<65)*2,);b.cyl(68,14,z+19,z+28,3,'glassy',1);P=curve([(68,14,z+28),(78,14,z+36),(90,14,z+30),(92,14,z+18)],10);[tube(b,p,q,1.1,'glassy',2) for p,q in zip(P,P[1:])];b.cyl(92,14,z,z+15,6,'flask2',lambda X,Y,Z:(X<90)*2,lambda t:7.5-4*t)
    b.put(103,127,12,15,z,z+4,'mA2',1);b.put(103,127,12,15,z+14,z+17,'mA2',1);[b.cyl(107+i*8,13,z+2,z+20,2,m,1) for i,m in enumerate(('gob','flask1','sun'))];b.put(104,122,0,9,z,z+2,'cream',lambda X,Y,Z:((Y%3==0)&(X<118))*-3+1);bx(b,130,142,8,20,z,z+16,'mB');b.put(132,140,6,8,z+3,z+13,'cream',lambda X,Y,Z:(X==Z+88-z+12)*-5+1)
@add('telescope')
def _(b): [tube(b,(100,14,42),(x,y,0),1.7,'mA',1) for x,y in ((86,4),(114,4),(100,28))];b.ball(100,14,44,3.6,3.6,3.6,'gold',1);tube(b,(84,14,34),(112,14,62),4,'brass',1) if 0 else [b.ball(84+t*30,14,36+t*28,r,r,r,m,0,round_(m,84+t*30,36+t*28,r)) for t,r,m in [(i/40.,3+(i>14)*1.2+(i>30)*1.4,'gold' if i in(0,1,14,15,30,31,39,40) else 'mB') for i in range(41)]]
@add('tyres')
def _(b):
    for i in range(3): z=i*11;x=100+[0,2,-1][i];b.cyl(x,15,z,z+10,15,'tyre',lambda X,Y,Z:((Z-z)==9)*2-((X%5==0)&((Z-z)<8))*1+(X<x-6)*1,lambda t:14+2*np.sin(t*np.pi));b.cyl(x,15,z+9,z+10,8,'dark')
    b.cyl(99,15,32,33,8,'tyre2',1);b.cyl(99,15,33,34,4,'dark')
@add('trainset')
def _(b):
    top(b,66,134,-2,36,0,4,'mA2');b.put(68,132,0,34,4,5,'mossy',lambda X,Y,Z:rt(X//2,Y//2,4));E_=lambda X,Y:np.hypot((X-100)/28.,(Y-17)/14.);b.put(70,130,1,33,5,6,'steel',lambda X,Y,Z:0,lambda X,Y,Z:(np.abs(E_(X,Y)-.92)<.05)|(np.abs(E_(X,Y)-.72)<.05));b.put(70,130,1,33,4,5,'mA2',0,lambda X,Y,Z:(np.abs(E_(X,Y)-.82)<.16)&((np.arctan2(Y-17,X-100)*9).astype(int)%2==0))
    bx(b,84,96,2,9,6,14,'red3');b.cyl(86,5,14,19,2,'coal',1);bx(b,91,97,2,9,14,18,'gold');bx(b,99,109,2,9,6,12,'sun');bx(b,111,120,3,10,6,12,'aqua');[b.ball(x,1,7,2,1,2,'coal',1) for x in (87,93,102,107,113,118)];tree(b,100,16,4,'red',1);bx(b,108,118,16,24,5,14,'cream');b.hf(106,120,14,26,lambda X,Y:(20-np.abs(X-113)*.9,M['red3'],0*X,True),3)
@add('cauldron')
def _(b):
    [tube(b,(100+np.cos(a)*13,14+np.sin(a)*9,0),(100+np.cos(a)*9,14+np.sin(a)*7,12),2,'coal',1) for a in (3.6,5.8,1.5)];[tube(b,(90+i*8,8,2),(98+i*6,18,3),2.4,'log',0) for i in range(3)];[b.ball(100+q,8,6+h,3,2,h,'fire',h//2) for q,h in ((-7,4),(0,6),(7,4))]
    b.ball(100,14,23,17,14,14,'coal',0,round_('coal',100,23,16));b.cyl(100,14,30,36,16,'coal',lambda X,Y,Z:(Z==35)*2+(X<94)*1);b.cyl(100,14,34,36,13,'gob',lambda X,Y,Z:((X+Y*2)%9<2)*2);[b.ball(x,y,37,r,r,r,'gob',2) for x,y,r in ((94,12,2.4),(104,17,3),(108,9,1.8))];tube(b,(104,14,36),(114,18,56),1.3,'mA2',1)
@add('oven')
def _(b):   # the baker's: a brick dome with a low arch, loaves cooling on top
    x0,x1=54,146;b.wall(x0,x1,-1,0,40,bricks(5),4);b.put(x0,x1,3,34,0,40,'brick',-1);bx(b,x0-2,x1+2,-5,36,40,45,'stone2');b.wall(x0+8,x1-8,6,45,86,bricks(9),4,lambda X,Z:((X-99.5)/40.)**2+((Z-45)/40.)**2<1);b.put(x0+8,x1-8,10,36,45,86,'brick',-1,lambda X,Y,Z:((X-99.5)/40.)**2+((Z-45)/40.)**2<1)
    b.dig(82,118,3,24,45,68,w=lambda X,Y,Z:((X-99.5)/17.)**2+((Z-45)/21.)**2<1);b.put(82,118,22,26,45,70,'dark',-1);b.put(78,122,3,6,45,72,'stone2',lambda X,Y,Z:((X+Z)%6==0)*-2+1,lambda X,Y,Z:(((X-99.5)/17.)**2+((Z-45)/21.)**2>=1)&(((X-99.5)/21.5)**2+((Z-45)/25.)**2<1))
    for q,(dy,sc) in enumerate(((17,1.),(14,.7))): b.put(84,116,dy,dy+3,45,64,'fire' if q==0 else 'hot',lambda X,Y,Z:[1,3][q],lambda X,Y,Z,q=q,sc=sc:(Z-45)<sc*(16-((X//2*2-99)/4.4)**2*.8)*(.6+.4*np.abs(np.sin(X//2*2*.5+q))))
    b.wall(112,132,20,80,124,bricks(3),14);b.put(109,135,17,37,122,127,'stone2',1);loaf(b,66,4,45,0);loaf(b,134,4,45,1);b.put(x0+14,x1-14,-2,0,6,30,'dark',-1,lambda X,Y,Z:((X-x0)%37>6));[b.ball(q,1,10+r*8,3.6,3,3.6,'logend',0,lambda X,Y,Z,q=q,r=r:((X-q)**2+(Z-10-r*8)**2>6)*-3+1) for q in (74,82,90,111,119,127) for r in (0,1)]
@add('hearth')
def _(b):
    x0,x1=54,146;b.wall(x0,x1,0,0,60,stones('grey',9,15,4,'grey2'),4);b.put(x0,x1,4,30,0,60,'grey2',-1);b.dig(72,128,-2,26,4,44,w=lambda X,Y,Z:(Z<28)|(((X-99.5)/28.)**2+((Z-28)/16.)**2<1));b.put(72,128,24,28,4,46,'dark',-1);b.put(x0-3,x1+3,-9,2,0,5,'stone2',lambda X,Y,Z:(Z==4)*1-(X%17==0)*1);top(b,x0-4,x1+4,-5,30,60,66)
    [tube(b,(82+i*9,8,8),(94+i*8,14,11),3,'log',0) for i in range(3)]
    for q,(dy,sc) in enumerate(((17,1.),(13,.75),(9,.5))): b.put(76,124,dy,dy+3,8,42,'fire' if q<2 else 'hot',lambda X,Y,Z:[0,2,3][q],lambda X,Y,Z,q=q,sc=sc:(Z-8)<sc*(30-((X//2*2-99)/5.)**2*.9)*(.6+.4*np.abs(np.sin(X//2*2*.36+q*1.3))))
    b.lights.append((100,-10,24,200));z=66;b.cyl(68,12,z,z+14,5,'mB',lambda X,Y,Z:(X<66)*1);[b.ball(66+i*3,12,z+17+i%2*3,2.4,2,2.4,'sun',1) for i in range(3)];bx(b,90,110,14,18,z,z+20,'gold');b.put(93,107,12,14,z+3,z+17,'aqua',lambda X,Y,Z:(Z>z+9)*1);candle(b,126,12,z,11);candle(b,134,10,z,8)
@add('altar')
def _(b):   # Old Moss's table under the window: a mossy stone with a crown of leaves, candles, a bowl
    legs(b,56,144,2,26,22);top(b,53,147,0,28,22,26);b.put(74,126,-2,29,26,27,'mB',lambda X,Y,Z:((X+Y)%8==0)*1);b.put(74,126,-4,-2,10,27,'mB',lambda X,Y,Z:(Z%7==0)*2,lambda X,Y,Z:np.abs((X-74)%13-6)<=(Z-9)*1.2);z=27
    b.ball(100,15,z+12,13,9,14,'rock',0,round_('rock',100,z+12,13));b.ball(100,13,z+22,12,8,5,'moss',0,lambda X,Y,Z:rt(X//2,Y//2,3)+1);[b.ball(100+q,5,z+13,1.6,1.4,1.8,'ink',0) for q in (-4,4)];[flower(b,100+q,5,z+24-abs(q)//4,m) for q,m in ((-9,'pink'),(0,'cream'),(9,'pink'))]
    [candle(b,x,y,z,h) for x,y,h in ((64,14,13),(72,8,8),(130,8,8),(138,14,13))];b.cyl(116,4,z,z+5,6,'aqua2',1,lambda t:4+2*t);[b.ball(84+i*4,2,z+2,2.4,2,2,m,1) for i,m in enumerate(('orange','red','orange'))]
@add('loom')
def _(b):
    x0,x1=69,131;[bx(b,x,x+5,6,12,0,86,'mA') for x in (x0,x1-5)];[bx(b,x,x+5,-2,20,0,5,'mA2') for x in (x0,x1-5)];bx(b,x0-2,x1+2,5,13,82,88,'mA');bx(b,x0,x1,4,12,14,19,'mA2');b.cyl(100,8,0,1,1,'dark') if 0 else None
    b.put(x0+7,x1-7,8,9,19,82,'cream',lambda X,Y,Z:-1,lambda X,Y,Z:X%3==0);b.put(x0+6,x1-6,6,9,19,52,lambda X,Y,Z:np.where(((Z-19)//5)%3==1,M['cream2'],np.where(((Z-19)//5)%3==2,M['mB2'],M['mB'])),lambda X,Y,Z:((X+Z)%4==0)*1+(((Z-19)//5%3==1)&(((X-100)%8)<2))*-3);bx(b,x0-1,x1+1,4,8,52,56,'pale');b.put(90,108,2,5,57,62,'mA2',1);[b.ball(q,2,3,4,4,4,m,0,lambda X,Y,Z:((X+Z)%3==0)*-1+1) for q,m in ((86,'mB'),(98,'sun'),(110,'aqua'))]
@add('bolts')
def _(b):
    x0,x1=69,131;[bx(b,x,x+4,2,18,0,74,'mA2') for x in (x0,x1-4)];ms=('red3','sun','aqua','viol','cream','mossy','pink','orange2','navy')
    for j,z in enumerate((8,32,56)): b.put(x0+2,x1-2,2,18,z-4,z,'mA',lambda X,Y,Z:(Z==z-1)*1);[ (b.ball(x0+12+i*19,3,z+8,8,2,8,ms[j*3+i],0,lambda X,Y,Z,i=i:np.where(((np.hypot(X-x0-12-i*19,Z-z-8)).astype(int)%3)==0,-2,1)),b.ball(x0+12+i*19,1,z+8,2,1.4,2,'pale',1)) for i in range(3)]
    top(b,x0-2,x1+2,0,20,72,76)
def dress(k):
    def f(b):
        b.cyl(100,12,0,3,9,'mA2',1);b.cyl(100,12,3,16,2,'mA2',lambda X,Y,Z:(X<100)*1);r=[lambda t:15-13*t**.6 if t<.62 else 5+3*np.sin((t-.62)*8),lambda t:9+2*np.sin(t*5),lambda t:16-12*t if t<.7 else 6+3*(t-.7),lambda t:10-1*t][k];b.put(82,119,-6,30,14,54,'mB',lambda X,Y,Z:(X<95)*1-(X>106)*1-((X-100)%6==0)*1+((Z>17)&(Z<20))*2,lambda X,Y,Z:(X-100)**2+((Y-12)*1.2)**2<=(np.vectorize(r)((Z-14)/40.)+.3)**2)
        b.put(88,113,3,22,36,39,'gold' if k%2 else 'cream',1,lambda X,Y,Z:(X-100)**2+((Y-12)*1.2)**2<=[6,11,7.4,10.4][k]**2);[tube(b,(100+s*7,12,50),(100+s*13,10,38),2.6,'mB',lambda X,Y,Z:0*X+(s<0)*1) for s in (-1,1)] if k!=2 else None;b.cyl(100,12,54,58,3,'pale',1)
        if k==0: b.cyl(100,12,60,62,13,'honey',lambda X,Y,Z:((X+Y)%3==0)*-1+1);b.ball(100,12,64,7,7,5,'honey',1);b.cyl(100,12,62,64,8,'mB',1);b.ball(100,12,59,4,4,3,'pale',0)
        if k==1: b.ball(100,12,61,4.6,4.6,4.6,'pale',0);b.cyl(100,12,63,69,7,'mB',lambda X,Y,Z:(X<97)*1);b.cyl(100,12,62,64,10,'mB',1)
        if k==2: b.ball(100,12,61,4.6,4.6,4.6,'pale',0);[flower(b,round(100+np.cos(a)*7),round(12+np.sin(a)*6),65,m) for a,m in ((3.4,'pink'),(4.1,'cream'),(4.7,'sun'),(5.3,'pink'),(6.,'cream'))]
        if k==3: b.ball(100,12,61,4.6,4.6,4.6,'pale',0);b.cyl(100,12,63,65,9,'navy',1);b.ball(100,12,68,7,7,5,'navy',1)
    return f
for i in range(4): X3[f'mannequin{i}']=dress(i)
@add('gramophone')
def _(b): legs(b,86,114,3,25,20);top(b,84,116,1,27,20,24);bx(b,87,113,4,24,24,34,'mA2');b.cyl(100,14,34,36,10,'coal',lambda X,Y,Z:((X-100)**2+(Y-14)**2<8)*3);b.put(96,104,2,4,27,31,'gold',1);P=curve([(110,18,34),(116,20,46),(108,18,56),(102,14,62)],8);[tube(b,p,q,1.6,'gold',1) for p,q in zip(P,P[1:])];b.put(84,117,4,14,50,84,'gold',lambda X,Y,Z:(((X-100)*.7-(Z-67)*.8)<-5)*1-(((X-100)*.7-(Z-67)*.8)>7)*1+((np.arctan2(Z-67,X-100)*6).astype(int)%2)*1,lambda X,Y,Z:np.hypot(X-100,Z-67)<=7+(14-Y)*.95);b.ball(100,3,67,5,2,5,'choc',0)
@add('umbrellas')
def _(b): b.cyl(100,14,0,24,12,'mA2',lambda X,Y,Z:(X<95)*1-(X>106)*1+((Z>9)&(Z<13))*2,lambda t:10+2*t);b.cyl(100,14,22,24,10,'dark');[ (tube(b,(x,14,20),(x+q,13,58),2.8,m,1),tube(b,(x+q,13,58),(x+q,13,64),.9,'gold',1),b.ball(x+q+2,13,66,3,1.4,1.6,'mA',1)) for x,q,m in ((94,-4,'mB'),(101,0,'aqua'),(106,5,'sun'))]
@add('surfrack','surfrack1')
def _(b): bx(b,86,114,18,24,0,8,'mA2');bx(b,86,114,20,24,34,39,'mA');[bx(b,x,x+4,20,24,0,40,'mA2') for x in (86,110)];b.put(88,113,14,18,4,116,'mB',lambda X,Y,Z:(X<95)*1-(X>106)*1,lambda X,Y,Z:np.abs(X-100)<=12*np.sqrt(np.clip(1-((Z-56)/60.)**2,0,1))**.7);b.put(97,104,13,14,6,114,'cream2',lambda X,Y,Z:(X<99)*1,lambda X,Y,Z:np.abs(X-100)<=11*np.sqrt(np.clip(1-((Z-56)/59.)**2,0,1))**.7);[b.put(90,111,13,14,z,z+4,'cream2',1) for z in (28,84)]
@add('aquarium')
def _(b):
    x0,x1=68,132;bx(b,x0,x1,0,26,0,26,'mA2',7);[b.put(x,x+28,-2,0,4,22,'mA',lambda X,Y,Z:np.where((X==x)|(Z==21),2,np.where((X==x+27)|(Z==4),-2,0))) for x in (x0+3,x0+33)];top(b,x0-2,x1+2,-3,28,26,30);b.put(x0+2,x1-2,16,18,30,66,'slate2',lambda X,Y,Z:(Z>60)*2+((X+Z*2)%19<3)*1);b.put(x0+2,x1-2,2,18,30,35,'sand2',lambda X,Y,Z:rt(X//2,Y//2,4))
    [tube(b,(x,12,34),(x+q,12,34+h),1.5,'leaf',lambda X,Y,Z:0*X+rt(Z//3,0,3)+1) for x,q,h in ((75,3,22),(81,-2,16),(122,-3,24),(127,2,14))];b.ball(103,12,38,8,4,6,'rock',0,round_('rock',103,38,7));[ (b.ball(x,7,z,5,2,3,m,1),b.put(x+4*s,x+4*s+4,6,8,z-3,z+4,m,0),b.put(x-3*s,x-3*s+1,4,6,z,z+1,'ink')) for x,z,m,s in ((90,52,'orange',1),(112,46,'mB',-1),(106,58,'sun',1))]
    [b.put(x,x+2,0,2,30,68,'steel',1) for x in (x0+1,x1-3)];b.put(x0+3,x1-3,0,1,50,66,'glassy',1,lambda X,Y,Z:((X+Z)%31<2)&(X<x0+26));b.put(x0,x1,-1,20,66,70,'mA2',1)
@add('bigvase')
def _(b): b.cyl(100,14,0,38,13,'mB',lambda X,Y,Z:(X<94)*2-(X>107)*1+((Z>16)&(Z<22)&((X+Z)%6<3))*3,lambda t:6+8*np.sin(np.minimum(1,t*1.12)*np.pi*.92)+(t>.92)*3);b.cyl(100,14,36,38,6,'dark');[tube(b,(100,14,36),(100+q,13,36+h),1,'choc',1) for q,h in ((-14,34),(-4,46),(9,40),(17,26))];R=np.random.default_rng(4);[flower(b,round(100+q*t+R.normal()*2),10,round(36+h*t+R.normal()*2),'pink' if i%2 else 'cream') for q,h in ((-14,34),(-4,46),(9,40),(17,26)) for i,t in enumerate((.55,.75,1.))]
@add('orchid')
def _(b): legs(b,88,112,4,24,16);top(b,86,114,2,26,16,19);b.cyl(100,14,19,30,8,'mB',lambda X,Y,Z:(X<97)*1,lambda t:6+2.4*t);[b.ball(100+s*8,12,32,9,3,3,'leaf',lambda X,Y,Z:0) if 0 else b.ball(100+s*8,12,32,9,3,3,'leaf',1) for s in (-1,1)];[ [tube(b,p,q,.8,'leaf2',1) for p,q in zip(P,P[1:])] for P in (curve([(99,13,30),(94,13,52),(84,12,62),(78,12,58)],8),curve([(101,13,30),(104,13,56),(114,12,70),(122,12,66)],8))];[ (b.ball(x-2,10,z,2.6,1.2,2,m,1),b.ball(x+2,10,z,2.6,1.2,2,m,1),b.ball(x,10,z+3,1.6,1.2,2.4,m,1),b.ball(x,9,z,1.2,1,1.2,'sun',1)) for x,z,m in ((79,57,'pink'),(86,62,'pink'),(94,56,'blush'),(105,60,'blush'),(113,69,'pink'),(121,66,'pink'))]
@add('monstera')
def _(b):
    b.cyl(100,14,0,22,13,'mB',lambda X,Y,Z:(X<94)*1-(X>107)*1,lambda t:9.5+4*t);b.cyl(100,14,20,22,11,'soil')
    for i,(x,z,r) in enumerate(((78,50,11),(122,54,12),(88,72,11),(112,78,12),(100,58,12),(72,34,8),(127,36,9))): tube(b,(100,14,22),(x,12,z-3),1,'leaf2',0);b.put(x-r-1,x+r+2,8+i%3,10+i%3,z-r-1,z+r+2,['leaf','leaf2'][i%2],lambda X,Y,Z:(np.abs(X-x)<1)*2+((X-x)-(Z-z)<-4)*1-(np.abs(np.abs(X-x)*.6-(Z-z)%5+1)<.7)*1,lambda X,Y,Z:(((X-x)/r)**2+((Z-z)/(r*.92))**2<=1)&~((np.abs(X-x)>r*.42)&((Z-z+20)%6<1.6))&~((np.abs(X-x)<1.2)&(Z<z-r*.6)))
@add('bonsai')
def _(b): legs(b,85,115,3,25,18);top(b,83,117,1,27,18,21);b.put(87,113,6,22,21,27,'mB',lambda X,Y,Z:(Z==26)*1-(Z==21)*1);b.put(89,111,8,20,26,28,'moss',1);P=curve([(98,14,27),(92,14,36),(104,14,44),(98,14,56)],10);[tube(b,p,q,2.4-i*.03,'choc',lambda X,Y,Z:0*X+(X%3==0)*1) for i,(p,q) in enumerate(zip(P,P[1:]))];tube(b,(102,14,44),(114,13,48),1.3,'choc',1);[plant(b,x,y,z,r,5,5,None,seed=i) for i,(x,y,z,r) in enumerate(((87,13,40,8),(114,13,48,8),(98,14,57,11)))]
@add('flowerbox')
def _(b): bx(b,69,131,2,24,0,18,'mA',9);b.put(67,133,0,26,16,20,'mA2',1);b.put(71,129,4,22,19,20,'soil');[plant(b,x,13,20,10,7,12,m,seed=i) for i,(x,m) in enumerate(((80,'pink'),(100,'cream'),(120,'red')))];[b.put(x,x+6,-1,1,6,12,'mB',lambda X,Y,Z:1,lambda X,Y,Z,x=x:np.abs(X-x-2.5)+np.abs(Z-9)<4) for x in (77,97,117)]
def kit(m,c2='mB'): 
    def f(b):
        with sw(cat=m,teal=c2): kitty(b)
    return f
for i,m in enumerate(('fur','fur2','fur3','cat')): X3[f'cat{i}']=kit(m)
def disp(k):
    def f(b):
        [b.put(x,x+4,2,32,0,26,'mA2',lambda X,Y,Z:(X==x)*1) for x in (70,126)];b.put(66,134,-4,38,26,29,'mB',lambda X,Y,Z:(((X+Y)//6)%2)*1)
        for i in range(13): b.put(66,134,-5,-3,28-i,29-i,lambda X,Y,Z:np.where(i>9,M['white'],M['mB']),lambda X,Y,Z:(X%9<4)*1-(X%9==8)*1,lambda X,Y,Z,i=i:np.abs((X-66)%8-3.5)<=([9]*10+[3.5,2.6,1.4])[i])
        b.put(70,130,18,34,29,38,'mA',lambda X,Y,Z:(Z==37)*1-(X%8==0)*1)
        if k==0: [loaf(b,x,y,z,q) for x,y,z,q in ((80,6,29,0),(100,6,29,0),(120,6,29,0),(80,26,38,1),(94,26,38,1),(108,26,38,1),(121,26,38,1))]
        if k==1: [loaf(b,x,y,z,q) for x,y,z,q in ((78,6,29,3),(92,6,29,3),(106,6,29,3),(120,6,29,3),(84,26,38,4),(102,26,38,4),(119,26,38,4))]
        if k==2: [loaf(b,x,y,z,q) for x,y,z,q in ((82,6,29,2),(101,6,29,2),(120,6,29,2),(82,26,38,0),(100,26,38,1),(117,26,38,3))]
    return f
for i in range(3): X3[f'display{i}']=disp(i)
def fishy(b,x,y,z,m,s=1): b.ball(x,y,z,9,4,3.6,m,0,lambda X,Y,Z:(Z>z+1)*1-(Z<z-1)*0+((X*2+Z)%5==0)*-1);b.put(x+8,x+14,y-1,y+2,z-3,z+4,m,0,lambda X,Y,Z:np.abs(Z-z)<=(X-x-6)*.6);b.put(x-6,x-5,y-5,y-3,z+1,z+2,'ink')
@add('bin')
def _(b):
    x0,x1=68,132;b.wall(x0,x1,-2,0,22,planks('mA',7,sd=3),4);b.put(x0,x1,2,32,0,22,'mA2',-1);b.put(x0-2,x1+2,-4,0,20,24,'mA',lambda X,Y,Z:(Z==23)*1);b.put(x0+2,x1-2,0,30,20,24,'cloud',lambda X,Y,Z:rt(X//3,Y//3,3)+1);[b.put(x,x+4,-3,34,18,28,'mA2',lambda X,Y,Z:(Z==27)*1) for x in (x0-1,x1-3)];b.put(x0,x1,30,34,0,34,'mA2',lambda X,Y,Z:(Z>31)*1);[fishy(b,x,y,27,m) for x,y,m in ((82,22,'sea'),(110,24,'red3'),(80,11,'red3'),(108,13,'steel'),(88,2,'steel'),(114,3,'sea'))]
def glass(ex,c='mB'): return lambda b:glasscase(b,ex,'mA2','gold',c)
def moth(m,m2): return lambda b,x,y,z:([ (b.ball(x+s*6,y,z+16,6,1.4,7,m,0,lambda X,Y,Z:((X-x)**2+(Z-z-16)**2>70)*-2+1),b.ball(x+s*5,y,z+7,4.6,1.4,5,m,1),b.ball(x+s*6,y-1,z+16,2,1.4,2,m2,1)) for s in (-1,1)],b.put(x-1,x+2,y-2,y+1,z+4,z+21,'ink',1),[tube(b,(x,y,z+20),(x+s*4,y,z+25),.6,'ink',0) for s in (-1,1)])
X3['case_moth0']=glass(moth('sea','cloud'));X3['case_moth1']=glass(moth('orange2','cream'));X3['case_moth2']=glass(lambda b,x,y,z:(b.ball(x,y,z+11,5,4,8,'choc',0,lambda X,Y,Z:(X<x)*1),b.ball(x,y,z+5,4.4,4,4.4,'gob',1),b.ball(x,y,z+19,3,3,3,'ink',1)));X3['case_fish']=glass(lambda b,x,y,z:fishy(b,x-2,y,z+12,'red3'));X3['case_bird']=glass(lambda b,x,y,z:(b.ball(x,y,z+8,8,5,6,'aqua',0,lambda X,Y,Z:(X<x-2)*1),b.ball(x-5,y,z+16,4,4,4,'aqua',1),b.put(x-12,x-8,y-1,y+1,z+15,z+17,'sun',1),b.put(x+6,x+14,y-1,y+2,z+8,z+12,'aqua',-1)))
@add('range')
def _(b):   # the kitchen of the farmhouse: sink, worktop, stove, a shelf with pots above
    x0,x1=36,164;bx(b,x0,x1,0,26,0,36,'mA2',7);top(b,x0-2,x1+2,-4,28,36,40,'pale')
    for x in (x0+3,x0+34): b.put(x,x+29,-2,0,4,33,'mA',lambda X,Y,Z:np.where((X==x)|(Z==32),2,np.where((X==x+28)|(Z==4),-2,0)));b.put(x+11,x+18,-4,-2,25,27,'gold',1)
    b.wall(104,x1,-3,0,38,bricks(4),3);b.dig(118,150,-4,20,5,28,w=lambda X,Y,Z:(Z<18)|((X-133.5)**2+(Z-17)**2<140));b.put(118,150,18,20,5,30,'dark',-1);[b.put(120,148,dy,dy+3,6,26,'fire' if q<1 else 'hot',lambda X,Y,Z:[1,3][q],lambda X,Y,Z,q=q,sc=sc:(Z-6)<sc*(16-((X//2*2-133)/3.4)**2*.9)*(.6+.4*np.abs(np.sin(X//2*2*.42+q)))) for q,(dy,sc) in enumerate(((12,1.),(8,.6)))];b.put(104,x1,-6,28,38,42,'steel',lambda X,Y,Z:(Z==41)*1);b.lights.append((133,-8,16,100))
    b.dig(42,64,4,20,38,41);b.put(42,64,4,20,36,38,'aqua',1);b.put(40,66,2,22,40,41,'steel',1,lambda X,Y,Z:(X<42)|(X>=64)|(Y<4)|(Y>=20));tube(b,(53,21,40),(53,21,52),1.3,'steel',1);tube(b,(53,21,52),(53,14,50),1.3,'steel',1);b.put(74,96,4,18,40,42,'mA',1);b.ball(80,11,44,4,4,3,'orange',1);b.ball(88,10,44,4,4,3,'orange',1);z=42;b.cyl(120,12,z,z+13,9,'mB',lambda X,Y,Z:(X<116)*2-(X>124)*1);b.cyl(120,12,z+13,z+15,10,'mB',1);b.ball(120,12,z+16,2,2,2,'gold',2);b.cyl(146,12,z,z+6,10,'coal',lambda X,Y,Z:(X<142)*1,lambda t:7+4*t);b.cyl(146,12,z+5,z+7,9,'curry',1)
    top(b,x0+2,x1-2,22,30,74,78);[bx(b,x,x+4,24,30,62,74,'mA2') for x in (x0+8,x1-12)];[jar_(b,x,25,78,m,'mA',4,12,'cream') for x,m in ((48,'red3'),(60,'sun'),(72,'leaf'))];[b.put(84+i*15,97+i*15,26,28,78,91,'cloud',lambda X,Y,Z,i=i:((X-90-i*15)**2+(Z-84)**2>20)*1,RD(90+i*15,84,6)) for i in range(3)];pot(b,142,25,78,5,8,'mB',None,7,9,seed=4,spike=7)
# ---- on the wall. The wall stands at y 9, its foot is the foot of the room
def winx(b): win(b,78,52,106,44,'mB')
X3['window']=winx
@add('plates')
def _(b): [ (b.put(70,130,5,10,z,z+3,'mA2',1),[ (b.put(x-9,x+10,5,8,z+2,z+21,'cloud',lambda X,Y,Z,x=x:np.where((X-x)**2+(Z-z-11)**2>50,0,1),RD(x,z+11,8.6)),b.put(x-6,x+7,4,5,z+5,z+18,m,0,lambda X,Y,Z,x=x:((X-x)**2+(Z-z-11)**2<34)&((X-x)**2+(Z-z-11)**2>20)),b.put(x-2,x+3,4,5,z+9,z+14,m,1,RD(x,z+11,2))) for x,m in ms]) for z,ms in ((62,((80,'mB'),(100,'aqua2'),(120,'mB'))),(88,((90,'aqua2'),(110,'mB'))))]
X3['herbs']=lambda b:bunches(b,69,112,5)
@add('net')
def _(b):
    b.put(66,134,5,8,110,113,'mA2',1);b.put(68,132,5,6,50,110,'aqua2',lambda X,Y,Z:1,lambda X,Y,Z:(Z>=110-26-30*np.sin(np.clip((X-68)/64.,0,1)*np.pi)**.8)&(((X+Z)%8==0)|((X-Z)%8==0)));[b.ball(x,4,z,5,3,5,m,0,round_(m,x,z,5)) for x,z,m in ((78,78,'red3'),(98,60,'jade'),(118,76,'sun'),(108,96,'jade'))];[tube(b,(88+np.cos(a)*7,3,94+np.sin(a)*7),(88,3,94),1.5,'orange',1) for a in np.arange(5)*1.2566+.3]
@add('trophy')
def _(b): b.put(86,115,6,9,64,98,'mA2',lambda X,Y,Z:(X<90)*1-(X>110)*1,lambda X,Y,Z:np.abs(X-100)<=np.minimum(13,(Z-63)*.95));P=curve([(97,4,88),(84,3,92),(76,3,104),(82,3,112)],8);[ [tube(b,(100+s*(p[0]-100),p[1],p[2]),(100+s*(q[0]-100),q[1],q[2]),2.6-i*.07,'bone',lambda X,Y,Z:0*X+(X%4==0)*-1+1) for i,(p,q) in enumerate(zip(P,P[1:]))] for s in (1,-1)];b.ball(100,4,88,5,3,5,'gold',1);b.put(92,109,4,6,72,78,'gold',lambda X,Y,Z:(X%3==0)*-2+1)
@add('mirror')
def _(b): D=lambda X,Z:np.hypot((X-100)/14.,(Z-84)/25.);b.put(82,119,5,10,56,113,'gold',lambda X,Y,Z:((X-100)-(Z-84)<-6)*1-((X-100)-(Z-84)>10)*1,lambda X,Y,Z:D(X,Z)<1.12);b.put(84,117,4,5,58,111,'glassy',lambda X,Y,Z:np.where((X+Z)%30<5,2,np.where((X+Z)%30<8,1,-1)),lambda X,Y,Z:D(X,Z)<.92);b.ball(100,4,112,4,2,4,'mB',1)
@add('hatpegs')
def _(b): bx(b,68,132,6,9,92,100,'mA2',9);[ (b.ball(x,3,92,10,4,3,m,0,lambda X,Y,Z:(Z>92)*1),b.ball(x,4,96,6,4,6,m,1),b.put(x-6,x+7,0,2,93,95,m2,1)) for x,m,m2 in ((79,'honey','mB'),(100,'mB','cream'),(121,'navy','gold'))];b.put(74,84,4,7,60,90,'aqua',lambda X,Y,Z:(X%4==0)*-1,lambda X,Y,Z:np.abs(X-79)<=2+(90-Z)*.1) if 0 else None
@add('paddles')
def _(b): [ (tube(b,(100-s*26,6,58),(100+s*24,6,104),1.8,'mA',1),b.ball(100-s*27,6,57,8,2,10,'mB',0,lambda X,Y,Z:(np.abs(Z-57)<2)*0+1-(np.abs(X-100+s*27)<1)*2),b.ball(100+s*25,6,105,3,2,3,'mA2',1)) for s in (1,-1)];b.put(92,109,4,6,74,88,'cream',lambda X,Y,Z:1,RD(100,81,7));b.put(96,105,3,4,77,86,'mB',1,RD(100,81,3.4))
@add('oldmap')
def _(b):
    b.put(68,132,7,9,60,108,'kraft',lambda X,Y,Z:(vn(X/9.,Z/9.,3)>.7)*-1+((X<70)|(X>129)|(Z<62)|(Z>105))*-1,lambda X,Y,Z:~((h2(X//4,Z//4,9)<.35)&((X<72)|(X>127)|(Z<64)|(Z>103))));b.put(70,130,6,7,62,106,'jade',lambda X,Y,Z:(vn(X/7.,Z/7.,5)>.6)*1,lambda X,Y,Z:vn(X/13.,Z/11.,8)>.56);b.put(70,130,6,7,62,106,'red3',1,lambda X,Y,Z:(np.abs((Z-66)-(X-74)*.62)<1)&(X%6<3)&(X>74)&(X<118));pic(b,116,6,90,['r...r','.r.r.','..r..','.r.r.','r...r'],1);b.put(66,134,5,9,106,111,'mA2',1);b.put(66,134,5,9,57,61,'mA2',1)
@add('porthole')
def _(b): b.put(84,117,5,10,68,101,'brass',lambda X,Y,Z:((X-100)-(Z-84)<-6)*1-((X-100)-(Z-84)>8)*1,RD(100,84,15.4));b.put(88,113,4,5,72,97,lambda X,Y,Z:np.where(Z<82+(np.sin(X*.6)>0)*1,M['sea'],M['sky']),lambda X,Y,Z:((X+Z)%22<4)*1,RD(100,84,11));[b.ball(100+np.cos(a)*13.4,4,84+np.sin(a)*13.4,1.4,1,1.4,'gold',2) for a in np.arange(8)*.7854]
@add('fairylights')
def _(b):
    f=lambda x:104-12*np.abs(np.sin((x-52)/96.*np.pi*3));[b.put(x,x+1,6,7,int(f(x)),int(f(x))+1,'dark') for x in range(52,148)];[b.ball(x,5,f(x)-3,2.4,2,2.8,m,1) for x,m in [(56+i*8,['lit','flask1','flask2','gob'][i%4]) for i in range(12)]]
@add('bigpaint')
def _(b):   # the village under its great old tree
    def im(u,v,w,h):
        sky=np.where(v>h*.72,M['aqua'],M['cream']);hill=h*.36+6*np.sin(u/11.)+3*np.sin(u/5.);t=((u-w*.5)/17.)**2+((v-h*.66)/12.)**2<1+.3*np.sin(np.arctan2(v-h*.66,u-w*.5)*7);tr=(np.abs(u-w*.5)<3)&(v>h*.2)&(v<h*.6);ho=lambda c,s:(np.abs(u-c)<s)&(v>h*.16)&(v<h*.34);ro=lambda c,s:(np.abs(u-c)<=(h*.34+s-v)*1.2)&(v>=h*.34)
        r=np.where(v<hill,M['leaf'],sky);r=np.where(v<h*.2,M['melon'],r)
        for c,s,m in ((14,6,'red3'),(66,6,'viol'),(28,5,'orange2')): r=np.where(ho(c,s),M['cream2'],r);r=np.where(ro(c,s+1),M[m],r)
        r=np.where(tr,M['choc'],r);return np.where(t,np.where((u+v)%5==0,M['leaf'],M['mossy']),r)
    picture(b,60,64,80,40,im,'gold')
@add('hangfern')
def _(b): b.put(98,103,4,7,116,119,'gold',1);[tube(b,(100,5,118),(100+q,5,98),.6,'rope',1) for q in (-7,7)];b.cyl(100,6,88,99,8,'mB',lambda X,Y,Z:(X<97)*1,lambda t:5+3*t);[ [b.ball(100+np.cos(a)*L*t,3,99+np.sin(a)*L*.5*t-L*1.1*t*t,3.4*(1.25-t),1.4,3*(1.25-t),'leaf' if i%2 else 'melon',int(2-t*2)) for t in np.linspace(.05,1,14)] for i,(a,L) in enumerate(((3.0,20),(.1,20),(2.4,18),(.7,18),(1.57,10),(3.5,14),(-.4,14)))]
@add('guitar')
def _(b): b.put(98,103,4,7,82,112,'mA2',lambda X,Y,Z:(Z%4==0)*1);b.put(96,105,4,7,110,118,'choc',1);b.put(84,117,4,9,56,84,'mA',lambda X,Y,Z:(X<95)*1-(X>108)*1-(((X-100)/14.)**2+((Z-66)/11.)**2>.8)*1,lambda X,Y,Z:(((X-100)/13.)**2+((Z-65)/9.6)**2<1)|(((X-100)/10.)**2+((Z-77)/7.6)**2<1));b.put(95,106,3,4,66,77,'dark',0,RD(100,71,4));b.put(94,107,3,4,60,62,'choc',1);b.put(99,102,3,4,62,112,'cream',0,lambda X,Y,Z:X%2==0)
@add('chalk')
def _(b): chalkboard(b,68,62,64,44,[''.join(r) for r in ['hhh..h.h.....yyy..','..h..h.h....y...y.','.hh..hhh....y...y.','..h....h....y...y.','hhh....h.....yyy..','..................','.aaaaaaaaaa.......','.a........a..rrr..','.a.iii....a.r...r.','.a.i.i....a.r...r.','.aaaaaaaaaa..rrr..','..q....q..........','.qqq..qqq...hhhhh.','..q....q..........']],4,6);[b.put(74+i*14,82+i*14,3,5,58,61,m,1) for i,m in enumerate(('chalk','sun','aqua'))]
@add('clock')
def _(b):
    cx,cz=100,88;D=lambda X,Z:np.hypot(X-cx,Z-cz);b.put(cx-15,cx+16,5,10,cz-15,cz+16,'gold',lambda X,Y,Z:((X-cx)-(Z-cz)<-6)*1-((X-cx)-(Z-cz)>8)*1,lambda X,Y,Z:D(X,Z)<14.4);b.put(cx-13,cx+14,4,5,cz-13,cz+14,'cream',lambda X,Y,Z:np.where((D(X,Z)>8.6)&((np.abs(X-cx)<1)|(np.abs(Z-cz)<1)),-4,1),lambda X,Y,Z:D(X,Z)<11.4);b.put(cx,cx+2,3,4,cz,cz+8,'ink',0);b.put(cx,cx+6,3,4,cz,cz+2,'ink',0);b.ball(cx+.5,3,cz+.5,1.4,1,1.4,'red',1);b.put(cx-5,cx+7,6,10,cz-32,cz-12,'mA2',lambda X,Y,Z:(X<cx-3)*1);b.ball(cx+.5,4,cz-26,2.4,1,2.4,'gold',2);b.put(cx,cx+2,4,5,cz-24,cz-14,'gold',1)
for i,f in enumerate((im_sun,im_palm,im_fish,im_moon)): X3[f'picture{i}']=(lambda f:lambda b:picture(b,86,68,28,36,f,'mA'))(f)
X3['banner']=lambda b:banner(b,87,'mB','mB2');X3['toolrack']=on(toolrack,70,60,60)
@add('calendar')
def _(b): b.put(86,114,6,9,66,104,'cream2',lambda X,Y,Z:np.where((Z<94)&(((X-86)%6==5)|((Z-66)%6==5)),-3,1));b.put(86,114,5,8,94,104,'mB',lambda X,Y,Z:(Z>101)*1);[b.put(x,x+2,4,6,102,107,'gold',1) for x in (91,99,107)];b.put(98,102,4,6,79,83,'red3',1);b.put(86,114,5,6,66,68,'cream2',-1)
@add('album')
def _(b): bx(b,82,118,7,10,64,104,'mA');b.put(85,115,6,7,67,101,'crust',lambda X,Y,Z:rt(X//2,Z//2,3));[ (b.put(x,x+w,5,6,z,z+h,'cream2',1),b.put(x+1,x+w-1,4,5,z+3,z+h-1,m,lambda X,Y,Z:(Z>z+h//2)*1),b.ball(x+w//2,3,z+h,1.2,1,1.2,'red3',2)) for x,z,w,h,m in ((87,84,12,14,'aqua'),(102,82,11,13,'peach'),(90,69,11,12,'mossy'),(103,69,10,10,'sun'))]
@add('post')
def _(b): b.put(96,104,3,14,0,124,'mA2',lambda X,Y,Z:(X<98)*1-(X>101)*1-(h2(X//2,Z//11,2)<.1)*1);b.put(94,106,2,14,112,122,'mA2',lambda X,Y,Z:(Z==121)*1-1)
del X3['counter3']
def one(k):
    try:
        vx.NX=304;ns['NX']=304;b=B();X3[k](b);snap(b,k);k=='window' and shoot_night(winx,k);return ''
    except Exception as e: import traceback;return k+' '+' | '.join(traceback.format_exc().split('\n')[-6:])
if __name__=='__main__':
    from multiprocessing import Pool;ks=sys.argv[1:];ks=[k for k in X3 if not ks or any(k==q or k.rstrip('0123456789')==q for q in ks)]
    with Pool(4) as p: print('\n'.join(q for q in p.map(one,ks,1) if q) or 'all drawn %d'%len(ks))
