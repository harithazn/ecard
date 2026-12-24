// Choosing an item in Craft, the kitchen and the item book must change the pane beside the list and nothing else.
// node tools/menu-speed-check.js [folder for pictures]
const { open } = require('./lab');
(async () => {
  let bad = 0; const say = (ok, t, x = '') => { if (!ok) bad++; console.log((ok ? 'ok   ' : 'FAIL ') + t + ' ' + (typeof x === 'string' ? x : JSON.stringify(x))); };
  for (const phone of [0, 1]) {
    const w = phone ? 'phone' : 'pc', g = await open({ seed: 6, ...(phone ? { w: 844, h: 390, touch: true } : { w: 1280, h: 720 }) }); await g.fresh(); const { E, p } = g;
    if (phone) { const c = await p.context().newCDPSession(p); await c.send('Emulation.setCPUThrottlingRate', { rate: 4 }); }
    await E("closeUI(1);queue.length=0;closeUI(1);OPT.hands=0;S.recipes=Object.keys(DISHES);for(const k in ITEMS)S.found[k]=1;give('wood',400,0,1);give('stone',400,0,1);give('fiber',99,0,1);0");
    for (const [name, go, sel] of [['craft', "openMenu('craft')", 'c'], ['kitchen', 'openCooking()', 'd'], ['item book', "openMenu('collection')", 'f']]) {
      await E(go + ',0'); const r = await E(`(()=>{const L=[...document.querySelectorAll('#panel .two>.l .slot')],box=document.querySelector('#panel .two>.l'),ms=[],o={n:L.length,same:1,named:1,one:1};box.scrollTop=60;const top=box.scrollTop;for(let i=3;i<Math.min(L.length,43);i+=5){const b=L[i],a=performance.now();b.click();document.querySelector('#panel').offsetHeight;ms.push(performance.now()-a);if(!b.isConnected)o.same=0;const id=b.dataset.k.slice(1),t=document.querySelector('#panel .two>.r h3').textContent;if(t!==ITEMS[id].n)o.named=t+' for '+id;const s=[...document.querySelectorAll('#panel .two>.l .slot.sel')];if(s.length!==1||s[0]!==b)o.one=s.length}o.scroll=[top,box.scrollTop];ms.sort((a,b)=>a-b);o.ms=[ms[ms.length>>1],ms[ms.length-1]].map(Math.round);return o})()`);
      say(r.same && r.named === 1 && r.one === 1 && r.scroll[0] === r.scroll[1], `${w} ${name}: a click changes the pane beside the list and leaves the list alone`, r); say(r.ms[0] < (phone ? 60 : 25), `${w} ${name}: quick to answer`, r.ms.join(' ms, slowest ') + ' ms' + (phone ? ' on a chip four times slower' : ''));
      if (process.argv[2] && name === 'craft') await p.screenshot({ path: `${process.argv[2]}/craft_${w}.png` }); await E('closeUI(1),0'); }
    const made = await E(`(()=>{openMenu('craft');const b=document.querySelector('#panel [data-k="cwooden_fence"]')||[...document.querySelectorAll('#panel .two>.l .slot:not(.dim)')][2];b.click();const id=b.dataset.k.slice(1),n=countInv(id);const k=[...document.querySelectorAll('#panel .two>.r button')].find(e=>/^Make/.test(e.textContent));k.click();return [id,n,countInv(id),k.textContent]})()`); say(made[2] > made[1], `${w}: and what you chose can be made`, made); say(!g.errs.length, `${w}: no errors`, g.errs.slice(0, 2)); await g.close(); }
  console.log(bad ? 'FAIL' : 'PASS');
})().catch(e => { console.log('FAIL ' + e.message.slice(0, 600)); process.exit(1); });
