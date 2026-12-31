# Dug beds and the rice field, painted straight into the ground, two dots at a time. No straight edges anywhere
import numpy as np;from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from vx import vn;from grass import ramp
DRY=ramp('5a3420','74462a','8e5a36','a87044','c08a58','d8a672');WET=ramp('38201c','4c2e26','603c30','764c3a','8c5e48','a4745a')
def area(H,W,cells,grow=5,seed=1,wob=5.):
    m=np.zeros((H,W))
    for x,y in cells: m[max(0,y-grow):y+32+grow,max(0,x-grow):x+32+grow]=1
    yy,xx=np.mgrid[0:H,0:W];f=gf(m,4.2)+(vn(xx/11.,yy/9.,60+seed)-.5)*.62+(vn(xx/4.,yy/4.,80+seed)-.5)*.26;S=f>.5;S=S[::2,::2];S=np.repeat(np.repeat(S,2,0),2,1)[:H,:W];return S
def bed(o,N,cells,wet,seed=1):
    H,W=o.shape[:2];o=o.copy();N=N.copy();S=area(H,W,cells,4,seed);yy,xx=np.mgrid[0:H,0:W];X=xx//2;Y=yy//2;R=np.random.default_rng(seed)
    w=np.zeros((H,W));
    for x,y in wet: w[max(0,y):y+32,max(0,x):x+32]=1
    w=(gf(w,3)+(vn(xx/7.,yy/6.,33)-.5)*.5)>.5;w=np.repeat(np.repeat(w[::2,::2],2,0),2,1)[:H,:W]
    y0=np.asarray(cells)[:,1].min();ph=(Y-(y0//2)+np.round((vn(X/6.,Y/40.,41)-.5)*3.2).astype(int))%8     # two ridges in every tile
    t=np.array([1,3,4,4,3,2,1,0])[ph].astype(int);cl=vn(X/2.2,Y/1.6,42);t=t+(cl>.74)*1-(cl<.24)*1;r=np.repeat(np.repeat(R.random((H//2+1,W//2+1)),2,0),2,1)[:H,:W];t=np.where(r<.018,t+2,np.where(r>.982,t-2,t));t=np.clip(t,0,5)
    d=edt(S);t=np.where(d<2.5,np.minimum(t,0),np.where(d<4.5,np.minimum(t,1),t));out=np.where(w[...,None],WET[t],DRY[t]);o=np.where(S[...,None],out,o)
    # crumbs that fell over the edge, and a shade line where the grass begins
    e=edt(~S);rim=(e>0)&(e<=2.2);o=np.where(rim[...,None],o*.70+np.array([20,8,20])*.2,o);cr=(e>2)&(e<9)&(r<.07);o=np.where(cr[...,None],DRY[2+(r<.03)*1],o)
    h=np.array([.2,.9,1.3,1.2,.8,.3,-.2,-.3])[ph];p=np.pad(h*1.0,1,mode='edge');ny=(p[2:,1:-1]-p[:-2,1:-1])/2;l=np.sqrt(ny*ny+1);N[S]=0;N[...,0]=np.where(S,128,N[...,0]);N[...,1]=np.where(S,np.round((ny/l*.5+.5)*63)*4,N[...,1]);N[...,2]=np.where(S|cr|rim,0,N[...,2]);return o.astype('uint8'),N.astype('uint8'),S
def shade(o,pts):   # the pixel shade each plant throws on its bed
    H,W=o.shape[:2];o=o.astype(float)
    for x,y,r in pts:
        for j in range(-4,5):
            hw=int(r*np.sqrt(max(0,1-(j/4.6)**2)))//2*2;Y=(y+j*2)//2*2
            if 0<=Y<H-1: a,b=max(0,(x+3)//2*2-hw),min(W,(x+3)//2*2+hw);o[Y:Y+2,a:b]=o[Y:Y+2,a:b]*.72+np.array([14,4,20])*.4
    return o.astype('uint8')
def paddy(o,N,wm,cells,seed=9):
    H,W=o.shape[:2];o=o.copy();N=N.copy();yy,xx=np.mgrid[0:H,0:W];B=area(H,W,cells,9,seed);S=area(H,W,cells,1,seed+1);S&=edt(B)>6
    for x0 in sorted({c[0] for c in cells})[4::4]: S&=~((np.abs(xx-x0+(vn(yy/9.,0,5)-.5)*6)<4))
    S=np.repeat(np.repeat(S[::2,::2],2,0),2,1)[:H,:W]
    d=edt(S);e=edt(~S);X,Y=xx//2,yy//2;r=vn(X/2.4,Y/1.8,15);bank=B&~S;k=np.where(e<2.5,0,np.where(e<4.5,2,3+(r>.6)*1-(r<.3)*1));k=np.where(edt(B)<2.5,1,k);o[bank]=DRY[np.clip(k,0,5)][bank]
    WT=ramp('3c5a5c','4a7274','5c8c8a','74a8a0','98c8b8','d0ece0');q=np.where(d<3,0,np.where(d<5,1,2+(vn(X/9.,Y/2.,21)>.62)*1+(vn(X/5.,Y/1.2,22)>.86)*1));o[S]=WT[q][S]
    N[B]=(128,128,0);wm=wm|S;return o,N,wm,B,S
