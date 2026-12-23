from kit import *
from a1 import show
def still(n=0):  # essence still
    a=A(24,40);busy=n
    a.box(3,33,14,36,'rock',lo=0,base=1,hi=2);a.pts(INK,0,*[(x,34) for x in range(6,12)],*[(x,35) for x in range(5,13)])
    for x,y,t in((7,34,3),(8,33,4),(8,34,4),(9,34,3),(10,33,3),(6,35,2),(7,35,4),(9,35,4),(11,35,2)):a.pts('gold' if t>2 else 'clay',t,(x,y))
    a.poly('gold',(2,31),(2,26),(5,21),(12,21),(15,26),(15,31),lo=0,base=1,hi=2);a.ln('gold',3,(4,25),(4,28));a.pts('gold',4,(5,24),(4,25))
    a.box(2,28,15,28,'gold',o=None,flat=1,base=0)
    a.box(6,16,11,20,'gold',lo=0,base=1,hi=2);a.e(8,14,4,2,'gold',lo=0,base=2,hi=3)
    a.lim('gold',(9,12),(12,8),(17,8),(19,12),(19,20),w=2,lo=0,base=1,hi=3)
    a.box(16,17,21,23,'slate',lo=1,base=2,hi=3)
    a.poly('rose',(16,35),(15,31),(17,29),(17,26),(20,26),(20,29),(22,31),(21,36),(17,36),lo=1,base=2,hi=3);a.box(17,26,20,28,'lagoon',o=None,lo=3,base=3,hi=4);a.pts('linen',4,(17,31),(17,32));a.pts('teak',2,(18,25),(19,25))
    if busy:a.pts('rose',4,(19,24));
    for x,y in((4,18),(3,17),(5,17),(4,16)):a.pts('rose',3,(x,y))
    a.pts('gold',4,(4,17));a.pts('lime',2,(3,19),(5,19))
    return a.im
def press(n=0):  # cordial press
    a=A(24,40);y=[14,16,18,16][n]
    for x in(2,19):a.box(x,8,x+2,36,'teak')
    a.box(1,6,22,9,'teak');a.box(10,3,13,y,'slate',lo=1,base=2,hi=3,flat=0)
    for k in range(4,y,2):a.pts('slate',1,(10,k),(11,k+1),(12,k+1),(13,k))
    a.lim('teak',(5,3+n%2),(18,3-n%2+1),w=2,base=3,hi=4);a.box(6,y,17,y+2,'earth',lo=1)
    for i,x in enumerate(range(5,19,2)):a.box(x,19,x+1,30,'reed' ,o=None,flat=1,base=3 if i%2 else 2)
    a.poly('gold',(5,y+3),(18,y+3),(18,20),(5,20),o=None,lo=1,base=2,hi=3) if y<16 else None
    for x in(4,19):a.ln(INK,0,(x,19),(x,30))
    a.ln(INK,0,(5,18),(18,18));a.box(4,21,19,21,'slate',o=None,flat=1,base=2);a.box(4,28,19,28,'slate',o=None,flat=1,base=2);a.pts('slate',4,(5,21),(6,21),(5,28),(6,28))
    a.box(3,31,20,33,'teak',lo=1);a.box(9,33,14,33,'gold',o=None,flat=1,base=2);a.pts('gold',3,(11,34),(11,35-(n%2)))
    a.box(8,35,15,37,'lagoon',lo=1,base=2,hi=3);a.pts('gold',3,*[(x,35) for x in range(9,15)])
    return a.im
def hive(n=0):
    a=A(24,40)
    for x in(4,17):a.box(x,33,x+2,37,'teak')
    a.box(3,25,20,32,'gold',lo=1,base=2,hi=3);a.box(3,17,20,24,'reed',lo=1,base=3,hi=4)
    for y in(28,20):a.ln('reed' if y<25 else 'gold',1,(5,y),(18,y))
    a.box(8,30,15,31,INK and 'earth',o=None,flat=1,base=0);a.box(6,32,17,33,'teak',base=3)
    a.poly('fern',(1,16),(4,11),(19,11),(22,16),lo=1,base=2,hi=3);a.ln('fern',4,(5,12),(17,12));a.pts('fern',1,(6,14),(7,15),(11,13),(12,14),(16,14),(17,15))
    a.box(9,21,14,23,'teak',o=None,flat=1,base=1);a.pts('gold',3,(10,21),(13,21),(10,22),(13,22),(11,22),(12,22))
    a.pts('gold',4,(9,31),(9,30));a.pts('gold',3,(10,31),(13,33),(13,34),(13,35));a.pts('gold',2,(14,33))
    for x,y in [((4,7),(19,5),(21,21)),((6,5),(20,8),(1,22)),((8,7),(18,4),(2,20)),((5,8),(17,6),(22,23))][n]:
        a.pts(INK,0,(x-1,y),(x+1,y));a.pts('gold',3,(x,y),(x+2 if x<20 else x,y));a.pts('linen',4,(x,y-1),(x+1,y-1))
    return a.im
def oven(n=1):
    a=A(24,40)
    a.poly('rock',(2,37),(2,32),(21,32),(21,37),lo=0,base=1,hi=3);
    for p in((6,34,6,37),(11,32,11,34),(16,34,16,37),(2,34,21,34)):a.ln('rock',0,p[:2],p[2:])
    a.box(14,6,18,16,'clay',lo=0,base=1,hi=2);a.box(13,5,19,6,'rock',lo=1,base=3,hi=4)
    a.poly('clay',(1,31),(1,24),(3,18),(7,14),(15,14),(20,18),(22,24),(22,31),lo=0,base=1,hi=2);a.ln('clay',3,(4,19),(7,16));a.pts('clay',3,(3,21),(3,22));a.ln('clay',4,(6,17),(8,15))
    for x,y in((17,20),(18,20),(19,24),(18,23),(5,22),(9,17),(10,17)):a.pts('clay',0,(x,y))
    m=a.mask('p',(6,31),(6,26),(8,23),(14,23),(17,26),(17,31));a.stamp(m,INK)
    a.ln('rock',3,(5,31),(5,26),(8,22),(14,22),(18,26),(18,31));a.ln('rock',1,(15,22),(18,26))
    F=[[(8,28),(10,26),(12,27),(14,26)],[(8,27),(10,28),(12,25),(15,28)],[(8,28),(10,25),(12,28),(14,27)],[(9,26),(11,28),(13,26),(15,27)]][n]
    for x,y in F:
        a.ln('clay',3,(x,y),(x,30));a.ln('gold',3,(x,y+2),(x,30))
    a.ln('gold',4,(8,30),(15,30));a.box(5,32,18,33,'teak',base=2);a.e(9,31,2,1,'sand',lo=1);a.e(14,31,2,1,'sand',lo=1);a.pts('sand',4,(9,30),(14,30))
    if n:a.pts('linen',2,(16,3-n%2),(17,2),(16,1))
    return a.im
def papaya():
    a=A(72,92)
    a.poly('stone',(31,88),(33,82),(34,60),(34,32),(39,32),(39,60),(40,82),(43,88),lo=1,base=2,hi=3)
    for i,y in enumerate(range(40,84,5)):a.pts('stone',0,(35,y),(36,y+1),(37,y));a.pts('stone',4,(34,y+2),(35,y+2))
    for x,y in((28,88),(45,87)):a.ln('leaf',1,(x,y),(x-1,y-3));a.ln('bloom',3,(x+1,y),(x+2,y-4))
    def leaf(cx,cy,f,back=0,sc=1.0):
        # hand shaped leaf: seven pointed fingers
        r='fern' if back else 'bloom';L=[(-90,11),(-45,11),(-135,11),(0,11),(180,11),(40,9),(140,9)]
        poly=[]
        for g in range(18):
            t=g*20;R=(11 if g%2==0 else 5)*sc;poly.append((cx+R*1.15*math.cos(math.radians(t)),cy+R*.8*math.sin(math.radians(t))))
        a.poly(r,*[(round(x),round(y)) for x,y in poly],o=P['leaf'][0],lo=1 if back else 0,base=2,hi=3)
        for g in range(0,18,2):
            t=math.radians(g*20);a.ln(r,4 if not back else 3,(cx,cy),(round(cx+7*sc*math.cos(t)),round(cy+5*sc*math.sin(t))))
    def st(x,y):a.lim('orchard',(36,33),((36+x)//2,min(y,30)-1),(x,y),w=1,flat=1,base=2,o=P['leaf'][0])
    for x,y in((21,16),(51,16),(36,11)):st(x,y);leaf(x,y,0,1)
    for x,y in((14,28),(58,28)):st(x,y);leaf(x,y,0,0)
    for x,y,r in((33,40,'lime'),(40,41,'lime'),(36,37,'lime'),(31,47,'gold'),(37,48,'gold'),(42,48,'lime'),(35,54,'clay')):
        a.poly(r,(x-3,y-1),(x-1,y-4),(x+1,y-4),(x+3,y-1),(x+3,y+2),(x,y+6),(x-3,y+2),lo=1,base=2 if r!='clay' else 3,hi=3 if r!='clay' else 4)
    for x,y in((20,38),(53,37)):st(x,y-2);leaf(x,y,0,0,.95)
    leaf(36,24,0,0,1.05)
    return a.im
def rambutan():
    import random;random.seed(5);a=A(72,92)
    a.poly('teak',(20,88),(28,84),(31,74),(30,56),(41,56),(41,74),(45,83),(53,88),(44,87),(38,89),(33,87),(27,89),lo=0,base=1,hi=2)
    a.ln('teak',3,(32,60),(33,74),(29,84));a.ln('teak',0,(38,62),(38,76),(43,85));a.ln('teak',3,(35,68),(35,80))
    for q in(((34,62),(22,46)),((38,62),(52,45)),((36,60),(36,40))):a.lim('teak',*q,w=3,lo=0,base=1,hi=2)
    S=[(36,14,13,8),(20,24,13,9),(53,23,13,9),(37,28,15,10),(13,40,11,9),(60,39,10,9),(27,44,13,9),(47,44,13,9),(37,50,10,6)]
    for x,y,rx,ry in S:  # ragged rim of hanging leaflets
        for g in range(0,360,24):
            t=math.radians(g+random.randint(-7,7));u=round(x+rx*math.cos(t));v=round(y+ry*math.sin(t));e=1 if math.cos(t)>0 else -1
            a.poly('fern',(u-e*3,v-1),(u,v-2),(u+e*3,v+1),(u+e*4,v+4),(u,v+2),o=P['fern'][0],lo=1,base=2 if v<34 else 1,hi=3)
    for x,y,rx,ry in S:
        m=a.mask('e',x,y,rx-1,ry-1);a.part(m,'fern',o=None,lo=0,base=1,hi=2)
    for x,y,rx,ry in S:
        for j in range(-ry+1,ry-1,3):
            for i in range(-rx+3+(j%2)*2,rx-2,5):
                if (i/rx)**2+(j/ry)**2>.8:continue
                t=3 if i+j*1.4<-3 else 2 if i+j<5 else 1;r='fern' if t<3 else 'bloom'
                u,v=x+i,y+j;g=1 if (i+j)%2 else -1
                a.ln(P['fern'][0],0,(u-2*g,v+2),(u+3*g,v+3))
                a.pts(r,t if r=='fern' else 1,(u-2*g,v),(u-g,v),(u,v),(u+g,v+1),(u-g,v+1),(u,v+1),(u+2*g,v+1),(u+2*g,v+2),(u+g,v+2),(u+3*g,v+2));a.pts('bloom',t,(u-g,v),(u,v))
    for cx,cy in((19,34),(33,20),(54,33),(38,40),(24,53),(50,54),(11,46)):
        a.ln('teak',1,(cx,cy-3),(cx,cy))
        for x,y in((cx-3,cy+2),(cx+3,cy+1),(cx,cy+5)):
            a.e(x,y,2,2,'berry',lo=1,base=2,hi=3)
            for i,j in((-3,-2),(3,-2),(-4,1),(4,1),(-2,4),(2,4)):a.pts('clay',3,(x+i,y+j))
            a.pts('gold',3,(x-1,y-1))
    for x,y in((22,87),(51,87)):a.ln('leaf',1,(x,y),(x-2,y-3));a.ln('bloom',3,(x,y),(x+2,y-4))
    return a.im
def jackfruit():
    import random;random.seed(8);a=A(72,92)
    a.poly('earth',(24,88),(29,85),(31,76),(31,40),(41,40),(41,76),(44,84),(50,88),(42,87),(37,89),(31,88),lo=0,base=2,hi=3)
    for y in range(48,84,6):a.ln('earth',1,(37,y),(39,y+3));a.ln('earth',4,(32,y+1),(32,y+3))
    a.lim('earth',(33,54),(22,44),w=3,lo=0,base=1,hi=2);a.lim('earth',(39,52),(50,42),w=3,lo=0,base=1,hi=2)
    S=[(20,40,11,7),(52,39,11,7),(36,41,13,7),(24,28,13,8),(48,28,13,8),(36,17,14,9)]
    def lf(x,y,e,t):  # thick shiny oval leaf, hanging
        r='leaf';o=P['leaf'][0];q=[(0,0),(e*3,-2),(e*6,0),(e*7,3),(e*4,4),(e*1,3)]
        a.poly(r,*[(x+i,y+j) for i,j in q],o=o,lo=max(0,t-1),base=t,hi=min(4,t+1));a.pts(r,min(4,t+1),(x+e*3,y),(x+e*4,y+1))
    for x,y,rx,ry in S:a.part(a.mask('e',x,y,rx,ry),'leaf',o=P['leaf'][0],flat=1,base=1)
    for x,y,rx,ry in S:
        sites=[]
        for j in range(ry,-ry-1,-4):
            for i in range(-rx,rx+1,6):
                if (i/rx)**2+(j/(ry+.5))**2<=1.12:sites.append((i+(j%8)//4*2,j))
        for i,j in sites:
            t=3 if i+j*1.5<-5 else 1 if i+j>8 else 2
            lf(x+i,y+j-2,1 if i>=0 else -1,t)
    def fruit(x,y,h):
        a.ln('earth',0,(x,y-h-3),(x,y-h))
        a.e(x,y,4,h,'orchard',lo=1,base=2,hi=3)
        for j in range(-h+1,h,2):
            for i in range(-3+(j%4)//2,4,3):a.pts('orchard',4 if i+j<-1 else 1,(x+i,y+j))
    fruit(29,60,6);fruit(43,57,5);fruit(36,69,7)
    a.ln('leaf',1,(25,87),(23,84));a.ln('bloom',3,(25,87),(27,83));a.ln('bloom',3,(47,87),(49,84))
    return a.im
def goat(n=0):
    a=A(48,40);q=[0,2,0,-2][n];v=n%2
    def leg(x,far,u):a.lim('stone' if far else 'linen',(x,25+v),(x+u,31),(x+u,35-(u>0)),w=3,lo=0 if far else 0,base=2 if far else 2,hi=3);a.box(x+u-1,35-(u>0),x+u+1,37-(u>0),'slate',o=None,flat=1,base=0)
    leg(17,1,-q);leg(30,1,q)
    a.poly('linen',(8,17+v),(6,12+v),(9,11+v),(12,15+v),lo=1)
    a.poly('linen',(10,17+v),(14,14+v),(28,14+v),(33,16+v),(35,21+v),(33,27+v),(27,29+v),(17,29+v),(11,26+v),lo=0,base=2,hi=3)
    a.poly('sand',(12,17+v),(16,15+v),(22,15+v),(23,20+v),(19,24+v),(13,22+v),o=None,lo=0,base=1,hi=2);a.poly('sand',(27,24+v),(31,22+v),(33,25+v),(29,28+v),o=None,lo=0,base=0,hi=1)
    leg(14,0,q);leg(29,0,-q)
    a.poly('linen',(29,20+v),(30,13+v),(34,9+v),(38,12+v),(37,20+v),(33,25+v),lo=1,base=2,hi=3)
    a.lim('rock',(35,7+v),(33,2+v),(28,1+v),(26,4+v),w=2,lo=1,base=3,hi=4);a.lim('rock',(38,7+v),(36,2+v),(32,2+v),w=1,lo=0,base=1,hi=2,flat=1)
    a.poly('linen',(33,8+v),(39,7+v),(44,12+v),(45,16+v),(41,18+v),(35,16+v),lo=1,base=2,hi=3);a.poly('sand',(33,8+v),(38,8+v),(40,11+v),(36,15+v),o=None,lo=0,base=1,hi=2)
    a.poly('sand',(34,10+v),(29,11+v),(28,14+v),(32,14+v),lo=0,base=1,hi=2)
    a.pts(INK,0,(38,11+v),(39,11+v),(40,11+v),(38,12+v),(40,12+v));a.pts('gold',3,(38,12+v),(39,12+v));a.pts(INK,0,(39,12+v));a.pts('rose',2,(45,15+v),(44,16+v));a.pts(INK,0,(42,17+v),(43,17+v))
    a.poly('rock',(39,19+v),(43,19+v),(41,25+v),lo=2,base=3,hi=4)
    a.ln('clay',2,(31,20+v),(37,21+v));a.e(35,24+v,1,1,'gold',lo=2,base=3,hi=4)
    return a.im
def duck(n=0):
    a=A(32,32);q=[0,2,0,-2][n];v=n%2
    for x,u in((13,q),(17,-q)):
        a.ln('gold',1,(x,24),(x+u,28));a.box(x+u-1,28-(u>0),x+u+2,29-(u>0),'gold',lo=1,base=2)
    a.poly('gold',(2,17+v),(3,14+v),(7,17+v),(19,16+v),(23,19+v),(22,24+v),(17,27),(9,27),(4,23+v),lo=1,base=3,hi=4)
    a.poly('gold',(8,19+v),(15,18+v),(18,21+v),(13,24+v),(9,23+v),o=P['gold'][1],lo=2,base=2,hi=3);a.ln('gold',1,(11,22+v),(14,22+v))
    a.poly('gold',(17,19+v),(17,10+v),(20,6+v),(25,7+v),(26,12+v),(23,15+v),(23,20+v),lo=1,base=3,hi=4)
    a.poly('clay',(26,10+v),(31,12+v),(30,14+v),(25,14+v),lo=2,base=3,hi=4);a.ln('clay',1,(26,13+v),(29,13+v))
    a.pts(INK,0,(22,10+v),(23,10+v),(22,11+v),(23,11+v),(22,9+v),(23,9+v));a.pts('linen',4,(22,9+v));a.pts('rose',3,(21,13+v),(22,13+v))
    a.pts('gold',4,(20,5+v),(21,4+v));a.pts(INK,0,(19,4+v),(20,4+v),(21,3+v),(22,4+v))
    return a.im
def mill():
    a=A(96,128);cx=44
    # stone tower
    a.poly('rock',(20,126),(22,118),(66,118),(68,126),lo=0,base=1,hi=3)
    for x in(28,38,48,58):a.ln('rock',0,(x,119),(x-1,125))
    a.poly('linen',(24,117),(32,52),(56,52),(64,117),lo=0,base=2,hi=3)
    for i,(x,y) in enumerate(((32,66),(48,62),(38,78),(54,82),(30,92),(33,108),(56,104),(36,60),(52,72))):a.ln('linen',1,(x,y),(x+4,y));a.ln('linen',1,(x+4,y),(x+4,y+2))
    for x,y,w in((25,113,8),(57,111,6),(28,88,4)):a.box(x,y,x+w,y+2,'rock',o=None,lo=1,base=3,hi=4);a.ln('rock',1,(x,y+3),(x+w,y+3))
    # ivy
    for x,y in((60,100),(61,96),(59,92),(60,88),(58,84),(62,106),(61,111),(57,97),(56,89)):a.e(x,y,2,1,'fern',o=P['fern'][0],lo=1,base=3,hi=4)
    # balcony
    a.box(26,86,62,88,'teak',lo=0,base=2,hi=3)
    for x in(28,36,44,52,60):a.box(x,79,x+1,85,'teak',base=2)
    a.box(27,78,61,79,'teak',lo=1,base=3,hi=4)
    # windows, door
    def win(x,y):
        a.box(x,y,x+8,y+10,'teak',lo=1,base=2);a.box(x+2,y+2,x+6,y+8,'river',o=None,lo=0,base=1,hi=3);a.ln('teak',3,(x+4,y+2),(x+4,y+8));a.ln('teak',3,(x+2,y+5),(x+6,y+5));a.pts('river',4,(x+2,y+3),(x+3,y+2))
    win(40,64)
    a.poly('teak',(36,117),(36,102),(39,97),(49,97),(52,102),(52,117),lo=0,base=2,hi=3)
    for x in(40,44,48):a.ln('teak',1,(x,99),(x,116))
    a.box(37,106,51,106,'slate',o=None,flat=1,base=2);a.pts('gold',3,(49,109),(49,110));a.box(33,118,55,121,'rock',lo=1,base=3,hi=4)
    for x in(26,59):
        a.box(x,113,x+6,117,'clay',lo=1);
        for u in(0,3,6):a.ln('bloom',2,(x+u,112),(x+u,109));a.pts(('gold','rose','gold')[u//3],3,(x+u,108),(x+u-1,109),(x+u+1,109))
    # cap: tiled
    a.poly('clay',(27,52),(29,42),(35,34),(44,30),(53,34),(59,42),(61,52),lo=0,base=2,hi=3)
    for y,x0,x1 in((36,36,52),(40,31,57),(44,29,59),(48,28,60)):
        for x in range(x0,x1,4):a.pts('clay',0,(x+(y//4%2)*2,y),(x+(y//4%2)*2+1,y+1),(x+(y//4%2)*2+2,y+1),(x+(y//4%2)*2+3,y))
    a.box(25,52,63,54,'teak',lo=0,base=2,hi=3);a.e(44,28,2,3,'gold',lo=1)
    # sails
    hx,hy=44,46
    for ang in(28,118,208,298):
        c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang));N=lambda r,t:(round(hx+c*r-s*t),round(hy+s*r+c*t))
        a.poly('linen',N(11,1),N(43,1),N(43,11),N(11,9),lo=1,base=2,hi=3)
        for r in(17,23,29,35,41):a.ln('teak',2,N(r,1),N(r,10))
        a.ln('teak',2,N(12,5),N(42,6));a.lim('teak',N(0,0),N(45,0),w=2,lo=1,base=2,hi=3)
        a.ln('clay',2,N(36,3),N(41,3));a.ln('clay',2,N(36,8),N(41,8))
    a.e(hx,hy,4,4,'teak',lo=0,base=2,hi=3);a.e(hx,hy,1,1,'gold',lo=2,base=3,hi=4)
    for x in(22,24,65,67):a.ln('bloom',2,(x,126),(x-1,123))
    return a.im
if __name__=='__main__':
    show([f(n) for n in(0,1) for f in(still,press,hive,oven)]+[],8,7,'m2.png')
    show([jackfruit(),rambutan(),mill()],3,6,'m3.png');show([goat(0),goat(1),duck(0),duck(1)],4,7,'m4.png')
