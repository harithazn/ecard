# every house after the wind (!0) and half way back up (!1), at its true size: python big2.py [names], into b3/
import sys,zlib,random;from big1 import *
import farm2 as F2
H_=HOUSE;hx=lambda v:ri(H_.x(v));hy=lambda v:ri(H_.y(v));hz=lambda v:ri(H_.z(v))
ruin0,frame0=F2.ruin,F2.frame_
def ruin(b,rm,holes,zroof=86,boards_=(),door=None,cols=(),foot=(0,224,-24),rub=(),weeds=(),sd=1):
    with at(ONE): return ruin0(b,rm,[(hx(x),hy(y),r*1.25) for x,y,r in holes],hz(zroof),[(hx(a),hx(c),hy(y),hz(p),hz(q),k+1) for a,c,y,p,q,k in boards_],door,[(hx(x),hy(y),hz(p),hz(q)) for x,y,p,q in cols],foot,[(hx(x),hy(y),int(n*1.7)) for x,y,n in rub],[(hx(x),hy(y),s) for x,y,s in weeds],sd)
def frame_(b,rm,zroof=86,done=lambda X,Y:X<90,sd=1,box=(-10,234,-40),lift=(96,150),ladder=30,deck=((0,1),(0,1))):
    with at(ONE): return frame0(b,rm,hz(zroof),lambda X,Y:done(H_.ix(X),H_.iy(Y)),sd,(hx(box[0]),hx(box[1]),hy(box[2])),(hz(lift[0]),hz(lift[1])),hx(ladder),deck)
F2.ruin=ruin;F2.frame_=frame_;src=open('broken2.py').read().split("def one(a)")[0].replace('import village2 as V,shops,vx','import village2 as V,shops,vx').replace('from farm2 import *','from farm2 import *')
exec(src)
rm0=rm_of
def rm_of(b,k): ZR[k],o=hz(ZR[k]),ZR[k];r=rm0(b,k);ZR[k]=o;return r
def two(a):
    k,i=a;b=None
    with at(HOUSE):
        if k=='museum': b=B();(F2.mus_build if i else F2.mus_broken)(b)
        else: b=(broken,rebuilt)[i](k)
    shoot(b,f'{k}!{i}','b3/');return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=sys.argv[1:] or list(RM)+['museum']
    with Pool(4) as p: print(len(p.map(two,[(k,i) for k in ks for i in (0,1)],1)))
