# three other ways to draw a head from the side. 1 turned a little to us, 2 the same with bigger eyes, 3 round cheek and dot eye
import folk,cast,people
from people import *
OLD=dict(hs=folk.head_side,hf=folk.head_front,fx=people.face_extra,hair=cast.hair,scarf=cast.scarf,tail=people.tail)
S=[0]
Q={}
Q['me']=(-2,[".....HHiHHd.....","...HHiiHHiHHHd..","..HHiiHHiiHHHHd.",".HHiiHHiiHHHHHd.",".HiHHiiHHHdHHHd.",".HHHiiHHHdHHHHd.",".HHHHiHHdHHdHkd.",".HHHHHdHHd....d.",".HHHHHd.......d.",".HHHHd..........","..dHHd..........","...dHd..........","....dd.........."])
Q['finn']=(-3,["....H...H.......","..H.HHiHH.Hd....","..HHiHHiHHHdHd..",".HiHHiiHHiHHHd..",".HHiiHHiHHHHHHd.","HHiHHiiHHdHHHHd.",".HHHiHHHdHHHdHd.","HHHHHHdHHdHHdHd.",".HHHHd.Hd.H...d.","HHHHd...........",".dHHd...........","..dHd...........","...dd..........."])
Q['joy']=(-6,["....HiiHd.......","...HijjiHd......","...HHiiHHd......","....ddddHHd.....","...HHiiHHiHHd...","..HHijjiiHHHHd..",".HHijjiiHHHHHHd.",".HHiiiHHdHHiHHd.",".HHiHHHdHHHHiHd.",".HHHHHdkkkdHHHd.",".HHHHd.....ddHd.",".HHHHd........d.",".HHHHd..........","..dHHd..........","...dHd..........","....dd.........."])
Q['benny']=(-4,["....DNMMMNND....","...DNMJJMNNND...","...DNMMMNNNND...","...FFFFFFFFFf...","DNMMMMMMNNNNNNND","DNMJJMMMMNNNNNND",".DDDDDDDDDDDDDD.",".HHHHd.......d..",".HHHHd..........",".HHHHd..........",".HHHHd..........","..dHHd..........","...ddd.........."])
Q['mei']=(-2,[".....HHiHHd.....","...HHiiHHiHHHd..","..HHiiHHiiHHHHd.",".HHiiHHiiHHHHHd.",".HiHHiiHHHHdHHd.",".HHHiiHHHHdHHHd.",".HHHHHHHHdHHdHd.",".HHHHHHkdHd...d.",".HHHHHd.......d.",".dHHHHd.......d.","..dHHHd.........","...dHHd.........",".....Hd.........",".....d.........."])
Q['mayor']=(-1,["....HHHHHHHd....","..HHHiiHHHiHHd..",".HHiiHHHiiHHHHd.",".HiiHHHiiHHHiHd.",".HHHHHHHddkkkHd.",".HHHHHdk......d.",".HHHHd..........",".HHHHd..........",".dHHHd..........","..dHHd..........","...dHd..........","....dd.........."])
Q['lani']=(-2,[".....HHiHHd.....","...HHiiHHiHHHd..","..HHiiHHiiHHHHd.",".HHiiHHiiHHHHHd.",".HiiHHiiHHdHHHd.",".HiHHiiHHdHHHHd.",".HiHHiHHd.dHHHd.",".HiHHHHd......d.",".HiHHHd.......d.",".HHHHHd.........",".HiHHHd.........",".HiHHHHd........",".HHHHHHd........"])
# the hijab: close to the face, in at the neck, then it falls over the shoulders
TOPR=[".....HiiHHH.....","...HHijjiHHHd...","..HHijjiiHHHHd..","..HiijiiHHHHHd.."]
RF=TOPR+["..HiHddddddHHd..","..HHd......dHd..","..Hd........dd..","..Hd........dd..","..Hd........dd..","..Hd........dd..","..Hd........dd..","..HHd......dHd..","...dHddddddHd...","....HiHHHHHd....","...HiiHHgdHHd...","..HiiHHHdHHHHd..","...dHHHdHHHdd...","......ddHHd....."]
RQ=TOPR+["..HiiHHdddddHd..","..HiHHd......d..","..HHHd.......d..","..HHHd.......d..","..HHHd.......d..","..HHHd.......d..","..HHHd.......d..","..dHHHd.....dd..","...dHHHddddHd...","....HiHHHHHd....","...HiiHHdHgHd...","..HiiHHdHHHHd...","...dHHHdHHHd....",".....ddHHd......"]
RB=TOPR+["..HiiHHHHHHHHd..","..HiiHHHHHHHHd..","..HiHHHHHHHHHd..","..HiHHHHHHHHHd..","..HHHHHHHHHHHd..","..HHHHHHHHHHHd..","..HHHHHHdHHHHd..","..HHHHHHdHHHdd..","...dHHHdHHHdd...","....HiHHdHHd....","...HiiHHHdHHd...","..HiiHHHHdHHHd..","...dHHHHHHHHd...",".....dHHHHd....."]
def head_q(g,c,cx,y0,blink=0):
    for j,(a,b) in enumerate([(-4,3),(-5,4),(-6,5),(-6,5),(-6,5),(-6,5),(-6,5),(-5,5),(-5,5),(-4,5),(-3,4),(-1,2)]): g.span(cx+a,cx+b,y0+j,'skin','d','b')
    big=S[0]==2;g.p(cx+3,y0+4,'skin','l');g.p(cx+2,y0+4,'skin','l')
    if blink: g.flat(cx,cx+1,y0+7,'skin','x');g.flat(cx+3,cx+4,y0+7,'skin','x')
    else:
        if big:
            g.flat(cx,cx+1,y0+5,'ink','x');g.flat(cx+3,cx+4,y0+5,'ink','x')
        g.p(cx,y0+6,'white','b');g.p(cx,y0+7,'white','b');g.p(cx+1,y0+6,'ink','x');g.p(cx+1,y0+7,'eye','b');g.p(cx+3,y0+6,'white','b');g.p(cx+3,y0+7,'white','b');g.p(cx+4,y0+6,'ink','x');g.p(cx+4,y0+7,'eye','b')
        if not big and c.get('brow'): g.flat(cx,cx+1,y0+c['brow'],'browm','d');g.flat(cx+3,cx+4,y0+c['brow'],'browm','d')
    g.p(cx-1,y0+8,'blush','b');g.p(cx,y0+8,'blush','b') if big else None;g.p(cx+5,y0+8,'blush','b')
    g.p(cx+3,y0+8,'nose','b')
    if c.get('nose',(0,0,0,0))[2]>1: g.p(cx+2,y0+8,'nose','b');g.p(cx+3,y0+8,'nose','d')
    if not c.get('nomouth'): g.flat(cx+2,cx+3,y0+10,'lip' if c.get('lip') else 'skin','b' if c.get('lip') else 'x');c.get('smile') and g.p(cx+1,y0+9,'skin','d' if c.get('lip') else 'x')
    g.flat(cx-1,cx+2,y0+11,'skin','d')
    if not c.get('noear'): g.p(cx-3,y0+7,'skin','b');g.p(cx-2,y0+7,'skin','d');g.p(cx-3,y0+8,'skin','d');g.p(cx-2,y0+8,'skin','b')
def head_round(g,c,cx,y0,blink=0):
    for j,(a,b) in enumerate([(-4,2),(-5,3),(-5,4),(-5,4),(-5,4),(-5,4),(-5,5),(-5,6),(-5,6),(-4,6),(-3,5),(-2,3)]): g.span(cx+a,cx+b,y0+j,'skin','d','b')
    if blink: g.flat(cx+2,cx+3,y0+7,'skin','x')
    else: [g.p(cx+3,y0+j,'ink','x') for j in (5,6,7)];g.p(cx+3,y0+5,'white','b')
    g.flat(cx+2,cx+3,y0+9,'blush','b');g.p(cx+3,y0+8,'skin','l')
    if not c.get('nomouth'): g.p(cx+5,y0+10,'skin','x')
    g.flat(cx-2,cx+3,y0+11,'skin','d')
    if not c.get('noear'): g.p(cx-1,y0+7,'skin','d');g.p(cx,y0+7,'skin','l');g.p(cx-1,y0+8,'skin','x');g.p(cx,y0+8,'skin','d')
def hs(g,c,cx,y0,blink=0): return OLD['hs'](g,c,cx,y0,blink) if S[0]==0 else head_round(g,c,cx,y0,blink) if S[0]==3 else head_q(g,c,cx,y0,blink)
def hf(g,c,cx,y0,blink=0):
    OLD['hf'](g,c,cx,y0,blink)
    if c.get('lip'):
        for x in (cx-2,cx+1): g.p(x,y0+9,'skin','d')
        g.flat(cx-1,cx,y0+10,'lip','b');g.p(cx-4,y0+8,'blush','b');g.p(cx+3,y0+8,'blush','b');g.p(cx-3,y0+9,'skin','b')
    if blink: return
    if S[0]==2:
        for e,wx in ((cx-3,cx-4),(cx+2,cx+3)): g.flat(min(e,wx),max(e,wx),y0+5,'ink','x')
        g.flat(cx-5,cx-4,y0+8,'blush','b');g.flat(cx+3,cx+4,y0+8,'blush','b')
    if S[0]==3:
        for e,wx in ((cx-3,cx-4),(cx+2,cx+3)):
            for j in (5,6,7): g.p(e,y0+j,'ink','x');g.p(wx,y0+j,'skin','b')
            g.p(e,y0+5,'white','b')
        g.flat(cx-5,cx-4,y0+9,'blush','b');g.flat(cx+3,cx+4,y0+9,'blush','b');g.p(cx-5,y0+8,'skin','b');g.p(cx+4,y0+8,'skin','b')
def hair(g,k,v,y0,dx=0):
    if v=='s' and S[0] in(1,2): oy,rows=Q[k];g.grid(rows,CX-8+dx,y0+oy,K())
    else: OLD['hair'](g,k,v,y0,dx)
def scarf(g,v,y0,ph):
    rows={'f':RF,'s':RQ,'b':RB}[v];n=len(rows);s=sway((ph-1)%8 if ph>=0 else -1);k={'x':('scarf','x'),'d':('scarf','d'),'H':('scarf','b'),'i':('scarf','l'),'j':('scarf','h'),'g':('pin','b')}
    g.grid(rows[:n-2],CX-8,y0-1,k);g.grid(rows[n-2:],CX-8+s,y0-1+n-2,k)
def fx(g,k,v,y0):
    if v!='s' or S[0] not in(1,2):
        return OLD['fx'](g,k,v,y0)
    p=lambda x,yy,m,t='b':g.p(CX+x,y0+yy,m,t)
    if k=='benny':
        for j,(a,b) in enumerate(((-4,-2),(-4,5),(-3,5),(-2,4),(0,3))):
            for x in range(a,b+1): p(x,8+j,'hair','d' if x<-1 or x==b else 'l' if j==2 and 0<x<3 else 'b')
        p(2,10,'skin','x');p(3,10,'skin','x')
    if k=='mayor':
        for x in range(1,5): p(x,9,'hair','b' if x<4 else 'd')
        p(0,8,'hair','d');p(5,8,'hair','d');p(2,10,'white','b');p(3,10,'white','b');p(1,10,'skin','x')
    if k=='joy': p(-3,9,'gold','b')
    if k=='lani':
        for x,j,t in ((-2,3,'b'),(-3,4,'b'),(-1,4,'b'),(-2,5,'d')): p(x,j,'flower',t)
        p(-2,4,'leg','b')
people.head_side=hs;people.head_front=hf;people.hair=hair;people.scarf=scarf;people.face_extra=fx
def styled(s,k,v,ph=-1,**o):
    S[0]=s;f=people.frame(k,v,ph,**o);S[0]=0;return f
if __name__=='__main__':
    z=5;ks=list(P);im=Image.new('RGB',(8*28*z*2//2+0,4*40*z),(124,182,88))
    im=Image.new('RGB',(16*24*z,4*39*z),(124,182,88))
    for r in range(4):
        for i,k in enumerate(ks):
            for j,(v,ph) in enumerate((('f',-1),('s',0))):
                f=styled(r,k,v,ph).crop((2,2,28,41)).resize((26*z,39*z),0);im.paste(f,((i*2+j)*24*z,r*39*z),f)
    im.save('turn.png');print(im.size)
