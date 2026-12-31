from cast import *
P={
'me':dict(skin='e9ab7c',hair='6b3a30',top='f4f1e6',slv='f4f1e6',leg='4a5a86',shoe='7a4a30',acc='e0473c',belt='8a5a34'),
'joy':dict(skin='d99a70',hair='d9d4e6',top='ee7468',slv='ee7468',leg='7a4a8c',shoe='a8683c',acc='ffd05a',gold='ffd05a'),
'finn':dict(skin='c98858',hair='5e3426',top='ffcc3a',slv='ffcc3a',leg='3f86d8',shoe='e4503e',acc='ff8a3a'),
'rosie':dict(skin='eeb48c',hair='5a4030',scarf='2fa088',top='d8607c',slv='d8607c',leg='a8446a',apron='fbe6b4',pin='ffd05a',lip='b8485a',shoe='a86a40',acc='ffd05a'),
'benny':dict(skin='b87648',hair='4e3226',top='f0e2c0',slv='f0e2c0',leg='4e7a52',shoe='6e4630',acc='c8443a',hat='f0c660',vest='a8683a'),
'mei':dict(skin='f6c49c',hair='3c3048',top='e2483e',slv='e2483e',leg='56618e',shoe='5e3e38',acc='ffd05a',apron='a86c42',glove='7a4c34'),
'mayor':dict(skin='f0b48e',hair='4a4a58',top='3d4a8e',slv='3d4a8e',leg='3d4a8e',shoe='2e2a36',acc='d8363c',gold='ffce4a',shirt='ffffff',rose='ff5a6a'),
'lani':dict(skin='d0905f',hair='a03a5c',top='ff7a9a',slv='ff7a9a',leg='ffc84a',shoe='c06a3c',acc='fff2d0',flower='fff6ea')}
def rosy(h): return ''.join('%02x'%int(int(h[i:i+2],16)*.66+t*.34) for i,t in ((0,0xf0),(2,0x86),(4,0x74)))
for k,v in P.items(): v.update(nose=rosy(v['skin']),white='ffffff',ink='3a2430',eye={'me':'4a6a3a','mei':'5a3a2a','mayor':'4a6aa0','lani':'4a3a2a'}.get(k,'4a3228'),blush='f0907c' if k not in('finn','benny','lani') else 'd87e56',browm=v['hair'])
FORM={'me':dict(nose=(0,1,1,0),leg=9,t=9,slv=4,brow=4,smile=1),'joy':dict(nose=(0,0,1,1),leg=5,t=7,slv=5,smile=1),'finn':dict(nose=(0,1,0,0),leg=4,t=6,slv=2,bare=2,smile=1),'rosie':dict(nose=(0,0,1,0),lip=1,leg=6,t=8,slv=6,brow=0,noear=1,smile=1),'benny':dict(nose=(0,1,2,1),leg=8,t=9,slv=3,nomouth=1,bare=0),
 'mei':dict(nose=(0,0,1,0),leg=9,t=8,slv=2,glove=1,smile=1),'mayor':dict(nose=(0,1,2,2),leg=8,t=10,slv=9,brow=4,nomouth=1),'lani':dict(nose=(0,1,1,0),leg=9,t=7,slv=1,bare=3,smile=1)}
SHAPE={'me':(MAN,MANS),'joy':(WOM,WOMS),'finn':(KID+[(-3,2)],KIDS+[(-3,2)]),'rosie':([(-3,2),(-4,3),(-4,3),(-4,3),(-4,3),(-4,3),(-5,4),(-5,4),(-5,4),(-5,4)],[(-2,1),(-3,2),(-3,3),(-3,3),(-3,3),(-3,3),(-3,3),(-4,3),(-4,3),(-4,3)]),'benny':(MAN,MANS),'mei':(WOM,WOMS),'mayor':(BIG,BIGS),'lani':(WOM,WOMS)}
def dress_front(g,k,y,back):
    p=lambda x,yy,m,t='b':g.p(CX+x,y+yy,m,t)
    if k=='me':
        if not back:
            p(-1,0,'skin','d');p(0,0,'skin','d')
            for x,j in ((-2,0),(1,0),(-2,1),(1,1)): p(x,j,'top','h')
            p(-1,1,'acc','b');p(0,1,'acc','d')
            for j in (2,3,4): p(-1,j,'acc','l' if j==3 else 'b');p(0,j,'acc','d')
            p(-1,5,'acc','d');p(2,3,'top','d')
        else:
            for j in range(2,7): p(-1,j,'top','d') if j%3 else None
        for x in range(-4,4): p(x,8,'belt','b' if x<2 else 'd')
        if not back: p(-1,8,'acc','h');p(0,8,'acc','h')
    if k=='joy':
        if not back:
            p(-1,0,'skin','b');p(0,0,'skin','d');p(-1,1,'skin','d')
            for j in range(1,7): p(0,j,'top','x' if j%2 else 'gold','h' if not j%2 else 'x') if 0 else p(0,j,'gold' if j%2==0 else 'top','b' if j%2==0 else 'd')
        for x,j in ((-3,2),(2,3),(-3,5),(2,5)): p(x,j,'top','h')
    if k=='finn':
        if not back: p(-1,0,'skin','b');p(0,0,'skin','d')
        for x in range(-3,3): p(x,3,'acc','b' if x<1 else 'd')
    if k=='rosie':
        if not back:
            for j in range(5,10):
                for x in range(-3,3): p(x,j,'apron','l' if x==-3 else 'd' if x==2 else 'b')
            p(-1,7,'apron','d');p(0,7,'apron','d')
        else:
            for x in range(-4,4): p(x,5,'apron','b' if x<2 else 'd')
            p(-1,6,'apron','b');p(0,6,'apron','d');p(-1,7,'apron','d')
        for x,j in ((-5,8),(4,7)): p(x,j,'top','h')
    if k=='benny':
        if not back:
            p(-1,0,'skin','b');p(0,0,'skin','d')
            for j in range(0,8):
                for x in (-4,-3,2,3):
                    if j==0 and x in(-4,3): continue
                    p(x,j,'vest','l' if x==-4 else 'd' if x==3 else 'b')
            p(-1,2,'top','d');p(-1,4,'top','d');p(-3,5,'vest','d');p(2,5,'vest','x')
        else:
            for j in range(0,8):
                for x in range(-4,4):
                    if j==0 and x in(-4,3): continue
                    p(x,j,'vest','l' if x==-4 else 'd' if x==3 else 'b')
            p(-1,3,'vest','d');p(0,3,'vest','d')
        for x in range(-4,4): p(x,8,'acc','b' if x<2 else 'd')
    if k=='mei':
        if not back:
            p(-1,0,'skin','b');p(0,0,'skin','d');p(-3,0,'apron','l');p(2,0,'apron','d')
            for j in range(2,7):
                for x in range(-3 if j<4 or j>5 else -3,3): p(x,j,'apron','l' if x==-3 else 'd' if x==2 else 'b')
            p(-1,4,'apron','d');p(0,4,'apron','d');p(1,4,'apron','d')
        else:
            for a in range(4): p(-3+a,1+a,'apron','b');p(2-a,1+a,'apron','d')
            for x in range(-3,3): p(x,5,'apron','b')
    if k=='mayor':
        if not back:
            for j,w in enumerate((2,2,2,1,1)):
                for x in range(-w,w): p(x,j,'shirt','b' if x<w-1 else 'd')
            p(-1,0,'skin','d');p(0,0,'skin','d')
            for j in range(1,5): p(-1,j,'acc','l' if j==2 else 'b');p(0,j,'acc','d')
            for j in (5,7): p(-1,j,'gold','l')
            for j in range(5,9): p(0,j,'top','d')
            p(3,2,'rose','b');p(3,1,'rose','l');p(2,2,'rose','d')
            for j,x in enumerate((-3,-3,-3,-2,-2)): p(x,j,'top','l')
        else:
            for j in range(1,9): p(-1 if j<7 else 0,j,'top','d')
    if k=='lani':
        if not back:
            for x in (-2,-1,0,1): p(x,0,'skin','b' if x<1 else 'd')
            p(-1,1,'skin','d');p(-3,0,'top','l')
        for x in range(-3,3): p(x,5,'acc','b' if x<1 else 'd')
def dress_side(g,k,y):
    p=lambda x,yy,m,t='b':g.p(CX+x,y+yy,m,t)
    if k=='me':
        p(1,0,'skin','d');p(2,0,'top','h');p(3,1,'acc','b');p(3,2,'acc','l');p(3,3,'acc','b')
        for x in range(-3,3): p(x,8,'belt','d' if x<-1 else 'b')
        p(2,8,'acc','h')
    if k=='joy':
        p(1,0,'skin','b');[p(2,j,'gold','b') for j in (2,4)];p(-1,5,'top','h')
    if k=='finn':
        p(1,0,'skin','b');[p(x,3,'acc','d' if x<-1 else 'b') for x in range(-3,3)]
    if k=='rosie': [p(x,j,'apron','b' if x<3 else 'l') for j in range(5,10) for x in range(1,4)];[p(x,5,'apron','d') for x in range(-3,1)];[p(x,j,'top','h') for x,j in ((-3,7),(-1,8))]
    if k=='benny':
        for j in range(0,8):
            for x in range(-3,1):
                if j==0 and x==-3: continue
                p(x,j,'vest','d' if x==-3 else 'b')
        p(1,0,'skin','b');[p(x,8,'acc','d' if x<-1 else 'b') for x in range(-3,3)]
    if k=='mei':
        for j in range(2,7): p(2,j,'apron','l');p(3 if j<4 else 2,j,'apron','l');p(1,j,'apron','b')
        p(1,0,'skin','b');[p(x,5,'apron','d') for x in range(-2,1)]
    if k=='mayor':
        for j,x in ((0,1),(1,2),(2,3)): p(x,j,'shirt','b')
        p(2,0,'skin','d');p(3,1,'acc','b');p(4,2,'acc','b');p(5,3,'acc','d');p(5,5,'gold','l');p(5,7,'gold','l')
        p(1,2,'rose','b');p(1,1,'rose','l')
    if k=='lani':
        p(1,0,'skin','b');p(0,0,'skin','b');[p(x,5,'acc','d' if x<0 else 'b') for x in range(-2,3)]
def face_extra(g,k,v,y0):
    p=lambda x,yy,m,t='b':g.p(CX+x,y0+yy,m,t)
    if k=='benny':
        if v=='f':
            for j,(a,b) in enumerate(((-6,5),(-5,4),(-4,3),(-3,2))):
                for x in range(a,b+1): p(x,9+j,'hair','l' if x==a+1 and j<2 else 'b' if x<b-1 else 'd')
            p(-6,8,'hair','b');p(5,8,'hair','d');[p(x,10,'skin','x') for x in (-1,0)];[p(x,9,'hair','d') for x in (-2,1)]
        if v=='s':
            for j,(a,b) in enumerate(((-2,0),(-3,4),(-3,4),(-2,4),(0,3))): [p(x,8+j,'hair','d' if x<0 else 'b' if x<b else 'l') for x in range(a,b+1)]
            p(4,10,'skin','x')
    if k=='mayor':
        if v=='f':
            [p(x,9,'hair','b' if x<0 else 'd') for x in range(-3,3)];p(-4,8,'hair','b');p(3,8,'hair','d');[p(x,10,'white','b') for x in (-1,0)];p(-2,10,'skin','x');p(1,10,'skin','x')
        if v=='s':
            [p(x,9,'hair','b') for x in (2,3,4)];p(1,8,'hair','d');p(4,10,'white','b');p(3,10,'skin','x')
    if k=='joy':
        if v=='f': p(-6,8,'gold','b');p(5,8,'gold','b')
        if v=='s': p(-1,8,'gold','b')
    if k=='lani':
        if v=='f':
            for x,j,t in ((4,2,'b'),(5,2,'d'),(4,1,'b'),(3,2,'b'),(4,3,'d')): p(x,j,'flower',t)
            p(4,2,'leg','b')
        if v=='s':
            for x,j,t in ((0,3,'b'),(-1,4,'b'),(1,4,'b'),(0,5,'d')): p(x,j,'flower',t)
            p(0,4,'leg','b')
def tail(g,v,y0,ph):
    s=sway((ph-1)%8 if ph>=0 else -1);k={**K(),'F':('acc','b'),'f':('acc','d')}
    if v=='f':
        g.grid([".HiHd.","HijiHd","HiiHHd",".HHHHd",".HHHd.","..HHd.","...d.."],CX+3+max(0,s),y0-5,k);g.grid(["Ff","fF"],CX+2,y0-1,k)
    if v=='s':
        q=(-1 if ph>=0 else 0)+ (s if ph>=0 else 0);g.grid(["..HiHd","HHijHF","HiiHHF","HiHHd.","HHHd..","HHHd..","HHd...",".Hd...",".d...."],CX-11+min(0,q),y0-3,k)
    if v=='b':
        for j,r in enumerate([".FFf.","HijHd","HijHd","HiHHd","HiHHd","HiHHd","HHHHd",".HHd.",".HHd.","..d.."]): g.grid([r],CX-3+int(round(s*j/6)),y0-1+j,k)
def frame(k,v,ph=-1,blink=0,breathe=0):
    c=FORM[k];g=G();fp,sp=SHAPE[k];hip=GND-1-c['leg'];bob=BOB[ph] if ph>=0 else 0;hy=hip+bob;ty=hip-c['t']+bob+(1 if breathe else 0);y0=ty-12;back=v=='b';gown=k in('joy','rosie','lani')
    arms=c['t']-2 if k!='mayor' else c['t']-2
    if k=='joy' and v=='s': pass
    if v=='s':
        if k=='lani': hang(g,'s',y0+10,9,ph)
        arm_side(g,c,CX+0,ty+1,ARM[(ph+4)%8] if ph>=0 else 0,0,arms) if ph>=0 else None
        if gown:
            if k=='lani':
                for near in (0,1): leg_side(g,{**c,'bare':9},CX,hy,*(STEP[ph if near else (ph+4)%8] if ph>=0 else (0,0,0)),near)
                skirt(g,c,v,hy,hy+3,ph,'leg',6,8)
            else:
                feet_side(g,ph);skirt(g,c,v,hy,GND-2,ph,'leg',7 if k=='rosie' else 6,8 if k=='rosie' else 7,(lambda g,y,j,vv:[g.p(CX+x,y,'gold','b') for x in ((-2,1) if j%2 else (0,))] if j in(2,3) else None) if k=='joy' else (lambda g,y,j,vv:[g.p(CX+x,y,'leg','h') for x in ((-1,2) if j==3 else (1,) if j==1 else ())]))
        else:
            leg_side(g,c,CX,hy,*(STEP[(ph+4)%8] if ph>=0 else (0,0,0)),0);leg_side(g,c,CX,hy,*(STEP[ph] if ph>=0 else (0,0,0)),1);a,b=sp[-1];g.span(CX+a,CX+b,hy,'leg','d','l')
        body_side(g,c,ty,sp);dress_side(g,k,ty)
        if k!='rosie': g.flat(CX-1,CX+1,ty-1,'skin','d')
        head_side(g,c,CX,y0,blink);face_extra(g,k,v,y0)
        if k=='mei': tail(g,v,y0,ph)
        if k=='rosie': arm_side(g,c,CX-1,ty+2,ARM[ph] if ph>=0 else 0,1,arms-1);scarf(g,v,y0,ph)   # the cloth falls over the arm
        else: hair(g,k,v,y0)
        if k in('lani','joy'): face_extra(g,k,v,y0) if k=='lani' else None
        if k!='rosie': arm_side(g,c,CX-1,ty+1,ARM[ph] if ph>=0 else 0,1,arms)
    else:
        if k=='lani' and not back: hang(g,'f',y0+10,9,ph)
        if gown:
            if k=='lani': legs_front(g,{**c,'bare':9},CX,hy,ph,back,0,3);skirt(g,c,v,hy,hy+3,ph,'leg',8,10)
            else: feet_front(g,ph,3,0,back);skirt(g,c,v,hy,GND-2,ph,'leg',10 if k=='rosie' else 8,10 if k=='rosie' else 8,(lambda g,y,j,vv:[g.p(CX+x,y,'gold','b') for x in ((-3,0,3) if j%2 else (-2,1))] if j in(2,3) else None) if k=='joy' else (lambda g,y,j,vv:[g.p(CX+x,y,'leg','h') for x in ((-3,2) if j==3 else (0,) if j==1 else ())]))
        else: legs_front(g,c,CX,hy,ph,back,1 if k in('me','benny','mayor') else 0,3 if k!='mayor' else 4);a,b=fp[-1];g.span(CX+a,CX+b,hy,'leg','l','d')
        body_front(g,c,ty,fp);dress_front(g,k,ty,back)
        if k!='rosie': g.flat(CX-2,CX+1,ty-1,'skin','d')
        a,b=fp[1];sw=ARM[ph] if ph>=0 else 0;arm_front(g,c,fp,CX,ty+1,arms,sw,0,back);arm_front(g,c,fp,CX,ty+1,arms,-sw,1,back)
        g.p(CX+a-1,ty,'slv','l');g.p(CX+b+1,ty,'slv','d')
        if k=='mei' and not back: tail(g,v,y0,ph)
        (head_back(g,c,CX,y0) if back else head_front(g,c,CX,y0,blink));face_extra(g,k,v,y0)
        if k=='lani' and back: hang(g,'b',y0+10,9,ph)
        if k=='rosie': scarf(g,v,y0,ph)
        else: hair(g,k,v,y0)
        if k=='lani': face_extra(g,k,v,y0)
        if k=='mei' and back: tail(g,v,y0,ph)
    return render(g,P[k])
if __name__=='__main__':
    z=5;ks=list(P);im=Image.new('RGB',(len(ks)*W*z,4*H*z),(118,176,84))
    for i,k in enumerate(ks):
        for j,(v,ph) in enumerate((('f',-1),('s',0),('s',-1),('b',-1))): f=frame(k,v,ph).resize((W*z,H*z),0);im.paste(f,(i*W*z,j*H*z),f)
    im.save('see.png');im=Image.new('RGB',(8*W*z,6*H*z),(118,176,84))
    for r,(k,v) in enumerate((('me','s'),('me','f'),('finn','s'),('mei','s'),('mayor','s'),('mayor','f'))):
        for p in range(8): f=frame(k,v,p).resize((W*z,H*z),0);im.paste(f,(p*W*z,r*H*z),f)
    im.save('walk.png')

def sheet(k):
    # one cell is 32 x 42: eight steps, then stand, blink, breathe. Rows: front, left, right, back
    o=Image.new('RGBA',(11*32,4*42))
    for d,v in enumerate('fssb'):
        for f,a in enumerate([(p,0,0) for p in range(8)]+[(-1,0,0),(-1,1,0),(-1,0,1)]):
            q=frame(k,v,*a);q=q.transpose(Image.FLIP_LEFT_RIGHT) if d==1 else q;o.paste(q,(f*32+2,d*42-1),q)
    return o
