# the new things, each on its own piece of new ground. Run from the ray folder
import sys,json,os,numpy as np
sys.path.insert(0,'.')
from PIL import Image
import soil,grassf,beast,chibi2 as chibi
OUT='../review/raw/';G=np.asarray(Image.open('far/a/ground.png').convert('RGB'));GN=np.asarray(Image.open('far/a/groundn.png').convert('RGBA'))[...,:G.shape[2]] if 0 else np.asarray(Image.open('far/a/groundn.png'));FLAT=Image.open('ch/farm_flat.png').convert('RGB');VG=np.asarray(Image.open('all/a/ground.png').convert('RGB'))
R=np.random.default_rng(5);TU=[Image.fromarray(grassf.tuft(50+i,i%2,1.+.22*(i%3))[0]) for i in range(12)];TU=[t.crop(t.getbbox()) for t in TU]
P={};C={};nseed=0
def land(w,h,y0=None):
    global nseed;nseed+=1;X0=1140+(nseed*97)%max(1,700-w);Y0=8+(nseed*61)%max(1,385-h);return G[Y0:Y0+h,X0:X0+w].copy(),GN[Y0:Y0+h,X0:X0+w].copy()
def pv(k):
    a=Image.open(k+'.png').convert('RGBA');f=k+'_pv.png'
    if os.path.exists(f):
        v=np.asarray(Image.open(f).convert('RGB'));a=np.asarray(a).copy()
        if v.shape[:2]==a.shape[:2]: a[...,:3]=v
        a=Image.fromarray(a)
    return a.crop(a.getbbox())
def shadow(im,cx,y,w):   # steps of two dots, like everything else
    a=np.asarray(im).astype(float).copy();h=max(6,int(w*.3))//2*2
    for j in range(0,h,2):
        q=np.sqrt(max(0,1-((j+1-h/2)/(h/2))**2))*w/2;x0,x1=int(cx-q)//2*2,int(cx+q)//2*2;Y=int(y-h/2)//2*2+j
        if 0<=Y<a.shape[0]-1: a[Y:Y+2,max(0,x0):max(0,x1),:3]=a[Y:Y+2,max(0,x0):max(0,x1),:3]*.70+np.array([12,8,36])*.3
    return Image.fromarray(a.astype('uint8'))
def tufts(im,free,n):   # long grass where nothing stands
    L=[];W,H=im.size
    for _ in range(n*6):
        if len(L)>=n: break
        x,y=int(R.integers(4,W-4)),int(R.integers(16,H-2))
        if free(x,y) and all(abs(x-a)>12 or abs(y-b)>7 for a,b in L): L.append((x,y))
    for x,y in sorted(L,key=lambda q:q[1]): t=TU[int(R.integers(0,len(TU)))];im.alpha_composite(t,(max(0,min(W-t.width,x-t.width//2)),max(0,y-t.height+2)))
    return im
def person(k='siti',d=0,f=8): a=chibi.sheet(k).crop((f*32,d*42,f*32+32,d*42+42));return a.crop(a.getbbox())
def stand(L,pad=26,man=0,minw=192,minh=128,sh=.8,fr=None,gap=22):   # things in a row on grass
    W=sum(a.width for a in L)+gap*(len(L)-1)+pad*2+(56 if man else 0);W=max(minw,-(-W//16)*16);H=max(minh,-(-(max(a.height for a in L)+52)//16)*16);o,n=land(W,H);im=Image.fromarray(o).convert('RGBA');base=H-26;x=(W-(56 if man else 0)-sum(a.width for a in L)-gap*(len(L)-1))//2;at=[]
    for a in L: at.append((a,x));x+=a.width+gap
    x0,x1=at[0][1]-8,at[-1][1]+at[-1][0].width+8;im=tufts(im,lambda x,y:y<base-14 or x<x0 or x>x1 or y>base+16,max(4,W*H//5200))
    for a,x in at:
        if sh: im=shadow(im,x+a.width/2,base-2,int(a.width*sh))
    for a,x in at: im.alpha_composite(a,(int(x),base-a.height))
    if man: p=person();q=at[-1][1]+at[-1][0].width+18;im=shadow(im,q+p.width/2,base+3,26);im.alpha_composite(p,(q,base+4-p.height))
    return im.convert('RGB')
def pic(im,label='',u=2,fit=0): k='n%d'%len(P);P[k]=im.convert('RGB');return [k,label,u]+([1] if fit else [])
def add(cid,*pics): C.setdefault(cid,[]).extend(pics)
# ---- crops: ten ripe plants on wet soil, like the old picture
PRE='f/d'
def plants(k,cols=5,rows=2,w=7,h=7,wet=1,ks=None,pond=0):
    o,n=land(w*32,h*32);cells=[(32+i*32,(h-3)*32+j*32) for j in range(rows) for i in range(cols)];o,n,S=soil.bed(o,n,cells,cells if wet else [],3+nseed) if not pond else (lambda q:(q[0],q[1],q[3]))(soil.paddy(o,n,np.zeros(o.shape[:2],bool),cells+[(c[0],c[1]-14) for c in cells],3+nseed));rad={'corn':12,'sunf':10,'tomato':12,'eggp':13,'straw':12,'cabb':13,'pine':14,'melon':15,'pump':15,'carrot':10,'chili':11}.get(k,9);pt=[(x+16+int(R.integers(-1,2))*2,y+27+int(R.integers(-1,2)),i) for i,(x,y) in enumerate(cells)];o=soil.shade(o,[(x,y,rad) for x,y,i in pt]);im=Image.fromarray(o).convert('RGBA');im=tufts(im,lambda x,y:not S[max(0,y-10):y+12,max(0,x-10):x+10].any(),22)
    for x,y,i in pt: a=Image.open(f'{PRE}_{(ks or [k+"0",k+"1"])[(i+i//cols)%2]}.png').convert('RGBA');a=a.crop(a.getbbox());im.alpha_composite(a,(max(0,x-a.width//2),max(0,y-a.height)))
    return im
