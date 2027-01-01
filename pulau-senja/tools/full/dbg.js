// scratch: runs the code in the variable CODE with everything from kit.js and prints what it returns. CODE="..." node tools/full/dbg.js 1
require('./kit')('dbg', async (g, { run }) => { const r = await run(process.env.CODE); if (r !== undefined) console.log(typeof r === "string" ? r : JSON.stringify(r)); });
