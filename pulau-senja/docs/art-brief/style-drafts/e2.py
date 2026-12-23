from kit import *
from b1 import bx,fl
import c1,random
G={}
ST=0  # how far along: 0 as found, then the steps between, when d is 0

def g(f):G[f.__name__[2:]]=f;return f
def tuft(a,x,y,k=0):
    for dx,h,t in((-2,3,1),(0,5,3),(2,3,2)):a.ln('bloom',t,(x,y),(x+dx,y-h))
    if k:a.pts(('rose','gold','linen')[k-1],3,(x-2,y-4),(x+2,y-4));a.pts(('rose','gold','linen')[k-1],4,(x,y-6))
def stones(a,x,y,b,e,r='rock',t=2,sz=7,seed=1):
    q=random.Random(seed);a.box(x,y,b,e,r,lo=t-1,base=t,hi=t+1)
    j=y;row=0
    while j<e:
        h=5
        if j>y:a.ln(r,t-2,(x,j),(b,j))
        i=x+(row%2)*sz//2+q.randint(2,4)
        while i<b-1:
            a.ln(r,t-2,(i,j),(i,min(e,j+h-1)));a.pts(r,min(4,t+1),(i+1,j+1),(i+2,j+1));i+=sz+q.randint(-1,2)
        j+=h;row+=1
@g
def m_spring(d):
    a=A(48,48);a.e(24,30,21,8,'rock',lo=1,base=2,hi=4);a.stamp(a.mask('e',24,29,16,5),INK)
    if d:a.e(24,30,15,4,'river',o=None,lo=1,base=2,hi=3);a.ln('lagoon',4,(14,30),(20,30));a.ln('lagoon',4,(29,31),(34,31))
    a.poly('rock',(3,31),(8,37),(24,39),(40,37),(45,31),(45,40),(39,45),(24,47),(9,45),(3,40),lo=1,base=2,hi=3)
    for q in(((13,38),(12,45)),((24,39),(24,46)),((35,38),(36,45)),((4,37),(13,41)),((13,41),(24,42)),((24,42),(35,41)),((35,41),(44,37)),((18,42),(18,46)),((30,42),(30,46))):a.ln('rock',0,*q)
    if d:
        a.poly('lagoon',(21,29),(22,14),(24,9),(26,14),(27,29),o=P['river'][0],lo=2,base=3,hi=4)
        for x,y in((17,16),(15,20),(14,24),(31,16),(33,20),(34,24),(19,11),(29,11),(24,5)):a.pts('lagoon',4,(x,y),(x,y+1))
        tuft(a,5,46,1);tuft(a,42,46,3);a.pts('river',4,(20,12),(28,12))
    else:
        a.ln('rock',0,(16,30),(22,32));a.ln('rock',0,(27,31),(32,29));(a.poly('teak',(4,23),(38,31),(37,35),(3,27),lo=0,base=1,hi=2),a.ln('teak',0,(6,26),(35,33))) if not ST else None;a.poly('fern',(38,42),(44,38),(46,44),(41,46),lo=1);tuft(a,6,46);ST or a.pts('ember',2,(10,20),(12,17))
    return a.im
@g
def m_banyan(d):
    a=A(48,48)
    for q in(((16,38),(9,43),(2,46)),((32,38),(39,43),(46,46)),((20,40),(16,47)),((28,40),(33,47))):a.lim('earth',*q,w=3,lo=0,base=1,hi=2)
    a.poly('earth',(13,43),(15,30),(17,24),(31,24),(33,30),(35,43),(28,46),(20,46),lo=0,base=2,hi=3)
    for x in(17,22,29,32):a.ln('earth',1,(x,27),(x-(1 if x<24 else -1),43))
    a.poly('earth',(18,34),(21,31),(27,31),(30,34),(28,39),(20,39),lo=0,base=0,hi=0);a.pts('linen',4,(20,34),(22,34),(24,34),(26,34),(28,34),(21,38),(23,38),(25,38),(27,38))
    for x in(19,27):a.pts(INK,0,(x,27),(x+1,27),(x,28),(x+1,28),(x+2,28));a.pts('gold' if d else 'clay',3,(x+1,28))
    R=c1.RAMPS['mid'];S=c1.LV['wide']
    if d:
        for k,(x,y,b) in enumerate([(24,6,1),(15,9,1),(34,9,0),(8,17,0),(40,17,-1),(24,15,0),(16,19,-1),(33,19,-1)]):c1.bunch(a,x,y,R,S,k,b)
        for x,h in((7,20),(12,16),(37,16),(42,20)):a.lim('earth',(x,24),(x,24+h),w=1,flat=1,base=2)
        for x,y in((13,14),(30,10),(37,20),(20,8)):a.e(x,y,1,1,'gold',lo=2,base=3,hi=4)
    else:
        if ST>1:
            a.lim('earth',(24,24),(24,14),w=2 if ST<4 else 3)
            a.box(22,13,26,25,'earth',lo=0,base=1,hi=2)
            for k,(x,y,b) in enumerate([(24,9,1),(17,14,0),(31,14,-1)] if ST<4 else [(24,6,1),(15,10,1),(33,10,0),(24,14,0),(11,17,0),(37,17,-1)]):c1.bunch(a,x,y,R,S,k,b)
        else:a.lim('earth',(24,24),(24,18),w=2);c1.leaf(a,24,16,-1,5,R,S);c1.leaf(a,25,14,1,4,R,S);c1.leaf(a,24,12,-1,6,R,S)
        a.poly('earth',(15,25),(17,22),(20,24),(22,21),(27,24),(30,21),(33,25),lo=1,base=3,hi=4)
    return a.im
@g
def m_chest(d):
    a=A(48,48);bx(a,6,26,41,43,'slate',1)
    a.box(3,44,44,46,'sand',lo=1,base=2,hi=3)
    for x in(6,38):a.box(x,24,x+3,43,'slate',o=None,lo=1,base=3,hi=4)
    a.ln('slate',0,(10,34),(37,34))
    for x,r in zip((12,19,26,33),('gold','clay','river','linen')):a.poly(r,(x,37),(x+2,35),(x+4,37),(x+2,40),lo=1,base=3 if d else 2,hi=4 if d else 3)
    if d:
        a.poly('slate',(6,14),(8,8),(39,8),(41,14),(41,18),(6,18),lo=0,base=1,hi=2);a.stamp(a.mask('r',7,19,40,25),INK)
        for x,y,r in((12,23,'gold'),(18,21,'gold'),(24,22,'jade'),(29,21,'gold'),(35,23,'berry'),(15,24,'gold'),(32,24,'gold'),(21,24,'gold')):a.e(x,y,2,2,r,lo=2,base=3,hi=4)
        for x,y in((10,4),(24,2),(38,5),(17,7),(31,7)):a.pts('gold',4,(x,y),(x,y-1),(x-1,y),(x+1,y),(x,y+1))
    else:
        a.poly('slate',(5,26),(6,18),(11,14),(36,14),(41,18),(42,26),lo=0,base=2,hi=3);a.ln('slate',4,(11,15),(35,15));a.ln('slate',1,(8,21),(39,21));a.poly('jade',(20,20),(24,17),(28,20),(24,24),lo=0,base=1,hi=2);a.poly('sand',(3,46),(8,40),(12,45),lo=1,base=2,hi=3)
        a.pts('fern',3,(38,15),(39,16),(37,14),(40,18),(8,42),(7,41))
    return a.im
@g
def m_harp(d):
    a=A(48,48);bx(a,6,42,41,46,'teak',1)
    if d or ST:
        for i,x in enumerate(range(15,36,4)):a.ln('gold' if d else 'linen',3 if d else 1,(x,14+i),(x,41));a.ln('gold' if d else 'linen',4 if d else 2,(x,18+i),(x,26))
    a.poly('teak',(8,42),(7,30),(9,16),(6,10),(9,5),(14,7),(16,11),(26,12),(36,10),(39,6),(43,8),(42,14),(36,18),(26,18),(14,17),(13,30),(13,42),lo=0,base=2,hi=3)
    a.poly('teak',(35,17),(40,15),(40,42),(35,42),lo=0,base=1,hi=2);a.pts('teak',1,(10,20),(11,26),(10,33),(18,14),(28,15),(36,13));a.e(10,8,1,1,'gold')
    if d:
        for x,y in((2,18),(4,26),(44,24),(46,15)):a.ln('lagoon',4,(x,y),(x+1,y-3));a.pts('lagoon',4,(x,y))
        a.pts('rose',3,(9,38),(11,36),(38,38));a.pts('bloom',3,(10,37),(10,39),(39,37),(39,40))
    elif ST:a.pts('bloom',3,(10,37),(10,39),(39,40))
    else:
        for x,h in((17,8),(23,5),(29,10)):a.ln('gold',1,(x,18),(x+2,18+h));a.pts('gold',1,(x+3,18+h-1))
        a.lim('leaf',(9,42),(10,34),(8,27),w=1,flat=1,base=3);a.e(31,40,3,2,'leaf',lo=1)
    return a.im
@g
def m_bell(d):
    a=A(48,48)
    if d or ST>1:
        g='gold' if d else 'jade'
        for x in(5,38):bx(a,x,10,x+4,45,'teak',1)
        bx(a,2,6,45,10,'teak',2);bx(a,20,3,27,5,'teak',3);bx(a,3,44,12,46,'rock',2);bx(a,35,44,44,46,'rock',2);a.box(22,11,25,14,'slate')
        a.poly(g,(15,36),(17,30),(18,20),(21,15),(26,15),(29,20),(30,30),(33,36),lo=1,base=2,hi=3);bx(a,13,36,34,38,g,2);a.e(24,41,2,2,g,lo=0,base=1,hi=3);a.ln(g,1,(18,28),(29,28));a.ln(g,1,(19,22),(28,22));a.ln(g,4,(20,20),(19,27));a.pts(g,1,(22,32),(24,31),(26,32),(24,33))
    else:
        a.poly('sea',(18,46),(20,42),(46,42),(47,46),lo=2,base=3,hi=4);a.poly('sand',(1,46),(3,42),(18,41),(24,46),lo=1,base=3,hi=4)
        a.poly('rock',(6,43),(7,14),(13,14),(14,43),lo=0,base=2,hi=3);bx(a,5,10,15,13,'rock',3);a.pts('fern',3,(8,20),(9,21),(8,22),(12,36),(11,37),(12,38))
        a.lim('teak',(12,18),(20,24),(28,33),(38,43),w=3,lo=0,base=2,hi=3)
        for x,y in((16,20),(20,24),(24,28),(28,33),(32,37)):a.ln('teak',0,(x+1,y-1),(x-1,y+2))
        a.ln('lagoon',4,(33,44),(37,44));a.ln('lagoon',4,(41,43),(45,43))
    return a.im
@g
def m_eggs(d):
    a=A(48,48);a.poly('sand',(3,46),(4,41),(9,37),(38,37),(43,41),(45,46),lo=1,base=3,hi=4);a.e(24,40,12,3,'sand',o=P['sand'][1],lo=1,base=1,hi=2)
    if d:
        a.poly('jade',(12,42),(14,36),(20,32),(28,32),(34,36),(36,42),lo=1,base=2,hi=3)
        for x,y in((19,36),(24,34),(29,36),(24,38)):a.poly('fern',(x-2,y),(x,y-2),(x+2,y),(x,y+2),o=P['jade'][0],lo=2,base=3,hi=4)
        a.poly('lime',(33,37),(34,31),(38,28),(43,30),(43,35),(38,38),lo=1,base=2,hi=3);eyeat=(39,32);a.pts(INK,0,(39,32),(40,32),(39,33),(40,33),(39,31),(40,31));a.pts('linen',4,(39,31));a.pts('rose',3,(37,35));a.ln(INK,0,(41,36),(43,35))
        a.poly('lime',(13,42),(6,44),(5,41),(12,38),lo=1);a.poly('lime',(33,42),(40,45),(41,42),(35,39),lo=1);a.poly('linen',(3,40),(4,36),(6,38),(8,35),(9,40),lo=2,base=3,hi=4)
    else:
        for x,y in((18,35),(28,35),(23,31),(14,38),(32,38),(23,38)):a.e(x,y,4,5,'linen',lo=1,base=3,hi=4);a.pts('jade',2,(x-1,y+1),(x+1,y-1),(x+2,y+2),(x-2,y-2))
        a.lim('teak',(4,38),(10,42),w=1);a.lim('teak',(40,44),(45,38),w=1)
        if ST:
            for x in(3,14,24,34,44):a.lim('teak',(x,46),(x,33),w=2,lo=0,base=2,hi=3)
            a.lim('teak',(3,37),(44,37),w=1,base=3,flat=1);a.lim('teak',(3,42),(44,42),w=1,base=2,flat=1)
    return a.im
@g
def m_hive(d):
    a=A(48,48);a.poly('earth',(4,46),(7,38),(7,4),(14,4),(15,38),(19,46),lo=0,base=1,hi=2);a.lim('earth',(12,14),(24,9),(38,8),w=4,lo=0,base=1,hi=2);a.ln('earth',0,(10,10),(10,40));a.ln('earth',3,(8,14),(8,30))
    t=2 if d else 1;r='gold'
    for y,w in((13,5),(17,8),(21,10),(25,11),(29,10),(33,8),(36,5)):a.box(28-w,y,28+w,y+3,r if d or y%8 else 'sand',lo=t-1,base=t,hi=t+1)
    a.stamp(a.mask('e',28,28,3,3),INK)
    if d:
        a.pts('gold',4,(26,40),(26,41),(31,40),(31,41),(31,42));a.pts('gold',3,(26,42),(31,43))
        for x,k in((24,1),(32,2),(40,1),(45,3)):tuft(a,x,47,k)
        B=((42,16),(44,28),(15,30))
    else:
        for x,y in((26,27),(29,27)):a.pts('berry',3,(x,y),(x+1,y))
        for q in(((20,20),(23,24)),((36,24),(33,20)),((22,34),(26,31))):a.ln('earth',0,*q)
        B=((42,14),(45,22),(43,32),(17,20),(16,32),(38,40),(22,42))
    for x,y in B:a.pts(INK,0,(x-1,y),(x+1,y));a.pts('gold',3 if d else 2,(x,y),(x+2,y));a.pts('linen',4,(x,y-1),(x+1,y-1))
    return a.im
@g
def m_drum(d):
    a=A(48,48)
    a.poly('batik',(8,18),(39,18),(41,27),(37,37),(10,37),(6,27),lo=0,base=1,hi=2)
    for x in(13,20,27,34):a.ln('batik',0,(x,20),(x,36))
    a.ln('gold',3,(8,22),(38,22));a.ln('gold',3,(9,34),(37,34));a.e(24,17,17,4,'teak',lo=0,base=2,hi=3)
    if d or ST:
        a.e(24,16,14,3,'linen',lo=2,base=3,hi=4)
        for x in(12,18,24,30,36):a.ln('linen',3,(x,22),(x+3,33));a.ln('linen',3,(x,22),(x-3,33))
        for x,y in((14,5),(24,2),(34,6),(9,10),(40,10)) if d else ():a.pts('lagoon',4,(x,y),(x,y+1));a.pts('river',4,(x,y+2))
        if d:a.ln('lagoon',4,(20,14),(17,11));a.ln('lagoon',4,(28,14),(31,11))
    else:a.stamp(a.mask('e',24,16,13,2),INK);a.ln('linen',2,(14,17),(19,19));a.ln('linen',1,(30,17),(34,20));a.lim('fern',(38,20),(41,30),w=1,flat=1,base=3)
    for x in(4,19,34):
        a.poly('fern' if d else 'rock',(x,46),(x-1,42),(x+2,39),(x+8,39),(x+11,42),(x+10,46),lo=1,base=3 if d else 2,hi=4 if d else 3)
        for u in(1,7):a.e(x+u+1,39,1,1,'fern' if d else 'rock',lo=2,base=3,hi=4);a.pts(INK,0,(x+u+1,39))
        a.ln(INK,0,(x+2,43),(x+8,43))
    return a.im
@g
def m_faces(d):
    a=A(48,48);a.poly('rock',(4,46),(5,14),(9,6),(16,2),(33,2),(40,7),(43,15),(44,46),lo=1,base=2,hi=3)
    for i,(x,y) in enumerate(((8,8),(26,7),(8,27),(26,27))):
        a.poly('rock',(x,y+4),(x+2,y),(x+12,y),(x+14,y+4),(x+13,y+13),(x+10,y+17),(x+4,y+17),(x+1,y+13),lo=1,base=3,hi=4)
        a.ln('rock',0,(x+2,y+4),(x+5,y+5));a.ln('rock',0,(x+12,y+4),(x+9,y+5));a.box(x+6,y+6,x+8,y+10,'rock',o=None,lo=1,base=3,hi=4);a.ln('rock',1,(x+6,y+11),(x+8,y+11))
        for u in(3,10):
            a.pts(INK,0,(x+u,y+6),(x+u+1,y+6),(x+u,y+7),(x+u+1,y+7))
            if d:a.pts('gold',3,(x+u,y+6),(x+u+1,y+6),(x+u,y+7),(x+u+1,y+7));a.pts('gold',4,(x+u,y+6))
            elif i==3:a.pts('rock',1,(x+u,y+6),(x+u+1,y+6))
        if i==0:a.box(x+5,y+13,x+9,y+15,'rock',lo=0,base=0,hi=0)
        elif i==1:a.pts(INK,0,(x+4,y+13),(x+5,y+14),(x+6,y+14),(x+7,y+14),(x+8,y+14),(x+9,y+14),(x+10,y+13))
        elif i==2:a.pts(INK,0,(x+4,y+15),(x+5,y+14),(x+6,y+13),(x+7,y+13),(x+8,y+13),(x+9,y+14),(x+10,y+15))
        else:a.ln(INK,0,(x+5,y+14),(x+9,y+14))
        if not d and not ST:
            R=c1.RAMPS['deep'];
            for u,v,e in((2,10,-1),(6,11,1),(11,10,1),(4,14,-1),(9,14,1)):c1.leaf(a,x+u,y+v,e,4,R,c1.LV['round'])
    if d:tuft(a,3,47,2);tuft(a,45,47,1)
    return a.im
@g
def m_hot(d):
    a=A(48,48);a.e(24,37,21,9,'rock',lo=1,base=2,hi=3);a.stamp(a.mask('e',24,37,15,5),INK)
    if d:a.e(24,37,14,4,'jade',o=None,lo=1,base=2,hi=4);a.ln('linen',4,(15,36),(20,36));a.ln('jade',4,(28,39),(34,39))
    else:a.e(24,38,14,3,'ember',o=None,lo=0,base=1,hi=2);a.pts('clay',3,(16,38),(22,39),(28,38),(31,37),(20,37))
    for x,y,w,h in((5,34,5,5),(12,28,5,5),(21,26,6,5),(31,27,5,5),(40,32,5,5),(43,40,4,4),(5,42,4,4),(14,45,5,3),(25,46,5,2),(35,45,5,3)):a.e(x,y,w,h if y+h<48 else 47-y,'rock',lo=1,base=2,hi=4)
    for x,y in((9,14),(24,8),(37,13)) if d else ((24,14),):
        for i,(u,v) in enumerate(((0,0),(1,3),(-1,6),(1,9))):a.e(x+u,y+v,2-(i==0),1,'linen',o=P['linen'][1] if i else None,lo=3,base=4)
    if d:a.box(38,24,43,27,'teak',lo=1,base=3);a.pts('rose',3,(5,29),(6,28),(7,29));a.pts('gold',3,(6,29))
    return a.im
@g
def m_water(d):
    a=A(48,48);r='river' if d else 'reed' if ST<2 else 'lagoon'
    a.poly('earth',(1,38),(6,30),(17,27),(33,27),(43,31),(47,38),(42,45),(30,47),(15,47),(5,44),lo=0,base=1,hi=2);a.poly(r,(4,38),(9,32),(18,30),(32,30),(40,33),(44,38),(39,43),(28,45),(16,45),(8,42),o=None,lo=2 if d else 0,base=3 if d else 0,hi=4 if d else 1)
    if d:
        a.ln('lagoon',4,(12,36),(19,36));a.ln('lagoon',4,(28,42),(35,42));a.e(33,37,5,2,'bloom',o=P['fern'][0],lo=1,base=2,hi=3);a.poly('rose',(31,36),(30,32),(33,34),(34,30),(36,34),(38,32),(37,36),lo=2,base=3,hi=4)
        a.poly('clay',(13,41),(15,38),(22,38),(24,41),(21,43),(15,43),lo=1,base=2,hi=3);a.pts('linen',4,(16,37),(21,37));a.pts(INK,0,(16,36),(21,36));a.e(11,38,1,1,'clay',lo=2,base=3);a.e(26,38,1,1,'clay',lo=2,base=3)
    else:
        for x,y,w in((14,36,2),(22,40,3),(32,35,2),(28,43,1),(37,39,2))[:5 if ST<2 else 2]:a.e(x,y,w,1,'orchard',o=P['earth'][0],lo=1,base=2,hi=3)
        a.ln('orchard',2,(10,39),(15,41));a.lim('rock',(34,43),(38,41),w=1);a.pts('linen',3,(38,40),(39,42))
    for x,h in((5,20),(9,14),(41,17),(45,24)):
        a.lim('bloom' if d else 'reed',(x,38),(x+(1 if x<24 else -1),h),w=1,flat=1,base=2 if d else 1);a.e(x+(1 if x<24 else -1),h-2,1,4,'earth',lo=0,base=2 if d else 1,hi=3)
    return a.im
@g
def m_path(d):
    a=A(48,48);L=d or ST
    a.poly('fern',(2,46),(6,41),(24,39),(42,41),(46,46),lo=1,base=2 if d else 1,hi=3 if d else 2)
    for x,y in((8,14),(24,6),(40,14)):
        a.box(x-1,y+17,x+1,43 if x!=24 else 41,'teak',lo=0,base=2,hi=3)
        a.poly('teak',(x-7,y+3),(x-3,y-2),(x+3,y-2),(x+7,y+3),lo=1,base=2,hi=4)
        a.poly('gold' if L else 'slate',(x-4,y+4),(x+4,y+4),(x+3,y+14),(x-3,y+14),lo=2 if L else 0,base=3 if L else 1,hi=4 if L else 2)
        a.ln(INK,0,(x,y+4),(x,y+14));a.box(x-4,y+14,x+4,y+15,'teak',lo=1,base=2)
        if d:a.pts('linen',4,(x-2,y+8),(x-2,y+9),(x+2,y+8));a.pts('gold',4,(x-7,y+9),(x+7,y+8),(x-6,y+16),(x+6,y+16))
    if d:tuft(a,15,46,2);tuft(a,33,46,1);a.pts('lime',4,(16,30),(33,26),(16,20))
    return a.im
@g
def m_mirror(d):
    a=A(48,48);L=d or ST;bx(a,12,43,36,46,'rock',2);a.poly('rock',(18,43),(21,36),(27,36),(30,43),lo=1,base=2,hi=3)
    if d:
        for i in range(12):
            t=math.radians(i*30+15);c,s=math.cos(t),math.sin(t);a.poly('gold',(round(24+c*16-s*2),round(20+s*16+c*2)),(round(24+c*21),round(20+s*20)),(round(24+c*16+s*2),round(20+s*16-c*2)),lo=1,base=3,hi=4)
    r='gold' if L else 'ember';a.e(24,20,15,15,r,lo=1,base=2,hi=3)
    a.e(24,20,11,11,'gold' if L else 'slate',lo=1 if not L else 2,base=1 if not L else 2 if not d else 3,hi=2 if not L else 3 if not d else 4)
    if d:a.poly('linen',(17,14),(23,11),(19,24),(15,24),o=None,flat=1,base=4);a.pts('linen',4,(30,24),(29,25),(28,26));a.pts('gold',2,(27,28),(30,26),(31,22))
    elif ST:a.poly('gold',(17,14),(23,11),(19,24),(15,24),o=None,flat=1,base=4)
    else:
        for q in(((24,10),(22,18),(28,22),(26,30)),((22,18),(15,20))):
            for u,v in zip(q,q[1:]):a.ln(INK,0,u,v)
        a.e(17,29,4,2,'fern',lo=0,base=1);a.pts('gold',2,(35,15),(36,18),(13,12))
    return a.im
@g
def m_cellar(d):
    a=A(48,48);a.poly('fern',(0,46),(2,30),(8,18),(17,11),(31,11),(40,18),(46,30),(47,46),lo=1,base=2,hi=3);a.poly('earth',(2,46),(4,33),(10,22),(18,17),(30,17),(38,22),(43,33),(45,46),o=None,lo=0,base=1,hi=2)
    for x,y in((6,38),(8,31),(39,30),(41,38),(38,43),(8,43)):a.e(x,y,2,1,'rock',lo=1,base=2,hi=3)
    a.poly('rock',(11,46),(11,22),(15,17),(33,17),(37,22),(37,46),lo=1,base=2,hi=4)
    if d:
        a.stamp(a.mask('r',15,22,33,46),INK)
        for i,y in enumerate((44,40,36)):a.box(16+i*2,y,32-i*2,y+2,'teak',o=None,lo=0,base=2-i//2,hi=2)
        a.box(21,25,27,31,'gold',lo=2,base=3,hi=4);a.ln(INK,0,(24,25),(24,31));a.pts('gold',2,(19,33),(29,33),(24,34))
        a.poly('teak',(15,22),(10,25),(10,46),(15,46),lo=1,base=2,hi=3);tuft(a,4,47,2);tuft(a,44,47,1)
    else:
        a.box(15,22,33,46,'teak',lo=0,base=1,hi=2);a.ln(INK,0,(24,22),(24,46))
        for x in(18,21,27,30):a.ln('teak',0,(x,23),(x,45))
        for y in(26,33,40)[ST:]:a.box(15,y,33,y+1,'slate',o=None,lo=1,base=2,hi=3);bx(a,22,y-1,26,y+3,'gold',2);a.pts(INK,0,(24,y+1))
        a.lim('fern',(16,17),(14,30),w=1,flat=1,base=3);a.lim('fern',(33,17),(35,26),w=1,flat=1,base=3)
    return a.im
@g
def m_gate(d):
    a=A(48,48);n=0;top=d or ST>9;lit=6 if top else ST
    for x in(3,34):
        a.poly('slate',(x,46),(x+1,10),(x+9,10),(x+10,46),lo=1,base=2,hi=4);bx(a,x-1,43,x+11,46,'slate',2);bx(a,x-1,9,x+11,12,'slate',3)
        for y in(18,26,34):
            on=n<lit;n+=1
            a.ln('slate',0,(x+1,y+5),(x+9,y+5));a.poly('jade' if on else 'slate',(x+5,y-2),(x+7,y),(x+5,y+3),(x+3,y),o=P['slate'][0],lo=2 if on else 0,base=3 if on else 0,hi=4 if on else 1)
    if top:a.poly('slate',(1,9),(4,3),(16,1),(31,1),(43,3),(46,9),lo=1,base=2,hi=4);a.e(24,6,3,3,'slate',lo=0,base=0,hi=1)
    if d:
        a.poly('iris',(15,46),(15,14),(19,11),(28,11),(32,14),(32,46),o=INK,lo=0,base=1,hi=2)
        for y,x0,x1 in((18,17,24),(23,22,30),(28,17,25),(33,21,30),(38,17,24),(42,23,30)):a.ln('iris',3,(x0,y),(x1,y));a.pts('linen',4,(x0+2,y-2),(x1-1,y+2))
        a.e(24,6,3,3,'linen',lo=2,base=4,hi=4);a.stamp(a.mask('e',26,5,2,2),P['slate'][1]);a.e(23,28,3,6,'plum',o=None,lo=3,base=4)
    elif not top:
        a.poly('slate',(16,46),(18,40),(27,38),(31,42),(32,46),lo=1,base=2,hi=3);a.ln('slate',0,(22,40),(25,45));a.pts('fern',3,(5,14),(6,15),(5,16),(41,30),(42,31),(41,32),(20,41),(21,42));tuft(a,14,47)
        a.stamp(a.mask('p',(3,9),(8,8),(6,12),(3,12)),CL)
    return a.im
# ---- landmarks
@g
def l_statue(d=1):
    a=A(56,72);a.e(28,63,26,8,'rock',lo=1,base=2,hi=4);a.e(28,61,21,5,'river',lo=2,base=3,hi=4);a.ln('lagoon',4,(12,61),(18,61));a.ln('lagoon',4,(38,63),(44,62))
    bx(a,18,44,38,60,'rock',2);bx(a,15,42,41,45,'rock',3);a.box(23,50,33,55,'gold',lo=1,base=2,hi=4);a.pts('gold',0,(25,52),(27,52),(29,52),(31,52),(26,54),(28,54),(30,54))
    B=[(36,40),(42,34),(39,27),(29,25),(21,22),(20,15),(25,9),(32,9)]
    a.lim('jade',(20,40),(28,41),(36,40),w=6,lo=0,base=1,hi=2);a.lim('jade',*B,w=7,lo=0,base=2,hi=3)
    for x,y in((41,36),(38,29),(31,26),(24,24),(20,18),(23,12),(26,41),(33,41)):a.pts('gold',3,(x,y),(x+1,y-1),(x-1,y-1))
    for x,y in((45,33),(41,23),(31,20),(17,24),(16,16),(20,8)):a.poly('gold',(x-2,y+1),(x+1,y-3),(x+2,y+2),lo=1,base=2,hi=3)
    a.poly('jade',(26,5),(34,3),(42,6),(47,10),(46,14),(38,15),(28,14),lo=1,base=2,hi=4);a.poly('gold',(25,5),(23,0),(28,2),(30,-1),(33,2),(37,0),(37,4),lo=1,base=3,hi=4);a.box(36,7,38,9,'linen',lo=3,base=4);a.pts(INK,0,(37,8),(38,8));a.ln(INK,0,(38,13),(45,13));a.pts('linen',4,(41,14),(44,14));a.lim('gold',(45,9),(50,5),w=1,base=3)
    a.pts('fern',3,(20,58),(21,57),(36,47),(37,48));return a.im
@g
def l_board(d=1):
    a=A(40,72)
    for x in(4,32):bx(a,x,20,x+3,70,'teak',1)
    bx(a,2,24,37,55,'teak',2);a.box(5,27,34,52,'sand',lo=2,base=3,hi=4)
    a.poly('clay',(0,24),(5,12),(34,12),(39,24),lo=0,base=2,hi=3)
    for y in(15,19):
        for x in range(4,37,5):a.pts('clay',0,(x+(y%2)*2,y),(x+1+(y%2)*2,y+1),(x+2+(y%2)*2,y))
    a.ln('clay',4,(6,13),(32,13))
    for x,y,b,e,r in((7,29,15,38,'linen'),(17,28,24,40,'sand'),(26,30,33,38,'linen'),(8,42,17,50,'lagoon'),(20,43,25,50,'rose'),(27,41,33,50,'linen')):
        a.box(x,y,b,e,r,o=P['teak'][0],lo=3,base=4,hi=4);a.pts('berry',2,((x+b)//2,y));
        for v in range(y+3,e,2):a.ln('teak',1,(x+1,v),(b-2+(v%4)//2,v))
    a.lim('bloom',(3,56),(1,64),w=1,flat=1,base=2);tuft(a,3,71);tuft(a,36,71,1);return a.im
@g
def l_trishaw(d=1):
    a=A(56,72)
    def wheel(x,y,r):
        a.e(x,y,r,r,'slate',lo=0,base=1,hi=2);m=a.mask('e',x,y,r-2,r-2);a.stamp(m,CL)
        for i in range(4):t=math.radians(i*45+10);a.ln('slate',3,(round(x-(r-2)*math.cos(t)),round(y-(r-2)*math.sin(t))),(round(x+(r-2)*math.cos(t)),round(y+(r-2)*math.sin(t))))
        a.e(x,y,1,1,'gold')
    wheel(13,58,11);wheel(43,59,10);a.lim('berry',(13,58),(20,44),(32,46),w=2);a.lim('berry',(20,58),(21,44),w=2);a.lim('slate',(9,37),(14,35),(16,42),w=1,base=3);a.poly('earth',(17,40),(26,39),(26,42),(19,43),lo=1)
    a.poly('berry',(26,54),(25,38),(50,38),(54,46),(52,54),lo=1,base=2,hi=3);a.ln('gold',3,(27,51),(51,51));a.poly('gold',(29,46),(33,41),(37,46),(33,50),lo=2,base=3,hi=4);a.poly('gold',(40,46),(44,41),(48,46),(44,50),lo=2,base=3,hi=4)
    a.poly('rose',(28,37),(29,31),(32,31),(33,37),lo=2,base=3,hi=4);a.box(28,35,48,38,'rose',lo=1,base=2,hi=3)
    a.poly('jade',(25,24),(28,15),(48,14),(54,24),(53,28),(26,28),lo=1,base=2,hi=3)
    for x in(27,34,41,48):a.poly('gold',(x,27),(x+5,27),(x+3,30),(x+2,30),lo=1,base=3,hi=4)
    a.ln('jade',4,(30,16),(46,16));a.lim('slate',(28,30),(28,36),w=1);a.lim('slate',(52,30),(51,40),w=1)
    for x,r in((24,'rose'),(52,'gold'),(40,'linen')):a.e(x,13 if x==40 else 22,2,2,r,lo=2,base=3,hi=4);a.pts('gold',3,(x,13 if x==40 else 22))
    return a.im
@g
def l_lighthouse(d=1):
    a=A(88,176);a.poly('rock',(10,174),(16,166),(72,166),(78,174),lo=0,base=2,hi=3)
    W=lambda y:round(15+(y-56)*9/110)
    for i,y in enumerate(range(56,166,22)):
        e=min(165,y+21);r='linen' if i%2==0 else 'clay';a.poly(r,(44-W(y),y),(44+W(y),y),(44+W(e),e),(44-W(e),e),o=INK if 0 else None,lo=1,base=3 if r=='linen' else 2,hi=4 if r=='linen' else 3)
        for k in range(3):a.ln(r,1,(36+k*7,y+6+k*4),(39+k*7,y+6+k*4))
    for y in range(56,166):a.px(44-W(y)-1,y,INK);a.px(44+W(y)+1,y,INK)
    a.ln(INK,0,(44-W(165),166),(44+W(165),166))
    def win(x,y):bx(a,x,y,x+10,y+14,'teak',2);a.box(x+3,y+3,x+7,y+12,'lagoon',lo=0,base=1,hi=2);a.ln('teak',2,(x+5,y+3),(x+5,y+12));a.ln('teak',2,(x+3,y+7),(x+7,y+7));bx(a,x-1,y+15,x+11,y+16,'linen',3)
    win(40,68);win(38,104)
    a.poly('teak',(33,165),(33,148),(37,142),(51,142),(55,148),(55,165),lo=0,base=2,hi=3)
    for x in(39,44,49):a.ln('teak',1,(x,144),(x,164))
    a.pts('gold',3,(52,155),(52,156));bx(a,28,166,60,169,'rock',3)
    bx(a,20,50,68,55,'slate',1);a.ln('slate',4,(20,42),(68,42))
    for x in range(20,69,6):a.ln('slate',2,(x,43),(x,49))
    a.box(29,24,59,49,'gold',lo=2,base=3,hi=4)
    for x in(36,44,52):a.box(x-1,24,x,49,'slate',o=None,lo=1,base=1)
    a.e(44,36,5,6,'linen',lo=3,base=4,hi=4);a.poly('clay',(23,23),(30,14),(40,8),(48,8),(58,14),(65,23),lo=0,base=2,hi=3);a.ln('clay',4,(30,16),(38,10));a.ln('clay',1,(26,20),(62,20));a.e(44,5,3,3,'gold',lo=2,base=3,hi=4)
    a.ln('slate',3,(44,1),(44,2))
    for x,k in((18,1),(24,2),(66,1),(71,3)):tuft(a,x,173,k)
    a.lim('fern',(30,165),(28,150),(31,138),w=1,flat=1,base=3)
    for x,y in((27,160),(30,154),(27,148),(31,142)):a.e(x,y,1,1,'bloom',o=P['fern'][0],lo=1,base=2,hi=3)
    return a.im
@g
def l_boat(d=1):
    a=A(72,88);bx(a,34,6,36,68,'teak',2)
    a.poly('linen',(32,12),(24,26),(14,42),(6,56),(32,58),lo=1,base=3,hi=4);a.ln('linen',2,(28,24),(28,56));a.ln('linen',2,(20,38),(20,56))
    Y=[(38,8),(48,20),(58,36),(66,54),(38,58)];a.poly('linen',*Y,lo=1,base=3,hi=4);m=a.mask('p',*Y).load()
    for y in range(8,59):
        if (y//8)%2==0:
            for x in range(38,68):
                if m[x,y]:a.px(x,y,P['clay'][3 if x<48 else 2 if x<58 else 1])
    a.poly('berry',(36,5),(48,1),(46,5),(48,8),(36,8),lo=1,base=2,hi=3)
    a.poly('teak',(2,64),(10,66),(60,66),(71,60),(66,76),(58,83),(16,83),(7,76),lo=0,base=2,hi=3);a.ln('gold',3,(5,67),(66,67));a.ln('teak',1,(8,73),(65,73));a.ln('teak',1,(12,78),(62,78));a.pts('linen',4,(58,70),(59,70),(60,71));a.pts(INK,0,(60,70))
    for x in(20,32,44):a.e(x,70,2,2,'rock',lo=1,base=2,hi=3)
    a.ln('lagoon',4,(8,85),(28,85));a.ln('lagoon',4,(36,86),(62,86));a.lim('teak',(35,60),(12,60),w=1,base=3);a.lim('teak',(36,60),(64,58),w=1,base=3);return a.im
@g
def l_temple(d=1):
    a=A(120,136)
    for i,(x,y,e) in enumerate(((4,112,134),(14,92,111),(24,73,91),(34,56,72))):
        stones(a,x,y,119-x,e,'rock',2,9,i);bx(a,x-2,y-2,121-x,y+1,'rock',3)
        for u in range(x+4,116-x,12):a.poly('jade',(u,y+6),(u+3,y+4),(u+6,y+6),(u+3,y+9),o=P['rock'][0],lo=1,base=2,hi=3) if i%2==0 else a.box(u,y+5,u+4,y+8,'rock',o=P['rock'][0],lo=2,base=4)
    a.poly('rock',(48,113),(50,56),(70,56),(72,113),lo=1,base=3,hi=4)
    for y in range(60,113,4):a.ln('rock',1,(49,y),(71,y))
    stones(a,42,28,78,55,'rock',2,8,7);a.poly('rock',(36,28),(44,16),(76,16),(84,28),lo=1,base=2,hi=4);bx(a,36,27,84,30,'rock',3);a.poly('rock',(50,15),(56,6),(64,6),(70,15),lo=1,base=2,hi=3);a.e(60,4,3,3,'gold',lo=2,base=3,hi=4)
    a.stamp(a.mask('p',(52,55),(52,39),(56,34),(64,34),(68,39),(68,55)),INK);a.pts('gold',3,(57,46),(63,46));a.poly('gold',(54,22),(60,18),(66,22),(60,27),lo=1,base=3,hi=4);a.pts(INK,0,(59,22),(60,22),(61,22),(60,23))
    a.stamp(a.mask('p',(50,134),(50,119),(55,114),(65,114),(70,119),(70,134)),INK);a.poly('gold',(47,134),(47,118),(54,111),(66,111),(73,118),(73,134),(70,134),(70,119),(65,114),(55,114),(50,119),(50,134),lo=1,base=2,hi=3)
    for x in(38,79):bx(a,x,122,x+3,134,'rock',3);fl(a,x+1,121)
    for x,y,h in((10,92,18),(30,73,26),(90,75,22),(104,112,14),(20,112,16),(78,56,14)):
        a.ln('fern',1,(x,y),(x+1,y+h))
        for v in range(0,h,4):a.e(x+(v//4%2)*2,y+v,1,1,'bloom',o=P['fern'][0],lo=1,base=2,hi=3)
    tuft(a,8,135,1);tuft(a,112,135,2);return a.im
def cave(vol):
    a=A(88,104);r='ember' if vol else 'rock';b=2;import random as R;q=R.Random(3)
    a.poly(r,(2,102),(3,74),(10,54),(20,40),(34,30),(54,29),(68,40),(78,54),(85,74),(86,102),lo=0,base=1,hi=2)
    for x,y,w,h in((10,92,8,8),(9,76,7,7),(15,62,8,7),(24,49,9,7),(38,39,9,7),(53,39,9,7),(66,49,8,7),(75,62,7,7),(79,76,7,8),(78,92,8,9),(20,82,5,6),(68,84,5,6),(31,57,6,5),(58,57,6,5),(22,70,5,6),(67,70,5,6),(45,50,7,5)):a.e(x,y,w,h,r,lo=0,base=2,hi=3);a.pts(r,4,(x-w+3,y-h+3),(x-w+4,y-h+2))
    a.stamp(a.mask('p',(26,102),(26,76),(32,66),(56,66),(62,76),(62,102)),INK)
    for x in(22,61):bx(a,x,66,x+5,102,'teak',1 if not vol else 0);
    bx(a,18,60,70,66,'teak',2 if not vol else 1)
    if vol:
        a.poly('clay',(27,102),(28,92),(34,86),(44,83),(54,86),(60,92),(61,102),o=None,lo=2,base=3,hi=3);a.poly('gold',(33,102),(36,94),(44,90),(52,94),(55,102),o=None,lo=2,base=3,hi=4)
        for q_ in(((12,70),(18,80),(14,90)),((74,56),(70,66),(76,78)),((46,31),(42,40),(47,47)),((30,46),(26,52))):
            for u,v in zip(q_,q_[1:]):a.ln('clay',3,u,v)
        a.ln('gold',3,(46,33),(43,39));a.ln('gold',3,(15,75),(17,79))
        a.poly('linen',(42,27),(39,23),(41,19),(37,16),(37,12),(41,9),(40,5),(44,2),(50,2),(53,5),(52,9),(56,11),(56,16),(52,19),(48,20),(48,24),(46,27),o=P['rock'][1],lo=0,base=1,hi=3)
        for x,y in((42,12),(48,6),(45,18),(52,14),(44,23)):a.pts('rock',2,(x,y),(x+1,y+1),(x+2,y+1),(x+3,y))
        a.pts('gold',3,(34,24),(54,22),(58,14),(34,12));a.poly('linen',(39,58),(49,58),(49,68),(44,71),(39,68),lo=1,base=2,hi=3);a.pts(INK,0,(42,63),(46,63),(42,64),(46,64),(43,68),(45,68))
    else:
        for k,(x,y) in enumerate(((8,60),(12,50),(19,42),(27,35),(36,29),(45,27),(54,29),(62,35),(70,42),(76,50),(80,60))):c1.bunch(a,x,y,c1.RAMPS['mid'],c1.LV['round'],k,1 if x<44 else 0)
        for x,y,h in((14,50,16),(28,40,12),(60,38,14),(76,52,20),(48,33,9)):
            a.ln('fern',1,(x,y),(x,y+h));
            for v in range(2,h,4):a.pts('bloom',3,(x-1,y+v),(x+1,y+v+1),(x+1,y+v))
        bx(a,43,67,45,72,'slate',1);a.box(41,73,47,80,'gold',lo=2,base=3,hi=4);a.poly('teak',(40,81),(48,81),(47,83),(41,83),lo=1)
        for x in(28,60):a.ln('teak',0,(x,92),(x,100))
        for y in(94,99):a.ln('slate',3,(32,y),(56,y))
        a.ln('slate',3,(36,88),(33,102));a.ln('slate',3,(52,88),(55,102));tuft(a,6,103,1);tuft(a,81,103,2)
    return a.im
@g
def l_cave(d=1):return cave(0)
@g
def l_volcano(d=1):return cave(1)
@g
def l_altar(d=1):
    a=A(88,88)
    for x,y,e in((3,74,86),(13,62,73),(23,50,61)):
        bx(a,x,y,87-x,e,'iris',2);a.ln('iris',4,(x+1,y),(86-x,y))
        for u in range(x+6,82-x,10):a.poly('iris',(u,y+6),(u+2,y+4),(u+4,y+6),(u+2,y+8),o=P['iris'][0],lo=0,base=0,hi=1);a.pts('jade',4,(u+2,y+6))
    a.poly('gold',(34,49),(36,40),(52,40),(54,49),lo=1,base=2,hi=3);a.poly('gold',(33,40),(30,33),(36,36),(52,36),(58,33),(55,40),lo=1,base=3,hi=4);a.e(44,24,12,12,'lagoon',lo=1,base=2,hi=4);a.e(44,24,7,7,'iris',o=None,lo=2,base=3,hi=4);a.poly('linen',(37,19),(41,15),(39,23),(36,26),o=None,flat=1,base=4);a.pts('linen',4,(49,29),(50,28),(44,24),(43,25),(45,25),(44,26),(44,22))
    for x in(12,74):bx(a,x-2,46,x+3,61 if 0 else 73,'iris',1);a.poly('jade',(x-3,45),(x,36),(x+1,36),(x+4,45),lo=1,base=3,hi=4)
    for x,y in((22,14),(66,12),(70,26),(18,28),(44,5)):a.pts('gold',4,(x,y),(x,y-1),(x,y+1),(x-1,y),(x+1,y))
    return a.im
@g
def l_windmill(d=1):return a2.mill()
import a2
def pil(k):
    a=A(40,70);h=[8,12,3,24][k];w=[10,12,10,12][k]
    bx(a,4,62,35,69,'rock',2);bx(a,20-w-1,57,20+w,62,'rock',3);stones(a,21-w,h+4,19+w,56,'rock',2,8,k+2)
    if k<2:bx(a,19-w,h,21+w,h+4,'rock',3);a.poly('gold',(17,h+10),(20,h+7),(23,h+10),(20,h+15),o=P['rock'][0],lo=1,base=2,hi=3)
    if k==2:bx(a,19-w,h,21+w,h+4,'rock',3);a.box(15,14,25,26,'rock',lo=1,base=3,hi=4);a.pts(INK,0,(17,18),(18,18),(22,18),(23,18),(19,23),(20,23),(21,23));a.pts('jade',4,(17,18),(23,18))
    if k==3:a.stamp(a.mask('p',(0,0),(39,0),(39,34),(30,26),(24,31),(16,25),(8,33),(0,28)),CL);[a.px(x,y,INK) for x in range(8,33) for y in range(24,36) if a.p[x,y][3] and y and not a.p[x,y-1][3]];a.poly('rock',(28,68),(30,61),(38,60),(39,68),lo=1,base=2,hi=4)
    for x,y,L in(((20-w+2,h+4,26),(18+w,h+8,14)) if k!=3 else ((13,34,20),(28,34,12))):
        a.ln('fern',1,(x,y),(x,y+L))
        for v in range(0,L,4):a.e(x+(v//4%2),y+v,1,1,'bloom',o=P['fern'][0],lo=1,base=2,hi=3)
    if k==1:a.pts('rose',3,(9,30),(10,31))
    tuft(a,6,69,(k%3)+1);tuft(a,34,69);return a.im
for k in range(4):G[f'pillar{k}']=lambda d=1,k=k:pil(k)
# ---- oil
def lattice(a,cx,top,bot,wt,wb,r='slate'):
    L=lambda y:cx-wt-round((wb-wt)*(y-top)/(bot-top));R=lambda y:2*cx-L(y);ys=[];y=bot;s=max(5,(bot-top)//7)
    while y>top+3:ys.append(y);y-=max(5,round(s*(.6+.6*(y-top)/(bot-top))))
    ys.append(top)
    for u,v in zip(ys,ys[1:]):a.ln(r,1,(L(u),u),(R(v),v));a.ln(r,2,(R(u),u),(L(v),v));a.lim(r,(L(v),v),(R(v),v),w=1,flat=1,base=2)
    a.lim(r,(L(bot),bot),(L(top),top),w=2,lo=2,base=3,hi=4);a.lim(r,(R(bot),bot),(R(top),top),w=2,lo=0,base=1,hi=2)
PU=0
def oilwell(k):
    a=A(108,126)
    a.poly('earth',(4,124),(8,114),(26,108),(80,108),(100,114),(104,124),lo=0,base=1,hi=2)
    if k==0:
        a.e(34,117,18,4,'slate',lo=0,base=0,hi=1);a.pts('iris',3,(26,116),(28,116),(40,118));a.pts('jade',2,(30,117),(44,117));bx(a,28,94,40,114,'rock',1);a.lim('rock',(34,94),(34,84),w=3,lo=0,base=1);a.lim('clay',(26,84),(42,84),w=2,lo=0,base=1);a.lim('teak',(64,114),(86,98),w=3,lo=0,base=1);a.lim('teak',(68,98),(90,113),w=2,lo=0,base=1);a.poly('ember',(74,116),(76,108),(88,107),(92,114),(90,118),lo=0,base=2)
        for x in(14,54,98):a.lim('reed',(x,120),(x+2,110),w=1,flat=1,base=1)
        a.lim('earth',(58,113),(56,98),(50,92),w=1);a.lim('earth',(57,104),(62,97),w=1);return a.im
    a.poly('fern',(4,116),(12,109),(30,106),(78,106),(96,109),(104,116),(100,121),(8,121),lo=1,base=2,hi=3)
    bx(a,12,110,94,120,'rock',2)
    for x in range(20,94,10):a.ln('rock',0,(x,111),(x,120))
    a.ln('rock',0,(13,115),(93,115))
    if k==1:
        bx(a,28,92,40,109,'slate',1);a.lim('slate',(34,92),(34,82),w=3);a.lim('clay',(26,82),(42,82),w=2,base=3)
        for x in(58,66,74):a.e(x,104,4,5,'river' if x!=66 else 'clay',lo=1,base=2,hi=3);a.ln('linen',3,(x-3,104),(x+3,104))
        bx(a,52,98,53,108,'teak',2) if 0 else None;bx(a,82,92,92,108,'teak',2)
    if k>=2:
        lattice(a,30,18,109,4,17);bx(a,22,14,38,18,'clay',2);bx(a,28,6,32,13,'slate',2);a.poly('berry',(33,6),(44,3),(42,7),(44,10),(33,10),lo=1,base=2,hi=3);bx(a,28,92,33,109,'gold',2);bx(a,10,106,50,110,'teak',2)
    if k==2:
        for x in(62,71,80):a.lim('slate',(x,108),(x+12,96),w=2,lo=1,base=2,hi=4)
        bx(a,60,102,92,109,'teak',2)
    if k>=3:
        t=PU/8*math.tau;up=round(5*math.sin(t));R=lambda x,y:(x,y+round(-up*(x-70)/24))
        a.lim('slate',(58,108),(68,72),w=3,lo=1,base=2,hi=4);a.lim('slate',(80,108),(70,72),w=3,lo=0,base=1,hi=2);a.ln('slate',1,(62,94),(76,94));a.poly('gold',R(46,66),R(92,76),R(92,82),R(46,72),lo=1,base=2,hi=4);a.e(70,74,3,3,'slate',lo=1,base=3,hi=4)
        a.poly('clay',*[(x,y+up) for x,y in((40,58),(48,58),(50,66),(48,78),(42,78),(39,70))],lo=0,base=2,hi=3);a.ln('slate',3,(44,79+up),(44,104));bx(a,40,102,48,109,'slate',1)
        a.e(92,96,8,8,'berry',lo=1,base=2,hi=3);cx,cy=92+round(5*math.cos(t)),96+round(5*math.sin(t));a.lim('slate',(90,80-up),(cx,cy),w=2,base=3);a.e(cx,cy,1,1,'gold',lo=2,base=3);a.e(92,96,1,1,'slate',lo=2,base=3,hi=4)
    if k==4:
        for x,h,w in((60,86,5),(98,58,5)):a.poly('linen',(x-w,109),(x-w,h+4),(x-2,h),(x+2,h),(x+w,h+4),(x+w,109),lo=1,base=2,hi=4);a.box(x-w,h+12,x+w,h+15,'jade',o=None,lo=1,base=2,hi=3);a.ln('linen',1,(x-w,h+24),(x+w,h+24));a.ln('slate',2,(x+2,h+17),(x+2,108))
        a.lim('gold',(98,108),(98,113),(60,113),w=2,base=3);a.lim('gold',(98,57),(98,48),(104,48),w=1,base=3);fl(a,104,47)
    for x,kk in((8,1),(100,2),(48,3)):tuft(a,x,123,kk)
    return a.im
def rigtower():
    a=A(108,178);bx(a,2,158,105,176,'slate',1)
    for x in range(4,104,8):a.poly('gold',(x,165),(x+4,161),(x+6,161),(x+2,165),o=None,flat=1,base=3)
    a.ln('slate',3,(3,159),(104,159));lattice(a,56,34,157,6,24,'clay');bx(a,44,28,68,34,'slate',2);bx(a,52,14,60,27,'clay',2);bx(a,55,3,57,13,'slate',3);a.e(56,3,2,2,'berry',lo=2,base=3,hi=4)
    a.ln('slate',4,(56,35),(56,96));bx(a,51,96,61,108,'gold',2);a.ln('slate',3,(56,109),(56,157));bx(a,34,122,78,125,'slate',2)
    for x in range(36,78,6):a.ln('gold',3,(x,115),(x,121))
    a.ln('gold',4,(35,115),(77,115))
    bx(a,6,130,30,157,'gold',2);a.box(9,135,27,145,'river',lo=1,base=2,hi=4);a.ln('gold',1,(18,135),(18,145));bx(a,4,127,32,130,'clay',2)
    a.poly('berry',(80,157),(80,140),(84,135),(98,135),(102,140),(102,157),lo=1,base=2,hi=3);a.ln('linen',4,(81,146),(101,146));a.ln('linen',4,(81,148),(101,148));a.lim('slate',(80,152),(72,152),(72,157),w=2,base=3)
    a.lim('gold',(91,134),(91,118),(98,112),w=1,base=3);return a.im
def rigvalve():
    a=A(40,34);bx(a,8,26,31,32,'slate',1);bx(a,16,18,23,26,'slate',2);a.lim('slate',(3,29),(8,29),w=4,lo=1,base=3);a.lim('slate',(32,29),(37,29),w=4,lo=0,base=2)
    a.e(20,10,9,8,'berry',lo=1,base=2,hi=3);m=a.mask('e',20,10,6,5);a.stamp(m,CL)
    for q in(((12,10),(28,10)),((20,3),(20,17)),((14,5),(26,15)),((26,5),(14,15))):a.ln('berry',2,*q)
    a.e(20,10,2,2,'gold',lo=2,base=3,hi=4);a.pts('gold',3,(10,28),(13,28),(26,28),(29,28));return a.im
OIL={**{f'oilwell_{k}':(lambda k=k:oilwell(k)) for k in range(5)},'rigtower':rigtower,'rigvalve':rigvalve}
MY='spring banyan chest harp bell eggs hive drum faces hot water path mirror cellar gate'.split();LM='statue board trishaw lighthouse boat temple cave volcano altar windmill pillar0 pillar1 pillar2 pillar3'.split()

STEPS=dict(spring=[1],banyan=[2,4],chest=[],harp=[1],bell=[2],eggs=[1],hive=[],drum=[1],faces=[1],hot=[],water=[2],path=[1],mirror=[1],cellar=[1,2],gate=[1,2,3,4,5,10])
def myst(i):  # {'0':found, '1':step.., 'd':done}
    global ST
    o={}
    for q in[0]+STEPS[i]:ST=q;o[str(q)]=G[i](0)
    ST=0;o['d']=G[i](1);return o
def pump(k,n):
    global PU
    PU=n;m=oilwell(k);PU=0;return m
def mill(ang):
    import a2,inspect
    src=inspect.getsource(a2.mill).replace('(28,118,208,298)','(%d,%d,%d,%d)'%tuple(28+ang+90*q for q in range(4)));g=dict(vars(a2));exec(src,g);return g['mill']()
if __name__=='__main__':
    S=Image.new('RGB',(10*150,16*150),(120,150,100));d=ImageDraw.Draw(S)
    for y,i in enumerate(MY):
        for x,(k,im) in enumerate(myst(i).items()):im=im.resize((144,144),0);S.paste(im,(x*150+(y%2)*0,y*150),im);d.text((x*150,y*150),i+k)
    S.save('n15.png')
    S=Image.new('RGB',(8*120+4*100,270),(120,150,100))
    for n in range(8):im=pump(4,n);S.paste(im,(n*120,0),im);im=pump(3,n);S.paste(im,(n*120,135),im)
    for n in range(4):im=mill(n*22.5);S.paste(im,(960+n*100,0),im)
    S.resize((S.width*3//2,405),0).save('n16.png')
