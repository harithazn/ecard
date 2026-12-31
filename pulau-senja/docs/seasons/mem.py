# idea picture: in the Glow season the island shows what used to be there. Only a picture, not the game
import re,numpy as np
from PIL import Image,ImageDraw,ImageFont
R='/tmp/claude-0/s/907762999358/scratchpad/ray/';W,H=480,372
at=np.asarray(Image.open(R+'folk/a/atlas.png').convert('RGBA')).astype(float)
WHO=dict(zip('me joy finn rosie benny mei mayor lani'.split(),((0,1467),(354,1467),(708,1467),(1062,1467),(1416,1467),(0,1637),(354,1637),(708,1637))))
def man(k,row,fr): u,v=WHO[k];return at[v+row*42:v+row*42+42,u+fr*32:u+fr*32+32].copy()
IM=lambda f:np.asarray(Image.open(R+f).convert('RGBA')).astype(float)
lum=lambda a:(a[...,0]*.3+a[...,1]*.59+a[...,2]*.11)
hx=lambda s:np.array([[int(c[i:i+2],16) for i in (0,2,4)] for c in s.split()],float)
CY='123a78 1a68b0 24a4d4 5ce0ea b4fbf4 ffffff';GO='7a3a10 c06a18 f0a030 ffd060 fff0a8 ffffff'
def put(c,s,x,y,a=1.):
    h,w=s.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h);s=s[y0-y:y1-y,x0-x:x1-x];k=(s[...,3:]/255)*a;c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-k)+s[...,:3]*k
def light(s,cols=CY,lo=40,hi=215,base=.55):   # turn a picture into stepped light: bright parts shine, dark parts let the night through
    c=hx(cols);al=s[...,3]>40;l=np.clip(((lum(s)-lo)/(hi-lo)*6).astype(int),0,5);o=np.zeros_like(s);o[...,:3]=c[l];o[...,3]=al*255*np.array([.30,.48,.66,.80,.90,1])[l]*(base/.55 if base<.55 else 1)
    p=np.pad(al,1);ed=al&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]);o[ed]=[*c[4],235];return o
def halo(c,x,y,rx,ry,col,pw,st=5):   # stepped, in blocks of 4 pixels
    yy,xx=np.mgrid[0:H,0:W];yy=yy//4*4+2;xx=xx//4*4+2;d=np.sqrt(((xx-x)/rx)**2+((yy-y)/ry)**2);k=np.clip(np.ceil((1-d)*st)/st,0,1)[...,None]*pw;c[:]=c+(255-c)*k*np.array(col)/255
def shadow(c,x,y,rx,ry=5,p=.32):
    yy,xx=np.mgrid[0:H,0:W];m=((xx-x)/rx)**2+((yy-y)/ry)**2<1;c[m]*=1-p
def base(n,ox=560,oy=150): return IM(n)[oy:oy+H,ox:ox+W,:3].copy()
def tree(c,src,u,v,w,h,x,y,f=1): s=src[v:v+h,u:u+w].copy();s[...,:3]*=f;put(c,s,x,y)
NIGHT=np.array([.44,.50,.92])
def scene(day):
    A=IM('folk/a/atlas.png' if day else 'sea4/a/atlas.png');c=base('folk/a/ground.png' if day else 'sea4/a/ground.png',*OFF)
    if not day: c*=np.array([.62,.66,.80])
    T=(np.array([1,1,1]) if day else NIGHT)
    def P(s,x,y): s=s.copy();s[...,:3]=np.clip(s[...,:3]*T,0,255);put(c,s,x,y)
    P(A[506:506+216,1002:1002+190],-70,20);P(A[743:743+203,448:448+221],352,8)
    # path to the steps
    pa=hx('b9783c d09048 e2a75c') if day else hx('3a3566 4a4480 5d579a');R_=np.random.default_rng(2)
    for y in range(262,H,2):
        w=30+int(5*np.sin(y*.09))+int(R_.integers(0,3));x0=(240-w)//2*2
        for x in range(x0,240+w,2): c[y:y+2,x:x+2]=pa[1] if R_.random()<.86 else pa[int(R_.integers(0,3))]
    b=IM('f/museum_broken.png');shadow(c,242,266,140,12,.35);P(b,88,-12);return c,P
_g=IM('folk/a/ground.png');_w=np.asarray(Image.open(R+'folk/a/water.png').convert('RGB'))[...,0]>0
_ok=((_g[...,1]>_g[...,0]+8)&~_w).astype(float).cumsum(0).cumsum(1);_b=[(_ok[y+H,x+W]-_ok[y,x+W]-_ok[y+H,x]+_ok[y,x],x,y) for y in range(0,_g.shape[0]-H-1,8) for x in range(0,_g.shape[1]-W-1,8)]
OFF=max(_b)[1:];print('green',max(_b)[0]/W/H,OFF)
def folk_(s,gold,nk=15):   # a person of light: every tone is kept apart, so the face stays a face
    c=hx('5a2c10 9a5218 cf8426 f0b444 ffdf86 fff6d0' if gold else '123c74 1c68a8 2a98cc 58c8e4 a2eef4 f0ffff');al=s[...,3]>40;L=lum(s);v=L[al];q=np.quantile(v,(.10,.30,.52,.74,.985));o=np.zeros_like(s)
    o[...,:3]=c[np.digitize(L,q)]
    y0=np.where(al.any(1))[0][0];n=al.shape[0];yy=np.arange(n)[:,None]-y0;hh=np.where(al.any(1))[0][-1]-y0+1;b=al&(yy>=nk);ws=nk+int((hh-nk)*.55)
    p=np.pad(al,1);ed=al&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    up=b&(yy<ws);lo=b&~up;o[...,:3][up]=c[2];o[...,:3][lo]=c[1];o[...,:3][up&(L<np.quantile(L[up],.35))]=(c[1]+c[2])/2;o[...,:3][lo&(L>np.quantile(L[lo],.7))]=(c[1]+c[2])/2
    o[...,:3][al&(yy==ws)]=c[0];o[...,:3][up&ed]=c[3];o[...,:3][lo&ed]=c[2];o[...,3]=al*242;return o
def feet(k,x,y,row,fr): return man(k,row,fr),x-16,y-39
def panel(day):
    c,P=scene(day)
    if not day:
        halo(c,240,190,260,190,(70,190,235),.34);halo(c,240,278,150,46,(110,235,240),.34)
        m=IM('h/museum.png');L=light(m,lo=30,hi=262);q_=(m[...,0]>m[...,2]+40)&(m[...,0]>m[...,1]+34)&(m[...,3]>40)&(np.arange(m.shape[0])[:,None]>176);G=light(m,GO,lo=10,hi=150);L[q_]=G[q_]
        yl=(m[...,0]>190)&(m[...,1]>130)&(m[...,2]<110)&(m[...,3]>40);G=light(m,GO,lo=60,hi=250);L[yl]=G[yl];put(c,L,85,8,.95)
        for x_ in (128,176,306,354): halo(c,x_,226,34,30,(255,190,90),.42,4)
        halo(c,241,214,44,40,(255,190,90),.5,4)
        past=[('mayor',186,304,2,2),('rosie',212,308,1,8),('benny',276,304,0,9),('lani',318,312,1,2),('finn',146,326,2,3),('finn',116,318,2,6),('mei',356,322,1,5)]
        for k,x,y,r,f in past: halo(c,x,y-2,24,9,(120,240,245),.42,4);put(c,folk_(man(k,r,f),k=='mayor',{'benny':18,'finn':16,'mayor':16}.get(k,15)),x-16,y-39)
        R_=np.random.default_rng(9);col=hx('5ce0ea b4fbf4 ffffff ffe79a')
        for i in range(120):
            x=int(240+R_.normal()*105)//2*2;y=int(20+R_.random()*280)//2*2
            if 0<=x<W-2 and 0<=y<H-2: c[y:y+2,x:x+2]=c[y:y+2,x:x+2]*.25+col[R_.integers(4)]*.75
        for i in range(8):   # a line of lanterns from tree to tree
            x=62+i*50;y=int(206+20*np.sin(np.pi*(i%2+.5))*0+8*(i%2));
    for k,x,y,r,f in (('me',224,360,3,8),('joy',258,362,3,8)):
        shadow(c,x,y,10,4,.3);s=man(k,r,f)
        if not day:
            s[...,:3]=np.clip(s[...,:3]*np.array([.62,.70,1.02]),0,255);p=np.pad(s[...,3]>40,1);a=p[1:-1,1:-1];top=a&~p[:-2,1:-1];s[top,:3]=hx('b4fbf4')[0]
        put(c,s,x-16,y-39)
    return np.clip(c,0,255).astype('uint8')
if __name__=='__main__':
    f=ImageFont.truetype(R+'a/font.ttf',44);o=Image.new('RGB',(W*4+12,H*2),(58,36,30));d=ImageDraw.Draw(o)
    for i,(day,n) in enumerate(((1,'Any other day'),(0,'A night in Glow'))):
        x=i*(W*2+12);o.paste(Image.fromarray(panel(day)).resize((W*2,H*2),0),(x,0));w=int(d.textlength(n,font=f));y=H*2-66
        d.rectangle((x+14,y,x+46+w,y+52),fill=(58,36,30));d.rectangle((x+18,y+4,x+42+w,y+48),fill=(246,226,184));d.text((x+30,y+3),n,font=f,fill=(58,36,30))
    o.save('the-island-remembers.png')
