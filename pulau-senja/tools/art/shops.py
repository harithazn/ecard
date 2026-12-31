import sys;from vx import *;from PIL import Image
F=Image.open('wflat.png').convert('RGBA')
def icon(x,y,w=40,h=36):
    from scipy.ndimage import label,binary_fill_holes
    a=np.asarray(F.crop((x+4,y+3,x+w-3,y+h-3))).copy();r,g,b=[a[...,i].astype(int) for i in range(3)];fg=~((r>190)&(g>160)&(b>100)&(r-b>16));l,n=label(fg);c=np.bincount(l[l>0]);c[0]=0
    rows=[k for k in range(1,n+1) if c[k]>30 and (np.ptp(np.nonzero(l==k)[0])>8)];k=max(rows,key=lambda k:c[k]);m=binary_fill_holes(l==k);a[~m]=0;ys,xs=np.nonzero(m);return Image.fromarray(a[ys.min():ys.max()+1,xs.min():xs.max()+1])
WARM=lambda X,Y,Z:((X//2+Z//3)%5==0)*-1
def shelves(b,x0,x1,y,z0,z1,seed=1):
    b.put(x0,x1,y,y+3,z0,z1,'warm',lambda X,Y,Z:rt(X//7,0,seed)-(X%7==0)*1-(Z>z1-7)*1);R=np.random.default_rng(seed)
    for z in range(int(z0)+2,int(z1)-9,13):
        b.put(x0,x1,y-6,y,z,z+2,'wood',1);x=x0+2
        while x<x1-5:
            w=int(R.integers(3,6));h=int(R.integers(5,10));m=['green','red','banana','blue','white','terra','teal','purple','orange'][R.integers(0,9)];b.put(x,x+w,y-5,y-2,z+2,z+2+h,m,lambda X,Y,Z,x=x,w=w,h=h,z=z:(X==x)*1-(X==x+w-1)*1+((Z-z-2)==h-1)*1);b.put(x+1,x+w-1,y-4,y-2,z+2+h,z+3+h,'cloth',0);x+=w+1+int(R.random()<.25)*2
def store(b):
    plinth(b,-2,226,-16,96,8,stones('stone',7,13,1),tt=lambda X,Y,Z:np.where(((X//6)+((Y+40)//6))%2==0,1,-2));steps(b,92,132,-16,8,2,7)
    # ground floor: open shop front on the left, door, then the counter window
    b.put(4,220,60,64,8,66,'dark');b.wall(4,220,18,8,66,planks('green',7,sd=1),5)
    b.dig(12,82,12,40,14,58);shelves(b,12,82,36,14,58,3);b.put(10,84,13,17,58,63,'white',lambda X,Y,Z:(Z==62)*1);b.put(9,12,13,18,8,60,'white',1);b.put(82,85,13,18,8,60,'white',-1);b.put(10,84,8,20,16,20,'pale',lambda X,Y,Z:(Z==19)*2-(X%9==0)*1);b.wall(12,82,14,8,17,boards('green2',7,sd=4),3);b.lights.append((47,12,40,54))
    for i,m in enumerate(('red','banana','green','orange')): basket(b,20+i*17,12,20,6,m,i+2,5)
    door(b,97,127,18,8,60,'red2','white',arch=8,two=1);b.put(94,130,2,16,8,9,'cloth2',lambda X,Y,Z:((X//3)%2)*-1)
    window(b,150,200,18,26,56,'white','red',cols=3,rows=2,sw=11,box=None)
    # posts and the walkway roof
    for x in (0,84,134,219): post(b,x,-13,8,68,'white',6)
    beam(b,-3,229,-13,66,'green2',6,6);b.put(-3,229,-15,-13,69,74,'white',lambda X,Y,Z:((X%9)<1)*-2+(Z==73)*1,lambda X,Y,Z:np.abs(X%9-4)*1.0<(Z-67))
    awning(b,4,82,-30,-10,60,69,'cloth','cloth2',9,pole=None,sag=1)
    # upstairs with a balcony
    b.put(-2,226,-14,60,72,76,'pale',lambda X,Y,Z:rt(X//9,0,2)-(X%9==0)*2);b.wall(4,220,20,76,128,planks('green',7,sd=7),5);b.put(4,220,25,90,70,128,'dark')
    for x,o in ((16,0),(90,1),(168,0)):
        window(b,x+10,x+34,20,80,112,'white','red',cols=2,rows=3,sw=10,sill=0,arch=6)
    beam(b,2,222,17,120,'white',5,3);rail(b,-1,225,-13,76,16,'white',0)
    for x in (0,72,146,219): post(b,x,-12,76,122,'white',5,None)
    beam(b,-3,229,-13,120,'green2',5,6)
    for x in (30,52,176,198): pot(b,x,-6,76,4,7,'clay',['pink','orange','pink','banana'][x%4],6,12,seed=x)
    I=icon(157,206);sign(b,I,110-I.width//2,-18,72,2,'wood2')
    roof(b,-14,238,-24,110,129,46,tile_barrel('terra','brick'),ry=40,p=.92,horn=9,flare=3,cap='red2');chimney(b,196,214,24,40,150,192)
    for x in (52,172):
        b.put(x-19,x+20,-6,34,132,162,'green',0);b.wall(x-19,x+20,-9,134,162,planks('green',6,sd=x),3);window(b,x-9,x+10,-9,142,160,'white','red',cols=2,rows=2,sill=1,sw=7,box='pink');gable(b,x,20,-17,34,160,25,tile_barrel('terra','brick',7,10,x),planks('green2',5,sd=2),trim='white',oh=7,over=6)
    lantern(b,41,-8,66,5,r=60);lantern(b,113,-6,66,5,r=70);lantern(b,176,-8,66,5,r=60)
    # goods and green things in front
    crate(b,142,-34,0,20,13,11,'pale','orange',4);crate(b,164,-33,0,20,13,11,'pale','red',7);crate(b,152,-30,11,20,12,10,'wood','banana',9);sack(b,192,-24,0);sack(b,203,-27,0,'sack','banana');barrel(b,214,-24,0,6,17,top='blue')
    for x in (60,72): bananas(b,x,-12,62,3)
    jar(b,-10,-18,0,8,18,'clay','teal');pot(b,-24,-10,0,6,10,'clay',None,9,16,spike=9);pot(b,232,-14,0,6,10,'teal2','pink',8,12)
    vine(b,[(224,-15,20),(222,-15,64),(214,-16,82),(180,-18,94)],'pink',7,4);vine(b,[(-2,-16,10),(-3,-16,60),(6,-16,76)],None,5,6,dens=.5);cat(b,204,-16,76)
def clinic(b):
    # raised floor on little piers
    plinth(b,-2,150,-18,90,15,stones('stone2',7,12,3),'floor2',lambda X,Y,Z:rt((Y+60)//4,X//40,4)-((Y+60)%4==0)*2);steps(b,58,92,-18,15,4,6);b.wall(2,150,16,15,72,plaster('plaster',15,4),5);b.put(2,150,21,84,15,72,'dark')
    for i in range(5): b.dig(8+i*29,22+i*29,-22,-12,3,10,w=lambda X,Y,Z,i=i:(X<200)&~((X>56)&(X<94)))
    door(b,61,89,16,15,64,'teal2','white',arch=10,two=1);window(b,18,44,16,28,56,'white','teal',cols=2,rows=2,arch=6,sw=9);window(b,106,132,16,28,56,'white','teal',cols=2,rows=2,arch=6,sw=9);b.wall(2,150,14,15,22,stones('stone2',7,12,8),3,lambda X,Z:(X<57)|(X>93))
    for x in (-1,52,93,145): post(b,x,-15,15,70,'white',5)
    for a,c in ((4,52),(98,145)):
        xc=(a+c)/2;b.put(a,c,-14,-11,54,70,'white',lambda X,Y,Z:-1+((X-a)%6==0)*-1,lambda X,Y,Z:((X-xc)/((c-a)/2+1))**2+((Z-52)/12)**2>1);rail(b,a,c,-14,15,15,'white',1)
    b.put(57,93,-14,-11,56,70,'white',-1,lambda X,Y,Z:((X-75)/19)**2+((Z-52)/13)**2>1)
    # wide low porch roof, then a steeper one above, with a little air tower
    roof(b,-14,162,-30,60,68,20,tile_scale('teal','teal2',10,9,1),ry=20,hip=(44,0),trim='white',cap='teal2',flare=4,thick=6)
    b.put(18,150,14,70,82,94,'plaster');b.wall(16,152,12,84,95,lambda X,Z:(np.where((X%12<8)&(Z%12>2)&(Z%12<10),M['lit'],M['white']),(X%12==0)*-1,~((X%12<8)&(Z%12>2)&(Z%12<10))),3)
    roof(b,4,164,0,104,93,46,tile_scale('teal','teal2',10,9,2),ry=50,hip=(50,0),trim='white',cap='teal2',flare=5,p=.95)
    b.put(84,108,38,62,134,152,'white',lambda X,Y,Z:((Z%3)==0)*-2);roof(b,78,114,30,70,150,20,tile_scale('teal','teal2',7,6,3),hip=(17,17),trim='white',cap='gold',scal=0);b.put(95,97,49,51,168,184,'gold');b.ball(96,50,176,2,2,2,'gold',1);b.put(90,103,49,51,180,182,'gold',1)
    # wing that faces the street
    b.put(152,222,-20,90,0,86,'dark');b.wall(152,222,-24,0,84,plaster('plaster',0,9,.62),5);b.wall(150,224,-27,0,14,stones('stone2',7,13,5),4);beam(b,150,224,-27,80,'white',5,4);b.put(150,155,-27,-23,14,82,'white',lambda X,Y,Z:((Z//6)%2)*-1);b.put(219,224,-27,-23,14,82,'white',lambda X,Y,Z:((Z//6)%2)*-1-1)
    b.put(166,208,-38,-24,22,68,'white',0);b.wall(166,208,-39,18,30,boards('teal2',6,sd=3),3);window(b,169,205,-38,32,62,'white',None,cols=4,rows=3,sill=0,curt='cloth');b.hf(162,212,-43,-23,lambda X,Y:(66+(Y+43)*.55+tile_scale('teal','teal2',8,7,8)(X,(Y+43)*1.1)[0],M['teal'],tile_scale('teal','teal2',8,7,8)(X,(Y+43)*1.1)[2],True),4);b.put(164,210,-44,-37,14,20,'wood',lambda X,Y,Z:(X%9==0)*-2);plant(b,187,-42,19,23,3,8,'pink',seed=5)
    gable(b,187,35,-36,92,84,46,tile_scale('teal','teal2',10,9,5),plaster('plaster',80,12,.95),trim='white',oh=9,over=9,cap='teal2')
    b.put(174,201,-29,-26,92,117,'white',0,lambda X,Y,Z:((X-187)**2+(Z-104)**2<=13.4**2));b.dig(170,205,-31,-25,90,120,w=lambda X,Y,Z:((X-187)**2+(Z-104)**2<=10**2));b.put(170,205,-25,-24,90,120,'lit',lambda X,Y,Z:((X+Z)%7<2)*1,lambda X,Y,Z:((X-187)**2+(Z-104)**2<=10.5**2));b.put(170,205,-27,-25,90,120,'white',0,lambda X,Y,Z:((X-187)**2+(Z-104)**2<=10.5**2)&((np.abs(X-187)<1)|(np.abs(Z-104)<1)|(np.abs(np.abs(X-187)-np.abs(Z-104))<1)));b.lights.append((187,-28,100,'w'))
    b.put(124,138,44,60,120,164,'brick',lambda X,Y,Z:bricks(3)(X,Z)[1]);b.put(122,140,42,62,160,165,'stone2',lambda X,Y,Z:(Z==164)*1);b.put(127,135,48,56,165,172,'clay',lambda X,Y,Z:(X<129)*1);b.smoke.append((131,52,174))
    # sign on an iron arm, herbs drying, garden boxes
    I=icon(444,213);sign(b,I,75-I.width//2,-27,78,3,'wood2')
    for i,x in enumerate((104,113,122,131,139)): b.put(x,x+1,-13,-12,60,68,'rope');plant(b,x,-14,50,3,2,9,['purple',None,'banana',None,'pink'][i],8,seed=i)
    lantern(b,75,-12,64,3,r=70);bench(b,106,2,15,30,'pale')
    for x0,f in ((2,'purple'),(102,'banana')): b.put(x0,x0+42,-38,-24,0,8,'wood',lambda X,Y,Z,x0=x0:rt((X-x0)//10,Z//4,5)-(Z%4==0)*2-((X-x0)%14==0)*1);b.put(x0+2,x0+40,-36,-26,7,8,'soil');plant(b,x0+21,-31,7,19,5,9,f,26,seed=x0+1)
    jar(b,224,-34,0,7,16,'clay','white');jar(b,234,-26,0,6,13,'teal2');pot(b,-12,-16,0,6,10,'clay',None,9,17,spike=10);pot(b,146,-40,0,5,9,'white','pink',6,10);vine(b,[(222,-29,8),(224,-30,50),(220,-31,88),(200,-37,100)],'pink',6,8)
def museum(b):
    plinth(b,-6,230,-22,100,24,stones('stone',8,17,2),'floor');b.put(-10,234,-26,-18,0,7,'stone2',lambda X,Y,Z:rt(X//19,0,1)+(Z==6)*1-(X%19==0)*2);steps(b,78,146,-22,24,6,6,'stone2',2)
    for x in (66,146): b.put(x,x+12,-46,-20,0,30,'stone2',lambda X,Y,Z:(Z==29)*1-(Z%10==0)*1);b.put(x-1,x+13,-47,-19,27,30,'stone2',1);jar(b,x+6,-34,30,7,15,'blue','white');plant(b,x+6,-34,44,8,6,10,'pink',None,'leaf2',seed=x)
    b.wall(4,220,18,24,86,stones('rose',9,18,6,'maroon'),5);b.put(4,220,23,96,24,86,'dark')
    door(b,94,130,18,24,76,'red2','gold',arch=12,two=1,lite=0);
    for i in range(3): b.put(98,126,20,21,34+i*12,36+i*12,'gold',1,lambda X,Y,Z:X%5<2)
    b.put(97,127,17,22,63,75,'lit',lambda X,Y,Z:(X%6==0)*-3,lambda X,Y,Z:((X-111.5)/15)**2+((Z-63)/11)**2<=1)
    b.lights.append((112,14,66,'w'))
    for x in (22,58,142,178): window(b,x,x+22,18,36,74,'gold',None,cols=2,rows=4,arch=9)
    for x in (0,42,80,137,176,217):
        b.cyl(x+3,-14,24,86,4,'white',lambda X,Y,Z:(X%3==0)*-1+(X<x+1)*1-(X>x+5)*1);b.put(x-3,x+10,-20,-8,24,30,'stone2',1);b.put(x-2,x+9,-19,-9,30,33,'gold',0);b.put(x-3,x+10,-20,-8,81,86,'gold',lambda X,Y,Z:(Z>83)*1)
    beam(b,-6,230,-20,85,'red2',7,12);b.put(-6,230,-21,-20,86,91,'gold',lambda X,Y,Z:1-(Z==86)*1,lambda X,Y,Z:(np.abs(X%10-5)+np.abs(Z-88.5)<3.4))
    for x in (22,58,146,182): b.put(x,x+15,-16,-15,44,82,'cloth2',lambda X,Y,Z,x=x:((X-x)%5==0)*-1+(Z>78)*-1,lambda X,Y,Z,x=x:Z-44>=np.abs(X-x-7)*-1.2+8.4);b.put(x,x+15,-17,-16,76,79,'gold',1);b.put(x+5,x+10,-17,-16,60,68,'gold',1,lambda X,Y,Z,x=x:np.abs(X-x-7)+np.abs(Z-64)<4)
    roof(b,-22,246,-38,106,90,34,tile_barrel('maroon','brick',9,14,2),ry=52,hip=(66,66),trim='gold',flare=15,cap='gold',p=1.15,thick=6)
    b.put(44,180,20,84,104,128,'dark');b.wall(42,182,16,106,127,lambda X,Z:(np.where((X%17<11)&(Z>111)&(Z<123),M['lit'],M['red2']),np.where((X%17<11)&(Z>111)&(Z<123),(X%17==5)*-4,(X%17==11)*-1+(Z==126)*1),~((X%17<11)&(Z>111)&(Z<123))),4)
    for i in range(9): b.lights.append((48+i*17,14,118,'w')) if i%2==0 else None
    roof(b,22,202,-2,102,126,56,tile_barrel('maroon','brick',9,14,5),ry=50,hip=(36,36),trim='gold',flare=12,horn=22,cap='gold',p=1.22,thick=6)
    for x,sg in ((58,-1),(166,1)):
        for i in range(22): b.put(x+sg*(i-4)-1,x+sg*(i-4)+2,48,53,int(180+i*i*.066),int(188+i*i*.066)-i//5,'gold',int(i<9)-(i%4==0)*1)
    # carved front piece over the stairs
    b.put(78,146,-34,10,88,96,'red2',0);gable(b,112,36,-44,30,94,40,tile_barrel('maroon','brick',8,12,8),planks('red2',50,sd=3),trim='gold',oh=6,over=10,cap='gold',p=1.12)
    I=icon(732,207);b.put(92,132,-41,-38,94,122,'gold',lambda X,Y,Z:(((np.arctan2(Z-94,X-111.5)*7).astype(int))%2)*-2+1,lambda X,Y,Z:((X-111.5)/19)**2+((Z-94)/26)**2<=1);sign(b,I,112-I.width//2,-46,93,1,'wood2')
    for x in (30,72,150,194): lantern(b,x-1,-14,84,4,'gold',1,r=62)
    for x in (-18,240): b.put(x-6,x+7,-26,-14,0,12,'stone2',lambda X,Y,Z:(Z==11)*1);plant(b,x,-20,12,8,6,20,None,40,'leaf2',seed=x+40)
    pot(b,56,-30,7,6,11,'blue','pink',8,12);pot(b,168,-30,7,6,11,'blue','pink',8,12)
def cafe(b):
    dk=lambda X,Y,Z:rt((Y+60)//6,(X+(h2((Y+60)//6,1,4)*50).astype(int))//50,2)-((Y+60)%6==0)*3
    b.put(-10,232,-34,90,3,10,'pale',dk);b.put(-10,232,-36,-33,2,10,'wood',lambda X,Y,Z:(Z==9)*1-(X%25==0)*3);
    for x in range(-8,232,30): b.put(x,x+5,-35,-30,0,4,'stone')
    steps(b,64,104,-35,9,2,7,'wood')
    b.wall(56,222,22,10,82,boards('yellow',8,sd=2),5);b.put(56,222,27,84,10,82,'dark')
    door(b,70,96,22,10,60,'red2','wood',arch=0,lite=1)
    # the open kitchen
    b.dig(112,212,14,48,26,70);b.put(112,212,46,49,26,70,'warm',lambda X,Y,Z:((X%10==0)|(Z%8==0))*-1);b.put(110,214,12,30,10,26,'wood',lambda X,Y,Z:(X%13==0)*-3+rt(X//13,0,5));b.put(107,217,8,31,26,29,'pale',lambda X,Y,Z:(Z==28)*1-(X%22==0)*1);b.put(108,112,17,22,26,72,'wood',1);b.put(212,216,17,22,26,72,'wood',-1);b.put(108,216,16,20,69,74,'wood2',1)
    for i,x in enumerate((122,139,204)): b.cyl(x,20,29,38,6,'iron',lambda X,Y,Z:(X<x-2)*2+(Z>=37)*2);b.cyl(x,20,38,40,5,'zinc',2);b.put(x-1,x+2,19,21,40,42,'gold',1)
    for i,x in enumerate((156,166,176,186)): b.cyl(x,16,29,31,4,'white',1);b.ball(x,16,32,3,2,2,['white','leaf','orange','white'][i],1)
    for i,x in enumerate((118,130,142,160,172,184,198)): b.put(x,x+1,40,41,52,62,'iron');b.ball(x,40,49,4,1,4,['iron','zinc','gold'][i%3],1)
    b.put(112,212,38,46,44,46,'wood',1);
    for x in range(114,210,7): b.put(x,x+4,40,44,46,46+4+x%5,['green','red','white','banana','blue'][x%5],0)
    b.lights.append((162,14,48,88))
    for x in (54,102,219): post(b,x,-4,10,82,'wood',5,'stone')
    # long tin roof in two steps, thatch over the counter
    roof(b,40,238,-10,104,82,32,tile_zinc('red',2,.64),ry=52,p=.95,trim='wood',cap='rust',scal=0);b.put(76,204,24,70,100,119,'dark');b.wall(76,204,20,101,120,boards('yellow',7,sd=9),3)
    for x in range(84,198,16): window(b,x,x+8,20,106,116,'wood',cols=1,rows=1,sill=0) if x%32 else None
    roof(b,64,216,6,92,120,28,tile_zinc('red',5,.60),ry=48,p=.95,trim='wood',cap='rust',scal=0)
    b.hf(104,222,-34,-4,lambda X,Y:(76+(Y+34)*.42+tile_straw('straw',3,9)(X,(Y+34)*1.15)[0],tile_straw('straw',3,9)(X,(Y+34)*1.15)[1],tile_straw('straw',3,9)(X,(Y+34)*1.15)[2],True),4)
    for i in range(5): b.put(104,222,-35,-34,71+i,72+i,'straw',i-3,lambda X,Y,Z,i=i:h2(X,0,9)*5<i+1)
    b.put(105,108,-32,-29,10,76,'log');b.put(218,221,-32,-29,10,76,'log',-1)
    chimney(b,190,210,30,48,120,166);
    I=icon(1405,209);sign(b,I,80-I.width//2,-16,88,3,'wood2')
    for x in (110,132,186,210): paper(b,x,-36,70,'lampion',4)
    # tables outside
    umbrella(b,20,-14,52,30,'cloth','cloth2',10);table(b,20,-16,10,13);[stool(b,x,y,10,'red') for x,y in ((2,-20),(38,-20),(20,-31))];b.cyl(16,-20,23,25,3,'white',1);b.ball(16,-20,26,2,2,1,'white',2);b.cyl(26,-18,23,27,2,'teal',1)
    table(b,20,34,10,12);[stool(b,x,y,10,'red') for x,y in ((4,30),(38,32))]
    for x in (134,156,178): stool(b,x,-10,10,'wood',13)
    b.put(-9,-6,-32,-29,10,66,'log');b.put(-9,-6,60,63,10,72,'log');bulbs(b,(-8,-31,64),(54,-6,82),8,7);bulbs(b,(-8,61,71),(56,24,84),6,6);rail(b,-8,54,62,10,16,'wood',1)
    b.put(50,64,-32,-29,10,34,'wood');b.put(52,62,-33,-32,14,32,'dark',lambda X,Y,Z:np.where((Z%5==1)&(h2(X,Z//5,2)>.25)&(X>53)&(X<61),5,0))
    pot(b,-20,-20,0,7,11,'clay',None,10,18,spike=11);pot(b,242,-16,0,6,10,'teal2','pink',8,12);basket(b,226,-30,10,7,'leaf',3);barrel(b,240,-34,0,6,16);bananas(b,104,-34,62,3);cat(b,150,-20,86,'zinc')
def smith(b):
    b.put(-8,96,-28,80,0,5,'stone',lambda X,Y,Z:stones('stone',9,16,4)(X,Y+60)[1]);b.put(-9,97,-30,-27,0,5,'stone2',lambda X,Y,Z:(Z==4)*1-(X%17==0)*2)
    # the forge, open to the street
    b.wall(-4,92,38,5,84,stones('stone2',8,15,7),5);b.put(-4,92,43,80,5,84,'dark')
    b.wall(14,62,16,5,30,bricks(5),4);b.put(14,62,20,40,5,30,'brick',-1);b.put(12,64,14,40,28,31,'stone2',lambda X,Y,Z:(Z==30)*1);b.put(20,56,18,34,31,33,'fire',lambda X,Y,Z:rt(X//2,Y//2,3)+1)
    R=np.random.default_rng(4)
    for i in range(16): x=22+R.random()*32;b.ball(round(x),round(20+R.random()*10),33+round(R.random()*2),2,2,1,'coal',int(R.random()*2)) if i%2 else b.put(round(x),round(x)+2,22,25,33,33+round(4+R.random()*8),'fire',int(R.random()*3))
    b.hf(8,68,12,40,lambda X,Y:(56+np.clip(1-np.abs(X-38)/30,0,1)*26,M['iron'],(X<38)*1+((X%15)==0)*-2,(np.abs(X-38)<30)),4);b.put(8,68,11,13,55,59,'iron',1);chimney(b,24,54,22,48,70,128,'brick',cap='stone');chimney(b,29,49,25,45,128,160,'brick')
    b.lights.append((38,6,34,96));b.lights.append((38,-10,20,60))
    for i,x in enumerate((68,75,82,88)): b.put(x,x+2,36,37,44,64,'wood',1);b.put(x-2,x+4,35,37,[42,62,42,60][i],[48,68,47,66][i],'iron',2)
    b.put(64,92,34,38,66,69,'wood',1)
    b.cyl(66,-8,5,14,8,'log',lambda X,Y,Z:(X%3==0)*-1);b.cyl(66,-8,13,14,7,'logend',1);b.put(56,78,-12,-4,20,26,'iron',lambda X,Y,Z:(Z==25)*3+1);b.put(61,72,-11,-5,14,20,'iron',0);b.put(50,57,-10,-6,22,25,'iron',2);b.put(70,72,-10,-8,26,28,'wood');b.put(68,74,-11,-7,27,31,'zinc',1)
    barrel(b,88,-14,5,7,17,top='blue');barrel(b,2,-12,5,7,17,top='blue')
    for x in (-8,92): post(b,x,-24,5,84,'wood',6,'stone')
    beam(b,-14,102,-25,84,'wood2',7,6);roof(b,-18,108,-32,90,91,30,tile_scale('slate','iron',10,9,2),ry=36,trim='wood',cap='slate',p=.96,scal=0)
    # the house
    b.put(100,220,0,88,0,86,'dark');b.wall(98,222,-4,0,84,stones('stone2',9,17,9),5);b.wall(96,224,-7,0,14,stones('stone',9,19,3),4)
    for z in range(6,82,12): b.put(97+(z//12%2)*0,106+(z//12%2)*5,-8,-3,z,z+10,'stone',lambda X,Y,Z:(Z==z+9)*1-(Z==z)*1);b.put(214-(z//12%2)*5,223,-8,-3,z,z+10,'stone',lambda X,Y,Z:(Z==z+9)*0-(Z==z)*1)
    door(b,118,146,-4,8,60,'wood2','stone',arch=10,lite=0);steps(b,114,150,-6,8,2,7);
    for z in (20,42): b.put(119,136,-2,0,z,z+3,'iron',2)
    window(b,170,202,-4,28,58,'wood','slate',cols=3,rows=2,sw=9,box='orange');gable(b,160,66,-20,96,84,62,tile_scale('slate','iron',10,9,8),stones('stone2',9,17,12),trim='wood',oh=14,over=9,cap='slate',p=.98)
    window(b,150,170,-6,104,124,'wood',None,cols=2,rows=2,arch=9);beam(b,98,222,-9,82,'wood',5,5);b.put(158,162,-10,-6,126,142,'wood',0)
    I=icon(1724,209);sign(b,I,194-I.width//2,-24,70,3,'wood2',hang=3);b.put(176,212,-14,-12,98,101,'iron',1)
    lantern(b,110,-12,76,5,'iron',1,r=66)
    # coal, iron and a wheel
    for i in range(46): a=R.random()*6.283;q=np.sqrt(R.random());b.ball(round(-22+np.cos(a)*q*13),round(-14+np.sin(a)*q*8),round((1-q)*11)+2,3,2,2,'coal',int(R.random()*4)-1)
    for j in range(3):
        for i in range(4-j): b.put(196+i*8+j*4,203+i*8+j*4,-30,-20,j*4,j*4+4,['zinc','gold','zinc'][j],lambda X,Y,Z,j=j:(Z==j*4+3)*1+(Y==-30)*-1)
    b.put(154,180,-15,-12,0,28,'wood',lambda X,Y,Z:((X-166.5)**2+(Z-13.5)**2<118)*-1,lambda X,Y,Z:((np.abs(np.sqrt((X-166.5)**2+(Z-13.5)**2)-11.6)<1.7)|((np.abs(X-166.5)<1.2)|(np.abs(Z-13.5)<1.2)|(np.abs(np.abs(X-166.5)-np.abs(Z-13.5))<1.1))&((X-166.5)**2+(Z-13.5)**2<130)|((X-166.5)**2+(Z-13.5)**2<9)))
    pot(b,234,-16,0,6,10,'clay',None,9,15,spike=9);vine(b,[(221,-9,6),(223,-10,50),(222,-22,84)],None,7,9,'leaf2',.8)
def carpenter(b):
    b.put(-6,150,-24,90,0,9,'wood',lambda X,Y,Z:rt((X+30)//9,0,2)-((X+30)%9==0)*3);b.put(-8,152,-26,-22,4,10,'log',lambda X,Y,Z:(Z==9)*1-(X%31==0)*2);[b.cyl(x,-24,0,5,5,'stone') for x in range(-2,150,29)];steps(b,46,100,-26,8,2,7,'wood')
    # tall barn with the big doors open
    b.wall(0,146,6,10,88,planks('pale',9,sd=5),5);b.put(0,146,11,88,10,88,'dark');b.dig(40,106,0,52,10,70);b.put(40,106,50,53,10,70,'warm',lambda X,Y,Z:(X%9==0)*-2+rt(X//9,0,8));b.put(40,106,11,52,9,10,'pale',lambda X,Y,Z:rt(X//8,Y//22,3)-(X%8==0)*2);b.lights.append((73,2,44,70))
    # inside: a half made boat on blocks, tools on the wall
    b.put(46,100,26,42,14,20,'log',0,lambda X,Y,Z:(X%24<5));b.put(42,104,24,42,20,38,'pale',lambda X,Y,Z:rt((Z-20)//4,0,3)+(Z>=36)*1-((Z-20)%4==0)*2,lambda X,Y,Z:(np.abs(X-73)/31)**2.4<((Z-18)/19.)*.9+.12);b.dig(48,98,27,40,32,39,w=lambda X,Y,Z:(np.abs(X-73)/27)**2.4<.9)
    for i,x in enumerate((48,57,66,78,88,97)): b.put(x,x+2,48,50,52,64,'wood',1);b.put(x-2,x+4,47,50,[50,62,51,60,50,62][i],[54,66,55,65,53,66][i],'zinc',1)
    for x,s in ((18,1),(106,-1)):
        b.put(x,x+22,-2,2,10,70,'wood',lambda X,Y,Z,x=x:rt((X-x)//6,0,6)-((X-x)%6==0)*2+np.where((np.abs((Z-10)%30-(X-x)*30/22)<2.2)|(Z<13)|(Z>66)|(np.abs(Z-40)<2),2,0))
    b.put(36,110,2,6,70,75,'wood2',1);b.put(37,41,3,7,10,72,'wood2',1);b.put(105,109,3,7,10,72,'wood2')
    for x in (-3,144): post(b,x,-1,10,92,'log',6,'stone',0)
    beam(b,-6,152,-2,88,'log',7,6);gable(b,73,80,-16,98,90,74,tile_shake('shake','wood',8,10,3),planks('yellow',8,sd=9),trim='log',oh=16,over=12,cap='log',p=.94,fin=None)
    for s in (-1,1):
        for i in range(24): b.put(73+s*i-2,73+s*i+3,-20,-16,int(172-i*.85)+(12 if i<0 else 0),int(178-i*.85),'log',1) if i<0 else None
        for i in range(-13,10): b.put(73+s*i-2,73+s*i+2,-20,-16,int(167-i*.95*1),int(173-i*.95*1),'log',int(i<0)-(i%5==0)*1)
    window(b,60,86,0,112,136,'wood','green2',cols=3,rows=2,sw=9,box='banana');b.put(71,75,-34,2,152,156,'log',1);b.put(73,74,-32,-31,136,152,'rope',1);b.put(70,77,-34,-29,148,153,'iron',1)
    I=icon(2044,209);sign(b,I,73-I.width//2,-24,82,2,'wood2')
    # lean-to for the timber
    b.wall(150,226,34,0,72,boards('wood',9,sd=11),4);b.put(148,228,-24,60,0,3,'floor',-1);logs(b,150,-12,3,7,4,5,40)
    for x in (150,222): post(b,x,-20,0,66,'log',5,'stone')
    beam(b,146,232,-21,66,'log',5,5);roof(b,142,238,-30,92,71,26,tile_shake('shake','wood',8,10,6),ry=40,trim='log',cap='log',p=.95,scal=0)
    # out front
    for x in (6,34): b.put(x,x+3,-46,-42,0,15,'wood',0);b.put(x+5,x+8,-46,-42,0,15,'wood',-1);b.put(x-1,x+9,-47,-40,13,16,'wood2',1)
    b.put(-4,48,-46,-39,16,19,'pale',lambda X,Y,Z:(Z==18)*1-(Y%4==0)*1);b.put(14,28,-44,-43,19,25,'zinc',1,lambda X,Y,Z:Z-19<=(X-14)*.35+1);b.put(27,32,-45,-42,19,26,'wood2',1)
    for i in range(7): b.put(112+i*4,115+i*4,-22+i%3,-20+i%3,8,58+h2(i,3)*14,['pale','yellow','wood'][i%3],lambda X,Y,Z:(h2(X,Z//5,4)<.2)*-1)
    for x,z in ((116,0),(134,0)): b.ball(x,-38,z+1,8,5,4,'yellow',0,lambda X,Y,Z:rt(X,Z+Y,3)+1)
    b.put(190,212,-44,-32,10,13,'pale',1);[b.put(q,q+2,-44+k,-42+k,0,10,'pale',-1) for q in (190,210) for k in (0,10)];b.put(190,212,-33,-31,13,30,'pale',lambda X,Y,Z:((X-190)%5==0)*1,lambda X,Y,Z:((X-190)%5<2)|(Z>26)|(X>209))
    lantern(b,26,-8,84,5,r=62);lantern(b,186,-26,66,4,r=60);pot(b,-18,-18,0,7,11,'clay','banana',9,13);barrel(b,236,-24,0,6,16);vine(b,[(-4,-6,10),(-5,-6,60),(-4,-10,96)],'orange',6,12,dens=.7)
S={k:v for k,v in globals().items() if k in('store','clinic','museum','cafe','smith','carpenter')}
if __name__=='__main__':
    for k in sys.argv[1:]: b=B();S[k](b);shoot(b,k,'h/');print(k,int((b.m>0).sum()),len(b.lights))
