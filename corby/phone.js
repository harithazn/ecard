// Samsung Corby (GT-S3650), modelled in centimetres: 5.65 x 10.3 x 1.2.
// Local axes: x right, y up the phone, z out of the screen.
import * as THREE from 'three';
import { Builder, fbm, noise, rng, smooth } from './util.js';

const HW = 2.825, HH = 5.15;
const SCREEN = { x: -2.135, y: -2.02, w: 4.27, h: 5.69 };
const KEY_Y = -3.72;

// Rounded rectangle whose edges bow outward slightly, as [x, y, nx, ny].
function outline(hw, hh, r, bowX = 0, bowY = 0, perCorner = 22, perSide = 26) {
  const pts = [];
  const corner = (cx, cy, a0) => {
    for (let i = 0; i <= perCorner; i++) {
      const a = a0 + i / perCorner * Math.PI / 2;
      pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]);
    }
  };
  const side = (x0, y0, x1, y1) => {
    for (let i = 1; i < perSide; i++) { const t = i / perSide; pts.push([x0 + (x1 - x0) * t, y0 + (y1 - y0) * t]); }
  };
  corner(hw - r, hh - r, 0); side(hw - r, hh, -hw + r, hh);
  corner(-hw + r, hh - r, Math.PI / 2); side(-hw, hh - r, -hw, -hh + r);
  corner(-hw + r, -hh + r, Math.PI); side(-hw + r, -hh, hw - r, -hh);
  corner(hw - r, -hh + r, Math.PI * 1.5); side(hw, -hh + r, hw, hh - r);
  for (const p of pts) {
    const { 0: x, 1: y } = p;
    p[0] += Math.sign(x) * bowX * (1 - (y / hh) ** 2) * Math.min(1, Math.abs(x) / (hw - r));
    p[1] += Math.sign(y) * bowY * (1 - (x / hw) ** 2) * Math.min(1, Math.abs(y) / (hh - r));
  }
  const n = pts.length;
  return pts.map((p, i) => {
    const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n];
    const tx = b[0] - a[0], ty = b[1] - a[1], l = Math.hypot(tx, ty);
    return [p[0], p[1], ty / l, -tx / l];
  });
}

// Sweep an outline through [inset, z] rings, then close it with a gently domed cap.
function loft(shape, profile, { capStart = false, capEnd = true, dome = 0 } = {}) {
  const pos = [], idx = [], n = shape.length;
  const rings = profile.map(([d, z]) => shape.map(([x, y, nx, ny]) => [x - nx * d, y - ny * d, z]));
  const cap = (ring, sign) => {
    const out = [];
    for (let k = 1; k <= 12; k++) {
      const s = 1 - k / 12.001;
      out.push(ring.map(([x, y, z]) => [x * s, y * s, z + sign * dome * (1 - s * s)]));
    }
    return out;
  };
  const all = [...(capStart ? cap(rings[0], -1).reverse() : []), ...rings, ...(capEnd ? cap(rings.at(-1), 1) : [])];
  for (const r of all) for (const p of r) pos.push(...p);
  for (let k = 0; k < all.length - 1; k++) for (let i = 0; i < n; i++) {
    const j = (i + 1) % n, a = k * n + i, b = k * n + j, c = a + n, d = b + n;
    idx.push(a, b, d, a, d, c);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}
function refine(profile, steps = 5) {
  const c = new THREE.CatmullRomCurve3(profile.map(([d, z]) => new THREE.Vector3(d, z, 0)), false, 'centripetal');
  return c.getPoints(profile.length * steps).map(p => [p.x, p.y]);
}
// Planar UVs over the whole face, so panel and keys share one artwork.
function faceUV(g) {
  const p = g.attributes.position, uv = new Float32Array(p.count * 2);
  for (let i = 0; i < p.count; i++) { uv[2 * i] = p.getX(i) / (2 * HW) + 0.5; uv[2 * i + 1] = p.getY(i) / (2 * HH) + 0.5; }
  g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  return g;
}

// 240 x 320 home screen in the spirit of the phone's widget UI, all original artwork.
function drawScreen() {
  const S = 3, c = document.createElement('canvas'); c.width = 240 * S; c.height = 320 * S;
  const g = c.getContext('2d'); g.scale(S, S);
  const font = (w, s) => { g.font = `${w} ${s}px "Liberation Sans", Arial, Helvetica, sans-serif`; };

  let sky = g.createLinearGradient(0, 0, 0, 320);
  sky.addColorStop(0, '#0b2f63'); sky.addColorStop(0.55, '#1c7fb4'); sky.addColorStop(1, '#8fd0cf');
  g.fillStyle = sky; g.fillRect(0, 0, 240, 320);
  for (let k = 0; k < 6; k++) {
    g.beginPath(); g.moveTo(0, 330);
    for (let x = 0; x <= 240; x += 4) g.lineTo(x, 205 + k * 17 + Math.sin(x * 0.021 + k * 0.9) * (22 - k * 2) - x * 0.12);
    g.lineTo(240, 330); g.closePath();
    g.fillStyle = `rgba(${215 + k * 7},${245 - k * 6},${225 - k * 26},0.17)`; g.fill();
  }

  g.fillStyle = 'rgba(0,0,0,.62)'; g.fillRect(0, 0, 240, 20);
  g.fillStyle = '#fff';
  for (let i = 0; i < 5; i++) g.fillRect(6 + i * 4, 14 - i * 2, 2.6, 2 + i * 2);
  font('bold', 10); g.fillText('E', 30, 14);
  g.strokeStyle = '#fff'; g.lineWidth = 1.2; g.strokeRect(213, 5.5, 18, 9); g.fillRect(231.5, 8, 2, 4);
  g.fillStyle = '#8fe04a'; for (let i = 0; i < 3; i++) g.fillRect(215 + i * 5, 7.4, 4, 5.4);

  // widget tray handle on the left edge
  g.fillStyle = 'rgba(0,0,0,.55)'; g.beginPath(); g.roundRect(-6, 128, 21, 46, 6); g.fill();
  g.fillStyle = '#fff'; g.beginPath(); g.moveTo(5, 144); g.lineTo(11, 151); g.lineTo(5, 158); g.fill();

  // analogue clock widget
  g.save(); g.translate(170, 78);
  g.fillStyle = 'rgba(0,0,0,.35)'; g.beginPath(); g.arc(1.5, 3, 41, 0, 7); g.fill();
  g.fillStyle = '#f3f1ea'; g.beginPath(); g.arc(0, 0, 40, 0, 7); g.fill();
  g.strokeStyle = '#2b2b2b'; g.lineWidth = 3.4; g.stroke();
  for (let i = 0; i < 12; i++) { g.save(); g.rotate(i * Math.PI / 6); g.fillStyle = '#333'; g.fillRect(-1, -35, 2, i % 3 ? 4 : 8); g.restore(); }
  const hand = (a, l, w, col) => { g.save(); g.rotate(a); g.fillStyle = col; g.fillRect(-w / 2, -l, w, l + 6); g.restore(); };
  hand((10 + 8 / 60) * Math.PI / 6, 20, 4, '#222'); hand(8 * Math.PI / 30, 30, 2.8, '#222'); hand(36 * Math.PI / 30, 31, 1.1, '#d33');
  g.fillStyle = '#222'; g.beginPath(); g.arc(0, 0, 3, 0, 7); g.fill(); g.restore();

  g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 5; g.fillStyle = '#fff';
  font('bold', 33); g.fillText('10:08', 26, 74);
  font('normal', 13); g.fillText('Sat, 15 Aug', 27, 94);
  g.shadowBlur = 0;

  // dock
  const dock = g.createLinearGradient(0, 262, 0, 320);
  dock.addColorStop(0, 'rgba(52,56,62,.94)'); dock.addColorStop(0.5, 'rgba(18,20,24,.96)'); dock.addColorStop(1, 'rgba(6,7,9,.98)');
  g.fillStyle = dock; g.fillRect(0, 262, 240, 58);
  g.fillStyle = 'rgba(255,255,255,.28)'; g.fillRect(0, 262, 240, 1);
  ['Keypad', 'Contacts', 'Messages', 'Menu'].forEach((t, i) => {
    const x = 30 + i * 60;
    if (i) { g.fillStyle = 'rgba(255,255,255,.13)'; g.fillRect(i * 60, 268, 1, 46); }
    g.fillStyle = '#fff'; font('normal', 11); g.textAlign = 'center'; g.fillText(t, x, 313);
    g.save(); g.translate(x, 283);
    if (i === 0) { g.fillStyle = '#7ddc4e'; for (let a = 0; a < 3; a++) for (let b = 0; b < 4; b++) g.fillRect(-11 + a * 8, -13 + b * 7, 6, 5); }
    if (i === 1) { g.fillStyle = '#ffa733'; g.beginPath(); g.arc(0, -6, 6, 0, 7); g.fill(); g.beginPath(); g.ellipse(0, 12, 12, 10, 0, Math.PI, 0); g.fill(); }
    if (i === 2) { g.fillStyle = '#f5e9b8'; g.fillRect(-14, -10, 28, 20); g.strokeStyle = '#9b7a25'; g.lineWidth = 1.6; g.strokeRect(-14, -10, 28, 20); g.beginPath(); g.moveTo(-14, -10); g.lineTo(0, 3); g.lineTo(14, -10); g.stroke(); }
    if (i === 3) { g.fillStyle = '#5cc3f2'; for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) { g.beginPath(); g.roundRect(-12 + a * 9, -12 + b * 9, 6.5, 6.5, 1.5); g.fill(); } }
    g.restore();
  });
  return c;
}

function faceTextures() {
  const W = 1536, H = 2816, px = W / (2 * HW), py = H / (2 * HH);
  const X = x => (x + HW) * px, Y = y => (HH - y) * py;
  const make = bg => { const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, W, H); return [c, g]; };
  const [albedo, a] = make('#070708'), [glow, e] = make('#000');
  const ui = drawScreen();
  const sx = X(SCREEN.x), sy = Y(SCREEN.y + SCREEN.h), sw = SCREEN.w * px, sh = SCREEN.h * py;
  a.fillStyle = '#0c0d0f'; a.fillRect(sx - 7, sy - 7, sw + 14, sh + 14);
  a.globalAlpha = 0.16; a.drawImage(ui, sx, sy, sw, sh); a.globalAlpha = 1;
  e.drawImage(ui, sx, sy, sw, sh);

  a.fillStyle = '#c9cbcd'; a.textAlign = 'center'; a.textBaseline = 'middle';
  a.save(); a.translate(X(0), Y(4.04)); a.scale(1.22, 1);
  a.font = 'bold 74px "Liberation Sans", Arial, Helvetica, sans-serif'; a.letterSpacing = '5px'; a.fillText('SAMSUNG', 0, 0); a.restore();

  // key legends
  const handset = (x, y, col, rot) => {
    a.save(); a.translate(X(x), Y(y)); a.rotate(rot); a.strokeStyle = a.fillStyle = col; a.lineWidth = 17; a.lineCap = 'butt';
    a.beginPath(); a.arc(0, 44, 58, Math.PI * 1.2, Math.PI * 1.8); a.stroke();
    for (const s of [-1, 1]) { a.save(); a.translate(s * 46, 14); a.rotate(s * 0.62); a.beginPath(); a.roundRect(-14, -10, 28, 32, 6); a.fill(); a.restore(); }
    a.restore();
  };
  handset(-1.62, KEY_Y, '#3fb54a', -0.75); handset(1.62, KEY_Y, '#d8352f', 0);
  a.save(); a.translate(X(0), Y(KEY_Y)); a.strokeStyle = a.fillStyle = '#d6d8da'; a.lineWidth = 11;
  a.beginPath(); a.moveTo(-34, -20); a.lineTo(18, -20); a.arc(18, 5, 25, -Math.PI / 2, Math.PI / 2); a.lineTo(-22, 30); a.stroke();
  a.beginPath(); a.moveTo(-60, -20); a.lineTo(-28, -42); a.lineTo(-28, 2); a.fill(); a.restore();

  // Roughness (green channel): clean gloss broken by finger smears, dust and hairline wear.
  const rough = document.createElement('canvas'); rough.width = W / 2; rough.height = H / 2;
  const r = rough.getContext('2d'), img = r.createImageData(W / 2, H / 2), rand = rng(5);
  for (let y = 0, i = 0; y < H / 2; y++) for (let x = 0; x < W / 2; x++, i += 4) {
    const u = x / 768, v = y / 768;
    const smear = smooth(0.02, 0.42, fbm(u * 2.2 + v * 1.1, v * 1.5, 3, 4));
    const wipe = noise((u * 0.8 - v * 0.55) * 60, (u + v) * 3.5, 9) * 0.5 + 0.5;
    const val = 0.055 + smear * (0.10 + 0.13 * wipe) + (rand() > 0.9985 ? 0.4 : 0);
    img.data[i] = img.data[i + 2] = 0; img.data[i + 1] = val * 255; img.data[i + 3] = 255;
  }
  r.putImageData(img, 0, 0);
  r.lineWidth = 0.7;
  for (let k = 0; k < 70; k++) {
    const x = rand() * 768, y = rand() * 1408, t = rand() * 6.28, l = 15 + rand() * 90;
    r.strokeStyle = `rgba(0,${120 + rand() * 60 | 0},0,.5)`; r.beginPath(); r.moveTo(x, y); r.lineTo(x + Math.cos(t) * l, y + Math.sin(t) * l); r.stroke();
  }
  const tex = (c, srgb) => { const t = new THREE.CanvasTexture(c); t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; };
  return { map: tex(albedo, true), emissiveMap: tex(glow, true), roughnessMap: tex(rough, false) };
}

export function createCorby() {
  const phone = new THREE.Group();
  const add = (g, m) => { const o = new THREE.Mesh(g, m); phone.add(o); return o; };
  const body = outline(HW, HH, 1.2, 0.05, 0.14);

  const shellMat = new THREE.MeshPhysicalMaterial({ color: new THREE.Color().setRGB(0.76, 0.35, 0.006), roughness: 0.42, ior: 1.48 });
  const faceMat = new THREE.MeshPhysicalMaterial({ ...faceTextures(), roughness: 1, ior: 1.5, emissive: 0xffffff, emissiveIntensity: 1.9 });
  const darkMat = new THREE.MeshPhysicalMaterial({ color: 0x050505, roughness: 0.75 });
  const metalMat = new THREE.MeshPhysicalMaterial({ color: 0x8c8e90, roughness: 0.38, metalness: 1 });

  add(loft(body, refine([[1.15, -0.62], [0.8, -0.6], [0.5, -0.53], [0.27, -0.42], [0.11, -0.27], [0.025, -0.08], [0, 0.1], [0.012, 0.25], [0.05, 0.37], [0.1, 0.43], [0.145, 0.45], [0.18, 0.44], [0.2, 0.4], [0.205, 0.28]]), { capStart: true, capEnd: false, dome: 0.03 }), shellMat);
  add(faceUV(loft(body, refine([[0.225, 0.28], [0.225, 0.4], [0.235, 0.445], [0.262, 0.475], [0.31, 0.49], [0.4, 0.497]], 4), { dome: 0.012 })), faceMat);

  // front keys: a dark well with a proud, bevelled cap in it
  const key = (x, hw, hh, r) => {
    const s = outline(hw, hh, r, 0, 0.05, 12, 14);
    const well = add(loft(outline(hw + 0.035, hh + 0.035, r + 0.03, 0, 0.05, 12, 14), [[0, 0.45], [0, 0.5125]]), darkMat);
    well.position.set(x, KEY_Y, 0);
    const cap = loft(s, refine([[0, 0.45], [0, 0.535], [0.02, 0.565], [0.06, 0.58], [0.12, 0.585]], 3), { dome: 0.018 });
    cap.translate(x, KEY_Y, 0); add(faceUV(cap), faceMat);
  };
  key(-1.62, 0.7, 0.4, 0.3); key(0, 0.72, 0.52, 0.3); key(1.62, 0.7, 0.4, 0.3);

  // earpiece slot
  const slot = (hw, hh, z0, z1, mat) => { const m = add(loft(outline(hw, hh, hh * 0.98, 0, 0, 10, 10), [[0, z0], [0, z1], [0.012, z1 + 0.006]]), mat); m.position.y = 4.52; };
  slot(0.66, 0.085, 0.45, 0.512, metalMat); slot(0.62, 0.055, 0.45, 0.521, darkMat);

  // side keys: volume and port cover on the left, lock and camera on the right
  const sideKey = (side, y, len, w = 0.13) => {
    const g = loft(outline(len / 2, w, w * 0.95, 0, 0, 8, 10), refine([[0, -0.1], [0, 0.035], [0.02, 0.06], [0.05, 0.07]], 3), { dome: 0.006 });
    const groove = add(loft(outline(len / 2 + 0.03, w + 0.03, w, 0, 0, 8, 10), [[0, -0.1], [0, 0.012]]), darkMat);
    const m = add(g, shellMat);
    for (const o of [m, groove]) { o.rotation.set(0, side * Math.PI / 2, 0); o.rotateZ(Math.PI / 2); o.position.set(side * (HW + 0.05 * (1 - (y / HH) ** 2) - 0.004), y, 0.08); }
  };
  sideKey(-1, 2.35, 1.7); sideKey(-1, -0.4, 1.05, 0.16); sideKey(1, 2.6, 0.8); sideKey(1, -2.4, 0.9);

  // sand that stuck to the glass, heavier toward the buried end
  const grit = new Builder(), r = rng(41);
  for (let k = 0; k < 150; k++) {
    const y = -4.95 + 9.6 * r() ** 4.5, x = (r() - 0.5) * 4.9, s = 0.008 + 0.018 * r() ** 2, t = 0.75 + 0.35 * r();
    const onKey = [-1.62, 0, 1.62].some(kx => Math.abs(x - kx) < 0.72) && Math.abs(y - KEY_Y) < 0.52;
    const p = new THREE.IcosahedronGeometry(s, 0).attributes.position, z = (onKey ? 0.59 : 0.503) + s * 0.5;
    for (let i = 0; i < p.count; i += 3) grit.tri(...[0, 1, 2].map(j => grit.vert(x + p.getX(i + j) * 1.3, y + p.getY(i + j), z + p.getZ(i + j) * 0.8, 0.62 * t, 0.48 * t, 0.32 * t)));
  }
  add(grit.geometry(), new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.9 }));

  // battery-door seam around the back half
  const seam = add(loft(body.map(p => [...p]), [[-0.002, -0.004], [-0.0035, 0], [-0.002, 0.012]], { capEnd: false }), darkMat);
  seam.position.z = -0.06; seam.scale.set(0.9985, 0.999, 1);
  return phone;
}
