from kit import *
import a2
M={}
def m(f):M[f.__name__]=f;return f
def N():return A(24,40)
def bx(a,x,y,b,e,r,t=2,**k):  # box with a lit top edge and lit left edge
    k={**dict(lo=max(0,t-1),base=t,hi=min(4,t+1)),**k};a.box(x,y,b,e,r,**k);a.ln(r,min(4,t+2),(x,y),(b-1,y))
def fl(a,x,y,s=1):  # flame, foot at x,y
    a.poly('clay',(x-3*s,y),(x-3*s,y-3*s),(x-1,y-2*s),(x,y-6*s),(x+2*s,y-3*s),(x+3*s,y-4*s),(x+3*s,y),lo=2,base=2,hi=3)
    a.poly('gold',(x-1*s,y),(x-1*s,y-2),(x,y-4*s),(x+1*s,y-2),(x+1*s,y),o=None,lo=3,base=3,hi=4)
def hole(a,x,y,b,e):a.stamp(a.mask('r',x,y,b,e),INK)
def bench(a,top='teak',y=24,cloth=None):
    for x in(2,18):bx(a,x,y+3,x+3,37,'teak',1)
    a.ln(INK,0,(6,33),(17,33));a.ln('teak',1,(6,32),(17,32));a.ln(INK,0,(6,31),(17,31))
    bx(a,1,y,22,y+3,top,2)
def barrel(a,x,y,b,e,r='teak',hoop='slate',t=2):
    w=b-x;a.poly(r,(x+1,y),(b-1,y),(b+1,(y+e)//2),(b-1,e),(x+1,e),(x-1,(y+e)//2),lo=max(0,t-2),base=t,hi=t+1)
    for u in range(x+3,b-1,4):a.ln(r,max(0,t-1),(u,y+2),(u,e-1))
    for v in(y+3,e-3):a.ln(hoop,2,(x,v),(b,v));a.pts(hoop,4,(x+2,v),(x+3,v));a.ln(hoop,1,(b-2,v),(b,v))
@m
def storage_chest():
    a=N();bx(a,2,26,21,36,'teak',2)
    a.poly('teak',(2,25),(2,20),(5,17),(18,17),(21,20),(21,25),lo=1,base=2,hi=3);a.ln('teak',4,(6,17),(16,17))
    for y in(21,29,33):a.ln('teak',1,(3,y),(20,y))
    for x in(4,17):a.box(x,17,x+2,36,'gold',o=None,lo=1,base=2,hi=3);a.ln(INK,0,(x-1,18),(x-1,36));a.ln(INK,0,(x+3,18),(x+3,36))
    a.ln(INK,0,(2,25),(21,25));a.box(10,23,13,28,'gold',lo=1,base=3,hi=4);a.pts(INK,0,(11,26),(12,26),(12,27));return a.im
@m
def cordial_press():return a2.press(1)
@m
def essence_still():return a2.still()
@m
def beehive_box():return a2.hive()
@m
def clay_oven():return a2.oven(1)
@m
def drying_rack():
    a=N()
    for x in(2,19):bx(a,x,9,x+2,37,'teak',2)
    a.poly('reed',(0,9),(4,4),(19,4),(23,9),lo=1,base=2,hi=3)
    for x in(5,9,13,17):a.ln('reed',1,(x,5),(x-1,8))
    for y,r,c in((14,'berry',3),(22,'gold',3),(30,'lime',2)):
        bx(a,3,y+3,20,y+4,'teak',2)
        for x in range(5,19,4):a.ln('linen',2,(x,y-3),(x,y-2));a.poly(r,(x-1,y-1),(x+1,y-1),(x+1,y+1),(x,y+3),(x-1,y+1),lo=1,base=c-1,hi=c)
    return a.im
@m
def garland_frame():
    a=N()
    for x in(2,19):bx(a,x,10,x+2,37,'teak',2)
    bx(a,1,7,22,9,'teak',2);bx(a,3,32,20,34,'teak',1)
    pts=[(5,11),(5,15),(7,19),(10,22),(13,22),(16,19),(18,15),(18,11)]
    for q,w in zip(pts,pts[1:]):a.ln('bloom',1,q,w)
    for i,(x,y) in enumerate(pts+[(6,17),(17,17),(8,21),(15,21)]):
        r=('rose','linen','gold')[i%3];a.e(x,y,1,1,r,o=P['berry'][0],lo=2,base=3,hi=4);a.pts('gold',3,(x,y))
    a.ln('bloom',1,(12,24),(12,30));a.e(12,27,2,1,'rose',lo=2,base=3,hi=4);a.e(12,30,1,1,'gold',lo=2,base=3,hi=4);return a.im
@m
def charcoal_kiln():
    a=N();a.poly('ember',(1,37),(2,30),(5,24),(9,20),(14,20),(18,24),(21,30),(22,37),lo=0,base=2,hi=3)
    for x,y in((5,27),(8,23),(15,24),(18,29),(4,33),(19,34)):a.poly('bloom',(x-1,y),(x+2,y-1),(x+3,y+1),(x,y+1),o=None,lo=1,base=2,hi=3)
    a.poly('rock',(7,37),(7,31),(10,28),(13,28),(16,31),(16,37),lo=1,base=2,hi=3);hole(a,9,31,14,37)
    a.pts('clay',3,(10,36),(12,36),(13,35));a.pts('gold',3,(11,35),(12,37),(10,37));a.pts('clay',2,(9,35),(14,36))
    bx(a,9,17,14,19,'rock',2);a.pts('ember',4,(12,13),(13,12),(12,11),(10,8),(11,7),(12,8),(13,11),(11,9));a.pts('linen',2,(11,8),(12,12));return a.im
@m
def kaya_pot():
    a=N();
    for x in(5,17):a.lim('slate',(x,29),(x-1 if x<9 else x+1,36),w=1,flat=1)
    fl(a,11,37);a.poly('jade',(2,20),(21,20),(20,27),(16,31),(7,31),(3,27),lo=1,base=2,hi=3)
    a.e(11,19,9,2,'jade',lo=1,base=2,hi=3);a.e(11,19,8,1,'lime',o=None,lo=2,base=3,hi=4)
    a.lim('teak',(14,18),(20,8),w=2,base=3,hi=4);a.e(1,22,1,1,'jade',lo=0,base=1);a.e(22,22,1,1,'jade',lo=0,base=1)
    a.lim('fern',(7,18),(5,13),(8,10),w=2,lo=2,base=3,hi=4);return a.im
@m
def cheese_churn():
    a=N();barrel(a,4,20,18,36,'linen','teak',2);bx(a,5,17,17,19,'teak',2);bx(a,10,3,12,16,'teak',3);bx(a,8,2,14,3,'teak',3)
    a.poly('gold',(14,37),(14,32),(22,30),(23,37),lo=2,base=3,hi=4);a.pts('gold',2,(17,35),(20,34),(19,36));a.pts(INK,0,(21,33));return a.im
@m
def batik_dye_table():
    a=N();bench(a)
    a.poly('sea',(2,23),(3,14),(20,14),(21,23),lo=0,base=1,hi=2);a.poly('sea',(3,24),(13,24),(12,34),(8,32),(4,34),lo=0,base=1,hi=2)
    for x,y in((6,17),(12,18),(18,17),(8,28)):a.pts('gold',3,(x-1,y),(x+1,y),(x,y-1),(x,y+1));a.pts('linen',4,(x,y))
    for x,y in((9,16),(15,16),(9,21),(15,21),(6,21),(5,31),(11,30)):a.pts('lagoon',3,(x,y))
    a.box(16,8,20,12,'clay',lo=1,base=2,hi=3);a.pts('rose',3,(17,8),(18,8),(19,8));a.lim('teak',(18,7),(21,2),w=1,base=3);return a.im
@m
def roaster():
    a=N()
    for x in(3,19):a.lim('slate',(x,20),(x-2 if x<9 else x+2,37),w=1,flat=1)
    fl(a,8,37);fl(a,15,37);a.poly('slate',(3,16),(19,16),(21,19),(21,25),(19,28),(3,28),(1,25),(1,19),lo=0,base=2,hi=3)
    for x in(7,12,17):a.ln('slate',1,(x,17),(x,27))
    a.box(8,20,14,24,'slate',lo=0,base=1);a.pts('earth',2,(9,22),(11,21),(13,23),(10,24),(12,23));a.pts('earth',3,(10,21),(12,22))
    bx(a,9,11,13,15,'gold',2);a.poly('gold',(6,8),(16,8),(13,11),(9,11),lo=1,base=2,hi=3);a.pts('earth',1,(8,8),(10,7),(12,8),(14,7),(11,8));return a.im
@m
def smokehouse():
    a=N();bx(a,3,18,20,36,'earth',1)
    for x in(7,12,17):a.ln('earth',0,(x,19),(x,36))
    a.poly('teak',(0,18),(4,10),(19,10),(23,18),lo=0,base=1,hi=2);a.ln('teak',3,(5,11),(18,11));a.ln('teak',0,(3,14),(20,14));bx(a,14,4,17,10,'rock',2)
    hole(a,7,21,16,31)
    for x in(8,11,14):a.ln('linen',1,(x,21),(x,22));a.poly('gold' if x!=11 else 'clay',(x,23),(x+1,25),(x,28),(x-1,28),(x-1,25),o=None,lo=1,base=2,hi=3);a.pts('gold',1,(x-1,29),(x+1,29))
    a.pts('clay',3,(9,31),(12,31),(15,31));a.pts('linen',2,(16,2),(17,1),(15,1));return a.im
@m
def coconut_mill():
    a=N();bench(a,y=27);a.box(8,20,17,26,'slate',lo=1,base=2,hi=3);a.e(11,15,6,5,'earth',lo=0,base=1,hi=2);a.e(12,15,4,4,'linen',o=None,lo=2,base=3,hi=4);a.e(12,15,1,1,'linen',o=None,lo=1,base=1,hi=1)
    a.lim('slate',(18,22),(21,22),(21,15),w=1);bx(a,19,12,22,14,'teak',2)
    a.poly('lagoon',(2,23),(7,23),(6,27),(3,27),lo=2,base=3);a.pts('linen',4,(3,22),(4,22),(5,22),(6,22));return a.im
@m
def oil_press():
    a=N()
    for x in(1,20):bx(a,x,9,x+2,37,'teak',1)
    bx(a,0,6,23,9,'teak',2);bx(a,10,3,13,19,'slate',2)
    for y in range(10,19,2):a.pts('slate',1,(10,y),(11,y+1),(12,y+1))
    a.lim('teak',(5,3),(18,3),w=2,base=3,hi=4);bx(a,6,19,17,21,'rock',2);a.poly('reed',(6,22),(17,22),(18,27),(5,27),lo=1,base=2,hi=3)
    for x in(8,11,14):a.ln('reed',1,(x,22),(x,27))
    bx(a,4,28,19,30,'rock',2);a.pts('gold',3,(11,31),(12,31),(11,32),(11,33));a.poly('gold',(7,33),(16,33),(15,37),(8,37),lo=1,base=2,hi=4);a.ln('gold',4,(8,33),(15,33));return a.im
@m
def sugar_boiler():
    a=N();a.poly('rock',(1,37),(2,26),(21,26),(22,37),lo=0,base=2,hi=3)
    for q in(((2,31),(21,31)),((6,27),(6,30)),((17,27),(17,30)),((4,32),(4,36)),((19,32),(19,36))):a.ln('rock',1,*q)
    hole(a,8,31,15,37);fl(a,11,37);a.e(11,23,10,3,'slate',lo=1,base=2,hi=3);a.e(11,22,8,2,'gold',lo=1,base=1,hi=2);a.pts('gold',4,(7,21),(13,22),(10,23),(15,21));a.pts('gold',3,(8,22),(12,21))
    for x in(17,19,21):a.lim('bloom',(x-1,18),(x,5),w=1,base=2,flat=1);a.pts('bloom',4,(x-1,15),(x-1,11),(x,8));
    return a.im
@m
def rice_mill():
    a=N();bench(a,y=29);a.e(11,25,9,3,'rock',lo=1,base=2,hi=3);a.e(11,20,8,3,'rock',lo=1,base=3,hi=4)
    for q in(((11,18),(11,21)),((6,19),(16,20))):a.ln('rock',1,*q)
    a.e(11,18,2,1,'linen',lo=3,base=4);bx(a,17,11,18,18,'teak',2);a.poly('reed',(3,10),(11,10),(9,15),(5,15),lo=1,base=2,hi=3);a.pts('linen',4,(5,9),(6,9),(7,8),(8,9),(9,9),(7,9),(7,16))
    a.pts('linen',4,(3,28),(4,28),(20,28),(19,28),(2,27));return a.im
@m
def bean_vat():
    a=N();barrel(a,3,18,19,36,'earth','reed',2);a.e(11,18,8,3,'earth',lo=1,base=2,hi=3);a.e(11,18,6,2,'linen',lo=2,base=2,hi=3)
    for x,y in((8,18),(11,17),(14,18),(12,19)):a.pts('gold',2,(x,y))
    a.box(14,11,20,15,'linen',lo=2,base=3,hi=4);a.box(8,10,13,14,'linen',lo=2,base=3,hi=4);a.lim('teak',(5,17),(3,6),w=1,base=3);return a.im
@m
def ferment_barrel():
    a=N()
    for y in(35,):bx(a,2,y,21,37,'teak',1)
    a.e(11,24,9,10,'teak',lo=1,base=2,hi=3);a.e(11,24,7,8,'teak',lo=1,base=2,hi=3)
    for x in(7,11,15):a.ln('teak',1,(x,17),(x,31))
    a.box(10,29,13,31,'gold',lo=1,base=2,hi=3);a.pts('clay',2,(11,33),(11,34));a.poly('river',(5,22),(9,19),(14,20),(17,23),(14,25),(9,25),lo=1,base=2,hi=4);a.poly('river',(16,23),(19,20),(19,26),lo=1,base=2);a.pts(INK,0,(8,22));bx(a,10,11,13,13,'earth',2);return a.im
@m
def seed_extractor():
    a=N()
    for x in(4,17):a.lim('teak',(x,28),(x-1 if x<9 else x+1,37),w=2)
    a.poly('fern',(3,11),(20,11),(17,18),(6,18),lo=1,base=3,hi=4);a.e(8,9,3,2,'berry',lo=2);a.e(14,9,3,2,'gold',lo=2,base=3,hi=4)
    bx(a,5,19,18,28,'fern',2);a.box(8,21,13,25,'linen',lo=2,base=3,hi=4);a.pts('fern',3,(10,24),(11,23),(10,22),(12,22));a.lim('slate',(19,23),(22,23),(22,18),w=1);a.e(22,17,1,1,'clay')
    a.poly('reed',(8,37),(7,32),(9,30),(14,30),(16,32),(15,37),lo=1,base=3,hi=4);a.pts('earth',1,(10,30),(12,30),(13,31),(11,31));return a.im
@m
def recycler():
    a=N();bx(a,3,20,20,36,'jade',1);a.poly('jade',(3,19),(6,14),(17,14),(20,19),lo=1,base=2,hi=3);hole(a,7,16,16,18)
    a.pts('sand',3,(9,16),(10,15),(9,15));a.pts('lagoon',3,(13,16),(14,15),(14,16))
    for q in(((9,26),(11,23),(13,26)),((14,28),(12,32),(10,32)),((8,31),(7,29),(9,28))):a.ln('lime',3,*q)
    a.lim('slate',(21,26),(23,26),(23,22),w=1);
    for x in(6,17):a.e(x,37,1,1,'slate',lo=0,base=1)
    a.pts('gold',3,(18,22));return a.im
@m
def gem_garden():
    a=N();bx(a,2,30,21,36,'earth',2);a.box(4,29,19,31,'earth',lo=0,base=0,hi=1);a.pts('fern',4,(4,29),(7,28),(17,28),(19,29))
    for x,y,w,r in((12,7,3,'iris'),(6,16,2,'rose'),(18,14,2,'jade'),(9,21,2,'gold'),(15,22,2,'iris')):
        a.poly(r,(x-w,29),(x-w,y+4),(x,y),(x+w,y+4),(x+w,29),lo=1,base=2,hi=4);a.ln(r,3,(x,y+4),(x,28))
    a.pts('linen',4,(12,4),(3,13),(20,10));return a.im
@m
def mushroom_log():
    a=N();a.poly('earth',(3,27),(18,27),(20,30),(18,37),(3,37),(1,32),lo=0,base=1,hi=2);a.e(18,32,4,5,'reed',lo=2,base=3,hi=4);a.e(18,32,2,3,'reed',o=None,lo=1,base=2,hi=2);a.pts('reed',1,(18,32))
    for x in(5,9,13):a.ln('earth',0,(x,30),(x+2,30));a.ln('earth',3,(x-1,34),(x+1,34))
    for x,y,w in((6,18,4),(13,21,3),(10,14,3),(3,25,2)):bx(a,x-1,y,x+1,y+7 if y>15 else 26,'linen',2);a.poly('clay',(x-w,y),(x-w+1,y-3),(x,y-5),(x+w-1,y-3),(x+w,y),lo=1,base=2,hi=3);a.pts('linen',4,(x-1,y-3),(x+1,y-2))
    return a.im
@m
def fish_trap():
    a=N();a.poly('reed',(2,24),(16,21),(21,24),(21,33),(16,36),(2,33),lo=1,base=2,hi=3)
    for x in(5,9,13,17):a.ln('reed',0,(x,23),(x-1,34))
    for y in(26,31):a.ln('reed',4,(3,y),(19,y))
    a.e(4,28,3,5,'reed',lo=1,base=2,hi=4);a.stamp(a.mask('e',4,28,1,3),INK);a.poly('clay',(12,27),(16,26),(18,28),(16,31),(12,30),o=P['clay'][0],lo=2,base=3,hi=4);a.pts(INK,0,(17,28))
    a.lim('sea',(16,20),(19,14),(16,9),w=1,flat=1,base=3);a.e(16,6,3,3,'berry',lo=1,base=2,hi=3);a.ln('linen',4,(13,6),(19,6));return a.im
@m
def mystic_loom():
    a=N()
    for e in(-1,1):a.poly('iris',(12+e*8,37),(12+e*10,37),(12+e*10,10),(12+e*7,4),(12+e*4,3),(12+e*7,8),(12+e*8,12),lo=0,base=1,hi=2)
    bx(a,3,30,20,33,'iris',1)
    for x in range(6,19,2):a.ln('jade' if x%4 else 'plum',4,(x,10),(x,22))
    a.poly('iris',(5,22),(18,22),(18,29),(5,29),lo=1,base=2,hi=3)
    for x in(7,11,15):a.pts('gold',3,(x,25),(x+1,24),(x+2,25),(x+1,26))
    a.e(12,6,3,3,'jade',lo=2,base=3,hi=4);a.pts('linen',4,(2,3),(21,1),(12,0));return a.im
def sprk(k,r,t,h,extra):
    a=N();w=3+k
    a.poly('rock',(11-w-2,37),(11-w,33),(12+w,33),(12+w+2,37),lo=1,base=2,hi=3)
    if k==1:
        bx(a,10,18,13,32,r,t);a.lim(r,(4,20),(4,15),(19,15),(19,20),w=2,lo=t-1,base=t,hi=t+1);a.e(4,21,2,1,'teak');a.e(19,21,2,1,'teak');a.e(12,13,2,2,r,lo=t-1,base=t+1,hi=4)
    if k==2:
        bx(a,9,20,14,32,r,t);a.poly(r,(3,19),(6,14),(17,14),(20,19),lo=t-1,base=t,hi=t+1);a.e(12,12,3,2,r,lo=t-1,base=t+1,hi=4)
        for x in(5,9,14,18):a.pts('lagoon',4,(x,21),(x,22))
        a.ln('gold',3,(8,26),(15,26))
    if k==3:
        a.poly(r,(9,32),(7,25),(3,20),(1,13),(6,17),(9,11),(12,16),(15,11),(18,17),(22,13),(20,20),(16,25),(14,32),lo=t-1,base=t,hi=t+1);a.e(12,20,3,3,'jade',lo=2,base=3,hi=4);a.pts('linen',4,(11,19));a.ln('gold',3,(9,29),(14,29))
    for x,y in extra:a.pts('river',4,(x,y));a.pts('lagoon',4,(x,y+1))
    return a.im
@m
def good_sprinkler():return sprk(1,'gold',2,0,[(2,11),(6,9),(17,9),(21,11),(12,8),(1,24),(22,24)])
@m
def great_sprinkler():return sprk(2,'river',2,0,[(2,11),(6,7),(12,5),(17,7),(21,11),(1,15),(22,15)])
@m
def monsoon_sprinkler():return sprk(3,'lagoon',2,0,[(1,8),(5,4),(9,6),(12,2),(15,6),(19,4),(22,8)])
@m
def scarecrow():
    a=N();bx(a,11,28,12,37,'teak',2);a.poly('batik',(6,16),(17,16),(18,29),(5,29),lo=1,base=2,hi=3);a.lim('batik',(6,18),(2,21),w=3,lo=1);a.lim('batik',(17,18),(21,21),w=3,lo=1)
    for x in(8,12,16):a.ln('gold',3,(x,18),(x,28))
    a.ln('gold',3,(6,23),(17,23));a.pts('reed',4,(0,22),(1,24),(3,24),(22,24),(23,22),(20,24),(6,31),(9,31),(15,31),(17,30));a.box(12,24,15,27,'sea',lo=1,base=2,hi=3)
    a.e(11,12,4,4,'linen',lo=1,base=2,hi=3);a.pts(INK,0,(9,12),(13,12),(10,14),(11,15),(12,14));a.pts('rose',3,(8,14),(14,14))
    a.poly('reed',(1,9),(11,1),(12,1),(22,9),lo=1,base=2,hi=3);a.ln('reed',4,(5,6),(10,2));a.ln('berry',2,(6,8),(17,8));return a.im
@m
def bamboo_torch():
    a=N();bx(a,10,18,13,37,'bloom',1)
    for y in(22,28,34):a.ln('bloom',4,(10,y),(12,y));a.ln('fern',0,(10,y+1),(13,y+1))
    a.poly('reed',(7,12),(16,12),(14,18),(9,18),lo=1,base=2,hi=3);a.ln('reed',1,(8,15),(15,15));fl(a,11,12);a.poly('clay',(7,11),(7,6),(10,8),(11,1),(14,6),(16,5),(16,11),lo=2,base=2,hi=3);a.poly('gold',(9,11),(10,8),(12,5),(14,9),(14,11),o=None,lo=3,base=3,hi=4)
    a.lim('bloom',(14,26),(18,22),w=1,base=3);return a.im
@m
def stone_lantern():
    a=N();a.poly('rock',(4,37),(6,33),(17,33),(19,37),lo=1,base=2,hi=3);bx(a,9,25,14,32,'rock',2);a.poly('rock',(5,24),(18,24),(16,26),(7,26),lo=1,base=3,hi=4)
    bx(a,6,15,17,23,'rock',2);a.box(8,17,15,22,'gold',lo=2,base=3,hi=4);a.ln(INK,0,(11,17),(11,22));a.ln(INK,0,(8,19),(15,19))
    a.poly('rock',(1,14),(3,11),(9,8),(11,4),(12,4),(14,8),(20,11),(22,14),lo=1,base=2,hi=4);a.pts('fern',4,(5,12),(6,11),(17,12),(6,36),(7,35),(10,30),(4,13));a.e(11,3,1,1,'rock',lo=2,base=3,hi=4);return a.im
@m
def garden_gate():
    a=N()
    for x in(0,20):bx(a,x+1,14,x+2,37,'teak',1);a.poly('teak',(x,13),(x+1,10),(x+2,10),(x+3,13),lo=1,base=3,hi=4)
    for i,x in enumerate((5,9,13,17)):h=(18,15,15,18)[i];a.poly('teak',(x-1,36),(x-1,h+1),(x,h-1),(x+1,h+1),(x+1,36),lo=1,base=2,hi=3)
    bx(a,4,21,19,22,'teak',3);bx(a,4,31,19,32,'teak',3);a.box(17,25,18,27,'gold',lo=1,base=3)
    for x,y in((2,17),(1,22),(3,27)):a.e(x,y,1,1,'bloom',o=P['fern'][0],lo=1);a.pts('rose',3,(x,y))
    return a.im
@m
def campfire():
    a=N();a.lim('teak',(4,34),(18,29),w=3,lo=0,base=1);a.lim('teak',(19,34),(5,29),w=3,lo=0,base=2)
    a.poly('clay',(5,31),(4,24),(7,20),(8,24),(11,12),(14,20),(17,17),(18,25),(17,31),lo=1,base=2,hi=3);a.poly('gold',(7,31),(8,25),(11,19),(13,24),(15,24),(15,31),o=None,lo=2,base=3,hi=4);a.e(11,29,2,2,'linen',o=None,lo=3,base=4)
    for x,y in((2,34),(7,36),(12,36),(17,36),(21,34)):a.e(x,y,2,1,'rock',lo=1,base=2,hi=4)
    a.pts('gold',3,(6,14),(17,11),(14,8));return a.im
@m
def mini_shipping_box():
    a=N();bx(a,2,23,21,36,'teak',2);a.ln('teak',1,(3,27),(20,27));a.ln('teak',1,(3,32),(20,32));a.poly('teak',(1,22),(4,16),(19,16),(22,22),lo=1,base=3,hi=4);a.ln('teak',2,(3,19),(20,19))
    a.box(7,25,16,34,'linen',lo=2,base=3,hi=4);a.poly('batik',(9,31),(15,31),(14,33),(10,33),o=None,lo=1);a.ln('teak',1,(12,27),(12,30));a.poly('sea',(13,27),(15,30),(13,30),o=None,base=3);a.poly('sea',(11,28),(9,30),(11,30),o=None,base=2)
    for x in(3,20):a.pts('slate',4,(x,24),(x,35))
    return a.im
@m
def sawmill_bench():
    a=N();bench(a,y=26);a.e(12,22,7,7,'slate',lo=2,base=3,hi=4);
    for i in range(12):t=math.radians(i*30);a.px(round(12+8*math.cos(t)),round(22+8*math.sin(t)),INK)
    a.e(12,22,1,1,'clay');bx(a,1,26,22,29,'teak',2);bx(a,0,22,9,25,'teak',3);a.ln('teak',1,(2,24),(8,24));bx(a,15,23,23,25,'teak',3);a.pts('sand',4,(14,30),(15,31),(16,33),(13,32),(17,35),(14,36),(16,36),(12,36));return a.im
@m
def stone_crusher():
    a=N();a.poly('slate',(3,18),(20,18),(17,26),(6,26),lo=1,base=2,hi=3)
    for x,y in((7,16),(12,14),(16,16)):a.e(x,y,3,2,'rock',lo=1,base=2,hi=4)
    for x in(8,15):
        a.e(x,28,4,4,'slate',lo=0,base=2,hi=3);a.pts(INK,0,(x-4,26),(x,24),(x+4,26),(x-4,30),(x+4,30),(x,32));a.e(x,28,1,1,'gold')
    for x in(2,20):bx(a,x,24,x+1,37,'teak',1)
    a.poly('sand',(6,37),(9,34),(14,34),(17,37),lo=2,base=3,hi=4);a.pts('linen',4,(10,35),(13,36));return a.im
@m
def alloy_crucible():
    a=N();a.poly('slate',(2,37),(3,24),(7,21),(16,21),(20,24),(21,37),lo=0,base=1,hi=2);hole(a,7,28,16,36);a.poly('sea',(8,36),(8,31),(10,33),(12,28),(14,32),(15,30),(15,36),o=None,lo=3,base=3,hi=4);a.poly('linen',(10,36),(12,32),(13,36),o=None,base=4,flat=1)
    a.poly('rock',(6,13),(17,13),(15,20),(8,20),lo=0,base=1,hi=2);a.e(11,13,5,1,'gold',lo=2,base=3,hi=4);a.lim('slate',(17,15),(23,10),w=1,base=3);a.lim('slate',(17,17),(23,14),w=1,base=3)
    a.pts('gold',4,(9,9),(13,7),(11,4));a.pts('clay',3,(8,6),(14,10));a.ln('gold',3,(17,14),(18,17));return a.im
@m
def pigment_mortar():
    a=N();a.poly('rock',(4,24),(19,24),(17,31),(14,34),(9,34),(6,31),lo=1,base=2,hi=4);bx(a,8,34,15,36,'rock',2);a.e(11,23,8,2,'rock',lo=2,base=3,hi=4);a.e(11,23,6,1,'rose',o=None,lo=1,base=2,hi=3);a.lim('rock',(13,22),(18,10),w=3,lo=1,base=3,hi=4)
    a.pts('rose',3,(6,26),(6,27),(7,28));
    for x,r in((2,'sea'),(21,'gold')):a.box(x-1,33,x+1,36,r,lo=1,base=2,hi=3);a.pts('linen',4,(x-1,32),(x,32),(x+1,32))
    a.pts('gold',3,(8,19),(5,17));a.pts('jade',3,(10,17));return a.im
@m
def apothecary_table():
    a=N();bx(a,2,8,21,18,'teak',1);
    for x in(3,8,13,18):bx(a,x,10,x+2,12,'teak',2,o=None);a.pts('gold',3,(x+1,12));
    for x in(3,8,13,18):bx(a,x,14,x+2,16,'teak',2,o=None);a.pts('gold',3,(x+1,16))
    bench(a,y=26)
    a.poly('jade',(3,25),(3,22),(5,20),(5,18),(6,18),(6,20),(8,22),(8,25),lo=1,base=3,hi=4);a.box(11,21,13,25,'berry',lo=1,base=2,hi=3);a.pts('linen',4,(11,20),(12,20),(13,20));a.poly('rock',(16,22),(21,22),(20,25),(17,25),lo=1,base=2,hi=3);a.lim('rock',(19,21),(21,17),w=1,base=3)
    for x in(5,18):a.pts('fern',4,(x,6),(x-1,5),(x+1,5),(x,4),(x-1,3),(x+1,3));a.pts('bloom',3,(x,7))
    return a.im
@m
def ageing_cask():
    a=N();barrel(a,4,15,18,34,'teak','gold',2);bx(a,2,34,21,37,'teak',1);a.box(8,22,14,27,'linen',lo=2,base=3,hi=4);a.pts('batik',2,(10,24),(11,23),(12,24),(11,25),(10,26),(12,26));a.e(11,14,7,1,'teak',lo=1,base=3,hi=4);bx(a,10,10,12,12,'earth',2);a.pts('iris',3,(5,17),(6,18));return a.im
@m
def jewellers_bench():
    a=N();bench(a,y=26);bx(a,3,28,20,32,'teak',1);a.pts('gold',3,(8,30),(15,30));a.poly('sea',(3,25),(20,25),(18,22),(5,22),lo=0,base=1,hi=2)
    for x,r in((7,'berry'),(12,'jade'),(16,'gold')):a.poly(r,(x-2,20),(x-1,18),(x+1,18),(x+2,20),(x,23),lo=1,base=2,hi=4)
    a.lim('slate',(3,22),(3,10),(12,8),w=1,base=3);a.e(14,11,3,3,'lagoon',lo=3,base=4,hi=4);a.e(14,11,4,0,'gold',o=None,flat=1);a.e(14,11,2,2,'lagoon',o=None,lo=3,base=3,hi=4);return a.im
@m
def tailors_table():
    a=N();bench(a,y=27);a.poly('slate',(3,26),(3,24),(20,24),(20,26),lo=0,base=1);a.poly('slate',(16,23),(16,16),(5,16),(5,20),(7,20),(7,19),(13,19),(13,23),lo=0,base=1,hi=2);a.e(19,19,2,3,'slate',lo=1,base=2,hi=3);a.pts('gold',3,(8,17),(9,17),(10,17),(11,17),(14,21));a.ln('slate',4,(6,21),(6,23))
    a.poly('rose',(1,24),(9,24),(9,34),(6,32),(2,35),lo=1,base=2,hi=3);a.pts('gold',3,(3,28),(6,29),(4,31),(7,26))
    for x,r in((11,'gold'),(14,'jade')):a.box(x,12,x+1,14,r,lo=1,base=3)
    return a.im
@m
def parts_bench():
    a=N();bench(a,'slate',y=26);bx(a,2,9,21,20,'teak',1)
    a.lim('slate',(5,18),(5,11),w=1,base=3);a.pts('slate',4,(4,11),(6,11));a.lim('slate',(9,18),(9,13),w=1,base=3);bx(a,8,11,10,12,'slate',3)
    for x,y,w in((16,14,3),(7,23,2)):
        a.e(x,y,w,w,'gold',lo=1,base=2,hi=3)
        for i,j in((0,-1),(0,1),(1,0),(-1,0)):a.pts('gold',2,(x+i*(w+1),y+j*(w+1)))
        a.pts(INK,0,(x,y))
    bx(a,13,22,20,25,'fern',2);a.pts('gold',3,(14,24),(16,23),(18,24));a.pts('clay',3,(19,23));return a.im
@m
def cabinet_bench():
    a=N();bench(a,y=27);bx(a,11,14,20,26,'teak',3);a.ln('teak',1,(12,18),(19,18));a.ln('teak',1,(12,22),(19,22));a.pts('gold',3,(15,16),(16,16),(15,20),(16,20),(15,24),(16,24))
    a.lim('slate',(1,25),(9,21),w=2,base=3,hi=4);bx(a,7,17,9,21,'clay',2);a.pts('sand',4,(3,31),(5,33),(8,36),(6,36),(4,36),(14,36));bx(a,1,31,7,33,'teak',3);return a.im
@m
def packing_table():
    a=N();bench(a,y=27);bx(a,3,15,13,26,'berry',2);bx(a,7,15,9,26,'gold',3,o=None);a.ln('gold',3,(3,20),(13,20));a.poly('gold',(8,14),(4,10),(4,14),lo=1,base=3);a.poly('gold',(8,14),(12,10),(12,14),lo=1,base=3)
    bx(a,16,20,21,26,'jade',2);a.ln('linen',4,(18,20),(18,26));a.pts('linen',4,(17,18),(19,18),(18,19));a.e(18,33,2,2,'linen',lo=2,base=3,hi=4);a.pts('clay',2,(18,33));return a.im
@m
def tool_table():
    a=N();bench(a,y=27);bx(a,4,29,19,32,'teak',1)
    a.poly('slate',(2,18),(12,18),(12,20),(9,21),(9,24),(11,26),(3,26),(5,24),(5,21),(2,20),lo=1,base=2,hi=4)
    a.lim('teak',(12,24),(21,12),w=2,base=3,hi=4);a.poly('slate',(15,9),(19,8),(23,13),(22,16),(18,13),lo=1,base=2,hi=4);a.box(15,24,20,26,'clay',lo=2,base=3,hi=4);a.pts('gold',4,(4,14),(8,12),(10,15));return a.im
@m
def storm_mast():
    a=N();a.poly('rock',(4,37),(6,32),(17,32),(19,37),lo=1,base=2,hi=3);bx(a,10,10,12,31,'slate',2)
    for y,w in((28,5),(23,4),(18,3)):a.e(11,y,w,1,'gold',lo=1,base=2,hi=4)
    a.e(11,8,4,4,'river',lo=1,base=3,hi=4);a.pts('linen',4,(9,6),(10,6),(9,7));bx(a,11,1,11,3,'slate',3)
    a.ln('gold',4,(18,2),(15,6),(18,8),(15,12));a.ln('gold',4,(3,4),(6,7),(3,10),(6,13));return a.im
@m
def tempo_coil():
    a=N();bx(a,3,32,20,37,'slate',1);a.pts('clay',3,(5,35));a.pts('lime',3,(7,35));a.ln('gold',2,(12,35),(18,35))
    for i,y in enumerate(range(16,32,3)):a.e(11,y+1,5+i//2,1,'clay',lo=1,base=2,hi=4)
    a.e(11,9,6,6,'jade',lo=1,base=2,hi=4);a.e(11,9,4,4,'linen',lo=3,base=4,hi=4);a.ln(INK,0,(11,9),(11,6));a.ln(INK,0,(11,9),(13,10));a.pts('jade',4,(3,3),(20,4),(19,14),(3,15),(2,2));return a.im
@m
def cloud_jar():
    a=N();a.poly('river',(4,37),(2,33),(2,20),(5,16),(18,16),(21,20),(21,33),(19,37),lo=0,base=1,hi=2);bx(a,6,12,17,15,'teak',2)
    a.part(a.mask('p',(5,28),(4,25),(7,24),(8,21),(12,20),(15,22),(18,23),(19,27),(17,29),(6,29)),'lagoon',o=P['lagoon'][1],lo=2,base=4,hi=4)
    for x in(6,10,14,17):a.ln('lagoon',4,(x,31),(x-1,32));a.ln('lagoon',3,(x-1,34),(x-2,35))
    a.pts('linen',4,(4,20),(4,21),(5,19),(4,22),(5,18));a.pts('batik',3,(5,15),(18,15));return a.im
@m
def season_dome():
    a=N();bx(a,1,32,22,37,'gold',1);a.poly('lagoon',(2,31),(2,20),(5,13),(9,10),(14,10),(18,13),(21,20),(21,31),lo=1,base=2,hi=3)
    a.box(3,29,20,31,'bloom',o=None,lo=1,base=2,hi=3);bx(a,11,22,12,29,'teak',2,o=None);a.e(8,20,4,4,'rose',o=P['rose'][0],lo=2,base=3,hi=4);a.e(15,20,4,4,'clay',o=P['clay'][0],lo=2,base=3,hi=4);a.e(11,16,3,2,'lime',o=P['lime'][0],lo=2,base=3,hi=4)
    a.pts('linen',4,(4,19),(4,20),(5,17),(5,16),(6,15));a.e(11,8,1,1,'gold',lo=2,base=3);
    for x,r in((4,'rose'),(9,'lime'),(14,'clay'),(19,'river')):a.pts(r,3,(x,34),(x+1,34),(x,35),(x+1,35))
    return a.im
@m
def twin_gate():
    a=N();
    for x in(1,18):bx(a,x,13,x+4,37,'slate',2);a.pts('jade',4,(x+2,18),(x+2,24),(x+2,30),(x+1,21),(x+3,27))
    a.poly('slate',(0,13),(2,7),(8,3),(15,3),(21,7),(23,13),(16,13),(14,10),(9,10),(7,13),lo=1,base=2,hi=3);a.poly('iris',(6,37),(6,14),(9,11),(14,11),(17,14),(17,37),o=None,lo=1,base=2,hi=3)
    a.poly('plum',(9,33),(9,18),(12,14),(14,19),(14,33),(12,36),o=None,lo=2,base=3,hi=4);a.poly('linen',(11,29),(11,20),(12,18),(13,29),o=None,flat=1,base=4);a.e(11,6,2,2,'jade',lo=2,base=3,hi=4);return a.im
@m
def crab_porter():
    a=N()
    for e in(-1,1):
        for j in range(3):a.lim('clay',(11+e*6,30),(11+e*(10-j*2),32),(11+e*(11-j*3),37),w=1,lo=0,base=2)
    a.poly('clay',(3,30),(5,25),(18,25),(20,30),(17,35),(6,35),lo=1,base=2,hi=3);bx(a,5,12,18,22,'teak',3);a.ln('teak',1,(6,17),(17,17));a.ln('batik',2,(11,12),(11,22));a.ln('batik',2,(5,15),(18,15))
    a.poly('clay',(1,22),(0,17),(3,14),(3,17),(5,16),(5,21),lo=1,base=2,hi=3);a.poly('clay',(22,22),(23,17),(20,14),(20,17),(18,16),(18,21),lo=1,base=2,hi=3)
    for x in(8,14):a.e(x,26,1,2,'linen',lo=3,base=4);a.pts(INK,0,(x,26),(x+1,26),(x,27))
    a.ln(INK,0,(10,31),(13,31));a.pts('rose',3,(6,30),(17,30));return a.im
@m
def monkey_foreman():
    a=N();a.lim('earth',(17,34),(22,32),(22,25),(20,23),w=2,lo=1,base=2)
    a.poly('earth',(6,36),(5,26),(8,22),(15,22),(18,26),(17,36),lo=1,base=2,hi=3);a.e(11,30,3,4,'earth',o=None,lo=3,base=4,hi=4);a.box(5,36,9,37,'earth',lo=1,base=3);a.box(13,36,17,37,'earth',lo=1,base=3)
    for x in(4,18):a.e(x,16,2,2,'earth',lo=1,base=3,hi=4)
    a.e(11,16,6,6,'earth',lo=1,base=2,hi=3);a.e(11,18,4,3,'linen',o=None,lo=1,base=1,hi=2);a.pts(INK,0,(9,16),(13,16),(9,17),(13,17),(10,20),(11,20),(12,20))
    a.poly('gold',(4,12),(5,8),(8,5),(14,5),(17,8),(18,12),lo=1,base=3,hi=4);a.ln('gold',2,(3,12),(19,12));a.pts('gold',2,(11,5),(11,7),(11,9))
    a.box(1,24,6,31,'teak',lo=1,base=3);a.box(2,25,5,30,'linen',o=None,lo=3,base=4);a.ln('sea',2,(2,27),(4,27));a.ln('sea',2,(2,29),(4,29));a.lim('earth',(7,25),(6,28),w=2);return a.im
@m
def golem_farmhand():
    a=N()
    for x in(6,14):bx(a,x,31,x+4,37,'rock',1)
    a.lim('rock',(4,20),(2,29),w=4,lo=1,base=2,hi=3);a.lim('rock',(19,20),(21,29),w=4,lo=1,base=2,hi=3)
    a.poly('rock',(4,31),(3,21),(6,17),(17,17),(20,21),(19,31),lo=1,base=2,hi=4);bx(a,6,8,17,17,'rock',2);hole(a,8,11,15,13);a.pts('jade',4,(9,12),(10,12),(13,12),(14,12))
    a.e(12,24,3,3,'jade',lo=1,base=3,hi=4);a.pts('linen',4,(11,23));a.poly('bloom',(11,7),(6,5),(5,2),(10,3),lo=1,base=2,hi=3);a.poly('bloom',(12,7),(17,5),(18,1),(13,3),lo=1,base=3,hi=4)
    a.pts('fern',4,(5,21),(6,20),(17,29),(18,30),(7,16),(16,9));return a.im
if __name__=='__main__':
    from sheet import *
    ids=[x[0] for x in old('placed')];print([i for i in ids if i not in M]);grid([(i,'',M[i]()) for i in ids if i in M],110,186,14,4,'n1.png')
