# the drone and the station it lives on, at their true size, into p3/: python drone.py [names]. One tile is 32 dots, a grown-up is 76 dots tall
import sys;import big,props;from props import *;from big import *;from vx import *;from big import B
shoot=big.shoot
for n,h,k in [('shell','f4e4c0',{}),('shell2','e0b878',{}),('aqua','3aa8b8',dict(d=.75,l=.5)),('tank','4ab8e8',dict(d=.75,l=.55)),('air','cfe8ea',dict(d=.85,l=.5)),('leafy','6ab83e',{}),('leafy2','4a9a38',{}),('coral','f0705a',{}),('brassy','e8b040',dict(d=.8,l=.6)),('coppery','d8783c',dict(d=.75,l=.55)),('sack','c89a5c',{}),('soily','6a4630',{}),('ink2','2a2030',{}),('shine','ffffff',{}),('gleam','f2fbff',dict(d=.9,l=.6))]:
    if n not in M: M[n]=mat(n,h,**k)
F={}
def station(level):   # a glass tank on a stone foot, and a round place to land on top of it. level: how much water is in it, 0 to 4
    def d(b):
        b.cyl(100,0,0,4,16,'stone2',lambda X,Y,Z:rt(X//6,Y//5,3)+(Z==3)*1);b.cyl(100,0,4,7,14,'stone',lambda X,Y,Z:rt(X//5,Y//4,5)+(Z==6)*1)
        z0,z1=9,31;w=z0+round((z1-z0-2)*level/4)
        b.cyl(100,0,z0,z1,11.5,lambda X,Y,Z:np.where((X>=93)&(X<95)&(Z>z0+3)&(Z<z1-4),M['gleam'],np.where(Z<w,M['tank'],M['air'])),lambda X,Y,Z:(X<93)*1+(X<91)*1-(X>107)*1-(X>109)*1+((Z==w-1)&(level>0))*2)
        for z in (7,30): b.cyl(100,0,z,z+3,13,'coppery',lambda X,Y,Z,z=z:(X<94)*1-(X>107)*1+(Z==z+2)*1)
        for x in (88,110): b.put(x,x+2,-4,-2,9,31,'coppery',lambda X,Y,Z,x=x:(X==x)*1)
        tube(b,(113,-2,14),(118,-4,14),1.7,'coppery',0);b.put(116,119,-5,-2,15,19,'brassy',1);tube(b,(118,-4,14),(118,-5,10),1.4,'coppery',-1)             # a tap
        b.ball(80,-3,6,7.5,6,8,'sack',None,lambda X,Y,Z:(X<77)*1-(X>84)*1+((Z+X//3)%5==0)*-1);b.cyl(80,-3,12,15,5,'sack',lambda X,Y,Z:(X<78)*1-(X>82)*1+(Z==14)*1);b.ball(80,-3,15,3.6,3.6,2,'soily',None,lambda X,Y,Z:rt(X,Y,3)*2)            # the sack beside it
        b.ball(80,-9,6,3,1,3,'leafy',1);b.put(80,81,-11,-9,2,6,'leafy2',0)
        b.cyl(100,0,33,36,17.5,'shell2',lambda X,Y,Z:(X<90)*1-(X>110)*1);b.cyl(100,0,36,38,17,'shell',lambda X,Y,Z:np.where(np.abs(np.hypot(X-100,Y)-11)<1.3,-2,0)+(np.hypot(X-100,Y)>15.5)*1)
        b.cyl(100,0,38,39,10,'aqua',lambda X,Y,Z:((np.abs(X-100)<1.2)|(np.abs(Y)<1.2))*2)
        for i in range(8): a=(i+.5)/8*2*np.pi;b.ball(100+np.cos(a)*16,np.sin(a)*16,38.5,1.2,1.2,1,'brassy',2)
    return d
for i in range(5): F[f'dstation{i}']=station(i)
def rotor(b,x,y,z,still):   # still: two leaves. In the air the game draws a round blur on the mast
    b.cyl(x,y,z-3,z+1,1.5,'coppery',lambda X,Y,Z:(X<x)*1)
    a0=(.1 if y<0 else .75)*(1 if x<100 else -1)
    for s in (0,np.pi) if still else ():
        for k in range(16): t=k/15;r=1+t*6.5;w=.8+1.5*np.sin(np.pi*min(1,t*.85+.1));b.ball(x+np.cos(a0+s)*r,y+np.sin(a0+s)*r,z+1.5,w,w,.8,'leafy',int(1+(s==0)*1-(t<.25)*2))
    b.ball(x,y,z+2.5,1.3,1.3,1,'brassy',2)
def drone(still=0):   # a fat little thing with leaves for wings. Ada drew it
    def d(b):
        zb=12
        for y in (9,-7):
            for x in (83,117): tube(b,(100+(x-100)*.4,y*.5,zb+5),(x,y,zb+7),1.1,'coppery',0 if x<100 else -1)
        for x in (83,117): rotor(b,x,10,zb+11,still)
        b.ball(100,0,zb+1,9.5,8,7,'aqua',None,lambda X,Y,Z:(X<95)*1-(X>105)*1-(Z<zb-3)*1)
        b.ball(100,0,zb+5,10,8.5,7,'shell',None,lambda X,Y,Z:(X<95)*1-(X>106)*1+(Z>zb+9)*1-(Z<zb+1)*1)
        b.cyl(100,0,zb-8,zb-4,2,'coppery',lambda X,Y,Z:(X<100)*1);b.cyl(100,0,zb-9,zb-7,3.5,'brassy',1)                                                # the rose that the water comes out of
        for x in (93,105): b.put(x,x+2,-1,1,zb-7,zb-4,'coppery',0);b.put(x-1,x+3,-4,4,zb-9,zb-7,'coppery',1)
        b.put(99,101,0,2,zb+11,zb+14,'coppery',1);b.ball(100,1,zb+15,2,2,2,'coral',2)
        for x in (83,117): rotor(b,x,-8,zb+7,still)
    return d
for k in 'fsb': F['drone'+k]=drone()
for k in 'wz': F['drone'+k]=drone(1)   # waiting and sleeping
EYE=['.###.','#####','#oo##','#oo##','#####','#####','.###.'];EYE2=['.##','###','###','###','###','###','.##'];SHUT=['#...#','.###.'];SMILE=['#..#','.##.'];PINK=['ccc','ccc'];INK={'#':(42,28,44),'o':(255,255,255),'c':(240,122,104)}
def face(k):   # painted on by hand afterwards: eyes this small must be square dots, not what is left of a ball
    from PIL import Image
    x0,y0,x1,y1=Image.open(f'p3/{k}.png').convert('RGBA').getchannel('A').getbbox()
    for e in ('.png','_pv.png'):
        im=Image.open(f'p3/{k}{e}').convert('RGBA');cx=(x0+x1)//2;y=y1-22
        def put(L,x,y): [im.putpixel((x+i,y+j),INK[q]+(255,)) for j,r in enumerate(L) for i,q in enumerate(r) if q!='.']
        if k[5]=='s': put(EYE,cx+2,y);put(EYE2,cx+11,y);put(SMILE,cx+7,y+8);put(PINK,cx-2,y+7)
        elif k[5]=='z': put(SHUT,cx-9,y+4);put(SHUT,cx+4,y+4);put(SMILE,cx-2,y+8);put(PINK,cx-12,y+7);put(PINK,cx+9,y+7)
        else: put(EYE,cx-9,y);put(EYE,cx+4,y);put(SMILE,cx-2,y+8);put(PINK,cx-12,y+7);put(PINK,cx+9,y+7)
        im.save(f'p3/{k}{e}')
def one(k):
    b=B();z=1.6 if k[1]=='s' else 1.5
    with at(Id(z,z,None,(100.5,0,0),(100.5,0,0),z)): F[k](b)
    shoot(b,k,'p3/')
    if k[1]=='r' and k[5]!='b': face(k)
    return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=[k for k in (sys.argv[1:] or list(F)) if k in F]
    with Pool(4) as p: print(len(p.map(one,ks,1)))
