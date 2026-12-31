# the glasshouse before anybody mends it: the same house, with holes, moss and brave weeds. python glassruin.py  (writes b3/glass!0.png)
import big,farm,farm2,village2,props,shops
from big import *
for m in (props,farm,farm2,village2,shops): grow(m)
from farm2 import *
def panes(sd,rows=22,cols=18,off=0,top=0):
    def f(u,s):
        u,s=np.broadcast_arrays(np.asarray(u,float),np.asarray(s,float));fr=(((u+off)%cols)<2)|((s%rows)<2);pu=((u+off)//cols).astype(int);ps=(s//rows).astype(int);h=(pu*73+ps*151+sd*37+pu*ps*19)%17;gone=h<8
        a=(u+off)%cols;c=s%rows;r1=5+h%4;r2=4+(h*3)%5;shard=gone&((a+c*.7<r1+3)|((cols-a)+(rows-c)*.8<r2+3)|((h%3==0)&((cols-a)+c*.6<7)));q=(u+s*1.1)%58;g=(q<8);crack=(~gone)&(h<12)&(np.abs((a-cols*.5)*1.3-(c-rows*.5)*np.where(h%2,1,-1))<.8)
        grow_=gone&~shard&(((u*1.7+s*.9+h*5)%13<5)&((u*.6-s*1.3+h*3)%11<6))
        moss=((pu*31+ps*17+(u//3).astype(int)*7+(s//3).astype(int)*13)%11<2)&(c<9);rust=((u//4+s//5).astype(int)%7==0)
        m=np.where(fr,np.where(moss,M['pleaf2'],np.where(rust,M['wood'],M['greyw2'])),np.where(grow_,M['pleaf'],np.where(gone&~shard,M['pleaf2'],np.where(moss,M['pleaf'],M['pane']))));t=np.where(fr,1-(((u+off)%cols)==1)*1,np.where(grow_,0,np.where(gone&~shard,-4,np.where(crack,3,np.where(g,1,-1)))))
        return np.where(fr,1.4,0.)-0.,m,t
    return f
def ruin(b):
    keep=farm.glasst;kp=farm.pot,farm.plant;farm.glasst=panes;farm.pot=farm.plant=lambda *a,**k:None
    try: farm.glass(b)
    finally: farm.glasst=keep;farm.pot,farm.plant=kp
    vine(b,[(10,-6,28),(14,-7,60),(30,-7,84),(52,-10,96)],None,7,9,dens=.9);vine(b,[(206,-6,28),(200,-7,52),(212,-7,78)],None,7,9,dens=.9);vine(b,[(150,-7,30),(146,-9,58)],None,6,8,dens=.8)
    for x,y,h,r,s in ((-6,-16,18,9,3),(20,-14,24,10,5),(48,-18,16,9,7),(150,-20,18,9,9),(176,-18,26,11,11),(214,-14,20,10,13),(228,-10,14,8,15),(66,-16,26,10,17),(162,-14,30,9,19),(-10,-2,30,8,21),(190,-16,16,8,23)): plant(b,x,y,0,r*.75,h*.45,r*1.1,None,seed=s)
    for x,z,s in ((40,150,31),(124,160,33),(180,144,35)): plant(b,x,24,z-24,7,6,9,None,seed=s)
    # two boards that somebody nailed on, a long time ago
    for z,sk in ((34,.10),(54,-.14)): b.put(94,130,-20,-18,8,76,'oak2',lambda X,Y,Z,z=z,sk=sk:((X)%9==0)*-1,lambda X,Y,Z,z=z,sk=sk:np.abs(Z-(z+(X-112)*sk))<4)
if __name__=='__main__':
    b=B()
    with at(HOUSE): ruin(b)
    shoot(b,'glass!0','b3/')
