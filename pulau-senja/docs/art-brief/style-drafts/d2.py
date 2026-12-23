from kit import *
import a3,a2

# n: frame 0 stand 1 breathe 2 blink 3..6 walk. body moves by a.u, feet do not
F=0
class Q(A):
    def __init__(s,w,h):super().__init__(w,h);s.u={0:0,1:1,2:0,3:0,4:1,5:0,6:1}[F];s.k=0
    def px(s,x,y,c):super().px(x,y+s.u,c)
    def mask(s,kd,*a,w=1):
        if kd=='e':return super().mask(kd,a[0],a[1]+s.u,*a[2:])
        if kd=='r':return super().mask(kd,a[0],a[1]+s.u,a[2],a[3]+s.u)
        return super().mask(kd,*[(x,y+s.u) for x,y in a],w=w)
    def ln(s,r,t,*q,w=1):
        m=Image.new('1',(s.w,s.h));ImageDraw.Draw(m).line([(x,y+s.u) for x,y in q],1,w);s.stamp(m,s.C(r,t))
def gait(a,big):  # leg k: how far forward, how high
    k=a.k;a.k+=1;p=1 if k in(0,3) else -1
    if F<3:return 0,0
    f=F-3;d=big*p
    return {0:(0,2 if p>0 else 0),1:(d,0),2:(0,0 if p>0 else 2),3:(-d,0)}[f]
def leg(a,r,hx,top,fx,fy,far,wide=3,t=2):
    a.g=gait(a,3);dx,up=a.g;v=a.u;a.u=0;top+=v;fx+=dx;fy-=up
    b=max(0,t-2) if far else t;k=(top+fy)//2+1;kx=(hx+fx)//2+(1 if up else 0)
    a.poly(r,(hx-wide,top),(hx+wide,top),(kx+2,k),(kx-1,k),lo=max(0,b-1),base=b,hi=min(4,b+1))
    a.lim(r,(kx,k),(fx,fy),w=2,lo=max(0,b-1),base=b,hi=min(4,b+1));a.u=v
def hoof(a,x,y,r='slate'):
    dx,up=a.g;v=a.u;a.u=0;x+=dx;y-=up;a.box(x-1,y,x+2,y+2,r,lo=0,base=1,hi=2);a.u=v
def bleg(a,x,top,bot,w,c,paw=0,**k):
    dx,up=gait(a,2);v=a.u;a.u=0;top+=v;m=(top+bot)//2;bot-=up
    a.poly(c,(x,top),(x+w,top),(x+w+dx,bot),(x+dx,bot),**k)
    if paw:a.pts('linen',4,*[(x+dx+i,bot) for i in range(w+1)])
    a.u=v
def twig(a,x,y0,y1,c,t0,t1,i,b=2,e=2):  # bird leg
    d=0 if F<3 else [0,b,0,-b][F-3]*(1 if i else -1);up=1 if F in(3,5) and (F==3)==bool(i) else 0
    v=a.u;a.u=0;a.ln(c,t0,(x,y0),(x+d,y1-up));a.ln(c,t1,(x+d-1,y1+1-up),(x+d+e,y1+1-up));a.u=v
def eye(a,x,y):
    if F==2:a.pts(INK,0,(x-1,y+1),(x,y+1),(x+1,y+1));return
    a.pts(INK,0,(x,y),(x+1,y),(x,y+1),(x+1,y+1),(x,y-1),(x+1,y-1));a.pts('linen',4,(x,y-1))
def chicken():
    a=Q(32,32)
    for i,x in enumerate((13,18)):twig(a,x,24,28,'gold',1,3,i)
    for q in(((8,16),(3,6),(7,8)),((9,16),(1,10),(5,14)),((8,18),(1,15),(6,20))):a.poly('linen',*q,lo=1,base=3,hi=4)
    a.poly('linen',(6,16),(11,15),(17,14),(19,8),(24,8),(25,14),(24,21),(19,26),(11,26),(6,22),lo=1,base=3,hi=4)
    a.poly('linen',(9,18),(15,17),(18,20),(14,23),(10,22),o=P['linen'][0],lo=1,base=2,hi=3)
    a.poly('berry',(17,7),(17,5),(19,6),(19,3),(21,5),(22,2),(23,5),(25,4),(24,7),lo=1,base=2,hi=3);a.poly('gold',(25,11),(29,12),(25,14),lo=1,base=2,hi=3);a.poly('berry',(24,15),(26,15),(25,18),lo=1);eye(a,22,11);return a.im
def quail():
    a=Q(32,32)
    for i,x in enumerate((14,18)):twig(a,x,25,28,'gold',1,2,i,2,1)
    a.poly('earth',(4,22),(8,17),(15,15),(20,17),(22,21),(20,26),(12,27),(7,25),lo=1,base=2,hi=3)
    for x,y in((9,19),(12,18),(15,20),(12,22),(9,23),(16,24)):a.ln('earth',4,(x,y),(x+1,y+1));a.pts('earth',0,(x+2,y+1))
    a.poly('earth',(18,18),(18,12),(21,10),(24,12),(24,17),(21,20),lo=1,base=2,hi=3);a.ln('linen',4,(19,12),(23,11));a.poly('linen',(19,17),(23,17),(21,20),o=None,lo=2,base=3)
    a.poly('slate',(24,13),(27,14),(24,15),lo=0);eye(a,21,14);a.lim('earth',(20,9),(21,5),(24,4),w=1,flat=1,base=1);a.e(25,5,1,1,'earth',lo=0,base=1);return a.im
def peafowl():
    a=Q(48,40)
    a.poly('fern',(2,37),(1,30),(6,23),(16,18),(24,20),(26,27),(20,33),(10,37),lo=1,base=2,hi=3)
    for x,y in((5,33),(8,27),(13,31),(14,23),(19,27),(4,29),(10,34)):a.e(x,y,1,1,'gold',o=P['jade'][1],lo=2,base=3,hi=3);a.pts('sea',1,(x,y))
    for q in(((22,22),(6,25)),((23,25),(8,33)),((22,20),(12,20))):a.ln('jade',2,*q)
    for i,x in enumerate((27,31)):twig(a,x,29,35,'rock',1,2,i,3)
    a.poly('sea',(20,21),(25,17),(31,17),(33,8),(37,6),(40,10),(38,18),(36,26),(30,30),(23,28),lo=1,base=2,hi=4);a.poly('earth',(22,21),(28,20),(31,23),(26,26),lo=1,base=3,hi=4);a.ln('earth',1,(24,23),(28,24))
    a.pts('jade',4,(34,12),(35,15),(34,18),(33,21));a.poly('rock',(40,9),(44,11),(40,12),lo=1);eye(a,37,9);a.pts('linen',4,(36,12),(37,12),(38,12))
    for x in(34,37,40):a.ln('jade',2,(36,5),(x,2));a.pts('gold',3,(x,1),(x,0))
    return a.im
def rabbit():
    a=Q(32,32);a.e(5,22,3,3,'linen',lo=2,base=4,hi=4)
    a.poly('linen',(6,24),(8,18),(14,15),(20,17),(22,23),(20,28),(9,28),lo=1,base=3,hi=4);a.poly('linen',(8,25),(11,20),(16,21),(17,28),(8,28),o=P['linen'][0],lo=2,base=3,hi=4);a.box(9,27,17,29,'linen',lo=2,base=4,hi=4)
    a.poly('linen',(17,12),(14,3),(16,1),(19,4),(20,11),lo=2,base=3,hi=4);a.ln('rose',3,(16,4),(18,10));a.poly('linen',(21,12),(22,2),(25,1),(26,5),(24,12),lo=1,base=3,hi=4);a.ln('rose',3,(24,4),(23,10))
    a.poly('linen',(16,15),(19,11),(25,12),(28,16),(26,20),(19,21),lo=1,base=3,hi=4);eye(a,23,15);a.pts('rose',2,(28,16),(28,17));a.pts('rose',4,(21,18),(22,18));a.box(20,26,23,29,'linen',lo=2,base=4,hi=4);return a.im
def silkworm():
    a=Q(32,32);a.poly('fern',(1,29),(5,24),(16,25),(27,24),(31,28),(20,30),lo=1,base=3,hi=4);a.ln('bloom',3,(4,28),(28,27))
    for x,y in((5,23),(9,21),(13,22),(17,21),(21,19),(24,15)):a.e(x,y,3,3 if x<20 else 4,'linen',lo=1,base=3,hi=4)
    for x in(5,9,13,17):a.pts('rock',1,(x,26 if x!=9 else 25),(x+1,26 if x!=9 else 25));a.pts('gold',2,(x,20))
    eye(a,25,14);a.pts('rose',3,(24,17),(23,17));a.ln(INK,0,(23,10),(21,7));a.ln(INK,0,(26,10),(28,7));a.pts('gold',3,(21,6),(28,6));return a.im
def cow():
    a=Q(48,40);W='linen'
    leg(a,W,18,25,19,33,1);hoof(a,19,34);leg(a,W,34,25,34,33,1);hoof(a,34,34);a.lim(W,(8,16),(4,20),(4,27),w=1,flat=1,base=1);a.e(4,29,1,2,'earth',lo=1)
    a.poly(W,(8,17),(12,13),(24,12),(35,13),(38,18),(37,25),(32,29),(17,30),(10,27),(7,22),lo=1,base=3,hi=4)
    a.poly('earth',(10,16),(15,13),(20,13),(21,19),(15,22),(10,20),o=None,lo=1,base=2,hi=3);a.poly('earth',(25,20),(31,18),(34,22),(30,27),(25,26),o=None,lo=1,base=2,hi=3);a.e(23,30,3,2,'rose',lo=2,base=3,hi=4)
    leg(a,W,13,24,13,34,0,t=3);hoof(a,13,35);leg(a,W,30,24,30,34,0,t=3);hoof(a,30,35)
    for q in(((35,9),(34,4)),((42,9),(44,4))):a.lim('reed',*q,w=2,lo=2,base=3,hi=4)
    a.poly('earth',(33,11),(28,10),(27,13),(31,15),lo=1);a.poly(W,(32,10),(37,8),(43,9),(44,15),(43,21),(37,22),(33,18),lo=1,base=3,hi=4);a.poly('earth',(32,10),(37,9),(37,14),(34,16),o=None,lo=1,base=2,hi=3)
    a.poly('rose',(37,18),(45,17),(46,21),(43,24),(38,23),lo=2,base=3,hi=4);a.pts('rose',0,(40,20),(44,20));eye(a,39,13);a.e(35,26,1,1,'gold',lo=2,base=3);a.ln('clay',2,(32,22),(37,24));return a.im
def buffalo():
    a=Q(48,40);W='slate'
    leg(a,W,18,26,19,33,1);hoof(a,19,34,'ember');leg(a,W,33,26,33,33,1);hoof(a,33,34,'ember');a.lim(W,(6,17),(2,21),(3,29),w=1,flat=1,base=1);a.pts(W,0,(2,30),(3,31),(4,30))
    a.poly(W,(5,19),(9,14),(20,13),(28,10),(36,12),(40,19),(38,27),(30,31),(15,31),(7,28),lo=0,base=2,hi=3)
    for q in(((14,17),(13,22)),((19,16),(18,21)),((26,14),(26,19))):a.ln(W,1,*q)
    leg(a,W,11,25,11,34,0,4);hoof(a,11,35,'ember');leg(a,W,29,25,29,34,0,4);hoof(a,29,35,'ember')
    a.poly(W,(33,14),(38,11),(43,13),(45,19),(45,25),(41,27),(36,23),(33,19),lo=1,base=2,hi=3)
    a.lim('ember',(36,12),(29,11),(23,7),(21,2),w=3,lo=1,base=3,hi=4);a.lim('ember',(41,11),(45,8),(46,3),w=2,lo=1,base=2,hi=3);a.poly(W,(34,15),(29,15),(29,18),(33,19),lo=1)
    a.poly(W,(39,22),(46,21),(46,26),(41,27),lo=3,base=3,hi=4);a.pts(INK,0,(42,23),(45,23));eye(a,39,16);a.pts('gold',3,(44,25),(44,26));a.pts('sand',2,(20,30),(23,31),(27,30));return a.im
def sheep():
    a=Q(48,40)
    for x,f in((17,1),(31,1),(13,0),(28,0)):bleg(a,x,26,36,2,'ember',lo=0,base=1 if not f else 0,hi=2 if not f else 1)
    for x,y in((10,22),(12,16),(18,13),(25,13),(31,15),(33,21),(30,26),(23,28),(16,28),(10,26)):a.e(x,y,4,4,'linen',lo=1,base=3,hi=4)
    a.e(21,20,12,8,'linen',o=None,lo=2,base=3,hi=4)
    for x,y in((13,18),(19,16),(25,17),(16,22),(22,21),(28,21),(13,25),(19,26),(25,25),(30,17)):a.pts('linen',1,(x,y+1),(x+1,y+2),(x+2,y+1));a.pts('linen',4,(x,y),(x+1,y))
    a.poly('ember',(33,15),(29,17),(29,20),(33,20),lo=1);a.poly('ember',(33,14),(38,12),(43,16),(43,21),(39,24),(34,21),lo=0,base=1,hi=2);a.e(35,12,4,3,'linen',lo=2,base=3,hi=4);eye(a,38,17);a.pts('linen',4,(38,16));a.pts('rose',2,(43,20),(42,21));return a.im
def cat(c='gold',t=2,strp=1):
    a=Q(32,32);k=dict(lo=max(0,t-1),base=t,hi=t+1);st=(c,max(0,t-1))
    a.lim(c,(7,20),(3,16),(3,9),(6,6),w=2,**k)
    for x,f in((13,1),(20,1)):bleg(a,x,22,28,1,c,lo=0,base=max(0,t-1),hi=t)
    a.poly(c,(5,19),(9,16),(18,16),(22,18),(21,24),(9,25),(5,23),**k)
    if strp:
        for x in(9,13,17):a.ln(*st,(x,16),(x-1,20))
        a.pts(*st,(3,11),(4,11),(3,15),(4,15))
    for x in(8,18):bleg(a,x,22,28,2,c,1,**k)
    a.poly(c,(18,13),(18,5),(22,8),(25,8),(29,5),(29,13),(27,17),(20,17),**k);a.pts('rose',3,(20,8),(20,9),(27,8),(27,9))
    if strp:a.pts(*st,(23,9),(24,9),(23,10),(18,13),(29,13),(28,14))
    for x in(20,26):(a.pts(INK,0,(x-1,12),(x,13),(x+1,13),(x+2,12)) if F==2 else (a.pts(INK,0,(x,11),(x+1,11),(x,12),(x+1,12),(x,13),(x+1,13)),a.pts('lime',4,(x,12) if c!='gold' else (x,11))))
    a.poly('linen',(22,14),(25,14),(25,15),(22,15),o=None,flat=1,base=4);a.pts('rose',2,(23,13),(24,13));a.pts(INK,0,(23,14),(24,14),(22,15),(25,15));a.ln('berry',2,(19,18),(26,18));a.pts('gold',3,(23,19));return a.im
def dog(sp=0):
    a=Q(32,32);c='linen' if sp else 'sand';t=3 if sp else 2;k=dict(lo=1,base=t,hi=t+1);e='earth'
    a.lim(c,(6,18),(3,14),(4,9),w=2,**k)
    for x in(13,20):a.box(x,22,x+1,28,c,lo=0,base=1,hi=2)
    a.poly(c,(5,18),(9,16),(18,15),(22,18),(21,24),(9,25),(5,22),**k)
    if sp:a.poly(e,(9,17),(14,16),(14,20),(10,21),o=None,lo=1,base=2,hi=2)
    else:a.poly('linen',(18,19),(21,18),(20,24),(16,24),o=None,lo=2,base=3)
    for x in(8,18):bleg(a,x,22,28,2,c,1,**k)
    a.poly(c,(17,8),(20,5),(26,6),(28,10),(31,12),(30,16),(24,17),(18,15),**k)
    if sp:a.poly(e,(21,6),(26,6),(27,11),(22,12),o=None,lo=1,base=2,hi=3)
    a.poly('linen',(26,12),(30,12),(29,15),(25,16),o=None,lo=2,base=4);a.poly(e,(17,6),(20,6),(20,14),(18,16),(15,13),lo=1,base=2 if sp else 1,hi=3 if sp else 2)
    a.pts(INK,0,(30,11),(31,11),(31,12),(30,12),(26,15),(27,16),(28,15));eye(a,24,10);a.pts('rose',3,(27,17),(28,17),(27,18));a.ln('sea',2,(17,17),(24,18));a.pts('gold',3,(22,19),(22,20));return a.im
def foot(a,x,i,c):
    d,up=(0,0) if F<3 else [((0,2),(2,0),(0,0),(-2,0)),((0,0),(-2,0),(0,2),(2,0))][i][F-3];v=a.u;a.u=0;a.box(x+d,27-up,x+5+d,29-up,c,lo=1,base=3);a.u=v
def monkey():
    a=Q(32,32);c='earth';a.lim(c,(9,25),(3,24),(2,16),(5,12),(8,14),w=2,lo=0,base=1,hi=2)
    a.poly(c,(8,28),(8,20),(12,16),(19,16),(22,21),(22,28),lo=1,base=2,hi=3);a.e(17,23,3,4,c,o=None,lo=3,base=4,hi=4)
    a.lim(c,(12,20),(11,25),(15,27),w=2);a.lim(c,(20,19),(25,17),(26,13),w=2);foot(a,8,0,c);foot(a,18,1,c)
    for x in(9,24):a.e(x,9,2,2,c,lo=1,base=3,hi=4)
    a.e(16,9,7,6,c,lo=1,base=2,hi=3);a.poly('linen',(11,8),(14,6),(16,8),(18,6),(22,8),(21,13),(12,13),o=None,lo=1,base=1,hi=2);eye(a,13,9);eye(a,18,9);a.pts(INK,0,(15,13),(16,13),(17,13));a.pts('earth',0,(16,11))
    a.lim('gold',(25,11),(28,7),(28,4),w=2,lo=2,base=3,hi=4);return a.im
AN=dict(chicken=chicken,duck=a2.duck,quail=quail,peafowl=peafowl,rabbit=rabbit,silkworm=silkworm,goat=a3.goat,cow=cow,buffalo=buffalo,sheep=sheep,cat=cat,blackcat=lambda:cat('slate',1,0),greycat=lambda:cat('slate',3,1),dog=dog,spotdog=lambda:dog(1),monkey=monkey)

def shift(im,dy):
    o=Image.new('RGBA',im.size);o.paste(im,(0,dy));return o
def squash(im,k,foot):  # k>0 shorter by k rows, k<0 taller; feet stay
    w,h=im.size;b=im.getbbox();top=b[1];H=foot+1-top;o=Image.new('RGBA',im.size);p=im.load();q=o.load();N=H-k
    for y in range(N):
        sy=top+min(H-1,int((y+.5)*H/N));dy=foot+1-N+y
        if dy<0:continue
        for x in range(w):q[x,dy]=p[x,sy]
    for y in range(foot+1,h):
        for x in range(w):q[x,y]=p[x,y] if p[x,y][3] else q[x,y]
    return o
def wave(im,amp,ph,n=9.):
    w,h=im.size;o=Image.new('RGBA',im.size);p=im.load();q=o.load()
    for x in range(w):
        d=round(amp*math.sin(x/n*2+ph))
        for y in range(h):
            if 0<=y+d<h:q[x,y+d]=p[x,y]
    return o
def frames(k):
    global F
    out=[]
    for f in range(7):
        if k=='goat':
            im=a3.goat(0 if f<3 else f-3)
            if f==1:im=breathe(im,30)
            if f==2:
                p=im.load()
                for x,y in((37,11),(38,11),(39,11),(37,12)):p[x,y]=INK
                for x,y in((37,10),(38,10),(39,10)):p[x,y]=P['teak'][1]
            out.append(im);continue
        F=f if k not in('rabbit','silkworm') else (f if f<3 else 0);im=AN[k]()
        if k=='rabbit':
            if f==1:im=squash(AN0(k),1,29)
            if f>2:im=[squash(im,2,29),shift(squash(im,-1,29),-2),shift(im,-4),shift(squash(im,-1,29),-1)][f-3]
        if k=='silkworm' and f>2:im=wave(im,1.4,(f-3)*math.pi/2)
        out.append(im)
    F=0;return out
def AN0(k):
    global F
    F=0;return AN[k]()
def breathe(im,y0):  # top part one lower, so the back sinks by a row
    o=im.copy();w,h=im.size;t=im.crop((0,0,w,y0-1));o.paste((0,0,0,0),(0,0,w,y0));o.paste(t,(0,1));return o
if __name__=='__main__':
    from sheet import grid
    L=[]
    for k in AN:
        if k in('duck','dog','spotdog','cow'):continue
        L+=[(k+str(i),'',f) for i,f in enumerate(frames(k))]
    # keep the same crop so that movement shows
    S=Image.new('RGB',(7*150,len(L)//7*126),(120,150,100))
    for n,(i,_,im) in enumerate(L):
        z=3;im=im.resize((im.width*z,im.height*z),0);S.paste(im,(n%7*150,n//7*126+126-im.height),im)
    S.save('n10.png')
