# the turning sails of the windmill, every step drawn anew so the dots stay square
import numpy as np
hx=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)],float)
def sails(n=36,R=41):
    F=[]
    for f in range(n):
        th=f*np.pi/n;y,x=np.mgrid[-R:R+1,-R:R+1].astype(float);o=np.zeros((2*R+1,2*R+1,4))
        for a in range(4):
            t=th+a*np.pi/2;r=x*np.cos(t)+y*np.sin(t);s=-x*np.sin(t)+y*np.cos(t);red=a%2==0
            C=[hx(c) for c in (('d83c30','b02a2c','f4644c') if red else ('fff2d8','e4ccb4','ffffff'))]
            cl=(r>9)&(r<38)&(s>.5)&(s<12);lit=(np.sin(t+.6)<0);k=((r-9)//5.8).astype(int)%2;col=np.where((k==0)[...,None],C[2 if lit else 0],C[0 if lit else 1])
            gr=cl&((np.abs(s-11.4)<.62)|(np.abs((r-9.5)%7.1)<.75)|(np.abs(s-6)<.4)|(r>37));col=np.where(gr[...,None],hx('8c5430') if not lit else hx('b07040'),col)
            o[cl,:3]=col[cl];o[cl,3]=255;bm=(r>0)&(r<40)&(np.abs(s)<1.15);o[bm,:3]=np.where((s<0)[...,None],hx('c88a50'),hx('8c5430'))[bm];o[bm,3]=255
        h=x*x+y*y;o[h<22]=[*hx('8c5430'),255];o[h<13]=[*hx('f0b838'),255];o[(h<5)&(x+y<0)]=[*hx('ffe890'),255]
        m=o[...,3]>0;p=np.pad(m,1);E=m&~(p[2:,1:-1]&p[:-2,1:-1]&p[1:-1,2:]&p[1:-1,:-2]);o[...,:3]=np.where(E[...,None],o[...,:3]*.50+np.array([40,12,34])*.42,o[...,:3]);F.append(np.repeat(np.repeat(np.pad(o,((0,1),(0,1),(0,0))),2,0),2,1).astype('uint8'))
    w=F[0].shape[1];c=12;rows=[np.concatenate(F[i:i+c],1) for i in range(0,n,c)];return np.concatenate(rows,0),w
if __name__=='__main__':
    from PIL import Image;a,w=sails();print(a.shape,w);b=Image.new('RGB',(a.shape[1]//2,a.shape[0]//2),(120,190,230));q=Image.fromarray(a).resize(b.size,0);b.paste(q,(0,0),q);b.save('ch/sail.png')
