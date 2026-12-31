# Plants, birds, bees and flags. Leaves are drawn one by one in the greens of the grass, the animals in big square dots like the people.
import numpy as np;from PIL import Image;from grass import LI,DA,DR,ramp
from vx import vn
def G(*h): return ramp(*h)
SAGE=G('1c4c40','246050','2c7858','3c9068','58ac7c','80c898','b0e0b8');LIME=G('3c7410','4c9014','64ac18','84c81c','a8dc2c','cbec50','e6f88c');JADE=G('0c4c3c','126448','187c50','229858','38b464','68cc7c','a4e4a4')
INK=lambda c:np.asarray(c,float)*.42+np.array([24,18,34])*.34
class P:
    def __init__(s,w,h): s.w,s.h=w,h;s.a=np.zeros((h,w,4),float);s.z=np.zeros((h,w))
    def dot(s,x,y,c,z=0):
        x,y=int(round(x)),int(round(y))
        if 0<=x<s.w and 0<=y<s.h: s.a[y,x,:3]=c;s.a[y,x,3]=255;s.z[y,x]=z
    # one leaf: from its foot at (x,y) pointing along an angle (0 is right, pi/2 is up)
    def leaf(s,x,y,an,L,W,pal,t=2.6,z=0,fold=.0,rim=1,tip=.42):
        c,n=np.cos(an),-np.sin(an);R=int(L+W+3);
        for j in range(int(y)-R,int(y)+R+1):
            for i in range(int(x)-R,int(x)+R+1):
                if not(0<=i<s.w and 0<=j<s.h): continue
                u=(i-x)*c+(j-y)*n;v=-(i-x)*n+(j-y)*c;k=u/L
                if k<0 or k>1.02: continue
                v-=fold*L*k*k;hw=W*.5*(np.sin(np.pi*min(1,k/(2*tip)) if k<tip else np.pi*.5) if k<tip else np.sqrt(max(0,1-((k-tip)/(1-tip))**1.7)))
                if abs(v)>hw+.35: continue
                q=t+(1.05 if v*(1 if c>=0 else -1)<0 else -.75)+(k-.5)*1.1;edge=abs(v)>hw-.62 and rim
                if W>3.4 and abs(v)<.55 and k<.86: q=t+1.9
                col=pal[int(np.clip(round(q-(1.5 if edge and v*(1 if c>=0 else -1)>0 else 0)),0,6))];s.dot(i,j,col,z+(1-abs(v)/(hw+.5))*1.6)
    def stem(s,x0,y0,x1,y1,pal,t=2,w=1,bow=0.,z=0):
        n=int(max(abs(x1-x0),abs(y1-y0))*1.5)+1
        for i in range(n+1):
            k=i/n;x=x0+(x1-x0)*k+bow*np.sin(np.pi*k);y=y0+(y1-y0)*k
            for q in range(w): s.dot(x+q,y,pal[int(np.clip(round(t+1-q*1.4),0,6))],z)
    # pictures typed in as letters
    def st(s,x,y,rows,key,z=3):
        h=len(rows);w=max(map(len,rows))
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch in key: s.dot(x-w//2+i,y-h//2+j,key[ch],z)
    def out(s,k=1.):
        a=s.a.copy();m=a[...,3]>0;p=np.pad(m,1);e=m&~(p[2:,1:-1]&p[:-2,1:-1]&p[1:-1,2:]&p[1:-1,:-2]);a[...,:3]=np.where((e)[...,None],a[...,:3]*(1-.62*k)+INK(a[...,:3])*(.62*k),a[...,:3])
        z=np.pad(np.where(m,s.z,0),1,mode='edge');nx=-(z[1:-1,2:]-z[1:-1,:-2])/2*.6;ny=(z[2:,1:-1]-z[:-2,1:-1])/2*.6;l=np.sqrt(nx*nx+ny*ny+1);N=np.zeros(a.shape);N[...,0]=np.round((nx/l*.5+.5)*31)*8;N[...,1]=np.round((ny/l*.5+.5)*31)*8;N[...,3]=255
        return np.clip(a,0,255).astype('uint8'),np.clip(N,0,255).astype('uint8')
def K(a,b,c,d,e): return dict(zip('abcdew',[ramp(q)[0] for q in (a,b,c,d,e,'fff8d8')]))   # a dark, b shade, c body, d light, e heart
FC={'white':K('b8a8c4','dccfe0','fbf5f2','ffffff','ffc42e'),'yellow':K('b06a10','e89a14','ffcf2e','ffec86','d8701c'),'pink':K('a82c68','dc4c88','fb7fb0','ffc0d8','ffe07a'),'red':K('8c1c34','c42c38','ee4c44','ff9078','ffe07a'),'purple':K('4c2c94','7044c0','9c6ce4','ccaaff','ffe07a'),'blue':K('24489c','3468cc','5c98f4','a4ccff','ffe07a'),'orange':K('a8400c','dc6414','fb902c','ffc470','8c3414')}
ROUND=['..aabaa..','.acdcbca.','abddcbcba','acdceecba','bccewebcb'.replace('w','d'),'acbceebca','abcbcbbca','.abcbbba.','..aabaa..']
FIVE=['....aaaa.....','...addcba....','.aaadcccbaaa.','addcadcbadcba','adccccccccccb','adcccceeccccb','.accceewecba.','..accceeccba.','..adccbcccba.','.adccba.accba','.accba..abcba','..aaa....aa..']
DAISY=['...d.d...','.d.dcd.c.','..dcccc..','ddcceccbb','..ceeec..','cccceccbb','..ccccb..','.c.bcb.b.','...b.b...']
TULIP=['.a..a..a.','adaacaaba','acdacdaba','accdccbba','accdccbba','.acccbba.','..aabaa..']
def base(p,x,y,R,pal,n=6,L=11,W=5,t=2.4):   # a rosette of leaves at the foot
    A=np.linspace(.18,np.pi-.18,n);R.shuffle(A)
    for i,a in enumerate(A): p.leaf(x+np.cos(a)*1.5,y,a,L*(.75+.35*R.random())*(1-.25*np.sin(a)),W,pal,t+(np.cos(a)<0)*.6-.3,i*.1,fold=.22*np.sign(np.cos(a)))
def bed(kind,fc,n,sd,pal=LI,H=22,spread=9,stamp=None,w=44,h=44):
    R=np.random.default_rng(sd);p=P(w,h);x,y=w//2,h-5;base(p,x,y,R,pal,7,12,5.4,2.2);D=[]
    for i in range(n): D.append(((i-(n-1)/2)*spread+R.normal(0,1),H*(1-.16*abs(i-(n-1)/2))+R.normal(0,2.2)))
    for dx,hh in sorted(D,key=lambda q:-q[1]): p.stem(x+dx*.18,y-1,x+dx,y-hh,pal,2,2,bow=dx*.10,z=1);kx=np.sign(dx) or 1;p.leaf(x+dx*.55,y-hh*.40,.75 if kx>0 else np.pi-.75,7,3.6,pal,3,1.2)
    for dx,hh in sorted(D,key=lambda q:-q[1]): p.st(x+dx,y-hh-2,stamp,FC[fc],3)
    for i in range(3): p.leaf(x+(i-1)*5,y+1,[2.5,1.5,.6][i],7,4.4,pal,3.4,2)
    return p.out()
def bush(sd,fl=None,w=68,h=52,rx=27,ry=19,pal=None,n=150,berry=0,L=8.5):
    R=np.random.default_rng(sd);p=P(w,h);cx,cy=w/2,h-ry-3;lum_=[(0,0,1.)]+[(R.uniform(-.62,.62),R.uniform(-.55,.35),R.uniform(.45,.62)) for _ in range(5)];Q=[]
    for lx,ly,s in lum_:
        for _ in range(int(n*s*s*.8)):
            a=R.random()*6.283;q=np.sqrt(R.random());X,Y=lx+np.cos(a)*q*s,ly+np.sin(a)*q*s
            if X*X+Y*Y>1.12: continue
            nx,ny=np.cos(a)*q,np.sin(a)*q;Q.append((s<1,(-ny)*.2+R.random()*.7-(q*.6),X,Y,a,1.95-nx*1.25-ny*2.0-Y*.85+R.normal(0,.45),s))
    yy,xx=np.mgrid[0:h,0:w];core=((xx-cx)/(rx*.86))**2+((yy-cy)/(ry*.86))**2<1;p.a[core]=[*DA[0],255]
    for k,o,X,Y,a,t,s in sorted(Q,key=lambda q:(q[0],q[1])):
        an=-a+R.normal(0,.35) if abs(np.cos(a))>.2 or np.sin(a)<0 else (-.6 if np.cos(a)>0 else -2.5);pl=pal if pal is not None else (BU if R.random()<.84 else DA);x,y=cx+X*rx,cy+Y*ry
        p.leaf(x-np.cos(an)*3,min(y+np.sin(an)*3,h-6),an,L*R.uniform(.8,1.15),L*.60,pl,np.clip(t,.2,4.7),o+2)
    if fl:
        D=[]
        for _ in range(400):
            a=R.random()*6.283;q=np.sqrt(R.random())*.86;x,y=cx+np.cos(a)*q*rx,cy+np.sin(a)*q*ry-1
            if any(abs(x-u)<10 and abs(y-v)<8 for u,v in D) or len(D)>8: continue
            D.append((x,y));
        for i,(x,y) in enumerate(D): p.st(x,y,MINI[i%2],FC[fl],4)
    return p.out()
BU=ramp('0c5230','147238','24943c','40b440','70d048','a4e85c','d0f68c')
MINI=[['..aba..','.acdca.','acdcdba','bcdecbb','acbcbca','.abcba.','..aba..'],['.aba.','acdba','bdecb','acbca','.aba.']]
def fern(sd,pal=LI,n=7,w=52,h=42,L=20):
    R=np.random.default_rng(sd);p=P(w,h);x,y=w/2,h-5
    A=[np.pi/2+(i-(n-1)/2)*(2.15/(n-1)) for i in range(n)];
    for a in sorted(A,key=lambda a:-abs(a-np.pi/2)*0+np.sin(a),reverse=True):
        l=L*(.86+.25*np.sin(a))*R.uniform(.9,1.1);dr=np.cos(a);pts=[]
        for k in range(int(l)+1): t=k/l;pts.append((x+np.cos(a)*l*t*(1+.12*t),y-np.sin(a)*l*t+abs(dr)*7*t*t*1.5))
        for k in range(2,len(pts),2):
            t=k/l;s=(1-t)**.75*5.2+1.2;X,Y=pts[k];X0,Y0=pts[k-1];d=np.arctan2(-(Y-Y0),X-X0)
            for sg in (1,-1): p.leaf(X,Y,d+sg*1.05,s,2.4,pal,2.2+t*1.4+(.8 if (sg>0)==(dr<0) else -.5),t,rim=0)
        for X,Y in pts: p.dot(X,Y,pal[5],3)
    return p.out(.8)
LEAF3=['...bdcb...','..bddccb..','..bdeecb..','.b.bdcb.b.','bdcbeebdcb','bddceedccb','bdccbbcdcb','.bbb..bbb.']
def clover(sd,fc=None,w=44,h=34):
    R=np.random.default_rng(sd);p=P(w,h);k1=dict(zip('abcde',[LI[0],LI[1],LI[3],LI[5],DR[6]]));k2=dict(zip('abcde',[DA[0],DA[1],LI[2],LI[4],LI[6]]));x=w/2
    if fc: p.stem(x+1,h-8,x+1,h-21,LI,2,2)
    for dx,dy,k in ((8,-12,k2),(-9,-11,k2),(0,-9,k1),(-10,-3,k1),(9,-4,k1)): p.stem(x+dx*.6,h-4,x+dx,h-4+dy,LI,1);p.st(x+dx,h-4+dy,LEAF3,k,2)
    if fc: p.st(x+1,h-24,['..dcd..','.dcdcb.','dcdcdcb','cdcbcba','.bcbcb.','..aba..'],FC[fc],4)
    return p.out(.35)
def penny(sd,w=38,h=36):   # pegaga: round little parasols
    R=np.random.default_rng(sd);p=P(w,h);x,y=w/2,h-5
    for dx,dy,r in ((-9,-14,6),(10,-15,6),(0,-22,7),(-4,-10,5),(5,-9,5)):
        p.stem(x+dx*.2,y,x+dx,y+dy,LIME,2,1)
        for j in range(-r,r+1):
            for i in range(-r,r+1):
                d=np.hypot(i,j*1.35);w_=r-(abs(np.arctan2(j,i)*4%2-1)>.78)*1.0
                if d<=w_+.2 and not(j>1 and abs(i)<1): a=np.arctan2(j*1.35,i);p.dot(x+dx+i,y+dy+j,JADE[int(np.clip(round(3.4-(i+j*1.6)/r*1.15+(abs((a*1.6)%1-.5)<.10)*1.3-(d>w_-.9)*1.2),0,6))],2+(1-d/r))
        p.dot(x+dx,y+dy,JADE[6],4)
    for i in (-6,0,6): p.leaf(x+i*.4,y+1,np.pi/2-i*.14,6,3,LI,2.4,0)
    return p.out()
def aroid(sd):   # broad leaves on pale stems
    p=P(48,46);x,y=24,41
    for a,l in ((2.65,14),(.5,14),(2.1,17),(1.05,17),(1.57,19)): X,Y=x+np.cos(a)*l*.45,y-np.sin(a)*l*.55;p.stem(x,y,X,Y,LIME,3,2);p.leaf(X,Y,a-.25*np.sign(np.cos(a))*(abs(np.cos(a))>.1),l*.92,9.5,LI,2.6+(np.cos(a)<0)*.7,1+l*.05,fold=.10*np.sign(np.cos(a)))
    return p.out()
def thistle(sd):
    R=np.random.default_rng(sd);p=P(44,48);x,y=22,43
    for a in (2.8,.34,2.3,.85): 
        p.leaf(x,y,a,14,5,SAGE,2.6,0)
        for k in (4,7,10): p.leaf(x+np.cos(a)*k,y-np.sin(a)*k,a+1.1,3.4,1.8,SAGE,3.4,1);p.leaf(x+np.cos(a)*k,y-np.sin(a)*k,a-1.1,3.4,1.8,SAGE,2,1)
    for dx,hh in ((8,20),(-7,24),(1,29)):
        p.stem(x,y,x+dx,y-hh,SAGE,3,2);p.st(x+dx,y-hh-4,['.d..d..d.','..c.d.c..','d.cdcdc.d','.bcdcdcb.','..bcccb..'],FC['purple'],4);p.st(x+dx,y-hh,['.gfg.','ghgfg','gfghf','.gff.'],{'g':SAGE[3],'f':SAGE[1],'h':SAGE[5]},4)
    return p.out()
def dande(sd):
    R=np.random.default_rng(sd);p=P(46,46);x,y=23,41;base(p,x,y,R,LI,8,14,4,2.6)
    p.stem(x-1,y-3,x-8,y-21,LIME,3,2);p.stem(x+1,y-3,x+8,y-22,LIME,3,2)
    p.st(x-8,y-24,['..dcdcd..','.dcdddcb.','dcddcdcca','cddceccbb','dcdccbcba','.cccbcbb.','..babab..'],FC['yellow'],4)
    W={'a':ramp('b4c4d8')[0],'b':ramp('d4e0ec')[0],'c':ramp('f0f6fa')[0],'d':ramp('ffffff')[0],'e':ramp('c8a878')[0]};p.st(x+9,y-26,['...d.d...','.dcdcdcb.','d.cdcdc.b','.dcdccbb.','dcdcecbcb','.ccccbbb.','c.cbcbb.a','.bcbcbba.','...b.a...'],W,4);p.dot(x+17,y-33,W['d'],4);p.dot(x+14,y-37,W['c'],4)
    return p.out(.5)
def spiral(sd):   # young fern curls
    p=P(44,48);x,y=22,43;R=np.random.default_rng(sd);base(p,x,y,R,LIME,6,10,4,2.4)
    for sx,hh,r,sg in ((-7,18,5.5,-1),(6,27,6.2,1),(-1,24,4.6,-1)):
        X0,Y0=x+sx,y-hh;p.stem(x+sx*.2,y,X0,Y0,LIME,3,2,bow=-sg*1.5)
        cx,cy=X0+sg*r,Y0
        for k in range(110):
            t=k/110;a=np.pi if sg>0 else 0;a=a-sg*t*9.6 if sg>0 else a+t*9.6;q=r*(1-.88*t);X,Y=cx+np.cos(a)*q,cy-np.sin(a)*q;p.dot(X,Y,LIME[int(np.clip(5-t*1.5-(np.sin(a)<-.2)*1,0,6))],3);p.dot(X+1,Y,LIME[int(np.clip(3.6-t*1.2,0,6))],3) if t<.55 else None
    return p.out(.45)
def lily(sd):   # white torch flowers
    p=P(44,54);x,y=22,49;R=np.random.default_rng(sd)
    for a,l in ((2.75,16),(.4,16),(2.2,21),(.95,21),(1.75,22),(1.3,20)): p.leaf(x,y,a,l,4.2,LI,2.5+(np.cos(a)<0)*.6,0,fold=.24*np.sign(np.cos(a)))
    for dx,hh in ((-8,27),(8,24),(1,34)):
        p.stem(x+dx*.2,y-3,x+dx,y-hh,LIME,3,2);p.st(x+dx,y-hh-5,['...d...','..dcb..','..dcb..','.dcecb.','.dcecb.','ddcecbb','dcdecbb','.dcccb.','..cbb..','...b...'],FC['white'],4)
    return p.out()
def sapling(sd):
    p=P(32,40);x,y=16,35;W=G('5c3420','744428','8c5830','a46c3c','bc8850','d0a468','e0bc88');p.stem(x-1,y,x,y-15,W,3,2);p.stem(x,y-8,x+6,y-13,W,2)
    for X,Y,a in ((0,-15,1.6),(-1,-12,2.6),(6,-13,.5),(1,-13,.95),(-1,-7,2.9),(6,-13,1.5)): p.leaf(x+X,y+Y,a,9,5.4,LI,3.1,2)
    for i in (-3,0,3): p.leaf(x+i*.5,y+1,1.57-i*.3,5,2.4,LI,2.2,0)
    return p.out()
def palmlet(sd,w=56,h=40): return fern(sd,DA,9,w,h,23)
# --- animals, two dots wide like the people
def big(rows,key,fl=0):
    h=len(rows);w=max(map(len,rows));a=np.zeros((h,w,4))
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch in key: a[j,i,:3]=key[ch];a[j,i,3]=255
    a=np.repeat(np.repeat(a,2,0),2,1);return a[:,::-1] if fl else a
def C(**k): return {a:ramp(b)[0] for a,b in k.items()}
BIRD=[['................','.........oooo...','........olllbo..','.......olbbbbbo.','..oo...obbkbbbo.','..obooobbbbbbbyy','..obbbbbbbbbbby.','...obdddbbcccbo.','...odbbbdbcccbo.','....odddbccccо..','.....oooccccо...','.......ofofo....','........f.f.....'],
      ['................','................','.........oooo...','........olllbo..','..oo...olbbbbbo.','..obooobbbkbbbo.','..obbbbbbbbbbbyy','...obdddbbbbbby.','...odbbbdbcccbo.','....odddbccccо..','.....oooccccо...','.......ofofo....','........f.f.....'],
      ['................','................','................','..ooo...........','..obboooooo.....','...obbbbbbbo....','...obdddbbbbooo.','....odbbbbbbbbbo','....odddbcbbbbbо','.....oobcccbbkbo','.......occcbbbо.','.......ofofobyy.','........f.f..y..'],
      ['................','......oo........','.....obbo.oooo..','.....obdbolllbo.','..oo..obdbbbbbbo','..obooobdbbkbbbo','..obbbbbbbbbbbbyy'[:16],'...obbbbbbccccy.','....obbbbbcccbo.','.....obbccccо...','......oooooo....','................','................']]
BIRD=[[r.replace('о','o') for r in f] for f in BIRD]+[['................','................','.........oooo...','........olllbo..','.oo....olbbbbbo.','.obboooobbbkbbbo','.obbbbbbbbbbbbyy','..oobdddbbbbcyo.','....odddbbcccbo.','....odbdoccco...','....obdoooo.....','.....oo.........','................']]
def bird(k):
    key=C(o='1c3c84',l='a4dcff',b='4c9cf0',d='2c64c4',k='201838',c='ffd87c',y='ff9c30',f='c8641c') if k else C(o='5c3018',l='f0c080',b='c88444',d='8c5028',k='201838',c='fff0d4',y='ff9c30',f='b85c1c')
    return np.concatenate([big(f,key) for f in BIRD]+[big(f,key,1) for f in BIRD],1)
BEE=[['....ww.ww...','...wvvwvvw..','...wvvwvvw..','....wvwvw.o.','..okkyykyyo.','.okkyyykyyyo','skkkyyykyeyo','.okkyyykyypo','..ookyykooo.','....oo.oo...'],['............','............','..ww........','.wvvww....o.','.wvvvwwkyyo.','.owvvvwkyyyo','skkwwwykyeyo','.okkyyykyypo','..ookyykooo.','....oo.oo...']]
bee=lambda:(lambda k:np.concatenate([big(f,k) for f in BEE]+[big(f,k,1) for f in BEE],1))(C(w='ffffff',v='c4e4fc',o='94500c',k='643414',y='ffcc34',s='402414',e='2c1424',p='ff9c8c'))
MOTH=[['..k.....k..','...k...k...','.aaakkkaaa.','abccakaccba','abfcakacfba','.abbakabba.','..aabkbaa..','..abakaba..','...aa.aa...'],['..k.....k..','...k...k...','...akkka...','..acakaca..','..afakafa..','..abakaba..','...abkba...','...aa.aa...','...........']]
moth=lambda:(lambda k:np.concatenate([big(f,k) for f in MOTH]*2,1))(C(k='5c3c58',a='9468a0',b='d0a8d8',c='f0d8f0',f='ff8cb0'))
TAK=['...oooo...','.oolhhloo.','.ohlddlho.','ohlhkkhlbo','olhdkkdhbo','olbhddhbbo','obkdbbdkbo','.okhbbhko.','.oobkkboo.','...oooo...']
def flat(a): n=np.zeros(a.shape);n[...,0]=n[...,1]=128;n[...,3]=255;return a.astype('uint8'),n.astype('uint8')
# --- flags on a rope
def bunting(w,sag,sd=0):
    H=sag+22;p=P(w,H);R=np.random.default_rng(sd);C5=['red','yellow','blue','pink','orange'];T=ramp('2f9c98','1f7c80','54c4bc','a0ecdc');fy=lambda x:3+sag*(1-(2*x/(w-1)-1)**2)
    n=max(1,round(w/26));k0=int(R.integers(0,5))
    for i in range(n):
        x=round((i+.5)*w/n);c=C5[(i+k0)%5];q=FC[c]
        if c=='blue': q={'a':ramp('145c64')[0],'b':T[1],'c':T[0],'d':T[2],'e':ramp('fff4d4')[0]}
        y0=int(round(fy(x)))
        for j in range(15):
            hw=8-j*.56
            for u in range(-8,9):
                if abs(u)>hw: continue
                yy=y0+1+j+int(round(fy(x+u)-fy(x)));e=abs(u)>hw-1.1 or j==14;col=q['d'] if (u<-hw*.35 and j<9) else q['b'] if u>hw*.35 else q['c'];pt=i%3
                if pt==0 and (abs(u)+abs(j-5)<=2): col=q['e']
                if pt==1 and j in (3,4,8,9): col=ramp('fff4d4')[0] if u<hw*.35 else ramp('ecd8b0')[0]
                if e: col=q['a']
                if j==0: col=q['b']
                p.dot(x+u,yy,col,2)
    for x in range(w): y=fy(x);p.dot(x,y+1,ramp('7c4c2c')[0],3);p.dot(x,y,ramp('dcb478')[0],3)
    a,N=p.out(.0);return a,N
# --- small plants again, in big dots like the people: strong shapes that stand out from the grass
GR=dict(zip('ghijm',[ramp(q)[0] for q in ('0e4a2c','1a7a34','34ac3c','7cdc4c','c4f47c')]))
PALG=ramp('0e4a2c','146030','1c8036','34a83c','58c844','90e454','c8f884');PALJ=ramp('083c3c','0c5048','146c54','228c60','40b070','78d088','b4f0ac');PALY=ramp('2c5c14','3c7c18','58a01c','7cc424','a4e034','ccf454','ecffa0')
B1=['.gg...........gg.','gjiggg.....gggihg','gjjiiigg.gghiiihg','.gijjiihgjiiihhg.','..gghjiigjihhgg..','....gghigihgg....','......ggggg......']
B2=['..gg.......gg..','.gjig.....gihg.','.gjiig...giihg.','ggjjiig.giihhgg','gjgijiigjihhgig','.gjgijigihhgig.','..ggghighhggg..','....ggggggg....']
class Q(P):
    def done(s,k=1.):
        a,_=s.out(k);a=np.repeat(np.repeat(a,2,0),2,1);n=np.zeros(a.shape);n[...,0]=n[...,1]=128;n[...,3]=255;return a.astype('uint8'),n.astype('uint8')
def put_(p,x,y,rows,key,z=3): p.st(x,y,rows,key,z)
V5=['....aaaaa....','...addccba...','.aaaddcbbaaa.','adccadcbaccba','adcccaaaccccb','acccaeeeaccba','.acbaeweabba.','..aacaeabaa..','.adccbaccbba.','.accba.acbba.','..aaa...aaa..']
T3=['a..a..a','daacaab','dcadabb','dcadabb','dccccbb','adccbba','.aabaa.']
D3=['..add..','.dcdcd.','ddeeecb','dceweca','ddeeecb','.ccbcb.','..bba..'];O3=['..adda.','.ddccba','dcceccb','dceweba','cccecba','.cbbba.','..aaa..']
def flow(kind,fc):
    p=Q(19,20);x=9
    if kind=='five': p.stem(x,16,x,8,PALG,2,2);p.st(x,16,B1,GR,1);p.st(x,5,V5,FC[fc],3);return p.done(.0)
    S={'tulip':T3,'daisy':D3,'round':O3}[kind]
    for dx,y in ((-6,8),(6,7),(0,3)): p.stem(x+dx*.25,17,x+dx,y+2,PALG,2,2,bow=dx*.2)
    p.st(x,16,B2,GR,2)
    for dx,y in ((0,3),(-6,8),(6,7)): p.st(x+dx,y,S,FC[fc],3)
    a,n=p.done(.8);return a,n
def frond(p,x,y,an,L,pal,t=3,sg=1,w=2):
    for k in range(int(L*1.6)):
        u=k/(L*1.6);X=x+np.cos(an)*L*u;Y=y-np.sin(an)*L*u+abs(np.cos(an))*u*u*L*.42;hw=w*np.sin(np.pi*min(1,(u*.82+.18)))**.7
        for q in np.arange(-round(hw),round(hw)+1): 
            nx,ny=np.sin(an),np.cos(an);d=1 if (int(k/1.6)+abs(int(q)))%2==0 else 0;c=pal[int(np.clip(round(t+u*1.2-(q*np.sign(np.cos(an)+.01)>0)*1.6+d*.8),0,6))]
            if abs(q)==round(hw) and not d and u>.15: continue
            p.dot(X+nx*q,Y+ny*q,c,1)
        p.dot(X,Y,pal[min(6,t+2)],2)
def fern_(pal,n,L,w=26,h=18):
    p=Q(w,h);x,y=w/2,h-4;A=[np.pi/2+(i-(n-1)/2)*(2.5/(n-1)) for i in range(n)]
    for a in sorted(A,key=lambda a:abs(a-np.pi/2)): frond(p,x,y,a,L*(.92+.18*np.sin(a)),pal,3 if np.cos(a)<=.1 else 2)
    return p.done(1.)
def curl():
    p=Q(22,24);x,y=11,19
    p.st(x,y+0,B2,{**GR,'h':PALY[2],'i':PALY[3],'j':PALY[5],'g':PALY[0]},0)
    for tx,ty,r,sg in ((6,8,3.1,-1),(13,5,3.4,1)):
        p.stem(x+(tx-x)*.25,y-1,tx,ty,PALY,4,2,z=2);cx=tx+sg*r
        for k in range(90):
            t=k/90;a=(np.pi if sg>0 else 0)-sg*t*8.2;q=r*(1-.80*t);p.dot(cx+np.cos(a)*q,ty-np.sin(a)*q,PALY[5 if np.sin(a)>-.3 else 3],3)
    return p.done(.9)
def dand():
    p=Q(23,22);x=11;W={'a':ramp('8c9cc0')[0],'b':ramp('c0d0e8')[0],'c':ramp('e8f2fc')[0],'d':ramp('ffffff')[0],'e':ramp('b89868')[0]}
    p.stem(x-1,17,x-5,8,PALY,4,2);p.stem(x+1,17,x+5,8,PALY,4,2);p.st(x,18,B1,GR,2)
    p.st(x-5,5,['..adcda..','.adcdcba.','adcdcdcba','cdceeccbb','dcdeebcba','.cbcbcba.','..ababa..'],{**FC['yellow'],'e':ramp('f08c1c')[0]},3);p.st(x+6,5,['..dcdcd..','.dcdcdcb.','dcdcdcdcb','cdceecdbb','dcdeecbcb','.cbcbcba.','..bcbcb..'],W,3);
    return p.done(.7)
def this():
    p=Q(21,23);x=10
    for dx,y in ((5,10),(-1,7)): p.stem(x,18,x+dx,y,PALJ,4,2)
    for a,L in ((2.75,9),(.4,9),(2.2,8),(.95,8)): p.leaf(x,20,a,L,3.6,PALJ,3.2+(np.cos(a)<0)*.8,1)
    for dx,y in ((5,8),(-1,5)):
        p.st(x+dx,y-3,['d..d..d','dc.d.cb','cdcdcbc','.bcdcb.'],FC['purple'],3);p.st(x+dx,y+1,['.ghig.','ghjihg','gihjhg','.gghg.'],{'g':PALJ[1],'h':PALJ[3],'i':PALJ[4],'j':PALJ[6]},3)
    return p.done(.7)
def torch():
    p=Q(21,26);x=10
    for a,L in ((2.8,9),(.35,9),(2.2,11),(1.0,11),(1.6,9)): p.leaf(x,22,a,L,2.8,PALG,3+(np.cos(a)<0)*.8,0)
    for dx,y in ((-6,10),(6,12),(0,7)): p.stem(x+dx*.2,20,x+dx,y,PALY,4,2);p.st(x+dx,y-3,['..d..','.dcb.','.dcb.','ddecb','dcecb','dcecb','.ccb.','..b..'],FC['white'],3)
    return p.done(.8)
def broad():
    p=Q(23,21);x,y=11,18
    for a,L in ((1.57,14),(2.35,13),(.8,13),(2.95,10),(.2,10)): p.stem(x,y,x+np.cos(a)*4,y-np.sin(a)*4,PALY,5,1);p.leaf(x+np.cos(a)*2,y-np.sin(a)*3,a,L,6.2,PALG,2.8+(np.cos(a)<0)*.7,1+abs(np.cos(a)))
    return p.done(1.)
def pega():
    p=Q(19,17);x=9
    for dx,y in ((-5,7),(5,7),(0,3),(-3,10),(4,11)): p.stem(x+dx*.3,15,x+dx,y,PALY,4,1)
    for dx,y,b in ((0,3,1),(-5,7,1),(5,7,1),(0,10,0)): p.st(x+dx,y,['..jji..','.jimih.','jiijhhh','iijmjhg','.ihhhg.','..g.g..'][:6] if b else ['.jji.','jimih','ijhhg','.h.g.'],dict(zip('ghijm',[PALJ[1],PALJ[2],PALJ[4],PALJ[5],PALJ[6]])),3)
    return p.done(.75)
L3=['..jih..','..jhh..','ji.i.ih','jihmhhg','.ih.hg.','...g...']
def clov(fc):
    p=Q(19,16 if fc else 11);y=11 if fc else 6;x=9
    if fc: p.stem(x,y+2,x,5,PALG,3,1);p.st(x,3,['.ddc.','dcdcb','cdcba','.bba.'],FC[fc],4)
    for dx,dy in ((-6,0),(6,0),(0,2)): p.st(x+dx,y+dy-1,L3,GR,2)
    return p.done(.55)
def sapl():
    p=Q(15,19);x=7;W=ramp('4c2c1c','6c4024','8c5830','ac7440','c8945c','e0b884','f0d8a8');p.stem(x-1,17,x-1,8,W,3,2);p.stem(x,12,x+3,9,W,2,1)
    for X,Y,a in ((-1,8,2.5),(-1,7,1.4),(3,9,.6),(2,8,1.3),(-1,11,2.9)): p.leaf(x+X,Y,a,6,3.8,PALG,3.4,2)
    return p.done(1.)
RK=[['......ooooo............','....oolllmmoo..........','...ollllmmmmdo.........','..ollllmmmmmddo........','..olllmmmmmmddo..oooo..','.ollmmmmmmmdddoollmmoo.','.olmmmmddmddddollmmmddo','.ommmddddddddeommmmdddo','.oddddddddeeeeodddddeeo','..ooooooooooooooooooo..'],
 ['.....oooooo........','...oojjijiioo......','..ojjmijiiihdo.....','.ollijiihimddo.ooo.','.ollmhimmmdddoollmo','olmmmmmmddddeolmmdo','odddmdddddeeeodddeo','.ooooooooooooooooo.'],
 ['...oooooo.......','.oolllmmmoo.oo..','ollmmmmmdddollo.','ommmmddddddommdo','oddddddeeeeoddeo','.oooooooooo.oo..']]
def rocks(i): return flat(big(RK[i],{**C(o='5c4c68',l='f0ece8',m='cac4cc',d='a29ab0',e='7c7290'),**{k:GR[k] for k in 'hijm' if False},'j':ramp('9cdc4c')[0],'i':ramp('60b838')[0],'h':ramp('38902c')[0]}))
TAK=['...ooooo...','.ooblhlboo.','.olkhlhkbo.','olhllhllhbo','oblhhkhhlbo','ohhlkkklhho','oblhhkhhlbo','obhllhllhbo','.obkhlhkbo.','.oobbhbboo.','...ooooo...']
# ferns: arching fronds with teeth, clear gaps between them
def fern_(pal,W,H,n):
    p=Q(W,H);cx,by=W/2-.5,H-2
    F=[(s*(k+1)/(n//2)*(W/2-2),k) for k in range(n//2) for s in (-1,1)]+[(0,-1)]
    for ex,k in sorted(F,key=lambda f:-abs(f[0])):
        u=abs(ex)/(W/2-2);tx=cx+ex;ty=1.5+(H-6)*u**2.2;qx=cx+ex*.42;qy=ty-(H*.55)*u-1;L=[]
        for t in np.linspace(0,1,120):
            x=(1-t)**2*cx+2*t*(1-t)*qx+t*t*tx;y=(1-t)**2*by+2*t*(1-t)*max(0,qy)+t*t*ty;q=(int(round(x)),int(round(y)))
            if not L or L[-1][:2]!=q: L.append((*q,t,2*(1-t)*(qx-cx)+2*t*(tx-qx),2*(1-t)*(max(0,qy)-by)+2*t*(ty-max(0,qy))))
        for j,(x,y,t,dx,dy) in enumerate(L):
            l=np.hypot(dx,dy)+1e-6;nx,ny=-dy/l,dx/l;m=2 if .22<t<.72 else 1
            for s in (-1,1):
                up=(ny*s<-.1) or (abs(ny)<=.1 and nx*s<0)
                for r in range(1,m+1):
                    if j%2==0: p.dot(x+nx*s*r,y+ny*s*r,pal[4 if up else 2],1)
                    elif r==1: p.dot(x+nx*s,y+ny*s,pal[1 if up else 0],.5)
        for x,y,t,*_ in L: p.dot(x,y,pal[5 if t<.8 else 6],2)
    return p.done(0)
CUR=['..gggg..','.gmjjjg.','gmgggjig','gjgmgjig','gjgjjgig','.gjggjig','..ggjig.']
def curl():
    p=Q(23,24);x=11;Y=dict(zip('ghijm',[PALY[0],PALY[2],PALY[4],PALY[5],PALY[6]]))
    for sx,top,flip in ((7,9,0),(14,5,1)):
        R=[r[::-1] for r in CUR] if flip else CUR;bx=sx+(1 if not flip else -1)
        for y in range(top+3,22):
            k=(y-top-3)/(19-top);X=round(bx+(x-bx)*k*k)
            for q,c in ((-2,'g'),(-1,'j'),(0,'i'),(1,'g')): p.dot(X+q,y,Y[c],2)
        p.st(sx,top,R,Y,3)
    p.st(x,20,B2,{**GR,'h':PALY[2],'i':PALY[3],'j':PALY[5],'g':PALY[0]},4);return p.done(0)
PEG=['..gggg..','.gjjiig.','gjmiiihg','gjiimihg','gjiihhhg','.ghhhhg.','..gg.g..']
def pega():
    p=Q(23,21);x=11;K=dict(zip('ghijm',[PALJ[0],PALJ[2],PALJ[4],PALJ[5],PALJ[6]]))
    for dx,y in ((-6,8),(7,9),(0,4)):
        p.stem(x+dx*.25,19,x+dx,y,PALG,1,2);p.stem(x+dx*.25,19,x+dx,y,PALG,4,1)
    for dx,y in ((0,4),(-7,9),(7,10),(0,14)): p.st(x+dx,y,PEG,K,3)
    return p.done(0)
CLO=['...ggg.ggg...','..gjjigjiig..','..gjmiiimhg..','...gjiiihg...','.gggjiihggg..','gjjigghggjiig','gjmiiggiimihg','.gjiihgiiihg.','..gggg.gggg..']
def clov(fc):
    h=19 if fc else 13;p=Q(23,h);y=h-7
    if fc: p.stem(17,y+2,17,5,PALG,1,2);p.st(17,4,['.addca.','adcdcba','dcdcbcb','acdcbba','.abbaa.'],FC[fc],4)
    p.st(8,y+1,CLO,GR,2);p.st(18,y+4,['..gg.gg.','.gjigihg','.gjiihg.','gjggihgg','gjigjihg','.gg.ggg.'],GR,3)
    return p.done(0)
KIND={'rock1':lambda:rocks(0),'rock2':lambda:rocks(1),'rock3':lambda:rocks(2),'tulipy':lambda:flow('tulip','yellow'),'tulipp':lambda:flow('tulip','pink'),'violet':lambda:flow('five','purple'),'sunny':lambda:flow('five','yellow'),'rosy':lambda:flow('five','pink'),'coral':lambda:flow('five','orange'),'daisy':lambda:flow('daisy','white'),'lilac':lambda:flow('round','purple'),'marig':lambda:flow('round','orange'),'candy':lambda:flow('round','pink'),
 'fern1':lambda:fern_(PALG,23,15,5),'fern2':lambda:fern_(PALY,21,13,5),'palmlet':lambda:fern_(PALJ,31,20,7),'clover':lambda:clov(None),'cloverp':lambda:clov('pink'),'cloverw':lambda:clov('white'),'penny':lambda:pega(),'aroid':lambda:broad(),'thistle':lambda:this(),'dande':lambda:dand(),'spiral':lambda:curl(),'lily':lambda:torch(),'sapling':lambda:sapl(),
 'bush':lambda:bush(1,None),'bushs':lambda:bush(2,None,54,46,20,17,n=105),'bushw':lambda:bush(3,'white'),'bushp':lambda:bush(4,'pink'),'bushv':lambda:bush(5,'purple'),'busho':lambda:bush(6,'orange'),'bushb':lambda:bush(7,'orange',86,78,35,31,n=330),
 'blue':lambda:flat(bird(1)),'brown':lambda:flat(bird(0)),'bee':lambda:flat(bee()),'moth':lambda:flat(moth()),'ball':lambda:flat(big(TAK,C(o='8c5418',l='ffe08c',h='f4c050',b='d89830',d='b87420',k='5c3414'))),'planto':lambda:bush(11,'orange',66,42,27,14,n=110),'plantw':lambda:bush(12,'white',66,42,27,14,n=110),'plantp':lambda:bush(13,'pink',66,42,27,14,n=110),'bunt':lambda:bunting(354,18,1)}
def one(k): a,n=KIND[k]();Image.fromarray(a).save(f'o/{k}.png');Image.fromarray(n).save(f'o/{k}_n.png');return k
if __name__=='__main__':
    import sys;from multiprocessing import Pool
    with Pool(4) as p: print(p.map(one,sys.argv[1:] or list(KIND),1))
