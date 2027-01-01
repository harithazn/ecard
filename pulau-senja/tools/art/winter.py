# Trees without leaves (with and without snow on the branches), heaps of snow, heaps of leaves, the hole in the ice. Writes wt/*.png in fine dots: the foot is at the middle, 6 rows from the bottom.   python winter.py [names]
import sys,numpy as np
from PIL import Image
def H(s): return np.array([int(s[i:i+2],16) for i in (0,2,4)],float)
BARK={'big':['2a1822','4c2a2a','74432e','9c6238','c48c56'],'grey':['2a2028','4a3a3e','6e5a56','94806f','bca890'],'pink':['2a1624','4e2a34','7a4644','a26a5a','c8947c']}
SNOW=[H(c) for c in ('8fa3cc','b4c5e6','d4e0f4','eef4fc','ffffff')]
def tree(seed,W,Ht,trunk,r0,kind,levels,spread,snow,pale=0):
    R=np.random.default_rng(seed);segs=[];cx,by=W/2,Ht-6
    def grow(x,y,a,r,L,d,z):
        n=max(3,int(L/3.2));pts=[(x,y,r)];a0=a
        for i in range(n):
            t=(i+1)/n;a+=R.normal(0,.085+.03*d)+(-np.pi/2-a)*(.022 if d<3 else .008)+(.03*np.sign(np.cos(a)) if d>=3 else 0);x+=np.cos(a)*L/n;y+=np.sin(a)*L/n*.96;pts.append((x,y,max(.5,r*(1-t*.42)+(r*.75*np.exp(-t*7) if d==0 else 0))))
            if d and d<levels and i>=n*.3 and R.random()<(.13 if d<3 else .17):
                s=np.sign(np.cos(a)) if d<3 and R.random()<.6 else R.choice([-1,1]);grow(x,y,a+s*R.uniform(.45,1.05),max(.5,r*(1-t*.42)*.55),L*R.uniform(.36,.6),d+1,z+R.choice([-1,1])*.3)
        segs.append((z,d,pts));r2=pts[-1][2]
        if d<levels:
            k=2 if d else 4;sp=spread*(1 if d else 1.1)
            for j in range(k): u=(j/(k-1)-.5)*2;grow(x,y,(a if d else -np.pi/2)+u*sp*(.92+R.random()*.2)+R.normal(0,.08),max(.5,r2*(.74 if d else .66)),L*(R.uniform(.66,.84) if d else R.uniform(.8,1.1)),d+1,z+(R.random()-.5))
    grow(cx,by,-np.pi/2+R.normal(0,.05),r0,trunk,0,0)
    for s,l,dy,z in ((-1,2.5,-1,-.1),(1,2.4,-2,-.1),(-1,1.7,3,.3),(1,1.9,3,.3),(.25,1.6,5,.35)):   # roots
        segs.append((z,0,[(cx+s*r0*(.35+l*t),by-r0*.62*(1-t)**1.9+dy*t*.8-1,max(.9,r0*.46*(1-t*.88))) for t in np.linspace(0,1,9)]))
    B=[H(c)*(1-pale)+H('b0a8b4')*pale for c in BARK[kind]];tone=np.full((Ht,W),-1,int);rad=np.zeros((Ht,W))
    for z,d,pts in sorted(segs,key=lambda s:(s[0],-s[1])):
        for (x0,y0,ra),(x1,y1,rb) in zip(pts,pts[1:]):
            L=max(1,int(np.hypot(x1-x0,y1-y0)*2));nx,ny=-(y1-y0),x1-x0;q=np.hypot(nx,ny) or 1;nx/=q;ny/=q
            for i in range(L+1):
                t=i/L;X,Y,r=x0+(x1-x0)*t,y0+(y1-y0)*t,ra+(rb-ra)*t
                if r<1.15:
                    w=2 if r>.72 else 1
                    for a in range(w):
                        u,v=int(X)+a,int(Y)
                        if 0<=u<W and 0<=v<Ht: tone[v,u]=(3 if a==0 and w>1 else 2)-(z<-.2);rad[v,u]=r
                    continue
                k=int(r)+1
                for v in range(int(Y)-k,int(Y)+k+1):
                    for u in range(int(X)-k,int(X)+k+1):
                        dx,dy=u+.5-X,v+.5-Y
                        if 0<=u<W and 0<=v<Ht and dx*dx+dy*dy<=r*r:
                            s=-(dx*.86+dy*.5)/r;g=np.sin((u*1.0+np.sin(v*.16)*2.4)*1.25+seed)*.5 if r>4 else 0;tone[v,u]=int(np.clip(round(1.75+s*1.9+g*.8-(z<-.25)*.6),0,4));rad[v,u]=r
    yy,xx=np.mgrid[0:Ht,0:W];tone[yy>by+3.5*np.sqrt(np.clip(1-((xx-cx)/(r0*3))**2,0,1))+.8]=-1;m=tone>=0;o=np.zeros((Ht,W,4),np.uint8)
    for k in range(5): o[tone==k]=[*B[k],255]
    e=np.zeros_like(m);P=np.pad(m,1);thick=np.pad(rad>.9,1)
    for dy,dx in ((0,1),(0,-1),(1,0),(-1,0)): e|=np.roll(np.roll(thick,dy,0),dx,1)[1:-1,1:-1]
    e&=~m;e&=yy<by+2;o[e]=[*(B[0]*.8+H('5a3048')*.2),255]
    if snow:
        for x in range(1,W-1):
            for y in range(4,by-3):
                if not m[y,x] or m[y-1,x]: continue
                ups=[next((k for k in range(-5,6) if 0<=y+k<Ht and m[y+k,min(W-1,max(0,x+s))] and not m[y+k-1,min(W-1,max(0,x+s))]),9) for s in (-2,2)]
                if min(abs(ups[0]),abs(ups[1]))>3 or max(abs(ups[0]),abs(ups[1]))>5 and rad[y,x]<2: continue
                if np.sin(x*.21+seed)+np.sin(x*.083+y*.05)*1.1<-1.05: continue
                t=int(np.clip(round(2.1+rad[y,x]*.55+R.random()*.8),2,7)) if rad[y,x]>.72 else 1+(R.random()<.4)
                for k in range(-1 if rad[y,x]>2 else 0,t): 
                    c=SNOW[4] if k==t-1 else SNOW[3] if k>0 else SNOW[2] if k==0 else SNOW[1]
                    if 0<=y-k-(0 if rad[y,x]>2 else 1)<Ht: o[y-k-(0 if rad[y,x]>2 else 1),x]=[*c,255]
        for s in (-1,1):   # a little wall of snow at the foot
            for x in range(int(cx-r0*2.3),int(cx+r0*2.3)):
                h=int(5*(1-((x-cx)/(r0*2.3))**2)+R.random()*1.6+np.sin(x*.5))
                for k in range(h): o[by+3-k,x]=[*(SNOW[4] if k==h-1 else SNOW[3] if k>1 else SNOW[1]),255]
    return o
def heap(seed,w,h,P,sub=0,twig=0):   # lumps that lie into each other, lit from the upper left, in steps
    R=np.random.default_rng(seed);W,Ht=w+12,h+18;o=np.zeros((Ht,W,4),np.uint8);by=Ht-6;B=[(0,0,w*.5,h*1.)]+[((R.random()-.5)*w*.62,R.random()*h*.1,w*(.16+R.random()*.12),h*(.45+R.random()*.35)) for _ in range(sub or 3+w//22)]
    yy,xx=np.mgrid[0:Ht,0:W].astype(float);n=sum(np.sin(xx*a+yy*b+s)*k for a,b,s,k in ((.31,.2,seed,.5),(.13,-.27,seed*2,.7),(.77,.5,seed*3,.28)))
    Z=np.full((Ht,W),-9.);NX=np.zeros((Ht,W));NY=np.zeros((Ht,W));ok=np.zeros((Ht,W),bool)
    for bx,bz,rx,rz in B:
        X=(xx-W/2-bx)/rx;foot=np.round(3.2*np.sqrt(np.clip(1-((xx-W/2)/(w*.5))**2,0,1))+n*1.1-1);Y=(by+foot-yy+1)/(rz+foot);a=np.clip(1-X*X,0,1);top=np.power(a,.72)*(1+n*.045);v=Y/np.maximum(top,.02);inn=(np.abs(X)<1)&(v<1)&(yy<=by+foot);d=(1-v)+bz*.02-np.abs(X)*.1;q=inn&(d>Z);Z[q]=d[q];NX[q]=X[q];NY[q]=v[q];ok|=inn
    sk=(NY*1.35-NX*1.3-.16)+n*.24;t=np.clip(np.round(2.1+sk*1.5),0,len(P)-1).astype(int)
    for k,c in enumerate(P): o[ok&(t==k)]=[*c,255]
    top=ok&~np.roll(ok,1,0);o[top&(NX<.55)]=[*P[-1],255];low=ok&~np.roll(ok,-1,0);o[low]=[*P[0],255];low2=ok&~low&~np.roll(ok,-2,0);o[low2]=[*P[1],255]
    for _ in range(twig):
        x,y=W/2+(R.random()-.5)*w*.5,by-h*(.55+R.random()*.25);a=-1.57+(R.random()-.5)*1.3
        for i in range(int(9+R.random()*7)):
            u,v=int(x+np.cos(a)*i),int(y+np.sin(a)*i)
            if 0<=u<W-1 and 0<=v<Ht: o[v,u]=[116,67,46,255];o[v,u+1]=[74,42,42,255]
            if i==6:
                for j in range(4): 
                    if v-j>=0 and u+j+1<W: o[v-j,u+j+1]=[116,67,46,255]
    return o
SN=[H(c) for c in ('6a80b8','8ba1d2','aec0e4','d0ddf2','eef4fc','ffffff')]
def leaves(seed,w,h):   # every leaf is seen: small turned shapes laid over each other from the back to the front
    R=np.random.default_rng(seed);W,Ht=w+16,h+18;o=np.zeros((Ht,W,4),np.uint8);by=Ht-6;L=[]
    C=[[H(c) for c in q] for q in (('6a2018','a83a1c','d8621e','f49a3a'),('7a4410','b87418','e8a828','fcd860'),('52141e','8a2428','c03c30','e8704a'),('5a3418','86542a','b07c42','d8ac70'),('6a6a18','9a962a','c8be48','ece486'))]
    for _ in range(int(w*h*.36)):
        u=(R.random()*2-1);x=W/2+u*w*.5;t=max(0,1-u*u)**.7;y=by-R.random()*h*t;L.append((y+R.random()*3,x,y,R.integers(0,5),R.random()*6.28))
    for _ in range(w//5): L.append((by+3,W/2+(R.random()*2-1)*w*.56,by+R.random()*2,R.integers(0,5),R.random()*6.28))
    for _,x,y,c,a in sorted(L):
        q=C[c];ca,sa=np.cos(a),np.sin(a)
        for v in range(-4,5):
            for u in range(-4,5):
                p=u*ca+v*sa;r=-u*sa+v*ca;w_=1.9*(1-(p/4.2)**2)
                X,Y=int(x)+u,int(y)+v
                if abs(r)<=w_ and 0<=X<W and 0<=Y<Ht: lit=(2 if r<0 else 1)+(u+v<-2)-(y>by-h*.2);o[Y,X]=[*q[int(np.clip(lit,0,3))],255]
    m=o[...,3]>0;e=m&~np.roll(m,-1,0);o[e]=(o[e]*np.array([.45,.4,.5,1])).astype(np.uint8);o[e,3]=255
    return o
def hole():   # cut with a saw and an axe: a thick white rim, a wet blue edge, black water
    W,Ht=40,34;o=np.zeros((Ht,W,4),np.uint8);yy,xx=np.mgrid[0:Ht,0:W].astype(float);a=np.arctan2(yy-16,xx-20);r=np.hypot((xx-20)/17.5,(yy-16)/13.5)+np.sin(a*5+1)*.035+np.sin(a*9)*.03;d=(yy-16)/13.5
    for lim,c in ((1.,'ffffff'),(.9,'d3e6f4'),(.82,'8fc0de'),(.74,'3f7ea8'),(.66,'173f6e'),(.5,'12305a')): o[r<lim]=[*H(c),255]
    o[(r<.8)&(r>=.62)&(d<-.3)]=[*H('6aa6cc'),255];o[(r<.9)&(d>.55)]=[*H('ffffff'),255];o[14:15,14:20]=[*H('2f6a9c'),255];o[19:20,20:27]=[*H('2f6a9c'),255]
    return o
STRAW=[H(c) for c in ('4a3430','7c5c40','ac8650','d6b476','f4e2ac')];STEM=[H(c) for c in ('3a2428','643c34','90604a')]
def dot(o,x,y,c):
    x,y=int(round(x)),int(round(y))
    if 0<=x<o.shape[1] and 0<=y<o.shape[0]: o[y,x]=[*c,255]
def foot(o,R,w):   # the small hollow with a rim of snow that every plant stands in
    W=o.shape[1];by=o.shape[0]-6
    for x in range(-w,w+1):
        h=3.2*np.sqrt(max(0,1-(x/w)**2));[dot(o,W/2+x,by+k,SNOW[1] if k>h-1.6 else SNOW[3]) for k in range(-int(h*.7+R.random()),int(h)+1)]
def grass(seed,w,h,n,top=0):
    R=np.random.default_rng(seed);o=np.zeros((h+14,w+20,4),np.uint8);W=o.shape[1];by=h+8;B=[((R.random()*2-1),R.random()) for _ in range(n)]
    for u,z in sorted(B,key=lambda b:b[1]):
        L=h*(.55+.45*R.random())*(1-abs(u)*.28);ln=u*.62+R.normal(0,.13);d=-1 if z<.4 else 0
        for k in range(int(L)):
            t=k/L;x=W/2+u*w*.16+ln*L*t*(.35+t*.65);y=by-k+abs(ln)*L*.34*t*t;c=STRAW[int(np.clip(1+t*3+d+(R.random()<.1),0,4))];dot(o,x,y,c)
            if t<.55: dot(o,x+1,y,STRAW[int(np.clip(t*3+d,0,4))])
            if top and t>.72 and z>.3: dot(o,x+1,y,STRAW[3]);dot(o,x-1,y-1,STRAW[2])
        if R.random()<.45: dot(o,x,y-1,SNOW[4]);dot(o,x+1,y-1,SNOW[4]);dot(o,x+1,y,SNOW[2])
    foot(o,R,int(w*.3)+2);return o
def twigs(seed,w,h,n,ball):   # bare stems with berries or dry thistle heads, each with its cap of snow
    R=np.random.default_rng(seed);o=np.zeros((h+16,w+22,4),np.uint8);W=o.shape[1];by=h+10;heads=[]
    def go(x,y,a,L,d):
        for k in range(int(L)):
            a+=R.normal(0,.05);x+=np.cos(a);y+=np.sin(a);dot(o,x,y,STEM[2 if d<2 else 1]);d<1 and dot(o,x+1,y,STEM[1])
            if d<2 and k>L*.35 and R.random()<.12: go(x,y,a+R.choice([-1,1])*R.uniform(.5,1),L*R.uniform(.35,.55),d+1)
        heads.append((x,y))
    for i in range(n): u=(i/(max(1,n-1))-.5)*2;go(W/2+u*3,by,-1.57+u*.62+R.normal(0,.08),h*R.uniform(.7,.95)*(1-abs(u)*.12),0)
    for x,y in heads:
        if ball=='berry':
            for a,b,c in ((0,0,'d8323a'),(1,0,'a81e34'),(0,1,'a81e34'),(1,1,'7a1428'),(0,-1,'ffffff'),(1,-1,'ffffff')): dot(o,x+a,y+b,H(c))
        else:
            for b in range(-4,4):
                r=2.6 if b>-1 else 2.1-(-1-b)*.3
                for a in range(-3,4):
                    if abs(a)<=r: dot(o,x+a,y+b,SNOW[4] if b<-2 else SNOW[2] if b==-2 else STRAW[3 if a<0 else 2 if a<2 else 1] if b<1 else STRAW[1])
    foot(o,R,int(w*.24)+2);return o
F={}
for i,(w,h,n) in enumerate(((16,14,11),(22,20,16),(18,24,13))): F[f'dry{i}']=lambda i=i,w=w,h=h,n=n: grass(3+i,w,h,n,i==2)
for i,(w,h,n) in enumerate(((20,20,3),(26,24,4))): F[f'berry{i}']=lambda i=i,w=w,h=h,n=n: twigs(5+i*3,w,h,n,'berry')
F['weed0']=lambda: grass(21,38,34,34,1);F['weed1']=lambda: twigs(9,40,32,6,'berry');F['weed2']=lambda: twigs(14,36,34,5,'thistle');F['weed3']=lambda: grass(33,34,26,26)
for i,(s,w,t) in enumerate(((3,248,54),(11,276,58),(27,256,50))):
    for q in (0,1): F[f'bare{i}'+'ns'[q]]=lambda s=s,w=w,t=t,q=q: tree(s,w,232,t,12.5,'big',5,.66,q)
for i,(s,w,t) in enumerate(((5,190,46),(19,184,42))):
    for q in (0,1): F[f'thin{i}'+'ns'[q]]=lambda s=s,w=w,t=t,q=q: tree(s,w,190,t,7.5,'grey',5,.62,q)
for q in (0,1): F['rose0'+'ns'[q]]=lambda q=q: tree(8,208,176,40,7.5,'pink',5,.72,q)
for i,(w,h,tw) in enumerate(((24,10,0),(36,16,0),(52,24,1),(74,34,2),(98,46,1),(112,16,1),(66,12,0))): F[f'heap{i}']=lambda i=i,w=w,h=h,tw=tw: heap(7+i*5,w,h,SN,0,tw)
for i,(w,h) in enumerate(((34,12),(52,20),(74,30))): F[f'leaf{i}']=lambda i=i,w=w,h=h: leaves(3+i,w,h)
F['hole']=hole
if __name__=='__main__':
    for n in sys.argv[1:] or F: Image.fromarray(F[n]()).save(f'wt/{n}.png')
