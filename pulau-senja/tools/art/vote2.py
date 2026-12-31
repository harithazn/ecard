# the vote, and Granny Joy's house, at their true size, into p3/: python vote2.py [names]. A grown-up is 76 dots tall
import sys;import big,props,farm,farm2,things2,bread2;from props import *;from things2 import *;from big import *;from vx import *;from big import B,at,ONE,Id;from bread2 import candle
shoot=big.shoot
for n,h,k in [('ribbon','d83a4a',{}),('paper','fdf6e4',{}),('paper2','e8dcc0',{}),('box','8a4a30',{}),('box2','6a3424',{}),('fresh','e8b878',{}),('fresh2','cc9250',{}),('teal3','3a9a90',{}),('sky2','6ab4e0',{}),('sun2','f8c83c',{}),('blade','c4d0d8',dict(d=.7,l=.5)),('blade2','8a98a4',{}),('mud','7a5438',{}),('string','f4ecd8',{}),('brass','e0a83a',dict(d=.8,l=.6))]:
    if n not in M: M[n]=mat(n,h,**k)
F={}
def add(k):
    def d(f): F[k]=f;return f
    return d
FONT={'V':['1...1','1...1','1...1','.1.1.','.1.1.','..1..'],'O':['.111.','1...1','1...1','1...1','1...1','.111.'],'T':['11111','..1..','..1..','..1..','..1..','..1..'],'E':['11111','1....','1111.','1....','1....','11111'],'M':['1...1','11.11','1.1.1','1...1','1...1','1...1'],'I':['111','.1.','.1.','.1.','.1.','111'],'N':['1...1','11..1','1.1.1','1..11','1...1','1...1'],'S':['.1111','1....','.111.','....1','....1','1111.'],'H':['1...1','1...1','11111','1...1','1...1','1...1'],'A':['.111.','1...1','1...1','11111','1...1','1...1'],'R':['1111.','1...1','1111.','1.1..','1..1.','1...1']}
def write(b,s,x,y,z,m,k=1):
    for c in s:
        if c==' ': x+=3*k;continue
        G=FONT[c]
        for j,r in enumerate(G):
            for i,q in enumerate(r):
                if q=='1': b.put(x+i*k,x+i*k+k,y,y+1,z-(j+1)*k,z-j*k,m,0)
        x+=(len(G[0])+1)*k
def stack(b,x,y,z,n,w=11,d=8,sd=1):   # a pile of paper that nobody has made straight
    R=np.random.default_rng(sd)
    for i in range(n): o=int(R.integers(-1,2));q=int(R.integers(-1,2));b.put(x+o,x+w+o,y+q,y+d+q,z+i,z+i+1,'paper' if i%3 else 'paper2',lambda X,Y,Z,o=o:(X<x+o+2)*1-(X>x+w+o-3)*1)
@add('ballot')
def ballot(b):   # one table, one box, one pencil on a string. Elder Henry has slept with the key
    x0,x1=48,152
    for x in (x0+5,x1-10): b.put(x,x+5,-12,-7,0,28,'wood2',lambda X,Y,Z,x=x:(X==x)*1);b.put(x,x+5,8,13,0,28,'wood2',-1)
    b.put(x0,x1,-15,15,26,29,'cream2',lambda X,Y,Z:(Z==28)*1+(X<x0+8)*1);w=13
    b.put(x0-1,x1+1,-17,-15,7,29,lambda X,Y,Z:np.where(Z<11,M['ribbon'],np.where(Z<13,M['white'],M['teal3'])),lambda X,Y,Z:((X-x0)%w<3)*1-((X-x0)%w>w-4)*1+(Z>26)*1,lambda X,Y,Z:Z>9-2.5*np.abs(np.sin((X-x0)*np.pi/w)))
    write(b,'VOTE',76,-18,26,'white',2)
    b.put(80,120,-11,11,29,60,'box',lambda X,Y,Z:(X<84)*1-(X>115)*1+(Z>57)*1+((X-80)%10==0)*-1);b.put(78,122,-13,13,60,64,'box2',lambda X,Y,Z:(Z>62)*1+(X<82)*1);b.put(90,110,-3,-1,63,65,'dark',-2);b.put(92,108,-14,-11,30,33,'box2',1)
    b.put(95,105,-13,-11,46,57,'brass',lambda X,Y,Z:(X<98)*1-(X>102)*1);b.put(99,101,-14,-13,49,53,'dark',0);[b.put(x,x+3,-12,12,29,61,'brass',lambda X,Y,Z,x=x:(X==x)*1) for x in (81,116)]
    b.put(97,104,-2,0,64,71,'paper',lambda X,Y,Z:(X<99)*1,lambda X,Y,Z:Z<71-(X-97)//3)                                       # a slip that did not go all the way in
    stack(b,55,-8,29,7,sd=3);stack(b,130,-4,29,4,sd=5);b.put(131,143,-12,-5,29,30,'paper',0);tube(b,(72,-8,30),(77,-13,34),.8,'sun2',1);tube(b,(77,-13,34),(80,-12,44),.5,'string',0)
    candle(b,146,8,29,11);b.ball(60,8,32,4,3,4,'red',1);b.ball(66,9,31,4,3,3,'red',1)
@add('spadepost')
def spadepost(b):   # the mayor's spade. Anybody may borrow it
    def st(X,Y,Z): return rt(X//7,Y//5+Z//6,2)
    b.put(76,124,-12,12,0,7,'stone',lambda X,Y,Z:st(X,Y,Z)+(Z>5)*1+(X<79)*1);b.put(82,118,-9,9,7,13,'stone2',lambda X,Y,Z:st(X,Y,Z)+(Z>11)*1);b.ball(100,0,14,14,7,4,'mud',None,lambda X,Y,Z:rt(X//3,Y//3,3))
    b.put(91,109,-2,1,14,30,'blade',lambda X,Y,Z:(X<95)*1-(X>104)*1+(np.abs(X-100)<1)*-1,lambda X,Y,Z:np.abs(X-100)<9.5-np.clip(17-Z,0,4)*.6);b.put(90,110,-2,1,28,31,'blade2',1)
    b.put(98,102,-2,2,28,74,'wood',lambda X,Y,Z:(X<99)*1-(X>100)*1);b.put(90,110,-2,2,73,77,'wood2',lambda X,Y,Z:(Z>75)*1+(X<93)*1);b.put(90,93,-2,2,66,74,'wood2',1);b.put(107,110,-2,2,66,74,'wood2',-1)
    b.put(96,104,-4,3,50,55,'ribbon',1);b.ball(92,-4,53,5,2,4,'ribbon',1);b.ball(108,-4,53,5,2,4,'ribbon',0);tube(b,(98,-5,50),(93,-6,36),1.3,'ribbon',0);tube(b,(102,-5,50),(108,-6,39),1.3,'ribbon',-1)
    b.put(80,120,-14,-12,1,11,'wood',lambda X,Y,Z:(Z>9)*1-(Z<2)*1);write(b,'MINE',84,-15,9,'paper',1);b.put(82,106,-16,-15,5,7,'ribbon',0);
    for x,f in ((78,'pink'),(122,'orange')): b.ball(x,-9,8,3,3,3,'green',1);b.ball(x,-10,11,2,2,2,f,1)
def ground(b,x0,x1,y0,y1): b.put(x0,x1,y0,y1,0,1,'mud',lambda X,Y,Z:0*X+(h2(X//5,Y//3,6)>.72)*1-(h2(X//5,Y//3,9)>.8)*1,lambda X,Y,Z:(((X-(x0+x1)/2)/((x1-x0)/2.))**2+((Y-(y0+y1)/2)/((y1-y0)/2.))**2)<1.05+.14*h2(X//4,Y//4,3))
def planks(b,x,y,z,n,l=60,m='fresh'):
    for i in range(n): r=i//4;b.put(x+r*3,x+l-r*2,y+(i%4)*5,y+(i%4)*5+4,z+r*4,z+r*4+3,m,lambda X,Y,Z,i=i:(Y<y+(i%4)*5+1)*0+(X<x+r*3+3)*1+rt(X//9,i,0)*(h2(X//9,i,3)>.7)-(X%23==0)*1)
@add('plot9')
def plot9(b):   # string, four pegs, and a great deal of hope
    ground(b,-8,208,-34,34)
    for x,y in ((0,-30),(200,-30),(0,28),(200,28)): b.cyl(x,y,0,17,2.4,'fresh2',lambda X,Y,Z:(Z>14)*1);b.put(x-2,x+3,y-2,y+3,12,14,'ribbon',1)
    for p,q in (((0,-30,13),(200,-30,13)),((0,28,13),(200,28,13)),((0,-30,13),(0,28,13)),((200,-30,13),(200,28,13))): tube(b,p,q,.8,'string',1)
    planks(b,16,-4,2,14,70);planks(b,24,14,2,6,58,'fresh2')
    for i in range(15): x=118+(i%5)*11+(i//5)*3;z=2+(i//5)*7;b.put(x,x+10,-2,8,z,z+6,'brick',lambda X,Y,Z,x=x,z=z:(X<x+2)*1-(X>x+8)*1+(Z>z+4)*1+rt(X//5,Z//6,3))
    for z in range(2,20): b.put(178-(20-z)//3,192+(20-z)//4,6,18,z,z+1,'cream2',lambda X,Y,Z:rt(X//4,Z//3,4)-(X>188)*1)
    b.put(96,100,-8,-4,0,44,'wood2',lambda X,Y,Z:(X<97)*1);b.put(76,122,-11,-8,30,48,'wood',lambda X,Y,Z:(Z>46)*1-(Z<32)*1+(X<79)*1);write(b,'MINE',82,-12,44,'paper',2) if 0 else None
    b.put(88,110,-12,-11,33,41,'paper',1);[b.put(93-(z-41)//1,105+(41-z)*0+(z-41)*-1,-12,-11,z,z+1,'ribbon',0) for z in ()];
    for z in range(41,47): b.put(86+(z-41)*2,112-(z-41)*2,-12,-11,z,z+1,'ribbon',(z==46)*1)
    b.put(97,101,-13,-12,33,38,'teal3',0)
@add('frame9')
def frame9(b):   # on the second day it has corners
    ground(b,-10,210,-34,36);b.put(-2,202,-28,30,1,9,'stone2',lambda X,Y,Z:rt(X//9,Y//6+Z//4,3)+(Z>7)*1)
    b.put(2,198,-24,26,9,11,'fresh',lambda X,Y,Z:(Y%8==0)*-2+rt(X//19,Y//8,0))
    for x in (2,50,98,146,194):
        for y in (-24,22): b.put(x,x+5,y,y+5,11,82,'fresh',lambda X,Y,Z,x=x:(X==x)*1-(X>x+3)*1)
    for y in (-24,22): b.put(2,199,y,y+5,82,87,'fresh2',lambda X,Y,Z:(Z>85)*1);b.put(2,199,y+1,y+4,44,47,'fresh2',0)
    b.put(2,99,22,24,11,82,'cream2',lambda X,Y,Z:((Z-11)%8==0)*-2+rt(X//21,Z//8,3))                                   # the back wall is half there
    b.put(2,50,-24,-22,11,45,'cream2',lambda X,Y,Z:((Z-11)%8==0)*-2+rt(X//21,Z//8,3))
    for x in (2,50,98,146,194): [b.put(x,x+4,-26+i,-22+i,86+int(i*1.0),90+int(i*1.0),'fresh',1) for i in range(0,27)];[b.put(x,x+4,30-i,34-i,86+int(i*1.0),90+int(i*1.0),'fresh2',-1) for i in range(0,27)]
    b.put(0,200,0,5,112,117,'fresh',lambda X,Y,Z:(Z>115)*1)
    for i in range(0,86): X0=118+i//4;b.put(X0,X0+3,-34+i//9,-31+i//9,i,i+1,'wood',1);b.put(X0+18,X0+21,-34+i//9,-31+i//9,i,i+1,'wood',-1)
    for i in range(6,84,9): X0=118+i//4;b.put(X0+3,X0+18,-34+i//9,-32+i//9,i,i+3,'wood2',1)
    planks(b,160,-34,9,7,44);b.ball(74,-30,14,6,5,5,'ribbon',1);b.put(60,88,-32,-24,9,11,'fresh2',1)
@add('heights')
def heights(b):   # a wall that knows how tall somebody was
    b.put(70,130,0,6,0,92,'steel',lambda X,Y,Z:((X-70)%10<2)*-2+((X-70)%10>7)*1+(Z>90)*1);b.put(68,132,-1,7,90,94,'steel2',1);b.put(68,132,-1,7,0,4,'steel2',-1)
    C=['ribbon','sun2','sky2','teal3','orange','pink','red']
    for i,z in enumerate((26,31,35,40,44,49,53)): b.put(82,82+18+(i%2)*4,-2,0,z,z+1,C[i],1);b.put(76,79,-2,0,z-1,z+2,C[i],1);b.put(106,106+6+(i*5)%9,-2,0,z-1,z,'dark',0)
    b.put(82,112,-2,0,75,76,'string',1);b.put(76,79,-2,0,74,77,'string',1);b.put(114,122,-2,0,74,75,'dark',0);b.put(98,110,-3,0,58,70,'paper',lambda X,Y,Z:(Z>68)*1);b.ball(104,-3,65,2,1,2,'sun2',1);b.put(102,107,-4,-3,59,63,'sky2',0)
@add('rocker')
def rocker(b):   # it does not creak either
    for x in (82,114):
        for i in range(44): y=-20+i;b.put(x,x+4,y,y+1,int(7*((i-22)/22.)**2),int(7*((i-22)/22.)**2)+3,'oak2',(x==82)*1)
        b.put(x,x+4,-12,-9,4,34,'oak',(x==82)*1);b.put(x,x+4,10,13,4,24,'oak',0);b.put(x,x+4,-14,12,32,35,'oak',1)
    b.put(82,118,-13,13,19,23,'oak',lambda X,Y,Z:(X<86)*1);b.put(86,114,-12,8,23,28,'ribbon',lambda X,Y,Z:(Z>26)*1-(X>110)*1+((X+Y)%9<2)*1)
    for i in range(42): z=23+i;y=11+i//7;b.put(82,86,y,y+3,z,z+1,'oak',1);b.put(114,118,y,y+3,z,z+1,'oak',-1);[b.put(x,x+3,y,y+2,z,z+1,'oak2',1) for x in (91,99,107)]
    b.put(80,120,16,20,62,70,'oak',lambda X,Y,Z:(Z>68)*1-(X>116)*1);b.put(88,112,10,14,40,60,'cream2',lambda X,Y,Z:((X//4+Z//4)%2)*1)
@add('loft')
def loft(b):   # Finn drew this one himself. There is a slide, because a ladder is only half of a good idea
    for x in (44,104):
        for y in (-20,18): b.put(x,x+5,y,y+5,0,66,'oak',lambda X,Y,Z,x=x:(X==x)*1-(X>x+3)*1)
    b.put(44,109,-20,23,44,49,'oak2',lambda X,Y,Z:(Z>47)*1);b.put(48,106,-16,20,49,55,'white',1);b.put(48,92,-17,21,54,58,'sky2',lambda X,Y,Z:(((X-48)//7+(Y+17)//7)%2)*1+(Z>56)*1);b.ball(99,2,58,6,12,4,'cream2',1);b.put(44,109,-20,-18,58,62,'oak',1);b.put(44,109,21,23,58,66,'oak',0)
    for i in range(56): x=109+i;z=48-int(46*(i/56.)**.8);b.put(x,x+1,-14,10,max(0,z-1),z+3,'sun2',lambda X,Y,Z:(Y<-11)*1);b.put(x,x+1,-16,-13,max(0,z),z+8,'ribbon',1);b.put(x,x+1,10,13,max(0,z),z+8,'ribbon',-1)
    b.put(165,172,-14,11,0,3,'sun2',1)
    for z in range(6,44,9): b.put(34,45,-18,-14,z,z+3,'oak',1)
    b.put(34,37,-18,-14,0,58,'oak',1);b.put(50,102,14,18,4,40,'teal3',lambda X,Y,Z:((X-50)%8<2)*-1);b.put(56,82,2,14,0,14,'box',lambda X,Y,Z:(Z>11)*1+(X<59)*1);b.put(66,72,0,2,7,11,'brass',1);b.ball(92,4,6,6,6,6,'red',1);b.ball(92,4,8,6,6,1,'white',0)
    b.ball(60,-4,62,4,4,4,'oak',1);b.ball(60,-4,69,4,3,4,'oak',1);b.put(56,58,-5,-3,72,75,'oak',0);b.put(62,64,-5,-3,72,75,'oak',0)
@add('stairs9')
def stairs9(b):   # eight steps, and a cupboard under them. The third one is lighter: that is the one that may creak
    for i in range(8):
        x=36+i*16;z=(i+1)*11;b.put(x,x+17,-14,14,0,z-3,'oak2',lambda X,Y,Z,x=x:((X-x)%8<1)*-1+(Y>-13)*0);b.put(x-2,x+17,-16,14,z-3,z,'oak',lambda X,Y,Z,z=z,i=i:(Z>z-2)*1+(i==2)*1+(Y<-14)*-1);b.put(x+1,x+16,-6,6,z,z+1,'ribbon',lambda X,Y,Z:(abs(Y)>4)*1)
        b.put(x+6,x+10,10,13,z,z+26,'white',lambda X,Y,Z,x=x:(X<x+8)*1)
    b.put(164,186,-16,14,85,88,'oak',1);b.put(164,186,-14,14,0,85,'oak2',lambda X,Y,Z:((X-164)%8<1)*-1)
    for i in range(128): z=int(38+i*88/128.);b.put(36+i,37+i,10,14,z-3,z,'oak',1)
    for x,z in ((32,11),(162,88)): b.put(x,x+5,10,15,0 if x<99 else z,z+34,'oak',lambda X,Y,Z,x=x:(X==x)*1);b.ball(x+2.5,12.5,z+37,3.6,3.6,3.6,'brass',1)
    b.put(122,152,-16,-14,2,52,'oak',lambda X,Y,Z:((X-122)%10<1)*-1+(X<124)*1+(Z>50)*1);b.put(126,128,-18,-16,24,29,'brass',1)
    b.put(96,112,-15,-14,8,30,'box',lambda X,Y,Z:((X<98)|(X>109)|(Z>28)|(Z<10))*1);b.put(98,110,-16,-15,12,27,'paper',lambda X,Y,Z:(((X-104)**2+(Z-19)**2)<16)*-2)
@add('mayordesk')
def mayordesk(b):   # one side for the one who signs, one side for the one who reads
    b.put(40,160,-16,16,36,41,'oak',lambda X,Y,Z:(Z>39)*1+(X<44)*1-(X>156)*1);b.put(44,78,-13,14,0,36,'oak2',lambda X,Y,Z:(X<47)*1-(X>74)*1);b.put(122,156,-13,14,0,36,'oak2',lambda X,Y,Z:(X<125)*1-(X>152)*1);b.put(78,122,10,13,8,36,'oak2',-1)
    for x in (48,126):
        for z in (4,15,26): b.put(x,x+26,-15,-13,z,z+9,'oak',lambda X,Y,Z,z=z:(Z>z+7)*1);b.put(x+11,x+16,-17,-15,z+4,z+6,'brass',1)
    stack(b,46,-4,41,22,16,11,2);stack(b,66,-2,41,9,16,11,4);stack(b,138,-3,41,5,16,11,8);b.put(96,114,-10,0,41,42,'paper',lambda X,Y,Z:((X+Y)%5==0)*-1);b.cyl(122,6,41,46,3,'cobalt',1);tube(b,(122,6,46),(128,2,60),.8,'white',1)
    for x in (100,107): b.ball(x,-5,43,2.4,2.4,1,'dark',0);b.ball(x,-5,43.5,1.2,1.2,1,'sky2',2)
    b.put(103,105,-5,-4,43,44,'dark');b.cyl(88,8,41,43,5,'brass',1);b.cyl(88,8,43,56,1,'brass',1);b.ball(88,8,60,8,8,5,'warm',2);b.ball(88,8,63,9,9,3,'teal3',1);b.lights.append((88,0,58,80));b.put(146,152,-10,-6,46,55,'cream2',1);b.put(152,154,-9,-7,48,53,'cream2',0)
def one(k):
    b=B();F[k](b);shoot(b,k,'p3/');return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=[k for k in (sys.argv[1:] or list(F)) if k in F]
    with Pool(4) as p: print(len(p.map(one,ks,1)))
