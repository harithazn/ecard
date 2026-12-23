import random
from kit import *
from b1 import bx
RAMPS=dict(
 mid=[('fern',0),('fern',1),('fern',2),('lime',0),('fern',3),('lime',1),('bloom',3),('lime',3)],
 deep=[('fern',0),('fern',1),('fern',1),('fern',2),('lime',0),('fern',3),('lime',1),('bloom',3)],
 bright=[('fern',1),('fern',2),('bloom',0),('bloom',1),('bloom',2),('lime',2),('lime',3),('lime',4)],
 blue=[('leaf',0),('leaf',0),('leaf',1),('leaf',2),('leaf',2),('leaf',3),('leaf',3),('bloom',4)],
 olive=[('fern',0),('leaf',1),('leaf',2),('orchard',0),('orchard',1),('orchard',1),('orchard',2),('orchard',3)],
 rose=[('plum',0),('rose',0),('rose',1),('rose',2),('rose',2),('rose',3),('rose',4),('linen',4)],
 ember=[('clay',0),('clay',0),('clay',1),('clay',2),('batik',2),('clay',3),('batik',3),('gold',3)],
 mist=[('sea',0),('sea',1),('river',0),('river',2),('river',3),('river',4),('lagoon',3),('lagoon',4)])
RAMPS['jungle']=RAMPS['deep']
col=lambda R,t:P[R[max(0,min(7,t))][0]][R[max(0,min(7,t))][1]]
LV=dict(long=[(0,2),(0,4),(1,4),(2,3),(3,3),(4,2),(5,1)],wide=[(0,3),(0,5),(1,5),(2,4),(4,2)],round=[(0,3),(0,4),(0,4),(1,2)],
 tiny=[(0,2),(0,3),(1,2)],feather=[(0,2),(0,4),(1,5),(3,4),(5,2)],big=[(0,3),(0,6),(0,7),(1,6),(3,4),(5,2)],drop=[(0,2),(0,2),(0,2),(1,2),(1,2),(1,2),(1,1)])
def leaf(a,x,y,e,t,R,S):
    n=len(S)
    for j,(o,w) in enumerate(S):
        for z in range(w):
            k=t
            if z==w-1 or j==n-1:k=0 if t<4 else 1
            elif j==0 or (z==0 and j<n//2):k=t+1
            elif z==w//2 and 1<j<n-1:k=t-1
            a.px(x+e*(o+z),y+j,col(R,k))
        a.px(x+e*(o+w),y+j,col(R,0))
def bunch(a,x,y,R,S,seed,b,s=1):
    q=random.Random(seed);sp=[(-3,4,-1),(3,4,1),(-5,1,-1),(5,1,1),(0,3,1),(-3,-2,-1),(3,-2,1),(-1,-4,-1),(1,-4,1)]
    if len(S)<5:sp=sp+[(-5,-2,-1),(5,-2,1),(-1,6,-1),(0,0,1),(-6,3,-1),(6,3,1)]
    a.stamp(a.mask('p',(x-5,y+2),(x-4,y-2),(x,y-4),(x+4,y-2),(x+5,y+2),(x+1,y+5),(x-3,y+5)),col(R,1))
    for u,v,e in sp:
        t=4+b+(v<0)+(u<0)-(v>3)-(u>4)+q.choice((-1,0,0,1));leaf(a,x+u+q.choice((-1,0,0,1)),y+v-2+q.choice((-1,0,1)),e,max(1,min(6,t)),R,S)
# crown layouts: bunch centres (x,y,light)
CR=dict(
 dome=[(36,12,1),(25,17,1),(47,17,0),(17,27,1),(33,22,1),(54,26,-1),(43,28,0),(26,33,0),(14,38,0),(37,36,-1),(56,37,-1),(48,40,-1),(24,42,-1)],
 tall=[(36,8,1),(28,15,1),(43,15,0),(22,24,1),(36,21,1),(49,25,-1),(29,31,0),(43,31,-1),(20,36,0),(52,37,-1),(36,39,-1),(24,45,-1),(47,46,-1)],
 wide=[(36,18,1),(24,20,1),(48,19,0),(13,27,1),(33,27,1),(58,27,-1),(44,29,0),(22,34,0),(12,37,0),(36,37,-1),(58,37,-1),(49,38,-1)],
 cone=[(36,8,1),(31,17,1),(42,17,0),(26,27,1),(37,26,0),(47,28,-1),(21,37,1),(33,37,0),(45,38,-1),(53,39,-1),(17,46,0),(28,46,-1),(41,47,-1),(55,47,-1)],
 round=[(36,17,1),(26,20,1),(46,20,0),(20,29,1),(34,28,1),(52,30,-1),(24,38,0),(37,38,-1),(49,39,-1),(43,30,0)],
 small=[(36,27,1),(27,30,1),(45,30,0),(20,38,1),(35,37,1),(51,38,-1),(26,46,0),(38,46,-1),(47,46,-1)],
 vase=[(20,14,1),(35,11,1),(50,15,0),(13,24,1),(28,21,1),(42,22,0),(57,25,-1),(19,33,0),(35,31,-1),(52,34,-1)],
 layer=[(36,9,1),(28,12,1),(44,12,0),(20,25,1),(31,26,1),(43,26,0),(53,26,-1),(13,40,1),(24,41,0),(36,41,-1),(47,42,-1),(58,41,-1)])
def trunk(a,kind,r,t=2):
    o=dict(lo=t-2,base=t,hi=t+1)
    if kind=='thin':
        a.poly(r,(27,89),(32,85),(34,77),(34,45),(38,45),(38,77),(40,85),(46,88),(38,90),(33,88),**o);L=[((35,56),(23,38),2),((37,54),(49,36),2),((36,46),(36,20),2)]
    elif kind=='multi':
        a.poly(r,(24,89),(30,84),(31,76),(20,46),(24,45),(35,66),(39,44),(43,45),(40,66),(52,48),(54,51),(42,74),(43,84),(49,88),(40,90),(33,88),**o);L=[((21,46),(16,32),2),((41,44),(40,26),2),((53,49),(56,34),2)]
    elif kind=='fat':
        a.poly(r,(20,89),(27,85),(30,77),(30,52),(42,52),(42,77),(46,84),(54,88),(44,87),(38,90),(32,87),(25,90),**o);L=[((32,54),(19,38),3),((40,54),(53,38),3),((36,52),(36,26),3)]
    else:
        a.poly(r,(22,89),(29,85),(33,77),(33,64),(27,50),(30,48),(36,58),(43,46),(46,48),(40,63),(40,76),(44,84),(51,88),(43,87),(39,90),(35,87),(29,90),**o);L=[((28,50),(17,38),2),((44,48),(55,36),2),((36,58),(36,24),2)]
    for q in L:a.lim(r,*q[:-1],w=q[-1],lo=max(0,t-2),base=t-1,hi=t+1)
    x0=34 if kind!='fat' else 31
    a.ln(r,min(4,t+2),(x0,66),(x0,74));a.ln(r,t+1,(x0+1,78),(x0-3,86));a.ln(r,t-1,(38,66),(38,76),(42,85));a.ln(r,t-1,(36,72),(36,84))
    if kind=='fat':a.ln(r,t-1,(35,60),(35,68));a.ln(r,t-2,(40,58),(40,74))
def grass(a,*xs):
    for x in xs:
        for dx,h,t in((-2,3,1),(0,5,3),(2,3,2)):a.ln('bloom',t,(x,90),(x+dx,90-h))
# fruit, all hang from (x,y)
def ball(r,b,w,h=None,o=0,n=1,cap=None,spot=None):
    h=h or w
    def f(a,x,y):
        a.ln('earth',1,(x,y-3),(x,y))
        at=[(0,0)] if n==1 else [(-w,1),(w,0),(0,h+1)] if n==3 else [(-w,0),(w,1),(0,h),(-w-1,h*2),(w+1,h*2+1),(0,h*3)]
        for u,v in at:
            X,Y=x+u,y+h+v;a.e(X,Y,w,h,r,o=P[r][o],lo=b-1,base=b,hi=min(4,b+1));a.pts(r,4,(X-1,Y-h+1))
            if cap:a.pts(cap,2,(X-1,Y-h),(X,Y-h),(X+1,Y-h),(X-2,Y-h+1),(X+2,Y-h+1))
            if spot:[a.pts(*spot,(X+i,Y+j)) for i,j in((-1,1),(1,0),(0,2))]
    return f
def pod(r,b,w,h,bump=None,o=0):
    def f(a,x,y):
        a.lim('earth',(x,y-3),(x,y),w=1,lo=0,base=1);Y=y+h;a.e(x,Y,w,h,r,o=P[r][o],lo=b-1,base=b,hi=b+1)
        if bump:
            for j in range(-h+1,h):
                for i in range(-w+1,w):
                    if (i+j*2)%4==0:a.pts(r,min(4,b+2) if i+j<0 else b-1,(x+i,Y+j))
    return f
def star(a,x,y):
    a.ln('earth',1,(x,y-3),(x,y));Y=y+5
    a.poly('gold',(x,Y-6),(x+2,Y-2),(x+6,Y-2),(x+3,Y+1),(x+4,Y+6),(x,Y+3),(x-4,Y+6),(x-3,Y+1),(x-6,Y-2),(x-2,Y-2),o=P['gold'][0],lo=2,base=3,hi=4);a.pts('lime',2,(x-5,Y-2),(x+5,Y-2),(x,Y-5),(x-4,Y+5),(x+4,Y+5));a.pts('gold',2,(x,Y),(x+1,Y+1),(x-1,Y+1))
def bean(a,x,y):
    a.poly('earth',(x-1,y),(x+1,y),(x+2,y+4),(x+1,y+9),(x-2,y+10),(x-3,y+8),(x-1,y+5),o=P['earth'][0],lo=1,base=2,hi=3);a.pts('earth',4,(x,y+2),(x,y+5),(x-1,y+8))
def cashew(a,x,y):
    ball('berry',2,3,4)(a,x,y);a.poly('rock',(x-2,y+9),(x+1,y+9),(x+2,y+11),(x,y+12),(x-2,y+11),lo=0,base=1,hi=2)
def ram(a,x,y):
    for u,v in((-4,2),(4,1),(0,6)):
        X,Y=x+u,y+v
        for i,j in((-3,-1),(3,-1),(-3,2),(3,1),(0,-3),(2,3),(-1,3)):a.pts('clay',4,(X+i,Y+j))
        a.e(X,Y,2,2,'berry',o=P['berry'][0],lo=1,base=2,hi=3);a.pts('gold',4,(X-1,Y-1))
def durian(r,h=6):
    def f(a,x,y):
        a.lim('earth',(x,y-3),(x,y),w=1,lo=0,base=1);Y=y+h
        for i,j in((-6,-2),(-6,2),(6,-2),(6,2),(-4,h),(4,h),(0,h+1),(-4,-h+1),(4,-h+1)):a.pts(INK,0,(x+i,Y+j))
        a.e(x,Y,5,h,r,lo=1,base=2,hi=3)
        for j in range(-h+1,h,2):
            for i in range(-4+(j%4)//2*1,5,3):a.pts(r,4,(x+i,Y+j));a.pts(r,1,(x+i+1,Y+j+1))
    return f
def flowers(r,c):
    def f(a,x,y):
        for i,j in((-4,0),(4,1),(0,6)):
            X,Y=x+i,y+j;pt=[(0,-3),(0,-2),(-1,-2),(3,-1),(2,-1),(2,0),(2,2),(1,2),(2,1),(-2,2),(-1,2),(-2,1),(-3,-1),(-2,-1),(-2,0),(0,-1),(1,0),(1,1),(-1,1),(-1,0)]
            for u,v in pt:
                for p,q in((1,0),(-1,0),(0,1),(0,-1)):
                    if (u+p,v+q) not in pt:a.px(X+u+p,Y+v+q,P['berry'][0])
            for u,v in pt:a.pts(r,3 if v>0 else 4,(X+u,Y+v))
            a.pts(c,3,(X,Y),(X+1,Y),(X,Y+1),(X-1,Y),(X,Y-1));a.pts(c,2,(X,Y))
    return f
def bark(a,x,y):pass
def nutmeg(a,x,y):
    a.ln('earth',1,(x,y-3),(x,y));a.e(x,y+4,3,4,'sand',o=P['sand'][0],lo=2,base=3,hi=4);a.stamp(a.mask('p',(x,y+2),(x+1,y+4),(x,y+7),(x-1,y+4)),P['berry'][1]);a.px(x,y+4,P['earth'][0])
def clove(a,x,y):
    a.ln('bloom',0,(x,y-3),(x,y))
    for u,v in((-3,0),(3,0),(0,1)):
        X=x+u;Y=y+v;a.ln(INK,0,(X-1,Y),(X-1,Y+5));a.ln(INK,0,(X+1,Y),(X+1,Y+5));a.ln('rose',2,(X,Y),(X,Y+4));a.pts('rose',4,(X,Y+5),(X-1,Y+5),(X+1,Y+5),(X,Y+6));a.pts(INK,0,(X,Y+7),(X-1,Y+6),(X+1,Y+6))
def berries(rr,b):
    def f(a,x,y):
        for u,v in((-3,0),(2,-1),(0,3),(4,3),(-4,4)):
            X=x+u;Y=y+v;a.pts(P[rr][0],0,(X-1,Y),(X+2,Y),(X-1,Y+1),(X+2,Y+1),(X,Y-1),(X+1,Y-1),(X,Y+2),(X+1,Y+2));a.pts(rr,b,(X,Y),(X+1,Y),(X,Y+1),(X+1,Y+1));a.pts(rr,min(4,b+2),(X,Y))
    return f
def bunchf(rr,b):
    def f(a,x,y):
        a.lim('earth',(x,y-3),(x,y+4),w=1,flat=1,base=1)
        for u,v in((-3,1),(3,2),(-1,4),(3,6),(-3,7),(0,9)):a.e(x+u,y+v,1 if v>8 else 2,1 if v>8 else 2,rr,o=P[rr][0],lo=b-1,base=b,hi=b+1);a.pts(rr,min(4,b+2),(x+u-1,y+v-1))
    return f
T={ # crown, leaf, colour, trunk, bark ramp, fruit, trunk fruit?
 'golden_mango':('dome','long','bright','fork','teak',pod('gold',3,3,4)),
 'mango':('dome','long','mid','fork','earth',pod('gold',2,3,4)),
 'durian':('tall','drop','mid','fat','earth',durian('orchard')),
 'emperor_durian':('cone','drop','blue','fat','teak',durian('gold',7)),
 'mangosteen':('cone','big','deep','thin','earth',ball('plum',1,3,cap='lime')),
 'longan':('dome','long','mid','fat','stone',bunchf('sand',1)),
 'lychee':('round','long','deep','fork','stone',bunchf('rose',2)),
 'cempedak':('tall','wide','olive','thin','earth','T',pod('sand',2,3,7,1)),
 'guava':('vase','round','deep','multi','stone',ball('lime',3,3)),
 'pink_guava':('vase','round','mid','multi','teak',ball('rose',2,3)),
 'starfruit':('round','feather','mid','fork','earth',star),
 'lime':('small','round','deep','thin','stone',ball('lime',2,2,n=1)),
 'calamansi':('small','tiny','mid','thin','stone',berries('gold',2)),
 'kaffir_lime':('small','drop','deep','thin','earth',ball('lime',3,2,3,spot=('lime',4))),
 'pomelo':('round','wide','mid','fork','stone',ball('lime',3,5)),
 'mandarin':('round','round','deep','thin','earth',ball('gold',1,3,cap='bloom')),
 'avocado':('tall','wide','deep','fork','stone',pod('leaf',2,3,5)),
 'breadfruit':('vase','big','mid','fork','stone',pod('lime',2,4,5,1)),
 'tamarind':('wide','tiny','mid','fat','stone',bean),
 'soursop':('cone','wide','mid','thin','earth',pod('bloom',2,3,5,1)),
 'custard_apple':('wide','wide','olive','multi','stone',pod('lime',3,3,3,1)),
 'sapodilla':('dome','round','deep','fork','earth',ball('earth',2,3)),
 'rose_apple':('dome','long','bright','fork','stone',pod('rose',2,3,4)),
 'langsat':('tall','feather','olive','thin','stone',bunchf('sand',3)),
 'cacao':('wide','big','mid','multi','earth','T',pod('clay',2,2,5)),
 'cashew_apple':('wide','round','olive','multi','stone',cashew),
 'nutmeg':('cone','long','mid','thin','stone',nutmeg),
 'clove_bud':('cone','drop','olive','thin','earth',clove),
 'cinnamon_bark':('tall','wide','bright','thin','earth',None),
 'island_fig':('wide','round','deep','fat','stone','T',ball('iris',1,2,n=3)),
 'noni':('cone','big','bright','thin','stone',pod('linen',3,3,4,1)),
 'miracle_berry':('small','tiny','deep','multi','earth',berries('berry',2)),
 'frangipani':('vase','big','mid','multi','stone',flowers('linen','gold')),
}
SP=dict(dome=[(16,34),(35,28),(54,34),(26,44),(47,45)],tall=[(22,32),(36,28),(50,34),(25,46),(46,46)],wide=[(14,33),(30,32),(46,32),(58,34),(23,41),(49,42)],cone=[(34,20),(26,33),(45,34),(18,45),(36,44),(54,45)],round=[(23,31),(37,27),(50,33),(28,42),(44,42)],small=[(23,38),(36,34),(49,38),(29,47),(43,47)],vase=[(15,24),(33,19),(54,24),(22,34),(47,34)],layer=[])
def ftree(i,fruit=True):
    a=A(72,92);d=T[i];cr,lv,rm,tk,bk=d[:5];onT=d[5]=='T';f=d[6] if onT else d[5]
    trunk(a,tk,bk);R=RAMPS[rm]
    if i=='island_fig':
        for x in(16,24,48,56):a.lim('stone',(x,40),(x+(1 if x<36 else -1),84),w=1,lo=0,base=1,hi=2)
    for k,(x,y,b) in enumerate(CR[cr]):bunch(a,x,y,R,LV[lv],k*7+len(i),b)
    if i=='cinnamon_bark':
        for y in(58,66,74):a.poly('clay',(33,y),(39,y-1),(39,y+3),(33,y+4),o=P['clay'][0],lo=2,base=3,hi=4);a.ln('clay',1,(39,y),(41,y+4))
        for x,y in((22,30),(44,24),(34,14)):leaf(a,x,y,1,6,RAMPS['ember'],LV['wide'])
    elif fruit and f:
        for x,y in ([(28,56),(45,54),(36,64)] if onT else SP[cr]):f(a,x,y)
        if onT and i=='island_fig':
            for x,y in((18,34),(52,33),(36,30)):f(a,x,y)
    grass(a,25,49);return a.im
def coconut():
    a=A(72,92);prev=None
    for j in range(13):
        x=32+round(6*(1-(j/12)))+ (0 if j<6 else 1);y=88-j*5
        w=5-j//5
        a.poly('stone',(x-w,y),(x-w+1,y-5),(x+w-1,y-5),(x+w,y),lo=1,base=2,hi=3);a.ln('stone',0,(x-w,y),(x+w,y))
    a.poly('stone',(28,90),(32,85),(43,85),(48,90),lo=1,base=2,hi=3);cx,cy=33,26
    def frond(dx,dy,bend,b):
        P0=[]
        for t in range(0,17):
            u=t/16;P0.append((round(cx+dx*u),round(cy+dy*u-bend*4*u*(1-u))))
        R=RAMPS['mid' if b>0 else 'deep'];e=1 if dx>=0 else -1
        for t,(x,y) in enumerate(P0[1:],1):
            L=min(9,t*2+1,(17-t)+3)
            for k in range(L):
                c=0 if k==L-1 else (4+b if k<L//2 else 3+b)-(t%3==0)
                a.px(x+e*(k//2),y+k,col(R,c));a.px(x+e*(k//2)+e,y+k,col(R,max(0,c-1) if t%2 else 0))
                if k<L*.6:a.px(x+e*(k//3),y-k//2,col(R,5+b if k<L*.4 else 0))
        for x,y in P0:a.px(x,y,col(R,7))
    for q in((-14,-16,4,-1),(15,-15,4,-1),(2,-20,0,-1),(-29,2,13,0),(29,4,13,0),(-25,20,16,1),(26,22,16,1),(-9,24,6,1),(12,25,6,1)):frond(*q)
    for x,y,r in((29,30,'earth'),(38,31,'lime'),(33,34,'earth')):a.e(x,y,3,4,r,lo=1,base=2,hi=3);a.pts(r,4,(x-1,y-2))
    grass(a,27,50);return a.im
T['jackfruit']=T['rambutan']=T['coconut']=None
import a3
def fruit_tree(i):
    return {'jackfruit':a3.jackfruit,'rambutan':a3.rambutan,'coconut':coconut}[i]() if T[i] is None else ftree(i)
def wild(i):
    a=A(72,92)
    if i=='pine':
        a.poly('earth',(28,89),(33,82),(33,70),(39,70),(39,82),(45,88),(36,90),lo=0,base=2,hi=3);R=RAMPS['blue']
        for k,(y,w) in enumerate(((74,25),(62,22),(50,18),(39,14),(28,10),(18,6))):
            pts=[(36,y-15)]
            for e in(1,):
                for x in range(w//3,w+1,max(3,w//4)):pts+=[(36+x,y-8+x*8//w),(36+x-1,y-3+x*6//w)]
            left=[(72-x,yy) for x,yy in pts[1:]][::-1]
            a.poly('leaf',*pts,(36,y+1),*left,o=P['fern'][0],lo=0,base=1,hi=2)
            for x in range(-w+2,w-1,3):
                t=abs(x)*8//w;b=4 if x<-w//4 else 2 if x>w//3 else 3
                a.pts('bloom' if b==4 else 'leaf',b-1 if b==4 else b,(36+x,y-6+t),(36+x,y-5+t),(36+x+(1 if x>0 else -1),y-4+t));a.pts('leaf',0,(36+x+1,y-3+t))
                if x%2:a.pts('leaf',b-1,(36+x//2,y-11+t//2),(36+x//2,y-10+t//2))
            for x,yy in(left[:2] if k%2 else pts[-3:-1]):a.pts('bloom',3,(x,yy))
        a.pts('bloom',4,(35,4),(35,5));return a.im
    if i=='mangrove':
        for q in(((36,58),(24,68),(14,89)),((36,58),(48,68),(58,89)),((36,60),(29,72),(25,90)),((36,60),(43,72),(48,90)),((36,54),(36,74),(37,91))):a.lim('clay',*q,w=2,lo=0,base=0,hi=1)
        a.poly('earth',(32,64),(33,46),(40,46),(41,64),(36,68),lo=0,base=2,hi=3)
        for q in(((34,50),(22,38)),((39,50),(52,38))):a.lim('earth',*q,w=2,lo=0,base=1,hi=2)
        for k,(x,y,b) in enumerate([(36,14,1),(25,18,1),(47,18,0),(15,26,1),(33,25,1),(57,27,-1),(45,28,0),(24,33,0),(37,36,-1),(52,36,-1),(14,36,0)]):bunch(a,x,y,RAMPS['blue'],LV['wide'],k+5,b+1)
        for x,y in((20,40),(38,42),(54,42)):a.lim('bloom',(x,y),(x,y+7),w=1,flat=1,base=3)
        for x in(10,30,52):a.ln('lagoon',3,(x,91),(x+8,91))
        return a.im
    if i=='mist':
        trunk(a,'fork','slate',3);R=RAMPS['mist']
        for k,(x,y,b) in enumerate(CR['round']):bunch(a,x,y-4,R,LV['drop'],k+3,b)
        q=random.Random(4)
        for x in range(10,64,3):
            L=q.randint(12,26);y=30+abs(x-36)//4
            for j in range(L):a.px(x+(1 if j%6>3 else 0),y+j,col(R,0 if j%3==2 else 5 if x<34 else 4));a.px(x+1+(1 if j%6>3 else 0),y+j,col(R,1 if j%3 else 6))
        for x,y in((14,62),(58,66),(24,70)):a.pts('lagoon',4,(x,y),(x+1,y))
        return a.im
    cf=dict(jungle=('tall','big','deep','fat','teak'),bloom=('wide','round','rose','multi','earth'),ember=('vase','wide','ember','fork','ember'),fruit=('dome','wide','mid','fork','earth'))[i]
    trunk(a,cf[3],cf[4],2)
    if i=='jungle':
        for s_,x in((-1,28),(1,44)):a.poly('teak',(x,68),(x+s_*3,80),(x+s_*13,89),(x+s_*2,89),lo=0,base=1,hi=2)
    for k,(x,y,b) in enumerate(CR[cf[0]]):bunch(a,x,y,RAMPS[cf[2]],LV[cf[1]],k+31,b)
    if i=='jungle':
        for x,y,h in((17,40,22),(27,48,14),(54,42,24),(47,50,12)):
            a.ln('fern',1,(x,y),(x+1,y+h));
            for j in range(2,h,4):a.pts('bloom',3,(x+1,y+j),(x+2,y+j));a.pts('bloom',1,(x-1,y+j+2))
        for x,y in((25,30),(47,24)):a.pts('rose',3,(x,y),(x+1,y),(x,y+1));a.pts('gold',3,(x+1,y+1))
    if i in('bloom','ember'):
        q=random.Random(2)
        for _ in range(14):
            x=q.randint(12,60);y=q.randint(86,91);a.pts('rose' if i=='bloom' else 'clay',3,(x,y),(x+1,y))
        for x,y in((12,58),(60,64),(22,66)):a.pts('rose' if i=='bloom' else 'gold',4 if i=='bloom' else 3,(x,y),(x+1,y+1))
    grass(a,25,49);return a.im
if __name__=='__main__':
    from sheet import *
    L=[(o[0],'',fruit_tree(o[0])) for o in old('ftree')]+[(i,'',wild(i)) for i in('jungle','fruit','bloom','ember','mist','pine','mangrove')]
    grid(L[int(__import__("os").environ.get("A","0")):int(__import__("os").environ.get("B","99"))],160,206,11,2,'n2.png')
