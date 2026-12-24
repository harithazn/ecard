// ---------- a finger that opened a window must not also press what appears under it. A click counts only where its own press began ----------
let uiGen = 0, uiAt = -1e9, grip = null, keyGrip = null, outTap = null;
const uiRoot = t => t && t.closest && t.closest('#panel') ? 'p' + uiGen : 'world';
{ const plain = panel; panel = o => { if (!o.keep) { if (!uiOpen) uiAt = performance.now(); uiGen++; } return plain(o); }; }
addEventListener('pointerdown', e => { const now = performance.now(), root = uiRoot(e.target); grip = { root }; if (root === 'world') { outTap = [e.clientX, e.clientY]; return; }
  if (e.pointerType !== 'mouse' && outTap && now - uiAt < 420 && dist(e.clientX, e.clientY, ...outTap) < 44) grip.root = 'world'; }, true); // the second half of a double tap
addEventListener('pointercancel', () => { grip = null; }, true);
addEventListener('click', e => { const g = grip; grip = null; if (!e.isTrusted || !e.detail || !g || g.root === uiRoot(e.target)) return; e.preventDefault(); e.stopImmediatePropagation(); }, true);
// the same for Space and Enter that are still held down
const holdKey = e => e.key === ' ' || e.key === 'Enter', typeIn = e => /^(input|textarea|select)$/i.test(e.target.tagName);
addEventListener('keydown', e => { if (!holdKey(e) || typeIn(e)) return; if (!e.repeat) { keyGrip = uiRoot(document.activeElement); return; } if (keyGrip !== null && keyGrip !== uiRoot(document.activeElement)) { e.preventDefault(); e.stopImmediatePropagation(); } }, true);
addEventListener('keyup', e => { if (!holdKey(e) || typeIn(e)) return; const g = keyGrip; keyGrip = null; if (g !== null && g !== uiRoot(document.activeElement)) e.preventDefault(); }, true);

// ---------- item pictures drawn ahead ----------
// Drawing a picture takes a moment, and a page can ask for two hundred new ones. One at a time in the quiet between frames, before anybody opens the page.
{ const left = () => Object.keys(ITEMS).filter(i => !iconCache[i]); let L = null; const idle = window.requestIdleCallback ? f => requestIdleCallback(f, { timeout: 100 }) : f => setTimeout(() => f(null), 90);
  const one = d => { if (!S || !playing && !uiOpen) { setTimeout(() => idle(one), 1500); return; } L = L || left(); if (!L.length) return; do iconURL(L.pop()); while (L.length && d && d.timeRemaining() > 6); setTimeout(() => idle(one), 20); }; setTimeout(() => idle(one), 4000); }
