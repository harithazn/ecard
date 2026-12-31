# All the other rooms: every piece of furniture and every wall, with the same blocks as Rosie's store.
# mA/mA2 = the wood of the room, mB/mB2 = its cloth. They are packed as codes and get their colour in the game (src/10z-two-rooms.js)
# python room3.py [names]   ->  o3/x_name.png (picture), _w.png (what glows after dark), .json (feet)
import sys,json,os;import vx,props,room,room2;from room2 import *;from PIL import Image
for n,h in (('mA','cc8844'),('mA2','a4602c'),('mB','d84838'),('mB2','a83430')): M[n]=mat(n,h)
for n,h,k in [('tyre','4a4a5c',{}),('tyre2','6a6a7e',{}),('brass','e0a848',{}),('gob','9ce860',dict(glow=.8,d=.4,l=.5)),('flask1','ff7a9a',dict(glow=.55,d=.4,l=.4)),('flask2','5ad0f0',dict(glow=.55,d=.4,l=.4)),('candle','fff0c8',dict(glow=.5,d=.3)),('flame','ffd860',dict(glow=1.4,d=.3,l=.8)),('slate2','5a7a9a',{}),('sand2','f4dca0',{}),('navy','34508c',{}),('peach','f8b088',{}),('crust','d8903c',{}),('crust2','b86c2c',{}),('dough','f8e0b0',{}),('jade','58b890',{}),('fur','f0a858',{}),('fur2','6a5a5a',{}),('fur3','f4ead8',{})]: M[n]=mat(n,h,**k)
MARK=[M[k] for k in('mA','mA2','mB','mB2')]
_src=props.src.rstrip('\n')+"\n    return dict(sy=sy,xi=xi,mm=mm,idx=idx,ed=ed[:,0],sun=lit,A=A,N=N,pv=pv)\n";_ns=dict(room.ns if hasattr(room,'ns') else props.ns);exec(_src,_ns)
OUT='o3/'
def snap(b,name,mid=100.5,foot=240,H=280):
    _ns['NX']=vx.NX;r=_ns['shoot'](b,'t_'+name,'/tmp/' if 0 else OUT+'raw_',foot,H);a=r['A'].copy();v=np.clip(r['pv'],0,255);gl=(r['N'][...,2]>128)&(a[...,3]>8);c=np.where(gl[...,None],a[...,:3].astype(float),v);g=c.mean(-1,keepdims=True);c=np.clip(g+(c-g)*1.06,0,255);o=a.copy();o[...,:3]=c
    f=.299*(.5+r['sun']*.86)+.587*(.5+r['sun']*.66)+.114*(.66+r['sun']*.42);p=r['idx']+(f-.86)*3.0-np.where(r['ed']>.6,3.6,np.where(r['ed']>.2,1.7,0));code=np.clip(np.round((p+1.5)/8.7*23),0,23).astype(int)
    for i,m in enumerate(MARK): q=r['mm']==m;o[r['sy'][q],r['xi'][q],:3]=np.stack([np.full(q.sum(),i+1),np.full(q.sum(),255),code[q]],-1)
    lum=(a[...,:3]@np.array([.3,.59,.11]))/255.;W=np.array([[196,104,40],[238,150,60],[255,196,96],[255,224,140],[255,244,196]],float);w=np.zeros_like(a);w[...,:3]=W[np.clip((lum*5.4-.6).round(),0,4).astype(int)];w[...,3]=np.where(gl,255,0)
    Image.fromarray(o).save(OUT+'x_'+name+'.png');n=int((w[...,3]>0).sum())
    if n>6: Image.fromarray(w).save(OUT+'x_'+name+'_w.png')
    json.dump(dict(ax=vx.MX+mid,ay=foot),open(OUT+'x_'+name+'.json','w'));return o
def shoot_night(f,name):   # the same window after dark: only what is seen through the glass
    room2.room2N[0]=1;b=B();f(b);n=_ns['shoot'](b,'t_n'+name,OUT+'raw_')['A'];room2.room2N[0]=0;b=B();f(b);d=_ns['shoot'](b,'t_'+name,OUT+'raw_')['A'];q=(np.abs(d.astype(int)-n)>0).any(-1);n=n.copy();n[~q]=0;Image.fromarray(n).save(OUT+'x_'+name+'night.png');json.dump(dict(ax=vx.MX+100.5,ay=240),open(OUT+'x_'+name+'night.json','w'))
class sw:   # draw an agreed piece with other stuffs
    def __init__(s,**k): s.k=k
    def __enter__(s):
        s.o={a:M[a] for a in s.k}
        for a,b in s.k.items(): M[a]=M[b]
    def __exit__(s,*a): M.update(s.o)
WOOD=dict(oak='mA',oak2='mA2',mossy='mB',mossy2='mB2')
def on(f,*a,**k):
    q={**WOOD,**k}
    def g(b):
        with sw(**q): f(b,*a)
    return g
X3={}
def add(*names):
    def d(f):
        for n in names: X3[n]=f
        return f
    return d
RD=lambda x,z,r:(lambda X,Y,Z:(X-x)**2+(Z-z)**2<=(r+.3)**2)
def legs(b,x0,x1,y0,y1,h,m='mA2',w=5): [bx(b,x,x+w,y,y+w,0,h,m) for x in (x0,x1-w) for y in (y0,y1-w)]
def top(b,x0,x1,y0,y1,z0,z1,m='mA',g=7): b.put(x0,x1,y0,y1,z0,z1,m,lambda X,Y,Z:(Z==z1-1)*1-(Z==z0)*1+(X==x0)*1-(X>=x1-1)*1-(vn((X+90)/21.,(Y+60)/3.,4)>.70)*1)
def cush(b,x0,x1,y0,y1,z0,z1,m='mB'): b.put(x0,x1,y0,y1,z0,z1,m,lambda X,Y,Z:(Z==z1-1)*1+(X<x0+2)*1-(X>x1-3)*1-(Z==z0)*1-(((X-x0)%9==4)&((Y-y0)%9==4)&(Z==z1-1))*3,lambda X,Y,Z:~((((X==x0)|(X==x1-1))&((Z==z1-1)|(Z==z0)|(Y==y0)|(Y==y1-1)))|(((Y==y0)|(Y==y1-1))&(Z==z1-1))))
def books(b,x0,x1,y,z,h=20,sd=1,ms=('red3','teal','sun','mossy','viol','cream','navy','orange2')):
    R=np.random.default_rng(sd);x=x0
    while x<x1-3:
        w=int(R.integers(3,6));k=h-int(R.integers(0,6));m=ms[int(R.integers(0,len(ms)))]
        if R.random()<.12: x+=w;continue
        w=min(w,x1-x);b.put(x,x+w,y,y+9,z,z+k,m,lambda X,Y,Z:(X==x)*1-(X==x+w-1)*1+(Z==z+k-1)*1);b.put(x,x+w,y-1,y,z+k-6,z+k-4,'gold' if m!='sun' else 'red3',1);x+=w
def candle(b,x,y,z,h=9,r=2): b.cyl(x,y,z,z+h,r,'candle',lambda X,Y,Z:(X<x)*1);b.ball(x,y,z+h+2.5,1.4,1.4,2.6,'flame',lambda X,Y,Z:0) if 0 else b.ball(x,y,z+h+2,1.3,1.3,2.8,'flame',1)
def loaf(b,x,y,z,k=0):
    if k==0: b.ball(x,y,z+3,8,5,5,'crust',0,lambda X,Y,Z:(Z>z+5)*1-((X-x+Z)%5==0)*2+(X<x-3)*1)
    elif k==1: b.ball(x,y,z+3,5,5,4.4,'crust',0,lambda X,Y,Z:(Z>z+5)*1+(X<x-2)*1);b.ball(x,y-1,z+7,2.6,2,1,'dough',1)
    elif k==2: [b.ball(x-5+q*2.6,y-abs(q-2)*-1,z+2+(2-abs(q-2)),2.4,3,2.6,'crust' if q%2 else 'crust2',1) for q in range(5)]
    elif k==3: b.cyl(x,y,z,z+4,5,'crust',lambda X,Y,Z:(X<x)*1);b.cyl(x,y,z+3,z+5,4,'blush',1);b.ball(x,y,z+6,1.5,1.5,1.5,'red',2)
    elif k==4: b.cyl(x,y,z,z+7,6,'cream2',lambda X,Y,Z:(X<x)*1-((Z-z)==3)*3);b.cyl(x,y,z+7,z+9,6,'blush',1);[b.ball(x+q,y-2+abs(q)//2,z+10,1.3,1.3,1.3,m,2) for q,m in ((-4,'red'),(0,'cream'),(4,'red'))]
def breads(*k): return lambda b,x,y,z:[loaf(b,x+9+i*(56//len(k)),y+5,z,q) for i,q in enumerate(k)]
# ---- pieces already agreed, with the wood and the cloth of the room
X3['bench']=on(cbench,'mossy');X3['sofa']=on(sofa);X3['wardrobe']=on(wardrobe);X3['dresser']=on(dresser);X3['bigbed']=on(bigbed);X3['table']=on(ftable);X3['chair']=on(chair);X3['stool']=on(rstool,'mossy');X3['globe']=on(globe,wood2='mA2');X3['gclock']=on(gclock,'oak','oak2');X3['floorlamp']=on(flamp);X3['screen']=on(screen,honey='mA');X3['desk']=on(desk,pale='mA2',honey='mA',cream2='pale',shadeg='shade')
for i in range(3): X3[f'roundtable{i}']=on(round_table,i,'mossy')
X3['stove0']=on(stove,0);X3['stove1']=on(stove,1);X3['fridge']=on(fridge,sun='mB');X3['barrel0']=on(qbarrel,0,wood='mA2');X3['workbench']=on(workbench,1);X3['workbench1']=on(workbench,0)
@add('barrel1')
def _(b):
    with sw(wood='mA2'): qbarrel(b,0)
    b.cyl(100,14,33,36,15,'mA',lambda X,Y,Z:(X%6==0)*-1+1);b.cyl(100,14,36,38,4,'mA2',1)
X3['planter']=on(lambda b:(bigpot(b),b.m.__setitem__(b.m==M['clay'],M['mB'])));X3['sacks']=lambda b:(bigsack(b,96,18,0,.92,'sack','cloth2'),bigsack(b,108,2,0,.66,'sack','teal',1));X3['sacks1']=lambda b:(bigsack(b,101,14,0,1.,'sack','leaf'),b.put(86,96,-6,0,0,8,'cream',lambda X,Y,Z:(X==86)*1))
X3['crates']=lambda b:(crate(b,84,4,0,32,20,16,'pale',None),crate(b,88,8,17,24,14,13,'honey','orange',3));X3['crates1']=lambda b:(crate(b,84,4,0,32,20,16,'honey',None),bigsack(b,100,14,17,.62,'sack','leaf'))
X3['counter3']=lambda b:0
def cnt(w,stuff,**k):
    def f(b):
        with sw(**WOOD): x0=100-w*16;counter2(b,x0+2,x0+w*32-2,'mB','mA','mA2','pale','mA2',0,lambda b,z:stuff(b,z,x0+2))
    return f
def s_fish(b,z,x): till(b,x+8,z,'mB','mB2');book(b,x+52,-2,z,'mB2');bell(b,x+94,1,z);b.put(x+106,x+148,2,20,z,z+3,'grey2',lambda X,Y,Z:(Z==z+2)*1);[ (b.ball(x+116+i*13,10,z+5,8,3,3,m,0,lambda X,Y,Z:(Z>z+5)*1),b.put(x+123+i*13,x+127+i*13,9,12,z+3,z+8,m,-1)) for i,m in enumerate(('sea','red3'))]
def s_bake(b,z,x):
    till(b,x+8,z,'mB','mB2');bell(b,x+54,1,z);b.cyl(x+82,12,z,z+4,4,'steel',1);b.cyl(x+82,12,z+4,z+6,14,'cream2',1);loaf(b,x+82,12,z+6,4);b.cyl(x+124,10,z,z+2,15,'pale',1);[loaf(b,x+q,w_,z+2+k_,1) for q,w_,k_ in ((117,14,0),(130,14,0),(124,5,0),(124,11,5))];b.cyl(x+162,14,z,z+16,5,'glassy',lambda X,Y,Z:(X<x+160)*2);[b.ball(x+160+i%2*4,12+i%3,z+3+i*2.4,1.6,1.4,1.6,'crust',1) for i in range(5)];b.cyl(x+162,14,z+16,z+18,5,'mB',1)
def s_sew(b,z,x): till(b,x+8,z,'mB','mB2');b.put(x+52,x+104,2,16,z,z+2,'mB',lambda X,Y,Z:((X+Y)%8==0)*2);b.put(x+92,x+106,0,18,z,z+8,'mB',lambda X,Y,Z:(X==x+92)*1+(Z==z+7)*1);tube(b,(x+60,5,z+3),(x+74,11,z+3),.9,'steel',1);tube(b,(x+60,11,z+3),(x+74,5,z+3),.9,'steel',1);b.ball(x+58,4,z+3,2,2,1,'red3',1);b.ball(x+58,12,z+3,2,2,1,'red3',1);[ (b.cyl(x+113,12+i*0-i*7,z,z+8,3,m,lambda X,Y,Z:(Z%2==0)*-1+1)) for i,m in enumerate(('sun','aqua'))]
X3['counter_fish']=cnt(5,s_fish);X3['counter_bake']=cnt(6,s_bake);X3['counter_sew']=cnt(4,s_sew)
# ---- shelves
def shv(items,tp=None,sd=1): return lambda b:shelf2(b,items,sd=sd,top=tp,body='mA2',back='mA2',lip='mA',edge='pale',a='cloth',c='mB')
def t_home(b,x,H): pot(b,x+13,6,H,6,8,'teal2','pink',7,8,seed=3);jar(b,x+32,6,H,6,13,'cream','red3');basket(b,x+50,6,H,8,'orange',2,8)
def t_herb(b,x,H): jar(b,x+12,6,H,7,15,'clay','teal');pot(b,x+31,6,H,6,8,'mossy2',None,7,10,seed=5,spike=8);jar(b,x+50,6,H,7,14,'purple','gold')
def t_sea(b,x,H): basket(b,x+14,6,H,9,'cream',4,9);b.ball(x+33,6,H+7,7,6,7,'jade',0,lambda X,Y,Z:((X+Z)%6==0)*-2+(X<x+31)*1);b.ball(x+51,6,H+5,6,5,5,'red3',0,lambda X,Y,Z:(np.abs(Z-H-5)<1)*3)
def t_bread(b,x,H): basket(b,x+14,6,H,9,'crust',4,9);bag(b,x+27,2,H,'cream','mB',13,16);jar(b,x+51,6,H,7,14,'mB','white')
def bk(sd): return lambda b,x,y,z:books(b,x,x+56,y+2,z,21,sd)
def crock(b,x,y,z): [ (b.put(x+3+i*14,x+15+i*14,y+7,y+9,z,z+14,'cloud',lambda X,Y,Z,i=i:np.where((X-x-9-i*14)**2+(Z-z-7)**2>20,2,0),RD(x+8.5+i*14,z+6.5,6)),b.put(x+7+i*14,x+11+i*14,y+6,y+7,z+5,z+9,'mB',0,RD(x+8.5+i*14,z+6.5,2))) for i in range(4)];[b.cyl(x+9+i*19,y+2,z,z+6,3,m,1) for i,m in enumerate(('mB','aqua','sun'))]
def jars(ms): return lambda b,x,y,z:[jar_(b,x+5+i*11,y+5,z,m,'mA',4,[11,13,10,12,11][i],'cream') for i,m in enumerate(ms)]
def herb1(b,x,y,z): [ (b.cyl(x+9+i*19,y+5,z,z+12,7,'glassy',lambda X,Y,Z,i=i:(X<x+6+i*19)*2),b.ball(x+9+i*19,y+5,z+5,5,5,5,m,0),b.cyl(x+9+i*19,y+5,z+12,z+14,6,'mA',1)) for i,m in enumerate(('leaf','purple','melon'))]
def herb2(b,x,y,z): bottle(b,x+5,y+4,z,'purple','cream','gold',4,14,'purple');E_gem(b,x+22,y+6,z,'aqua','jade');bottle(b,x+39,y+4,z,'leaf','cream','gold',4,14,'leaf2');b.ball(x+50,y+5,z+5,5,4,5,'orange',1)
def herb3(b,x,y,z): crate(b,x+1,y,z,26,10,8,'pale','leaf',4);bag(b,x+31,y,z,'kraft','leaf2',11,14);jar_(b,x+50,y+5,z,'gold','mA',4,12,'cream')
def fish1(b,x,y,z): [ (b.cyl(x+7+i*14,y+5,z,z+10,5,'tin' if 'tin' in M and i%2 else 'steel',lambda X,Y,Z,i=i:(X<x+5+i*14)*2+((Z-z)%5==4)*1),b.ball(x+7+i*14,y+5,z+10,4,3.6,2,m,1)) for i,m in enumerate(('cocoa','leaf2','pink','cocoa'))]
def fish2(b,x,y,z): [ (b.ball(x+6+i*11,y+4,z+5,4,4,5,'red3' if i%2 else 'sun',0,lambda X,Y,Z:(Z>z+6)*1+(Z<z+5)*0),b.put(x+3+i*11,x+10+i*11,y,y+8,z+5,z+7,'cloud',1,lambda X,Y,Z,i=i:(X-x-6-i*11)**2+(Y-y-4)**2<16)) for i in range(5)]
def fish3(b,x,y,z): bx(b,x+2,x+26,y,y+9,z,z+10,'mB');b.put(x+12,x+17,y-1,y,z+4,z+7,'gold',1);b.cyl(x+38,y+5,z,z+9,7,'rope',lambda X,Y,Z:((Z-z)%3==0)*-2+1);b.cyl(x+38,y+5,z+8,z+9,3,'dark');[tube(b,(x+50+i*3,y+2,z+1),(x+50+i*3,y+6,z+15),1,'sun' if i else 'red3',1) for i in range(2)]
def shell1(b,x,y,z): [E_shellet(b,x+10+i*19,y+5,z,m) for i,m in enumerate(('blush','cream','peach'))]
def E_shellet(b,x,y,z,m): b.ball(x,y+1,z+6,8,3,6.4,m,0,lambda X,Y,Z:((X-x)%3==0)*-2+1);b.ball(x,y-1,z+1,4,3,2,m,1)
def shell2(b,x,y,z): [ (b.cyl(x+9,y+5,z,z+12,6,'glassy',lambda X,Y,Z:(X<x+6)*2),[b.ball(x+6+i%3*3,y+3,z+2+i//3*4,1.6,1.4,1.6,['blush','cream','aqua'][i%3],1) for i in range(7)]) ];b.ball(x+29,y+5,z+6,6,4,6,'orange2',0,lambda X,Y,Z:-2*(np.abs(np.arctan2(Z-z-6,X-x-29)*5%6.28-3.1)<.6)+1);tube(b,(x+42,y+4,z+2),(x+52,y+4,z+12),1.6,'pink',1);tube(b,(x+46,y+4,z+5),(x+42,y+4,z+12),1.4,'pink',1);tube(b,(x+50,y+4,z+9),(x+56,y+4,z+8),1.3,'pink',1)
def shell3(b,x,y,z): [ (b.ball(x+9+i*19,y+5,z+4,7,5,4,'grey',0,lambda X,Y,Z,i=i:rt(X//2,Z//2,3)),b.ball(x+9+i*19,y,z+4,3,1.5,2,'cloud',2)) for i in range(3)]
def cloths(b,x,y,z): [b.put(x+3+(i%4)*14,x+15+(i%4)*14,y,y+10,z+i//4*6,z+6+i//4*6,m,lambda X,Y,Z,i=i:((Z-z)%6==5)*1-((Z-z)%6==0)*2+(X==x+3+(i%4)*14)*1) for i,m in enumerate(('red3','aqua','sun','viol','cream','mossy','pink','navy'))]
def toys(b,x,y,z): b.ball(x+8,y+5,z+6,5,4,6,'bear',0,lambda X,Y,Z:(X<x+6)*1);b.ball(x+8,y+4,z+14,4.4,4,4,'bear',1);[b.ball(x+8+q,y+4,z+18,1.6,1.4,1.6,'bear',0) for q in (-3,3)];[bx(b,x+20+i%3*8-(i>2)*-4,x+27+i%3*8-(i>2)*-4,y+2,y+9,z+(i>2)*7,z+7+(i>2)*7,m) for i,m in enumerate(('red3','sun','aqua','mossy','pink'))];b.ball(x+50,y+5,z+5,4.6,4.6,5,'red3',0,lambda X,Y,Z:(X%4<2)*1)
X3['shelf0']=shv([bk(1),bk(5),bk(9)],t_home,1);X3['shelf1']=shv([crock,jars(('red3','sun','leaf','honey','plum')),crock],t_home,3);X3['shelf2']=shv([herb1,herb2,herb3],t_herb,2);X3['shelf3']=shv([toys,bk(12),cloths],t_home,4)
X3['g_herb']=shv([herb3,herb1,herb2],t_herb,5);X3['g_fish']=shv([fish1,fish2,fish3],t_sea,3);X3['g_fish1']=shv([fish2,fish3,fish1],t_sea,6);X3['g_shell']=shv([shell1,shell2,shell3],t_sea,4);X3['g_bread']=shv([breads(0,0,0),breads(1,1,1,1),breads(3,3,4)],t_bread,2);X3['g_bread1']=shv([breads(4,3,3),breads(2,2,2),breads(0,1,1)],t_bread,7)
def narrow(items,sd=1,tp=None):
    def f(b):
        H=92;x0,x1=85,115;b.put(x0,x1,12,15,0,H,'mA2',-2)
        for x in (x0,x1-3): b.put(x,x+3,0,15,0,H,'mA2',lambda X,Y,Z:(X==x)*1-(X==x+2)*1-(h2(X,Z//9,sd)<.1)*1)
        b.put(x0,x1,-1,14,0,6,'mA2',lambda X,Y,Z:(Z==5)*1)
        for k in range(3): z=6+k*28;b.put(x0+3,x1-3,-1,13,z-3 if k else z-1,z,'mA',lambda X,Y,Z:(Z==z-1)*1);items[k](b,x0+4,1,z)
        b.put(x0-2,x1+2,-3,16,H-3,H+1,'mA',lambda X,Y,Z:(Z==H)*1-(Z==H-3)*1);tp and tp(b,x0,H+1)
    return f
nb=lambda sd:(lambda b,x,y,z:books(b,x,x+22,y+2,z,21,sd))
X3['bookcase']=narrow([nb(2),nb(6),nb(11)],1,lambda b,x,H:pot(b,x+15,6,H,6,7,'mB',None,7,9,seed=2,spike=7));X3['bookcase1']=narrow([nb(4),lambda b,x,y,z:(jar_(b,x+5,y+5,z,'aqua','gold',4,12),jar_(b,x+16,y+5,z,'red3','gold',4,10)),nb(8)],2,lambda b,x,H:(b.ball(x+15,6,H+8,7,6,7,'sea',0,lambda X,Y,Z:(vn((X+3)/4.,Z/4.,3)>.55)*2)))
@add('china')
def _(b):
    x0,x1=68,132;bx(b,x0,x1,0,20,0,36,'mA2',7);[b.put(x,x+27,-2,0,5,32,'mA',lambda X,Y,Z:np.where((X==x)|(Z==31),2,np.where((X==x+26)|(Z==5),-2,0))) for x in (x0+4,x0+33)];[b.ball(q,-3,19,1.6,1.4,1.6,'gold',2) for q in (97,103)];top(b,x0-2,x1+2,-3,22,36,40)
    b.put(x0+2,x1-2,14,17,40,104,'mA2',-2);[b.put(x,x+4,4,17,40,104,'mA2',lambda X,Y,Z:(X==x)*1) for x in (x0+2,98,x1-6)]
    for z in (40,62,84): b.put(x0+4,x1-4,5,15,z-2,z,'mA',1) if z>40 else None;[ (b.put(x-6,x+7,11,13,z,z+13,'cloud',lambda X,Y,Z,x=x:np.where((X-x)**2+(Z-z-6)**2>18,1,0),RD(x,z+6,6)),b.put(x-2,x+3,10,11,z+4,z+9,m,0,RD(x,z+6,2))) for x,m in ((82,'mB'),(116,'mB'))];b.cyl(94,9,z,z+7,3,'mB',1);b.cyl(106,9,z,z+6,3,'aqua',1)
    top(b,x0-1,x1+1,1,19,104,109);b.put(82,118,2,8,109,115,'mA',1,lambda X,Y,Z:np.abs(X-99.5)<=(115-Z)*2.6+2)
@add('cabinet')
def _(b):
    x0,x1=68,132;bx(b,x0,x1,0,24,4,64,'mA2',7);top(b,x0-3,x1+3,-3,26,64,69);[b.put(x,x+6,-1,4,0,4,'mA2',-2) for x in (x0+1,x1-7)]
    for x in (x0+3,x0+34):
        b.put(x,x+27,-3,0,8,60,'mA',lambda X,Y,Z:np.where((X==x)|(Z==59),2,np.where((X==x+26)|(Z==8),-2,rt(X//5,Z//13,x))));b.put(x+4,x+23,-4,-3,13,55,'mA2',lambda X,Y,Z:np.where((X==x+4)|(Z==54),-2,np.where((X==x+22)|(Z==13),2,0)));b.put(x+9,x+18,-5,-4,28,41,'mB',lambda X,Y,Z:(X<x+13)*1,lambda X,Y,Z:np.abs(X-x-13)+np.abs(Z-34)<7)
    [b.ball(q,-5,34,1.6,1.4,1.6,'gold',2) for q in (97,103)];basket(b,84,10,69,8,'red',3,8);jar(b,116,11,69,6,13,'cream','mB')
# ---- beds
@add('cot','cot1')
def sbed(b):
    x0,x1=72,128;bx(b,x0,x1,0,76,5,13,'mA2');bx(b,x0-2,x1+2,-4,0,0,22,'mA',9);b.put(x0+1,x1-1,-1,76,11,21,'cloud',lambda X,Y,Z:(Z==20)*1);bx(b,x0-2,x1+2,76,81,0,48,'mA',9);b.put(80,121,75,77,48,55,'mA',1,lambda X,Y,Z:np.abs(X-100)<=(55-Z)*2.6+4)
    b.put(x0-1,x1+1,-2,48,12,24,lambda X,Y,Z:np.where((((X-x0)//11)+((Y+44)//13))%2==0,M['mB'],M['mB2']),lambda X,Y,Z:(Z==23)*1-(Z<14)*1-(((X-x0)%11==0)|((Y+44)%13==0))*1);b.put(x0-1,x1+1,42,50,22,26,'cream',lambda X,Y,Z:(Z==25)*1);b.ball(100,62,25,19,8,5,'cloud',0,lambda X,Y,Z:(X<96)*1-(X>112)*1)
@add('bunk')
def _(b):
    x0,x1=68,132
    for z in (12,62): bx(b,x0,x1,0,60,z-6,z,'mA2');b.put(x0+2,x1-2,0,60,z,z+7,'cloud',lambda X,Y,Z:(Z==z+6)*1);b.put(x0+1,x1-1,-1,40,z+1,z+10,'mB',lambda X,Y,Z:(Z==z+9)*1-((X-x0)%12==0)*1-(Y%13==0)*1);b.put(x0+1,x1-1,36,42,z+8,z+11,'cream',1);b.ball(100,50,z+9,18,7,4,'cloud',0,lambda X,Y,Z:(X<96)*1);bx(b,x0,x1,-3,0,z-8,z+3,'mA',9)
    [bx(b,x,x+6,y,y+6,0,92,'mA') for x in (x0-3,x1-3) for y in (58,-4)];[bx(b,112,126,-6,-3,z,z+3,'mA') for z in (18,30,42,54)];bx(b,110,113,-7,-3,0,70,'mA2');bx(b,126,129,-7,-3,0,70,'mA2')
@add('futon')
def _(b):
    x0,x1=69,131;b.put(x0,x1,-2,74,0,8,'cloud',lambda X,Y,Z:(Z==7)*1-(Z==0)*2,lambda X,Y,Z:~(((X<x0+2)|(X>x1-3))&((Y<0)|(Y>71))));b.put(x0-1,x1+1,-3,48,3,12,'mB',lambda X,Y,Z:(Z==11)*1-(Z<5)*1+((np.abs((X-x0)%20-10)+np.abs((Y+20)%20-10))<4)*2);b.put(x0-1,x1+1,42,50,10,14,'cream',1);b.ball(100,62,12,20,8,5,'cloud',0,lambda X,Y,Z:(X<96)*1)
@add('canopy')
def _(b):
    x0,x1=56,144;bx(b,x0+4,x1-4,0,78,6,16,'mA2');bx(b,x0+2,x1-2,-4,0,0,24,'mA',9);b.put(x0+6,x1-6,-1,78,14,26,'cloud',lambda X,Y,Z:(Z==25)*1);b.put(x0+4,x1-4,-3,50,16,29,lambda X,Y,Z:np.where(((X-x0)//10)%2==0,M['mB'],M['cream2']),lambda X,Y,Z:(Z==28)*1-(Z<19)*1);b.put(x0+4,x1-4,44,53,27,31,'cream',1)
    for x in (82,118): b.ball(x,64,30,15,8,6,'cloud',0,lambda X,Y,Z:(X<x-3)*1-(X>x+8)*1)
    bx(b,x0+2,x1-2,78,83,0,62,'mA',9);[bx(b,x,x+6,y,y+6,0,112,'mA') for x in (x0,x1-6) for y in (76,-5)];b.put(x0-1,x1+1,-6,84,110,114,'mB',lambda X,Y,Z:((X-x0)%12<6)*1)
    for i in range(12): b.put(x0-2,x1+2,-8,-5,113-i,114-i,'mB',lambda X,Y,Z:((X-x0)%12<6)*1-(i>8)*1,lambda X,Y,Z,i=i:np.abs((X-x0+2)%12-5.5)<=[6]*8+[5,4,3,1.6][i-8:i-7] if 0 else np.abs((X-x0+2)%12-5.5)<=(6 if i<8 else [5,4,3,1.6][i-8]))
    for a,c in ((x0-1,x0+15),(x1-15,x1+1)): b.put(a,c,-6,-3,24,102,'mB',lambda X,Y,Z:np.array([1,2,0,-1])[(X-a)%4],lambda X,Y,Z,a=a,c=c:((X-a) if a<100 else (c-1-X))<6+((Z-52)/50.)**2*12*(Z>52)+(52-Z)*.16*(Z<=52));b.put(a+(0 if a<100 else 6),a+(10 if a<100 else 16),-7,-5,50,54,'gold',1)
@add('petbed','petbed1')
def _(b):
    b.cyl(100,14,0,9,16,'rope',lambda X,Y,Z:np.where(((X+Z)//2)%2==0,-1,0)+(Z>6)*1,lambda t:15+1.5*t);b.cyl(100,14,6,9,12,'mB',lambda X,Y,Z:((X+Y)%7==0)*-1+1);b.ball(100,14,8,10,8,2,'mB',1);b.dig(90,111,-4,4,6,10) if 0 else None
