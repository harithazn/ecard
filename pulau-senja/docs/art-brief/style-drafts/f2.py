from f1 import *
def y2(n,h):return y(n,h)
def spire(s,x,b,t,r,tt=2,w=None):
    c=(x+b)//2;s.poly(r,(x,t+(b-x)//2),(c,t),(b,t+(b-x)//2),lo=max(0,tt-1),base=tt,hi=min(4,tt+1))
def lobby(s,x,b,h,r,aw,w=16):s.wall(x,s.g-h,b,s.g-1,r,3);s.awn((x+b)//2-w,(x+b)//2+w,s.g-h-1,aw,6);s.door((x+b)//2-8,s.g-h+9,16,'gold',two=1,lit=1);[s.win(u,s.g-h+5,9,h-10,'gold',lit=1) for u in(x+4,b-12) if b-x>50]
def vines(s,pts):
    for x,yy,h in pts:
        s.ln('fern',1,(x,yy),(x,yy+h))
        for v in range(0,h,3):s.pts('bloom',2+(v%2),(x-1+(v//3%2)*2,yy+v),(x+(v//3%2)*1,yy+v))
@y(58,116)
def _(s,g):
    s.poly('fern',(0,g-1),(6,g-34),(26,g-62),(52,g-74),(84,g-74),(112,g-60),(130,g-32),(135,g-1),lo=1,base=2,hi=3);s.wall(30,50,106,g-1,'rock',3,'stone');s.trim(26,44,110,50,'rock',3)
    s.e(68,80,21,21,'slate',lo=1,base=2,hi=4);s.e(68,80,15,15,'jade',lo=1,base=2,hi=4);s.ln('slate',4,(68,60),(68,100));s.ln('slate',4,(48,80),(88,80));s.e(68,80,5,6,'earth',lo=1,base=2,hi=3);s.pts('bloom',3,(68,72),(67,71),(66,70),(69,71),(70,70));s.door(60,g-14,16,'slate',two=1)
    [s.win(u,58,9,14,'slate',lit=1) for u in(36,91)];[s.win(u,84,9,14,'slate') for u in(36,91)];s.lim('slate',(68,43),(68,28),w=1,base=3);s.poly('linen',(56,30),(60,38),(76,38),(80,30),lo=1,base=3,hi=4)
    [tuft(s,u,v,k) for u,v,k in((12,g-16,1),(22,g-40,2),(118,g-30,3),(124,g-8,1))]
@y(59,188)
def _(s,g):
    tower(s,22,114,50,g-34,'sand',4,lit=30,seed=21,floor=14,ww=11);tower(s,40,96,22,48,'sand',4,lit=30,seed=5);s.trim(18,45,118,50,'berry',2);s.trim(36,17,100,22,'berry',2);s.trim(18,g-38,118,g-34,'berry',2)
    s.box(46,60,90,96,'linen',lo=3,base=4,hi=4);s.text(50,86,64,'slate',0);s.rc(50,70,66,84,'slate',1);s.rc(52,72,64,82,'river',2);s.poly('gold',(54,82),(58,76),(64,82),o=None,base=3,flat=1);[s.ln('slate',2,(69,v),(86,v)) for v in range(70,92,3)];[s.ln('slate',2,(50,v),(66,v)) for v in(87,90)]
    s.wall(14,g-32,122,g-1,'berry',2,'brick');s.awn(18,56,g-34,'berry',6);s.awn(80,118,g-34,'berry',6);s.door(58,g-26,20,'gold',lit=1);[(s.rc(x-1,g-24,x+28,g-7,INK,0),s.rc(x,g-23,x+27,g-8,'gold',3),[s.rc(x+2+k*6,g-20,x+6+k*6,g-12,'linen',4) for k in range(4)],[s.ln('slate',1,(x+3+k*6,g-18),(x+5+k*6,g-18)) for k in range(4)]) for x in(22,84)]
    s.ln('slate',3,(68,2),(68,17));s.flag(69,3,'berry',12);s.box(4,g-10,12,g-2,'linen',lo=2,base=4,hi=4);s.ln('slate',2,(5,g-7),(11,g-7));s.ln('slate',2,(5,g-4),(11,g-4))
@y(60,108)
def _(s,g):
    b=s.dome(68,g-18,62,74,'lagoon',8,2)
    for v in(g-36,g-54,g-72):
        for x in range(136):
            if b[x,v]:s.p[x,v]=P['lagoon'][0]
    for x,yy,r in((30,g-30,'mid'),(50,g-44,'bright'),(68,g-60,'mid'),(88,g-46,'deep'),(108,g-30,'mid'),(42,g-28,'deep'),(94,g-28,'bright'),(68,g-36,'bright'),(58,g-28,'mid'),(80,g-28,'mid')):s.bush(x,yy,x,r)
    [s.pts(r,3,(x,yy),(x+1,yy),(x,yy+1)) for x,yy,r in((34,g-34,'rose'),(52,g-48,'gold'),(90,g-48,'rose'),(70,g-64,'clay'),(106,g-34,'iris'),(64,g-40,'rose'))];s.ln('lagoon',4,(26,g-58),(40,g-76));s.ln('lagoon',4,(28,g-58),(42,g-76))
    s.wall(4,g-18,132,g-1,'linen',4);s.trim(2,g-21,134,g-18,'jade',2);s.door(58,g-26,20,'jade',lit=1);s.trim(54,g-32,82,g-29,'jade',2);[s.win(u,g-14,11,8,'jade') for u in(10,26,42,86,102,118)];s.pot(52,'rose');s.pot(86,'gold');s.person(112,'clay')
@y(61,90)
def _(s,g):
    s.poly('linen',(3,g-8),(3,g-38),(16,g-54),(44,g-64),(92,g-64),(120,g-54),(133,g-38),(133,g-8),(120,g-1),(16,g-1),lo=1,base=3,hi=4);s.e(68,g-42,52,17,'berry',lo=0,base=1,hi=2)
    q=random.Random(6)
    for _i in range(170):
        a=q.random()*6.283;r=q.uniform(.72,.96);s.pts(q.choice(('gold','linen','sea','rose','jade','clay')),3,(round(68+50*r*math.cos(a)),round(g-42+15*r*math.sin(a))))
    s.e(68,g-40,32,9,'bloom',lo=1,base=2,hi=3);s.ln('linen',4,(68,g-48),(68,g-32));s.e(68,g-40,5,2,'linen',o=None,flat=1,base=4);s.e(68,g-40,4,1,'bloom',o=None,flat=1,base=2);s.ln('linen',4,(38,g-43),(38,g-37));s.ln('linen',4,(98,g-43),(98,g-37))
    for x,h in((8,78),(38,86),(98,86),(128,78)):
        s.lim('slate',(x,g-40 if x in(8,128) else g-60),(x,g-h+4),w=1,base=3);s.box(x-5,g-h,x+5,g-h+5,'gold',lo=2,base=3,hi=4)
    s.poly('jade',(10,g-52),(38,g-78),(98,g-78),(126,g-52),(110,g-60),(92,g-68),(44,g-68),(26,g-60),lo=1,base=2,hi=3)
    for u in range(12,126,14):s.rc(u,g-22,u+8,g-3,INK,0);s.rc(u+1,g-20,u+7,g-3,'gold' if u%4 else 'lagoon',3 if u%4 else 1)
    s.sign(50,g-30,36,9,'berry');s.text(54,82,g-27);s.flag(20,g-70,'gold',14);s.flag(112,g-70,'berry',14)
@y(63,104)
def _(s,g):
    s.wall(4,46,132,g-1,'jade',2,'brick');s.poly('slate',(0,46),(6,28),(34,20),(102,20),(130,28),(135,46),lo=1,base=2,hi=3);[s.ln('slate',1,(u,22),(u-4 if u<68 else u+4,45)) for u in range(20,124,13)];s.box(44,14,92,24,'lagoon',lo=1,base=2,hi=4)
    for i,(x,r) in enumerate(((10,'berry'),(73,'gold'))):
        s.rc(x-1,56,x+53,g-1,INK,0);s.rc(x,57,x+52,g-1,'slate',0);s.box(x+5,64,x+47,g-6,r,lo=1,base=2,hi=3);s.rc(x+6,g-20,x+46,g-14,'linen',4);s.rc(x+8,68,x+44,79,INK,0);[s.rc(u,69,u+7,78,'lagoon',2) for u in range(x+9,x+43,9)];s.e(x+26,g-10,3,2,'gold',lo=2,base=3,hi=4);[s.e(u,g-4,3,3,'slate',lo=0,base=1,hi=3) for u in(x+14,x+38)]
        s.ln('slate',3,(x+20,63),(x+26,58));s.ln('slate',3,(x+32,63),(x+26,58));s.ln('gold',3,(x,57),(x+52,57))
    s.sign(56,30,24,13,'linen',None,'berry');s.poly('gold',(70,31),(64,37),(68,37),(66,42),(72,35),(68,35),o=None,lo=2,base=3,flat=1);s.rc(0,g-2,135,g,INK,0);s.ln('slate',3,(0,g-1),(135,g-1));s.box(65,g-8,71,g-2,'river',lo=1,base=2,hi=3)
def glasst(s,x,b,t,e,r,tt=1,lit=8,seed=1,sx=7,sy=6):s.glass(x,t,b,e,r,tt,sx,sy,lit,seed);s.ln(r,4,(x,t),(x,e));s.ln(r,0,(b,t),(b,e))
@y(64,188)
def _(s,g):
    s.poly('river',(26,40),(68,14),(110,40),lo=1,base=2,hi=4);glasst(s,26,110,40,g-32,'river',1,12,3);s.trim(22,38,114,42,'linen',3);[s.trim(24,v,112,v+2,'linen',3) for v in(82,124)];s.cols((20,112),44,g-32,'linen',3,5)
    s.poly('gold',(54,58),(68,52),(82,58),(82,70),(76,80),(68,85),(60,80),(54,70),lo=1,base=2,hi=4);s.poly('sea',(59,61),(68,57),(77,61),(77,70),(72,76),(68,79),(64,76),(59,70),o=None,lo=0,base=1,hi=2);ic['star'](s,68,67);lobby(s,12,124,30,'linen','river',20);s.ln('slate',3,(68,2),(68,14));s.pts('berry',3,(68,1),(67,1),(69,1));s.pot(18,'rose') if 0 else s.lamp(6);s.lamp(130)
@y(65,140)
def _(s,g):
    s.wall(6,26,130,g-1,'rose',2);s.trim(2,20,134,26,'gold',2);s.poly('rose',(40,20),(46,8),(56,2),(80,2),(90,8),(96,20),lo=1,base=2,hi=3);s.text(50,88,11,'gold',4)
    for k,x in enumerate((12,40,82,110)):
        s.stamp(s.mask('p',(x-1,66),(x-1,40),(x+4,33),(x+11,33),(x+16,40),(x+16,66)),INK);s.rc(x,41,x+15,65,'plum',1);s.rc(x+4,34,x+11,40,'plum',1);r=('gold','jade','berry','linen')[k];s.pts('linen',1,(x+7,40),(x+8,40),(x+7,41),(x+8,41));s.poly(r,(x+5,43),(x+10,43),(x+9,48),(x+13,63),(x+2,63),(x+6,48),lo=1,base=3 if r=='linen' else 2,hi=4 if r=='linen' else 3)
        s.trim(x-2,66,x+17,68,'gold',2)
    s.rail(59,77,64,'gold',5);s.win(60,40,17,22,'gold',lit=1);s.trim(4,76,132,80,'gold',2);[s.awn(a,b,82,c,7) for a,b,c in((8,46,'plum'),(90,128,'plum'),(50,86,'gold'))]
    s.rc(9,92,45,g-8,INK,0);s.rc(10,93,44,g-9,'gold',4);s.rc(91,92,127,g-8,INK,0);s.rc(92,93,126,g-9,'gold',4)
    for x,r in((18,'sea'),(34,'berry'),(100,'jade'),(116,'iris')):s.e(x,100,2,2,'linen',lo=1,base=1);s.poly(r,(x-3,104),(x+3,104),(x+2,110),(x+6,g-12),(x-6,g-12),(x-2,110),lo=1,base=2,hi=3)
    s.door(56,g-44,24,'gold',two=1,lit=1);s.ln('berry',3,(50,g-6),(86,g-6));[s.rc(u,g-9,u+1,g-1,'gold',2) for u in(50,86)]
@y(66,124)
def _(s,g):
    s.wall(4,50,72,g-1,'river',3,'brick');s.tiles([(0,52),(12,30),(64,30),(76,52)],'sea');s.sign(26,58,24,18,'linen',ic['drop'],'river');[s.win(u,60,12,14,'linen',lit=u==56) for u in(9,56)];s.door(30,g-30,16,'sea')
    s.lim('jade',(72,64),(86,64),(86,46),(110,46),(110,60),w=4,lo=1,base=2,hi=4);s.e(86,64,4,4,'gold',lo=1,base=2,hi=4)
    for x,t,r in((96,58,'lagoon'),(122,66,'lagoon')):s.poly(r,(x-12,g-10),(x-12,t+5),(x-7,t),(x+7,t),(x+12,t+5),(x+12,g-10),lo=1,base=2,hi=4);s.rc(x-10,t+22,x+9,g-11,'river',2 if x<100 else 3);s.ln('lagoon',4,(x-10,t+22),(x+8,t+22));s.pts('lagoon',4,(x-4,t+34),(x+3,t+30),(x-2,t+42),(x+5,t+44))
    s.poly('rock',(4,g-1),(6,g-10),(130,g-10),(134,g-1),lo=1,base=2,hi=3);s.poly('river',(10,g-3),(12,g-8),(124,g-8),(127,g-3),o=None,lo=2,base=3,hi=4);s.ln('lagoon',4,(20,g-6),(30,g-6));s.ln('lagoon',4,(80,g-5),(92,g-5));s.poly('gold',(46,g-9),(52,g-9),(54,g-12),(56,g-10),(54,g-6),(47,g-6),lo=2,base=3,hi=4)
@y(67,108)
def _(s,g):
    s.wall(8,60,128,g-1,'plum',2);s.trim(4,54,132,60,'gold',2)
    for i in range(9):x=30+i*9;h=(14,22,32,42,48,42,32,22,14)[i];s.poly('gold',(x-3,54),(x-3,54-h+3),(x,54-h-1),(x+3,54-h+3),(x+3,54),lo=1,base=2,hi=4);s.rc(x-1,50-h//5,x+1,50-h//5+2,INK,0)
    for x in(16,38,84,106):s.win(x,68,13,20,'gold',lit=x in(38,84),arch=1)
    s.door(58,g-38,20,'iris');s.stairs(54,82,g-6);s.trim(10,g-10,48,g-8,'gold',2);s.trim(88,g-10,126,g-8,'gold',2)
    for i,k in enumerate(range(20,46,3)):s.rc(k,95,k+2,95,'linen',4)
    for x,yy in((14,30),(120,34),(112,18),(22,14)):s.ln('iris',1,(x+2,yy-6),(x+2,yy));s.e(x,yy+1,2,1,'iris',lo=1,base=2,hi=3);s.pts('iris',2,(x+3,yy-6),(x+4,yy-5))
    s.person(48,'gold');s.ln('teak',3,(52,g-8),(54,g-2))
@y(68,188)
def _(s,g):
    s.poly('iris',(40,g-1),(46,60),(90,60),(96,g-1),lo=1,base=1,hi=2)
    q=random.Random(8)
    for v in range(70,g-34,12):
        for u in(52,64,76):s.win(u,v,8,8,'linen',lit=q.random()<.35)
    s.trim(34,54,102,60,'gold',2);s.dome(68,53,33,40,'lagoon',5,2);s.rc(63,16,73,52,INK,0);s.rc(64,17,72,52,'iris',0);s.lim('slate',(68,44),(86,12),w=7,lo=1,base=3,hi=4);s.lim('gold',(82,20),(84,16),w=7,lo=1,base=2,hi=4);s.e(88,9,4,4,'river',lo=2,base=3,hi=4)
    [s.pts('gold',4,(u,v),(u-1,v),(u+1,v),(u,v-1),(u,v+1)) for u,v in((18,20),(116,30),(26,62),(112,80))];s.wall(24,g-32,112,g-1,'iris',2,'stone');s.trim(20,g-37,116,g-32,'gold',2);s.door(59,g-26,18,'gold',lit=1);[s.win(u,g-26,12,16,'gold',lit=1) for u in(30,94)];s.poly('gold',(52,g-41),(58,g-46),(63,g-44),(58,g-42),(60,g-38),lo=2,base=3,hi=4) if 0 else None;s.base(24,112);s.pot(16,'rose');s.pot(120,'gold')
@y(70,116)
def _(s,g):
    for x,b in((2,42),(94,134)):tower(s,x,b,52,g-1,'clay',3,lit=25,floor=16,seed=x,ww=9,wh=11,tex='brick');s.tiles([(x-2,54),(x+6,36),(b-6,36),(b+2,54)],'jade',st=4)
    s.wall(40,54,96,g-1,'linen',4);s.poly('linen',(34,54),(68,34),(102,54),lo=2,base=3,hi=4);ic['book'](s,68,46);s.cols((44,55,77,88),56,g-12,'linen',4,5);s.door(62,g-40,12,'teak');s.stairs(42,94,g-12)
    s.wall(56,14,80,34,'clay',3,'brick');s.dome(68,13,14,12,'gold',5);s.e(68,24,7,7,'linen',lo=3,base=4);s.ln(INK,0,(68,24),(68,19));s.ln(INK,0,(68,24),(64,24));s.person(20,'iris','ember');s.person(112,'jade');s.person(120,'berry')
@y(71,164)
def _(s,g):
    q=random.Random(12)
    s.wall(24,24,112,g-1,'linen',4)
    for i,v in enumerate(range(28,g-20,17)):
        [s.win(u,v,12,11,'jade',lit=q.random()<.3) for u in(30,48,76,94)];e=i%2;x,b=(16,70) if e else(66,120);s.box(x,v+12,b,v+15,'jade',lo=1,base=2,hi=3)
        for u in range(x+4,b,8):
            k=q.randint(0,3)
            if k==0:s.bush(u,v+8,u+i,'mid')
            elif k==1:s.ln('bloom',2,(u,v+11),(u,v+5));s.e(u,v+4,1,2,'berry',lo=1)
            elif k==2:s.pts('gold',3,(u,v+7),(u+1,v+7),(u,v+8));s.ln('bloom',2,(u,v+9),(u,v+11));s.ln('bloom',3,(u+2,v+8),(u+2,v+11))
            else:s.e(u,v+9,3,1,'bloom',lo=1,base=2,hi=3)
        vines(s,[(x+3,v+16,8),(b-4,v+16,6)])
    [s.bush(u,18,u,('mid','bright')[u%2]) for u in range(30,110,9)];s.tree(50,10,k=3,to=20);s.tree(84,12,k=8,to=20);s.door(60,g-20,16,'jade',lit=1)
@y(72,148)
def _(s,g):
    s.wall(6,64,130,g-1,'stone',3,'stone');s.trim(2,58,134,64,'stone',3);s.rc(40,72,96,g-1,INK,0);s.rc(41,73,95,g-9,'lagoon',1);s.poly('earth',(41,g-9),(41,112),(52,108),(66,112),(82,107),(95,111),(95,g-9),o=None,lo=0,base=1,hi=2);[s.ln('earth',0,(u,v),(u+4,v+5)) for u,v in((48,114),(60,118),(74,114),(84,118))];s.lim('earth',(68,110),(66,98),(60,90),w=1,flat=1,base=1);s.ln('earth',1,(66,99),(74,92));s.pts('bloom',3,(75,91),(76,90),(74,90));s.pts('bloom',2,(75,92));s.ln('lagoon',4,(46,96),(56,78));s.ln('lagoon',4,(49,96),(59,78));s.trim(38,g-9,98,g-6,'gold',2)
    s.poly('stone',(14,58),(68,24),(122,58),lo=1,base=2,hi=4);s.e(68,46,8,7,'fern',lo=1,base=2,hi=3);s.pts('gold',4,(68,42),(68,43));s.ln('bloom',4,(68,44),(68,50));s.pts('bloom',4,(66,46),(70,45));s.cols((12,28,102,118),66,g-7,'stone',4,6);s.door(20,g-6,1) if 0 else None;s.stairs(20,116,g-5);s.poly('fern',(64,22),(60,14),(68,18),lo=1,base=3);s.poly('fern',(70,22),(78,10),(70,16),lo=1,base=3,hi=4);s.ln('earth',2,(68,24),(69,14))
@y(73,188)
def _(s,g):
    for x,b,t,sd in((20,48,58,1),(88,116,46,2),(44,92,20,3)):glasst(s,x,b,t,g-30,'gold' if sd==3 else 'jade',1 if sd<3 else 1,10,sd);s.trim(x-2,t-3,b+2,t,'linen',3)
    s.e(68,42,14,14,'river',lo=1,base=2,hi=3);s.poly('bloom',(58,36),(66,32),(70,38),(64,46),(60,44),o=None,lo=2,base=3);s.poly('bloom',(72,44),(80,40),(80,46),(74,52),o=None,lo=2,base=2);s.ln('gold',3,(54,42),(82,42));[s.ln('linen',3,(46,v),(90,v)) for v in(62,104)];lobby(s,12,124,28,'linen','jade',20);s.poly('linen',(60,17),(68,2),(76,17),lo=1,base=3,hi=4)
    for i,r in enumerate(('berry','gold','jade','river','rose','iris')):x=14+i*9 if i<3 else 90+(i-3)*9;s.ln('slate',3,(x,g-46),(x,g-29));s.poly(r,(x+1,g-46),(x+6,g-45),(x+6,g-41),(x+1,g-41),lo=1,base=2,hi=3)
@y(75,188)
def _(s,g):
    tower(s,34,102,52,g-34,'clay',3,lit=35,seed=31,floor=14,ww=10);s.trim(30,46,106,52,'linen',4);s.box(24,72,40,g-40,'berry',lo=1,base=2,hi=3)
    for i,v in enumerate(range(78,g-48,14)):s.text(28,36,v,'gold',4);s.text(28,34,v+5,'linen',4)
    from e1 import lattice
    lattice(s,68,8,46,2,10,'berry');s.e(68,5,3,3,'gold',lo=2,base=3,hi=4)
    for r in(9,14):
        for e in(-1,1):[s.px(68+e*round(r*math.cos(math.radians(k))),8+round(r*math.sin(math.radians(k))),P['gold'][4]) for k in range(-40,41,5)]
    for x,yy,w in((46,38,8),(92,38,8)):s.e(x,yy,w,w-1,'linen',lo=2,base=3,hi=4);s.e(x+2,yy-1,w-4,w-4,'slate',lo=2,base=3,hi=4);s.ln('slate',1,(x,yy),(x+6,yy-6))
    s.wall(16,g-32,120,g-1,'linen',4);s.rc(22,g-28,54,g-8,INK,0);s.rc(23,g-27,53,g-9,'river',1);s.person(33,'gold',y=g-10);s.person(43,'rose',y=g-10);s.ln('gold',3,(24,g-26),(52,g-26));s.door(60,g-26,18,'berry',lit=1);s.sign(84,g-28,30,14,'berry',None);s.text(88,110,g-23,'linen',4);s.pot(126,'gold')
@y(76,108)
def _(s,g):
    s.wall(4,60,132,g-1,'linen',4);s.poly('river',(0,60),(8,36),(28,18),(56,10),(80,10),(108,18),(128,36),(135,60),lo=1,base=2,hi=4)
    for u in(18,34,50,68,86,102,118):s.ln('linen',3,(68+(u-68)//2,12+abs(u-68)//8),(u,59))
    for v,k in((44,6),(28,20)):s.ln('linen',3,(k,v),(135-k,v))
    s.trim(0,56,135,61,'gold',2);s.sign(48,64,40,13,'slate');s.text(52,84,68,'gold',4);s.text(52,78,72,'jade',4)
    for x,r in((2,'berry'),(74,'sea')):
        s.poly(r,(x,g-5),(x,g-22),(x+46,g-22),(x+56,g-16),(x+60,g-5),lo=1,base=2,hi=3);s.rc(x+4,g-19,x+42,g-13,INK,0);[s.rc(u,g-18,u+6,g-14,'gold',3) for u in range(x+5,x+40,8)];s.poly('lagoon',(x+45,g-19),(x+52,g-15),(x+45,g-14),lo=1,base=2,hi=4);s.ln('linen',4,(x+1,g-9),(x+56,g-9))
    s.rc(0,g-4,135,g,INK,0);s.ln('slate',3,(0,g-3),(135,g-3));[s.rc(u,g-2,u+4,g-1,'teak',1) for u in range(1,135,9)];[s.win(u,66,12,10,'gold',lit=1) for u in(10,28,96,114)]
@y(77,212)
def _(s,g):
    for x,b,r,sd in((12,54,'river',5),(82,124,'clay',6)):
        c=(x+b)//2
        if r=='river':glasst(s,x,b,60,g-24,'river',1,12,sd)
        else:glasst(s,x,b,60,g-24,'clay',1,14,sd)
        glasst(s,x+5,b-5,32,57,r,1,10,sd+3);s.trim(x-2,57,b+2,60,'linen',3);s.trim(x+3,29,b-3,32,'linen',3);s.poly(r,(x+8,28),(c-3,10),(c+3,10),(b-8,28),lo=1,base=2,hi=4);s.ln('slate',4,(c,1),(c,9));[s.trim(x-1,v,b+1,v+1,'linen',3) for v in(100,140)]
        s.wall(x-4,g-23,b+4,g-1,'linen',4);s.door(c-7,g-18,14,'gold',two=1,lit=1)
    s.box(55,96,81,106,'gold',lo=1,base=2,hi=4);[s.rc(u,99,u+3,103,'lagoon',2) for u in(58,64,70,76)];s.lim('slate',(57,107),(68,122),(79,107),w=1,base=3);s.e(68,g-34,9,8,'gold',lo=2,base=3,hi=4) if 0 else None;s.e(68,82,9,9,'clay',o=P['clay'][2],lo=3,base=4,hi=4);s.e(68,82,6,6,'gold',o=None,lo=3,base=3,hi=4)
    s.poly('fern',(56,g-1),(58,g-8),(78,g-8),(80,g-1),lo=1,base=2,hi=3);s.tree(68,g-22,k=4)
@y(79,164)
def _(s,g):
    s.wall(26,26,96,g-1,'gold',4)
    q=random.Random(3);cs=('berry','jade','iris','clay','river','rose')
    for i,v in enumerate(range(32,g-26,18)):
        s.rc(26,v+14,96,v+15,cs[i%6],2);[s.win(u,v,11,11,'linen',lit=q.random()<.35) for u in(32,50,68)]
        s.lim(cs[i%6],(90,v+9),(104,v+10),(116,v+18),(124,min(g-6,v+34)),w=5,lo=1,base=2,hi=4)
    for i in range(3):s.e(124,g-4,8,3,'river',lo=2,base=3,hi=4)
    s.trim(22,20,100,26,'berry',2);s.sign(50,2,22,17,'linen',ic['cross'],'rose');s.awn(38,82,g-28,'berry',6);s.door(52,g-20,18,'river',two=1,lit=1)
    for x,yy,r in((8,60,'berry'),(16,48,'gold'),(6,40,'jade')):s.ln('slate',3,(x,yy+5),(14,86));s.e(x,yy,4,5,r,lo=1,base=2,hi=4)
    s.person(14,'rose');s.person(20,'gold');s.poly('linen',(28,18),(30,8),(34,12),(38,12),(42,8),(44,18),lo=2,base=3,hi=4) if 0 else None
@y(80,164)
def _(s,g):
    s.rc(17,21,119,g-1,INK,0);s.rc(18,22,118,g-1,'lagoon',1);q=random.Random(1)
    for i,v in enumerate(range(24,g-26,14)):
        s.rc(18,v+9,118,v+11,'earth',1);s.ln('earth',2,(18,v+9),(118,v+9));s.ln('linen',4,(18,v+12),(118,v+12));r=('bloom','berry','gold','lime','clay','jade','iris')[i%7]
        for u in range(21,117,5):
            s.ln('bloom',2,(u,v+8),(u,v+4));s.pts('bloom',3,(u-1,v+5),(u+1,v+4))
            if i%2:s.pts(r,3,(u,v+3),(u+1,v+3));s.pts(r,2,(u,v+4))
        s.ln('gold',4,(20,v),(116,v)) if i%2==0 else None
    for x in(18,51,84,117):s.rc(x-1,22,x+2,g-1,INK,0);s.rc(x,22,x+1,g-1,'linen',3)
    s.trim(14,16,122,21,'bloom',2);s.poly('sea',(26,15),(32,4),(60,4),(54,15),lo=0,base=1,hi=3);s.poly('sea',(76,15),(82,4),(110,4),(104,15),lo=0,base=1,hi=3);[s.ln('river',4,(33+k*7+d,5),(28+k*7+d,14)) for k in(1,2,3) for d in(0,50)]
    s.wall(14,g-26,122,g-1,'linen',4);s.awn(48,88,g-28,'fern',6);s.door(59,g-20,18,'fern',two=1,lit=1);s.sign(22,g-22,20,16,'linen',ic['seed'],'fern');[s.win(u,g-20,12,12,'fern',lit=1) for u in(92,107)]
@y(81,108)
def _(s,g):
    s.e(68,g-6,64,6,'river',lo=2,base=3,hi=4)
    for q,t in (([(10,g-10),(2,g-44),(20,g-40),(42,g-12)],1),([(126,g-10),(134,g-44),(116,g-40),(94,g-12)],1),([(20,g-10),(14,g-68),(36,g-58),(56,g-12)],2),([(116,g-10),(122,g-68),(100,g-58),(80,g-12)],2),([(34,g-10),(36,g-88),(56,g-72),(68,g-12)],3),([(102,g-10),(100,g-88),(80,g-72),(68,g-12)],3),([(48,g-10),(46,g-60),(56,g-84),(68,g-102),(80,g-84),(90,g-60),(88,g-10)],3)):s.poly('rose',*q,lo=t-1,base=t,hi=min(4,t+1))
    for a,b in(((68,g-96),(68,g-50)),((60,g-80),(56,g-46)),((76,g-80),(80,g-46))):s.ln('rose',4,a,b)
    s.poly('gold',(52,g-10),(52,g-34),(60,g-42),(76,g-42),(84,g-34),(84,g-10),lo=2,base=3,hi=4);s.door(59,g-32,18,'berry',lit=1);s.trim(6,g-10,130,g-7,'linen',4);s.trim(48,g-8,88,g-2,'linen',4);[s.e(u,g-4,5,1,'bloom',o=P['fern'][0],lo=1,base=2,hi=3) for u in(16,34,104,122)];s.pts('rose',3,(34,g-6),(35,g-6),(104,g-6),(105,g-6))
@y(83,116)
def _(s,g):
    s.wall(4,46,100,g-1,'slate',3,'plank');s.trim(1,40,103,46,'jade',2);[s.poly('lagoon',(x,39),(x+4,24),(x+22,24),(x+26,39),lo=1,base=2,hi=4) for x in(8,40,72)];s.rc(12,58,64,g-1,INK,0);s.rc(13,59,63,g-1,'slate',0);s.box(14,g-14,62,g-8,'slate',lo=1,base=2,hi=3);[s.e(u,g-6,2,2,'slate',lo=1,base=3) for u in(20,32,44,56)]
    for x in(24,48):s.box(x-5,g-25,x+5,g-15,'linen',lo=2,base=3,hi=4);s.box(x-4,g-34,x+4,g-27,'jade',lo=1,base=2,hi=3);s.pts('gold',4,(x-2,g-31),(x+2,g-31));s.ln('slate',4,(x,g-37),(x,g-35))
    s.lim('gold',(36,60),(36,68),(30,74),w=2,base=2,hi=4);s.sign(70,54,24,18,'linen',ic['gear'],'jade');s.door(74,g-28,16,'jade',lit=1)
    s.lim('slate',(112,g-8),(112,g-2),w=3);s.lim('slate',(122,g-8),(122,g-2),w=3);s.box(108,g-32,126,g-9,'lagoon',lo=1,base=3,hi=4);s.box(109,g-47,125,g-35,'linen',lo=2,base=4,hi=4);s.rc(112,g-43,122,g-39,INK,0);s.pts('jade',4,(114,g-41),(120,g-41));s.e(117,g-22,3,3,'gold',lo=2,base=3,hi=4);s.lim('slate',(108,g-28),(104,g-20),(100,g-16),w=2);s.box(94,g-20,101,g-13,'river',lo=1,base=2,hi=4);s.pts('river',4,(92,g-12),(91,g-9),(94,g-10));s.ln('slate',3,(117,g-48),(117,g-52));s.pts('berry',3,(117,g-53),(116,g-53),(118,g-53));[s.ln('bloom',3,(u,g),(u,g-4)) for u in(90,92)];s.pts('rose',3,(90,g-5),(92,g-5))
@y(84,188)
def _(s,g):
    r='iris'
    for i,(x,b,t,e) in enumerate(((22,114,118,g-34),(30,106,72,116),(40,96,34,70))):
        s.wall(x,t,b,e,r,2)
        for v in range(t+6,e-8,13):
            s.rc(x+4,v-1,b-4,v+9,INK,0);s.rc(x+5,v,b-5,v+8,'gold',2);q=random.Random(v);u=x+6
            while u<b-6:w=q.choice((2,2,3));h=q.choice((0,1,2));c=q.choice(('berry','jade','linen','sea','clay','fern','rose'));s.rc(u,v+h,min(b-6,u+w-1),v+8,c,2 if c!='linen' else 4);s.ln(c,1 if c!='linen' else 2,(min(b-6,u+w-1),v+h),(min(b-6,u+w-1),v+8));u+=w
        s.trim(x-3,t-4,b+3,t,'gold',2)
    s.poly('clay',(46,29),(44,14),(52,8),(84,8),(92,14),(90,29),lo=0,base=2,hi=3);s.e(68,8,20,4,'clay',lo=1,base=2,hi=3);s.e(68,8,14,2,'gold',lo=1,base=2,hi=4);s.lim('teak',(74,8),(88,-4),w=2,base=3)
    lobby(s,14,122,30,'linen','iris',20)
@y(85,164)
def _(s,g):
    s.wall(30,30,106,g-1,'stone',4);q=random.Random(5)
    for v in range(40,g-24,16):[s.win(u,v,10,9,'teak',lit=q.random()<.3) for u in(38,56,72,90)]
    for i,v in enumerate(range(24,g-14,16)):
        x,b=((14,72),(62,122),(30,108))[i%3];s.box(x,v+6,b,v+9,'earth',lo=1,base=2,hi=3)
        for k,u in enumerate(range(x+4,b,9)):s.bush(u,v+1-(k%2)*2,u+v,('mid','deep','bright')[(k+i)%3])
        vines(s,[(x+2,v+10,14),(b-3,v+10,10),((x+b)//2,v+10,6)])
    s.tree(46,12,k=2,to=28);s.tree(66,9,k=5,to=28);s.tree(88,13,k=9,to=28);s.door(60,g-18,16,'fern',lit=1)
    for x,yy in((112,20),(20,62)):s.poly('slate',(x,yy),(x+6,yy-2),(x+9,yy+4),(x+4,yy+8),(x-3,yy+10),lo=0,base=0,hi=1);s.poly('gold',(x+8,yy-1),(x+14,yy+1),(x+8,yy+3),lo=1,base=2,hi=4);s.poly('linen',(x+2,yy+4),(x+5,yy+4),(x+3,yy+8),o=None,flat=1,base=4);s.pts('clay',3,(x+7,yy-3),(x+8,yy-4),(x+9,yy-3));s.pts('linen',4,(x+6,yy))
@y(86,188)
def _(s,g):
    s.poly('linen',(40,g-30),(48,64),(88,64),(96,g-30),lo=1,base=3,hi=4);[s.ln('linen',1,(48-(v-64)//13+2,v),(88+(v-64)//13-3,v)) for v in(88,112,136)];s.win(62,72,12,12,'gold',lit=1);s.win(62,96,12,12,'gold');s.win(62,120,12,12,'gold',lit=1);s.trim(40,58,96,64,'gold',2)
    s.rc(48,24,88,57,INK,0);s.cols((44,86),24,57,'linen',4,6);s.poly('gold',(56,50),(58,36),(62,30),(74,30),(78,36),(80,50),lo=1,base=2,hi=4);s.trim(54,49,82,51,'gold',2);s.e(68,54,2,2,'gold',lo=1,base=2,hi=3);s.poly('linen',(63,40),(67,37),(71,40),(76,38),(72,44),(65,44),o=None,flat=1,base=4)
    s.tiles([(36,25),(48,12),(60,5),(76,5),(88,12),(100,25)],'jade',st=4);s.ln('gold',3,(68,0),(68,5));s.wall(26,g-28,110,g-1,'linen',4,'stone');s.trim(22,g-33,114,g-28,'gold',2);s.door(59,g-22,18,'teak');s.stairs(54,82,g-4)
    for x,yy,e in((22,40,1),(112,52,-1),(18,84,1)):s.poly('linen',(x-6*e,yy-3),(x,yy),(x+5*e,yy-6),(x+3*e,yy+1),(x+7*e,yy+1),(x,yy+4),(x-5*e,yy+3),lo=2,base=4,hi=4)
    [s.win(u,g-22,11,14,'gold') for u in(32,93)];s.pot(18,'gold');s.pot(118,'rose')
@y(88,148)
def _(s,g):
    s.wall(12,70,124,g-1,'lagoon',3);s.trim(8,64,128,70,'linen',4);s.wall(50,40,86,64,'lagoon',4);s.dome(68,40,24,22,'river',5)
    s.ln('slate',3,(68,8),(68,18));[s.ln('slate',3,(62,8+k),(74,8+k)) for k in(2,)];s.e(61,10,2,2,'berry');s.e(75,10,2,2,'berry')
    s.e(24,46,11,10,'linen',lo=2,base=3,hi=4);s.e(27,44,7,6,'slate',lo=2,base=3,hi=4);s.ln('slate',1,(24,46),(34,36));s.lim('slate',(24,57),(24,64),w=2)
    for u,v,w in((108,30,9),(118,34,8),(100,35,7)):s.e(u,v,w,5,'linen',o=None if u!=108 else P['lagoon'][1],lo=2,base=4,hi=4)
    [s.pts('river',3,(u,v),(u,v+1)) for u,v in((100,44),(108,46),(116,44),(104,50),(112,51))];s.lim('slate',(90,60),(104,46),w=1,base=3)
    [s.win(u,78,14,16,'linen',lit=u in(38,)) for u in(18,38,86,104)];s.sign(57,72,23,18,'linen',ic['cloud'],'river');s.door(59,g-42,18,'river',lit=1);s.stairs(54,82,g-6)
    for i,r in enumerate(('berry','gold','bloom','river')):s.rc(18+i*8,g-18-i*4,23+i*8,g-6,r,2);s.rc(88+i*8,g-30+i*4,93+i*8,g-6,r,2)
    s.base(12,50);s.base(86,124)
@y(90,248)
def _(s,g):
    r='iris'
    for i,(x,b,t,e) in enumerate(((26,110,176,g-28),(34,102,122,174),(42,94,74,120),(50,86,40,72))):
        s.wall(x,t,b,e,'linen',4);n=(b-x)//13
        for k in range(n):
            u=x+(b-x-n*13)//2+k*13+2;s.rc(u-1,t+7,u+8,e-3,INK,0);s.rc(u,t+8,u+7,e-4,'gold' if (k+i)%2 else r,3 if (k+i)%2 else 2);s.pts('linen',4,(u,t+7)) ;s.ln(r if (k+i)%2 else 'gold',1 if (k+i)%2 else 3,(u+3,t+8),(u+3,e-4));[s.ln(INK,0,(u,v),(u+7,v)) for v in range(t+16,e-6,10)]
        s.trim(x-3,t-1,b+3,t+4,r,2);[s.poly('gold',(u-2,t-2),(u,t-10),(u+2,t-2),lo=1,base=3,hi=4) for u in(x,b)]
    s.poly(r,(48,39),(58,24),(68,2),(78,24),(88,39),lo=1,base=2,hi=4);s.ln('gold',4,(68,0),(68,6));s.sign(58,26,21,13,'linen',None);s.ln('sea',1,(68,27),(68,37));s.ln('slate',2,(61,30),(66,30));s.ln('slate',2,(61,33),(66,33));lobby(s,18,118,26,'linen','iris',20)
@y(91,108)
def _(s,g):
    s.poly('slate',(6,g-1),(6,g-62),(16,g-84),(40,g-98),(96,g-98),(120,g-84),(130,g-62),(130,g-1),lo=0,base=0,hi=0);s.poly('iris',(16,g-22),(16,g-60),(26,g-78),(46,g-88),(90,g-88),(110,g-78),(120,g-60),(120,g-22),o=None,lo=0,base=0,hi=1)
    s.e(94,g-72,9,8,'linen',o=P['iris'][2],lo=3,base=4,hi=4);s.e(98,g-74,6,5,'iris',o=None,flat=1,base=0);[s.pts('linen',4,p) for p in((30,g-66),(44,g-78),(58,g-70),(72,g-80),(36,g-50),(110,g-58),(66,g-58),(80,g-50),(24,g-54))]
    for e in(-1,1):s.poly('berry',(68+e*62,g-1),(68+e*62,g-62),(68+e*50,g-82),(68+e*42,g-60),(68+e*48,g-36),(68+e*44,g-1),lo=0,base=1,hi=3);s.ln('gold',3,(68+e*45,g-36),(68+e*61,g-34))
    s.poly('gold',(2,g-62),(12,g-86),(38,g-103),(98,g-103),(124,g-86),(134,g-62),(128,g-62),(118,g-82),(96,g-96),(40,g-96),(18,g-82),(8,g-62),lo=1,base=2,hi=4);s.box(20,g-24,116,g-17,'teak',lo=1,base=3,hi=4);s.person(56,'rose',y=g-25);s.person(74,'gold',y=g-25);s.poly('gold',(48,g-26),(82,g-26),(94,g-66),(88,g-66),o=None,flat=1,base=0) if 0 else None
    for v in(g-12,g-5):
        for x in range(24,114,8):s.poly('berry',(x-3,v+4),(x-3,v-1),(x,v-3),(x+3,v-1),(x+3,v+4),lo=1,base=2,hi=3)
@y(93,164)
def _(s,g):
    s.wall(8,64,128,g-1,'jade',2,'stone');s.trim(4,58,132,64,'gold',2);s.dome(68,58,46,44,'lagoon',7,2);s.trim(20,54,116,58,'gold',2);s.ln('gold',3,(68,4),(68,14));s.poly('gold',(62,8),(68,2),(74,8),(68,12),lo=2,base=3,hi=4)
    for x,k in((16,'turtle'),(96,'tiger')):
        s.stamp(s.mask('p',(x-1,118),(x-1,82),(x+5,74),(x+19,74),(x+25,82),(x+25,118)),INK);s.rc(x,83,x+24,117,'fern',1);s.rc(x+6,75,x+18,82,'fern',1)
        if k=='turtle':s.e(x+12,100,8,6,'jade',lo=1,base=2,hi=3);s.e(x+21,96,2,2,'lime',lo=1,base=2,hi=3);s.pts('lime',2,(x+5,107),(x+18,107));s.pts('gold',3,(x+9,98),(x+13,96),(x+15,101))
        else:s.e(x+12,96,8,7,'clay',lo=2,base=3,hi=4);s.pts('clay',3,(x+5,88),(x+19,88));[s.pts(INK,0,p) for p in((x+9,95),(x+15,95),(x+12,90),(x+12,91),(x+5,96),(x+19,96),(x+6,99),(x+18,99))];s.e(x+12,100,3,2,'linen',o=None,lo=3,base=4);s.pts('rose',2,(x+12,99))
        s.trim(x-2,118,x+26,120,'gold',2)
    s.door(56,g-52,24,'fern',lit=1);s.cols((48,83),92,g-7,'linen',4,6);s.stairs(48,88,g-6);s.poly('linen',(56,82),(62,78),(68,80),(74,78),(80,82),(74,86),(62,86),lo=2,base=3,hi=4);s.pts('rose',3,(68,76),(67,76),(69,76),(68,75));s.pot(24,'rose',g);s.pot(112,'gold',g);s.bush(68,46,3);s.bush(52,48,5);s.bush(84,48,7)
@y(94,248)
def _(s,g):
    T=((22,114,190,g-28),(32,104,146,188),(42,94,104,144),(50,86,68,102),(57,79,40,66))
    for i,(x,b,t,e) in enumerate(T):glasst(s,x,b,t,e,'clay',1 if i<4 else 2,16,i+4,sx=6,sy=6);s.trim(x-3,t-4,b+3,t,'gold',2);[s.poly('gold',(u-2,t-5),(u,t-13),(u+2,t-5),lo=1,base=2,hi=4) for u in(x+1,b-1)]
    s.poly('gold',(59,35),(68,8),(77,35),lo=1,base=2,hi=4);s.ln('gold',4,(68,0),(68,8));s.e(68,24,4,4,'linen',lo=3,base=4,hi=4)
    for v in(118,160,206):s.e(68,v,9,8,'gold',lo=1,base=2,hi=4);ic['sun'](s,68,v)
    lobby(s,14,122,26,'linen','clay',20)
@y(96,262)
def _(s,g):
    s.poly('slate',(8,g-1),(18,g-22),(118,g-22),(128,g-1),lo=1,base=2,hi=3);s.trim(14,g-26,122,g-22,'linen',4)
    for e in(-1,1):s.poly('linen',(68+e*46,g-26),(68+e*40,g-52),(68+e*20,g-92),(68+e*12,g-92),(68+e*22,g-52),(68+e*22,g-26),lo=1,base=3,hi=4);s.ln('jade',3,(68+e*38,g-34),(68+e*18,g-86))
    s.poly('slate',(54,g-26),(56,g-100),(80,g-100),(82,g-26),lo=1,base=2,hi=4);s.trim(48,g-104,88,g-98,'gold',2)
    for x in(63,68,73):s.ln(INK,0,(x-1,0),(x-1,g-104));s.ln('lagoon',4 if x!=73 else 2,(x,0),(x,g-104));s.ln(INK,0,(x+1,0),(x+1,g-104))
    for v in range(12,g-110,22):s.box(60,v,76,v+2,'slate',lo=2,base=3,hi=4)
    s.poly('linen',(56,86),(58,72),(64,66),(72,66),(78,72),(80,86),(78,96),(58,96),lo=1,base=3,hi=4);s.box(60,75,76,84,'river',lo=1,base=2,hi=4);s.trim(56,88,80,90,'berry',2);s.poly('clay',(62,98),(68,108),(74,98),o=None,lo=2,base=3,hi=4)
    [s.pts('gold',4,(u,v)) for u,v in((24,20),(110,34),(34,70),(104,96),(18,116),(118,130),(30,8),(96,10))]
    s.door(59,g-20,18,'gold',two=1,lit=1);[s.win(u,g-17,12,10,'jade',lit=1) for u in(26,42,82,98)];[s.pts('gold' if u%4 else 'slate',3,(u,g-24),(u+1,g-24)) for u in range(16,121,2)];s.person(12,'gold') if 0 else None;s.box(61,g-60,75,g-46,'jade',lo=1,base=2,hi=4);ic['star'](s,68,g-53)
@y(98,105)
def _(s,g):
    s.wall(10,58,96,g-1,'linen',4,'plank');s.thatch([(0,60),(18,28),(88,28),(106,60)]);s.rc(18,66,56,90,INK,0);s.rc(19,67,55,89,'gold',4);s.lim('teak',(26,86),(46,70),w=2,base=2,hi=4);s.lim('slate',(46,70),(49,72),w=1,base=2);s.poly('slate',(47,71),(53,75),(47,82),(43,79),lo=1,base=3,hi=4);s.trim(16,90,58,93,'gold',2);s.door(70,g-32,14,'berry');s.sign(34,40,38,13,'berry',None);s.text(38,68,45,'gold',4)
    s.poly('rock',(108,g-1),(110,g-12),(126,g-12),(128,g-1),lo=1,base=2,hi=4);s.box(112,g-30,124,g-14,'gold',lo=1,base=2,hi=4);s.e(118,g-37,6,6,'gold',lo=1,base=3,hi=4);s.poly('gold',(107,g-40),(118,g-48),(129,g-40),lo=1,base=2,hi=4);s.pts('gold',0,(116,g-37),(120,g-37));s.lim('gold',(125,g-14),(130,g-44),w=1,base=2);s.ln('gold',1,(116,g-34),(120,g-34));s.pot(102,'rose');s.pot(6,'gold');s.base(10,96);s.lanterns(12,94,64,4) if 0 else None
@y(100,248)
def _(s,g):
    T=((16,120,204,g-26,'jade'),(26,110,164,202,'river'),(34,102,126,162,'iris'),(42,94,92,124,'rose'),(50,86,62,90,'gold'))
    for i,(x,b,t,e,r) in enumerate(T):
        glasst(s,x,b,t,e,r,1 if r!='gold' else 2,18,i+9);s.box(x-6,t-5,b+6,t-1,'linen',lo=2,base=4,hi=4)
        for k,u in enumerate(list(range(x-3,x+12,8))+list(range(b-10,b+6,8))):s.bush(u,t-9,u+i,('mid','bright','deep')[k%3])
        vines(s,[(x-4,t,12),(b+4,t,9)])
    s.wall(56,34,80,56,'linen',4);s.win(61,37,15,13,'teak',lit=1);s.poly('clay',(66,49),(71,49),(70,53),(67,53),o=None,lo=1,base=2,hi=3);s.ln('bloom',2,(68,48),(68,43));s.pts('bloom',4,(67,44),(69,43),(66,43),(70,42));s.tiles([(50,35),(62,18),(74,18),(86,35)],'clay',st=4);s.flag(68,3,'gold',14)
    lobby(s,8,128,24,'linen','jade',22);[tuft(s,u,g,k) for u,k in((4,1),(132,2))]
if __name__=='__main__':
    from sheet import *
    ks=[k for k in C if int(k[1:])>=58];grid([(k,'',C[k]()) for k in ks if C[k]().height<150],280,240,6,2,'n7.png');grid([(k,'',C[k]()) for k in ks if C[k]().height>=150],280,540,6,2,'n8.png')
    print(set(o[0] for o in old('citybuild'))-set(C))
