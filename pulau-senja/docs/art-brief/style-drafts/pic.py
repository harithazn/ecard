import sys,io,base64,json,csv,random
sys.argv=['x'];from a1 import *;from a2 import still,press,hive,oven,jackfruit,rambutan,goat,duck,mill
from PIL import ImageFont
ROOT='/tmp/claude-0/s/907762999358/scratchpad/';F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
H={}
for o in json.load(open(ROOT+'brief/harvest.json')):H.setdefault((o['fam'].split('.')[0],o['id']),o)
dec=lambda p:Image.open(io.BytesIO(base64.b64decode(p[3].split(',')[1]))).convert('RGBA')
O=lambda f,i,s=0:dec(H[f,i]['pics'][s])
CX=ROOT+'grp2/banana-creek-art/art/'
def X(f,i,s,w,k=0):return Image.open(CX+f'{f}/{i}__{s}.png').convert('RGBA').crop((k*w,0,k*w+w,999 and Image.open(CX+f'{f}/{i}__{s}.png').height))
t=lambda i:i.crop(i.getbbox())
ink=(60,36,24)
rows=[('Shadow spider','caves_85_spider',shade()),('Gem spider','caves_25_spider',spider('gem')),('Miner skeleton','caves_50_skeleton',skel('cold')),('Burnt skeleton','volcano_50_skeleton',skel('hot')),('Ice bat','caves_38_bat',bat('ice')),('Fire bat','volcano_08_bat',bat('ember')),('Dancer ghost','temple_40_ghost',ghost()),('Fire','volcano_15_fire',fire('warm')),('Blue fire','volcano_70_fire',fire('cold')),('Stone crab','caves_10_crab',crab())]
S=Image.new('RGBA',(1500,2000),(246,238,216,255));d=ImageDraw.Draw(S);y=12
d.text((14,y),'The 10 monsters that needed a redo.  Left to right: my old one, Codex, my new one',font=F(21),fill=ink);y+=40
for a,(n,i,m) in enumerate(rows):
    x=12+a%2*744;yy=y+a//2*166;d.rectangle((x,yy,x+732,yy+134),fill=(120,112,118))
    d.rectangle((x+488,yy,x+732,yy+134),outline=(40,125,55),width=5)
    for c,q in enumerate((O('monster',i),X('monster',i,'move',32),m)):
        q=t(q);q=q.resize((q.width*4,q.height*4),0);S.alpha_composite(q,(x+c*244+(244-q.width)//2,yy+128-q.height))
    d.text((x+2,yy+137),n,font=F(16),fill=ink)
y+=5*166+14
d.text((14,y),'New things in the same style.  Left: my old one.  Right: my new one',font=F(21),fill=ink);y+=40
def pair(x,y,w,h,n,a,b,z):
    d.rectangle((x,y,x+w,y+h),fill=(150,190,110));d.rectangle((x+w//2,y,x+w,y+h),outline=(40,125,55),width=5)
    for c,q in enumerate((a,b)):
        q=t(q);q=q.resize((q.width*z,q.height*z),0);S.alpha_composite(q,(x+c*w//2+(w//2-q.width)//2,y+h-8-q.height))
    d.text((x+2,y+h+4),n,font=F(16),fill=ink)
for a,(n,o,m) in enumerate((('Essence still','essence_still',still()),('Cordial press','cordial_press',press(1)),('Beehive','beehive_box',hive()),('Clay oven','clay_oven',oven(1)))):pair(12+a*372,y,360,172,n,O('placed',o),m,4)
y+=206
for a,(n,o,m) in enumerate((('Goat',O('animal','goat'),goat()),('Duck',O('animal','duck'),duck()))):pair(12+a*744,y,732,172,n,o,m,4)
y+=206
for a,(n,o,m,z) in enumerate((('Jackfruit tree',O('ftree','jackfruit',1),jackfruit(),3),('Rambutan tree',O('ftree','rambutan',1),rambutan(),3),('Windmill',O('building','windmill'),mill(),2))):pair(12+a*496,y,484,284,n,o,m,z)
y+=316
S.crop((0,0,1500,y)).convert('RGB').save('preview-list.png')
# scene: codex + claude together
src=open(ROOT+'mix.py').read()
VW,VH=507,234
def gold(i):
    from PIL import ImageStat
    m=ImageStat.Stat(i.convert('RGB')).mean;return Image.merge('RGB',[c.point(lambda v,k=t_/a:min(255,int(v*k))) for c,a,t_ in zip(i.convert('RGB').split(),m,(0xe4,0xa2,0x2c))]).convert('RGBA')
def tex(i):
    q=Image.new('RGBA',(VW,VH))
    for x in range(0,VW,i.width):
        for y in range(0,VH,i.height):q.paste(i,(x,y))
    return q
random.seed(9);S=tex(O('texture','grass'));m=Image.new('L',(VW,VH));md=ImageDraw.Draw(m);u=b=0
for x in range(0,VW,4):
    u=max(-6,min(6,u+random.choice((-2,-1,0,1,2))));b=max(-6,min(6,b+random.choice((-2,-1,0,1,2))));e=max(0,60-x,x-440)
    if e<36:md.rectangle((x,112+u+e,x+3,218+b-e),fill=255)
S.paste(tex(gold(O('texture','dirt'))),(0,0),m);L=[];put=lambda im,an,x,y,w=0:L.append((y,im,an,x,w))
T=(36,89)
put(mill(),(44,127),92,128);put(jackfruit(),T,190,96,26);put(X('fruit_tree','mango','fruiting',72),T,250,86,30);put(rambutan(),T,316,96,30);put(X('fruit_tree','durian','fruiting',72),T,380,86,30);put(X('wild_tree','fruit','v0_sun',72),T,444,98,30);put(jackfruit(),T,494,170,26);put(X('fruit_tree','mango','fruiting',72),T,20,206,30)
M=(12,37)
for k,(im) in enumerate((X('placed','clay_furnace','busy',24),oven(1),X('placed','loom','still',24),press(1),X('placed','preserves_crock','busy',24),still(),hive(1))):put(im,M,168+k*28,136,18)
put(X('animal','cow','walk_side',48),(24,37),200,178,30);put(goat(1),(24,37),262,172,28);put(X('animal','chicken','walk_side',32),(16,29),304,196,16);put(duck(1),(16,29),236,204,18)
P_={i:Image.open(f'/home/user/ecard/pulau-senja/art/npc/{i}/{i}_sprite.png').convert('RGBA').crop((0,0,24,40)) for i in('kai','siti')}
put(P_['kai'],M,152,176,14);put(P_['siti'],M,128,190,14)
g=(16,29)
for im,x,y_ in((X('monster','caves_00_slime','move',32),350,166),(fire('warm'),386,162),(X('monster','volcano_30_golem','move',32),424,168),(crab(),340,206),(spider('gem'),378,204),(X('monster','temple_30_mimic','move',32),416,208),(skel('cold'),452,200)):put(im,g,x,y_,20)
sh=Image.new('RGBA',S.size);sd=ImageDraw.Draw(sh)
for y_,im,an,x,w in L:
    if w:sd.ellipse((x-w//2,y_-3,x+w//2,y_+3),fill=(18,24,58,70))
S.alpha_composite(sh)
for y_,im,an,x,w in sorted(L,key=lambda q:q[0]):
    q=Image.new('RGBA',S.size);q.paste(im,(x-an[0],y_-an[1]));S.alpha_composite(q)
S.resize((VW*3,VH*3),0).convert('RGB').save('preview-scene.png')
