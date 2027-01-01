# The crops that had to be drawn again. Same square dots as the others; each fruit is big enough to know it at a glance
import numpy as np,sys;from PIL import Image
from green import P,Q,ramp,PALG,PALJ,PALY,LIME,JADE,FC
from crops import KEY,RED,PUR,ORA,GOLD,WD,blade,bushy
SOIL=KEY(k='2e1a1c',m='5a3628',n='7c5040',N='9c6c50');BAM=ramp('5c4414','8c6c24','b8943c','d8bc5c','f0dc8c','fcf0b8','fffbe0')
MOUND=['...nNnnmn...','.nNnnmnnmnm.','nnmnmnnmnmmm','.kmmkmmkmmk.']
def mound(p,x,y,z=7): p.st(x,y,MOUND,SOIL,z)
def mir(r): return [q[::-1] for q in r]
def heart(p,x,y,r,pal,t=3,z=2,tilt=0.,vein=1,lon=1.25):   # a heart leaf hanging point down, dark along its lower edge
    c,s=np.cos(tilt),np.sin(tilt);R=int(r*1.6)+2
    def ok(i,j):
        u=i*c+j*s;v=-i*s+j*c
        if v<0: return ((abs(u)-r*.48)/(r*.56))**2+(v/(r*.62))**2<=1
        return v<=lon*r and abs(u)<=r*1.03*(1-(v/(lon*r))**1.5)
    for j in range(-R,R+1):
        for i in range(-R,R+1):
            if not ok(i,j): continue
            u=i*c+j*s;v=-i*s+j*c;q=t+(.9 if u<-.3 else -.6 if u>.3 else 0)-v/r*.5
            if vein and abs(u)<.55: q=t+1.9
            elif vein and r>4.4 and abs(((v+r*.5)-abs(u)*.75)%4-.6)<.55 and v>-r*.42: q+=1.1
            if not ok(i,j+1) or not ok(i+1,j): q=min(q-1.5,.9)
            elif not ok(i,j-1): q+=.7
            p.dot(x+i,y+j,pal[int(np.clip(round(q),0,6))],z)
def ball(p,x,y,k,z=4,r=2):
    p.st(x,y,(['.oo.','olbo','obdo','.oo.'],['.ooo.','olwbo','olbbo','obbdo','.ooo.'])[r-2],k,z)
STAR=['.w.','wyw','.w.'];WHT=KEY(w='ffffff',y='ffc42e')
# ---- chili: long curved pods with a cap and a shine, hanging clear of the leaves
CH=['....h.','...hg.','..ogho','.olbbo','.owbdo','olwbdo','olbbdo','olbbdo','olbbdo','.olbdo','.obbo.','..odo.','.odo..','.oo...','o.....']
GRN=KEY(o='2c5c14',d='4c8c1c',b='78b828',l='b4e050',w='ecffa8',g='1c6a34',h='4cb440')
CHR=KEY(o='5c0c18',d='b81420',b='f02c28',l='ff7c54',w='fff0d8',g='1c6a34',h='4cb440')
def chili(v):
    p=Q(28,32);x=14;p.stem(x-1,30,x-1,12,PALG,1,2);bushy(p,x,11,7.8,6.8,18,PALG,8+v*3,7.6,5)
    for i,(X,Y,f) in enumerate(([(5,19,0),(11,23,0),(18,22,1),(24,18,1),(9,11,0),(19,11,1)],[(4,18,0),(10,22,1),(17,23,0),(24,19,1),(12,11,1),(20,10,0)])[v]): p.st(X,Y,mir(CH) if f else CH,GRN if i==3-3*v else CHR,4+i*.1)
    for X,Y in ([(5,8),(15,4),(24,8)],[(6,7),(16,4),(25,13)])[v]: p.st(X,Y,STAR,WHT,6)
    return p.done(.75)
# ---- corn: one fat cob in front, kernels in rows, its green coat pulled open
COBC=ramp('8c5010','c47c18','e8a020','f8c434','ffdc5c','ffec94','fffbd8')
def cob(p,x,y,z=5):
    H=[1.6,2.6,3.3,3.9,4.3,4.5,4.5,4.5,4.5,4.4,4.2,3.8,3.2]
    for j,h in enumerate(H):
        for i in range(-5,6):
            if abs(i)>h: continue
            t=3.7-i*.36-(j%2)*1.25+((i+j//2)%2)*.55
            if abs(i)>h-1 and h>2: t=1.0 if i>0 else 2.2
            p.dot(x+i,y-6+j,COBC[int(np.clip(round(t),0,6))],z)
HUSK=ramp('2c6424','3c7c28','4e9430','68aa3c','88be50','a8d070','cce49c')
def corn(v):
    p=Q(30,46);x=15;p.stem(x-1,43,x-1,9,PALY,3,3)
    for a,y,L in ((2.7,38,13),(.44,36,13),(2.35,24,14),(.79,22,14),(2.1,15,11),(1.04,14,11)): blade(p,x+(np.cos(a)>0)*1,y,a+v*.05,L,PALG,3+(np.cos(a)<0)*.7,2.3,.8)
    cx,cy=x+(-2 if v else 2),27;cob(p,cx,cy);p.st(cx,cy-9,['.a.b.a.','..aba..','..bab..','...a...'],KEY(a='c8703c',b='8c4424'),6)
    for a,L,dx in ((2.05,13,-2),(1.09,13,2),(2.5,10,-1),(.64,10,1)): p.leaf(cx+dx,cy+11,a,L,5,HUSK,3.0+(np.cos(a)<0)*.8,6)
    p.leaf(cx,cy+11,1.57,7,5.4,HUSK,3.2,7)
    for a in (1.57,1.12,2.02,.72,2.42): blade(p,x,9,a,9,ramp('8c5c14','b07c1c','d4a030','ecc04c','f8dc78','fff0a8','fff8d0'),3,.45,.3,3)
    return p.done(.8)
# ---- carrot: an orange cone going down into the soil, fine feathery leaves going up
CAR=['...oooo...','.oolbbboo.','olwlbbbbdo','olwbbbdddo','oblbbbbbdo','.obbbddbo.','.oblbbbdo.','..obbbdo..','..olbddo..','...obdo...','...obdo...']
def feather(p,x,y,a,L,pal,z=2):
    for k in range(int(L*1.4)+1):
        u=k/(L*1.4);X=x+np.cos(a)*L*u;Y=y-np.sin(a)*L*u+abs(np.cos(a))*u*u*L*.16;p.dot(X,Y,pal[3],z)
        if u>.28 and k%2==0:
            m=(1-abs(u-.6)*1.5)*3.4
            for sg in (-1,1):
                for q in range(1,int(max(1,round(m)))+1): p.dot(X+sg*q*abs(np.sin(a))*.95+np.cos(a)*q*.4,Y-q*.75,pal[int(np.clip(4+(sg<0)*1+(q>1)*1-(k%4==0)*1,0,6))],z+.2)
    p.dot(X,Y-1,pal[6],z+.3)
def carrot(v):
    p=Q(30,36);x=15
    for i,(a,L) in enumerate(((.5,9),(2.64,9),(.9,12),(2.24,12),(1.25,14),(1.9,14),(1.57,15))): feather(p,x+(i%2*2-1)*.6,23,a+(v-.5)*.08,L,LIME if (i+v)%3==0 else PALG,1+i*.2)
    p.st(x,27,CAR,ORA,5);mound(p,x,33);return p.done(.8)
# ---- watermelon: round, with wavy dark bands and a shine
ML=ramp('2c7424','44982c','64b838','88d44c','b0ec6c','d8fc9c','f8ffe0');MD=ramp('06301c','0a4424','0e5a2c','187438','2c9044','48ac58','90dc90')
def melon(v):
    p=Q(32,27);x,y=16,16;r=7.6
    for i,(dx,dy,a,W) in enumerate(((-10,-6,2.6,6),(10,-7,.5,6),(-5,-10,1.9,5.6),(6,-10,1.2,5.6),(-12,4,3.3,5.2),(12,4,-.15,5.2))):
        p.stem(x,y,x+dx,y+dy,PALY,3,1);[p.leaf(x+dx*.8,y+dy*.8,a+q,6-abs(q)*1.4,W*.72,PALG if i%2 else JADE,3+(np.cos(a)<0)*.5-(q!=0)*.3,1) for q in (.9,-.9,0)]
    for j in range(-8,9):
        for i in range(-8,9):
            if i*i*.92+j*j*1.12>r*r+1.5: continue
            s=np.sqrt(max(.01,r*r+1.5-j*j*1.12));lo=np.arcsin(np.clip(i/s,-1,1));w=(j%4<2)*.16-.08;dark=np.cos((lo+w+.30*v-.12)*8.4)<-.30;t=3.4-(i*.7+j)/r*1.75;e=i*i*.92+j*j*1.12>(r-1)**2
            p.dot(x+i,y+j,(MD if dark else ML)[int(np.clip(round(t-(1.6 if e and i+j>0 else .4 if e else 0)),0,6))],4+np.sqrt(max(0,r*r-i*i-j*j))*.3)
    p.st(x-3,y-4,['.w','ww','w.'],KEY(w='f4ffe0'),9);p.st(x+1,y-9,['..ss','.ss.','ss..'],KEY(s='7c9c34'),9)
    for q in ((x+3,y-10),(x+4,y-11),(x+5,y-10),(x+5,y-9),(x+4,y-8)): p.dot(*q,PALY[4],9)
    p.st(x-11 if v else x+11,y-4,['.y.','yoy','.y.'],KEY(y='ffe45c',o='e89018'),9);mound(p,x,y+8,3);return p.done(.8)
# ---- cucumber: long, bumpy and dark, hanging from a bamboo frame under light leaves
CUK=KEY(o='06341c',d='1c7430',b='34a040',l='7cd458',w='dcf8a4',g='3c7410',h='84c81c',y='ffd42e',e='e89018',t='c4e884')
CUC=['...gg...','..ohhg..','.odbbdo.','odlbbbdo','olwbdbbo','olbbbbdo','olbbwbdo','olbdbbbo','olwbbbdo','olbbbwbo','olbbdbdo','olwbbbdo','olbbbbbo','olbdbwdo','odlbbbdo','.odbbdo.','.otttto.','..oyyo..','..yeey..']
def frame(p,x,top,bot,w=9):
    for q in (-w,w): p.stem(x+q,bot,x+q,top,BAM,3,2);[p.dot(x+q+i,y,BAM[1],.5) for y in range(top+5,bot,7) for i in (0,1)]
    p.stem(x-w-2,top+2,x+w+3,top+2,BAM,3,1);p.stem(x-w-2,top+3,x+w+3,top+3,BAM,1,1)
def cucumber(v):
    p=Q(28,44);x=13;frame(p,x,4,41,8);p.stem(x,41,x,8,PALY,3,2,bow=2)
    for i,(X,Y,r) in enumerate(((5,8,4.6),(13,5,4.8),(21,8,4.6),(9,13,4.4),(18,13,4.4),(3,15,3.6),(24,16,3.6))): heart(p,X,Y,r,(PALG,PALG,LIME)[(i+v)%3],2.7+(X<13)*.5,2+i*.05,(X-13)*-.02)
    for i,(X,Y) in enumerate(([(6,26),(18,30)],[(8,30),(20,26)])[v]): p.st(X,Y,mir(CUC) if i==1 else CUC,CUK,5+i*.1);heart(p,X+(1 if i else -1),Y-11,3.4,LIME,3,6)
    p.st(*((17,15),(9,15))[v],['.y.y.','yyeyy','.yey.','.y.y.'],CUK,7);return p.done(.8)
# ---- taro: big ears on purple stalks, a ringed root at the foot
PST=ramp('3c1440','5c2058','843478','ac5098','d07cb8','ecb0d8','ffe0f4')
def taro(v):
    p=Q(38,40);x=19;L=[(19,8,7.4,0),(8,13,6.6,.34),(30,14,6.6,-.34),(13,22,6.0,.2),(26,23,5.8,-.2)];L=[(38-X,Y,r,-t) for X,Y,r,t in L] if v else L
    for X,Y,r,t in L: p.stem(x+(X-x)*.12,36,X,Y-1,PST,3,2,bow=(X-x)*.12,z=1)
    for i,(X,Y,r,t) in enumerate(L): heart(p,X,Y,r,JADE if i in(1,4) else PALG,2.9+(X<19)*.4,3+i*.4,t)
    p.st(x,35,['..oooooo..','.olbbdbdo.','odddddddddo'[:10],'olblbbbddo','odddddddddo'[:10],'.obbbbddo.','..oooooo..'],KEY(o='3c2014',d='5c3820',b='8c5c34',l='c09060'),7);return p.done(.75)
# ---- cassava: hands of seven fingers on red stalks, long roots cut white
CRT=['..oooooooo...','oolbbbbbbooo.','owwolbbdbbbdo','oWwobbbbbdbdo','owwobdbbbbddo','.ooooooooooo.']
def hand(p,x,y,r,pal,t,z,a0=1.57):
    for q in (-2.3,2.3,-1.55,1.55,-.8,.8,0): a=a0+q;p.leaf(x,y,a,r*(1-.09*abs(q)),r*.34,pal,t+(np.cos(a)<0)*.7-(np.sin(a)<0)*.4,z+.05*(3-abs(q)),tip=.5)
    p.dot(x,y,ramp('e8584c')[0],z+3)
def cassava(v):
    p=Q(34,47);x=17;R=ramp('4c1c1c','6c2c28','94443c','bc6450','d88c74','f0b8a0','ffe0d0')
    p.stem(x-1,43,x-1,10,R,4,3);[p.dot(x-1+q,Y,R[1],1) for Y in range(16,42,4) for q in (0,1,2)]
    for i,(X,Y,r) in enumerate(((9,24,7.4),(25,25,7.4),(8,14,7.8),(26,15,7.8),(17,19,8.2),(13,9,7.8),(21,9,7.8))): p.stem(x,Y+4,X,Y,R,4,1,z=1);hand(p,X,Y,r,PALG if (i+v)%2 else JADE,2.7+(X<17)*.3,2+i*.5)
    k=KEY(o='3c2014',d='6c4428',b='9c6c40',l='cc9c68',w='fff8ec',W='ecdcc4');p.st(x+1,42,CRT if v else mir(CRT),k,8);return p.done(.75)
# ---- sweet potato: pink spindles pushing out of the soil under heart leaves
SPT=['.....oooo....','..ooolbbboo..','oollwlbbbbdoo','.oblbbdbbbddo','..oobbbbbddo.','....oooooo...'];SPK=KEY(o='541430',d='8c2850',b='c04468',l='ec7c90',w='ffd0cc')
def sweetp(v):
    p=Q(32,27);x=16;[p.stem(x,16,X,Y,PST,2,1) for X,Y in ((4,10),(28,11),(8,4),(25,5))]
    for i,(X,Y,r) in enumerate(((16,5,4.6),(8,5,4.4),(25,5,4.4),(4,12,4.2),(28,12,4.2),(12,11,4.6),(20,11,4.6))): heart(p,X,Y,r,PALG if (i+v)%3 else LIME,2.9+(X<16)*.4,2+i*.1,(X-16)*-.03)
    p.st(9,20,SPT,SPK,5);p.st(22,22,mir(SPT),SPK,6);p.st(17,24 if v else 18,SPT[1:5],SPK,4.5);p.st(*((20,4),(11,3))[v],['.p.p.','ppkpp','.pkp.','..p..'],KEY(p='dca4ec',k='8c3ca0'),7);return p.done(.8)
# ---- purple yam: a leafy pole and one knobbly root cut open, bright purple inside
YAM=['....ooooo......','..oolbbbbooo...','.olbbdbbooPPoo.','olbbbbboPqqqqPo','obbdbbbPqqQqqPo','obbbbboPqQQQqPo','obdbbbbPqqQqqPo','.obbbdboPqqqqPo','..oobbbooPPPoo.','....ooooooooo..'];YK=KEY(o='34201c',b='7c5844',d='5c3c30',l='ac8468',P='5c2090',q='9c4cd4',Q='d09cf8')
def yam(v):
    p=Q(32,46);x=16;p.stem(x-1,40,x-1,1,BAM,3,2);p.stem(x+3,38,x-3,6,PALY,3,1,bow=4,z=1)
    for i,(X,Y,r) in enumerate(((16,6,5),(9,10,5),(23,12,5),(15,15,5.4),(7,19,5),(25,21,5),(16,24,5.4),(8,29,4.8),(24,30,4.8))): heart(p,X,Y,r,JADE if (i+v)%2 else PALG,2.8+(X<16)*.4,2+i*.15,(X-16)*-.03)
    p.st(x+(v and 1),38,YAM if not v else mir(YAM),YK,8);return p.done(.75)
# ---- cherry tomato: strings of little shiny balls, red at the top and orange at the tip
def truss(p,x,y,sg,z=5):
    p.stem(x,y-3,x+sg*2,y+11,PALY,3,1,bow=sg*1.5,z=z);O=KEY(o='8c2c10',d='d45c18',b='f88c2c',l='ffcc6c');R_=KEY(o='7a1420',d='b8202c',b='ec3c38',l='ffa48c')
    for i,(dx,dy) in enumerate(((-2,0),(2,1),(-3,4),(2,5),(-1,8),(2,9),(0,12))): ball(p,x+sg*dx+1,y+dy,O if i>4 else R_,z+.2+i*.1)
def cherry(v):
    p=Q(30,42);x=15;p.stem(x-1,40,x-1,0,BAM,3,2);bushy(p,x,18,8.6,15,34,PALG,4+v*2,7,4.4);[p.stem(x-1,40-i,x,40-i,BAM,3,1,z=.2) for i in range(6)]
    for X,Y,s in ([(6,9,-1),(22,12,1),(9,24,-1),(22,26,1)],[(8,12,-1),(23,8,1),(7,26,-1),(20,23,1)])[v]: truss(p,X,Y,s)
    p.st(*((15,6),(13,5))[v],['.y.','yoy','.y.'],KEY(y='ffe45c',o='e89018'),8);return p.done(.7)
# ---- red amaranth: crimson hearts with green edges
CRI=ramp('4c0c30','781440','ac1c54','d8306c','f45888','ff90a8','ffd0d8')
CRD=ramp('38081c','5c0c2c','8c143c','b81c4c','e03464','f8688c','ffacc0')
def amar(v):
    p=Q(28,33);x=14;p.stem(x-1,31,x-1,8,CRD,3,2);R=np.random.default_rng(4+v);A=[]
    for i in range(17): q=np.sqrt((i+.5)/17);a=i*2.39996+v;A.append((x+np.cos(a)*7.4*q,15+np.sin(a)*10.5*q))
    for i,(X,Y) in enumerate(sorted(A,key=lambda k:k[1])):
        d=np.arctan2(-(Y-17),(X-x)*1.2+.01);d=d if np.hypot(X-x,Y-15)>1.6 else np.pi/2;d+=R.normal()*.16;t=2.7+(15-Y)/12-(X-x)/9*.6;L=9.2;X-=np.cos(d)*2;Y+=np.sin(d)*2;p.leaf(X,Y,d,L,7.6,PALG,t+.3,1+i*.05);p.leaf(X+np.cos(d)*.4,Y-np.sin(d)*.4,d,L-1,5.8,CRD,t+.1,3+i*.05)
    return p.done(.85)
# ---- malabar spinach: fat shiny leaves on red vines, strings of dark berries
def malabar(v):
    p=Q(32,42);x=15;frame(p,x,3,39);VN=ramp('4c0c30','78183c','a82c50','d04c68','ec8090','ffb8b8','ffe8e4');p.stem(x-4,39,x-6,6,VN,3,2,bow=4);p.stem(x+4,39,x+6,6,VN,3,2,bow=-4)
    for i,(X,Y,r) in enumerate(((6,7,4.8),(15,5,4.8),(24,7,4.8),(9,15,5),(20,14,5),(4,22,4.6),(15,22,5),(26,22,4.6),(9,30,4.8),(21,30,4.8))): heart(p,X,Y,r,JADE if (i+v)%2 else PALG,3.1+(X<15)*.3,2+i*.1,(X-15)*-.02,1,1.02);p.st(X-2,Y-2,['ww','w.'],KEY(w='c8f884'),4+i*.1)
    B_=KEY(o='1c0c34',d='34185c',b='542c8c',l='b48cec')
    for X,Y in ([(11,10),(27,14),(3,29),(18,27)],[(19,9),(4,14),(27,28),(12,27)])[v]:
        p.stem(X,Y-4,X,Y+7,VN,4,1,z=6)
        for i,(dx,dy) in enumerate(((-1,-2),(2,0),(-1,2),(2,4),(0,6))): p.st(X+dx,Y+dy,['.oo','obl','obo'][::1] if 0 else ['olo','obo','.o.'],B_,7+i*.1)
    return p.done(.7)
# ---- lotus root: a round leaf held up, a pink flower, and the root cut so its holes show
def parasol(p,x,y,rx,ry,pal,z):
    for j in range(-ry,ry+1):
        for i in range(-rx,rx+1):
            d=(i/rx)**2+(j/ry)**2
            if d>1.02: continue
            a=np.arctan2(j/ry,i/rx);t=3.1-i/rx*.7-j/ry*.9+(.9 if abs((a*1.43)%1-.5)<.12 and d>.06 else 0)+(1.2 if d<.05 else 0)-(1.3 if d>.76 and j>0 else 0)+(.7 if d>.76 and j<=0 else 0);p.dot(x+i,y+j,pal[int(np.clip(round(t),0,6))],z)
LRT=['.....oooo....oooo....','...oollbbo.oolbbboo..','..owWwlbbdoollbbbbdo.','.owhwhwobbdolbbbbbbdo','owwwwwwwobbdobbbbbbdo','owhwwwhwobbdobbbbbddo','.owwhwwobbdoobbbbddo.','..owwwobbdo.oobbddo..','...oooooo.....oooo...'];LK=KEY(o='6c4c34',d='b08860',b='dcb888',l='f4dcb4',w='fffaf0',W='ffffff',h='7c5844')
def lotus(v):
    p=Q(38,38);x=19;S_=PALJ
    p.stem(12,32,10+v,9,S_,3,2);p.stem(24,32,27,16,S_,3,2);p.stem(19,32,21,8,S_,3,1)
    parasol(p,10+v,9,9,5,JADE if v else PALG,3);parasol(p,28,18,8,4,PALG if v else JADE,3.5)
    pk=np.array([FC['pink'][q] for q in 'abccdd']+[[255,250,245]]);
    for an,L in ((2.8,8),(.34,8),(2.35,9),(.79,9),(1.95,10),(1.19,10),(1.57,11)): p.leaf(23,10,an,L,5,pk,3+(np.cos(an)<0)*.5-.3,5)
    p.st(23,8,['.y.','yyy'],KEY(y='ffd84c'),9);p.st(x-1,29,LRT if not v else mir(LRT),LK,8);return p.done(.75)
# ---- daikon: a fat white shoulder, green at the crown, going down into the soil
DAI=['...gggg...','.oggGggoo.','ogwGGwbbdo','olwwwbbbdo','olwwwbbddo','olwwbbbbdo','odlwbbdbdo','.olwwbbdo.','.olwbbdbo.','..owbbdo..','..olbddo..'];DK=KEY(o='747c9c',d='bcc4dc',b='e4e8f4',l='f4f8fc',w='ffffff',g='6cac4c',G='b4dc84')
def lobed(p,x,y,a,L,W,pal,t,z):
    for k in range(int(L*2)):
        u=k/(L*2);X=x+np.cos(a)*L*u;Y=y-np.sin(a)*L*u+abs(np.cos(a))*u*u*L*.35;h=W*np.sin(np.pi*min(1,u*.75+.2))**.8*(1.15 if int(u*L*.55)%2==0 else .55);nx,ny=np.sin(a),np.cos(a)
        for q in np.arange(-round(h),round(h)+1): p.dot(X+nx*q,Y+ny*q,pal[int(np.clip(round(t+u*.9+(1.0 if q*np.sign(np.cos(a)+.001)<0 else -.6)+(1.6 if q==0 else 0)),0,6))],z)
def daikon(v):
    p=Q(34,38);x=17
    for i,(a,L) in enumerate(((.35,10),(2.79,10),(.8,13),(2.34,13),(1.2,15),(1.94,15),(1.57,16))): lobed(p,x,23,a+(v-.5)*.06,L,2.3,JADE if (i+v)%2 else PALG,2.7+(np.cos(a)<0)*.5,1+i*.3)
    p.st(x,28,DAI,DK,6);mound(p,x,35,8);return p.done(.75)
# ---- mustard greens: an open fan of frilly leaves with white ribs
def frill(p,x,y,a,L,W,pal,t,z):   # a wide leaf: dark wavy rim, white rib
    for k in range(int(L*2.4)):
        u=k/(L*2.4);X=x+np.cos(a)*L*u;Y=y-np.sin(a)*L*u+abs(np.cos(a))*u*u*L*.22;w=W*.5*(np.sin(np.pi*.5*min(1,u/.62))**1.3 if u<.62 else np.sqrt(max(0,1-((u-.62)/.40)**2)));h=w+(.9 if int(u*L)%3==0 else 0);nx,ny=np.sin(a),np.cos(a)
        for q in np.arange(-round(h),round(h)+1):
            e=abs(q)>=round(h) and w>1.2;sd=q*np.sign(np.cos(a)+.001)<0;rib=abs(q)<=(1 if u<.30 else 0) and u<.52;mid=q==0 and .52<=u<.9
            c=ramp('f0fad0' if q<=0 else 'bcdc90')[0] if rib else pal[int(np.clip(round(t+(1.2 if mid else 0)+u*.9+(.8 if sd else -.6)-(2.2 if e else 0)+(.9 if not e and (abs(q)*2+k)%7==0 else 0)),0,6))];p.dot(X+nx*q,Y+ny*q,c,z+(.3 if rib else 0))
def mustard(v):
    p=Q(28,24);x=14
    for i,(a,L,W) in enumerate(((1.57,19,10),(2.2,16,8.5),(.94,16,8.5),(2.85,12,7),(.29,12,7),(1.9-v*.66,11,7.5))): frill(p,x,21,a,L,W,(LIME,PALG)[i in(1,2)],2.8 if i<5 else 3.6,1+i*.5)
    return p.done(.8)
# ---- shallot: three shiny bulbs and a fan of tube leaves
SHB=['....s...','...os...','..olbo..','.olbbdo.','olwbdbdo','olbbdbdo','oblbdbdo','obbbbddo','.oobddo.','...oo...'];SHK=KEY(o='4c1434',d='842850',b='b84470',l='ec88a4',w='ffdce0',s='c4a468')
def shallot(v):
    p=Q(32,36);x=16
    for i,(a,L) in enumerate(((.7,10),(2.44,10),(1.05,14),(2.09,14),(1.35,15),(1.79,15))):
        X0=x+np.cos(a)*5;pal=JADE if (i+v)%2 else PALG
        for k in range(int(L*1.6)): u=k/(L*1.6);X=X0+np.cos(a)*L*u;Y=25-np.sin(a)*L*u+abs(np.cos(a))*u**3*L*.7;p.dot(X,Y,pal[int(np.clip(round(4.2+u*1.4),0,6))],1+i*.2);p.dot(X+1,Y,pal[int(np.clip(round(3.2+u*1.2),0,6))],1+i*.2);u<.8 and p.dot(X+2,Y,pal[1],1+i*.2)
    p.st(9,27,SHB,SHK,5);p.st(23,27,SHB,SHK,5.2);p.st(16,29,SHB,SHK,6);mound(p,9,33,7);mound(p,23,33,7);mound(p,16,34,7.5);return p.done(.8)
# ---- the young ones
def seed(v): p=Q(16,8);p.st(8,4,['..nNnnnm..','.nNkkkknm.','nNkskskkmm','nnkkskskmm','.mmkkkkmm.','..kmmmmk..'],{**SOIL,**KEY(s='f4dc9c')},2);return p.done(.6)
def sprA(v):
    p=Q(18,16);x=9;mound(p,x,13,1);p.stem(x-1,12,x-1+v,6,PALY,4,2,z=2);p.leaf(x,7,2.75-v*.2,7,5,LIME,3.6,3,tip=.6);p.leaf(x,7,.4+v*.1,7,5,LIME,2.9,3,tip=.6);p.leaf(x,7,1.6,3.4,2.4,LIME,4.6,4);return p.done(.85)
def sprB(v):
    p=Q(24,25);x=12;mound(p,x,22,1);p.stem(x-1,21,x-1,8,PALY,3,2,z=2)
    for i,(a,y,L) in enumerate(((2.9,18,9),(.24,18,9),(2.5,13,9),(.64,13,9),(2.1,9,7),(1.04,9,7),(1.57,9,7))): p.leaf(x,y,a+(v-.5)*.1,L,5.6,PALG if i<4 else LIME,3+(np.cos(a)<0)*.6,3+i*.3)
    return p.done(.85)
def sprC(v):
    p=Q(28,32);x=14;mound(p,x,29,1);p.stem(x-1,28,x-1,8,PALG,1,2,z=2);bushy(p,x,13,8.6,9,20,PALG,3+v*2,7.6,5.2);[p.st(X,Y,['.w.w.','wwyww','.w.w.'],WHT,6) for X,Y in ([(8,10),(19,14),(13,19)],[(18,8),(9,15),(17,20)])[v]];return p.done(.85)
CR={'chili':chili,'corn':corn,'carrot':carrot,'melon':melon,'cucumber':cucumber,'taro':taro,'cassava':cassava,'sweetp':sweetp,'yam':yam,'cherry':cherry,'amar':amar,'malabar':malabar,'lotus':lotus,'daikon':daikon,'mustard':mustard,'shallot':shallot,'seed':seed,'sprA':sprA,'sprB':sprB,'sprC':sprC}
if __name__=='__main__':
    want=sys.argv[1:] or list(CR);im=Image.new('RGB',(2000,1300),(104,66,44));x=y=row=0
    for k in want:
        for v in (0,1):
            a,_=CR[k](v);a=Image.fromarray(a);a.save(f'f/d_{k}{v}.png');b=a.resize((a.width*3,a.height*3),0)
            if x+b.width>2000: x=0;y+=row+6;row=0
            im.paste(b,(x,y),b);x+=b.width+4;row=max(row,b.height)
    im.crop((0,0,2000,y+row+4)).save('../review/c1.png');print(y+row)
