import time,sys,numpy as np
from engine import *; from assets import *; from PIL import Image
t=time.time(); r=Renderer(ss=1.0); print('init',time.time()-t)
s=Scene(); s.eye=V(0,2.6,5.2); s.tgt=V(0,.35,0); s.fov=32; s.aper=0; s.srad=3.2
W=dict(mat=1,A=hexc('#7a3a22'),B=hexc('#4a1f1c'),q=(1.6,0,0,0),hatch=0)
s.add(plane(30,30),T(0,-.3,0),**W); s.add(board(),T(0,-.15,0),mat=1,A=hexc('#c98544'),B=hexc('#9a5428'),q=(0,0,0,0),hatch=0,spec=.3)
CH=dict(mat=2,A=hexc('#f0c2a0'),B=hexc('#b5501a'),bump=1.)
s.add(leg(),T(-.2,.33,.8)@R('y',.3)@Sc(.9),q=(1,1,1,1),**CH)
s.add(cleaver(),T(1.3,1.9,-.5)@R('y',.4)@Sc(.8),mat=17,A=(.62,.60,.62),B=hexc('#f0b040')); s.add(cleaver_handle(),T(1.3,1.9,-.5)@R('y',.4)@Sc(.8),A=hexc('#6b2a1a'))
for k in range(6): s.add(leg_piece(k),T(-.2+k*.06,.3,-.5)@Sc(.7),q=(1,1,.6,1),**CH)
s.add(leg(),T(-.8,1.7,-.8)@Sc(.5),q=(0,0,0,1),**CH)
t=time.time(); im=r.frame(s); print('f',time.time()-t); t=time.time(); im=r.frame(s); print('f2',time.time()-t)
Image.fromarray(im).save(sys.argv[1])
