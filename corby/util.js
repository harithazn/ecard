import * as THREE from 'three';

export function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const hash = (x, y, z) => {
  let h = Math.imul(x, 374761393) ^ Math.imul(y, 668265263) ^ Math.imul(z, 2147483647 - 1274126177);
  h = Math.imul(h ^ (h >>> 13), 1274126177);
  return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
};
const fade = t => t * t * t * (t * (t * 6 - 15) + 10);
export const lerp = (a, b, t) => a + (b - a) * t;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };

// value noise in [-1, 1]
export function noise(x, y, z = 0) {
  const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z);
  const u = fade(x - X), v = fade(y - Y), w = fade(z - Z);
  const f = k => lerp(
    lerp(hash(X, Y, k), hash(X + 1, Y, k), u),
    lerp(hash(X, Y + 1, k), hash(X + 1, Y + 1, k), u), v);
  return (w === 0 ? f(Z) : lerp(f(Z), f(Z + 1), w)) * 2 - 1;
}
export function fbm(x, y, z = 0, oct = 4) {
  let s = 0, a = 0.5;
  for (let i = 0; i < oct; i++) { s += a * noise(x, y, z); x = x * 2.03 + 17.1; y = y * 2.03 + 5.3; z *= 2.03; a *= 0.5; }
  return s;
}

// Growable triangle soup with per-vertex colour.
export class Builder {
  constructor() { this.p = []; this.c = []; this.i = []; }
  vert(x, y, z, r, g, b) { this.p.push(x, y, z); this.c.push(r, g, b, 1); return this.p.length / 3 - 1; }
  tri(a, b, c) { this.i.push(a, b, c); }
  quad(a, b, c, d) { this.i.push(a, b, c, a, c, d); }
  // tube along points with a radius function
  tube(pts, radius, sides, color) {
    const n = pts.length, up = new THREE.Vector3(0.13, 0.2, 0.97).normalize();
    const T = new THREE.Vector3(), A = new THREE.Vector3(), B = new THREE.Vector3();
    let prev = -1;
    for (let k = 0; k < n; k++) {
      T.subVectors(pts[Math.min(n - 1, k + 1)], pts[Math.max(0, k - 1)]).normalize();
      A.crossVectors(T, up).normalize(); B.crossVectors(T, A);
      const start = this.p.length / 3;
      for (let s = 0; s < sides; s++) {
        const th = s / sides * Math.PI * 2, r = radius(k / (n - 1), th), c = color(k / (n - 1), th);
        const cs = Math.cos(th) * r, sn = Math.sin(th) * r;
        this.vert(pts[k].x + A.x * cs + B.x * sn, pts[k].y + A.y * cs + B.y * sn, pts[k].z + A.z * cs + B.z * sn, ...c);
      }
      if (prev >= 0) for (let s = 0; s < sides; s++) {
        const t = (s + 1) % sides;
        this.quad(prev + s, prev + t, start + t, start + s);
      }
      prev = start;
    }
  }
  geometry() {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(this.p), 3));
    g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(this.c), 4));
    g.setIndex(new THREE.BufferAttribute(new Uint32Array(this.i), 1));
    g.computeVertexNormals();
    return g;
  }
}
