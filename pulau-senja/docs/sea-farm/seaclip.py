import sys,numpy as np;from seash import *
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.+1/32.;BB=np.tile(B,(H//4+1,W//4+1))[:H,:W]
F=15;D=10.;T=20.;a,b=int(sys.argv[1]),int(sys.argv[2])
for f in range(a,b):
    t=f/F;k=np.clip((t-D+.7)/1.4,0,1);k=min(k,np.clip((T-t)/.5,0,1)) if t>D+2 else k
    im=frame(t,0) if k<=0 else frame(t,1) if k>=1 else np.where((BB<k)[...,None],frame(t,1),frame(t,0))
    im.tofile(f'sea/f{f:04d}.raw')
