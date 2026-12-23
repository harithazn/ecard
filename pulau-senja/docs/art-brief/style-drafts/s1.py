# 24x24 bag pictures made again at 16x16 for the ground and the hand
from kit import INK
from PIL import Image
def small(im,N=16):
    b=im.getbbox();im=im.crop(b);w,h=im.size;k=max(w,h)/N
    if k<=1:
        o=Image.new('RGBA',(N,N));o.paste(im,((N-w)//2,N-h));return o
    W,H=max(1,round(w/k)),max(1,round(h/k));p=im.load();o=Image.new('RGBA',(N,N));q=o.load();ox,oy=(N-W)//2,N-H if H<N else 0
    dark=lambda c:c[0]+c[1]+c[2]<150
    G={}
    for y in range(H):
        for x in range(W):
            x0,x1,y0,y1=x*w/W,(x+1)*w/W,y*h/H,(y+1)*h/H;t={};a=0;tot=0
            for j in range(int(y0),min(h,int(y1+.999))):
                for i in range(int(x0),min(w,int(x1+.999))):
                    f=(min(x1,i+1)-max(x0,i))*(min(y1,j+1)-max(y0,j))
                    if f<=0:continue
                    tot+=f;c=p[i,j]
                    if c[3]>127:a+=f;t[c]=t.get(c,0)+f*(.8 if dark(c) else 1)
            if a>=tot*.45:G[x,y]=max(t.items(),key=lambda e:e[1])[0]
    for (x,y),c in G.items():
        q[x+ox,y+oy]=c
    # keep a dark edge where a light colour would touch the ground
    for (x,y),c in G.items():
        if not dark(c) and any((x+i,y+j) not in G for i,j in((1,0),(-1,0),(0,1),(0,-1))):
            near=[G.get((x+i,y+j)) for i,j in((1,0),(-1,0),(0,1),(0,-1))];thin=sum(1 for n in near if n is None)>=2 and not any(n and not dark(n) for n in near)
            if not thin:q[x+ox,y+oy]=tuple(int(v*.42) for v in c[:3])+(255,)
    return o
def pics():
    import json,sheet,g1,g2,g3
    A=[o['id'] for o in sheet.HV if o['fam']=='item.artisan'];g1.lot(A);U={**g1.PRO,**g2.U,**g2.GE,**g3.T,**g3.W,**g3.BK};K=json.load(open('/home/user/ecard/pulau-senja/docs/art-brief/art-picks.json'));o={}
    for g in('pickles','crisps','jams','cordials','essences','garlands','cut-gems','other-goods','tools','weapons','books'):
        for i,v in K[g]['picks'].items():
            if v=='n':o[i]=U[i]()
    return o
if __name__=='__main__':
    D=pics();print(len(D));import random;I=list(D);random.Random(1).shuffle(I);I=[i for i in I if i in('axe_0','hoe_5','can_3','bamboo_stick','coral_trident','pick_10')]+I[:84]
    S=Image.new('RGB',(15*80,6*70),(120,170,80))
    for n,i in enumerate(I):
        a,b=D[i],small(D[i]);x,y=n%15*80,n//15*70;a=a.resize((48,48),0);S.paste(a,(x,y),a);b=b.resize((32,32),0);S.paste(b,(x+46,y+30),b)
    S.save('n18.png')
