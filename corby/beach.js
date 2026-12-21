// Beach, sea, palms and props. Units are centimetres; the camera looks along -z.
import * as THREE from 'three';
import { Builder, clamp, fbm, lerp, noise, rng, smooth } from './util.js';

const SEA = -95, EYE_Z = 34;
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const seaward = (x, z) => x * 0.985 - z * 0.21 + noise(z * 0.0011, 3) * 55 * smooth(200, 2000, -z);
const mat = (o = {}) => new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.95, specularIntensity: 0.35, side: THREE.DoubleSide, ...o });

const steps = [];
{ let x = -14, z = -75; const r = rng(3); for (let k = 0; k < 26; k++) { steps.push([x + (k % 2 ? 9 : -9) + r() * 4, z, 0.12 + r() * 0.2]); z -= 62 + r() * 8; x -= 2 + r() * 7; } }

export function groundHeight(x, z) {
  const s = seaward(x, z), d = Math.hypot(x, z);
  let y = -0.42 * smooth(10, 200, s) * Math.max(0, s - 20) + 0.09 * Math.max(0, -s - 260);
  y += fbm(x * 0.028, z * 0.028, 0, 3) * 2.4 * smooth(4, 40, d) * (1 - 0.6 * smooth(80, 300, d)) + fbm(x * 0.11, z * 0.11, 4, 3) * 0.95;
  const ripple = Math.sin(x * 0.55 + z * 1.0 + fbm(x * 0.07, z * 0.07, 8, 3) * 7);
  y += ripple * 0.13 * (0.5 + 0.5 * noise(x * 0.05, z * 0.05, 2)) * (1 - smooth(300, 900, d));
  y += 0.5 * Math.exp(-(((x) / 4.2) ** 2 + ((z - 0.2) / 1.7) ** 2)) + 0.8 * Math.exp(-(((x - 3.6) / 7) ** 2 + ((z + 8.5) / 6) ** 2));
  for (const [fx, fz, a] of steps) {
    const dx = x - fx, dz = z - fz; if (Math.abs(dx) > 30 || Math.abs(dz) > 30) continue;
    const u = (dx * Math.cos(a) - dz * Math.sin(a)) / 5.2, v = (dx * Math.sin(a) + dz * Math.cos(a)) / 13, q = Math.sqrt(u * u + v * v);
    y += -3.6 * (1 - smooth(0.55, 1.05, q)) + 1.1 * Math.exp(-(((q - 1.25) / 0.25) ** 2));
  }
  return y;
}

function grid(columns, rows, place) {
  const n = columns.length, pos = new Float32Array(n * rows.length * 3), col = new Float32Array(n * rows.length * 4), idx = [];
  let k = 0, m = 0; const out = [0, 0, 0, 0, 0, 0];
  for (let j = 0; j < rows.length; j++) for (let i = 0; i < n; i++, k += 3, m += 4) {
    place(columns[i], rows[j], out);
    pos.set(out.slice(0, 3), k); col.set(out.slice(3), m); col[m + 3] = 1;
    if (i && j) { const a = j * n + i; idx.push(a - n - 1, a - n, a, a - n - 1, a, a - 1); }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 4));
  g.setIndex(new THREE.BufferAttribute(new Uint32Array(idx), 1)); g.computeVertexNormals();
  return g;
}
// Polar grid around the camera: roughly constant density on screen.
function angles(fine, half) {
  const a = []; for (let t = -half; t <= half; t += fine) a.push(t);
  for (let t = half + 0.02; t < 2 * Math.PI - half; t += 0.045) a.push(t); a.push(2 * Math.PI - half); return a;
}
function radii(r0, r1, step) { const a = []; for (let r = r0; r < r1; r *= 1 + step) a.push(r); return a; }

function sand(q) {
  const rand = rng(11);
  const tint = [[0.70, 0.55, 0.38], [0.78, 0.66, 0.50], [0.60, 0.43, 0.27], [0.86, 0.80, 0.70], [0.30, 0.22, 0.16]];
  const g = grid(angles(0.0010 / q, 0.36), radii(7, 9000, 0.0027 / q), (t, r, o) => {
    const x = Math.sin(t) * r, z = EYE_Z - Math.cos(t) * r;
    const near = 1 - smooth(60, 260, r), s = seaward(x, z);
    let y = groundHeight(x, z);
    y += (rand() - 0.5) * 0.045 * near * Math.min(1, r / 24) + noise(x * 5, z * 5, 1) * 0.035 * near;
    const pick = rand(), c = tint[pick < 0.45 ? 0 : pick < 0.74 ? 1 : pick < 0.91 ? 2 : pick < 0.975 ? 3 : 4];
    const wet = smooth(SEA + 22, SEA + 6, y + noise(z * 0.02, x * 0.02, 5) * 5);
    const patch = 0.93 + 0.12 * fbm(x * 0.02, z * 0.02, 6, 3), m = lerp(0.35, 1, near);
    o[0] = x; o[1] = y; o[2] = z;
    for (let i = 0; i < 3; i++) o[3 + i] = lerp(tint[0][i] * 1.03, c[i], m) * 0.84 * patch * lerp(1, 0.48, wet);
    if (s < -420) { const v = smooth(-420, -560, s); o[3] = lerp(o[3], 0.12, v); o[4] = lerp(o[4], 0.13, v); o[5] = lerp(o[5], 0.05, v); }
  });
  return new THREE.Mesh(g, mat());
}

function sea(q) {
  const foamN = (x, z) => fbm(x * 0.021, z * 0.013, 2, 5);
  const g = grid(angles(0.0016 / q, 0.36), radii(300, 400000, 0.0035 / q), (t, r, o) => {
    const x = Math.sin(t) * r, z = EYE_Z - Math.cos(t) * r, s = seaward(x, z), depth = s - 246;
    const cell = r * 0.0035;
    let y = SEA;
    const wave = (kx, kz, A, L) => { if (L > cell * 2.5) y += A * Math.sin((x * kx + z * kz) * 6.283 / L + 3 * noise(x / L * 0.35, z / L * 0.35, L)) * smooth(cell * 2.5, cell * 6, L); };
    const off = smooth(0, 700, depth);
    wave(0.97, -0.2, 5 * off, 420); wave(0.8, -0.6, 3 * off, 190); wave(0.9, 0.4, 1.5 * (0.3 + off), 83); wave(0.4, -0.9, 0.9, 41); wave(0.95, 0.1, 0.5, 23); wave(-0.5, 0.85, 0.3, 13);
    // two small breakers rolling in
    let foam = 0;
    for (const [at, H] of [[230, 15], [760, 22]]) {
      const e = depth - at - noise(z * 0.004, at) * 70, h = H * (0.65 + 0.35 * noise(z * 0.006, at + 9));
      y += h * Math.exp(-((e / (e < 0 ? 26 : 80)) ** 2));
      foam = Math.max(foam, smooth(-150, -12, e) * smooth(30, -4, e) * smooth(-0.22, 0.16, foamN(x, z) + (e > -45 ? 0.3 : 0)));
    }
    foam = Math.max(foam, smooth(75, 5, depth + noise(z * 0.012, 2) * 30) * smooth(-0.3, 0.05, foamN(x * 1.6, z * 1.6)));
    const d1 = smooth(0, 900, depth), d2 = smooth(700, 9000, depth), v = 1 + 0.18 * fbm(x * 0.0016, z * 0.0007, 7, 3);
    const c = [lerp(lerp(0.34, 0.035, d1), 0.006, d2) * v, lerp(lerp(0.46, 0.33, d1), 0.075, d2) * v, lerp(lerp(0.36, 0.33, d1), 0.16, d2) * v];
    o[0] = x; o[1] = depth < -60 ? SEA - 30 : y + foam * 1.2; o[2] = z;
    for (let i = 0; i < 3; i++) o[3 + i] = lerp(c[i], 0.86, foam);
  });
  return new THREE.Mesh(g, mat({ roughness: 0.16, ior: 1.33, specularIntensity: 1 }));
}

function palm(leaf, wood, x, z, height, leanX, leanZ, seed) {
  const r = rng(seed), y0 = groundHeight(x, z) - 10, pts = [];
  for (let k = 0; k <= 90; k++) { const t = k / 90, b = t * t * 0.55 + t * 0.45; pts.push(V(x + leanX * b + 14 * Math.sin(t * 4 + seed), y0 + height * t, z + leanZ * b)); }
  wood.tube(pts, (t, th) => (13 + 15 * Math.exp(-t * 13) - 3 * t) * (1 + 0.055 * ((t * height / 13) % 1) + 0.05 * noise(t * 60, Math.cos(th) * 3, Math.sin(th) * 3)),
    14, (t, th) => { const ring = ((t * height / 13) % 1) < 0.2 ? 0.62 : 1, n = 0.85 + 0.35 * noise(t * 90, th * 2.5, seed); return [0.36 * ring * n, 0.30 * ring * n, 0.235 * ring * n]; });
  const top = pts.at(-1), fronds = 30;
  for (let f = 0; f < fronds; f++) {
    const age = f / fronds, az = f * 2.39996 + r() * 0.35, el = lerp(1.32, -0.75, age ** 0.85) + (r() - 0.5) * 0.2;
    const L = (330 + r() * 90) * (age < 0.12 ? 0.75 : 1), droop = lerp(95, 230, r()) * Math.cos(el) + 25;
    const dir = V(Math.cos(az), 0, Math.sin(az)), side = V(-Math.sin(az), 0, Math.cos(az)), rib = [];
    const twist = (r() - 0.5) * 0.7, windX = 38;
    for (let k = 0; k <= 34; k++) {
      const t = k / 34, a = t * L * Math.cos(el);
      rib.push(V(top.x + dir.x * a + windX * t * t, top.y + 8 + t * L * Math.sin(el) - droop * t * t, top.z + dir.z * a));
    }
    const dead = age > 0.93, hue = r();
    const base = dead ? [0.33, 0.21, 0.09] : [lerp(0.10, 0.24, hue) + (age < 0.2 ? 0.07 : 0), lerp(0.20, 0.31, hue) + (age < 0.2 ? 0.05 : 0), 0.045];
    leaf.tube(rib, t => 3.4 * (1 - t) + 0.5, 5, () => [0.36, 0.36, 0.12]);
    const n = 86;
    for (let k = 5; k < n; k++) {
      const t = k / n, i = Math.min(33, Math.floor(t * 34)), p = rib[i].clone().lerp(rib[i + 1], t * 34 - i), T = rib[i + 1].clone().sub(rib[i]).normalize();
      const len = 92 * Math.sin(Math.PI * clamp(0.16 + 0.8 * t)) ** 0.7 * (0.85 + r() * 0.3), w = 2.5;
      for (const s of [-1, 1]) {
        if (r() < 0.035) continue;
        const D = side.clone().multiplyScalar(s * Math.cos(twist * s)).addScaledVector(T, 0.55 + 0.5 * t).add(V(0, 0.12 + twist * s * 0.4, 0)).normalize();
        const sag = (dead ? 0.95 : 0.3 + 0.38 * r()) * len, sh = 0.72 + r() * 0.5, c = base.map(v => v * sh), W = T.clone().multiplyScalar(w);
        let prev;
        for (let m = 0; m <= 4; m++) {
          const u = m / 4, q = p.clone().addScaledVector(D, len * u); q.y -= sag * u * u; const e = m === 4 ? 0.06 : 1 - 0.55 * u * u;
          const tip = u > 0.7 ? 1.25 : 1;
          const row = [leaf.vert(q.x - W.x * e, q.y - W.y * e - 1.1 * e, q.z - W.z * e, c[0] * tip, c[1], c[2]), leaf.vert(q.x + W.x * e, q.y + W.y * e - 1.1 * e, q.z + W.z * e, c[0] * tip, c[1], c[2])];
          if (prev) leaf.quad(prev[0], prev[1], row[1], row[0]); prev = row;
        }
      }
    }
  }
  for (let k = 0; k < 11; k++) {
    const a = r() * 6.28, d = 20 + r() * 14, c = top.clone().add(V(Math.cos(a) * d, -14 - r() * 26, Math.sin(a) * d)), ripe = r();
    wood.tube(Array.from({ length: 9 }, (_, i) => c.clone().add(V(0, 13 - i * 3.25, 0))), t => 11.5 * Math.sqrt(Math.max(0.002, 1 - (2 * t - 1) ** 2)), 10, () => [lerp(0.2, 0.42, ripe), lerp(0.27, 0.26, ripe), 0.07]);
  }
}

function shrubs(leaf) {
  const r = rng(77);
  for (let k = 0; k < 130; k++) {
    const z = -1500 - r() * 9000, s = -430 - r() * 420, x = (s + z * 0.21) / 0.985, y = groundHeight(x, z), R = 60 + r() * 120;
    for (let i = 0; i < 260; i++) {
      const a = r() * 6.28, e = Math.acos(r()), q = R * (0.75 + 0.25 * r()), px = x + Math.cos(a) * Math.sin(e) * q * 1.3, py = y + Math.cos(e) * q * 0.95, pz = z + Math.sin(a) * Math.sin(e) * q;
      const l = 11 + r() * 10, b = r() * 6.28, tz = r() - 0.3, sh = (0.55 + 0.7 * r()) * (0.5 + 0.5 * Math.cos(e)), c = [0.13 * sh, 0.25 * sh, 0.05 * sh];
      const dx = Math.cos(b) * l, dzz = Math.sin(b) * l;
      leaf.quad(leaf.vert(px - dx, py - tz * l, pz - dzz, ...c), leaf.vert(px + dzz * 0.45, py, pz - dx * 0.45, ...c), leaf.vert(px + dx, py + tz * l, pz + dzz, ...c), leaf.vert(px - dzz * 0.45, py, pz + dx * 0.45, ...c));
    }
  }
}

function headland() {
  const b = new Builder(), N = 260, M = 26;
  for (let j = 0; j <= M; j++) for (let i = 0; i <= N; i++) {
    const u = i / N, v = j / M, env = Math.sin(Math.PI * u) ** 0.8 * (0.55 + 0.6 * smooth(0.25, 0.8, u));
    const h = 5200 * env * (0.75 + 0.55 * fbm(u * 7, 1, 0, 4)) * Math.sin(v * Math.PI / 2), n = noise(i * 0.9, j * 0.9, 3) * 0.5 + 0.5;
    const c = v < 0.05 ? [0.5, 0.46, 0.38] : [lerp(0.10, 0.17, n), lerp(0.17, 0.23, n), lerp(0.17, 0.19, n)];
    b.vert(14000 + u * 62000, SEA + h + noise(i * 0.7, j * 0.7, 1) * 180, -150000 - v * 9000 + noise(i * 0.3, j * 0.5, 9) * 1800, ...c);
    if (i && j) { const a = b.p.length / 3 - 1, w = N + 1; b.quad(a - w - 1, a - w, a, a - 1); }
  }
  return new THREE.Mesh(b.geometry(), mat());
}

// Fallen, weathered coconut: ridged husk plus loose fibres.
function coconut(q) {
  const group = new THREE.Group(), b = new Builder(), r = rng(21), A = 520 * q | 0, H = 300 * q | 0;
  const surf = (u, a, lift = 0) => {
    const e = -Math.cos(u * Math.PI), s = Math.sin(u * Math.PI), tri = 1 + 0.045 * Math.cos(3 * a + 0.5) * s;
    const streak = noise(Math.cos(a) * 26, Math.sin(a) * 26, e * 1.3) * 0.6 + noise(Math.cos(a) * 62, Math.sin(a) * 62, e * 3) * 0.4;
    const dent = fbm(Math.cos(a) * 1.6 * s + 4, Math.sin(a) * 1.6 * s, e * 1.8, 4), R = (5.1 * tri + dent * 0.5 + streak * 0.085) * s ** 0.88 + lift;
    return [Math.cos(a) * R, e * 6.5 + (e > 0.9 ? -0.25 * smooth(0.9, 1, e) : 0), Math.sin(a) * R, streak, dent];
  };
  for (let j = 0; j <= H; j++) for (let i = 0; i <= A; i++) {
    const [x, y, z, st, de] = surf(j / H, i / A * Math.PI * 2);
    const grey = smooth(-0.15, 0.35, de), k = (0.72 + 0.42 * st) * (0.9 + 0.15 * r());
    b.vert(x, y, z, lerp(0.21, 0.36, grey) * k, lerp(0.115, 0.265, grey) * k, lerp(0.055, 0.17, grey) * k);
    if (i && j) { const a = b.p.length / 3 - 1, w = A + 1; b.quad(a - w - 1, a - 1, a, a - w); }
  }
  for (let k = 0; k < 1700; k++) {
    let a = r() * 6.283, u = 0.05 + r() * 0.8, n = 7; const len = 0.05 + r() * 0.17, da = (r() - 0.5) * 0.35, up = r() ** 3 * 0.55, pts = [];
    for (let i = 0; i < n; i++) { const t = i / (n - 1), [x, y, z] = surf(Math.min(0.98, u + len * t), a + da * t * t, 0.015 + up * t * t); pts.push(V(x, y, z)); }
    const s = 0.7 + r() * 0.8; b.tube(pts, t => 0.017 * (1 - 0.7 * t), 3, () => [0.36 * s, 0.24 * s, 0.13 * s]);
  }
  // dried calyx at the stem end
  for (let k = 0; k < 6; k++) {
    const a = k / 6 * 6.283 + r() * 0.3; let prev;
    for (let m = 0; m <= 8; m++) {
      const t = m / 8, w = 0.42 * Math.sin(Math.PI * (0.25 + 0.72 * t)), row = [];
      for (const s of [-1, 0, 1]) { const [x, y, z] = surf(0.985 - 0.17 * t, a + s * w * (1 - 0.3 * t), 0.09 + 0.28 * t * t + (s ? 0 : 0.05)); const c = 0.75 + 0.3 * r(); row.push(b.vert(x, y + 0.08, z, 0.30 * c, 0.20 * c, 0.11 * c)); }
      if (prev) for (let i = 0; i < 2; i++) b.quad(prev[i], prev[i + 1], row[i + 1], row[i]); prev = row;
    }
  }
  group.add(new THREE.Mesh(b.geometry(), mat({ roughness: 1, specularIntensity: 0.2 })));
  return group;
}

function shell(size, seed, tone) {
  const b = new Builder(), r = rng(seed), N = 150, M = 60;
  for (let j = 0; j <= M; j++) for (let i = 0; i <= N; i++) {
    const v = j / M, a = lerp(-1.12, 1.12, i / N), rib = Math.cos(i / N * Math.PI * 2 * 15), edge = 1 - 0.1 * (a / 1.12) ** 4 + 0.018 * rib * v;
    const R = size * v * edge, lift = size * (0.42 * Math.sin(Math.PI * Math.min(1, v * 0.93 + 0.03)) ** 0.8 * Math.cos(a * 1.1) + 0.022 * rib * v);
    const band = 0.86 + 0.14 * Math.sin(v * 26 + noise(a * 2, v * 3, seed) * 2.5), k = band * (0.93 + r() * 0.08) * (0.93 + 0.08 * rib);
    b.vert(Math.sin(a) * R, lift, -Math.cos(a) * R, tone[0] * k, tone[1] * k * (0.95 + 0.05 * band), tone[2] * k * band);
    if (i && j) { const q = b.p.length / 3 - 1, w = N + 1; b.quad(q - w - 1, q - w, q, q - 1); }
  }
  return new THREE.Mesh(b.geometry(), mat({ roughness: 0.55 }));
}

// Coarse grains, shell chips and pebbles strewn over the foreground.
function debris() {
  const b = new Builder(), r = rng(99), T = [[0.75, 0.62, 0.45], [0.85, 0.78, 0.68], [0.42, 0.29, 0.19], [0.13, 0.11, 0.10], [0.70, 0.45, 0.33]];
  const chip = (x, y, z, s, c, flat) => {
    const base = new THREE.IcosahedronGeometry(1, s > 0.1 ? 2 : 0), p = base.attributes.position, sx = 0.7 + r() * 0.7, sz = 0.6 + r() * 0.7, a = r() * 6.28, o = r() * 99;
    for (let i = 0; i < p.count; i += 3) {
      const id = [];
      for (let k = i; k < i + 3; k++) { const n = 1 + 0.35 * noise(p.getX(k) * 1.5 + o, p.getY(k) * 1.5, p.getZ(k) * 1.5), X = p.getX(k) * s * sx * n, Z = p.getZ(k) * s * sz * n; id.push(b.vert(x + X * Math.cos(a) - Z * Math.sin(a), y + p.getY(k) * s * flat * n, z + X * Math.sin(a) + Z * Math.cos(a), ...c)); }
      b.tri(...id);
    }
  };
  for (let k = 0; k < 15000; k++) { const x = (r() - 0.5) * 44, z = 24 - r() ** 0.8 * 60, s = 0.018 + r() ** 4 * 0.055; chip(x, groundHeight(x, z) + s * 0.4, z, s, T[r() * 5 | 0], 0.8); }
  for (let k = 0; k < 130; k++) { const x = (r() - 0.5) * 60, z = 16 - r() * 75, s = 0.1 + r() ** 3 * 0.38; if (Math.abs(x) < 4 && z > -3 && z < 5) continue; chip(x, groundHeight(x, z) + s * 0.12, z, s, T[r() * 5 | 0].map(v => v * 0.95), 0.45); }
  return new THREE.Mesh(b.geometry(), mat());
}

export function createBeach(q = 1) {
  const g = new THREE.Group(), leaf = new Builder(), wood = new Builder();
  g.add(sand(q), sea(q), headland(), debris());
  const P = [
    [-560, -2250, 740, 210, 60, 1], [-900, -3300, 900, 330, 0, 2], [-790, -3950, 1010, 120, 90, 3], [-1180, -4500, 1060, 420, -60, 4],
    [-1020, -5600, 1000, 220, 0, 5], [-1500, -6100, 1200, 330, 0, 6], [-1330, -7300, 1050, 380, 0, 7], [-1750, -8300, 1150, 200, 0, 8], [-1980, -7100, 1250, 380, 0, 9],
    [520, 900, 760, -60, -80, 12], [150, 1500, 900, 120, -60, 13],
  ];
  for (const p of P) palm(leaf, wood, ...p);
  shrubs(leaf);
  g.add(new THREE.Mesh(leaf.geometry(), mat({ roughness: 0.5, specularIntensity: 0.7 })), new THREE.Mesh(wood.geometry(), mat()));

  const nut = coconut(q); nut.position.set(3.9, 3.6, -8.0); nut.scale.setScalar(0.86); nut.rotation.set(0.5, 0.35, 1.2); g.add(nut);
  const s1 = shell(1.5, 4, [0.80, 0.58, 0.44]); s1.position.set(-5.0, groundHeight(-5.0, 5.2) - 0.08, 5.2); s1.rotation.set(0.12, 0.7, 0.1); g.add(s1);
  const s2 = shell(0.85, 8, [0.82, 0.76, 0.66]); s2.position.set(4.9, groundHeight(4.9, 6.2) - 0.05, 6.2); s2.rotation.set(0.05, -1.9, -0.15); g.add(s2);
  return g;
}
