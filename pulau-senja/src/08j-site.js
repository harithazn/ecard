// ---------- the building site. Miles has one crew for your farm. What you order is marked out at once, and grows a step every night ----------
// S.job = { k, x, y, p nights done, need, help, i } i is the number of a building that is being made bigger. k is 'home' for your own house. S.stood waits until you come and look
const NIGHTS = { coop: 2, pond: 2, silo: 2, barn: 3, shed: 3, pickle: 3, smoke: 3, dairy: 3, mill: 4, statuegold: 4 }, HOMENIGHTS = [2, 3, 3, 4], UPNIGHTS = 2, CREWNAME = 'Miles\'s crew', HELPCOST = 40;
const jobNew = () => S && S.job && S.job.i === undefined && S.job.k !== 'home' ? S.job : null, jobName = J => J.k === 'home' ? 'your house' : `the ${BUILDS[J.k].n}`, jobLeft = J => Math.max(1, J.need - J.p), nightsN = n => n > 1 ? `${n} nights` : '1 night';
const jobAt = (x, y) => { const J = jobNew(); if (!J) return false; const B = BUILDS[J.k]; return x >= J.x && x < J.x + B.w && y <= J.y && y > J.y - B.d; }, jobOn = b => S.job && S.job.i !== undefined && S.blds[S.job.i] === b ? S.job : null;
{ const plain = lotAt; lotAt = (x, y) => jobAt(x, y) ? 'job' : plain(x, y); }
const jobBusy = () => S.job ? `${CREWNAME} is at ${jobName(S.job)}, ${nightsN(jobLeft(S.job))} to go` : null;
function jobPlot(k, x, y) { const B = BUILDS[k], O = objsOf('farm'), So = S.maps.farm.soil; for (let b = y - B.d - 1; b <= y + 1; b++) for (let a = x - 1; a <= x + B.w; a++) { if (O[K(a, b)] && !YOURS.has(O[K(a, b)].t)) delete O[K(a, b)]; if (a >= x && a < x + B.w && b <= y && b > y - B.d) delete So[K(a, b)]; } }
function jobStart(k, x, y) { const L = S.plan.lots[k]; S.job = { k, x, y, p: 0, need: NIGHTS[k] || 2 }; jobPlot(k, x, y); if (L && L.x === x && L.y === y) L.gone = 1; hudDirty = 1; return S.job; }
function jobRaise(b) { S.job = { k: b.k, x: b.x, y: b.y, p: 0, need: UPNIGHTS, i: S.blds.indexOf(b) }; hudDirty = 1; return S.job; }
function jobHome() { S.job = { k: 'home', p: 0, need: HOMENIGHTS[S.houseLv] || 3 }; hudDirty = 1; return S.job; }
const canHelp = J => !!J && !J.help && J.need - J.p > 1;
function dawnSite() { // the last night puts the roof on
  const J = S.job; if (!J) return []; if (J.k !== 'home' && J.i !== undefined && !S.blds[J.i]) { S.job = null; return []; } J.p++; if (J.p < J.need) return [`${CREWNAME} worked on ${jobName(J)}. ${nightsN(jobLeft(J))} to go.`]; S.job = null;
  if (J.k === 'home') { S.houseLv = Math.min(HOUSES.length - 1, S.houseLv + 1); { const O = objsOf('farm'), l = O[K(14, 14)]; if (l && l.id === 'fx_lamp' && !O[K(11, 14)]) { delete O[K(14, 14)]; O[K(11, 14)] = l; } } /* the door of the bigger house is where the lamp stood */ (S.stood = S.stood || []).push({ home: S.houseLv }); return ['Your house is bigger. The crew was very quiet, for a crew.']; }
  if (J.i !== undefined) { const b = S.blds[J.i]; b.lv = Math.min(BUILDS[b.k].up, (b.lv || 1) + 1); (S.stood = S.stood || []).push({ i: J.i, lv: b.lv }); return [`The ${BUILDS[b.k].n} is at level ${b.lv}. ${LEVELS[b.k][b.lv - 1]}.`]; }
  const first = !planDone(J.k); raise(J.k, J.x, J.y, 1); (S.stood = S.stood || []).push({ i: S.blds.length - 1, first: first ? 1 : 0 }); return [`The ${BUILDS[J.k].n} stands. Everybody is waiting for you on the farm.`];
}
// Shown on the to-do list for as long as they are at work
{ const plain = todoList; todoList = () => { const L = plain(), J = S && S.job; if (J) L.push({ k: 'job', t: cap(jobName(J)), s: J.help || !canHelp(J) ? `${nightsN(jobLeft(J))} to go` : `${nightsN(jobLeft(J))} to go. You could lend a hand`, ok: false }); return L; }; }
