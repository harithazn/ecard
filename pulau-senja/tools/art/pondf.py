# The ground of the village tidied up, and the ponds painted again: a ring of pebbles, clear stepped water, lily pads and lotus
import numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
from vx import vn;from grass import ramp,LI,DA;from green import P,FC
def clean():
    a=np.asarray(Image.open('wground.png').convert('RGB')).copy();H,W=a.shape[:2];g=a[452:556,60:236].copy();h,w=g.shape[:2]
    def fill(x0,x1,y0,y1):
        for y in range(max(0,y0),min(H,y1)):
            for x in range(max(0,x0),min(W,x1)): yy=(y*1)%(2*h);xx=(x*1)%(2*w);a[y,x]=g[yy if yy<h else 2*h-1-yy,xx if xx<w else 2*w-1-xx]
    fill(470,705,738,812);fill(1590,1770,765,812);fill(0,46,676,812);fill(2186,2240,690,812);fill(2190,2240,0,330);fill(0,40,0,330);fill(1632,1672,712,742)
    a[790:812,640:1640]=a[690:712,900:901] if 0 else a[770:792,640:1640][::-1];a=np.concatenate([a,a[752:812][::-1]]);Image.fromarray(a).save('wground2.png')
def ground():
    import grass;clean();return [v[:812] for v in grass.make('wground2.png')]
WA=ramp('1c5ca8','2470c4','2e8cd8','3ca4e4','58bcec','8cd8f4','d8f4fc');PB=[ramp('7c7484','9c94a0','b8b0b8','d0c8c8','e8e0d8'),ramp('8c7460','ac9078','c8ac90','dcc4a8','f0e0c8'),ramp('6c7480','8890a0','a4acb8','c0c8cc','dce4e4')]
def pebble(o,n,x,y,rx,ry,pal,R):
    k=R.random(4)
    for j in range(-int(ry)-1,int(ry)+2):
        for i in range(-int(rx)-1,int(rx)+2):
            q=(abs(i)/(rx+.3))**2.5+(abs(j)/(ry+.3))**2.5
            if q>1: continue
            Y,X=int(y+j),int(x+i)
            if not(0<=Y<o.shape[0] and 0<=X<o.shape[1]): continue
            t=2.1-(i/rx)*.75-(j/ry)*1.25;t=t-(1.6 if q>.72 and (i+j)>0 else .5 if q>.80 else 0)+(R.random()<.04)*-1;o[Y,X]=pal[int(np.clip(round(t),0,4))];n[Y,X,0]=np.clip(128+i/rx*44,0,255);n[Y,X,1]=np.clip(128+j/ry*44,0,255);n[Y,X,2]=0
def pad(o,mk,x,y,r,an,fl=None):
    G=ramp('14602c','1c7c30','2c9c34','48b83c','74d048','a4e468','d0f498')
    for j in range(-r,r+1):
        for i in range(-r-3,r+4):
            d=np.hypot(i/1.3,j*1.25);a=np.arctan2(j*1.25,i/1.3);da=abs((a-an+np.pi)%(2*np.pi)-np.pi);X,Y=x+i,y+j
            if d>r*.98+.2 or (da<.30 and d>r*.12) or not(0<=Y<o.shape[0] and 0<=X<o.shape[1]): 
                continue
            t=3.3-(i+j*1.6)/r*.8;t+=1.1 if abs(((a-an)*1.27)%1-.5)<.07 and d>1.5 else 0;t-=1.7 if d>r-1.3 and (i+j)>0 else 0;t+=.9 if d>r-1.3 and (i+j)<=0 else 0;o[Y,X]=G[int(np.clip(round(t),0,6))];mk[Y,X]=0
        for i in range(-r-2,r+3):   # shade on the water below it
            pass
def pond(o,N,cells,seed=5,pads=None):
    o=o.copy();N=N.copy();H,W=o.shape[:2];m=np.zeros((H+60,W));R=np.random.default_rng(seed)
    for x,y in cells: m[max(0,y-4):y+36,max(0,x-4):x+36]=1
    m[H:]=m[H-1];yy,xx=np.mgrid[0:H+60,0:W];f=gf(m,15)+(vn(xx/26.,yy/20.,71)-.5)*.16;S=f>.50;S=S[:H];f=f[:H];d=edt(np.pad(S,((0,60),(0,0)),mode='edge'))[:H];e=edt(~np.pad(S,((0,60),(0,0)),mode='edge'))[:H];dep=np.where(S,d,-e)
    # wet earth, then water in flat steps, two dots wide
    rim=(~S)&(e<7);o[rim]=ramp('6c4a34')[0]*.55+o[rim]*.45*0+np.array([44,50,22])*.6;n2=(vn(xx[:H]//2/13.,yy[:H]//2/6.,72)-.5)*2.2;q=np.clip(np.round(4.4-np.minimum(d,46)/13.+n2*.55),1,5).astype(int);q=np.where(d<2.6,1,np.where(d<5,5,q));wv=(vn(xx[:H]//2/7.,yy[:H]//2/1.5,73)>.80)&(d>8);q=np.where(wv,np.minimum(q+1,5),q);o=np.where(S[...,None],WA[q],o).astype('uint8');N[S]=(128,128,0)
    lt=(vn(xx[:H]//2/5.,yy[:H]//2/1.1,74)>.93)&(d>10);o[lt&S]=WA[6]
    wm=S.copy()
    # pebbles all the way round, big ones first
    ys,xs=np.nonzero((~S)&(e>2.4)&(e<3.6)|S&(d<1.2));pts=list(zip(xs,ys));R.shuffle(pts);D=[]
    for x,y in pts:
        r=R.choice([3.4,4.4,5.6,7.0],p=[.3,.34,.24,.12])
        if any((x-a)**2+((y-b)*1.35)**2<((r+c)*.80)**2 for a,b,c in D): continue
        D.append((x,y,r))
    for x,y,r in sorted(D,key=lambda t:t[1]):
        for j in range(3):   # its shade in the water or on the grass
            for i in range(-int(r),int(r)+1):
                Y,X=int(y+r*.62+j),int(x+i)
                if 0<=Y<H and 0<=X<W: o[Y,X]=(o[Y,X]*.62).astype('uint8')
        pebble(o,N,x,y,r,r*.74,PB[int(R.choice(3,p=[.5,.3,.2]))],R);yy0,yy1=max(0,int(y-r)),int(y+r)+1;wm[yy0:yy1,max(0,int(x-r)):int(x+r)+1]&=False
    # lily pads and lotus
    for x,y,r,a,fl in pads or ((556,786,11,-.6,'pink'),(580,797,9,2.4,None),(530,800,8,.4,None),(622,790,10,-2.2,'white'),(640,804,8,1.0,None),(600,768,7,-.9,None),(1640,800,10,-.5,'pink'),(1664,806,8,2.2,None),(1700,804,9,-2.4,None)):
        if dep[min(y,H-1),x]<9: continue
        for j in range(-r,r+1):
            for i in range(-r-3,r+4):
                Y,X=y+j+3,x+i+1
                if np.hypot(i/1.3,j*1.25)<r and 0<=Y<H and S[Y,X]: o[Y,X]=WA[0]
        pad(o,wm,x,y,r,a)
        if fl:
            p=P(26,22);c=FC[fl];pal=np.array([c['a'],c['b'],c['c'],c['c'],c['d'],c['d'],[255,250,245]])
            for an,L in ((2.9,9),(.24,9),(2.5,10),(.64,10),(2.1,11),(1.04,11),(1.57,12),(1.85,9),(1.29,9)): p.leaf(13,17,an,L,5.2,pal,3+(np.cos(an)<0)*.5-.3,an*0)
            for i in range(-2,3): p.dot(13+i,14+abs(i)//2,ramp('ffc42e')[0],4);p.dot(13+i,13+abs(i)//2,ramp('ffe88c')[0],4)
            aa,nn=p.out();k=aa[...,3]>0;Y0,X0=y-17,x-13;h_=min(22,H-Y0);kk=k[:h_];o[Y0:Y0+h_,X0:X0+26][kk]=aa[:h_,:,:3][kk];wm[Y0:Y0+h_,X0:X0+26][kk]=False
    return o,N,wm,dep
if __name__=='__main__':
    import json;a,b,*_=ground();o,N,w,d=pond(a,b,json.load(open('world.json'))['water']);Image.fromarray(o).save('pg.png')
    im=Image.new('RGB',(1500,1100));g=Image.fromarray(o);im.paste(g.crop((440,690,740,812)).resize((1500,610),0),(0,0));im.paste(g.crop((1560,730,1810,812)).resize((1250,410),0),(0,620));im.save('ch/pond.png');g.resize((1900,689),1).save('ch/gr.png')
