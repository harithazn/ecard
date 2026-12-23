s=open('e1.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r("G={}","G={}\nST=0  # how far along: 0 as found, then the steps between, when d is 0\n")
r("a.poly('teak',(4,23),(38,31),(37,35),(3,27),lo=0,base=1,hi=2);a.ln('teak',0,(6,26),(35,33));","(a.poly('teak',(4,23),(38,31),(37,35),(3,27),lo=0,base=1,hi=2),a.ln('teak',0,(6,26),(35,33))) if not ST else None;")
r("tuft(a,6,46);a.pts('ember',2,(10,20),(12,17))","tuft(a,6,46);ST or a.pts('ember',2,(10,20),(12,17))")
r("        a.lim('earth',(24,24),(24,18),w=2);c1.leaf(a,24,16,-1,5,R,S);c1.leaf(a,25,14,1,4,R,S);c1.leaf(a,24,12,-1,6,R,S);","""        if ST>1:
            a.lim('earth',(24,24),(24,14),w=2 if ST<4 else 3)
            a.box(22,13,26,25,'earth',lo=0,base=1,hi=2)
            for k,(x,y,b) in enumerate([(24,9,1),(17,14,0),(31,14,-1)] if ST<4 else [(24,6,1),(15,10,1),(33,10,0),(24,14,0),(11,17,0),(37,17,-1)]):c1.bunch(a,x,y,R,S,k,b)
        else:a.lim('earth',(24,24),(24,18),w=2);c1.leaf(a,24,16,-1,5,R,S);c1.leaf(a,25,14,1,4,R,S);c1.leaf(a,24,12,-1,6,R,S)
        """)
r("    if d:\n        for i,x in enumerate(range(15,36,4)):a.ln('gold',3,(x,14+i),(x,41));a.ln('gold',4,(x,18+i),(x,26))","    if d or ST:\n        for i,x in enumerate(range(15,36,4)):a.ln('gold' if d else 'linen',3 if d else 1,(x,14+i),(x,41));a.ln('gold' if d else 'linen',4 if d else 2,(x,18+i),(x,26))")
r("    else:\n        for x,h in((17,8),(23,5),(29,10))","    elif ST:a.pts('bloom',3,(10,37),(10,39),(39,40))\n    else:\n        for x,h in((17,8),(23,5),(29,10))")
i=s.index('def m_bell');j=s.index('def m_eggs');b=s[i:j].replace("    if d:\n","    if d or ST>1:\n        g='gold' if d else 'jade'\n",1)
k=b.index('else:');b=b[:k].replace("a.poly('gold'","a.poly(g").replace("bx(a,13,36,34,38,'gold',2);a.e(24,41,2,2,'gold'","bx(a,13,36,34,38,g,2);a.e(24,41,2,2,g").replace("a.ln('gold'","a.ln(g").replace("a.pts('gold'","a.pts(g")+b[k:];s=s[:i]+b+s[j:]
r("a.lim('teak',(4,38),(10,42),w=1);a.lim('teak',(40,44),(45,38),w=1)","""a.lim('teak',(4,38),(10,42),w=1);a.lim('teak',(40,44),(45,38),w=1)
        if ST:
            for x in(3,14,24,34,44):a.lim('teak',(x,46),(x,33),w=2,lo=0,base=2,hi=3)
            a.lim('teak',(3,37),(44,37),w=1,base=3,flat=1);a.lim('teak',(3,42),(44,42),w=1,base=2,flat=1)""")
r("    if d:\n        a.e(24,16,14,3,'linen',lo=2,base=3,hi=4)","    if d or ST:\n        a.e(24,16,14,3,'linen',lo=2,base=3,hi=4)")
r("        for x,y in((14,5),(24,2),(34,6),(9,10),(40,10)):","        for x,y in((14,5),(24,2),(34,6),(9,10),(40,10)) if d else ():")
r("        a.ln('lagoon',4,(20,14),(17,11));a.ln('lagoon',4,(28,14),(31,11))","        if d:a.ln('lagoon',4,(20,14),(17,11));a.ln('lagoon',4,(28,14),(31,11))")
r("        if not d:\n            R=c1.RAMPS['deep'];","        if not d and not ST:\n            R=c1.RAMPS['deep'];")
r("a=A(48,48);r='river' if d else 'reed'","a=A(48,48);r='river' if d else 'reed' if ST<2 else 'lagoon'")
r("for x,y,w in((14,36,2),(22,40,3),(32,35,2),(28,43,1),(37,39,2)):","for x,y,w in((14,36,2),(22,40,3),(32,35,2),(28,43,1),(37,39,2))[:5 if ST<2 else 2]:")
i=s.index('def m_path');j=s.index('def m_mirror');b=s[i:j];b=b.replace("a=A(48,48)\n","a=A(48,48);L=d or ST\n").replace("'gold' if d else 'slate'","'gold' if L else 'slate'").replace("lo=2 if d else 0,base=3 if d else 1,hi=4 if d else 2","lo=2 if L else 0,base=3 if L else 1,hi=4 if L else 2");s=s[:i]+b+s[j:]
i=s.index('def m_mirror');j=s.index('def m_cellar');b=s[i:j].replace("a=A(48,48);","a=A(48,48);L=d or ST;").replace("r='gold' if d else 'ember'","r='gold' if L else 'ember'").replace("'gold' if d else 'slate',lo=1 if not d else 3,base=1 if not d else 3,hi=2 if not d else 4","'gold' if L else 'slate',lo=1 if not L else 2,base=1 if not L else 2 if not d else 3,hi=2 if not L else 3 if not d else 4").replace("    else:\n        for q in","    elif ST:a.poly('gold',(17,14),(23,11),(19,24),(15,24),o=None,flat=1,base=4)\n    else:\n        for q in");s=s[:i]+b+s[j:]
r("for y in(26,33,40):a.box(15,y,33,y+1,'slate',o=None,lo=1,base=2,hi=3);bx(a,22,y-1,26,y+3,'gold',2);a.pts(INK,0,(24,y+1))","for y in(26,33,40)[ST:]:a.box(15,y,33,y+1,'slate',o=None,lo=1,base=2,hi=3);bx(a,22,y-1,26,y+3,'gold',2);a.pts(INK,0,(24,y+1))")
i=s.index('def m_gate');j=s.index("@g",i);b=s[i:j]
b=b.replace("a=A(48,48)\n","a=A(48,48);n=0;top=d or ST>9;lit=6 if top else ST\n",1).replace("for y in(18,26,34):\n","for y in(18,26,34):\n            on=n<lit;n+=1\n").replace("'jade' if d else 'slate'","'jade' if on else 'slate'").replace("lo=2 if d else 0,base=3 if d else 0,hi=4 if d else 1","lo=2 if on else 0,base=3 if on else 0,hi=4 if on else 1")
b=b.replace("    if d:\n        a.poly('slate',(1,9),(4,3),(16,1),(31,1),(43,3),(46,9),lo=1,base=2,hi=4);a.poly('iris'","    if top:a.poly('slate',(1,9),(4,3),(16,1),(31,1),(43,3),(46,9),lo=1,base=2,hi=4);a.e(24,6,3,3,'slate',lo=0,base=0,hi=1)\n    if d:\n        a.poly('iris'").replace("    else:\n        a.poly('slate',(16,46)","    elif not top:\n        a.poly('slate',(16,46)");s=s[:i]+b+s[j:]
# the pump: the beam rocks
i=s.index("    if k>=3:\n        cx=70");j=s.index("    if k==4:\n",i)
s=s[:i]+"""    if k>=3:
        t=PU/8*math.tau;up=round(5*math.sin(t));R=lambda x,y:(x,y+round(-up*(x-70)/24))
        a.lim('slate',(58,108),(68,72),w=3,lo=1,base=2,hi=4);a.lim('slate',(80,108),(70,72),w=3,lo=0,base=1,hi=2);a.ln('slate',1,(62,94),(76,94));a.poly('gold',R(46,66),R(92,76),R(92,82),R(46,72),lo=1,base=2,hi=4);a.e(70,74,3,3,'slate',lo=1,base=3,hi=4)
        a.poly('clay',*[(x,y+up) for x,y in((40,58),(48,58),(50,66),(48,78),(42,78),(39,70))],lo=0,base=2,hi=3);a.ln('slate',3,(44,79+up),(44,104));bx(a,40,102,48,109,'slate',1)
        a.e(92,96,8,8,'berry',lo=1,base=2,hi=3);cx,cy=92+round(5*math.cos(t)),96+round(5*math.sin(t));a.lim('slate',(90,80-up),(cx,cy),w=2,base=3);a.e(cx,cy,1,1,'gold',lo=2,base=3);a.e(92,96,1,1,'slate',lo=2,base=3,hi=4)
"""+s[j:]
r("def oilwell(k):","PU=0\ndef oilwell(k):")
s=s[:s.index("if __name__")]
s+='''
STEPS=dict(spring=[1],banyan=[2,4],chest=[],harp=[1],bell=[2],eggs=[1],hive=[],drum=[1],faces=[1],hot=[],water=[2],path=[1],mirror=[1],cellar=[1,2],gate=[1,2,3,4,5,10])
def myst(i):  # {'0':found, '1':step.., 'd':done}
    global ST
    o={}
    for q in[0]+STEPS[i]:ST=q;o[str(q)]=G[i](0)
    ST=0;o['d']=G[i](1);return o
def pump(k,n):
    global PU
    PU=n;m=oilwell(k);PU=0;return m
def mill(ang):
    import a2,inspect
    src=inspect.getsource(a2.mill).replace('(28,118,208,298)','(%d,%d,%d,%d)'%tuple(28+ang+90*q for q in range(4)));g=dict(vars(a2));exec(src,g);return g['mill']()
if __name__=='__main__':
    S=Image.new('RGB',(10*150,16*150),(120,150,100));d=ImageDraw.Draw(S)
    for y,i in enumerate(MY):
        for x,(k,im) in enumerate(myst(i).items()):im=im.resize((144,144),0);S.paste(im,(x*150+(y%2)*0,y*150),im);d.text((x*150,y*150),i+k)
    S.save('n15.png')
    S=Image.new('RGB',(8*120+4*100,270),(120,150,100))
    for n in range(8):im=pump(4,n);S.paste(im,(n*120,0),im);im=pump(3,n);S.paste(im,(n*120,135),im)
    for n in range(4):im=mill(n*22.5);S.paste(im,(960+n*100,0),im)
    S.resize((S.width*3//2,405),0).save('n16.png')
'''
open('e2.py','w').write(s)
