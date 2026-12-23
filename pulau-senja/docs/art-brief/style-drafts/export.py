# the pictures the player picked, packed into art/world/*.png + map.json for build.js
import json,os,hashlib,b1,h1,c1,e1,e2,d2,m1,t1,n1,s1,r1
from PIL import Image,ImageChops
OUT='/home/user/ecard/pulau-senja/art/world/';CX='../grp2/banana-creek-art/art/'
K=json.load(open('/home/user/ecard/pulau-senja/docs/art-brief/art-picks.json'));pk=lambda g:K[g]['picks'].items()
def strip(p,w):m=Image.open(CX+p).convert('RGBA');return [m.crop((x,0,x+w,m.height)) for x in range(0,m.width,w)]
def diff(a,b):  # only what changes after dark
    o=Image.new('RGBA',a.size);p,q,r=a.load(),b.load(),o.load()
    for y in range(a.height):
        for x in range(a.width):
            if p[x,y]!=q[x,y]and q[x,y][3]:r[x,y]=q[x,y]
    return o
G={k:[] for k in('icons','small','things','trees','city','places','creatures')}
for i,im in s1.pics().items():G['icons'].append(('i/'+i,im,0,0));G['small'].append(('s/'+i,s1.small(im),0,0))
M={**b1.M,**h1.MA}
for i,v in pk('machines'):im=M[i]();G['things'].append(('m/'+i,im,12,im.height-3))
for i,v in pk('fruit-trees'):
    for k,im in zip('flb',t1.states(i)):G['trees'].append((f't/{i}/{k}',im,36,89))
for i in('jungle','fruit'):
    for v in range(3):G['trees'].append((f'w/{i}/{v}',t1.wild(i,v),36,89))
city=[i for g in('city-1','city-2','city-3') for i,v in pk(g) if v=='n']+['y063','y077']
for i in city:
    a,b=n1.day_night(i);G['city'].append(('c/'+i,a,4,a.height-1));d=diff(a,b)
    if d.getbbox():G['city'].append(('c/'+i+'/n',d,4,a.height-1))
for i in('y040','y059'):
    a,b=(strip(f'city/{i}__{s}.png',136)[0] for s in('whole','lit'));G['city'].append(('c/'+i,a,4,a.height-1));G['city'].append(('c/'+i+'/n',diff(a,b),4,a.height-1))
for i,v in pk('landmarks'):
    if v=='n' and i!='windmill':im=e1.G[i]();G['places'].append(('L/'+i,im,4,im.height-1))
im=r1.stone();G['places'].append(('L/pillar3',im,4,69))
for n in(0,8):im=strip(f'building/lighthouse__wings{n}.png',88)[0];G['places'].append((f'L/lighthouse{n}',im,4,175))
for n in range(4):G['places'].append((f'L/windmill/{n}',e2.mill(n*22.5),4,127))
for k in range(5):G['places'].append((f'o/{k}',e1.oilwell(k),4,125))
for k in(3,4):
    for n in range(8):G['places'].append((f'o/{k}/{n}',e2.pump(k,n),4,125))
for k in('rigtower','rigvalve'):im=e1.OIL[k]();G['places'].append(('o/'+k,im,4,im.height-1))
for i in e1.MY:
    for k,im in e2.myst(i).items():G['places'].append((f'y/{i}/{k}',im,24,47))
def up(im,n):o=Image.new('RGBA',(im.width,im.height+n));o.paste(im,(0,n));return o
for g,v in pk('animals'):
    if v=='n':
        for n,im in enumerate(d2.frames(g)):G['creatures'].append((f'a/{g}/{n}',im,im.width//2,im.height-3))
cow=strip('animal/cow__idle_side.png',48)[:3]+strip('animal/cow__walk_side.png',48)[:4]
for n,im in enumerate(cow):G['creatures'].append((f'a/cow/{n}',im,24,37))
for i,v in list(pk('monsters')):
    F=m1.frames(i) if v=='n' else [strip(f'monster/{i}__idle.png',32)[0]]+strip(f'monster/{i}__move.png',32)[:4]+[strip(f'monster/{i}__attack.png',32)[1]]
    for n,im in enumerate(F):G['creatures'].append((f'M/{i}/{n}',im,im.width//2,im.height-3))
for i,v in pk('bosses'):
    for n,im in enumerate(m1.frames(i)):G['creatures'].append((f'M/{i}/{n}',im,im.width//2,im.height-2))
os.makedirs(OUT,exist_ok=True);J={'a':[],'m':{}};tot=0
for g,L in G.items():
    seen={};L=sorted(L,key=lambda e:-(e[1].getbbox() or (0,0,0,0))[3]+(e[1].getbbox() or (0,0,0,0))[1]);W=512 if g in('icons','small','things') else 1024;x=y=hh=0;P=[]
    for key,im,ax,ay in L:
        b=im.getbbox()
        if not b:print('empty',key);continue
        t=im.crop(b);h=hashlib.md5(t.tobytes()+bytes(str(t.size),'ascii')).digest()
        if h not in seen:
            if x+t.width>W:x=0;y+=hh+1;hh=0
            seen[h]=(x,y);P.append((t,x,y));x+=t.width+1;hh=max(hh,t.height)
        q=seen[h];J['m'][key]=[len(J['a']),*q,t.width,t.height,b[0],b[1],*im.size,ax,ay]
    A=Image.new('RGBA',(W,y+hh))
    for t,a,b in P:A.paste(t,(a,b))
    c=A.getcolors(1<<20);cols=[k for n,k in c if k[3]>0];assert all(k[3]==255 for k in cols),g
    if len(cols)<256:
        ix={k:n+1 for n,k in enumerate(cols)};o=Image.new('P',A.size);o.putdata([ix.get(v,0) if v[3] else 0 for v in A.getdata()]);o.putpalette([0,0,0]+[v for k in cols for v in k[:3]]);o.save(OUT+g+'.png',optimize=True,transparency=0)
    else:A.save(OUT+g+'.png',optimize=True)
    z=os.path.getsize(OUT+g+'.png');tot+=z;J['a'].append(g);print(g,len(L),A.size,len(cols),z)
json.dump(J,open(OUT+'map.json','w'),separators=(',',':'));print(len(J['m']),tot,os.path.getsize(OUT+'map.json'))
