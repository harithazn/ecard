from kit import *
from e1 import tuft
import c1,random
class B(A):
    def __init__(s,h):super().__init__(136,h);s.g=h-1
    def rc(s,x,y,b,e,r,t):s.stamp(s.mask('r',x,y,b,e),s.C(r,t))
    def wall(s,x,y,b,e,r,t=3,tex='plaster',seed=1):
        q=random.Random(seed*31+x);s.rc(x-1,y-1,b+1,e,INK,0);s.rc(x,y,b,e,r,t);s.rc(x,y,x+1,e,r,min(4,t+1));w=max(2,(b-x)//9);s.rc(b-w,y,b,e,r,max(0,t-1));s.rc(x,y,b,y+1,r,max(0,t-1))
        if tex=='brick':
            for j,v in enumerate(range(y+4,e,4)):
                for u in range(x+2+(j%2)*4,b-3,8):s.ln(r,max(0,t-1),(u,v),(u+(3 if q.random()<.6 else 5),v))
        elif tex=='plank':
            for v in range(y+5,e,5):s.ln(r,max(0,t-1),(x,v),(b,v))
        elif tex=='board':
            for u in range(x+6,b,6):s.ln(r,max(0,t-1),(u,y),(u,e))
        elif tex=='stone':
            for j,v in enumerate(range(y+6,e,6)):
                s.ln(r,max(0,t-1),(x,v),(b,v))
                for u in range(x+5+(j%2)*5,b-1,11):s.ln(r,max(0,t-1),(u,v-5),(u,v))
        else:
            for _ in range((b-x)*(e-y)//260+1):
                u=q.randint(x+3,max(x+3,b-8));v=q.randint(y+4,max(y+4,e-4));s.ln(r,max(0,t-1),(u,v),(u+3,v))
    def trim(s,x,y,b,e,r='linen',t=3):s.rc(x-1,y-1,b+1,e+1,INK,0);s.rc(x,y,b,e,r,t);s.ln(r,min(4,t+1),(x,y),(b-2,y));s.ln(r,max(0,t-2),(x+1,e),(b,e)) if e>y else None
    def win(s,x,y,w=9,h=11,f='teak',lit=0,box=None,arch=0):
        s.rc(x-1,y-1,x+w,y+h,INK,0);s.rc(x,y,x+w-1,y+h-1,f,2);s.ln(f,3,(x,y),(x+w-1,y))
        g=('gold',3) if lit else ('lagoon',0);s.rc(x+1,y+1,x+w-2,y+h-2,*g)
        if lit:s.rc(x+1,y+1,x+2,y+h-2,'gold',4)
        else:s.rc(x+1,y+1,x+w-2,y+h//2-1,'lagoon',1);s.pts('lagoon',3,(x+1,y+2),(x+2,y+1));s.pts('lagoon',2,(x+w-3,y+h//2),(x+w-2,y+h//2-1))
        if w>=7:s.ln(f,1,(x+w//2,y+1),(x+w//2,y+h-2))
        if h>=9:s.ln(f,1,(x+1,y+h//2),(x+w-2,y+h//2))
        if arch:
            for p in((x-1,y-1),(x+w,y-1)):s.px(*p,s.p[max(0,x-3),y])
        s.rc(x-1,y+h,x+w,y+h,'linen',2);s.rc(x-1,y+h+1,x+w,y+h+1,INK,0)
        if box:
            s.rc(x-1,y+h,x+w,y+h+2,'clay',2);s.rc(x-1,y+h+3,x+w,y+h+3,INK,0)
            for i in range(x,x+w,2):s.pts('bloom',2+(i%3>0),(i,y+h-1),(i,y+h-2));s.pts(box,3,(i,y+h-3)) if i%4<2 else None
    def glass(s,x,y,b,e,r='lagoon',t=1,sx=6,sy=6,lit=5,seed=1):
        q=random.Random(seed);s.rc(x-1,y-1,b+1,e+1,INK,0);s.rc(x,y,b,e,r,t)
        for v in range(y,e+1,sy):
            for u in range(x,b+1,sx):
                k=q.random();U=min(b,u+sx-2);V=min(e,v+sy-2);tt=t+1 if (u-x)+(v-y)*.35<(b-x)*.45 else t
                if k<lit/100:s.rc(u,v,U,V,'gold',3)
                else:s.rc(u,v,U,V,r,tt);s.pts(r,min(4,tt+2),(u,v+1),(u,v),(u+1,v))
            s.ln(r,max(0,t-1),(x,min(e,v+sy-1)),(b,min(e,v+sy-1)))
        for u in range(x+sx-1,b,sx):s.ln(r,max(0,t-1),(u,y),(u,e))
    def door(s,x,y,w,r='teak',two=0,lit=0):
        e=s.g if y>0 else s.g;s.rc(x-2,y-2,x+w+1,s.g,INK,0);s.rc(x-1,y-1,x+w,s.g-1,r,3);s.rc(x,y,x+w-1,s.g-1,r,1);s.rc(x,y,x+1,s.g-1,r,2)
        if two or w>10:s.ln(INK,0,(x+w//2,y),(x+w//2,s.g-1));s.pts('gold',3,(x+w//2-2,(y+s.g)//2+1),(x+w//2+2,(y+s.g)//2+1))
        else:s.pts('gold',3,(x+w-2,(y+s.g)//2+1))
        s.rc(x+1,y+1,x+w-2,y+5,*(('gold',3) if lit else ('lagoon',1)));s.ln(r,1,(x+w//2,y+1),(x+w//2,y+5))
    def awn(s,x,b,y,r='clay',h=6):
        s.rc(x-1,y-1,b+1,y+h,INK,0)
        for i,u in enumerate(range(x,b+1,5)):
            U=min(b,u+4);c=(r,2) if i%2==0 else('linen',4);s.rc(u,y,U,y+h-1,*c);s.ln(c[0],c[1]-1 if c[1]>1 else 0,(u,y+h-2),(U,y+h-2));s.px(u-1 if u>x else u,y+h,INK);s.pts(c[0],c[1],(u+1,y+h),(min(b,u+2),y+h));s.pts(INK,0,(u+1,y+h+1),(u+2,y+h+1))
        s.ln(r,3,(x,y),(b,y)) 
    def tiles(s,q,r,t=2,st=5,o=INK):
        m=s.mask('p',*q);s.part(m,r,flat=1,base=t);b=m.load();ys=[p[1] for p in q];xs=[p[0] for p in q];y0=min(ys);y1=max(ys);x0=min(xs);x1=max(xs)
        for y in range(y0,y1+1):
            k=(y-y0)%st;row=(y-y0)//st
            for x in range(max(0,x0),min(s.w-1,x1)+1):
                if not b[x,y]:continue
                f=(x-x0)/(x1-x0+1);c=t+(1 if f<.3 else 0)-(1 if f>.75 else 0)
                if k==st-1:c=max(0,t-2)
                elif (x+row%2*3)%6==0 and k>0:c-=1
                elif k==0:c+=1
                s.p[x,y]=P[r][max(0,min(4,c))]
    def thatch(s,q,r='reed',t=2):
        m=s.mask('p',*q);s.part(m,r,flat=1,base=t);b=m.load();R=random.Random(5);y1=max(p[1] for p in q);y0=min(p[1] for p in q)
        for y in range(s.h):
            for x in range(s.w):
                if b[x,y]:
                    k=(x*7+(y//4)*3)%5;c=t+(1 if k==0 else -1 if k==3 else 0)-(1 if (y-y0)%8==7 else 0)+(1 if y-y0<3 else 0);s.p[x,y]=P[r][max(0,min(4,c))]
        for x in range(0,s.w):
            if y1<s.h-1 and b[x,y1] and x%3==0:s.px(x,y1+1,P[r][t]);s.px(x,y1+2,INK)
    def gable(s,x,b,y,e,r,face=None,t=2):  # front gable with thick eaves
        c=(x+b)//2
        if face:s.poly(face[0],(x+4,e),(c,y+5),(b-4,e),lo=max(0,face[1]-1),base=face[1],hi=min(4,face[1]+1))
        for d in range(5):
            s.ln(r,(3,3,2,1,0)[d] if t==2 else max(0,t-d//2),(x,e-5+d),(c,y+d));s.ln(r,(2,2,1,1,0)[d],(c,y+d),(b,e-5+d))
        s.ln(INK,0,(x-1,e-6),(c,y-1));s.ln(INK,0,(c,y-1),(b+1,e-6));s.ln(INK,0,(x,e),(c,y+5));s.ln(INK,0,(c,y+5),(b,e));s.ln(INK,0,(x-1,e-6),(x-1,e));s.ln(INK,0,(b+1,e-6),(b+1,e))
    def base(s,x,b,r='rock',h=4):s.trim(x,s.g-h+1,b,s.g-1,r,2);[s.ln(r,0,(u,s.g-h+2),(u,s.g-1)) for u in range(x+7,b,9)]
    def pot(s,x,r='rose',y=None):
        y=s.g if y is None else y;s.poly('clay',(x-3,y-5),(x+3,y-5),(x+2,y-1),(x-2,y-1),lo=1,base=2,hi=3)
        for dx,h in((-3,4),(0,6),(3,4),(-1,5),(2,5)):s.ln('bloom',2+(dx<1),(x,y-6),(x+dx,y-6-h))
        for dx,h in((-3,5),(0,7),(3,5)):s.pts(r,3,(x+dx,y-6-h),(x+dx+1,y-6-h));s.pts(r,4,(x+dx,y-7-h))
    def tree(s,x,y,n=1,k=1,to=None):
        to=s.g if to is None else to
        s.ln('earth',2,(x,y),(x,to));s.ln('earth',1,(x+1,y),(x+1,to))
        for i,(u,v) in enumerate(((0,-6),(-5,-1),(5,-1),(0,2))):c1.bunch(s,x+u,y+v,c1.RAMPS['mid'],c1.LV['round'],k+i,1-(u>0))
    def bush(s,x,y,k=1,r='mid'):c1.bunch(s,x,y,c1.RAMPS[r],c1.LV['round'],k,0)
    def lamp(s,x,h=22):s.lim('slate',(x,s.g-1),(x,s.g-h),w=1,flat=1,base=1);s.e(x,s.g-h-2,2,2,'gold',lo=2,base=3,hi=4)
    def lantern(s,x,y,r='berry'):s.ln(INK,0,(x,y-3),(x,y));s.e(x,y+3,2,3,r,lo=1,base=2,hi=4);s.pts('gold',3,(x,y+7),(x,y+8))
    def lanterns(s,x,b,y,n=5,cols=('berry','gold','jade')):
        for i in range(n):
            u=x+(b-x)*i//(n-1);v=y+round(4*(1-(2*i/(n-1)-1)**2));s.lantern(u,v,cols[i%len(cols)])
            if i:s.ln(INK,0,p_,(u,v-3))
            p_=(u,v-3)
    def sign(s,x,y,w,h,r,icon=None,frame='gold'):
        s.rc(x-1,y-1,x+w,y+h,INK,0);s.rc(x,y,x+w-1,y+h-1,frame,2);s.ln(frame,4,(x,y),(x+w-2,y));s.rc(x+1,y+1,x+w-2,y+h-2,r,2 if r!='linen' else 4)
        if icon:icon(s,x+w//2,y+h//2)
    def text(s,x,b,y,r='gold',t=4):  # sign lettering, only strokes
        q=random.Random(x*7+y);u=x
        while u<b:w=q.choice((1,2,2,3));s.rc(u,y,min(b,u+w-1),y+2,r,t);u+=w+1
    def chim(s,x,y,e,w=7,r='clay',smoke=1):
        s.rc(x-1,y-1,x+w,e,INK,0);s.rc(x,y,x+w-1,e,r,1);s.rc(x,y,x+1,e,r,2);s.trim(x-1,y,x+w,y+2,r,2)
        for v in range(y+6,e,4):s.ln(r,0,(x+(v%8)//4*2,v),(x+2+(v%8)//4*2,v))
        if smoke:
            for i,(u,v) in enumerate(((2,-4),(4,-8),(2,-12))):
                if y+v>2:s.e(x+u,y+v,2+i%2,1+i%2,'linen',o=P['linen'][1],lo=2,base=3,hi=4)
    def flag(s,x,y,r='berry',h=12):s.ln(INK,0,(x-1,y),(x-1,y+h));s.ln('slate',4,(x,y),(x,y+h));s.ln(INK,0,(x+1,y),(x+1,y+h));s.poly(r,(x+2,y),(x+11,y+1),(x+9,y+3),(x+11,y+6),(x+2,y+6),lo=1,base=2,hi=3)
    def rail(s,x,b,y,r='slate',h=4):
        s.rc(x-1,y-1,b+1,y+h+1,INK,0)
        for u in range(x,b+1):s.px(u,y+h,s.C(r,1))
        s.ln(r,4,(x,y),(b,y))
        for u in range(x,b+1,3):s.ln(r,2,(u,y+1),(u,y+h-1))
    def dome(s,cx,y,rx,ry,r,ribs=6,t=2):
        q=[(cx+round(rx*math.cos(math.radians(k))),y-round(ry*math.sin(math.radians(k)))) for k in range(0,181,9)];m=s.mask('p',*q);s.part(m,r,lo=max(0,t-1),base=t,hi=min(4,t+1));b=m.load()
        for i in range(1,ribs):
            f=-1+2*i/ribs
            for v in range(ry):
                x=cx+round(f*rx*math.sqrt(max(0,1-(v/ry)**2)))
                if 0<=x<s.w and b[x,y-v]:s.px(x,y-v,s.C(r,max(0,t-2)))
        return b
    def cols(s,xs,y,e,r='linen',t=3,w=4):
        for x in xs:s.rc(x-1,y,x+w,e,INK,0);s.rc(x,y,x+w-1,e,r,t);s.ln(r,4,(x,y),(x,e));s.ln(r,max(0,t-2),(x+w-1,y),(x+w-1,e));s.trim(x-1,y,x+w,y+1,r,t);s.trim(x-1,e-2,x+w,e-1,r,t-1)
    def stairs(s,x,b,y,r='rock'):
        n=s.g-y;k=0
        for v in range(y,s.g,2):s.rc(x-k-1,v,b+k+1,v+1,INK,0);s.rc(x-k,v,b+k,v,r,4);s.rc(x-k,v+1,b+k,v+1,r,2);k+=1
    def person(s,x,r='berry',h='earth',y=None):
        y=s.g if y is None else y
        s.rc(x-3,y-13,x+3,y-7,INK,0);s.rc(x-2,y-7,x+2,y-1,INK,0);s.rc(x-2,y-12,x+2,y-8,'linen',1);s.rc(x-2,y-12,x+2,y-11,h,1);s.pts(h,1,(x-2,y-10),(x+2,y-10));s.pts(INK,0,(x-1,y-9),(x+1,y-9))
        s.rc(x-1,y-7,x+1,y-4,r,2);s.pts(r,3,(x-1,y-7));s.pts(INK,0,(x-3,y-6),(x-3,y-5),(x+3,y-6),(x+3,y-5));s.pts(r,2,(x-2,y-6),(x+2,y-6));s.pts('linen',1,(x-2,y-5),(x+2,y-5));s.pts('sea',1,(x-1,y-3),(x+1,y-3),(x-1,y-2),(x+1,y-2))
# little 9x9 icons
def I(f):return f
ic=dict(
 cross=lambda s,x,y:(s.rc(x-1,y-3,x+1,y+3,'berry',2),s.rc(x-3,y-1,x+3,y+1,'berry',2)),
 bread=lambda s,x,y:(s.e(x,y,4,2,'sand',lo=1,base=2,hi=3),s.pts('sand',4,(x-2,y-1),(x,y-1),(x+2,y-1))),
 cup=lambda s,x,y:(s.rc(x-3,y-1,x+2,y+3,'jade',2),s.pts('jade',1,(x+3,y),(x+4,y+1),(x+3,y+2)),s.pts('slate',2,(x-1,y-3),(x+1,y-4))),
 mail=lambda s,x,y:(s.rc(x-4,y-2,x+4,y+3,'berry',2),s.ln('linen',4,(x-4,y-2),(x,y+1)),s.ln('linen',4,(x,y+1),(x+4,y-2))),
 coin=lambda s,x,y:(s.e(x,y,3,3,'gold',lo=2,base=3,hi=4),s.ln('gold',1,(x,y-1),(x,y+1))),
 book=lambda s,x,y:(s.poly('sea',(x-4,y-3),(x,y-2),(x+4,y-3),(x+4,y+3),(x,y+4),(x-4,y+3),lo=1),s.ln('linen',4,(x,y-2),(x,y+3))),
 note=lambda s,x,y:(s.ln('iris',1,(x+1,y-4),(x+1,y+2)),s.e(x-1,y+3,1,1,'iris',lo=1,base=1),s.pts('iris',1,(x+2,y-3),(x+3,y-2),(x+3,y-1))),
 seed=lambda s,x,y:(s.e(x,y+1,2,3,'earth',lo=1,base=2,hi=3),s.pts('bloom',2,(x,y-3),(x-2,y-4),(x+2,y-4),(x+1,y-3))),
 gear=lambda s,x,y:(s.e(x,y,3,3,'slate',lo=2,base=3,hi=4),s.pts(INK,0,(x,y)),s.pts('slate',2,(x-4,y),(x+4,y),(x,y-4),(x,y+4))),
 cloud=lambda s,x,y:(s.e(x-1,y,3,2,'lagoon',lo=2,base=4),s.e(x+2,y+1,2,1,'lagoon',lo=2,base=4),s.pts('river',2,(x-2,y+4),(x+1,y+4))),
 news=lambda s,x,y:(s.rc(x-4,y-3,x+4,y+4,'linen',4),s.rc(x-3,y-2,x-1,y,'slate',1),s.ln('slate',1,(x+1,y-2),(x+3,y-2)),s.ln('slate',1,(x+1,y),(x+3,y)),s.ln('slate',1,(x-3,y+2),(x+3,y+2))),
 loom=lambda s,x,y:(s.rc(x-3,y-3,x+3,y+3,'rose',2),s.ln('gold',3,(x-3,y-1),(x+3,y-1)),s.ln('jade',3,(x-3,y+1),(x+3,y+1))),
 pot=lambda s,x,y:(s.e(x,y+1,3,3,'clay',lo=1),s.rc(x-1,y-3,x+1,y-2,'clay',3)),
 hoe=lambda s,x,y:(s.ln('teak',2,(x-3,y+4),(x+2,y-3)),s.ln('slate',3,(x+1,y-4),(x+4,y-1))),
 sun=lambda s,x,y:(s.e(x,y,2,2,'gold',lo=2,base=3,hi=4),s.pts('clay',3,(x-4,y),(x+4,y),(x,y-4),(x,y+4),(x-3,y-3),(x+3,y-3),(x-3,y+3),(x+3,y+3))),
 tailor=lambda s,x,y:(s.poly('rose',(x-2,y-3),(x+2,y-3),(x+1,y),(x+4,y+4),(x-4,y+4),(x-1,y),lo=1,base=2,hi=3),),
 star=lambda s,x,y:(s.poly('gold',(x,y-4),(x+1,y-1),(x+4,y-1),(x+2,y+1),(x+3,y+4),(x,y+2),(x-3,y+4),(x-2,y+1),(x-4,y-1),(x-1,y-1),o=None,lo=2,base=3,hi=4),),
 bot=lambda s,x,y:(s.rc(x-3,y-2,x+3,y+3,'slate',3),s.pts('jade',3,(x-1,y),(x+1,y)),s.pts('slate',2,(x,y-3),(x,y-4)),s.ln(INK,0,(x-1,y+2),(x+1,y+2))),
 bell=lambda s,x,y:(s.poly('gold',(x-3,y+2),(x-1,y-3),(x+1,y-3),(x+3,y+2),lo=1),s.pts('gold',1,(x,y+4))),
 paw=lambda s,x,y:(s.e(x,y+2,2,1,'earth',lo=1,base=1),s.pts('earth',1,(x-3,y-1),(x-1,y-3),(x+1,y-3),(x+3,y-1))),
 flame=lambda s,x,y:(s.poly('clay',(x-2,y+3),(x-3,y),(x,y-4),(x+3,y),(x+2,y+3),lo=2,base=2,hi=3),s.pts('gold',4,(x,y+1),(x,y+2))),
 drop=lambda s,x,y:(s.poly('river',(x,y-4),(x+3,y+1),(x+1,y+4),(x-1,y+4),(x-3,y+1),lo=1,base=2,hi=4),),
)
