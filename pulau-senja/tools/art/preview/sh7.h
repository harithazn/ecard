// every picture is drawn twice: once as colour, once as shape. With both, each dot on the screen knows where it stands in the village.
#ifdef PLATFORM_WEB
#define HEAD "#version 100\nprecision highp float;\nvarying vec2 fragTexCoord;varying vec4 fragColor;\n#define T2 texture2D\n#define OUT gl_FragColor\n"
#else
#define HEAD "#version 330\nin vec2 fragTexCoord;in vec4 fragColor;out vec4 finalColor;\n#define T2 texture\n#define OUT finalColor\n"
#endif
#define COMMON HEAD "uniform sampler2D texture0;uniform sampler2D tN;uniform sampler2D tB;uniform sampler2D tC;uniform sampler2D tD;uniform float time;\nconst vec2 Z=vec2(1128.,634.);\nfloat hs(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*37.7);}\nfloat b2(vec2 a){a=floor(a);return fract(dot(a,vec2(.5,a.y*.75)));}\nfloat by(vec2 a){return (b2(.25*a)*.25+b2(.5*a))*.25+b2(a);}\nfloat ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+vec2(1.,1.)),f.x),f.y);}\n"
static const char*FS_SHAPE=HEAD "uniform sampler2D texture0;uniform sampler2D tN;void main(){float a=T2(texture0,fragTexCoord).a;if(a<.5)discard;vec4 n=T2(tN,fragTexCoord);OUT=vec4(n.rgb,fragColor.a);}";
static const char*FS_FLAT=HEAD "uniform sampler2D texture0;void main(){float a=T2(texture0,fragTexCoord).a;if(a<.45)discard;OUT=vec4(1.);}";
// one lamp: where is this dot, which way does it face, and does anything stand between it and the light
static const char*FS_LAMP=COMMON "uniform vec4 L;uniform vec3 C;\n"
"void main(){vec2 uv=fragTexCoord;vec4 n=T2(tN,uv);vec2 p=vec2(uv.x,1.-uv.y)*Z;vec2 o0=floor(L.xy);p=o0+(floor((p-o0)/4.)+.5)*4.;float up=step(.02,n.a);float gy=mix(p.y,n.a*1024.,up);float h=mix(0.,max(0.,gy-p.y),up);"
"vec2 q=n.rg*2.-1.;float nz=sqrt(max(0.,1.-dot(q,q)));vec3 N=mix(vec3(q.x*1.5,-q.y*1.5,nz),vec3(q.x*1.25,nz*.80,q.y*1.0+nz*.42),up);N=normalize(N);"
"vec3 P=vec3(p.x,gy,h);vec3 V=vec3(L.xyz)-P;V.y*=1.18;float d=length(V);float at=max(0.,1.-d/L.w);if(at<=0.)discard;at=at*at*(1.+.9*at);at=floor(at*3.6+.55)/3.6;if(at<=0.)discard;float dl=max(0.,dot(N,V)/d*.86+.14);dl=floor(dl*3.+.6)/3.;"
"float j=.5;float s=1.;vec2 a=vec2(p.x,gy+2.*up),b=L.xy;float len=distance(a,b);for(int i=0;i<26;i++){float t=(float(i)+j)/26.;if(t*len<9.||(1.-t)*len<11.)continue;vec2 o=mix(a,b,t);float oh=T2(tB,vec2(o.x/Z.x,1.-o.y/Z.y)).r*255.;float rh=mix(h,L.z,t);s=min(s,1.-clamp((oh-rh)/9.,0.,1.));}"
"OUT=vec4(C*at*dl*mix(.10,1.,step(.5,s))*.5,1.);}";
static const char*FS_COMP=COMMON "uniform vec3 amb;uniform vec3 sun;uniform vec3 dir;uniform float lampOn;uniform float wet;uniform float day;uniform float inn;\n"
"void main(){vec2 uv=fragTexCoord;vec3 c=T2(texture0,uv).rgb;vec4 n=T2(tN,uv);float up=step(.02,n.a);vec2 q=n.rg*2.-1.;float nz=sqrt(max(0.,1.-dot(q,q)));vec3 N=normalize(mix(vec3(q.x*1.3,-q.y*1.3,nz),vec3(q.x*1.5,nz*.72,q.y*1.1+nz*.45),up));"
"float sh=step(.5,T2(tB,(floor(uv*Z/2.)+.5)*2./Z).r);float nd=max(0.,dot(N,dir));nd=floor(nd*3.5+.5)/3.5;c=mix(vec3(dot(c,vec3(.34,.56,.10))),c,mix(.84,1.0,day));"
"float own=n.b<.499?n.b/.4314:0.;float em=max(0.,n.b-.502)*2.;float on=max(lampOn,step(.97,em));vec3 l=amb*(.82+.18*N.z)+sun*nd*(1.-sh*.92*(1.-up))*(1.-own*.94);vec3 lm=T2(tC,uv).rgb*2.*(1.-.96*day);lm*=1.-.72*step(.51,n.b);float pth=smoothstep(.10,.34,c.r-c.b)*step(c.g,c.r)*(1.-up);c=mix(c,vec3(dot(c,vec3(.34,.56,.10)))*vec3(1.09,1.,.86),pth*0.);c*=mix(1.,.80,wet*(1.-up));c*=1.-mix(.46,.10,inn)*(1.-up)*(1.-day)*smoothstep(.40,.54,min(c.r,c.b));vec3 o=c*(l+lm)*(1.-.75*em*on);o+=em*on*(.42+.65*dot(c,vec3(.4,.4,.2)))*mix(vec3(1.30,.74,.25),c*c*vec3(1.5,1.25,.9),step(.97,em));o=mix(o,1.-exp(-o*1.35),smoothstep(.45,1.1,max(o.r,max(o.g,o.b)))*mix(1.,.0,day));OUT=vec4(o,1.);}";
// pond and puddles: walk up the screen to the foot of whatever stands there, then look the same way up its front
static const char*FS_WATER=COMMON "uniform float wet;uniform float rain;uniform vec3 amb;uniform vec2 cam;\n"
"float ring(vec2 p,float s){vec2 c=floor(p/s);float r=hs(c+3.1);float t=fract(time*.9+r*7.);vec2 o=(c+.3+.4*vec2(hs(c+9.),hs(c+17.)))*s;float d=length((p-o)*vec2(1.,1.9));return step(abs(d-t*s*.42),1.1)*(1.-t)*step(.35,hs(c+floor(time*.9+r*7.)));}\n"
"void main(){vec2 uv=fragTexCoord;vec4 n=T2(tN,uv);vec3 c=T2(texture0,uv).rgb;if(n.a>.02){OUT=vec4(c,1.);return;}vec2 p=(floor(vec2(uv.x,1.-uv.y)*Z/2.)+.5)*2.;vec4 m=T2(tB,(vec2(uv.x,1.-uv.y)*Z+cam)/vec2(1856.,1072.));vec2 sp=p;p+=cam;float w=step(.5,m.r);"
"float pn=ns(p/vec2(74.,40.))*.68+ns(p/vec2(23.,13.)+7.)*.32;float th=.76-wet*.17+(1.-m.b)*.30;float pu=(1.-w)*step(th,pn)*step(.05,wet);float rim=(1.-w)*step(th-.018,pn)*(1.-pu)*step(.05,wet);c*=1.-.28*rim;"
"if(w+pu<.01){OUT=vec4(c+ring(p,34.)*rain*amb*.22,1.);return;}"
"float rp=(ns(vec2(p.x/17.,p.y/4.6-time*1.3))-.5)*mix(3.,9.,w);float k=ring(p,26.)*rain;float d=w>.5?m.g*255.+6.:200.;vec3 r=vec3(0.);float got=0.;"
"for(int i=1;i<27;i++){if(got>.5)break;float y=float(i)*4.;vec4 a=T2(tN,vec2(uv.x,1.-(sp.y-y)/Z.y));float base=a.a*1024.;if(a.a>.02&&base<=sp.y+2.&&sp.y-base<104.){float yy=base-(sp.y-base)-1.;vec4 b=T2(tN,vec2(uv.x+rp/Z.x,1.-yy/Z.y));if(b.a>.02&&abs(b.a*1024.-base)<14.){r=T2(texture0,vec2(uv.x+rp/Z.x,1.-yy/Z.y)).rgb;got=1.;}}}"
"vec3 gl=T2(tC,vec2(uv.x+rp*2./Z.x,uv.y+46./Z.y)).rgb+T2(tC,vec2(uv.x+rp*2./Z.x,uv.y+92./Z.y)).rgb*.7;"
"vec3 sky=mix(vec3(dot(amb,vec3(.3,.5,.2))),amb,.55)*vec3(.62,.70,.80)*mix(.72,1.,w)+gl*1.35;vec3 rf=mix(sky,r*vec3(.86,.93,1.05),got*.88);float f=mix(.70*pu,.54,w);vec3 o=mix(c*mix(.8,.86,w),rf,f);"
"float s=step(.79,ns(vec2(p.x/15.+time*.35,p.y/3.4)));o+=s*w*(amb*.36+gl*.4);o+=k*(amb*.5+gl*.35+.03);OUT=vec4(o,1.);}";
static const char*FS_BRIGHT=COMMON "void main(){vec3 c=T2(texture0,fragTexCoord).rgb;float l=max(c.r,max(c.g,c.b));OUT=vec4(c*smoothstep(.66,1.0,l),1.);}";
static const char*FS_BLUR=COMMON "uniform vec2 st;void main(){vec3 c=T2(texture0,fragTexCoord).rgb*.20;for(int i=1;i<6;i++){float f=float(i);float w=.16-f*.022;c+=(T2(texture0,fragTexCoord+st*f).rgb+T2(texture0,fragTexCoord-st*f).rgb)*w;}OUT=vec4(c/1.14,1.);}";
static const char*FS_LAST=COMMON "uniform float plain;uniform float ray;uniform float flash;uniform float night;\n"
"void main(){vec2 uv=fragTexCoord;vec3 c=T2(texture0,uv).rgb;vec3 b=T2(tB,uv).rgb;c+=b*0.;vec2 p=floor(vec2(uv.x,1.-uv.y)*Z/2.);"
"float a=p.x*.42-p.y*1.0+time*1.2;float r=ns(vec2(a/30.,3.))*.6+ns(vec2(a/12.,9.))*.4;r=smoothstep(.50,.92,r);float bz=by(p);float f=clamp(1.-(p.x+p.y*.5)/640.,0.,1.);float ra=0.*r*f;c+=vec3(1.,.93,.66)*ra*ray;"
"c+=vec3(.55,.66,.95)*flash*.10;float v=1.-smoothstep(.34,.86,length((uv-.5)*vec2(1.,.92)))*mix(.0,.34,night);v=floor(v*22.+bz)/22.;v=1.;c*=v;float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.);c=clamp(c,0.,1.);c=mix(c,c*c*(3.-2.*c),.12*night);OUT=vec4(c,1.);}";

// a gust runs over the short grass: the tips move a dot or two and catch the light
static const char*FS_WIND=COMMON "void main(){vec2 uv=fragTexCoord;vec2 S=vec2(1856.,1072.);vec2 p=floor(uv*S/2.)*2.;float b=T2(tN,uv).b;vec3 c=T2(texture0,uv).rgb;if(b>.004){float t=clamp(1.-b/.157,0.,1.);float a=sin(p.x*.011-time*1.5+p.y*.006)*.62+sin(p.x*.027-time*2.3-p.y*.013+1.7)*.38;a+=(ns(p/vec2(26.,16.)+vec2(-time*1.1,0.))-.5)*.7;float o=floor(a*1.6*(.35+t)+.5);vec2 q=uv+vec2(-o/S.x,0.);if(T2(tN,q).b>.004)c=T2(texture0,q).rgb;c*=1.+.07*step(.42,a)+.07*step(.74,a);}OUT=vec4(c,1.);}";

// the finished picture goes to the screen between pixels: every pixel stays a crisp square, only its edge blends over one screen dot
static const char*FS_SHARP=HEAD "uniform sampler2D texture0;uniform vec2 S;uniform float k;void main(){vec2 p=fragTexCoord*S;vec2 m=floor(p+.5);p=m+clamp((p-m)*k,-.5,.5);OUT=vec4(T2(texture0,p/S).rgb,1.);}";
