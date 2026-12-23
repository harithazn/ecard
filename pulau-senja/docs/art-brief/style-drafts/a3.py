import random
from kit import *
RAMP=[('fern',0),('fern',1),('fern',2),('lime',0),('fern',3),('lime',1),('bloom',3),('lime',3)]
JACK=[('fern',0),('leaf',1),('fern',2),('lime',0),('fern',3),('bloom',2),('bloom',3),('bloom',4)]
col=lambda R,t:P[R[max(0,min(7,t))][0]][R[max(0,min(7,t))][1]]
# one leaf as rows (offset, width), hanging from its stalk, tip away from the twig
LONG=[(0,2),(0,4),(1,4),(2,3),(3,3),(4,2),(5,1)]          # rambutan: slim, drooping
WIDE=[(0,3),(0,5),(1,5),(2,4),(4,2)]                 # jackfruit: broad, glossy
def leaf(a,x,y,e,t,R,S):
    n=len(S)
    for j,(o,w) in enumerate(S):
        for z in range(w):
            k=t
            if z==w-1 or j==n-1:k=0 if t<4 else 1          # dark under edge parts one leaf from the next
            elif j==0 or (z==0 and j<n//2):k=t+1            # lit rim
            elif z==w//2 and 1<j<n-1:k=t-1                  # rib
            a.px(x+e*(o+z),y+j,col(R,k))
        a.px(x+e*(o+w),y+j,col(R,0))
def bunch(a,x,y,R,S,rx,seed,bright):
    q=random.Random(seed)
    spots=[(-3,4,-1),(3,4,1),(-5,1,-1),(5,1,1),(0,3,1),(-3,-2,-1),(3,-2,1),(-1,-4,-1),(1,-4,1)]
    m=a.mask('p',(x-5,y+2),(x-4,y-2),(x,y-4),(x+4,y-2),(x+5,y+2),(x+1,y+5),(x-3,y+5));a.stamp(m,col(R,1))
    for i,(u,v,e) in enumerate(spots):
        u=round(u*rx);u+=q.choice((-1,0,0,1));v+=q.choice((-1,0,1))
        t=4+bright+(v<0)+(u<0)-(v>3)-(u>4)+q.choice((-1,0,0,1));leaf(a,x+u,y+v-2,e,max(1,min(6,t)),R,S)
def trunk(a,pts,limbs,r,roots):
    a.poly(r,*pts,lo=0,base=2,hi=3)
    for q in limbs:a.lim(r,*q[:-1],w=q[-1],lo=0,base=1,hi=3)
def bark(a,r,lines):
    for t,*q in lines:a.ln(r,t,*q)
def grass(a,*xs):
    for x in xs:
        for dx,h,t in((-2,3,1),(0,5,3),(2,3,2)):a.ln('bloom',t,(x,90),(x+dx,90-h))
def rambutan():
    a=A(72,92);r='earth'
    trunk(a,[(22,89),(29,85),(33,77),(33,66),(27,52),(30,50),(36,59),(43,48),(46,50),(40,64),(40,76),(44,84),(51,88),(43,87),(39,90),(35,87),(29,90)],
      [((31,56),(24,46),(14,42),3),((42,54),(50,43),(58,40),3),((36,56),(36,40),(31,26),3),((37,42),(45,28),2),((25,47),(21,34),2),((50,44),(53,30),2)],r,0)
    bark(a,r,[(0,(38,62),(38,72),(41,84)),(3,(34,62),(35,76),(31,86)),(4,(34,68),(34,76)),(1,(36,66),(35,78),(37,87)),(3,(40,79),(44,85)),(1,(32,81),(28,87))])
    B=[(36,9,1),(27,16,1),(46,15,0),(19,25,1),(36,21,1),(54,23,-1),(28,31,0),(45,30,-1),(14,37,0),(58,34,-1),(36,38,-1),(23,44,-1),(50,42,-1),(14,48,-1),(58,46,-1)]
    for k,(x,y,b) in enumerate(B):bunch(a,x,y,RAMP,LONG,1,k+3,b)
    def fr(cx,cy):
        a.ln('earth',1,(cx,cy-5),(cx,cy));a.ln('earth',1,(cx,cy-2),(cx-4,cy+1));a.ln('earth',1,(cx,cy-2),(cx+4,cy))
        for x,y in((cx+4,cy+2),(cx-4,cy+3),(cx,cy+6)):
            for i,j in((-3,-1),(3,-1),(-3,2),(3,1),(0,-3),(-1,3),(2,3)):a.pts('clay',4,(x+i,y+j))
            for i,j in((-2,-3),(2,-3)):a.pts('clay',3,(x+i,y+j))
            a.e(x,y,2,2,'berry',o=P['berry'][0],lo=1,base=2,hi=3);a.pts('gold',4,(x-1,y-1))
            for i,j in((-3,0),(3,2),(1,3)):a.pts('clay',4,(x+i,y+j))
    for q in((18,36),(37,29),(54,35),(27,49),(47,49)):fr(*q)
    grass(a,23,51);return a.im
def jackfruit():
    a=A(72,92);r='stone'
    trunk(a,[(21,89),(28,85),(31,77),(30,62),(30,44),(35,40),(40,44),(41,62),(41,77),(45,84),(52,88),(43,87),(38,90),(33,87),(27,90)],
      [((32,48),(25,39),(15,35),3),((39,47),(48,38),(57,34),3),((35,44),(35,28),(29,18),3),((36,30),(45,18),2)],r,0)
    bark(a,r,[(0,(37,46),(37,60)),(0,(38,66),(39,78),(43,85)),(4,(32,50),(32,62)),(4,(33,70),(32,79),(28,86)),(1,(35,72),(35,86)),(1,(34,52),(36,54)),(1,(33,64),(36,66))])
    B=[(35,9,1),(24,14,1),(47,13,0),(16,23,1),(33,19,1),(56,22,-1),(42,24,0),(25,29,0),(14,35,0),(52,32,-1),(36,32,-1),(58,37,-1),(25,40,-1),(47,40,-1)]
    for k,(x,y,b) in enumerate(B):bunch(a,x,y,JACK,WIDE,1,k+21,b)
    def fruit(x,y,rx,h):
        a.lim('earth',(x,y-h-4),(x,y-h),w=2,lo=0,base=1,hi=2)
        a.e(x,y,rx,h,'orchard',lo=0,base=2,hi=3)
        for j in range(-h+1,h):
            for i in range(-rx+1,rx):
                if (i+j*2)%4==0:a.pts('orchard',4 if i+j<0 else 1,(x+i,y+j))
    fruit(27,57,4,7);fruit(45,54,4,6);fruit(37,69,4,7)
    grass(a,24,49);return a.im
def goat(n=0):
    a=A(48,40);v=n%2;W='linen'
    # leg: thick thigh, thin shin, knee bend, split hoof
    def leg(hx,fx,lift,far,back):
        r='stone' if far else W;top=23+v;ky=30-(1 if lift else 0);kx=(hx+fx)//2+(-1 if back else 1);fy=35-lift
        a.poly(r,(hx-3,top),(hx+3,top),(kx+2,ky),(kx-1,ky),lo=0 if far else 1,base=1 if far else 2,hi=2 if far else 3)
        a.lim(r,(kx,ky),(fx,fy),w=2,lo=0 if far else 1,base=1 if far else 2,hi=2 if far else 3)
        a.box(fx-1,fy,fx+2,fy+2,'slate',lo=0,base=1,hi=2);a.pts(INK,0,(fx+1,fy+2))
    S=[((14,12,0),(29,31,0),(18,20,0),(33,32,0)),((14,9,0),(29,33,0),(18,22,2),(33,29,2)),((14,13,0),(29,30,0),(18,17,0),(33,34,0)),((14,17,2),(29,26,2),(18,14,0),(33,36,0))][n]
    leg(*S[2],1,1);leg(*S[3],1,0)
    a.poly(W,(9,17+v),(5,14+v),(6,10+v),(8,11+v),(12,14+v),lo=1)
    a.poly(W,(9,18+v),(12,14+v),(20,13+v),(29,14+v),(35,16+v),(36,22+v),(33,27+v),(27,26+v),(20,28+v),(13,26+v),(9,23+v),lo=0,base=2,hi=3)
    a.poly('sand',(11,17+v),(15,14+v),(23,14+v),(24,18+v),(21,20+v),(20,23+v),(14,23+v),(11,21+v),o=None,lo=0,base=1,hi=2)
    leg(*S[0],0,1);leg(*S[1],0,0)
    # belly fringe, chest
    for x in(18,21,24):a.pts(W,1,(x,27+v),(x,28+v));a.pts(INK,0,(x,29+v),(x+1,28+v))
    a.poly(W,(29,22+v),(30,15+v),(33,10+v),(39,11+v),(38,19+v),(35,25+v),(32,26+v),lo=1,base=2,hi=3)
    a.lim('rock',(35,7+v),(33,3+v),(28,2+v),(25,5+v),w=2,lo=0,base=2,hi=4)
    for q in((32,3+v),(29,2+v),(26,4+v)):a.pts('rock',0,q)
    a.poly('sand',(34,10+v),(29,10+v),(26,13+v),(29,15+v),(34,13+v),lo=0,base=1,hi=2);a.pts('rose',3,(29,13+v),(30,13+v))
    a.poly(W,(33,8+v),(38,7+v),(42,10+v),(45,14+v),(44,18+v),(39,18+v),(35,15+v),lo=1,base=2,hi=3)
    a.poly('sand',(33,8+v),(37,8+v),(39,10+v),(37,14+v),(35,13+v),o=None,lo=1,base=1,hi=2)
    a.pts(INK,0,(37,10+v),(38,10+v),(39,10+v),(40,11+v),(39,12+v),(38,12+v));a.pts('gold',3,(38,11+v));a.pts('gold',4,(37,11+v));a.pts(INK,0,(39,11+v))
    a.pts('rose',2,(44,14+v),(45,15+v));a.pts('rose',1,(44,15+v));a.pts(INK,0,(42,17+v),(43,16+v),(41,17+v))
    a.poly('rock',(39,20+v),(43,20+v),(42,23+v),(40,26+v),lo=2,base=3,hi=4)
    a.ln('clay',2,(31,19+v),(34,21+v),(38,21+v));a.e(35,23+v,1,1,'gold',lo=2,base=3,hi=4)
    return a.im
