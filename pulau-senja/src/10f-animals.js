// ---------- animals lie down: legs folded under, eyes shut, sides going up and down ----------
const FOLD = { cow: 6, donkey: 7, goat: 7, buffalo: 6, sheep: 5, chicken: 4, duck: 3, quail: 4, peafowl: 6, rabbit: 4, silkworm: 0, cat: 6, blackcat: 6, greycat: 6, dog: 5, spotdog: 5, monkey: 5 };
function lyingPic(kind, breath) { // the same animal with the middle of its legs taken out, so that the belly rests on the ground
  const n = (FOLD[kind] === undefined ? 4 : FOLD[kind]) - (breath ? 1 : 0), w = hasPic(`a/${kind}/2`) ? wart(`a/${kind}/2`) : animalSprite(kind, 0); if (n <= 0) return w;
  return spr('lie' + kind + breath, () => { const foot = w.art ? w.ay : w.height - 1, c = mk(w.width, w.height), g = c.getContext('2d'), cut_ = foot - 1 - n; g.drawImage(w, 0, 0, w.width, cut_, 0, n, w.width, cut_); g.drawImage(w, 0, foot - 1, w.width, w.height - foot + 1, 0, foot - 1, w.width, w.height - foot + 1); c.ay = w.ay; c.art = w.art; c.wide = w.wide; c.top = (w.top || 0) + n; return c; });
}
{ const plain = beastPic; beastPic = (kind, a) => a.rest > 0 && !(a.vx || a.vy) ? lyingPic(kind, Math.sin(clock * 2 + (a.sd = a.sd || rnd(9))) > 0 ? 1 : 0) : plain(kind, a); }
const hopUp = (a, high = 1) => { if (!a || stillLife()) return; a.rest = 0; a.hop = .44; a.high = high; }, hopZ = a => a.hop > 0 ? Math.round(Math.abs(Math.sin(a.hop / .22 * Math.PI)) * 5 * (a.high || 1)) : 0;
{ const plain = updateAnimals; updateAnimals = dt => {
  for (const a of petObj ? [...animals, petObj] : animals) { if (a.hop > 0) a.hop -= dt; if (a.rest > 0) { a.rest -= dt; a.vx = a.vy = 0; a.t = Math.max(a.t, .3); if (a.rest <= 0 && a !== petObj && chance(.3)) hopUp(a, .5); } }
  const was = animals.map(a => a.t); plain(dt); animals.forEach((a, i) => { if (!(a.rest > 0) && a.t > was[i] && !a.vx && !a.vy && chance(S.time > 1080 || S.time < 420 ? .7 : .3)) { a.rest = rnd(6, 14); a.t = a.rest; } });
  if (petObj) { const p = petObj, near = dist(p.x, p.y, P.x, P.y); if (!(p.rest > 0) && !p.vx && !p.vy && near < 90 && (abed || idleFor > 14 || S.time > 1290) && chance(dt * 1.5)) { p.rest = rnd(8, 20); p.t = p.rest; } if (p.rest > 0 && S.petDay !== S.days && near > 60) p.rest = 0; if (P.mv && near < 26 && p.rest > 0 && p.rest < 6) p.rest = 0; if (abed && p.rest > 0) p.rest = Math.max(p.rest, 1); }
}; }
{ const plain = petAnimal; petAnimal = a => { hopUp(a); plain(a); }; }
