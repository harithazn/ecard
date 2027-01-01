# the other four farm buildings, what is left of the old ones, and how they look while they are being built: python farm3.py [names], into b3/
import sys,big;from big import *
import props,farm,farm2,village2,shops
for m in (props,farm,farm2,village2,shops): grow(m)
from farm2 import *
from scipy.ndimage import binary_erosion
tube=props.tube;cogw=village2.cogw;rooster=farm.rooster;hb=farm.hb
FLAG=lambda s,w=13,d=9:(lambda X,Y,Z:rt(X//w,Y//d,s)-(X%w==0)*2)
def disc(b,x,y,z,r,m,t=0,d=3,hole=None): b.put(x-r-1,x+r+2,y,y+d,z-r-1,z+r+2,m,t if callable(t) else (lambda X,Y,Z:t+(X+(-Z)<x-z-r*.5)*1-(X+(-Z)>x-z+r*.7)*1),lambda X,Y,Z:((X-x)**2+(Z-z)**2<=(r+.3)**2)&(~hole(X,Z) if hole else True))
def can(b,x,y,z=0,m='milk'): b.cyl(x,y,z,z+15,6,m,lambda X,Y,Z:(X<x-2)*1-(X>x+3)*2+(Z%7==0)*-1,lambda t:6-np.clip(t-.72,0,1)*9);b.cyl(x,y,z+15,z+18,4,m,1)
def glassjar(b,x,y,z,r,h,bits,lid='red'):   # a jar as big as a child, full to the top
    def mm(X,Y,Z): a=np.arctan2(Y-y+.5,X-x+.5)*r;c=(h2(np.floor(a/6),(Z-z)//7,bits_sd)*len(bits)).astype(int);return np.array([M[q] for q in bits])[np.clip(c,0,len(bits)-1)]
    bits_sd=int(x+z)%50
    def tt(X,Y,Z): a=np.arctan2(Y-y+.5,X-x+.5)*r;e=(np.floor(a)%6==0)|((Z-z)%7==0);return np.where((X-x<-r*.35)&(X-x>-r*.72),3,np.where(e,-2,0))-(X-x>r*.6)*1
    b.cyl(x,y,z,z+h,r,mm,tt,lambda t:r*(.86+.14*np.sin(np.clip(t*2.2,0,1)*1.57))-np.clip(t-.86,0,1)*r*1.6);b.cyl(x,y,z+h-3,z+h,r,'pane',2,lambda t:r*.84);b.cyl(x,y,z+h,z+h+5,r-1,lid,lambda X,Y,Z:(Z>=z+h+4)*1-(X%4==0)*1)
    b.cyl(x,y,z+h-2,z+h,r,lid,lambda X,Y,Z:0-(X%3==0)*2,lambda t:r+1.2)
def shed(b):
    b.put(0,124,-6,76,0,4,'stone',FLAG(5));b.put(6,118,6,70,4,64,'dark');b.wall(4,120,0,4,24,stones('stone2',8,14,9),5);b.wall(4,120,0,24,68,boards('ochre',8,sd=3),5)
    for x in (2,118): b.put(x,x+5,-3,1,4,68,'wood2',lambda X,Y,Z,x=x:(X==x)*1-(X==x+4)*1)
    # the wide door stands open all day: a bench, a vice, wheels on the wall
    b.dig(38,80,-3,28,4,58);b.put(38,80,26,28,4,58,'wood',lambda X,Y,Z:-1-(X%9==0)*1);b.put(38,80,8,26,3,5,'oak2',lambda X,Y,Z:0-(X%8==0)*2)
    b.put(41,77,14,24,22,26,'pale',lambda X,Y,Z:(Z>24)*1-(X%12==0)*1);[b.put(x,x+3,14,17,4,22,'wood',0) for x in (42,73)];disc(b,50,22,42,8,'copper',hole=lambda X,Z:(X-50)**2+(Z-42)**2<7);disc(b,66,22,45,6,'gold',hole=lambda X,Z:(X-66)**2+(Z-45)**2<5);b.put(46,54,15,20,26,31,'iron',1);jar(b,62,18,26,4,9,'red3' if 'red3' in M else 'red');b.put(68,74,16,20,26,30,'pale',1)
    b.lights.append((59,2,44,86));b.put(36,82,-3,2,58,62,'wood2',lambda X,Y,Z:(Z>60)*1)
    b.put(80,122,-5,-3,59,62,'iron',1);b.put(82,116,-5,-2,5,58,'green2',lambda X,Y,Z:rt((X-82)//6,0,4)-((X-82)%6==0)*2);b.put(82,116,-6,-4,5,58,'white',1,lambda X,Y,Z:(X<86)|(X>=112)|(Z<9)|(Z>=54)|(np.abs((Z-9)-(X-82)*45/34)<3));b.put(84,86,-7,-5,28,38,'gold',1)
    window(b,12,30,0,36,54,'white',None,cols=2,rows=2,sw=0,box='orange')
    roof(b,-8,132,-18,78,68,46,tile_zinc('zinc',4,.55),ry=30,trim='wood',cap='rust',scal=0,p=.96)
    chimney(b,92,112,34,54,84,134,'brick');cogw(b,59,-22,80,11,'copper',10);b.ball(59,-26,80,3,2,3,'gold',1)
    barrel(b,126,-10,0,8,20,top='blue');b.put(125,128,-12,-9,20,70,'copperg',lambda X,Y,Z:(Z%14==0)*-2+1);crate(b,6,-22,0,20,13,12,'pale','coal');lantern(b,33,-8,66,5,r=66);logs(b,-14,-14,0,3,2,4,16);plant(b,112,-14,0,8,5,9,'banana',seed=4)
def pickle(b):
    b.put(2,122,-6,84,0,4,'stone',FLAG(8));b.put(10,114,8,80,4,120,'dark',0,lambda X,Y,Z:Z<62+58*(1-np.abs(X-62)/56.))
    b.wall(8,116,2,4,16,stones('stone2',8,14,3),5);b.wall(8,116,2,16,64,planks('cream2',7,sd=4),5)
    gable(b,62,54,-16,84,62,60,tile_scale('green','green2',10,9,3),planks('cream2',7,sd=7),trim='white',oh=18,over=9,cap='green2',p=.96)
    for x in (5,113): b.put(x,x+6,-2,3,4,64,'green2',lambda X,Y,Z,x=x:(X==x)*1-(X==x+5)*1)
    b.put(6,118,-4,1,60,66,'white',lambda X,Y,Z:(Z==65)*1-(Z==60)*1)
    door(b,48,76,2,4,54,'green2','white',arch=12);steps(b,44,80,0,5,2,7)
    # the shelf under the roof, where the small ones ripen in the sun
    b.dig(42,82,-3,12,74,98);b.put(42,82,10,13,74,98,'dark');b.put(38,86,-4,3,71,74,'white',1);b.put(38,86,-3,2,98,101,'white',1);[b.put(x,x+4,-3,2,74,98,'white',lambda X,Y,Z:0) for x in (38,82)]
    for i,(x,m,l) in enumerate(((49,'melon','red'),(58,'orange','banana'),(67,'purple','white'),(76,'red','green2'))): b.cyl(x,4,74,87,4,m,lambda X,Y,Z,x=x:(X<x-1)*3-(X>x+2)*1-((Z%5)==0)*1);b.cyl(x,4,87,90,4,l,1)
    b.lights.append((62,-2,86,54))
    # a string of peppers and one of garlic
    for x,m in ((26,'red'),(98,'milk')):
        b.put(x,x+1,-4,-3,24,58,'rope')
        for i in range(8): b.ball(x+(3 if i%2 else -3),-5,54-i*4,2,2,3,m,1-(i%3==0)*1)
    glassjar(b,8,-16,0,13,30,('green','green2','green','bam'),'red');glassjar(b,112,-14,0,13,26,('orange','banana','orange2','red'),'blue');glassjar(b,92,-22,0,8,16,('purple','pink','purple'),'white')
    plant(b,30,-12,0,8,5,9,'banana',seed=3);vine(b,[(119,-4,6),(120,-5,44),(118,-10,64)],None,6,5,'leaf2',.8);lantern(b,40,-10,62,5,r=60);barrel(b,28,-24,0,7,14,top='melon')
def dairy(b):
    b.put(0,124,-6,76,0,4,'stone2',FLAG(2));b.put(6,100,6,70,4,62,'dark');b.wall(4,92,0,4,14,stones('stone2',8,14,9),5);b.wall(4,92,0,14,66,planks('milk',8,sd=2),5)
    b.put(2,7,-3,1,4,66,'cobalt',lambda X,Y,Z:(X==2)*1-(X==6)*1)
    roof(b,-8,100,-18,78,66,46,tile_scale('cobalt','blue',10,9,4),ry=32,trim='white',cap='cobalt',flare=2)
    # the round cool room, with a cheese for a weathercock
    b.cyl(100,18,0,14,27,'stone2',lambda X,Y,Z:rt(((np.arctan2(Y-18+.5,X-100+.5)+4)*27//9).astype(int),Z//5,3)-(Z%5==0)*1);b.cyl(100,18,14,92,25,'milk',lambda X,Y,Z:(X<90)*1-(X>114)*1-((Z%9)==0)*1);b.cyl(100,18,60,65,27,'cobalt',lambda X,Y,Z:(Z>=64)*1);b.cyl(100,18,88,93,28,'white',lambda X,Y,Z:(Z>=92)*1-(X%5==0)*1)
    def cone(X,Y): q=np.sqrt((X-100+.5)**2+(Y-18+.5)**2);d,m,t=tile_scale('cobalt','blue',8,8,6)((np.arctan2(Y-18+.5,X-100+.5)+4)*26,(34-q)*1.9);return 92+56*np.clip(1-q/34.,0,1)**.88+d,m,t,q<=33.5
    b.hf(64,137,-18,55,cone,7);b.put(88,114,14,20,150,166,'banana',lambda X,Y,Z:(Z-150>(X-88)*.62-2)*2-(Z<152)*1,lambda X,Y,Z:(Z-150<=(X-88)*.62)&((X-106)**2+(Z-155)**2>5)&((X-99)**2+(Z-152.5)**2>2.2)&((X-111)**2+(Z-161)**2>3));b.put(112,114,13,21,150,167,'orange',0);b.put(99,102,18,20,146,154,'iron',1)
    window(b,92,108,-9,30,48,'white','blue',cols=2,rows=2,arch=6,sw=0,box='pink');b.put(88,112,-10,-7,66,68,'white',0)
    # a door in two halves: the top one is open
    door(b,40,66,0,4,54,'blue','white',arch=8,lite=0);b.dig(40,66,-2,6,32,54,w=lambda X,Y,Z:(Z<46)|(((X-52.5)/13.)**2+((Z-46)/8.)**2<=1));b.put(40,66,6,8,32,54,'warm',0);b.put(38,68,-4,2,30,33,'white',1);b.lights.append((53,-2,44,70));steps(b,36,70,-2,5,2,7)
    b.ball(53,5,40,7,3,7,'cloth',0);b.ball(49,3,43,3,2,4,'coal',0);b.ball(53,2,37,4,2,3,'blush' if 'blush' in M else 'pink',1);[b.put(x,x+2,1,3,42,44,'ink',-2) for x in (50,55)];[b.put(x,x+3,4,6,46,49,'cream',0) for x in (46,58)]   # the cow next door looks out
    window(b,12,30,0,32,52,'white','blue',cols=2,rows=2,sw=5,box='pink')
    # cheeses on the bench, cans, a churn
    b.put(66,94,-24,-14,10,13,'pale',lambda X,Y,Z:(Z==12)*1-(Y%4==0)*1);[b.put(x,x+2,-23,-15,0,10,'wood',0) for x in (68,90)]
    for x,z,r,m in ((73,13,6,'banana'),(73,18,5,'gold'),(86,13,6,'red')): b.cyl(x,-19,z,z+5,r,m,lambda X,Y,Z,z=z:(Z==z+4)*1-(Z==z)*1)
    can(b,0,-12);can(b,14,-18);can(b,28,-13,0,'zinc');b.cyl(124,-18,0,18,7,'pale',lambda X,Y,Z:0-(X%4==0)*2+(X<122)*1,lambda t:7-2*t);b.cyl(124,-18,18,20,6,'oak',1);b.put(123,125,-19,-17,20,34,'wood',1);plant(b,112,-20,0,7,5,8,'banana',seed=8)
def fishy(b,x,y,z,m,s=0):   # a smoked fish, tail up
    b.put(x,x+1,y,y+1,z,z+4,'rope',1);b.put(x-2,x+3,y,y+2,z-4,z,m,-1,lambda X,Y,Z:np.abs(X-x)<=(Z-z+5)*.7);b.ball(x,y,z-12,3,2,8,m,0,lambda X,Y,Z:(X<x)*1-(X>x+1)*1-((X+Z)%4==0)*1);b.put(x-1,x,y-2,y-1,z-18,z-17,'ink',-2)
def smoke(b):
    b.put(0,124,-6,76,0,4,'stone',FLAG(6));b.put(12,90,8,70,4,84,'dark');b.wall(10,92,2,4,20,stones('stone',8,14,5),5);b.wall(10,92,2,20,86,bricks(5),5)
    for z in range(6,82,13): b.put(8,16+(z//13%2)*5,-1,4,z,z+10,'stone2',lambda X,Y,Z,z=z:(Z==z+9)*1-(Z==z)*1);b.put(86-(z//13%2)*5,94,-1,4,z,z+10,'stone2',lambda X,Y,Z,z=z:(Z==z)*1-1)
    door(b,38,64,2,4,54,'wood2','stone2',arch=12,lite=0);[b.put(39,54,3,5,z,z+3,'iron',2) for z in (16,38)];steps(b,34,68,0,5,2,7)
    for x in (20,72): # slits that glow
        for i in range(3): b.dig(x+i*4,x+i*4+2,0,6,62,76);b.put(x+i*4,x+i*4+2,5,7,62,76,'fire',0)
    b.lights.append((50,-4,70,70));roof(b,0,102,-14,78,86,44,tile_scale('plumr','plumr2',10,9,2),ry=32,hip=(22,22),trim='wood',cap='plumr2',scal=0,p=.95)
    b.put(36,66,20,46,112,142,'dark');[b.put(x,x+4,18,48,112,142,'wood2',lambda X,Y,Z:0) for x in (36,62)];[b.put(36,66,17,20,z,z+4,'wood',lambda X,Y,Z,z=z:(Z==z+3)*2) for z in (114,121,128,135)];roof(b,28,74,10,54,140,20,tile_scale('plumr','plumr2',8,7,6),ry=32,hip=(12,12),trim='wood',cap='plumr2',scal=0);b.smoke.append((51,32,160))
    # the open side: three poles, and today's catch
    for x in (100,126): post(b,x,-12,0,62,'wood',5,'stone')
    b.hf(92,136,-18,50,lambda X,Y:(72+(Y+18)*.34,np.where((X//6)%3==0,M['plumr2'],M['plumr']),rt(X//6,Y//9,3)-((Y+18)%9==0)*2,True),4);beam(b,94,134,-12,54,'pale',4,4);b.put(94,134,20,24,4,70,'wood2',lambda X,Y,Z:-1-(Z%9==0)*1)
    for i,x in enumerate((104,111,118,125)): fishy(b,x,-11,54,('orange','clay','amber' if 'amber' in M else 'orange','clay')[i])
    logs(b,-18,-16,0,4,3,5,20);b.put(78,80,-14,-12,0,30,'wood',1);b.put(72,86,-15,-11,26,34,'iron',1,lambda X,Y,Z:(X<81));basket(b,112,-22,0,8,'zinc',3,8);lantern(b,72,-8,58,5,r=64);plant(b,86,-12,0,8,5,9,None,seed=5)
NEW=dict(shed=shed,pickle=pickle,dairy=dairy,smoke=smoke)
# ---- what the years left of the old places. Low walls with moss on them, one corner that would not fall, and one thing that tells you what it was
def mossy(b,sd=1,much=.5,zmin=6):   # green on everything that looks up, hanging over the edge here and there
    m,t=b.m,b.t;H=top(b);X,Y=np.nonzero(H>=zmin);z=H[X,Y];n=vn(X/9.,Y/7.,sd)*.65+vn(X/3.,Y/3.,sd+2)*.35;ok=(n<much)&~np.isin(m[X,Y,z],[M[k] for k in ('leaf','leaf2','pleaf','pleaf2','gold','milk','iron','copper','rope')]);X,Y,z=X[ok],Y[ok],z[ok]
    for k in range(7):
        q=(z-k>=0)&(h2(X//2,Y//3,sd+5)*9>k*1.35);a,c,e=X[q],Y[q],z[q]-k;s=m[a,c,e]>0;a,c,e=a[s],c[s],e[s];m[a,c,e]=M['pleaf' if k<2 else 'pleaf2'];t[a,c,e]=np.where(k<2,(h2(a//2,c//2,3)*3).astype(int)-0,-k//3)
def stumps(b,x0,x1,y0,y1,tex,side,h,hb,sd=1,T=7):   # four walls, broken off at different heights
    jag=lambda u,s:vn(u/17.,s,sd)*16+vn(u/5.,s+3,sd)*7-10
    b.wall(x0,x1,y1,0,150,tex,T,lambda X,Z:Z<hb(X)+jag(X,1));b.wall(x0,x1,y0,0,90,tex,T,lambda X,Z:Z<h(X)+jag(X,5)*.6)
    for x,s in ((x0,0),(x1-T,-1)): b.put(x,x+T,y0+T,y1,0,150,side,lambda X,Y,Z,s=s:s+rt(Y//11,Z//7,sd)-((Z%7)==0)*1,lambda X,Y,Z,s=s:Z<(h(np.full_like(Y,x))*(y1-Y)+hb(np.full_like(Y,x))*(Y-y0))/(y1-y0)+jag(Y,9+s))
def rubble(b,x,y,n,ms=('stone2','stone'),sd=1,r=16):
    R=np.random.default_rng(sd)
    for i in range(n): a=R.random()*6.283;q=np.sqrt(R.random());w=3+int(R.random()*5);X,Y=int(x+np.cos(a)*q*r),int(y+np.sin(a)*q*r*.7);z=int((1-q)*7);b.put(X,X+w+2,Y,Y+w,0,z+w-1,ms[i%len(ms)],lambda X_,Y_,Z_,z=z,w=w:(Z_==z+w-2)*1+int(R.random()*2)-1)
def fallen(b,p,q,r=3,m='oak2'): tube(b,p,q,r,m,0)
def weeds(b,L,sd=1):
    for i,(x,y,s) in enumerate(L): plant(b,x,y,1,5*s,3.4*s,8*s,None,None,'pleaf' if i%2 else 'leaf2',seed=sd+i)
def coop0(b):
    b.put(6,150,0,66,0,3,'oak2',lambda X,Y,Z:rt(X//9,Y//23,3)-(X%9==0)*2-1,lambda X,Y,Z:h2(X//9,Y//23,8)<.72);stumps(b,0,156,0,70,planks('cream2',7,sd=2),'cream2',lambda X:12+(np.abs(X-20)<14)*-14,lambda X:26+np.clip((X-96)/60.,0,1)*34,3)
    for x in (100,150): b.put(x,x+6,64,70,0,92-(x>120)*18,'tealr2',lambda X,Y,Z,x=x:(X==x)*2-(X==x+5)*1)
    fallen(b,(98,62,88),(46,40,30),3,'oak');b.hf(108,166,40,80,lambda X,Y:(58+(Y-40)*.35-np.abs(X-136)*.05,np.where((X//10+Y//9)%2==0,M['tealr'],M['tealr2']),rt(X//10,Y//9,4)-((Y%9)==0)*2,h2(X//10,Y//9,6)<.74),4)
    # three nests in a row, and in one of them an egg
    b.put(18,90,48,62,3,26,'oak',lambda X,Y,Z:(Z==25)*1-(X%24==0)*2)
    for i,x in enumerate((21,45,69)): b.dig(x,x+18,46,58,9,23);b.put(x,x+18,57,59,9,23,'dark');b.put(x,x+18,47,57,7,12,'hay',lambda X,Y,Z:rt(X,Z,4+i)+1)
    b.ball(54,50,14,4,4,5,'eggs',1)
    for i in range(34): b.put(10,30,-4-i,-3-i,max(0,9-i//4),max(2,11-i//4),'oak',1-(i%7==0)*3)
    b.put(58,61,-18,-15,2,4,'milk',2);tube(b,(52,-16,2),(70,-22,6),1.6,'milk',2);tube(b,(56,-18,4),(66,-16,8),1.2,'milk',1)   # one white feather
    rubble(b,128,-10,9,('tealr','tealr2','oak2'),4,18);mossy(b,2,.44);weeds(b,((-6,-8,1.2),(40,20,1),(112,24,1.5),(160,0,1.2),(76,-8,.8),(136,40,1)),3)
def barn0(b):
    b.put(6,182,0,76,0,3,'soil',lambda X,Y,Z:rt(X//5,Y//4,3));tx=boards('barn',8,sd=3);st=stones('stone2',8,14,9)
    tt=lambda X,Z:tuple(np.where(Z<26,a,c) for a,c in zip(st(X,Z),tx(X,Z)));stumps(b,0,188,0,80,tt,'stone2',lambda X:16+(np.abs(X-76)<34)*-22,lambda X:36+np.clip(1-np.abs(X-40)/46.,0,1)*62,5,8)
    # one leaf of the big door still hangs on its post
    for x,h in ((4,70),(178,58)): b.put(x,x+8,60,67,0,h+18,'oak2',lambda X,Y,Z,x=x:(X==x)*1-(X==x+7)*1-(Z%23==0)*1)
    for x,h in ((40,84),(108,66)): b.put(x,x+7,-4,3,0,h,'white',lambda X,Y,Z,x=x:(X==x)*1-(X==x+6)*1)
    b.put(114,152,-5,-1,2,62,'barn2',lambda X,Y,Z:rt((X-114)//6,0,2)-((X-114)%6==0)*2,lambda X,Y,Z:Z<60-vn(X/6.,1,7)*9);b.put(114,152,-7,-4,2,58,'white',1,lambda X,Y,Z:((X<118)|(X>=148)|(Z<6)|(np.abs((Z-6)-(X-114)*50/38)<3)|(np.abs((56-Z)-(X-114)*50/38)<3))&(Z<56-vn(X/6.,1,7)*9))
    fallen(b,(44,0,80),(96,30,6),4,'oak2');fallen(b,(60,78,92),(150,50,22),3,'oak');hb(b,58,46,3);hb(b,68,50,17,20,12,10)
    can(b,20,-14);can(b,6,-18,0,'zinc');b.ball(164,-12,5,8,6,5,'copper',0);b.put(160,169,-14,-10,8,10,'iron',1);rubble(b,170,24,12,('stone2','barn','stone'),6,18)
    rooster(b,196,-16,0);mossy(b,4,.42);weeds(b,((-4,-6,1.2),(30,24,1.3),(94,20,1),(140,34,1.5),(190,2,1.3),(84,-8,.8)),11)
def silo0(b):   # six stone legs, all the same height, holding up nothing at all
    for i in range(6):
        x,y=[(14,64),(48,70),(82,64),(14,6),(48,0),(82,6)][i]
        b.cyl(x,y,0,22,8,'stone2',lambda X,Y,Z,x=x:(X<x-3)*1-(X>x+3)*1-(Z%8==0)*1,lambda t:8-2.6*t);b.cyl(x,y,22,29,13,'stone2',lambda X,Y,Z,x=x:(Z>=27)*1+(X<x-4)*1-(X>x+6)*1,lambda t:13-3.4*t)
    b.put(20,66,26,29,0,3,'bam',lambda X,Y,Z:(X%9==0)*-2+1);b.put(36,80,34,37,0,3,'bam2',lambda X,Y,Z:(X%9==0)*-2+1)
    for i in range(26): b.put(30+int(h2(i,2)*36),33+int(h2(i,2)*36)+int(h2(i,5)*9),22+int(h2(i,9)*26),24+int(h2(i,9)*26),0,2,'straw',int(h2(i,1)*4)-1)
    mossy(b,6,.5);weeds(b,((-4,-4,1.1),(94,-2,1.3),(66,40,.9),(28,40,.8),(50,-14,.8)),21)
def shed0(b):
    b.put(6,150,0,66,0,3,'stone',FLAG(4));b.put(6,150,0,66,2,3,'coal',lambda X,Y,Z:rt(X//17,Y//13,2)-(X%17==0)*1,lambda X,Y,Z:vn(X/26.,Y/15.,4)>.36);stumps(b,0,156,0,70,stones('stone2',8,14,9),'stone2',lambda X:13+(np.abs(X-92)<16)*-16,lambda X:30+np.clip((X-110)/46.,0,1)*22,8)
    # the chimney with its hearth never fell
    b.wall(14,62,30,0,58,bricks(5),6);b.put(14,62,34,68,0,58,'brick',-1);b.dig(24,52,26,46,4,30,w=lambda X,Y,Z:(Z<20)|((X-37.5)**2/196.+(Z-20)**2/100.<=1));b.put(24,52,44,46,4,32,'dark');b.put(10,66,26,32,34,39,'stone2',lambda X,Y,Z:(Z==38)*1-(X%15==0)*1);b.wall(22,54,36,58,124,bricks(9),6,lambda X,Z:Z<122-vn(X/5.,2,4)*13);b.put(22,54,40,64,58,112,'brick',-1)
    b.put(28,46,32,40,4,7,'coal',lambda X,Y,Z:rt(X//3,Y//3,2));b.ball(104,50,10,11,7,9,'iron',0);b.put(98,110,44,56,18,20,'iron',1)
    cogw(b,128,-6,15,15,'copper',10);b.put(82,118,20,26,20,24,'oak',lambda X,Y,Z:(Z==23)*1-(X%12==0)*1);[b.put(x,x+4,21,25,0,20,'oak2',0) for x in (84,112)];b.put(90,98,20,25,24,31,'iron',1)
    b.hf(110,160,10,46,lambda X,Y:(6+(X-110)*.42+np.sin(X*.9)*1,M['zinc'],np.where((X//4)%2==0,1,-1)+0,vn(X/9.,Y/9.,3)<.72),3);barrel(b,-4,-10,0,8,19,top='blue');rubble(b,72,-8,10,('brick','stone2'),5,15)
    mossy(b,9,.42);weeds(b,((68,14,1.2),(146,-6,1.1),(100,-8,.9),(160,20,1.2),(20,-8,1)),31)
OLD=dict(coop=coop0,barn=barn0,silo=silo0,shed=shed0)
# ---- while it is being built: !1 the bones, !2 half of it with bamboo round it, !3 the whole house inside its bamboo (when it is made bigger)
H_=HOUSE;hx=lambda v:ri(H_.x(v));hy=lambda v:ri(H_.y(v));hz=lambda v:ri(H_.z(v))
ALL={**NEW,**{k:getattr(farm,k) for k in ('coop','barn','silo','mill','home')},'cabin':village2.cabin,'container':village2.container}
SP=dict(coop=(('tealr','tealr2'),70,-8,164,76),barn=(('bslate','bslate2'),78,-6,196,96),silo=(('straw',),92,-6,104,96),mill=(('red','red2'),146,8,122,96),shed=(('zinc','rust'),68,-4,128,96),pickle=(('green','green2'),62,0,122,70),dairy=(('cobalt','blue'),66,-2,132,80),smoke=(('plumr','plumr2'),74,0,134,76),
 home=(('terra','brick'),80,-6,220,96),cabin=(('wood','wood2'),74,-4,200,90),container=(('teal','teal2'),70,-4,200,80))
def whole(k):
    b=B()
    with at(HOUSE): ALL[k](b)
    return b
def bones(k):
    b=whole(k);rm,zr,x0,x1,l=SP[k];m,t=b.m,b.t;X=np.arange(NX)[:,None,None]-MX;Y=np.arange(NY)[None,:,None]-MY;Z=np.arange(NZ)[None,None];zz=hz(zr)
    S=(m>0)&(X>=hx(x0))&(X<hx(x1))&((Y>=hy(-4))|(Z>zz-10));m[~S]=0;sill=S&(Z<9);core=binary_erosion(S,np.ones((3,3,3)),iterations=5);sh=S&~core&~sill;X0=hx(x0)+6
    stud=(X-X0)%27<5;rail=(Z%47<5)|(np.abs(Z-zz)<3);pur=(Z>zz)&(Y%25<5);keep=sh&(stud|rail|pur);m[:]=np.where(sill,m,np.where(keep,np.where(rail&~stud,M['oak'],M['pale']),0));t[:]=np.where(keep,np.where(stud,((X-X0)%27==0)*1-((X-X0)%27==4)*1,(Z%47==4)*1-(Z%47==0)*1)+rt((X-X0)//27,Z//40,3),t);b.lights=Spots();b.smoke=Spots()
    timber(b,hx(x0)+4,-62,48);return b
def half(k,all_=0):
    b=whole(k);rm,zr,x0,x1,l=SP[k];a,c=hx(x0),hx(x1);cut=(a+c)//2+6;L=hz(l) if k not in ('silo','mill') else hz(l)
    frame_(b,rm,hz(zr)-4,done=(lambda X,Y:X<9999) if all_ else (lambda X,Y:X<cut),sd=len(k),box=(a-8,c+8,-40),lift=(L-26,L+22) if k not in ('mill',) else (L-10,L+52),ladder=c-26,deck=((.5,1),(0,.5)))
    if not all_: pile(b,a-4,-56,rm[0],3);sandp(b,c-2,-40,13)
    return b
def pegs(w,d=3):   # the first morning: pegs, string, wood, stone and a board that says what is coming
    b=B();W=w*32-10;D=d*50;fl=lambda X,Y,Z:0
    for y in (0,D): b.put(4,W,y,y+1,11,12,'cream',1)
    for x in (4,W-1): b.put(x,x+1,0,D,11,12,'cream',0)
    for x in (2,W-4):
        for y in (-1,D-1): b.put(x,x+5,y-1,y+4,0,19,'pale',lambda X,Y,Z,x=x:(X==x)*1-(X==x+4)*1);b.put(x,x+5,y-1,y+4,14,20,'red',lambda X,Y,Z,x=x:(X==x)*1-(X==x+4)*1)
    timber(b,12,18,46);R=np.random.default_rng(w);cx=W-26
    for j in range(3):
        for i in range(4-j): b.ball(cx-16+i*11+j*5,24+(i%2)*3,5+j*8,6,6,5,'stone2',int(R.random()*3)-1)
    x=W//2-17;[b.put(q,q+4,D-18,D-14,0,30,'wood',0) for q in (x+4,x+27)];b.put(x,x+35,D-19,D-15,24,52,'wood2',lambda X,Y,Z:(Z==51)*1);b.put(x+2,x+33,D-21,D-18,26,50,'paper',1)
    b.put(x+10,x+25,D-22,D-20,28,38,'cobalt',0);b.put(x+6,x+29,D-22,D-20,38,48,'cobalt',1,lambda X,Y,Z:np.abs(X-x-17)<=(48-Z)*1.1);b.put(x+15,x+20,D-23,D-21,28,34,'paper',1)
    tube(b,(cx-34,6,0),(cx-28,12,38),1.6,'oak');b.put(cx-34,cx-22,11,14,36,39,'oak',1);b.put(cx-39,cx-29,2,6,0,11,'zinc',1);return b
def one(k):
    b=B()
    if k.startswith('site'): b=pegs(int(k[4:]))
    elif k[-2:]=='!1': b=bones(k[:-2])
    elif k[-2:] in ('!2','!3'): b=half(k[:-2],k[-1]=='3')
    elif k.endswith('!0'): OLD[k[:-2]](b)
    else:
        with at(HOUSE): NEW[k](b)
    shoot(b,k,'b3/');return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=sys.argv[1:] or list(NEW)+[k+'!0' for k in OLD]+[k+e for k in SP for e in ('!1','!2','!3') if k not in ('home','cabin','container') or e=='!3']+['site%d'%w for w in (4,5,6,8)]
    with Pool(4) as p: print(p.map(one,ks,1))
