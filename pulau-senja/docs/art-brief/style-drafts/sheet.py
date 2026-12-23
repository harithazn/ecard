import json,io,base64
from PIL import Image,ImageDraw,ImageFont
R='/tmp/claude-0/s/907762999358/scratchpad/'
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
HV=json.load(open(R+'brief/harvest.json'))
dec=lambda p:Image.open(io.BytesIO(base64.b64decode(p[3].split(',')[1]))).convert('RGBA')
def old(f):return [(o['id'],o['name'],o.get('note',''),dec(o['pics'][0])) for o in HV if o['fam']==f]
def grid(L,cw,ch,cols,z,out,bg=(120,150,100)):
    S=Image.new('RGB',(cw*cols,ch*(-(-len(L)//cols))),bg);d=ImageDraw.Draw(S)
    for n,(i,nm,im) in enumerate(L):
        x,y=n%cols*cw,n//cols*ch;im=im.crop(im.getbbox() or (0,0,1,1));k=min(z,(cw-4)/im.width,(ch-16)/im.height);k=int(k) if k>=1 else k
        im=im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))),0);S.paste(im,(x+(cw-im.width)//2,y+ch-14-im.height),im);d.text((x+2,y+ch-13),i[:cw//6],font=F(10),fill=(255,255,255))
    S.save(out)
