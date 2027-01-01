// Every picture that a message, a window or a gift asks for by name has to exist in this game. node tools/icon-check.js
const fs = require('fs'), path = require('path'), { open } = require('./lab'), dir = path.join(__dirname, '../src');
(async () => {
  const hits = {}; for (const f of fs.readdirSync(dir).filter(f => /^(08|09|1[2-5])/.test(f))) fs.readFileSync(path.join(dir, f), 'utf8').split('\n').forEach((l, i) => { for (const re of [/\bico\('([a-z_0-9]+)'/g, /\bicon\('([a-z_0-9]+)'/g, /\b(?:toast|news\.push)\((?:'(?:[^'\\]|\\.)*'|`[^`]*`), '([a-z_0-9]+)'\)/g, /\b(?:give|countInv|dropItem)\((?:[^()']*, )?'([a-z_0-9]+)'/g, /\bicon: '([a-z_0-9]+)'/g]) { let m; while (m = re.exec(l)) (hits[m[1]] = hits[m[1]] || []).push(`${f}:${i + 1}`); } });
  const g = await open({ seed: 1 }); await g.fresh(); const miss = await g.E(`${JSON.stringify(Object.keys(hits))}.filter(i=>!ITEMS[i]&&!ITEMS[ALIAS[i]])`); await g.close();
  for (const i of miss) console.log('FAIL', i, [...new Set(hits[i])].join(' ')); console.log(miss.length ? 'FAIL' : `PASS ${Object.keys(hits).length} pictures`); process.exit(miss.length ? 1 : 0);
})();
