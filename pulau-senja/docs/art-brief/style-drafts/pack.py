import json,os,sheet,importlib
from PIL import Image
sheet.sys=None
import a1,a3,b1,c1,d1,e1,h1,f2,g1,g2,g3
O={};NM={}
for o in sheet.HV:O.setdefault((o['fam'],o['id']),o);
o1=lambda f,i,n=0:sheet.dec(O[f,i]['pics'][n])
CXD='../grp2/banana-creek-art/art/'
def cx(f,i,s,w=None):
    p=CXD+f'{f}/{i}__{s}.png'
    if not os.path.exists(p):return None
    m=Image.open(p).convert('RGBA');return m.crop((0,0,w or m.width,m.height))
def side(a,b,g=4):
    a,b=t(a),t(b);h=max(a.height,b.height);m=Image.new('RGBA',(a.width+b.width+g,h));m.paste(a,(0,h-a.height));m.paste(b,(a.width+g,h-b.height));return m
def t(m):return m.crop(m.getbbox())
FIX={'blackcat':'Black cat','greycat':'Grey cat','spotdog':'Spotted dog'}
name=lambda f,i:FIX.get(i) or O[f,i]['name']
G=[]
def grp(k,title,same,rows,box,ground='grass'):G.append((k,title,same,[r for r in rows],box,ground))
redo={'caves_85_spider':a1.shade,'caves_25_spider':lambda:a1.spider('gem'),'caves_50_skeleton':lambda:a1.skel('cold'),'volcano_50_skeleton':lambda:a1.skel('hot'),'caves_38_bat':lambda:a1.bat('ice'),'volcano_08_bat':lambda:a1.bat('ember'),'temple_40_ghost':a1.ghost,'volcano_15_fire':lambda:a1.fire('warm'),'volcano_70_fire':lambda:a1.fire('cold'),'caves_10_crab':a1.crab,**h1.MO}
PL={'caves':'Echo Caves','temple':'temple','volcano':'volcano'}
grp('animals','Farm animals and pets',1,[(i,name(f,i),o1(f,i),cx(f,i,'idle_side',O and (48 if i=='cow' else 32)),d1.AN[i]()) for f in('animal','pet') for i in[o['id'] for o in sheet.HV if o['fam']==f]],96)
grp('monsters','Monsters',1,[(i,f"{name('monster',i)}, {PL[i.split('_')[0]]} floor {max(1,int(i.split('_')[1]))}",o1('monster',i),cx('monster',i,'idle',32),redo[i]()) for i in[o['id'] for o in sheet.HV if o['fam']=='monster']],96,'cave')
grp('bosses','Bosses',0,[(i,name('boss',i),o1('boss',i),cx('boss',i,'idle',64),h1.BO[i]()) for i in[o['id'] for o in sheet.HV if o['fam']=='boss']],142,'cave')
M={**b1.M,**h1.MA}
grp('machines','Machines',1,[(i,name('placed',i),o1('placed',i),cx('placed',i,'still',24),M[i]()) for i in[o['id'] for o in sheet.HV if o['fam']=='placed']],100)
grp('fruit-trees','Fruit trees',1,[(i,name('ftree',i),o1('ftree',i,1),cx('fruit_tree',i,'fruiting',72),c1.fruit_tree(i)) for i in[o['id'] for o in sheet.HV if o['fam']=='ftree']],100)
grp('wild-trees','Wild trees',1,[(i,name('wtree',i),o1('wtree',i),cx('wild_tree',i,'v0_sun',72),c1.wild(i)) for i in('jungle','fruit','bloom','ember','mist','pine','mangrove')],100)
grp('landmarks','Landmarks',1,[(i,name('building',i),o1('building',i),cx('building',i,'wings0'),e1.G[i]()) for i in e1.LM],110)
grp('mysteries','Mysteries (as found, and solved)',1,[(i,name('mystery',i),side(o1('mystery',i),o1('mystery',i,-1)),None,side(e1.G[i](0),e1.G[i](1))) for i in e1.MY],110)
cy=sorted(f2.C)
for n,(k,tt,a,b) in enumerate((('city-1','New Sundown, early days',2,35),('city-2','New Sundown, town',36,63),('city-3','New Sundown, big city',64,100))):
    grp(k,tt,1,[(i,name('citybuild',i),o1('citybuild',i),cx('city',i,'whole',136),f2.C[i]()) for i in cy if a<=int(i[1:])<=b],120)
grp('oil','Oil well and rig',1,[(i,name('oil',i),o1('oil',i),None,e1.OIL[i]()) for i in e1.OIL],110)
A=[o['id'] for o in sheet.HV if o['fam']=='item.artisan'];g1.lot(A);U={**g1.PRO,**g2.U,**g2.GE}
it=lambda fam,ids,src:[(i,name(fam,i),o1(fam,i),cx('item',i,'icon'),src[i]()) for i in ids]
done=set()
for k,tt,f in(('pickles','Pickles',lambda i:i.startswith('pickled_')),('crisps','Crisps',lambda i:i.endswith('_crisps')),('jams','Jams',lambda i:i.endswith('_jam')),('cordials','Cordials',lambda i:i.endswith('_cordial')),('essences','Flower essences',lambda i:i.endswith('_essence')),('garlands','Flower garlands',lambda i:i.endswith('_garland')),('cut-gems','Cut gems',lambda i:i in g2.GE),('other-goods','Other made goods',lambda i:1)):
    ids=[i for i in A if i not in done and f(i)];done|=set(ids);grp(k,tt,0,it('item.artisan',ids,U),84,'slot')
for k,tt in(('tool','Tools'),('weapon','Weapons'),('book','Books')):
    grp(k+'s',tt,0,it('item.'+k,[o['id'] for o in sheet.HV if o['fam']=='item.'+k],{**g3.T,**g3.W,**g3.BK}),84,'slot')
OUT='../cmp/';os.makedirs(OUT+'art',exist_ok=True);D=[];n=0;cn=0
for k,tt,same,rows,box,gd in G:
    x=y=hh=0;W=1024;pos=[];ims=[]
    for r in rows:
        q=[]
        for im in r[2:5]:
            if im is None:q.append(0);continue
            im=t(im)
            if x+im.width>W:x=0;y+=hh+1;hh=0
            ims.append((im,x,y));q.append([x,y,im.width,im.height]);x+=im.width+1;hh=max(hh,im.height)
        pos.append([r[0],r[1]]+q);n+=1;cn+=bool(q[1])
    S=Image.new('RGBA',(W,y+hh))
    for im,a,b in ims:S.paste(im,(a,b))
    S.save(OUT+f'art/{k}.png',optimize=True);D.append(dict(k=k,t=tt,same=same,box=box,g=gd,r=pos))
# ground tile behind the pictures
tx=o1('texture',next(o['id'] for o in sheet.HV if o['fam']=='texture' and 'grass' in o['id']));tx.convert('RGB').save(OUT+'art/grass.png')
json.dump(D,open(OUT+'data.json','w'),separators=(',',':'),ensure_ascii=False)
print(n,cn,[(d['k'],len(d['r'])) for d in D],os.path.getsize(OUT+'data.json'),tx.size)
