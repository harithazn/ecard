// ---------- when the game runs as its own program: Android gives window.BananaApp from Java, Windows from the exe. In a browser there is none and nothing here happens ----------
const appSave = () => { if (playing && S) saveGame(1); };
if (APP) {
  document.documentElement.classList.add('app'); window.bananaLeave = () => { appSave(); return 'ok'; };
  // the notch and the round corners of a phone, in the same units as the style sheet
  window.bananaInsets = (l, t, r, b) => { const e = document.documentElement.style; [['--sl', l], ['--st', t], ['--sr', r], ['--sb', b]].forEach(([k, v]) => e.setProperty(k, (+v || 0) + 'px')); hudDirty = 1; };
  if (APPKIND === 'android') { try { window.bananaInsets(...String(APP.insets()).split(',')); } catch (e) { /* no notch */ } }
  // the Back button of a phone: close what is open, then the menu page with "Save and close", and on the title it leaves
  window.bananaBack = () => { if (!playing && !uiOpen) return 'quit'; if (uiOpen || deco || lift) dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })); else if (!warping) breakTime(); return 'stay'; };
  addEventListener('keydown', e => { const k = e.key.toLowerCase(); if (k === 'f11' || k === 'enter' && e.altKey) { e.preventDefault(); e.stopImmediatePropagation(); if (APPKIND === 'windows') appFull(OPT.wide === 0); } else if (/^f([13-9]|10|12)$/.test(k) || (e.ctrlKey || e.metaKey) && /^[rfgpsuohjtnw+=0-]$/.test(k)) e.preventDefault(); }, true); // keys that belong to a browser do nothing in a game
}
const appFull = on => { OPT.wide = on ? 1 : 0; saveOpts(); APP.full(!!on); };
const appClose = () => { appSave(); APP.quit(); };
// what the phone's Back button opens while you play
function breakTime() { panel({ title: 'Take a break?', cls: 'small', body: [h('p', null, 'Your farm is saved exactly as it is now.'), h('div', { class: 'acts' }, btn('Keep playing', () => closeUI(1), 'main'), btn('Go to the title', () => { appSave(); closeUI(1); showTitle(); }), btn('Close the game', () => appClose()))] }); }
