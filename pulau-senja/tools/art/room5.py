# The walls of all the other rooms: 640 dots long each, cut to size in the game. mA and mB are the two colours of the wall
from room3 import *
W=700;Z1=124;ones=lambda X,Z:np.ones(np.broadcast(X,Z).shape,bool)
def blank(m): return lambda X,Z:(M[m],(Z>112)*-1+(vn(X/13.,Z/11.,3)>.74)*0,ones(X,Z))
def w_paper(b):
    def wp(X,Z): r=Z//22;u=(X+(r%2)*14)%28-14;v=Z%22-11;d=np.abs(u)+np.abs(v);k=(d==3)|(d==2);cc=d<2;lf=(np.abs(u)<2)&((v==-5)|(v==-6)|(v==-4));return np.where(cc,M['banana'],np.where(k,M['mB'],np.where(lf,M['leaf'],M['mA']))),np.where(k|cc,1,0)+np.where(~(k|cc|lf),((X//14)%2)*1-(Z>Z1-10)*1,0),ones(X,Z)
    frame_wall(b,W,Z1,wp,boards('mB',11,sd=4),38,(),'wood','white',lace='white')
def w_plain(b): frame_wall(b,W,Z1,blank('mA'),boards('mB',11,sd=4),38,(),'wood','white',lace='white')
def w_stripe(b): frame_wall(b,W,Z1,lambda X,Z:(np.where((X//14)%2==0,M['mA'],M['mB']),(X%14==0)*-1+(Z>112)*-1+((X%28==7)&(Z%16==8))*1,ones(X,Z)),boards('white',11,sd=4),38,(),'wood','white',lace='white')
def w_tile(b):
    g=lambda X,Z:(X%14==0)|(Z%11==0);frame_wall(b,W,Z1,blank('mA'),lambda X,Z:(np.where(g(X,Z),M['mB'],M['cloud']),np.where(g(X,Z),1,rt(X//14,Z//11,6)*.6),~g(X,Z)),56,(),'wood','mB',lace='mB')
def w_dado(b):
    def up(X,Z): k=(np.abs((X+(Z//20%2)*13)%26-13)+np.abs(Z%20-10))<2;return np.where(k,M['honey'],M['mA']),np.where(k,1,(Z>112)*-1),ones(X,Z)
    def lo(X,Z): u=X%46;e=(u>5)&(u<41)&(Z>10)&(Z<40);i=(u>7)&(u<39)&(Z>12)&(Z<38);return M['mB'],np.where(e&~i,np.where((u<8)|(Z>37),-2,2),np.where(i,0,(u==0)*-2)),~(u==0)
    frame_wall(b,W,Z1,up,lo,46,(),'wood2','pale',lace='gold')
def w_bamboo(b):
    def bam(X,Z): u=X%11;n=(Z+(h2(X//11,3,5)*60).astype(int))%47;return M['mA'],np.where(u==0,-3,np.where(n==0,-2,np.where(n==1,2,(u<4)*1-(u>8)*1)))-(h2(X//11,1,4)<.3)*1,~((u==0))
    frame_wall(b,W,Z1,bam,None,0,(),'oak2','honey',lace='mB')
def w_brick(b):
    frame_wall(b,W,Z1,stones('mA',10,18,3,'mB2'),None,0,(),'wood2','steel')
def w_plank(b): frame_wall(b,W,Z1,planks('mA',9,sd=5),None,0,(),'wood','mB',lace='mB');b.put(0,W-60,7,10,44,49,'mB',lambda X,Y,Z:(Z==48)*1-(Z==44)*1)
def w_log(b):
    def lg(X,Z): v=Z%18;j=(X+(h2(Z//18,3,2)*160).astype(int))%170;return M['mA'],np.where(v<2,-3,np.where(j<2,-2,(v>12)*1-(v<6)*1+rt(X//9,Z//3,4,.12,.9))),v>1
    frame_wall(b,W,Z1,lg,None,0,(),'wood2','wood',lace='mB')
def w_batik(b):
    def bt(X,Z): u=X%32-16;v=(Z-4)%32-16;d=np.abs(u)+np.abs(v);U=(X+16)%32-16;V=(Z+12)%32-16;D=np.abs(U)+np.abs(V);k=(d==12)|(d==13)|(d<3)|((np.abs(np.abs(u)-5)<1.5)&(np.abs(np.abs(v)-5)<1.5))|((D<5)&(D>2));return np.where(k,M['mB'],M['mA']),np.where(k,0,(Z>112)*-1+(D<=2)*1),ones(X,Z)
    frame_wall(b,W,Z1,bt,boards('oak2',11,sd=4),30,(),'wood','honey',lace='mB')
def w_metal(b):
    def mt(X,Z): u=X%9;j=X%90<2;return M['mA'],np.where(j,-2,np.array([-2,-1,0,1,2,1,0,0,-1])[u]+((u==4)&(Z%40==20)&(X//9%5==0))*-4),ones(X,Z)
    frame_wall(b,W,Z1,mt,None,0,(),'steel','mB',beamm='steel');b.put(0,W-60,7,10,50,60,'mB',lambda X,Y,Z:(Z==59)*1-(Z==50)*1);b.put(0,W-60,7,10,0,8,'mB',lambda X,Y,Z:(Z==7)*1)
WL={k[2:]:v for k,v in list(globals().items()) if k.startswith('w_') and k not in('w_clinic','w_museum','w_cafe','w_smith','w_carp')}
def one(k):
    try: vx.NX=W+20;ns['NX']=vx.NX;b=B();WL[k](b);snap(b,'w_'+k,0);return ''
    except Exception as e: import traceback;return k+' '+' | '.join(traceback.format_exc().split('\n')[-6:])
if __name__=='__main__':
    from multiprocessing import Pool;ks=sys.argv[1:] or list(WL)
    with Pool(3) as p: print('\n'.join(q for q in p.map(one,ks,1) if q) or 'all drawn %d'%len(ks))
