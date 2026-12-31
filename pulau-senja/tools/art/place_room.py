# the floor and the side walls of the shop, and where each piece stands. RX,RY is the corner of the room in the world, 480 x 420 dots
RX,RY,FULL=880,940,1500
import vx as V
from vx import vn as vn_,h2 as h2_
def rampof(h,d=.56,l=.40): V.mat('t_',h,d=d,l=l);return np.array(V.RAMP[-1])
FL=rampof('e0a05a',.50,.42);WD=rampof('a86838');RD=rampof('d84838',.6,.4);CR=rampof('fff0cc',.4,.2);TL=rampof('38a8b0',.6,.4);GD=rampof('f0b838',.6,.4)
yy,xx=np.mgrid[0:420,0:480]
row=(yy-134)//16;v=(yy-134)%16;off=(h2_(row,3,5)*96).astype(int);PLK=104;u=(xx+off)%PLK;pc=(xx+off)//PLK;tone=h2_(row,pc,7)
gr=vn_(xx/26.+pc*9,yy/1.7,3)*.6+vn_(xx/9.+pc*5,yy/1.3,8)*.4
ix=3.0+np.where(tone<.26,-.8,np.where(tone>.74,.8,0))+(gr>.68)*.9-(gr<.27)*1.0;ix=np.where(v==2,ix+1,ix);ix=np.where(v>=14,ix-.9,ix)
ix=np.where((v<2)|(u<2),.4,ix);ix=np.where(((u==6)|(u==7)|(u==PLK-4)|(u==PLK-5))&((v==4)|(v==5)|(v==11)|(v==12)),.8,ix)
kx=(h2_(row,pc,21)*70+20).astype(int);kd=((u-kx)/6.)**2+((v-8)/3.)**2;kn=h2_(row,pc,22)>.72;ix=np.where(kn&(kd<1),1.2,np.where(kn&(kd<2.4),2.1,ix))
fl=FL[np.clip(np.round(ix),0,6).astype(int)]
bump=np.where((v<2)|(u<2),-1.6,0)+(gr-.5)*.5
def blot(m,k,tint=(20,6,30)):
    global fl
    fl=np.where(m[...,None],fl*k+np.array(tint)*(1-k),fl)
def rnd(x0,y0,x1,y1,c=4):
    return (xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1)&~(((xx<x0+c)|(xx>=x1-c))&((yy<y0+c)|(yy>=y1-c)))
# the round mat, woven in big dots
X2=(xx//2)*2+1-240;Y2=(yy//2)*2+1-296
def oval(a,b_,dy=0): return (X2/a)**2+((Y2-dy)/b_)**2
blot(oval(90,41,4)<1,.72)
d=np.sqrt(oval(88,39));an=np.arctan2(Y2/39.,X2/88.);R_1=d<1
rug=np.zeros((420,480,3));k_=((an/6.2832*44)%1);z_=((an/6.2832*22)%1);wv=((xx//2+yy//2)%2)*.8-.4
def lay(m,rp,t): 
    global rug
    rug=np.where(m[...,None],rp[np.clip(np.round(t+wv*(np.abs(t-np.round(t))<9)*1.0),0,6).astype(int)],rug)
lay(d<1,CR,np.where(k_<.5,3.,1.4));lay(d<.95,RD,3+0*d);lay(d<.84,CR,3.3+0*d);lay(d<.80,TL,3+0*d);lay((d<.80)&(np.abs(z_-.5)*.34+np.abs(d-.69)<.09),GD,3.6+0*d);lay(d<.58,CR,3.3+0*d);lay(d<.54,RD,3+0*d);lay((d<.44)&(np.abs(np.sin(an*4))>d*1.9),CR,3.4+0*d);lay(d<.13,GD,3.8+0*d)
rug=np.where((np.sqrt(oval(88,39))>.965)[...,None],rug*.86,rug);fl=np.where(R_1[...,None],rug,fl);bump=np.where(R_1,np.where((xx//2+yy//2)%2,.5,0)+(np.abs(d-.82)<.02)*-.6,bump)
# door mat
blot(rnd(212,350,270,382),.74);m=rnd(212,346,268,378);t=np.full(yy.shape,3.)+wv;t[yy>374]-=1.2;a=np.where(m[...,None],RD[np.clip(np.round(t),0,6).astype(int)],fl);st=((yy>=350)&(yy<354))|((yy>=370)&(yy<374));a=np.where((m&st)[...,None],CR[np.clip(np.round(3+wv),0,6).astype(int)],a);dm=(np.abs((xx-240)//2)%8+np.abs((yy-362)//2)<4)&m;a=np.where(dm[...,None],GD[np.where(yy<362,4,3)],a);fr=(m&((xx<216)|(xx>=264))&((yy//2)%2==0));fl=np.where(fr[...,None],CR[2],a)
# what stands on the floor, its foot, half width, how deep it is
ROOM=[('r_wall',30,134,0,4),('r_night',30,134,0,5),('r_sh1',64,152,34,0),('r_sh2',128,152,34,0),('r_sh3',352,152,34,0),('r_sh4',416,152,34,0),('r_counter',240,220,84,0),('r_barrel',50,254,17,0),('r_sacks',423,254,30,0),('r_bin1',64,320,34,0),('r_bin2',64,384,34,0),('r_display',414,318,34,0),('r_bin3',414,384,34,0),('r_crates',144,378,22,0),('r_bigpot',338,376,16,0),('r_cat',372,238,26,0),('r_hang',160,154,8,2),('r_hang',320,154,8,2)]
for k,x,f,w_,kd_ in ROOM:
    if kd_ in(2,4,5): continue
    for g_,q in ((5,.86),(2,.80)): blot(rnd(x-w_-g_+1,f-12-g_,x+w_+g_+4,f+g_),q)
blot(yy<148,.80);blot(yy<142,.84);blot(xx<38,.84);blot(xx<34,.86);blot((xx>444),.90);blot(yy>380,.94)
# side walls and front wall, seen from above
out_=(xx<30)|(xx>=450)|(yy>=386);cap=((xx>=14)&(xx<466)&(yy>=8)&(yy<402))&out_&~((xx>=220)&(xx<260)&(yy>=386))
s_=np.minimum(np.minimum(xx-14,465-xx),401-yy);t=np.where(s_<2,.2,np.where(s_<4,2.2,np.where(s_<11,3.0,np.where(s_<14,5.0,1.0))));lng=np.where((yy>=386)&(xx>24)&(xx<456),xx,yy);crs=np.where((yy>=386)&(xx>24)&(xx<456),yy,xx);gv=vn_(lng/19.,crs/1.6,31);t=np.where((s_>=4)&(s_<11),t+(gv>.70)*1-(gv<.28)*1-(lng%74<2)*2,t)
col=WD[np.clip(np.round(t),0,6).astype(int)]
for px,py in ((14,386),(450,386),(204,386),(260,386)):
    e=np.minimum(np.minimum(xx-px,px+15-xx),np.minimum(yy-py,py+15-yy));tt=np.where(e<1,.2,np.where((xx<px+4)|(yy<py+4),5,np.where((xx>px+11)|(yy>py+11),1.6,3.6)));q=(xx>=px)&(xx<px+16)&(yy>=py)&(yy<py+16);cap|=q;col=np.where(q[...,None],WD[np.clip(np.round(tt),0,6).astype(int)],col);c=(np.abs(xx-px-7.5)<2)&(np.abs(yy-py-7.5)<2);col=np.where(c[...,None],GD[np.where(yy<py+8,5,3)],col)
rm=np.zeros((420,480,3));inn=(xx>=30)&(xx<450)&(yy>=20)&(yy<386);rm=np.where(inn[...,None],fl,rm);rm=np.where(cap[...,None],col,rm)
sill=(xx>=220)&(xx<260)&(yy>=386)&(yy<402);sv=yy-386;rm=np.where(sill[...,None],FL[np.clip(np.where(sv<2,1,np.where(sv<4,5,np.where(sv>13,1,3+((xx//7)%3==0)*1))),0,6)],rm)
rn_=np.zeros((420,480,3));bn=np.where(inn,bump,0)+np.where(cap,np.where(s_<4,-2,np.where(s_<14,0,-2)),0);nx_,ny_=nrm(bn);rn_[...,0]=np.round(nx_*63)*4;rn_[...,1]=np.round(ny_*63)*4
def extend(a,b=None,bg=0):
    o=np.zeros((FULL,W,a.shape[2]),a.dtype);o[:H]=a;o[H:]=bg
    if b is not None: o[RY:RY+420,RX:RX+480]=np.clip(np.round(b),0,255)
    return o
for k,x,f,w_,kd_ in ROOM: add(k,RX+x,RY+f,RY+f-(8 if kd_==4 else 6 if kd_==5 else 0),4 if kd_==4 else 8 if kd_==5 else 3 if kd_==2 else 0,0,0 if kd_>3 else 100,0,None,840 if kd_>3 else w_*2)
for t in items[-len(ROOM):]:
    if t[8] in(4,8): t[6],t[7]=RX+30,RX+450
lamps+=[(RX+160,RY+168,86,215,0),(RX+320,RY+168,86,215,0),(RX+50,RY+272,74,170,0),(RX+240,RY+296,130,390,2)]
RBOX=[(0,0,480,146),(20,0,166,158),(314,0,460,158),(152,197,328,226),(30,236,70,262),(390,232,460,262),(20,290,102,326),(20,354,102,400),(378,290,460,324),(378,354,460,400),(118,360,170,400),(318,364,358,400),(344,222,400,244),(0,0,40,420),(440,0,480,420),(0,390,480,420)]
