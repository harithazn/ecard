# Insides of the clinic, museum, cafe, forge and carpentry, with the same blocks as Rosie's store
import sys;import vx,props,room;from room import *;from PIL import Image
for n,h,k in [('steel','b8c8d4',{}),('marble','ece4e0',dict(d=.4,l=.2)),('aqua','66c8c8',{}),('aqua2','3c9cac',{}),('cream2','fff6e4',dict(d=.32,l=.1)),('plum','7c3c50',{}),('viol','8858c0',{}),('viol2','6a3ea0',{}),('bam','e4c060',{}),('bam2','c89c44',{}),('cocoa','8a5438',{}),('sun','ffd044',{}),('mossy','4c9c6c',{}),('mossy2','327c58',{}),('bone','f4e8cc',dict(d=.5,l=.2)),('sea','3c8cdc',{}),('land','6cc048',{}),('hot','ff8c30',dict(glow=1.1,d=.5,l=.7)),('board','2e5a50',dict(d=.4,l=.3)),('chalk','f4f4e8',dict(d=.2,l=.1)),('grey','8a8890',{}),('grey2','6e6a78',{}),('rice','fffdf4',dict(d=.2,l=.05)),('curry','e8962c',{}),('shade','ffd878',dict(glow=.9,d=.35,l=.6)),('shadeg','8cd8a0',dict(glow=.7,d=.4,l=.6)),('bear','c88848',{}),('screenb','58a8b0',dict(glow=.35,d=.4,l=.4)),('oak','cc8844',{}),('oak2','a4602c',{}),('red3','d84c3c',{})]: M[n]=mat(n,h,**k)
KEY.update(a='aqua',A='aqua2',v='viol',V='viol2',s='steel',e='bone',G='gold',W='rice',u='curry',S='sea',H='hot',K='dark',Y='sun',M='mossy',q='grey',h='chalk',f='oak',F='oak2')
DISC=lambda x,z,r:(lambda X,Y,Z:(X-x)**2+(Z-z)**2<=(r+.3)**2)
def bx(b,x0,x1,y0,y1,z0,z1,m,g=0):   # a box with a lit top and left and a dark foot; g: wood grain
    b.put(x0,x1,y0,y1,z0,z1,m,lambda X,Y,Z:(Z==z1-1)*1-(Z==z0)*1+(X==x0)*1-(X>=x1-1)*1-(h2(X//g,Z//3,int(x0+z0)%30)<.13)*1 if g else (Z==z1-1)*1-(Z==z0)*1+(X==x0)*1-(X>=x1-1)*1)
def shelf2(b,items,x0=68,sd=1,top=None,body='wood',back='maroon',lip='honey',edge='pale',a='cloth',c='cloth2',H=108):
    x1=x0+64;b.put(x0,x1,12,16,0,H,back,lambda X,Y,Z:(X%9==0)*-1+rt(X//9,0,sd))
    for x in (x0,x1-4): b.put(x,x+4,0,16,0,H,body,lambda X,Y,Z:(X==x)*1-(X==x+3)*1-(h2(X,Z//9,sd)<.1)*1)
    b.put(x0,x1,-1,14,0,9,body,lambda X,Y,Z:(Z==8)*1-(X%16==0)*2);b.put(x0-1,x1+1,-2,1,0,3,body,-1)
    for k in range(3):
        z=9+k*31;b.put(x0+4,x1-4,-1,14,z-3 if k else z-1,z,lip,lambda X,Y,Z:(Z==z-1)*1-(Z==z-3)*1);items[2-k](b,x0+4,1,z)
        if k: b.put(x0+4,x1-4,-2,-1,z-3,z,edge,lambda X,Y,Z:(Z==z-1)*1-(X%14==0)*1)
    b.put(x0-2,x1+2,-3,17,H-4,H,body,lambda X,Y,Z:(Z==H-1)*1-(Z==H-4)*1-(X%19==0)*1)
    for i in range(11): b.put(x0-1,x1+1,-5,-3,H-3-i,H-2-i,lambda X,Y,Z:np.where(((X-x0+1)//11)%2,M[a],M[c]),-1*(i>7)+(i<2)*1,lambda X,Y,Z,i=i:np.abs((X-x0+1)%11-5)<=[5,5,5,5,5,5,5,4.4,3.6,2.6,1.4][i])
    top and top(b,x0,H)
def counter2(b,x0,x1,acc,body='honey',pan='wood',topm='pale',base='wood2',shape=0,stuff=None):
    b.wall(x0,x1,-2,0,30,boards(body,14,sd=5),4);b.put(x0,x1,2,24,0,30,base,lambda X,Y,Z:(X<x0+2)*1-(X>x1-3)*1);b.put(x0-1,x1+1,-4,-2,0,5,base,lambda X,Y,Z:(Z==4)*1);n=(x1-x0-8)//30;s=(x1-x0-4)/n
    for i in range(n):
        x=round(x0+3+i*s);w=int(s)-3;m=x+(w-1)/2;b.put(x,x+w,-4,-2,7,28,pan,lambda X,Y,Z:np.where((X==x)|(Z==27),2,np.where((X==x+w-1)|(Z==7),-2,-1+rt(X//4,Z//9,i))));D=(lambda X,Z:np.abs(X-m)+np.abs(Z-17)*1.05) if shape==0 else (lambda X,Z:np.maximum(np.abs(X-m),np.abs(Z-17))+np.minimum(np.abs(X-m),np.abs(Z-17))*.45)
        b.put(x+3,x+w-3,-5,-4,8,27,acc,lambda X,Y,Z:np.where(D(X,Z)<3.5,3,(X<m)*1),lambda X,Y,Z:D(X,Z)<9)
    b.put(x0-4,x1+4,-7,27,30,34,topm,lambda X,Y,Z:(Z==33)*1+(Y<-5)*1-(Z==30)*2-(vn((X+90)/21.,(Y+60)/3.,4)>.68)*1-((Y+7)%12==0)*1);stuff and stuff(b,34)
def till(b,x,z,m='red',m2='red2'):
    b.put(x,x+30,4,22,z,z+8,m,lambda X,Y,Z:(Z==z+7)*1-(Z==z)*1+(X<x+2)*1);b.put(x-2,x+32,2,24,z,z+2,'wood2',1);b.hf(x+1,x+29,4,18,lambda X,Y:(z+8+(Y-4)*.75,M[m],1,True),8);[b.put(x+4+i*6,x+7+i*6,6+j*4,8+j*4,z+10+j*3,z+12+j*3,['cream','banana','teal'][j],2) for i in range(4) for j in range(3)]
    b.put(x+1,x+29,17,22,z+8,z+27,m2,lambda X,Y,Z:(Z>z+25)*1+(X<x+3)*1);b.put(x+5,x+25,16,17,z+19,z+25,'mint',lambda X,Y,Z:((X%4==1)&(Z>z+20)&(Z<z+24))*-4+1);b.put(x,x+30,15,23,z+27,z+30,'gold',lambda X,Y,Z:(Z==z+29)*1);tube(b,(x+31,12,z+10),(x+36,10,z+18),1.2,'gold',1);b.ball(x+36,10,z+19,2,2,2,m,2)
def bell(b,x,y,z): b.cyl(x,y,z,z+2,5,'wood2',1);b.ball(x,y,z+3,4,4,3.4,'gold',0,lambda X,Y,Z:(X<x-1)*2-(X>x+2)*1);b.put(x,x+1,y,y+1,z+6,z+9,'gold',2)
def book(b,x,y,z,m='teal2',pen='red'): b.put(x,x+28,y,y+11,z,z+2,'cream',lambda X,Y,Z:np.where((np.abs(X-x-14)<1),-2,np.where((Y%3==0)&(X%13!=2),-2,1)));b.put(x-2,x+30,y-1,y+12,z,z+1,m,0);tube(b,(x+23,y+5,z+3),(x+33,y+11,z+9),.7,pen,2)
def plate(b,x,y,z,r,kind):
    b.cyl(x,y,z,z+2,r,'cream2',lambda X,Y,Z:(X<x)*1+(Z==z+1)*1);b.cyl(x,y,z+1,z+2,r-1.6,'cloud',-1)
    if kind=='rice': b.ball(x-1,y,z+3,r*.55,r*.55,4,'rice',0,lambda X,Y,Z:((X+Z*2)%4==0)*-1+1);b.ball(x+r*.5,y-1,z+2,2,2,2,'red',1);b.put(x-r+2,x-r+5,y-1,y+1,z+2,z+5,'leaf',1);b.ball(x-1,y-r*.4,z+3,2,1.4,1.4,'sun',2)
    if kind=='curry': b.ball(x,y,z+2,r*.72,r*.72,2.4,'curry',0,lambda X,Y,Z:rt(X//2,Y//2,4)+1);b.ball(x-2,y-1,z+4,1.6,1.6,1.4,'red',1);b.ball(x+2,y+1,z+4,1.6,1.6,1.2,'leaf',1);b.ball(x+1,y-3,z+4,1.6,1.6,1.2,'bone',2)
    if kind=='roti': [b.cyl(x-1+q,y,z+1+q*2,z+3+q*2,r*.66,'honey',lambda X,Y,Z:(h2(X//2,Y//2,q)<.3)*-2+1) for q in range(3)]
    if kind=='cake': b.cyl(x,y,z+2,z+8,r*.6,'blush',lambda X,Y,Z:(Z>z+6)*2-((Z-z)==4)*2);b.cyl(x,y,z+8,z+9,r*.6,'cream',2);b.ball(x,y,z+10,1.6,1.6,1.6,'red',2)
    if kind=='noodle': b.cyl(x,y,z+1,z+7,r*.9,'red3',lambda X,Y,Z:(X<x-2)*1-(X>x+3)*1+((Z-z)==4)*2,lambda t:r*(.6+.4*t));b.cyl(x,y,z+6,z+8,r*.74,'honey',lambda X,Y,Z:((X+Y*2)%3==0)*-1+1);b.ball(x-2,y,z+8,2,2,1.4,'rice',1);b.put(x+1,x+4,y-1,y+1,z+7,z+10,'leaf',1)
def glasscase(b,ex,m='wood2',trim='gold',cush='viol'):
    x0,x1=84,116;b.wall(x0,x1,-1,0,20,boards(m,16,sd=3),3);b.put(x0,x1,2,24,0,20,m,-1);b.put(x0-1,x1+1,-3,25,18,21,m,lambda X,Y,Z:(Z==20)*2);b.put(x0-1,x1+1,-3,0,0,3,m,-1);b.put(93,107,-3,-1,6,13,trim,lambda X,Y,Z:np.where((Z==8)|(Z==10),-2,1)*((X>94)&(X<105))+0)
    b.put(x0+1,x1-1,21,23,21,53,'glassy',lambda X,Y,Z:np.where(((X-x0)+(Z-21)*.9)%30<5,2,0)-(Z<25)*1)
    b.put(x0+4,x1-4,5,18,21,24,cush,lambda X,Y,Z:(Z==23)*1);ex(b,100,11,24)
    for x in (x0,x1-2): b.put(x,x+2,-2,0,21,53,trim,lambda X,Y,Z:(X==x)*1);b.put(x,x+2,22,24,21,53,trim,-1)
    b.put(x0-1,x1+1,-3,25,53,56,trim,lambda X,Y,Z:(Z==55)*2,lambda X,Y,Z:(X<x0+3)|(X>=x1-3)|(Y<0)|(Y>=22))
def E_fossil(b,x,y,z):
    b.ball(x,y,z+11,11,4,11,'bone',0,lambda X,Y,Z:(lambda r,a:np.where((r*.62-a/6.2832*3.6)%3.6<1.1,-3,1-((a*4)%1.0<.25)*1))(np.sqrt((X-x+.5)**2+(Z-z-11)**2),np.arctan2(Z-z-11,X-x+.5)+3.1416))
def E_gem(b,x,y,z,m='purple',m2='pink'): [b.put(x+dx-w,x+dx+w+1,y+dy-2,y+dy+3,z,z+h,mm,lambda X,Y,Z,dx=dx,w=w:(X<x+dx)*2-(X>x+dx+w-1)*1,lambda X,Y,Z,dx=dx,w=w,h=h:np.abs(X-x-dx)<=np.minimum(w,(z+h-Z)*.7)) for dx,dy,w,h,mm in ((-7,2,3,13,m),(6,2,3,15,m),(0,3,4,24,m),(-4,-2,2,9,m2),(4,-3,2,10,m2))]
def E_mask(b,x,y,z):
    b.ball(x,y,z+13,10,4,13,'gold',0,lambda X,Y,Z:(X<x-4)*1-(X>x+5)*1);[b.put(x+q,x+q+4,y-5,y-2,z+14,z+17,'ink',-1) for q in (-6,3)];b.put(x-4,x+5,y-5,y-2,z+6,z+8,'red2',0);b.put(x-1,x+2,y-6,y-3,z+9,z+15,'gold',2);[b.put(x+q,x+q+2,y-4,y,z+23,z+27+(3-abs(q+1)//3),['red','teal','red','teal','red'][i],1) for i,q in enumerate((-9,-5,-1,3,7))]
def E_shell(b,x,y,z):
    b.ball(x,y+3,z+10,12,3,10,'blush',0,lambda X,Y,Z:((X-x)%4==0)*-2+1,);b.ball(x,y-2,z+2,12,6,3,'blush',lambda X,Y,Z:0) if 0 else b.ball(x,y-1,z+1,12,6,3,'blush',0,lambda X,Y,Z:((X-x)%4==0)*-1+1);b.ball(x,y-2,z+7,4,4,4,'cloud',0,lambda X,Y,Z:((X-x)-(Z-z-7)<-2)*1-((X-x)-(Z-z-7)>4)*1)
def E_vase(b,x,y,z): b.cyl(x,y,z,z+24,8,'cloud',lambda X,Y,Z:(X<x-3)*1-(X>x+4)*1,lambda t:4+5*np.sin(np.clip(t*1.2,0,1)*np.pi*.9)+(t>.9)*2);[b.cyl(x,y,z+q,z+q+2,9,'blue',lambda X,Y,Z:(X<x)*1,lambda t,q=q:4.4+5*np.sin(min(1,q/24*1.2)*np.pi*.9)) for q in (4,17)];b.put(x-3,x+4,y-10,y-6,z+8,z+15,'blue',1,lambda X,Y,Z:np.abs(X-x)+np.abs(Z-z-11)<4)
def E_skull(b,x,y,z):
    b.ball(x+4,y,z+14,8,6,8,'bone',0,lambda X,Y,Z:(X<x+1)*1-(X>x+9)*1);b.ball(x-5,y,z+10,9,5,5,'bone',0,lambda X,Y,Z:(Z>z+11)*1);b.put(x-13,x+8,y-4,y+4,z+1,z+5,'bone',lambda X,Y,Z:(Z==z+4)*1-(Z==z+1)*1);[b.put(q,q+2,y-5,y-3,z+4,z+8,'cloud',1) for q in range(x-13,x+1,3)];b.ball(x+2,y-6,z+15,2.4,2,2.6,'ink',-1);b.put(x-11,x-9,y-6,y-3,z+11,z+13,'ink',-1);b.ball(x+9,y,z+8,3,4,6,'bone',-1)
def E_crown(b,x,y,z):
    b.ball(x,y+1,z+10,8,7,8,'red2',0,lambda X,Y,Z:(X<x-2)*1-(X>x+4)*1);b.cyl(x,y+1,z+1,z+8,10,'gold',lambda X,Y,Z:(X<x-3)*1-(X>x+5)*1+((Z==z+7)|(Z==z+1))*1)
    for q in (-10,-5,0,5,10): yy=y+1-round(np.sqrt(max(0,100-q*q)));[b.put(x+q-w_,x+q+w_+1,yy-1,yy+1,z+8+j*2,z+10+j*2,'gold',1) for j,w_ in enumerate((2,2,1,0))];b.ball(x+q,yy,z+17,1.2,1.2,1.2,'cream',2)
    [b.ball(x+q,y+1-round(np.sqrt(100-q*q))-1,z+4,1.4,1.2,1.4,m,2) for q,m in ((-6,'aqua'),(0,'red'),(6,'aqua'))]
def E_coins(b,x,y,z):
    for dx,dy,n in ((-8,4,5),(0,5,10),(8,4,7),(-5,-3,2),(4,-4,3)): b.cyl(x+dx,y+dy,z,z+n*2,3,'gold',lambda X,Y,Z,dx=dx:((Z-z)%2==0)*-2+(X<x+dx)*1+1)
    b.ball(x+10,y-4,z+2,2,2,2,'red',2);b.ball(x-11,y-3,z+2,2,2,2,'aqua',2)
def E_med(b,x,y,z): jar_(b,x,y,z,'leaf','gold',7,18,'cream');b.ball(x,y-8,z+7,2,1,2,'leaf2',1)
def cot(b):
    x0,x1=70,130;b.put(x0,x1,0,72,8,14,'cream2',-1);[b.put(x,x+4,y,y+4,0,40 if y>40 else 22,'steel',lambda X,Y,Z:(X==x)*1) for x in (x0-1,x1-3) for y in (-2,72)]
    b.put(x0,x1,-1,72,12,20,'cloud',lambda X,Y,Z:(Z==19)*1-(Z<14)*1);b.put(x0-1,x1+1,-2,46,12,22,lambda X,Y,Z:np.where((Y+Z)%14<4,M['cloud'],M['aqua']),lambda X,Y,Z:(Z==21)*1-(Z<14)*1-((X-x0)%15==0)*1);b.put(x0-1,x1+1,40,47,20,24,'cloud',lambda X,Y,Z:(Z==23)*1)
    b.ball(98,60,23,17,8,5,'cloud',0,lambda X,Y,Z:(Z>24)*1-(X>110)*1);
    for z,y,h in ((36,72,4),(24,72,3)): b.put(x0,x1,y,y+3,z,z+h,'steel',1)
    [b.put(q,q+2,73,75,20,38,'steel',0) for q in range(x0+8,x1-4,9)];b.put(x0,x1,-3,-1,19,22,'steel',1);[b.put(q,q+2,-3,-1,8,20,'steel',0) for q in range(x0+8,x1-4,9)]
    # a bear for brave little patients
    b.ball(118,50,28,5,4,6,'bear',0,lambda X,Y,Z:(X<116)*1);b.ball(118,48,37,5,4,5,'bear',0,lambda X,Y,Z:(X<116)*1);[b.ball(118+q,48,42,2,2,2,'bear',1) for q in (-4,4)];b.ball(118,44,36,2.4,1,2,'cream',1);[b.put(118+q,119+q,43,45,39,40,'ink',-1) for q in (-2,2)];b.put(118,119,42,44,37,38,'ink',-1);b.put(116,121,44,46,31,33,'red',1)
def screen(b):
    for i in range(3):
        x=66+i*23;b.hf(x,x+23,-6,16,lambda X,Y:(66-(np.abs(X-x-11)>8)*2,M['honey'],(X<x+2)*1,(np.abs(Y-(4+((X-x)*.32 if i%2==0 else (22-X+x)*.32)))<1.7)),67)
        b.put(x+3,x+20,-6,16,6,60,'cream2',lambda X,Y,Z:-1*(X>x+16)+0,lambda X,Y,Z,i=i,x=x:np.abs(Y-(4+((X-x)*.32 if i%2==0 else (22-X+x)*.32)))<1.8)
        f=lambda dx,x=x,i=i:int(4+((dx)*.32 if i%2==0 else (22-dx)*.32))-1
        for z in range(8,50): dx=11+round(2.4*np.sin(z*.13+i));b.put(x+dx,x+dx+1,f(dx)-1,f(dx)+1,z,z+1,'leaf',0)
        for z,s in ((16,1),(24,-1),(33,1)): dx=11+s*4;b.put(x+dx-2,x+dx+3,f(dx)-1,f(dx)+1,z,z+3,'leaf2' if s>0 else 'leaf',1)
        for z,dx,m in ((48,11+round(2.4*np.sin(48*.13+i)),'aqua'),(37,7,'pink'),(27,15,'aqua')):
            for a,c in ((-3,0),(3,0),(0,3),(0,-3),(0,0)): b.put(x+dx+a-1,x+dx+a+2,f(dx)-2,f(dx),z+c-1,z+c+2,m if (a or c) else 'sun',1)
def desk(b):
    x0,x1=67,133;[bx(b,x,x+4,y,y+4,0,26,'pale') for x in (x0,x1-4) for y in (0,22)];bx(b,x0+34,x1-1,1,26,8,26,'honey');[b.put(x0+37,x1-4,-1,1,z,z+7,'pale',lambda X,Y,Z:(Z==z+6)*1-(Z==z)*1) and b.put(x1-20,x1-14,-2,0,z+3,z+5,'gold',1) for z in (9,17)]
    b.put(x0-2,x1+2,-3,28,26,30,'cream2',lambda X,Y,Z:(Z==29)*1-(Z==26)*2);z=30
    b.put(x0+6,x0+22,3,14,z,z+1,'cloud',lambda X,Y,Z:((Y%3==0)&(X<x0+18))*-3+1);b.put(x0+9,x0+25,7,18,z,z+2,'cream',lambda X,Y,Z:((Y%3==1)&(X<x0+21))*-2+1);tube(b,(x0+16,5,z+2),(x0+25,2,z+3),.7,'red',1)
    b.cyl(x1-12,14,z,z+2,5,'mossy',1);b.put(x1-13,x1-11,13,15,z+2,z+16,'gold',1);b.cyl(x1-12,14,z+14,z+22,8,'shadeg',lambda X,Y,Z:(X<x1-14)*1,lambda t:9-4*t);b.lights.append((x1-12,4,z+14,80));b.cyl(x0+38,14,z,z+7,3,'aqua',lambda X,Y,Z:(X<x0+37)*1);[tube(b,(x0+38,14,z+6),(x0+38+q,14,z+14),.7,m,1) for q,m in ((-3,'red'),(0,'banana'),(3,'blue'))]
def cbench(b,m='aqua2',w=96):
    x0=100-w//2;x1=x0+w;[bx(b,x,x+4,y,y+4,0,14,'oak') for x in (x0+2,(x0+x1)//2-2,x1-6) for y in (0,16)];bx(b,x0,x1,-1,20,14,17,'honey');b.put(x0+2,x1-2,-2,19,17,22,m,lambda X,Y,Z:(Z==21)*1-((X-x0)%23==0)*2-((((X-x0)%23)==11)&(Y%9==4))*3);bx(b,x0,x1,20,23,26,40,'honey',7);[bx(b,x,x+4,20,23,14,28,'oak') for x in (x0,(x0+x1)//2-2,x1-4)]
def pillar(b):
    b.cyl(100,14,6,112,12,'marble',lambda X,Y,Z:(X<94)*1-(X>107)*1-((X-100)%5==0)*1-(vn(X/7.+Z/19.,Z/9.,3)>.72)*1);bx(b,84,117,-3,31,0,7,'marble');b.cyl(100,14,7,11,14,'marble',1);b.cyl(100,14,106,112,14,'marble',lambda X,Y,Z:(Z%3==0)*-1+1);bx(b,83,118,-4,32,112,120,'marble');b.put(83,118,-5,-3,113,116,'gold',lambda X,Y,Z:(X%4==0)*-1+1)
def globe(b):
    b.cyl(100,14,0,3,12,'wood2',1);b.cyl(100,14,3,16,3,'wood2',lambda X,Y,Z:(X<99)*1);b.put(80,121,12,16,12,56,'gold',lambda X,Y,Z:(X<100)*1,lambda X,Y,Z:(np.abs(np.sqrt((X-100)**2+(Z-34)**2)-19.4)<1.3)&(X+Z<150));L=lambda X,Y,Z:np.where(vn((X+30)/8.,(Z+Y*.4)/8.,14)>.53,M['land'],M['sea'])
    b.ball(100,14,34,16,16,16,L,0,lambda X,Y,Z:((X-100)-(Z-34)<-11)*1-((X-100)-(Z-34)>9)*1)
def gclock(b,m='wood',m2='wood2'):
    bx(b,84,116,0,18,0,16,m,7);bx(b,86,114,1,17,16,62,m,7);b.put(90,110,-1,1,20,58,'dark',0);b.put(90,110,0,1,20,58,'glassy',lambda X,Y,Z:((X+Z)%22<4)*1-4);b.put(99,101,-2,0,30,58,'gold',1);b.ball(100,-1,28,4,1,4,'gold',0,lambda X,Y,Z:(X<99)*2);[b.put(q,q+2,-2,0,42+e,58,'gold',0) and b.put(q-1,q+3,-3,0,36+e,44+e,'gold',1) for q,e in ((93,4),(105,-2))]
    bx(b,83,117,-2,19,62,92,m,7);b.put(82,118,-4,20,92,96,m2,lambda X,Y,Z:(Z==95)*2);b.put(86,114,-2,18,96,104,m,1,lambda X,Y,Z:np.abs(X-99.5)<=(104-Z)*1.6+1);b.ball(100,2,105,2,2,2,'gold',2)
    D=lambda X,Z:np.sqrt((X-99.5)**2+(Z-77)**2);b.put(86,114,-4,-2,63,92,'gold',lambda X,Y,Z:(X<100)*1,lambda X,Y,Z:D(X,Z)<13);b.put(86,114,-5,-4,63,92,'cream',lambda X,Y,Z:np.where((D(X,Z)>8)&((np.abs(X-99.5)<1)|(np.abs(Z-77)<1)),-4,1),lambda X,Y,Z:D(X,Z)<10.6);b.put(99,101,-6,-5,77,84,'ink',0);b.put(100,106,-6,-5,76,78,'ink',0)
def stove(b,k=0):
    x0,x1=68,132;b.wall(x0,x1,-1,0,38,bricks(4+k),4);b.put(x0,x1,3,28,0,38,'brick',-1);bx(b,x0-2,x1+2,-4,30,38,43,'steel')
    b.dig(x0+18,x1-18,-2,20,5,28,w=lambda X,Y,Z:(Z<18)|((X-99.5)**2+(Z-17)**2<150));b.put(x0+18,x1-18,18,20,5,30,'dark',-1);b.put(x0+16,x1-16,-3,-1,5,31,'stone2',lambda X,Y,Z:((X+Z)%6==0)*-2+1,lambda X,Y,Z:((X-99.5)**2+(Z-17)**2<210)&((X-99.5)**2+(Z-17)**2>150)&(Z>=17)|(Z<17)&((X<x0+18)|(X>=x1-18)))
    R=np.random.default_rng(k+3);[tube(b,(q,8,6),(q+8,12,9),2,'log',0) for q in (88,98,106)]
    for q,(dy,sc,mm) in enumerate(((13,1.,'orange2'),(10,.8,'fire'),(7,.5,'sun'))):
        b.put(x0+20,x1-20,dy,dy+3,7,27,'fire' if q<2 else 'hot',lambda X,Y,Z,q=q:[0,2,3][q],lambda X,Y,Z,q=q,sc=sc:(Z-7)<sc*(17-((X//2*2-99)/3.6)**2*.9)*(.62+.38*np.abs(np.sin(X//2*2*.42+q*1.4+k)))-((X//2)%2)*1.5)
    b.lights.append((100,-8,16,100));z=43
    if k==0:
        b.cyl(84,12,z,z+17,11,'steel',lambda X,Y,Z:(X<79)*2-(X>89)*1);b.cyl(84,12,z+17,z+19,12,'steel',1);b.ball(84,12,z+20,2,2,2,'red',1);b.cyl(117,12,z+1,z+7,12,'coal',lambda X,Y,Z:(X<112)*1,lambda t:8+5*t);b.cyl(117,12,z+6,z+8,11,'curry',lambda X,Y,Z:rt(X//2,Y//2,5)+1);[b.ball(q,w_,z+8,2,2,1.6,m,1) for q,w_,m in ((113,10,'red'),(119,14,'leaf'),(121,8,'bone'))]
    else:
        b.cyl(83,12,z,z+12,10,'red3',lambda X,Y,Z:(X<79)*2-(X>87)*1);b.cyl(83,12,z+12,z+14,11,'red3',1);b.ball(83,12,z+15,2,2,2,'gold',2);[b.put(q,q+4,10,14,z+7,z+10,'red3',0) for q in (69,94)]
        b.cyl(116,12,z,z+10,8,'aqua2',lambda X,Y,Z:(X<112)*2-(X>120)*1,lambda t:8.5-2*t);b.ball(116,12,z+11,3,3,2,'aqua2',1);tube(b,(108,12,z+3),(101,11,z+11),1.6,'aqua2',1);b.put(110,123,11,13,z+15,z+17,'wood2',1);[b.put(q,q+2,11,13,z+9,z+16,'steel',0) for q in (110,121)]
def fridge(b):
    b.put(84,116,0,22,3,66,'sun',lambda X,Y,Z:(X<86)*1-(X>113)*1+(Z>63)*1-(Z<5)*1,lambda X,Y,Z:~(((X==84)|(X==115))&(Z>63)));b.put(85,115,-1,1,43,45,'coal',0);[b.put(108,111,-4,-1,z,z+9,'steel',1) for z in (30,49)];[b.put(x,x+4,0,20,0,3,'coal',0) for x in (86,110)];b.put(89,97,-1,0,50,59,'cloud',lambda X,Y,Z:(Z%3==0)*-2+1);b.ball(91,-1,38,2,1,2,'red',2);b.ball(98,-1,36,2,1,2,'leaf',1);b.put(88,95,-1,0,24,31,'pink',lambda X,Y,Z:(Z%3==0)*-1+1);pot(b,100,10,66,6,8,'teal2',None,7,10,seed=6,spike=7)
def flamp(b,m='shade',p='gold'):
    b.cyl(100,8,0,3,9,'wood2',lambda X,Y,Z:(Z==2)*1);b.put(99,102,7,10,3,64,p,lambda X,Y,Z:(X==99)*1);b.cyl(100,8,54,74,14,m,lambda X,Y,Z:(X<94)*1-(X>107)*1-((X-100)%6==0)*1,lambda t:15.5-7*t);b.cyl(100,8,53,55,16,p,1);b.ball(100,8,75,2,2,2,p,2);b.lights.append((100,-6,60,150))
def round_table(b,k=0,c='cloth2'):
    b.cyl(100,14,0,3,10,'wood2',1);b.cyl(100,14,3,22,3,'wood2',lambda X,Y,Z:(X<99)*1);b.cyl(100,14,22,25,26,'cloth',lambda X,Y,Z:(((X+80)//5+(Y+80)//5)%2)*-0);T=lambda X,Y,Z:np.where((((X+80)//6+(Y+80)//9)%2)==0,M['cloth'],M[c]);b.cyl(100,14,25,26,26,T,1)
    for i in range(9): b.cyl(100,14,25-i,26-i,27,lambda X,Y,Z:np.where(((X+80)//6+(i//5))%2==0,M['cloth'],M[c]),lambda X,Y,Z,i=i:(i<1)*1-(i>6)*1-((X+80)%12==0)*1,(lambda t:26.6) if i<7 else (lambda t:26.6)) if i<7 else b.put(72,129,-14,6,25-i,26-i,lambda X,Y,Z:np.where(((X+80)//6+1)%2==0,M['cloth'],M[c]),-1,lambda X,Y,Z,i=i:(np.abs(np.sqrt((X-100)**2+(Y-14)**2)-26)<1.6)&((X+80)%6>i-7)&((X+80)%6<13-i-1))
    z=26;ks=(('rice','noodle'),('curry','roti'),('cake','noodle'))[k];plate(b,88,16,z,9,ks[0]);plate(b,112,14,z,9,ks[1]);b.cyl(100,3,z,z+8,3,'glassy',lambda X,Y,Z:(X<99)*1);b.cyl(100,3,z+5,z+7,2.6,['curry','leaf','red'][k],1);b.cyl(100,26,z,z+7,3,'aqua',1);[b.ball(100+q,26,z+9+abs(q),2,2,2,m,1) for q,m in ((-2,'pink'),(1,'sun'),(3,'pink'))]
def rstool(b,m='sun'):
    [tube(b,(100+q*7,8+w_*5,0),(100+q*4,8+w_*3,12),1.4,'oak2',lambda X,Y,Z:0) for q in (-1,1) for w_ in (1,-1)];b.cyl(100,8,11,14,10,'oak',lambda X,Y,Z:(X<96)*1);b.cyl(100,8,14,18,10,m,lambda X,Y,Z:(Z==17)*1+(X<96)*1-(X>105)*1,lambda t:10.4-t*1.4)
def dish(k): return lambda b,x,y,z:[plate(b,x+9+i*19,y+6,z,8,q) for i,q in enumerate(k)]
def cups(b,x,y,z): [b.cyl(x+7+i*11,y+4,z,z+8,4,m,lambda X,Y,Z,i=i:(X<x+6+i*11)*1-(X>x+9+i*11)*1) and b.put(x+11+i*11,x+13+i*11,y+3,y+5,z+2,z+6,m,0) for i,m in enumerate(('red3','cloud','aqua','cloud','sun'))]
def ingots(m,m2,m3): return lambda b,x,y,z:[bx(b,x+2+i*19+j*3,x+16+i*19-j*3,y+j,y+9-j,z+j*5,z+5+j*5,q) for i,q in enumerate((m,m2,m3)) for j in range(2)]
def ores(b,x,y,z): [b.ball(x+8+i*19+dx,y+5,z+dz,4,4,4,'grey',0,lambda X,Y,Z,q=q:0*X+rt(X//2,Z//2,3)) and b.ball(x+7+i*19+dx,y+1,z+dz+1,1.6,1.4,1.6,q,2) for i,q in enumerate(('gold','red','aqua')) for dx,dz in ((-3,3),(4,3),(0,8))]
def meds(b,x,y,z): bottle(b,x+5,y+4,z,'leaf','cream','wood2',4,14,'leaf2');bottle(b,x+16,y+4,z,'glassy','cream','red',4,16,'red');jar_(b,x+28,y+5,z,'curry','wood',4,10,'cream');bottle(b,x+39,y+4,z,'purple','cream','gold',3,14,'purple');jar_(b,x+49,y+5,z,'aqua','gold',4,12,'cream')
def meds2(b,x,y,z): [jar_(b,x+5+i*11,y+5,z,m,'gold',4,11,'cream') for i,m in enumerate(('red3','leaf','honey','aqua','plum'))]
def meds3(b,x,y,z): bx(b,x+2,x+24,y,y+9,z,z+11,'cloud');b.put(x+10,x+16,y-1,y,z+2,z+9,'aqua2',1,lambda X,Y,Z:(np.abs(X-x-12.5)<1.6)|(np.abs(Z-z-5)<1.2));[b.cyl(x+31+i*9,y+5,z+j*6,z+j*6+6,4,'cloud',lambda X,Y,Z:((X+Z)%4==0)*-1+1) for i in range(3) for j in range(2 if i<2 else 1)]
def forge(b):
    x0,x1=52,148;b.wall(x0,x1,-1,0,46,stones('grey',9,16,4,'grey2'),4);b.put(x0,x1,3,34,0,46,'grey2',-1);b.put(x0-2,x1+2,-5,36,44,49,'stone2',lambda X,Y,Z:(Z==48)*1-(X%19==0)*1)
    for x in (x0,x1-14): b.wall(x,x+14,2,49,88,stones('grey',9,12,7,'grey2'),20);
    b.put(x0+14,x1-14,26,30,49,92,'dark',lambda X,Y,Z:(Z<56)*1);b.put(x0+14,x1-14,3,28,49,53,'coal',lambda X,Y,Z:rt(X//3,Y//3,6));R=np.random.default_rng(8)
    for i in range(46): x=round(x0+17+R.random()*58);y=round(5+R.random()*18);b.ball(x,y,53,3,3,2,'fire' if i%3 else 'coal',int(R.random()*3)-1)
    for k,(dy,sc,mm) in enumerate(((16,1.,'orange2'),(12,.78,'fire'),(8,.52,'sun'))):   # three rows of flames, each with its own tongues
        b.put(x0+16,x1-16,dy,dy+3,53,92,'fire' if k<2 else 'hot',lambda X,Y,Z,k=k:[0,2,3][k]+(((X//2)%3)==0)*1,lambda X,Y,Z,k=k,sc=sc:(Z-53)<np.maximum(3,sc*(30-((X//2*2-100)/7.4)**2*.9)*(.62+.38*np.abs(np.sin(X//2*2*.31+k*1.3))))-((X//2)%2)*2)
    b.hf(x0-3,x1+3,-3,36,lambda X,Y:(92+np.clip(1-np.abs(X-100)/52.,0,1)*26*np.clip((Y+16)/30.,0,1),M['coal'],(X<100)*1+((X-100)%17==0)*-2,(np.abs(X-100)<51)),7);b.put(x0-3,x1+3,-5,-2,86,93,'steel',lambda X,Y,Z:(Z==92)*1+((X%12==5)&(Z==89))*-3);b.wall(80,120,8,104,142,stones('grey',9,12,2,'grey2'),16)
    b.lights.append((100,-14,48,230));b.dig(66,134,-6,10,10,30);b.put(66,134,8,11,10,30,'dark',-1);[b.cyl(q,2,11+r*8,19+r*8,4,'log',lambda X,Y,Z:0) if 0 else b.ball(q,2,15+r*8,4.4,5,4.4,'logend',0,lambda X,Y,Z,q=q,r=r:((X-q)**2+(Z-15-r*8)**2>9)*-3+1) for r in range(2) for q in range(71+r*5,132-r*4,10)]
def anvil(b):
    b.cyl(100,8,0,16,13,'log',lambda X,Y,Z:(X%4==0)*-1+(X<94)*1-(X>107)*1);b.cyl(100,8,14,16,12,'logend',lambda X,Y,Z:(((X-100)**2+(Y-8)**2)//14%2)*-1+1);[b.cyl(100,8,q,q+2,13,'iron',1,lambda t:13.6) for q in (4,)]
    bx(b,91,109,3,13,16,20,'coal');bx(b,95,105,5,11,20,27,'coal');bx(b,84,113,2,14,27,35,'iron');b.put(113,122,4,12,29,35,'iron',lambda X,Y,Z:(Z==34)*2,lambda X,Y,Z:(np.abs(Y-8)<=(122-X)*.5)&(Z>29+(X-113)*.4));b.put(84,113,2,14,34,35,'steel',1)
    b.put(86,106,6,9,35,38,'hot',lambda X,Y,Z:(X<96)*1);tube(b,(98,2,40),(116,-2,46),1.2,'oak',1);b.put(92,99,-1,5,36,44,'steel',lambda X,Y,Z:(X<94)*1);b.lights.append((96,-4,40,50))
def workbench(b,k=0):
    x0,x1=54,146;[bx(b,x,x+6,y,y+6,0,26,'oak2',5) for x in (x0+2,x1-8) for y in (0,22)];bx(b,x0+4,x1-4,2,6,7,11,'oak2');bx(b,x0-1,x1+1,-3,30,26,32,'oak',7);z=32
    for i in range(3): bx(b,x0+4+i*2,x0+40-i*3,14-i*2,24-i*2,z+i*4,z+4+i*4,['pale','honey','pale'][i],6)
    b.put(102,126,-1,1,z,z+9,'steel',lambda X,Y,Z:(X+Z*0)%3*0+1,lambda X,Y,Z:Z-z<=(X-102)*.38+1.5);b.put(124,133,-2,2,z,z+10,'red3',1,lambda X,Y,Z:~((np.abs(X-128)<2)&(np.abs(Z-z-5)<2)))
    b.cyl(139,18,z,z+11,5,'aqua2',lambda X,Y,Z:(X<137)*1);[tube(b,(139,18,z+8),(139+q,18+w_,z+19),1,m,1) for q,w_,m in ((-5,0,'red'),(0,2,'sun'),(5,0,'cream'))]
    if k: b.put(98,118,12,24,z,z+8,'pale',lambda X,Y,Z:(Z==z+7)*1);b.ball(108,18,z+12,6,5,5,'honey',0,lambda X,Y,Z:rt(X,Z,3)+1)
    else: b.ball(108,20,z+4,5,4,4,'coal',1);tube(b,(96,10,z+1),(118,14,z+1),1.3,'steel',1);b.put(92,98,8,13,z,z+4,'iron',1)
    [b.ball(round(x0+10+i*13),-8+i%3*3,1,3,2,1.4,'honey',1+i%2) for i in range(5)] if k else None
def qbarrel(b,k=0):
    r,h=15,34;b.cyl(100,14,0,h,r,'wood',lambda X,Y,Z:rt(X//5,0,2+k)-(X>108)*1+(X<92)*1-(X%5==0)*2,lambda t:r-2+3*np.sin(t*np.pi));[b.cyl(100,14,q,q+4,r,'iron',lambda X,Y,Z:(X<94)*1-(X>108)*1+1,lambda t:r+1.4) for q in (4,25)];b.cyl(100,14,h-2,h,13,'dark',0)
    if k==0: b.cyl(100,14,h-1,h,12.6,'sea',lambda X,Y,Z:((X+Y*2)%11<2)*2)
    else:
        for x,y,h2_,m in ((93,18,30,'steel'),(105,20,34,'steel'),(99,12,24,'steel')): b.put(x,x+4,y,y+2,h-4,h+h2_-14,m,lambda X,Y,Z:(X==x)*2-(X==x+3)*1);bx(b,x-3,x+7,y-1,y+3,h+h2_-14,h+h2_-11,'gold');b.put(x+1,x+3,y,y+2,h+h2_-11,h+h2_-3,'red2',1);b.ball(x+1.5,y+1,h+h2_-2,2,2,2,'gold',2)
def coalsack(b):
    bigsack(b,92,18,0,1.,'grey','coal');bigsack(b,108,2,0,.9,'sack','coal',0);[b.ball(q,w_,2,3,3,2.4,'coal',1-i%2) for i,(q,w_) in enumerate(((82,-6),(88,-9),(120,-8)))]
def wardrobe(b):
    x0,x1=68,132;bx(b,x0,x1,0,26,6,104,'oak2',7);[b.put(x,x+6,-1,4,0,6,'wood2',0) for x in (x0+2,x1-8)];b.put(x0-3,x1+3,-4,28,104,110,'oak',lambda X,Y,Z:(Z==109)*1-(Z==104)*1);b.put(84,117,-2,2,110,118,'oak',1,lambda X,Y,Z:np.abs(X-100)<=(118-Z)*1.6+3);b.ball(100,-3,113,3,1,3,'mossy',1)
    for x in (x0+4,x0+34):
        b.put(x,x+26,-3,0,26,100,'oak',lambda X,Y,Z:np.where((X==x)|(Z==99),2,np.where((X==x+25)|(Z==26),-2,rt(X//5,Z//13,x))))
        for z0,z1 in ((30,58),(63,95)): b.put(x+4,x+22,-4,-3,z0,z1,'oak2',lambda X,Y,Z:np.where((X==x+4)|(Z==z1-1),-2,np.where((X==x+21)|(Z==z0),2,0)))
    b.ball(97,-5,60,1.6,1.4,1.6,'gold',2);b.ball(102,-5,60,1.6,1.4,1.6,'gold',2);b.put(x0+4,x1-4,-3,0,9,23,'oak',lambda X,Y,Z:(Z==22)*1-(Z==9)*2);[b.ball(q,-4,16,2,1.4,2,'gold',1) for q in (84,116)]
def dresser(b):
    x0,x1=67,133;bx(b,x0,x1,0,26,5,42,'oak2',7);b.put(x0-2,x1+2,-3,28,42,46,'oak',lambda X,Y,Z:(Z==45)*1-(Z==42)*1);[b.put(x,x+5,-1,4,0,5,'wood2',0) for x in (x0+1,x1-6)]
    for x in (x0+3,x0+34):
        for z in (8,25): b.put(x,x+29,-2,0,z,z+14,'oak',lambda X,Y,Z:np.where((X==x)|(Z==z+13),2,np.where((X==x+28)|(Z==z),-2,0)));b.put(x+11,x+18,-4,-2,z+6,z+8,'gold',1)
    z=46;bx(b,76,120,4,24,z,z+30,'red3');b.put(80,106,2,5,z+4,z+26,'cream',0);b.put(82,104,1,3,z+6,z+24,'screenb',lambda X,Y,Z:((X-Z)%17<4)*1+(Z>z+20)*1);[b.ball(113,3,z+q,2.4,1.4,2.4,'gold',1) for q in (20,12)];b.put(110,117,3,4,z+4,z+8,'dark',lambda X,Y,Z:(Z%2)*2);[tube(b,(98,14,z+30),(98+q,14,z+43),.7,'steel',1) for q in (-9,9)];pot(b,127,12,z,4,6,'teal2','pink',5,6,seed=9)
def bigbed(b):
    x0,x1=66,134;bx(b,x0,x1,0,84,6,14,'oak2');bx(b,x0-2,x1+2,-4,0,0,24,'oak',9);b.put(x0+2,x1-2,-1,84,12,24,'cloud',lambda X,Y,Z:(Z==23)*1);bx(b,x0-2,x1+2,84,89,0,56,'oak',9);b.put(76,125,82,85,56,64,'oak',1,lambda X,Y,Z:np.abs(X-100)<=(64-Z)*2.6+4);b.ball(100,82,47,6,1.4,6,'mossy',0,lambda X,Y,Z:(X<99)*1)
    q=lambda X,Y:((np.abs((X-x0)%17-8)+np.abs((Y+40)%22-11)*.8)<5);b.put(x0,x1,-3,54,14,27,lambda X,Y,Z:np.where(q(X,Y)&(Z>24),M['cream'],np.where(((X-x0)//17+(Y+40)//22)%2==0,M['mossy'],M['mossy2'])),lambda X,Y,Z:(Z==26)*1-(Z<17)*1-(((X-x0)%17==0)|((Y+40)%22==0))*1);b.put(x0,x1,47,56,24,29,'cream',lambda X,Y,Z:(Z==28)*1)
    for x,m in ((83,'cloud'),(117,'cloud')): b.ball(x,68,28,14,8,5,m,0,lambda X,Y,Z:(X<x-3)*1-(X>x+8)*1)
def ftable(b):
    x0,x1=68,132;[bx(b,x,x+5,y,y+5,0,24,'oak2') for x in (x0+2,x1-7) for y in (0,24)];bx(b,x0,x1,-2,31,24,28,'oak',7);b.put(86,114,-3,32,28,29,lambda X,Y,Z:np.where(((X-86)%28<3)|((X-86)%28>24),M['cream'],M['mossy']),lambda X,Y,Z:((X+Y)%5==0)*1);b.put(86,114,-4,-2,16,29,lambda X,Y,Z:np.where((X<89)|(X>110)|(Z<19),M['cream'],M['mossy']),0)
    z=29;b.cyl(100,14,z,z+6,11,'oak2',lambda X,Y,Z:(X<96)*1,lambda t:7+4*t);[b.ball(x,y,z+h,4,4,4,m,0,round_(m,x,z+h,4)) if m!='banana' else tube(b,(x-6,y,z+h),(x+5,y-2,z+h+2),2,'banana',1) for x,y,h,m in ((94,16,8,'red'),(105,17,8,'orange'),(99,10,8,'melon'),(100,16,13,'banana'))]
def chair(b,m='mossy'):
    [bx(b,x,x+4,y,y+4,0,18,'oak2') for x in (88,108) for y in (0,18)];bx(b,87,113,-1,22,17,20,'oak');b.put(89,111,0,20,20,23,m,lambda X,Y,Z:(Z==22)*1);[bx(b,x,x+4,19,23,20,50,'oak') for x in (87,109)];[bx(b,90,110,20,22,z,z+4,'oak') for z in (28,36)];bx(b,87,113,19,23,44,51,'oak')
def sofa(b,m='mossy',m2='mossy2'):
    x0,x1=52,148;b.put(x0+8,x1-8,0,26,5,20,m2,lambda X,Y,Z:(Z<7)*-1);b.put(x0+4,x1-4,20,34,5,50,m,lambda X,Y,Z:(Z>47)*1-(X==100)*2-((np.abs(X-76)<1)|(np.abs(X-124)<1))*(Z==36)*3,lambda X,Y,Z:~(((X<x0+7)|(X>x1-8))&(Z>47)))
    for x in (x0+13,101): b.put(x,x+34,-3,22,18,27,m,lambda X,Y,Z:(Z==26)*1+(X<x+2)*1-(X>x+31)*1-(Z<20)*1,lambda X,Y,Z:~(((X==x)|(X==x+33))&(Z>25)))
    for x in (x0,x1-14): b.put(x,x+14,-5,32,5,36,m,lambda X,Y,Z:(X<x+3)*1-(X>x+10)*1+(Z>33)*1,lambda X,Y,Z:~(((X==x)|(X==x+13))&(Z>34)))
    [b.put(x,x+5,-3,2,0,5,'oak2',0) for x in (x0+2,x1-7)];b.put(74,92,8,18,27,43,'sun',lambda X,Y,Z:(X<76)*1-((X+Z)%7==0)*1,lambda X,Y,Z:~(((X==74)|(X==91))&((Z>41)|(Z<28))));b.ball(126,14,32,7,4,7,'cream',0,lambda X,Y,Z:((X+Z)%5==0)*-1)
def timber(b):   # planks stood against the wall, and a toolbox
    for i,(x,h,m) in enumerate(((80,78,'oak'),(87,88,'pale'),(95,72,'honey'),(103,84,'oak2'),(110,66,'pale'))): b.hf(x,x+7,8,24,lambda X,Y:(h-(24-Y)*.0,M[m],(X==x)*1-(X==x+6)*1-(h2(X,Y,3)<.0),(np.abs(Y-(10+i%2*3))<2.6)),h+1);b.put(x,x+7,8+i%2*3,13+i%2*3,h-2,h,'logend',1)
    bx(b,82,118,-8,6,0,14,'red3');b.put(82,118,-9,-8,8,10,'coal',0);b.put(96,104,-10,-8,7,12,'gold',1);[bx(b,x,x+2,-2,0,14,20,'steel') for x in (92,106)];bx(b,92,108,-2,0,20,22,'steel')
def pot2(m,m2): 
    def f(b): bigpot(b);z=b.m==M['clay'];b.m[z]=M[m]
    return f
# ---- walls, each with what hangs on it
def frame_wall(b,W,Z1,upper,lower,zl,post=(),wood='wood',rail='white',beamm=None,lace=None):
    x1=W-60;b.wall(0,x1,10,zl,Z1,upper,6)
    if lower: b.wall(0,x1,9,0,zl,lower,6);b.put(0,x1,5,10,zl-2,zl+3,rail,lambda X,Y,Z:(Z==zl+2)*1-(Z==zl-2)*1)
    b.put(0,x1,5,10,0,6,wood,lambda X,Y,Z:(Z==5)*1-1);b.put(-16,x1+16,3,16,Z1-2,Z1+8,beamm or wood,lambda X,Y,Z:(Z>=Z1+6)*1-(Z<Z1)*1-(h2(X//7,Z//3,4)<.12)*1)
    if lace: b.put(0,x1,2,4,Z1-7,Z1-2,lace,0,lambda X,Y,Z:np.abs(X%10-5)<=(Z-Z1+8))
    for x in post: b.put(x,x+8,3,14,0,Z1,beamm or wood,lambda X,Y,Z:(X<x+2)*1-(X>x+5)*1-(h2(X//2,Z//11,2)<.1)*1);b.put(x-2,x+10,2,14,Z1-12,Z1-2,beamm or wood,lambda X,Y,Z:(Z==Z1-3)*1-1)
def win(b,a,z0=52,z1=106,w=58,cur='aqua2',rod='gold',box=0):
    c=a+w;b.put(a-4,c+4,5,11,z0-4,z1+4,'white',lambda X,Y,Z:(Z>=z1)*1-(X>=c)*1);b.dig(a,c,3,16,z0,z1)
    def out(X,Y,Z):
        h=z0+16+4*np.sin((X-a)/7.)+3*np.sin((X-a)/3.1);cl=((X-a-18)/11.)**2+((Z-z1+13)/5.)**2<1;cl|=((X-a-28)/9.)**2+((Z-z1+15)/4.)**2<1
        if room2N[0]: mo=((X-a-39)/5.)**2+((Z-z1+17)/5.)**2<1;st=h2(X//2,Z//2,17)<.03;return np.where(Z<h-7,M['nleaf'],np.where(Z<h,M['nhill'],np.where(mo,M['moon'],np.where(st,M['star'],M['nsky']))))
        return np.where(Z<h-7,M['leaf'],np.where(Z<h,M['hill'],np.where(cl,M['cloud'],M['sky'])))
    b.put(a,c,13,15,z0,z1,out,lambda X,Y,Z:(((X-a)*1.0+(Z-z0)*.9)%34<6)*1+(Z<z0+9)*((X+Z)%3==0)*-1);b.put(a,c,8,12,z0,z1,'white',0,lambda X,Y,Z:(np.abs(X-(a+c)/2+.5)<1.6)|(np.abs(Z-(z0+z1)/2)<1.6))
    for s,q0,q1 in ((0,a-10,a+13),(1,c-13,c+10)):
        b.put(q0,q1,3,7,z0-2,z1+3,cur,lambda X,Y,Z:np.array([1,2,0,-1,-1])[(X-q0)%5]-(Z<z0+1)*1,lambda X,Y,Z,s=s,q0=q0,q1=q1:(((X-q0) if s==0 else (q1-1-X))<9+((Z-z0-14)/40.)**2*16*(Z>z0+14)+(z0+14-Z)*.32*(Z<=z0+14)));b.put(q0 if s==0 else q1-11,q0+11 if s==0 else q1,2,4,z0+12,z0+16,'gold',lambda X,Y,Z:(Z==z0+15)*1)
    b.put(a-15,c+15,3,6,z1+4,z1+7,rod,lambda X,Y,Z:(Z==z1+6)*1)
    for i in range(9): b.put(a-12,c+12,1,3,z1+2-i,z1+3-i,cur,lambda X,Y,Z:(X%6<3)*1-(i>6)*1,lambda X,Y,Z,i=i:np.abs((X-a+12)%12-5.5)<=[6,6,6,6,6,5,4,3,1.6][i])
    b.put(a-7,c+7,-3,9,z0-8,z0-4,'white',lambda X,Y,Z:(Z==z0-5)*1-(Z==z0-8)*1);pot(b,a+16,2,z0-4,5,8,'clay','pink',6,7,seed=3);pot(b,a+42,2,z0-4,5,8,'teal2',None,6,9,seed=8,spike=7)
room2N=[0]
def picture(b,x,z,w,h,img,fr='gold',at=7):
    bx(b,x-3,x+w+3,at,at+3,z-3,z+h+3,fr);b.put(x,x+w,at-1,at+1,z,z+h,lambda X,Y,Z:img(X-x,Z-z,w,h),0)
def im_sun(u,v,w,h): d=(u-w/2)**2+(v-h*.45)**2;return np.where(v<h*.38,np.where((u+v*3)%7<2,M['sun'],M['orange']),np.where(d<36,M['cream'],np.where(v>h*.72,M['pink'],M['banana'])))
def im_palm(u,v,w,h): t=np.abs(u-w*.5-np.sin(v*.14)*2)<1.4;q=np.hypot(u-w*.5-2,(v-h*.66)*1.2);a=np.arctan2(v-h*.66,u-w*.5-2);return np.where((q<w*.36)&((np.abs(np.sin(a*3))>.55)|(q<3)),M['leaf'],np.where(t&(v<h*.66)&(v>3),M['choc'],np.where(v<5,M['honey'],np.where(v<h*.3,M['aqua'],M['cream']))))
def im_moon(u,v,w,h): return np.where((u-w*.62)**2+(v-h*.68)**2<20,M['cream'],np.where(np.abs(u-w*.3)<=(v<h*.62)*(1+(v//4%3)),M['mossy2'],np.where(h2(u,v,5)<.03,M['cloud'],np.where(v<h*.22,M['mossy2'],M['nsky']))))
def im_fish(u,v,w,h): f=((u-w*.48)/(w*.30))**2+((v-h*.5)/(h*.17))**2<1;ta=(u>w*.72)&(u<w*.88)&(np.abs(v-h*.5)<(u-w*.70));return np.where((np.abs(u-w*.32)<1.2)&(np.abs(v-h*.54)<1.2),M['ink'],np.where(f|ta,np.where(u//4%2==0,M['orange'],M['cream']),np.where((v//5+u//9)%2==0,M['aqua'],M['aqua2'])))
def banner(b,x,m='viol',m2='viol2',z1=116,h=62,sym=0):
    b.put(x-3,x+29,3,6,z1,z1+3,'gold',lambda X,Y,Z:(Z==z1+2)*1);[b.ball(q,4,z1+1.5,2,2,2,'gold',1) for q in (x-4,x+29)]
    b.put(x,x+26,4,6,z1-h,z1,lambda X,Y,Z:np.where((X<x+3)|(X>x+22),M['gold'],M[m]),lambda X,Y,Z:((X-x)//5%2)*-1+(Z>z1-6)*1,lambda X,Y,Z:Z-(z1-h)>=(12.5-np.abs(X-x-12.5))*.75);cz=z1-26;D=lambda X,Z:np.hypot(X-x-12.5,Z-cz)
    b.put(x+4,x+22,3,4,cz-10,cz+11,'gold',lambda X,Y,Z:(X<x+12)*1,(lambda X,Y,Z:(D(X,Z)<8.4)&(D(X,Z)>5)|(D(X,Z)<2.4)) if sym==0 else (lambda X,Y,Z:np.abs(X-x-12.5)+np.abs(Z-cz)<8))
def toolrack(b,x,z=62,w=76):
    bx(b,x,x+w,7,10,z,z+42,'oak2',9);b.put(x+2,x+w-2,5,7,z+30,z+34,'oak',lambda X,Y,Z:(Z==z+33)*1)
    k=w/5.
    for i in range(5):
        q=round(x+k*(i+.5));bot=z+[8,6,10,6,8][i];b.put(q-1,q+2,3,5,bot,z+36,['honey','red3','honey','honey','aqua2'][i],lambda X,Y,Z:(X==q-1)*1-(X==q+1)*1)
        if i==0: b.put(q-6,q+7,2,6,z+30,z+37,'steel',lambda X,Y,Z:(X<q-2)*1)
        if i==1: b.put(q-7,q+1,2,6,z+26,z+38,'steel',lambda X,Y,Z:(X<q-4)*2,lambda X,Y,Z:np.abs(Z-z-32)<=3+(q-X)*.5)
        if i==2: b.put(q-6,q+7,3,5,z+28,z+38,'steel',1,lambda X,Y,Z:(np.abs(np.hypot(X-q,Z-z-27)-9)<1.8))
        if i==3: b.put(q-4,q+5,2,4,z+6,z+26,'steel',lambda X,Y,Z:(X<q)*1,lambda X,Y,Z:np.abs(X-q)<=2+(Z-z-6)*.12)
        if i==4: b.put(q-3,q+4,2,5,z+4,z+12,'steel',1);b.put(q-1,q+2,2,4,z+12,z+24,'steel',1)
def swords(b,x,z,m='red3'):
    c=x+15;[tube(b,(c-s*15,6,z-13),(c+s*13,6,z+20),1.7,'steel',lambda X,Y,Z:0 if 0 else 1) for s in (-1,1)];[b.put(round(c-s*13)-3,round(c-s*13)+4,4,8,z-12,z-9,'gold',1) for s in (-1,1)]
    b.put(x+3,x+28,3,6,z-12,z+16,lambda X,Y,Z:np.where((X-c)*(1 if 1 else 0)>=0,M[m],M['cream']),lambda X,Y,Z:(X<c-7)*1-(X>c+7)*1,lambda X,Y,Z:np.abs(X-c)<=np.minimum(11,(Z-z+13)*.95));b.put(x+2,x+29,4,7,z-14,z+18,'gold',1,lambda X,Y,Z:np.abs(X-c)<=np.minimum(12.5,(Z-z+15)*.95));b.ball(c,3,z+3,3.4,1.4,3.4,'gold',2)
def chalkboard(b,x,z,w,h,rows,ox=5,oz=5):
    bx(b,x-3,x+w+3,6,9,z-3,z+h+3,'oak');b.put(x,x+w,5,7,z,z+h,'board',lambda X,Y,Z:rt(X//9,Z//5,4)*1);pic(b,x+ox,5,z+oz,rows,0)
CHALK=['h...h.hhhh.h...h.h...h','hh.hh.h....hh..h.h...h','h.h.h.hhh..h.h.h.h...h','h...h.h....h..hh.h...h','h...h.hhhh.h...h..hhh.','......................','..u..u..u.............','...u..u..u....yyyyyyyy','..u..u..u.............','..............iiiiii..','hhhhhhhhhhhh..........','.rrrrrrrrrr...aaaaaaa.','.rrryrryrrr...........','..rrrrrrrr....ooooo...','....rrrr..............','..hhhhhhhh....yyyyyyy.']
def bunches(b,x,z,n=5,ms=('leaf','purple','leaf2','sun','leaf')):
    b.put(x-3,x+n*13+2,4,7,z,z+3,'wood2',lambda X,Y,Z:(Z==z+2)*1)
    for i in range(n): q=x+5+i*13;b.put(q,q+1,4,5,z-7,z,'rope',0);b.put(q-5,q+6,3,8,z-24,z-6,ms[i%5],lambda X,Y,Z:((X+Z)%4==0)*-1+(X<q)*1,lambda X,Y,Z:np.abs(X-q)<=1.4+(z-6-Z)*.28+((Z%3)==0)*.6);b.put(q-2,q+3,2,5,z-10,z-7,'red',1)
def w_clinic(b):
    til=lambda X,Z:(np.where((X%14==0)|(Z%11==0),M['aqua'],M['cloud']),np.where((X%14==0)|(Z%11==0),1,rt(X//14,Z//11,6)*.6+((X%14==1)|(Z%11==10))*0),~((X%14==0)|(Z%11==0)))
    frame_wall(b,480,124,lambda X,Z:(M['cream2'],(Z>112)*-1+((X//22)%2)*0,np.ones(np.broadcast(X,Z).shape,bool)),til,56,(0,412),wood='wood',rail='aqua2',lace='aqua');win(b,186,62,108,58,'aqua2')
    bunches(b,270,112,6)
    # an eye chart, and a drawing of a leaf
    picture(b,128,68,30,38,lambda u,v,w,h:M['cloud'],'oak');[pic(b,128+q,5,69+z,r_,0,dict(n='ink')) for q,z,r_ in ((9,25,['nnnnnnnnnn','nn........','nnnnnnnn..','nn........','nnnnnnnnnn']),(6,16,['nnnnn..nnnnn','n......n...n','nnn....n...n','n......n...n','nnnnn..nnnnn'][:4]),(5,9,['nn.nn.nn.nn.nn','.n.n..nn..n.nn']),(5,4,['n.n.n.n.n.n.n']))]
def w_museum(b):
    up=lambda X,Z:(lambda k:(np.where(k,M['honey'],M['cream2']),np.where(k,1,(Z>112)*-1),np.ones(np.broadcast(X,Z).shape,bool)))((np.abs((X+(Z//20%2)*13)%26-13)+np.abs(Z%20-10))<2)
    def dado(X,Z): u=X%46;e=(u>5)&(u<41)&(Z>10)&(Z<40);i=(u>7)&(u<39)&(Z>12)&(Z<38);return M['plum'],np.where(e&~i,np.where((u<8)|(Z>37),-2,2),np.where(i,0,rt(X//46,0,3)*0-(u==0)*2)),~(u==0)
    frame_wall(b,608,124,up,dado,46,(0,540),wood='wood2',rail='gold',lace='gold');[banner(b,x) for x in (22,261,500)]
    for x,f in ((142,im_sun),(204,im_fish),(312,im_moon),(374,im_palm)): picture(b,x,66,32,40,f);b.put(x+8,x+24,5,7,56,60,'gold',1)
def w_cafe(b):
    def bam(X,Z): u=X%11;n=(Z+(h2(X//11,3,5)*60).astype(int))%47;return np.where(h2(X//11,1,4)<.3,M['bam2'],M['bam']),np.where(u==0,-3,np.where(n==0,-2,np.where(n==1,2,(u<4)*1-(u>8)*1))),~((u==0))
    frame_wall(b,544,124,bam,None,0,(0,476),wood='oak2',rail='honey',lace='cloth2');chalkboard(b,206,62,66,44,[''.join(c*2 for c in r) for r in CHALK for _ in (0,1)],11,6);pic(b,212,5,68,['h','.','h','.','h'],0) if 0 else None
    picture(b,388,66,34,42,im_palm,'red3');b.put(196,204,3,6,108,112,'wood2',1);[b.ball(200+(i%2)*4-2,4,104-i*4,2.2,2,2.6,'red',1-(i%3==0)*1) for i in range(9)]
    # pans above the stove
    b.put(8,132,2,5,112,115,'steel',1);[ (b.put(x,x+2,2,4,100,112,'steel',0),b.put(x-8,x+10,2,5,82,101,m,lambda X,Y,Z:(X<x-2)*1-(X>x+5)*1,lambda X,Y,Z,x=x:(X-x-.5)**2+(Z-91)**2<72)) for x,m in ((22,'coal'),(48,'gold'),(74,'coal'))]
    # paper flags
    [b.put(290+i*11,299+i*11,2,4,96-abs(i-4)*-1,110,['red3','sun','aqua','leaf'][i%4],lambda X,Y,Z:1,lambda X,Y,Z,i=i:np.abs(X-294-i*11)<=(Z-96)*.42) for i in range(0)]
def w_smith(b):
    frame_wall(b,480,124,stones('grey',10,18,3,'grey2'),None,0,(0,412),wood='wood2',rail='steel');toolrack(b,128,62,72);swords(b,316,84);swords(b,372,84,'aqua2')
    # horseshoes for luck
    for x in (216,): b.put(x-9,x+10,4,8,78,104,'steel',lambda X,Y,Z:(X<x)*1-((Z%5==2)&(np.abs(np.abs(X-x)-7)<1))*3,lambda X,Y,Z:np.where(Z>=93,np.abs(np.hypot(X-x,Z-93)-7)<1.9,np.abs(np.abs(X-x)-7+(93-Z)*.12)<1.9))
def w_carp(b):
    frame_wall(b,544,124,planks('sun',9,sd=5) if 0 else planks('honey',9,sd=5),None,0,(0,476),wood='oak2',rail='oak',lace='mossy');toolrack(b,128,60,74);win(b,234,58,108,58,'mossy')
    picture(b,452,82,18,24,im_sun,'oak');b.put(10,20,4,6,60,110,'oak2',0) if 0 else None
def r_goods(items,**k): return lambda b:shelf2(b,items,**k)
def c_clinic(b,z): till(b,40,z,'aqua','aqua2');book(b,84,-2,z,'aqua2');bell(b,124,2,z);jar_(b,137,14,z,'cloud','gold',5,14,'red');[b.ball(135+i*2,14,z+18+i%2,1.6,1.6,1.6,['red','sun','leaf'][i%3],1) for i in range(3)];pot(b,154,12,z,6,8,'cloud','pink',7,9,seed=5)
def c_museum(b,z): till(b,56,z,'viol','viol2');book(b,96,-2,z,'viol2','gold');b.put(133,145,6,14,z,z+16,'gold',lambda X,Y,Z:(X<135)*1);pic(b,136,6,z+3,['..W..','.WWW.','..W..','..W..','.WWW.','..W..','.W.W.','.W.W.'],0)
def c_cafe(b,z):
    till(b,24,z,'red3','red2');[b.cyl(x,0,z,z+7,4,m,lambda X,Y,Z,x=x:(X<x)*1) and b.cyl(x,0,z+5,z+6,3.4,'choc',0) for x,m in ((68,'cloud'),(80,'red3'))];bell(b,118,0,z)
    b.cyl(136,12,z,z+3,4,'steel',1);b.cyl(136,12,z+3,z+5,13,'cream2',1);plate(b,136,12,z+4,8,'cake');b.cyl(158,14,z,z+15,5,'steel',lambda X,Y,Z:(X<156)*2-(X>161)*1,lambda t:5.6-1.6*t);tube(b,(163,14,z+5),(170,13,z+13),1.3,'steel',1);b.ball(158,14,z+16,2,2,2,'red3',1);pot(b,172,4,z,5,7,'clay','orange',6,7,seed=2)
def c_smith(b,z):
    till(b,28,z,'orange2','red2');b.put(74,112,2,8,z+1,z+3,'steel',lambda X,Y,Z:(Y<5)*1,lambda X,Y,Z:np.abs(Y-4.5)<=np.minimum(2.6,(112-X)*.3));b.put(70,74,-1,10,z+1,z+4,'gold',1);b.put(60,70,3,6,z+1,z+4,'red2',1);book(b,118,-3,z,'coal');bell(b,158,2,z);[bx(b,150+i*8,157+i*8,14,22,z,z+5,'gold') for i in range(3)];bx(b,154,161,14,22,z+5,z+10,'gold')
def c_carp(b,z):
    till(b,28,z,'mossy','mossy2');book(b,78,-2,z,'mossy2')
    # a little toy boat he is carving
    b.put(118,146,6,16,z,z+7,'oak',lambda X,Y,Z:(Z==z+6)*1-(Z%3==0)*1,lambda X,Y,Z:np.abs(X-131.5)<=9+(Z-z)*.8);b.put(131,133,10,12,z+7,z+28,'honey',1);b.put(133,145,10,12,z+9,z+26,'cloud',lambda X,Y,Z:(Z%6==0)*-1+1,lambda X,Y,Z:X-133<=(z+27-Z)*.7);b.put(133,137,10,12,z+26,z+29,'red',1);[b.ball(120+i*7,-2+i%2*3,z+1,3,2,1.4,'honey',1+i%2) for i in range(4)];pot(b,164,12,z,6,8,'clay',None,7,10,seed=4,spike=8)
def top_med(b,x,H): jar(b,x+13,6,H,8,16,'cloud','aqua2');jar(b,x+31,6,H,7,13,'aqua','white');pot(b,x+50,6,H,6,8,'clay',None,7,10,seed=2,spike=7)
def top_caf(b,x,H): basket(b,x+14,6,H,9,'orange',3,9);jar(b,x+33,6,H,7,14,'red3','white');bananas(b,x+50,4,H+9,4) if 0 else jar(b,x+50,6,H,6,12,'sun','white')
def top_smi(b,x,H): crate(b,x+4,0,H,26,12,11,'wood','coal' if 0 else None);E_gem(b,x+46,6,H,'aqua','sea')
R2={'c_wall':(w_clinic,480),'c_cot':(cot,0),'c_screen':(screen,0),'c_shelf':(r_goods([meds,meds2,meds3],sd=2,top=top_med,body='pale',back='aqua2',lip='cream',edge='white',a='cloud',c='aqua2'),0),'c_desk':(desk,0),'c_counter':(lambda b:counter2(b,36,164,'aqua2','cream2','cream','cream2','pale',1,c_clinic),0),'c_pot':(pot2('cream2',''),0),'c_bench':(cbench,0),'c_case':(lambda b:glasscase(b,E_med,'pale','aqua2','cloud'),0),
 'm_wall':(w_museum,608),'m_pillar':(pillar,0),'m_counter':(lambda b:counter2(b,52,148,'viol','oak2','wood2','oak','wood2',0,c_museum),0),'m_globe':(globe,0),'m_clock':(gclock,0),**{'m_case%d'%i:((lambda e,c:lambda b:glasscase(b,e,'wood2','gold',c))(e,c),0) for i,(e,c) in enumerate(((E_fossil,'viol'),(E_gem,'cream'),(E_mask,'viol2'),(E_shell,'aqua2'),(E_vase,'red2'),(E_coins,'viol'),(E_skull,'red2'),(E_crown,'viol2')))},'m_bench':(lambda b:cbench(b,'viol'),0),'m_pot':(pot2('viol',''),0),
 'k_wall':(w_cafe,544),'k_stove1':(lambda b:stove(b,0),0),'k_stove2':(lambda b:stove(b,1),0),'k_fridge':(fridge,0),'k_shelf':(r_goods([dish(('rice','cake','noodle')),dish(('roti','curry','rice')),cups],sd=4,top=top_caf,a='cloth',c='orange2'),0),'k_lamp':(flamp,0),'k_counter':(lambda b:counter2(b,20,180,'orange2','bam','oak2','honey','oak2',0,c_cafe),0),**{'k_table%d'%i:((lambda i,c:lambda b:round_table(b,i,c))(i,c),0) for i,c in enumerate(('orange2','cloth2','aqua'))},'k_stool':(rstool,0),'k_pot':(pot2('red3',''),0),
 's_wall':(w_smith,480),'s_forge':(forge,0),'s_shelf':(r_goods([ingots('gold','steel','orange2'),ores,ingots('steel','coal','gold')],sd=6,top=top_smi,body='wood2',back='dark',a='orange2',c='red2'),0),'s_crates':(lambda b:(crate(b,79,2,0,42,24,20,'wood',None),crate(b,86,6,22,30,18,16,'pale','coco',3)),0),'s_anvil':(anvil,0),'s_counter':(lambda b:counter2(b,20,180,'red3','oak2','wood2','oak','wood2',0,c_smith),0),'s_barrel':(qbarrel,0),'s_barrel2':(lambda b:qbarrel(b,1),0),'s_bench':(workbench,0),'s_sacks':(coalsack,0),
 'w_wall':(w_carp,544),'w_bench':(lambda b:workbench(b,1),0),'w_robe':(wardrobe,0),'w_dresser':(dresser,0),'w_counter':(lambda b:counter2(b,20,180,'mossy','honey','oak','pale','oak2',0,c_carp),0),'w_timber':(timber,0),'w_bed':(bigbed,0),'w_table':(ftable,0),'w_chair':(chair,0),'w_sofa':(sofa,0),'w_lamp':(lambda b:flamp(b,'shadeg'),0),'w_clock':(lambda b:gclock(b,'oak','oak2'),0)}
def one_(k):
    f,W=R2[k];vx.NX=W+20 if W else 304;ns['NX']=vx.NX;b=B();f(b);n='r_'+k;shoot(b,n,'o/')
    if W and k in('c_wall','w_wall'):
        room2N[0]=1;b=B();f(b);shoot(b,n+'n','o/');room2N[0]=0;A=[np.asarray(Image.open(f'o/{q}.png').convert('RGBA')).copy() for q in (n,n+'n')];m=np.asarray(Image.open(f'o/{n}n_n.png').convert('RGBA')).copy();d=(np.abs(A[0].astype(int)-A[1])>0).any(-1);A[1][~d]=0;m[~d]=0;Image.fromarray(A[1]).save(f'o/r_{k[0]}_night.png');Image.fromarray(m).save(f'o/r_{k[0]}_night_n.png')
    return ''
def one(k):
    try: return one_(k)
    except Exception as e: import traceback;return k+' '+' | '.join(traceback.format_exc().split('\n')[-6:])
if __name__=='__main__':
    from multiprocessing import Pool;ks=sys.argv[1:];ks=[k for k in R2 if not ks or any(k.startswith(q) for q in ks)]
    with Pool(4) as p: print(' '.join(q for q in p.map(one,ks,1) if q) or 'all drawn %d'%len(ks))
