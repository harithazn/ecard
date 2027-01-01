"""GLSL for the ink-and-paint look: banded light, feathered ink shadow, hard rim, drawn outlines."""
NOISE = '''
float h11(float p){p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);}
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
vec3 h33(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}
float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h11(i),h11(i+1.),f);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),
            mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){return n3(p)*.5+n3(p*2.03+7.)*.27+n3(p*4.1+3.)*.15+n3(p*8.2)*.08;}
float fbm2(vec2 p){return n2(p)*.5+n2(p*2.03+7.)*.27+n2(p*4.1+3.)*.15+n2(p*8.2)*.08;}
float cell(vec3 p){vec3 i=floor(p),f=fract(p);float d=9.;for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){vec3 g=vec3(x,y,z);vec3 r=g+h33(i+g)-f;d=min(d,dot(r,r));}return sqrt(d);}
'''
VS = '''#version 430
in vec3 p;in vec3 n;in vec2 uv;in vec4 col;
in vec4 i0;in vec4 i1;in vec4 i2;in vec4 tint;
uniform mat4 VP;invariant gl_Position;
out vec3 wp;out vec3 wn;out vec3 lp;out vec3 ln;out vec2 vuv;out vec4 vc;out vec4 vt;flat out vec3 ctr;flat out vec3 m0;flat out vec3 m1;flat out vec3 m2;flat out float iid;
void main(){vec4 q=vec4(p,1);wp=vec3(dot(i0,q),dot(i1,q),dot(i2,q));
 m0=cross(i1.xyz,i2.xyz);m1=cross(i2.xyz,i0.xyz);m2=cross(i0.xyz,i1.xyz);
 wn=vec3(dot(m0,n),dot(m1,n),dot(m2,n));lp=p;ln=n;vuv=uv;vc=col;vt=tint;ctr=vec3(i0.w,i1.w,i2.w);iid=float(gl_InstanceID%61);
 gl_Position=VP*vec4(wp,1);}
'''
PRE_VS = '#version 430\nin vec3 p;in vec4 i0;in vec4 i1;in vec4 i2;uniform mat4 VP;invariant gl_Position;void main(){vec4 q=vec4(p,1);vec3 wp=vec3(dot(i0,q),dot(i1,q),dot(i2,q));gl_Position=VP*vec4(wp,1);}'
SHADOW_FS = '#version 430\nvoid main(){}'
FS = '''#version 430
in vec3 wp;in vec3 wn;in vec3 lp;in vec3 ln;in vec2 vuv;in vec4 vc;in vec4 vt;flat in vec3 ctr;flat in vec3 m0;flat in vec3 m1;flat in vec3 m2;flat in float iid;
layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;layout(location=2) out vec4 o2;
uniform vec3 eye;uniform vec3 L;uniform vec3 keyCol;uniform vec3 RL;uniform vec3 rimCol;uniform vec3 amb;uniform vec3 inkCol;
uniform vec3 fogCol;uniform float fogNear;uniform float fogFar;uniform float time;
uniform mat4 SVP;uniform sampler2D smap;uniform float shadowOn;
uniform int mat;uniform vec3 A;uniform vec3 B;uniform vec3 C;
uniform float spec;uniform float gloss;uniform float rim;uniform float ink;uniform float emis;uniform float line;uniform float objid;
uniform vec4 q;uniform float hatch;uniform float texs;uniform float bump;uniform float gate;
''' + NOISE + '''
float shadow(vec3 P,vec3 N){if(shadowOn<.5)return 1.;vec4 s=SVP*vec4(P+N*.012,1);vec3 c=s.xyz/s.w*.5+.5;
 if(any(lessThan(c,vec3(0)))||any(greaterThan(c,vec3(1))))return 1.;float r=0.;vec2 px=1./vec2(textureSize(smap,0));
 for(int i=0;i<4;i++){vec2 o=vec2(float(i&1)-.5,float(i>>1)-.5)*1.6;r+=step(c.z-.0016,texture(smap,c.xy+o*px).r);}return r*.25;}
vec3 env(vec3 r,float w){ // painted reflection: hard-edged bands of ember, cream window, teal
 float n=w*.18;vec3 c=mix(amb*.25,amb*.6,smoothstep(-.2,.5,r.y+n));
 c=mix(c,rimCol*.75,smoothstep(.55,.62,dot(r,RL)+n));
 float k=dot(r,L)+n;c=mix(c,keyCol*.62,smoothstep(.5,.54,k));c=mix(c,keyCol*1.35+.1,smoothstep(.83,.86,k));
 c=mix(c,keyCol*.5*vec3(1.,.5,.25),smoothstep(.05,.0,abs(r.y+.12+n))*.8);return c;}
// ---- songket / batik ornament
float flower(vec2 p,float k){float a=atan(p.y,p.x),r=length(p);return r-(.26+.13*cos(a*k));}
vec2 songket(vec2 u){vec2 g=u*6.;vec2 c=fract(g)-.5;float d=abs(c.x)+abs(c.y);float f=flower(c*1.15,8.);float m=smoothstep(.02,-.02,f)-smoothstep(.02,-.02,length(c)-.07);
 m=max(m,smoothstep(.03,.0,abs(d-.5)-.022));return vec2(m,0);}
float rebung(vec2 u){float x=abs(fract(u.x)-.5)*2.;float y=u.y;float t=1.-x;float m=step(0.,y)*step(y,t);float i=step(.16,y)*step(y+.28,t);float j=step(.3,y)*step(y+.56,t);return m-i+j;}
float H(vec3 p){ // height fields
 if(mat==2){float w=mix(.35,1.,q.y);return (.55-cell(p*9.+fbm(p*6.)*1.4))*.55*w+n3(p*34.)*.16*w+n3(p*4.5)*.5;}
 if(mat==4)return n3(p*22.)*.5+n3(p*50.)*.3-step(.72,n3(p*30.))*.5;
 if(mat==10)return sin(p.x*26.+n3(p*5.)*4.)*.16+n3(p*12.)*.7;
 if(mat==9)return n3(p*vec3(4.,26.,26.))*.6;
 if(mat==14)return n3(p*18.)*.8;
 if(mat==8)return n3(vec3(p.x*40.,p.y*3.,p.z*40.))*.3;
 return 0.;}
void main(){
 if(gate<1.&&n3(lp*3.)+lp.y*.3>gate)discard;
 vec3 N=normalize(wn),V=normalize(eye-wp);if(dot(N,V)<0.&&mat!=6)N=-N;vec3 Ng=N;
 vec3 P=lp*texs;vec3 base=A*vc.rgb*vt.rgb;float sp=spec,gl=gloss,em=emis,ik=ink,rm=rim,refl=0.,ln_=line,sss=0.;
 if(bump>0.){float e=.006;float h0=H(P);vec3 g=vec3(H(P+vec3(e,0,0))-h0,H(P+vec3(0,e,0))-h0,H(P+vec3(0,0,e))-h0)/e;
  vec3 nl=normalize(ln);g-=nl*dot(g,nl);nl=normalize(nl-g*bump*.05);N=normalize(vec3(dot(m0,nl),dot(m1,nl),dot(m2,nl)));}
 float big=fbm(P*2.2+ctr*.7),med=n3(P*7.);
 if(mat==0){base*=.9+.2*smoothstep(.4,.6,big);}
 else if(mat==1){ // wood planks: inked grain
  vec3 g=P;float pl=floor(g.z*q.x);float s=h11(pl*7.3+1.);float gr=n2(vec2(g.x*1.3+s*40.,g.z*16.+fbm(vec3(g.x*.9,g.z*3.,s*9.))*9.));
  base=mix(A,B,smoothstep(.35,.65,gr)*.8+.2*s);base*=.82+.35*s;
  float ln1=smoothstep(.055,.03,abs(gr-.5))*step(.35,n2(vec2(g.x*2.,g.z*9.+s*3.)));base=mix(base,base*.35,ln1*.8);
  float ed=abs(fract(g.z*q.x)-.5);base=mix(base,inkCol,smoothstep(.485,.495,ed)*step(.1,q.x)*step(.5,abs(ln.y)));}
 else if(mat==2){ // chicken skin. A=from B=to q.x=front q.y=crisp q.z=glaze q.w=axis sel
  float bl=cell(P*9.+fbm(P*6.)*1.4);float fr=(q.w>1.5?ln.y*.35+lp.y:lp.x*.55+lp.y*.2)+(fbm(P*3.)-.5)*.9;
  float m=smoothstep(-.02,.02,q.x*2.6-1.3-(-fr));
  vec3 a=A,b=B;float cr=q.y;
  a*=.88+.24*smoothstep(.42,.58,big);a=mix(a,a*vec3(1.05,.72,.62),smoothstep(.55,.6,med)*.5);
  b*=.82+.36*smoothstep(.4,.6,big);b=mix(b,b*vec3(.60,.34,.24),smoothstep(.56,.7,fbm(P*3.6+4.))*cr);
  b=mix(b,b*vec3(1.26,1.26,1.12)+.02,smoothstep(.34,.2,bl)*cr*.8);b=mix(b,b*.5,smoothstep(.72,.86,bl)*cr*.7);
  base=mix(a,b,m)*vc.rgb;float edge=smoothstep(.10,.0,abs(q.x*2.6-1.3+fr))*step(.01,q.x)*step(q.x,.99);
  float gz=q.z*mix(.35,1.,m);sp=mix(.25,1.3,gz);gl=mix(18.,46.,gz);refl=gz*.35;base=mix(base,base*.55,edge*q.z);sss=.25;
  if(vc.a>1.5){float ds=vuv.x,db=vuv.y;float fi=n3(lp*vec3(6.,34.,9.)+n3(lp*7.)*2.);base=mix(vec3(.93,.77,.59),vec3(.80,.55,.40),smoothstep(.50,.62,fi)*.92);base=mix(base,vec3(1.,.90,.76),smoothstep(.72,.80,n3(lp*vec3(9.,52.,14.)+5.))*.6);base=mix(base,vec3(.80,.47,.36),smoothstep(.13,.02,db)*.7);
   base=mix(base,vec3(.97,.90,.80),smoothstep(.012,.0,db));base=mix(base,vec3(.50,.14,.10),smoothstep(-.022,-.032,db));base=mix(base,vec3(.98,.80,.50),smoothstep(.055,.045,ds));base=mix(base,B*.8,smoothstep(.034,.026,ds));refl=.10;sp=.75;gl=24.;sss=.5;}
  if(vc.a<.5){base=mix(vec3(.93,.84,.72),vec3(.72,.56,.44),smoothstep(.45,.7,med));refl=0.;sp=.3;}}
 else if(mat==3){ // metal: brass/steel. q.x hammered/brushed, q.y band ornament
  float b=q.x>.5?n3(vec3(atan(P.z,P.x)*6.,P.y*26.,1.)):n3(P*vec3(1.,60.,1.)*.6);N=normalize(N+(h33(floor(P*9.))-.5)*.0+(vec3(n3(P*11.),n3(P*11.+9.),n3(P*11.+4.))-.5)*.16*q.x);
  base*=.8+.35*b;refl=.85;sp=.55;gl=60.;
  if(q.y>.5){float a=atan(lp.z,lp.x)/6.2832*q.z;float y=(lp.y-q.w)*7.;float m=rebung(vec2(a,y));base=mix(base,base*.28,m*step(0.,y)*step(y,1.));}
  base=mix(base,base*vec3(.5,.42,.42),smoothstep(.58,.66,fbm(P*3.+2.))*.5*q.x);}
 else if(mat==4){base*=.72+.5*smoothstep(.3,.7,n3(P*14.));base=mix(base,base*.4,step(.74,n3(P*34.)));}
 else if(mat==5){ // rice grain
  base*=.93+.14*h11(vt.w*91.);base=mix(base,base*vec3(1.02,.93,.74),smoothstep(.3,.9,abs(lp.x)*1.1)*.7);sss=.5;}
 else if(mat==6){ // liquid: deep body + painted reflection
  if(dot(N,V)<0.)N=-N;vec2 w=wp.xz*q.x;float a=n2(w*3.+time*q.y)-.5,b=n2(w*3.+40.-time*q.y)-.5;N=normalize(N+vec3(a,0,b)*q.z*.6);
  float f=pow(1.-max(dot(N,V),0.),2.5);base=mix(A,B,clamp(f*1.3+(big-.5)*2.*q.z+vc.a-1.,0.,1.));refl=clamp(spec*3.6,0.,.9);sp=min(1.4,spec*5.6);gl=70.;ik*=.25;sss=.4;
  if(q.w>.5){vec2 c=lp.xz;float r=length(c),an=atan(c.y,c.x);float sw=sin(an*3.+r*q.w*3.-time*5.);float s2=n2(vec2(an*1.9+r*q.w-time*1.6,r*16.));base=mix(base,C,smoothstep(.1,.25,sw*.5+s2-.45)*.8);}}
 else if(mat==7){ // leaf: uv.x along, uv.y across -1..1
  float mid=smoothstep(.07,.03,abs(vuv.y));float v=abs(fract(vuv.x*q.x+abs(vuv.y)*q.y)-.5);base=mix(A,B,smoothstep(.3,.7,big+.25*vuv.y));
  base=mix(base,base*.55,smoothstep(.1,.04,v)*.8);base=mix(base,C,mid);sp=.55;gl=22.;sss=.7;}
 else if(mat==8){ // cucumber: skin stripes outside, flesh + seeds on faces (local y axis)
  if(abs(ln.y)>.6){float r=length(lp.xz),a=atan(lp.z,lp.x);base=mix(vec3(.83,.93,.62),vec3(.64,.83,.40),smoothstep(.45,.85,r));
   float s=abs(fract(a*3./6.2832)-.5);float core=smoothstep(.60,.55,r+.1*cos(a*3.));base=mix(base,vec3(.90,.96,.72),core);
   float k=a*15./6.2832;float sd=length(vec2((fract(k)-.5)*r*.42,(r-.40)*.62));base=mix(base,vec3(.97,.95,.74),smoothstep(.075,.06,sd));base=mix(base,vec3(.45,.62,.25),smoothstep(.02,.0,abs(sd-.075)));
   base=mix(base,vec3(.13,.36,.14),smoothstep(.90,.93,r));sp=.8;gl=30.;sss=.6;}
  else{float a=atan(lp.z,lp.x);base=mix(vec3(.10,.33,.15),vec3(.36,.58,.20),smoothstep(.52,.62,n2(vec2(a*5.,lp.y*1.2))));}}
 else if(mat==9){ // cut chicken: meat where vc.a<.5 flagged by vc.r
  base=A*vc.rgb;}
 else if(mat==10){ // ginger: vc.a 1 skin, 0 flesh
  if(vc.a>.5){base=mix(A,B,smoothstep(.35,.65,big));float r=sin(P.x*26.+n3(P*5.)*4.);base=mix(base,base*.5,smoothstep(.9,.97,r));}
  else{float r=length(lp.yz);base=mix(vec3(1.,.86,.36),vec3(.98,.76,.22),smoothstep(.4,.6,n3(P*9.)));float fi=n3(vec3(P.x*3.,P.y*30.,P.z*30.));base=mix(base,vec3(.86,.58,.12),smoothstep(.72,.78,fi)*.7);sp=.7;gl=26.;sss=.5;}}
 else if(mat==11){ // chilli / tomato : waxy
  base=mix(A,B,smoothstep(.4,.62,big));sp=1.1;gl=40.;refl=.18;}
 else if(mat==12){ // glazed ceramic, polar batik. q.x rim start q.y rim end q.z petals
  float r=length(lp.xz),a=atan(lp.z,lp.x)/6.2832;base=A;float y=(r-q.x)/(q.y-q.x);
  if(y>0.&&y<1.){base=B;float m=rebung(vec2(a*q.z,y*1.15-.05));base=mix(base,C,m);}
  base=mix(base,C,smoothstep(.012,.004,abs(r-q.x))+smoothstep(.014,.006,abs(r-q.y)));sp=.3;gl=60.;refl=.10;}
 else if(mat==13){ // songket cloth
  vec2 s=songket(vuv*q.x);float bd=abs(vuv.y-.5)*2.;float m=s.x;if(bd>.72){m=rebung(vec2(vuv.x*q.x*6.,(bd-.72)*4.2));}
  m=max(m,smoothstep(.012,.006,abs(bd-.70)));float th=.75+.25*step(.5,fract(vuv.x*q.x*90.));base=mix(A*(.85+.3*big),B*th,m);sp=.5*m;gl=14.;}
 else if(mat==14){base=mix(A,B,smoothstep(.35,.65,big))*vc.rgb;base=mix(base,C,smoothstep(.66,.7,n3(P*11.)));sp=sp==0.?0.:max(sp,.9);}
 else if(mat==15){ // carved wall panel
  vec2 u=vuv*q.x;vec2 s=songket(u*.5);base=mix(A,B,s.x);}
 else if(mat==17){ // engraved blade
  float y=vuv.y;refl=.8;sp=1.3;gl=60.;base*=.85+.2*n2(vec2(vuv.x*3.,y*90.));float m=rebung(vec2(vuv.x*13.,(.93-y)*6.));m=max(m,smoothstep(.006,.002,abs(y-.945))+smoothstep(.006,.002,abs(y-.735)));
  vec2 f=vec2(fract(vuv.x*6.5)-.5,(y-.60)*4.2);m=max(m,smoothstep(.02,-.02,flower(f*1.1,8.))-smoothstep(.02,-.02,length(f)-.08));if(vuv.x==.5&&y<.21)m=0.;base=mix(base,B,clamp(m,0.,1.));refl=mix(refl,.35,m);base=mix(base,base*1.5,smoothstep(.13,.11,y)*.6);}
 else if(mat==16){ // lettuce / soft leaf radial
  float e=vuv.x;base=mix(C,mix(B,A,smoothstep(.45,.9,e)),smoothstep(.1,.5,e));float v=abs(fract(vuv.y*9.+n2(vuv*8.)*.5)-.5);base=mix(base,base*1.25,smoothstep(.1,.03,v)*(1.-e*.5));sss=.8;sp=.5;gl=18.;}
 base*=mix(vec3(1),vec3(1.05,1.,.93),step(.5,n3(P*3.3+2.))*.6);
 // ------- light
 float sh=shadow(wp,N);float ndl=dot(N,L);
 float br=(n3(P*vec3(5.,13.,5.)+ctr)-.5);
 float v=mix(min(ndl,-.02)-.30,ndl,sh)+br*.16;
 vec3 T1=normalize(cross(L,vec3(.13,.2,1.))),T2=cross(L,T1);vec3 dc=wp-ctr;float ph=atan(dot(dc,T1),dot(dc,T2));
 float u=mix(dot(wp,T1)*14.,ph*9.,step(.5,hatch));
 float st=n1(u*3.1+n3(wp*3.)*1.2+iid*9.)*.65+n1(u*7.3+4.)*.35;
 float warm=smoothstep(-.1,.9,ndl);
 vec3 lit=base*keyCol*(.92+.25*warm),mid=base*mix(keyCol,amb*1.5,.52)*.72,drk=base*amb*.85+amb*.05;
 mid=mix(mid,base*keyCol*vec3(.9,.55,.42),sss*.55);
 vec3 c=mix(drk,mid,smoothstep(-.02,.05,v+(st-.5)*.14));c=mix(c,lit,smoothstep(.36,.42,v+(st-.5)*.10));
 c=mix(c,lit*1.10+.02,smoothstep(.80,.84,v)*.7);
 vec3 R=reflect(-V,N);if(refl>0.){vec3 e=env(R,(n3(wp*6.)-.5)*2.);float fr=.35+.65*pow(1.-max(dot(N,V),0.),2.);
  vec3 tintc=(mat==3)?base*1.9:vec3(1);c=mix(c,c*.55+e*tintc*(mat==3?1.:fr),refl*mix(.55,1.,sh));}
 float ia=smoothstep(.03,-.03,v+.30+(st-.5)*.42)*ik;c=mix(c,inkCol,ia);
 vec3 Hh=normalize(L+V);float s=pow(max(dot(N,Hh),0.),gl)+br*.18;float hi=smoothstep(.42,.5,s)*sh*sp;c=mix(c,min(keyCol*1.25+.18,vec3(1.25)),clamp(hi,0.,1.)*.92);
 float nv=1.-max(dot(Ng,V),0.);bool food=mat==2||mat==5||mat==8||mat==10||mat==11||mat==16;vec3 rc=food?mix(rimCol*.5,vec3(1.,.60,.26),.85):rimCol;float rr=smoothstep(.34,.40,dot(Ng,RL)*.75+nv*.62-.32+br*.07)*smoothstep(.52,.66,nv)*((mat==2&&vc.a>1.5)?0.:1.);c=mix(c,rc*(.75+base*.6),clamp(rr*rm,0.,1.));
 c=mix(c,A*1.0,em);c+=A*max(em-1.,0.);
 if(mat==18){ // falling liquid: clear heart, dark skin, highlights that run with the flow
  float e1=1.-max(dot(Ng,V),0.);vec3 sd=normalize(cross(V,vec3(0.,1.,0.)));float x=dot(Ng,sd),fl=vuv.x*9.-time*5.;float w1=n2(vec2(fl,3.))-.5;c=mix(B,A,smoothstep(.12,.62,e1+w1*.35));c=mix(c,A*.45,smoothstep(.66,.74,e1));
  float h=smoothstep(.15,.10,abs(x+.36+w1*.35))*step(.30,n2(vec2(fl*1.3,11.)));h=max(h,smoothstep(.07,.04,abs(x-.52+w1*.2))*step(.52,n2(vec2(fl*1.7,21.))));c=mix(c,vec3(1.,.97,.88),h);c*=.55+.45*sh;em=.3;}
 float z=length(eye-wp);float fg=smoothstep(fogNear,fogFar,z);c=mix(c,fogCol,fg);
 o0=vec4(c,em);o1=vec4(N,objid+(fract(objid)>.25?iid*3.:0.));o2=vec4(z,ln_*(1.-fg),clamp(.5-v,0.,1.),1);}
'''
QUAD = '#version 430\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}'
INK = '''#version 430
in vec2 uv;out vec4 o;uniform sampler2D g0;uniform sampler2D g1;uniform sampler2D g2;uniform float boil;uniform float scl;uniform vec3 inkCol;uniform float ao;
''' + NOISE + '''
void main(){ivec2 sz=textureSize(g0,0);ivec2 p=ivec2(gl_FragCoord.xy);vec4 c=texelFetch(g0,p,0),a=texelFetch(g1,p,0),d=texelFetch(g2,p,0);
 vec2 w=gl_FragCoord.xy/scl;float nz=n2(w*.018+boil*17.)*.7+n2(w*.06+boil*5.)*.3;
 float e=0.,en=0.;
 for(int k=0;k<12;k++){float an=float(k)*.5236;float rr=(k%2==0?1.:.6);vec2 off=vec2(cos(an),sin(an))*rr*scl*(1.0+3.6*nz*nz);ivec2 s=clamp(p+ivec2(round(off)),ivec2(0),sz-1);
  vec4 b=texelFetch(g1,s,0),f=texelFetch(g2,s,0);float lw=max(d.y,f.y);float thin=step(float(k%2)*.0,lw);
  float dz=abs(f.x-d.x)/min(f.x,d.x);float idd=step(.1,abs(b.w-a.w));float wgt=lw*(rr<.9?1.:smoothstep(.15,.6,lw*.9*max(d.z,f.z)+lw*.35));
  e=max(e,idd*wgt);e=max(e,smoothstep(.035,.06,dz)*wgt);en=max(en,smoothstep(.55,.8,1.-dot(a.xyz,b.xyz))*(rr<.9?1.:0.)*lw*.9);}
 float oc=0.;if(ao>0.){float j=h21(w)*6.28;for(int k=0;k<14;k++){float an=j+float(k)*2.4;float r=sqrt((float(k)+.5)/14.)*ao/d.x*float(sz.y);ivec2 s=clamp(p+ivec2(vec2(cos(an),sin(an))*r),ivec2(0),sz-1);float z2=texelFetch(g2,s,0).x;float df=(d.x-z2);oc+=smoothstep(.02,.07,df)*smoothstep(.9,.25,df);}oc/=14.;}
 vec3 col=c.rgb;col=mix(col,col*mix(vec3(1),inkCol*3.+.25,.9),smoothstep(.34,.62,oc)*(1.-c.a));
 col=mix(col,inkCol,clamp(max(e,en),0.,1.));o=vec4(col,d.x);}
'''
DOF = '''#version 430
in vec2 uv;out vec4 o;uniform sampler2D t;uniform float focus;uniform float aper;uniform float scl;
float coc(float z){return clamp(abs(z-focus)/z*aper,0.,26.)*scl;}
void main(){vec4 c=texture(t,uv);vec2 px=1./vec2(textureSize(t,0));float c0=coc(c.a);vec3 s=c.rgb;float w=1.;float mr=26.*scl*min(1.,aper/30.);
 if(aper>0.)for(int i=1;i<32;i++){float r=sqrt(float(i)/32.)*mr;float a=float(i)*2.39996;vec4 b=texture(t,uv+vec2(cos(a),sin(a))*r*px);float cb=coc(b.a);if(b.a>c.a)cb=min(cb,c0*1.2);
  float k=smoothstep(r-2.*scl,r+2.*scl,cb);k*=1.+2.*smoothstep(.8,1.1,max(b.r,b.g));s+=b.rgb*k;w+=k;}
 o=vec4(s/w,c.a);}
'''
FXV = '''#version 430
in vec2 p;in vec4 a0;in vec4 a1;in vec4 a2;uniform mat4 VP;uniform vec3 cr;uniform vec3 cu;uniform vec3 eye;
out vec2 u;flat out vec4 b1;flat out vec4 b2;out float z;out vec2 su;
// a0 xyz,type  a1 sx,sy,rot,seed  a2 rgb,alpha/life
void main(){float c=cos(a1.z),s=sin(a1.z);vec2 q=p*a1.xy;q=mat2(c,s,-s,c)*q;vec3 w;
 if(a0.w>7.5)w=a0.xyz+vec3(q.x,0,q.y);else w=a0.xyz+cr*q.x+cu*q.y;u=p;b1=vec4(a0.w,a1.xy,a1.w);b2=a2;z=length(w-eye);gl_Position=VP*vec4(w,1);su=gl_Position.xy/gl_Position.w*.5+.5;}
'''
FXF = '''#version 430
in vec2 u;flat in vec4 b1;flat in vec4 b2;in float z;in vec2 su;out vec4 o;uniform sampler2D dep;uniform float time;uniform vec3 inkCol;uniform vec3 keyCol;
''' + NOISE + '''
void main(){int k=int(b1.x+.5);if(k>7)k-=8;float sd=b1.w;float r=length(u);float dz=texture(dep,su).a-z;float soft=smoothstep(0.,.12,dz);if(dz<0.)discard;vec3 c=b2.rgb;float a=b2.a;
 if(k==0){float d=max(0.,1.-r);float core=smoothstep(.62,.72,d);o=vec4((c*pow(d,2.5)*.6+mix(c,vec3(1.,.95,.75),.6)*core)*a,0);}
 else if(k==1){ // steam: curled painterly wisp, two tones with a drawn edge
  vec2 q=u;float n=fbm2(q*1.5+vec2(sd*7.,-time*.45+sd*3.));float m=fbm2(q*2.6+vec2(n*2.2-time*.1,sd*5.-time*.7)+n*1.5);float d=(1.-smoothstep(.15,1.,r));float v=d*(m*1.55);
  float body=smoothstep(.34,.42,v),hi=smoothstep(.56,.60,v);float edge=body-smoothstep(.40,.48,v);vec3 cc=mix(c*.72,c*1.15,hi);cc=mix(cc,c*.45,edge*.6);float al=(body*.42+hi*.28)*a*soft;o=vec4(cc*al,al);}
 else if(k==2){ // flame tongue
  vec2 q=vec2(u.x,u.y*.5+.5);float wob=(n2(vec2(q.y*2.3-time*3.2+sd*10.,sd*31.))-.5)*1.1*q.y+(n2(vec2(q.y*6.-time*6.,sd*11.))-.5)*.35*q.y;float x=abs(q.x+wob);float w=.66*pow(max(1.-q.y,0.),.8)*(.55+.45*smoothstep(0.,.22,q.y))+.015;
  float f=(1.-x/w)*smoothstep(-.01,.10,q.y+.05*sin(q.x*9.+sd*20.));float cut=n2(vec2(q.x*3.+sd*9.,q.y*4.-time*4.6));f-=smoothstep(.55,.9,cut)*q.y*1.1;if(f<0.)discard;
  vec3 cc=vec3(.30,.02,.05);cc=mix(cc,c*vec3(.85,.35,.22),smoothstep(.06,.10,f));cc=mix(cc,c,smoothstep(.26,.30,f));cc=mix(cc,vec3(1.,.64,.16),smoothstep(.50,.54,f-q.y*.22));cc=mix(cc,vec3(1.05,.92,.62),smoothstep(.72,.76,f+.03-q.y*.55));float al=a*.94*smoothstep(.0,.05,f)*smoothstep(.02,.16,q.y);o=vec4(cc*al,al);}
 else if(k==3){ // ink bubble
  float ring=smoothstep(1.,.96,r)*smoothstep(.80,.86,r);float in_=smoothstep(.96,.9,r);vec2 h=u-vec2(-.35,.42);float hi=smoothstep(.27,.22,length(h*vec2(1.,1.6)));float cr2=smoothstep(.05,.0,abs(length(u)-.66)-.05)*smoothstep(.2,.6,dot(normalize(u+1e-4),vec2(.6,-.75)));
  vec3 cc=mix(c*.9,c*1.5+.1,smoothstep(.2,.9,r));cc=mix(cc,inkCol,ring);cc=mix(cc,keyCol*1.3+.15,clamp(hi+cr2,0.,1.));float al=(in_*.35+ring+hi+cr2*.8)*a;al=clamp(al,0.,1.);o=vec4(cc*al,al);}
 else if(k==4){ // brush slash
  float t=u.x*.5+.5;float w=.9*sin(3.14*pow(t,.7));float e=abs(u.y)/max(w,.01);float br=n2(vec2(t*3.+sd*9.,u.y*9.+sd*4.));float al=smoothstep(1.,.85,e)*step(.25*t,br)*a;o=vec4(c*al,al);}
 else if(k==5){float d=max(0.,1.-r);o=vec4(c*d*d*a,0);}
 else if(k==6){ // four-point glint
  float d=1./(1.+60.*abs(u.x*u.y))*pow(max(0.,1.-max(abs(u.x),abs(u.y))),1.5);float al=smoothstep(.12,.3,d)*a;o=vec4((c*al+vec3(1.,.95,.8)*smoothstep(.3,.6,d)*a),al*.3);}
 else {float n=n2(vec2(atan(u.y,u.x)*2.,sd*7.));float ring=smoothstep(.10,.02,abs(r-.86+n*.08));o=vec4(c*ring*a,ring*a*.8);}
}
'''
BRIGHT = '#version 430\nin vec2 uv;out vec4 o;uniform sampler2D t;uniform float thr;void main(){vec3 c=texture(t,uv).rgb;float l=max(c.r,max(c.g,c.b));o=vec4(c*smoothstep(thr,thr+.5,l),1);}'
BLUR = '#version 430\nin vec2 uv;out vec4 o;uniform sampler2D t;uniform vec2 d;void main(){vec2 px=d/vec2(textureSize(t,0));vec3 s=vec3(0);float w=0.;for(int i=-9;i<10;i++){float k=exp(-float(i*i)/32.);s+=texture(t,uv+px*float(i)).rgb*k;w+=k;}o=vec4(s/w,1);}'
FINAL = '''#version 430
in vec2 uv;out vec4 o;uniform sampler2D t;uniform sampler2D b1;uniform sampler2D b2;uniform float bloom;uniform float scl;uniform float frame;uniform vec3 lift;uniform vec3 gain;uniform float sat;uniform float fade;uniform float vig;uniform float wipe;uniform float heat;uniform float time;
''' + NOISE + '''
void main(){vec2 v=uv;if(heat>0.)v+=(vec2(n2(vec2(uv.x*9.,uv.y*14.-time*3.)),n2(vec2(uv.x*9.+40.,uv.y*14.-time*3.)))-.5)*.006*heat;
 vec3 c=texture(t,v).rgb;c+=(texture(b1,v).rgb*.55+texture(b2,v).rgb*.75)*bloom;
 float g=dot(c,vec3(.3,.58,.12));c=mix(vec3(g),c,sat);c=c*gain+lift*(1.-g);
 c=c/(1.+max(vec3(0),c-.74)*.75);c=mix(c,c*c*(3.-2.*c),.35);
 vec2 q=(uv-.5)*vec2(.82,1.);float vg=smoothstep(.36,.78,length(q)+(fbm2(uv*vec2(5.,9.))-.5)*.10);c*=1.-vg*vig;
 float pa=n2(uv*vec2(540.,960.))*.5+n2(uv*vec2(270.,480.)+9.)*.5;float gr=h21(uv*vec2(1080.,1920.)+frame);c*=.965+.05*pa+.022*(gr-.5);
 if(wipe>0.){float e=fbm2(uv*vec2(3.,6.)+frame*0.)*.5+.5*n2(vec2(uv.x*2.+uv.y*3.,uv.y*40.))*.35;float m=smoothstep(.0,.03,wipe*1.9-(uv.x*.5+uv.y*.5)-e*.6);c=mix(c,vec3(.035,.018,.03),m);}
 c*=fade;o=vec4(c,1);}
'''
