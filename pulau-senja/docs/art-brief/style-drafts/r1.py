# Second tries for the three things that were sent back: tram depot, twin towers, fourth old stone.
from kit import *
import cb,e1,random
from cb import B
def tram(s,x,y,w,r,lit=0):
    e=s.g-3;s.lim('slate',(x+w//2-5,y-7),(x+w//2,y-2),w=1,flat=1,base=2);s.lim('slate',(x+w//2+5,y-7),(x+w//2,y-2),w=1,flat=1,base=2);s.ln('slate',4,(x+w//2-7,y-8),(x+w//2+7,y-8))
    s.poly(r,(x+1,y+3),(x+4,y),(x+w-4,y),(x+w-1,y+3),(x+w-1,e-3),(x+w-3,e),(x+3,e),(x+1,e-3),lo=1,base=2,hi=3);s.rc(x+3,y+1,x+w-3,y+3,'linen',4);s.rc(x+5,y+1,x+w-5,y+3,INK,0);s.text(x+7,x+w-8,y+1,'gold',4) if 0 else s.ln('gold',4,(x+7,y+2),(x+w-7,y+2))
    s.rc(x+4,y+5,x+w-4,y+16,INK,0);s.rc(x+5,y+6,x+w-5,y+15,*(('gold',3) if lit else('lagoon',2)));s.ln('linen',4,(x+6,y+12),(x+11,y+7));s.ln('lagoon',3,(x+9,y+12),(x+14,y+7));s.rc(x+w//2,y+6,x+w//2,y+15,INK,0)
    s.rc(x+2,y+18,x+w-2,y+21,'linen',4);s.ln('linen',2,(x+2,y+22),(x+w-2,y+22));s.e(x+w//2,y+25,3,3,'gold',lo=2,base=3,hi=4)
    for u in(x+5,x+w-5):s.e(u,y+25,1,1,'linen',lo=3,base=4,hi=4)
    s.rc(x+2,e-2,x+w-2,e,'slate',1);s.ln('slate',3,(x+2,e-2),(x+w-2,e-2))
def depot(lit=0):
    s=B(104);g=s.g
    s.wall(6,46,129,g,'linen',3,'plaster',4);s.rc(6,g-9,129,g-1,'clay',2);[s.ln('clay',1,(u,g-9),(u,g-1)) for u in range(12,129,7)];s.ln('clay',3,(6,g-9),(129,g-9))
    # two curved roofs, like old tram sheds, with green tiles
    for x0,x1 in((2,68),(68,134)):
        c=(x0+x1)//2;q=[(x0,48),(x0,40),(x0+5,31),(x0+14,24),(c-8,20),(c+8,20),(x1-14,24),(x1-5,31),(x1,40),(x1,48)]
        s.tiles(q,'jade',2,5);i=[(x0+6,48),(x0+7,41),(x0+12,34),(x0+19,29),(c-6,26),(c+6,26),(x1-19,29),(x1-12,34),(x1-7,41),(x1-6,48)];s.poly('linen',*i,lo=2,base=3,hi=4)
        # round shed window with sun rays
        m=[(c-15,46),(c-13,38),(c-7,32),(c,30),(c+7,32),(c+13,38),(c+15,46)];s.poly('gold' if lit else 'lagoon',*m,lo=2 if lit else 1,base=3 if lit else 2,hi=4 if lit else 3)
        for u in(-10,-4,4,10):s.ln(INK,0,(c,46),(c+u,46-(15 if abs(u)<5 else 10)))
        s.trim(x0+5,47,x1-5,49,'teak',2)
    # doors, open wide
    for x in(11,77):
        s.rc(x-2,52,x+48,g-1,INK,0);s.rc(x,54,x+46,g-1,'slate',0);s.ln('gold',2,(x+2,56),(x+44,56));s.rc(x-1,53,x+3,g-1,'teak',2);s.rc(x+43,53,x+47,g-1,'teak',2);[s.pts('gold',3,(u,76)) for u in(x+2,x+44)];[s.ln('teak',1,(u,v),(u+4,v)) for u in(x-1,x+43) for v in(62,72,82,92)]
    s.sign(51,32,35,12,'berry');s.poly('gold',(70,33),(65,38),(68,38),(66,42),(72,37),(69,37),(71,33),o=None,flat=1,base=4) if 0 else None;s.text(55,81,36,'gold',4)
    tram(s,20,66,30,'berry',lit);tram(s,86,66,30,'gold',lit)
    # night wash: soap, sponge, bucket
    for x,y,r in((23,83,2),(26,86,2),(21,88,3),(46,70,2),(48,73,1),(44,86,2),(27,79,1)):s.e(x,y,r,r,'linen',o=P['lagoon'][3],lo=3,base=4,hi=4)
    s.rc(59,58,73,72,INK,0);s.rc(60,59,72,71,'linen',4);s.e(66,65,5,5,'linen',lo=3,base=4,hi=4);s.ln(INK,0,(66,65),(66,62));s.ln(INK,0,(66,65),(68,66))
    for x in(63,130):s.lamp(x,24) if x==130 else None
    s.person(54,'river','ember');s.lim('teak',(50,g-7),(48,g-16),w=1,flat=1,base=3);s.rc(46,g-19,50,g-16,'gold',3);s.poly('river',(60,g-7),(68,g-7),(67,g-1),(61,g-1),lo=1,base=2,hi=3);s.e(63,g-8,2,1,'linen',o=None,flat=1,base=4);s.e(66,g-9,1,1,'linen',o=None,flat=1,base=4)
    s.pot(73,'rose');s.ln('slate',3,(0,g),(135,g));return s.im
def towers(lit=0):
    s=B(212);g=s.g;q=random.Random(9)
    DUSK=[('gold',3),('clay',3),('clay',2),('berry',2),('rose',1),('plum',2),('plum',1),('iris',1)]
    def shade(x,y0,b,y1):
        # glass turns from gold at the top to violet at the street
        s.rc(x-1,y0-1,b+1,y1,INK,0);n=0
        for v in range(y0,y1,6):
            f=(v-30)/(g-52);r,t=DUSK[max(0,min(7,int(f*8)))]
            for u in range(x,b+1,5):
                U=min(b,u+3);edge=u-x<6;T=min(4,t+1) if edge else max(0,t-1) if b-u<6 else t;s.rc(u,v,U,min(y1-1,v+4),r,T)
                if q.random()<(.5 if lit else .1):s.rc(u,v+1,U,min(y1-1,v+3),'gold',4)
                elif (u//5+v//6)%4==0:s.pts('linen',4,(u,v))
                if u>x:s.rc(u-1,v,u-1,min(y1-1,v+5),r,max(0,t-2))
            s.rc(x,min(y1-1,v+5),b,min(y1-1,v+5),r,max(0,t-2))
    def one(x,w):
        c=x+w//2
        shade(x+9,38,x+w-9,64);shade(x+5,64,x+w-5,104);shade(x,104,x+w,g-24)
        for y,d in((62,7),(102,3)):s.trim(x+d,y,x+w-d,y+2,'linen',3);[s.bush(u,y-2,u%3) for u in range(x+d+5,x+w-d-2,8)]
        # petals of a lotus instead of a plain roof
        for d,h,t in((-9,16,2),(9,16,1),(-5,22,3),(5,22,2),(0,28,3)):s.poly('gold',(c+d-4,37),(c+d-5,37-h//2),(c+d,37-h),(c+d+5,37-h//2),(c+d+4,37),lo=t-1,base=t,hi=min(4,t+1))
        s.ln('linen',4,(c,3),(c,9));s.ln(INK,0,(c-1,3),(c-1,8));s.ln(INK,0,(c+1,3),(c+1,8));s.trim(x+8,36,x+w-8,38,'linen',3)
        # shining edge ribs
        for u in(x+w//3,x+2*w//3):s.ln('linen',3,(u,108),(u,g-26));s.ln(INK,0,(u+1,108),(u+1,g-26))
    one(4,46);one(84,46)
    # a round bridge the sun fits into
    cx=68;y=116
    s.rc(50,y+14,86,y+24,INK,0);s.rc(50,y+15,86,y+23,'gold',2);s.ln('gold',4,(50,y+15),(86,y+15));[s.rc(u,y+17,u+3,y+21,*(('gold',4) if lit else('lagoon',2))) for u in range(52,84,6)]
    for k in range(0,360,30):
        a=math.radians(k)
        if abs(math.cos(a))<.95 and math.sin(a)<.6:s.lim('gold',(round(cx+14*math.cos(a)),round(y+14*math.sin(a))),(round(cx+19*math.cos(a)),round(y+19*math.sin(a))),w=2,lo=2,base=3)
    for q_,w,c in((14,3,INK),(13,1,P['gold'][3])):pass
    O=[(cx-6,y-14),(cx+6,y-14),(cx+12,y-9),(cx+15,y-3),(cx+15,y+4),(cx+11,y+11),(cx+6,y+14),(cx-6,y+14),(cx-11,y+11),(cx-15,y+4),(cx-15,y-3),(cx-12,y-9)]
    for w,c in((5,INK),(3,P['gold'][2]),(1,P['gold'][4])):
        d_=ImageDraw.Draw(s.im);d_.line(O+O[:2],fill=c,width=w)
    s.p=s.im.load()
    s.rc(50,y+14,86,y+14,INK,0);s.lim('gold',(51,y+34),(62,y+25),w=2,lo=1,base=2);s.lim('gold',(85,y+34),(74,y+25),w=2,lo=1,base=2)
    # street
    s.wall(2,g-23,133,g,'plum',2,'stone',2);s.trim(0,g-25,135,g-23,'gold',3)
    for x in(22,102):s.door(x,g-17,12,'gold',1,lit);s.awn(x-4,x+15,g-22,'rose',4)
    for x in(6,42,86,122):s.win(x,g-18,9,10,'gold',lit)
    s.stairs(60,76,g-9,'rock');s.rc(58,g-20,78,g-9,INK,0);s.rc(60,g-18,76,g-9,'lagoon' if not lit else 'gold',2);[s.ln('linen',4,(u,g-18),(u,g-11)) for u in(63,68,73)]
    for x in(54,82):s.pot(x,'rose')
    s.person(94,'jade','ember');s.person(40,'gold','earth');return s.im
def stone(k=3):
    from e1 import bx,stones,tuft,INK as I0
    a=A(40,70);R='rock'
    a.poly(R,(1,69),(3,63),(28,62),(31,69),lo=0,base=1,hi=2);bx(a,5,57,26,63,R,3)
    # standing half: fat carved drum, snapped on the slant
    a.poly(R,(7,57),(7,33),(10,30),(13,33),(17,27),(21,31),(24,39),(24,57),lo=1,base=2,hi=3);a.poly(R,(8,33),(10,31),(13,34),(17,28),(21,32),(23,38),(17,36),(12,37),o=None,lo=3,base=4,hi=4)
    a.ln(R,0,(8,41),(23,42));a.ln(R,0,(8,52),(23,53));a.pts(R,4,(8,42),(9,42),(10,42),(8,53),(9,53))
    # the carving: a small sun over waves, still a little gold
    a.e(15,46,3,3,'gold',o=P[R][0],lo=1,base=2,hi=4);[a.pts('gold',2,p) for p in((10,46),(20,46),(11,43),(19,43),(11,50),(19,50))]
    a.ln(R,0,(19,31),(17,35));a.ln(R,0,(17,35),(20,39));a.ln(R,0,(20,39),(19,42))
    # fallen top, face up in the grass
    a.poly(R,(24,69),(23,63),(26,58),(32,56),(38,59),(39,66),(37,69),lo=1,base=2,hi=4);a.poly(R,(26,63),(28,60),(33,59),(36,62),(36,67),(27,68),o=None,lo=2,base=3,hi=4);a.pts(I0,0,(29,63),(30,63),(34,63),(33,63),(30,67),(31,67),(32,67));a.pts('jade',4,(29,62),(34,62));a.pts(R,1,(31,65),(32,65))
    for x,y in((4,67),(20,67),(9,69)):a.e(x,y,1,1,R,lo=1,base=3,hi=4)
    for x,y,L in((7,33,22),(24,40,12)):
        a.ln('fern',1,(x,y),(x,y+L))
        for v in range(0,L,4):a.e(x+(v//4%2),y+v,1,1,'bloom',o=P['fern'][0],lo=1,base=2,hi=3)
    a.poly('bloom',(12,56),(11,52),(14,54),(16,51),(17,55),(20,54),(18,57),o=P['fern'][0],lo=1,base=2,hi=3) if 0 else None
    a.pts('rose',3,(6,37),(8,45),(25,47));a.pts('rose',4,(7,36),(9,44),(26,46));tuft(a,3,69,2);tuft(a,22,69,3);tuft(a,37,69,1);return a.im
if __name__=='__main__':
    import sheet
    from PIL import Image
    sheet.grid([('depot','',depot()),('depot lit','',depot(1)),('towers','',towers()),('towers lit','',towers(1)),('stone','',stone()),('p2','',e1.G['pillar2']())],600,900,6,4,'z.png')
