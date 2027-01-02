// Every source file shares one scope, so a top-level name may be used only once. Run: node tools/names-check.js
const fs = require('fs'), path = require('path'), dir = path.join(__dirname, '../src'), seen = {}; let bad = 0;
const code = '(() => {\n' + fs.readdirSync(dir).filter(f => f.endsWith('.js')).sort().map(f => fs.readFileSync(path.join(dir, f), 'utf8')).join('\n') + '\n})();';
for (let i = 0; i < 1; i++) try { new (require('vm').Script)(code, { filename: 'game.js' }); } catch (e) { bad++; console.log('FAIL', e.message, (e.stack || '').split('\n').slice(0, 1).join('')); }
// two functions of one name are allowed by the language, and the second one silently takes the place of the first: so look for them here
for (const q of code.matchAll(/^(?:async )?function\*? ?([\w$]+)/gm)) { if (seen[q[1]]) { bad++; console.log('FAIL two functions are called', q[1]); } seen[q[1]] = 1; }
console.log(bad ? 'FAIL' : 'PASS');
