# the ground again: every blade of grass is its own little stroke, painted from the back to the front
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,label,binary_dilation as dil,binary_erosion as ero,distance_transform_edt as edt
from vx import vn
def ramp(*h): return np.array([[int(c[i:i+2],16) for i in (0,2,4)] for c in h],float)
LI=ramp('228022','309420','3ea41c','4cb41c','66c61c','86d620','aae448');DA=ramp('0e5a30','14682e','1a762c','20862c','2c982a','44aa2c','6cc03c');DR=ramp('449c1c','54ac1c','68bc1c','80cc1c','98d82c','b0e44c','c8ec70');FL=[ramp('fffaf0')[0],ramp('ffe07a')[0],ramp('ffa3c0')[0]]
def cobble(out,S2,H,W):
    from scipy.spatial import cKDTree
    R=np.random.default_rng(12);h2,w2=S2.shape;P=[]
    for j,y in enumerate(range(-6,h2+12,11)):
        for x in range(-10+(j%2)*8,w2+16,16): P.append(((x+R.normal(0,2.3))*.74,y+R.normal(0,1.4)))
    ys,xs=np.mgrid[0:h2,0:w2];d,i=cKDTree(P).query(np.stack([xs.ravel()*.74,ys.ravel()],1),k=2);d=d.reshape(h2,w2,2);c=i.reshape(h2,w2,2)[...,0];gap=(d[...,1]-d[...,0])<1.15
    B=ramp('c0b49e','c6baa4','bbb09d','cabfa9','beb4a6');k=R.choice(5,len(P),p=[.34,.26,.18,.10,.12])[c];o=B[k]
    up=np.roll(gap,1,0);lf=np.roll(gap,1,1);dn=np.roll(gap,-1,0);rt=np.roll(gap,-1,1)
    o=np.where((up)[...,None],o+np.array([13,13,11]),o);o=np.where((dn|(rt&~up))[...,None],o-np.array([13,14,12]),o)
    spot=(R.random((h2,w2))<.007)&~gap;o=np.where(spot[...,None],o-np.array([12,12,10]),o)
    J=np.array([163,150,132.]);o=np.where(gap[...,None],J,o)
    mo=gap&(vn(xs/15.,ys/12.,77)>.80)&(R.random((h2,w2))<.75);o=np.where(mo[...,None],np.array([124,158,86.]),o)
    # a low kerb of flat stones round the edge
    e=edt(np.pad(S2,1,mode='edge'))[1:-1,1:-1];cut=((np.arctan2(ys-h2*.6,xs-w2*.5)*70).astype(int)%7==0)
    kb=(e>0)&(e<=4.2);kc=np.where((e<=1.1)[...,None],np.array([138,124,110.]),np.where((e<=2.3)[...,None],np.array([214,203,182.]),np.array([194,182,162.])));kc=np.where((cut&(e>1.1))[...,None],J,kc);o=np.where(kb[...,None],kc,o)
    big=lambda a: np.repeat(np.repeat(a,2,0),2,1)
    S=np.zeros((H,W),bool);S[:h2*2,:w2*2]=big(S2);q=out.copy();q[:h2*2,:w2*2]=np.where(big(S2)[...,None],big(o),q[:h2*2,:w2*2]);return q,S
def make(src='wground.png',seed=3):
    R=np.random.default_rng(seed);g=np.asarray(Image.open(src).convert('RGB')).astype(float);g0=g;H,W=g.shape[:2];r,gg,b=[g[...,i] for i in range(3)]
    m=(gg>r+8)&(gg>b+14);l,n=label(m,np.ones((3,3)));c=np.bincount(l.ravel());c[0]=0;m=np.isin(l,np.nonzero(c>2600)[0]);m=~np.isin((q:=label(~m)[0]),np.nonzero(np.bincount(q.ravel())<160)[0])&~m;m=~m   # small holes closed, moss between stones left alone
    wob=(vn(np.arange(W)[None]/9.,np.arange(H)[:,None]/7.,31)-.5)*7+(vn(np.arange(W)[None]/3.,np.arange(H)[:,None]/3.,32)-.5)*3;M=dil(m,iterations=3);near=edt(M,return_distances=False,return_indices=True)
    dark=gf(((gg<150)&m).astype(float),5)/np.maximum(gf(m.astype(float),5),.02);dark=np.clip(gf(dark,9)*1.05+(vn(np.arange(W)[None]/46.,np.arange(H)[:,None]/30.,2)-.5)*.34,0,1)
    out=g.copy()
    # the path: flat patches in the game's own golds, two dots wide, and the pebbles and cracks stay
    from scipy.ndimage import median_filter
    PA=ramp('b87820','d48c24','dc982a','e4a62e','eab23a');sand=(r-b>80)&(r>150)&~m;lp=gf(median_filter(g@[.3,.59,.11],5),2.2)[::2,::2];lp=np.repeat(np.repeat(lp,2,0),2,1)[:H,:W];hi,lo_=np.percentile(lp[sand],[92,8]);q=np.clip(np.round((lp-lo_)/(hi-lo_)*3),0,3).astype(int)+1;lq=g@[.3,.59,.11];fine=np.where(lq-lp<-26,-1,0);out[sand]=PA[np.clip(q+fine,0,4)][sand]
    # the square: quiet pale stones, two dots wide like the people, soft joints and no dark lines, so whoever walks here stands out
    from scipy.ndimage import binary_closing as clo
    st=(~m)&(r-b<80)&(b<r+12)&(r>70);st=clo(st&(gf(st.astype(float),6)>.55),iterations=9)&~(sand&(gf(sand.astype(float),5)>.62));l,_=label(st);c=np.bincount(l.ravel());c[0]=0;S=l==c.argmax();S=clo(np.pad(S,12,mode='edge'),iterations=9)[12:-12,12:-12];S=~np.isin((q2:=label(~S)[0]),np.nonzero(np.bincount(q2.ravel())<900)[0])&~S;S=~S;S=dil(S,iterations=3)&~((b>r+12)&(b>gg-20))
    h2,w2=H//2,W//2;S2=S[::2,::2][:h2,:w2];out,S=cobble(out,S2,H,W)
    # the path loses its green fringe first
    out[M]=out[near[0],near[1]][M];e0=edt(m);m0=m;m=((e0-3+wob)>0)&dil(m0,iterations=2);out[ero(m,iterations=2)]=DA[2];hgt=np.zeros((H,W));tt=np.full((H,W),-1.)
    e=edt(m);gyy,gxx=np.gradient(gf(m.astype(float),4));gl=np.hypot(gxx,gyy)+1e-4;ys,xs=np.mgrid[0:H+10:7,0:W:9];xs=(xs+R.integers(-3,4,xs.shape)).ravel();ys=(ys+R.integers(-2,3,ys.shape)).ravel();ok=(xs>=0)&(xs<W)&(ys>=0);xs,ys=xs[ok],ys[ok];ins=m[np.minimum(ys,H-1),xs];xs,ys=xs[ins],ys[ins]
    B=7;fan=R.normal(0,2.7,len(xs)*B);bx=np.repeat(xs,B)+np.round(fan).astype(int);ts=np.repeat(R.normal(0,.62,len(xs)),B);th=np.repeat(R.random(len(xs)),B);by=np.repeat(ys,B)+R.integers(-1,3,len(xs)*B);cy=np.minimum(by,H-1).clip(0);cx=bx.clip(0,W-1);d=dark[cy,cx];ed=e[cy,cx]
    long=vn(bx/38.,by/24.,9);h=5+R.random(len(bx))*2.5+th*3+long*4+d*2-np.abs(fan)*.5-np.clip(5-ed,0,5)*.5;flow=(vn(bx/70.,by/44.,5)-.5)*.95+(vn(bx/16.,by/12.,6)-.5)*.7;lean=flow+fan*.21+R.normal(0,.10,len(bx))
    pal=np.where(R.random(len(bx))<d*1.25-.12,1,0);pal=np.where((R.random(len(bx))<.012+.05*(vn(bx/60.,by/36.,11)>.68)),2,pal);tone=R.normal(0,.10,len(bx))+ts*.45+(vn(bx/40.,by/26.,14)-.5)*1.2
    o=np.argsort(by+R.random(len(by))*.9);bx,by,h,lean,pal,tone=[q[o] for q in (bx,by,h,lean,pal,tone)]
    K=16;t=np.arange(K)[None]/np.maximum(h[:,None],1);use=t<=1;X=np.round(bx[:,None]+lean[:,None]*h[:,None]*.62*t**1.7).astype(int);Y=(by[:,None]-np.arange(K)[None]);idx=np.clip(np.round(1.3+t*2.9+tone[:,None]),0,6).astype(int);P=np.stack([LI,DA,DR])[pal][np.arange(len(bx))[:,None],idx]
    use&=(X>=0)&(X<W)&(Y>=0)&(Y<H);f=np.nonzero(use);yy,xx=Y[f],X[f];out[yy,xx]=P[f];hgt[yy,xx]=t[f]*h[f[0]];tt[yy,xx]=t[f]
    # thick feet for the longer ones, so they read as leaves and not as hair only
    big=(t<.78)&use;f=np.nonzero(big);xx2=np.minimum(X[f]+1,W-1);keep=tt[Y[f],xx2]<=t[f]+.12;yy,xx=Y[f][keep],xx2[keep];out[yy,xx]=P[f][keep]
    # loose blades falling out over the path, and a few clumps that wandered off
    ey,ex=np.nonzero(m&(e<=2.2));k=np.repeat(np.nonzero(R.random(len(ex))<.62)[0],3);ex,ey=ex[k],ey[k];vx=-gxx[ey,ex]/gl[ey,ex]+R.normal(0,.42,len(ex));vy=-gyy[ey,ex]/gl[ey,ex]*.85-.42+R.normal(0,.22,len(ex));L=3.5+R.random(len(ex))*6.5;t=np.arange(12)[None]/L[:,None];X=np.round(ex[:,None]+vx[:,None]*L[:,None]*t).astype(int);Y=np.round(ey[:,None]+vy[:,None]*L[:,None]*t+2.6*t**2).astype(int)
    pal=(R.random(len(ex))<dark[ey,ex]*1.1-.05).astype(int);tn=R.normal(0,.6,len(ex));use=(t<=1)&(X>=0)&(X<W)&(Y>=0)&(Y<H);idx=np.clip(np.round(1.3+t*3.3+tn[:,None]),0,6).astype(int);P=np.stack([LI,DA])[pal][np.arange(len(ex))[:,None],idx];f=np.nonzero(use);out[Y[f],X[f]]=P[f];hgt[Y[f],X[f]]=t[f]*4+1;tt[Y[f],X[f]]=np.maximum(t[f],.35)
    far=edt(~m);cx=R.integers(6,W-6,26000);cy=R.integers(14,H-4,26000);q=far[cy,cx];s=(q>2)&(q<12)&(R.random(26000)<.17*(1-q/13))&(vn(cx/22.,cy/16.,41)>.45)
    for x,y in sorted(zip(cx[s],cy[s]),key=lambda p:p[1]):
        dk=dark[y,x]>.5;pp=DA if dk else LI
        for i in range(R.integers(4,10)):
            x0=x+int(round(R.normal(0,2)));L=3+R.random()*5;ln=(x0-x)*.22+R.normal(0,.25);tn=R.normal(0,.6)
            for k in range(int(L)): t=k/L;X_=int(round(x0+ln*L*t));X_=min(max(X_,0),W-1);Y_=max(y-k,0);out[Y_,X_]=pp[int(np.clip(round(1.2+t*3.6+tn),0,6))];tt[Y_,X_]=max(t,.3);hgt[Y_,X_]=k*.7
    # moss between the stones wears the same greens
    ms=(gg>r+8)&(gg>b+14)&(tt<0)&~M&~S;lm=(g@[.3,.59,.11])/255;out[ms]=LI[np.clip((lm[ms]*8.5-1).round(),0,5).astype(int)]
    G=tt>=0
    # tiny flowers and seed heads here and there, in groups
    fx=R.integers(6,W-6,5200);fy=R.integers(6,H-6,5200);k=(vn(fx/40.,fy/28.,21)>.50)&(e[fy,fx]>7)&(R.random(5200)<.42);D=[]
    for x,y in zip(fx[k],fy[k]):
        if any(abs(x-a)<9 and abs(y-b)<8 for a,b in D): continue
        D.append((x,y));c=FL[int(vn(x/70.,y/50.,23)*2.99)];mid=np.array((255,206,84)) if c[2]>150 else np.array((240,150,70));big=R.random()<.80
        for dx,dy in ([(a,b) for a in range(-2,3) for b in range(-2,3) if 0<abs(a)+abs(b)<4 and not(abs(a)==2 and abs(b)==2)] if big else [(1,0),(-1,0),(0,1),(0,-1)]):
            if big and abs(dx)==1 and abs(dy)==1: q=c*.93
            elif big and abs(dx)+abs(dy)==3: continue
            else: q=c*(1 if dy<=0 else .90)
            out[y+dy,x+dx]=q
        out[y,x]=mid;tt[y-2:y+3,x-2:x+3]=1.
    # the grass stands a little higher than the path: soft shade under its edge
    sh=np.roll(np.roll(G,4,0),2,1).astype(float)*.55+np.roll(np.roll(G,2,0),1,1)*.45;sh=np.repeat(np.repeat(sh[::2,::2],2,0),2,1)[:H,:W]*(~G);out=np.where(G[...,None],out,out*(1-.30*sh[...,None])+np.array([150,100,170])*.24*sh[...,None])
    p=np.pad(np.where(G,hgt*.06,0)+(out@[.3,.59,.11])/255*np.where(G,.3,3.0),1,mode='edge');nx=-(p[1:-1,2:]-p[1:-1,:-2])/2;ny=(p[2:,1:-1]-p[:-2,1:-1])/2;l=np.sqrt(nx*nx+ny*ny+1);N=np.zeros((H,W,3));N[...,0]=np.round((nx/l*.5+.5)*63)*4;N[...,1]=np.round((ny/l*.5+.5)*63)*4;N[...,2]=np.where(G,4+np.round((1-np.clip(tt,0,1))*9)*4,0)
    N[S&~G,:2]=128
    return np.clip(out,0,255).astype('uint8'),N.astype('uint8'),m,edt(m),dark
def tuft(seed,dk,tall=1.):
    R=np.random.default_rng(seed);w,h=34,34;a=np.zeros((h,w,4),'uint8');z=np.zeros((h,w));n=int(R.integers(15,26));B=sorted([(R.normal(0,4.2),R.random()*4) for _ in range(n)],key=lambda q:q[1])
    for i,(x,dy) in enumerate(B):
        L=(10+R.random()*11-abs(x)*.55)*tall;ln=x*.085+R.normal(0,.16);pal=[LI,DA,DR][2 if R.random()<.10 else int(R.random()<(.8 if dk else .12))];tn=R.normal(0,.5)
        for k in range(int(L)):
            t=k/L;px=int(round(17+x+ln*L*t**1.7));py=int(h-5+dy-k*(1-.18*t*abs(ln)))
            for q in range(2 if (t<.55 and L>12) else 1):
                if 0<=px+q<w and 0<=py<h: a[py,px+q,:3]=pal[int(np.clip(round(.7+t*4.4+tn-q*.6),0,6))];a[py,px+q,3]=255;z[py,px+q]=t*L*.5+i*.12
        if R.random()<.13 and L>13 and 1<px<w-2 and py>2: a[py-1:py+2,px,:3]=DR[5];a[py-1:py+2,px,3]=255
    p=np.pad(z,1,mode='edge');nx=-(p[1:-1,2:]-p[1:-1,:-2])/2;ny=(p[2:,1:-1]-p[:-2,1:-1])/2;l=np.sqrt(nx*nx+ny*ny+1);N=np.zeros((h,w,4),'uint8');N[...,0]=(nx/l*.5+.5)*255;N[...,1]=(ny/l*.5+.5)*255;N[...,3]=255;return a,N
if __name__=='__main__':
    o,n,m,e,d=make();Image.fromarray(o).save('g.png');Image.fromarray(n).save('gn.png');im=Image.new('RGB',(1800,1120));im.paste(Image.open('wground.png').convert('RGB').crop((330,360,930,560)).resize((1800,600),0).crop((0,0,1800,300)),(0,0));im.paste(Image.fromarray(o).crop((330,360,930,630)).resize((1800,810),0),(0,310));im.save('gsee.png')
