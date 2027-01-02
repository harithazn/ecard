// Films the real game, picture by picture, as an upright video with its own sound. const { film } = require('./rig')
// Time does not run by itself here: every picture moves the game on by 1/30 second, so a slow computer makes the same smooth film.
// The sound goes into an offline mixer. Its clock only runs while the film runs, so a cut in the picture is no cut in the music.
const fs = require('fs'), path = require('path'), os = require('os'), { spawn, spawnSync } = require('child_process'), { chromium } = require('playwright');
const FPS = 30, CLOCK = `(()=>{let now=0,id=1;const T=new Map(),R=new Map(),D0=1800000000000,rst=window.setTimeout.bind(window),pn=performance.now.bind(performance);window.realNow=pn;window.realWait=ms=>new Promise(r=>rst(r,ms));
performance.now=()=>now;Date.now=()=>D0+now;const put=(f,ms,a,ev)=>{const k=++id;T.set(k,{at:now+Math.max(0,+ms||0),f,a,ev});return k};
window.setTimeout=(f,ms,...a)=>put(f,ms,a,0);window.setInterval=(f,ms,...a)=>put(f,ms,a,Math.max(4,+ms||4));window.clearTimeout=window.clearInterval=k=>{T.delete(k)};
window.requestAnimationFrame=f=>{const k=++id;R.set(k,f);return k};window.cancelAnimationFrame=k=>{R.delete(k)};const A=new Map();
window.VT={get now(){return now},step(ms){const end=now+ms;AU.base=now;for(let n=0;n<4000;n++){let b=null,bk=0;for(const [k,t] of T)if(t.at<=end&&(!b||t.at<b.at)){b=t;bk=k}if(!b)break;now=Math.max(now,b.at);if(b.ev)b.at=now+b.ev;else T.delete(bk);try{b.f(...b.a)}catch(e){console.error(e)}}now=end;if(AU.on)AU.t+=ms;AU.base=end;
const q=[...R.values()];R.clear();for(const f of q)try{f(now)}catch(e){console.error(e)}
for(const a of document.getAnimations()){if(!A.has(a)){A.set(a,now);try{a.pause()}catch(e){}}try{const t=(now-A.get(a))*a.playbackRate,z=a.effect.getComputedTiming().endTime;if(z!==Infinity&&t>=z){a.finish();A.delete(a)}else a.currentTime=t}catch(e){}}}};
const SRATE=48000;let off=null;window.AU={on:0,t:0,base:0,start(sec){const o=new OfflineAudioContext(2,Math.ceil(sec*SRATE),SRATE);off=o;Object.defineProperty(o,'currentTime',{get:()=>Math.max(0,(AU.t+(AU.on?now-AU.base:0))/1000)});Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();o.suspend=()=>Promise.resolve();o.close=()=>Promise.resolve();
const plain=o.createBufferSource.bind(o);o.createBufferSource=()=>{const n=plain(),st=n.start.bind(n),sp=n.stop.bind(n);let ended=null,run=0;Object.defineProperty(n,'onended',{set:f=>{ended=f},get:()=>ended});n.start=(w,a,b)=>{const at=Math.max(w||0,o.currentTime);run=1;b===undefined?st(at,a||0):st(at,a||0,b);if(!n.loop&&n.buffer)put(()=>{if(ended)ended()},(at-o.currentTime+n.buffer.duration/(n.playbackRate.value||1))*1000,[],0)};n.stop=w=>{if(run)sp(Math.max(w||0,o.currentTime))};return n};return o},
async mix(){const b=await OfflineAudioContext.prototype.startRendering.call(off),L=b.getChannelData(0),R2=b.getChannelData(1),d=new Int16Array(L.length*2);for(let i=0;i<L.length;i++){d[i*2]=Math.max(-1,Math.min(1,L[i]))*32767;d[i*2+1]=Math.max(-1,Math.min(1,R2[i]))*32767}return d}};
const dis=AudioNode.prototype.disconnect;AudioNode.prototype.disconnect=function(){if(!off)return dis.apply(this,arguments)};
window.AudioContext=window.webkitAudioContext=function(){return AU.start(window.CLIPLEN)};window.Worker=undefined;
})();`;
const SHOW = fs.readFileSync(path.join(__dirname, 'show.page.js'), 'utf8');
// script: what happens, in the words of show.page.js. out: the mp4. still: only take the pictures asked for with clip.shot(), as still0.jpg, still1.jpg, ...
exports.film = async (name, script, { out, secs = 60, seed = 5, still = '', w = 540, h = 960, log = 1 } = {}) => {
  let s = fs.readFileSync(process.env.GAME_FILE || path.join(__dirname, '../../dist/index.html'), 'utf8'); const i = s.lastIndexOf('})();'); s = s.slice(0, i) + 'window.__=c=>eval(c);\n' + s.slice(i);
  const swap = (a, b) => { if (!s.includes(a)) throw Error('not found: ' + a); s = s.replace(a, () => b); };
  swap('<script id="audiolib">', `<script>{let a=${seed};Math.random=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}</script><script id="audiolib">`);
  swap('clamp(P.x + CAM.ahead - w / 2, 0, mw - w)', 'clamp((window.CT ? CT[0] : P.x + CAM.ahead * .6) - w / 2, 0, mw - w)'); swap('clamp(P.y - h * .6, 0, mh - h)', 'clamp((window.CT ? CT[1] : P.y - 10) - h * .5, 0, mh - h)'); // the camera can look at something else than you
  swap('const CUTH = 200', 'const CUTH = 384'); swap('clamp(Math.round(VIEW.w / (VIEW.h - (VIEW.h < 480 ? 60 : 78)) * CUTH), 220, 470)', '216'); // little scenes fill the upright picture
  const f = path.join(os.tmpdir(), `banana-clip-${process.pid}-${name}.html`); fs.writeFileSync(f, s); const b = await chromium.launch(), c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1080 / w }); await c.addInitScript(CLOCK); await c.addInitScript(`window.CLIPLEN=${secs + 30};window.STILL=${still ? 1 : 0}`); const p = await c.newPage(), errs = []; p.setDefaultTimeout(60000);
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); else if (log && m.text().startsWith('clip:')) console.log(name, m.text().slice(5)); });
  // sharp(): without it the pictures come out at half the size
  const cdp = await c.newCDPSession(p), sharp = () => cdp.send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1080 / w, mobile: false }), E = x => p.evaluate(x => window.__(x), x); let ff = null, n = 0, stills = 0, begun = -1, st = { rec: 0, done: 0 }; const t0 = Date.now(), run = async k => { for (let i = 0; i < k; i++) await p.evaluate(() => { VT.step(33); }); };
  const snap = async q => Buffer.from((await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: q })).data, 'base64');
  try {
    await sharp(); await p.goto('file://' + f, { timeout: 60000 }); await sharp(); for (let k = 0; k < 80; k++) { await p.evaluate(() => realWait(150)); await run(3); if (k > 5 && await E('!!MAP')) break; }
    await E(`(OPT.scenes=1,startNew({slot:1,look:{skin:'b97a50',hair:'1c1418',hs:'bob',shirt:'2a9a9a',pants:'8a5434'},name:'You',farm:'Banana Creek',diff:'normal',pet:'cat',petName:'Kopi'}),S.town.old=1,S.flags.page=1,S.why=0,0)`); await run(60);
    await E(SHOW); await E(`(()=>{(async()=>{${script}\n})().then(()=>{clip.done=1},e=>{console.error('script '+(e.stack||e));clip.done=1});return 0})()`);
    const silent = out && out.replace(/\.mp4$/, '.silent.mp4'), pcm = out && out.replace(/\.mp4$/, '.pcm');
    if (!still) ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=1080:1920:flags=neighbor:in_range=pc:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', silent], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let k = 0; k < 20000 && !st.done; k++) {
      st = await p.evaluate(async ms => { for (let i = 0; i < 6; i++) { VT.step(ms); for (let j = 0; j < 8; j++) await 0; if (clip.rec && !STILL || clip.pic || clip.done) break; } return { rec: clip.rec, done: clip.done, a: AU.t, pic: clip.pic }; }, 1000 / FPS);
      if (st.pic) { if (still) { await p.evaluate(() => realWait(50)); fs.writeFileSync(still.replace('.jpg', stills++ + '.jpg'), await snap(88)); } await p.evaluate(() => { clip.pic = ''; }); }
      if (st.rec) { if (begun < 0) begun = st.a; if (!still && !ff.stdin.write(await snap(93))) await new Promise(r => ff.stdin.once('drain', r)); if (++n > secs * FPS) { console.log(name, 'TOO LONG'); break; } }
    }
    if (ff) {
      ff.stdin.end(); await new Promise(r => ff.on('close', r)); const A = Buffer.from(await p.evaluate(async () => { const u = new Uint8Array((await AU.mix()).buffer); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); }), 'base64'), a0 = Math.max(0, Math.round((begun - 1000 / FPS) * 48)) * 4, len = n / FPS;
      fs.writeFileSync(pcm, A.subarray(a0, a0 + Math.round(len * 48000) * 4)); spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', silent, '-f', 's16le', '-ar', '48000', '-ac', '2', '-i', pcm, '-af', `loudnorm=I=-15:TP=-1.5:LRA=11,afade=t=in:d=0.08,afade=t=out:st=${Math.max(0, len - .5)}:d=0.5`, '-ar', '48000', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], { stdio: 'inherit' });
    }
  } catch (e) { errs.push('rig ' + (e.stack || e)); }
  if (await p.evaluate(() => devicePixelRatio) !== 1080 / w) errs.push('the pictures are too small'); console.log(name, still ? stills + ' stills,' : n + ' pictures,', (n / FPS).toFixed(1) + ' s,', Math.round((Date.now() - t0) / 1000) + ' s of work,', errs.length ? 'ERRORS ' + [...new Set(errs)].slice(0, 4).join(' | ').slice(0, 900) : 'no errors'); await b.close(); fs.unlinkSync(f); return n;
};
