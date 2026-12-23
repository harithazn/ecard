# movements for the monsters and bosses, made from the stills by moving whole blocks of pixels
import math,a1,h1
from kit import INK
from PIL import Image
CLR=(0,0,0,0)
def pad(im,m,t):
    o=Image.new('RGBA',(im.width+2*m,im.height+t));o.paste(im,(m,t));return o
def cut(im,box):  # take a block out
    b=im.crop(box);r=im.copy();r.paste(CLR,box);return r,b
def under(base,b,xy):
    o=Image.new('RGBA',base.size);o.paste(b,xy);o.alpha_composite(base);return o
def over(base,b,xy):
    t=Image.new('RGBA',base.size);t.paste(b,xy);o=base.copy();o.alpha_composite(t);return o
def foot(im):return im.getbbox()[3]-1
def squash(im,k,f=None):  # k rows shorter (minus: taller), feet stay; a squashed body also bulges
    f=foot(im) if f is None else f;w,h=im.size;top=im.getbbox()[1];H=f+1-top;N=H-k;o=Image.new('RGBA',im.size);p,q=im.load(),o.load()
    for y in range(N):
        sy=top+min(H-1,int((y+.5)*H/N));dy=f+1-N+y
        if dy>=0:
            for x in range(w):q[x,dy]=p[x,sy]
    return o
def wide(im,k):  # k columns wider in all
    b=im.getbbox();W=b[2]-b[0];s=im.crop((b[0],0,b[2],im.height)).resize((W+k,im.height),0);o=Image.new('RGBA',im.size);o.paste(s,(b[0]-k//2,0));return o
def rows(im,fn):
    o=Image.new('RGBA',im.size);p,q=im.load(),o.load();w,h=im.size
    for y in range(h):
        d=round(fn(y))
        for x in range(w):
            if p[x,y][3] and 0<=x+d<w:q[x+d,y]=p[x,y]
    return o
def cols(im,fn):
    o=Image.new('RGBA',im.size);p,q=im.load(),o.load();w,h=im.size
    for x in range(w):
        d=round(fn(x))
        for y in range(h):
            if p[x,y][3] and 0<=y+d<h:q[x,y+d]=p[x,y]
    return o
def lean(im,k,f=None):
    f=foot(im) if f is None else f;t=im.getbbox()[1];return rows(im,lambda y:k*max(0,f-y)/(f-t))
def drop(im,y0,k):  # everything above y0 comes down k rows over the part below
    r,b=cut(im,(0,0,im.width,y0));return over(r,b,(0,k))
def raise_(im,y0,k,fill):  # everything above y0 goes up, the gap shows what is inside
    r,b=cut(im,(0,0,im.width,y0));o=over(r,b,(0,-k));q=o.load();p=im.load()
    for x in range(im.width):
        if p[x,y0][3] and p[x,y0-1][3]:
            for y in range(y0-k,y0):q[x,y]=fill
    return o
lunge=lambda im,k=4,s=2:lean(squash(im,-s),k)
def blob(im):return [squash(im,-3),squash(im,-1),wide(squash(im,4),4),wide(squash(im,1),2)],wide(lunge(im,5,4),0)
def walk(yl,mid,up=2,sw=1):
    def f(im):
        A=[]
        for n in range(4):
            if n%2:A.append(drop(im,yl,1));continue
            L=n==0;x0,x1=(0,mid) if L else (mid,im.width);r,b=cut(im,(x0,yl,x1,im.height));o=under(r,b,(x0,yl-up));A.append(lean(o,sw if L else -sw,foot(im)))
        return A,lunge(im,5,2)
    return f
def bat(im):
    c=im.width/2-.5;W=lambda k:cols(im,lambda x:-k*max(0,abs(x-c)-5)/8);return [W(5),W(1),W(-4),W(-1)],lunge(W(5),4,1)
def snake(yc):
    def f(im):
        S=lambda k,j:rows(im,lambda y:k*min(1,(yc-y)/12) if y<yc else j*math.sin((y-yc)/3));return [S(-2,0),drop(S(0,1),yc,1),S(2,0),drop(S(0,-1),yc,1)],drop(S(6,0),yc,2)
    return f
def mimic(y):
    def f(im):return [raise_(im,y,1,INK),lean(raise_(im,y,4,INK),1),raise_(im,y,2,INK),squash(im,2)],lean(raise_(im,y,6,INK),4)
    return f
def ghost(y0,a=1.6):
    def f(im):
        S=lambda ph:rows(im,lambda y:a*math.sin((y-y0)/3+ph) if y>y0 else 0);return [S(0),S(1.6),S(3.1),S(4.7)],lunge(S(0),6,2)
    return f
def kingcrab(im):
    m=(im.width-64)//2;t=im.height-70
    def arm(o,x0,x1,k):  # claw goes up k rows; the gap is filled with the row it grows from
        y0=t+40;p=o.load();r,b=cut(o,(x0,0,x1,y0));n=over(r,b,(x0,-k)) if k else o;q=n.load()
        if k>0:
            for x in range(x0,x1):
                for y in range(y0-k,y0):q[x,y]=p[x,y0]
        return n
    def cl(a,b,s):
        o=arm(arm(im,0,m+20,a),m+50,im.width,b)
        for x0,x1,y0,on in((0,m+15,t+53,s>0),(m+15,m+33,t+63,s<0),(m+33,m+49,t+63,s>0),(m+49,im.width,t+53,s<0)):
            if on:r,l=cut(o,(x0,y0,x1,im.height));o=under(r,l,(x0,y0-2))
        return o
    return [cl(2,0,1),cl(1,1,0),cl(0,2,-1),cl(1,1,0)],squash(cl(6,6,0),-2)
def queen(im):
    c=im.width/2-.5;W=lambda k,ph:rows(cols(im,lambda x:-k*max(0,abs(x-c)-15)/10),lambda y:1.8*math.sin((y-50)/3+ph) if y>im.height-20 else 0)
    return [W(2,0),W(0,1.6),W(-2,3.1),W(0,4.7)],lunge(W(5,0),4,2)
def sway(im):return [lean(im,-1),squash(im,1),lean(im,1),squash(im,1)],lunge(im,7,3)
K={'caves_00_slime':blob,'caves_25_slime':blob,'volcano_00_slime':blob,'caves_15_frog':blob,'temple_00_frog':blob,'caves_05_mushroom':walk(34,16,2,2),'caves_00_bat':bat,
 'caves_30_golem':walk(31,16),'temple_25_golem':walk(33,16),'volcano_30_golem':walk(33,16),'temple_05_snake':snake(28),'caves_55_snake':snake(28),'volcano_60_snake':snake(28),
 'caves_60_mimic':mimic(18),'temple_30_mimic':mimic(18),'caves_75_ghost':ghost(24),'caves_78_imp':walk(32,16,2,2),'volcano_35_imp':walk(32,16,2,2),'temple_10_imp':walk(35,16,1,2),
 'temple_20_mummy':walk(33,17,1,2),'temple_45_mummy':walk(33,17,1,2),'volcano_00_lizard':walk(32,17,1,0),'volcano_80_lion':walk(31,16,1,1),
 'caves_boss_25':kingcrab,'caves_boss_50':walk(58,33,3,1),'volcano_boss_100':snake(47),'caves_boss_75':snake(47),'temple_boss_60':snake(47),'caves_boss_100':queen,'temple_boss_30':sway,'volcano_boss_50':walk(56,33,2,2)}
R4={'caves_85_spider':a1.shade,'caves_25_spider':lambda n:a1.spider('gem',n),'caves_50_skeleton':lambda n:a1.skel('cold',n),'volcano_50_skeleton':lambda n:a1.skel('hot',n),'caves_38_bat':lambda n:a1.bat('ice',n),'volcano_08_bat':lambda n:a1.bat('ember',n),'temple_40_ghost':a1.ghost,'volcano_15_fire':lambda n:a1.fire('warm',n),'volcano_70_fire':lambda n:a1.fire('cold',n),'caves_10_crab':a1.crab}
def frames(i):  # [stand, move x4, attack]
    if i in R4:
        A=[pad(R4[i](n),6,12) for n in range(4)];return [A[0]]+A+[lunge(A[0],5,2)]
    big='boss' in i;t=10 if big else 6;im=pad((h1.BO if big else h1.MO)[i](),8 if big else 6,t);fn=K[i]
    # row numbers in K are for the still: move them down by the padding
    M,a=fn_at(fn,im,t);return [im]+M+[a]
def fn_at(fn,im,t):
    c=fn.__closure__
    if c is None:return fn(im)
    v=[x.cell_contents for x in c];n=fn.__code__.co_freevars;d=dict(zip(n,v))
    if 'yl' in d:return walk(d['yl']+t,d['mid']+(im.width-(64 if im.width>60 else 32))//2,d['up'],d['sw'])(im)
    if 'yc' in d:return snake(d['yc']+t)(im)
    if 'y0' in d:return ghost(d['y0']+t)(im)
    return mimic(d['y']+t)(im)
if __name__=='__main__':
    print({k:f().size for k,f in list(h1.BO.items())[:2]+list(h1.MO.items())[:1]})
    a=[k for k in list(R4)+list(K) if 'boss' not in k];b=[k for k in K if 'boss' in k]
    for L,out,z,w,h,c in((a,'n12.png',2,96,104,12),(b,'n13.png',2,168,164,6)):
        S=Image.new('RGB',(c*w,-(-len(L)*6//c)*h),(90,90,110));n=0
        for k in L:
            for im in frames(k):im=im.resize((im.width*z,im.height*z),0);S.paste(im,(n%c*w,n//c*h+h-im.height),im);n+=1
        S.save(out);print(S.size)
