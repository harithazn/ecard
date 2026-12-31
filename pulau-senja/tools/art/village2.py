# The other houses of the village, with the same kit as the six shops. x right, y away from us, z up. A house is 7 tiles: 224 dots wide
from farm import *
import farm2 as F2
for n,h,k in [('rosew','f0a0a8',{}),('rosew2','e07888',{}),('seaw','8cc4cc',{}),('seaw2','5c9cac',{}),('sandw','e8d0a0',{}),('greyw','b0a498',{}),('greyw2','8c8078',{}),('plumr','9c5c88',{}),('plumr2','7c4470',{}),('mossr','7c9c4c',{}),('mossr2','5c803c',{}),('coalr','5c5868',{}),('coalr2','484454',{}),('steel','4c9c9c',{}),('steel2','3a8084',{}),('ochre','e0a848',{}),('lilac','b8a0d8',{}),('lilac2','9880c0',{}),('icing','fff2ee',dict(d=.4,l=.1)),('cobalt','3868b8',{}),('copperg','68b098',{}),('ghostw','c8b8c8',{}),('cat1','e89038',{}),('cat2','585058',{}),('cat3','f0e8dc',{}),('cat4','b8a898',{})]:
    if n not in M: M[n]=mat(n,h,**k)
def kitty(b,x,y,z,m='cat1',f=1,sit=0):
    b.ball(x,y,z+4,6 if not sit else 4,4,4 if not sit else 5,m,0,lambda X,Y,Z:(X%4==0)*-1);hx=x-f*6;hz=z+(7 if not sit else 11);b.ball(hx,y-1,hz,4,4,4,m,1)
    for d in (-3,2): b.put(hx+d,hx+d+2,y-1,y+1,hz+3,hz+6,m,1)
    for d in (-2,1): b.put(hx+d,hx+d+1,y-6,y-5,hz,hz+1,'dark',0)
    b.put(min(x+f*5,x+f*11),max(x+f*5,x+f*11)+1,y,y+2,z+3,z+5,m,-1);b.put(x+f*11-1,x+f*11+1,y,y+2,z+3,z+10,m,0)
def walls(b,x0,x1,y,z0,z1,tex,back=86,m='dark'): b.put(x0,x1,y+4,back,z0,z1,m);b.wall(x0,x1,y,z0,z1,tex,5)
def corner(b,xs,y,z0,z1,m='white',w=5):
    for x in xs: b.put(x,x+w,y-2,y+1,z0,z1,m,lambda X,Y,Z,x=x:(X==x)*1-(X==x+w-1)*1)
def dormer(b,x,y,z,wm,rt_,r2,sh=None,h=26,w=18):
    b.put(x-w,x+w+1,y+3,y+44,z,z+h,wm,0);b.wall(x-w,x+w+1,y,z,z+h,planks(wm,6,sd=x),4);window(b,x-9,x+10,y,z+7,z+h-3,'white',sh,cols=2,rows=2,sw=7);gable(b,x,w+3,y-7,y+46,z+h-1,20,rt_,planks(r2,6,sd=x+2),trim='white',oh=7,over=5)
def wash(b,x0,x1,y,z):
    for i in range(x1-x0): t=i/(x1-x0);b.put(x0+i,x0+i+1,y,y+1,round(z-10*t*(1-t)),round(z-10*t*(1-t))+1,'dark')
    for k,(d,w,h,m) in enumerate(((8,11,15,'red'),(23,9,12,'cloth'),(36,13,17,'teal'),(53,8,11,'banana'))):
        if x0+d+w<x1: b.put(x0+d,x0+d+w,y-1,y+1,z-3-h-round(10*(d/(x1-x0))*(1-d/(x1-x0))),z-3-round(10*(d/(x1-x0))*(1-d/(x1-x0)))+3,m,lambda X,Y,Z:(X%4==0)*-1+(X%4==1)*1)
# ---- Elder Henry and Wick: a low stone house, and one big step
def home1(b):
    plinth(b,0,224,-8,90,8,stones('stone',8,14,3));walls(b,6,218,8,8,72,stones('stone2',9,17,4));corner(b,(4,215),8,8,72)
    b.put(84,150,-34,-8,0,7,'stone2',lambda X,Y,Z:(Z==6)*1-(Y<-32)*1-((X+Y*3)%37==0)*1);b.put(90,144,-10,8,7,9,'stone2',lambda X,Y,Z:rt(X//9,Y//6,2))   # THE step
    door(b,102,132,8,8,60,'teal2','white',arch=10);window(b,28,70,8,28,58,'white','teal',cols=3,rows=2,sw=11,box='red');window(b,160,196,8,28,58,'white','teal',cols=2,rows=2,sw=11,box='banana')
    roof(b,-10,234,-10,98,70,58,tile_shake('wood','wood2'),ry=46,p=.95,flare=3,cap='wood2');dormer(b,64,4,82,'sandw',tile_shake('wood','wood2',8,9,3),'sandw','teal');dormer(b,164,4,82,'sandw',tile_shake('wood','wood2',8,9,5),'sandw','teal')
    chimney(b,106,128,40,58,108,158,'stone2',cap='stone');bench(b,30,-24,0,40);b.put(36,46,-22,-14,10,14,'cloth',1);cane=[(150,-28,2),(150,-28,34),(156,-28,36)];tube(b,cane[0],cane[1],1,'wood2');tube(b,cane[1],cane[2],1,'wood2')
    lantern(b,92,-4,72,5,r=70);lantern(b,142,-4,72,5,r=70);[lantern(b,x,-18,z,2,'iron',r=54) for x,z in ((206,16),)];b.cyl(216,-20,0,28,1,'iron');b.cyl(196,-22,0,4,5,'iron')
    plant(b,16,-20,0,11,7,14,'red',seed=4);plant(b,176,-22,0,11,7,12,'banana',seed=6);jar(b,-10,-10,0,8,18,'clay','gold');vine(b,[(216,4,8),(219,3,46),(216,2,62)],'orange',6,4,dens=.7)
# ---- Old Cog and Ada: a tall crooked workshop with wheels on the wall and a locked attic
def cogw(b,x,y,z,r,m='copper',n=10):
    b.put(x-r-4,x+r+5,y-3,y,z-r-4,z+r+5,m,lambda X,Y,Z:(X<x)*1-(Z<z-r*.4)*1,lambda X,Y,Z:(((X-x)**2+(Z-z)**2<r*r)|(((X-x)**2+(Z-z)**2<(r+3.4)**2)&(np.cos(np.arctan2(Z-z,X-x)*n)>.15)))&((X-x)**2+(Z-z)**2>(r*.42)**2)|((X-x)**2+(Z-z)**2<6))
    for a in (0,1.57): b.put(x-r,x+r+1,y-3,y,z-r,z+r+1,m,-1,lambda X,Y,Z,a=a:(np.abs((X-x)*np.sin(a)-(Z-z)*np.cos(a))<1.3)&((X-x)**2+(Z-z)**2<r*r))
def home2(b):
    plinth(b,0,224,-8,90,8,bricks(4));walls(b,6,130,4,8,104,planks('steel',7,sd=2));walls(b,126,218,18,8,70,bricks(6));corner(b,(4,127),4,8,104,'wood2');corner(b,(214,),18,8,70,'wood2')
    door(b,24,52,4,8,60,'copper','wood2',lite=1);window(b,72,112,4,28,58,'wood2',None,cols=3,rows=2);cogw(b,40,2,82,12);cogw(b,62,2,92,7,'gold',8);cogw(b,96,2,82,9,'copper',9)
    b.dig(140,204,14,50,8,58);b.put(140,204,48,52,8,58,'wood2',lambda X,Y,Z:rt(X//8,0,3));b.put(136,140,14,20,8,62,'oak',1);b.put(204,208,14,20,8,62,'oak',-1);b.put(136,208,13,19,58,64,'oak',lambda X,Y,Z:(Z==63)*1)
    b.put(146,200,26,42,22,26,'pale',lambda X,Y,Z:(Z==25)*1);[b.put(x,x+3,27,40,8,22,'wood',-1) for x in (148,194)];cogw(b,160,26,36,6,'gold',8);b.cyl(182,32,26,34,4,'zinc',1);b.put(176,190,34,36,30,44,'copper',1);b.lights.append((172,20,46,70))
    for x in (150,162,176,190): b.put(x,x+2,44,46,36,50,'iron',1);b.put(x-2,x+4,44,46,48,53,'zinc',1)
    roof(b,120,234,-2,96,70,34,tile_zinc('zinc'),ry=50,trim='wood2',cap='copper',scal=0);gable(b,67,62,-14,92,102,66,tile_scale('plumr','plumr2',10,9,3),planks('steel2',7,sd=9),trim='wood2',oh=16,over=10,cap='copper',p=.96)
    window(b,55,80,-4,118,142,'white','plumr',cols=2,rows=2,arch=10,sw=9);b.put(64,71,-8,-6,112,116,'gold',2)   # Ada's window, and the lock
    tube(b,(214,40,66),(214,40,112),4,'copper');tube(b,(214,40,112),(196,40,122),4,'copper');b.cyl(196,40,120,132,6,'copper',lambda X,Y,Z:(X<194)*1);b.smoke.append((196,40,138));b.cyl(214,40,84,88,6,'gold')
    tube(b,(126,-2,20),(126,-2,96),2,'copper');cogw(b,176,10,84,8,'copper',8)
    crate(b,206,-28,0,20,13,11,'pale');cogw(b,216,-30,18,7,'zinc',8);b.put(60,70,-20,-12,0,20,'zinc',1);b.ball(65,-16,24,5,4,4,'zinc',1);b.put(62,64,-21,-20,24,26,'gold',3);b.put(67,69,-21,-20,24,26,'gold',3)   # a small tin friend
    barrel(b,-8,-8,0,7,18);plant(b,96,-18,0,11,6,11,'purple' if 'purple' in M else 'pink',seed=3);steps(b,22,54,-8,8,1,6);lantern(b,60,-4,66,3,r=60);lantern(b,130,-2,62,3,r=60)
# ---- Lani: the pink house with the jars
def home3(b):
    plinth(b,0,224,-14,90,9,stones('stone2',8,14,6));walls(b,6,218,14,9,80,planks('rosew',7,sd=3));corner(b,(4,215),14,9,80)
    door(b,40,68,14,9,62,'red2','white',arch=12,lite=1);b.dig(94,204,8,36,16,64);b.put(94,204,34,38,16,64,'wood2',-1);b.put(90,94,8,18,10,66,'white',1);b.put(204,208,8,18,10,66,'white',-1);b.put(90,208,8,18,62,68,'white',lambda X,Y,Z:(Z==67)*1)
    for j,z in enumerate((18,34,49)):
        b.put(94,204,18,34,z-2,z,'pale',lambda X,Y,Z,z=z:(Z==z-1)*2-(X%13==0)*1)
        for i in range(8): x=101+i*13.4;m=('red','orange','banana','green','purplej','teal','pink')[(i*3+j*2)%7];m=m if m in M else 'pink';h=(9,11,8)[(i+j)%3];b.cyl(round(x),24,z,z+h,4,m,lambda X,Y,Z,x=x:(X<x-1)*2-(X>x+2)*1);b.cyl(round(x),24,z+h,z+h+2,4,'cloth',1)
    b.lights.append((150,12,44,76))
    roof(b,-10,234,-22,100,78,60,tile_scale('plumr','plumr2',11,10,2),ry=44,flare=4,horn=5,cap='gold');dormer(b,54,-4,92,'rosew',tile_scale('plumr','plumr2',9,8,4),'rosew2','lilac',28,19);dormer(b,170,-4,92,'rosew',tile_scale('plumr','plumr2',9,8,6),'rosew2','lilac',28,19)
    chimney(b,104,122,40,56,116,160,'stone2');rail(b,84,218,-10,9,14,'white',1);post(b,4,-12,9,76,'white',6);post(b,82,-12,9,76,'white',6);post(b,215,-12,9,76,'white',6);beam(b,0,226,-12,74,'white',5,5)
    for x,m in ((22,'pink'),(30,'red')): b.cyl(x,-8,9,18,4,m,lambda X,Y,Z,x=x:(X<x-1)*2);b.cyl(x,-8,18,20,4,'cloth',1)
    table(b,112,-24,0,12,'pale',14);[b.cyl(105+i*8,-24,14,22,3,m,1) or b.cyl(105+i*8,-24,22,24,3,'white',1) for i,m in enumerate(('orange','red'))];basket(b,140,-26,0,8,'red',3);basket(b,160,-27,0,8,'orange',5)
    steps(b,36,72,-14,9,2,7);plant(b,12,-26,0,11,7,14,'pink',seed=2);plant(b,196,-26,0,14,7,13,'pink',seed=8);vine(b,[(2,-12,8),(0,-12,50),(5,-13,70)],'pink',6,5,dens=.8);lantern(b,54,-8,74,5,r=66);lantern(b,150,-8,74,5,r=66)
# ---- Kai: boards on the wall, sand on the floor
def surf(b,x,y,z,l,m,c,lean=0): b.put(x-7,x+8,y-2,y+1,z,z+l,m,lambda X,Y,Z:(X<x-3)*1-(X>x+4)*1,lambda X,Y,Z:((X-x-lean*(Z-z)/l)/6.4)**2+((Z-z-l/2)/(l/2))**2<=1);b.put(x-1,x+2,y-3,y-1,z+3,z+l-3,c,0,lambda X,Y,Z:np.abs(X-x-lean*(Z-z)/l)<1.2);b.put(x-7,x+8,y-3,y-1,z+l*.6,z+l*.6+5,c,1,lambda X,Y,Z:((X-x-lean*(Z-z)/l)/6.4)**2+((Z-z-l/2)/(l/2))**2<=1)
def home4(b):
    for x in (4,72,146,214): b.put(x,x+7,-20,-13,0,18,'log',lambda X,Y,Z:rt(X,Z//4,2))
    b.put(-4,228,-24,92,16,21,'pale',lambda X,Y,Z:rt(X//9,0,2)-(X%9==0)*2);walls(b,8,216,18,21,84,boards('seaw',9,sd=4));corner(b,(6,213),18,21,84)
    door(b,96,126,18,21,74,'orange2','white',lite=1);window(b,28,72,18,40,70,'white','orange2',cols=3,rows=2,sw=10,box='banana');window(b,152,196,18,40,70,'white','orange2',cols=3,rows=2,sw=10,box='pink')
    roof(b,-12,236,-32,102,86,56,tile_straw(),ry=40,p=.9,flare=5,trim='pale',cap='straw',scal=0);gable(b,111,34,-36,30,92,34,tile_straw('straw',5),boards('seaw2',8,sd=7),trim='pale',oh=10,over=8,cap='straw',fin=None)
    b.put(103,120,-29,-27,98,112,'white',lambda X,Y,Z:0,lambda X,Y,Z:((X-111)/8.4)**2+((Z-105)/6.6)**2<=1);b.put(106,117,-30,-28,100,110,'teal2',0,lambda X,Y,Z:(np.abs((Z-105)-3*np.sin((X-111)*.7))<1.6))
    for x in (4,212): post(b,x,-20,21,88,'pale',6,None)
    rail(b,10,84,-20,21,15,'white',2);rail(b,138,212,-20,21,15,'white',2);steps(b,90,134,-24,21,4,7,'pale')
    surf(b,-14,-14,0,86,'red','white',4);surf(b,-1,-30,0,78,'banana','teal2',-4);surf(b,234,-20,0,88,'teal','white',-5);wash(b,142,210,-10,74)
    b.put(20,66,-14,-2,34,36,'cloth',lambda X,Y,Z:(X//6%2)*-1);tube(b,(12,-8,52),(20,-8,36),.5,'rope');tube(b,(66,-8,36),(78,-8,54),.5,'rope')   # a hammock
    plant(b,176,-36,0,13,6,12,'orange',seed=3);sandp=F2.sandp;sandp(b,60,-38,12);lantern(b,111,-22,84,5,r=70);pot(b,34,-36,0,7,11,'clay',None,10,16,spike=9)
# ---- Gus: eleven cats and one chair
def home5(b):
    plinth(b,4,206,-6,86,7,stones('stone',8,14,8));walls(b,10,200,6,7,70,planks('greyw',8,sd=5));corner(b,(8,197),6,7,70,'greyw2')
    door(b,86,114,6,7,58,'red2','greyw2');b.dig(94,106,2,9,7,17);b.put(93,107,3,5,7,18,'dark',0,lambda X,Y,Z:((X-100)/6)**2+((Z-7)/10)**2<=1)
    window(b,30,64,6,26,54,'greyw2','plumr',cols=2,rows=2,sw=10);window(b,140,176,6,26,54,'greyw2','plumr',cols=2,rows=2,sw=10)
    roof(b,-6,214,-14,96,68,54,tile_shake('coalr','coalr2',9,10,4),ry=44,p=.95,flare=4,trim='greyw2',cap='coalr2',scal=0);chimney(b,160,180,36,54,104,150,'brick');dormer(b,62,2,80,'greyw',tile_shake('coalr','coalr2',8,9,6),'greyw2','plumr')
    # shelves for cats, all the way up
    for x,z in ((206,20),(220,38),(206,56),(220,74)): b.put(x-2,x+18,2,14,z,z+3,'wood',lambda X,Y,Z,z=z:(Z==z+2)*1)
    b.put(226,230,4,10,0,76,'log',-1)
    for x,y,z,m,f,s in ((214,6,23,'cat1',1,1),(228,6,41,'cat2',1,0),(212,6,59,'cat3',-1,1),(226,6,77,'cat4',1,0),(46,-14,0,'cat2',-1,0),(24,-22,0,'cat3',1,1),(150,-20,0,'cat1',1,0),(176,-26,0,'cat4',-1,1),(62,-10,128,'cat1',1,0),(132,26,118,'cat2',-1,1),(158,2,56,'cat3',1,0)): kitty(b,x,y,z,m,f,s)
    b.put(118,142,-22,-6,10,13,'wood',lambda X,Y,Z:(Z==12)*1);b.put(118,142,-8,-5,13,36,'wood',lambda X,Y,Z:((X-118)%5<2)*1-1);[b.put(x,x+3,y,y+3,0,24,'wood2') for x in (117,140) for y in (-22,-9)]   # the chair
    for x in (70,84): b.cyl(x,-22,0,4,5,'teal',1);b.cyl(x,-22,3,4,3,'milk',1)
    steps(b,82,118,-6,7,1,6,'stone2');plant(b,4,-14,0,10,6,12,None,seed=4);barrel(b,-10,2,0,8,22,top='blue');vine(b,[(10,2,6),(9,1,60)],None,6,3,'leaf2',.8);lantern(b,78,-2,62,3,r=56);b.put(182,196,-4,-2,30,44,'paper',1);b.put(184,194,-5,-4,32,42,'red',0,lambda X,Y,Z:np.abs((X-189)*1.)+0*(Z)<1.2)
# ---- Benny: half a barn, half a house, and room for Minister
def home6(b):
    b.put(0,224,-10,92,0,6,'stone',lambda X,Y,Z:stones('stone',9,16,4)(X,Y+60)[1]);walls(b,4,132,4,6,92,boards('barn',10,sd=2));walls(b,128,220,16,6,68,planks('sandw',7,sd=4));corner(b,(2,127),4,6,92);corner(b,(217,),16,6,68)
    # the big door: Minister's half door
    b.put(26,108,0,5,6,74,'white',1);b.dig(32,102,-3,30,6,68);b.put(32,102,28,32,6,68,'dark',1);b.put(32,102,0,4,6,34,'barn2',lambda X,Y,Z:np.where((np.abs((X-32)*28/70-(Z-6))<1.6)|(np.abs(28-(X-32)*28/70-(Z-6))<1.6),3,(X%9==0)*-1))
    for x0 in (30,): b.put(x0,x0+74,-1,2,33,37,'white',1);b.put(x0,x0+74,-1,2,6,10,'white',0)
    for a in range(20): b.ball(67,10+a//4,46,11,8,10,'cat2',0,lambda X,Y,Z:(X<62)*1) if a==0 else None   # his big calm head
    b.ball(67,4,39,7,5,5,'greyw2',1)
    for s in (-1,1):
        for k in range(14): t=k/13;b.ball(round(67+s*(10+t*17)),12,round(52+np.sin(t*2.4)*7-t*6),2,2,2,'coalr',1)
        b.ball(67+s*13,9,47,4,2,2,'cat2',-1);b.put(67+s*5-1,67+s*5+1,0,3,48,51,'dark',0);b.put(67+s*3-1,67+s*3+1,-2,0,39,41,'dark')
    b.lights.append((67,-4,58,70));gable(b,67,64,-12,94,90,68,tile_barrel('ochre','wood',8,12,3),boards('barn',10,sd=6),trim='white',oh=14,over=9,cap='wood2',p=.86)
    b.put(53,82,-6,-1,104,130,'white',1);b.dig(57,78,-6,6,107,127);b.put(57,78,2,6,107,127,'dark');[b.ball(60+i*6,1,110+i%2*2,5,3,5,'hay',i%2) for i in range(4)]
    roof(b,122,234,-4,98,68,40,tile_barrel('ochre','wood',8,12,5),ry=46,cap='wood2',scal=0);door(b,142,168,16,6,58,'teal2','white');window(b,182,208,16,26,52,'white','teal',cols=2,rows=2,sw=7,box='orange');chimney(b,196,212,46,60,92,138,'stone2')
    hb(b,-24,-26,0,30,18,16);hb(b,-18,-24,16,26,16,14);hb(b,8,-32,0,28,17,15);b.put(134,142,-22,-14,0,16,'zinc',1);wheel(b,112,-14,13,12,'wood2')
    plant(b,196,-20,0,13,7,12,'banana',seed=8);plant(b,152,-26,0,8,5,9,'orange',seed=3);barrel(b,232,-4,0,7,18,top='blue');lantern(b,118,-6,82,4,r=64);lantern(b,175,2,64,3,r=54)
# ---- Elder Marlin: grey boards on legs, a boat upside down for a porch roof
def home7(b):
    for x in (0,44,100,156,212): b.put(x,x+8,-20,-12,0,20,'greyw2',lambda X,Y,Z:rt(X,Z//4,3)-(Z<5)*1)
    b.put(-6,230,-24,92,18,23,'greyw',lambda X,Y,Z:rt(X//10,0,4)-(X%10==0)*2);walls(b,14,210,16,23,82,planks('copperg',8,sd=6));corner(b,(12,207),16,23,82,'white')
    door(b,98,126,16,23,74,'cobalt','white',arch=12);window(b,40,72,16,42,70,'white','cobalt',cols=2,rows=2,sw=10,box='white');window(b,152,184,16,42,70,'white','cobalt',cols=2,rows=2,sw=10,box='white')
    roof(b,-4,228,-4,98,82,60,tile_shake('greyw','greyw2',10,10,5),ry=46,p=.94,flare=4,trim='white',cap='greyw2')
    # the boat that keeps the rain off
    b.hf(66,160,-34,14,lambda X,Y:(92+18*np.sqrt(np.clip(1-((X-112)/47.)**2,0,1))*np.clip(1-((Y+10)/30.)**2,0,1)**.5,np.where(np.abs((Y+10)%8)<1.2,M['cobalt'],np.where(np.abs(Y+10)<2,M['white'],M['red'])),(X<100)*1-(X>136)*1,((X-112)/47.)**2+((Y+10)/24.)**2<1),6)
    for x in (72,148): post(b,x,-24,23,92,'greyw',6,None)
    for x in (96,128): b.put(x,x+1,-26,-25,74,92,'rope')
    rail(b,-2,70,-20,23,15,'white',1);rail(b,154,226,-20,23,15,'white',1);steps(b,94,130,-24,23,4,7,'greyw');lantern(b,84,-20,90,8,r=66);lantern(b,140,-20,90,8,r=66)
    for x,m in ((178,'red'),(196,'white'),(212,'orange')): b.put(x,x+1,-23,-22,40,52,'rope');b.ball(x,-22,36,5,4,6,m,1);b.put(x-4,x+5,-27,-19,35,37,'white')
    tube(b,(22,-16,23),(8,-16,96),1,'wood');tube(b,(32,-16,23),(22,-16,92),1,'wood');b.put(12,60,-22,-20,27,40,'rope',0,lambda X,Y,Z:((X+Z)%6==0)|((X-Z)%6==0));barrel(b,-16,-10,0,8,20);chimney(b,170,186,44,58,116,150,'stone')
# ---- Granny Joy: the house the player builds
def home9(b):
    plinth(b,-2,226,-20,92,9,stones('stone2',8,14,5));walls(b,4,220,18,9,80,planks('cream2',7,sd=2));corner(b,(2,217),18,9,80)
    door(b,98,128,18,9,62,'teal2','white',arch=14,lite=1);window(b,30,74,18,30,62,'white','red',cols=3,rows=2,sw=12,box='red');window(b,154,196,18,30,62,'white','red',cols=3,rows=2,sw=12,box='banana')
    for x in (0,74,146,219): post(b,x,-17,9,78,'white',6)
    beam(b,-2,228,-18,76,'red2',6,6);roof(b,-12,238,-28,102,82,64,tile_barrel('terra','brick'),ry=42,p=.92,horn=6,flare=3,cap='red2');gable(b,112,42,-34,60,92,42,tile_barrel('terra','brick',7,11,4),planks('butter',7,sd=8),trim='white',oh=10,over=8,cap='red2')
    window(b,101,122,-26,100,118,'white','red',cols=2,rows=2,arch=8,sw=8);rail(b,6,74,-17,9,15,'white',0);rail(b,152,219,-17,9,15,'white',0);chimney(b,190,210,42,60,122,172,'stone2')
    for x in (24,40): pass
    b.put(20,46,-10,2,18,21,'oak',1);b.put(20,46,0,3,21,42,'oak',lambda X,Y,Z:((X-20)%6<2)*1-1);[tube(b,(x,-12,10),(x,4,12),1,'oak2') for x in (21,45)];[b.put(x,x+2,-9,-7,11,19,'oak2') for x in (22,43)];b.put(23,43,-9,-2,21,24,'red',1)   # her rocking chair
    b.cyl(178,-8,9,22,5,'clay',1);kitty(b,196,-8,9,'cat1',1,1);steps(b,94,132,-20,9,2,7);ball=b.ball(150,-30,5,5,5,5,'red',1);b.put(145,156,-36,-30,4,6,'white',1,lambda X,Y,Z:(X-150)**2+(Y+30)**2<=30)
    for x,f in ((8,'pink'),(60,'banana'),(170,'red'),(214,'orange')): plant(b,x,-32,0,12,7,13,f,seed=x)
    vine(b,[(220,-14,10),(222,-15,60),(214,-17,72)],'pink',7,7,dens=.8);lantern(b,88,-14,76,5,r=66);lantern(b,138,-14,76,5,r=66)
def sprinkle(u,s):   # white icing with little coloured sugar on it
    u,s=np.broadcast_arrays(np.asarray(u).astype(int),np.asarray(s).astype(int));c=u//13;d=s//11;k=h2(c,d,3);ox=(h2(c,d,5)*6).astype(int);oy=(h2(c,d,7)*5).astype(int);x=u%13-ox;y=s%11-oy;on=(k>.42)&np.where(k>.7,(x>=0)&(x<6)&(y>=0)&(y<2),(x>=0)&(x<2)&(y>=0)&(y<5));q=(h2(c,d,9)*5).astype(int);m=np.array([M['red'],M['teal'],M['banana'],M['green'],M['lilac']])[np.clip(q,0,4)]
    return 2.0+on*1.,np.where(on,m,M['icing']),on*1-(h2(u//23,s//17,2)<.25)*1
# ---- Bonnie's Cakes: a pink cake one can walk into
def bakery(b):
    plinth(b,-2,226,-12,94,8,stones('stone2',8,14,2),tt=lambda X,Y,Z:np.where(((X//8)+((Y+40)//8))%2==0,1,-1));walls(b,6,218,14,8,72,planks('icing',8,sd=2));b.wall(6,218,12,8,24,boards('rosew2',9,sd=3),3);corner(b,(4,215),14,8,72,'rosew2')
    b.dig(20,96,8,40,26,62);b.put(20,96,38,42,26,62,'warm',0);b.put(16,100,7,18,60,66,'rosew2',lambda X,Y,Z:(Z==65)*1);b.put(16,20,7,18,22,62,'rosew2',1);b.put(96,100,7,18,22,62,'rosew2',-1);b.put(16,100,4,20,22,26,'white',1)
    for j,z in enumerate((26,43)):
        j and b.put(20,96,16,36,z-2,z,'white',1)
        for i in range(4): x=30+i*19;m,c=(('icing','red'),('wood2','icing'),('banana','orange'),('rosew','red'))[(i+j)%4];b.cyl(x,26,z,z+8,7,m,lambda X,Y,Z,x=x:(X<x-2)*1-(X>x+3)*1);b.cyl(x,26,z+7,z+9,7,c,1);b.ball(x,26,z+10,2,2,1,'red',2)
    b.lights.append((58,6,48,86));door(b,103,131,14,8,62,'rosew2','white',arch=14,two=0);window(b,164,202,14,28,58,'white','rosew2',cols=2,rows=2,sw=10,box='pink')
    for i in range(3): awning(b,10+i*68,78+i*68,-22,12,64,78,'icing','rosew2',11,pole=None,sag=1.5) if i!=5 else 0
    b.wall(6,218,16,78,112,planks('rosew',7,sd=6),5);b.put(6,218,20,88,72,112,'dark');window(b,34,62,16,84,106,'white','lilac',cols=2,rows=2,sw=9);window(b,164,192,16,84,106,'white','lilac',cols=2,rows=2,sw=9)
    # the roof is icing, dripping
    roof(b,-6,230,-4,98,112,48,sprinkle,ry=46,p=.7,flare=2,trim='icing',cap='rosew2',scal=0)
    for i in range(22):
        x=-4+i*11;l=int(6+h2(i,3,2)*13);b.put(x,x+8,-7,-3,112-l,116,'icing',lambda X,Y,Z,x=x:(X==x)*1-(X==x+7)*1);b.ball(x+3,-5,112-l,3,2,3,'icing',1)
    b.cyl(113,30,150,160,24,'rosew',lambda X,Y,Z:(X<104)*1-(X>126)*1);b.cyl(113,30,160,163,25,'icing',1);b.cyl(113,30,163,173,16,'icing',lambda X,Y,Z:(X<106)*1-(X>122)*1);b.cyl(113,30,173,176,17,'rosew2',1);b.ball(113,30,181,7,7,6,'red',None,round_('red',113,181,7));tube(b,(114,30,187),(119,30,194),1,'leaf2')
    chimney(b,192,210,44,58,136,170,'brick');lantern(b,106,0,72,4,r=66);lantern(b,152,0,72,4,r=66)
    crate(b,166,-30,0,22,14,11,'pale','orange',3);sack(b,198,-20,0);sack(b,210,-24,0);table(b,30,-28,0,12,'white',14);b.cyl(30,-28,14,20,6,'icing',1);b.cyl(30,-28,20,22,6,'rosew2',1);b.ball(30,-28,23,2,2,2,'red',1);stool(b,10,-26,0,'rosew2',9);stool(b,52,-26,0,'rosew2',9);pot(b,-12,-10,0,7,11,'rosew2' if 0 else 'clay','pink',9,13,seed=3);pot(b,234,-8,0,7,11,'clay','pink',9,13,seed=8);steps(b,98,136,-12,8,1,7)
# ---- Talia: cloth as long as the wind
def dewi(b):
    for x in (2,70,148,214): b.put(x,x+8,-18,-10,0,20,'log',lambda X,Y,Z:rt(X,Z//4,2))
    b.put(-4,228,-22,92,18,23,'pale',lambda X,Y,Z:rt(X//9,0,2)-(X%9==0)*2);walls(b,8,216,18,23,84,planks('oak',8,sd=3));corner(b,(6,213),18,23,84,'wood2')
    b.dig(24,96,12,46,30,76);b.put(24,96,44,48,30,76,'warm',-1);b.put(20,24,12,20,23,80,'wood2',1);b.put(96,100,12,20,23,80,'wood2',-1);b.put(20,100,12,20,76,81,'wood2',1)
    b.put(34,37,24,28,24,72,'pale',1);b.put(83,86,24,28,24,72,'pale',-1);b.put(34,86,24,28,68,72,'pale',1);b.put(38,82,25,27,34,68,lambda X,Y,Z:np.choose(((Z//4)%4),[M['red'],M['banana'],M['teal2'],M['cloth']]),lambda X,Y,Z:((X+Z)%4==0)*1-(X%2)*1)   # the loom
    b.lights.append((60,14,54,84));door(b,102,130,18,23,76,'teal2','wood2',lite=1);window(b,166,200,18,42,70,'wood2','red2',cols=2,rows=2,sw=8,box='orange')
    roof(b,-14,238,-30,104,86,68,tile_scale('cobalt','teal2',11,10,7),ry=42,p=.85,horn=14,flare=6,trim='pale',cap='gold');gable(b,112,30,-32,34,104,34,tile_scale('cobalt','teal2',9,9,9),planks('oak',7,sd=9),trim='pale',oh=10,over=8,cap='gold')
    # long cloth hung out in front
    for i,(x,w,m,c) in enumerate(((4,17,'red','gold'),(150,15,'purplec','banana'),(170,17,'teal2','cloth'),(192,15,'orange2','red2'),(208,13,'banana','cobalt'))):
        m=m if m in M else 'plumr';l=(74,58,66,52,62)[i];b.put(x,x+w,-27,-25,94-l,94,lambda X,Y,Z,x=x,w=w,m=m,c=c:np.where(((np.abs((X-x-w/2+.5))+np.abs((Z%16)-8))<4.4)|(Z%16==0),M[c],M[m]),lambda X,Y,Z:np.round(np.sin(X*.9+Z*.12)).astype(int))
    b.put(-4,230,-27,-25,94,97,'wood2',1);[post(b,x,-20,23,90,'wood',6,None) for x in (24,134,216)];rail(b,30,106,-18,23,14,'pale',2);steps(b,98,134,-22,23,4,7,'pale')
    for x,m in ((40,'red'),(58,'banana'),(76,'teal')): b.cyl(x,-34,0,12,8,'clay',1);b.cyl(x,-34,11,13,6,m,1)
    basket(b,190,-36,0,8,'pink',3);basket(b,208,-34,0,8,'teal',5);lantern(b,110,-24,92,6,r=66);pot(b,-14,-12,0,7,11,'clay','red',9,14,seed=3);plant(b,232,-14,0,9,6,12,'orange',seed=4)
# ---- the hall: steps, columns, a clock that is five minutes late
def hall(b):
    b.put(-8,232,-12,94,0,14,'stone2',lambda X,Y,Z:(Z==13)*1-(X%23==0)*1);b.wall(-8,232,-14,0,13,stones('stone2',8,17,2),3);steps(b,60,164,-14,14,4,6,'stone2',5)
    walls(b,4,220,20,14,92,planks('cream2',9,sd=2));b.wall(4,220,18,14,34,stones('stone2',9,17,5),3);corner(b,(2,217),20,14,92)
    door(b,94,130,20,14,74,'red2','white',arch=16,two=1);window(b,22,48,20,40,78,'white','red2',cols=2,rows=3,sw=8,arch=8);window(b,176,202,20,40,78,'white','red2',cols=2,rows=3,sw=8,arch=8)
    for x in (62,84,140,162): b.cyl(x,-6,14,20,6,'stone2',1);b.cyl(x,-6,20,86,4,'white',lambda X,Y,Z,x=x:(X<x-1)*1-(X>x+2)*1-(((X-x)%3)==0)*1);b.cyl(x,-6,86,92,6,'white',1)
    roof(b,-12,236,8,102,92,44,tile_barrel('terra','brick'),ry=54,p=.95,flare=3,cap='gold');gable(b,112,64,-20,70,94,44,tile_barrel('terra','brick',8,12,4),planks('icing',9,sd=8),trim='white',oh=12,over=9,cap='gold')
    b.put(92,133,-16,-10,96,118,'icing',1,lambda X,Y,Z:((X-112)/20.)**2+((Z-96)/21.)**2<=1);[tube(b,(112+dx-9,-18,107-j*3+0),(112+dx+9,-18,105-j*3),1.4,'gold',1) for dx,j in ()];[b.ball(round(112-9+k*1.9),-17,round(104+((k-5)/5.)**2*7),2,1,2,'banana',1-(k in (0,10))*3) for k in range(11)]
    # clock tower
    b.put(92,133,34,74,120,176,'dark');b.wall(90,135,30,120,176,planks('cream2',8,sd=5),4);corner(b,(88,132),30,120,178);b.put(98,127,26,30,134,164,'gold',1,lambda X,Y,Z:(X-112)**2+(Z-149)**2<=210);b.put(98,127,25,28,134,164,'white',1,lambda X,Y,Z:(X-112)**2+(Z-149)**2<=140);b.put(111,114,24,26,148,158,'dark');b.put(112,120,24,26,147,150,'dark')
    b.lights.append((112,24,149,'w'));roof(b,82,143,22,84,176,34,tile_scale('copperg','teal2',9,8,3),ry=53,hip=(30,30),p=1.15,flare=5,trim='white',cap='gold',scal=0);b.put(111,114,52,55,208,226,'gold',1);b.ball(112,53,228,3,3,3,'gold',2)
    b.put(114,134,53,54,214,226,'red',lambda X,Y,Z:((X//4)%2)*1)
    for x in (30,190): b.put(x-8,x+9,14,18,80,90,'red',lambda X,Y,Z:(X%4==0)*1)
    for x,f in ((10,'red'),(38,'banana'),(186,'banana'),(214,'red')): plant(b,x,-26,0,12,7,13,f,seed=x)
    lantern(b,80,-14,90,6,r=72);lantern(b,146,-14,90,6,r=72);b.put(158,176,-36,-28,14*0,3,'stone2')
    for x in (-10,234): b.cyl(x,-6,0,60,2,'white',1);b.put(x+2,x+16,-7,-5,36,58,'red' if x<0 else 'cobalt',lambda X,Y,Z:np.round(np.sin(X*.8)).astype(int));b.ball(x,-6,61,2,2,2,'gold',2)
# ---- Captain Bala's shed on the beach
def fishshop(b):
    for x in (2,72,146,214): b.put(x,x+7,-18,-11,0,14,'log',lambda X,Y,Z:rt(X,Z//4,2))
    b.put(-4,228,-22,92,12,17,'greyw',lambda X,Y,Z:rt(X//10,0,2)-(X%10==0)*2);walls(b,8,216,18,17,78,boards('cobalt',10,sd=4));corner(b,(6,213),18,17,78)
    b.dig(24,104,12,42,34,66);b.put(24,104,40,44,34,66,'dark',1);b.put(18,110,4,24,30,35,'pale',lambda X,Y,Z:(Z==34)*1);b.put(20,24,14,20,17,70,'white',1);b.put(104,108,14,20,17,70,'white',-1);b.put(22,106,6,20,35,37,'ice' if 'ice' in M else 'milk',lambda X,Y,Z:rt(X//2,Y//2,3)+1)
    for i,m in enumerate(('teal','red','orange2','zinc','teal')): x=34+i*15;b.ball(x,12,39,6,3,2,m,1);b.put(x+5,x+9,11,14,38,42,m,-1);b.put(x-4,x-3,8,9,39,41,'dark')
    awning(b,16,112,-24,10,64,80,'white','red',10,pole=None,sag=2);b.lights.append((64,4,50,76));door(b,126,152,18,17,70,'white','red2',lite=1);window(b,172,202,18,36,62,'white','red',cols=2,rows=2,sw=8,arch=6)
    roof(b,-10,234,-8,102,78,46,tile_zinc('zinc'),ry=46,trim='white',cap='red2',scal=0);b.put(140,180,-14,-10,84,108,'wood2',1);b.put(143,177,-16,-13,87,105,'white',1);b.ball(160,-15,96,10,2,5,'teal2',1);b.put(168,176,-17,-14,92,100,'teal2',0,lambda X,Y,Z:np.abs(Z-96)<(X-166));b.put(153,155,-19,-17,97,99,'dark')
    for x in (4,212): post(b,x,-18,17,76,'white',6,None)
    tube(b,(-16,-10,0),(-16,-10,96),2,'log');b.put(-15,12,-11,-9,78,95,'red',lambda X,Y,Z:np.round(np.sin(X*.5)).astype(int));b.put(-10,2,-12,-11,83,90,'white',1,lambda X,Y,Z:((X+4)/5.)**2+((Z-87)/4.)**2<=1);steps(b,122,156,-22,17,3,7,'greyw')
    for x,m in ((180,'orange'),(196,'white'),(210,'red')): b.put(x,x+1,-19,-18,34,50,'rope');b.ball(x,-18,30,5,4,6,m,1);b.put(x-4,x+5,-23,-15,29,31,'white')
    crate(b,30,-40,0,24,14,11,'pale','teal',4);b.cyl(228,-28,0,12,9,'rope',1);barrel(b,214,-34,0,7,17,top='blue');b.put(66,112,-34,-32,0,22,'rope',0,lambda X,Y,Z:((X+Z)%6==0)|((X-Z)%6==0));[tube(b,(x,-33,0),(x,-33,26),1,'wood') for x in (66,112)]
# ---- the old house in the golden wood: nobody has lived there for years, and still
def oldhouse(b):
    plinth(b,6,218,-8,90,8,stones('stone',8,14,7));walls(b,12,120,2,8,100,planks('ghostw',8,sd=4));walls(b,116,212,16,8,72,planks('ghostw',8,sd=7));corner(b,(10,117),2,8,100,'greyw2');corner(b,(208,),16,8,72,'greyw2')
    door(b,136,162,16,8,62,'plumr2','greyw2',arch=8);window(b,176,200,16,26,54,'greyw2','plumr',cols=2,rows=2,sw=7);window(b,28,56,2,28,60,'greyw2','plumr',cols=2,rows=3,sw=9,arch=8);window(b,78,106,2,28,60,'greyw2','plumr',cols=2,rows=3,sw=9,arch=8);window(b,52,82,2,72,94,'greyw2',None,cols=2,rows=2)
    roof(b,110,226,-2,96,72,46,tile_shake('plumr','plumr2',9,10,8),ry=48,trim='greyw2',cap='plumr2',scal=0,p=.95);gable(b,66,58,-10,92,100,78,tile_shake('plumr','plumr2',9,10,3),planks('ghostw',8,sd=9),trim='greyw2',oh=12,over=9,cap='plumr2',p=1.12,fin='greyw2')
    window(b,57,76,-1,112,136,'greyw2',None,cols=2,rows=2,arch=9);chimney(b,150,172,42,60,100,162,'brick',cap='stone');b.put(128,214,-12,14,64,68,'greyw2',lambda X,Y,Z:rt(X//9,0,2));[post(b,x,-10,8,64,'greyw2',5,None) for x in (128,208)]
    for x,y,s in ((4,-16,3),(48,-18,2),(92,-16,4),(186,-20,3),(224,-8,4)): plant(b,x,y,0,11,7,13+s*2,(None,'orange',None,'banana')[s%4],seed=x,g='leaf2')
    vine(b,[(12,0,8),(10,-1,60),(14,-2,96)],None,8,4,'leaf2',.9);vine(b,[(212,12,8),(214,10,58)],'orange',7,6,'leaf2',.8);steps(b,132,166,-8,8,1,7,'stone')
    for x,z in ((60,-28),(108,-30),(200,-32)): b.ball(x,z,5,7,6,5,'orange',None,lambda X,Y,Z,x=x:((X-x)%4==0)*-1+(X<x-2)*1);b.put(x,x+2,z-1,z+1,10,13,'leaf2')
    lantern(b,146,-8,62,3,r=60);b.put(150,160,-6,2,8,9,'pale',1);b.cyl(155,-2,9,12,4,'wood',1)   # a pie, still warm, on the step
# ---- Old Moss's hut
def hut(b):
    b.cyl(80,30,0,8,58,'stone',lambda X,Y,Z:rt(X//9,Y//7,2)-(Z<2)*1);b.cyl(80,30,8,62,48,'wood',lambda X,Y,Z:rt((X+Y)//7,0,4)-(((X+Y)%7)==0)*2)
    door(b,66,94,-20,8,58,'mossr2','log',arch=14,lite=1)
    for s in (-1,1): window(b,80+s*32-9,80+s*32+9,-10,28,48,'log',None,cols=2,rows=2,sill=1)
    b.hf(4,158,-46,108,lambda X,Y:(lambda q:(58+76*np.clip(1-q/74,0,1)**.86+2.2*(1-((q*1.3)%13)/13.),np.where((h2(X//9,Y//9,4)>.80)&(np.abs(X%9-4)+np.abs(Y%9-4)<2),M['pink'],np.where(vn(X/13.,Y/11.,5)>.45,M['mossr'],M['mossr2'])),rt(X//3,Y//3,6)-((q*1.3)%13>11)*2,q<73))(np.hypot(X-80,(Y-30))),7)
    for i in range(40): a=i/40*6.283;b.put(round(80+np.cos(a)*70)-1,round(80+np.cos(a)*70)+2,round(30+np.sin(a)*70)-1,round(30+np.sin(a)*70)+1,round(54-h2(i,2,3)*9),62,'mossr',int(i%3)-1)
    b.cyl(80,30,130,142,7,'log',1);b.ball(80,30,144,9,9,4,'mossr',1);b.smoke.append((80,30,150))
    for x,z,r in ((22,62,4),(120,70,5),(134,64,3)): shroom(b,x,-18,z,6,r,'red')
    for x,y,h,r in ((16,-28,12,7),(4,-20,8,5),(150,-24,10,6)): shroom(b,x,y,0,h,r,'red')
    steps(b,62,98,-24,8,2,6,'stone');plant(b,36,-34,0,12,7,13,'purple' if 'purple' in M else 'pink',seed=2);plant(b,128,-36,0,13,7,14,None,seed=5);lantern(b,56,-26,56,4,r=64);lantern(b,104,-26,56,4,r=64);jar(b,-6,0,0,7,14)
# ---- the steel cabin: a sea box with a garden on top
def container(b):
    for x in (8,120,226): b.put(x,x+20,-4,60,0,8,'stone2',lambda X,Y,Z:(Z==7)*1-(X%9==0)*1)
    COR=lambda m:(lambda X,Z:(M[m],np.where(X%10<2,-2,np.where(X%10<4,1,np.where(X%10>8,-1,0)))+(Z>70)*0,(X%10)>1))
    b.put(2,254,2,82,8,72,'steel',-1);b.wall(2,254,0,8,72,COR('steel'),5);b.put(0,256,-4,4,8,14,'steel2',lambda X,Y,Z:(Z==13)*1);b.put(0,256,-4,4,67,73,'steel2',lambda X,Y,Z:(Z==72)*1)
    for x in (0,250): b.put(x,x+6,-4,4,8,73,'steel2',lambda X,Y,Z,x=x:(X==x)*1);b.put(x-1,x+7,-5,2,8,14,'iron',1);b.put(x-1,x+7,-5,2,67,73,'iron',1)
    b.hf(2,254,0,84,lambda X,Y:(73+(X%10>4)*1.4,M['steel2'],(X%10==5)*1-(X%10==3)*1+rt(X//20,Y//20,3),True),4)
    door(b,166,194,0,8,60,'orange2','white',lite=1);window(b,24,62,0,30,56,'white','banana',cols=3,rows=2,sw=9,box='pink');window(b,96,134,0,30,56,'white','banana',cols=3,rows=2,sw=9,box='red')
    awning(b,158,204,-22,-2,60,72,'cloth','red',9,pole='wood',sag=1.5);steps(b,162,198,-4,8,1,8,'pale')
    # the garden on the roof
    for i,(x,f) in enumerate(((14,'pink'),(52,'red'),(90,'banana'),(128,None))): b.put(x,x+32,26,46,74,84,'oak',lambda X,Y,Z:((Z)%5==0)*-2+(Z==83)*1);plant(b,x+16,36,83,14,7,12,f,seed=x)
    for i in range(6): tube(b,(176+i*11,48,74),(176+i*11,48,102),.8,'bam');
    tube(b,(174,48,92),(234,48,92),.8,'bam');tube(b,(174,48,102),(234,48,102),.8,'bam');vine(b,[(178,46,76),(186,46,100),(206,46,94),(226,46,103)],'banana',5,3,dens=.9)
    b.cyl(150,56,74,112,4,'iron',lambda X,Y,Z:(X<149)*1);b.cyl(150,56,112,118,7,'iron',1);b.smoke.append((150,56,122))
    # the wall that Finn was allowed to paint
    b.put(212,232,-2,0,44,64,'banana',1,lambda X,Y,Z:(X-222)**2+(Z-54)**2<=60)
    for i in range(8): a=i*.785;tube(b,(222+np.cos(a)*10,-1,54+np.sin(a)*10),(222+np.cos(a)*14,-1,54+np.sin(a)*14),.6,'banana',2)
    b.put(208,232,-2,0,20,32,'cat2',0,lambda X,Y,Z:((X-218)/9.)**2+((Z-28)/4.4)**2<=1);[b.put(x,x+2,-2,0,18,26,'cat2') for x in (211,216,221,225)];b.ball(229,-1,31,3,1,3,'cat2',0);b.put(230,234,-2,0,34,36,'cat2',1)
    bulbs(b,(2,-6,76),(162,-6,76),7,9);bench(b,72,-26,0,30,'oak');b.put(100,108,-24,-16,10,12,'white',1);b.put(236,250,-24,-12,0,16,'zinc',lambda X,Y,Z:(X%4==0)*-1);tube(b,(243,-18,16),(243,-18,22),2,'zinc')
    plant(b,8,-18,0,11,6,13,'pink',seed=4);plant(b,140,-16,0,10,6,12,'orange',seed=9);b.ball(212,-26,5,5,5,5,'red',1);b.put(207,218,-32,-26,4,6,'white',1,lambda X,Y,Z:(X-212)**2+(Y+26)**2<=30)
# ---- the cabin the player gets: it creaks, it leans, one window has a board on it
def cabin(b):
    for x in (18,62,108,154,198): b.ball(x,-2,3,9,7,5,'stone',1);b.ball(x,60,3,9,7,5,'stone',0)
    b.put(8,216,-6,86,5,11,'wood2',lambda X,Y,Z:rt(X//10,0,2)-(X%10==0)*2);walls(b,14,210,8,11,74,planks('oak2',9,sd=8));corner(b,(12,207),8,11,74,'wood2')
    for x,z,w in ((30,22,26),(150,56,34),(176,20,22),(70,64,20)): b.put(x,x+w,6,8,z,z+9,'pale',lambda X,Y,Z,z=z:(Z==z+8)*1-(X%9==0)*1);[b.put(q,q+2,5,6,z+3,z+5,'iron',2) for q in (x+2,x+w-4)]
    door(b,98,126,8,11,64,'teal2','wood2',lite=1);window(b,36,70,8,30,56,'wood2','red',cols=2,rows=2,sw=9);window(b,156,188,8,30,56,'wood2',None,cols=2,rows=2)
    for k in range(40): b.put(150+k,151+k,3,6,int(34+k*.45),int(34+k*.45)+8,'pale',lambda X,Y,Z:(k in (0,39))*1)   # the board
    roof(b,-4,228,-14,98,74,50,tile_shake('oak','oak2',9,10,4),ry=46,p=.92,flare=1,trim='wood2',cap='wood2',scal=0)
    for x,y,w in ((36,8,30),(150,22,34)): b.hf(x,x+w,y,y+20,lambda X,Y:(74+50*np.clip((Y+14.5)/60.,0,1)**.92+7,M['zinc'],((X%5)<2)*1-((X%5)==4)*1,True),3)   # tin over two holes
    tube(b,(176,50,100),(178,50,150),5,'iron');b.cyl(179,50,150,155,8,'iron',1);b.smoke.append((179,50,160));beam(b,92,132,-16,68,'wood2',4,5);post(b,92,-14,6,68,'log',5,None,0);post(b,128,-14,6,68,'log',5,None,0)
    b.hf(84,140,-26,10,lambda X,Y:(72+(Y+26)*.5,np.where((X//9)%2,M['cloth'],M['red']),(Y<-22)*-1,True),3);steps(b,96,130,-6,11,2,7,'pale');lantern(b,142,-2,66,4,r=66)
    barrel(b,-6,-6,0,8,22,top='blue');logs(b,212,-8,0,3,2,5,28);b.put(24,40,-22,-10,0,12,'zinc',lambda X,Y,Z:(Z>10)*1);b.put(26,38,-20,-12,11,13,'water',1)   # a bucket for the leak
    plant(b,60,-20,0,10,5,10,'banana',seed=4);plant(b,172,-22,0,12,6,12,None,seed=5);plant(b,86,-24,0,6,4,7,None,seed=9);vine(b,[(14,2,10),(12,1,64)],None,6,5,'leaf2',.7)
# ---- Bala's boat house, standing in the sea
def boathouse(b):
    for x in (0,60,122,184,246):
        for y in (-22,60): b.put(x,x+9,y,y+9,0,24,'log',lambda X,Y,Z:rt(X,Z//4,3)-(Z<6)*2)
    b.put(-8,264,-28,94,22,28,'greyw',lambda X,Y,Z:rt(X//11,0,2)-(X%11==0)*2+(Z==27)*0);walls(b,8,164,12,28,90,planks('red2',8,sd=2));corner(b,(6,161),12,28,90)
    b.put(164,250,20,24,28,86,'white',1);b.dig(172,242,16,90,28,80);b.put(172,242,86,90,28,80,'dark',1);b.put(168,250,20,90,80,86,'red2',-1)   # where the boat sleeps
    [b.put(208-w,208+w+1,-6+i,-5+i,30+max(0,6-i),50,lambda X,Y,Z:np.where(Z>46,M['white'],np.where(Z<36,M['red'],M['cobalt'])),lambda X,Y,Z:(X<204)*1-(X>212)*1) for i in range(40) for w in [int(26*min(1,((i+1)/22.)**.6))]];[b.dig(208-w,208+w+1,-2+i,-1+i,44,52) for i in range(36) for w in [int(22*min(1,((i+1)/22.)**.6))]];b.put(190,227,12,16,46,49,'oak',1);tube(b,(208,20,46),(208,20,76),1,'oak')
    door(b,112,140,12,28,82,'cobalt','white',arch=12);window(b,28,76,12,46,76,'white','cobalt',cols=3,rows=2,sw=10,box='orange');roof(b,-6,262,-4,100,90,62,tile_shake('greyw','greyw2',10,10,2),ry=48,p=.94,flare=4,trim='white',cap='red2')
    dormer(b,60,2,106,'red2',tile_shake('greyw','greyw2',8,9,6),'red2','cobalt',26,18);b.put(196,220,-8,-4,98,122,'white',1,lambda X,Y,Z:(X-208)**2+(Z-110)**2<=140);b.put(196,220,-9,-6,98,122,'red',1,lambda X,Y,Z:((X-208)**2+(Z-110)**2<=140)&((X-208)**2+(Z-110)**2>=70)&(((np.arctan2(Z-110,X-208)*1.2732).astype(int))%2==0))
    chimney(b,136,154,46,60,126,168,'stone');rail(b,-6,100,-24,28,15,'white',1);rail(b,150,168,-24,28,15,'white',1);steps(b,106,146,-28,28,4,6,'greyw');lantern(b,100,0,84,4,r=72);lantern(b,152,0,84,4,r=72)
    for x,m in ((14,'orange'),(30,'white'),(46,'red')): b.put(x,x+1,-27,-26,44,54,'rope');b.ball(x,-26,40,5,4,6,m,1);b.put(x-4,x+5,-31,-23,39,41,'white')
    barrel(b,86,-10,28,7,17,top='blue');crate(b,4,-14,28,20,13,11,'pale','teal',5)
# ---- the rig: two steel cabins on top of each other, painted by people who have to look at them every day
def rigmess(b):
    for n,h in (('rigwh','ece8dc'),('rigbl','2e7ea8'),('rigor','e8702c'),('rigdk','4a5462')):
        if n not in M: M[n]=mat(n,h)
    rib=lambda m,s=0:(lambda X,Z:(M[m],np.where(X%9==0,-2,np.where(X%9==1,1,np.where(X%9<5,0,-1)))+(Z%200>196)*1,np.ones(np.broadcast(X,Z).shape,bool)))
    b.put(0,224,-10,92,0,8,'rigdk',lambda X,Y,Z:(Z==7)*1);b.put(0,224,-12,-9,0,8,'rigor',lambda X,Y,Z:np.where(((X+Z)//8)%2,-6,1))
    walls(b,6,218,6,8,66,rib('rigwh'));corner(b,(4,215),6,8,66,'rigdk');b.put(6,218,3,6,36,44,'rigor',lambda X,Y,Z:(Z==43)*1-(Z==36)*1)
    b.put(0,224,0,92,66,72,'rigdk',lambda X,Y,Z:(Z==71)*1-(X%14==0)*1);walls(b,58,212,18,72,124,rib('rigbl'));corner(b,(56,209),18,72,124,'rigdk');b.put(50,220,8,92,124,131,'rigwh',lambda X,Y,Z:(Z>129)*1)
    door(b,132,162,6,8,58,'rigbl','rigwh',lite=1);[window(b,x,x+34,6,24,56,'rigwh','rigbl',cols=2,rows=1,sw=8,box=q) for x,q in ((26,'red'),(76,'banana'),(176,None))];[(b.cyl(0,0,0,0,1,'dark'),b.put(x-11,x+12,14,18,88,111,'rigwh',1,lambda X,Y,Z,x=x:(X-x)**2+(Z-99)**2<=125),b.put(x-8,x+9,13,15,91,108,'lit',lambda X,Y,Z,x=x:((X-Z)%11<3)*1,lambda X,Y,Z,x=x:(X-x)**2+(Z-99)**2<=62)) for x in (84,122,186)]
    door(b,142,166,18,72,112,'rigor','rigwh',lite=1);rail(b,2,58,0,72,17,'rigwh');rail(b,58,220,0,72,17,'rigwh');wash(b,8,56,10,106)
    for i in range(3): barrel(b,18+i*15,26,72,6,15,'rigor',None);plant(b,18+i*15,24,87,7,5,7,('red','banana',None)[i],seed=i+3)
    b.put(196,199,40,43,131,176,'rigdk',1);[b.put(184+i*4,212-i*4,41,42,146+i*9,148+i*9,'rigdk',1) for i in range(3)];b.ball(197,41,178,3,3,3,'red',1);b.ball(80,44,142,14,8,12,'rigwh',0,lambda X,Y,Z:(X<74)*1-(X>86)*1);b.cyl(80,48,131,136,4,'rigdk')
    chimney(b,24,36,44,56,72,104,'stone2');lantern(b,122,0,62,4,r=70);lantern(b,170,0,62,4,r=70)
    b.put(134,160,1,4,59,65,'gold',1);barrel(b,204,-16,0,8,20,'rigbl',top='rigwh');crate(b,6,-22,0,22,13,12,'pale','orange',4)
BD2={k:globals()[k] for k in 'home1 home2 home3 home4 home5 home6 home7 home9 bakery dewi hall fishshop oldhouse hut container boathouse cabin rigmess'.split()}
def one(k): b=B();BD2[k](b);shoot(b,k,'b2/',260,300);return k
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: print(p.map(one,sys.argv[1:] or list(BD2),1))
