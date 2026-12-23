from cb import *
from b1 import bx,fl
C={}
def y(n,h):
    def d(f):
        def go():
            s=B(h);f(s,s.g);return s.im
        C['y%03d'%n]=go;return f
    return d
@y(2,80)
def _(s,g):
    s.e(68,g-9,38,9,'rock',lo=1,base=2,hi=4);s.stamp(s.mask('e',68,g-12,29,5),INK);s.e(68,g-11,28,3,'river',o=None,lo=1,base=2,hi=3);s.ln('lagoon',4,(52,g-11),(60,g-11))
    for u in(40,52,64,76,88,98):s.ln('rock',0,(u,g-6),(u-1,g-1))
    for x in(36,96):s.box(x,20,x+4,g-8,'teak',lo=1,base=2,hi=3)
    s.lim('teak',(38,40),(98,40),w=3,base=2);s.box(60,36,76,44,'reed',lo=1,base=2,hi=3);[s.ln('reed',1,(u,36),(u,44)) for u in(63,67,71,75)]
    s.ln('reed',3,(68,45),(68,54));s.box(63,54,73,62,'teak',lo=1,base=2,hi=3);s.ln('slate',3,(63,57),(73,57));s.lim('slate',(101,40),(108,40),(108,47),w=1,base=3)
    s.tiles([(28,22),(46,4),(90,4),(108,22)],'clay');s.person(18,'gold');s.person(120,'jade');s.pts('river',4,(12,g-14),(24,g-15),(114,g-14),(126,g-15));tuft(s,30,g,1);tuft(s,106,g,3)
@y(6,124)
def _(s,g):
    s.wall(26,62,104,g-1,'sand',2,'plank');s.thatch([(14,64),(34,28),(98,28),(118,64)]);s.win(36,74,20,16,lit=1);s.sign(66,40,1,1,'linen') if 0 else None
    s.door(80,g-28,13);s.box(33,96,60,99,'teak',lo=2,base=3,hi=4)
    s.poly('linen',(4,92),(18,86),(24,90),(24,112),(10,116),(4,110),lo=2,base=4,hi=4);s.ln('sea',2,(8,96),(20,91));s.ln('berry',2,(8,102),(16,106));s.ln('bloom',2,(9,110),(21,104))
    for x in(112,118,124):s.lim('teak',(118,92),(x-(118-x)//1 if 0 else x+(x-118),g-1),w=1,base=2)
    s.box(113,84,123,90,'slate',lo=1,base=2,hi=4);s.e(124,87,2,2,'river');s.flag(66,8,'clay',20);s.base(26,104);s.lantern(74,72,'gold')
@y(9,128)
def _(s,g):
    s.wall(20,58,116,g-1,'bloom',2,'plank');s.gable(8,128,20,62,'teak',('bloom',3));s.e(68,46,8,8,'linen',lo=2,base=3,hi=4);ic['seed'](s,68,45)
    for r,yy in enumerate((66,82,98)):
        s.box(26,yy+12,80,yy+13,'teak',lo=2,base=3)
        for i in range(6):
            c=('berry','gold','iris','clay','jade','rose')[(i+r*2)%6];x=28+i*9;s.box(x,yy+3,x+5,yy+11,'lagoon',lo=2,base=3,hi=4);s.rc(x+1,yy+6,x+4,yy+10,c,2);s.pts(c,4,(x+1,yy+6));s.rc(x,yy+2,x+5,yy+2,'teak',2)
    s.door(92,g-30,15);s.base(20,116);s.pot(10,'gold');s.pot(126,'rose')
@y(12,105)
def _(s,g):
    for x,w,r,rr,h in((2,40,'sand','reed',52),(48,40,'jade','clay',42),(94,38,'rose','teak',56)):
        s.wall(x+4,h+12,x+w-4,g-1,r,2,'plank');(s.thatch if rr=='reed' else s.tiles)([(x-1,h+14),(x+8,h-12),(x+w-8,h-12),(x+w,h+14)],rr);s.win(x+8,h+20,9,9,box='rose');s.door(x+w-17,g-20,8)
    s.ln('ember',1,(40,56),(50,52));s.ln('linen',2,(42,62),(48,62));s.pts('gold',3,(66,g-1))
    s.box(38,g-9,46,g-3,'berry',lo=1);s.e(40,g-6,1,1,'slate');s.pts('gold',4,(44,g-7));s.ln('slate',3,(45,g-10),(48,g-15))
    s.poly('linen',(88,g-8),(97,g-8),(98,g-12),(101,g-12),(101,g-8),(98,g-5),(89,g-4),lo=2,base=3,hi=4);[s.ln(INK,0,(u,g-3),(u,g)) for u in(90,96)];s.person(60,'gold')
@y(13,80)
def _(s,g):
    for i,(t,h) in enumerate(((8,60),(26,44),(44,26),(60,8))):
        yb=g-i*18;s.poly('earth',(4+i*8,yb),(6+i*8,yb-16),(130-i*8,yb-16),(132-i*8,yb),lo=0,base=1,hi=2);s.poly('river',(8+i*8,yb-9),(10+i*8,yb-16),(126-i*8,yb-16),(128-i*8,yb-9),o=P['earth'][0],lo=2,base=3,hi=4)
        for x in range(13+i*8,126-i*8,6):
            for dx,hh in((-1,4),(0,7),(1,5)):s.ln('lime' if x%4 else 'bloom',2+(dx<1),(x,yb-10),(x+dx,yb-10-hh))
            if i==3:s.pts('gold',3,(x,yb-17),(x+1,yb-16))
    s.lim('river',(120,g-60),(122,g-40),(124,g-20),(126,g-2),w=2,base=3,hi=4)
    s.poly('reed',(30,g-22),(36,g-28),(42,g-22),lo=1,base=2,hi=3);s.rc(33,g-21,39,g-14,'berry',2)
@y(14,114)
def _(s,g):
    s.wall(16,54,100,g-1,'clay',3);s.tiles([(6,56),(24,26),(92,26),(110,56)],'earth');s.chim(74,8,34,10,'rock');s.rc(22,62,72,86,INK,0);s.rc(23,63,71,85,'ember',0)
    for x in(28,40,52):s.lim('slate',(x,63),(x,68),w=1);s.e(x,72,4,3,'gold' if x!=40 else 'slate',lo=1,base=2,hi=4)
    fl(s,64,85);s.box(20,86,74,90,'teak',lo=2,base=3,hi=4)
    for x,r in((28,'berry'),(38,'gold'),(50,'bloom'),(60,'clay')):s.box(x-3,82,x+3,85,'linen',lo=2,base=3,hi=4);s.pts(r,3,(x-1,81),(x,81),(x+1,81),(x,80))
    s.awn(18,76,56,h=5);s.door(82,g-28,12);s.box(104,g-12,132,g-9,'teak',base=3);s.rc(108,g-8,109,g-1,'teak',1);s.rc(127,g-8,128,g-1,'teak',1);s.person(113,'jade',y=g-2);s.person(123,'berry',y=g-2);s.base(16,100);s.pot(8,'gold')
@y(15,148)
def _(s,g):
    s.wall(24,78,112,g-1,'linen',4,'plank');s.tiles([(14,80),(32,48),(104,48),(122,80)],'jade');s.wall(54,44,82,82,'linen',4);s.gable(46,90,18,46,'jade',('linen',3));s.sign(60,50,17,17,'linen',ic['cross'],'jade')
    s.win(30,90,14,14,'jade',box='rose');s.win(92,90,14,14,'jade',lit=1,box='gold');s.door(60,g-32,16,'jade');s.base(24,112)
    s.poly('slate',(88,112),(94,110),(97,106),(100,110),(100,115),(89,115),lo=0,base=1) if 0 else None
    s.poly('gold',(8,g-1),(7,g-7),(10,g-10),(9,g-14),(12,g-12),(15,g-14),(16,g-9),(17,g-1),lo=1,base=2,hi=3);s.pts(INK,0,(11,g-10),(14,g-10));s.lamp(126);s.flag(68,2,'berry',16)
@y(16,116)
def _(s,g):
    s.wall(6,60,58,g-1,'teak',2,'board');s.thatch([(0,62),(12,32),(52,32),(66,62)]);s.rc(20,80,44,g-1,INK,0);s.rc(21,81,43,g-1,'reed',1);s.win(26,66,12,8)
    for x in range(66,134,9):s.box(x,g-24,x+2,g-1,'teak',lo=1,base=2,hi=3)
    for v in(g-20,g-11):s.box(64,v,133,v+1,'teak',lo=2,base=3)
    for x,r in((32,'linen'),(80,'linen'),(104,'earth'),(124,'linen')):
        s.poly(r,(x-7,g-12),(x+2,g-12),(x+4,g-17),(x+8,g-15),(x+7,g-11),(x+3,g-5),(x-6,g-5),lo=1,base=3,hi=4);[s.ln(r,1,(u,g-5),(u,g-1)) for u in(x-5,x+2)];s.pts(INK,0,(x+6,g-14));s.ln('rock',1,(x+4,g-18),(x+2,g-20))
    s.sign(76,56,42,24,'linen',None,'teak');s.ln('berry',2,(82,74),(92,64));s.ln('berry',2,(92,64),(104,72));s.ln('berry',2,(104,72),(112,62));s.pts('bloom',2,(84,62),(100,66),(110,74));s.rc(95,81,97,g-24,'teak',1)
@y(17,116)
def _(s,g):
    s.wall(14,62,120,g-1,'gold',3,'plank');s.tiles([(4,64),(20,36),(114,36),(132,64)],'berry');s.wall(56,22,76,46,'gold',3);s.tiles([(50,24),(66,6),(82,24)],'berry');s.rc(60,28,72,42,'ember',0);s.poly('gold',(62,38),(64,30),(68,30),(70,38),lo=1,base=2,hi=4);s.pts('gold',1,(66,40))
    s.win(20,72,28,20,box='gold');s.door(58,g-32,17,'sea');s.sign(84,72,30,20,'fern',None,'teak');s.ln('linen',4,(88,77),(94,77));s.pts('linen',4,(98,76),(100,78),(102,76),(88,82),(90,82),(92,82),(96,82),(98,82));s.ln('linen',4,(88,87),(108,87));s.base(14,120);s.person(24,'berry');s.person(33,'jade');s.person(42,'rose');s.pot(128)
@y(18,104)
def _(s,g):
    for x0,x1 in((40,46),(96,90)):s.lim('slate',(x1,48),(x0-(4 if x0<68 else -4),g-1),w=3,lo=1,base=2,hi=4)
    s.ln('slate',1,(42,78),(92,58));s.ln('slate',1,(94,78),(44,58));s.lim('slate',(42,74),(94,74),w=2,base=3);s.lim('sea',(68,48),(68,g-6),w=3,base=2,hi=4)
    s.box(38,14,98,46,'jade',lo=1,base=2,hi=3);[s.ln('jade',1,(u,15),(u,46)) for u in range(46,98,8)];s.box(36,24,100,26,'slate',lo=2,base=3);s.box(36,40,100,42,'slate',lo=2,base=3);s.tiles([(32,14),(60,2),(76,2),(104,14)],'clay',st=4);ic['drop'](s,68,33)
    s.box(60,g-8,76,g-1,'rock',lo=1,base=2,hi=3);s.lim('gold',(76,g-8),(82,g-8),w=1,base=3);s.pts('river',4,(83,g-6),(83,g-4));s.box(80,g-4,87,g-1,'berry',lo=1);s.person(22,'gold');s.person(110,'rose');s.person(118,'jade');s.ln('slate',3,(104,20),(104,46));[s.ln('slate',3,(100,v),(106,v)) for v in range(20,46,4)]
def stall(s,x,w,r,goods,g,hh=34):
    s.rc(x+1,g-hh,x+2,g-1,'teak',1);s.rc(x+w-3,g-hh,x+w-2,g-1,'teak',1);s.awn(x-2,x+w+1,g-hh-6,r,8);s.box(x,g-14,x+w-1,g-2,'teak',lo=1,base=2,hi=3);s.ln('teak',1,(x+1,g-7),(x+w-2,g-7))
    for i,u in enumerate(range(x+3,x+w-3,5)):s.e(u,g-16,2,2,goods[i%len(goods)],lo=1,base=2,hi=4)
@y(19,80)
def _(s,g):
    s.lanterns(6,130,10,6);stall(s,4,36,'clay',['clay','lime'],g);stall(s,50,36,'jade',['gold','berry','orchard'],g);stall(s,96,36,'iris',['river','rose'],g);s.person(45,'gold');s.person(91,'berry');s.box(58,g-6,64,g,'reed',lo=1,base=2,hi=3)
@y(22,112)
def _(s,g):
    s.wall(18,60,116,g-1,'linen',4);s.tiles([(6,62),(22,44),(114,44),(130,62)],'jade',st=4);s.wall(40,34,94,46,'linen',3);s.tiles([(30,36),(48,18),(86,18),(104,36)],'jade',st=4);s.e(67,13,6,5,'gold',lo=1,base=2,hi=4);s.ln('gold',3,(67,3),(67,8))
    s.cols((24,46,82,106),64,g-3,'linen',3);[s.win(u,70,9,20,'gold',lit=1) for u in(33,92)];s.door(58,g-34,19,'teak');s.stairs(54,80,g-6);[s.win(u,37,8,6,'gold') for u in(48,62,76)];s.pot(10,'gold');s.pot(126,'rose')
@y(23,124)
def _(s,g):
    s.wall(4,64,132,g-1,'river',3,'plank');s.tiles([(0,66),(12,38),(124,38),(135,66)],'iris')
    for x,r in((14,'rose'),(40,'gold'),(88,'jade'),(112,'berry')):
        s.lim('teak',(x-7,72),(x+9,72),w=1);s.poly(r,(x-5,73),(x+7,73),(x+7,98),(x+1,95),(x-5,98),lo=1,base=2,hi=3);[s.ln('linen',4,(x-4,v),(x+6,v)) for v in(78,88)];[s.pts('gold' if r!='gold' else 'berry',3,(x-3+k*3,83)) for k in range(4)]
    s.door(58,g-36,18);s.sign(52,48,30,13,'linen',ic['loom'],'teak');s.base(4,132)
    s.tiles([(48,34),(67,14),(86,34)],'iris');s.wall(56,34,78,46,'river',3);s.win(62,35,10,8,lit=1)
    for x in(28,104):s.e(x,g-5,5,5,'linen',lo=2,base=3,hi=4);s.ln('linen',1,(x-3,g-6),(x+3,g-4))
@y(24,114)
def _(s,g):
    s.wall(34,56,130,g-1,'teak',2,'plank');s.tiles([(26,58),(40,26),(124,26),(135,58)],'fern');s.rc(42,68,90,g-1,INK,0);s.rc(43,69,89,g-2,'earth',0);s.e(66,g-20,17,17,'slate',lo=2,base=3,hi=4)
    for i in range(16):t=math.radians(i*22.5);s.poly('slate',(round(66+16*math.cos(t)),round(g-20+16*math.sin(t))),(round(66+20*math.cos(t+.1)),round(g-20+20*math.sin(t+.1))),(round(66+16*math.cos(t+.3)),round(g-20+16*math.sin(t+.3))),o=None,base=3,flat=1)
    s.e(66,g-20,3,3,'clay');s.box(38,g-14,94,g-1,'teak',lo=2,base=3,hi=4);s.ln('teak',1,(39,g-8),(93,g-8));s.win(100,70,20,14,lit=1);s.sign(98,36,22,14,'linen',ic['seed'],'teak')
    for x,yy in((8,6),(20,6),(14,16),(26,16) if 0 else (14,16)):s.e(x,g-yy,6,5,'reed',lo=1,base=3,hi=4);s.e(x,g-yy,3,2,'reed',o=None,lo=1,base=2,hi=2)
    for x in(102,114,126):s.ln('teak',1,(x,g-1),(x,g-8));s.pts('bloom',3,(x-1,g-9),(x,g-11),(x+1,g-9),(x-2,g-8),(x+2,g-8))
@y(25,80)
def _(s,g):
    s.poly('rock',(3,g-2),(6,g-52),(20,g-62),(116,g-62),(130,g-52),(133,g-2),lo=1,base=2,hi=3)
    for x0,x1,y0,y1 in((9,64,g-54,g-32),(71,127,g-54,g-32),(9,64,g-27,g-6),(71,127,g-27,g-6)):
        s.poly('river',(x0,y0+3),(x0+4,y0),(x1-4,y0),(x1,y0+3),(x1,y1-3),(x1-4,y1),(x0+4,y1),(x0,y1-3),lo=1,base=2,hi=3);s.ln('lagoon',4,(x0+8,y0+4),(x0+16,y0+4));s.ln('lagoon',4,(x1-16,y1-4),(x1-10,y1-4))
    def fish(x,yy,r,e=1):s.poly(r,(x-4*e,yy),(x,yy-2),(x+4*e,yy),(x,yy+2),o=P['sea'][0],lo=1,base=2,hi=3);s.poly(r,(x-4*e,yy),(x-7*e,yy-2),(x-7*e,yy+2),o=None,base=2);s.pts(INK,0,(x+2*e,yy-1))
    for x,yy,e in((24,g-43,1),(44,g-38,-1),(90,g-46,1),(112,g-40,-1),(26,g-14,-1),(48,g-19,1),(86,g-20,1)):fish(x,yy,'slate',e)
    fish(108,g-14,'clay');s.poly('gold',(108,g-17),(107,g-21),(110,g-19),(112,g-21),(112,g-17),lo=2,base=3,hi=4)
    for x,yy in((54,g-48),(80,g-37),(16,g-10),(120,g-22)):s.e(x,yy,4,1,'bloom',o=P['fern'][0],lo=1,base=2,hi=3);s.pts('rose',3,(x,yy-2),(x+1,yy-2))
    s.wall(58,g-70,78,g-52,'teak',2,'plank');s.thatch([(52,g-68),(62,g-78),(74,g-78),(84,g-68)])
@y(26,140)
def _(s,g):
    s.wall(12,58,96,g-1,'sand',3,'brick');s.tiles([(2,60),(18,28),(90,28),(106,60)],'clay');s.chim(72,8,40,11,'rock');s.awn(14,64,96,'berry',7);s.rc(18,106,60,126,INK,0);s.rc(19,107,59,125,'gold',3);s.rc(19,107,59,108,'gold',4)
    for yy in(113,121):
        s.ln('teak',1,(19,yy+3),(59,yy+3))
        for i,x in enumerate(range(24,58,7)):s.e(x,yy,3,2,'sand' if i%2 else 'earth',o=P['earth'][0],lo=1,base=2,hi=3)
    s.door(74,g-32,14);s.win(20,70,12,14,box='rose');s.win(42,70,12,14,lit=1,box='rose');s.sign(66,68,24,20,'linen',ic['bread'],'teak');s.base(12,96)
    for x,r in((102,'jade'),(110,'berry'),(118,'gold'),(126,'iris')):s.person(x,r,('earth','ember','rock')[x%3])
    s.tiles([(26,36),(38,20),(50,36)],'clay');s.wall(30,36,46,44,'sand',3);s.win(34,37,8,6)
@y(27,116)
def _(s,g):
    s.wall(14,72,122,g-1,'jade',3,'plank');s.tiles([(4,74),(18,58),(118,58),(132,74)],'berry',st=4);s.wall(30,40,106,60,'linen',4);s.tiles([(20,42),(38,20),(98,20),(116,42)],'berry',st=4);s.poly('gold',(18,40),(14,34),(22,38),lo=2,base=3);s.poly('gold',(118,40),(122,34),(114,38),lo=2,base=3)
    [s.win(u,45,14,11,lit=1) for u in(38,61,84)];s.lanterns(18,120,76,7,('berry','gold'));s.win(22,88,22,16,box='rose');s.door(58,g-26,20,'berry');s.box(88,g-14,116,g-11,'teak',base=3);s.rc(101,g-10,103,g-1,'teak',1);s.e(98,g-17,3,2,'jade',lo=2,base=3,hi=4);s.pts('linen',4,(108,g-16),(109,g-16));s.sign(58,6,20,14,'linen',ic['cup'],'berry');s.person(90,'gold')
@y(28,110)
def _(s,g):
    s.wall(14,54,122,g-1,'berry',3,'brick');s.trim(10,50,126,54,'linen',3);s.poly('berry',(10,49),(38,24),(98,24),(126,49),lo=1,base=2,hi=3) if 0 else s.tiles([(10,50),(24,26),(112,26),(126,50)],'slate');s.wall(52,16,84,40,'berry',3);s.gable(46,90,2,18,'slate',('linen',3));s.sign(58,20,21,15,'linen',ic['mail'],'gold')
    [s.win(u,64,14,18,'linen') for u in(22,42,82,102)];s.door(60,g-32,17,'sea',lit=1);s.base(14,122);s.box(4,g-22,11,g-4,'berry',lo=1,base=2,hi=3);s.ln(INK,0,(6,g-17),(10,g-17));s.rc(6,g-3,9,g-1,'slate',1);s.box(126,g-9,134,g-1,'teak',lo=1,base=3);s.pts('linen',4,(129,g-10),(131,g-11),(128,g-6));s.trim(18,88,56,90,'linen');s.trim(80,88,118,90,'linen')
@y(30,116)
def _(s,g):
    s.wall(6,44,92,g-1,'berry',3,'brick');s.trim(3,38,95,44,'linen',3);s.rc(14,66,62,g-1,INK,0);s.rc(15,67,61,g-1,'slate',0)
    s.box(20,86,58,g-6,'clay',lo=1,base=2,hi=3);s.rc(24,89,38,97,'lagoon',2);s.rc(42,89,54,97,'lagoon',2);s.ln(INK,0,(40,87),(40,g-6));s.rc(20,101,58,103,'linen',4);s.box(34,82,44,84,'river',lo=2,base=3,hi=4)
    for x in(27,51):s.e(x,g-4,4,3,'slate',lo=0,base=0,hi=2);s.pts('slate',4,(x,g-4))
    s.pts('gold',4,(22,99),(23,99),(55,99),(56,99));s.door(72,g-28,12);[s.win(u,50,10,11,'linen') for u in(14,34,54,74)]
    s.wall(100,16,128,g-1,'berry',3,'brick');s.rc(105,22,123,40,INK,0);s.rc(106,23,122,40,'ember',0);s.poly('gold',(108,37),(110,26),(118,26),(120,37),lo=1,base=2,hi=4);s.e(114,40,1,1,'gold',lo=1);s.tiles([(94,18),(114,2),(134,18)],'slate',st=4);s.win(108,56,12,14,'linen');s.lim('gold',(112,80),(112,g-2),w=1,base=3);s.sign(26,26,44,11,'berry',None);s.text(31,64,30);s.flag(10,20,'gold',18)
@y(31,112)
def _(s,g):
    s.wall(4,52,132,g-1,'linen',4);s.trim(1,46,135,51,'jade',2);s.wall(48,24,88,g-1,'linen',4);s.trim(45,18,91,24,'jade',2);s.sign(58,28,21,19,'linen',ic['cross'],'berry');[s.win(u,60,12,14,'jade',box='rose' if u in(10,120) else None,lit=u in(26,)) for u in(10,28,96,114)];[s.win(u,86,12,12,'jade') for u in(10,28,96,114)];s.awn(50,86,72,'jade',6);s.door(58,g-30,20,'jade');s.stairs(56,80,g-4)
    s.poly('gold',(18,46),(17,40),(20,37),(19,33),(22,35),(25,33),(26,38),(27,46),lo=1,base=2,hi=3);s.pts(INK,0,(21,37),(24,37));s.lamp(128)
@y(32,125)
def _(s,g):
    s.wall(40,66,126,g-1,'clay',3);s.tiles([(30,68),(48,40),(118,40),(134,68)],'earth');s.poly('clay',(6,g-1),(6,74),(12,58),(24,52),(34,58),(38,74),(38,g-1),lo=0,base=1,hi=2);[s.ln('clay',0,(7,v),(37,v)) for v in range(66,g,7)];s.rc(18,30,26,56,'clay',1);s.trim(16,28,28,31,'rock',2);s.e(23,22,3,2,'linen',o=P['linen'][1],lo=2,base=3);s.e(26,15,4,2,'linen',o=P['linen'][1],lo=2,base=3);s.stamp(s.mask('p',(14,g-1),(14,102),(22,96),(30,102),(30,g-1)),INK);fl(s,22,g-1,2)
    for i,yy in enumerate((76,92)):
        s.box(46,yy+12,86,yy+14,'teak',lo=2,base=3)
        for k,x in enumerate(range(51,86,9)):c=('jade','clay','river','gold','rose')[(k+i*2)%5];s.poly(c,(x-3,yy+3+k%2),(x-1,yy+k%2),(x+2,yy),(x+4,yy+4),(x+2,yy+11),(x-2,yy+11),lo=1,base=2,hi=3)
    s.door(100,g-32,14);[s.e(x,g-5,5,4,r,lo=1,base=2,hi=3) for x,r in((50,'jade'),(64,'clay'),(78,'gold'))];s.sign(66,48,28,14,'linen',ic['pot'],'teak');s.pot(128)
@y(33,148)
def _(s,g):
    q=[('clay','sea',72),('gold','berry',62),('jade','clay',76),('rose','iris',66),('river','teak',72),('lime','earth',60)]
    for i,(r,rr,t) in enumerate(q):
        x=4+i*22;s.wall(x,t+14,x+20,g-1,r,3 if r!='river' else 2);s.tiles([(x-1,t+16),(x+3,t-8),(x+17,t-8),(x+21,t+16)],rr,st=4);s.win(x+6,t+22,9,11,box='rose' if i%2 else 'gold',lit=i in(1,4));s.door(x+6,g-24,8,('sea','berry','teak','iris','clay','fern')[i]);s.chim(x+13,t-22,t-8,4,'rock',smoke=i%3==0)
        s.trim(x+2,g-34,x+18,g-32,'linen')
    s.base(4,134)
    s.ln('linen',2,(10,g-3),(30,g-3))
@y(35,116)
def _(s,g):
    s.wall(6,40,130,g-1,'plum',2);s.trim(3,34,133,40,'gold',2);s.poly('plum',(44,g-60),(48,14),(56,6),(80,6),(88,14),(92,g-60),lo=1,base=2,hi=3)
    for x in(52,84):[s.pts('gold',4,(x,v)) for v in range(14,50,4)]
    s.poly('gold',(59,30),(62,20),(68,14),(74,20),(77,30),lo=2,base=3,hi=4);[s.ln('clay',3,(68,31),(u,v)) for u,v in((57,16),(68,8),(79,16))];s.ln('clay',2,(56,32),(80,32))
    s.box(24,56,112,70,'linen',lo=2,base=4,hi=4);s.text(31,104,59,'berry',2);s.text(38,96,64,'slate',1);[s.pts('gold',3 if u%4 else 4,(u,54),(u,72)) for u in range(24,113,2)]
    for x,r in((14,'sea'),(104,'clay')):s.sign(x,80,18,26,r);s.poly('gold' if r=='sea' else 'linen',(x+4,102),(x+6,92),(x+9,86),(x+12,92),(x+14,102),o=None,lo=2,base=3,hi=4)
    s.rc(42,80,94,g-1,INK,0);[s.door(u,84,14,'gold',two=1,lit=1) for u in(46,61,76)];s.box(36,98,41,g-1,'berry',lo=1);s.ln('berry',1,(43,g-1),(93,g-1));s.person(26 if 0 else 98,'jade')
@y(36,162)
def _(s,g):
    from e1 import lattice
    lattice(s,68,16,g-26,3,22,'clay')
    s.ln('slate',3,(68,2),(68,16));s.e(68,3,2,2,'berry',lo=2,base=3,hi=4)
    for r in(8,13):
        for e in(-1,1):[s.px(68+e*round(r*math.cos(math.radians(k))),8+round(r*math.sin(math.radians(k))*.8),P['gold'][3]) for k in range(-40,41,6)]
    for yy,r in((52,'linen'),(78,'linen')):s.e(58,yy,6,6,r,lo=2,base=3,hi=4);s.e(57,yy,2,2,'slate',lo=1,base=2)
    s.wall(30,g-28,106,g-1,'river',2);s.trim(27,g-33,109,g-28,'linen',3);s.win(38,g-22,16,12,lit=1);s.win(82,g-22,16,12,lit=1);s.door(61,g-22,14);s.sign(10,g-30,16,14,'linen',ic['note'],'clay');s.rc(17,g-15,18,g-1,'slate',1);s.pot(116,'gold');s.pot(126,'rose')
@y(37,80)
def _(s,g):
    s.tiles([(2,26),(18,6),(118,6),(134,26)],'jade',st=4);s.trim(4,26,132,28,'teak',2);[s.rc(x,29,x+3,g-1,'teak',1) for x in(5,47,86,128)]
    for x,r,q in((10,'berry',['clay','gold']),(52,'gold',['lime','berry']),(92,'jade',['river','rose','orchard'])):stall(s,x,34,r,q,g,30)
    s.lanterns(12,124,32,5,('gold',));s.sign(52,8,32,12,'linen',None,'clay');s.text(57,80,12,'berry',2);s.person(48,'iris')
@y(38,124)
def _(s,g):
    s.wall(6,54,130,g-1,'linen',4,'stone');s.trim(2,48,134,54,'linen',3);s.wall(38,46,98,g-1,'linen',4);s.poly('linen',(32,46),(68,26),(104,46),lo=2,base=3,hi=4);s.ln('linen',1,(40,44),(96,44));ic['sun'](s,68,38);s.cols((42,54,78,90),54,g-10,'linen',4,5);s.door(62,g-36,13,'berry');s.stairs(42,94,g-10)
    [s.win(u,v,11,16,'teak') for u in(12,24,102,114) for v in(62,88)];s.wall(58,12,78,28,'linen',4);s.e(68,19,6,6,'linen',o=P['teak'][0],lo=3,base=4,hi=4);s.ln(INK,0,(68,19),(68,15));s.ln(INK,0,(68,19),(71,20));s.dome(68,12,9,8,'jade',4);s.flag(20,34,'berry',14);s.flag(108,34,'gold',14)
def shoph(s,g,cols,seed):
    n=len(cols);w=128//n;q=random.Random(seed)
    for i,(r,rr,aw) in enumerate(cols):
        x=4+i*w;b=x+w-1;t=22+(i*7+seed*5)%13;s.wall(x,t+12,b,g-1,r,3 if r not in('river','berry') else 2);(s.tiles([(x-1,t+14),(x+2,t-4),(b-2,t-4),(b+1,t+14)],rr,st=4) if (i+seed)%3 else (s.trim(x-1,t+4,b+1,t+12,rr,2),s.poly(r,(x+3,t+3),((x+b)//2,t-8),(b-3,t+3),lo=1,base=2,hi=3)))
        k=(w-6)//2-1
        for j in range(2):u=x+3+j*(k+2);s.win(u,t+20,k,16,'linen',lit=(i+j+seed)%4==0,box=None);
        s.trim(x+2,t+40,b-2,t+41,'linen');s.awn(x+1,b-1,g-34,aw,6);s.door(b-12,g-22,8,('teak','sea','berry','fern')[i%4]);s.rc(x+3,g-23,b-16,g-8,INK,0);s.rc(x+4,g-22,b-17,g-9,'lagoon',1 if i%2 else 0);[s.e(u,g-11,1,1,q.choice(('gold','berry','lime','rose')),o=None,lo=2,base=3) for u in range(x+6,b-17,4)]
        if i%2==0:s.sign(b-1,t+44,9,9,'linen',None,rr);s.pts(aw,2,(b+2,t+48),(b+3,t+48),(b+4,t+47),(b+3,t+49))
        if (i+seed)%2:
            s.ln(INK,0,(x+2,t+45),(b-3,t+45))
            for z,c in zip(range(x+4,b-6,7),q.sample(['linen','rose','sea','gold','jade'],4)):s.rc(z,t+46,z+4,t+51,c,3);s.ln(c,1,(z,t+51),(z+4,t+51))
@y(40,112)
def _(s,g):shoph(s,g,[('jade','clay','berry'),('gold','teak','fern'),('rose','clay','sea'),('river','earth','clay')],1);s.pot(36,'gold');s.pot(101,'rose')
@y(41,112)
def _(s,g):
    shoph(s,g,[('linen','berry','berry'),('lagoon','slate','river'),('lime','clay','clay'),('plum','iris','gold')],2);s.pot(68,'rose')
@y(42,105)
def _(s,g):
    s.wall(12,44,124,g-1,'rock',3,'stone');s.trim(8,38,128,44,'rock',3);s.poly('rock',(8,37),(68,10),(128,37),lo=1,base=2,hi=4);s.e(68,28,7,6,'gold',lo=1,base=3,hi=4);ic['coin'](s,68,28);s.cols((18,36,92,110),50,g-9,'linen',3,6);s.rc(50,54,86,g-1,INK,0);s.e(68,74,15,17,'slate',lo=1,base=2,hi=4);s.e(68,74,9,10,'slate',lo=1,base=3,hi=4);[s.ln('gold',2,(68-a,74-b),(68+a,74+b)) for a,b in((8,0),(0,8),(6,6),(6,-6))];s.e(68,74,2,2,'gold',lo=2,base=3,hi=4);s.stairs(48,88,g-6);[s.win(u,58,8,18,'gold') for u in(26,101)]
@y(43,116)
def _(s,g):
    s.wall(10,50,126,g-1,'iris',2,'brick');s.tiles([(2,52),(16,30),(120,30),(134,52)],'teak')
    for x in(16,96):
        s.rc(x-1,58,x+25,96,INK,0);s.rc(x,59,x+24,95,'gold',3)
        for v in(66,76,86,95):s.ln('teak',1,(x,v),(x+24,v))
        for v in(60,68,78,88):
            u=x+1
            q=random.Random(x+v)
            while u<x+23:c=q.choice(('berry','sea','fern','clay','iris','jade'));h=q.choice((0,1,2));s.rc(u,v+h,u+1,v+(5 if v==60 else 7),c,2);u+=q.choice((2,3))
    s.wall(48,24,88,g-1,'iris',3);s.gable(40,96,2,28,'teak',('linen',3));s.e(68,20,5,4,'linen',lo=2,base=4);ic['book'](s,68,20);s.win(58,36,20,20,'gold',lit=1,arch=1);s.door(58,g-34,20,'teak');s.stairs(56,80,g-4);s.poly('sea',(20,g-8),(24,g-13),(36,g-13),(40,g-8),lo=1) if 0 else None;s.box(4,g-6,24,g-4,'teak',base=3);s.person(14,'rose',y=g-3);s.lamp(130)
@y(45,116)
def _(s,g):
    s.wall(4,50,92,g-1,'clay',2,'brick')
    for i in range(3):x=4+i*30;s.poly('slate',(x,49),(x,30),(x+29,42),(x+29,49),lo=0,base=2,hi=3);s.poly('lagoon',(x+3,46),(x+3,36),(x+9,38),(x+9,46),lo=1,base=2,hi=4)
    s.chim(14,4,32,9,'clay');s.chim(44,8,34,9,'clay');s.sign(26,54,46,14,'gold',None,'teak');s.text(31,66,58,'berry',2);s.text(35,62,63,'berry',1);[s.win(u,74,12,12,'linen',lit=u!=30) for u in(10,30,72)];s.rc(48,76,68,g-1,INK,0);s.rc(49,77,67,g-1,'teak',1);[s.ln('teak',2,(u,77),(u,g-1)) for u in(53,58,63)]
    for x,t in((102,38),(122,48)):s.poly('gold',(x-8,g-8),(x-8,t+6),(x-4,t),(x+4,t),(x+8,t+6),(x+8,g-8),lo=1,base=2,hi=4);[s.ln('gold',1,(x-8,v),(x+8,v)) for v in(t+14,t+34)];[s.rc(u,g-7,u+1,g-1,'slate',1) for u in(x-7,x+6)];s.e(x,t+24,3,3,'linen',lo=3,base=4)
    s.lim('gold',(102,36),(102,28),(122,28),(122,46),w=2,base=2,hi=4);[s.e(u,g-5,5,4,'teak',lo=1,base=2,hi=3) for u in(12,24)]
@y(46,104)
def _(s,g):
    s.wall(4,46,132,g-1,'sand',3,'brick');s.tiles([(0,48),(14,28),(122,28),(135,48)],'fern');s.wall(54,14,82,g-1,'sand',3,'brick');s.tiles([(48,16),(68,-2),(88,16)],'fern',st=4);s.e(68,27,9,9,'linen',o=INK,lo=3,base=4,hi=4);s.ln(INK,0,(68,27),(68,21));s.ln(INK,0,(68,27),(73,29));s.pts(INK,0,(68,19),(68,35),(60,27),(76,27))
    for x in(10,28,92,110):s.stamp(s.mask('p',(x-1,82),(x-1,62),(x+3,56),(x+11,56),(x+15,62),(x+15,82)),INK);s.rc(x,63,x+14,82,'gold' if x in(28,92) else 'lagoon',3 if x in(28,92) else 1);s.rc(x+3,58,x+11,62,'gold' if x in(28,92) else 'lagoon',4 if x in(28,92) else 2);s.ln('teak',1,(x+7,57),(x+7,82))
    s.door(60,56,17,'berry')
    s.rc(0,g-3,135,g,INK,0);s.ln('slate',3,(0,g-2),(135,g-2));[s.rc(u,g-1,u+4,g,'teak',1) for u in range(1,135,9)]
    s.box(6,g-20,52,g-5,'berry',lo=1,base=2,hi=3);[s.rc(u,g-17,u+7,g-11,'gold',3) for u in(10,21,32,43)];s.ln('gold',3,(7,g-8),(51,g-8));[s.e(u,g-4,2,2,'slate',lo=0,base=1,hi=3) for u in(13,22,36,45)];s.trim(4,g-22,54,g-21,'slate',2)
def tower(s,x,b,t,e,wr,wt,gl='lagoon',floor=12,lit=20,bal=0,seed=1,tex='plaster',ww=9,wh=8):
    s.wall(x,t,b,e,wr,wt,tex);q=random.Random(seed);n=(b-x-3)//(ww+3);off=(b-x-n*(ww+3)+3)//2
    for v in range(t+4,e-floor+3,floor):
        for i in range(n):
            u=x+off+i*(ww+3);s.win(u,v,ww,wh,'linen' if wr!='linen' else 'slate',lit=q.random()<lit/100)
            if bal and q.random()<bal/100:s.rail(u-1,u+ww,v+wh-2,'slate',3);(s.pts('bloom',3,(u+1,v+wh-3),(u+2,v+wh-4),(u+3,v+wh-3)),s.pts('rose',3,(u+2,v+wh-5))) if q.random()<.6 else (s.rc(u+1,v+wh-2,u+3,v+wh+2,q.choice(('rose','gold','jade','sea')),3))
@y(48,140)
def _(s,g):
    tower(s,8,60,28,g-24,'sand',4,lit=30,bal=60,seed=3);tower(s,64,128,46,g-24,'sand',4,lit=30,bal=60,seed=5);s.tiles([(2,30),(12,12),(56,12),(66,30)],'berry',st=4);s.tiles([(60,48),(70,32),(122,32),(134,48)],'berry',st=4);s.trim(4,g-26,132,g-22,'gold',2);s.wall(6,g-21,130,g-1,'linen',4)
    s.awn(46,90,g-24,'berry',7);[s.door(u,g-16,12,'gold',two=1,lit=1) for u in(54,70)];s.rc(56,g-1,80,g,'berry',2);[s.win(u,g-17,14,11,'gold',lit=1) for u in(12,30,96,113)];s.poly('gold',(28,12),(24,4),(30,8),(34,0),(38,8),(44,4),(40,12),lo=1,base=3,hi=4);s.pot(48,'rose');s.pot(88,'rose');s.sign(78,20,40,11,'sea',None);s.text(83,112,24);[s.rc(u,31,u+1,33,'slate',1) for u in(84,110)]
@y(49,140)
def _(s,g):
    tower(s,36,100,20,g-1,'linen',4,'river',floor=14,lit=35,seed=7,ww=11);tower(s,4,34,62,g-1,'lagoon',4,floor=14,lit=30,seed=2);tower(s,102,132,62,g-1,'lagoon',4,floor=14,lit=30,seed=4);[s.trim(a,b,c,b+3,'river',2) for a,b,c in((33,16,103),(2,58,34),(102,58,134))];s.box(56,24,80,48,'linen',lo=3,base=4,hi=4);s.rc(65,27,71,45,'berry',2);s.rc(59,33,77,39,'berry',2)
    s.rc(44,g-26,92,g-1,INK,0);s.rc(45,g-25,91,g-1,'lagoon',2);s.awn(42,94,g-32,'river',6);[s.door(u,g-20,14,'river',two=1,lit=1) for u in(52,68)]
    s.box(104,g-14,130,g-3,'linen',lo=2,base=4,hi=4);s.rc(122,g-12,129,g-8,'river',3);s.rc(110,g-12,112,g-6,'berry',2);s.rc(108,g-10,114,g-8,'berry',2);[s.e(u,g-3,2,2,'slate',lo=0,base=1,hi=3) for u in(109,125)];s.pts('berry',3,(118,g-16),(119,g-16));s.e(68,10,6,2,'slate',lo=1,base=2);s.poly('jade',(54,14),(56,6),(80,6),(82,14),lo=1,base=2,hi=3) if 0 else None;s.pot(12,'gold');s.pot(24,'rose')
@y(50,148)
def _(s,g):
    tower(s,10,126,44,g-1,'clay',3,lit=25,seed=9,floor=20,ww=15,wh=13,tex='brick');s.trim(6,38,130,44,'linen',3);s.wall(48,20,88,g-1,'linen',3,'stone');s.trim(44,14,92,20,'slate',2);s.sign(56,24,25,19,'linen',ic['gear'],'slate')
    s.rc(54,50,82,86,INK,0);s.wall(56,66,80,85,'gold',3,'plank');s.tiles([(53,68),(58,56),(78,56),(83,68)],'berry',st=4);s.win(62,71,12,10,lit=1);s.trim(52,87,84,89,'gold',2);s.door(58,g-36,20,'sea',lit=1);s.stairs(56,80,g-5)
    s.lim('slate',(16,37),(16,18),(34,18),w=2,base=3);s.ln('slate',3,(32,19),(32,28));s.box(28,28,37,34,'gold',lo=1,base=2,hi=3);s.poly('sea',(98,36),(104,26),(122,26),(118,36),lo=0,base=1,hi=3);[s.ln('river',4,(103+k*5,27),(99+k*5,35)) for k in(0,1,2,3)];s.base(10,46);s.base(90,126)
@y(52,112)
def _(s,g):
    shoph(s,g,[('gold','clay','berry'),('jade','teak','clay'),('linen','slate','sea'),('clay','earth','fern'),('rose','berry','iris')],4);s.lanterns(8,128,18,8,('berry','gold','jade','rose'))
@y(53,108)
def _(s,g):
    s.wall(6,58,130,g-1,'linen',3);s.trim(2,53,134,58,'gold',2)
    for i,(cx,r) in enumerate(((36,30),(100,30),(68,44))):
        s.poly('berry' if i==2 else 'clay',(cx-r//1,53),(cx-r+4,34 if i<2 else 28),(cx-r//2,16 if i<2 else 8),(cx,8 if i<2 else 2),(cx+r//2,16 if i<2 else 8),(cx+r-4,34 if i<2 else 28),(cx+r,53),lo=1,base=2,hi=3)
        for k in range(-3,4):s.ln('gold',2,(cx,10 if i<2 else 4),(cx+k*r//4,52))
        s.e(cx,6 if i<2 else 2,2,2,'gold',lo=2,base=3,hi=4)
    s.cols((10,26,42,90,106,122),62,g-9,'linen',4,5);s.rc(50,64,86,g-1,INK,0);s.poly('berry',(51,64),(66,64),(62,82),(51,g-6),lo=1,base=2,hi=3);s.poly('berry',(85,64),(70,64),(74,82),(85,g-6),lo=1,base=2,hi=3);s.rc(60,86,76,g-6,'gold',3);s.stairs(46,90,g-7);[s.win(u,70,8,18,'gold',lit=1) for u in(17,33,97,113)];s.sign(56,42,24,13,'linen',ic['note'])
@y(54,116)
def _(s,g):
    s.wall(4,52,104,g-1,'river',3,'brick')
    for i in range(3):x=4+i*34;s.poly('lagoon',(x,51),(x,28),(x+33,44),(x+33,51),lo=1,base=2,hi=4);s.ln('lagoon',1,(x+11,34),(x+11,51));s.ln('lagoon',1,(x+22,39),(x+22,51))
    s.chim(18,4,30,8,'clay');s.chim(52,8,34,8,'clay');[s.win(u,60,14,16,'slate',lit=1) for u in(10,28,82)];s.rc(48,70,76,g-1,INK,0);s.rc(49,71,75,g-1,'clay',1);s.poly('clay',(54,g-1),(54,94),(62,86),(70,94),(70,g-1),o=None,lo=2,base=3,hi=3);s.poly('gold',(57,g-1),(58,98),(62,92),(66,98),(67,g-1),o=None,lo=3,base=3,hi=4)
    s.e(118,g-17,15,16,'jade',lo=1,base=2,hi=4);s.poly('iris',(110,g-24),(118,g-20),(126,g-12),(118,g-8),(112,g-14),o=None,lo=2,base=3,hi=4);s.poly('gold',(112,g-10),(120,g-14),(124,g-22),(122,g-10),o=None,lo=2,base=3);s.poly('linen',(108,g-24),(112,g-29),(111,g-22),o=None,flat=1,base=4);s.base(4,104)
    [s.poly(r,(x-3,g-1),(x-3,g-8),(x-1,g-11),(x-1,g-15),(x+1,g-15),(x+1,g-11),(x+3,g-8),(x+3,g-1),lo=1,base=3,hi=4) for x,r in((14,'jade'),(24,'rose'),(34,'gold'))]
@y(55,140)
def _(s,g):
    tower(s,4,56,14,g-1,'clay',4,lit=30,bal=70,seed=11);tower(s,84,132,26,g-1,'sand',4,lit=30,bal=70,seed=14);s.trim(1,9,59,14,'linen',3);s.trim(81,21,135,26,'linen',3);s.poly('jade',(12,8),(13,1),(28,1),(29,8),lo=1,base=2,hi=3);s.box(104,12,120,20,'river',lo=1,base=2,hi=3)
    s.door(22,g-20,14,'sea',lit=1);s.door(102,g-20,14,'berry',lit=1);s.awn(18,42,g-26,'river',5);s.awn(98,122,g-26,'berry',5)
    s.lim('earth',(70,g-1),(70,g-46),w=4,lo=0,base=1,hi=2)
    for i,(u,v) in enumerate(((70,g-66),(62,g-60),(78,g-60),(60,g-50),(80,g-50),(70,g-54))):c1.bunch(s,u,v,c1.RAMPS['mid'],c1.LV['long'],i,1-(u>70))
    [s.e(u,v,2,3,'gold',lo=2,base=3,hi=4) for u,v in((64,g-48),(74,g-44),(78,g-54),(66,g-60))];s.person(62,'rose');s.person(78,'jade')
