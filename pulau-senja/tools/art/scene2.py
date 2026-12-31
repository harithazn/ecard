# Ferns, the see-through pond, and grass that grows over the feet of things
exec(open('lib2.py').read())
from vx import vn;from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
from green import P as PX,Q,PALG,PALJ,PALY,LIME,JADE,FC,ramp
from crops2 import parasol
# ---- ferns: bending leaves cut like a comb, dark behind so every little leaf can be counted
def bend(p,x,y,a,L,drop,pal,w,z,sg):
    n=int(L*2.4);seen=[]
    for k in range(n+1):
        u=k/n;q=(round(x+np.cos(a)*L*u),round(y-np.sin(a)*L*u+drop*u**2.2))
        if not seen or q!=seen[-1][:2]: seen.append((*q,u))
    N_=len(seen)
    for i,(X,Y,u) in enumerate(seen):
        a0=seen[max(0,i-2)];a1=seen[min(N_-1,i+2)];dx,dy=a1[0]-a0[0],a1[1]-a0[1];l=np.hypot(dx,dy)+1e-6;dx/=l;dy/=l
        if u>.16:
            m=w*(np.sin(np.pi*min(1,.30+.70*u))**.8);gap=(N_-1-i)%3==2
            for s in (-1,1):
                nx,ny=-dy*s,dx*s;up=(ny<-.15) or (abs(ny)<=.15 and nx<0);M_=max(1,round(m*(.45 if gap else 1)))
                for q in range(1,M_+1):
                    px,py=X+nx*q+dx*q*.6,Y+ny*q+dy*q*.6+q*q*.07;t=1.2 if gap else (4.3 if up else 2.9)+(q==M_)*1.1-(sg>0)*.5
                    p.dot(px,py,pal[int(np.clip(round(t),0,6))],z+(.1 if gap else .2))
        p.dot(X,Y,pal[0 if u<.16 else 6 if (i%3) else 5],z+.4)
def fern(pal,L=22,w=5,H=32,W=60,n=7,sd=1,drop=9):
    p=Q(W,H);x,y=W//2,H-3;R=np.random.default_rng(sd);A=[(i-(n-1)/2)/((n-1)/2) for i in range(n)]
    for i,u in sorted(enumerate(A),key=lambda k:-abs(k[1])+.01*k[0]): a=np.pi/2-u*1.08;bend(p,x+u*1.6,y,a,L*(1.0-.04*abs(u))+R.normal()*.5,drop*abs(u)**1.5,pal,w,1+(1-abs(u))*3+i*.01,np.sign(u))
    for u,L2 in ((-.62,.62),(.62,.62),(0,.5)): bend(p,x+u*3,y+1,np.pi/2-u*1.5,L*L2,drop*(1.1 if u else .9)*L2,pal,w-1,6,np.sign(u) or -1)
    return p.done(.95)
FERN=ramp('04301c','08482c','0c6438','148a48','34b45c','78d878','c4f49c')
def birdsnest(sd=2):   # the wide shiny one that sits on rain trees
    p=Q(44,30);x,y=22,26;R=np.random.default_rng(sd)
    for i,(a,L) in enumerate(((3.0,17),(.14,17),(2.65,20),(.49,20),(2.3,21),(.84,21),(1.98,22),(1.16,22),(1.6,22))):
        n=int(L*2.4)
        for k in range(n):
            u=k/n;X=x+np.cos(a)*L*u;Y=y-np.sin(a)*L*u+abs(np.cos(a))*u*u*8;h=2.7*np.sin(np.pi*min(1,u*.86+.10))**.75;nx,ny=np.sin(a),np.cos(a)
            for q in np.arange(-round(h),round(h)+1):
                e=abs(q)>=round(h);sd_=q*(1 if np.cos(a)>=0 else -1)<0;c=ramp('3c1c14')[0] if q==0 and u<.86 else PALG[int(np.clip(round(3.4+(1.1 if sd_ else -.5)-(1.8 if e and not sd_ else 0)+(1 if (k%7==0 and not e) else 0)+u*.5),0,6))];p.dot(X+nx*q,Y+ny*q,c,1+i*.3+(.05 if q==0 else 0))
    return p.done(.8)
def im_(t): a=Image.fromarray(t[0]);return a.crop(a.getbbox())
TS=[Image.fromarray(grassf.tuft(90+i,i%2,.50+.07*(i%4))[0]) for i in range(12)];TS=[t.crop(t.getbbox()) for t in TS]
def over(im,x0,x1,y,n=5):   # short blades in front of the feet
    for i in range(n):
        t=TS[int(R.integers(0,len(TS)))];x=int(x0+(x1-x0)*(i+.5)/n+R.integers(-2,3));im.alpha_composite(t,(max(0,min(im.width-t.width,x-t.width//2)),min(im.height-t.height,y-t.height+int(R.integers(2,6)))))
    return im
def place(L,W=224,H=144,feet=(),n=5,man=0,gap=22,sh=.8):   # like stand(), but the grass grows up in front
    a=stand(L,man=man,minw=W,minh=H,gap=gap,sh=sh).convert('RGBA');w=a.width;x=(w-(56 if man else 0)-sum(q.width for q in L)-gap*(len(L)-1))//2;b=a.height-26
    for i,q in enumerate(L):
        for f0,f1,dy in (feet or ((0,1,0),)): over(a,x+q.width*f0,x+q.width*f1,b+dy,n)
        x+=q.width+gap
    return a.convert('RGB')
# ---- the pond. Two dots at a time: brown bed near the bank, then darker and bluer by steps
def pond(W=320,H=240,seed=4):
    o,n=land(W,H);w,h=W//2,H//2;yy,xx=np.mgrid[0:h,0:w];R=np.random.default_rng(seed);cx,cy=w*.5,h*.53
    a=np.arctan2((yy-cy)/(h*.37),(xx-cx)/(w*.41));f=np.hypot((xx-cx)/(w*.41),(yy-cy)/(h*.37));S=f<1+.10*np.sin(a*2+.6)+.07*np.sin(a*3+2)+.05*np.sin(a*5)+(vn(xx/9.,yy/8.,seed)-.5)*.16
    d=edt(S);up=np.zeros((h,w),int);S1=S.copy()
    BANK=ramp('6c4428','7c5030','94643c','b07c4c','c8985c','dcb478','ecd09c');FULL=o.copy();g0=np.asarray(o)[::2,::2].astype(int).copy();o=g0.astype(float)
    # the far bank, seen from the side: earth with roots, then its reflection
    lip=np.zeros((h,w),int)
    for x in range(w):
        q=np.nonzero(S[:,x])[0]
        if len(q):
            y0=q[0];dp=5+int(vn(x/5.,1.,seed+2)*3)
            for k in range(dp): lip[min(h-1,y0+k),x]=dp-k
    # under the water: sand and mud with stones, painted dry first
    BED=ramp('6c4c30','8c6840','ac8854','c8a468','dcbc80','ecd49c','f8e8bc');t=2.9+(vn(xx/7.,yy/4.,seed+11)-.5)*2.4+(vn(xx/2.2,yy/1.6,seed+12)-.5)*1.4;rp=(np.sin(yy*1.1+vn(xx/9.,yy/9.,seed+3)*7)>.72);t=t+rp*.8;bed=BED[np.clip(np.round(t),0,6).astype(int)].astype(float)
    ST=[ramp('54505c','74707c','9490a0','b4b0bc','d4d0d8'),ramp('5c4438','806050','a48470','c4a890','e0ccb4'),ramp('40505c','607480','8498a4','a8bcc4','d0dce0')];solid=np.zeros((h,w),bool)
    def rock(x,y,rx,ry,pal,to,mk=None):
        for j in range(-int(ry)-1,int(ry)+2):
            for i in range(-int(rx)-1,int(rx)+2):
                q=(abs(i)/(rx+.3))**2.4+(abs(j)/(ry+.3))**2.4;Y,X=int(y+j),int(x+i)
                if q>1 or not(0<=Y<h and 0<=X<w): continue
                to[Y,X]=pal[int(np.clip(round(2.2-(i/rx)*.8-(j/ry)*1.3-(1.4 if q>.6 and i+j>0 else 0)),0,4))]
                if mk is not None: mk[Y,X]=1
    ys,xs=np.nonzero(S&(d>3)&(d<22));
    for i in R.choice(len(xs),64,replace=False): r=R.choice([1.4,2,2.8,3.8],p=[.4,.3,.2,.1]);rock(xs[i],ys[i],r,r*.7,ST[int(R.integers(0,3))],bed)
    # depth: how much blue lies over the bed
    dd=d+(vn(xx/10.,yy/6.,seed+21)-.5)*7+(yy/h-.5)*-5;st=np.digitize(dd,[5,10,15,20.5,27]);TINT=np.array([[176,236,224],[112,214,216],[58,176,206],[32,134,190],[24,98,166],[22,72,138]],float);MIX=np.array([.13,.32,.56,.78,.92,.97]);wat=bed*(1-MIX[st][...,None])+TINT[st]*MIX[st][...,None]
    # weeds and fish under the water: tinted by the depth they are at
    def under(px,py,c,al=.75):
        if 0<=py<h and 0<=px<w and S[py,px]: k=MIX[st[py,px]]*(.42 if al<.9 else .22);wat[py,px]=wat[py,px]*(1-al)+(np.array(c)*(1-k)+TINT[st[py,px]]*k)*al
    ys,xs=np.nonzero(S&(d>8)&(d<20))
    for i in R.choice(len(xs),13,replace=False):
        for s in range(int(R.integers(3,6))):
            L=int(R.integers(6,12));sx=xs[i]+s*2-4
            for k in range(L): under(int(sx+np.sin(k*.6+s)*1.4),int(ys[i]-k),(JADE if s%2 else PALG)[2+(k>L*.6)*1+(s%3==0)*1],.85);k%3==1 and under(int(sx+np.sin(k*.6+s)*1.4)+(1 if s%2 else -1),int(ys[i]-k),PALG[3],.7)
    FISH=['...oo....','.ooabb.o.','oabbabboo','oabbaabbo','.ooabbo.o','...oo....'];
    for x,y,fl,c in ((.36,.62,0,('b83c10','f07820','ffb858')),(.58,.45,1,('b83c10','f07820','fff0dc')),(.66,.68,0,('8c2418','e84828','ffd0a0')),(.47,.77,1,('345064','4c7088','6c94a8'))):
        x,y=int(w*x),int(h*y);cc={k:ramp(v)[0] for k,v in zip('oba',c)}
        for j,r in enumerate(FISH):
            for i,q in enumerate(r[::-1] if fl else r):
                if q!='.': under(x+i,y+j,cc[q],.92);
        for j,r in enumerate(FISH):
            for i,q in enumerate(r[::-1] if fl else r):
                if q!='.' and 0<=y+j+6<h and S[y+j+6,min(w-1,x+i+2)] and st[y+j+6,min(w-1,x+i+2)]<5: wat[y+j+6,x+i+2]*=.86
    # light on the bottom (only where it is shallow), and on the top
    net=np.abs(np.sin(xx*.42+vn(xx/6.,yy/5.,31)*6)+np.sin(yy*.8+vn(xx/7.,yy/4.,32)*6))<.16;q=net&(st<3)&(d>2);wat[q]=wat[q]*.55+np.array([244,255,236])*.45
    gl=(vn(xx/6.,yy/1.1,33)>.87)&(st>=3);wat[gl]=wat[gl]*.45+np.array([150,226,244])*.55;gl=(vn(xx/7.,yy/1.,34)>.955)&(st>=2);wat[gl]=[226,250,252]
    q=(vn(xx/8.,yy/1.4,35)<.14)&(st>=4);wat[q]*=.86
    wat[S&(d<1.6)]=wat[S&(d<1.6)]*.5+np.array([232,252,240])*.5
    o[S]=wat[S]
    k=(lip>0);tt=np.where(lip>0,2.6+(vn(xx/3.,yy/2.,41)-.5)*2.6-(lip<=1)*1.6+(lip>=5)*-.8,0);o[k]=BANK[np.clip(np.round(tt),0,6).astype(int)][k]
    # shade the bank throws, and the foam line under it
    for x in range(w):
        q=np.nonzero(lip[:,x])[0]
        if len(q):
            y=q[-1]+1
            if y<h-8 and S[y,x]:
                for j in range(6): o[y+j,x]=o[y+j,x]*(.62+.05*j) if S[y+j,x] else o[y+j,x]
                if vn(x/3.,2.,43)>.4: o[y,x]=[206,240,232]
    # the near bank: wet earth, then grass
    e=edt(~S);wet=(~S)&(e<=1.6);o[wet]=BANK[1];wet=(~S)&(e>1.6)&(e<=2.9);o[wet]=o[wet]*.6+np.array([60,64,24])*.4
    im=Image.fromarray(np.clip(o,0,255).astype('uint8')).convert('RGBA');buf=np.asarray(im).copy();mk=np.zeros((h,w))
    # stones on the bank, half in the water
    B_=np.argwhere((~S)&(e<=1.5));B_=B_[np.argsort(np.arctan2(B_[:,0]-cy,B_[:,1]-cx))];pts=[]
    for c0,cn in ((.05,6),(.30,5),(.42,4),(.72,5),(.90,4)):
        for q in range(cn): y,x=B_[int((c0+q*.013)*len(B_))%len(B_)];pts.append((x+R.integers(-1,2),y+R.integers(-1,2),R.choice([3,4,5.2,6.5])))
    for x,y,r in sorted(pts,key=lambda k:k[1]):
        for j in range(2):
            for i in range(-int(r),int(r)+1):
                Y,X=int(y+r*.7+j),int(x+i+1)
                if 0<=Y<h and 0<=X<w: buf[Y,X,:3]=(buf[Y,X,:3]*.66).astype('uint8')
        t=buf[...,:3].copy();rock(x,y,r,r*.78,ST[int(R.integers(0,3))],t);buf[...,:3]=t
    # lily pads with their shade on the bed, a lotus, reeds
    from pondf import pad
    for x,y,r,an,fl in ((.62,.40,6,-.6,'pink'),(.70,.47,5,2.2,None),(.55,.36,4,.6,None),(.33,.76,6,-2.4,'white'),(.41,.81,4,.8,None),(.26,.50,5,-.9,None)):
        x,y=int(w*x),int(h*y)
        for j in range(-r,r+1):
            for i in range(-r-2,r+3):
                if np.hypot(i/1.3,j*1.25)<r and S[y+j+4,x+i+2]: buf[y+j+4,x+i+2,:3]=(buf[y+j+4,x+i+2,:3]*.62).astype('uint8')
        t=buf[...,:3].copy();pad(t,mk,x,y,r,an);buf[...,:3]=t
        if fl:
            p=PX(20,17);c=FC[fl];pal=np.array([c['a'],c['b'],c['c'],c['c'],c['d'],c['d'],[255,250,245]])
            for q,L in ((2.9,7),(.24,7),(2.45,8),(.69,8),(2.0,8),(1.14,8),(1.57,9)): p.leaf(10,13,q,L,4.4,pal,3+(np.cos(q)<0)*.5-.3,0)
            for i in (-1,0,1): p.dot(10+i,10,ramp('ffc42e')[0],4)
            aa,_=p.out();k=aa[...,3]>0;Y0,X0=y-13,x-10;buf[Y0:Y0+17,X0:X0+20][k]=aa[k]
    BB=np.repeat(np.repeat(buf,2,0),2,1);FO=np.asarray(FULL);same=(np.abs(BB[...,:3].astype(int)-np.repeat(np.repeat(g0,2,0),2,1)).sum(-1)<2);BB[...,:3]=np.where(same[...,None],FO,BB[...,:3]);im=Image.fromarray(BB);SS=np.repeat(np.repeat(S,2,0),2,1)
    # reeds at the back, ferns and grass at the edge
    def reed(n,sd):
        p=Q(26,34);Rr=np.random.default_rng(sd)
        for i in range(n):
            a=1.57+(i-(n-1)/2)*.16+Rr.normal()*.03;L=22+Rr.integers(-3,5);p.leaf(13+(i-(n-1)/2)*1.2,32,a,L,3.0,(PALG,JADE,LIME)[i%3],3+(a>1.57)*.6,1+i*.2)
        for i,(dx,t) in enumerate(((-4,7),(1,3),(5,9))[:max(1,n//3)]): p.stem(13+dx*.4,31,13+dx,t+6,PALY,4,1,z=3);p.st(13+dx,t+4,['.o.','obo','lbd','lbd','lbd','lbd','obo','.o.'],{k:ramp(v)[0] for k,v in dict(o='3c1c14',b='7c4424',l='b0703c',d='5c3020').items()},4)
        return p.done(.6)
    th={}
    for x in range(8,W-8):
        q=np.nonzero(SS[:,x])[0]
        if len(q): th[x]=(q[0],q[-1])
    xs=sorted(th);A=[]
    for x in xs[::9]: A.append((x+int(R.integers(-3,4)),th[x][0]+3,TU[int(R.integers(0,12))]))
    for x in xs[4::9]: A.append((x+int(R.integers(-3,4)),th[x][1]+int(R.integers(14,21)),TU[int(R.integers(0,12))]))
    A+=[(xs[int(len(xs)*.17)],th[xs[int(len(xs)*.17)]][0]+7,im_(reed(8,1))),(xs[int(len(xs)*.27)],th[xs[int(len(xs)*.27)]][0]+5,im_(reed(5,2))),(xs[int(len(xs)*.93)],th[xs[int(len(xs)*.93)]][1]+14,im_(reed(7,3))),(xs[int(len(xs)*.80)],th[xs[int(len(xs)*.80)]][0]+4,im_(fern(FERN,17,4,26,48,7,3,8))),(xs[int(len(xs)*.10)],th[xs[int(len(xs)*.10)]][1]+16,im_(fern(FERN,17,4,26,48,7,4,8)))]
    for x,y,t in sorted(A,key=lambda k:k[1]): im.alpha_composite(t,(int(max(0,min(W-t.width,x-t.width//2))),int(max(0,min(H-t.height,y-t.height+2)))))
    im=tufts(im,lambda x,y:not SS[max(0,y-22):y+14,max(0,x-14):x+14].any(),12);return im
