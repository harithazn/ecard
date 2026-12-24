// ---------- the fish pond: one kind of fish lives in it, has young, and leaves roe in the morning ----------
const PONDCAP = 4, PONDSTORE = 12, NOPOND = new Set(['sea_turtle_friend', 'reef_shark', 'hammerhead_pup', 'manta_ray', 'oarfish', 'ghost_shark', 'coelacanth', 'moon_jelly', 'glass_jelly', 'priest_jelly', 'sea_cucumber', 'magma_eel', 'obsidian_bass', 'ember_goby', 'phoenix_betta', 'ash_flounder', 'lava_lantern', 'vampire_squid', 'giant_clam']);
const pondable = id => !!FISH[id] && !FISH[id].legend && !FISH[id].trap && !NOPOND.has(id), roeOf = id => ITEMS[id].p >= 150 ? 'black_roe' : 'fish_roe', pondRoom = b => PONDCAP * (b.lv || 1), youngDays = id => ITEMS[id].p >= 150 ? 4 : 2;
function dawnPonds() {
  for (const b of S.blds) { if (b.k !== 'pond' || !b.f) continue; if (!ITEMS[b.f]) { b.f = null; b.n = 0; continue; }
    if (b.n > 1 && b.n < pondRoom(b)) { b.g = (b.g || 0) + 1; if (b.g >= youngDays(b.f) || S.cheat.grow) { b.g = 0; b.n++; } }
    if (b.n > 1 && (S.cheat.grow || chance(.3 + b.n * .06))) { const id = roeOf(b.f), n = 1 + Math.floor(b.n / 5); if (b.roe && b.roe[0] !== id) b.roe = null; b.roe = [id, Math.min(PONDSTORE, (b.roe ? b.roe[1] : 0) + n)]; } }
}
// the shore wobbles, in steps of two pixels, so it is never an egg and never a box
const PONDW = 88, PONDH = 86, pondIn = (x, y, grow = 0) => { const X = (x >> 1) * 2 + 1, Y = (y >> 1) * 2 + 1, a = (X - 44) / (38 + grow), b = (Y - 55) / (26 + grow), t = Math.atan2(b, a), w = 1 + Math.sin(t * 3 + 1) * .045 + Math.sin(t * 5 + 4) * .035 + (hash2(Math.round(t * 7) + 30, 4, 8) - .5) * .05; return Math.pow(Math.abs(a), 2.5) + Math.pow(Math.abs(b), 2.5) < w; };
function pondSprite(lv) {
  const p = new Px(PONDW, PONDH), stone = lv > 2 ? 'c4b49a' : 'a09486', water = ['1a6f9a', '2288b4', '34a6c8', '62c8d8'];
  for (let y = 20; y < PONDH; y++) for (let x = 0; x < PONDW; x++) { if (!pondIn(x, y, 4)) continue; const wet = pondIn(x, y);
    if (!wet) { p.set(x, y, tone(lv > 1 ? '7a6a5a' : '8a5a34', (hash2(x >> 1, y >> 1, 4) - .5) * 1.4 + (y < 50 ? .5 : -.5))); continue; }
    let d = 0; while (d < 9 && pondIn(x, y - d - 1)) d++; let e = 0; while (e < 7 && pondIn(x, y, -e - 1)) e++;
    p.set(x, y, d < 3 ? tone(lv > 1 ? '6a5c50' : '6a4026', d ? -.8 : 0) : d < 5 ? '145a80' : tone(water[Math.min(3, e < 3 ? 2 : e < 5 ? 1 : 0)], (hash2(x >> 2, y >> 1, 9) - .5) * .5)); }
  const at = (t, g = 1) => { let r = 20; while (r < 60 && pondIn(44 + Math.cos(t) * r, 55 + Math.sin(t) * r * .7, g)) r++; return [Math.round(44 + Math.cos(t) * r), Math.round(55 + Math.sin(t) * r * .7)]; };
  if (lv < 2) { for (let i = 0; i < 74; i++) { const [x, y] = at(i / 74 * TAU, 3); for (let k = 0; k < 2 + hash2(i, 3) * 4; k++) p.set(x + (hash2(i, 5) * 3 | 0) - 1, y - k, tone('3f9a24', k * .5 - .8)); } for (const i of [3, 11, 19, 26]) { const [x, y] = at(i / 30 * TAU); p.rect(x - 3, y - 2, 6, 4, '2a1420').rect(x - 2, y - 2, 4, 3, tone(stone, .3)).rect(x - 2, y - 2, 3, 1, tone(stone, 1.4)); } }
  else for (let i = 0; i < 30; i++) { const k = (i * 7) % 30, [x, y] = at(k / 30 * TAU), w = 8 + (hash2(k, 2) * 3 | 0), hh = 6 + (hash2(k, 7) * 2 | 0), c = tone(stone, (hash2(k, 6) - .5) * 1.3); p.rect(x - (w >> 1), y - (hh >> 1), w, hh, '2a1420').rect(x - (w >> 1) + 1, y - (hh >> 1) + 1, w - 2, hh - 2, c).rect(x - (w >> 1) + 1, y - (hh >> 1) + 1, w - 2, 1, tone(c, 1.2)).rect(x - (w >> 1) + 1, y + hh - (hh >> 1) - 2, w - 2, 1, tone(c, -1.3)).set(x - (w >> 1), y - (hh >> 1), -1).set(x + w - (w >> 1) - 1, y - (hh >> 1), -1); }
  const pad = (x, y, f) => { p.rect(x + 1, y, 6, 5, '1f6a2a').rect(x, y + 1, 8, 3, '1f6a2a').rect(x + 1, y + 1, 6, 2, '4fae3a').rect(x + 2, y, 4, 1, '7ad050').rect(x + 5, y + 2, 2, 2, '2288b4'); if (f) p.rect(x + 1, y - 3, 5, 3, 'e8588a').rect(x + 2, y - 4, 3, 3, 'ff9ac0').set(x + 3, y - 3, 'ffe070'); };
  const reed = (x, y, n) => { for (let i = 0; i < n; i++) { const X = x + i * 3, hh = 12 + hash2(X, 3) * 9 | 0; p.rect(X, y - hh, 1, hh, tone('3f9a24', i % 2 ? -.6 : .4)).rect(X + 1, y - hh + 4, 1, hh - 4, '2a6a1c'); if (i % 2 === 0) p.rect(X - 1, y - hh - 4, 3, 6, '2a1420').rect(X, y - hh - 4, 1, 5, '9a5a30'); } };
  reed(9, 47, lv > 1 ? 5 : 4); pad(58, 66, lv > 1); if (lv > 1) { pad(22, 70, 0); pad(66, 58, 0); reed(70, 80, 3); }
  if (lv > 2) { // a deck to stand on, a lantern, and a bamboo pipe that never stops running
    p.rect(51, 27, 32, 17, '2a1420'); for (let i = 0; i < 5; i++) p.rect(52 + i * 6, 28, 5, 14, tone('c4853a', i % 2 ? -.3 : .4)).rect(52 + i * 6, 28, 5, 1, 'f0c080').rect(52 + i * 6, 41, 5, 1, '7a4a20'); for (const x of [53, 79]) p.rect(x - 1, 42, 4, 8, '2a1420').rect(x, 42, 2, 7, '8a5a2c');
    p.rect(77, 8, 3, 21, '2a1420').rect(78, 9, 1, 19, '8a5a2c').rect(72, 8, 8, 3, '2a1420').rect(73, 9, 6, 1, 'a86a34').rect(69, 11, 8, 11, '2a1420').rect(70, 12, 6, 9, 'e8402a').rect(71, 13, 2, 7, 'ff8a50').rect(70, 12, 6, 1, 'ffcf3a').rect(70, 20, 6, 1, 'ffcf3a');
    p.rect(27, 12, 6, 20, '2a1420').rect(28, 13, 4, 18, '8ab04a').rect(28, 13, 1, 18, 'c8e070').rect(28, 20, 4, 1, '4a6a24').rect(32, 17, 13, 5, '2a1420').rect(32, 18, 12, 3, 'a8c85a').rect(32, 18, 12, 1, 'd8f080'); for (let y = 21; y < 41; y++) p.rect(43, y, 3, 1, y % 5 < 2 ? 'e8fcff' : '8adcec'); }
  return p.canvas();
}
// what moves in it: one shadow for every fish up to six, in its own colour, and rings where the pipe pours
function drawPondLife(g, b, x, y) {
  const lv = b.lv || 1, blk = (a, c, w, hh, col) => { g.fillStyle = col; g.fillRect(x + a | 0, y + c | 0, w, hh); };
  if (b.f && ITEMS[b.f]) { const col = css(tone(ITEMS[b.f].art[1], -.4)), back = css(tone(ITEMS[b.f].art[1], 1)), still = stillLife();
    for (let i = 0; i < Math.min(6, b.n); i++) { const t = (still ? 3 : clock) * (.24 + i * .035) + i * 2.4, px = 44 + Math.cos(t) * (15 + i * 2.6), py = 58 + Math.sin(t * (i % 2 ? 1 : 2) + i) * (i % 2 ? 11 : 7), s = -Math.sin(t) < 0 ? -1 : 1, wag = Math.sin(clock * 6 + i) > 0 ? 1 : 0; g.globalAlpha = .28; blk(px - 4, py + 3, 9, 2, '#0a3a5a'); g.globalAlpha = .88; blk(px - 3, py - 1, 7, 3, col); blk(px - 2, py - 1, 5, 1, back); blk(px + (s > 0 ? 4 : -4), py, 1, 1, col); blk(px + (s > 0 ? -5 : 4), py - 1 + wag, 2, 2, col); g.globalAlpha = 1; } }
  if (lv > 2) { const r = Math.floor(clock * 4) % 3; g.globalAlpha = .75; blk(41 - r * 2, 41, 2, 1, '#e8fcff'); blk(46 + r * 2, 41, 2, 1, '#e8fcff'); blk(42, 43 + r, 5, 1, '#e8fcff'); g.globalAlpha = 1; }
  if (b.roe && b.roe[1]) { const up = Math.round(Math.sin(clock * 2.4)) - 2; blk(34, 6 + up, 20, 20, '#2a1420'); blk(35, 7 + up, 18, 18, '#fff4dc'); blk(42, 26 + up, 4, 2, '#2a1420'); blk(43, 25 + up, 2, 2, '#fff4dc'); g.drawImage(icon(b.roe[0]), x + 36 | 0, y + 8 + up | 0, 16, 16); }
}
