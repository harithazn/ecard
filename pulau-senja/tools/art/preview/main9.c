#ifndef PS
#define PS 2
#endif
// Banana Creek village, a small trial in raylib. The pictures are the game's own; only the light, the weather and the water are new.
#include "raylib.h"
#include "rlgl.h"
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#ifdef PLATFORM_WEB
#include <emscripten/emscripten.h>
EM_JS(int,winW,(void),{return Math.round(window.innerWidth*Math.min(window.devicePixelRatio||1,2));});
EM_JS(int,winH,(void),{return Math.round(window.innerHeight*Math.min(window.devicePixelRatio||1,2));});
EM_JS(void,ptrOn,(void),{var f=function(e){window.pX=e.clientX*Math.min(window.devicePixelRatio||1,2);window.pY=e.clientY*Math.min(window.devicePixelRatio||1,2);};window.pX=window.pY=-99;['pointerdown','pointermove','pointerup'].forEach(function(n){window.addEventListener(n,f,true);});});
EM_JS(double,ptrX,(void),{return window.pX;});
EM_JS(double,ptrY,(void),{return window.pY;});
EM_JS(double,dens,(void),{return Math.min(window.devicePixelRatio||1,2);});
#endif
#include <scene.h>
#include "sh7.h"
#include "glow.h"
// what is painted is a little larger than what is shown, so the view can slide between pixels
#define VW 640
#define VH 360
#define W 1128
#define H 634
typedef struct{float x,y,tx,ty,ax,ay,bx,by,gait,wait,sp;int dir,who,mv;}Man;
static Texture2D tA,tN,tG,tGN,tW;static RenderTexture2D rA,rN,rO,rS,rL,rC,rR,rB,rB2,rF,rU,rX;static Shader sSharp, sShape,sFlat,sLamp,sComp,sWater,sBright,sBlur,sLast,sWind;static Font fo,fb;static int big=0;
#define NM 8
static Man M[NM]={{356,376,0,0,0,0,0,0,0,0,150,0,0,0},{500,388,0,0,440,388,520,388,0,2,34,0,1,0},{440,406,0,0,390,408,560,404,0,2,92,0,2,0},{1240,712,0,0,1190,712,1330,712,0,1,44,0,3,0},{546,600,0,0,546,680,546,520,0,2,50,0,4,0},{1094,640,0,0,1094,680,1094,480,0,1,62,0,5,0},{1640,716,0,0,1490,716,1700,716,0,1,40,0,6,0},{800,716,0,0,700,716,960,716,0,1,54,0,7,0}};
static const float STR[NM]={74,30,46,40,46,46,40,42};
// farm animals: where they live, how fast they go
typedef struct{int k;float x0,y0,x1,y1,sp;int water;float x,y,tx,ty,wait,gait,hi,cool,eat;int right,mv;}Beast;
#define NB 13
static Beast B[NB]={{B_COW,PX0+50,PY0+70,PX1-50,PY1-14,30,0},{B_COW,PX0+50,PY0+70,PX1-50,PY1-14,26,0},{B_BUFF,PX0+50,PY0+70,PX1-50,PY1-14,24,0},{B_GOAT,PX0+40,PY0+60,PX1-40,PY1-14,46,0},{B_GOAT,PX0+40,PY0+60,PX1-40,PY1-14,42,0},{B_HEN,CX0+24,CY0+20,CX1-24,CY1-14,44,0},{B_HEN,CX0+24,CY0+20,CX1-24,CY1-14,40,0},{B_HEN2,CX0+24,CY0+20,CX1-24,CY1-14,48,0},{B_HEN2,CX0+24,CY0+20,CX1-24,CY1-14,42,0},{B_DUCK,540,806,672,888,24,1},{B_DUCK,540,806,672,888,20,1},{B_CAT,250,320,500,425,52,0},{B_HEN,CX0+24,CY0+20,CX1-24,CY1-14,40,0}};
static float cx=0,cy=0;static int CX=0,CY=0;
static float T=0,tod=0,todTo=0,rain=0,rainTo=0,wet=0,flash=0,nextF=3;static int lantern=0,rec=0;static float lt=0;static float lampOn[128],lampT[128];
static struct{float x,y,v;}dr[420];static struct{float x,y,a,b;}fl[12];static unsigned rs=9;static float rn(void){rs=rs*1664525u+1013904223u;return(float)((rs>>8)&0xffff)/65536.f;}
static float lerpf(float a,float b,float t){return a+(b-a)*t;}static float cl(float v,float a,float b){return v<a?a:v>b?b:v;}static float sm(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static void su(Shader s,const char*n,const void*v,int t){int l=GetShaderLocation(s,n);if(l>=0)SetShaderValue(s,l,v,t);}static void f1(Shader s,const char*n,float v){su(s,n,&v,SHADER_UNIFORM_FLOAT);}static void f3(Shader s,const char*n,float a,float b,float c){float v[3]={a,b,c};su(s,n,v,SHADER_UNIFORM_VEC3);}
static void tx(Shader s,const char*n,Texture2D t){int l=GetShaderLocation(s,n);if(l>=0)SetShaderValueTexture(s,l,t);}
static RenderTexture2D mk(int w,int h,int f){RenderTexture2D r=LoadRenderTexture(w,h);SetTextureFilter(r.texture,f);SetTextureWrap(r.texture,TEXTURE_WRAP_CLAMP);return r;}
static void full(Texture2D t,int w,int h){DrawTexturePro(t,(Rectangle){0,0,t.width,-t.height},(Rectangle){0,0,w,h},(Vector2){0,0},0,WHITE);}
static int solid(float x,float y){int i=(int)floorf(x/8),j=(int)floorf(y/8);if(x<14||y<44||x>WW-14||y>WH-6)return 1;return SOLID[j][i]=='1';}
static int within(float y){return 0;}
static int cur=0;
static int busy(float x,float y){return solid(x,y)||solid(x-9,y)||solid(x+9,y)||solid(x-9,y-7)||solid(x+9,y-7);}
static void step(Man*m,float dx,float dy,float dt){float l=hypotf(dx,dy);m->mv=l>.05f;if(!m->mv){m->gait=0;return;}if(l>1){dx/=l;dy/=l;}if(fabsf(dx)>fabsf(dy)*1.05f)m->dir=dx<0?1:2;else m->dir=dy<0?3:0;float nx=m->x+dx*m->sp*dt,ny=m->y+dy*m->sp*dt;if(!busy(nx,m->y)||busy(m->x,m->y))m->x=nx;if(!busy(m->x,ny)||busy(m->x,m->y))m->y=ny;m->gait+=dt*m->sp/STR[m->who];}
static float away[NIT],gone[NIT];static int awd[NIT];
typedef struct{Texture2D c,n;Rectangle s,d;float foot,key;int i,man;}Pic;static Pic pic[NIT+40];static int np;static int cmp(const void*a,const void*b){float d=((Pic*)a)->key-((Pic*)b)->key;return d<0?-1:d>0?1:0;}
static float hold=.5f,hi[NM],cool[NM];
static void critter(int i,Pic*p){const Item*t=&IT[i];float it=T+i*2.313f,dx=0,dy=0;int f=0;
 if(t->kind==6){float c=fmodf(it,7);int far=((int)(it/7))&1;float g=c<5.4f?0:cl((c-5.4f)/1.2f,0,1);dx=far?20-20*g:20*g;f=c<3?(fmodf(c,1.5f)<.75f?0:1):c<4.8f?(fmodf(c*2.2f,1)<.5f?2:1):0;if(g>0&&g<1){dy=-fabsf(sinf(g*9.42f))*7;f=3;}f+=far?5:0;
  if(away[i]>.02f){float u=away[i];dx+=awd[i]*u*u*150;dy-=sinf(u*1.5708f)*150;f=(fmodf(T*7,1)<.5f?3:4)+((awd[i]<0)!=(gone[i]<=0)?5:0);if(u>.97f)p->d.y=-999;}}
 else{int m=t->w<24;float s=m?.55f:1;dx=sinf(it*.63f*s)*24+sinf(it*1.71f*s)*7;dy=sinf(it*1.27f*s)*7+sinf(it*3.1f)*2;float v=cosf(it*.63f*s)*.63f*24+cosf(it*1.71f*s)*1.71f*7;f=(fmodf(T*(m?5:11),1)<.5f?0:1)+(v<0&&!m?2:0);}
 p->s.x+=f*t->w;p->d.x+=roundf(dx);p->d.y+=roundf(dy);}
static float tod;static void collect(void){np=0;for(int i=0;i<NIT;i++){const Item*t=&IT[i];float X=t->x-CX,Y=t->y-CY;if(X>W+40||X+t->w<-420||Y>H+4||Y+t->h<-90)continue;pic[np++]=(Pic){tA,tN,{t->u,t->v,t->w,t->h},{X,Y,t->w,t->h},t->foot-CY,t->key-CY,i,-1};if(t->kind==9){int f=(int)(T*(5+rain*7))%36;pic[np-1].s.x+=(f%12)*t->w;pic[np-1].s.y+=(f/12)*t->h;}if(t->kind==6||t->kind==7){critter(i,&pic[np-1]);if(pic[np-1].d.y<-60)np--;}}
 if(!getenv("CAMX"))for(int i=0;i<NM;i++){Man*m=&M[i];float it=T+m->who*1.37f;int f=m->mv?((int)(m->gait*8))%8:fmodf(it,3.3f)<.13f?9:fmodf(it,1.5f)<.75f?8:10;float x=roundf(m->x)-CX,y=roundf(m->y)-CY;pic[np++]=(Pic){tA,tN,{WHO[m->who][0]+f*32,WHO[m->who][1]+m->dir*42,32,42},{x-16*PS,y-38*PS-(i&&hi[i]>1.55f?((int)((1.9f-hi[i])*20)%4<2?4:2):0),32*PS,42*PS},y,y,-1,i};}for(int i=0;i<NB;i++){Beast*b=&B[i];const short*w=BW[b->k];float it=T+i*1.71f;int f=b->mv&&!b->water?2+((int)b->gait)%4:fmodf(it,3.7f)<.16f?1:0;float x=roundf(b->x)-CX,y=roundf(b->y)-CY,h=w[3];if(x<-90||x>W+90||y<-20||y>H+90)continue;float hop=b->hi>1.55f?((int)((1.9f-b->hi)*20)%4<2?4:2):0;if(b->water){h-=8;hop=sinf(it*2)>0?2:0;}pic[np++]=(Pic){tA,tN,{w[0]+(f+(b->right?6:0))*w[2],w[1],w[2],h},{x-w[2]/2,y-h+(b->water?0:4)-hop,w[2],h},y,y,-1,100+i};}qsort(pic,np,sizeof(Pic),cmp);}
// long grass bends in the wind, and away from whoever walks through it
static float gust(float x,float y){float a=sinf(x*.011f-T*1.5f+y*.006f),b=sinf(x*.027f-T*2.3f-y*.013f+1.7f);return cl(a*.62f+b*.38f,-1,1);}
static float bend(Pic*p){float x=p->d.x+p->d.width/2+CX,y=p->foot+CY,b=2.2f+gust(x,y)*4.2f+sinf(T*3.1f+x*.7f)*.7f;for(int i=0;i<NM;i++){float dx=x-M[i].x,dy=y-M[i].y;if(fabsf(dx)<20&&fabsf(dy)<13)b+=(dx<0?-1:1)*(20-fabsf(dx))*.42f*(1-fabsf(dy)/13);}return b;}
static void put(Pic*p,Color c){if(p->i>=0&&IT[p->i].kind==2){int w=(int)p->d.width;for(int k=0;k<w;k+=4){float e=4>w-k?w-k:4,q=sinf(3.14159f*(k+2)/w);DrawTexturePro(p->c,(Rectangle){p->s.x+k,p->s.y,e,p->s.height},(Rectangle){p->d.x+k,p->d.y+roundf(sinf(T*1.7f+k*.021f)*2.2f*q+rain*sinf(T*4+k*.05f)*q),e,p->d.height},(Vector2){0,0},0,c);}return;}if(!(p->i>=0&&(IT[p->i].kind==5||IT[p->i].kind==10))){DrawTexturePro(p->c,p->s,p->d,(Vector2){0,0},0,c);return;}float b=bend(p);if(IT[p->i].kind==10)b=roundf((b-2.2f)*.55f);int n=(int)p->d.height;for(int k=0;k<n;k+=3){float h=(k+3>n?n-k:3),t=1-(k+1.5f)/n;DrawTexturePro(p->c,(Rectangle){p->s.x,p->s.y+k,p->s.width,h},(Rectangle){p->d.x+roundf(b*t*t),p->d.y+k,p->d.width,h},(Vector2){0,0},0,c);}}
static void lean(Pic*p,float kx,float ky){float w=p->c.width,h=p->c.height,u0=p->s.x/w,u1=(p->s.x+p->s.width)/w,v0=p->s.y/h,v1=(p->s.y+p->s.height)/h;float t=p->foot-p->d.y,b=p->foot-(p->d.y+p->d.height);rlSetTexture(p->c.id);rlBegin(RL_QUADS);rlColor4ub(255,255,255,255);rlNormal3f(0,0,1);
 rlTexCoord2f(u0,v0);rlVertex2f(p->d.x+t*kx,p->foot-t*ky);rlTexCoord2f(u0,v1);rlVertex2f(p->d.x+b*kx,p->foot-b*ky);rlTexCoord2f(u1,v1);rlVertex2f(p->d.x+p->d.width+b*kx,p->foot-b*ky);rlTexCoord2f(u1,v0);rlVertex2f(p->d.x+p->d.width+t*kx,p->foot-t*ky);rlEnd();rlSetTexture(0);}
static void lamp(float x,float y,float h,float r,float cr,float cg,float cb){if(cr+cg+cb<.01f)return;float x0=cl(floorf(x-r),0,W),x1=cl(ceilf(x+r),0,W),y0=cl(floorf(y-h-r),0,H),y1=cl(ceilf(y+r),0,H);if(x1<=x0||y1<=y0)return;float L[4]={x,y,h,r};BeginShaderMode(sLamp);tx(sLamp,"tN",rN.texture);tx(sLamp,"tB",rO.texture);su(sLamp,"L",L,SHADER_UNIFORM_VEC4);f3(sLamp,"C",cr,cg,cb);DrawTexturePro(rN.texture,(Rectangle){x0,H-y1,x1-x0,-(y1-y0)},(Rectangle){x0,y0,x1-x0,y1-y0},(Vector2){0,0},0,WHITE);EndShaderMode();}
static const char*LB[3]={"Night","Rain","Lantern"};static Rectangle btn(int i){if(within(M[0].y))return big?(Rectangle){VW-122,8+i*58,114,48}:(Rectangle){VW-92,10+i*42,82,32};return big?(Rectangle){VW-8-(3-i)*122,8,114,48}:(Rectangle){VW-10-(3-i)*88,10,80,32};}
static void toggle(int i){if(i==0)todTo=todTo>.5f?0:1;if(i==1)rainTo=rainTo>.5f?0:1;if(i==2)lantern=!lantern;}
static float ox=0,oy=0,sc=1;static Vector2 st0;static int joy=0;static Vector2 at(Vector2 p){return(Vector2){(p.x-ox)/sc,(p.y-oy)/sc};}
static int face(Man*a,Man*b){float x=b->x-a->x,y=b->y-a->y;return fabsf(x)>fabsf(y)*1.05f?(x<0?1:2):(y<0?3:0);}
#ifndef TNIGHT
#define TNIGHT 15.0f
#endif
#if 0
#else
static const float PATH[][2]={{356,376},{356,398},{0,.6},{546,398},{0,.8},{546,716},{0,.4},{780,716},{0,.6},{1094,716},{0,.8},{1300,716},{1446,716},{0,6}};
#define NPATH (int)(sizeof PATH/sizeof PATH[0])
#endif
// how much of the village is on screen: 1 is close, 1.75 is far
#ifndef Z0
#define Z0 1.375f
#endif
static float zoom=Z0,zoomTo=Z0,pinch=0;
#define SW (VW*zoom)
#define SH (VH*zoom)
static float spring(float a,float b,float*v,float t,float dt){float o=2/t,x=o*dt,e=1/(1+x+.48f*x*x+.235f*x*x*x),d=a-b,q=(*v+o*d)*dt;*v=(*v-o*q)*e;return b+(d+q)*e;}
static float dark=0,zoomOut=1.375f;static int going=0,seen=0;static float snap=0;
static int doors(Man*p,float dt){
#ifdef PLATFORM_WEB
 EM_ASM({window.zbc=([$0,$1,$2,$3]);},(int)p->x,(int)p->y,0,0);
#endif
 return 0;}
static int bfree(Beast*b,float x,float y){if(b->water)return 1;return !solid(x-14,y)&&!solid(x+14,y)&&!solid(x,y-6);}
static void beasts(float dt){Man*p=&M[0];for(int i=0;i<NB;i++){Beast*b=&B[i];if(b->x==0){for(int k=0;k<60;k++){b->x=b->x0+rn()*(b->x1-b->x0);b->y=b->y0+rn()*(b->y1-b->y0);if(bfree(b,b->x,b->y))break;}b->tx=b->x;b->ty=b->y;b->wait=rn()*4;b->right=rn()<.5f;}
  float dd=hypotf(p->x-b->x,(p->y-b->y)*1.2f);b->cool=fmaxf(0,b->cool-dt);b->mv=0;if(b->hi>0){b->hi-=dt;if(b->hi<=0)b->cool=7;b->right=p->x>b->x;continue;}if(dd<(b->water?96:66)&&b->cool<=0){b->hi=1.9f;b->right=p->x>b->x;continue;}
  if(b->wait>0){b->wait-=dt;if(b->wait<=0){for(int k=0;k<20;k++){float a=rn()*6.283f,r=50+rn()*110;b->tx=cl(b->x+cosf(a)*r,b->x0,b->x1);b->ty=cl(b->y+sinf(a)*r*.55f,b->y0,b->y1);if(bfree(b,b->tx,b->ty))break;}}continue;}
  float dx=b->tx-b->x,dy=b->ty-b->y,l=hypotf(dx,dy);if(l<4){b->wait=1.2f+rn()*4.5f;continue;}dx/=l;dy/=l;float nx=b->x+dx*b->sp*dt,ny=b->y+dy*b->sp*dt;if((!bfree(b,nx,ny)&&bfree(b,b->x,b->y))||(hypotf(p->x-nx,p->y-ny)<30&&dd>30)){b->wait=.6f+rn()*2;continue;}
  for(int j=0;j<NB;j++)if(j!=i&&B[j].x0==b->x0&&fabsf(B[j].x-nx)<(b->sp<32?70:34)&&fabsf(B[j].y-ny)<16&&hypotf(B[j].x-nx,B[j].y-ny)<hypotf(B[j].x-b->x,B[j].y-b->y)){b->wait=.5f+rn()*2;break;}if(b->wait>0)continue;
  b->x=nx;b->y=ny;b->mv=1;if(fabsf(dx)>.2f)b->right=dx>0;b->gait+=dt*b->sp/(b->sp<32?11:9);}}
static void think(float dt){T+=dt;Man*p=&M[0];int shut=doors(p,dt);beasts(dt);
 if(getenv("AT")){static int q=0;if(!q){q=1;sscanf(getenv("AT"),"%f,%f",&p->x,&p->y);}hold=99;}
 if(rec){static int k=1;if(snap)k++;if(getenv("NT")){tod=todTo=atof(getenv("NT"));}else todTo=T>TNIGHT;rainTo=0;lantern=0;if(getenv("RN")){rain=rainTo=atof(getenv("RN"));wet=1;}if(getenv("TRACE")&&(int)(T*30+.5f)%30==0)fprintf(stderr,"%.0f:%.0f,%.0f k%d\n",T,p->x,p->y,k);if(shut)step(p,0,0,dt);else if(hold>0){hold-=dt;float wx=getenv("WALK")?(T<1||(T>4&&T<5.5f))?(T<1?-1:1):0:0;step(p,wx,0,dt);}else if(k<NPATH&&PATH[k][0]==0){hold=PATH[k++][1];p->mv=0;}else if(k<NPATH){float dx=PATH[k][0]-p->x,dy=PATH[k][1]-p->y,l=hypotf(dx,dy);if(l<6){k++;}else{int a=fabsf(dx)>4,b=fabsf(dy)>4;float g=a&&b?2/3.f:1;step(p,a?(dx<0?-g:g):0,b?(dy<0?-g:g):0,dt);}}else{step(p,0,0,dt);p->dir=0;}}
 else{float dx=(IsKeyDown(KEY_RIGHT)||IsKeyDown(KEY_D))-(IsKeyDown(KEY_LEFT)||IsKeyDown(KEY_A)),dy=(IsKeyDown(KEY_DOWN)||IsKeyDown(KEY_S))-(IsKeyDown(KEY_UP)||IsKeyDown(KEY_W));Vector2 q;
#ifdef PLATFORM_WEB
 q=at((Vector2){ptrX(),ptrY()});
#else
 q=at(GetMousePosition());
#endif

  float wh=GetMouseWheelMove();if(wh!=0)zoomTo-=(wh>0?1:-1)*.125f;if(IsKeyPressed(KEY_EQUAL)||IsKeyPressed(KEY_KP_ADD))zoomTo-=.125f;if(IsKeyPressed(KEY_MINUS)||IsKeyPressed(KEY_KP_SUBTRACT))zoomTo+=.125f;
  int two=GetTouchPointCount()>1;if(two){Vector2 a=GetTouchPosition(0),b=GetTouchPosition(1);float d=hypotf(a.x-b.x,a.y-b.y);if(pinch>20&&d>20)zoomTo*=pinch/d;pinch=d;joy=0;}else pinch=0;zoomTo=cl(zoomTo,1,1.75f);
  if(IsMouseButtonPressed(MOUSE_BUTTON_LEFT)){int hit=0;for(int i=0;i<3;i++)if(CheckCollisionPointRec(q,btn(i))){toggle(i);hit=1;}joy=!hit;st0=q;}if(IsMouseButtonDown(MOUSE_BUTTON_LEFT)&&joy&&!two){float a=q.x-st0.x,b=q.y-st0.y,l=hypotf(a,b);if(l>10){dx=a/fmaxf(l,46);dy=b/fmaxf(l,46);}}else joy=0;
  if(IsKeyPressed(KEY_ONE)||IsKeyPressed(KEY_N))toggle(0);if(IsKeyPressed(KEY_TWO)||IsKeyPressed(KEY_R))toggle(1);if(IsKeyPressed(KEY_THREE)||IsKeyPressed(KEY_L))toggle(2);if(dx!=0&&dy!=0&&fabsf(dx)==1&&fabsf(dy)==1){dx*=2/3.f;dy*=2/3.f;}dx=roundf(dx*3)/3;dy=roundf(dy*3)/3;if(shut)dx=dy=0;step(p,dx,dy,dt);}
 for(int i=0;i<NIT;i++)if(IT[i].kind==6){float bx=IT[i].x+16-p->x,by=(IT[i].foot-p->y)*1.3f;int nr=hypotf(bx,by)<60;if(nr&&gone[i]>0&&gone[i]<1.5f)gone[i]=1.5f;if(gone[i]>0){gone[i]-=dt;away[i]=fminf(1,away[i]+dt/1.1f);}else{away[i]=fmaxf(0,away[i]-dt/1.5f);}if(nr&&gone[i]<=0&&p->mv){gone[i]=7;awd[i]=bx<0?-1:1;}}
 for(int i=1;i<NM;i++){Man*m=&M[i];float dd=hypotf(p->x-m->x,(p->y-m->y)*1.2f);cool[i]=fmaxf(0,cool[i]-dt);if(hi[i]>0){hi[i]-=dt;step(m,0,0,dt);m->dir=face(m,p);if(hi[i]<=0)cool[i]=6;continue;}if(dd<62&&cool[i]<=0){hi[i]=1.9f;step(m,0,0,dt);m->dir=face(m,p);if(rec){hold=1.0f;p->dir=face(p,m);}continue;}if(m->wait>0){m->wait-=dt;step(m,0,0,dt);if(m->wait<=0){int far=hypotf(m->x-m->ax,m->y-m->ay)<30;m->tx=far?m->bx:m->ax;m->ty=far?m->by:m->ay;}continue;}if(m->tx==0){m->tx=m->bx;m->ty=m->by;}float dx=m->tx-m->x,dy=m->ty-m->y,l=hypotf(dx,dy);float ox_=m->x,oy_=m->y;if(l<8||hypotf(p->x-m->x,p->y-m->y)<34){m->wait=1.5f+rn()*3;if(l<8)m->dir=0;continue;}if(fabsf(dx)>10)step(m,dx/fabsf(dx),cl(dy/40,-.35f,.35f),dt);else step(m,0,dy/fabsf(dy),dt);if(hypotf(m->x-ox_,m->y-oy_)<.1f*dt*m->sp)m->wait=2;}
 static float vx=0,vy=0,ahead=0;float z0=zoom;zoom+=(zoomTo-zoom)*fminf(1,dt*9);if(fabsf(zoomTo-zoom)<.002f)zoom=zoomTo;if(zoom!=z0){float ax=(p->x-cx)/(VW*z0),ay=(p->y-cy)/(VH*z0);cx=cl(p->x-ax*SW,0,WW-SW);cy=p->y-ay*SH;if(!within(p->y))cy=cl(cy,0,WH-SH);}float want=p->mv?(p->dir==2?26:p->dir==1?-26:0):0;ahead+=(want-ahead)*fminf(1,dt*1.3f);
 int in=within(p->y);float gx=cl(p->x+ahead-SW/2,0,WW-SW),gy=cl(p->y-SH*.62f,0,WH-SH);if(in&&cur){const Room*r=&RM[cur-1];float fr=(SW-(r->w-28))/2;gx=SW>r->w-10?r->x+r->w/2-SW/2+(rec?0:cl((big?130:98)*zoom-fr,0,fmaxf(0,fr-6))):cl(p->x-SW/2,r->x+5,r->x+r->w-5-SW);gy=SH>r->h-6?r->y+r->h/2-7-SH/2:cl(p->y-SH*.62f,r->y-4,r->y+r->h-10-SH);}if(T<dt*2||snap){snap=0;cx=gx;cy=gy;vx=vy=0;}cx=spring(cx,gx,&vx,.20f,dt);cy=spring(cy,gy,&vy,.20f,dt);CX=(int)floorf(cx/2)*2;CY=(int)floorf(cy/2)*2;if(CX<0)CX=0;if(CY<0)CY=0;if(getenv("CAMX")){CX=atoi(getenv("CAMX"));CY=0;todTo=tod=atof(getenv("TOD"));lantern=0;rainTo=rain=0;}tod+=cl(todTo-tod,-dt*.30f,dt*.30f);rain+=cl(rainTo-rain,-dt*.8f,dt*.8f);lt+=cl(lantern-lt,-dt*3,dt*3);wet+=cl((rainTo>.5f?1:0)-wet,-dt*.12f,dt*.34f);
 for(int i=0;i<NLA;i++){int want=LA[i].win==3||tod>.30f+.40f*((i*7)%11)/11.f;if(want)lampT[i]+=dt;else lampT[i]=0;float t=lampT[i];float v=want?(t<.08f?.8f:t<.16f?.15f:t<.24f?.9f:t<.32f?.4f:1):0;lampOn[i]+=cl(v-lampOn[i],-dt*14,dt*14);}
 if(rain>.6f){nextF-=dt;if(nextF<0){flash=1;nextF=rec?2.3f:4+rn()*7;}}else nextF=rec?1.1f:2;flash=flash>.01f?flash-dt*(flash>.62f?6:1.9f):0;if(flash>.56f&&flash<.60f)flash+=0;
 for(int i=0;i<420;i++){dr[i].y+=dr[i].v*dt;dr[i].x-=dr[i].v*.20f*dt;if(dr[i].y>H+20||dr[i].v<1){dr[i].x=rn()*(W+200);dr[i].y=dr[i].v<1?rn()*H:-30-rn()*60;dr[i].v=1100+rn()*500;}}
 for(int i=0;i<12;i++){fl[i].a+=dt*(.5f+(i%5)*.14f);fl[i].b+=dt*(.33f+(i%3)*.2f);}}
// paint only the part that will be seen
static void cut(int on){rlDrawRenderBatchActive();if(!on){rlDisableScissorTest();return;}int w=(int)cl(ceilf(SW)+6,0,W),h=(int)cl(ceilf(SH)+6,0,H);rlEnableScissorTest();rlScissor(0,H-h,w,h);}
static float outRain=0;static void draw_(void);static void draw(void){float r0=rain,w0=wet,f0=flash;if(within(M[0].y)){rain=wet=flash=0;}outRain=r0;draw_();rain=r0;wet=w0;flash=f0;}
static void draw_(void){int in=within(M[0].y);collect();cut(1);float nt=sm(.15f,.95f,tod),day=1-nt,fs=flash>0?(flash>.8f?1:flash>.70f?.25f:flash*1.2f):0;if(fs>1)fs=1;
 float sx=.62f+tod*1.5f,sy=.30f;
 BeginTextureMode(rA);ClearBackground(BLACK);BeginShaderMode(sWind);tx(sWind,"tN",tGN);f1(sWind,"time",T);DrawTexture(tG,-CX,-CY,WHITE);EndShaderMode();
 for(int i=0;i<np;i++)if(pic[i].man>=100){Beast*b=&B[pic[i].man-100];if(b->water)continue;int w=(int)(pic[i].d.width*.30f)/2*2,x=(int)(pic[i].d.x+pic[i].d.width/2)/2*2,y=(int)pic[i].foot;Color k={34,16,48,110};DrawRectangle(x-w+6,y-6,w*2-12,2,k);DrawRectangle(x-w,y-4,w*2,6,k);DrawRectangle(x-w+6,y+2,w*2-12,2,k);}else if(pic[i].man>=0){int x=(int)pic[i].d.x+32,y=(int)pic[i].foot;Color k={34,16,48,118};DrawRectangle(x-10,y-6,20,2,k);DrawRectangle(x-14,y-4,28,4,k);DrawRectangle(x-10,y,20,2,k);}
 for(int i=0;i<np;i++){Pic*p=&pic[i];if(p->man>=0)continue;if(!(p->i>=0&&(IT[p->i].low||IT[p->i].kind==2||IT[p->i].kind==4||IT[p->i].kind==10||IT[p->i].kind==9)))DrawEllipse((int)(p->i>=0?(IT[p->i].fx0+IT[p->i].fx1)/2-CX:p->d.x+p->d.width/2),(int)p->foot-2,p->i>=0?(IT[p->i].fx1-IT[p->i].fx0)*.56f:17,p->i>=0?cl((IT[p->i].fx1-IT[p->i].fx0)*.17f,4,13):7,(Color){40,20,50,80});}
 for(int i=0;i<np;i++)if(pic[i].i>=0&&IT[pic[i].i].kind==4)for(int q=1;q<4;q++){Rectangle d=pic[i].d,s_=pic[i].s;d.y+=d.height-60+q*2;d.height=60;d.x+=q;s_.y+=s_.height-60;s_.height=60;DrawTexturePro(pic[i].c,s_,d,(Vector2){0,0},0,(Color){40,20,50,54});}
 for(int i=0;i<np;i++)put(&pic[i],WHITE);EndTextureMode();
 BeginTextureMode(rN);ClearBackground((Color){128,128,0,0});rlDrawRenderBatchActive();rlDisableColorBlend();BeginShaderMode(sShape);tx(sShape,"tN",tGN);DrawTexture(tG,-CX,-CY,(Color){255,255,255,0});EndShaderMode();BeginShaderMode(sShape);tx(sShape,"tN",tN);for(int i=0;i<np;i++){int a=(int)(cl(pic[i].foot,24,1016)/1024*255+.5f);put(&pic[i],(Color){255,255,255,a});}EndShaderMode();rlDrawRenderBatchActive();rlEnableColorBlend();EndTextureMode();
 // who stands where, and how tall
 BeginTextureMode(rO);ClearBackground(BLACK);for(int i=0;i<np;i++){Pic*p=&pic[i];if(p->i<0){DrawEllipse((int)(p->d.x+p->d.width/2),(int)p->foot-4,p->man>=100?p->d.width*.22f:11,p->man>=100?4:6,(Color){62,0,0,255});continue;}const Item*t=&IT[p->i];if(t->low||t->kind==2||t->kind==3||t->kind==9)continue;float d=t->kind==4?84:t->kind==1?70:9;int h=(int)cl(t->h,10,200);if(t->kind==1&&t->w<120&&t->h>120)d=26;DrawRectangle(t->fx0+1-CX,(int)(t->foot-CY-d-1),t->fx1-t->fx0-2,(int)d,(Color){h,0,0,255});}EndTextureMode();
 BeginTextureMode(rS);ClearBackground(BLACK);BeginShaderMode(sFlat);if(!in)for(int i=0;i<np;i++)if(!(pic[i].i>=0&&(IT[pic[i].i].kind==2||IT[pic[i].i].kind==5||(IT[pic[i].i].low&&pic[i].d.height<12))))lean(&pic[i],fs>.05f&&nt>.5f?-.7f:sx,fs>.05f&&nt>.5f?.22f:sy);EndShaderMode();if(in){DrawRectangle(0,0,W,H,WHITE);float X=RM[cur?cur-1:0].x+(cur?RM[cur-1].win:0)-CX-176+0,Y=RM[cur?cur-1:0].y-CY;if(cur&&RM[cur-1].win)for(int c=0;c<2;c++)for(int q=0;q<2;q++){int x0=(int)X+206+c*37+q*16,y0=(int)Y+232+q*40;for(int k=0;k<36;k+=2)DrawRectangle(x0+(k/5)*2,y0+k,32,2,(Color){(unsigned char)(255*cl(outRain,0,1)),(unsigned char)(255*cl(outRain,0,1)),(unsigned char)(255*cl(outRain,0,1)),255});}for(int i=0;i<np;i++)if(pic[i].man>=0)lean(&pic[i],.35f,-.16f);}EndTextureMode();
 BeginTextureMode(rL);ClearBackground(BLACK);BeginBlendMode(BLEND_ADDITIVE);float dim=1-.12f*rain;
 for(int i=0;i<NLA;i++){int w=LA[i].win;float lx=LA[i].x-CX,ly=LA[i].y-CY,R=LA[i].r*(w?1:1.12f);if(lx<-R||lx>W+R||ly-LA[i].h>H+R||ly<-R)continue;float f=lampOn[i]*(1+(w==3?.13f:.05f)*sinf(T*9+i*3)+(w==3?.10f:.04f)*sinf(T*23+i))*dim;float e=w==1?.44f:w==2?.98f:w==3?1.05f*(.35f+.65f*nt):1.45f;lamp(lx,ly,LA[i].h,R,1.0f*e*f,(w==3?.48f:.62f)*e*f,(w==3?.14f:.27f)*e*f);}
 Man*p=&M[0];float hx=roundf(p->x)-CX+(p->dir==1?-20:p->dir==2?20:p->dir==0?14:-14),hy=roundf(p->y)-CY+(p->dir==3?-6:7),sw=p->mv?sinf(p->gait*6.283f*2)*3:sinf(T*1.6f);if(lt>.02f)lamp(hx+sw,hy,30,250,1.5f*lt,.86f*lt,.36f*lt);
 if(getenv("GLOW"))for(int i=0;i<NGL;i++){float x=GL[i][0]-CX,y=GL[i][1]-CY,b=.75f+.25f*sinf(T*1.6f+i*1.7f);if(x<-80||x>W+80||y<-80||y>H+80)continue;int k=(i+1)%3;lamp(x,y+4,16,110,(k==0?.15f:k==1?1.1f:.5f)*b,(k==0?1.2f:k==1?.35f:1.2f)*b,(k==0?1.2f:k==1?1.2f:.4f)*b);}
 float ff=in?0:sm(.6f,1,tod)*(1-rain);if(ff>.02f)for(int i=0;i<12;i++){float x=fmodf(70+i*263+2240-CX+sinf(fl[i].a)*46,1360)-40,y=430+(i*181)%360-CY+cosf(fl[i].b*1.3f)*30,b=ff*(.55f+.45f*sinf(fl[i].a*5+i));lamp(x,y+22,22,58,.42f*b,.72f*b,.16f*b);}
 EndBlendMode();EndTextureMode();
 float A[3]={lerpf(.70f,.28f,nt),lerpf(.70f,.33f,nt),lerpf(.76f,.70f,nt)},U[3]={lerpf(.54f,.16f,nt),lerpf(.53f,.22f,nt),lerpf(.42f,.46f,nt)},du=4*nt*day;U[0]+=du*.34f;U[1]+=du*.02f;U[2]-=du*.10f;A[2]+=du*.06f;float rd=1-.28f*rain*day;for(int i=0;i<3;i++){A[i]*=lerpf(1,i==2?1.14f:1.10f,rain);A[i]*=rd;U[i]*=1-.55f*rain;}A[0]+=fs*.34f;A[1]+=fs*.40f;A[2]+=fs*.52f;U[0]+=fs*.9f;U[1]+=fs*1.05f;U[2]+=fs*1.3f;
 if(in){float g=1-.25f*outRain;float a_[3]={lerpf(.98f,.46f,nt),lerpf(.94f,.40f,nt),lerpf(.90f,.54f,nt)},u_[3]={lerpf(.54f,.16f,nt),lerpf(.47f,.18f,nt),lerpf(.32f,.32f,nt)};for(int i=0;i<3;i++){A[i]=a_[i]*lerpf(1,i==2?.98f:.90f,outRain*day);U[i]=u_[i]*g*(1-.35f*outRain);}A[0]+=du*.08f;U[0]+=du*.25f;}
 float dx=fs>.05f&&nt>.5f?.55f:-.70f,dy=.42f,dz=.58f;
 BeginTextureMode(rC);BeginShaderMode(sComp);tx(sComp,"tN",rN.texture);tx(sComp,"tB",rS.texture);tx(sComp,"tC",rL.texture);f3(sComp,"amb",A[0],A[1],A[2]);f3(sComp,"sun",U[0],U[1],U[2]);f3(sComp,"dir",dx,dy,dz);float on=0;for(int i=0;i<NLA;i++)on+=lampOn[i]/NLA;f1(sComp,"lampOn",on);f1(sComp,"wet",wet);f1(sComp,"day",day);f1(sComp,"inn",in);full(rA.texture,W,H);EndShaderMode();EndTextureMode();
 // soft copy of the lights for wet ground to catch, then again for the glow
 cut(0);
 BeginTextureMode(rB);BeginShaderMode(sBright);full(rC.texture,320,180);EndShaderMode();EndTextureMode();float a[2]={1.f/320,0},b[2]={0,1.f/180};BeginTextureMode(rB2);BeginShaderMode(sBlur);su(sBlur,"st",a,SHADER_UNIFORM_VEC2);full(rB.texture,320,180);EndShaderMode();EndTextureMode();BeginTextureMode(rB);BeginShaderMode(sBlur);su(sBlur,"st",b,SHADER_UNIFORM_VEC2);full(rB2.texture,320,180);EndShaderMode();EndTextureMode();
 cut(1);
 BeginTextureMode(rR);BeginShaderMode(sWater);tx(sWater,"tN",rN.texture);tx(sWater,"tB",tW);tx(sWater,"tC",rB.texture);{float v[2]={CX,CY};su(sWater,"cam",v,SHADER_UNIFORM_VEC2);}f1(sWater,"time",T);f1(sWater,"wet",wet);f1(sWater,"rain",rain);f3(sWater,"amb",A[0],A[1],A[2]);full(rC.texture,W,H);EndShaderMode();
 for(int i=1;i<NM+NB;i++){int bb=i>=NM;float hh=bb?B[i-NM].hi:hi[i];if(hh>0&&hh<1.72f){static const char*HB[]={".........",".oo...oo.",".oxo.oxo.","oxwxoxxxo","oxwxxxxxo","oxxxxxxxo",".oxxxxxo.","..oxxxo..","...oxo...","....o...."};float u=1.72f-hh;int up=u<.07f?-6:u<.14f?2:((int)(u*2.6f)%2?0:-2);int x=(int)roundf(bb?B[i-NM].x+(B[i-NM].right?1:-1)*(BW[B[i-NM].k][2]*.24f):M[i].x)-CX-9,y=(int)roundf(bb?B[i-NM].y:M[i].y)-CY-(bb?BW[B[i-NM].k][3]+16:88)-up;for(int b=0;b<10;b++)for(int a=0;a<9;a++){char c=HB[b][a];if(c=='.')continue;DrawRectangle(x+a*2,y+b*2,2,2,c=='o'?(Color){90,20,50,255}:c=='w'?(Color){255,214,214,255}:b>5?(Color){222,52,84,255}:(Color){255,86,104,255});}}}
 // sprinklers throw drops in a slow turning ring
 if(rain<.3f)for(int i=0;i<NSPK;i++)for(int k=0;k<26;k++){float a=T*1.1f+(k%2)*3.1416f-(k/2)*.045f,u=fmodf(T*1.9f+k*.077f,1),R=46*u;float x=SPK[i][0]-CX+cosf(a)*R,y=SPK[i][1]-CY+sinf(a)*R*.55f-34*4*u*(1-u)*.42f-20*(1-u);DrawRectangle((int)(x/2)*2,(int)(y/2)*2,2,k%3?2:4,(Color){(unsigned char)(225*cl(A[0]+U[0],0,1)),(unsigned char)(244*cl(A[1]+U[1],0,1)),255,(unsigned char)(200*(1-u*.6f))});}
 for(int i=0;i<NB;i++)if(B[i].water){int x=(int)roundf(B[i].x)-CX,y=(int)roundf(B[i].y)-CY,q=(int)(T*3+i)%3*2;Color c={210,240,255,120};DrawRectangle((x-14-q)/2*2,y/2*2,8,2,c);DrawRectangle((x+6+q)/2*2,y/2*2,8,2,c);}
 if(lt>.02f){int x=(int)hx+(int)roundf(sw),y=(int)hy-30;Color g={255,214,120,255};if(p->dir!=3){DrawRectangle(x-2,y-10,4,4,(Color){58,34,26,255});DrawRectangle(x-6,y-6,12,14,(Color){58,34,26,255});DrawRectangle(x-4,y-4,8,10,g);DrawRectangle(x-2,y-2,4,6,(Color){255,246,206,255});}}
 if(ff>.02f)for(int i=0;i<12;i++){float x=fmodf(70+i*263+2240-CX+sinf(fl[i].a)*46,1360)-40,y=430+(i*181)%360-CY+cosf(fl[i].b*1.3f)*30,v=ff*(.55f+.45f*sinf(fl[i].a*5+i));DrawRectangle((int)(x/2)*2,(int)(y/2)*2,4,4,(Color){228,255,140,(unsigned char)(v*255)});}
 if(!in)for(int i=0;i<NSMK;i++)for(int k=0;k<9;k++){float a=fmodf(T*.16f+k/9.f+i*.37f,1),x=SMK[i][0]-CX+a*34+sinf(a*7+k*2+i)*6*a,y=SMK[i][1]-CY-a*96,v=(1-a)*(a<.08f?a/.08f:1)*.62f;v=ceilf(v*4)/4*.8f;int z=(int)(3+a*9)*2;if(x<-30||x>W+30)continue;Color c={(unsigned char)(255*cl(A[0]*1.25f+.12f*day,0,1)),(unsigned char)(255*cl(A[1]*1.25f+.08f*day,0,1)),(unsigned char)(255*cl(A[2]*1.15f+.04f*day,0,1)),(unsigned char)(v*215)};int X=(int)(x/2)*2,Y=(int)(y/2)*2;DrawRectangle(X-z/2+2,Y-z/2,z-4,z,c);DrawRectangle(X-z/2,Y-z/2+2,2,z-4,c);DrawRectangle(X+z/2-2,Y-z/2+2,2,z-4,c);}
 if(rain>.02f)for(int i=0;i<(int)(420*rain);i++){float l=22+(i%5)*6;Color c={176,200,240,(unsigned char)(54+(i%4)*22)};for(int k=0;k<4;k++)DrawRectangle((int)((dr[i].x-l*.2f*k/4)/2)*2,(int)(dr[i].y+l*k/4),2,(int)(l/4)+1,c);}
 if(in&&cur){const Room*r=&RM[cur-1];float X=r->x-CX,Y=r->y-CY;Color k={0,0,0,255};DrawRectangle(0,0,(int)X+13,H,k);DrawRectangle((int)X+r->w-13,0,W,H,k);DrawRectangle(0,0,W,(int)Y-26,k);DrawRectangle(0,(int)Y+r->h-17,W,H,k);X+=r->win-176;if(outRain>.25f&&r->win)for(int i=0;i<9;i++){float u=fmodf(i*.41f+T*2.1f,1);DrawRectangle((int)X+194+(i*13)%25-(int)(u*4),(int)Y+36+(int)(u*30),1,5,(Color){190,225,255,(unsigned char)(150*outRain)});}}
 if(in&&cur&&RM[cur-1].win&&day>.3f&&outRain<.5f)for(int i=0;i<12;i++){float u=fmodf(i*.37f+T*(.012f+.004f*(i%3)),1),x=RM[cur-1].x+RM[cur-1].win-176-CX+196+u*110+sinf(T*.5f+i)*6,y=RM[cur-1].y-CY+160+fmodf(i*47+T*(3+i%3),150);DrawRectangle((int)(x/2)*2,(int)(y/2)*2,2,2,(Color){255,240,190,(unsigned char)(150*day*(.5f+.5f*sinf(T*1.3f+i*2)))});}
 if(!in&&day>.3f&&rain<.5f)for(int i=0;i<34;i++){float x=fmodf(i*197+T*(8+i%7)+4480-CX,1280),y=fmodf(i*131+sinf(T*.6f+i)*18+T*5,700);DrawRectangle((int)(x/2)*2,(int)(y/2)*2,i%3?2:4,i%3?2:4,(Color){255,226,150,(unsigned char)(120*day*(.5f+.5f*sinf(T*1.7f+i)))});}
 EndTextureMode();
 cut(0);
 BeginTextureMode(rB);BeginShaderMode(sBright);full(rR.texture,320,180);EndShaderMode();EndTextureMode();for(int k=1;k<4;k+=2){a[0]=k/320.f;b[1]=k/180.f;BeginTextureMode(rB2);BeginShaderMode(sBlur);su(sBlur,"st",a,SHADER_UNIFORM_VEC2);full(rB.texture,320,180);EndShaderMode();EndTextureMode();BeginTextureMode(rB);BeginShaderMode(sBlur);su(sBlur,"st",b,SHADER_UNIFORM_VEC2);full(rB2.texture,320,180);EndShaderMode();EndTextureMode();}
 cut(1);
 BeginTextureMode(rF);BeginShaderMode(sLast);tx(sLast,"tB",rB.texture);f1(sLast,"time",T);f1(sLast,"plain",getenv("CAMX")!=0);f1(sLast,"ray",getenv("CAMX")?0:sm(.55f,0,tod)*(1-rain));f1(sLast,"flash",fs);f1(sLast,"night",nt);full(rR.texture,W,H);EndShaderMode();
 EndTextureMode();cut(0);BeginTextureMode(rU);ClearBackground((Color){0,0,0,0});
 if(!rec){Font F=big?fb:fo;float fz=big?24:16;for(int i=0;i<3;i++){Rectangle r=btn(i);int o=i==0?todTo>.5f:i==1?rainTo>.5f:lantern;DrawRectangleRec((Rectangle){r.x+4,r.y,r.width-8,r.height},(Color){58,28,20,255});DrawRectangleRec((Rectangle){r.x,r.y+4,r.width,r.height-8},(Color){58,28,20,255});DrawRectangleRec((Rectangle){r.x+4,r.y+4,r.width-8,r.height-8},o?(Color){255,214,120,255}:(Color){236,206,160,255});Vector2 z=MeasureTextEx(F,LB[i],fz,1);DrawTextEx(F,LB[i],(Vector2){roundf(r.x+r.width/2-z.x/2),roundf(r.y+r.height/2-z.y/2)},fz,1,(Color){58,28,20,255});}
  if(joy){DrawRing(st0,40,46,0,360,28,(Color){255,246,220,120});}
  {static float t0=-1;int in=within(M[0].y);if(seen==1){seen=2;t0=T;}const char*s=0,*s2=0;if(T<12&&!seen){s="Walk up to an animal to say hi";s2=big?"Drag to walk, pinch to zoom":"Arrow keys to walk, mouse wheel to zoom";}
   if(seen&&T-t0<5&&in){const char*q[2]={"Walk down","to leave"};int w_=big?126:92;DrawRectangle((int)VW-8-w_,(int)VH-(int)(fz*2+30),w_,(int)(fz*2+22),(Color){30,16,30,225});for(int i=0;i<2;i++){Vector2 z=MeasureTextEx(F,q[i],fz,1);DrawTextEx(F,q[i],(Vector2){roundf(VW-8-w_/2-z.x/2),VH-fz*2-21+i*(fz+4)},fz,1,(Color){255,240,208,255});}}
   if(s){Vector2 z=MeasureTextEx(F,s,fz,1),z2=MeasureTextEx(F,s2,fz,1);float w_=fmaxf(z.x,z2.x),h_=fz*2+22;DrawRectangle((int)(VW/2-w_/2-20),(int)(VH-h_-10),(int)w_+40,(int)h_,(Color){30,16,30,225});DrawTextEx(F,s,(Vector2){roundf(VW/2-z.x/2),VH-h_-2},fz,1,(Color){255,214,120,255});DrawTextEx(F,s2,(Vector2){roundf(VW/2-z2.x/2),VH-h_+fz+4},fz,1,(Color){255,240,208,255});}}}
 EndTextureMode();}
static Man*p0(void){return&M[0];}
static void show(float x,float y,float k){float fx=cx-CX,fy=cy-CY,S[2]={W,H};BeginShaderMode(sSharp);su(sSharp,"S",S,SHADER_UNIFORM_VEC2);f1(sSharp,"k",k/zoom);DrawTexturePro(rF.texture,(Rectangle){fx,H-fy-SH,SW,-SH},(Rectangle){x,y,VW*k,VH*k},(Vector2){0,0},0,WHITE);EndShaderMode();if(dark>0){float a=cl(ceilf(dark*5)/5,0,1);DrawRectangle((int)x,(int)y,(int)(VW*k)+1,(int)(VH*k)+1,(Color){14,10,18,(unsigned char)(a*255)});}if(!rec)DrawTexturePro(rU.texture,(Rectangle){0,0,VW,-VH},(Rectangle){x,y,VW*k,VH*k},(Vector2){0,0},0,WHITE);}
static void frame(void){float dt=cl(GetFrameTime(),0,.05f);{static const float HZ[]={144,120,90,75,60,50,30};for(int i=0;i<7;i++)if(fabsf(dt*HZ[i]-1)<.09f){dt=1/HZ[i];break;}}
#ifdef PLATFORM_WEB
 int cw=winW(),ch=winH();if(cw!=GetScreenWidth()||ch!=GetScreenHeight())SetWindowSize(cw,ch);big=fminf(cw/(float)VW,ch/(float)VH)/dens()<1.45f;
#endif
 sc=fminf(GetScreenWidth()/(float)VW,GetScreenHeight()/(float)VH);ox=floorf((GetScreenWidth()-VW*sc)/2);oy=floorf((GetScreenHeight()-VH*sc)/2);think(dt);draw();BeginDrawing();ClearBackground(within(M[0].y)?BLACK:(Color){14,10,18,255});show(ox,oy,sc);EndDrawing();}
int main(int n,char**v){int f0=0,f1_=0,fps=30;const char*out=0;if(n>4){rec=1;f0=atoi(v[1]);f1_=atoi(v[2]);fps=atoi(v[3]);out=v[4];}
#ifndef PLATFORM_WEB
 SetTraceLogLevel(LOG_WARNING);
#endif
 SetConfigFlags(FLAG_WINDOW_RESIZABLE);InitWindow(VW,VH,"Banana Creek, raylib farm trial");
#ifdef PLATFORM_WEB
 ptrOn();
#endif

 tA=LoadTexture("a/atlas.png");tN=LoadTexture("a/atlasn.png");tG=LoadTexture("a/ground.png");tGN=LoadTexture("a/groundn.png");tW=LoadTexture("a/water.png");fo=LoadFontEx("a/font.ttf",16,0,0);fb=LoadFontEx("a/font.ttf",24,0,0);SetTextureFilter(fb.texture,TEXTURE_FILTER_POINT);SetTextureFilter(fo.texture,TEXTURE_FILTER_POINT);
 rA=mk(W,H,TEXTURE_FILTER_POINT);rN=mk(W,H,TEXTURE_FILTER_POINT);rO=mk(W,H,TEXTURE_FILTER_POINT);rS=mk(W,H,TEXTURE_FILTER_POINT);rL=mk(W,H,TEXTURE_FILTER_POINT);rC=mk(W,H,TEXTURE_FILTER_POINT);rR=mk(W,H,TEXTURE_FILTER_POINT);rF=mk(W,H,TEXTURE_FILTER_BILINEAR);rU=mk(VW,VH,TEXTURE_FILTER_POINT);if(rec)rX=mk(VW*3,VH*3,TEXTURE_FILTER_POINT);sSharp=LoadShaderFromMemory(0,FS_SHARP);rB=mk(320,180,TEXTURE_FILTER_BILINEAR);rB2=mk(320,180,TEXTURE_FILTER_BILINEAR);
 sShape=LoadShaderFromMemory(0,FS_SHAPE);sFlat=LoadShaderFromMemory(0,FS_FLAT);sLamp=LoadShaderFromMemory(0,FS_LAMP);sComp=LoadShaderFromMemory(0,FS_COMP);sWater=LoadShaderFromMemory(0,FS_WATER);sBright=LoadShaderFromMemory(0,FS_BRIGHT);sBlur=LoadShaderFromMemory(0,FS_BLUR);sLast=LoadShaderFromMemory(0,FS_LAST);sWind=LoadShaderFromMemory(0,FS_WIND);
 for(int i=0;i<12;i++){fl[i].a=i*2.1f;fl[i].b=i*1.7f;}for(int i=0;i<420;i++){dr[i].x=rn()*(W+200);dr[i].y=rn()*H;dr[i].v=1100+rn()*500;}
#ifdef PLATFORM_WEB
 emscripten_set_main_loop(frame,0,1);
#else
 if(rec){FILE*f=fopen(out,"wb");int every=n>5?atoi(v[5]):1;for(int i=0;i<f1_;i++){think(1.f/fps);if(i<f0||(i-f0)%every)continue;draw();if(getenv("TRACE"))fprintf(stderr,"%d %.3f %.3f %.3f\n",i,cx,p0()->x-cx,roundf(p0()->x)-cx);BeginTextureMode(rX);show(0,0,3);EndTextureMode();Image im=LoadImageFromTexture(rX.texture);ImageFlipVertical(&im);ImageFormat(&im,PIXELFORMAT_UNCOMPRESSED_R8G8B8);fwrite(im.data,1,VW*VH*27,f);UnloadImage(im);if(IsWindowReady())PollInputEvents();}fclose(f);}
 else{SetTargetFPS(60);while(!WindowShouldClose())frame();}CloseWindow();
#endif
 return 0;}
