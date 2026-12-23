from g0 import *
import random,zlib
def R(n):return V[n][1]
PAIR=dict(berry='linen',clay='jade',gold='sea',rose='gold',iris='gold',plum='jade',sea='clay',jade='rose',lime='clay',bloom='gold',fern='berry',leaf='gold',linen='jade',earth='gold',sand='berry',reed='sea',orchard='iris',lagoon='iris',river='gold',sky='rose',slate='jade',batik='sand',teak='jade',ember='clay')
def cap(n):r=PAIR[R(n)];return r
def jam(n):
    s=I();r=R(n);c=cap(n);k=1 if n in('eggplant','grapes','island_fig','mangosteen','blueberry','passion_fruit') else 0
    s.poly(r,(4,8),(19,8),(21,11),(21,20),(19,22),(4,22),(2,20),(2,11),lo=1-k,base=2-k,hi=3-k)
    s.rc(5,8,18,8,'lagoon',4);s.rc(4,9,19,9,r,3-k)
    s.poly(c,(4,3),(6,2),(17,2),(19,3),(20,5),(20,6),(3,6),(3,5),lo=1,base=2,hi=3)
    for x in range(4,20,3):s.pts(c,4 if c!='linen' else 4,(x,3),(x+1,4));s.pts(c,1,(x+1,5))
    for x in(3,6,9,12,15,18):s.pts(c,2,(x,7),(x+1,7));s.pts(INK,0,(x+2,7))
    s.ln('gold',3,(4,6),(19,6));s.pts('gold',1,(8,6),(14,6),(18,6));s.pts('gold',4,(5,6),(6,6))
    s.rc(6,10,17,20,INK,0);s.rc(7,10,16,20,'linen',4);s.rc(6,11,17,19,'linen',4);s.ln('linen',2,(7,20),(16,20));s.ln('linen',2,(17,12),(17,19))
    em(s,n,7,11);s.ln('lagoon',4,(3,11),(3,15));s.pts('lagoon',4,(3,17));s.ln(r,4,(4,10),(4,12))
    return s.im
def cordial(n):
    s=I();r=R(n);c=cap(n);k=1 if n in('eggplant','grapes','island_fig','mangosteen','blueberry','passion_fruit') else 0;v=zlib.crc32(n.encode())%3
    s.box(10,1,13,2,'teak',lo=1,base=2,hi=3);s.box(10,3,13,7,'lagoon',lo=2,base=3,hi=4)
    K=dict(lo=1-k,base=2-k,hi=3-k)
    if v==0:s.poly(r,(9,7),(14,7),(20,11),(20,21),(19,22),(4,22),(3,21),(3,11),**K)
    elif v==1:s.poly(r,(9,7),(14,7),(18,9),(20,12),(20,19),(18,22),(5,22),(3,19),(3,12),(5,9),**K)
    else:s.poly(r,(9,6),(14,6),(15,8),(20,17),(20,22),(3,22),(3,17),(8,8),**K)
    s.ln('lagoon',4,(9,8),(14,8));s.ln(r,4,(8,9),(14,9));s.ln(c,3,(9,5),(14,5));s.ln(c,1,(9,6),(14,6));s.pts(c,2,(15,6),(16,7));s.pts(c,3,(15,5),(17,8))
    s.rc(7,12,16,21,'linen',4);s.ln('linen',2,(7,21),(16,21));s.ln('linen',2,(16,12),(16,21));em(s,n,7,12)
    s.pts('lagoon',4,(5,13 if v<2 else 17),(5,14 if v<2 else 18),(4,15 if v<2 else 19),(4,16 if v<2 else 20));s.ln(r,4,(4,19 if v!=1 else 17),(4,20 if v!=1 else 18))
    return s.im
def pickle(n):
    s=I();k,r,l=V[n];b='lime' if r in('fern','bloom','lime','leaf','orchard') else 'reed'
    s.poly('lagoon',(5,6),(18,6),(20,9),(20,20),(18,22),(5,22),(3,20),(3,9),lo=2,base=3,hi=4);s.poly(b,(5,9),(18,9),(19,10),(19,20),(18,21),(5,21),(4,20),(4,10),o=None,lo=3,base=4,hi=4)
    s.ln('lagoon',4,(5,8),(18,8))
    q=random.Random(zlib.crc32(n.encode()))
    # real pieces standing in the brine
    S9=('long','pod','podb','chili','root','spike','shoot','corn')
    if k in('long','pod','podb'):
        for i,x in enumerate((5,8,11,14,17)):
            t=10+q.randint(0,2);s.ln(r,3,(x,t),(x,20));s.ln(r,1,(x+1,t+1),(x+1,20));s.pts(r,4,(x,t+1));s.pts(l,2,(x,t-1)) if i%2 else None;[s.pts(r,4,(x,v)) for v in range(t+3,20,3)]
    else:
        im=I(11);em(im,n,1,1);im.out()
        def put(x,y):
            for i in range(11):
                for j in range(11):
                    c=im.p[i,j]
                    if c[3] and 4<=x+i<=19 and 9<=y+j<=21:s.p[x+i,y+j]=c if c!=INK else P[r][0]
        for x,y in((13,8),(1,9),(12,14),(4,12)):put(x,y)
    s.ln('lagoon',4,(4,10),(4,16));s.pts('lagoon',4,(4,18),(5,9));s.ln(b,3,(19,11),(19,20))
    s.box(4,2,19,4,'slate',lo=2,base=3,hi=4);s.rc(4,5,19,5,'clay',2);s.rc(3,5,3,5,INK,0);s.rc(20,5,20,5,INK,0);s.ln('slate',1,(5,4),(19,4));s.box(9,0,14,1,'slate',lo=2,base=4,hi=4)
    s.rc(15,5,17,10,INK,0);s.pts('slate',4,(16,5),(16,6),(16,7),(16,8));s.pts('slate',2,(16,9))
    return s.im
def crisp(n):
    s=I();k,r,l=V[n];rr=r if r!='linen' else 'river';d=1 if n in('eggplant','purple_yam') else 0;c='gold' if r not in('gold','sand') else 'berry'
    s.poly(rr,(4,2),(19,2),(18,6),(19,12),(18,21),(5,21),(5,12),(4,6),lo=1-d,base=2-d,hi=3-d)
    for x in range(4,20,2):s.pts(INK,0,(x+1,1));s.pts(rr,4,(x,2));s.pts(rr,1,(x+1,2));s.px(x,1,CL if x%4 else INK)
    s.ln(rr,0,(4,4),(19,4));s.ln(rr,3,(4,3),(19,3))
    s.ln(rr,4,(6,6),(6,11));s.pts(rr,4,(7,5))
    s.poly(c,(8,6),(15,6),(18,9),(18,14),(15,17),(8,17),(5,14),(5,9),o=None,flat=1,base=3);s.poly('linen',(8,7),(15,7),(17,9),(17,14),(15,16),(8,16),(6,14),(6,9),o=None,flat=1,base=4);em(s,n,7,7)
    cr='reed' if r in('linen','fern','bloom','lime','leaf','sand','orchard') else r
    for x,y,t in((4,20,0),(18,19,0),(10,21,0),(15,21,1)):s.e(x,y,3,2,'sand' if r in('earth','reed','sand','gold') else r if r!='linen' else 'reed',lo=1,base=3,hi=4);s.pts(l if l in('gold','earth') else 'gold',4,(x,y),(x+1,y-1))
    return s.im
def ess(n):
    s=I();k,r,l=V[n];v=zlib.crc32(n.encode())%3
    s.box(9,5,14,8,'gold',lo=1,base=2,hi=4)
    if v==0:s.poly(r,(8,9),(15,9),(20,14),(20,19),(16,22),(7,22),(3,19),(3,14),lo=1,base=2,hi=3)
    elif v==1:s.poly(r,(6,9),(17,9),(19,11),(19,20),(17,22),(6,22),(4,20),(4,11),lo=1,base=2,hi=3)
    else:s.poly(r,(9,9),(14,9),(17,12),(21,20),(19,22),(4,22),(2,20),(6,12),lo=1,base=2,hi=3)
    s.ln('lagoon',4,(8,10),(15,10));s.ln('lagoon',3,(7,11),(16,11)) if v!=2 else s.ln('lagoon',3,(8,11),(15,11));s.pts('lagoon',4,(6,14),(5,15),(5,16),(6,13));s.ln(r,4,(9,20),(14,20));s.pts('linen',4,(10,14),(9,13),(9,14),(9,15),(8,14));s.pts(r,4,(14,17),(15,16),(13,15))
    # stopper is the flower itself
    im=I(11);em(im,n,1,1);im.out();j=7 if k in('spike','tulip','rose','bells') else 9
    for x in range(11):
        for y in range(11):
            c=im.p[x,y]
            if c[3] and y-2>=-2 and 0<=y-3 or c[3] and y<=0:s.px(x+6,max(0,y-3),c) if y-3>=0 else None
    return s.im
BL={'daisy':('.3.3.','34343','.3e3.','34342','.2.2.'),'star5':('..4..','44343','34e43','.343.','.2.2.'),'hibi':('.33..','344.3','.3e33','3343.','.2.2.'),'orch':('.343.','33433','34e43','.222.','..2..'),'lotus':('..4..','3.4.3','34343','33432','.222.'),'tulip':('3.3.3','34343','33432','.332.','..b..'),'spike':('..4..','.343.','.332.','.332.','..b..'),'rose':('.333.','34232','32432','33322','.222.'),'cluster':('.3.4.','34334','.4e43','33432','.2.2.'),'clove':('d..3.','.d.43','..e34','.b32.','b....'),'bells':('.cc..','c..c.','343c.','33343','e.e33')}
def garl(n):
    s=I();k,r,l=V[n];K=BL[k];q=(10.5,8.5)
    ring=[(round(11.5+8.2*math.cos(math.radians(a))),round(9+7*math.sin(math.radians(a)))) for a in range(0,360,6)]
    for x,y in ring:s.pts('fern',1,(x,y),(x+1,y+1));
    def blossom(x,y,ov=None,f=0):
        im=I(7)
        for j,row in enumerate(K):
            for i,c in enumerate(row[::-1] if f else row):
                if c!='.':im.pts(ov or r if c.isdigit() else l,int(c) if c.isdigit() else 'abcde'.index(c),(i+1,j+1))
        im.out()
        for i in range(7):
            for j in range(7):
                c=im.p[i,j]
                if c[3]:s.px(x+i-3,y+j-3,c if c!=INK else P[ov or r][0])
    for i,a in enumerate(range(0,360,40)):
        x=round(11.5+8*math.cos(math.radians(a+90)));y=round(9+6.4*math.sin(math.radians(a+90)));blossom(x,y,f=i%2)
        b=math.radians(a+110);u,v=round(11.5+10*math.cos(b)),round(9+8.4*math.sin(b));s.pts('bloom',3,(u,v));s.pts('fern',2,(u,min(23,v+1)))
    s.ln('gold',3,(11,17),(11,18));blossom(11,20)
    s.out()
    return s.im
PRO={}
def lot(ids):
    for i in ids:
        if i.startswith('pickled_'):PRO[i]=lambda n=i[8:]:pickle(n)
        else:
            for suf,f in(('_jam',jam),('_cordial',cordial),('_crisps',crisp),('_essence',ess),('_garland',garl)):
                if i.endswith(suf):PRO[i]=lambda n=i[:-len(suf)],f=f:f(n)
if __name__=='__main__':
    from sheet import grid,old,HV
    lot([o['id'] for o in HV if o['fam']=='item.artisan']);print(len(PRO))
    L=[(k,'',f()) for k,f in PRO.items()];o={a:d for a,b,c,d in old('item.artisan')}
    grid(L[:200],92,90,20,3,'i1.png');grid(L[200:],92,90,20,3,'i2.png')
