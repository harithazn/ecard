// ---------- the dressing room: a painted view with you standing in it, arrows for every choice, and three sliders for any colour ----------
// Used for a new mayor, at the barber and behind the folding screen. It changes L in place and repaints itself; the panel around it is never rebuilt, so nothing jumps.
const hsvOf = c => { const n = hx(c), r = (n >> 16 & 255) / 255, g = (n >> 8 & 255) / 255, b = (n & 255) / 255, M = Math.max(r, g, b), d = M - Math.min(r, g, b); return [d ? 60 * (M === r ? ((g - b) / d + 6) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4) : 0, M ? d / M : 0, M]; };
const hsvHex = (h_, s, v) => [5, 3, 1].map(n => { const k = (n + h_ / 60) % 6; return Math.round(255 * (v - v * s * Math.max(0, Math.min(k, 4 - k, 1)))).toString(16).padStart(2, '0'); }).join('');
const STUDIOPARTS = [['eye', 'Eyes'], ['hair', 'Hair'], ['shirt', 'Top'], ['trim', 'Trim'], ['pants', 'Below'], ['shoe', 'Shoes']], TURNS = [0, 2, 3, 1], TURNSAY = ['front', 'right side', 'back', 'left side'];
const GLYPHS = {
  left: ['......##..', '.....#o#..', '....#oo#..', '...#ooo###', '..#ooooooo', '.#oooooooo', '..#ddddddd', '...#ddd###', '....#dd#..', '.....#d#..', '......##..'],
  dice: ['..########..', '.#oooooooo#.', '#oo##oooooo#', '#oo##oooooo#', '#oooooooooo#', '#oooo##oooo#', '#oooo##oooo#', '#oooooooooo#', '#oooooo##oo#', '#oooooo##oo#', '.#dddddddd#.', '..########..'] };
const glyph = (k, cols, flip) => spr('gl' + k + (flip ? 1 : 0), () => { const R = GLYPHS[k], c = mk(R[0].length, R.length), g = c.getContext('2d'); R.forEach((r, y) => { for (let x = 0; x < r.length; x++) if (r[x] !== '.') { g.fillStyle = cols[r[x]]; g.fillRect(flip ? r.length - 1 - x : x, y, 1, 1); } }); return c; });
const glyphImg = (k, cols, z, flip) => { const c = glyph(k, cols, flip); return h('img', { class: 'px', src: c.toDataURL(), alt: '', width: c.width * z, height: c.height * z }); };
const ARROWC = { '#': '#5a2a10', o: '#f0a030', d: '#d07818' }, DICEC = { '#': '#3d2418', o: '#fff8e6', d: '#d8c09a' };
const STAGEW = 64, STAGEH = 88;
function stageView(g, L, dir, t, hop) { // a morning by the creek, a little wider than the person in it
  const W = STAGEW, H = STAGEH; g.imageSmoothingEnabled = false; ['#5aaee8', '#70bcee', '#88caf2', '#a4d8f4', '#c4e8f4', '#e4f4e4'].forEach((c, i) => { g.fillStyle = c; g.fillRect(0, i * 8, W, 9); });
  const drift = (x, y, k, z, v) => { const c = cloudSpr(k, '#ffffff', z), span = W + c.width; g.drawImage(c, ((x + t * v) % span + span) % span - c.width | 0, y); }; drift(52, 3, 1, 2, 1.6); drift(96, 19, 2, 1, 1);
  hillsAt(g, W, 46, '#8ab8c4', 11, 17, 8); hillsAt(g, W, 48, '#5a9c92', 4, 9, 30);
  bands(g, W, 47, 61, ['#58bcd8', '#3a9cc8', '#2a84b4']); for (let i = 0; i < 9; i++) { const y = 48 + i * 1.4 | 0, x = ((hash2(i, 7) * W - t * (1 + i * .3)) % (W + 8) + W + 8) % (W + 8) - 4; g.fillStyle = Math.sin(t * 1.3 + i * 2) > -.2 ? '#d4f2f6' : '#8ed6e6'; g.fillRect(x | 0, y, 2 + i % 3, 1); }
  for (let x = 0; x < W; x++) { const y = 60 + Math.round(vnoise(x / 9, 3, 5) * 3); g.fillStyle = '#f0d89c'; g.fillRect(x, y - 1, 1, 6); g.fillStyle = '#d8b46c'; g.fillRect(x, y + 3, 1, 2); g.fillStyle = '#3f9a34'; g.fillRect(x, y + 5 - (hash2(x, 5) * 2 | 0), 1, H); }
  for (let i = 0; i < 54; i++) { const x = hash2(i, 21) * W | 0, y = 68 + hash2(i, 22) * (H - 69) | 0; g.fillStyle = i % 3 ? '#57b43e' : '#2c7c30'; g.fillRect(x, y, 1, 2); g.fillRect(x + 1, y + 1, 1, 1); }
  for (const [x, y, c] of [[7, 80, '#ffe070'], [55, 75, '#ff9ab0'], [58, 83, '#ffffff'], [12, 72, '#ffffff'], [47, 84, '#ffe070']]) { g.fillStyle = '#2c7c30'; g.fillRect(x, y + 1, 1, 2); g.fillStyle = c; g.fillRect(x - 1, y, 3, 1); g.fillRect(x, y - 1, 1, 3); g.fillStyle = '#d07818'; g.fillRect(x, y, 1, 1); }
  const palm = treeSprite('palm', 1); g.drawImage(palm, -palm.width / 2 + 5 | 0, 72 - palm.height);
  g.globalAlpha = .3; g.drawImage(shadowSprite(16), W / 2 - 8, H - 10); g.globalAlpha = 1; g.drawImage(personPx(L, dir, 0).canvas(), W / 2 - 12, H - 45 - hop);
}
// { el, names: a block for the top right, or null }
function lookStudio(L, top) {
  for (const [k, c] of [['eye', '4a2c22'], ['hair', '2a1c1a'], ['shirt', 'e8574a'], ['trim', 'f4e8c8'], ['pants', '3a6ad8'], ['shoe', '7a4a30']]) L[k] = L[k] || c; // a farm from before may lack some
  let turn = 0, part = 'hair', hopT = 0, hopping = 0, dirty = 1; const hsv = {}, cv_ = h('canvas', { class: 'px', width: STAGEW, height: STAGEH, role: 'img', 'aria-label': 'You' }), g = cv_.getContext('2d'), face = h('canvas', { class: 'px sface', role: 'img', 'aria-label': 'Your face' });
  const now = k => { const c = L[k], q = hsv[k]; if (q && q.c === c) return q; const [a, b, d] = hsvOf(c); return hsv[k] = { c, v: [a, b, d] }; };
  const setPart = (k, c) => { L[k] = c; if (k === 'hair' && L.beard) L.beard = c; dirty = 1; };
  const low = () => L.sarong ? 'sarong' : L.low || '', extra = () => (L.glasses ? 1 : 0) + (L.beard ? 2 : 0);
  const ROWS = [
    ['Skin', SKINS.map((c, i) => [c, `${i + 1} of ${SKINS.length}`]), () => L.skin, c => { L.skin = c; }, ''], ['Hair', HAIRS, () => L.hs, c => { L.hs = c; }, 'hair'], ['Top', WEAR, () => L.out || '', c => { L.out = c; }, 'shirt'],
    ['Below', LOWER, low, c => { L.sarong = c === 'sarong' ? 1 : 0; L.low = c === 'shorts' ? 'shorts' : ''; }, 'pants'], ['Extras', [[0, 'None'], [1, 'Glasses'], [2, 'Beard'], [3, 'Both']], extra, c => { L.glasses = c & 1 ? 1 : ''; L.beard = c & 2 ? L.hair : ''; }, '']];
  const arrow = (name, flip, fn) => h('button', { type: 'button', class: 'arr', 'aria-label': name, onclick: () => { sfx('ui'); fn(flip ? 1 : -1); } }, glyphImg('left', ARROWC, 2, flip));
  const steps = ROWS.map(([n, list, get, set, col]) => { const val = h('b', { 'aria-live': 'polite' }), at = () => list.findIndex(q => q[0] === get()), show = () => { const q = list[at()]; val.textContent = tr(q ? q[1] : 'Your own'); }; const go = d => { set(list[(Math.max(0, at()) + d + list.length) % list.length][0]); if (col) part = col; hopping = 1; refresh(); };
    return { show, el: h('div', { class: 'step', role: 'group', 'aria-label': n }, arrow(`${n}: the one before`, 0, go), h('span', null, h('small', null, n), val), arrow(`${n}: the next one`, 1, go)) }; });
  const picks_ = STUDIOPARTS.map(([k, n]) => { const i = h('i'), b = h('button', { type: 'button', onclick: () => { sfx('ui'); part = k; refresh(); } }, i, n); return { show: () => { i.style.background = '#' + L[k]; b.className = part === k ? 'on' : ''; b.setAttribute('aria-pressed', part === k ? 'true' : 'false'); }, el: b }; });
  const N = [36, 20, 20], track = (n, f) => `linear-gradient(90deg,${Array.from({ length: n + 1 }, (_, i) => `#${f(i)} ${(i / (n + 1) * 100).toFixed(2)}% ${((i + 1) / (n + 1) * 100).toFixed(2)}%`).join(',')})`;
  const slides = ['Colour', 'Strength', 'Brightness'].map((n, i) => { const e = h('input', { type: 'range', class: 'hsv', min: i === 2 ? 2 : 0, max: i ? N[i] : 35, step: 1, oninput: () => { const q = now(part), v = q.v.slice(); v[i] = i ? +e.value / N[i] : +e.value * 10; const c = hsvHex(...v); hsv[part] = { c, v }; setPart(part, c); refresh(); } });
    return { show: () => { const v = now(part).v; e.value = i ? Math.round(v[i] * N[i]) : Math.round(v[0] / 10) % 36; e.style.setProperty('--tr', i === 0 ? track(35, j => hsvHex(j * 10, 1, 1)) : i === 1 ? track(20, j => hsvHex(v[0], j / 20, Math.max(.35, v[2]))) : track(18, j => hsvHex(v[0], v[1], (j + 2) / 20))); }, el: h('label', { class: 'hsl' }, h('span', null, n), e) }; });
  const refresh = () => { dirty = 1; [...steps, ...picks_, ...slides].forEach(q => q.show()); };
  const say = h('span', { class: 'unseen', 'aria-live': 'polite' }), spin = d => { turn = (turn + d + 4) % 4; say.textContent = tr('You, ' + TURNSAY[turn]); dirty = 1; };
  const el = h('div', { class: 'studio' }, h('div', { class: 'stage' }, h('div', { class: 'view' }, cv_, h('button', { type: 'button', class: 'dice', 'aria-label': 'Surprise me', title: 'Surprise me', onclick: () => { sfx('pop'); surpriseLook(L); hopping = 1; refresh(); } }, glyphImg('dice', DICEC, 2))), h('div', { class: 'turnr' }, arrow('Turn left', 0, d => spin(d)), h('span', null, 'Turn'), arrow('Turn right', 1, d => spin(d)), say)),
    h('div', { class: 'wear' }, h('div', { class: 'who' }, h('div', { class: 'fields' }, top), h('div', { class: 'faceb' }, face)), h('div', { class: 'steps' }, steps.map(q => q.el)), h('div', { class: 'dyer' }, h('div', { class: 'parts', role: 'group', 'aria-label': 'What to colour' }, picks_.map(q => q.el)), slides.map(q => q.el))));
  const t0 = performance.now(); let last = 0, seen = 0; const tick = ms => { if (el.isConnected) seen = 1; else if (seen || ms - t0 > 4000) return; requestAnimationFrame(tick); const still = stillLife(); if (hopping) { hopT = ms; hopping = 0; } const k = still ? 1 : (ms - hopT) / 220, hop = hopT && k < 1 ? Math.round(Math.sin(k * Math.PI) * 4) : 0; if (!dirty && !hop && ms - last < (still ? 1e9 : 90)) return; last = ms;
    if (dirty) { const f = portraitCanvas({ ...L, face: 'oval', mouth: 'smile', nose: 'button', f: L.f }); face.width = f.width; face.height = f.height; face.getContext('2d').drawImage(f, 0, 0); } dirty = 0; stageView(g, L, TURNS[turn], still ? 0 : (ms - t0) / 1000, hop); };
  refresh(); requestAnimationFrame(tick); return el;
}
