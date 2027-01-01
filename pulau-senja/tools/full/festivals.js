// The ten festivals over five years. node festivals.js ROUND YEAR (1 to 5). What happens in the page is in festivals.page.js
const fs = require('fs'), path = require('path');
require('./kit')('festivals', async (g, { run, round, part }) => {
  for (const f of ['flow.page.js', 'festivals.page.js']) await run(fs.readFileSync(path.join(__dirname, f), 'utf8'));
  await run(`await festYear(${+part || 1},${round},${JSON.stringify((process.env.ONLY || '').split(',').filter(Boolean))})`);
});
