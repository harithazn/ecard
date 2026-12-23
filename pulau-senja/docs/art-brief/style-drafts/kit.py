import json,math
from PIL import Image,ImageDraw
P=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'palette.json')))['ramps']
P={k:[tuple(bytes.fromhex(c))+(255,) for c in v] for k,v in P.items()}
INK=(42,20,32,255);CL=(0,0,0,0)
class A:
    def __init__(s,w,h):s.w,s.h=w,h;s.im=Image.new('RGBA',(w,h),CL);s.p=s.im.load()
    def px(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h:s.p[x,y]=c
    def C(s,r,t):return P[r][max(0,min(4,t))] if isinstance(r,str) else r
    def pts(s,r,t,*q):
        for x,y in q:s.px(x,y,s.C(r,t))
    def ln(s,r,t,*q,w=1):
        m=Image.new('1',(s.w,s.h));ImageDraw.Draw(m).line([tuple(z) for z in q],1,w);s.stamp(m,s.C(r,t))
    def stamp(s,m,c):
        b=m.load()
        for y in range(s.h):
            for x in range(s.w):
                if b[x,y]:s.p[x,y]=c
    def mask(s,kind,*a,w=1):
        m=Image.new('1',(s.w,s.h));d=ImageDraw.Draw(m)
        if kind=='e':  # hand stepped oval
            x,y,rx,ry=a
            for j in range(-ry,ry+1):
                u=rx*math.sqrt(max(0,1-(abs(j)/(ry+.45))**2.3));u=round(u);d.line((x-u,y+j,x+u,y+j),1)
        elif kind=='p':d.polygon([tuple(z) for z in a],1)
        elif kind=='l':
            q=[tuple(z) for z in a];d.line(q,1,w)
            if w>2:
                for x,y in q:d.rectangle((x-(w-1)//2,y-(w-1)//2,x+w//2,y+w//2),1)
        elif kind=='r':d.rectangle(a,1)
        return m
    def part(s,m,r,o=INK,lo=1,hi=3,base=2,flat=0,rim=None):
        b=m.load();W,H=s.w,s.h;I=lambda x,y:0<=x<W and 0<=y<H and b[x,y]
        if o:
            for y in range(H):
                for x in range(W):
                    if not b[x,y] and (I(x-1,y) or I(x+1,y) or I(x,y-1) or I(x,y+1)):s.p[x,y]=o
        for y in range(H):
            for x in range(W):
                if not b[x,y]:continue
                u=0
                while I(x-u-1,y-u-1) or I(x-u-1,y-u):
                    u+=1
                    if u>40:break
                v=0
                while I(x+v+1,y+v+1) or I(x+v+1,y+v):
                    v+=1
                    if v>40:break
                n=u+v+1;t=base
                if not flat:
                    if n>=3 and v<max(1,n*.22):t=lo
                    elif n>=2 and u<max(1,n*.30):t=hi
                s.p[x,y]=P[r][t]
        return b
    def e(s,x,y,rx,ry,r,**k):return s.part(s.mask('e',x,y,rx,ry),r,**k)
    def poly(s,r,*q,**k):return s.part(s.mask('p',*q),r,**k)
    def box(s,x,y,b,e,r,**k):return s.part(s.mask('r',x,y,b,e),r,**k)
    def lim(s,r,*q,w=2,**k):return s.part(s.mask('l',*q,w=w),r,**k)
    def eye(s,x,y,r='gold',h=3,w=2):
        for j in range(-1,h+1):
            for i in range(-1,w+1):s.px(x+i,y+j,INK)
        for j in range(h):
            for i in range(w):s.px(x+i,y+j,P[r][3])
        s.px(x+w-1,y+h-2,INK);s.px(x+w-1,y+h-1,INK);s.px(x,y,P['linen'][4])
