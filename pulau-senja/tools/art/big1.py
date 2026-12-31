# python big1.py store cabin ... : a house at its true size, into b3/
import sys;import big;from big import *
import shops,farm,farm2,village2,props
for m in (props,farm,farm2,village2,shops): grow(m)
FN={**village2.BD2,**{k:getattr(farm,k) for k in('home','glass','coop','barn','silo','mill')},**{k:getattr(shops,k) for k in('store','clinic','museum','cafe','smith','carpenter')}}
def one(k):
    b=B()
    with at(HOUSE): FN[k](b)
    shoot(b,k,'b3/');return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=sys.argv[1:] or list(FN)
    with Pool(4) as p: print(p.map(one,ks,1))
