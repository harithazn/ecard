// Everybody: the first hello, the favour, both heart scenes, presents, the birthday, everything they can say. node people.js ROUND [p people, r requests and the board, l love]
const fs = require('fs'), path = require('path');
require('./kit')('people', async (g, { run, round, part }) => {
  for (const f of ['flow.page.js', 'people.page.js']) await run(fs.readFileSync(path.join(__dirname, f), 'utf8'));
  await run(`await qaPeople.${part || 'p'}(${round},${JSON.stringify((process.env.ONLY || '').split(',').filter(Boolean))})`);
});
