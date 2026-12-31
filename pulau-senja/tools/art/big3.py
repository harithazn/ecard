# loose things at their true size, into p3/: python big3.py [names]
import sys;import big;from big import *
import props,farm,farm2,things2
K3=dict(lamp=1.45,pots=.95,trishaw=1,board=1,planto=1,plantp=1,plantw=1,roll=1.15,clothes=1.35,harvest=1.05,hive=.75,nameb=1.1,nest=.8,sprink=.75,barrel1=1.55,barrels=1.5,boat=1.8,boatup0=1.5,boatup1=1.5,boatup2=1.5,rowboat=1.5,castle=.8,dead0=1.8,dead1=1.8,hedge=1.2,ladderw=1.55,nets=1.3,parasol0=1.4,parasol1=1.4,parasol2=1.4,pen=1.2,stumpa=1.3,stumpb=1.3,mat0=1.3,mat1=1.3,mat2=1.3,bench=1.1,cart=1.1,buoy0=.8,buoy1=.8,crates=1.25,barrow=1.15,mailbox=1.3,bales=1.1,well=1.05)
TH={**props.P,**farm.BP,**{k.rstrip('2') if k in('fence2','hive2','sprink2','nest2','nameb2') else k:v for k,v in farm2.BP.items()},**things2.P2}
def one(k):
    s=K3[k];b=B()
    with at(Id(s,s,None,(100.5,0,0),(100.5,0,0),s)): TH[k](b)
    shoot(b,k,'p3/');return k
if __name__=='__main__':
    from multiprocessing import Pool
    ks=[k for k in (sys.argv[1:] or list(K3)) if k in TH];print('no model:',[k for k in K3 if k not in TH])
    with Pool(4) as p: print(len(p.map(one,ks,1)))
