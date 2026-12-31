# the old house and the two bakers, at their true size, into p3/: python bread2.py [names]. A grown-up is 76 dots tall
import sys;import big,props,farm,farm2,things2;from props import *;from things2 import *;from big import *;from vx import *;from big import B,at,ONE,Id
shoot=big.shoot
for n,h,k in [('drape','4a2c74',{}),('drape2','6a46a0',{}),('crust','c8803a',{}),('crust2','9a5a28',{}),('burnt','4a3028',{}),('wax','f4ecd8',{}),('oldbrick','a8583c',{}),('oldbrick2','8a4632',{}),('oldstone','8c8494',{}),('soot','3a2c34',{}),('ember','f2701e',dict(glow=1.2,dark=(170,30,16),light=(255,206,84),d=.7,l=.75)),('emberl','ffd05a',dict(glow=1.4,d=.3,l=.6)),('cart','3f8a9c',{}),('cart2','2c6c80',{}),('cream2','fbeccb',{}),('steel','a8b4c4',{})]:
    if n not in M: M[n]=mat(n,h,**k)
F={}
def add(k):
    def d(f): F[k]=f;return f
    return d
def loaf(b,x,y,z,r=6,m='crust',d=4,h=5): b.ball(x,y,z,r,d,h,m,None,lambda X,Y,Z:(X<x-r*.3)*1-(X>x+r*.45)*1+(Z>z+h*.55)*1-(((X-x+99)%4<1)&(Z>z+h*.4))*2)
def candle(b,x,y,z,h):
    b.cyl(x,y,z,z+h,2.4,'wax',lambda X,Y,Z:(X<x)*1-(X>x+1)*1);b.put(x-3,x-1,y-3,y-1,z,z+h//2,'wax',0);b.ball(x,y,z+h+3,1.4,1.4,3,'fire',1);b.lights.append((x,y-2,z+h+3,44))
def bowl(b,x,y,z,r,m='oldstone'):
    b.cyl(x,y,z,z+2,r*.5,m,-1);b.cyl(x,y,z+2,z+8,r,m,lambda X,Y,Z:(X<x-r*.4)*1-(X>x+r*.45)*1+(Z>z+6)*1,lambda t:r*(.62+.38*np.sqrt(t)));b.cyl(x,y,z+7,z+8,r-2,'soot',-1)
@add('offer')
def offer(b):   # a very frightening table. The cloth is a curtain, and it has been ironed
    x0,x1=50,150
    for x in (x0+4,x1-9): b.put(x,x+5,-14,-9,0,28,'wood2',lambda X,Y,Z,x=x:(X==x)*1);b.put(x,x+5,6,11,0,28,'wood2',-1)
    b.put(x0,x1,-16,13,26,29,'drape',lambda X,Y,Z:(Z==28)*1+(X<x0+8)*1);w=10
    b.put(x0-1,x1+1,-18,-16,6,29,lambda X,Y,Z:np.where(Z<11,M['gold'],np.where(((X-x0)//w)%2,M['drape'],M['drape2'])),lambda X,Y,Z:((X-x0)%w<3)*1-((X-x0)%w>w-4)*1+(Z>26)*1,lambda X,Y,Z:Z>9-3*np.abs(np.sin((X-x0)*np.pi/w)))
    for x in (74,100,126): bowl(b,x,-3,29,10)
    candle(b,57,6,29,15);candle(b,64,9,29,9);candle(b,143,6,29,13);candle(b,136,10,29,18);candle(b,112,10,29,8)
    b.put(86,96,-20,-18,14,24,'cream2',lambda X,Y,Z:(X<88)*1-(Z<16)*1);[b.put(88,94,-21,-20,z,z+1,'dark') for z in (17,20)]
def oven(on):
    def f(b):   # a bread oven as wide as a bed: bricks below, a dome above, and one mouth
        def br(X,Y,Z): r=Z//5;return np.where((Z%5==0)|((X+r%2*5)%10==0),M['mortar'],np.where(h2((X+r%2*5)//10,r,4)>.62,M['oldbrick2'],M['oldbrick']))
        def bt(X,Y,Z): r=Z//5;return rt((X+r%2*5)//10,r,3)+(X<56)*1-(X>146)*1
        b.put(46,154,-14,26,0,34,br,bt);b.put(42,158,-18,28,34,38,'oldstone',lambda X,Y,Z:(Z>36)*1+rt(X//13,0,5)-(X%13==0)*2)
        b.ball(100,6,38,52,22,40,br,None,lambda X,Y,Z:bt(X,Y,Z)+(X<82)*(Z>50)*1-(X>124)*1+(Z>68)*1)
        # its mouth
        hole=lambda X,Y,Z:((X-100)/22.)**2+np.clip((Z-40)/24.,0,2)**2<=1
        ring=lambda X,Y,Z:((X-100)/28.)**2+np.clip((Z-39)/30.,0,2)**2<=1
        b.put(70,131,-19,-8,38,70,'oldstone',lambda X,Y,Z:rt(X//7,Z//7,8)+(X<100)*1-(X>116)*1,ring);b.dig(76,125,-20,4,39,66,w=hole)
        b.put(76,125,2,4,39,66,'soot' if not on else 'ember',lambda X,Y,Z:-1 if not on else (np.hypot((X-100)/20.,(Z-42)/16.)<.62)*1-(np.hypot((X-100)/20.,(Z-42)/16.)>1)*2,hole)
        if on:
            [b.put(x,x+5,-4,2,39,42+i%2*2,'emberl' if i%2 else 'ember',1) for i,x in enumerate(range(82,118,5))];[b.ball(x,-1,44,2.4,2,z,'emberl',1) for x,z in ((88,7),(96,10),(104,8),(111,6))];b.lights.append((100,-14,48,150))
        [loaf(b,x,-12,41,6,'crust' if on else 'burnt') for x in ((92,106) if on else (99,))]
        b.put(88,112,8,26,74,104,br,lambda X,Y,Z:bt(X,Y,Z)+(X<92)*1-(X>107)*1);b.put(85,115,6,28,100,104,'oldstone',1);b.put(56,86,-15,-14,6,24,'soot',0,lambda X,Y,Z:((X-71)/14.)**2+np.clip((Z-10)/13.,0,2)**2<=1)
        [b.cyl(x,-13,z,z+5,3,'log',1) for x,z in ((64,7),(71,7),(78,7),(67,12),(75,12))]
        for i in range(60): b.put(150+0*i,152,-24-i//14,-23-i//14,i,i+1,'pale',(i%7==0)*-1)
        b.put(144,158,-29,-27,58,74,'pale',lambda X,Y,Z:(X<147)*1-(X>154)*1)
    return f
add('bigoven0')(oven(0));add('bigoven1')(oven(1))
@add('breadrack')
def rack(b):
    for x in (58,138): b.put(x,x+4,-8,-4,0,78,'wood2',lambda X,Y,Z,x=x:(X==x)*1);b.put(x,x+4,8,12,0,78,'wood2',-1)
    R=np.random.default_rng(4)
    for i,z in enumerate((8,30,52)):
        b.put(56,144,-9,13,z,z+3,'wood',lambda X,Y,Z,z=z:(Z==z+2)*1+rt(X//9,0,z)-(X%22==0)*1)
        for j,x in enumerate(range(68,140,15)):
            if R.random()<.12: continue
            m=('crust','crust','crust2','crust')[int(R.integers(0,4))];loaf(b,x,-2,z+5,7,m,5,6)
    b.put(56,144,-9,13,76,79,'wood',1);basket(b,82,0,79,9,'crust',3,8);b.cyl(118,0,79,92,7,'clay',lambda X,Y,Z:(X<115)*1-(X>122)*1)
@add('breadwagon')
def wagon(b):   # two bakers, one horse, one oven pipe. Before the creek
    x0,x1=34,166
    b.put(x0,x1,-18,18,24,30,'wood2',lambda X,Y,Z:(Z>28)*1);b.put(x0+4,x1-4,-16,16,30,78,'cart',lambda X,Y,Z:rt(X//10,0,3)*1-(X%10==0)*2+(X<x0+12)*1)
    b.put(x0+4,x1-4,-17,-16,30,40,'cart2',lambda X,Y,Z:(X%10==0)*-1);b.put(x0+4,x1-4,-18,-16,40,43,'cream2',lambda X,Y,Z:(Z>41)*1)
    b.dig(64,136,-18,-8,46,70);b.put(64,136,-9,-7,46,70,'soot',0);b.put(60,140,-24,-8,43,46,'wood',lambda X,Y,Z:(Z>44)*1);[loaf(b,x,-19,49,7,'crust' if i!=2 else 'burnt',4,5) for i,x in enumerate((70,86,102,118,131))];[loaf(b,x,-12,60,6,'crust2',3,5) for x in (76,92,108,124)]
    b.put(66,134,-13,-8,55,57,'wood',1)
    for i in range(20): z=78+int(16*np.sin(np.pi*(i+.5)/40));b.put(x0,x1,-22+i,22-i,z,z+2,lambda X,Y,Z:np.where(((X-x0)//11)%2,M['cream2'],M['cloth2']),lambda X,Y,Z:((X-x0)%11<2)*1-((X-x0)%11>8)*1)
    [b.put(x,x+10,-24,-22,73-i%2,80,'cream2' if i%2 else 'cloth2',lambda X,Y,Z,x=x:(X<x+3)*1) for i,x in enumerate(range(x0,x1,11))]
    b.cyl(146,8,92,112,4,'iron',lambda X,Y,Z:(X<144)*1);b.cyl(146,8,112,115,6,'iron',1)
    for x in (62,140):
        for a in np.arange(0,6.283,.02): b.put(int(x+17*np.cos(a))-1,int(x+17*np.cos(a))+2,-23,-19,int(18+17*np.sin(a))-1,int(18+17*np.sin(a))+2,'red',int(np.cos(a+2)*1.4))
        for a in np.arange(0,3.14,.523): tube(b,(x-15*np.cos(a),-21,18-15*np.sin(a)),(x+15*np.cos(a),-21,18+15*np.sin(a)),1,'red2',0)
        b.ball(x,-23,18,4,2,4,'gold',1)
    b.put(80,120,-20,-18,31,39,'cream2',lambda X,Y,Z:np.where((Z>33)&(Z<37)&(X%4<2),-6,0))
def one(k):
    b=B();F[k](b);shoot(b,k,'p3/');return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=[k for k in (sys.argv[1:] or list(F)) if k in F]
    with Pool(4) as p: print(len(p.map(one,ks,1)))
