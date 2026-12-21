// Physically plausible-looking sky with ray-marched cumulus, baked to an equirectangular map.
import * as THREE from 'three';

export const SUN = new THREE.Vector3(-0.62, 0.72, 0.50).normalize();

const frag = `
precision highp float; varying vec2 vUv; uniform vec3 sun;
float h(vec3 p){ p=fract(p*vec3(.1031,.1030,.0973)); p+=dot(p,p.yxz+33.33); return fract((p.x+p.y)*p.z); }
float n(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),
             mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fbm(vec3 p,int o){ float s=0.,a=.5; for(int i=0;i<7;i++){ if(i>=o)break; s+=a*n(p); p=p*2.07+vec3(3.1,1.7,5.3); a*=.5; } return s; }
// layer from 1.0 to 2.3 km
float dens(vec3 p,int o){
  float y=(p.y-1.)/1.3; if(y<0.||y>1.) return 0.;
  float cover=n(vec3(p.x*.17+4.2,0.,p.z*.17+1.6))*.65+n(vec3(p.x*.45,7.,p.z*.45))*.35;
  float shape=smoothstep(.0,.06,y)*(1.-smoothstep(.15,1.,y));
  return clamp((fbm(p*1.55,o)+cover*.75-1.21+shape*.34)*4.5,0.,1.)*smoothstep(0.,.05,y);
}
void main(){
  float th=(1.-vUv.y)*3.14159265, ph=(vUv.x-.5)*6.2831853;
  vec3 d=vec3(cos(ph)*sin(th),cos(th),sin(ph)*sin(th));
  float up=max(d.y,0.), mu=dot(d,sun);
  vec3 sky=mix(vec3(.58,.80,1.0),vec3(.17,.43,.88),1.-exp(-up*5.5));
  sky=mix(sky,vec3(.07,.24,.66),smoothstep(.25,1.,up));
  sky+=vec3(1.,.9,.72)*(.32*pow(max(mu,0.),24.)+1.4*pow(max(mu,0.),600.));
  vec3 col=sky;
  if(d.y>.012){
    float t0=1./d.y,t1=min(2.3/d.y,t0+16.),dt=(t1-t0)/72.,T=1.; vec3 L=vec3(0.);
    float t=t0+dt*h(vec3(gl_FragCoord.xy,1.));
    for(int i=0;i<72;i++){
      vec3 p=d*t; float r=dens(p,6);
      if(r>.01){
        float od=0.; for(int k=1;k<=5;k++) od+=dens(p+sun*(.07*float(k)),4)*.07;
        float y=clamp((p.y-1.)/1.3,0.,1.);
        vec3 lit=vec3(1.,.965,.90)*2.5*(exp(-od*9.)*.8+exp(-od*1.6)*.3)*(1.-.45*exp(-r*7.))+mix(vec3(.40,.49,.62),vec3(.62,.75,.95),y)*1.05;
        float a=1.-exp(-r*dt*13.); L+=T*a*lit; T*=1.-a; if(T<.01)break;
      }
      t+=dt;
    }
    float haze=exp(-t0*.085); col=mix(sky,L+T*sky,haze);
  }
  if(d.y<0.) col=mix(vec3(.60,.76,.90),vec3(.45,.40,.32),smoothstep(0.,-.1,d.y));
  float disc=smoothstep(cos(.0125),cos(.0105),mu); col+=vec3(1.,.90,.75)*31000.*disc;
  gl_FragColor=vec4(col,1.);
}`;

export function bakeSky(renderer, W = 4096) {
  const H = W / 2, out = new Float32Array(W * H * 4), rows = 64;
  const mat = new THREE.ShaderMaterial({ fragmentShader: frag, vertexShader: 'varying vec2 vUv; uniform vec2 band; void main(){ vUv=vec2(uv.x,mix(band.x,band.y,uv.y)); gl_Position=vec4(position.xy,0.,1.); }', uniforms: { sun: { value: SUN }, band: { value: new THREE.Vector2() } } });
  const scene = new THREE.Scene(), cam = new THREE.Camera(); scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat));
  scene.children[0].frustumCulled = false;
  const rt = new THREE.WebGLRenderTarget(W, rows, { type: THREE.FloatType, depthBuffer: false });
  for (let y = 0; y < H; y += rows) {
    mat.uniforms.band.value.set(y / H, (y + rows) / H);
    renderer.setRenderTarget(rt); renderer.render(scene, cam);
    renderer.readRenderTargetPixels(rt, 0, 0, W, rows, out.subarray(y * W * 4, (y + rows) * W * 4));
  }
  renderer.setRenderTarget(null); rt.dispose(); mat.dispose();
  const tex = new THREE.DataTexture(out, W, H, THREE.RGBAFormat, THREE.FloatType);
  tex.mapping = THREE.EquirectangularReflectionMapping; tex.wrapS = THREE.RepeatWrapping;
  tex.minFilter = tex.magFilter = THREE.LinearFilter; tex.needsUpdate = true;
  return tex;
}
