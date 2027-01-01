// Runs in the page, inside the game. The words on the picture, walking, and what a clip needs to get a festival going
(() => {
  npcMark = () => ''; drawTarget = () => {}; petObj = null; { const plain = shoved; shoved = (...a) => { const t = fx.text; fx.text = () => {}; const r = plain(...a); fx.text = t; return r; }; } { const plain = sfx; sfx = (...a) => clip.rec && !clip.mute ? plain(...a) : 0; } { const plain = speak; speak = (...a) => clip.rec && !clip.mute ? plain(...a) : 0; } { const plain = musicTick; musicTick = dt => AU.on ? plain(dt) : 0; }
  const css = document.createElement('style'); css.textContent = `
#hud,#toasts,#banner,#stick,#actB{display:none!important}
#tk{position:fixed;inset:0;z-index:99999;pointer-events:none;font-family:Pix,monospace;color:#fff}
#tk .cap{position:absolute;left:34px;right:34px;top:118px;text-align:center;font-weight:600;font-size:45px;line-height:1.06;letter-spacing:-.5px;text-wrap:balance}
#tk .cap,#tk .big{text-shadow:${[[-4, 0], [4, 0], [0, -4], [0, 4], [-4, -2], [-4, 2], [4, -2], [4, 2], [-2, -4], [2, -4], [-2, 4], [2, 4], [0, 8], [-4, 6], [4, 6], [-2, 8], [2, 8]].map(([x, y]) => `${x}px ${y}px 0 #2b1420`).join()}}
#tk .cap b,#tk .big b{color:#ffd84a;font-weight:600}
#tk .count{font-size:64px}#tk .count i{font-style:normal;font-size:34px;color:#ffe9b0}#tk .low{top:auto;bottom:236px}#tk .cap img{width:182px;height:182px;margin-top:14px;image-rendering:pixelated;filter:drop-shadow(0 6px 0 #2b1420)}
#tk .tag{position:absolute;left:50%;top:70px;transform:translateX(-50%);white-space:nowrap;background:#fff3cf;color:#4a2314;font-weight:600;font-size:21px;line-height:1;padding:9px 16px 10px;box-shadow:0 -4px 0 #fff3cf,0 4px 0 #fff3cf,-4px 0 0 #4a2314,4px 0 0 #4a2314,0 -8px 0 #4a2314,0 8px 0 #4a2314,0 12px 0 rgba(43,20,32,.45)}
#tk .say{position:absolute;left:26px;right:26px;bottom:232px;display:flex;gap:14px;align-items:center;background:#fff3cf;color:#3a1a10;padding:12px 16px;min-height:96px;font-size:27px;line-height:1.14;box-shadow:0 -4px 0 #fff3cf,0 4px 0 #fff3cf,-4px 0 0 #4a2314,4px 0 0 #4a2314,0 -8px 0 #4a2314,0 8px 0 #4a2314,0 14px 0 rgba(43,20,32,.4)}
#tk .say{justify-content:flex-start}#tk .say>div{flex:1}#tk .say img{width:96px;height:96px;image-rendering:pixelated;flex:none}#tk .say strong{display:block;color:#a8362a;font-weight:600;font-size:22px}
#tk .end{position:absolute;left:0;right:0;bottom:226px;text-align:center}#tk .end .big{font-weight:600;font-size:64px;line-height:1}#tk .end .tag{position:static;display:inline-block;transform:none;margin-top:20px}
#tk .pop{animation:tkpop .24s steps(4)}@keyframes tkpop{0%{transform:scale(.55)}70%{transform:scale(1.1)}100%{transform:scale(1)}}
#tk .tag.pop{animation:none}
/* little scenes: the picture in the middle, the words under it */
#panel.cutting .cutfoot{display:none!important}#panel.cutting .cutc{position:absolute;inset:0;width:540px;height:960px;object-fit:fill}
body.veil #panel{visibility:hidden!important}body.veil #cv{filter:none!important}
`; document.head.append(css);
  const box = h('div', { id: 'tk' }), slot = {}; document.body.append(box);
  const put = (k, el) => { if (slot[k]) slot[k].remove(); slot[k] = el; if (el) box.append(el); return el; };
  const words = (cls, s) => { const e = h('div', { class: cls }); e.innerHTML = s.replace(/\*(.+?)\*/g, '<b>$1</b>').replace(/\n/g, '<br>'); return e; };
  window.clip = {
    rec: 0, takes: 0, done: 0, mute: 0, pic: '', put,
    sec: s => new Promise(r => setTimeout(r, s * 1000)),
    roll() { clip.rec = ++clip.takes; AU.on = 1; }, stop() { clip.rec = 0; AU.on = 0; }, async shot() { if (!STILL) return; clip.pic = 'x'; while (clip.pic) await clip.sec(.02); },
    veil(on = 1) { document.body.classList.toggle('veil', !!on); },
    // music before the first picture, so that the film opens in the middle of a tune
    async music(id, lead = 7) { if (STILL) return; audioOn(); for (const q of WARM) for (let v = 0; v < SOUND[q].n; v++) getBuf(`s:${q}:${v}`); if (id) { setTune(id); restT = 0; } AU.on = 1; clip.mute = 1; await clip.sec(lead); clip.mute = 0; AU.on = 0; },
    async pan(x0, y0, x1, y1, s) { const a = performance.now(); camSnap = 1; for (;;) { const u = Math.min(1, (performance.now() - a) / 1000 / s), e = u * u * (3 - 2 * u); window.CT = [(x0 + (x1 - x0) * e) * 16 + 8, (y0 + (y1 - y0) * e) * 16 + 8]; if (u >= 1) break; await clip.sec(.01); } },
    // little scenes: one entry for every shot, [seconds, words]. 0 seconds leaves the shot out
    async cuts(L) { for (let i = 0; i < 400 && !cut; i++) await clip.sec(.03); for (const [s, t, low] of L) { if (!cut) { clip.log('the scene is over'); return; } if (!s) { nextShot(); continue; } cut.long = s; const me = cut.i; if (t !== undefined) clip.cap(t, low); if (STILL) { await clip.sec(s * .62); await clip.shot(); } while (cut && cut.i === me) await clip.sec(.01); } },
    cap(s, low, pic) { const e = s ? words('cap pop' + (low ? ' low' : ''), s) : null; if (e && pic) e.append(h('br'), pic); put('cap', e); }, tag(s) { put('tag', s ? words('tag', s) : null); },
    say(id, s, ms) { put('say', s ? h('div', { class: 'say pop' }, id ? face(id, 96) : null, h('div', null, id ? h('strong', null, NPCS[id] ? NPCS[id].n : id) : null, s)) : null); if (s && id && NPCS[id]) speak(id, s); },
    end(s, n) { put('end', s ? h('div', { class: 'end pop' }, words('big', s), words('tag', n)) : null); },
    // a number that only nods when it goes up
    count(s) { let e = document.querySelector('#tk .count'); if (!s) { if (e) e.remove(); return; } if (!e) { e = h('div', { class: 'cap count' }); document.querySelector('#tk').append(e); } e.innerHTML = s; for (const a of e.getAnimations()) a.cancel(); e.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.14)' }, { transform: 'scale(1)' }], { duration: 260, easing: 'steps(5)' }); },
    // the camera drifts to where it is told, a little every picture. goal(x, y) in squares
    drift(x, y, k = .05) { clip.goal = [x * 16 + 8, y * 16 + 8, k]; if (clip.drifting) return; clip.drifting = 1; if (!window.CT) window.CT = clip.goal.slice(0, 2); (async () => { while (clip.drifting && !clip.done) { const g = clip.goal; window.CT = [CT[0] + (g[0] - CT[0]) * g[2], CT[1] + (g[1] - CT[1]) * g[2]]; camSnap = 1; await clip.sec(.033); } })(); },
    // the camera goes slowly nearer or further away
    async glide(z, sec) { const a = CAM.to, n = Math.round(sec * 30); for (let i = 1; i <= n && !clip.done; i++) { const q = i / n; clip.zoom(a + (z - a) * q * q * (3 - 2 * q)); await clip.sec(.033); } },
    log: s => console.log('clip:' + (typeof s === 'string' ? s : JSON.stringify(s))),
    look(x, y) { window.CT = x === undefined ? null : [x * 16 + 8, y * 16 + 8]; }, zoom(z, now) { CAM.to = clamp(z, .5, 1.75); if (now) { CAM.z = CAM.to; gpuView(); camSnap = 1; } },
    near: z => 6 / (zoomBase * 1.375) ? clamp(zoomBase * 1.375 / 6, 1, 1.75) : 1,
    at(x, y, d = 0) { P.x = x * 16 + 8; P.y = y * 16 + 8; P.dir = d; input.mx = input.my = 0; },
    // walk there like a player does, round everything that stands in the way
    path(x, y) { const s = [P.x / 16 | 0, P.y / 16 | 0], from = new Map([[K(...s), null]]), Q = [s]; for (let i = 0; i < Q.length; i++) { const [a, b] = Q[i]; if (a === x && b === y) { const L = []; let q = K(a, b); while (q) { L.unshift(unK(q)); q = from.get(q); } return L.slice(1); } for (const [u, v] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = K(a + u, b + v); if (from.has(k) || solid(a + u, b + v) || a + u < 1 || b + v < 1) continue; from.set(k, K(a, b)); Q.push([a + u, b + v]); } } return null; },
    async walk(x, y, d, max = 9) { const L = clip.path(x, y); if (!L) { clip.log('no way to ' + x + ',' + y); return 0; } const t0 = performance.now(); let was = P.x + P.y, stuck = 0; for (let i = 0; i < L.length; i++) { const [tx, ty] = [L[i][0] * 16 + 8, L[i][1] * 16 + 8]; while (Math.abs(P.x - tx) > 3 || Math.abs(P.y - ty) > 3) { const dx = tx - P.x, dy = ty - P.y; input.mx = Math.abs(dx) > 2 ? Math.sign(dx) : 0; input.my = Math.abs(dy) > 2 ? Math.sign(dy) : 0; await clip.sec(.01); if (performance.now() - t0 > max * 1000) { input.mx = input.my = 0; return 0; } const q = P.x + P.y; stuck = Math.abs(q - was) < .05 ? stuck + 1 : 0; was = q; if (stuck > 12) { P.x = tx; P.y = ty; stuck = 0; } } } input.mx = input.my = 0; if (d !== undefined) P.dir = d; return 1; },
    // the morning of a festival, in a village that stands again
    fest(t, time = 660, y = 1, at) { const f = FESTS.find(f => f.t === t); closeUI(1); queue.length = 0; S.two.wind = 1; S.seen.fetch = 1; S.two.dinner = 1; S.town.old = 1; S.two.bala = 2; S.two.bakers = 1; S.seen.ringTip = S.flags.ringTip = 1; S.houseLv = 2; for (const q of FESTS) S.two.fest[q.t] = 1; for (const i in S.npc) { S.npc[i].met = 1; S.npc[i].p = HEART * 5; }
      S.year = y; S.season = f.s; S.day = f.d; S.days = (y - 1) * 112 + f.s * 28 + f.d; S.time = time; S.weather = t === 'rain' ? 'rain' : t === 'snow' ? 'snow' : 'sun'; S.gold = 5000; for (const k in MAPS) delete MAPS[k]; if (typeof clearGlade === 'function') clearGlade(); if (FESTDAWN[t]) FESTDAWN[t]({}); const m = FESTAT[t], b = BOOTHAT[m]; S.seen[m] = 1; S.energy = maxEN(); npcTick = 0; enterMap(m, ...(at || [b[0] - 5, b[1] + 4]), 0); closeUI(1); queue.length = 0; clip.hold = 1; return f; },
    quiet() { closeUI(1); queue.length = 0; fx.ts.length = 0; warping = 0; },
    thing: k => MAP.fest.things.find(t => t.k === k || typeof k === 'function' && k(t)),
    tap(re, all) { const L = [...document.querySelectorAll('#panel button')].filter(b => !b.disabled), b = typeof re === 'string' ? document.querySelector('#panel ' + re) : L.find(b => re.test(b.textContent.trim())); if (!b) { clip.log('no button ' + re + ' in ' + L.map(b => b.textContent.trim().slice(0, 18)).join(',')); return 0; } b.click(); return 1; },
    use() { const i = interactInfo(); if (!i) { clip.log('nothing to use at ' + [P.x / 16 | 0, P.y / 16 | 0, P.dir]); return ''; } clip.log('use: ' + i.label); i.fn(); return i.label; },
    words: () => uiOpen ? document.querySelector('#panel').innerText.replace(/\s+/g, ' ').slice(0, 400) : '',
  };
  return 1;
})()
