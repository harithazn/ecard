// Every crop, every dish and every other thing drawn by hand must have its own picture, different in shape and pattern and not only in colour, and every plant a narrow foot.
const { open } = require('./lab');
(async () => {
  const g = await open({ seed: 5 }); await g.fresh();
  const r = await g.E(`(() => {
    const bad = [], px = c => c.getContext('2d').getImageData(0, 0, c.width, c.height);
    // grey pattern with the overall lightness taken out, so a recoloured copy scores near zero
    const grey = c => { const { data: d, width: w, height: h } = px(c), v = new Float32Array(w * h).fill(NaN); let s = 0, q = 0, n = 0; for (let i = 0; i < w * h; i++) if (d[i * 4 + 3]) { v[i] = d[i * 4] * .3 + d[i * 4 + 1] * .59 + d[i * 4 + 2] * .11; s += v[i]; q += v[i] ** 2; n++; } const m = s / n, sd = Math.sqrt(q / n - m * m) || 1; return { n, v: v.map(x => (x - m) / sd) }; };
    const near = (list, what) => { const G = list.map(([id, c]) => [id, grey(c)]), out = []; for (const [id, a] of G) if (a.n < 40) bad.push(what + ' ' + id + ' is nearly empty'); for (let i = 0; i < G.length; i++) for (let j = 0; j < i; j++) { const a = G[i][1].v, b = G[j][1].v; let u = 0, d = 0; for (let k = 0; k < a.length; k++) { const x = isNaN(a[k]), y = isNaN(b[k]); if (x && y) continue; u++; d += x || y ? 1 : Math.min(1, Math.abs(a[k] - b[k]) / 2); } out.push([+(d / u).toFixed(3), G[j][0], G[i][0]]); } out.sort((x, y) => x[0] - y[0]); for (const o of out) if (o[0] < .12) bad.push(what + ' look alike: ' + o.join(' ')); return out.slice(0, 5); };
    const C = Object.keys(CROPS), D = Object.keys(DISHES);
    for (const id of C) {
      if (!CROPART[id] || !PLANTS[id]) bad.push(id + ' has no drawing of its own');
      const frames = Array.from({length:5}, (_,st)=>cropSprite(id,st,4));
      const s=frames[4], {data:d,width:w,height:h}=px(s);
      let a=w,b=-1;
      for(let y=PBY-3;y<h;y++) for(let x=0;x<w;x++) if(d[(y*w+x)*4+3]) { a=Math.min(a,x);b=Math.max(b,x); }
      // The new art can spread over two tiles. Its penultimate picture is a shared sprout.
      const packed=twoOn && CROPPIC[id];
      if (b-a+1>(packed?2*T:15)) bad.push(id+' foot is '+(b-a+1)+' wide');
      if (packed) {
        if(!s.body || frames.some(c=>!grey(c).n) || s===frames[3]) bad.push(id+' missing growth stage or light flag');
      } else if(grey(frames[3]).n>grey(s).n*1.35) bad.push(id+' shrinks when ripe');
    }
    for (const id of D) if (!DISHART[id]) bad.push(id + ' has no drawing of its own');
    const pics = l => l.map(id => [id, icon(id)]);
    const res = { crops: near(pics(C), 'crops'), plants: near(C.map(id => [id, cropSprite(id, 4, 4)]), 'plants'), dishes: near(pics(D), 'dishes'), things: near(pics(Object.keys({ ...WILDART, ...THINGART, ...WEARART }).filter(id => inTwo(id) && !/_bar$/.test(id))), 'things') };
    for (const id of Object.keys({ ...WILDART, ...THINGART, ...WEARART })) { if (!inTwo(id)) continue; if (grey(icon(id, 1)).n < 20) bad.push(id + ' small picture is empty'); }
    for (const k of Object.keys(DECART)) for (let v = 0; v < 8; v++) if (grey(decorSprite(k, v, '4aa83a')).n < 12) bad.push('ground plant ' + k + v + ' is empty');
    { const W = [0, 1, 2, 3, 4, 5].map(v => ['weed' + v, weedSprite(v)]); res.weeds = near(W, 'weeds'); }
    for (const it of Object.values(ITEMS)) if (CROPS[it.id] || DISHES[it.id] || it.grows) if (grey(icon(it.id, 1)).n < 20) bad.push(it.id + ' small picture is empty');
    // a mod crop borrows the look of the crop it names
    CROPS.zz_test = { ...CROPS.tomato, id: 'zz_test', like: 'tomato', c1: '4a6af0' }; if (grey(cropSprite('zz_test', 4, 4)).n < 100) bad.push('mod crop is empty'); delete CROPS.zz_test;
    return { n: [C.length, D.length], res, bad };
  })()`);
  if(process.argv[2]){
    const png=await g.E(`(()=>{
      const ids=Object.keys(DISHES), c=mk(10*32,Math.ceil(ids.length/10)*32),ctx=c.getContext('2d');
      ctx.fillStyle='#cfaa75';ctx.fillRect(0,0,c.width,c.height);
      ids.forEach((id,i)=>ctx.drawImage(icon(id),i%10*32+3,Math.floor(i/10)*32+3));
      return c.toDataURL()
    })()`);
    require('fs').writeFileSync(process.argv[2],Buffer.from(png.split(',')[1],'base64'));
  }
  console.log(`${r.n[0]} crops, ${r.n[1]} dishes. Closest pairs (0 = same shape):`); for (const k in r.res) console.log(' ', k, r.res[k].map(x => x.join(' ')).join(' | '));
  // every row of a field is seen: a plant with others in front of it has a picture too (for a while the new pictures had none)
  r.bad.push(...await g.E(`(()=>{const o=[];for(const c of Object.values(CROPS))if(inTwo(c.id))for(const st of [0,1,2,3,4])for(const rank of [0,1,2,3]){const q=rowSprite(c.id,st,4,rank,0),d=(q.hi||q).getContext('2d').getImageData(0,0,(q.hi||q).width,(q.hi||q).height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>120)n++;if(n<8)o.push(c.id+' cannot be seen, step '+st+', row '+rank)}return o})()`));
  r.bad.forEach(b => console.log('BAD', b)); g.errs.forEach(e => console.log('ERROR', e)); await g.close();
  const ok = !r.bad.length && !g.errs.length; console.log(ok ? 'PASS' : 'FAIL'); process.exit(ok ? 0 : 1);
})().catch(e => { console.error(String(e).slice(0, 600)); process.exit(1); });
