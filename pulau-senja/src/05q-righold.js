// ---------- things held in the hand. The picture of the tool is turned on the same pixel grid as the body, so nothing gets finer or softer ----------
const pixOf = {}; // the pixels of an item's picture, once
const pixels = c => { if (c.pix) return c.pix; const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, o = []; for (let i = 0; i < d.length; i += 4) o.push(d[i + 3] > 127 ? d[i] << 16 | d[i + 1] << 8 | d[i + 2] : -1); return c.pix = o; };
// where the hands take hold along the handle, as a part of the picture from its lower left corner, and how big it is held
const GRIP = { axe: [.28, .74, .92], pick: [.28, .74, .92], hoe: [.26, .76, .92], sickle: [.34, .84, .8], can: [.42, .34, .62], rod: [.2, .82, .9], net: [.16, .86, .95], sword: [.2, .82, .95], dagger: [.24, .78, .72], spear: [.4, .62, 1], hammer: [.24, .78, 1], sling: [.5, .78, .8] };
// deg: where the far end points on the screen, 0 right, 90 down. flip turns the picture over, for somebody looking left
function turned(f, c, gx, gy, x, y, deg, k = 1, flip = 0, rest = -45) {
  const P_ = pixels(c), w = c.width, h_ = c.height, a = (deg - rest) * Math.PI / 180, cs = Math.cos(a) / k, sn = Math.sin(a) / k, R = Math.ceil(Math.hypot(w, h_) * k); for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const u = Math.floor(gx * w + i * cs + j * sn + .001), v = Math.floor(gy * h_ - i * sn + j * cs + .001); if (u < 0 || v < 0 || u >= w || v >= h_) continue; const q = P_[v * w + u]; if (q !== -1) f.set(x + (flip ? -i : i), y + j, q); }
}
// from behind, what points down points away: it is drawn above the shoulders, behind the head
const behind = q => ({ ...q, L: q.L[1] > 2 ? [q.L[0], q.L[1] * .5] : q.L, R: q.R[1] > 2 ? [q.R[0], q.R[1] * .5] : q.R, T: q.T > 58 && q.T < 122 ? -60 : Math.sin(q.T * Math.PI / 180) > 0 ? -q.T : q.T, h: q.h[1] > 0 ? [q.h[0], 0] : q.h });
function holdTool(id) {
  const it = ITEMS[id], kind = it.tool || it.wtype || 'sword', G_ = GRIP[kind] || GRIP.sword; return (f, hand, q, m, up, dir) => {
    const side = dir === 1 || dir === 2, [rx, ry0] = hand('R'), ry = ry0 + up, c = icon(id);
    if (kind === 'rod') { const a = q.T * Math.PI / 180, bend = q.bend || 0, len = 27; let x = rx, y = ry, tx = x, ty = y; for (let i = -5; i <= len; i++) { const t = Math.max(0, i) / len, b = a + bend * t * t; const px = i < 0 ? rx + Math.cos(a) * i * (side ? m : 1) : (x += Math.cos(b) * (side ? m : 1)), py = i < 0 ? ry + Math.sin(a) * i : (y += Math.sin(b)); f.set(px, py, i < 0 ? '7a4a28' : i < 5 ? 'e0ae70' : i < 20 ? 'b87838' : '7a4420'); if (i < 20) f.set(px, py + 1, i < 5 ? '6a4020' : '4a2814'); if (i === 6 || i === 15 || i === 23) f.set(px, py, 'e8dcc0'); tx = px; ty = py; } f.set(rx + Math.cos(a) * 6 * (side ? m : 1), ry + Math.sin(a) * 6 + 2, '9aa0ac').set(rx + Math.cos(a) * 6 * (side ? m : 1) + 1, ry + Math.sin(a) * 6 + 2, '6a707c'); return { x: tx, y: ty, two: CLIP2(q) }; }
    if (kind === 'can') { turned(f, c, G_[0], G_[1], rx, ry, q.T, G_[2], side ? m < 0 : 0, 0); return { two: 0 }; }
    if (kind === 'sling') { const [lx0, ly0] = hand('L'), ly = ly0 + up, lx = lx0 + (dir === 3 ? 14 : 0); turned(f, c, .5, .72, lx, ly, -90, G_[2], 0, -90); const pull = Math.hypot(lx - rx, ly - ry); if (pull > 4) { const top = ly - 8; f.line(lx - (side ? 0 : 3), top, rx, ry, 'e8d8b0').line(lx + (side ? 2 : 3), top + 1, rx, ry, 'b89a70'); f.rect(rx - 1, ry - 1, 2, 2, '7a5a48'); } return {}; }
    if (it.tier > 6 && ['axe', 'pick', 'hoe'].includes(kind) && it.tier > 8) { /* the machines are driven, not swung */ turned(f, c, .3, .8, rx, ry, clamp(q.T, -60, 20) * .25 - 45, 1, side ? m < 0 : 0); return { two: 1 }; }
    turned(f, c, G_[0], G_[1], rx, ry, q.T, G_[2], side ? m < 0 : 0); return { two: ['axe', 'pick', 'hoe', 'net', 'spear', 'hammer'].includes(kind) ? 1 : 0 };
  };
}
const CLIP2 = q => q.two === undefined ? 1 : q.two;
// an ordinary thing in the hands, over the head, or at the mouth
const holdThing = (id, at, k = at === 'over' ? 1 : at === 'hand' || at === 'far' ? .66 : .75) => (f, hand, q, m, up, dir) => {
  const own = at !== 'over' && thingHand(id, at === 'hand' || at === 'far' ? 12 : 13), c = at === 'over' && twoOn ? thingBig(id) : own || icon(id, 1); if (own) k = 1; const P_ = pixels(c), w = c.width, h_ = c.height, L = hand('L'), R = hand('R'), side = dir === 1 || dir === 2; let x, y; if (at === 'over' || at === 'hands') { const lift = Math.max(0, -Math.max(q.L[1], q.R[1])); x = side ? (L[0] + R[0]) / 2 + (lift ? -m : m) : 12 + (L[0] + R[0] - 24) / 2; y = (L[1] + R[1]) / 2 - h_ * k * .3 - lift * (at === 'over' ? .8 : .9); if (at === 'over' && lift > 12) { let b = P_.length - 1; while (b && P_[b] === -1) b--; x = side ? 12 : x; y = (L[1] + R[1]) / 2 + 1 + h_ * k / 2 - Math.floor(b / w) * k; } } else if (at === 'far') { x = L[0]; y = L[1] - 1; } else { x = R[0]; y = R[1] - h_ * k * .3; }
  for (let j = 0; j < h_ * k; j++) for (let i = 0; i < w * k; i++) { const v = P_[Math.floor(j / k) * w + Math.floor(i / k)]; if (v !== -1) f.set(Math.round(x - w * k / 2) + i, Math.round(y - h_ * k / 2 + up) + j, v); } return { two: at === 'over' ? 0 : at === 'hands' || at === 'far' ? 1 : 0, one: at === 'far' || at === 'over' ? 0 : 1 };
};
