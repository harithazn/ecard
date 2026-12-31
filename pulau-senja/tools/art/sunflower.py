# the sunflower: the head is the one the owner kept, the stem and the leaves are new. Writes f/d_sunf0/1 (ripe) and f/d_sunb0/1 (bud), two dots to a pixel
from PIL import Image
import numpy as np
hexc=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)]+[255],'uint8')
C=dict(o='1c4a34',d='2c7434',b='46a03c',l='74c848',v='a8e45c',s='58b040',t='348438',k='4a2a14',y='f8c828',w='ffe878',r='d88c18')
C={k:hexc(v) for k,v in C.items()}
def stamp(a,rows,x,y,fl=0):
    for j,r in enumerate(rows):
        if fl: r=r[::-1]
        for i,c in enumerate(r):
            if c!='.' and 0<=y+j<a.shape[0] and 0<=x+i<a.shape[1]: a[y+j,x+i]=C[c]
# leaves hang from their stalk like hearts, the light comes from the upper left
BIG=['......oooo..','....oollllo.','..oollllvboo','.olllllvbbbo','.ollllvbbbbo','ollllvbbbbdo','olllvbbbbddo','ollvbbbbddo.','olvbbbbddo..','olbbbbddo...','obbbdddo....','obbddoo.....','.oooo.......']
MID=['.....ooo..','...oollloo','..olllvbbo','.olllvbbbo','.ollvbbbdo','olllvbbdo.','ollvbbddo.','olvbbddo..','obbbddo...','obddoo....','.ooo......']
SML=['....ooo.','..oollbo','.ollvbbo','ollvbbdo','olvbbdo.','obbddo..','oddoo...','.oo.....']
BUD=['.....oo.....','...oollyo...','..ollvyylo..','.olvbyywyo..','.olbbyrybdo.','.obbbbrbbdo.','.oobbbbbddo.','..oobbbddo..','....oooo....']
H,W=48,40;CX=20
old=np.asarray(Image.open('f/oldsun.png').convert('RGBA'))
def head():
    q=old[7:28,16:37].copy();keep=np.zeros(q.shape[:2],bool)
    for j in range(q.shape[0]):
        for i in range(q.shape[1]):
            r,g,b,a=map(int,q[j,i])
            if a>40 and (r>=g or max(r,g,b)<50): keep[j,i]=1
    q[~keep]=0
    dark=keep&(q[...,:3].max(-1)<50);q[dark]=C['k'];return q       # its rim was black; now the brown that every other new plant has
def stem(a,y0,bend):
    n=H-1-y0
    for y in range(y0,H):
        t=(y-y0)/n;x=CX+round(bend*np.sin(t*np.pi)*1.2);fat=0 if t<.82 else 1
        for i,c in ((-2-fat,'o'),(-1-fat,'s'),(0,'t'),(1,'o')):
            if a[y,x+i,3]==0 or c!='o': a[y,x+i]=C[c]
        if fat: a[y,x-1]=C['s']
def stalk(a,x0,y0,x1,y1):
    n=max(abs(x1-x0),abs(y1-y0))
    for k in range(n+1): x=round(x0+(x1-x0)*k/n);y=round(y0+(y1-y0)*k/n);a[y,x]=C['t'];a[y+1,x]=C['o'] if a[y+1,x,3]==0 else a[y+1,x]
def plant(kind,m):
    a=np.zeros((H,W,4),'uint8');b=1 if m else -1;top=22 if kind=='ripe' else 15;stem(a,top,b)
    def leaf(rows,y,left):   # hangs from a short stalk
        w=len(rows[0]);x=CX-5-w if left else CX+5;stamp(a,rows,x,y,0 if left else 1);stalk(a,CX-3 if left else CX+2,y+3,x+w-2 if left else x+1,y+1)
    leaf(SML,H-25 if kind=='ripe' else H-29,m==0);leaf(BIG,H-22,m==1);leaf(MID,H-14,m==0)
    if kind=='ripe':
        h=head();stamp(a,['oo.oooo.oo','.obloolbo.','..ob..bo..'],CX-5,top-2)
        for j in range(21):
            for i in range(21):
                if h[j,i,3]: a[j+3,i+CX-11]=h[j,i]
    else: stamp(a,BUD,CX-6,top-8,m)
    return a
for kind,n in (('ripe','sunf'),('bud','sunb')):
    for m in (0,1):
        a=plant(kind,m);a=np.repeat(np.repeat(a,2,0),2,1);Image.fromarray(a).save(f'f/d_{n}{m}.png')
S=[Image.open(f'f/d_{n}{m}.png') for n in('sunf','sunb') for m in(0,1)];o=Image.new('RGBA',(1100,420),(110,160,74,255))
for i,s in enumerate(S): z=s.resize((s.size[0]*4,s.size[1]*4),0);o.alpha_composite(z,(i*210-40 if i else 0,10))
for i in range(4): o.alpha_composite(S[i%2].resize((160,192),0),(780+i*64,200))
o.save('sheet_sunflower.png')
