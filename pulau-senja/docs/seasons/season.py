# the same farm in four tropical seasons, each with ONE colour of its own. A test picture, not the game
import re,os,shutil,numpy as np
from PIL import Image
R='/tmp/claude-0/s/907762999358/scratchpad/ray/';h=open(R+'folk/scene.h').read()
IT=[tuple(map(int,t.split(','))) for t in re.findall(r'\{([\d,\-]+)\}',re.search(r'IT\[\]=\{(.*?)\};',h,re.S).group(1))]
A0=np.asarray(Image.open(R+'folk/a/atlas.png').convert('RGBA')).astype(float);G0=np.asarray(Image.open(R+'folk/a/ground.png').convert('RGBA')).astype(float);W0=np.asarray(Image.open(R+'folk/a/water.png').convert('RGB')).copy()
lum=lambda a:a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
green=lambda a:(a[...,1]>a[...,0]+8)&(a[...,1]>a[...,2]+8)
hx=lambda s:np.array([[int(c[i:i+2],16) for i in (0,2,4)] for c in s.split()],float)
def ramp(a,m,cols,lo=25,hi=200,mix=1):   # keep the pixels, change the paint: each brightness step gets its own colour
    c=hx(cols);n=len(c);l=lum(a);k=np.clip(((l-lo)/(hi-lo)*n).astype(int),0,n-1);o=a.copy();o[...,:3][m]=o[...,:3][m]*(1-mix)+c[k][m]*mix;return o
rects={(t[0],t[1],t[4],t[5]):0 for t in IT}
trees=[];palms=[]
for (u,v,w,hh) in rects:
    s=A0[v:v+hh,u:u+w];al=s[...,3]>0;g=(green(s)&al).sum()/max(1,al.sum())
    if hh>100 and w>90 and g>.5: (trees if g>.5 else palms).append((u,v,w,hh,round(g,2)))
print(len(trees),trees)

BROAD=[0,1,2,3,4,5,7,11,13,15,16,17,18];PALM=[6,8,9,10,12,14,19]
gg=green(G0)&(W0[...,0]<128);q=np.percentile(lum(G0)[gg],(3,97));print('grass light',q)
def paint_tree(a,i,cols,all_=1,lo=30,hi=170,part=1.,seed=0):
    u,v,w,hh=trees[i][:4];s=a[v:v+hh,u:u+w].copy();al=s[...,3]>0;top=np.zeros(al.shape,bool);top[:int(hh*.70)]=1
    br=(s[...,0]>s[...,1]+12)&(s[...,2]<110)&(np.arange(hh)[:,None]>hh*.52)&(np.abs(np.arange(w)[None,:]-w/2)<w*.15)   # bark
    m=al&(green(s)|(top&~br&bool(all_)))&(lum(s)>24)
    if part<1:   # blossom in clumps of 6 x 6, some leaves stay
        R_=np.random.default_rng(i+seed);c=R_.random((hh//6+1,w//6+1));c=(c+np.roll(c,1,0)+np.roll(c,1,1))/3;t=np.quantile(c,part);m&=np.kron(c<t,np.ones((6,6),bool))[:hh,:w]
    a[v:v+hh,u:u+w]=ramp(s,m,cols,lo,hi)
def tufts(a,cols,lo=60,hi=190,flowers=0):
    for t in IT:
        if t[5]<=46 and t[9]==5:
            u,v,w,hh=t[0],t[1],t[4],t[5];s=A0[v:v+hh,u:u+w].copy();m=(s[...,3]>0)&green(s);a[v:v+hh,u:u+w]=ramp(s,m,cols,lo,hi)
def ground(cols,path=None,shift=0):
    g=ramp(G0,gg,cols,q[0],q[1]);
    if path is not None: m=~gg&(W0[...,0]<128)&(G0[...,0]>G0[...,2]+40);g[...,:3][m]=np.clip(g[...,:3][m]*np.array(path),0,255)
    return g
def petals(g,cols,n,seed=3,near=None):
    R_=np.random.default_rng(seed);H_,W_=g.shape[:2];c=hx(cols);P=[]
    for t in IT:
        k=[i for i,r in enumerate(trees) if r[:2]==(t[0],t[1]) and r[2:4]==(t[4],t[5])]
        if k and k[0] in BROAD:
            for _ in range(n): P.append((t[2]+t[4]/2+R_.normal()*t[4]*.42,t[3]+t[5]+R_.normal()*26-8))
    for _ in range(n*14): P.append((R_.random()*W_,R_.random()*H_))
    for x,y in P:
        x,y=int(x)//2*2,int(y)//2*2
        if 2<x<W_-4 and 2<y<H_-4 and W0[y,x,0]<128: g[y:y+2,x:x+(2 if R_.random()<.6 else 4),:3]=c[R_.integers(len(c))]
    return g
def blob(W,x,y,rx,ry,seed):
    R_=np.random.default_rng(seed);H_,W_=W.shape[:2];a=R_.random(12)*.34+.80
    for yy in range((y-ry*13//10)//2*2,y+ry*13//10,2):
        for xx in range((x-rx*13//10)//2*2,x+rx*13//10,2):
            if not(0<=xx<W_-2 and 0<=yy<H_-2): continue
            th=(np.arctan2((yy-y)/ry,(xx-x)/rx)/6.2832%1)*12;k=int(th);f=th-k;r=a[k]*(1-f)+a[(k+1)%12]*f
            if ((xx-x)/rx)**2+((yy-y)/ry)**2<r*r: W[yy:yy+2,xx:xx+2,0]=255
def save(n,a,g,w=W0):
    d=R+'sea%d/'%n;os.makedirs(d+'a',exist_ok=True)
    if w is not W0:
        dist=np.zeros(w.shape[:2]);wm=w[...,0]>0
        for y in range(1,w.shape[0]): dist[y]=np.where(wm[y],np.minimum(dist[y-1]+1,10),0)
        new=wm&(W0[...,0]<128);w[...,1]=np.where(new,dist,w[...,1]);w[...,2]=np.where(new,0,w[...,2])
    Image.fromarray(np.clip(a,0,255).astype('uint8')).save(d+'a/atlas.png');Image.fromarray(np.clip(g,0,255).astype('uint8')).save(d+'a/ground.png');Image.fromarray(w).save(d+'a/water.png')
    for f in ('atlasn.png','groundn.png','font.ttf'): shutil.copy(R+'folk/a/'+f,d+'a/'+f)
PINK='7a2f5c b14a7e dd6f9e f39abb ffc2d4 ffe4ea';YEL='8a5210 c07a14 e8a41c fcc934 ffe26a fff3b0';WHT='6f6f8c a3a3bd cfcbdc ece6ec fdf8f4 ffffff'
RED='5c1418 961f1e cc3520 ee5a26 ff8438 ffb45c';OLIVE='3a4218 5a601e 7a7a28 9c9434 bcb04a d8cc70'
# 1 the trees flower before the leaves come
a=A0.copy()
for j,i in enumerate(BROAD): paint_tree(a,i,(PINK,WHT,YEL)[(0,1,0,0,0,0,0,0,2,0,0,0,0)[j]],part=2)
FR='2f7a2c 44962f 5fb236 82c93f a4dc58';tufts(a,FR);save(1,a,petals(ground('3f8f34 52a63a 69bb42 86cd52 a3dc68'),'ff9ec0 ffd0de fff0f4 ffe07a',46))
# 2 dry: gold grass, flame trees
a=A0.copy()
for j,i in enumerate(BROAD): paint_tree(a,i,(RED,OLIVE)[(0,0,1,0,0,0,0,0,1,1,1,1,1)[j]],part=.95)
for i in PALM: paint_tree(a,i,'3f4a1a 66701f 8c8c2a b2a83c d4c65c',0)
ST='8a6420 b0842c cfa53c e6c25a f4dc86';tufts(a,ST);save(2,a,petals(ground('a67a2c bf9236 d3aa45 e4c05a f0d47a',(1.06,.98,.92)),'e8502a ff8a3c c43a20',22))
# 3 monsoon: deep blue green, water everywhere
a=A0.copy()
for i in BROAD: paint_tree(a,i,'0f4a58 14706c 1c9278 2fb486 5cd09a a4ecb8',0)
for i in PALM: paint_tree(a,i,'10505c 188070 28a47c 50c892 9ce8b0',0)
tufts(a,'1c8a50 2ca45e 48bc72 74d48e a8ecb0');w=W0.copy();R_=np.random.default_rng(11);H_,W_=w.shape[:2];n=0
path=~gg&(W0[...,0]<128)&(G0[...,0]>150)
while n<64:
    x,y=int(R_.integers(20,W_-20)),int(R_.integers(60,H_-20))
    if path[y,x]: blob(w,x,y,int(R_.integers(14,44)),int(R_.integers(7,15)),n);n+=1
for k,(x,y,rx,ry) in enumerate(((960,250,110,48),(1250,350,170,60),(1160,480,60,30),(1480,470,120,50),(900,380,60,22),(1500,560,90,34),(760,250,70,26),(1330,900,150,50),(300,560,80,30),(1650,380,70,30),(1240,200,60,24))): blob(w,x,y,rx,ry,90+k)
g=ground('1c8a4c 2a9e58 3cb468 5cca80 8ce0a0',(.96,.94,1.0));nw=(w[...,0]>0)&(W0[...,0]<128)
yy,xx=np.mgrid[0:H_,0:W_];b=hx('3f9fd8 54b4e4 6cc6ee');g[...,:3][nw]=b[((yy//10+(xx//34)%3)%3)][nw]   # sky in the flood water
save(3,a,g,w)
# 4 the glow: made up. The days are short, the plants shine by themselves
a=A0.copy()
GT='0f3a6a 148aa8 1cc4c4 58ecd4 a8ffe6 f0fffa';GV='4a1a80 8a34c0 c858e8 f088f8 ffb8ff fff0ff'
for j,i in enumerate(BROAD): paint_tree(a,i,(GT,GV)[(0,1,0,1,0,1,1,1,0,0,0,1,0)[j]],lo=30,hi=150)
for i in PALM: paint_tree(a,i,'10264e 17507c 1f86a0 3cc4b8 90f0d8',0)
tufts(a,'1f4a8c 2c6cae 4490cc 74bce4 b8ecff');g=ground('1c3a78 24508e 2e68a4 4084ba 60a4d0',(.98,.86,1.16))
R_=np.random.default_rng(5);SH=["..ccc..",".cwccc.","ccccccc","ddddddd","..www..","..www.."];spots=[]
for t in IT:
    k=[i for i,q_ in enumerate(trees) if q_[:2]==(t[0],t[1]) and q_[2:4]==(t[4],t[5])]
    if k:
        for _ in range(3): spots.append((int(t[2]+t[4]/2+R_.normal()*46),int(t[3]+t[5]+R_.integers(-6,26))))
for _ in range(60): spots.append((int(R_.integers(20,W0.shape[1]-20)),int(R_.integers(60,W0.shape[0]-20))))
ok=[]
for x,y in spots:
    x,y=x//2*2,y//2*2
    if not(20<x<W0.shape[1]-20 and 20<y<W0.shape[0]-10 and gg[y,x] and gg[y-8,x+8]): continue
    ok.append((x,y));P_=dict(zip('cwd',hx(('5af0e0 eafff8 1f8fa8','ff9af0 fff0ff a040b0','a8ff8a f8ffe0 3a9a50')[len(ok)%3])))
    for jy,row in enumerate(SH):
        for jx,ch in enumerate(row):
            if ch!='.': g[y-12+jy*2:y-10+jy*2,x-7+jx*2:x-5+jx*2,:3]=P_[ch]
open(R+'glow.h','w').write('static const short GL[][2]={'+','.join('{%d,%d}'%p for p in ok)+'};\n#define NGL %d\n'%len(ok));print('mushrooms',len(ok))
save(4,a,petals(g,'7af0e0 d49cff c4ffe8',16))
