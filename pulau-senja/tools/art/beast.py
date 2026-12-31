# Farm animals, drawn by hand in the same big dots and the same soft coloured outline as the people
import numpy as np;from PIL import Image
def hx(s): return np.array([int(s[i:i+2],16) for i in (0,2,4)],float)
# side views look left. k is the outline, letters are colours, the legs are added per step
HEN=['....rr..........','...rrrr.........','...wwww.....dd..','.eewKww....dwwd.','.eewwwwd..dwwwd.','..rwwwwwddwwwwd.','..rwwwwwwwwwwd..','...wwwwggwwwwd..','...wwwgggggwd...','....wwwgggwdd...','.....wwwwddd....']
DUCK=['....gggg........','...gghggg.......','...gKgggg.......','yyyggggg........','.yyyggg......dd.','...wwww...ddwwd.','..bbbwwwwwwwwd..','..bbbbwgggwwwd..','..bbbbwwgggwdd..','...bbbwwwwwwd...','....bbwwwddd....']
CAT=['.........................oo.','.oo....oo................oso','.opo..opo.................oo','.opoooopo.................oo','.oooossooo...............oso','ooooossoooo..............oo.','ohKooohKooo.............oso.','oKKoooKKooo.oossoossooo.oo..','oowwppwoooooosooossoosooooo.','.wwwwwwooooooosoosoosooosoo.','..wwwwwwooooooooosoosooooo..','...wwwwwwooooooooooooooooo..','....wwwwwwwooooooooooooooo..','....wwwwwwwwwwwwooooooooo...']
CATSIT=['.oo........oo...','.opo......opo...','.opoo....oopo...','.ooooossooooo...','oooooossoooooo..','oohKoooooohKoo..','ooKKooooooKKoo..','oowwwwppwwwwoo..','.owwwwwwwwwwo...','..oowwwwwwoo....','..ooowwwwooo....','.oosowwwwosoo...','.ooosowwosooo.o.','.osoowwwwoosoo.o','.oooowwwwoooooos','.oosowwwwosooso.','..oowwoowwoooo..','..wwwwoowwww....']
CATNAP=['.......oooooo.......','....ooosoosooso.....','.oo..ooosoosoosoo...','.ooooooosoosoosooo..','.oooosoooosoosooooo.','oooosooooooosoooooo.','okkooookkoooooooooo.','oowwppwwoooooooosss.','.owwwwwoossossoosso.','..oooooossoossooss..']
COW=['..hh......hh....................','.hhww....wwhh...................','..wwwwwwwwww....................','eewwbbwwwwwwee..................','.ewwbbKwwwKwe..wwwwwwwwwwwwwww..','..wwbbwwwwww.wwwbbbbwwwwwwbbwwt.','..wwwwwwwwwwwwwbbbbbbwwwwbbbwwtt','..ppppppppwwwwwbbbbbbwwwwwbbwwdt','.ppnpppnpppwwwwwbbbbwwwwwwwwwwdt','.pppppppppdwwwwwwwwwwwbbbwwwwwdt','.dppmmmppddwwwwwwwwwwbbbbbwwwwdt','..dddddddyywwbbwwwwwwbbbbbwwwwdB','......dyyyywbbbbwwwwwwbbbwwwwd.B','........ydwwwbbwwwwwwwwwwwwwwd..','..........dwwwwwwwwwwwwwpwwwwd..','..........dddwwwwwwwwwwppppddd..']
GOAT=['....hhh...................','..hhh.hh..................','.hh....h..................','.h..bbbb..................','...bbbbbbee...............','...bKbbbbe...........bb...','..bbbbbbb...........bbb...','.mbbbbbbbbbbbbbbbbbbbb....','.mmbbbddbbbbbbbbbbbbbd....','..wwww.dbbblbbbbbbbbbd....','..www...dbbbbbbbbbbbbd....','..ww....dbbbbbbbbbbbdd....','...w.....dbbbbbbbbbdd.....','..........ddbbbbbddd......']
BUFF=['..................................','hhh..............hhh..............','.hhhh..........hhhh...............','..hhhhh......hhhhh................','....hhhhhhhhhhhh..................','....ebbbbbbbbbbe.bbbbbbbbbbbbbb...','...eebbbbbbbbbbeebbbbbbbbbbbbbbbb.','.....bKbbbbbKbbbbbbbbbbbbbbbbbbbbt','.....bbbbbbbbbbbbblbbbbbbbbbbbbbdt','.....bbbbbbbbbbbblllbbbbbbbbbbbbdt','.....ggggggggbbbbblbbbbbbbbbbbbbdt','....ggngggngggbbbbbbbbbbbbbbbbbbdt','....ggggggggggdbbbbbbbbbbbbbbbbddB','.....dggggggdddbbbbbbbbbbbbbbbbd.B','.......dddd..ddbbbbbbbbbbbbbbbdd..','.............dddbbbbbbbbbbbbbddd..','...............ddddddddddddddd....']
L4=lambda c,f,n,g:c  # (kept simple on purpose)
A={ # name: rows, colours, legs [(x, near?)], leg length, leg letter, hoof letter
 'hen':(HEN,dict(w='fff6e8',d='e0c8c0',g='f4dcc8',r='e83c34',e='ffb02c',K='2c1820'),[(6,1),(9,0)],2,'e','e'),
 'hen2':(HEN,dict(w='d8783c',d='a8482c',g='b8582c',r='e83c34',e='ffb02c',K='2c1820'),[(6,1),(9,0)],2,'e','e'),
 'duck':(DUCK,dict(w='f4ece0',d='c8b8b4',g='2c9c6c',h='6cd49c',y='ffb02c',b='b8683c',K='181420'),[(6,1),(9,0)],2,'y','y'),
 'cat':(CAT,dict(o='f8a040',s='d06c20',w='fff4e0',p='ff9c9c',K='2c1820',h='ffffff'),[(5,1),(9,0),(18,1),(22,0)],4,'o','w'),
 'catsit':(CATSIT,dict(o='f8a040',s='d06c20',w='fff4e0',p='ff9c9c',K='2c1820',h='ffffff'),[],0,'o','w'),'catnap':(CATNAP,dict(o='f8a040',s='d06c20',w='fff4e0',p='ff9c9c',k='8a4420'),[],0,'o','w'),
 'cow':(COW,dict(w='fffaf0',d='dcc8c4',b='b8683c',p='ffb4b0',n='c86470',m='d87880',h='e8c890',e='e8c4b4',y='ffc834',t='e4d0c8',B='8c4c30',K='2c1820'),[(13,1),(16,0),(25,1),(28,0)],4,'w','k'),
 'goat':(GOAT,dict(b='c07840',d='8c4c2c',l='dc9c60',e='a05c34',h='a8a0a8',w='d8d4dc',m='7c4428',K='2c1820'),[(10,1),(12,0),(18,1),(20,0)],4,'b','k'),
 'buff':(BUFF,dict(b='7c7c98',d='565474',l='a0a0b8',g='b0acc0',n='4c4860',e='68688a',h='e4dcc8',t='68688a',B='3c3850',K='201828'),[(16,1),(19,0),(27,1),(30,0)],4,'b','k')}
def make(k,fr,blink=0,eat=0):   # fr 0..3 walking, 0 also stands
    rows,col,legs,LL,lc,hc=A[k];col={a:hx(c) for a,c in col.items()};body=col[lc] if lc in col else None;W=max(map(len,rows));H=len(rows);pad=2;dy=1 if fr in (1,3) else 0
    G=np.full((H+LL+4,W+pad*2),' ',dtype='<U1');y0=2-0
    sw={0:(0,0),1:(-1,1),2:(0,0),3:(1,-1)}[fr];lift={0:(0,0),1:(0,1),2:(0,0),3:(1,0)}[fr];big=k in('cow','goat','buff')
    for (x,near) in sorted(legs,key=lambda q:q[1]):
        w=(3 if k in('cow','buff') else 2) if big else 3 if 'cat' in k else 1;s=sw[near];up=lift[near]
        for j in range(LL-up+dy):
            X=x+pad+round(s*(j/max(1,LL-1)));y=y0+H-dy+j
            for q in range(w): G[y,X+q]=('L' if near else 'M') if not(big and j>=LL-up+dy-1) else 'F'
        if not big and 'cat' not in k: G[y0+H-dy+LL-up+dy-1,x+pad+s-1]='L' if near else 'M'
    for j,r in enumerate(rows):
        for i,c in enumerate(r.ljust(W,'.')):
            if c!='.': G[y0+j-dy,i+pad]=c
    base=hx(A[k][1][lc]);h,w=G.shape;o=np.zeros((h,w,4));cm=dict(col);cm['L']=base;cm['M']=base*.76+np.array([14,4,18]);cm['F']=np.array([70,44,52.])
    for y in range(h):
        for x in range(w):
            c=G[y,x]
            if c!=' ': o[y,x,:3]=cm['b' if (c=='K' and blink and 'b' in cm and k!='duck') else c] if not(c=='K' and blink) else (cm.get('w',base) if k!='buff' else cm['b'])*.8;o[y,x,3]=255
    m=o[...,3]>0
    # light from the upper left, one step, then the outline in a deep tone of the same colour
    p=np.pad(m,1);top=m&~p[:-2,1:-1];bot=m&~p[2:,1:-1];K=G=='K';o[...,:3]=np.where((top&~K)[...,None],np.minimum(255,o[...,:3]*1.10+10),o[...,:3])
    big_=np.zeros((h+2,w+2,4));big_[1:-1,1:-1]=o;M=big_[...,3]>0;q=np.pad(M,1);nb=[(q[2:,1:-1],1,0),(q[:-2,1:-1],-1,0),(q[1:-1,2:],0,1),(q[1:-1,:-2],0,-1)];E=np.zeros(M.shape,bool);C_=np.zeros(M.shape+(3,))
    for n,dy_,dx in nb: e=~M&n&~E;src=np.roll(np.roll(big_[...,:3],-dy_,0),-dx,1);C_=np.where(e[...,None],src,C_);E|=e
    big_[...,:3]=np.where(E[...,None],C_*.40+np.array([40,10,34])*.55,big_[...,:3]);big_[...,3]=np.where(E,255,big_[...,3]);return np.clip(big_,0,255).astype('uint8')
def sheet(k):   # stand, blink, walk 1 to 4, then the same looking right
    fr=[make(k,0),make(k,0,1),make(k,1),make(k,0),make(k,3),make(k,2)];row=np.concatenate(fr+[f[:,::-1] for f in fr],1);return np.repeat(np.repeat(row,2,0),2,1),fr[0].shape[1]*2
if __name__=='__main__':
    im=Image.new('RGB',(1900,900),(88,170,60));y=0
    for k in A:
        a,w=sheet(k);a=Image.fromarray(a[:,:w*6]).resize((w*9 if w<60 else w*9,a.shape[0]*3//2),0)
        if k in('hen2','duck','cat'): pass
        im.paste(a,({'hen':0,'hen2':520,'duck':1040,'cat':0,'cow':0,'goat':760,'buff':760}[k],{'hen':0,'hen2':0,'duck':0,'cat':90,'goat':90,'cow':190,'buff':190}[k]),a)
    im.save('ch/beast.png')
