from g2 import *
T={}
MT=[('earth',1),('clay',3),('slate',3),('gold',3),('sea',3),('rose',2),('lagoon',3)]
HD=['teak','teak','teak','batik','slate','plum','iris']
def K(i):r,t=MT[i];return dict(lo=max(0,t-1),base=t,hi=min(4,t+1))
def haft(s,i,a=(3,20),b=(17,6),w=2):
    s.lim(HD[i],a,b,w=w,lo=1,base=2 if i!=4 else 1,hi=3)
    if i==0:s.ln('linen',2,(6,18),(7,19));s.pts('linen',3,(7,17),(8,18))
    if i in(1,2):s.pts('teak',0,(5,19),(8,16))
    if i==3:s.pts('gold',4,(5,18),(6,19),(9,14),(10,15))
    if i==4:s.pts('sky',4,(5,18),(6,19),(3,20),(4,21))
    if i==5:s.pts('gold',3,(5,18),(6,19),(7,16),(8,17),(9,14),(10,15))
    if i==6:s.pts('lagoon',4,(5,18),(7,16),(9,14));s.pts('gold',4,(3,20),(4,21))
def worn(s,i,*q):
    if i==0:[s.pts('clay',2 if k%2 else 1,p) for k,p in enumerate(q)]
    if i==4:s.pts('sky',4,q[0],q[1])
    if i==5:s.pts('gold',4,q[0],q[1])
    if i==6:spark(s,20,3,'linen') if s.p[20,3][3]==0 else 0;spark(s,3,8,'gold')
def hoe(i):
    s=I();r=MT[i][0];haft(s,i)
    s.poly(r,(10,4),(13,2),(20,8),(21,13),(18,17),(16,12),(15,9),**K(i));s.box(14,5,17,8,r if i<3 else 'gold',lo=1,base=2,hi=4)
    if i>=3:s.pts('berry' if i==3 else 'sky' if i==4 else 'gold' if i==5 else 'iris',3,(15,6),(16,6),(15,7),(16,7))
    if i==0:s.px(18,17,CL);s.px(19,14,INK)
    if i>=5:s.poly(r,(12,2),(9,1),(6,3),(10,5),**K(i))
    worn(s,i,(18,10),(19,12),(17,9),(12,4));return s
def axe(i):
    s=I();r=MT[i][0];haft(s,i,(4,21),(15,4))
    s.poly(r,(11,6),(14,5),(15,1),(18,1),(22,6),(22,11),(18,13),(17,9),(14,9),**K(i));s.ln(r,min(4,MT[i][1]+1),(17,1),(22,7));s.ln(r,min(4,MT[i][1]+1),(22,7),(22,11))
    if i>=3:s.poly(r,(9,5),(6,3),(5,7),(9,9),**K(i))
    if i>=3:s.e(14,7,1,1,'berry' if i==3 else 'sky' if i==4 else 'gold' if i==5 else 'iris',lo=2,base=3,hi=4)
    if i==0:s.px(21,9,CL);s.pts('linen',2,(12,8),(13,9),(12,10))
    worn(s,i,(17,5),(18,8),(16,8),(19,11));return s
def pick(i):
    s=I();r=MT[i][0];haft(s,i,(4,21),(16,6))
    s.poly(r,(2,7),(8,3),(15,3),(20,8),(20,15),(17,21),(17,14),(15,9),(12,7),(8,6),**K(i));s.box(13,4,17,8,r if i<3 else 'gold',lo=1,base=2,hi=4)
    if i>=3:s.e(15,6,1,1,'berry' if i==3 else 'sky' if i==4 else 'rose' if i==5 else 'iris',lo=2,base=3,hi=4)
    if i>=5:s.poly(r,(17,4),(20,1),(20,6),**K(i))
    worn(s,i,(7,5),(18,12),(10,4),(18,16));return s
def sick(i):
    s=I();r=MT[i][0];s.poly(r,(7,15),(5,10),(6,5),(11,1),(17,2),(21,7),(21,14),(19,9),(15,6),(11,7),(9,10),(10,14),**K(i));s.ln(r,4,(7,13),(6,9));s.ln(r,4,(7,5),(11,2))
    s.lim(HD[i],(8,16),(11,21),w=3,lo=1,base=2,hi=3);s.box(7,13,11,14,'gold' if i>=3 else 'slate',lo=1,base=2,hi=4)
    if i==0:s.ln('linen',2,(8,18),(11,17))
    if i>=4:s.lim({4:'sky',5:'gold',6:'lagoon'}[i],(12,22),(15,20),(16,22),w=1,base=3)
    if i>=5:s.pts('gold',3,(14,4),(10,4),(8,7))
    worn(s,i,(8,8),(12,4),(18,5),(20,10));return s
def can(i):
    s=I();r=MT[i][0];s.lim(r,(14,14),(18,10),(20,6),w=2,**K(i));s.poly(r,(17,3),(22,6),(20,8),(16,5),**K(i));s.lim(HD[i],(6,9),(4,4),(9,2),(12,6),w=2,lo=1,base=2,hi=3)
    s.poly(r,(4,9),(14,9),(16,19),(15,21),(3,21),(2,19),**K(i));s.e(9,8,5,1,'river',lo=2,base=3,hi=4);s.pts('river',4,(22,9),(20,11),(22,12))
    if i==0:s.box(6,14,10,18,'slate',lo=1,base=2,hi=3);s.pts('slate',4,(6,14),(10,18))
    if i==1:s.ln(r,1,(3,17),(15,17))
    if i==2:s.ln(r,1,(3,12),(15,12));s.ln(r,1,(3,18),(15,18))
    if i>=3:s.ln('gold' if i>3 else 'berry',3 if i>3 else 2,(3,18),(15,18));s.poly('berry' if i==3 else 'sky' if i==4 else 'gold' if i==5 else 'iris',(9,11),(11,14),(9,16),(6,14),lo=2,base=3,hi=4)
    if i==6:spark(s,20,17,'linen');s.pts('gold',4,(5,11),(13,14))
    if i==0:s.pts('clay',2,(5,12),(13,16),(13,12),(4,17))
    return s
def rod(i):
    s=I();r=MT[i][0];s.lim(HD[i],(3,21),(8,15),w=3,lo=1,base=2,hi=3);s.lim(r if i>1 else 'teak',(9,14),(18,2),w=1 if i<3 else 2,**(K(i) if i>1 else dict(lo=1,base=3,hi=4)));s.ln('linen',4,(18,2),(20,8));s.ln('linen',4,(20,8),(20,14));s.e(20,16,1,2,'berry',lo=1,base=2,hi=4);s.pts('linen',4,(19,17),(20,17),(21,17));s.lim('slate',(20,20),(19,22),(17,21),w=1,base=3) if i>=2 else s.pts('slate',3,(20,20),(20,21),(19,21))
    s.e(10,18,3,3,r,**K(i));s.e(10,18,1,1,'gold' if i!=3 else 'berry',lo=1,base=3,hi=4)
    s.lim(r,(13,19),(14,21),w=1,base=MT[i][1])
    for x,y in((12,10),(15,6)):s.pts('gold' if i>=3 else 'slate',4,(x+1,y+1),(x+2,y+1))
    if i==0:s.pts('linen',2,(5,18),(6,19),(5,19))
    if i==6:spark(s,5,6,'linen');spark(s,14,2)if 0 else None
    if i==5:s.pts('gold',4,(4,20),(6,18),(8,15))
    return s
def net(i):
    s=I();r=MT[i][0];haft(s,i,(3,21),(9,14));s.poly('linen',(11,14),(20,11),(22,15),(20,21),(17,22),(13,19),lo=1,base=3,hi=4)
    for a in(14,17,20):s.ln('linen',1,(a,13),(a-1,21 if a>14 else 18))
    s.ln('linen',1,(12,17),(21,17));m=s.mask('e',14,8,7,6);s.part(m,'linen',lo=2,base=3,hi=3);b=m.load()
    for x in range(24):
        for y in range(24):
            if b[x,y] and ((x+y)%4==0 or (x-y)%4==0):s.p[x,y]=P['linen'][1]
    ring(s,14,8,8,7,r,2,MT[i][1])if 0 else ring2w(s,14,8,7,6,r,MT[i])
    s.box(7,12,9,15,'gold' if i>=3 else r,lo=1,base=2,hi=4)
    if i==0:s.pts('linen',4,(8,6),(9,5),(20,5));s.pts(INK,0,(18,19),(18,20),(17,19));s.pts('berry',2,(19,5),(20,4))
    c={3:('berry',3),4:('sky',4),5:('gold',4),6:('gold',4)}.get(i)
    if c:[s.pts(*c,p) for p in((14,2),(7,8),(21,8),(9,4),(19,4))]
    if i==1:s.pts('clay',0,(14,2),(7,8),(21,8))
    if i>=4:s.lim({4:'sky',5:'jade',6:'iris'}[i],(6,15),(3,13),w=1,base=3);s.lim({4:'sky',5:'jade',6:'iris'}[i],(9,17),(11,20),w=1,base=3)
    if i==6:spark(s,3,5,'linen')
    return s
def ring2w(s,x,y,a,b,r,mt):
    m=s.mask('e',x,y,a,b);k=s.mask('e',x,y,a-2,b-2).load();o=s.mask('e',x,y,a+1,b+1).load();q=m.load();t=mt[1]
    for i in range(24):
        for j in range(24):
            if o[i,j] and not q[i,j]:s.p[i,j]=INK
            elif q[i,j] and not k[i,j]:s.p[i,j]=s.C(r,t+1 if i+j<x+y-3 else t if i+j<x+y+5 else t-1)
            elif k[i,j] and any(not k[i+u,j+v] for u,v in((1,0),(-1,0),(0,1),(0,-1))):s.p[i,j]=INK
for n,f in(('hoe',hoe),('can',can),('axe',axe),('pick',pick),('sickle',sick),('rod',rod),('net',net)):
    for i in range(7):T[f'{n}_{i}']=lambda f=f,i=i:f(i).im
def t(n):
    def d(f):
        def go():s=I();f(s);return s.im
        T[n]=go;return f
    return d
def wh(s,x,y,a,r='slate'):s.e(x,y,a,a,r,lo=0,base=0,hi=1);s.e(x,y,max(1,a-2),max(1,a-2),'gold',lo=1,base=2,hi=4) if a>2 else s.pts('slate',4,(x,y))
def engine(s,x,y,b,e,r):s.box(x,y,b,e,r,lo=1,base=2,hi=3);[s.ln(INK,0,(x+1,v),(x+4,v)) for v in range(y+2,e,2)]
@t('hoe_7')
def _(s):s.lim('slate',(2,3),(6,8),(11,9),w=1,base=3);s.lim('berry',(1,4),(3,2),w=2,base=2);engine(s,6,7,16,14,'clay');s.box(12,4,14,7,'slate',lo=1,base=2,hi=4);[s.poly('slate',(12+7*round(math.cos(a)*10)/10*.9,16+6*math.sin(a)),(12+7*math.cos(a+.5),16+6*math.sin(a+.5)),(12,16),lo=2,base=3,hi=4) for a in[k*6.283/6 for k in range(6)]];s.e(12,16,3,3,'slate',lo=1,base=2,hi=4);s.e(12,16,1,1,'gold',lo=1,base=3);s.poly('clay',(4,14),(6,9),(18,9),(20,14),lo=1,base=2,hi=4);[s.pts('earth',2,p) for p in((2,22),(4,21),(20,22),(22,21),(21,20))]
@t('can_7')
def _(s):s.box(2,11,13,21,'sea',lo=1,base=2,hi=3);s.e(7,10,5,2,'sky',lo=2,base=3,hi=4);s.e(7,16,3,3,'linen',lo=2,base=4,hi=4);s.ln('berry',2,(7,16),(9,14));s.lim('slate',(7,8),(7,3),w=2,base=3);s.lim('berry',(3,3),(12,3),w=2,base=2);s.lim('clay',(14,18),(18,18),(19,12),(16,9),(17,5),w=2,lo=1,base=2,hi=3);s.poly('gold',(15,5),(17,1),(20,2),(19,6),lo=1,base=2,hi=4);[s.pts('river',4,p) for p in((21,1),(22,3),(21,4),(22,0))]
@t('axe_7')
def _(s):s.poly('slate',(11,8),(21,1),(22,3),(22,5),(14,13),lo=2,base=3,hi=4);[s.pts(INK,0,(12+k,7-k*2//3),(15+k,13-k)) for k in range(0,9,2)];s.poly('clay',(3,12),(9,7),(14,11),(14,15),(9,20),(4,18),lo=1,base=2,hi=4);s.lim('slate',(3,15),(2,20),(7,21),w=2,lo=0,base=1,hi=3);s.lim('slate',(7,8),(9,4),(12,7),w=1,base=2);s.pts('gold',3,(8,12),(9,12),(8,13));s.ln(INK,0,(9,16),(11,14))
@t('pick_7')
def _(s):s.lim('slate',(4,3),(19,3),w=2,lo=0,base=1,hi=3);s.box(8,4,15,13,'gold',lo=1,base=2,hi=4);[s.ln(INK,0,(10,v),(13,v)) for v in(6,8,10)];s.box(9,14,14,16,'slate',lo=1,base=2,hi=4);s.poly('slate',(10,17),(13,17),(13,20),(12,22),(11,22),(10,20),lo=2,base=3,hi=4);s.lim('berry',(16,8),(20,10),(20,16),w=1,base=2);[s.pts('rock',4,p) for p in((6,21),(8,20),(16,20),(18,22),(5,19))];[s.pts('gold',4,p) for p in((7,18),(16,18))]
@t('sickle_7')
def _(s):s.lim('teak',(5,3),(16,15),w=2,lo=1,base=2,hi=3);s.box(2,1,8,6,'clay',lo=1,base=2,hi=4);s.ln(INK,0,(4,3),(6,3));s.lim('slate',(9,10),(13,6),w=1,base=3);s.pts('berry',2,(13,6),(14,5));s.poly('clay',(12,13),(17,11),(19,14),(16,15),lo=1,base=2,hi=3)
@t('sickle_7')
def _(s):s.lim('teak',(5,4),(15,16),w=2,lo=1,base=2,hi=3);s.box(1,1,8,6,'clay',lo=1,base=2,hi=4);s.ln(INK,0,(3,3),(6,3));s.ln(INK,0,(3,5),(6,5));s.lim('slate',(8,11),(13,6),w=1,base=3);s.pts('berry',2,(13,6),(14,5));s.e(16,17,6,5,'slate',lo=2,base=3,hi=4);[s.pts(INK,0,p) for p in((10,15),(12,12),(16,11),(20,13),(22,17),(20,21),(16,22),(12,21))];s.e(16,17,2,2,'gold',lo=1,base=2,hi=4);[s.pts('lime',3,p) for p in((4,20),(3,18),(6,22),(7,20))]
@t('rod_7')
def _(s):s.lim('slate',(9,14),(20,2),w=2,lo=1,base=3,hi=4);s.lim('slate',(3,21),(7,17),w=3,lo=0,base=1,hi=3);s.ln('linen',4,(21,2),(21,14));s.pts('berry',2,(21,15),(21,16));s.pts('linen',4,(21,17));s.box(5,11,15,19,'clay',lo=1,base=2,hi=4);s.e(10,15,3,3,'slate',lo=1,base=3,hi=4);s.e(10,15,1,1,'linen',lo=2,base=4);s.pts('jade',4,(6,12),(7,12));s.lim('slate',(16,16),(19,18),w=1,base=3);s.pts('berry',2,(19,18),(20,19))
@t('net_7')
def _(s):s.poly('slate',(13,8),(21,1),(22,9),(17,13),lo=1,base=2,hi=4);s.poly('slate',(20,3),(22,2),(22,8),(20,8),o=None,flat=1,base=0);s.lim('jade',(9,14),(14,10),w=4,lo=1,base=2,hi=3);s.box(2,11,10,21,'jade',lo=1,base=2,hi=3);s.rc(4,13,8,18,'lagoon',4);s.pts('clay',3,(5,14),(6,15),(5,16),(7,14),(7,16));s.pts(INK,0,(6,14),(6,16));s.lim('slate',(4,10),(5,7),(9,7),w=1,base=2);s.pts('gold',4,(18,17),(20,15),(21,12),(16,20));s.pts('linen',4,(19,16),(20,13))
def track(s,x,b,y=18):s.box(x,y,b,y+3,'slate',lo=0,base=0,hi=1);[s.pts('slate',3,(u,y+1),(u,y+2)) for u in range(x+1,b,3)];
@t('hoe_8')
def _(s):s.poly('berry',(8,10),(20,10),(22,13),(22,17),(8,17),lo=1,base=2,hi=3);s.box(7,4,13,10,'sky',lo=2,base=3,hi=4);s.rc(6,3,14,3,'berry',2);s.ln(INK,0,(6,2),(14,2));s.lim('slate',(18,9),(18,5),w=1,base=2);s.pts('linen',3,(19,3),(20,2));wh(s,9,17,5);wh(s,19,19,3);s.poly('slate',(3,16),(1,21),(4,22),(5,18),lo=2,base=3,hi=4);s.lim('slate',(3,14),(5,12),w=1,base=3);s.pts('gold',4,(22,13));s.pts('earth',2,(1,22),(0,21),(5,22))
@t('can_8')
def _(s):s.poly('sky',(1,7),(3,4),(12,4),(14,7),(14,15),(12,17),(3,17),(1,15),lo=1,base=2,hi=4);s.ln('linen',4,(2,10),(13,10));s.ln('sea',1,(2,13),(13,13));s.poly('gold',(15,8),(19,8),(22,12),(22,17),(15,17),lo=1,base=2,hi=4);s.poly('lagoon',(17,9),(18,9),(20,12),(17,12),lo=1,base=2,hi=4);wh(s,5,19,2);wh(s,11,19,2);wh(s,19,19,2);s.lim('slate',(4,3),(4,1),(11,1),w=1,base=3);[s.pts('river',4,p) for p in((1,2),(2,0),(0,4),(13,1),(14,3),(15,1))]
@t('axe_8')
def _(s):s.box(7,10,17,17,'gold',lo=1,base=2,hi=4);s.box(8,4,14,10,'gold',lo=1,base=2,hi=3);s.rc(9,5,13,8,'lagoon',2);s.lim('slate',(16,9),(16,5),w=1,base=2);track(s,5,17);s.poly('slate',(20,10),(22,8),(22,22),(19,21),lo=2,base=3,hi=4);s.lim('gold',(17,15),(20,15),w=1,base=1);s.e(3,19,2,2,'teak',lo=1,base=3,hi=4);s.pts('teak',1,(3,19));s.e(3,14,2,2,'teak',lo=1,base=3,hi=4);s.pts('teak',1,(3,14))
@t('pick_8')
def _(s):s.box(3,9,12,16,'gold',lo=1,base=2,hi=4);s.rc(8,10,11,13,'lagoon',2);track(s,2,14);s.lim('gold',(11,10),(15,3),(20,7),w=2,lo=1,base=2,hi=4);s.ln('slate',4,(12,6),(16,5));s.poly('slate',(17,8),(22,8),(22,13),(19,15),(16,12),lo=1,base=2,hi=4);s.pts('linen',4,(16,13),(18,15),(20,15));[s.e(x,y,1,1,'rock',lo=2,base=3,hi=4) for x,y in((19,20),(22,21))];s.pts(INK,0,(5,11),(5,13))
@t('sickle_8')
def _(s):s.poly('fern',(2,8),(14,8),(16,11),(16,17),(2,17),lo=1,base=3,hi=4);s.box(9,3,15,8,'lagoon',lo=1,base=2,hi=4);s.poly('gold',(3,8),(4,5),(7,5),(8,8),lo=1,base=2,hi=4);wh(s,5,19,3);wh(s,13,18,4);s.e(20,16,2,5,'berry',lo=1,base=2,hi=3);[s.ln('gold',3,(18,v),(22,v)) for v in(12,16,20)];s.lim('slate',(15,15),(18,16),w=1,base=3);s.pts('gold',4,(21,8),(22,10),(20,9),(19,7));s.lim('fern',(2,7),(1,3),(4,2),w=1,base=2)
@t('rod_8')
def _(s):s.poly('teak',(1,16),(22,16),(20,21),(3,21),lo=1,base=2,hi=3);s.poly('slate',(4,16),(8,6),(14,6),(18,16),lo=1,base=2,hi=3);s.e(11,11,5,4,'teak',lo=1,base=3,hi=4);[s.ln('teak',1,(x,8),(x,14)) for x in(8,10,12,14)];s.e(17,11,2,3,'clay',lo=1,base=2,hi=3);s.lim('slate',(4,6),(18,2),w=2,lo=1,base=3,hi=4);s.ln('linen',4,(18,3),(20,12));s.lim('slate',(20,13),(21,16),(18,17),w=1,base=4);s.box(2,8,5,15,'berry',lo=1,base=2,hi=3);s.pts('gold',4,(3,10),(4,10))
@t('net_8')
def _(s):s.poly('jade',(1,9),(8,6),(12,9),(12,16),(1,16),lo=1,base=2,hi=3);s.poly('slate',(12,8),(18,3),(20,3),(20,21),(18,21),(12,16),lo=1,base=2,hi=4);s.e(19,12,2,7,'slate',lo=0,base=0,hi=1);[s.ln('slate',4,(19,12),p) for p in((18,6),(20,7),(18,18),(20,17))];s.pts('gold',3,(19,12));wh(s,4,18,2);wh(s,10,18,2);s.lim('slate',(5,5),(5,2),(9,2),w=1,base=3);[s.pts('linen',4,p) for p in((22,4),(23,8),(22,15),(23,18))];s.pts('clay',3,(2,3),(1,2),(3,2))
def titan(s,r,l='gold'):
    s.box(6,18,9,22,'slate',lo=0,base=1,hi=3);s.box(13,18,16,22,'slate',lo=0,base=1,hi=3);s.poly(r,(5,9),(17,9),(18,14),(15,18),(7,18),(4,14),lo=1,base=2,hi=4);s.box(8,3,14,8,r,lo=1,base=2,hi=3);s.rc(9,5,13,6,INK,0);s.pts(l,4,(10,5),(12,5),(10,6),(12,6));s.e(11,13,2,2,l,lo=2,base=3,hi=4);s.box(2,8,4,12,r,lo=1,base=2,hi=3);s.lim('slate',(3,13),(3,17),w=2,base=2)
@t('hoe_9')
def _(s):titan(s,'berry');s.lim('slate',(18,10),(20,10),w=2,base=2);s.poly('slate',(18,12),(22,10),(22,21),(20,22),(18,17),lo=2,base=3,hi=4);s.poly('slate',(1,18),(5,17),(5,20),(3,22),(1,21),lo=2,base=3,hi=4);s.pts('gold',4,(11,1),(11,2));[s.pts('earth',2,p) for p in((22,22),(17,22),(1,23))]
@t('can_9')
def _(s):titan(s,'sea','lagoon');s.lim('sky',(18,10),(20,7),(20,4),w=3,lo=1,base=2,hi=4);s.poly('slate',(17,3),(18,1),(22,1),(23,3),lo=2,base=3,hi=4);s.poly('sky',(4,7),(1,6),(1,2),(5,1),(6,5),lo=2,base=3,hi=4);[s.pts('river',4,p) for p in((20,13),(22,15),(21,18),(20,21),(22,20),(1,19),(2,21))]
@t('axe_9')
def _(s):titan(s,'fern');s.lim('teak',(19,21),(19,8),w=2,lo=1,base=2,hi=3);s.poly('slate',(16,2),(20,1),(23,4),(23,9),(20,8),(16,9),lo=2,base=3,hi=4);s.poly('bloom',(8,2),(11,0),(14,2),lo=2,base=3,hi=4);s.poly('slate',(1,17),(4,16),(5,20),(2,21),lo=2,base=3,hi=4)
@t('pick_9')
def _(s):titan(s,'clay');s.poly('slate',(18,8),(22,8),(22,13),(20,22),(18,13),lo=1,base=3,hi=4);[s.ln('slate',1,(18,v),(22,v-1)) for v in(11,14)];s.poly('slate',(1,16),(5,16),(4,19),(3,22),lo=2,base=3,hi=4);s.poly('rock',(7,2),(9,0),(13,0),(15,2),lo=2,base=3,hi=4)
@t('sickle_9')
def _(s):titan(s,'gold','berry');s.poly('slate',(18,12),(17,5),(20,1),(23,2),(20,5),(20,12),lo=2,base=3,hi=4);s.poly('slate',(4,17),(2,17),(0,21),(1,22),(3,20),lo=2,base=3,hi=4);s.lim('slate',(18,12),(20,14),w=2,base=2);s.pts('gold',4,(8,1),(11,0),(14,1),(8,2),(11,1),(11,2),(14,2))
@t('rod_9')
def _(s):titan(s,'jade','clay');s.lim('slate',(17,11),(20,2),w=2,lo=1,base=3,hi=4);s.ln('linen',4,(21,3),(22,14));s.lim('slate',(22,15),(22,18),(20,18),w=1,base=4);s.e(3,16,2,3,'teak',lo=1,base=3,hi=4);s.poly('river',(0,23),(4,20),(8,22),(13,20),(18,22),(23,20),(23,23),o=None,lo=2,base=3,hi=4)
@t('net_9')
def _(s):titan(s,'sky');s.poly('linen',(18,3),(23,1),(23,7),(20,9),lo=1,base=3,hi=4);s.lim('slate',(18,11),(20,8),w=2,base=2);s.poly('lagoon',(4,7),(0,2),(0,8),(3,11),lo=2,base=3,hi=4);s.poly('gold',(7,22),(8,19),(9,22),o=None,base=3);s.pts('clay',3,(20,3),(21,4),(20,5),(22,3));s.pts('gold',4,(8,23),(14,23),(7,23),(15,23))
def dewa(s,c):
    ring(s,13,9,10,8,'gold',1,3);s.lim('gold',(3,21),(17,6),w=2,lo=1,base=2,hi=4);[s.pts(c,3,p) for p in((5,19),(8,16),(11,13))];spark(s,3,4,'linen');spark(s,21,19,'gold')
@t('hoe_10')
def _(s):dewa(s,'bloom');s.poly('iris',(9,4),(13,1),(20,6),(22,13),(18,18),(17,11),(14,8),lo=1,base=2,hi=4);s.e(16,6,2,2,'gold',lo=2,base=3,hi=4);s.poly('bloom',(12,1),(8,0),(9,4),lo=1,base=3,hi=4);s.poly('bloom',(19,17),(22,16),(21,20),lo=1,base=3,hi=4)
@t('can_10')
def _(s):ring(s,11,11,11,10,'gold',1,3);s.poly('iris',(5,9),(14,9),(17,18),(14,21),(5,21),(2,18),lo=1,base=2,hi=4);s.lim('gold',(15,14),(18,9),(20,5),w=2,lo=1,base=2,hi=4);s.poly('gold',(17,2),(23,5),(20,8),(16,5),lo=1,base=3,hi=4);s.lim('gold',(5,8),(4,3),(10,2),(12,7),w=1,base=3);s.poly('river',(9,11),(12,15),(9,18),(6,15),lo=2,base=3,hi=4);s.poly('linen',(3,8),(6,6),(13,6),(16,8),(13,9),(6,9),lo=2,base=4,hi=4);[s.pts('river',4,p) for p in((22,9),(20,11),(22,13),(21,16))]
@t('axe_10')
def _(s):dewa(s,'fern');s.poly('jade',(11,5),(15,1),(21,2),(23,8),(21,14),(17,11),(14,11),lo=1,base=2,hi=4);s.poly('jade',(10,6),(6,3),(4,8),(9,10),lo=1,base=2,hi=4);s.e(14,7,2,2,'gold',lo=2,base=3,hi=4);s.pts('bloom',4,(18,5),(19,7),(17,8),(7,6))
@t('pick_10')
def _(s):dewa(s,'clay');s.poly('clay',(1,8),(8,2),(15,2),(21,8),(21,15),(17,22),(18,13),(15,8),(11,6),(7,6),lo=1,base=2,hi=4);s.e(15,6,2,2,'gold',lo=2,base=3,hi=4);s.pts('gold',4,(5,6),(9,4),(19,10),(19,14),(18,18))
@t('sickle_10')
def _(s):ring(s,12,10,10,9,'gold',1,3);s.poly('gold',(7,16),(4,10),(5,4),(11,0),(18,2),(22,8),(22,16),(19,9),(15,5),(11,6),(9,10),(10,15),lo=1,base=3,hi=4);s.lim('iris',(8,17),(11,22),w=3,lo=1,base=2,hi=3);s.box(6,14,11,15,'berry',lo=1,base=2,hi=4);[s.pts('clay',2,p) for p in((7,7),(11,3),(16,4),(20,9))];s.poly('sand',(17,21),(18,15),(20,18),(20,22),lo=1,base=3,hi=4)
@t('rod_10')
def _(s):ring(s,13,10,10,8,'gold',1,3);s.lim('iris',(3,21),(8,15),w=3,lo=1,base=2,hi=4);s.lim('gold',(9,14),(18,2),w=2,lo=1,base=3,hi=4);s.ln('lagoon',4,(19,2),(21,14));s.poly('river',(9,16),(13,16),(14,20),(11,22),(8,20),lo=1,base=3,hi=4);s.poly('sky',(18,16),(21,14),(23,17),(21,21),(18,19),lo=1,base=3,hi=4);s.pts(INK,0,(20,17));s.poly('jade',(16,2),(18,0),(21,3),lo=2,base=3,hi=4)
@t('net_10')
def _(s):
    s.lim('gold',(3,21),(9,14),w=2,lo=1,base=2,hi=4);s.poly('iris',(8,8),(20,12),(19,18),(16,22),(13,19),(9,13),lo=1,base=2,hi=3);[s.pts('linen',4,p) for p in((12,15),(15,18),(17,15),(14,12),(18,18))];ring(s,14,8,8,7,'gold',2,3)
    for c,x,y in(('clay',12,6),('sky',16,9),('rose',16,5)):s.poly(c,(x,y),(x-2,y-2),(x-2,y+1),o=None,flat=1,base=3);s.poly(c,(x+1,y),(x+3,y-2),(x+3,y+1),o=None,flat=1,base=3)
    s.poly('lagoon',(6,12),(1,8),(2,14),(6,15),lo=2,base=3,hi=4);s.poly('lagoon',(11,18),(8,22),(13,23),lo=2,base=3,hi=4);spark(s,3,4,'linen')
W={}
def w(n):
    def d(f):
        def go():s=I();f(s);return s.im
        W[n]=go;return f
    return d
def blade(s,r,q,t=3,**k):s.poly(r,*q,lo=max(0,t-1),base=t,hi=min(4,t+1))
def grip(s,g='gold',h='teak'):s.lim(h,(3,20),(7,16),w=3,lo=1,base=2,hi=3);s.lim(g,(5,13),(10,18),w=2,lo=1,base=2,hi=4);s.e(2,21,1,1,g,lo=1,base=3,hi=4)
@w('bamboo_stick')
def _(s):s.lim('bloom',(3,20),(20,3),w=3,lo=1,base=3,hi=4);[s.ln('fern',1,(x-1,23-x-1),(x+1,23-x+1)) for x in(7,12,17)];s.poly('bloom',(14,9),(20,9),(18,12),lo=1,base=2,hi=4)
@w('farm_parang')
def _(s):blade(s,'slate',((8,14),(16,4),(20,2),(21,6),(18,12),(11,17)));s.ln('slate',4,(9,13),(19,3));s.lim('teak',(3,20),(8,15),w=3,lo=1,base=2,hi=3);s.pts('gold',3,(4,20),(7,17));s.pts('clay',2,(18,8),(15,12))
@w('palm_slingshot')
def _(s):s.lim('teak',(11,21),(11,13),w=3,lo=1,base=2,hi=3);s.lim('teak',(11,13),(6,9),(5,4),w=2,lo=1,base=2,hi=4);s.lim('teak',(12,13),(17,9),(18,4),w=2,lo=1,base=2,hi=4);s.ln('berry',2,(5,5),(10,8));s.ln('berry',2,(18,5),(13,8));s.e(11,8,2,2,'earth',lo=1,base=2,hi=3);s.lim('bloom',(8,18),(14,16),w=1,base=3)
@w('coconut_mallet')
def _(s):s.lim('teak',(3,20),(13,10),w=2,lo=1,base=2,hi=3);s.e(15,8,6,6,'earth',lo=1,base=2,hi=3);s.pts('earth',0,(13,6),(16,5),(15,8));[s.ln('earth',1,(11+k*3,12),(13+k*3,9)) for k in(0,1,2)];s.ln('reed',3,(10,10),(17,13));s.ln('reed',3,(9,9),(16,13))
@w('fishbone_dagger')
def _(s):s.lim('linen',(8,15),(20,3),w=2,lo=1,base=3,hi=4);[(s.lim('linen',(x,23-x),(x-3,23-x-3),w=1,base=4),s.lim('linen',(x,23-x),(x+3,23-x+3),w=1,base=2)) for x in(11,14,17)];s.lim('teak',(3,20),(7,16),w=3,lo=1,base=2,hi=3);s.ln('sky',3,(6,15),(9,18));s.ln('sky',3,(5,16),(8,19))
@w('bamboo_blowpipe')
def _(s):s.lim('reed',(2,17),(21,6),w=3,lo=1,base=3,hi=4);[s.ln('teak',1,(x,y-1),(x+1,y+1)) for x,y in((7,14),(12,11),(17,8))];s.box(1,15,3,19,'berry',lo=1,base=2,hi=3);s.lim('slate',(10,20),(17,16),w=1,base=4);s.poly('rose',(8,21),(6,19),(10,18),lo=1,base=2,hi=4);s.lim('gold',(20,4),(22,8),w=1,base=3)
@w('stone_maul')
def _(s):s.lim('teak',(3,21),(14,9),w=2,lo=1,base=2,hi=3);s.poly('rock',(9,6),(14,1),(22,8),(21,12),(17,15),(9,9),lo=1,base=2,hi=4);s.ln('rock',1,(14,4),(17,8));s.pts('bloom',3,(11,6),(12,5),(18,12));s.ln('reed',3,(12,11),(17,6));s.ln('reed',2,(13,12),(18,7))
@w('kerambit')
def _(s):ring(s,5,18,4,4,'slate',2,2);s.lim('teak',(8,15),(12,11),w=4,lo=1,base=2,hi=3);blade(s,'slate',((11,9),(14,5),(20,3),(22,6),(21,12),(19,8),(16,8),(14,12)));s.pts('gold',3,(9,14),(11,12));s.ln('slate',4,(13,7),(19,4))
@w('boar_spear')
def _(s):s.lim('teak',(2,21),(15,8),w=2,lo=1,base=2,hi=3);blade(s,'slate',((14,9),(14,5),(22,1),(18,9)));s.ln('slate',4,(15,8),(21,2));s.lim('linen',(9,9),(12,11),w=2,base=3);s.lim('linen',(14,14),(12,11),w=2,base=2);s.pts('berry',2,(10,14),(9,15),(11,15),(10,16),(8,16))
@w('bronze_gong_hammer')
def _(s):s.lim('teak',(3,21),(12,12),w=2,lo=1,base=2,hi=3);s.e(14,9,7,7,'sand',lo=0,base=1,hi=3);s.e(14,9,4,4,'gold',lo=1,base=2,hi=4);s.e(14,9,1,1,'gold',lo=2,base=4);s.pts('gold',4,(9,5),(10,4));s.lim('berry',(5,15),(8,18),w=1,base=2);s.pts('berry',2,(9,20),(8,21),(10,21))
@w('moonlit_sickleblade')
def _(s):s.poly('sky',(7,14),(5,8),(8,3),(14,1),(20,4),(22,9),(18,7),(14,6),(10,9),(11,14),lo=1,base=3,hi=4);s.lim('iris',(9,16),(12,21),w=3,lo=0,base=1,hi=2);s.pts('linen',4,(18,14),(19,13),(17,15),(17,16),(17,17),(18,18),(19,19),(18,15),(18,16),(18,17),(19,18),(20,19));s.box(7,13,11,14,'slate',lo=2,base=4,hi=4);spark(s,3,5,'linen')
@w('pirate_cutlass')
def _(s):blade(s,'slate',((9,15),(10,8),(15,2),(21,1),(20,8),(13,17)));s.ln('slate',4,(11,8),(19,2));s.lim('batik',(4,20),(8,16),w=3,lo=0,base=1,hi=2);s.poly('gold',(5,13),(12,18),(10,21),(9,18),(6,16),lo=1,base=2,hi=4);s.lim('gold',(10,20),(5,22),(3,20),w=1,base=3);s.pts('berry',3,(8,15))
def trident(s,h,r,t):
    s.lim(h,(2,21),(14,9),w=2,lo=1,base=2,hi=3);s.lim(r,(13,10),(21,2),w=2,lo=t-1,base=t,hi=4);s.lim(r,(14,9),(10,6),(14,1),w=2,lo=t-1,base=t,hi=4);s.lim(r,(14,9),(17,13),(22,9),w=2,lo=t-1,base=t,hi=4)
@w('coral_trident')
def _(s):trident(s,'teak','rose',2);s.pts('rose',4,(12,4),(20,11),(18,5));s.pts('linen',4,(10,13),(9,12));s.lim('rose',(8,12),(6,10),w=1,base=3)
@w('tidebreaker_trident')
def _(s):trident(s,'sea','lagoon',3);s.e(14,9,2,2,'gold',lo=1,base=3,hi=4);s.poly('river',(3,13),(7,9),(9,12),(7,14),(6,12),(4,16),lo=2,base=3,hi=4);[s.pts('river',4,p) for p in((18,17),(20,15),(16,19),(5,7))]
@w('shellshot_launcher')
def _(s):s.lim('teak',(3,18),(12,12),w=4,lo=1,base=2,hi=3);s.poly('rose',(10,12),(12,5),(17,2),(22,6),(21,12),(15,16),lo=1,base=3,hi=4);[s.ln('rose',1,(12,13),p) for p in((14,4),(18,3),(21,7),(20,12))];s.e(19,7,2,2,'plum',lo=0,base=0,hi=1);s.lim('teak',(7,18),(9,22),w=2,base=2);s.pts('gold',3,(6,15),(8,14))
@w('crab_claw_crusher')
def _(s):s.lim('teak',(3,21),(11,13),w=2,lo=1,base=2,hi=3);s.poly('berry',(8,12),(8,6),(12,1),(16,3),(13,7),(15,10),(20,5),(22,8),(20,14),(14,17),lo=1,base=2,hi=4);s.pts('linen',4,(14,5),(13,8),(16,11),(18,8));s.pts('berry',4,(10,9),(11,5));s.ln('gold',3,(8,13),(12,17))
def kris(s,r,t,g='gold',h='teak'):
    q=[(8,14),(7,11),(11,10),(10,7),(14,7),(14,4),(18,4),(22,0)];n=len(q);s.lim(r,*[(x+1,y+1) for x,y in q[:-1]],w=3,lo=max(0,t-1),base=t,hi=min(4,t+1));s.poly(r,(17,3),(22,1),(20,6),lo=t,base=t,hi=min(4,t+1));s.rc(17,4,19,5,r,t);s.lim(g,(5,12),(11,18),w=2,lo=1,base=2,hi=4);s.lim(h,(6,17),(3,18),(3,21),w=3,lo=1,base=2,hi=3)
@w('temple_kris')
def _(s):kris(s,'gold',3,'batik');s.pts('berry',3,(8,15))
@w('keris_taming_sari')
def _(s):kris(s,'gold',3,'gold','berry');s.e(8,15,1,1,'berry',lo=2,base=3,hi=4);[s.pts('gold',4,p) for p in((4,8),(6,5),(18,16),(14,19),(3,11))];s.poly('gold',(2,16),(5,15),(5,17),lo=2,base=3,hi=4)
@w('moonglass_keris')
def _(s):kris(s,'sky',3,'slate','iris');s.pts('linen',4,(4,3),(5,2),(3,4),(3,5),(3,6),(4,7),(5,8),(4,4),(4,5),(4,6),(5,7),(6,8));spark(s,19,14,'linen');s.pts('lagoon',4,(16,19),(21,10))
@w('whisper_of_the_naga')
def _(s):kris(s,'jade',2,'gold','fern');s.poly('jade',(17,4),(18,0),(22,0),(23,4),(20,6),lo=1,base=3,hi=4);s.pts('berry',3,(21,2));s.pts('gold',3,(9,13),(11,9),(15,6));s.pts('jade',4,(5,6),(6,7),(7,6),(8,7),(9,6))
@w('viper_fang')
def _(s):blade(s,'bloom',((8,15),(9,9),(14,3),(21,1),(19,7),(16,11),(11,17)),2);s.ln('lime',4,(10,12),(19,3));s.lim('fern',(3,20),(8,15),w=3,lo=0,base=1,hi=3);s.pts('gold',4,(6,16));s.lim('gold',(6,13),(10,17),w=1,base=3);[s.pts('lime',3,p) for p in((20,10),(20,11),(18,14),(21,8))]
@w('shadow_kerambit')
def _(s):ring(s,5,18,4,4,'iris',2,2);s.lim('ember',(8,15),(12,11),w=4,lo=0,base=0,hi=1);blade(s,'iris',((11,9),(13,4),(19,1),(22,4),(22,13),(19,8),(16,8),(14,12)),1);s.ln('iris',4,(13,6),(19,2));s.pts('plum',3,(20,16),(18,18),(21,19),(16,15),(9,4),(7,6))
@w('monsoon_bow')
def _(s):s.lim('sea',(5,2),(13,3),(19,9),(20,17),w=3,lo=1,base=2,hi=4);s.ln('linen',4,(4,2),(20,19));s.lim('slate',(3,20),(17,6),w=1,base=4);s.poly('slate',(16,4),(20,3),(19,7),lo=2,base=3,hi=4);s.poly('sky',(2,18),(5,19),(4,22),(1,21),lo=2,base=3,hi=4);s.box(14,5,16,8,'gold',lo=1,base=2,hi=4);[s.pts('river',4,p) for p in((21,3),(22,6),(8,20),(10,22),(12,19))]
@w('phoenix_spear')
def _(s):s.lim('gold',(2,21),(14,9),w=2,lo=1,base=2,hi=4);s.poly('clay',(13,10),(9,4),(14,6),(16,1),(18,4),(22,1),(20,6),(23,8),(18,10),(20,15),lo=1,base=3,hi=4);s.poly('gold',(15,8),(17,5),(20,3),(18,8),o=None,lo=2,base=3,hi=4);s.poly('berry',(7,13),(4,11),(6,16),lo=1,base=2,hi=4);s.poly('berry',(10,16),(12,20),(8,18),lo=1,base=2,hi=4)
@w('volcano_pestle')
def _(s):s.lim('ember',(3,21),(12,12),w=3,lo=0,base=1,hi=3);s.poly('ember',(10,9),(15,3),(21,8),(20,13),(15,15),(10,13),lo=0,base=1,hi=2);s.poly('clay',(15,3),(18,1),(22,4),(21,8),lo=2,base=3,hi=4);[s.ln('clay',3,a,b) for a,b in(((17,6),(15,10)),((19,9),(17,12)),((13,8),(12,11)))];s.pts('gold',4,(18,3),(20,5),(15,10),(16,8));s.pts('linen',2,(13,1),(11,2))
@w('mist_needle')
def _(s):s.poly('slate',(9,16),(21,1),(22,2),(11,17),lo=2,base=4,hi=4);s.lim('jade',(3,20),(8,15),w=3,lo=1,base=2,hi=4);s.lim('slate',(6,13),(11,18),w=1,base=3);[s.ln('linen',4,a,b) for a,b in(((3,7),(9,7)),((5,9),(10,9)),((15,15),(21,15)),((14,17),(18,17)))]
@w('star_slinger')
def _(s):s.lim('iris',(11,21),(11,13),w=3,lo=1,base=2,hi=3);s.lim('iris',(11,13),(6,9),(5,4),w=2,lo=1,base=2,hi=4);s.lim('iris',(12,13),(17,9),(18,4),w=2,lo=1,base=2,hi=4);s.ln('gold',4,(5,5),(10,7));s.ln('gold',4,(18,5),(13,7));s.poly('gold',(11,1),(13,5),(17,6),(13,8),(14,12),(11,10),(8,12),(9,8),(6,6),(10,5),lo=1,base=3,hi=4);spark(s,3,16,'linen');spark(s,19,17)
@w('spear_of_first_dawn')
def _(s):s.lim('linen',(2,21),(13,10),w=2,lo=1,base=3,hi=4);s.e(14,9,4,4,'gold',lo=1,base=2,hi=4);[s.ln('gold',4,(14,9),p) for p in((8,6),(9,2),(20,14),(16,16))];s.poly('gold',(13,9),(15,4),(22,1),(19,8),(14,11),lo=2,base=3,hi=4);s.ln('linen',4,(15,8),(21,2));s.pts('clay',3,(5,17),(8,14));s.pts('rose',3,(6,19),(4,16))
@w('heavens_blowpipe')
def _(s):s.lim('linen',(2,17),(21,6),w=3,lo=1,base=3,hi=4);[s.lim('gold',(x,y-2),(x+1,y+2),w=1,base=3) for x,y in((7,14),(16,9))];s.box(1,15,3,19,'gold',lo=1,base=2,hi=4);s.poly('sky',(10,10),(6,4),(12,6),(14,9),lo=2,base=3,hi=4);s.poly('sky',(12,14),(16,20),(17,15),(15,12),lo=2,base=3,hi=4);s.pts('gold',4,(22,3),(22,9),(20,2),(21,4))
@w('hammer_of_the_mountain')
def _(s):s.lim('batik',(3,21),(13,10),w=3,lo=1,base=2,hi=3);s.poly('rock',(8,7),(14,1),(22,8),(22,12),(16,17),(8,10),lo=1,base=2,hi=4);s.poly('linen',(13,2),(15,1),(19,5),(16,6),(14,5),o=None,flat=1,base=4);s.poly('clay',(13,9),(15,7),(18,10),(16,12),lo=2,base=3,hi=4);s.ln('gold',3,(9,8),(16,15));s.pts('bloom',3,(20,11),(19,12),(18,13));s.pts('gold',4,(5,19),(8,16))
BK={}
def book(r,b,ic,c2='gold'):
    s=I();s.poly('linen',(5,19),(20,19),(20,22),(4,22),lo=1,base=3,hi=4);s.ln('linen',1,(6,21),(19,21));s.poly(r,(3,3),(5,1),(20,1),(20,18),(5,18),(3,20),lo=max(0,b-1),base=b,hi=min(4,b+1));s.rc(3,3,5,19,r,max(0,b-1));[s.rc(3,v,5,v,c2,3) for v in(4,16)];s.ln(r,max(0,b-2),(6,2),(6,18));s.pts(c2,3,(8,2),(19,2),(8,17),(19,17),(8,3),(19,3),(8,16),(19,16));s.ln('berry' if r!='berry' else 'jade',2,(17,19),(17,22));s.pts('berry' if r!='berry' else 'jade',3,(17,22));ic(s);return s.im
def bk(n,r,b,ic):BK[n]=lambda:book(r,b,ic)
bk('soil_and_patience','leaf',1,lambda s:(s.poly('earth',(9,14),(10,10),(17,10),(18,14),lo=1,base=2,hi=3),s.ln('bloom',3,(13,9),(13,6)),s.poly('bloom',(13,7),(9,3),(9,6),lo=2,base=3,hi=4),s.poly('bloom',(14,7),(18,3),(18,6),lo=2,base=3,hi=4)))
bk('a_year_of_rice','bloom',2,lambda s:(s.rc(8,13,19,15,'river',3),[(s.ln('gold',2,(x,14),(x+1,6)),s.pts('gold',4,(x,5),(x+2,5),(x+2,7),(x,8),(x+3,6))) for x in(9,12,16)],s.ln('river',4,(9,14),(12,14))))
bk('the_whispering_orchard','fern',2,lambda s:(s.lim('earth',(13,15),(13,9),w=2,base=2),s.e(13,7,5,4,'bloom',lo=1,base=3,hi=4),s.pts('berry',3,(10,7),(14,5),(16,8),(12,9)),s.pts('linen',4,(18,11),(19,10),(18,13),(19,14))))
bk('leaves_you_can_eat','jade',1,lambda s:(s.poly('bloom',(8,14),(9,7),(14,4),(19,4),(18,10),(13,14),lo=2,base=3,hi=4),s.ln('fern',1,(9,14),(17,6)),s.rc(16,3,18,5,'jade',1),s.pts('jade',1,(18,8),(17,7))))
bk('walking_with_hornbills','teak',1,lambda s:(s.poly('ember',(8,15),(9,9),(13,6),(15,8),(14,15),lo=0,base=0,hi=1),s.poly('gold',(14,7),(20,9),(18,12),(14,10),lo=1,base=3,hi=4),s.poly('clay',(12,6),(15,3),(18,6),(15,7),lo=2,base=3,hi=4),s.pts('linen',4,(12,8)),s.poly('linen',(9,14),(12,12),(12,15),o=None,flat=1,base=4)))
bk('rocks_for_beginners','slate',2,lambda s:(s.poly('rock',(8,14),(10,9),(14,8),(16,14),lo=1,base=3,hi=4),s.poly('jade',(14,14),(16,7),(18,9),(19,14),lo=1,base=3,hi=4),s.poly('rose',(10,8),(12,4),(14,7),(12,9),lo=1,base=3,hi=4)))
bk('what_the_mountain_keeps','ember',1,lambda s:(s.poly('slate',(7,15),(12,5),(14,5),(20,15),lo=1,base=2,hi=4),s.poly('ember',(11,15),(11,12),(13,10),(15,12),(15,15),lo=0,base=0,hi=0),s.pts('gold',4,(12,13),(14,13)),s.pts('linen',4,(12,6),(13,5),(14,6),(13,6))))
bk('knots_hooks_and_lies','sea',2,lambda s:(s.ln('linen',3,(16,2),(16,5)),s.e(16,6,1,1,'slate',lo=2,base=4,hi=4),s.lim('slate',(16,8),(16,12),(13,15),(9,13),(9,10),w=1,base=4),s.pts('slate',4,(10,11),(11,12)),s.lim('sand',(8,5),(12,5),w=1,base=3),s.pts('sand',4,(10,4),(10,6),(9,5))))
bk('reading_the_tide','river',1,lambda s:([s.pts('linen',4,p) for p in((15,3),(16,3),(14,4),(15,4),(14,5),(15,5),(14,6),(15,6),(15,7),(16,7))],[s.pts('sky',4,(x,v+(1 if x%4<2 else 0))) for v in(10,13) for x in range(8,20)],[s.pts('sea',0,(x,v+1+(1 if x%4<2 else 0))) for v in(10,13) for x in range(8,20)],s.pts('gold',4,(10,5),(18,8))))
bk('silat_basics','berry',1,lambda s:(s.e(13,5,2,2,'linen',lo=1,base=2,hi=3),s.lim('ember',(13,8),(13,11),w=3,base=1),s.lim('ember',(12,12),(9,15),w=2,base=1),s.lim('ember',(14,12),(18,14),w=2,base=1),s.lim('ember',(11,9),(8,7),w=1,base=1),s.lim('ember',(15,9),(19,7),w=1,base=1),s.ln('gold',3,(12,11),(15,11)),s.pts('gold',3,(12,3),(13,3),(14,3))))
bk('how_to_greet_a_naga','plum',1,lambda s:(s.poly('jade',(9,15),(10,8),(12,5),(17,4),(20,8),(15,10),(15,15),lo=1,base=3,hi=4),s.pts('gold',4,(15,6),(16,6)),s.pts(INK,0,(16,7)),s.poly('gold',(11,4),(14,1),(16,4),lo=2,base=3,hi=4),[s.ln('gold',2,(10,v),(14,v)) for v in(11,13)],s.ln('berry',3,(19,10),(20,11))))
bk('sambal_in_ten_lessons','clay',2,lambda s:(s.poly('rock',(8,10),(19,10),(17,15),(10,15),lo=1,base=2,hi=4),s.e(13,10,4,1,'berry',lo=1,base=2,hi=4),s.lim('rock',(15,9),(18,4),w=2,base=3),em(s,'red_chili',7,2)))
bk('grandmothers_do_not_measure','rose',1,lambda s:(s.poly('sand',(8,12),(10,15),(17,15),(19,12),lo=1,base=2,hi=4),s.lim('teak',(12,11),(17,4),w=1,base=3),s.e(12,10,4,1,'linen',lo=2,base=4,hi=4),s.pts('berry',2,(9,5),(11,5),(8,6),(9,6),(10,6),(11,6),(12,6),(9,7),(10,7),(11,7),(10,8))))
if __name__=='__main__':
    from sheet import grid,old,HV
    al=[o['id'] for o in HV if o['fam'] in('item.tool','item.weapon','item.book')];X={**T,**W,**BK};print([a for a in al if a not in X],len(X))
    grid([(k,'',f()) for k,f in X.items()],100,92,11,3,'i4.png')
