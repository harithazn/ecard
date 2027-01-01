// The long stories and the mysteries, from the first sign to the last word, in every way they can go. node stories.js ROUND PART [parts: see stories.page.js]
const fs = require('fs'), path = require('path');
require('./kit')('stories', async (g, { run, round, part }) => {
  for (const f of ['flow.page.js', 'people.page.js', 'stories.page.js', 'stories2.page.js', 'stories3.page.js', 'stories4.page.js']) if (fs.existsSync(path.join(__dirname, f))) await run(fs.readFileSync(path.join(__dirname, f), 'utf8'));
  await run(`OPT.scenes=1;try{await qaStory.${part || 'gus'}(${round})}catch(x){QA.add('${part}','the whole way',0,'** CRASH '+x.message+' '+(x.stack||'').split('\\n').slice(1,4).join(' ').slice(0,300)+' **')}`);
});
