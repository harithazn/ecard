from g1 import *
U={}
def u(*ids):
    def d(f):
        for k,i in enumerate(ids):
            n,a=(i if isinstance(i,tuple) else (i,()))
            def go(f=f,a=a):
                s=I();f(s,*a);return s.im
            U[n]=go
        return f
    return d
def label(s,x,y,b,e,r='linen'):s.rc(x,y,b,e,r,4);s.ln(r,2,(x,e),(b,e));s.ln(r,2,(b,y),(b,e))
def spark(s,x,y,r='gold'):s.pts(r,4,(x,y),(x-1,y),(x+1,y),(x,y-1),(x,y+1))
def bot(s,r,c='teak',y=8,neck=2,w=6,t=2):
    s.box(12-neck,1,11+neck,3,c,lo=1,base=2,hi=3);s.box(12-neck,4,11+neck,y,'lagoon',lo=2,base=3,hi=4);s.poly(r,(12-neck,y),(11+neck,y),(11+w,y+4),(11+w,21),(10+w,22),(13-w,22),(12-w,21),(12-w,y+4),lo=t-1,base=t,hi=min(4,t+1));s.pts('lagoon',4,(13-w,y+6),(13-w,y+7),(13-w,y+8))
@u(('honey',('gold','linen')),('jungle_honey',('clay','leaf')))
def _(s,r,c):
    s.poly(r,(6,7),(17,7),(21,12),(21,18),(17,22),(6,22),(2,18),(2,12),lo=1,base=2,hi=3);s.poly(c,(5,2),(18,2),(20,5),(17,6),(6,6),(3,5),lo=1,base=2,hi=3);s.ln('berry',2,(5,7),(18,7));s.ln('lagoon',4,(4,11),(3,15))
    for x,y in((8,11),(13,11),(10,15),(15,15),(6,15),(8,19),(13,19)):s.poly(r,(x,y),(x+2,y-1),(x+4,y),(x+4,y+2),(x+2,y+3),(x,y+2),o=P[r][0],flat=1,base=3 if (x+y)%2 else 4)
    if r=='clay':s.poly('bloom',(13,8),(20,9),(17,13),lo=1,base=2,hi=3)
    else:s.e(18,18,2,1,'gold',lo=2,base=3);s.pts(INK,0,(17,18),(19,18));s.pts('linen',4,(18,16),(17,15),(19,15),(20,16))
@u(('kaya_spread',('lime',0)),('fine_kaya',('orchard',1)))
def _(s,r,f):
    s.poly(r,(4,8),(19,8),(21,11),(21,19),(19,22),(4,22),(2,19),(2,11),lo=1,base=3,hi=4);s.box(4,3,19,6,'gold' if f else 'teak',lo=1,base=2,hi=3);label(s,6,10,17,20);s.e(11,16,4,3,'earth',lo=1,base=2,hi=3);s.e(12,16,2,1,'linen',o=None,flat=1,base=4);[s.ln('bloom',2,(12,12),(u,v)) for u,v in((8,11),(16,11),(9,13),(15,13))]
    if f:s.ln('berry',2,(3,8),(20,8));s.poly('berry',(15,8),(20,9),(18,13),(16,11),lo=1,base=2,hi=3);spark(s,20,3)
def cheese(s,r,h,rind=None):
    s.poly(r,(2,11),(14,5),(21,10),(21,18),(2,20),lo=1,base=3,hi=4);s.poly(r,(2,11),(14,5),(21,10),o=P[r][0] if r!='linen' else P['linen'][0],flat=1,base=4);[ (s.e(x,y,a,b,r,o=P[r][1],flat=1,base=1 if r!='linen' else 0)) for x,y,a,b in h]
    if rind:s.ln(rind,2,(14,5),(21,10));s.ln(rind,1,(21,10),(21,18))
@u('fresh_cheese')
def _(s):cheese(s,'gold',((6,15,1,1),(12,16,2,1),(17,13,1,1)))
@u('goat_cheese')
def _(s):
    s.box(3,10,20,19,'linen',lo=2,base=3,hi=4);s.e(11,10,9,3,'linen',lo=3,base=4,hi=4);s.ln('teak',2,(3,14),(20,14));s.ln('teak',1,(3,15),(20,15));s.poly('bloom',(8,9),(11,5),(14,8),(12,10),lo=1,base=2,hi=3);s.pts('iris',3,(14,6),(15,7),(8,6))
@u('buffalo_curd')
def _(s):s.poly('clay',(3,10),(20,10),(18,20),(5,20),lo=1,base=2,hi=3);s.e(11,9,9,3,'linen',lo=2,base=4,hi=4);s.poly('gold',(6,8),(12,7),(17,9),(15,13),(14,10),(9,10),o=None,lo=1,base=2,hi=3);s.ln('clay',4,(5,15),(17,15));s.pts('clay',0,(8,17),(11,17),(14,17));s.lim('teak',(15,7),(20,2),w=2,base=3)
@u(('cotton_cloth',('linen','sky',0)),('wool_cloth',('ember','linen',1)),('silk_cloth',('rose','gold',2)),('dyed_cloth',('clay','gold',3)),('songket',('berry','gold',4)),('indigo_batik',('sea','lagoon',5)),('royal_batik',('plum','gold',6)))
def _(s,r,c,k):
    t=4 if r=='linen' else 3 if r=='ember' else 2;s.poly(r,(2,8),(16,4),(21,7),(21,17),(7,21),(2,18),lo=t-1,base=t,hi=min(4,t+1));[s.ln(r,t-2,(3,v),(7,v+2)) for v in(11,14)];[s.ln(r,t-2,(7,v+2),(21,v-2)) for v in(11,14)]
    s.e(4,10,2,2,r,o=P[r][0],lo=t-1,base=t,hi=min(4,t+1));s.pts(r,0,(4,10))
    if k==0:[s.pts(c,2,(u,v)) for u,v in((10,8),(14,7),(18,6),(10,18),(14,17),(18,16))]
    elif k==1:[s.pts(c,2,(u,v),(u+1,v)) for u,v in((10,7),(15,6),(12,9),(17,8),(9,17),(14,16),(18,15),(12,13))]
    elif k==2:s.ln('linen',4,(6,8),(16,5));s.ln('linen',4,(9,18),(19,15));s.ln(c,3,(7,19),(21,15))
    elif k==3:[s.ln(('gold','jade','iris')[i],2,(8+i*4,8-i),(8+i*4,20-i)) for i in(0,1,2)]
    elif k==4:
        for u in range(9,21,3):v=17-(u-9)//4;s.pts(c,3,(u,v),(u+1,v-1),(u+1,v+1),(u,v-9),(u+1,v-10));s.pts(c,4,(u+1,v))
        s.ln(c,2,(7,20),(21,16))
    else:
        for u,v in((10,8),(15,7),(12,18),(17,16),(19,8)):s.pts(c,3,(u,v-1),(u-1,v),(u+1,v),(u,v+1));s.pts('linen',4,(u,v))
        s.ln(c,2,(7,20),(21,16))
        if k==6:s.poly('gold',(12,11),(15,10),(16,13),(13,14),lo=2,base=3,hi=4)
def sack(s,r,ic,ct='linen'):
    s.poly(r,(5,7),(18,7),(21,14),(20,21),(3,21),(2,14),lo=1,base=2 if r!='linen' else 3,hi=3 if r!='linen' else 4);s.poly(ct,(5,6),(7,2),(16,2),(18,6),lo=1,base=3,hi=4);s.ln('teak',2,(5,7),(18,7));ic(s)
@u('ground_coffee')
def _(s):
    s.poly('batik',(4,4),(19,4),(20,21),(3,21),lo=0,base=0,hi=1);s.poly('batik',(4,4),(6,1),(17,1),(19,4),lo=0,base=1,hi=2);label(s,6,8,17,18);s.e(11,13,4,3,'earth',lo=0,base=1,hi=2);s.ln('linen',2,(8,14),(14,12));s.ln('gold',3,(4,6),(19,6))
    for x,y in((4,20),(20,19)):s.e(x,y,2,2,'earth',lo=0,base=1,hi=2);s.ln('earth',3,(x-1,y+1),(x+1,y-1))
@u('dried_tea')
def _(s):s.box(4,6,19,21,'jade',lo=1,base=2,hi=3);s.box(3,3,20,6,'gold',lo=1,base=2,hi=4);s.e(11,14,5,5,'linen',lo=3,base=4,hi=4);s.poly('bloom',(8,17),(9,12),(14,10),(14,14),(11,17),o=None,lo=1,base=2,hi=3);s.ln('fern',1,(8,17),(13,12));s.ln('gold',3,(4,20),(19,20))
@u('cocoa_powder')
def _(s):s.box(4,5,19,21,'clay',lo=0,base=1,hi=2);s.e(11,5,8,2,'slate',lo=2,base=3,hi=4);s.e(11,5,6,1,'earth',o=None,lo=0,base=1,hi=2);label(s,5,10,18,18);em(s,'cacao',7,10);s.ln('gold',3,(4,20),(19,20))
def fish(s,r,k):
    s.box(2,16,21,20,'teak',lo=1,base=2,hi=3);s.poly(r,(3,12),(7,8),(13,7),(17,10),(21,6),(21,16),(17,13),(12,16),(6,15),lo=1,base=2,hi=3);s.pts('linen',4,(6,11));s.pts(INK,0,(6,11));[s.ln(r,0,(x,9),(x+1,14)) for x in(9,12,15)];s.ln(r,4,(8,9),(12,8))
    [s.pts('linen',3,(x,y),(x+1,y-1),(x,y-2)) for x,y in((7,5),(13,4))]
    if k:s.poly('bloom',(14,17),(18,14),(20,17),lo=1,base=2,hi=4);s.e(5,17,2,1,'gold',lo=2,base=3,hi=4)
    if k>1:s.ln('gold',3,(2,16),(21,16));s.ln('gold',2,(2,20),(21,20));s.poly('gold',(4,7),(4,3),(6,5),(8,2),(10,5),(12,3),(11,7),lo=1,base=3,hi=4)
@u(('smoked_fish',('earth',0)),('fine_smoked_fish',('clay',1)),('royal_smoked_fish',('berry',2)))
def _(s,r,k):fish(s,r,k)
@u('coconut_milk')
def _(s):s.poly('linen',(6,7),(17,7),(18,10),(18,22),(5,22),(5,10),lo=2,base=4,hi=4);s.poly('linen',(6,6),(9,2),(17,2),(17,6),lo=2,base=3,hi=4);s.rc(6,13,17,20,'sea',3);em(s,'coconut',7,12)
@u('coconut_oil')
def _(s):bot(s,'lagoon',t=3);s.rc(7,15,16,21,'gold',4);s.ln('gold',3,(7,15),(16,15));em(s,'coconut',7,12)
@u('peanut_oil')
def _(s):bot(s,'sand','berry',t=2);label(s,7,12,16,21);em(s,'peanut',7,12)
@u('cooking_oil')
def _(s):
    s.box(10,1,14,3,'berry',lo=1);s.poly('gold',(9,5),(15,5),(19,9),(19,22),(4,22),(4,9),lo=1,base=3,hi=4);s.rc(15,10,17,15,INK,0);s.ln('gold',4,(6,9),(6,15));s.e(10,17,4,3,'berry',lo=1,base=2,hi=3);s.pts('gold',4,(10,14),(9,16),(10,16),(11,16),(9,17),(10,17),(11,17),(10,18));s.pts('gold',2,(13,20))
@u('palm_sugar')
def _(s):
    for x,y in((8,17),(16,17),(12,11)):s.poly('earth',(x-5,y+3),(x-4,y-3),(x+4,y-3),(x+5,y+3),lo=1,base=2,hi=3);s.e(x,y-3,4,1,'earth',o=None,lo=3,base=4,hi=4)
    s.lim('bloom',(3,18),(20,18),w=1,base=2);s.pts('bloom',4,(19,16),(20,15))
@u('milled_rice')
def _(s):
    sack(s,'reed',lambda s:0);s.e(11,5,6,2,'linen',lo=3,base=4,hi=4);label(s,7,11,16,19);[s.ln('sand',2,(11,18),(x,y)) for x,y in((8,13),(11,12),(14,13))];[s.pts('sand',3,p) for p in((8,14),(9,13),(12,13),(14,14),(13,12))]
    [s.pts('linen',4,p) for p in((3,22),(6,23),(19,22),(16,23))]
@u(('rice_flour',('sky','naga')),('wheat_flour',('sand','w')),('tapioca_flour',('rose','t')))
def _(s,r,k):
    s.poly('linen',(4,5),(19,5),(20,21),(3,21),lo=2,base=3,hi=4);s.poly('linen',(4,4),(6,1),(17,1),(19,4),lo=1,base=2,hi=4);s.rc(4,8,19,18,r,2);s.ln(r,3,(4,8),(19,8));s.ln(r,1,(4,18),(19,18))
    if k=='t':em(s,'cassava',7,9)
    else:
        for d,(x,y) in enumerate(((11,9),(8,11),(14,11),(9,13),(13,13))):s.poly('linen' if k=='naga' else 'gold',(x-1,y+1),(x,y-1),(x+1,y+1),(x,y+2),o=None,flat=1,base=4)
        s.ln('bloom',2,(11,11),(11,17))
    s.pts('linen',4,(2,22),(4,23),(20,22),(21,23))
@u('tofu')
def _(s):
    s.box(3,17,20,20,'teak',lo=1,base=2,hi=3);s.poly('linen',(3,9),(8,5),(20,5),(20,13),(16,16),(3,16),lo=2,base=3,hi=4);s.poly('linen',(3,9),(8,5),(20,5),(15,9),o=None,flat=1,base=4);s.ln('linen',1,(3,9),(15,9));s.ln('linen',1,(15,9),(15,16));s.ln('linen',1,(15,9),(20,5));s.pts('bloom',2,(9,6),(12,7),(14,6),(10,8));s.pts('berry',2,(12,5))
@u('tempeh')
def _(s):
    s.poly('bloom',(1,18),(6,21),(21,20),(22,16),(12,15),lo=1,base=2,hi=3);s.poly('reed',(3,9),(8,5),(20,5),(20,14),(16,18),(3,18),lo=1,base=3,hi=4);[s.pts('sand',1,(x,y),(x+1,y)) for x,y in((5,11),(9,12),(12,10),(6,15),(11,15),(14,13),(9,7),(14,6),(17,9),(18,12))];[s.pts('linen',4,(x,y)) for x,y in((7,10),(10,14),(5,13),(13,8),(16,12))]
@u('soy_sauce')
def _(s):bot(s,'ember','berry',t=1);label(s,7,12,16,20,'berry');s.rc(7,12,16,20,'berry',2);em(s,('podb','gold','bloom'),7,12)
@u('fish_sauce')
def _(s):bot(s,'clay','sea',t=2);label(s,7,13,16,20);s.poly('sea',(8,17),(10,15),(13,17),(15,15),(15,19),(13,17),(10,19),o=None,lo=1,base=2,hi=3)
@u('shrimp_paste')
def _(s):
    s.poly('plum',(4,8),(19,8),(20,20),(18,22),(5,22),(3,20),lo=1,base=2,hi=3);s.box(4,4,19,7,'gold',lo=1,base=2,hi=4);label(s,6,10,17,20);[s.pts('clay',3 if i<5 else 2,p) for i,p in enumerate(((8,12),(9,11),(10,11),(11,11),(12,11),(13,12),(14,13),(14,14),(14,15),(13,16),(12,17),(11,17),(12,12),(13,13),(13,14),(13,15),(12,16),(10,18),(9,18)))];s.pts(INK,0,(9,12));s.pts('clay',2,(7,11),(7,13),(11,13),(12,14))
@u('charcoal_block')
def _(s):
    for q in(((2,15),(6,11),(12,13),(12,19),(5,21)),((11,15),(16,11),(21,14),(20,20),(13,21)),((6,9),(11,4),(17,7),(16,13),(9,14))):s.poly('slate',*q,lo=0,base=0,hi=2)
    s.pts('ember',3,(9,8),(15,14),(6,14));s.pts('berry',3,(12,14),(11,16));s.pts('gold',2,(12,15))
@u('sugar')
def _(s):
    s.poly('sky',(4,6),(19,6),(20,21),(3,21),lo=0,base=1,hi=2);s.poly('linen',(4,5),(7,2),(16,2),(19,5),lo=2,base=4,hi=4);s.poly('linen',(8,12),(12,9),(16,11),(16,16),(12,18),(8,16),o=P['sea'][0],lo=2,base=3,hi=4);s.ln('linen',1,(12,13),(12,17));s.ln('linen',1,(8,12),(12,13));s.ln('linen',1,(12,13),(16,11));spark(s,18,3,'linen')
@u('sea_salt')
def _(s):
    s.poly('teak',(2,14),(21,14),(18,21),(5,21),lo=1,base=2,hi=3);s.poly('linen',(3,14),(8,8),(11,5),(15,9),(20,14),lo=2,base=4,hi=4);[s.pts('lagoon',3,p) for p in((9,11),(12,8),(15,12),(7,13),(12,13))];s.lim('teak',(16,9),(21,4),w=2,base=3)
@u(('rice_noodles',('linen','sky')),('egg_noodles',('gold','berry')))
def _(s,r,c):
    s.e(11,13,9,7,r,lo=2 if r=='linen' else 1,base=3,hi=4)
    for d in(0,3,6):s.ln(r,1,(3+d,16-d//2),(11+d,7+d//3));
    s.ln(r,1,(6,18),(17,11));s.ln(r,4,(4,12),(11,18));s.ln(r,4,(9,7),(18,14));s.rc(9,5,13,21,c,2);s.ln(c,3,(9,5),(9,20));s.ln(c,1,(13,5),(13,20));s.rc(8,6,8,20,INK,0);s.rc(14,6,14,20,INK,0)
@u('vinegar')
def _(s):bot(s,'lagoon',t=4,w=5);s.rc(8,12,15,21,'lagoon',3);label(s,8,14,15,20);s.pts('bloom',2,(11,15),(12,15),(11,16));s.pts('gold',2,(10,17),(11,17),(12,17),(13,17),(11,18),(12,18))
@u('black_vinegar')
def _(s):s.poly('ember',(7,6),(16,6),(20,11),(20,18),(17,22),(6,22),(3,18),(3,11),lo=0,base=1,hi=2);s.box(8,2,15,5,'berry',lo=1,base=2,hi=3);s.poly('berry',(12,9),(18,15),(12,21),(6,15),lo=1,base=2,hi=3);s.ln('gold',3,(10,15),(14,15));s.ln('gold',3,(12,13),(12,18));s.pts('gold',3,(10,18),(14,18))
@u('vintage_fish_sauce')
def _(s):bot(s,'batik','gold',t=1);label(s,7,13,16,20,'sand');s.poly('berry',(8,17),(10,15),(13,17),(15,15),(15,19),(13,17),(10,19),o=None,flat=1,base=1);s.e(17,11,2,2,'berry',lo=1,base=2,hi=3);s.ln('gold',3,(9,8),(15,8))
@u('curry_powder')
def _(s):
    s.poly('teak',(2,13),(21,13),(17,21),(6,21),lo=1,base=2,hi=3);s.poly('clay',(3,13),(8,8),(12,4),(16,9),(20,13),lo=1,base=3,hi=4);s.poly('gold',(5,13),(9,9),(12,12),(12,13),o=None,lo=2,base=3,hi=4);em(s,'red_chili',13,1);s.pts('bloom',3,(4,10),(5,9),(5,10))
@u('butter')
def _(s):s.poly('sky',(1,17),(22,17),(19,21),(4,21),lo=1,base=2,hi=4);s.poly('gold',(4,10),(8,7),(20,7),(20,13),(17,16),(4,16),lo=2,base=3,hi=4);s.poly('gold',(4,10),(8,7),(20,7),(16,10),o=None,flat=1,base=4);s.ln('gold',2,(8,10),(8,16));s.poly('gold',(4,10),(7,10),(6,13),(3,16),lo=2,base=4,hi=4) if 0 else s.ln('gold',1,(16,10),(16,16))
@u('buffalo_cream')
def _(s):
    s.box(5,7,18,21,'slate',lo=2,base=3,hi=4);s.box(7,3,16,6,'slate',lo=1,base=3,hi=4);s.e(11,3,4,1,'linen',lo=3,base=4);label(s,7,11,16,19,'sky');s.poly('ember',(9,14),(8,12),(10,13),(13,13),(15,12),(14,14),(14,17),(12,18),(11,18),(9,17),o=None,lo=0,base=1,hi=2);s.pts('linen',4,(10,15),(13,15))
@u(('flower_dye',('rose','hibiscus')),('indigo_dye',('sea','butterfly_pea')),('turmeric_dye',('gold','carrot')))
def _(s,r,n):
    s.poly('stone',(3,10),(20,10),(18,21),(5,21),lo=1,base=3,hi=4);s.e(11,10,8,3,r,lo=1,base=2,hi=4);s.poly(r,(15,11),(18,12),(18,17),(16,16),o=None,flat=1,base=2);im=I(11);em(im,n if r!='gold' else ('turnip','sand','earth'),1,1);im.out();s.im.alpha_composite(im.im,(6,0));s.p=s.im.load();s.ln('stone',2,(6,17),(14,17))
@u('country_loaf')
def _(s):s.e(11,14,10,6,'sand',lo=0,base=1,hi=2);[s.poly('sand',(x,17),(x+1,10),(x+3,9),(x+2,17),o=P['sand'][0],flat=1,base=4) for x in(5,10,15)];s.pts('linen',4,(4,12),(9,9),(14,10),(18,13));s.ln('sand',3,(5,10),(8,9))
@u('butter_roti')
def _(s):
    s.poly('linen',(2,18),(21,18),(18,21),(5,21),lo=1,base=3,hi=4)
    for y in(16,13,10):s.e(11,y,9,3,'sand',lo=1,base=3,hi=4);s.pts('sand',1,(6,y),(12,y+1),(16,y-1));s.pts('sand',0,(9,y-1))
    s.poly('gold',(9,7),(11,5),(15,6),(15,9),(11,10),lo=2,base=3,hi=4)
@u('coconut_bun')
def _(s):s.e(11,13,9,7,'sand',lo=0,base=2,hi=3);s.poly('linen',(5,9),(9,6),(15,6),(18,10),(15,12),(12,10),(9,13),(6,12),o=P['sand'][1],lo=2,base=4,hi=4);[s.pts('linen',4,p) for p in((4,14),(17,14),(8,16),(14,15),(11,14))]
@u('jam_pastry')
def _(s):s.poly('sand',(11,2),(21,12),(11,21),(2,12),lo=1,base=3,hi=4);s.poly('berry',(11,8),(15,12),(11,16),(7,12),lo=1,base=2,hi=4);[s.ln('sand',1,a,b) for a,b in(((11,3),(11,7)),((3,12),(6,12)),((20,12),(16,12)),((11,20),(11,17)))];[s.pts('linen',4,p) for p in((8,7),(15,8),(7,16),(14,17))]
@u('cheese_bread')
def _(s):s.poly('sand',(3,18),(3,12),(7,7),(16,7),(20,12),(20,18),(17,20),(6,20),lo=0,base=2,hi=3);s.poly('gold',(4,12),(8,8),(15,8),(19,12),(18,17),(16,13),(14,18),(11,13),(8,16),(6,13),o=P['gold'][1],lo=2,base=3,hi=4);s.pts('clay',2,(9,10),(13,11),(16,10))
@u('cassava_crackers')
def _(s):
    s.poly('jade',(2,14),(21,14),(18,21),(5,21),lo=1,base=2,hi=3)
    for x,y in((6,11),(16,11),(11,8)):s.e(x,y,5,4,'linen',lo=1,base=3,hi=4);s.pts('sand',2,(x-2,y),(x+1,y-2),(x+2,y+1),(x,y+1))
    s.rc(3,14,20,15,'jade',3);s.ln('gold',3,(4,18),(19,18))
@u('spice_biscuits')
def _(s):
    for x,y in((8,8),(15,11),(8,16)):s.e(x,y,5,4,'earth',lo=1,base=3,hi=4);s.pts('clay',1,(x-2,y-1),(x+2,y),(x,y+2),(x,y-1));s.pts('linen',4,(x-1,y+1),(x+1,y-2))
    s.pts('batik',1,(19,19),(20,20),(18,20),(21,18))
def cake(s,r,ic,y=10):
    s.e(11,20,10,2,'linen',lo=2,base=3,hi=4);s.box(4,y,19,19,r,lo=1,base=2,hi=3);s.e(11,y,8,2,ic,lo=2,base=3,hi=4)
@u('chocolate_cake')
def _(s):cake(s,'earth','batik');s.e(11,10,8,2,'earth',lo=0,base=0,hi=1);[s.ln('earth',0,(x,11),(x,h)) for x,h in((5,14),(8,13),(11,15),(14,13),(17,15))];s.ln('linen',3,(4,16),(19,16));s.e(11,7,2,2,'berry',lo=1,base=2,hi=4);s.pts('bloom',2,(12,4),(13,3));s.pts('linen',4,(6,10),(16,10))
@u('island_fruitcake')
def _(s):cake(s,'sand','linen');[s.ln('linen',4,(x,11),(x,h)) for x,h in((5,14),(9,13),(13,15),(17,13))];[s.e(x,y,1,1,r,lo=2,base=3,hi=4) for x,y,r in((6,9,'berry'),(10,10,'bloom'),(14,9,'gold'),(17,10,'rose'),(12,7,'clay'))];s.pts('berry',2,(7,17),(14,17));s.pts('bloom',2,(10,16),(17,17))
@u('wedding_tower_cake')
def _(s):
    s.e(11,21,10,1,'gold',lo=1,base=3)
    for x,y,b,e in((2,15,21,20),(5,10,18,14),(8,6,15,9)):s.box(x,y,b,e,'linen',lo=2,base=4,hi=4);[s.pts('rose',3,(u,y+1),(u+1,y+2)) for u in range(x+1,b,4)];s.ln('gold',3,(x,e),(b,e))
    s.pts('rose',2,(10,3),(12,3),(9,2),(10,2),(11,3),(12,2),(13,2),(10,4),(11,4),(12,4),(11,5));s.pts('rose',3,(9,3),(10,3));s.pts('rose',2,(4,14),(18,14),(7,9),(16,9))
@u('mango_yoghurt')
def _(s):s.poly('lagoon',(4,6),(19,6),(17,21),(6,21),lo=2,base=3,hi=4);s.poly('linen',(5,8),(18,8),(17,14),(6,14),o=None,lo=2,base=4,hi=4);s.poly('gold',(6,14),(17,14),(16,20),(7,20),o=None,lo=1,base=2,hi=3);s.e(11,5,8,2,'linen',lo=3,base=4,hi=4);[s.box(x,y,x+1,y+1,'gold',lo=2,base=3,hi=4) for x,y in((8,3),(12,2))];s.pts('bloom',2,(15,3),(16,2),(16,3));s.pts('bloom',3,(17,1),(17,2));s.ln('lagoon',4,(5,8),(7,18))
@u('reserve_cordial')
def _(s):bot(s,'plum','gold',t=1);label(s,7,12,16,20,'sand');em(s,'grapes',7,12);s.e(17,10,2,2,'berry',lo=1,base=2,hi=3);s.ln('gold',3,(8,9),(15,9));s.pts('berry',2,(16,13),(18,13),(18,14))
@u('aged_village_cheese')
def _(s):s.box(2,10,21,19,'clay',lo=0,base=1,hi=2);s.e(11,10,10,4,'clay',lo=1,base=2,hi=3);s.poly('gold',(11,10),(21,9),(21,19),(13,20),lo=2,base=3,hi=4);s.ln('gold',1,(11,10),(13,20));s.pts('gold',1,(16,13),(17,13),(18,17),(15,17));s.e(6,9,2,1,'linen',o=None,lo=3,base=4);s.ln('clay',0,(3,14),(10,15))
@u('cave_goat_cheese')
def _(s):cheese(s,'linen',((5,15,1,1),(11,14,2,1),(16,15,1,1)),'slate');[s.pts('river',2,p) for p in((8,13),(9,14),(14,12),(15,11),(18,13),(8,17),(13,17),(10,9),(15,8))];[s.pts('jade',2,p) for p in((9,13),(14,11),(18,14),(13,18))]
@u('beetle_lacquer')
def _(s):s.poly('jade',(4,8),(19,8),(20,20),(18,22),(5,22),(3,20),lo=1,base=2,hi=4);s.box(5,4,18,7,'slate',lo=0,base=1,hi=3);s.e(11,15,4,5,'gold',lo=1,base=2,hi=4);s.ln(INK,0,(11,12),(11,20));s.e(11,10,2,1,'gold',lo=0,base=1);[s.pts('gold',1,(x,y)) for x,y in((6,13),(6,16),(6,19),(16,13),(16,16),(16,19))]
@u('wing_shimmer')
def _(s):
    bot(s,'iris','gold',t=3,w=7);s.poly('lagoon',(11,17),(6,13),(6,17),(8,19),(6,21),(10,20),o=P['iris'][0],lo=3,base=4,hi=4);s.poly('lagoon',(13,17),(18,13),(18,17),(16,19),(18,21),(14,20),o=P['iris'][0],lo=2,base=3,hi=4);s.ln(INK,0,(12,15),(12,20));s.pts('rose',3,(8,16),(16,16));spark(s,4,6);spark(s,19,4,'linen')
@u('crawler_wax')
def _(s):
    s.poly('gold',(5,13),(9,10),(20,10),(20,17),(16,20),(5,20),lo=1,base=2,hi=3);s.poly('gold',(5,13),(9,10),(20,10),(16,13),o=None,flat=1,base=4);s.ln('gold',1,(16,13),(16,20));s.poly('orchard',(2,10),(6,5),(15,4),(18,8),(12,11),(4,13),lo=1,base=3,hi=4);s.e(9,7,2,1,'earth',o=None,flat=1,base=0);s.pts('earth',0,(6,7),(7,9),(11,8),(12,6))
@u('writing_ink')
def _(s):s.poly('sea',(4,12),(8,9),(15,9),(19,12),(19,21),(4,21),lo=0,base=0,hi=2);s.box(8,6,15,8,'gold',lo=1,base=2,hi=4);label(s,7,14,16,19);s.ln('sea',0,(8,17),(10,15));s.ln('sea',0,(10,15),(12,18));s.ln('sea',0,(12,18),(15,15));s.poly('linen',(14,7),(17,2),(22,1),(20,6),(16,9),lo=2,base=4,hi=4);s.ln('linen',1,(14,8),(21,2))
@u('foragers_tea')
def _(s):
    s.poly('leaf',(4,9),(17,9),(16,18),(13,21),(8,21),(5,18),lo=1,base=3,hi=4);s.lim('leaf',(18,11),(21,12),(20,16),(16,17),w=1,base=2);s.e(10,9,7,2,'clay',lo=1,base=2,hi=4);s.poly('bloom',(8,9),(10,7),(13,8),(11,10),lo=2,base=3,hi=4);[s.pts('linen',4,p) for p in((7,5),(8,4),(7,3),(13,5),(14,4),(13,3),(13,2))];s.ln('leaf',4,(7,13),(7,17));s.poly('linen',(10,13),(13,12),(13,16),(10,17),o=None,flat=1,base=4)
@u('peacock_fan')
def _(s):
    for a in range(-70,71,20):
        x=round(11.5+11*math.sin(math.radians(a)));y=round(18-13*math.cos(math.radians(a)));s.lim('jade',(12,19),((x+12)//2,(y+18)//2),(x if x<21 else 20,max(3,y)),w=2,lo=1,base=2,hi=3)
    for a in range(-70,71,20):
        x=round(11.5+9.5*math.sin(math.radians(a)));y=round(18-12*math.cos(math.radians(a)));s.e(x,max(4,y),1,2,'gold',o=P['jade'][0],lo=2,base=3,hi=4);s.pts('sea',1,(x,max(4,y)),(x,max(4,y)+1))
    s.lim('teak',(12,17),(12,22),w=2,base=3);s.pts('berry',2,(12,18),(11,18))
def ring(s,x,y,a,b,r,w=2,t=2):
    m=s.mask('e',x,y,a,b);k=s.mask('e',x,y,a-w,b-w).load();q=m.load()
    for i in range(s.w):
        for j in range(s.h):
            if k[i,j]:q[i,j]=0
    s.part(m,r,lo=t-1,base=t,hi=min(4,t+2))
@u('lucky_anklet')
def _(s):
    ring(s,11,10,9,6,'gold',2);[ (s.e(x,y,1,1,r,lo=1,base=2,hi=4)) for x,y,r in((3,13,'berry'),(7,16,'jade'),(15,16,'jade'),(19,13,'berry'))];s.ln('gold',2,(11,17),(11,18));s.e(11,20,2,2,'gold',lo=1,base=3,hi=4);s.pts(INK,0,(11,21))
@u('pearl_choker')
def _(s):
    for a in range(-20,201,22):x=round(11.5+8.5*math.cos(math.radians(a)));y=round(8+7*math.sin(math.radians(a)));s.e(x,y,1,1,'linen',lo=2,base=4,hi=4);s.pts('rose',4,(x+1,y+1))
    s.poly('sea',(9,15),(14,15),(15,18),(12,22),(8,18),lo=1,base=3,hi=4);s.ln('gold',3,(9,15),(14,15))
@u('specimen_frame')
def _(s):s.box(2,3,21,20,'teak',lo=1,base=2,hi=4);s.rc(4,5,19,18,INK,0);s.rc(5,6,18,17,'linen',4);s.poly('sea',(11,11),(7,7),(6,11),(9,13),(7,16),(11,14),o=None,lo=1,base=2,hi=4);s.poly('sea',(12,11),(16,7),(17,11),(14,13),(16,16),(12,14),o=None,lo=1,base=2,hi=4);s.ln(INK,0,(11,9),(11,15));s.pts('gold',3,(8,10),(15,10));s.rc(9,17,14,17,'gold',2)
@u('beach_mosaic_kit')
def _(s):
    s.box(2,6,21,20,'teak',lo=1,base=2,hi=3);s.rc(4,8,19,18,'lagoon',4);c=('sea','jade','rose','gold','river','clay','linen');[s.rc(x,y,x+1,y+1,c[(x*3+y*5+x*y)%6],3 if (x+y)%4 else 2) for y in range(8,18,3) for x in range(4,20,3)];s.poly('rose',(14,8),(16,3),(19,3),(21,8),(18,10),lo=1,base=3,hi=4);s.ln('rose',2,(16,4),(16,8));s.ln('rose',2,(19,4),(19,8))
@u('glazed_jar')
def _(s):s.poly('sea',(8,5),(15,5),(16,8),(20,12),(19,18),(15,22),(8,22),(4,18),(3,12),(7,8),lo=1,base=2,hi=4);s.box(7,2,16,4,'clay',lo=1,base=2,hi=3);s.poly('jade',(3,12),(6,16),(9,13),(12,17),(15,13),(18,16),(20,12),(16,8),(7,8),o=None,lo=2,base=3,hi=4);s.ln('linen',4,(6,11),(5,13));s.ln('gold',3,(8,20),(15,20))
@u('canned_sardines')
def _(s):
    s.poly('slate',(2,12),(20,12),(21,15),(19,20),(4,20),(2,17),lo=2,base=3,hi=4);s.e(11,12,9,3,'gold',lo=1,base=1,hi=2)
    for x in(6,11,16):s.poly('river',(x-3,13),(x-1,10),(x+1,10),(x+2,13),o=P['sea'][0],lo=2,base=3,hi=4);s.pts(INK,0,(x,11))
    s.poly('slate',(3,8),(5,3),(19,3),(20,8),(16,10),(6,10),lo=2,base=4,hi=4);s.rc(6,5,17,7,'berry',2);s.pts('linen',4,(9,6),(10,6),(11,6),(12,6),(14,5),(14,7));s.rc(4,16,19,18,'berry',2)
@u('dusk_window')
def _(s):
    s.poly('teak',(3,22),(3,8),(7,3),(11,1),(16,3),(20,8),(20,22),lo=1,base=2,hi=3);s.poly('iris',(5,20),(5,9),(8,5),(11,3),(15,5),(18,9),(18,20),flat=1,base=1);s.poly('plum',(5,13),(18,13),(18,16),(5,16),o=None,flat=1,base=2);s.rc(5,16,18,18,'clay',3);s.rc(5,19,18,20,'sea',1);s.e(11,15,3,3,'gold',o=None,lo=2,base=3,hi=4);s.rc(5,18,18,20,'sea',1);s.ln('gold',3,(9,19),(14,19));s.ln(INK,0,(11,3),(11,11));s.ln(INK,0,(5,10),(18,10));s.pts('linen',4,(7,8),(15,7),(9,6));s.ln(INK,0,(5,17),(18,17))
@u('gem_lamp')
def _(s):s.poly('teak',(6,22),(8,19),(15,19),(17,22),lo=1,base=2,hi=4);s.poly('jade',(8,18),(4,11),(8,3),(11,1),(15,3),(19,11),(15,18),lo=1,base=2,hi=4);s.poly('gold',(9,15),(8,10),(11,6),(14,10),(14,15),o=None,lo=3,base=4,hi=4);[s.ln('jade',0,a,b) for a,b in(((8,3),(8,18)),((15,3),(15,18)),((4,11),(8,9)),((15,9),(19,11)))];s.pts('rose',3,(6,9),(17,13));s.pts('iris',3,(17,8),(6,13))
def tin(s,r,ic,l='linen'):
    s.box(3,13,20,20,r,lo=1,base=2,hi=3);s.e(11,12,9,4,l,lo=1,base=3,hi=4);s.e(11,11,7,2,l,o=None,flat=1,base=4);ic(s)
@u('wild_salve')
def _(s):tin(s,'fern',lambda s:(s.poly('leaf',(5,9),(12,4),(20,6),(16,11),(8,12),lo=1,base=3,hi=4),s.ln('leaf',1,(7,10),(18,7)),s.ln('gold',3,(3,17),(20,17)),s.pts('gold',3,(16,4),(17,3),(18,4))),'slate')
@u('spice_balm')
def _(s):tin(s,'clay',lambda s:(em(s,'red_chili',7,3),s.ln('gold',3,(3,17),(20,17)),s.pts('gold',4,(5,7),(18,8),(16,5))),'sand')
@u('lotus_soap')
def _(s):
    s.poly('jade',(1,18),(22,18),(19,21),(4,21),lo=1,base=2,hi=3);s.poly('rose',(4,11),(7,8),(17,8),(20,11),(20,17),(4,17),lo=2,base=3,hi=4);em(s,('lotus','linen','jade'),7,8);[s.e(x,y,1,1,'sky',lo=2,base=4,hi=4) for x,y in((5,5),(17,4),(20,7))];s.e(9,3,2,2,'sky',lo=2,base=4,hi=4);s.pts('linen',4,(8,2))
@u('monster_tonic')
def _(s):bot(s,'iris','berry',t=2,w=8);s.poly('gold',(6,15),(9,15),(9,17),(7,17),o=INK,flat=1,base=3);s.poly('gold',(14,15),(17,15),(16,17),(14,17),o=INK,flat=1,base=3);s.pts(INK,0,(8,16),(15,16));s.ln(INK,0,(7,19),(16,19));s.pts('linen',4,(8,20),(10,20),(13,20),(15,20));s.pts('lime',4,(9,6),(12,5),(11,8),(13,11),(9,12))
@u('perfume_of_senja')
def _(s):s.poly('clay',(4,12),(8,9),(15,9),(19,12),(20,19),(16,22),(7,22),(3,19),lo=1,base=2,hi=4);s.poly('plum',(4,17),(19,17),(19,19),(16,22),(7,22),(4,19),o=None,lo=1,base=2,hi=3);s.e(11,15,3,3,'gold',o=None,lo=3,base=3,hi=4);s.ln('plum',2,(5,17),(18,17));s.box(9,6,14,8,'gold',lo=1,base=2,hi=4);s.e(11,3,3,2,'rose',lo=1,base=3,hi=4);s.lim('gold',(15,7),(19,6),w=1,base=3);s.e(20,8,1,2,'berry',lo=1,base=2,hi=3);spark(s,5,5)
@u('healers_kit')
def _(s):s.box(2,8,21,20,'linen',lo=2,base=3,hi=4);s.lim('berry',(8,7),(8,4),(15,4),(15,7),w=1,base=2);s.rc(2,12,21,13,'berry',2);s.e(11,14,4,4,'linen',lo=3,base=4,hi=4);s.rc(11,11,12,17,'berry',2);s.rc(9,13,14,14,'berry',2);s.box(4,11,6,14,'gold',lo=1,base=3);s.box(17,11,19,14,'gold',lo=1,base=3)
@u('elixir_of_long_years')
def _(s):
    s.box(10,1,13,3,'gold',lo=1,base=2,hi=4);s.box(10,4,13,7,'lagoon',lo=2,base=3,hi=4);s.e(11,15,8,7,'gold',lo=1,base=3,hi=4);s.poly('berry',(9,11),(14,11),(14,13),(12,15),(14,17),(14,19),(9,19),(9,17),(11,15),(9,13),lo=1,base=2,hi=3);s.pts('gold',4,(11,18),(12,18),(11,17));s.pts('lagoon',4,(5,12),(4,14),(5,13));spark(s,4,5);spark(s,20,8)
@u('silver_ring')
def _(s):ring(s,11,15,7,6,'slate',2,3);s.poly('sky',(11,2),(16,6),(11,11),(7,6),lo=0,base=2,hi=4);s.pts('linen',4,(10,5),(9,6))
@u('pearl_earrings')
def _(s):
    for x in(6,17):s.lim('gold',(x-2,6),(x,3),(x+2,5),(x+1,9),w=1,base=3);s.poly('gold',(x-2,12),(x,9),(x+3,12),lo=1,base=2,hi=4);s.e(x,16,4,4,'linen',lo=2,base=4,hi=4);s.pts('rose',4,(x+2,18),(x+1,19),(x+3,16));s.pts('linen',4,(x-2,14))
@u('gold_pendant')
def _(s):[s.pts('gold',3 if i%2 else 2,(3+i,2+i*i//9),(20-i,2+i*i//9)) for i in range(9)];s.out();s.poly('gold',(11,10),(16,12),(18,16),(15,21),(8,21),(5,16),(7,12),lo=1,base=2,hi=4);s.e(11,16,3,3,'berry',o=P['gold'][0],lo=1,base=2,hi=4)
@u('rose_gold_bangle')
def _(s):ring(s,11,11,10,8,'clay',3,3);ring(s,11,11,10,8,'rose',3,3);[s.pts('gold',4,p) for p in((3,8),(3,14),(8,19),(15,19),(20,14),(20,8),(8,4),(15,4))];spark(s,18,5,'linen')
@u('peacock_brooch')
def _(s):
    s.poly('jade',(11,8),(4,3),(2,9),(6,14),(11,18),(17,14),(21,9),(19,3),lo=1,base=2,hi=4);[(s.e(x,y,1,1,'gold',o=P['jade'][0],lo=2,base=3,hi=4),s.pts('sea',1,(x,y))) for x,y in((5,7),(18,7),(8,12),(15,12))];s.poly('sea',(9,20),(8,13),(10,8),(10,4),(13,4),(14,9),(15,14),(14,20),lo=1,base=2,hi=4);s.pts('gold',3,(14,5),(15,5));s.pts('gold',4,(10,2),(12,1),(14,2));s.pts('linen',4,(12,5));s.poly('gold',(7,20),(16,20),(14,22),(9,22),lo=1,base=2,hi=4)
@u('coral_comb')
def _(s):s.poly('clay',(3,12),(4,6),(7,8),(8,3),(11,7),(13,2),(15,7),(18,4),(20,8),(20,12),lo=2,base=3,hi=4);s.poly('rose',(3,12),(4,6),(7,8),(8,3),(11,7),(13,2),(15,7),(18,4),(20,8),(20,12),lo=1,base=2,hi=3);[s.lim('rose',(x,13),(x,21),w=1,base=3) for x in range(4,21,4)];s.rc(3,12,20,13,'rose',2);[s.e(x,10,1,1,'linen',lo=2,base=4,hi=4) for x in(7,12,17)]
def crown(s,r,g,k):
    s.poly(r,(2,19),(1,7),(6,12),(11,2),(12,2),(17,12),(22,7),(21,19),lo=2 if r=='slate' else 1,base=3 if r=='slate' else 2,hi=4);s.rc(2,17,21,18,r,4);s.ln(r,1,(2,19),(21,19));s.poly(g,(12,8),(15,12),(12,16),(8,12),lo=1,base=2,hi=4);[s.e(x,y,1,1,'linen' if k else g,lo=2,base=4 if k else 3,hi=4) for x,y in((2,6),(21,6),(11,2))]
@u('moonsilver_tiara')
def _(s):crown(s,'slate','sky',0);spark(s,5,4,'linen')
@u('regalia_of_the_tide')
def _(s):crown(s,'gold','sea',1);s.pts('jade',3,(5,15),(6,15),(17,15),(18,15));[s.pts('river',4,(x,20+(x//2)%2)) for x in range(3,21)];s.rc(3,21,20,22,'sea',2);s.ln('lagoon',4,(3,20),(20,20));s.ln(INK,0,(3,23),(20,23))
def shirt(s,r,t=2):
    s.poly(r,(7,3),(9,5),(14,5),(16,3),(22,8),(19,12),(17,10),(17,21),(6,21),(6,10),(4,12),(1,8),lo=t-1,base=t,hi=min(4,t+1));s.pts(INK,0,(10,4),(11,5),(12,5),(13,4))
@u('village_shirt')
def _(s):shirt(s,'sky');s.ln('linen',4,(11,6),(11,20));s.pts('teak',1,(11,9),(11,13),(11,17));s.rc(13,9,15,12,'sky',1);s.ln('linen',4,(2,9),(4,11));s.ln('linen',4,(21,9),(19,11))
@u('batik_shirt')
def _(s):shirt(s,'sea');[ (s.pts('gold',3,(x,y-1),(x-1,y),(x+1,y),(x,y+1)),s.pts('linen',4,(x,y))) for x,y in((8,10),(14,9),(9,16),(15,15),(19,8),(4,8),(12,19))];s.ln('gold',2,(11,6),(11,20)) if 0 else None;s.ln('gold',2,(6,21),(17,21))
@u('wool_shawl')
def _(s):
    s.poly('batik',(2,4),(21,4),(17,12),(12,19),(11,19),(6,12),lo=1,base=2,hi=3);[s.ln('linen',4,a,b) for a,b in(((4,7),(19,7)),((8,14),(15,14)))];s.ln('gold',3,(6,10),(17,10));[s.pts('linen',4,(x,y),(x,y+1)) for x,y in((3,8),(5,12),(8,16),(11,20),(12,20),(15,16),(18,12),(20,8))]
@u('work_gloves')
def _(s):
    for x,r in((2,1),(12,0)):s.poly('sand',(x+1,9),(x+2,3),(x+3,3),(x+4,7),(x+5,2),(x+6,2),(x+6,7),(x+8,4),(x+9,5),(x+8,12),(x+8,16),(x+2,16),(x+1,13),lo=1,base=2,hi=4);s.box(x+1,17,x+8,20,'berry',lo=1,base=2,hi=3);s.pts('sand',1,(x+3,11),(x+5,11),(x+4,12))
@u('lucky_plush')
def _(s):
    s.poly('rose',(4,6),(5,2),(8,5),(14,5),(17,2),(19,6),(20,11),(17,14),(6,14),(3,11),lo=2,base=3,hi=4);s.poly('rose',(6,14),(17,14),(18,20),(15,22),(8,22),(5,20),lo=2,base=3,hi=4);s.e(11,18,3,2,'linen',o=None,lo=3,base=4);s.pts(INK,0,(8,9),(8,10),(15,9),(15,10));s.e(11,11,2,1,'rose',o=None,flat=1,base=2);s.pts('rose',0,(10,11),(13,11));s.poly('gold',(9,14),(14,14),(12,16),lo=2,base=3,hi=4);s.ln('teak',1,(17,16),(17,19));s.pts('linen',4,(7,8),(14,8))
@u('songket_gown')
def _(s):
    s.poly('berry',(8,2),(10,4),(13,4),(15,2),(19,6),(17,9),(15,8),(14,11),(20,22),(3,22),(9,11),(8,8),(6,9),(4,6),lo=1,base=2,hi=3);s.ln('gold',3,(9,11),(14,11));s.ln('gold',3,(4,21),(19,21));[s.pts('gold',3,(x,y),(x+1,y-1),(x+1,y+1),(x+2,y)) for x,y in((10,14),(7,17),(13,17),(10,19))];s.pts('gold',4,(11,5),(12,6),(10,7),(13,8))
@u('clockwork_buffalo')
def _(s):
    s.poly('gold',(6,8),(16,7),(20,10),(20,16),(6,16),lo=1,base=2,hi=3);[s.box(x,17,x+1,21,'gold',lo=0,base=1,hi=3) for x in(7,11,15,18)];s.e(5,11,3,4,'gold',lo=1,base=2,hi=4);s.lim('slate',(1,8),(2,5),(4,6),w=1,base=3);s.lim('slate',(6,6),(8,4),(9,6),w=1,base=3);s.pts('jade',4,(4,10),(6,10));s.pts(INK,0,(4,13),(6,13));s.e(14,12,3,3,'slate',lo=1,base=3,hi=4);s.pts(INK,0,(14,12));s.lim('slate',(17,6),(17,3),w=1,base=3);s.rc(15,2,19,3,'slate',3);s.rc(14,1,20,1,INK,0) if 0 else None;s.pts(INK,0,(14,2),(14,3),(20,2),(20,3),(15,1),(16,1),(17,1),(18,1),(19,1))
@u('storm_lantern')
def _(s):s.lim('slate',(6,10),(5,5),(11,1),(17,5),(17,10),w=1,base=3);s.box(8,5,15,7,'slate',lo=1,base=2,hi=4);s.poly('gold',(8,8),(15,8),(18,12),(16,17),(7,17),(5,12),lo=2,base=3,hi=4);s.poly('clay',(9,16),(9,13),(11,9),(13,12),(14,16),o=None,lo=2,base=3,hi=4);s.pts('gold',4,(11,14),(12,14),(11,15),(12,15));s.poly('berry',(5,18),(18,18),(20,22),(3,22),lo=1,base=2,hi=3);s.ln('slate',1,(5,12),(5,17));s.ln('slate',1,(18,12),(18,17))
@u('kampung_radio')
def _(s):s.ln('slate',3,(16,6),(21,1));s.pts('berry',3,(21,1));s.box(2,7,21,20,'berry',lo=1,base=2,hi=3);s.e(8,13,4,4,'slate',lo=1,base=2,hi=3);[s.ln('slate',0,(x,10),(x,16)) for x in(6,8,10)];s.rc(14,9,19,12,INK,0);s.rc(15,10,18,11,'gold',4);s.pts('berry',2,(17,10));s.e(15,16,1,1,'gold',lo=1,base=3);s.e(19,16,1,1,'gold',lo=1,base=3);s.ln('gold',3,(3,19),(20,19));s.pts('linen',4,(4,8),(5,8),(6,8))
@u('brass_telescope')
def _(s):
    s.lim('gold',(3,20),(8,15),w=3,lo=0,base=1,hi=3);s.lim('gold',(8,15),(13,10),w=5,lo=1,base=2,hi=4);s.lim('gold',(14,9),(18,5),w=7,lo=1,base=2,hi=4);s.e(19,4,2,3,'sky',lo=1,base=3,hi=4);s.ln('batik',1,(10,9),(15,14));s.ln('batik',1,(9,10),(14,15));s.ln('gold',4,(12,5),(16,2))
def bask(s,L,r='sand',cl=None):
    for a in L:a(s)
    s.poly(r,(2,12),(21,12),(18,21),(5,21),lo=0,base=2,hi=3);[s.ln(r,0,(x,14+(x//3)%2),(x+1,14+(x//3)%2)) for x in range(4,20,3)];[s.ln(r,1,(3,v),(20,v)) for v in(15,18)];[s.pts(r,4,(x,16+(x%2)*3)) for x in range(5,19,2)];s.rc(1,11,22,12,r,3);s.ln(r,1,(1,13),(22,13));s.rc(0,11,0,12,INK,0);s.rc(23,11,23,12,INK,0);s.ln(INK,0,(1,10),(2,10))
    if cl:s.poly(cl,(4,12),(13,12),(11,17),(7,16),lo=1,base=2,hi=3);[s.pts('linen',4,p) for p in((6,13),(8,13),(10,13),(7,14),(9,14),(8,15),(10,15))]
def pic(n,x,y):
    def f(s):
        im=I(11);em(im,n,1,1);im.out();s.im.alpha_composite(im.im,(x,y));s.p=s.im.load()
    return f
@u('breakfast_basket')
def _(s):bask(s,[lambda s:s.e(6,8,4,4,'sand',lo=1,base=3,hi=4),lambda s:s.e(17,9,3,3,'linen',lo=2,base=4,hi=4),lambda s:s.box(10,3,14,11,'sky',lo=2,base=4,hi=4),lambda s:s.rc(10,3,14,4,'berry',2),pic('mango',13,0)],cl='sea')
@u('picnic_hamper')
def _(s):
    s.lim('teak',(4,10),(6,3),(17,3),(19,10),w=2,lo=1,base=2,hi=3);bask(s,[pic('pineapple',2,3),pic('tomato',11,3)],'teak','berry')
@u('garden_gift')
def _(s):bask(s,[pic('hibiscus',0,1),pic('sunflower',7,0),pic('rose',13,2),lambda s:0],'sand');s.poly('rose',(11,15),(7,13),(7,18),lo=1,base=2,hi=3);s.poly('rose',(12,15),(16,13),(16,18),lo=1,base=2,hi=3);s.e(11,15,1,1,'rose',lo=2,base=3,hi=4)
@u('fishers_crate')
def _(s):
    for x,r in((6,'river'),(12,'slate'),(17,'clay')):s.poly(r,(x-3,12),(x-2,5),(x,2),(x+2,5),(x+3,12),lo=1,base=3,hi=4);s.pts(INK,0,(x+1,6))
    s.box(2,11,21,20,'teak',lo=1,base=2,hi=3);[s.ln('teak',0,(2,v),(21,v)) for v in(14,17)];s.box(3,11,5,20,'teak',lo=2,base=3,hi=4);s.box(18,11,20,20,'teak',lo=2,base=3,hi=4);s.poly('sea',(8,16),(11,14),(14,16),(16,14),(16,18),(14,16),(11,18),o=None,flat=1,base=1)
@u('curiosity_cabinet')
def _(s):
    s.box(3,2,20,21,'teak',lo=1,base=2,hi=3);s.rc(5,4,18,19,INK,0);[s.rc(5,v,18,v,'teak',3) for v in(9,14)];s.ln('teak',1,(11,4),(11,19));s.e(8,7,1,1,'linen',lo=2,base=4,hi=4);s.poly('sky',(15,4),(17,6),(15,8),(13,6),o=None,lo=1,base=3,hi=4);s.poly('rose',(7,13),(7,11),(9,10),(10,12),(9,13),o=None,lo=2,base=3,hi=4);s.poly('gold',(13,13),(13,11),(15,12),(17,11),(17,13),o=None,lo=2,base=3);s.poly('jade',(7,18),(7,16),(9,16),(9,18),o=None,lo=2,base=3,hi=4);s.poly('clay',(15,15),(17,18),(13,18),o=None,lo=2,base=3)
@u('tea_ceremony_set')
def _(s):
    s.box(1,18,22,20,'teak',lo=1,base=2,hi=3);s.e(9,12,6,5,'jade',lo=1,base=2,hi=4);s.e(9,7,2,1,'gold',lo=1,base=3);s.lim('jade',(2,9),(4,12),w=1,base=2);s.lim('teak',(5,6),(9,3),(13,6),w=1,base=3);s.poly('jade',(16,13),(22,13),(21,17),(17,17),lo=1,base=3,hi=4);s.ln('leaf',4,(17,13),(21,13));s.pts('linen',4,(18,10),(19,9),(18,8),(7,11),(8,12),(9,11),(8,10),(8,11))
@u('cheese_board')
def _(s):s.e(11,17,10,4,'teak',lo=1,base=2,hi=3);s.poly('gold',(3,13),(10,8),(14,11),(14,16),(3,17),lo=1,base=3,hi=4);s.pts('gold',1,(6,14),(9,15),(11,12));s.e(17,14,3,3,'linen',lo=2,base=4,hi=4);pic('grapes',9,1)(s);s.lim('slate',(3,7),(6,4),w=2,base=3);s.pts('teak',2,(2,8),(1,9))
@u('sunset_banquet_box')
def _(s):
    s.box(2,13,21,20,'berry',lo=1,base=2,hi=3);s.box(3,8,20,12,'berry',lo=1,base=2,hi=3);s.poly('gold',(4,7),(7,3),(16,3),(19,7),lo=1,base=2,hi=4);s.e(11,5,2,2,'clay',lo=2,base=3,hi=4);s.ln('gold',3,(2,16),(21,16));s.ln('gold',3,(3,10),(20,10));s.e(11,15,3,3,'gold',lo=1,base=3,hi=4);s.pts('berry',2,(11,14),(11,15),(10,15),(12,15),(11,16))
@u('royal_dowry_chest')
def _(s):
    s.poly('berry',(2,10),(4,5),(19,5),(21,10),lo=1,base=2,hi=3);s.box(2,11,21,20,'berry',lo=1,base=2,hi=3);[s.rc(x,5 if x>3 else 7,x+1,20,'gold',3) for x in(4,18)];s.ln('gold',2,(2,10),(21,10));s.ln('gold',4,(2,11),(21,11));s.box(10,9,13,14,'gold',lo=1,base=3,hi=4);s.pts(INK,0,(11,11),(12,11),(11,12));[s.pts('gold',4,p) for p in((8,15),(15,15),(8,17),(15,17),(7,16),(16,16))];s.poly('jade',(11,1),(14,3),(11,5),(9,3),lo=1,base=3,hi=4)
@u('trophy_mount')
def _(s):
    s.poly('teak',(3,4),(20,4),(21,12),(12,22),(11,22),(2,12),lo=1,base=2,hi=3);s.lim('linen',(4,3),(6,7),(9,9),w=2,lo=1,base=3,hi=4);s.lim('linen',(19,3),(17,7),(14,9),w=2,lo=1,base=3,hi=4);s.poly('leaf',(8,8),(15,8),(17,12),(14,18),(9,18),(6,12),lo=1,base=3,hi=4);s.pts('gold',3,(8,11),(9,11),(14,11),(15,11));s.pts(INK,0,(9,12),(14,12),(10,16),(13,16));s.pts('linen',4,(9,18),(14,18),(11,18))
@u('felt_slippers')
def _(s):
    for x,y in((2,3),(12,6)):s.poly('rose',(x+2,y),(x+6,y),(x+8,y+4),(x+8,y+12),(x+6,y+14),(x+2,y+14),(x,y+12),(x,y+4),lo=1,base=2,hi=3);s.e(x+4,y+11,2,2,'linen',o=P['rose'][0],lo=2,base=3,hi=4);s.ln('gold',3,(x+1,y+7),(x+7,y+7));s.e(x+4,y+4,1,1,'gold',lo=2,base=3,hi=4)
@u('bone_naga_cloak')
def _(s):
    s.poly('iris',(8,3),(15,3),(20,10),(21,21),(16,22),(12,19),(7,22),(2,21),(3,10),lo=0,base=1,hi=2);s.poly('linen',(7,6),(9,2),(14,2),(16,6),(12,8),lo=1,base=3,hi=4);s.pts('jade',3,(10,4),(13,4));[s.ln('linen',3,(12-w,v),(12+w,v)) for v,w in((11,4),(14,4),(17,3))];s.ln('linen',4,(12,9),(12,18));s.pts('linen',2,(8,12),(16,12),(8,15),(16,15))
@u('navigators_orb')
def _(s):
    s.poly('gold',(6,22),(8,19),(15,19),(17,22),lo=1,base=2,hi=4);s.e(11,10,8,8,'sea',lo=1,base=2,hi=4);s.poly('bloom',(6,6),(10,4),(12,7),(9,11),(6,10),o=None,lo=1,base=2,hi=3);s.poly('bloom',(13,11),(17,10),(16,15),(13,15),o=None,lo=1,base=2,hi=3);s.ln('gold',3,(4,14),(19,6));s.pts('gold',4,(4,14),(19,6),(12,10));spark(s,15,6,'linen')
@u('bath_set')
def _(s):
    bask(s,[lambda s:s.e(6,8,4,3,'sky',lo=1,base=3,hi=4),lambda s:s.e(6,5,3,2,'linen',lo=2,base=4,hi=4),lambda s:s.box(11,4,14,11,'rose',lo=1,base=3,hi=4),lambda s:s.box(12,1,13,3,'gold',lo=1,base=3),lambda s:s.e(18,8,3,3,'jade',lo=1,base=3,hi=4)],'reed');s.pts('sky',4,(4,14),(8,16),(15,14),(19,17))
# gems: outline shape, girdle table shape
GE={}
def gem(n,shape,r,**k):GE['cut_'+n]=lambda:gemd(shape,r,**k)
SH=dict(round=[(7,2),(16,2),(21,7),(21,15),(16,21),(7,21),(2,15),(2,7)],oct=[(6,3),(17,3),(20,6),(20,17),(17,20),(6,20),(3,17),(3,6)],pear=[(11,1),(12,1),(17,9),(19,14),(18,18),(14,22),(9,22),(5,18),(4,14),(6,9)],heart=[(3,5),(6,3),(9,3),(11,6),(12,6),(14,3),(17,3),(20,5),(21,9),(18,15),(12,21),(11,21),(5,15),(2,9)],marq=[(11,1),(12,1),(17,7),(19,11),(17,16),(12,22),(11,22),(6,16),(4,11),(6,7)],oval=[(7,4),(16,4),(21,9),(21,14),(16,19),(7,19),(2,14),(2,9)],tall=[(7,2),(16,2),(18,5),(18,18),(16,21),(7,21),(5,18),(5,5)],kite=[(11,1),(12,1),(20,8),(12,22),(11,22),(3,8)],dia=[(6,4),(17,4),(21,9),(12,21),(11,21),(2,9)],tri=[(11,2),(12,2),(21,18),(19,20),(4,20),(2,18)],hexa=[(11,1),(12,1),(20,6),(20,16),(12,22),(11,22),(3,16),(3,6)],star=[(11,1),(12,1),(15,8),(22,9),(17,14),(19,22),(12,18),(11,18),(4,22),(6,14),(1,9),(8,8)],trap=[(7,4),(16,4),(21,18),(19,20),(4,20),(2,18)],drop=[(11,1),(12,1),(18,10),(19,16),(15,21),(8,21),(4,16),(5,10)])
def gemd(sh,r,cab=0,fx=None,lo=0,t=2,r2=None):
    s=I();q=SH[sh];s.poly(r,*q,lo=max(0,t-1),base=t,hi=min(4,t+1));m=s.mask('p',*q).load();cx,cy=11.5,sum(y for x,y in q)/len(q)
    if not cab:
        k=.55;ins=[(round(cx+(x-cx)*k),round(cy+(y-cy)*k)) for x,y in q]
        import random
        N=len(q)
        for i in range(N):
            a,b=q[i],q[(i+1)%N];c,d=ins[(i+1)%N],ins[i];mx=(a[0]+b[0])/2-cx;my=(a[1]+b[1])/2-cy;l=-(mx+my*1.3)/12;tt=t+(2 if l>.9 else 1 if l>.35 else 0 if l>-.3 else -1 if l>-.9 else -2);z=s.mask('p',a,b,c,d).load();c0=s.C(r,max(0,min(4,tt)))
            for x in range(24):
                for y in range(24):
                    if z[x,y] and m[x,y]:s.p[x,y]=c0
        s.stamp(s.mask('p',*ins),s.C(r2 or r,min(4,t+1)));z=s.mask('p',*ins).load()
        for x in range(24):
            for y in range(24):
                if z[x,y] and (x-cx)+(y-cy)>2:s.p[x,y]=s.C(r2 or r,t)
        x0,y0=ins[0];s.pts('linen',4,(max(5,round(cx-4)),round(cy-2)),(max(5,round(cx-4)),round(cy-3)),(round(cx-3),round(cy-4)),(round(cx-2),round(cy-4)))
    else:
        s.pts('linen',4,(7,7),(8,6),(7,8),(9,6));s.ln(r,4,(6,9),(6,11))
    if fx:fx(s,m)
    for x,y in((q[0][0]+1,q[0][1]+1),):s.pts('linen',4,(x,y))
    return s.im
def spk(cols,n,seed):
    def f(s,m):
        q=random.Random(seed)
        for _ in range(n):
            x,y=q.randint(3,20),q.randint(3,20)
            if m[x,y] and m[x+1,y] and m[x,y+1] and m[x-1,y]:c,t=q.choice(cols);s.pts(c,t,(x,y));q.random()<.5 and m[x+1,y] and s.pts(c,t,(x+1,y))
    return f
gem('river_quartz','hexa','linen',t=3);gem('beach_glass','oval','jade',cab=1,t=3);gem('amber_drop','drop','gold',cab=1,fx=lambda s,m:(s.pts('batik',0,(12,14),(12,15),(11,13),(13,13),(11,16),(13,16)),s.ln('gold',4,(8,17),(10,18))))
gem('moss_agate','oval','lagoon',cab=1,t=3,fx=lambda s,m:[s.ln('fern',2,(9,17),(9+d,9+abs(d))) for d in(-3,0,3,6)]+[spk([('bloom',2),('fern',1)],20,3)(s,m)])
gem('tiger_eye','oval','sand',cab=1,t=1,fx=lambda s,m:[s.stamp(s.mask('l',(x,5),(x+2,18)),s.C('sand' if i%2 else 'earth',(4 if i==3 else 3) if i%2 else 0)) for i,x in enumerate((4,6,8,11,13,16,18)) if 1])
gem('carnelian','oct','clay',t=2);gem('rose_quartz','heart','rose',t=3);gem('citrine','kite','gold',t=2);gem('amethyst','pear','iris',t=2);gem('smoky_quartz','oct','earth',t=1)
gem('turquoise','oval','jade',cab=1,t=3,fx=lambda s,m:[s.ln('earth',1,a,b) for a,b in(((4,8),(9,12)),((9,12),(8,17)),((9,12),(15,9)),((15,9),(19,13)),((15,9),(14,5)))])
gem('malachite','round','fern',cab=1,t=3,fx=lambda s,m:[ring2(s,m,11,13,a,'fern' if a%4 else 'bloom',1 if a%4 else 4) for a in(2,4,6,8,10)])
def ring2(s,m,x,y,a,r,t):
    for d in range(0,360,4):
        i,j=round(x+a*math.cos(math.radians(d))),round(y+a*.9*math.sin(math.radians(d)))
        if 0<=i<24 and 0<=j<24 and m[i,j]:s.pts(r,t,(i,j))
gem('moonstone','oval','sky',cab=1,t=3,fx=lambda s,m:(s.ln('linen',4,(6,16),(15,6)),s.ln('linen',4,(7,17),(16,7)),s.pts('iris',4,(17,14),(16,15),(15,16),(17,15))))
gem('garnet','round','berry',t=1);gem('peridot','marq','lime',t=2);gem('topaz','tall','gold',t=3);gem('aquamarine','pear','river',t=3)
gem('lapis_lazuli','oval','sea',cab=1,t=1,fx=spk([('gold',3),('gold',4),('sky',4)],24,5));gem('jade','round','bloom',cab=1,t=3,fx=lambda s,m:(s.ln('bloom',4,(6,15),(13,18)),s.ln('fern',2,(13,6),(18,12))));gem('imperial_jade','dia','fern',t=3)
gem('spinel','hexa','rose',t=2);gem('zircon','oval','lagoon',t=3);gem('tourmaline','tall','jade',t=2,r2='rose')
gem('black_opal','oval','slate',cab=1,t=0,fx=spk([('berry',3),('jade',4),('gold',3),('sky',3),('plum',3),('bloom',4)],46,8));gem('fire_opal','oval','clay',cab=1,t=3,fx=spk([('berry',2),('gold',4),('bloom',4),('rose',4),('gold',3)],40,2))
gem('sapphire','oval','sea',t=2);gem('emerald','oct','fern',t=2);gem('ruby','oct','berry',t=2);gem('diamond','dia','lagoon',t=4);gem('alexandrite','dia','jade',t=2,r2='plum');gem('blue_garnet','hexa','river',t=1);gem('tanzanite','tri','iris',t=1)
gem('sunstone','round','clay',cab=1,t=4,fx=spk([('gold',4),('clay',2),('gold',3),('berry',4)],44,4));gem('obsidian_shard','kite','slate',t=0);gem('volcanic_glass','trap','ember',t=0,r2='clay');gem('pink_diamond','heart','plum',t=4);gem('red_beryl','hexa','berry',t=1)
gem('dragon_tear','drop','clay',t=2,r2='gold');gem('star_of_senja','star','gold',t=3)
gem('naga_eye','round','fern',cab=1,t=3,fx=lambda s,m:(ring2(s,m,11,11,6,'lime',3),ring2(s,m,11,11,7,'lime',4),s.poly('gold',(11,4),(14,11),(11,19),(9,11),lo=2,base=3,hi=4),s.rc(11,6,12,17,INK,0)))
if __name__=='__main__':
    from sheet import grid,old,HV
    lot([o['id'] for o in HV if o['fam']=='item.artisan'])
    al=[o['id'] for o in HV if o['fam']=='item.artisan'];print([a for a in al if a not in PRO and a not in U and a not in GE],len(U),len(GE))
    grid([(k,'',f()) for k,f in list(U.items())+list(GE.items())],100,92,16,3,'i3.png')
