// ---------- a farm as a file or a code: how a save moves between the web page, the Windows app and the phone app ----------
const farmFile = s => `Banana Creek 2 - ${s.name || 'farm'} - year ${s.year} ${SEASONS[s.season]} ${s.day}.txt`.replace(/[^\w .-]+/g, '');
async function farmToFile() {
  saveGame(1); const t = await packSave(S), n = farmFile(S); if (APPKIND === 'android') { APP.saveFile(n, t); return; }
  const a = h('a', { href: URL.createObjectURL(new Blob([t], { type: 'text/plain' })), download: n }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 20000); toast('Saved in Downloads.', 'book_save');
}
async function farmToCode(ta) { saveGame(1); const t = await packSave(S); ta.value = t; ta.select(); if (APPKIND === 'android') { APP.copy(t); toast('Copied.'); return; } try { await navigator.clipboard.writeText(t); toast('Copied.'); } catch (e) { toast('It is in the box. Copy it from there.'); } }
const notFarm = () => { toast('That is not a Banana Creek farm.'); sfx('no'); };
const farmFrom = async (text, use) => { let s; try { s = await unpackSave(text); } catch (e) { notFarm(); return; } use(s); };
function farmFromFile(use) { const f = h('input', { type: 'file', accept: APPKIND === 'android' ? '*/*' : '.txt,text/plain' }); f.onchange = async () => { const e = f.files[0]; if (!e) return; if (e.size > 2e7) { notFarm(); return; } farmFrom(await e.text(), use); }; f.click(); }
function copySection() {
  const ta = h('textarea', { rows: 3, 'aria-label': 'Save code', placeholder: 'Paste a save code here to load it' }), swap = s => confirmBox('Replace the game you are playing with this one?', 'Load it', () => { s.slot = S.slot; beginGame(upgradeSave(s)); }, () => openMenu('options'));
  return h('section', null, h('h3', null, 'Your save'), 
    h('div', { class: 'acts' }, btn('Save now', () => saveGame(), 'main'), btn('Save to a file', () => farmToFile()), btn('Open a file', () => farmFromFile(swap))), h('div', { class: 'acts' }, btn('Copy code', () => farmToCode(ta)), btn('Load code', () => farmFrom(ta.value, swap))), ta);
}
// on the title: into the first free place
function bringFarm(slots) {
  const free_ = (slots.find(x => !x[1]) || [0])[0], ta = h('textarea', { rows: 3, 'aria-label': 'Save code', placeholder: 'Or paste a save code here' }), put = s => { s.slot = free_; lsSet('creek2_slot_' + free_, JSON.stringify(upgradeSave(s))); closeUI(1); drawTitle(); toast(`${s.farm} is in place ${free_}.`); sfx('quest'); };
  panel({ title: 'Bring a farm here', cls: 'small', body: free_ ? [h('p', null, 'On the other device: Menu, Options, Save to a file.'), h('div', { class: 'acts' }, btn('Open the file', () => farmFromFile(put), 'main')), ta] : h('p', null, 'All three places are taken. Erase one first.'), foot: free_ ? btn('Load the code', () => farmFrom(ta.value, put)) : null });
}
