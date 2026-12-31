# puts the sea farm on a moving sea. Everything in whole pixels, light in steps
import sys,json,numpy as np
from PIL import Image,ImageFont,ImageDraw
from vx import vn
R='/tmp/claude-0/s/907762999358/scratchpad/ray/';W,H,HZ=800,450,122;yy,xx=np.mgrid[0:H,0:W]
hx=lambda s:np.array([[int(c[i:i+2],16) for i in (0,2,4)] for c in s.split()],float)
class Sp:   # one picture with its lights
    def __init__(s,k,scale=0):
        a=np.asarray(Image.open(R+f'sea/m/{k}.png').convert('RGBA')).astype(float);n=np.asarray(Image.open(R+f'sea/m/{k}_n.png').convert('RGBA')).astype(float);s.j=json.load(open(R+f'sea/m/{k}.json'))
        s.d=a.copy();sh=n[...,2]==110;s.d[...,:3][sh]*=np.array([.80,.82,.93]);s.lum=n[...,2];s.glow=(n[...,2]>=128)&(a[...,3]>0);s.n=a.copy();s.n[...,:3][s.glow]=np.clip(hx('ffbe54')[0]+(s.lum[s.glow][:,None]-200)*.25,0,255);al=a[...,3]>0;s.lum=n[...,2]
        s.foot=s.j['foot'];s.mx=s.j['mx']
def put(c,s,x,y,a=1.,tint=None):
    h,w=s.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=s[y0-y:y1-y,x0-x:x1-x];k=(q[...,3:]/255)*a;v=q[...,:3] if tint is None else np.clip(q[...,:3]*tint,0,255);c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-k)+v*k
SEA=hx('b8e6ee 92d8ea 68c6e4 48b2da 349ecf 2a8cc2 237bb4 1e6ca6');NSEA=hx('4a6a96 3c5a8c 304c80 284274 223a6a 1e3260 1a2c56 16264c')
def sea(t,night):   # bands of blue with ragged edges, then the small waves
    p=NSEA if night else SEA;d=np.clip((yy-HZ)/(H-HZ),0,1);e=d**.62*7.2+(vn(xx/38.+t*.22,yy/9.,3)-.5)*1.5*np.clip(d*5,.15,1)+(vn(xx/11.-t*.3,yy/4.,5)-.5)*.7*np.clip(d*4,.1,1);k=np.clip(e.astype(int),0,7);c=p[k]
    lam=6+d*16;r=(yy-HZ)//np.maximum(2,(2+d*5)).astype(int);v=vn(xx/lam+np.sin(r*2.4)*9+t*(.35+.2*(r%2)),r*1.7,11);v2=vn(xx/(lam*.8)-t*.4+np.cos(r*1.9)*7,r*1.3+40,17);row=((yy-HZ)%np.maximum(2,(2+d*5)).astype(int))==0
    m=row&(v>.74)&(yy>HZ+1);c=np.where(m[...,None],p[np.clip(k-2,0,7)],c);m=row&(v2>.80)&(yy>HZ+3);c=np.where(m[...,None],p[np.clip(k+1,0,7)],c)
    m=row&(v>.90)&(yy>HZ+2);c=np.where(m[...,None],(hx('8fb0d8') if night else hx('eefaf8'))[0],c);return c
def cloud(seed,w,h):
    G=np.random.default_rng(seed);Y,X=np.mgrid[0:h,0:w];X2,Y2=X//2*2,Y//2*2;top=np.full((h,w),-9.)
    for i in range(9): cx=w*(.12+.76*G.random());ry=h*(.32+.5*(1-abs(cx/w-.5)*1.7)*G.random());rx=min(ry*1.25,cx-2,w-cx-2);cy=h-ry*.42;q=1-((X2-cx)/rx)**2-((Y2-cy)/ry)**2;top=np.maximum(top,np.where(q>0,(-(X2-cx)/rx*.55-(Y2-cy)/ry)*.8+q*.3,-9))
    al=(top>-8)&(Y2<h-2);al&=~((Y2>h-7)&(vn(X2/9.,Y2/3.,seed)>.62));k=np.clip(((top+.75)*1.9+(vn(X2/7.,Y2/5.,seed+3)-.5)*1.1).astype(int),0,4);o=np.zeros((h,w,4));o[...,:3]=hx('a4c8e8 c0dbf0 dcebf5 f3f8f7 ffffff')[k];o[...,3]=al*255;return o
CL=[(cloud(3,190,58),-20,58),(cloud(8,150,44),250,74),(cloud(5,230,70),440,48),(cloud(14,120,32),690,84),(cloud(21,90,20),180,28),(cloud(23,110,22),600,16)]
def sky(t,night):
    p=hx('1c2250 262c62 343a78 4c4a8c 74609c a87aa0 dc9c98 f4bc92') if night else hx('4aa4e4 5cb2ea 72c0ee 8accf2 a2d8f4 bae4f4 d0ecf2 e0f2ee');e=(yy/HZ)*7.9+(vn(xx/60.,yy/3.,9)-.5)*.6;c=p[np.clip(e.astype(int),0,7)]
    if night:
        G=np.random.default_rng(4)
        for i in range(90):
            x,y=int(G.integers(0,W)),int(G.random()**1.5*80)
            if (i*7+int(t*2))%11: c[y:y+1+(i%9==0),x:x+1+(i%9==0)]=hx('fff4d8 c8d4ff')[i%2]
    for s,x,y in CL: put(c,s,int((x+t*1.5+200)%1100)-200 if 0 else x+int(t*.8),y-(s.shape[0]-34) if 0 else y,1.,np.array([.50,.42,.66]) if night else None)
    return c
def small(s,k):   # far away: fewer pixels, still hard edges
    a=s.astype(float);h,w=a.shape[:2];im=Image.fromarray(a.astype('uint8'));al=np.asarray(im.getchannel('A').resize((int(w*k),int(h*k)),Image.BOX));pm=a.copy();pm[...,:3]*=pm[...,3:]/255
    ch=[np.asarray(Image.fromarray(pm[...,i].astype('uint8')).resize((int(w*k),int(h*k)),Image.BOX)).astype(float) for i in range(3)];o=np.zeros((int(h*k),int(w*k),4));f=np.maximum(al/255.,.01)
    for i in range(3): o[...,i]=np.clip(np.round(ch[i]/f/14)*14,0,255)
    o[...,3]=(al>70)*255;return o
sys.path.insert(0,R+'../npc');import turn;turn.S[0]=1;MAN={k:np.asarray(turn.people.sheet(k)).astype(float) for k in ('me','joy','benny','mei','finn')};turn.S[0]=0
def man(k,row,fr): return MAN[k][row*42:row*42+42,fr*32:fr*32+32]
S={k:Sp(k) for k in ('boat','yard','pen','skiff','bell','rig')}
NT=np.array([.40,.44,.78])
class Scene:
    def __init__(s,t,night): s.t=t;s.nt=night;s.c=sky(t,night);m=yy>=HZ;s.c=np.where(m[...,None],sea(t,night),s.c);s.lights=[];s.K=np.zeros((H,W),bool);s.u=np.zeros((H,W,4))
    def tint(s): return NT if s.nt else None
    def under(s,q,x,y): # something below the surface
        h,w=q.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
        if x1>x0 and y1>y0: a=q[y0-y:y1-y,x0-x:x1-x];m=a[...,3]>0;s.u[y0:y1,x0:x1][m]=a[m]
    def sink(s):   # lay the under water picture in: it sways, and gets bluer the deeper it hangs (alpha says how clear)
        o=np.zeros_like(s.u);dx=np.round(1.3*np.sin(np.arange(H)*.42+s.t*2.2)).astype(int)
        for y in range(H): o[y]=np.roll(s.u[y],dx[y],0)
        k=np.floor(o[...,3:]/255*6)/6;v=o[...,:3]*(np.array([.42,.52,.84]) if s.nt else np.array([.72,.96,1.0]));s.c=s.c*(1-k)+v*k
    def refl(s,q,x,foot,deep=44,a=.42):   # the picture upside down in the water, broken by waves
        n=min(deep,foot,H-foot)
        if n<=0: return
        for i in range(n):
            if (i+int(s.t*5))%7==0: continue
            r=int(foot-2-i*1.0)
            if r<0: break
            row=q[r] if r<q.shape[0] else None
            if row is None: continue
            y=s.fy+i;dx=int(round(1.8*np.sin(i*.55+s.t*3)*(i/14.+.35)))
            if not(0<=y<H): continue
            X0=x+dx;a0,a1=max(0,X0),min(W,X0+q.shape[1]);p=row[a0-X0:a1-X0];k=(p[:,3:]/255)*a*(1-np.floor(i/n*4)/4);v=p[:,:3]*(NT if s.nt else np.array([.62,.84,.98]));s.c[y,a0:a1]=s.c[y,a0:a1]*(1-k)+v*k
    def foam(s,q,x,fy,foot,col=None):   # a broken white line where it meets the water
        al=q[...,3]>0;h=q.shape[0];bot=np.where(al.any(0),h-1-np.argmax(al[::-1],0),-1);c=hx('a8c0e4 7c98cc') if s.nt else hx('ffffff c4ecf4')
        for i in range(q.shape[1]):
            if bot[i]<foot-60 or bot[i]<0: continue
            y=fy+bot[i]-foot+1;X=x+i
            if 0<=X<W and 0<=y<H-2:
                f=vn(np.array(X/7.+s.t*.8),np.array(fy*1.),21);
                if f>.30: s.c[y,X]=c[0]
                if f>.56: s.c[y+1,X]=c[1]
                if .2<vn(np.array(X/9.-s.t*.6),np.array(fy+9.),23)<.36: s.c[min(H-1,y+3),X]=c[1]
    def thing(s,k,x,fy,bobs=0,refl=44,shade=1,pre=None):   # x: where block 0 stands, fy: the waterline of its front
        q=S[k];b=int(round(bobs*np.sin(s.t*1.5+x*.05)));img=(q.n if s.nt else q.d);X=x-q.mx;s.fy=fy
        if shade:
            al=q.d[...,3]>0;w=np.where(al.any(0))[0];cx,rx=X+(w[0]+w[-1])/2,(w[-1]-w[0])/2;m=((xx-cx-6)/(rx+9))**2+((yy-fy+shade)/(shade*1.05))**2<1+(vn(xx/9.,yy/4.+s.t*.4,31)-.5)*.22;s.c[m]*=np.array([.74,.82,.90])
        if refl: s.refl(img,X,q.foot,refl)
        s.foam(img,X,fy,q.foot);im=img
        if s.nt: im=img.copy();im[...,:3]=np.where(q.glow[...,None],im[...,:3],im[...,:3]*NT)
        put(s.c,im,X,fy-q.foot+b);s.keep(q.glow,q.d[...,3]>0,X,fy-q.foot+b)
        for lx,ly,gy,r in q.j['lights']: s.lights.append((X+lx,fy-q.foot+ly+b,34 if r=='w' else r*.62))
        return X,fy-q.foot+b
    def keep(s,g,al,x,y):
        h,w=g.shape;x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
        if x1>x0 and y1>y0: a=al[y0-y:y1-y,x0-x:x1-x];s.K[y0:y1,x0:x1]=np.where(a,g[y0-y:y1-y,x0-x:x1-x],s.K[y0:y1,x0:x1])
    def folk(s,k,x,y,row,fr): 
        s.keep(np.zeros((42,32),bool),man(k,row,fr)[...,3]>0,x-16,y-39)
        m=((xx-x)/9.)**2+((yy-y)/3.4)**2<1;s.c[m]*=.72;put(s.c,man(k,row,fr),x-16,y-39,1.,s.tint())
    def lamps(s):
        if not s.nt: return
        g=np.zeros((H,W,3));old=s.c.copy()
        for x,y,r in s.lights:
            a,b,c,e=max(0,int(x-r-3)),min(W,int(x+r+4)),max(0,int(y-r-3)),min(H,int(y+r+4))
            if b<=a or e<=c: continue
            Y,X=yy[c:e,a:b]//3*3+1,xx[c:e,a:b]//3*3+1;d=np.sqrt((X-x)**2+((Y-y)*1.15)**2)/r;g[c:e,a:b]=np.maximum(g[c:e,a:b],np.clip(np.ceil((1-d)*5)/5,0,1)[...,None]*np.array([1,.72,.36])*np.where(Y<HZ,.42,1.)[...,None])
        s.c=np.where(s.K[...,None],old,s.c*(1+g*1.25)+g*np.array([46,26,8]))
# ---- the crops that hang from the lines
def leaf_(cols,L,w,seed,t,ph): 
    o=np.zeros((L,26,4));c=hx(cols)
    for k in range(L):
        x=13+round((k/L)*3.4*np.sin(k*.16+t*1.4+ph)+1.2*np.sin(k*.4+seed));ww=max(1,int(w*(1 if 3<k<L-6 else .6))+(k%6<3)*1);cl=1.0-.62*np.floor(k/L*4)/4
        for i in range(ww): o[k,min(25,max(0,x-ww//2+i))]=[*c[(0 if i==0 else 2 if i==ww-1 else 1)],255*cl]
    return o
def bunch(L,t,ph):   # mussels round a rope
    o=np.zeros((L,20,4));c=hx('232a54 38447c 5a6cac 8c9ccc');G=np.random.default_rng(int(ph*7)+3)
    for k in range(0,L-3,3):
        w=3+int(2*np.sin(k*.35+ph)>0)+(8<k<L-9)*1;cl=1-.55*np.floor(k/L*4)/4
        for x in range(10-w,10+w,3): o[k:k+3,x:x+2]=[*c[1+(G.random()<.35)],255*cl];o[k,x]=[*c[3 if x<10 else 2],255*cl];o[k+2,x+1]=[*c[0],255*cl]
    return o
def tower(n,t,ph):   # a lantern net, floor over floor of oysters
    o=np.zeros((n*13+3,24,4));c=hx('3c6474 9cc4c8 fff8ec e4d4cc b09ca0');G=np.random.default_rng(int(ph*5)+9)
    for f in range(n):
        y=f*13;cl=1.-.40*f/max(1,n);o[y:y+2,2:22]=[*c[1],255*cl];o[y,2:22]=[*c[1],255*cl];o[y+1,3:21]=[*c[0],255*cl]
        for x in range(4,20,4):
            if G.random()<.86: o[y+7:y+11,x:x+3]=[*c[3],255*cl];o[y+7,x:x+2]=[*c[2],255*cl];o[y+10,x+1:x+3]=[*c[4],255*cl]
        for z in range(2,13):
            for x in range(2,22):
                if (x in(2,21)) or ((x+z)%5==0 and o[y+z,x,3]==0): o[y+z,x]=[*c[1 if x!=21 else 0],200*cl]
    return o
def buoy(c,x,y,r,cols,tint): 
    p=hx(cols);Y,X=np.mgrid[-r-1:r+2,-r-1:r+2];m=X*X+Y*Y<=r*r+1;k=np.clip(np.round((-X*.5-Y*.7)/r*1.5+1.4),0,3).astype(int);o=np.zeros((*m.shape,4));o[...,:3]=p[k];o[...,3]=m*255;ed=m&(X*X+Y*Y>(r-1)**2+1)&(Y+X>0);o[ed,:3]=p[0]*.72;put(c,o,x-r-1,y-r-1,1.,tint)
OR='c8541c f08428 ffa848 ffd898';WH='b0a8b0 e0dcd8 fffaf0 ffffff';YE='c08414 f0b428 ffd850 fff0a8';RD='942420 cc3c30 f0604c ffa48c'
def line_(s,x0,x1,y,gap,kind,ph,off=0,r=5,deep=40):
    n=0;t=s.t;top=[]
    for x in range(x0,x1,gap):
        yb=y+round(1.2*np.sin(t*1.7+x*.045));top.append((x,yb,n));n+=1
    for i,(x,yb,n) in enumerate(top):
        if kind=='kelp':
            for q in range(3): s.under(leaf_(('5c6414 98a02c d0c848','4c5c1c 7c8c2c b0b83c','6c5c18 b0942c e4c850')[(i+q)%3],int(deep*(.78+.3*((i*3+q*5)%7)/7)),4,i+q,t,x*.05+q),x-13+(q-1)*7,yb+3)
        elif kind=='nori':
            for q in range(3): s.under(leaf_(('8c2848 d04c74 ff8cac','70244c b83c68 f0749c')[(i+q)%2],int(deep*(.6+.3*((i*3+q*5)%7)/7)),4,i+q+4,t,x*.05+q),x-13+(q-1)*7,yb+3)
        elif kind=='mus': s.under(bunch(deep,t,x*.3),x-10,yb+3)
        elif kind=='oys': s.under(tower(max(2,deep//13),t,x*.3),x-12,yb+3)
    return top
def tops(s,top,r=5,cols=(OR,WH)):
    for (x,y,n),(x2,y2,_) in zip(top,top[1:]):
        for i in range(x,x2): u=(i-x)/(x2-x);yy_=round(y+(y2-y)*u+3*u*(1-u)*4*.5);0<=i<W and 0<=yy_<H and s.c.__setitem__((yy_,i),(hx('d8b878 8c6c44')[i//2%2])*(NT if s.nt else 1))
    for x,y,n in top:
        if 0<=x<W: s.c[min(H-1,y+r):min(H-1,y+r+1),max(0,x-r-1):x+r+2]=(hx('a8c0e4') if s.nt else hx('e8f8fa'))[0]
        buoy(s.c,x,y,r,cols[n%len(cols)],s.tint())
def fishy(L,cols,flip): 
    c=hx(cols);h=max(5,L//2);o=np.zeros((h,L,4));Y,X=np.mgrid[0:h,0:L];b=((X-L*.42)/(L*.42))**2+((Y-h/2+.5)/(h*.5))**2<=1;o[b]=[*c[1],215];o[b&(Y<h*.4)]=[*c[0],215];o[b&(Y>h*.68)]=[*c[2],215];tl=(X>L*.76)&(np.abs(Y-h/2+.5)<=(X-L*.72)*.8);o[tl]=[*c[0],215];o[max(0,int(h*.35)),max(1,int(L*.15))]=[20,20,40,230];return o[:,::-1] if flip else o
def bird(s,x,y,f,sz=1,flip=0):
    P=["ww.........ww",".gww.....wwg.","..gwww.wwwg..","....gwwwwbo..",".....gww.....","......g......"] if f==0 else [".....b.......","....wwwbo....","..gwwwwwwwg..",".ggw..g..wgg.","gg.........gg","............."] if f==1 else ["....ww.....","...wwbwoo..","...wwww....",".gggwwww...","gggggwww...","..gggww....","....o.o...."];col=dict(zip('wgbo',hx('ffffff 9cacc0 40405c f0a030')))
    for j,r in enumerate(P):
        r=r[::-1] if flip else r
        for i,ch in enumerate(r):
            if ch!='.' and 0<=y+j<H and 0<=x+i<W: s.c[y+j,x+i]=col[ch]*(NT if s.nt else 1)
def frame(t,night=0):
    s=Scene(t,night)
    # ---- far away: the rig, behind the haze
    q=S['rig'];im=(q.n if night else q.d);k=.60;f=small(im,k);hz=(hx('5c5480') if night else hx('b4dcee'))[0];g=small(np.dstack([im[...,:3]*q.glow[...,None],q.glow*255.]),k)[...,3]>0;f[...,:3]=np.where(g[...,None]&bool(night),f[...,:3],(f[...,:3]*(NT*1.1 if night else 1))*.62+hz*.38);RX,RY=596,HZ+9-int(q.foot*k);s.fy=HZ+9;s.refl(f,RX,int(q.foot*k),30,.40);put(s.c,f,RX,RY)
    for x,w in ((RX+34,14),(RX+66,14),(RX+100,14)): s.c[HZ+8+int(t*3+x)%2,x-3:x+w-4]=(hx('9cb4dc') if night else hx('ffffff'))[0]
    fx,fy=RX+int((203+q.mx)*k),RY+int((q.foot-128-.5*36)*k);G=np.random.default_rng(int(t*9)%6);hh=11+int(G.integers(0,5))   # the flame
    for i in range(hh):
        wd=max(1,round(3.2*(1-(i/hh))**.8*(1.0+.3*np.sin(i+t*20))));dx=round(i*.45+1.4*np.sin(i*.8+t*14)*(i/hh));y=fy-i;s.c[y,fx+dx-wd:fx+dx+wd]=hx('fff6c0 ffd850 ff9c30 f0602c')[min(3,int(i/hh*4))]
    if night:
        d=np.sqrt((xx//3*3-fx)**2+((yy//3*3-fy+6)*1.1)**2)/88;s.c+=np.clip(np.ceil((1-d)*6)/6,0,1)[...,None]*np.array([120,62,20])*.8
        for i in range(34): w_=2+int(5*vn(np.array(i*.7),np.array(t*2.),44));s.c[HZ+8+i*2,fx-w_:fx+w_]=s.c[HZ+8+i*2,fx-w_:fx+w_]*.5+np.array([255,170,70])*.5*(1-i/40)
        if int(t*1.4)%2==0: s.c[RY+int((q.foot-190-19)*k)-1:RY+int((q.foot-190-19)*k)+2,RX+int((82+q.mx)*k)-1:RX+int((82+q.mx)*k)+2]=[255,80,60]
    for i in range(9):   # smoke in steps, far away
        a=(t*.5+i/9*3)%3/3;px,py=fx+int(8+a*70),fy-14-int(a*26);r=3+int(a*6);m=(((xx//2*2-px)/r)**2+((yy//2*2-py)/(r*.6))**2<1);s.c[m]=s.c[m]*(.80+.18*a)+(np.array([70,60,80]) if night else np.array([150,150,165]))*(.20-.18*a)
    # ---- the line nobody crosses: yellow floats, a rope, and the bell
    far=[(x,HZ+22+int(3*np.sin(x*.02))+int(round(.8*np.sin(t*2+x))),n) for n,x in enumerate(range(372,W+20,17))];tops(s,far,2,(YE,YE,RD))
    # ---- lines behind the boat, small because they are far
    for y,g,r in ((HZ+16,13,1),(HZ+30,19,2),(HZ+48,26,3)): tops(s,[(x,y+int(round(.7*np.sin(t*1.6+x*.07))),n) for n,x in enumerate(range(-6+y%9,(y*2)-40 if y<HZ+40 else 60,g))],r,(OR,WH))
    # ---- under water: what hangs from the near lines, the fish, the nets
    L1=line_(s,-6,206,346,30,'kelp',0,deep=44);L2=line_(s,8,212,398,32,'oys',0,deep=46);L3=line_(s,300,626,388,31,'nori',0,deep=34);L4=line_(s,268,W+20,424,34,'mus',0,deep=40)
    PN=((716,262),(710,364))
    for (px,py) in PN:
        m=((xx-px)/68)**2+((yy-py)/33)**2<1;s.c[m]*=np.array([.70,.80,.86]) if not night else .8
        for y in range(py-32,py+32,5): xs=np.where(m[y])[0] if 0<=y<H else []; len(xs) and s.c.__setitem__((y,xs[(xs+y)%5==0]),s.c[y,xs[(xs+y)%5==0]]*.72)
        for i in range(15):
            a=t*(.55+.12*(i%3))+i*.42;rr=.45+.5*((i*5)%7)/7;x=px+np.cos(a)*56*rr;y=py+np.sin(a)*27*rr;q_=fishy(12+(i%3)*2,('f08c5c d86c48 ffd0a8','c8d4e0 90a8c0 f8fcff')[px>700],np.sin(a)<0);s.under(q_,int(x-7),int(y-3))
    for i in range(9): x=(i*61+t*17*(1+.2*(i%2)))%1000-90;y=368+(i*37)%74;s.under(fishy(9,'2c6c94 245c84 3c7ca4',1),int(x),int(y))
    s.sink()
    for (px,py) in PN: pass
    # ---- the big things, back to front
    s.thing('bell',560,176,1,18,8)
    s.thing('boat',44,268,1,40,26);s.folk('joy',44+236,268-17-19,0,8 if int(t*1.7+1)%6 else 9);smx=[(44+82,268-224+0)]
    cx,cy=44+82,268-int(17+115+31)
    for i in range(8):
        a=(t*.32+i/8)%1;px,py=cx+int(a*a*46+3*np.sin(a*9+i)),cy-int(a*52);r=3+int(a*7);m=((xx//2*2-px)**2+((yy//2*2-py)*1.15)**2<r*r);s.c[m]=s.c[m]*(.35+.6*a)+(np.array([120,110,150]) if night else np.array([250,250,252]))*(.65-.6*a)
    for (px,py) in PN[:1]: s.thing('pen',px-90,py,1,0,0)
    X,Y=s.thing('yard',150,316,0,20,0)
    s.folk('mei',150+352,316-11-31,0,8 if int(t*2)%5 else 9);s.folk('benny',150+152,316-11-13,1,8)
    for (px,py) in PN[1:]: s.thing('pen',px-90,py,1,0,0)
    if 1:   # a fish jumps in the near pen
        a=(t%4)/4*5
        if a<1: x=PN[0][0]-24+int(a*44);y=PN[0][1]-int(4*30*a*(1-a));q_=fishy(13,'f08c5c d86c48 ffe0c0',1);q_[...,3]=(q_[...,3]>0)*255;put(s.c,q_,x,y,1.,s.tint())
        for z in (0,1):
            b=a-z
            if 0<=b<.5 : x=PN[0][0]-20+z*46;w=int(3+b*16);s.c[PN[0][1]+4,x-w:x-w+3]=s.c[PN[0][1]+4,x+w-3:x+w]=[255,255,255]
    tops(s,L1);tops(s,L3,5,(WH,OR));s.thing('skiff',286,372,1,14,0);tops(s,L2,5,(YE,WH));tops(s,L4,5,(OR,YE))
    s.folk('me',150+94,316+58,0,8 if int(t*3)%9 else 9)
    for i,(sp,x0,y0,dx) in enumerate(((13,130,40,1),(10,420,66,-1),(16,540,30,1),(11,60,96,1))): x=int((x0+t*sp*dx*(1))%(W+40))-20;bird(s,x,int(y0+4*np.sin(t+i)),int(t*4+i)%3>0 and 1 or 0,1,dx<0)
    bird(s,570,316-22-10,2);bird(s,560+34,176-77,2,1,1)
    s.lamps();return np.clip(s.c,0,255).astype('uint8')
if __name__=='__main__':
    t,n,o=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3];Image.fromarray(frame(t,n)).resize((W*2,H*2),0).save(o)
