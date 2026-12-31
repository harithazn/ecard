// ---------- choosing a language ----------
// The words are in the page already (see lang/), so this works with no internet. The choice belongs to the device, not to the farm.
const LANGS = { en: 'English', ms: 'Bahasa Melayu' }; Object.values(LANGS).forEach(n => trOwn.add(n));
// names that a player typed are never translated. The two names the game gives to someone who typed nothing are
const ownNames = (...L) => { for (const s of L) if (s) for (const n of [s.name, s.farm, s.petName]) if (n && !['Mayor', 'Old Creek Farm'].includes(n)) trOwn.add(n); trSeen.clear(); };
function setLang(l) {
  const e = document.getElementById('lang-' + l); if (l !== 'en' && !e) l = 'en'; if (l !== 'en' && !LEX) readLex(e.textContent);
  LANG = l; trSeen.clear(); trMiss.clear(); document.documentElement.lang = l; $('#cv').setAttribute('aria-label', tr('The game world')); $('#actB span').textContent = tr('Act'); promptTxt = ''; hudDirty = 1;
}
const useLang = l => { OPT.lang = l; saveOpts(); setLang(l); if (playing) { buildHUD(); hudDirty = 1; } };
const logo = () => { const t = h('h1', { lang: 'en' }); t.append('Banana', h('br'), 'Creek ', h('b', null, '2')); return t; };
const langSection = () => h('section', null, h('h3', null, 'Language'), chips(Object.entries(LANGS), LANG, k => { useLang(k); again(); }));
const langButton = () => { const to = LANG === 'en' ? 'ms' : 'en'; return h('button', { class: 'btn', type: 'button', lang: to, 'data-k': 'lang', onclick: () => { sfx('ui'); useLang(to); drawTitle(); } }, LANGS[to]); };
setLang(LANGS[OPT.lang] ? OPT.lang : /^ms\b/i.test(navigator.language || '') ? 'ms' : 'en');
