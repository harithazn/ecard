// The three festivals with judges. node tools/first-game/fest-check.js pc|phone. One entry, one answer at once, one prize
const { open } = require('../lab'), phone = process.argv[2] === 'phone'; let bad = 0;
const ok = (what, good, more) => { if (!good) bad++; console.log((good ? 'ok   ' : 'FAIL ') + what + (good || more === undefined ? '' : ': ' + JSON.stringify(more).slice(0, 400))); };
(async () => {
  const g = await open({ seed: 4, scenes: 0, w: phone ? 844 : 1280, h: phone ? 390 : 720, touch: phone ? 1 : 0 }), { E, p } = g, page = () => p.evaluate(() => document.querySelector('#panel').innerText.replace(/\n+/g, ' | ')); await g.fresh();
  const day = (f, id, n, q = 0, year = 1) => E(`(() => { closeUI(1); queue.length = 0; closeUI(1); const f = FESTS.find(f => f.n === '${f}'); S.season = f.s; S.day = f.d; S.year = ${year}; S.festDone = -1; S.time = 560; S.gold = 0; S.inv = S.inv.map(() => null); if ('${id}') S.inv[0] = { id: '${id}', n: ${n}, q: ${q} }; window.had = S.shards || 0; openBoard(); return 1; })()`);
  for (const [f, cat] of [['Flower Parade', 'flower'], ['Sundown Regatta Derby', 'fish'], ['Kampung Cook-Off', 'dish']]) {
    const id = await E(`Object.values(ITEMS).filter(i => i.cat === '${cat}').sort((a, b) => b.p - a.p)[0].id`), low = await E(`Object.values(ITEMS).filter(i => i.cat === '${cat}').sort((a, b) => a.p - b.p)[0].id`);
    await day(f, id, 3); await p.waitForTimeout(450); const b = p.locator('#panel .grid button').first(), at = await b.boundingBox(); await b.click(); await p.waitForTimeout(350);
    const t = await page(); ok(`${f}: the judges answer at once`, /first place/.test(t) && /You receive/.test(t), t); ok('  400 coins and two shards', await E(`S.gold === 400 && (S.shards - window.had + 4) % 4 === 2`), await E(`[S.gold, S.shards, S.pearls, window.had]`));
    await p.mouse.click(at.x + 10, at.y + 10); await p.waitForTimeout(250); await p.keyboard.press('Escape'); await p.waitForTimeout(400); await E('(openBoard(), 1)'); await p.waitForTimeout(350);
    ok('  one entry and no more', await E(`countInv('${id}') === 2 && S.gold === 400`) && /Notice board/.test(await page()), await page());
    await day(f, low, 1); await p.waitForTimeout(450); await p.locator('#panel .grid button').first().click(); await p.waitForTimeout(350); ok('  a plain one gets kind words and no prize', /very kind/.test(await page()) && await E('S.gold === 0'), await page());
    await day(f, '', 0); await p.waitForTimeout(300); ok('  nothing to enter: it says what to bring, and the day is not used up', /You have nothing to enter/.test(await page()) && await E('S.festDone === -1'), await page());
  }
  ok('no errors, and nothing from the internet', !g.errs.length && !g.net.length, [g.errs, g.net]); await g.close(); console.log(bad ? `${bad} FAIL` : 'PASS fest'); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', String(e.stack).slice(0, 600)); process.exit(1); });
