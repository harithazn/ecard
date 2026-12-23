# trees with fruit, with leaves only and in flower; and wild trees that differ from each other
import random,c1,a3
from kit import *
nofr=lambda *a:None
BL={}  # where the flowers sit: on the outer side of the crown
def blossom(im,k):
    c=dict(rose=('rose',4,3),linen=('linen',4,2),gold=('gold',4,2),berry=('rose',3,2))[k];o=im.copy();p=o.load();q=random.Random(7);n=0;done=[]
    for _ in range(900):
        x=q.randint(6,66);y=q.randint(4,50)
        if n>=22:break
        if p[x,y][3] and p[x,y][1]>p[x,y][0]+8 and all(abs(x-a)+abs(y-b)>6 for a,b in done):
            done.append((x,y));n+=1;hi,lo=P[c[0]][c[1]],P[c[0]][c[2]]
            for dx,dy,t in((0,0,hi),(1,0,hi),(0,1,hi),(1,1,lo),(-1,0,lo),(0,-1,hi)):
                if 0<=x+dx<72 and p[x+dx,y+dy][3]:p[x+dx,y+dy]=t
    return o
def bare(i):
    if c1.T[i] is not None:return c1.ftree(i,False)
    if i=='coconut':
        e=A.e
        def ne(s,x,y,rx,ry,*a,**k):
            if (rx,ry)==(3,4):return
            return e(s,x,y,rx,ry,*a,**k)
        A.e=ne
        try:
            pt=A.pts
            def np(s,r,t,*q):
                if t==4 and len(q)==1 and q[0][1] in(28,29,32):return
                return pt(s,r,t,*q)
            A.pts=np;return c1.coconut()
        finally:A.e=e;A.pts=pt
    import inspect
    src=inspect.getsource(getattr(a3,i));g=dict(vars(a3))
    cut='for q in(' if i=='rambutan' else 'fruit(27'
    src='\n'.join('    pass' if l.strip().startswith(cut) else l for l in src.split('\n'));exec(src,g);return g[i]()
FL={'coconut':'linen','jackfruit':'linen','cinnamon_bark':'linen','clove_bud':'rose','durian':'linen','mango':'rose','pomegranate':'berry'}
KINDS=('linen','rose','gold')
def states(i):
    b=bare(i);return c1.fruit_tree(i),b,blossom(b,FL.get(i) or KINDS[sum(map(ord,i))%3])
def wild(i,v):
    if not v:return c1.wild(i)
    q=random.Random(v*7+len(i));CR=c1.CR;k=dict(jungle='tall',fruit='dome')[i];was=CR[k];b=c1.bunch
    CR[k]=[(x+q.randint(-3,3),y+q.randint(-3,2)+(2 if v==2 else 0),l) for x,y,l in was]
    c1.bunch=lambda a,x,y,R,S,seed,l,s=1:b(a,x,y,R,S,seed+v*50,l,s)
    try:return c1.wild(i)
    finally:CR[k]=was;c1.bunch=b
if __name__=='__main__':
    L=[]
    for i in c1.T:L+=list(states(i))
    for i in('jungle','fruit'):L+=[wild(i,v) for v in range(3)]
    S=Image.new('RGB',(18*76,-(-len(L)//18)*94),(120,150,100))
    for n,im in enumerate(L):S.paste(im,(n%18*76,n//18*94),im)
    S=S.resize((S.width*3//2,S.height*3//2),0);S.save('n14.png');print(len(L),S.size)
