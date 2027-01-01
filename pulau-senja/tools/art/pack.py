# Everything the game shows from art/two is made here. See README.md. The last step of make.sh
# packs every new picture for the game itself: python pack_two.py. Writes art/two/*.png and map.json. All sizes in fine dots, two for each old pixel
import json,os,sys,glob,numpy as np
from PIL import Image
OUT='../../art/two/';L={}
def load(p): return np.asarray(Image.open(p).convert('RGBA')).copy()
def put(k,a,ax,ay,crop=1):
    if crop:
        ys,xs=np.nonzero(a[...,3]>8)
        if not len(xs): return
        x0,x1,y0,y1=int(xs.min()),int(xs.max())+1,int(ys.min()),int(ys.max())+1;x0-=x0&1;y0-=y0&1;a=a[y0:y1,x0:x1];ax-=x0;ay-=y0
    a=a.copy();a[a[...,3]<100]=0;a[a[...,3]>=100,3]=255;L[k]=(a,round(float(ax),1),round(float(ay),1))
def day(p,sat=1.06):   # the picture in daylight; what glows after dark comes out as a second picture
    a=load(p+'.png');n=load(p+'_n.png');v=load(p+'_pv.png') if os.path.exists(p+'_pv.png') else a;v=v if v.shape==a.shape else a;gl=(n[...,2]>128)&(a[...,3]>8);c=np.where(gl[...,None],a[...,:3].astype(float),v[...,:3].astype(float));g=c.mean(-1,keepdims=True);c=np.clip(g+(c-g)*sat,0,255);o=a.copy();o[...,:3]=c
    lum=(a[...,:3]@np.array([.3,.59,.11]))/255.;W=np.array([[196,104,40],[238,150,60],[255,196,96],[255,224,140],[255,244,196]],float);w=np.zeros_like(a);w[...,:3]=W[np.clip((lum*5.4-.6).round(),0,4).astype(int)];w[...,3]=np.where(gl,255,0);return o,w
def vox(k,p,sat=1.06,house=0,mid=100.5):
    if not os.path.exists(p+'.png'): print('missing',p);return
    a,w=day(p,sat);j=json.load(open(p+'.json')) if os.path.exists(p+'.json') else dict(foot=240 if p[0]=='o' else 260,mx=40);ax=j['mx'] if house else j['mx']+mid;put(k,a,ax,j['foot'])
    if (w[...,3]>0).sum()>6: put(k+'*',w,ax,j['foot'])
    if house: LAMP[k]=[[round(x-j['mx']),round(y-j['foot']),round(g-j['foot']),0 if r=='w' else round(r)] for x,y,g,r in j['lights']];SMOKE[k]=[[round(x-j['mx']),round(y-j['foot'])] for x,y in j['smoke']]
LAMP,SMOKE={},{}
def flat(k,p,w=None):
    a=load(p+'.png');a=a[:,:w] if w else a;ys,xs=np.nonzero(a[...,3]>8);put(k,a,(int(xs.min())+int(xs.max())+1)/2,int(ys.max())+1)
for p in sorted(glob.glob('b3/*_pv.png')): k=p[3:-7];vox('b/'+k,'b3/'+k,house=1)
VO='ball bench board bunt cart gate lamp pole pots stallr stallt statue trishaw trough well planto plantp plantw stump'.split()
for p in sorted(glob.glob('o/*.png')):
    k=p[2:-4]
    if k.endswith(('_n','_pv')): continue
    if k.startswith('r_'): vox('r/'+k[2:],p[:-4]) if os.path.exists(p[:-4]+'.json') else flat('r/'+k[2:],p[:-4])
    elif k in('blue','brown','bee','moth'):
        a=load(p);w={'blue':32,'brown':32,'bee':24,'moth':22}[k]
        for i in range(a.shape[1]//w): put(f'p/{k}/{i}',a[:,i*w:i*w+w],w/2,a.shape[0],0)
    elif k in ('fern1','fern2'): pass
    elif os.path.exists(p[:-4]+'.json') and load(p).shape[1]>200: vox('p/'+k,p[:-4])
    else: flat('p/'+k,p[:-4])
for k in 'bales barrow clothes fence2 fpost frail fside gate2 harvest hive2 htrough mailbox nameb2 nest2 roll scare sellbox sprink2 wtrough'.split(): vox('p/'+k.rstrip('2') if k not in('gate2',) else 'p/gate2','f/'+k)
for p in sorted(glob.glob('p2/*_pv.png')): k=p[3:-7];vox('p/'+k,'p2/'+k)
for p in sorted(glob.glob('p2/*.png')):
    k=p[3:-4]
    if not k.endswith(('_n','_pv')) and not os.path.exists(f'p2/{k}_pv.png'): flat('p/'+k,p[:-4])
for p in sorted(glob.glob('f/[cd]_*.png')):
    k=p[2:-4]
    if not k.endswith(('_n','_pv')): flat(k[0]+'/'+k[2:],p[:-4])
import beast,beast2
for k in beast.A:
    a,w=beast.sheet(k);a=np.asarray(a);n=a.shape[1]//w
    for i in range(n//2): put(f'a/{k}/{i}',a[:,(i+n//2)*w:(i+n//2)*w+w],w/2,a.shape[0],0)
    cols=np.nonzero((a[...,3]>8).any(0))[0];ys=np.nonzero((a[:,:w,3]>8).any(1))[0];
    for i in range(n//2): q=L[f'a/{k}/{i}'];L[f'a/{k}/{i}']=(q[0],q[1],int(ys.max())+1)
for p in sorted(glob.glob('two/g_*.png')): flat('g/'+p[6:-4],p[:-4])
for p in sorted(glob.glob('two/p_*.png')): flat('p/'+p[6:-4],p[:-4])
for p in sorted(glob.glob('wt/*.png')): a=load(p);put('w/'+p[3:-4],a,a.shape[1]/2,a.shape[0]-(17 if 'hole' in p else 6))
# ---- true sizes, measured against a grown-up of 76 dots: what the kit built again, what was drawn in double dots and shrinks to single ones, and the big animals
for p in sorted(glob.glob('p3/*_pv.png')): k=p[3:-7];L.pop('p/'+k+'*',0);vox('p/'+k,'p3/'+k)
def sub(a):   # the double dots of a picture, once each
    best=None
    for oy in (0,1):
        for ox in (0,1):
            q=np.pad(a,((oy,0),(ox,0),(0,0)));q=np.pad(q,((0,q.shape[0]&1),(0,q.shape[1]&1),(0,0)));v=[q[i::2,j::2] for i in (0,1) for j in (0,1)];e=sum(int((v[0]!=w).any(-1).sum()) for w in v[1:])
            if best is None or e<best[0]: best=(e,v[0] if (v[0][...,3]>0).sum()>=(v[3][...,3]>0).sum() else v[3],ox,oy)
    return best
def epx3(q):   # every dot becomes three by three, with its corners cut the way a pixel painter would
    P=np.pad(q,((1,1),(1,1),(0,0))).astype(int);E=P[1:-1,1:-1];g=lambda dy,dx:P[1+dy:P.shape[0]-1+dy,1+dx:P.shape[1]-1+dx];A,B,C,D,F,G,H,I=g(-1,-1),g(-1,0),g(-1,1),g(0,-1),g(0,1),g(1,-1),g(1,0),g(1,1);eq=lambda x,y:(x==y).all(-1);w=lambda c,x,y:np.where(c[...,None],x,y);ok=~eq(B,H)&~eq(D,F);o=np.zeros((q.shape[0]*3,q.shape[1]*3,4),int)
    o[0::3,0::3]=w(ok&eq(D,B),D,E);o[0::3,1::3]=w(ok&(eq(D,B)&~eq(E,C)|eq(B,F)&~eq(E,A)),B,E);o[0::3,2::3]=w(ok&eq(B,F),F,E);o[1::3,0::3]=w(ok&(eq(D,B)&~eq(E,G)|eq(D,H)&~eq(E,A)),D,E);o[1::3,1::3]=E;o[1::3,2::3]=w(ok&(eq(B,F)&~eq(E,I)|eq(H,F)&~eq(E,C)),F,E);o[2::3,0::3]=w(ok&eq(D,H),D,E);o[2::3,1::3]=w(ok&(eq(D,H)&~eq(E,I)|eq(H,F)&~eq(E,G)),H,E);o[2::3,2::3]=w(ok&eq(H,F),F,E);return o.astype('uint8')
def to(k,s):   # any size: blow it up, then every new dot takes the colour that covers most of it. No blur, no new colours
    a,ax,ay=L[k];e,q,ox,oy=sub(a);b=epx3(epx3(q));q8=b.reshape(-1,4);u,ix=np.unique(q8,axis=0,return_inverse=True);ix=ix.reshape(b.shape[:2]);h,w=max(1,round(q.shape[0]*2*s)),max(1,round(q.shape[1]*2*s));best=np.full((h,w),-1.);out=np.zeros((h,w,4),'uint8')
    for i,c in enumerate(u):
        m=np.asarray(Image.fromarray(((ix==i)*255).astype('uint8')).resize((w,h),Image.BOX)).astype(float)*(1 if c[3] else 1.04);t=m>best;best[t]=m[t];out[t]=c
    put(k,out,(ax+ox)*s,(ay+oy)*s,0)
# measured against how a farm game reads: a small thing is about half as tall as a person, however small it is in life; the order between things stays true
TALL={'a/hen':20,'a/duck':19,'a/rabbit':19,'a/quail':15,'a/catsit':19,'a/catnap':11,'a/cat':20,'a/blackcat':20,'a/greycat':20,'a/dog':27,'a/spotdog':27,'a/goat':31,'a/sheep':31,'a/peafowl':27,'a/monkey':25,'a/donkey':34,'a/cow':33,'a/buff':37,'a/silkworm':9,
 'p/blue':13,'p/brown':13,'p/moth':10,'p/bee/':9,'p/candy':17,'p/coral':17,'p/daisy':16,'p/lilac':18,'p/marig':17,'p/rosy':17,'p/sunny':18,'p/tulip':18,'p/violet':16,'p/dande':16,
 'd/carrot':21,'d/daikon':23,'d/shallot':20,'d/mustard':22,'d/sweetp':20,'d/melon':25,'d/chili':27,'c/chili':27,'c/eggp':28,'c/zz':1}   # how high the visible part is, in old dots; a grown-up is 36
SIZE={'c/straw':1.1,'c/pump':1.05,'c/cabb':1.1,'p/fern':.9,'p/lily':.85,'p/spiral':.85,'p/thistle':.9,'p/aroid':.9,'p/penny':.85,'p/clover':.85,'p/rock1':.75,'p/rock2':.75,'p/rock3':.75}
seen={}
for k in list(L):
    if '*' in k: continue
    h=next((h for h in list(TALL)+list(SIZE) if k.startswith(h)),None)
    if not h: continue
    base=h+k[len(h):].split('/')[0].rstrip('0123456789')
    if base not in seen: ys=np.nonzero(L[k][0][...,3].max(1)>40)[0];seen[base]=TALL[h]*2/(ys[-1]-ys[0]+1) if h in TALL else SIZE[h]
    if abs(seen[base]-1)>.04: to(k,seen[base])
print({k:round(v,2) for k,v in seen.items()})
for p in sorted(glob.glob('o3/x_*.json')):   # the insides of every other room: room4.py and room5.py. The codes of the four colours that change stay exact
    k=p[5:-5];j=json.load(open(p));put('x/'+k,load(p[:-5]+'.png'),j['ax'],j['ay'])
    if os.path.exists(p[:-5]+'_w.png'): put('x/'+k+'*',load(p[:-5]+'_w.png'),j['ax'],j['ay'])
for p in sorted(glob.glob('f2/*.png')): k=p[3:-4];a=load(p);put('i/'+k,a,a.shape[1]/2,a.shape[0]/2)   # the fish: big, and _s for the bag (fishes.py)
# ---- sheets, 256 colours each: things that look alike share a sheet
GR=[('fish',lambda k:k[0]=='i'),('builds',lambda k:k[0]=='b' and '!' not in k),('broken',lambda k:k[0]=='b' and '!' in k),('rooms',lambda k:k[0]=='r'),('rooms2',lambda k:k[0]=='x' and k[2:4]!='w_'),('walls',lambda k:k[:4]=='x/w_'),('things',lambda k:k[0] in 'pag'),('crops',lambda k:k[0] in 'cd'),('winter',lambda k:k[0]=='w')]
M={};A=[]
for name,ok in GR:
    ks=[k for k in L if ok(k)]
    if not ks: continue
    W=1024 if name!='builds' and name!='broken' else 1536;ks.sort(key=lambda k:(-L[k][0].shape[0],k));x=y=h=0;pos={}
    for k in ks:
        a=L[k][0]
        if x+a.shape[1]+1>W: x=0;y+=h+1;h=0
        pos[k]=(x,y);x+=a.shape[1]+1;h=max(h,a.shape[0])
    S=np.zeros((y+h,W,4),'uint8')
    for k in ks: a=L[k][0];X,Y=pos[k];S[Y:Y+a.shape[0],X:X+a.shape[1]]=a;M[k]=[len(A),X,Y,a.shape[1],a.shape[0],L[k][1],L[k][2]]
    im=Image.fromarray(S);q=im.quantize(256,method=Image.Quantize.FASTOCTREE,dither=0) if 0 else None
    code=(S[...,3]>0)&(S[...,1]==255)&(S[...,0]>=1)&(S[...,0]<=4)&(S[...,2]<24);used=sorted({(int(a),int(c)) for a,c in zip(S[code][:,0],S[code][:,2])});N=255-len(used);v=S[(S[...,3]>0)&~code][:,:3];q=np.zeros((1,len(v),3),'uint8');q[0]=v
    p=(Image.fromarray(q) if used else Image.fromarray(S[...,:3])).quantize(N,method=Image.Quantize.MEDIANCUT,kmeans=2,dither=Image.Dither.NONE);pq=(p.getpalette()+[0]*768)[:N*3];idx=np.zeros(S.shape[:2],'uint8')
    if used:
        idx[(S[...,3]>0)&~code]=np.asarray(p)[0]+1
        for n,(m,c) in enumerate(used): idx[code&(S[...,0]==m)&(S[...,2]==c)]=1+N+n;pq+=[m,255,c]
    else: idx=np.where(S[...,3]>0,np.asarray(p)+1,0).astype('uint8')
    pal=[0,0,0]+pq;o=Image.fromarray(idx,'P');o.putpalette(pal);o.save(OUT+name+'.png',optimize=True,transparency=0);A.append(name);print(name,S.shape,len(ks),os.path.getsize(OUT+name+'.png')//1024,'KB')
json.dump({'a':A,'m':M,'lamp':LAMP,'smoke':SMOKE},open(OUT+'map.json','w'),separators=(',',':'))
