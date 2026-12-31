from folk import *
CX=14
def body_front(g,c,y,prof,m='top',back=0):
    for j,(a,b) in enumerate(prof): g.span(CX+a,CX+b,y+j,m,'l','d')
def body_side(g,c,y,prof,m='top'):
    for j,(a,b) in enumerate(prof): g.span(CX+a,CX+b,y+j,m,'d','l')
MAN=[(-3,2),(-5,4),(-5,4),(-5,4),(-4,3),(-4,3),(-4,3),(-4,3),(-4,3)];MANS=[(-3,1),(-3,3),(-3,3),(-3,3),(-3,3),(-3,2),(-3,2),(-3,2),(-3,2)]
WOM=[(-2,1),(-4,3),(-4,3),(-4,3),(-3,2),(-3,2),(-3,2),(-4,3)];WOMS=[(-2,1),(-3,2),(-3,3),(-3,3),(-2,2),(-2,1),(-2,2),(-3,2)]
KID=[(-3,2),(-3,2),(-3,2),(-3,2),(-3,2)];KIDS=[(-2,1),(-3,2),(-3,2),(-3,2),(-3,2)]
BIG=[(-4,3),(-5,4),(-6,5),(-6,5),(-7,6),(-7,6),(-7,6),(-7,6),(-6,5),(-5,4)];BIGS=[(-3,1),(-4,3),(-4,4),(-4,5),(-4,6),(-4,6),(-4,6),(-4,6),(-4,5),(-4,4)]
WIDE=[(-3,2),(-4,3),(-5,4),(-5,4),(-5,4),(-5,4),(-5,4),(-5,4)];WIDES=[(-2,1),(-3,2),(-3,3),(-3,4),(-3,4),(-3,4),(-3,3),(-3,3)]
def sway(ph,d=1): return 0 if ph<0 else [0,1,1,0,0,-1,-1,0][ph%8]*d
# a long skirt: a bell whose hem follows the feet
def skirt(g,c,view,y0,y1,ph,m,top,hem,pattern=None):
    n=y1-y0
    for j in range(n+1):
        q=j/max(1,n);w=top+(hem-top)*q
        if view=='s':
            fr=STEP[ph][0] if ph>=0 else 0;bk=STEP[(ph+4)%8][0] if ph>=0 else 0;hi,lo=max(fr,bk,1),min(fr,bk,-1)
            a=int(np.floor(-w/2+min(0,lo+1)*q*.7+.5));b=int(np.floor(w/2-1+max(0,hi-1)*q*.7+.5));g.span(CX+a,CX+b,y0+j,m,'d','l')
            if j>1: g.p(CX+a+ (b-a)//2,y0+j,m,'d')
        else:
            s=int(round(sway(ph)*q));a=-int(round(w/2));b=int(round(w/2))-1;g.span(CX+a+s,CX+b+s,y0+j,m,'l','d')
            if j>n*.45: g.p(CX-3+s,y0+j,m,'d')
            if j>n*.25: g.p(CX+2+s,y0+j,m,'d')
            if j>n*.7: g.p(CX+s,y0+j,m,'d')
        if pattern: pattern(g,y0+j,j,view)
def feet_front(g,ph,w=3,gap=0,back=0,y=GND):
    for side in (0,1):
        f,l,k=STEP[ph if side==0 else (ph+4)%8] if ph>=0 else (0,0,0)
        if back: f=-f
        x0=CX-gap-w if side==0 else CX+gap;away=f<-2 or l>1
        if away: g.flat(x0,x0+w-1,y-1,'shoe','d')
        else: g.span(x0,x0+w-1,y,'shoe','l','d');g.flat(x0,x0+w-1,y-1,'shoe','d')
def feet_side(g,ph,y=GND):
    for near in (0,1):
        f,l,k=STEP[(ph if near else (ph+4)%8)] if ph>=0 else (0,0,0);x=CX-1+int(round(f*.8));t=('l','d','b') if near else ('d','x','d');lift=1 if l>1 else 0
        g.span(x-1,x+2,y-lift,'shoe',*t);g.span(x-1,x+1,y-1-lift,'shoe',*t)
H_={}
H_['me']=dict(f=(-2,[".....HiHHHd.....","...HiiHHiiHHHd..","..HiiHHiiHHHHHd.",".HiiHHiiHHHdHHd.",".HiHHiiHHHdHHHd.",".HiHdiHHHdHHHHd.",".HHdkHHHdkHHdHd.",".Hd..dHd..dk.dd.",".Hd..........dd.","..d..........d.."]),
 s=(-2,["....HHiHHd......","..HHiiHHiHHd....",".HHiiHHiiHHHHd..",".HiiHHiiHHHHHHd.",".HiHHiiHHHHdHHd.",".HHHiiHHHHdHHHd.",".HHHHHHHHdHHdkd.",".dHHHHHdHd.dk...","..HHHHHd........","..dHHHd.........","...dHd..........","....d..........."]),
 b=(-2,[".....HHiHHd.....","...HHiiHHiHHHd..","..HHiiHHiiHHHHd.",".HHiiHHiiHHHHHd.",".HHiHHiiHHHHHHd.",".HiiHHiHHHdHHHd.",".HiHHdHHHHdHHdd.",".HHHHdHHHdHHHdd.",".HHHdHHHHdHHHdd.",".dHHdHHdHHdHHdd.","..dHHdHdHHdHdd..","...ddHdddHddd...","....kddkddkk...."]))
H_['finn']=dict(f=(-3,["....H...H.......","..H.HHiHH.Hd....","..HHiHHiHHHdHd..",".HiHHiiHHiHHdd..","..HiiHHiHHHHHHd.","HHiHHiiHHdHHHdd.",".HiHdiHHHHdHHHd.",".HHdHHdHHdHHdHdd",".Hd..d..Hd.d.dd.",".d......d....d.."]),
 s=(-3,[".....H..H.......","..H.HHiHHHHd....",".HHiHHiiHHHHd...","HHiHHiiHHiHHHd..",".HiiHHiHHHHHHHd.","HHiHHiiHHHHHdHd.",".HHHHiHHHdHHHd..","HHHHHHHHdHHdHd..","dHHHHd..Hd.d....",".HHHd...........","..dd............"]),
 b=(-3,["....H...H.......","..H.HHiHH.Hd....","..HHiHHiHHHdHd..",".HiHHiiHHiHHdd..","..HiiHHiHHHHHHd.","HHiHHiiHHdHHHdd.",".HiHHiHHHHHHHHd.",".HHHHHdHHHdHHHdd",".HHdHHHHdHHHHdd.",".dHHHdHHHHdHHdd.","..HHdHHdHHdHHd..","...d.dHd.dHd...."]))
H_['joy']=dict(f=(-6,["......HiiHd.....",".....HijjiHd....",".....HHiiHHd....","......dddd......","....HHiiHHHd....","..HHijjiiHHHHd..","..HijjiiHHHHHd..",".HHiiiHdHHiHHHd.",".HiiHdk.kdHiHHd.",".HHd.......dHHd.",".Hd.........dHd."]),
 s=(-4,["Hii.............","HijiHHiiHHd.....","HHiHiijjiiHHd...","dHHdijjiiHHHHd..",".dddiiiiHHHHHHd.","..HiiHHHHHHHHHd.","..HHHHHHHHdddkd.","..HHHHHHdd......","..dHHHHd........","...dHHd.........","....dd.........."]),
 b=(-6,["......HiiHd.....",".....HijjiHd....",".....HHiiHHd....","......dddd......","....HHiiHHHd....","..HHijjiiHHHHd..","..HijjiiHHHHHd..",".HHiiiHHHHHHHHd.",".HiiHHHdHHHHHHd.",".HiHHHHdHHHHHdd.",".HHHHHdHHdHHHdd.",".dHHHHdHHdHHHdd.","..dHHdHHHHdHdd..","...ddHHddHddd...","....kddddddk...."]))
H_['benny']=dict(f=(-4,["....DNMMMNND....","...DNMJJMNNND...","...DNMMMNNNND...","...FFFFFFFFFf...","DNMMMMMMNNNNNNNd","DNMJJMMMMNNNNNNd".replace('d','D'),"xDDDDDDDDDDDDDDx".replace('x','.'),"..dd........dd..","..d..........d.."]),
 s=(-4,["....DNMMMNND....","...DNMJJMNNND...","...DNMMMNNNND...","...FFFFFFFFFf...","DNMMMMMMNNNNNNND","DNMJJMMMMNNNNNND",".DDDDDDDDDDDDDD.","...HHHHd........","...HHHd.........","....dd.........."]),
 b=(-4,["....DNMMMNND....","...DNMJJMNNND...","...DNMMMNNNND...","...FFFFFFFFFf...","DNMMMMMMNNNNNNND","DNMJJMMMMNNNNNND",".DDDDDDDDDDDDDD.","..HHHHHHHHHHHd..","..HHHHdHHdHHdd..","..dHHHdHHdHHdd..","...ddHHddHddd...","....kddddddk...."]))
H_['mei']=dict(f=(-2,[".....HHiHHd.....","...HHiiHHiHHHd..","..HHiiHHiiHHHHd.",".HHiiHHiiHHHHHd.",".HHiHHiiHHHHHHd.",".HiiHHiHHHdHHHd.",".HiHHdkHHd.dHHd.",".HHd...dd...dHd.",".Hd..........Hd.",".Hd..........dd.",".d............d."]),
 s=(-2,["....HHiHHd......","..HHiiHHiHHd....",".HHiiHHiiHHHHd..",".HiiHHiiHHHHHHd.",".HiHHiiHHHHdHHd.",".HHHiiHHHHdHHHd.",".HHHHHHHHdHHdk..",".dHHHHHHd.dd....","..dHHHHd........","...ddHd.........",".....Hd.........","......d........."]),
 b=(-2,[".....HHiHHd.....","...HHiiHHiHHHd..","..HHiiHHiiHHHHd.",".HHiiHHiiHHHHHd.",".HHiHHiiHHHHHHd.",".HHiHHHHHHHHHHd.",".HHHdHHHHHHdHdd.",".HHHHdHHHHdHHdd.",".dHHHHdHHdHHHdd.","..dHHHHddHHHdd..","...dHHHddHHdd...","....ddddddd.....","....kkssssks...."]))
H_['mayor']=dict(f=(-1,["....HHHHHHHd....","..HHHiiHHHiHHd..",".HHiiHHHiiHHHHd.",".HiiHHHdHHiHHHd.",".HHddkkkkkddHHd.",".Hd..........Hd.",".Hd..........Hd.",".dd..........dd.","..d..........d.."]),
 s=(-1,["...HHHHHHHd.....",".HHiiHHiiHHHd...",".HiiHHiiHHiHHHd.",".HiHHiiHHHHHHdd.",".HHHHHHHdddk....",".HHHHHHd........",".dHHHHd.........","..HHHHd.........","..dHHd..........","...dd..........."]),
 b=(-1,["....HHHHHHHd....","..HHHiiHHHiHHd..",".HHiiHHHiiHHHHd.",".HiiHHHiiHHHHHd.",".HHiHHHHHHHHHdd.",".HHHHdHHHdHHHdd.",".HHHHdHHHHdHHdd.",".dHHHHdHHdHHHdd.",".ddHHHdHHdHHddd.","..ddHHddHHHddd..","...kddddddddk..."]))
H_['lani']=dict(f=(-2,[".....HHiHHd.....","...HHiiHHiHHHd..","..HHiiHHiiHHHHd.",".HHiiHHiiHHHHHd.",".HiiHHiiHHdHHHd.",".HiHHiiHHdHHHHd.",".HiHHdHHd.dHHHd.",".HiHd.dd...dHHd.",".HiH........HHd.",".HHH........HHd.",".HiHd......dHHd.",".HiHd......dHHd.",".HHHHd....dHHHd."]),
 s=(-2,["....HHiHHd......","..HHiiHHiHHd....",".HHiiHHiiHHHHd..",".HiiHHiiHHHHHHd.","HHiHHiiHHHHdHHd.","HiiHHiHHHHdHHHd.","HiHHHiHHHdHHdk..","HiHHHHHHdHdd....","HiHHHHHHd.......","HHHHHdHHd.......","HiHHHdHHd.......","HiHHHdHd........","HiHHdHHd........"]),
 b=(-2,[".....HHiHHd.....","...HHiiHHiHHHd..","..HHiiHHiiHHHHd.",".HHiiHHiiHHHHHd.",".HiiHHiiHHHHHHd.",".HiHHiHHHHdHHHd.",".HiHHHdHHHdHHHd.",".HiHHHdHHHHdHHd.",".HiHHHdHHHHdHdd.",".HiHHdHHHHHdHdd.",".HiHHdHHHHdHHdd.",".HiHHdHHHHdHHdd.",".HHHHdHHHHdHHdd."]))
def hair(g,k,v,y0,dx=0):
    oy,rows=H_[k][v];g.grid(rows,CX-8+dx,y0+oy,K())
def hang(g,v,y,n,ph,m='hair',lag=1):
    # long hair below the chin, the tips swing late
    for j in range(n):
        q=j/max(1,n-1);s=int(round(sway((ph-lag)%8 if ph>=0 else -1)*q*1.3));e=1 if j>n-3 else 0
        if v=='b': g.span(CX-7+e+s,CX+6-e+s,y+j,m,'l','d');[g.p(CX+x+s,y+j,m,'d') for x in ((-1,3) if j%4<3 else (-3,1))];g.p(CX-5+s,y+j,m,'l')
        elif v=='s':
            b=-int(round(q*(1.6 if ph>=0 else 0)))+(s if ph>=0 else 0);g.span(CX-8+b+e,CX-2+b-e*2-(j>4),y+j,m,'l','d');g.p(CX-5+b,y+j,m,'d')
        else: g.span(CX-7+e+s,CX-5+s,y+j,m,'l','d');g.span(CX+4+s,CX+6-e+s,y+j,m,'b','d')
def scarf(g,v,y0,ph):
    k={'x':('scarf','x'),'d':('scarf','d'),'H':('scarf','b'),'i':('scarf','l'),'j':('scarf','h'),'g':('acc','b')}
    F=[".....HHiiHHd....","...HHijjjiHHHd..","..HHijjjiiHHHHd.",".HHiijjiiHHHHHd.",".HHiijiHHHHHHHd.",".HHiiHddddddHHd.",".HHid......dHHd.",".HHd........dHd.",".HHd........dHd.",".HHd........dHd.",".HHd........dHd.",".HHid......dHHd.",".HHiHd....dHHHd.",".HHHiHddddHHHHd.","..HiiHHHHHHHHd..",".HHiHHgHHHdHHHd.",".HiiHHHHHdHHHHd.","..HHHHHHdHHHHd..","....dHHHHHHd...."]
    S_=["....HHiiHHd.....","..HHijjjiiHHd...",".HHijjjiiHHHHd..",".HiijjiiHHHHHHd.","HHiijiHHHHHHHHd.","HHiiHHHHHHHddddd","HHiHHHHHHHd.....","HHiHHHHHHd......","HHHHHHHHHd......","HHHHHHHHHd......","dHHHHHHHHd......","dHHHHHHHHHd.....",".dHHHHHHHHHd....",".dHHdHHHHiHHd...","..HHHdHHiiHHd...",".HHHHHHHiHHgd...",".HHHHHHHHHHHd...","..dHHHHHHHHd....","....dHHHHd......"]
    B=[".....HHiiHHd....","...HHijjjiHHHd..","..HHijjjiiHHHHd.",".HHiijjiiHHHHHd.",".HHiijiHHHHHHHd.",".HHiiiHHHHHHHHd.",".HHiiHHHHHHHHHd.",".HHiiHHHHHHHHdd.",".HHiHHHHHHHHHdd.",".HHiHHHHHHHHHdd.",".HHHHHHHHHHHHdd.",".HHHHHHdHHHHHdd.",".HHHHHdHHdHHHdd.",".HHHHdHHHHdHHHd.",".HiHHHHHHHHHHHd.","HHiHHHHdHHHHHHdd",".HHHHHdHHdHHHHd.","..HHHdHHHHdHHd..","...ddHHHHHHdd...","......dHHd......"]
    g.grid({'f':F,'s':S_,'b':B}[v],CX-8,y0-2,k)
