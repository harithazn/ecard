// Runs in the page. qaFlow() plays on by itself: it watches every scene to its end, reads every window and presses what it is told to press, until something is true
window.qaHeard = []; window.qaHear = w => { w = String(w || '').replace(/\s+/g, ' ').trim(); if (w && qaHeard[qaHeard.length - 1] !== w) qaHeard.push(w); };
window.stepN = 0;
window.qaFlow = async (until, choose, max = 12000, dt = .05) => {
  const t0 = performance.now(); let last = '', same = 0;
  while (performance.now() - t0 < max) {
    if (until && until()) return 1;
    if (cut) { const s = cut.shots[cut.i]; if (s && s.say) qaHear(tr(s.say)); cutTick(cut.long / 3); window.cutsSeen = (window.cutsSeen || 0) + 1; continue; }
    if (uiOpen) {
      if (nightfall && !nightfall.page) { nightfall.recap(); continue; } // you sleep: one tap, and the card comes
      const w = QA.words(); same = w === last ? same + 1 : 0; last = w; qaHear(w);
      const r = choose && choose(w), B = QA.btns().filter(b => !/^[×x]$/i.test(b.textContent.trim()) && !b.closest('.tabs'));
      if (r === 'stop') return 1; const b = r && r.click ? r : (r instanceof RegExp ? B.find(b => r.test(b.textContent.trim())) : null) || B.find(b => b.dataset.k === 'chat') || B.find(b => b.closest('.opts,.acts,.foot')) || B[0];
      if (b && same < 3) b.click(); else closeUI(1); await QA.wait(4); continue;
    }
    for (let i = 0; i < 4 && !uiOpen && !cut; i++) { clock += dt; update(dt); stepN++; } await QA.wait(4);
  }
  return until ? until() ? 1 : 0 : 1;
};
window.qaDay = (y, s, d) => { QA.reset(); S.year = y; S.season = s; S.day = d - 1; S.days = (y - 1) * 112 + s * 28 + d - 1; const r = newDay(1); if (typeof dayStart === 'function') dayStart(); QA.reset(); for (const m in MAPS) delete MAPS[m]; return r; };
// every tile that you can walk to from where you stand
window.qaWalk = (x, y) => { const seen = new Set([K(x, y)]), Q = [[x, y]]; for (let i = 0; i < Q.length; i++) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = Q[i][0] + a, Y = Q[i][1] + b, k = K(X, Y); if (X < 1 || Y < 1 || X >= MAP.w - 1 || Y >= MAP.h - 1 || seen.has(k) || solid(X, Y)) continue; seen.add(k); Q.push([X, Y]); } return seen; };
// stand in front of something and look at it: gives back what the button says
window.qaFace = (x, y, w, d, seen, want) => { let any = ''; for (let b = y + 1; b >= y - d; b--) for (let a = x - 1; a <= x + w; a++) { if (seen && !seen.has(K(a, b)) || solid(a, b)) continue; for (const dir of [3, 1, 2, 0]) { P.x = a * 16 + 8; P.y = b * 16 + 8; P.dir = dir; const l = QA.label(); if (l) any = any || l; if (l && (!want || want.test(l))) return l; } } return want ? '' : any; };
window.qaBeside = n => { P.x = n.x + 13; P.y = n.y; P.dir = 1; n.stop = 9; n.path = null; };
// walk up to a thing of the festival until the button says what belongs to it, and not what belongs to somebody who stands nearby
window.qaThing = (t, seen) => { const own = tr(typeof t.label === 'function' ? t.label() : t.label); QA.reset(); for (const n of npcs) if (dist(n.x, n.y, (t.x + (t.w || 1) / 2) * 16, t.y * 16) < 60 && n.id !== 'otto' && !(typeof festSt === 'function' && festSt().at === n.id)) { n.x += 120; n.path = null; } for (let b = t.y + 1; b >= t.y - (t.d || 1); b--) for (let a = t.x - 1; a <= t.x + (t.w || 1); a++) { if (seen && !seen.has(K(a, b)) || solid(a, b)) continue; for (const dir of [3, 1, 2, 0]) { P.x = a * 16 + 8; P.y = b * 16 + 8; P.dir = dir; const i = interactInfo(); if (i && tr(i.label) === own) return own; } } return ''; };
// go to bed for real, with the night card and everything that the morning brings
window.qaSleep = async choose => { const d = S.days, n0 = qaHeard.length, still = () => !uiOpen && !queue.length && !warping && !cut; QA.reset(); S.time = Math.max(S.time, 1300); sleep(); await qaFlow(() => S.days > d && uiOpen, choose, 25000); let quiet = 0; for (let i = 0; i < 200 && quiet < 6; i++) { if (still()) { quiet++; await QA.wait(40); } else { quiet = 0; await qaFlow(still, choose, 25000); } } return S.days > d ? qaHeard.slice(n0).join(' / ') : ''; };
