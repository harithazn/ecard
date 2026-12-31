# Crops in big square dots, like the people. Each plant has one clear shape, and what is ripe stands out in its own colour
import numpy as np,os,sys;from PIL import Image
from green import P,Q,ramp,PALG,PALJ,PALY,SAGE,LIME,JADE,FC,GR,frond,B1,B2,C
KEY=lambda **k:{a:ramp(b)[0] for a,b in k.items()}
RED=KEY(o='7a1420',d='b8202c',b='e83a38',l='ff7a5c',w='ffe8d0',g='1c6a34',h='4cb440');PUR=KEY(o='34164c',d='542478',b='7a38a8',l='a864d4',w='ecd0ff',g='1c6a34',h='58b848');ORA=KEY(o='8c3808',d='d46410',b='f8902c',l='ffc060',w='fff0c0',g='2c6a24',h='6cb83c')
GOLD=KEY(o='8c5010',d='d08c1c',b='f4bc34',l='ffe070',w='fff8c8',g='1c6a34',h='58b848');MEL=KEY(o='0c4424',d='14702c',b='34a03c',l='84d454',w='d8f8a0',g='1c6a34',h='58b848');BRN=KEY(o='3c1c14',d='5c3018',b='84481c',l='b46c2c',w='e0a04c')
WD=ramp('4c2c1c','6c4024','8c5830','ac7440','c8945c','e0b884','f0d8a8')
def blade(p,x,y,an,L,pal,t=3,w=1.4,drop=.5,z=1):   # a long leaf that arches over
    for k in range(int(L*2)):
        u=k/(L*2);X=x+np.cos(an)*L*u;Y=y-np.sin(an)*L*u+abs(np.cos(an))*u*u*L*drop;hw=w*np.sin(np.pi*min(1,u*.8+.2))**.6
        for q in np.arange(-round(hw),round(hw)+1): p.dot(X,Y+q,pal[int(np.clip(round(t+(1.2 if q<0 else -.9 if q>0 else .2)+u*.8),0,6))],z)
def bushy(p,x,y,rx,ry,n,pal,sd,L=6,W=4.2,t=2.6):   # leaves set evenly over a round shape, back rows first, all pointing out and down
    R=np.random.default_rng(sd);A=[]
    for i in range(n): q=np.sqrt((i+.5)/n);a=i*2.39996+sd;A.append((x+np.cos(a)*rx*q,y+np.sin(a)*ry*q))
    for X,Y in sorted(A,key=lambda v:v[1]):
        d=np.arctan2(-(Y-(y+ry*.15)),(X-x)*1.1+.01);d=d if np.hypot(X-x,Y-y)>1.6 else np.pi/2;p.leaf(X-np.cos(d)*2,Y+np.sin(d)*2,d+R.normal()*.18,L*(.9+.25*R.random()),W,pal,t+(y-Y)/ry*1.0-(X-x)/rx*.6,1)
CORN=['...oo...','..olbo..','.olbldo.','.oblbdo.','olblbbdo','oblblbdo','olblbbdo','oblblbdo','olblbbdo','.oblbdo.','..obdo..','...oo...'];TOM=['..hgh..','.ohbho.','oblbbdo','olwbbdo','obbbbdo','.obbdo.','..ooo..'];TOMS=['..g..','.obo.','olbdo','obbdo','.ooo.']
EGG=['.ghg.','ghhhg','obbdo','olbdo','olbdo','owbbdo'[:5],'olbbd','obbdo','.odo.'];CHI=['.g.','obo','olo','obo','obo','.do','.o.'];BER=['.hgh.','olbbo','owbdo','.obo.','..o..']
SUN=['....y.y.y....','..yyyyyyyyy..','.yyyffffyyye.','.yyfkkkkfyye.','yyfkmkmkkfyye','.yfkkmkmkfye.','yyfkmkmkkfyye','.yfkkmkmkfye.','.yyfkkkkfyee.','.yyyffffyyee.','..yyeyeeyee..','....e.e.e....'];SK=KEY(y='ffd42c',e='e8961c',f='b85c14',k='5c3018',m='8c5028',o='8c5010')
def corn(v):
    p=Q(28,42);x=14;p.stem(x-1,39,x-1,8,PALY,3,3)
    for a,y,L in ((2.75,35,13),(.4,33,13),(2.45,27,14),(.7,25,14),(2.2,18,12),(.95,16,12),(2.0,11,9),(1.15,10,9)): blade(p,x+(np.cos(a)>0)*1,y,a+v*.06,L,PALG,3+(np.cos(a)<0)*.7,2.1,.8)
    for dx,y in (((-5,24),(6,18)) if v%2 else ((6,24),(-5,18))): p.st(x+dx,y-1,CORN,GOLD,4);[p.leaf(x+dx+q,y+6,np.pi/2+q*.16,9,4,PALG,3.8-(q>0)*.8,5) for q in (-3,3)];p.st(x+dx,y-8,['.a.a.','.aab.','..ab.'],KEY(a='e8a054',b='b86c30'),5)
    for a in (1.57,1.15,2.0,.8,2.35): blade(p,x,9,a,8,ramp('8c5c14','b07c1c','d4a030','ecc04c','f8dc78','fff0a8','fff8d0'),3,.45,.35,3)
    return p.done(.9)
def sunf(v):
    p=Q(24,42);x=12;p.stem(x-1,39,x-1,14,PALY,2,2)
    for a,y in ((2.6,34),(.5,31),(2.5,26),(.6,23)): p.leaf(x,y,a+v*.08,10,7,PALG,3+(np.cos(a)<0)*.6,1)
    p.st(x+(v%2)*0,9+v%2,SUN,SK,4);return p.done(.75)
def tomato(v):
    p=Q(24,32);x=12;p.stem(x,30,x,1,WD,3,2);bushy(p,x,17,7.4,10,26,PALG,3+v,6.4,5);[p.st(X,Y,TOM,RED,4) for X,Y in ([(6,23),(16,20),(10,12)],[(8,20),(18,23),(14,11)])[v%2]];p.st(*((16,27),(6,14))[v%2],TOMS,{**RED,'d':ramp('78a828')[0],'b':ramp('a8cc3c')[0],'l':ramp('dcec7c')[0],'o':ramp('3c5c18')[0]},4);p.st(*((17,10),(9,28))[v%2],['.y.','yoy','.y.'],KEY(y='ffe45c',o='e89018'),5)
    return p.done(.9)
def eggp(v):
    p=Q(26,30);x=13;p.stem(x-1,28,x-1,10,PALG,1,3);bushy(p,x,12,8.6,7.6,19,JADE,5+v,8,6);[p.st(X,Y,EGG,PUR,4) for X,Y in ([(6,20),(19,19),(13,23)],[(8,23),(18,22),(13,16)])[v%2]];p.st(*((16,7),(8,9))[v%2],['.f.f.','fffff','.fyf.','fffff','.f.f.'],KEY(f='c08cf0',y='ffe45c'),5);return p.done(.9)
def chili(v):
    p=Q(24,28);x=12;p.stem(x-1,26,x-1,10,PALG,1,2);bushy(p,x,12,8,8,30,PALG,8+v,5.4,3.8)
    for i,(X,Y) in enumerate(([(5,18),(10,22),(15,20),(19,16),(12,13),(18,24),(7,10)],[(6,21),(11,17),(16,23),(19,18),(5,13),(14,12),(20,10)])[v%2]): p.st(X,Y,CHI,RED if i%5!=4 else {**MEL,'b':ramp('9cd84c')[0]},4)
    return p.done(.9)
def straw(v):
    p=Q(26,20);x=13
    for a,L in ((1.57,10),(2.25,11),(.9,11),(2.75,12),(.38,12),(1.57,4),(2.6,6),(.55,6)):
        X,Y=x+np.cos(a)*L*.78,15-np.sin(a)*L*.62;[p.leaf(X-np.cos(a+q)*1.4,Y+np.sin(a+q)*1.4,a+q,5.4,4.8,PALG,3.1+(np.cos(a)<0)*.6-(q!=0)*.3-(L<8)*.3,1) for q in (1.0,-1.0,0)]
    for X,Y in ([(5,14),(12,15),(20,14)],[(8,15),(16,15),(22,12)])[v%2]: p.st(X,Y,BER,RED,4)
    p.st(*((16,9),(9,9))[v%2],['.w.w.','wwyww','.w.w.'],KEY(w='ffffff',y='ffc42e'),5);return p.done(.9)
def cabb(v):
    p=Q(24,20);x=12;pal=ramp('1c5c34','2c8040','4ca84c','78c85c','a8e07c','d0f4a4','f0ffd0')
    for a,L in ((2.95,11),(.19,11),(2.45,11),(.7,11),(1.95,10),(1.2,10),(3.5,9),(-.36,9)): p.leaf(x,13,a,L,8.5,JADE if v%2==0 else PALG,2.8+(np.cos(a)<0)*.7,1)
    p.st(x,11,['....oooo....','..oobbbboo..','.obllbblbbo.','obllbllbbbdo','oblbllbblbdo','obblbbbllbdo','obbbllblbddo','.obblbbbddo.','..oodddddo..','....oooo....'],dict(zip('odbl',[pal[0],pal[3],pal[4],pal[6]])),4);return p.done(.8)
def pine(v):
    p=Q(28,32);x=14
    for a,L in ((2.35,15),(.79,15),(2.0,12),(1.14,12),(2.7,15),(.44,15),(3.02,14),(.12,14)): p.leaf(x,27,a,L,4.6,JADE,3+(np.cos(a)<0)*.8,1,fold=.10*np.sign(np.cos(a)),tip=.25)
    k=GOLD|KEY(o='8c4c10',d='dc8c1c',b='f8bc30');p.st(x,17,['...oooo...','..odbldo..','.odblblbo.','oblbdbdbdo','olbdlbdbbo','obdlbdbdbo','olblbdbdbo','obdbdbdbdo','olbdbdbdbo','.obdbdbdo.','..odbdbo..','...oooo...'],k,4)
    for a,L in ((.45,7),(2.7,7),(.85,9),(2.3,9),(1.2,10),(1.95,10),(1.57,10)): p.leaf(x,12,a,L,3.2,PALG,3.4+(np.cos(a)<0)*.6,5,tip=.3)
    return p.done(.9)
def vines(p,x,y,sd,pal=PALG,W=6.4):
    for i,(dx,dy,a) in enumerate(((-7,-3,2.5),(7,-4,.6),(0,-7,1.7),(-9,3,3.0),(9,3,.1))): p.stem(x,y,x+dx,y+dy,PALY,3,1);p.leaf(x+dx*.8,y+dy*.8,a,7,W,pal,3+(np.cos(a)<0)*.5,1)
MELN=['....oooooo....','..oobdbbdboo..','.oblbdbbbdbdo.','oblbbdbbbdbbdo','olwbdbbldbbdbo','obbbdbbbdbbbdo','obdbbdbbdbbddo','.obdbdbbdbddo.','..ooddbddddo..','....oooooo....'];PUMP=['.....oggo.....','....oohhoo....','..oobbdbbdoo..','.oblbdbbbdbdo.','oblbbdbbbdbbdo','olwbdbbbbbdbdo','olbbdbbbbbdbdo','obbbdbbbbbdbdo','obbbbdbbbdbddo','.obbbdbbbdddo.','..ooooooooooo.'[:14]]
def melon(v): p=Q(28,22);vines(p,14,14,v,JADE);p.st(14+(v%2)*2-1,14,MELN,MEL,4);p.st(5,16,['.y.','yoy','.y.'],KEY(y='ffe45c',o='e89018'),5);return p.done(.9)
def pump(v): p=Q(28,24);vines(p,14,15,v);p.st(14-(v%2)*2+1,14,PUMP,ORA,4);p.stem(20,9,23,6,PALY,4,1,bow=2,z=5);return p.done(.9)
def carrot(v):
    p=Q(24,25);x=12
    for i,(a,L) in enumerate(((.3,9),(2.84,9),(.72,11),(2.42,11),(1.12,13),(2.02,13),(1.57,14))):
        pal=LIME if (i+v)%3==0 else PALG;X0,Y0=x,19
        for k in range(3):
            u=(k+1)/3.;X=x+np.cos(a)*L*u*.8;Y=19-np.sin(a)*L*u*.8;[p.leaf(X-np.cos(a)*2,Y+np.sin(a)*2,a+q,4.4-k*.4,2.9,pal,3.2+(np.cos(a+q)<0)*.7+k*.3,1+k*.2) for q in (.95,-.95)]
        p.leaf(x+np.cos(a)*L*.7,19-np.sin(a)*L*.7,a,4.5,2.8,pal,4,2)
    p.st(x,20,['..oooo..','.olbbbo.','olbbbbdo','obbdbbdo','.obbbdo.','..oooo..'],ORA,5);return p.done(.95)
def paddy(v):   # a full clump: dark heart, bright tips, and ears of grain that all hang over the same way
    p=Q(28,30);x=13;G=ramp('14502c','206a30','2f8838','48a840','70c448','9cdc58','c8f078')
    for i in range(11):
        c=(i-5)/5;h=12-abs(c)*3+(i*7+v*3)%4;X=x+c*5.4;b=28-round(abs(c)*2.2)-(i*5+v)%2
        for k in range(int(h)): [p.dot(X+q+c*(k/h)**2*3.4,b-k,G[int(np.clip(round(1.3+k/h*3.0+(i%2)*.9-(q>0)*.9),0,6))],1) for q in (0,1)]
    for i in range(8):
        c=(i-3.5)/3.5;a=1.57-c*.46;L=17-abs(c)*3+(i*5+v)%3
        for k in range(int(L*2)): u=k/(L*2);X=x+c*4.4+np.cos(a)*L*u+c*u*u*2;Y=27-np.sin(a)*L*u+abs(c)*u*u*3;p.dot(X,Y,G[int(np.clip(round(1.6+u*3.8+(c<0)*.5),0,6))],2)
    K=KEY(o='b87420',d='dc9c28',b='f8c83c',l='fff0a0');E1=['.bbbo...','bo.lbbo.','....lbdo','....blbo','.....bdo','.....lbo','......do'];E2=['.bbo..','bo.lbo','...lbd','...bbo','....do']
    for dx,y,e in (((-7,8,E1),(1,5,E1),(6,11,E2)) if v else ((-5,6,E1),(3,8,E1),(-9,11,E2))): p.st(x+dx+4,y+3,e,K,4);p.stem(x+dx*.4,20,x+dx,y+1,PALY,4,1,z=3)
    return p.done(.85)
def sprA(v): p=Q(14,12);p.stem(6,10,6,6,PALY,4,2);p.leaf(6,7,2.6,5,3.4,LIME,3.6,2);p.leaf(7,7,.55,5,3.4,LIME,2.8,2);return p.done(.9)
def sprB(v):
    p=Q(18,17);x=9;p.stem(x-1,15,x-1,6,PALY,3,2)
    for a,y in ((2.8,12),(.3,12),(2.3,8),(.8,8),(1.57,7)): p.leaf(x,y,a,6.5,4.2,LIME if v%2 else PALG,3.2+(np.cos(a)<0)*.6,1)
    return p.done(.9)
def paddyS(v):
    p=Q(18,17);x=9;G=ramp('2c7a30','40983a','60b440','8ccc48','b4e05c','d8f088','ecf8b0')
    for i in range(5):
        c=(i-2)/2;a=1.57-c*(.55+.08*v);L=11-abs(c)*2.5
        for k in range(int(L*2)): u=k/(L*2);X=x+c*1.6+np.cos(a)*L*u+c*u*u*2;Y=15-np.sin(a)*L*u+abs(c)*u*u*2;[p.dot(X+q,Y,G[int(np.clip(round(1+u*3.4-(q>0)*1.1),0,6))],2-abs(c)) for q in ((0,1) if u<.7 else (0,))]
    return p.done(.85)
CR={'corn':corn,'sunf':sunf,'tomato':tomato,'eggp':eggp,'chili':chili,'straw':straw,'cabb':cabb,'pine':pine,'melon':melon,'pump':pump,'carrot':carrot,'paddy':paddy,'sprA':sprA,'sprB':sprB,'paddyS':paddyS}
def one(q): k,v=q;a,n=CR[k](v);Image.fromarray(a).save(f'f/c_{k}{v}.png');Image.fromarray(n).save(f'f/c_{k}{v}_n.png');return a.shape
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: p.map(one,[(k,v) for k in CR for v in (0,1)],2)
    im=Image.new('RGB',(1900,1000),(104,66,44));x=y=0
    for k in CR:
        for v in (0,1):
            a=Image.open(f'f/c_{k}{v}.png');a=a.resize((a.size[0]*3,a.size[1]*3),0)
            if x+a.size[0]>1900: x=0;y+=262
            im.paste(a,(x,y+250-a.size[1]),a);x+=a.size[0]+2
    im.crop((0,0,1900,y+262)).save('ch/fc.png')
