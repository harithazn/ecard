# Inside Auntie Rosie's shop: the same layout as the game's room, built from the same little blocks as the outside of the shops
import sys;from PIL import Image;import vx,props;from props import *;from vx import h2 as h2_
for n,h,k in [('honey','e0a058',{}),('wallp','fbe6b0',dict(d=.30,l=.2)),('orange2','f08838',{}),('kraft','e8c488',{}),('mint','9ce0c0',{}),('sky','8cd8f8',dict(d=.4)),('cloud','ffffff',dict(d=.2)),('glassy','c8ecf4',{}),('soy','5a2c24',{}),('oil','f8c838',{}),('tin','e87828',{}),('choc','7a4630',{}),('hill','6cc850',{}),('cat','f8a040',{}),('plamp','f07048',dict(glow=1.15,d=.4,l=.6)),('nsky','2c3a80',dict(d=.4,l=.3)),('nhill','1e4a58',dict(d=.4,l=.3)),('nleaf','183a48',dict(d=.4,l=.3)),('moon','ffeeb0',dict(glow=.9,d=.2)),('star','e8f0ff',dict(glow=.8,d=.2))]: M[n]=mat(n,h,**k)
KEY=dict(l='leaf',L='leaf2',r='red',o='orange',y='banana',w='white',p='purple',k='choc',b='blue',t='teal',m='melon',n='ink',c='cream',g='gold',i='pink')
def pic(b,x,y,z,rows,t=0,key=KEY,d=1):
    h=len(rows)
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c in key: b.put(x+i,x+i+1,y-d,y,z+h-1-j,z+h-j,key[c],t+(1 if i<2 else 0)-(1 if j==h-1 else 0))
SEED=dict(kangkung=('leaf',['.ll.ll.','lllLlll','.llLll.','l..L..l','lllLlll','.llLll.','...L...']),amaranth=('pink',['..rrr..','.rrLrr.','rrrLrrr','.rrLrr.','.r.L.r.','...L...','..lLl..']),coriander=('melon',['.l.l.l.','lllllll','.llLll.','l.lLl.l','..LLL..','...L...','..LLL..']),
 bokchoy=('leaf2',['.ll.ll.','lllllll','lLllllL','.lwwwl.','.wwwww.','.wwwww.','..www..']),carrot=('orange',['..l.l..','.llLll.','..lLl..','.ooooo.','..oyo..','..ooo..','...o...']),soy=('melon',['....ll.','..llLl.','.lyyLl.','.lLyyl.','.lyyLl.','.llLl..','..ll...']),
 cassava=('choc',['...l...','..lLl..','..kkk..','.kkokk.','.kkkkk.','..kok..','...k...']),onion=('purple',['..l.l..','...L...','..ppp..','.pwppp.','.pwppp.','.ppppp.','..ppp..']),chili=('red',['...L...','..lLl..','.rrrrr.','.rwrrr.','..rrr..','...rr..','....r..']),corn=('banana',['..yyy..','.yywyy.','.yywyy.','lyyyyyl','llyyyll','.llLll.','...L...']),
 pumpkin=('orange',['...L...','.ooLoo.','oyooooo','oyooyoo','oyooyoo','.ooooo.','..o.o..']),eggplant=('purple',['...L...','..lLl..','..ppp..','.pwppp.','.pwppp.','.ppppp.','..ppp..']))
def packet(b,x,y,z,k,h=17,w=11):
    band,rows=SEED[k];b.put(x,x+w,y,y+3,z,z+h,'cream',lambda X,Y,Z:(X==x)*1-(X==x+w-1)*1);b.put(x,x+w,y-1,y+1,z+h-4,z+h,band,lambda X,Y,Z:(Z==z+h-1)*2-(X==x+w-1)*1,lambda X,Y,Z:((X-x)%2==0)|(Z<z+h-1));pic(b,x+2,y,z+3,rows);b.put(x+1,x+w-1,y-1,y,z+1,z+2,band,-1)
def bottle(b,x,y,z,m,lab='cream',cp='red',r=3,h=15,mark='red'):
    b.cyl(x,y,z,z+h,r,m,lambda X,Y,Z:(X<x-1)*2-(X>x+1)*1,lambda t:np.where(t<.62,r,np.maximum(1.2,r*(1-(t-.62)*3.2))));b.cyl(x,y,z+h,z+h+3,1.6,cp,lambda X,Y,Z:(X<x)*1);b.put(x-r,x+r+1,y-r-1,y-r+1,z+2,z+8,lab,lambda X,Y,Z:(X<x-1)*1,None);b.put(x-1,x+2,y-r-2,y-r-1,z+4,z+6,mark,1)
def jar_(b,x,y,z,m,lid='gold',r=4,h=11,lab=None):
    b.cyl(x,y,z,z+h,r,m,lambda X,Y,Z:(X<x-1)*2-(X>x+2)*1-((X+Z*2)%5==0)*1);b.cyl(x,y,z+h,z+h+3,r,lid,lambda X,Y,Z:(X<x)*1+(Z==z+h+2)*1);lab and b.put(x-2,x+3,y-r-1,y-r+1,z+3,z+7,lab,1)
def bag(b,x,y,z,m,mark,w=11,h=15):
    b.put(x,x+w,y,y+6,z,z+h,m,lambda X,Y,Z:(X<x+2)*1-(X>x+w-3)*1-(Z<z+2)*1,lambda X,Y,Z:~(((X==x)|(X==x+w-1))&((Z==z+h-1)|(Z==z))));b.put(x+1,x+w-1,y+1,y+4,z+h,z+h+2,m,1);b.put(x+2,x+w-2,y-1,y,z+4,z+10,mark,lambda X,Y,Z:(X==x+2)*1+((X-x)%3==1)*((Z-z)%2==0)*2)
def noodles(b,x,y,z,m,band,w=13):
    for j in range(2): b.put(x,x+w,y,y+6,z+j*6,z+j*6+5,m,lambda X,Y,Z:((Z-z)%6==2)*-1+((X+Z)%5==0)*1+(Z==z+j*6+4)*1);b.put(x+w//2-2,x+w//2+2,y-1,y+6,z+j*6,z+j*6+5,band,lambda X,Y,Z:(Z==z+j*6+4)*1)
def tree(b,x,y,z,fr,s=1,g='leaf'):
    b.cyl(x,y,z,z+7,4,'clay',lambda X,Y,Z:(X<x-1)*1-(X>x+2)*1+(Z>z+4)*1,lambda t:2.8+1.4*t+(t>.7)*.6);b.cyl(x,y,z+6,z+7,3,'soil');b.put(x,x+2,y,y+2,z+7,z+12,'wood',lambda X,Y,Z:(X==x)*1)
    for dx,dz,r in ((-3,13,4),(4,13,4),(0,16,5)): b.ball(x+dx,y,z+dz,r,3,r*.8,g,0,lambda X,Y,Z,dx=dx,dz=dz,r=r:((X-x-dx)-(Z-z-dz)<-r*.4)*2-((X-x-dx)-(Z-z-dz)>r*.7)*1)
    for i,(dx,dz) in enumerate(((-4,13),(4,14),(0,18),(1,12))): b.ball(x+dx,y-4,z+dz,1.2,1,1.2,fr,1)
def shelf(b,items,x0=68,sd=1,top='basket'):
    x1=x0+64;H=108
    b.put(x0,x1,12,16,0,H,'maroon',lambda X,Y,Z:(X%9==0)*-1+rt(X//9,0,sd));
    for x in (x0,x1-4): b.put(x,x+4,0,16,0,H,'wood',lambda X,Y,Z:(X==x)*1-(X==x+3)*1-(h2(X,Z//9,sd)<.1)*1)
    b.put(x0,x1,-1,14,0,9,'wood',lambda X,Y,Z:(Z==8)*1-(X%16==0)*2);b.put(x0-1,x1+1,-2,1,0,3,'wood2',0)
    for k in range(3):
        z=9+k*31;b.put(x0+4,x1-4,-1,14,z-3 if k else z-1,z,'honey',lambda X,Y,Z:(Z==z-1)*1-(Z==z-3)*1);items[2-k](b,x0+4,1,z)
        if k: b.put(x0+4,x1-4,-2,-1,z-3,z,'pale',lambda X,Y,Z:(Z==z-1)*1-(X%14==0)*1)
    b.put(x0-2,x1+2,-3,17,H-4,H,'wood',lambda X,Y,Z:(Z==H-1)*1-(Z==H-4)*1-(X%19==0)*1)
    for i in range(11): b.put(x0-1,x1+1,-5,-3,H-3-i,H-2-i,lambda X,Y,Z:np.where(((X-x0+1)//11)%2,M['cloth'],M['cloth2']),-1*(i>7)+(i<2)*1,lambda X,Y,Z,i=i:np.abs((X-x0+1)%11-5)<=[5,5,5,5,5,5,5,4.4,3.6,2.6,1.4][i])
    top(b,x0,H)
def T1(b,x,H): basket(b,x+14,6,H,9,'orange',3,9);sack(b,x+36,6,H,'sack');packet(b,x+50,4,H,'corn')
def T2(b,x,H): pot(b,x+14,6,H,7,9,'teal2','pink',9,10,seed=4);crate(b,x+30,0,H,26,12,11,'pale','melon',4)
def T3(b,x,H): jar(b,x+13,6,H,8,18,'clay','teal');jar(b,x+31,6,H,7,14,'blue','white');basket(b,x+50,6,H,8,'red',5,8)
def T4(b,x,H): crate(b,x+4,0,H,26,12,11,'wood','papaya',6);bag(b,x+36,2,H,'white','red',13,16);jar_(b,x+57,6,H,'oil',r=4,h=10)
def P4(*k): return lambda b,x,y,z:[packet(b,x+1+i*14,y,z,q) for i,q in enumerate(k)]
def S1(*k): return lambda b,x,y,z:[tree(b,x+9+i*19,y+5,z,q,1,'leaf' if i%2==0 else 'melon') for i,q in enumerate(k)]
def pA(b,x,y,z): bag(b,x+1,y,z,'cloud','blue');bottle(b,x+18,y+4,z,'soy');bottle(b,x+27,y+4,z,'soy');jar_(b,x+37,y+5,z,'blush',lab='cream');jar_(b,x+49,y+5,z,'blush',lab='cream')
def pB(b,x,y,z): jar_(b,x+6,y+5,z,'cloud','teal2',5,13,'pink');jar_(b,x+18,y+5,z,'cloud','teal2',4,10,'blue');bag(b,x+26,y,z,'kraft','red',12,15);bag(b,x+42,y,z,'kraft','leaf',12,15)
def pC(b,x,y,z): noodles(b,x+1,y,z,'cloud','blue');noodles(b,x+17,y,z,'banana','red');b.put(x+34,x+54,y,y+8,z,z+4,'pale',lambda X,Y,Z:(Z==z+3)*1);[b.ball(x+38+i*6,y+4,z+6,2.6,2.6,3.2,'cream',1-(i==2)*1) for i in range(3)]
def pD(b,x,y,z): bottle(b,x+5,y+4,z,'oil','cream','red',4,16);bottle(b,x+16,y+4,z,'oil','cream','red',4,16);bottle(b,x+27,y+4,z,'glassy','cream','green',3,16,'leaf');bottle(b,x+36,y+4,z,'glassy','cream','green',3,16,'leaf');[ (b.cyl(x+48,y+5,z+j*8,z+j*8+8,5,['tin','red'][j],lambda X,Y,Z:(X<x+46)*1-(X>x+50)*1+((Z-z)%8==7)*2)) for j in range(2)]
def pE(b,x,y,z): [jar_(b,x+5+i*11,y+5,z,m,'wood',4,11,'cream') for i,m in enumerate(('gold','red','leaf2','choc','orange'))]
def pF(b,x,y,z): b.put(x+1,x+27,y,y+8,z,z+9,'kraft',lambda X,Y,Z:((Z-z)%5==0)*-1+(X%13==0)*-1+(Z==z+8)*1);pic(b,x+10,y,z+1,['..l..','.lLl.','lllll','.lLl.','..L..']);bag(b,x+31,y,z,'melon','cream',11,16);bag(b,x+44,y,z,'melon','cream',11,16)
def counter(b):
    x0,x1=20,180
    b.wall(x0,x1,-2,0,30,boards('honey',14,sd=5),4);b.put(x0,x1,2,24,0,30,'wood2',lambda X,Y,Z:(X<x0+2)*1-(X>x1-3)*1);b.put(x0-1,x1+1,-4,-2,0,5,'wood2',lambda X,Y,Z:(Z==4)*1)
    for i in range(5):
        x=x0+4+i*31;b.put(x,x+28,-4,-2,7,28,'wood',lambda X,Y,Z:np.where((X==x)|(Z==27),2,np.where((X==x+27)|(Z==7),-2,-1+rt(X//4,Z//9,i))));b.put(x+4,x+24,-5,-4,8,27,'cloth2',lambda X,Y,Z:np.where(np.abs(X-x-13.5)+np.abs(Z-17)*1.0<3.5,3,(X<x+13)*1),lambda X,Y,Z:np.abs(X-x-13.5)+np.abs(Z-17)*1.05<9)
    b.put(x0-4,x1+4,-7,27,30,34,'pale',lambda X,Y,Z:(Z==33)*1+(Y<-5)*1-(Z==30)*2-(vn((X+90)/21.,(Y+60)/3.,4)>.68)*1-((Y+7)%12==0)*1)
    z=34
    # brass till
    b.put(28,58,4,22,z,z+8,'red',lambda X,Y,Z:(Z==z+7)*1-(Z==z)*1+(X<30)*1);b.put(26,60,2,24,z,z+2,'wood2',1);b.hf(29,57,4,18,lambda X,Y:(z+8+(Y-4)*.75,M['red'],1,True),8);[b.put(32+i*6,35+i*6,6+j*4,8+j*4,z+10+j*3,z+12+j*3,['cream','banana','teal'][j],2) for i in range(4) for j in range(3)]
    b.put(29,57,17,22,z+8,z+27,'red2',lambda X,Y,Z:(Z>z+25)*1+(X<31)*1);b.put(33,53,16,17,z+19,z+25,'mint',lambda X,Y,Z:((X%4==1)&(Z>z+20)&(Z<z+24))*-4+1);b.put(28,58,15,23,z+27,z+30,'gold',lambda X,Y,Z:(Z==z+29)*1);tube(b,(59,12,z+10),(64,10,z+18),1.2,'gold',1);b.ball(64,10,z+19,2,2,2,'red',2)
    # sweets, scale, bell, order book, flowers
    b.cyl(74,12,z,z+13,6,'glassy',lambda X,Y,Z:(X<71)*2);R=np.random.default_rng(3)
    for i in range(16): b.ball(70+i%4*3,7,z+2+i//4*3,1.4,1,1.4,['red','banana','leaf','pink','teal'][R.integers(0,5)],1)
    b.cyl(74,12,z+13,z+16,6,'cloth2',lambda X,Y,Z:(X<74)*1);b.ball(74,12,z+17,1.6,1.6,1.6,'gold',2)
    b.put(93,121,-3,8,z,z+2,'cream',lambda X,Y,Z:np.where((np.abs(X-107)<1),-2,np.where((Y%3==0)&(X%13!=2),-2,1)));b.put(91,123,-4,9,z,z+1,'teal2',0);tube(b,(116,2,z+3),(126,8,z+9),.7,'red',2)
    b.cyl(131,1,z,z+2,5,'wood2',1);b.ball(131,1,z+3,4,4,3.4,'gold',0,lambda X,Y,Z:(X<130)*2-(X>133)*1);b.put(131,132,1,2,z+6,z+9,'gold',2)
    b.put(145,165,8,20,z,z+4,'teal2',lambda X,Y,Z:(Z==z+3)*1);b.put(153,157,12,16,z+4,z+19,'teal',lambda X,Y,Z:(X==153)*1);b.cyl(155,13,z+14,z+24,8,'teal',lambda X,Y,Z:(X<150)*1,lambda t:8);b.put(148,163,3,5,z+14,z+24,'cream',lambda X,Y,Z:np.where((X==155)&(Z>z+17),-4,np.where((X+Z)%4==0,-1,1)),lambda X,Y,Z:(X-155)**2+(Z-z-19)**2<=22);b.cyl(155,13,z+25,z+27,11,'gold',lambda X,Y,Z:(X<152)*1);[b.ball(150+i*5,12-i%2*3,z+29,3,3,3,m,1) for i,m in enumerate(('orange','red','orange'))]
    pot(b,174,10,z,6,8,'clay','pink',7,9,seed=5)
NIGHT=0
def wallroom(b):
    x0,x1=0,420;Z1=124
    def wp(X,Z):
        c=(X//28);r=(Z//22);u=(X+(r%2)*14)%28-14;v=Z%22-11;d=np.abs(u)+np.abs(v);k=(d==3)|(d==2);cc=d<2;lf=(np.abs(u)<2)&((v==-5)|(v==-6)|(v==-4));st=((X%28)<1)&False
        return np.where(cc,M['banana'],np.where(k,M['orange2'],np.where(lf,M['leaf'],M['wallp']))),np.where(k|cc,1,0)+np.where(~(k|cc|lf),((X//14)%2)*1-(Z>Z1-10)*1,0),np.ones(np.broadcast(X,Z).shape,bool)
    b.wall(x0,x1,10,38,Z1,wp,6);b.wall(x0,x1,9,0,38,boards('orange2',11,sd=4),6);b.put(x0,x1,5,10,36,41,'white',lambda X,Y,Z:(Z==40)*1-(Z==36)*1);b.put(x0,x1,5,10,0,6,'wood2',lambda X,Y,Z:(Z==5)*1)
    b.put(x0-16,x1+16,3,16,Z1-2,Z1+8,'wood',lambda X,Y,Z:(Z>=Z1+6)*1-(Z<Z1)*1-(h2(X//7,Z//3,4)<.12)*1);b.put(x0,x1,2,4,Z1-7,Z1-2,'white',0,lambda X,Y,Z:np.abs(X%10-5)<=(Z-Z1+8))
    for x in (0,122,290,412): b.put(x,x+8,3,14,0,Z1,'wood',lambda X,Y,Z:(X<x+2)*1-(X>x+5)*1-(h2(X//2,Z//11,2)<.1)*1);b.put(x-2,x+10,2,14,Z1-12,Z1-2,'wood2',lambda X,Y,Z:(Z==Z1-3)*1)
    # the window, with the garden outside
    a,c,z0,z1=146,204,52,108
    b.put(a-4,c+4,5,11,z0-4,z1+4,'white',lambda X,Y,Z:(Z>=z1)*1-(X>=c)*1);b.dig(a,c,3,16,z0,z1)
    def out(X,Y,Z):
        h=z0+16+4*np.sin((X-a)/7.)+3*np.sin((X-a)/3.1);cl=((X-a-18)/11.)**2+((Z-z1+13)/5.)**2<1;cl|=((X-a-28)/9.)**2+((Z-z1+15)/4.)**2<1;
        if NIGHT: mo=((X-a-39)/5.)**2+((Z-z1+17)/5.)**2<1;st=h2_(X//2,Z//2,17)<.03;return np.where(Z<h-7,M['nleaf'],np.where(Z<h,M['nhill'],np.where(mo,M['moon'],np.where(st,M['star'],M['nsky']))))
        return np.where(Z<h-7,M['leaf'],np.where(Z<h,M['hill'],np.where(cl,M['cloud'],M['sky'])))
    b.put(a,c,13,15,z0,z1,out,lambda X,Y,Z:(((X-a)*1.0+(Z-z0)*.9)%34<6)*1+(Z>z1-14)*0+(Z<z0+9)*((X+Z)%3==0)*-1)
    b.put(a,c,8,12,z0,z1,'white',lambda X,Y,Z:(X%30==11)*0,lambda X,Y,Z:(np.abs(X-(a+c)/2+.5)<1.6)|(np.abs(Z-(z0+z1)/2)<1.6))
    for s,q0,q1 in ((0,a-10,a+13),(1,c-13,c+10)):
        b.put(q0,q1,3,7,z0-2,z1+3,'cloth2',lambda X,Y,Z:np.array([1,2,0,-1,-1])[(X-q0)%5]-(Z<z0+1)*1,lambda X,Y,Z,s=s,q0=q0,q1=q1:((X-q0)<9+((Z-z0-14)/40.)**2*16*(Z>z0+14)+(z0+14-Z)*.32*(Z<=z0+14)) if s==0 else ((q1-1-X)<9+((Z-z0-14)/40.)**2*16*(Z>z0+14)+(z0+14-Z)*.32*(Z<=z0+14)))
        b.put(q0 if s==0 else q1-11,q0+11 if s==0 else q1,2,4,z0+12,z0+16,'gold',lambda X,Y,Z:(Z==z0+15)*1)
    b.put(a-15,c+15,3,6,z1+4,z1+7,'gold',lambda X,Y,Z:(Z==z1+6)*1);b.ball(a-16,4,z1+5,2.6,2,2.6,'gold',1);b.ball(c+16,4,z1+5,2.6,2,2.6,'gold',1)
    for i in range(9): b.put(a-12,c+12,1,3,z1+2-i,z1+3-i,'cloth2',lambda X,Y,Z:(X%6<3)*1-(i>6)*1,lambda X,Y,Z,i=i:np.abs((X-a+12)%12-5.5)<=[6,6,6,6,6,5,4,3,1.6][i])
    b.put(a-7,c+7,-3,9,z0-8,z0-4,'white',lambda X,Y,Z:(Z==z0-5)*1-(Z==z0-8)*1);pot(b,a+20,2,z0-4,6,9,'clay',None,7,12,seed=3,spike=9);pot(b,a+42,2,z0-4,5,8,'teal2','pink',6,7,seed=8)
    # clock
    cx,cz=252,84;D=lambda X,Z:np.sqrt((X-cx)**2+(Z-cz)**2)
    b.put(cx-15,cx+16,3,10,cz-15,cz+16,'gold',lambda X,Y,Z:((X-cx)-(Z-cz)<-6)*1-((X-cx)-(Z-cz)>8)*1,lambda X,Y,Z:D(X,Z)<14.4);b.put(cx-13,cx+14,2,3,cz-13,cz+14,'cream',lambda X,Y,Z:np.where((D(X,Z)>8.6)&((np.abs(X-cx)<1)|(np.abs(Z-cz)<1)),-4,1),lambda X,Y,Z:D(X,Z)<11.4);b.put(cx,cx+2,1,2,cz,cz+8,'ink',0);b.put(cx,cx+6,1,2,cz,cz+2,'ink',0);b.ball(cx+.5,1,cz+.5,1.4,1,1.4,'red',1)
    b.put(cx-5,cx+7,5,10,cz-32,cz-12,'wood',lambda X,Y,Z:(X<cx-3)*1);b.put(cx-3,cx+5,4,5,cz-30,cz-14,'glassy',0);b.put(cx,cx+2,3,4,cz-24,cz-14,'gold',1);b.ball(cx+.5,3,cz-26,2.4,1,2.4,'gold',2)
    # chilli, garlic, a calendar
    for i in range(8): b.ball(226+(i%2)*4-2,4,100-i*4,2.2,2,2.6,'red',1-(i%3==0)*1);b.put(226,227,3,5,66,108,'rope') if i==0 else None
    b.put(219,234,4,6,108,110,'wood2',1)
    for i in range(6): b.ball(277+(i%2)*3-1,4,100-i*6,3,2.4,3,'cream',1-(i%2)*1)
    b.put(277,278,4,5,70,110,'rope');b.put(271,285,4,6,108,110,'wood2',1)
def barrel_(b):
    r,h=15,36;b.cyl(100,14,0,h,r,'wood',lambda X,Y,Z:rt(X//5,0,2)-(X>108)*1+(X<92)*1-(X%5==0)*2,lambda t:r-2+3*np.sin(t*np.pi));[b.cyl(100,14,q,q+4,r,'blue',lambda X,Y,Z:(X<94)*1-(X>108)*1+1,lambda t:r+1.4) for q in (5,27)];b.cyl(100,14,h,h+3,r,'teal2',lambda X,Y,Z:(Z==h+2)*1-(X%7==0)*1);0
    b.put(94,107,9,20,h+3,h+5,'iron',1);b.put(96,105,10,18,h+5,h+16,'bulb',lambda X,Y,Z:(np.abs(X-100)<3)*1);b.put(95,106,9,19,h+5,h+16,'iron',0,lambda X,Y,Z:((X==95)|(X==105)|(X==100))&((Y==9)|(Y==18)));b.put(94,107,8,20,h+16,h+18,'iron',1);b.put(97,104,11,17,h+18,h+20,'iron',0);b.put(100,101,13,14,h+20,h+24,'gold',1)
def bigsack(b,x,y,z,s=1.,m='sack',mark='cloth2',op=0):
    b.ball(x,y,z+13*s,14*s,10*s,14*s,m,0,lambda X,Y,Z:((X-x)*.7-(Z-z-13*s)*.8<-7*s)*1-((X-x)*.7-(Z-z-13*s)*.8>8*s)*1-(vn((X+90)/5.,(Z+40)/7.,int(x))>.80)*1);b.put(x-9,x+10,y-9*s-1,y-5,z+8*s,z+19*s,mark,lambda X,Y,Z:(X<x-6)*1,lambda X,Y,Z:np.abs(X-x)<9*s-1)
    pic(b,int(x)-3,int(y-9*s-1),int(z+10*s),['..c.c..','.ccccc.','..ccc..','...c...','..ccc..'])
    if op: b.cyl(x,y,z+22*s,z+28*s,9*s,m,lambda X,Y,Z:1-(X>x+4)*1);b.cyl(x,y,z+26*s,z+28*s,8*s,'cloud',lambda X,Y,Z:((X+Y)%4==0)*-1+1);b.ball(x,y,z+28*s,7*s,6*s,3,'cloud',lambda X,Y,Z:0 if 0 else 1)
    else: b.cyl(x,y,z+24*s,z+27*s,4*s,'rope',1);b.ball(x,y,z+30*s,6*s,4*s,4*s,m,1)
def sacks(b):
    bigsack(b,84,16,0,1.);bigsack(b,113,18,0,1.);bigsack(b,99,20,20,.95);bigsack(b,100,-4,0,.86,'sack','teal',1);tube(b,(104,-6,24),(114,-8,34),1.2,'wood',1)
def cat_(b,x,y,z):
    b.ball(x,y,z+7,13,7,7,'cat',0,lambda X,Y,Z:((X-x)*.7-(Z-z-7)*.8<-4)*1-((X-x)*.7-(Z-z-7)*.8>5)*1-((X%7<2)&(Z>z+6))*2);b.ball(x-11,y-4,z+7,7,6,6,'cat',0,lambda X,Y,Z:(X<x-13)*1);[b.put(x-16+q,x-12+q,y-5,y-2,z+11,z+15,'cat',lambda X,Y,Z:(X<x-14+q)*1,lambda X,Y,Z,q=q:np.abs(X-(x-14.5+q))<=(z+15-Z)*.6) for q in (0,7)]
    b.put(x-15,x-12,y-11,y-9,z+7,z+8,'ink',-1);b.put(x-10,x-7,y-11,y-9,z+7,z+8,'ink',-1);b.put(x-12,x-10,y-11,y-9,z+5,z+6,'blush',2);tube(b,(x+11,y-4,z+3),(x-2,y-8,z+2),2.4,'cat',lambda X,Y,Z:(X%6<2)*-2)
def binn(b,ks=('kangkung','amaranth','bokchoy','carrot','chili','corn','onion','soy'),sd=1):
    x0,x1=68,132;b.wall(x0,x1,-2,0,24,planks('wood',7,sd=sd),4);b.put(x0,x1,2,34,0,24,'wood2',-1);b.put(x0-2,x1+2,-4,0,22,26,'honey',lambda X,Y,Z:(Z==25)*1-(X%22==0)*1);b.put(x0,x1,30,34,0,46,'wood',lambda X,Y,Z:(Z>43)*1-(X%13==0)*1)
    for x in (x0-1,x1-3): b.hf(x,x+4,-3,34,lambda X,Y:(26+(Y+3)*.56,M['honey'],1,True),30)
    for x in (x0,x1-5): b.put(x,x+5,-4,-1,0,24,'honey',lambda X,Y,Z:(X==x)*1)
    for j,y in enumerate((22,11,1)):
        b.put(x0+3,x1-3,y+4,y+6,22,28+j*0+int((y)*.5),'wood2',-1)
        for i in range(4): k=ks[(j*3+i+j*(j>1))%len(ks)];packet(b,x0+6+i*14,y,20+int(y*.62)+(i%2),k)
    b.put(88,112,-6,-3,7,18,'cream',lambda X,Y,Z:np.where((X==88)|(X==111)|(Z==7)|(Z==17),1,0));b.put(87,113,-5,-3,6,19,'gold',0);pic(b,96,-6,9,['.l...l.','.llLll.','..lLl..','...L...','..LLL..'])
def display(b):
    b.cyl(100,18,0,26,5,'wood2',0);[b.put(x,x+4,2,34,0,26,'wood2',lambda X,Y,Z:(X==x)*1) for x in (70,126)]
    b.put(66,134,-4,38,26,29,'cloth2',lambda X,Y,Z:(((X+Y)//6)%2)*1-((X-Y)%12==0)*1)
    for i in range(13): b.put(66,134,-5,-3,28-i,29-i,lambda X,Y,Z:np.where(i>9,M['white'],M['cloth2']),lambda X,Y,Z:(X%9<4)*1-(X%9==8)*1,lambda X,Y,Z,i=i:np.abs((X-66)%8-3.5)<=([9]*10+[3.5,2.6,1.4])[i])
    b.put(84,116,14,30,29,37,'honey',lambda X,Y,Z:(Z==36)*1-(X%8==0)*1)
    fruit(b,78,10,36,8,'papaya');b.put(77,80,9,11,43,47,'leaf2',1);[b.put(q,q+1,2,18,30,43,'papaya',-2,lambda X,Y,Z,q=q:((X-78)**2+(Y-10)**2+(Z-36)**2<=70)&((X-78)**2+(Y-10)**2+(Z-36)**2>48)) for q in (74,78,82)]
    packet(b,88,18,37,'pumpkin',19,12);packet(b,102,18,37,'eggplant',19,12)
    b.ball(122,10,36,6,5,7,'purple',0,round_('purple',122,36,6));b.put(120,125,8,12,42,44,'leaf',1);b.put(122,123,10,11,44,47,'leaf2')
    b.put(92,112,-2,1,29,41,'choc',lambda X,Y,Z:np.where((X==92)|(X==111)|(Z==40)|(Z==29),2,0));pic(b,95,-2,31,['c..c.ccc.c...c','cc.c.c...c.c.c','c.cc.cc..c.c.c','c..c.c...c.c.c','c..c.ccc..c.c.'],1)
def crates_(b): crate(b,78,0,0,40,22,20,'honey','orange',3);crate(b,82,14,24,34,16,16,'wood','leaf',5);b.put(90,108,-2,0,6,14,'cream',1);pic(b,96,-2,8,['..l..','.ooo.','.oyo.','.ooo.'])
def bigpot(b):
    b.cyl(100,14,0,24,15,'clay',lambda X,Y,Z:(X<93)*1-(X>108)*1+((Z>9)&(Z<14)&((X+Z)%6<3))*2,lambda t:10+5*t+(t>.8)*1.6);b.cyl(100,14,22,24,13,'soil',0)
    for i,(a,L) in enumerate(((2.9,30),(.24,30),(2.45,34),(.7,34),(2.0,32),(1.15,33),(1.57,30),(2.75,20),(.4,20))):
        for k in range(int(L)): t=k/L;x=100+np.cos(a)*L*t;z=24+np.sin(a)*L*1.25*t-16*t*t*abs(np.cos(a));w=1+5*np.sin(np.pi*min(1,t*.8+.12));b.put(round(x-abs(np.sin(a))*w*.6),round(x+abs(np.sin(a))*w*.6)+1,8+i%3*4,10+i%3*4,round(z-abs(np.cos(a))*w*.5),round(z+abs(np.cos(a))*w*.5)+1,['leaf','melon','leaf2'][i%3],lambda X,Y,Z,x=x,z=z:(Z>z)*1-(Z<z-1)*1+((np.abs(X-x)<1)&(np.abs(Z-z)<1))*1)
def hang(b,m='plamp'):   # a paper lamp hung from the beam
    b.put(100,101,0,1,96,121,'dark');b.put(96,105,-1,3,119,122,'gold',1);b.ball(100,0,86,10,9,9,m,0,lambda X,Y,Z:((X-100)%4==0)*-1+(X<96)*1-(X>105)*1+1);b.put(96,105,-4,5,94,97,'gold',1);b.put(96,105,-4,5,75,78,'gold',0);b.put(99,102,-1,2,68,75,'gold',lambda X,Y,Z:(X==99)*1)
def kitty(b): 
    b.put(76,124,-10,16,0,7,'teal',lambda X,Y,Z:(X<79)*1-(X>120)*1+(Z>5)*1-((X+Y)%12==0)*1,lambda X,Y,Z:~(((X<78)|(X>121))&((Y<-8)|(Y>13))));[b.ball(q,w_,4,2,2,3,'gold',1) for q in (77,123) for w_ in (-9,)];cat_(b,102,4,6)
R_={'wall':wallroom,'sh1':lambda b:shelf(b,[P4('kangkung','amaranth','coriander','bokchoy'),P4('carrot','soy','cassava','onion'),P4('chili','corn','pumpkin','eggplant')],sd=1,top=T1),'sh2':lambda b:shelf(b,[S1('orange','red','banana'),P4('corn','carrot','kangkung','chili'),S1('red','banana','orange')],sd=2,top=T2),
 'sh3':lambda b:shelf(b,[pA,pB,pC],sd=3,top=T3),'sh4':lambda b:shelf(b,[pD,pE,pF],sd=4,top=T4),'counter':counter,'barrel':barrel_,'sacks':sacks,'bin1':binn,'bin2':lambda b:binn(b,('carrot','corn','coriander','pumpkin','onion','kangkung','eggplant'),4),'bin3':lambda b:binn(b,('bokchoy','chili','soy','amaranth','cassava','eggplant','corn'),7),'display':display,'crates':crates_,'bigpot':bigpot,'hang':hang,'cat':kitty}
def one(k):
  try: return one_(k)
  except Exception as e:
    import traceback;return k+' '+' | '.join(traceback.format_exc().split('\n')[-6:])
def one_(k):
    vx.NX=500 if k=='wall' else 304;ns['NX']=vx.NX
    global NIGHT
    b=B();R_[k](b);shoot(b,'r_'+k,'o/')
    if k=='wall':   # the same wall after dark: keep only what is seen through the glass
        NIGHT=1;b=B();wallroom(b);shoot(b,'r_wn','o/');A=[np.asarray(Image.open(f'o/r_{q}.png').convert('RGBA')).copy() for q in ('wall','wn')];n=np.asarray(Image.open('o/r_wn_n.png').convert('RGBA')).copy();d=(np.abs(A[0].astype(int)-A[1])>0).any(-1);A[1][~d]=0;n[~d]=0;Image.fromarray(A[1]).save('o/r_night.png');Image.fromarray(n).save('o/r_night_n.png');ys,xs=np.nonzero(d);print('glass',xs.min(),xs.max(),ys.min(),ys.max())
    return k
if __name__=='__main__':
    from multiprocessing import Pool;ks=sys.argv[1:] or list(R_)
    with Pool(4) as p: print(p.map(one,ks,1))
