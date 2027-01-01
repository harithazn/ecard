"""v2 daylight look plus the materials these four dishes need."""
import os, importlib.util as u
_p = u.spec_from_file_location('v2shaders', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v2', 'shaders.py')); D = u.module_from_spec(_p); _p.loader.exec_module(D)
globals().update({k: getattr(D, k) for k in ('NOISE', 'VS', 'PRE_VS', 'SHADOW_FS', 'QUAD', 'FXV', 'BRIGHT', 'BLUR', 'INK', 'DOF', 'FXF', 'FINAL')})
HX = ''' if(mat==23){float hs=0.;for(int k=0;k<2;k++){float sc=5.+6.*float(k);hs+=smoothstep(.36*q.x,.18*q.x,cell(p*sc+float(k)*5.));}return -hs*2.4*step(.01,q.x);}
 if(mat==25){float r=length(p.xz),a=atan(p.z,p.x);float d=0.;for(int k=0;k<3;k++){float rr=.0+.30*float(k);float n=k==0?1.:6.*float(k);float an=(fract(a*n/6.2832+.25*float(k))-.5)*6.2832/n;d=max(d,smoothstep(.045,.02,length(vec2(an*max(rr,.01),r-rr))));}return -d*1.6+.5*smoothstep(.02,.0,abs(r-.86))+n3(p*26.)*.22;}
 if(mat==26)return (.6-cell(p*9.+fbm(p*6.)*1.3))*.8+n3(p*24.)*.35+n3(p*5.)*.5;
 if(mat==27)return .9*abs(sin(vuv.x*q.x*3.1416))+n3(p*22.)*.15;
 if(mat==28)return n3(p*13.)*.9+n3(p*40.)*.5;
 if(mat==29)return abs(n3(vec3(p.x*5.,atan(p.y,p.z)*3.,1.))-.5)*3.4+n3(p*20.)*.3;
 if(mat==21)return n3(p*9.)*.35+n3(p*30.)*.12;
 return 0.;}
void main(){'''
BX = ''' else if(mat==20){ // two liquids being stirred into one. q.x mixed, q.y turn, q.z ripple, q.w scale
  vec2 w=lp.xz*max(q.w,.2);float r=length(w),an=atan(w.y,w.x)+q.y*time*(.55+.5/(.35+r))+2.4*r;vec2 u=vec2(cos(an),sin(an))*r;float f=n2(u*2.6+3.)*.62+n2(u*6.5+w*1.2)*.38;float m=smoothstep(.40-.02,.60+.02,f+(.5-vc.a)*0.);vec3 two=mix(A,B,m);base=mix(two,C,smoothstep(.0,1.,q.x));
  float a=n2(wp.xz*3.+time*.5)-.5,b=n2(wp.xz*3.+40.-time*.5)-.5;N=normalize(N+vec3(a,0,b)*q.z*.45);float rg=sin(an*1.+r*15.)*.5+.5;base*=1.-.10*(1.-q.x*.6)*rg;fres=clamp(spec*2.4,.08,.7);sp=spec*2.2;gl=80.;sss=.35;}
 else if(mat==21){ // kek batik: biscuits lying every way inside chocolate. A chocolate, B biscuit
  vec3 g=P*2.6;vec3 ic=floor(g);float best=9.;float idb=0.;vec3 bd=vec3(0);for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){vec3 o=ic+vec3(x,y,z);vec3 h=h33(o+q.x);vec3 c=o+.5+(h-.5)*.55;vec3 nn=normalize(vec3(h.y-.5,1.15*(h.z-.25)+.25,h.x-.5)+1e-3);vec3 dd=g-c;float pl=abs(dot(dd,nn));float rd=length(dd-nn*dot(dd,nn));float ang=atan(dot(dd,cross(nn,vec3(.3,.2,1.))),dot(dd,vec3(1.,.1,.2)));float d=max((pl-.155)*3.2,rd-.66-.10*sin(ang*3.+h.x*9.)-.05*n3(g*5.));if(d<best){best=d;idb=h.x;bd=dd;}}
  vec3 ch=A*(.86+.26*big)*(.94+.12*fine);float cr=n3(g*13.);vec3 bi=B*(.84+.20*idb)*(.88+.22*cr);bi=mix(bi,bi*.72,smoothstep(.62,.75,n3(g*22.)));bi=mix(bi,B*.66,smoothstep(-.07,-.01,best));base=mix(bi,ch,smoothstep(-.015,.015,best));if(ln.y>.7||q.y>.5){base=mix(base,ch,.86*step(q.y,1.5));sp=.45;gl=26.;fres=.16;}else{sp=.16+.30*step(0.,best);gl=22.;}}
 else if(mat==22){ // sugar to caramel. q.x 0..1
  float n=fbm2(lp.xz*2.2+2.)*.7+n2(lp.xz*9.)*.3;float m=smoothstep(-.06,.06,q.x*1.55-.25-n);vec3 am=mix(vec3(.93,.74,.36),mix(vec3(.80,.43,.10),vec3(.55,.22,.05),smoothstep(.62,1.,q.x)),smoothstep(.25,.72,q.x+.25*(big-.5)));vec3 su=vec3(.97,.95,.90)*(.86+.22*n3(P*60.));base=mix(su,am,m);float a=n2(wp.xz*3.+time*.5)-.5,b=n2(wp.xz*3.+40.-time*.5)-.5;N=normalize(N+(m>.5?vec3(a,0,b)*.10:(h33(floor(P*50.))-.5)*.5));sp=mix(.10,.75,m);gl=80.;fres=.6*m;sss=.5;}
 else if(mat==23){ // custard; holes when q.x>0
  base=A*(.97+.06*big);float hs=0.;for(int k=0;k<2;k++){float sc=5.+6.*float(k);hs=max(hs,smoothstep(.34*q.x,.20*q.x,cell(P*sc+float(k)*5.)));}base=mix(base,A*vec3(.66,.50,.34),hs*step(.01,q.x));base=mix(base,B,smoothstep(q.y-.03,q.y+.05,lp.y+.05*(med-.5)));sp=.5*(1.-hs);gl=40.;fres=.26*(1.-hs);sss=.55;}
 else if(mat==24){float cr=abs(n3(P*5.)-.5);base=mix(vec3(.56,.76,.84),vec3(.90,.97,1.),smoothstep(.09,.0,cr)*.75+.35*smoothstep(.45,.75,big)+.35*pow(1.-max(dot(N,V),0.),2.));refl=0.;fres=.75;sp=1.1;gl=70.;sss=.5;}
 else if(mat==25){float r=length(lp.xz);base=mix(A,B,smoothstep(.55,1.02,r)*.7+.25*smoothstep(.5,.7,med));float a=atan(lp.z,lp.x);for(int k=0;k<3;k++){float rr=.30*float(k);float n=k==0?1.:6.*float(k);float an=(fract(a*n/6.2832+.25*float(k))-.5)*6.2832/n;base=mix(base,B*.55,smoothstep(.04,.022,length(vec2(an*max(rr,.01),r-rr)))*step(.7,abs(ln.y)));}if(vc.a<.5)base=A*(.96+.16*n3(P*40.));base=mix(base,C,q.x*smoothstep(-.1,.1,q.x*1.3-.15-n3(P*3.)));sp=mix(.06,.5,q.x);fres=.2*q.x;}
 else if(mat==26){ // fritter. A batter, B golden, q.x cooked, q.y cut face
  float cc=cell(P*9.+fbm(P*6.)*1.3);float r=length(lp.xz);vec3 b=mix(B*1.16,B*.74,smoothstep(.25,.75,n3(P*6.)));b=mix(b,B*vec3(.50,.40,.32),smoothstep(.58,.9,r+.25*(med-.5))*.75);b=mix(b,B*1.35,smoothstep(.30,.10,cc)*.6);float k=smoothstep(-.12,.12,q.x*1.5-.25-fbm(P*3.)*.6);base=mix(A,b,k);float gr=cell(P*5.5+9.);base=mix(base,mix(vec3(.45,.62,.25),vec3(.36,.42,.16),k),smoothstep(.20,.14,gr)*.9);sp=.22+.35*(1.-k);gl=26.;fres=.10;sss=.3;
  if(vc.a<.5){float h1=cell(P*13.);base=mix(vec3(.96,.88,.66),vec3(.84,.70,.42),smoothstep(.30,.10,h1)*q.y+.25*med);base=mix(base,vec3(.50,.64,.28),smoothstep(.20,.15,gr));sp=.1;}}
 else if(mat==27){float s=abs(sin(vuv.x*q.x*3.1416));base=mix(A,B,smoothstep(.55,.15,s)*.85);base=mix(base,C,smoothstep(.90,.97,vuv.x));base*=.95+.10*med;sp=.55;gl=34.;fres=.25;sss=.55;}
 else if(mat==28){base=mix(A,B,smoothstep(.3,.7,n3(P*12.)))*(.95+.10*n3(P*60.));sp=.02;}
 else if(mat==29){float w=abs(n3(vec3(lp.x*5.,atan(lp.y,lp.z)*3.,1.))-.5);base=mix(A,B,smoothstep(.0,.2,w));sp=.55;gl=30.;fres=.18;}
 // ---------- light'''
FS = D.FS
i = FS.index(' return 0.;}\nvoid main(){'); FS = FS[:i]+HX+FS[i+len(' return 0.;}\nvoid main(){'):]
assert ' // ---------- light' in FS; FS = FS.replace(' // ---------- light', BX, 1).replace('step(mat,17)', '(mat<18?1.:0.)')
