"""Soft gouache look: daylight, wide shadows, matte muted colour, drawn texture, no outlines."""
import os, importlib.util as u
_p = u.spec_from_file_location('inkshaders', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shaders.py')); I = u.module_from_spec(_p); _p.loader.exec_module(I)
NOISE, VS, PRE_VS, SHADOW_FS, QUAD, FXV, BRIGHT, BLUR = I.NOISE, I.VS, I.PRE_VS, I.SHADOW_FS, I.QUAD, I.FXV, I.BRIGHT, I.BLUR
FS = '''#version 430
in vec3 wp;in vec3 wn;in vec3 lp;in vec3 ln;in vec2 vuv;in vec4 vc;in vec4 vt;flat in vec3 ctr;flat in vec3 m0;flat in vec3 m1;flat in vec3 m2;flat in float iid;
layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;layout(location=2) out vec4 o2;
uniform vec3 eye;uniform vec3 L;uniform vec3 keyCol;uniform vec3 RL;uniform vec3 rimCol;uniform vec3 amb;uniform vec3 fogCol;uniform float fogNear;uniform float fogFar;uniform float time;
uniform mat4 SVP;uniform sampler2D smap;uniform float shadowOn;uniform float gobo;uniform float srad;
uniform int mat;uniform vec3 A;uniform vec3 B;uniform vec3 C;uniform float spec;uniform float gloss;uniform float emis;uniform float objid;uniform vec4 q;uniform float texs;uniform float bump;uniform float soft;
''' + NOISE + '''
float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
float shadow(vec3 P,vec3 N){if(shadowOn<.5)return 1.;vec4 s=SVP*vec4(P+N*.014*srad/3.,1);vec3 c=s.xyz/s.w*.5+.5;if(any(lessThan(c,vec3(.004)))||any(greaterThan(c,vec3(.996))))return 1.;
 float a0=ign(gl_FragCoord.xy)*6.283,uv1=.5/srad;float bl=0.,bn=0.;for(int i=0;i<10;i++){float r=sqrt((float(i)+.5)/10.)*.22*uv1,a=a0+float(i)*2.4;float d=texture(smap,c.xy+vec2(cos(a),sin(a))*r).r;if(d<c.z-.0012){bl+=d;bn+=1.;}}
 if(bn<.5)return 1.;float pen=clamp((c.z-bl/bn)*24.*.16,.012,.20)*uv1;float r0=0.;for(int i=0;i<22;i++){float r=sqrt((float(i)+.5)/22.)*pen,a=a0+float(i)*2.39996;r0+=step(c.z-.0012-r*.06,texture(smap,c.xy+vec2(cos(a),sin(a))*r).r);}return r0/22.;}
float fbmw(vec2 p){return fbm2(p);}
// window light with leaves moving outside
float window(vec3 P){vec3 d=P-L*(P.y/max(L.y,.2));vec2 w=d.xz*mat2(.86,.5,-.5,.86);float sway=sin(time*.5)*.05;
 float lv=fbm2(vec2(w.x*.55+sway,w.y*1.9)+3.);float leaf=smoothstep(.44,.62,lv);float bar=smoothstep(.0,.35,abs(fract(w.x*.16+.3)-.5)-.03);return mix(1.,mix(.72,1.,leaf)*mix(.86,1.,bar),gobo);}
vec3 env(vec3 r){ // blurred kitchen: cream ceiling, bright window, warm table below
 vec3 c=mix(vec3(.60,.54,.47),vec3(.88,.88,.82),smoothstep(-.25,.35,r.y));c=mix(c,vec3(.50,.54,.40),smoothstep(.22,.0,abs(r.y-.08))*.6);
 float k=dot(r,normalize(vec3(-.55,.62,.35)));c=mix(c,vec3(1.18,1.14,1.02),smoothstep(.72,.90,k));c=mix(c,c*.62,smoothstep(.25,.75,dot(r,vec3(.7,.1,.5))));return c;}
float H(vec3 p){
 if(mat==2){float cr=q.y;float raw=.13*smoothstep(.36,.0,cell(p*17.))+n3(p*9.)*.35+n3(p*30.)*.10;
  float cc=cell(p*11.+fbm(p*8.)*1.1),c2=cell(p*25.+4.);float fr=(.62-cc)*.62+(.5-c2)*.26+n3(p*5.)*.5+n3(p*46.)*.14;return mix(raw,fr,cr);}
 if(mat==4)return n3(p*24.)*.35+n3(p*60.)*.30-smoothstep(.62,.75,n3(p*32.))*.4;
 if(mat==10)return vc.a>.5?sin(p.x*26.+n3(p*5.)*4.)*.20+n3(p*14.)*.6+n3(p*50.)*.10:n3(vec3(p.x*6.,p.y*34.,p.z*34.))*.5;
 if(mat==14)return n3(p*16.)*.7+n3(p*44.)*.2;
 if(mat==8)return abs(ln.y)>.6?0.:n3(p*vec3(9.,2.,9.))*.35+.25*smoothstep(.25,.0,cell(p*7.));
 if(mat==1)return 0.;
 if(mat==9)return n3(p*20.)*.7+n3(p*52.)*.3;
 return 0.;}
void main(){
 vec3 N=normalize(wn),V=normalize(eye-wp);if(dot(N,V)<0.)N=-N;vec3 Ng=N;vec3 P=lp*texs;
 vec3 base=A*vc.rgb*vt.rgb;float sp=spec,gl=gloss,em=emis,refl=0.,sss=0.,fres=.0;
 if(bump>0.){float e=.007;float h0=H(P);vec3 g=vec3(H(P+vec3(e,0,0))-h0,H(P+vec3(0,e,0))-h0,H(P+vec3(0,0,e))-h0)/e;vec3 nl=normalize(ln);g-=nl*dot(g,nl);nl=normalize(nl-g*bump*.055);vec3 n2_=normalize(vec3(dot(m0,nl),dot(m1,nl),dot(m2,nl)));if(dot(n2_,V)>-.1)N=n2_;if(dot(wn,V)<0.)N=Ng;}
 float big=fbm(P*2.2+ctr*.7),med=n3(P*7.),fine=n3(P*48.);
 if(mat==0){base*=.94+.12*big;}
 else if(mat==1){ // oiled oak: long soft smudges of grain
  vec3 g=P;float s=q.x>.1?h11(floor(g.z*q.x)*7.3+1.):.4;float w=fbm(vec3(g.x*.35,g.z*1.1,s*9.));float gr=n2(vec2(g.x*.55+s*31.,g.z*7.+w*6.));float gr2=n2(vec2(g.x*1.6+9.,g.z*30.+w*16.));float gr3=n2(vec2(g.x*6.,g.z*110.));
  base=mix(A,B,smoothstep(.30,.80,gr)*.62);base=mix(base,B*.82,smoothstep(.58,.86,gr2)*.34);base*=.955+.09*gr3;base=mix(base,A*1.10,smoothstep(.55,.95,w)*.45);if(q.x>.1)base*=.93+.14*s;sp=.10;gl=10.;}
 else if(mat==2){ // chicken, A before, B after; q front, crisp, glaze, axis
  float fr=(q.w>1.5?ln.y*.35+lp.y:lp.x*.55+lp.y*.2)+(fbm(P*3.)-.5)*.9;float m=smoothstep(-.05,.05,q.x*2.6-1.3+fr);float cr=q.y,h=H(P);
  vec3 a=A*(.93+.14*smoothstep(.35,.65,big));a=mix(a,a*vec3(1.02,.84,.76),smoothstep(.50,.70,med)*.45);a*=.95+.10*fine;a=mix(a,a*vec3(.90,.78,.70),smoothstep(.30,.10,cell(P*17.))*.35);
  float cc=cell(P*11.+fbm(P*8.)*1.1);vec3 b=B*(.80+.40*smoothstep(.3,.7,big));b=mix(b,b*vec3(.46,.36,.32),smoothstep(.50,.74,fbm(P*3.4+4.))*cr*.85);b=mix(b,b*vec3(1.42,1.40,1.20),smoothstep(.42,.12,cc)*cr*.62);b=mix(b,b*.55,smoothstep(.62,.86,cc)*cr*.65);b*=.90+.20*n3(P*60.);
  base=mix(a,b,m)*vc.rgb;float gz=q.z*mix(.25,1.,m);sp=mix(.16,.95,gz);gl=mix(14.,34.,gz);fres=gz*.55;sss=.30;
  if(vc.a>1.5){float ds=vuv.x,db=vuv.y;float fi=n3(lp*vec3(8.,40.,11.)+n3(lp*8.)*2.2),f2=n3(lp*vec3(14.,90.,20.)+3.);base=mix(vec3(.93,.83,.70),vec3(.80,.64,.50),smoothstep(.42,.66,fi)*.85);base=mix(base,vec3(.97,.90,.80),smoothstep(.60,.80,f2)*.5);base=mix(base,vec3(.84,.60,.48),smoothstep(.15,.02,db)*.6);
   base=mix(base,vec3(.93,.88,.79),smoothstep(.012,.0,db));base=mix(base,vec3(.50,.24,.19),smoothstep(-.022,-.034,db));base=mix(base,vec3(.90,.74,.50),smoothstep(.060,.045,ds));base=mix(base,B*.8,smoothstep(.036,.024,ds));sp=.35;gl=26.;fres=.12;sss=.5;}
  if(vc.a<.5){base=mix(vec3(.90,.85,.75),vec3(.76,.64,.52),smoothstep(.45,.75,med));fres=0.;sp=.2;}}
 else if(mat==3){refl=q.x>.5?.55:.72;sp=.5;gl=40.;base*=.96+.07*n3(P*6.);if(q.x>.5){vec3 j=vec3(n3(P*9.),n3(P*9.+9.),n3(P*9.+4.))-.5;N=normalize(N+j*.12);}}
 else if(mat==4){float s1=n3(P*34.),s2=n3(P*70.+3.);base*=.86+.28*n3(P*9.);base=mix(base,base*.52,smoothstep(.62,.70,s1));base=mix(base,base*1.38,smoothstep(.66,.76,s2));}
 else if(mat==5){base*=.95+.09*h11(vt.w*91.);base=mix(base,base*vec3(.98,.90,.74),smoothstep(.2,.9,abs(lp.x))*.55);sss=.28;sp=.30;gl=20.;}
 else if(mat==6){ // liquids: body colour, soft sky reflection, and bits
  vec2 w=wp.xz*q.x;float a=n2(w*3.+time*q.y)-.5,b=n2(w*3.+40.-time*q.y)-.5;N=normalize(N+vec3(a,0,b)*q.z*.45);float f=pow(1.-max(dot(N,V),0.),3.);base=mix(A,B,clamp(f*.9+(big-.5)*1.6*q.z+.25*(a+.5),0.,1.));refl=0.;fres=clamp(spec*2.4,.08,.75);sp=spec*2.2;gl=90.;sss=.45;
  if(q.w<-.5){ // golden eyes of fat, and a darker deep
   base=mix(base,A*vec3(.86,.80,.66),smoothstep(.35,.75,fbm2(w*1.1+vec2(time*.05,0.)))*.5);for(int k=0;k<3;k++){float sc=3.2+2.9*float(k);vec2 g=w*sc+vec2(time*.10*float(k-1),float(k)*7.3);vec2 id=floor(g);vec2 f=fract(g)-.5-(vec2(h21(id),h21(id+9.))-.5)*.5;float rr=.10+.16*h21(id+21.);float dd=length(f);float on=step(.45,h21(id+33.));
    base=mix(base,vec3(.93,.72,.30),smoothstep(rr,rr-.05,dd)*on*.55);base=mix(base,vec3(.99,.90,.60),smoothstep(.035,.0,abs(dd-rr+.02))*on*.6);}}
  if(q.w>.5){vec2 c=lp.xz;float r=length(c),an=atan(c.y,c.x)+2.2/(.45+r)-time*2.6;vec2 u=vec2(cos(an),sin(an))*r;float sw=sin(atan(c.y,c.x)*2.+r*q.w*5.-time*5.);base=mix(base,C,smoothstep(.15,.9,sw*.5+n2(u*6.)*.7)*.38);
   float bt=cell(vec3(u*17.,1.));float id=n2(u*17.);base=mix(base,mix(vec3(.50,.05,.02),vec3(.93,.60,.20),step(.55,id)),smoothstep(.20,.15,bt)*.75);float sd=cell(vec3(u*26.,5.));base=mix(base,vec3(.95,.82,.52),smoothstep(.13,.10,sd)*step(.60,n2(u*9.+7.)));N=normalize(N+vec3(n2(u*30.)-.5,0,n2(u*30.+9.)-.5)*.35);}}
 else if(mat==7){float mid=smoothstep(.07,.02,abs(vuv.y));float v=abs(fract(vuv.x*q.x+abs(vuv.y)*q.y)-.5);base=mix(A,B,smoothstep(.25,.8,big+.25*vuv.y));base*=mix(1.,.90+.16*smoothstep(.0,.5,v),1.);base=mix(base,C,mid*.8);sp=.22;gl=16.;sss=.6;}
 else if(mat==8){
  if(abs(ln.y)>.6){float r=length(lp.xz),a=atan(lp.z,lp.x);base=mix(vec3(.86,.90,.68),vec3(.70,.80,.47),smoothstep(.45,.88,r));base*=.95+.10*n3(lp*vec3(30.,1.,30.));float core=smoothstep(.62,.50,r+.1*cos(a*3.));base=mix(base,vec3(.90,.92,.74),core*.8);
   float k=a*15./6.2832;float sd=length(vec2((fract(k)-.5)*r*.42,(r-.40)*.62));base=mix(base,vec3(.95,.92,.76),smoothstep(.085,.05,sd));base=mix(base,vec3(.66,.72,.44),smoothstep(.035,.0,abs(sd-.078))*.7);base=mix(base,vec3(.24,.42,.22),smoothstep(.91,.945,r));sp=.35;gl=30.;sss=.6;fres=.10;}
  else{float a=atan(lp.z,lp.x);base=mix(vec3(.17,.35,.18),vec3(.40,.55,.27),smoothstep(.45,.75,n2(vec2(a*5.,lp.y*1.2)))*.8);sp=.3;gl=24.;}}
 else if(mat==9){base=mix(A,B,smoothstep(.35,.65,n3(P*13.)))*vc.rgb;base=mix(base,C,smoothstep(.62,.75,n3(P*26.))*.7);sp=.3;}
 else if(mat==10){if(vc.a>.5){base=mix(A,B,smoothstep(.3,.7,big));base=mix(base,base*.68,smoothstep(.75,1.,sin(P.x*26.+n3(P*5.)*4.))*.7);base*=.93+.14*fine;}
  else{float r=length(lp.yz);base=mix(vec3(.95,.84,.48),vec3(.90,.74,.34),smoothstep(.35,.65,n3(P*9.)));float fi=n3(vec3(P.x*3.,P.y*34.,P.z*34.));base=mix(base,vec3(.80,.60,.24),smoothstep(.62,.80,fi)*.6);sp=.35;gl=24.;sss=.5;}}
 else if(mat==11){base=mix(A,B,smoothstep(.35,.7,big))*vc.rgb;sp=.75*step(.99,vc.g)+.15;gl=46.;fres=.28;}
 else if(mat==12){ // enamel: q.w=1 plate (cream, two green lines), else body A, inside B, rim C. lp-space radius/height
  float r=length(lp.xz);if(q.w>.5){base=A;base=mix(base,B,smoothstep(.016,.008,abs(r-q.x))+smoothstep(.009,.004,abs(r-q.y)));}
  else{float inside=step(0.,-dot(normalize(ln.xz+1e-5),normalize(lp.xz+1e-5)))*step(r,q.x)+step(.7,ln.y)*step(r,q.x*.8);base=mix(A,B,clamp(inside,0.,1.));base=mix(base,C,smoothstep(q.y-.006,q.y+.006,lp.y));}
  base*=.97+.05*big;sp=.50;gl=38.;fres=.32;}
 else if(mat==13){vec2 s=I_songket(vuv*q.x);float bd=abs(vuv.y-.5)*2.;float m=s.x;if(bd>.74)m=I_rebung(vec2(vuv.x*q.x*6.,(bd-.74)*4.4));m=max(m,smoothstep(.012,.006,abs(bd-.72)));float th=.92+.10*step(.5,fract(vuv.x*q.x*70.))+.05*step(.5,fract(vuv.y*120.));base=mix(A,B,m*.85)*th*(.93+.12*big);sp=.05;}
 else if(mat==14){base=mix(A,B,smoothstep(.3,.7,big))*vc.rgb;base=mix(base,C,smoothstep(.60,.78,n3(P*11.))*.7);base*=.95+.10*fine;sp=max(sp,.28)*step(.001,spec);}
 else if(mat==15){ // glazed tile, running bond, q.x tiles/unit
  vec2 u=vuv*vec2(1.,2.)*q.x;float row=floor(u.y);u.x+=.5*mod(row,2.);vec2 f=fract(u);vec2 id=floor(u);float e=min(min(f.x,1.-f.x)*2.,min(f.y,1.-f.y));float g=smoothstep(.02,.05,e);base=A*(.90+.20*h21(id+3.))*(.95+.10*big);base=mix(B,base,g);float bev=smoothstep(.16,.05,e)*g;base*=1.+bev*(f.y>.5?.14:-.14);sp=.25*g;gl=14.;}
 else if(mat==16){float e=vuv.x;base=mix(C,mix(B,A,smoothstep(.45,.95,e)),smoothstep(.1,.5,e));float v=abs(fract(vuv.y*9.+n2(vuv*8.)*.5)-.5);base=mix(base,base*1.18,smoothstep(.12,.02,v)*(1.-e*.6));sss=.7;sp=.22;gl=16.;}
 else if(mat==17){refl=.62;sp=.5;gl=44.;base*=.97+.05*n2(vec2(vuv.x*3.,vuv.y*90.));base=mix(base,base*1.22,smoothstep(.135,.115,vuv.y));base=mix(base,base*.72,smoothstep(.006,.0,abs(vuv.y-.125)));}
 else if(mat==19){ // cooked/blended pulp
  base=mix(A,B,smoothstep(.3,.7,n3(P*12.)));base=mix(base,C,smoothstep(.62,.72,n3(P*30.)));sp=.5;gl=30.;fres=.15;}
 // ---------- light
 float win=window(wp);float sh=shadow(wp,Ng)*win;float ndl=dot(N,L);float wrap=mix(.12,.42,sss);float d=clamp((ndl+wrap)/(1.+wrap),0.,1.);d=d*d*(3.-2.*d)*.35+d*.65;
 vec3 sky=mix(amb*vec3(1.10,.86,.70),amb*vec3(1.02,1.02,1.0),N.y*.5+.5);float fill=.16*clamp(dot(N,normalize(vec3(.5,.25,.85))),0.,1.);
 vec3 shd=mix(vec3(1.),vec3(1.05,.93,.85),sss);vec3 li=sky*(1.+fill)+keyCol*d*sh;vec3 c=base*li*shd;c+=base*base*vec3(.20,.09,.04)*sss*(1.-d*sh)*1.2;
 vec3 R=reflect(-V,N);float nv=max(dot(N,V),0.);float fre=pow(1.-nv,4.);
 if(refl>0.){vec3 e=env(R);c=mix(c,e*base*1.28*mix(.70,1.,sh),refl);c+=e*.10*fre;}
 if(fres>0.){c=mix(c,env(R)*mix(.62,1.,sh),clamp(fres*(.10+.90*fre),0.,1.));}
 vec3 Hh=normalize(L+V);float s=pow(max(dot(N,Hh),0.),gl);c+=keyCol*s*sh*sp*1.05;
 float rim=pow(1.-max(dot(Ng,V),0.),3.)*clamp(dot(Ng,RL)+.35,0.,1.);c+=rimCol*rim*(.25+base*.5)*.75;
 if(mat==18){float e1=1.-max(dot(Ng,V),0.);vec3 sd=normalize(cross(V,vec3(0.,1.,0.)));float x=dot(Ng,sd),fl=vuv.x*9.-time*5.;float w1=n2(vec2(fl,3.))-.5;c=mix(B,A,smoothstep(.05,.85,e1+w1*.25));float h=smoothstep(.20,.06,abs(x+.36+w1*.3))*smoothstep(.15,.5,n2(vec2(fl*1.1,11.)));h=max(h,.6*smoothstep(.12,.03,abs(x-.55+w1*.2)));c=mix(c,vec3(1.,.98,.92),h*.75);c*=.72+.28*sh;em=.2;}
 c=mix(c,A,em*step(mat,17));float z=length(eye-wp);c=mix(c,fogCol,smoothstep(fogNear,fogFar,z));
 // drawn grain, fixed to the surface
 float gr=n3(wp*vec3(34.,34.,34.)+ctr)*.5+n3(wp*vec3(9.,26.,9.))*.5;c*=1.+.055*(gr-.5);
 o0=vec4(c,em);o1=vec4(N,objid);o2=vec4(z,1,0,1);}
'''.replace('I_songket', 'songket').replace('I_rebung', 'rebung').replace("// window light", '''float flower(vec2 p,float k){float a=atan(p.y,p.x),r=length(p);return r-(.26+.13*cos(a*k));}
vec2 songket(vec2 u){vec2 g=u*6.;vec2 c=fract(g)-.5;float d=abs(c.x)+abs(c.y);float f=flower(c*1.15,8.);float m=smoothstep(.02,-.02,f)-smoothstep(.02,-.02,length(c)-.07);m=max(m,smoothstep(.03,.0,abs(d-.5)-.022));return vec2(m,0);}
float rebung(vec2 u){float x=abs(fract(u.x)-.5)*2.;float y=u.y;float t=1.-x;float m=step(0.,y)*step(y,t);float i=step(.16,y)*step(y+.28,t);return m-i;}
// window light''')
# soft ambient occlusion, blurred in the second pass
INK = '''#version 430
in vec2 uv;out vec4 o;uniform sampler2D g0;uniform sampler2D g1;uniform sampler2D g2;uniform float scl;uniform float ao;
''' + NOISE + '''
void main(){ivec2 sz=textureSize(g0,0);ivec2 p=ivec2(gl_FragCoord.xy);vec4 c=texelFetch(g0,p,0);vec4 d=texelFetch(g2,p,0);vec3 n=texelFetch(g1,p,0).xyz;float oc=0.;
 float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.283;
 for(int k=0;k<20;k++){float an=j+float(k)*2.4;float r=sqrt((float(k)+.5)/20.)*ao*2.1/d.x*float(sz.y);ivec2 s=clamp(p+ivec2(vec2(cos(an),sin(an))*r),ivec2(0),sz-1);float df=d.x-texelFetch(g2,s,0).x;oc+=smoothstep(.01,.10,df)*smoothstep(1.1,.25,df);}
 oc/=20.;float a=1.-.62*smoothstep(.12,.85,oc)*(1.-c.a);o=vec4(c.rgb*mix(vec3(.84,.70,.60),vec3(1.),a)*mix(a,1.,.35),d.x);}
'''
DOF = I.DOF.replace('k*=1.+2.*smoothstep(.8,1.1,max(b.r,b.g));', '')
FXF = '''#version 430
in vec2 u;flat in vec4 b1;flat in vec4 b2;in float z;in vec2 su;out vec4 o;uniform sampler2D dep;uniform float time;uniform vec3 keyCol;
''' + NOISE + '''
void main(){int k=int(b1.x+.5);if(k>7)k-=8;float sd=b1.w;float r=length(u);float dz=texture(dep,su).a-z;float soft=smoothstep(0.,.35,dz);if(dz<0.)discard;vec3 c=b2.rgb;float a=b2.a;
 if(k==1){vec2 q=u;float n=fbm2(vec2(q.x*1.6+sd*7.,q.y*.55-time*.35+sd*3.));float m=fbm2(vec2(q.x*2.8+n*1.6+sd*5.,q.y*.8-time*.5));float d=smoothstep(1.,.25,r);float al=d*smoothstep(.34,.74,m)*a*soft*.62;o=vec4(c*al,al);}
 else if(k==2){vec2 q=vec2(u.x,u.y*.5+.5);float wob=(n2(vec2(q.y*2.-time*3.+sd*10.,sd*31.))-.5)*.5*q.y;float w=.55*pow(max(1.-q.y,0.),.7);float f=1.-abs(q.x+wob)/max(w,.01);float al=smoothstep(0.,.5,f)*smoothstep(.0,.12,q.y)*a;vec3 cc=mix(vec3(.16,.36,.86),vec3(.55,.80,1.),smoothstep(.2,.9,f-q.y*.4));cc=mix(cc,vec3(1.,.62,.26),smoothstep(.55,.95,q.y)*.7);o=vec4(cc*al*.9,al*.55);}
 else if(k==3){float e=smoothstep(1.,.90,r);float rimv=smoothstep(.55,.98,r)*e;vec2 h=u-vec2(-.34,.40);float hi=smoothstep(.30,.08,length(h*vec2(1.,1.5)));float cr=smoothstep(.16,.0,abs(r-.74))*smoothstep(.2,.9,dot(normalize(u+1e-4),vec2(.6,-.75)));vec3 cc=mix(c,c*.62,rimv*.8);cc=mix(cc,vec3(1.,.98,.90),clamp(hi*.95+cr*.55,0.,1.));float al=clamp(e*.16+rimv*.55+hi+cr*.5,0.,1.)*a;o=vec4(cc*al,al);}
 else discard;}
'''
FINAL = '''#version 430
in vec2 uv;out vec4 o;uniform sampler2D t;uniform sampler2D b1;uniform sampler2D b2;uniform float bloom;uniform float sat;uniform float fade;uniform float vig;uniform vec3 gain;uniform float frame;
''' + NOISE + '''
void main(){vec3 c=texture(t,uv).rgb;c+=(texture(b1,uv).rgb*.5+texture(b2,uv).rgb*.5)*bloom*.22;c*=gain;float g=dot(c,vec3(.3,.58,.12));c=mix(vec3(g),c,sat);
 c=c/(1.+max(vec3(0),c-.80)*.85);c=mix(c,c*c*(3.-2.*c),.20);c=mix(c,vec3(.97,.93,.84)*max(c.r,max(c.g,c.b)),.035)+vec3(.012,.010,.008);
 vec2 q=(uv-.5)*vec2(.85,1.);c*=1.-smoothstep(.42,.85,length(q))*vig*.42;float pa=n2(uv*vec2(540.,960.))*.5+n2(uv*vec2(210.,373.)+9.)*.5;c*=.978+.038*pa;c+=(h21(uv*vec2(1080.,1920.)+frame)-.5)*.010;o=vec4(c*fade,1);}
'''
