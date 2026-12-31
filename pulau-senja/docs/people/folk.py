# Little people built from joints: hips, knees, shoulders and hands move, every pixel is placed on the grid. All drawn here, nothing traced.
import numpy as np
from PIL import Image
W,H=28,42;GND=39            # the shoe soles stand on row GND
def hx(s): return np.array([int(s[i:i+2],16) for i in (0,2,4)],float)
def mix(a,b,t): return a*(1-t)+b*t
def ramp(c):
    c=hx(c);l=(c@[.3,.59,.11])/255;hi=np.array([255,246,190.]);lo=np.array([58,22,84.])
    return dict(x=mix(c*(.44 if l>.3 else .52),lo,.30),d=mix(c*.72,lo,.15),b=c,l=mix(np.minimum(c*1.14+10,255),hi,.13),h=mix(np.minimum(c*1.22+18,255),hi,.30))
class G:
    def __init__(s): s.m=[[None]*W for _ in range(H)]
    def p(s,x,y,m,t='b'):
        if 0<=x<W and 0<=y<H: s.m[y][x]=(m,t)
    def span(s,x0,x1,y,m,left='l',right='d',mid='b'):
        for x in range(x0,x1+1): s.p(x,y,m,left if x==x0 and x1>x0 else right if x==x1 else mid)
    def flat(s,x0,x1,y,m,t='b'):
        for x in range(x0,x1+1): s.p(x,y,m,t)
    def grid(s,rows,x0,y0,key):
        for j,r in enumerate(rows):
            for i,c in enumerate(r):
                if c in key: s.p(x0+i,y0+j,*key[c])
# letters used in the hand drawn hair and hats
def K(m='hair',n='hat'): return {'x':(m,'x'),'d':(m,'d'),'H':(m,'b'),'i':(m,'l'),'j':(m,'h'),'X':(n,'x'),'D':(n,'d'),'N':(n,'b'),'M':(n,'l'),'J':(n,'h'),'k':('skin','b'),'s':('skin','d'),'F':('acc','b'),'f':('acc','d'),'g':('acc','l')}
# ---- the walk, eight steps. For one leg: how far the foot is in front, how high it is, how far the knee pushes forward
STEP=[(4,0,1),(3,0,1),(1,0,0),(-1,0,0),(-4,0,1),(-4,2,2),(-1,3,3),(3,1,2)]
BOB=[1,1,0,0,1,1,0,0]
ARM=[-4,-3,-1,1,4,3,1,-1]     # the hand on the same side goes the other way
def leg_side(g,c,hipx,hipy,foot,lift,knee,near,w=3):
    m,sh=c.get('legm','leg'),'shoe';fy=GND-lift;n=fy-1-hipy;bare=c.get('bare',0);t=('l','d','b') if near else ('d','x','d')
    kx=hipx+foot/2+knee;fx=hipx+foot;half=n/2
    for i in range(n):
        y=hipy+i;x=hipx+(kx-hipx)*(i/half) if i<=half else kx+(fx-kx)*((i-half)/max(1,n-half));x=int(np.floor(x+.5))
        mm='skin' if bare and i>=n-bare else m;ww=w-1 if mm=='skin' and w>2 else w
        g.span(x-1,x-2+ww+0,y,mm,*t)
    x=int(np.floor(fx+.5));up=lift>1
    st=('l','d','b') if near else ('d','x','d')
    if foot<=-3 and lift==0:                # heel up, toe still down
        g.span(x-1,x+1,fy-1,sh,*st);g.span(x,x+2,fy,sh,*st);g.p(x-2,fy-2,sh,st[1]) if 0 else None
    elif up: g.span(x-2,x,fy-1,sh,*st);g.span(x-2,x+1,fy,sh,*st)
    else: g.span(x-1,x+1,fy-1,sh,*st);g.span(x-1,x+2,fy,sh,*st)
def arm_side(g,c,sx,sy,hand,near,n):
    slv=c.get('slv',n);t=('l','d','b') if near else ('d','x','d');bend=.9 if hand>0 else .2
    for i in range(n):
        q=i/max(1,n-1);x=sx+hand*(q**1.25)+(bend if 0<i<n-1 else 0)*(1 if hand>0 else -.4);x=int(np.floor(x+.5));y=sy+i-(1 if abs(hand)>3 and i==n-1 else 0)
        g.span(x-1,x+(1 if i<n-1 or 1 else 0),y,'slv' if i<slv else 'skin',*t)
    x=int(np.floor(sx+hand+.5));y=sy+n-(1 if abs(hand)>3 else 0);k='skin' if not c.get('glove') else 'glove'
    g.span(x-1,x+1,y,k,*t);g.span(x-1,x,y+1,k,t[2],t[1],t[2])
def legs_front(g,c,cx,hipy,ph,back,gap=1,w=3):
    # phase 0 to 3 the left foot is the front one. A foot that comes forward is lower and bright, one that goes back is short and dark
    m=c.get('legm','leg');sh='shoe';bare=c.get('bare',0)
    for side in (0,1):
        f,l,k=STEP[ph if side==0 else (ph+4)%8] if ph>=0 else (0,0,0)
        if back: f=-f
        fy=GND-l-(1 if f<-2 and ph>=0 else 0)+(0 if ph<0 else 0);away=ph>=0 and (f<-2 or l>1)
        x0=cx-gap-w if side==0 else cx+gap
        if ph>=0 and l>1: x0+=1 if side==0 else -1
        t=('d','x','d') if away else ('l','d','b')
        for y in range(hipy,fy-1):
            mm='skin' if bare and y>=fy-1-bare else m;g.span(x0,x0+w-1,y,mm,*t)
        g.span(x0,x0+w-1,fy-1,sh,*t);
        if away and not back: g.flat(x0,x0+w-1,fy,sh,'x')
        else: g.span(x0-(1 if side==0 else 0),x0+w-1+(1 if side else 0),fy,sh,*t)
def arm_front(g,c,prof,cx,sy,n,swing,side,back):
    slv=c.get('slv',n);s=-swing if back else swing;n2=n-(2 if s<-2 else 1 if s<0 else 0);x=None
    for i in range(n2+2):
        a,b=prof[min(i+1,len(prof)-1)];q=a-2 if side==0 else b+1
        x=q if x is None else (min(x,q) if side==0 else max(x,q));inn=(1 if s>0 and i>=n2-2 else 0)+(1 if s>2 and i>=n2 else 0);xx=cx+x+(inn if side==0 else -inn)
        hand=i>=n2;m=('glove' if c.get('glove') else 'skin') if hand or i>=slv else 'slv';dk=s<-2;t=('d','x','d') if dk else ('l','d','b')
        if side==0: g.p(xx,sy+i,m,t[0]);g.p(xx+1,sy+i,m,t[2]);i and g.p(xx+2,sy+i,m if not hand else 'skin','x')
        else: g.p(xx,sy+i,m,t[2]);g.p(xx+1,sy+i,m,t[1]);i and g.p(xx-1,sy+i,m if not hand else 'skin','x')
def head_front(g,c,cx,y0,blink=0,mood=0):
    # skull 12 wide, 12 high, chin on y0+11
    for j,(a,b) in enumerate([(-4,3),(-5,4),(-6,5),(-6,5),(-6,5),(-6,5),(-6,5),(-6,5),(-6,5),(-5,4),(-5,4),(-3,2)]): g.span(cx+a,cx+b,y0+j,'skin','b','d')
    for dx in (-6,5): g.p(cx+dx,y0+6,'skin','d');g.p(cx+dx,y0+7,'skin','d')
    g.flat(cx-3,cx+1,y0+5,'skin','l');g.p(cx-5,y0+8,'skin','l')
    for e,wx in ((cx-3,cx-4),(cx+2,cx+3)):
        if blink: g.flat(min(e,wx),max(e,wx),y0+7,'skin','x')
        else: g.p(e,y0+6,'ink','x');g.p(e,y0+7,'eye','b');g.p(wx,y0+6,'white','b');g.p(wx,y0+7,'white','b')
        if c.get('brow'): g.flat(min(e,wx),max(e,wx),y0+c['brow'],'browm','d')
    g.p(cx-5,y0+8,'blush','b');g.p(cx+4,y0+8,'blush','b');g.p(cx-1,y0+8,'skin','d')
    if not c.get('nomouth'): g.flat(cx-1,cx,y0+10,'skin','x');[g.p(x,y0+9,'skin','x') for x in ((cx-2,cx+1) if c.get('smile') else ())]
    g.flat(cx-3,cx+2,y0+11,'skin','d')
def head_side(g,c,cx,y0,blink=0):
    for j,(a,b) in enumerate([(-4,2),(-5,3),(-5,4),(-5,4),(-5,4),(-5,4),(-5,4),(-5,4),(-5,4),(-4,4),(-3,3),(-2,2)]): g.span(cx+a,cx+b,y0+j,'skin','d','b')
    g.p(cx+4,y0+5,'skin','l')
    # the nose sits in the face line itself: soft, a little rosy, and never gets a dark edge
    ns=c.get('nose',(0,1,1,0));w=[i for i,v in enumerate(ns) if v]
    for i in w:
        for q in range(ns[i]): g.p(cx+5+q,y0+6+i,'nose','l' if i==w[0] and len(w)>1 else 'd' if i==w[-1] and len(w)>2 else 'b')
    e=cx+3
    if blink: g.flat(e-1,e,y0+7,'skin','x')
    else: g.p(e,y0+6,'ink','x');g.p(e,y0+7,'eye','b');g.p(e-1,y0+6,'white','b');g.p(e-1,y0+7,'white','b')
    if c.get('brow'): g.flat(e-1,e,y0+c['brow'],'browm','d')
    g.p(cx+1,y0+8,'blush','b')
    if not c.get('nomouth'): g.p(cx+3,y0+10,'skin','x');g.p(cx+(2 if c.get('smile') else 4),y0+(9 if c.get('smile') else 10),'skin','x') if c.get('smile') else None
    g.flat(cx-2,cx+2,y0+11,'skin','d')
    if not c.get('noear'): g.p(cx-1,y0+7,'skin','d');g.p(cx,y0+7,'skin','l');g.p(cx-1,y0+8,'skin','x');g.p(cx,y0+8,'skin','d')
def head_back(g,c,cx,y0):
    for j,(a,b) in enumerate([(-4,3),(-5,4),(-6,5),(-6,5),(-6,5),(-6,5),(-6,5),(-6,5),(-6,5),(-5,4),(-4,3),(-3,2)]): g.span(cx+a,cx+b,y0+j,'skin','b','d')
def render(g,pal):
    R={k:ramp(v) for k,v in pal.items()}
    O=np.zeros((H,W,4),'uint8')
    for y in range(H):
        for x in range(W):
            c=g.m[y][x]
            if c: O[y,x,:3]=np.clip(R[c[0]][c[1]],0,255);O[y,x,3]=255
            else:
                for a,b in ((0,-1),(0,1),(1,0),(-1,0)):
                    if 0<=y+b<H and 0<=x+a<W and g.m[y+b][x+a] and g.m[y+b][x+a][0]!='nose':
                        m,t=g.m[y+b][x+a];m='skin' if m in('white','blush','ink','eye') else m;O[y,x,:3]=np.clip(R[m]['x']*.92,0,255);O[y,x,3]=255;break
    return Image.fromarray(O)
