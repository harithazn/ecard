# a sheet of the pieces of room4.py, with example colours: python sheet3.py OUT.png COLS names…
import sys,json,numpy as np;from PIL import Image,ImageDraw
def ramp(h,d=.56,l=.40): b=np.array([int(h[i:i+2],16) for i in (0,2,4)],float);return [np.clip(b*(1+(i-3)/3*d)+np.array([58,18,50])*-(i-3)/3*d if i<3 else b*(1-(i-3)/3*l)+np.array([255,232,160])*(i-3)/3*l,0,255) for i in range(7)]
def col(h,c): R=ramp(h);p=c/23*8.7-1.5;q=min(max(p,0),6);i=min(int(q),5);v=R[i]*(1-q+i)+R[i+1]*(q-i);v=v*(1+min(p,0)*.32);v=v*(1+max(0,p-6)*.06);return np.clip(v,0,255)
def paint(a,cs):
    a=a.copy()
    for m,h in enumerate(cs):
        q=(a[...,0]==m+1)&(a[...,1]==255)&(a[...,2]<24)&(a[...,3]>0)
        for c in range(24): a[q&(a[...,2]==c),:3]=col(h,c)
    return a
if __name__=='__main__':
    out,cols,*ks=sys.argv[1:];cols=int(cols);W,H=150,170;O=Image.new('RGB',(W*cols,H*-(-len(ks)//cols)),(150,130,110));d=ImageDraw.Draw(O);B=['d84838','48a8b8','4c9c6c','8a5cc0','f08838','3c78c8']
    for i,k in enumerate(ks):
        a=np.asarray(Image.open(f'o3/x_{k}.png').convert('RGBA'));j=json.load(open(f'o3/x_{k}.json'));b=B[i%6];im=Image.fromarray(paint(a,['cc8844','a4602c',b,'%02x%02x%02x'%tuple(int(int(b[q:q+2],16)*.76) for q in (0,2,4))]));x=i%cols*W+W//2-int(j['ax']);y=i//cols*H+H-26-j['ay'];O.paste(im,(x,y),im) if 0 else O.paste(im.crop((int(j['ax'])-W//2,j['ay']-140,int(j['ax'])+W//2,j['ay']+24)),(i%cols*W,i//cols*H),im.crop((int(j['ax'])-W//2,j['ay']-140,int(j['ax'])+W//2,j['ay']+24)));d.text((i%cols*W+4,i//cols*H+2),k,(255,255,255))
    O.save(out)
