from kit import *
def spider(k,n=0):
    a=A(32,32);g=k=='gem';body='plum' if g else 'iris';leg='plum' if g else 'slate';q=[0,1,0,-1][n]
    # far legs, then near ones: knee high, foot planted, ground shows between
    for e in(-1,1):
        for j,(kx,ky,fx,fy) in enumerate([(7,10,13,19),(9,13,14,25),(8,17,11,29),(5,20,6,30)]):
            u=q*(1 if j%2 else -1);cx=16
            a.lim(leg,(cx+e*3,20+j//2),(cx+e*kx,ky),(cx+e*fx-(e<0)*0,fy-max(0,u)),w=1,base=2 if not g else 1,flat=1);a.pts(leg,4,(cx+e*kx,ky))
    a.e(16,12+(n%2),7,6,body,lo=0 if not g else 1)
    y=12+(n%2)
    if g:
        a.poly('rose',(12,y),(16,y-5),(20,y),(16,y+4));a.pts('rose',4,(15,y-3),(14,y-2),(13,y-1),(14,y-1));a.pts('rose',1,(17,y+2),(18,y+1),(17,y+1))
    else:
        for z in((14,y-3),(18,y-3),(15,y-2),(17,y-2),(16,y-1),(16,y),(15,y+1),(17,y+1),(14,y+2),(18,y+2)):a.pts('iris',4,z)
        a.pts('slate',0,(20,y+3),(21,y+2),(12,y+4))
    a.e(16,21,5,4,body,lo=0 if not g else 1)
    r='gold' if g else 'clay'
    for x in(13,18):
        a.pts(INK,0,*[(x+i,20+j) for i in(-1,0,1,2) for j in(-1,0,1,2)]);a.pts(r,3,(x,20),(x+1,20),(x,21));a.pts('linen',4,(x,20))
    a.pts(r,3,(12,17),(15,17),(17,17),(20,17))
    a.pts('linen',3,(14,25),(14,26),(18,25),(18,26));a.pts(INK,0,(13,26),(15,26),(17,26),(19,26))
    return a.im
def shade(n=0):
    a=A(32,32);q=[0,1,0,-1][n];v=n%2;c=16
    for e in(-1,1):
        for j,(kx,ky,fx,fy) in enumerate([(6,5,9,26),(10,2,14,22),(12,8,15,29),(8,13,8,30)]):
            u=max(0,q*(1 if j%2 else -1))
            a.lim('slate',(c+e*2,17+v),(c+e*kx,ky+v),(c+e*fx,fy-u),w=1,flat=1,base=1);a.pts('iris',4,(c+e*kx,ky+v));a.pts('slate',3,(c+e*kx,ky+1+v))
    a.poly('slate',(16,8+v),(19,11+v),(19,15+v),(16,18+v),(13,15+v),(13,11+v),lo=0,base=0,hi=1);a.pts('iris',3,(16,10+v),(15,11+v),(17,11+v),(16,12+v),(16,14+v),(15,15+v),(17,15+v))
    a.e(16,20+v,4,3,'slate',lo=0,base=1,hi=2)
    a.pts('iris',4,(13,19+v),(14,19+v),(18,19+v),(19,19+v),(13,20+v),(19,20+v));a.pts('linen',4,(14,19+v),(18,19+v));a.pts('iris',3,(15,17+v),(17,17+v))
    a.pts('linen',3,(15,24+v),(17,24+v),(15,25+v),(17,25+v))
    return a.im
def skel(k,n=0):
    a=A(32,32);hot=k=='hot';b='ember' if hot else 'linen';lo=0 if hot else 1;q=[0,1,0,-1][n];v=n%2
    if hot:B=dict(lo=1,base=3,hi=4)
    else:B=dict(lo=0,base=2,hi=3)
    # legs
    for e in(-1,1):
        f=14+e*4+q*e;a.lim(b,(16+e*2,23),(16+e*3,26),(f+2 if e<0 else f+2,29-(q*e>0)),w=1,**B);a.lim(b,(f+1,29-(q*e>0)),(f+3,29-(q*e>0)),w=1,**B)
    a.box(13,22-v+1,19,23,b,**B)
    # ribs: spine + three pairs with dark gaps
    a.part(a.mask('p',(10,14+v),(22,14+v),(21,21),(11,21)),b,lo=0,hi=0,base=0)
    for y in(14,16,18,20):
        for x in range(11,22):a.px(x,y+v,INK)
    for i,(y,w) in enumerate(((15,5),(17,5),(19,4))):
        for x in range(16-w,17+w):a.px(x,y+v,P[b][4 if x<14 else 2 if x>18 else 3] if not hot else P[b][4 if x<15 else 3])
        for x in(16-w,16+w):a.px(x,y+v+1,P[b][3 if hot else 2])
    for y in range(14,23):a.px(16,y+v,P[b][4 if hot else 3])
    if hot:
        for x,y in((13,16),(14,18),(18,16),(18,18),(19,16),(13,18),(15,20),(17,20)):a.px(x,y+v,P['clay'][3 if (x+n)%2 else 4])
    # arms
    a.lim(b,(9,15+v),(7,19+v),(8,23+v-q),w=1,**B);a.lim(b,(23,15+v),(26,18+v),(27,14+v+q),w=1,**B)
    a.e(8,24+v-q,1,1,b,**B);a.e(27,13+v+q,1,1,b,**B)
    if hot:a.lim('slate',(27,16+v+q),(27,3+v+q),w=1,flat=1,base=3);a.pts('clay',4,(27,5+v+q),(27,8+v+q))
    else:
        a.lim('teak',(29,17+v+q),(26,6+v+q),w=1);a.lim('slate',(22,7+v+q),(26,5+v+q),(30,7+v+q),w=1,base=3)
    # skull
    a.e(16,8+v,6,5,b,**B);a.box(13,12+v,19,13+v,b,**B)
    y=8+v
    for x in(12,17):
        for i in range(3):
            for j in range(3):a.px(x+i,y+j,INK)
        a.px(x+1,y+1,P['clay' if hot else 'gold'][3])
    a.pts(INK,0,(16,y+3),(14,y+6),(16,y+6),(18,y+6),(14,y+5),(16,y+5),(18,y+5))
    if hot:a.ln(INK,0,(19,3+v),(20,5+v),(19,6+v));a.pts('clay',3,(20,4+v))
    else:
        a.poly('reed',(9,6+v),(10,3+v),(13,1+v),(19,1+v),(22,3+v),(23,6+v),lo=0);a.pts('gold',4,(16,3+v),(15,3+v),(16,2+v));a.pts('gold',3,(17,3+v),(16,4+v));a.pts('reed',4,(12,2+v),(11,3+v))
    return a.im
def bat(k,n=0):
    a=A(32,32);d=[0,-4,1,5][n];c=15
    if k=='ember':
        r='ember'
        for e in(-1,1):
            X=lambda u:16+e*u
            a.poly(r,(X(3),c-1),(X(7),c-6+d),(X(11),c-7+d),(X(15),c-2+d),(X(15),c+6+d//2),(X(12),c+3+d//2),(X(10),c+8+d//2),(X(7),c+4),(X(5),c+7),(X(2),c+4),lo=0,base=1,hi=2)
            for u,y in((9,c-1+d//2),(10,c-1+d//2),(9,c+d//2),(12,c+1+d//2),(6,c+1)):
                a.px(X(u),y,CL);
            for u,y in((8,c-1+d//2),(11,c+d//2),(9,c+1+d//2),(12,c+2+d//2),(13,c+1+d//2),(6,c+2),(5,c+1),(15,c+5+d//2),(10,c+7+d//2),(14,c+4+d//2)):a.pts('clay',3,(X(u),y))
            a.ln(r,3,(X(4),c-2),(X(7),c-5+d),(X(11),c-6+d))
        a.e(16,c+1,5,5,'clay',lo=1);eye=P['gold'][3]
        for e in(-1,1):a.poly('clay',(16+e*2,c-3),(16+e*5,c-8),(16+e*5,c-1),lo=1);a.pts('gold',3,(16+e*4,c-4))
    else:
        for e in(-1,1):
            X=lambda u:16+e*u
            a.poly('river',(X(3),c-1),(X(6),c-4+d),(X(9),c-8+d),(X(11),c-3+d),(X(15),c-6+d),(X(13),c+d//2),(X(15),c+6+d//2),(X(11),c+4+d//2),(X(10),c+10+d//2),(X(8),c+5),(X(6),c+8),(X(3),c+4),lo=0,base=2,hi=3)
            a.ln('lagoon',4,(X(4),c),(X(9),c-6+d));a.ln('lagoon',3,(X(5),c+1),(X(13),c-4+d));a.ln('lagoon',3,(X(5),c+3),(X(13),c+4+d//2))
            a.pts('lagoon',4,(X(9),c-7+d),(X(14),c-5+d),(X(14),c+5+d//2),(X(10),c+9+d//2),(X(10),c+8+d//2),(X(6),c+7))
        a.e(16,c+1,4,5,'lagoon',lo=1,base=2,hi=3);eye=P['gold'][3]
        for e in(-1,1):a.poly('lagoon',(16+e*1,c-3),(16+e*4,c-9),(16+e*4,c-2),lo=1,base=2,hi=4)
    for x in(13,18):
        a.pts(INK,0,*[(x+i,c+j) for i in(0,1) for j in(-1,0,1)]);a.px(x+(x<16),c,eye)
    a.pts(INK,0,(14,c+4),(15,c+4),(16,c+4),(17,c+4),(18,c+4));a.pts('linen',4,(14,c+5),(18,c+5))
    return a.im
def ghost(n=0):
    a=A(32,32);v=[0,-1,0,1][n]
    a.poly('jade',(9,12+v),(8,7+v),(10,4+v),(9,1+v),(13,2+v),(17,0+v),(22,2+v),(26,1+v),(25,5+v),(29,7+v),(25,9+v),(24,13+v),(21,16+v),(11,16+v),lo=0,base=1,hi=2)
    a.ln('jade',3,(11,3+v),(14,4+v));a.ln('jade',2,(19,2+v),(25,3+v));a.ln('jade',2,(23,6+v),(27,7+v))
    q=[0,1,0,-1][n]
    a.poly('lagoon',(12,17+v),(20,17+v),(21,22+v),(23,27+v),(20+q,30),(18,27+v),(15+q,30),(13,27+v),(9+q,29),(10,23+v),lo=1,base=3,hi=4)
    a.poly('lagoon',(20,18+v),(25,16+v),(29,12+v),(30,15+v),(28,20+v),(30,25+v),(26,23+v),(21,21+v),lo=2,base=3,hi=4)
    a.poly('lagoon',(12,18+v),(7,19+v),(3,23+v),(3,27+v),(7,24+v),(11,22+v),lo=2,base=3,hi=4)
    a.e(16,11+v,5,5,'lagoon',lo=2,base=4,hi=4)
    a.poly('jade',(11,10+v),(12,6+v),(16,5+v),(20,6+v),(21,10+v),(18,8+v),(15,7+v),(13,8+v),o=None,lo=1,base=1,hi=2)
    for x in(13,18):a.pts(INK,0,(x,11+v),(x+1,11+v),(x,12+v),(x+1,12+v));a.pts('sea',4,(x,13+v))
    a.pts('rose',2,(15,15+v),(16,15+v),(17,15+v))
    a.ln('gold',3,(13,18+v),(16,20+v),(19,18+v));a.pts('gold',4,(16,20+v));a.ln('jade',2,(12,23+v),(20,23+v))
    a.e(22,6+v,2,2,'rose');a.pts('gold',4,(22,6+v))
    return a.im
def fire(k,n=0):
    a=A(32,32);d=[0,1,-1,1][n]
    if k=='warm':
        a.poly('clay',(6,24),(5,18),(7,13),(9,16),(11,10-d),(13,5),(17+d,1),(17,7),(21,11),(23,8+d),(26,15),(27,21),(25,26),(21,29),(11,29),lo=1,base=2,hi=3)
        a.poly('gold',(9,24),(9,19),(12,16),(14,11+d),(18,8),(18,13),(22,17),(24,22),(21,27),(12,27),o=None,lo=2,base=2,hi=3)
        a.poly('gold',(11,24),(12,19),(16,14+d),(20,19),(21,23),(19,26),(13,26),o=None,lo=3,base=3,hi=4)
        E=((12,19),(18,19));m=[(14,24),(15,25),(16,25),(17,25),(18,24)]
        a.pts('clay',3,(4,10+d),(27,6-d),(28,7-d))
    else:
        a.poly('sea',(7,25),(6,17),(8,8+d),(10,14),(13,2),(15,9),(19,0+max(0,d)),(20,9),(24,5-d),(24,14),(27,19),(25,26),(20,30),(12,30),lo=0,base=2,hi=3)
        a.poly('river',(9,24),(9,17),(13,9+d),(15,13),(19,7),(20,14),(23,18),(23,25),(19,28),(13,28),o=None,lo=2,base=3,hi=4)
        a.poly('lagoon',(11,24),(11,18),(16,13),(21,18),(21,24),(16,28),o=None,lo=3,base=4,hi=4)
        E=((12,18),(18,18));m=[(14,25),(15,24),(16,24),(17,24),(18,25)]
        a.pts('river',4,(4,12+d),(28,9-d))
    for x,y in E:
        a.pts(INK,0,*[(x+i,y+j) for i in(0,1,2) for j in(0,1,2)]);a.pts('linen',4,(x,y))
    if k!='warm':a.ln(INK,0,(11,16),(14,18));a.ln(INK,0,(21,16),(18,18))
    a.pts(INK,0,*m)
    return a.im
def crab(n=0):
    a=A(32,32);v=n%2;q=[0,1,0,-1][n]
    for e in(-1,1):
        for j,(k,f) in enumerate(((11,13),(9,9),(6,5))):a.lim('clay',(16+e*6,23),(16+e*k,22+j),(16+e*f+(q if j%2 else -q),29),w=2,lo=0,base=1,hi=2)
    a.lim('clay',(8,22),(4,19+v),w=2,lo=0);a.lim('clay',(24,22),(27,17+v),w=3,lo=0)
    a.poly('rock',(5,22+v),(6,16+v),(10,11+v),(16,9+v),(22,11+v),(26,16+v),(27,22+v),lo=1,base=3,hi=4)
    a.ln('rock',1,(12,11+v),(14,15+v),(11,19+v));a.ln('rock',1,(20,11+v),(19,16+v),(22,19+v));a.ln('rock',1,(14,15+v),(19,16+v));a.pts('fern',4,(9,13+v),(10,12+v),(11,12+v),(9,14+v),(18,10+v),(19,11+v));a.pts('fern',3,(10,13+v),(20,12+v),(10,14+v))
    a.poly('clay',(6,22+v),(26,22+v),(23,26),(9,26),lo=0,base=2,hi=3)
    for x in(12,19):a.box(x,18+v,x+1,21+v,'clay',lo=1,flat=1);a.e(x,17+v,2,2,'linen',lo=3,base=4,hi=4);a.pts(INK,0,(x+1,17+v),(x+1,18+v),(x,17+v),(x,18+v))
    a.pts(INK,0,(14,24+v),(15,25),(16,25),(17,25),(18,24+v))
    a.poly('clay',(2,18+v),(1,13+v),(4,10+v),(4,14+v),(7,11+v),(7,17+v),(5,19+v),lo=1)
    a.poly('clay',(24,16+v),(22,9+v-q),(25,4+v-q),(28,3+v-q),(26,9+v),(30,6+v),(30,12+v),(28,17+v),lo=1);a.pts('clay',4,(24,8+v),(24,9+v),(25,6+v))
    return a.im
def show(L,cols,z,f):
    cw=max(i.width for i in L)*z+10;ch=max(i.height for i in L)*z+10;S=Image.new('RGBA',(cw*cols,-(-len(L)//cols)*ch),(120,112,118,255))
    for n,i in enumerate(L):S.alpha_composite(i.resize((i.width*z,i.height*z),0),(n%cols*cw+5,n//cols*ch+5))
    S.save(f)
if __name__=='__main__':show([f(n) for n in(0,1) for f in(shade,lambda n:spider('gem',n),lambda n:skel('cold',n),lambda n:skel('hot',n),lambda n:bat('ice',n),lambda n:bat('ember',n),ghost,lambda n:fire('warm',n),lambda n:fire('cold',n),crab)],10,5,'m1.png')
