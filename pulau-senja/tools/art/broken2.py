# every house after the wind, and every house half way back up
import zlib,random
import village2 as V,shops,vx
from farm2 import *
RM={'home1':('wood','wood2'),'home2':('plumr','plumr2','zinc'),'home3':('plumr','plumr2'),'home4':('straw','pale'),'home5':('coalr','coalr2'),'home6':('ochre','wood'),'home7':('greyw','greyw2'),'bakery':('icing','rosew2'),'dewi':('cobalt','teal2'),'hall':('terra','brick','copperg','teal2'),'fishshop':('zinc','zinc'),'boathouse':('greyw','greyw2'),
 'store':('terra','brick'),'clinic':('teal','teal2'),'cafe':('terra','brick'),'smith':('slate','iron'),'carpenter':('straw','wood')}
ZR={'home1':74,'home2':74,'home3':82,'home4':90,'home5':72,'home6':72,'home7':86,'bakery':114,'dewi':90,'hall':96,'fishshop':82,'boathouse':94,'store':131,'clinic':96,'cafe':90,'smith':88,'carpenter':96}
FN={**V.BD2,**{k:getattr(shops,k) for k in('store','clinic','cafe','smith','carpenter')}}
def rm_of(b,k):   # which colours the roof really is made of, read from the top
    H=top(b);z=np.clip(H,0,NZ-1);X,Y=np.mgrid[0:NX,0:NY];m=b.m[X,Y,z];q=m[(H>=ZR[k])];n=np.bincount(q.ravel(),minlength=len(MATS));bad={'white','pale','leaf','leaf2','pink','banana','orange','dark','gold','air','stone','stone2'};return tuple([MATS[i] for i in np.argsort(-n)[:6] if n[i]>60 and MATS[i] not in bad][:4]) or RM[k]
M['mossy']=M['ash']   # the wind came yesterday, nothing has had time to grow
def broken(k):
    b=B();FN[k](b);R=random.Random(zlib.crc32(k.encode()));rm=rm_of(b,k);w=214
    holes=[(R.randint(20,70),R.randint(-12,16),R.randint(24,32)),(R.randint(150,196),R.randint(16,46),R.randint(30,38)),(R.randint(96,130),R.randint(30,56),R.randint(18,26)),(R.randint(196,224),R.randint(-20,0),R.randint(20,28))]
    x=R.randint(20,150)
    ruin(b,rm if len(rm)>1 else rm*2,holes,ZR[k],sd=R.randint(2,9),boards_=((R.randint(16,40),R.randint(66,84),0,26,60,3),(R.randint(140,160),R.randint(190,206),0,24,58,3)),rub=((R.randint(20,60),-30,10),(R.randint(150,200),-34,13),(228,-10,7),(-8,-12,6)),weeds=[(a,-22-(a*7)%9,a%3) for a in (4,38,74,152,186,216)])
    bang(b,x+30,x+48+R.randint(0,6),-2,30+R.randint(0,10),66,R.randint(1,9));bang(b,196,216,-2,40,80,R.randint(1,9))
    for xx,l,y in ((R.randint(40,70),60,-26),(R.randint(170,196),-56,-6)):
        for q in range(46): z=int(ZR[k]-8+q*(.8 if l>0 else 1.1));b.put(int(xx+l*q/46),int(xx+l*q/46)+5,y-3,y+2,z,z+5,'log',lambda X,Y,Z:rt(X//5,0,3))
    lying(b,20,64,-40,3,'log');return b
def rebuilt(k):
    b=B();FN[k](b);R=random.Random(zlib.crc32(k.encode())+5);rm=rm_of(b,k);cut=R.randint(80,130);l=ZR[k]+6
    frame_(b,rm if len(rm)>1 else rm*2,ZR[k],done=(lambda X,Y:X<cut) if R.random()<.5 else (lambda X,Y:X>cut),sd=R.randint(1,9),box=(-14,238 if k!='boathouse' else 262,-34),lift=(l,l+46),ladder=R.choice((22,196,150)),deck=((.55,1),(0,.45)) if R.random()<.5 else ((0,.5),(.5,1)))
    pile(b,R.choice((-32,190)),-52,rm[0],3);timber(b,R.choice((60,112)),-52,40);sandp(b,R.choice((30,226)),-36,12);return b
def one(a): k,i=a;b=(broken,rebuilt)[i](k);shoot(b,f'{k}!{i}','b2/',260,300);return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=sys.argv[1:] or list(RM)
    with Pool(4) as p: print(len(p.map(one,[(k,i) for k in ks for i in (0,1)],1)))
