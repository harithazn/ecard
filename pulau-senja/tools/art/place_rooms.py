# the other five shops: floor, side walls and where each piece stands
FULL=1900;NEW=[]
def rug_(rm,m,rp,t,w): rm[m]=rp[np.clip(np.round((t+w)),0,6).astype(int)][m]
def tiles_(w,h,c1,c2,tw,th,sd):
    y,x=np.mgrid[0:h,0:w];r=(y-134)//th;c=(x-w//2+tw//2+tw*40)//tw;u=(x-w//2+tw//2+tw*40)%tw;v=(y-134)%th;A=rampof(c1,.36,.30);Bb=rampof(c2,.38,.32);k=(r+c)%2==0
    t=3+np.where(h2_(r,c,sd)<.2,-.4,np.where(h2_(r,c,sd)>.8,.7,0));t=np.where((v==1)|(u==1),t+1,t);t=np.where((v>=th-1)|(u>=tw-1),1.2,t);cor=((u<3)|(u>=tw-3))&((v<2)|(v>=th-2));t=np.where(cor,1.4,t);g=vn_(x/7.,y/5.,sd);t=np.where(g>.87,t+.6,np.where(g<.11,t-.6,t))
    st=(h2_(r,c,sd+3)>.93)&(np.abs((u-tw*.3)-(v-th*.2)*1.2-np.where(v>th*.5,3,0))<1)&(v>th*.2)&(v<th*.8);t=np.where(st,1.2,t);t=np.clip(np.round(t),0,6).astype(int);return np.where(k[...,None],A[t],Bb[t]),np.where((v==0)|(u==0)|(v>=th-1)|(u>=tw-1),-1.2,0)
def planks_(w,h,c,sd):
    y,x=np.mgrid[0:h,0:w];FL_=rampof(c,.50,.42);row=(y-134)//16;v=(y-134)%16;o=(h2_(row,3,sd)*96).astype(int);u=(x+o)%104;pc=(x+o)//104;tn=h2_(row,pc,sd+2);gr=vn_(x/26.+pc*9,y/1.7,sd)*.6+vn_(x/9.+pc*5,y/1.3,sd+5)*.4
    ix=3.0+np.where(tn<.26,-.8,np.where(tn>.74,.8,0))+(gr>.68)*.9-(gr<.27)*1.0;ix=np.where(v==2,ix+1,ix);ix=np.where(v>=14,ix-.9,ix);ix=np.where((v<2)|(u<2),.4,ix);ix=np.where(((u==6)|(u==7)|(u==100)|(u==99))&((v==4)|(v==5)|(v==11)|(v==12)),.8,ix)
    kx=(h2_(row,pc,sd+21)*70+20).astype(int);kd=((u-kx)/6.)**2+((v-8)/3.)**2;kn=h2_(row,pc,sd+22)>.74;ix=np.where(kn&(kd<1),1.2,np.where(kn&(kd<2.4),2.1,ix));return FL_[np.clip(np.round(ix),0,6).astype(int)],np.where((v<2)|(u<2),-1.6,0)+(gr-.5)*.5
def slabs_(w,h,c,sd):
    y,x=np.mgrid[0:h,0:w];S=rampof(c,.52,.40);cw,ch=44,28;best=np.full((h,w),1e9);sec=best.copy();idx=np.zeros((h,w),int);bx_=np.zeros((h,w));by_=np.zeros((h,w))
    for j in range(-1,h//ch+2):
        for i in range(-1,w//cw+2):
            px=(i+.5+(j%2)*.5+(h2_(i+9,j+9,sd)-.5)*.62)*cw;py=(j+.5+(h2_(i+9,j+9,sd+1)-.5)*.55)*ch;d_=(np.abs(x-px)/cw*1.0)**2.6+(np.abs(y-py)/ch)**2.6;n=d_<best;sec=np.where(n,best,np.minimum(sec,d_));idx=np.where(n,(j+3)*50+i+3,idx);bx_=np.where(n,px,bx_);by_=np.where(n,py,by_);best=np.where(n,d_,best)
    e=(sec**(1/2.6)-best**(1/2.6));tn=h2_(idx,3,sd);dl=(x-bx_)/cw+(y-by_)/ch;t=3.0+np.where(tn<.28,-.9,np.where(tn>.74,.8,0));g=vn_(x/6.,y/4.,sd);t=np.where(g>.78,t+.8,np.where(g<.2,t-.8,t));t=np.where((e<.17)&(dl<-.1),t+1.1,np.where((e<.17)&(dl>.1),t-1.0,t));t=np.where(e<.07,.3,t);return S[np.clip(np.round(t),0,6).astype(int)],np.where(e<.07,-1.6,np.where(e<.17,-.4,0))
def shop_(key,X0,Y0,w,h,floor,wood,items_,mat_,boxes,lamps_,extra=None,sill='e0a05a'):
    rm_,bp=floor;rm_=rm_.astype(float).copy();y,x=np.mgrid[0:h,0:w];wv=((x//2+y//2)%2)*.8-.4;in_=h-34
    def bl(m,k,tint=(20,6,30)): rm_[m]=rm_[m]*k+np.array(tint)*(1-k)
    def rn(x0,y0,x1,y1,c=4): return (x>=x0)&(x<x1)&(y>=y0)&(y<y1)&~(((x<x0+c)|(x>=x1-c))&((y<y0+c)|(y>=y1-c)))
    if extra: extra(rm_,bp,x,y,wv,bl,rn)
    # door mat
    cx=w//2;a,b_=[rampof(c,.6,.4) for c in mat_];my=in_-40;bl(rn(cx-28,my+4,cx+30,my+36),.74);m=rn(cx-28,my,cx+28,my+32);t=np.full(y.shape,3.)+wv;t[y>my+28]-=1.2;rug_(rm_,m,a,t,0);st=m&(((y>=my+4)&(y<my+8))|((y>=my+24)&(y<my+28)));rug_(rm_,st,CR,np.full(y.shape,3.),wv);dm=(np.abs((x-cx)//2)%8+np.abs((y-my-16)//2)<4)&m;rug_(rm_,dm,b_,np.where(y<my+16,4.,3.),0);fr=m&((x<cx-24)|(x>=cx+24))&((y//2)%2==0);rm_[fr]=CR[2]
    for k,px,f,hw,kd_ in items_:
        if kd_ in (2,4,5): continue
        for g_,q in ((5,.86),(2,.80)): bl(rn(px-hw-g_+1,f-12-g_,px+hw+g_+4,f+g_),q)
    for m,q in ((y<148,.80),(y<142,.84),(x<38,.84),(x<34,.86),(x>w-36,.90),(y>in_-6,.94)): bl(m,q)
    WD_=rampof(wood);out=(x<30)|(x>=w-30)|(y>=in_);cap_=(x>=14)&(x<w-14)&(y>=8)&(y<in_+16)&out&~((x>=cx-20)&(x<cx+20)&(y>=in_));s_=np.minimum(np.minimum(x-14,w-15-x),in_+15-y);fw=(y>=in_)&(x>24)&(x<w-24);t=np.where(s_<2,.2,np.where(s_<4,2.2,np.where(s_<11,3.0,np.where(s_<14,5.0,1.0))));lg=np.where(fw,x,y);cr=np.where(fw,y,x);gv=vn_(lg/19.,cr/1.6,31);t=np.where((s_>=4)&(s_<11),t+(gv>.70)*1-(gv<.28)*1-(lg%74<2)*2,t);cl_=WD_[np.clip(np.round(t),0,6).astype(int)]
    for px,py in ((14,in_),(w-30,in_),(cx-36,in_),(cx+20,in_)):
        e=np.minimum(np.minimum(x-px,px+15-x),np.minimum(y-py,py+15-y));tt=np.where(e<1,.2,np.where((x<px+4)|(y<py+4),5,np.where((x>px+11)|(y>py+11),1.6,3.6)));q=(x>=px)&(x<px+16)&(y>=py)&(y<py+16);cap_|=q;cl_=np.where(q[...,None],WD_[np.clip(np.round(tt),0,6).astype(int)],cl_);c=(np.abs(x-px-7.5)<2)&(np.abs(y-py-7.5)<2);cl_=np.where(c[...,None],GD[np.where(y<py+8,5,3)],cl_)
    inn=(x>=30)&(x<w-30)&(y>=20)&(y<in_);R=np.zeros((h,w,3));R[inn]=rm_[inn];R[cap_]=cl_[cap_];sl=(x>=cx-20)&(x<cx+20)&(y>=in_)&(y<in_+16);sv=y-in_;SL=rampof(sill,.5,.42);R[sl]=SL[np.clip(np.where(sv<2,1,np.where(sv<4,5,np.where(sv>13,1,3+((x//7)%3==0)*1))),0,6)][sl]
    N_=np.zeros((h,w,3));bn=np.where(inn,bp,0)+np.where(cap_,np.where(s_<4,-2,np.where(s_<14,0,-2)),0);nx_,ny_=nrm(bn);N_[...,0]=np.round(nx_*63)*4;N_[...,1]=np.round(ny_*63)*4
    n0=len(items)
    for k,px,f,hw,kd_ in items_:
        add('r_'+k,X0+px,Y0+f,Y0+f-(8 if kd_==4 else 6 if kd_==5 else 0),4 if kd_==4 else 8 if kd_==5 else 3 if kd_==2 else 0,0,0 if kd_>3 else 100,0,None,(w-60)*2 if kd_>3 else hw*2)
    for t in items[n0:]:
        if t[8] in (4,8): t[6],t[7]=X0+30,X0+w-30
    lamps.extend([(X0+a,Y0+b,c,d,e) for a,b,c,d,e in lamps_]);NEW.append(dict(x=X0,y=Y0,w=w,h=h,R=R,N=N_,boxes=[(0,0,w,146),(0,0,40,h),(w-40,0,w,h),(0,in_+4,w,h)]+boxes))
def bxs(l,d=22): return [(x-hw,f-dd,x+hw,f+6) for x,f,hw,dd in l]
# ---- clinic
I=[('c_wall',30,134,0,4),('c_night',30,134,0,5),('c_cot',64,190,32,0),('c_screen',132,166,34,0),('c_desk',326,162,34,0),('c_shelf',416,152,34,0),('c_counter',288,252,68,0),('c_pot',430,262,16,0),('c_bench',84,322,48,0),('c_case',428,350,17,0)]
shop_('clinic',200,940,480,388,tiles_(480,388,'f8f6ec','bfe6e0',36,26,4),'a86838',I,('48b0b8','f0b838'),bxs([(64,190,34,60),(132,166,36,30),(326,162,38,30),(416,152,36,30),(288,252,72,20),(430,262,18,18),(84,322,50,16),(428,350,20,16)]),[(343,158,50,110,0),(110,250,120,280,2),(300,280,130,400,2),(110,340,110,260,2),(400,330,110,240,2)],None,'dcd8c8')
# ---- museum
def run_(rm_,bp,x,y,wv,bl,rn):
    P=rampof('8a5cc0',.55,.4);cx=304;bl(rn(cx-34,232,cx+38,346,2),.76);m=rn(cx-36,228,cx+36,342,2);t=np.full(y.shape,3.)+wv;rug_(rm_,m,P,t,0);e=np.minimum(x-(cx-36),cx+35-x);rug_(rm_,m&(e>=4)&(e<8),GD,np.full(y.shape,3.6),wv*.5);d=(np.abs((x-cx)//2)+np.abs(((y-228)%38)//2-9));rug_(rm_,m&(d<7),GD,np.full(y.shape,3.4),wv);rug_(rm_,m&(d<4),P,np.full(y.shape,4.4),wv*.5);rug_(rm_,m&(e<2),P,np.full(y.shape,1.6),0)
C=[(48,288),(112,288),(176,288),(432,288),(496,288),(560,288),(48,380),(560,380)]
I=[('m_wall',30,134,0,4),('m_pillar',88,166,18,0),('m_pillar',520,166,18,0),('m_counter',304,222,52,0)]+[('m_case%d'%i,x,f,17,0) for i,(x,f) in enumerate(C)]+[('m_globe',144,378,14,0),('m_clock',472,160,17,0),('m_bench',470,374,48,0),('m_pot',228,376,16,0),('m_pot',384,376,16,0)]
shop_('museum',120,1440,608,420,tiles_(608,420,'eedcb8','d4b288',36,26,9),'7c4c2c',I,('8a5cc0','f0b838'),bxs([(88,166,20,20),(520,166,20,20),(304,222,56,20)]+[(x,f,20,16) for x,f in C]+[(144,378,18,16),(472,160,20,20),(470,374,50,16),(228,376,20,14),(384,376,20,14)]),[(150,215,130,330,2),(458,215,130,330,2),(304,300,130,360,2)]+[(x,y,96,190,2) for x,y in ((112,300),(496,300),(80,384),(530,384))],run_,'d8b888')
# ---- cafe
def orug(rm_,x,y,wv,bl):
    O_=rampof('e07830',.55,.4);X2_=(x//2)*2+1-392;Y2_=(y//2)*2+1-262;bl(((X2_/98.)**2+((Y2_-4)/38.)**2)<1,.76);d=np.sqrt((X2_/96.)**2+(Y2_/36.)**2)
    for r_,rp,t in ((1,CR,2.6),(.95,O_,3.),(.80,CR,3.2),(.74,O_,2.4),(.50,CR,3.),(.44,O_,3.)): rug_(rm_,d<r_,rp,np.full(y.shape,t),wv)
T_=[('k_table0',392,262),('k_table1',100,356),('k_table2',424,360)];S_=[(340,258),(444,258),(48,352),(152,352),(372,356),(476,356)]
I=[('k_wall',30,134,0,4),('k_stove1',64,164,34,0),('k_stove2',134,164,34,0),('k_fridge',192,152,17,0),('k_shelf',352,152,34,0),('k_lamp',490,164,14,0),('k_counter',144,232,84,0),('k_pot',216,378,16,0),('hang',300,168,8,2),('hang',404,168,8,2)]+[(k,x,f,24,0) for k,x,f in T_]+[('k_stool',x,f,9,0) for x,f in S_]
shop_('cafe',860,1440,544,420,planks_(544,420,'c07c44',11),'a05c30',I,('f08838','fff0cc'),bxs([(100,164,72,30),(192,152,20,20),(352,152,36,24),(490,164,12,12),(144,232,88,20),(216,378,20,14)]+[(x,f,24,18) for _,x,f in T_]+[(x,f,8,7) for x,f in S_]),[(64,170,18,120,3),(134,170,18,120,3),(490,170,62,190,0),(300,182,86,220,0),(404,182,86,220,0),(272,320,130,360,2),(144,200,110,220,2)],lambda rm_,bp,x,y,wv,bl,rn:orug(rm_,x,y,wv,bl))
# ---- forge
I=[('s_wall',30,134,0,4),('s_forge',84,166,50,0),('s_shelf',288,152,34,0),('s_crates',424,166,22,0),('s_anvil',120,238,14,0),('s_counter',290,252,84,0),('s_barrel',52,256,16,0),('s_bench',82,350,46,0),('s_barrel2',372,350,16,0),('s_sacks',422,348,26,0),('hang',216,168,8,2),('hang',366,168,8,2)]
shop_('smith',1560,940,480,388,slabs_(480,388,'9c9098',6),'7c4c2c',I,('d84838','f0b838'),bxs([(84,166,54,30),(288,152,36,24),(424,166,26,30),(120,238,18,16),(290,252,88,20),(52,256,18,18),(82,350,50,18),(372,350,18,16),(422,348,30,20)]),[(84,186,56,270,3),(120,250,42,60,3),(216,182,86,200,0),(366,182,86,200,0),(270,300,130,380,2),(90,350,110,240,2),(400,350,110,260,2)],None,'b8a8a0')
# ---- carpenter
def wrug(rm_,bp,x,y,wv,bl,rn):
    G=rampof('4c9c6c',.55,.4);X2_=(x//2)*2+1-300;Y2_=(y//2)*2+1-300;bl(((X2_/74.)**2+((Y2_-4)/30.)**2)<1,.74);d=np.sqrt((X2_/72.)**2+(Y2_/29.)**2)
    for r_,rp,t in ((1,CR,2.6),(.93,G,3.),(.74,CR,3.2),(.66,G,2.4),(.40,CR,3.2),(.30,GD,3.6)): rug_(rm_,d<r_,rp,np.full(y.shape,t),wv)
    for i in range(34): px=30+h2_(i,1,8)*110;py=168+h2_(i,2,8)*30;m=(np.abs(x-px)<3)&(np.abs(y-py)<1.6);rug_(rm_,m,rampof('f0cc80'),np.full(y.shape,3.+i%3),0)
I=[('w_wall',30,134,0,4),('w_night',30,134,0,5),('w_bench',84,164,46,0),('w_robe',384,158,34,0),('w_dresser',470,160,34,0),('w_counter',208,232,84,0),('w_timber',52,262,18,0),('w_bed',474,292,34,0),('w_table',74,350,32,0),('w_chair',134,350,12,0),('w_clock',184,378,17,0),('w_sofa',392,382,48,0),('w_lamp',490,378,14,0),('hang',228,170,8,2),('hang',336,170,8,2)]
shop_('carpenter',1540,1440,544,420,planks_(544,420,'dca464',17),'a86838',I,('4c9c6c','f0b838'),bxs([(84,164,50,30),(384,158,36,24),(470,160,36,24),(208,232,88,20),(52,262,20,24),(474,292,38,50),(74,350,34,18),(134,350,14,14),(184,378,20,14),(392,382,50,20),(490,378,12,12)]),[(490,386,62,190,0),(228,184,86,210,0),(336,184,86,210,0),(280,320,130,360,2),(90,330,110,250,2),(470,260,110,240,2)],wrug)
NEW.insert(0,dict(x=RX,y=RY,w=480,h=420,R=rm,N=rn_,boxes=RBOX))
def extend(a,b=None,bg=0):
    o=np.zeros((FULL,W,a.shape[2]),a.dtype);o[:H]=a;o[H:]=bg
    if b is not None:
        for q in NEW: o[q['y']:q['y']+q['h'],q['x']:q['x']+q['w']]=np.clip(np.round(q['R' if b is rm else 'N']),0,255)
    return o
ORD=[0,1,2,3,4,5];DOORS=[176,427,752,1395,1764,2025];WINX=[176,216+0,0,0,0,264];NAMES=["Auntie Rosie's store","Dr. Anjali's clinic","Nora's museum","Ravi's kitchen","Mei Lin's forge","Miles' carpentry"]
def roomof(t):
    for i,q in enumerate(NEW):
        if q['y']<=t[5]<q['y']+q['h'] and q['x']-20<=t[1]+t[3]/2<q['x']+q['w']+20: return i+1
    return 0
