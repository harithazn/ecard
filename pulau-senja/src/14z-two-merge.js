// ---------- a farm from before the machines were merged: what stood there becomes the new one, and goes on with its work ----------
function swapOld(s) {
  const walk = o => { if (!o || typeof o !== 'object') return; if (typeof o.id === 'string' && Object.hasOwn(SAMEAS, o.id)) o.id = SAMEAS[o.id]; if (Object.hasOwn(SAMEAS, o.f)) o.f = SAMEAS[o.f]; for (const k in o) walk(o[k]); };
  for (const k of ['inv', 'ship', 'maps', 'home', 'sold']) walk(s[k]); for (const a in SAMEAS) { if (s.found && s.found[a]) s.found[SAMEAS[a]] = 1; if (s.crafted && s.crafted.includes(a) && !s.crafted.includes(SAMEAS[a])) s.crafted.push(SAMEAS[a]); } if (s.crafted) s.crafted = s.crafted.filter(a => !SAMEAS[a] && a !== 'cloud_jar');
  let jars = 0; for (const m in s.maps) { const O = s.maps[m].objs; for (const k in O) if (O[k].id === 'cloud_jar') { delete O[k]; jars++; } } s.inv.forEach((q, i) => { if (q && q.id === 'cloud_jar') { s.inv[i] = null; jars += q.n; } });
  if (jars) s.mail.push({ t: 'Old Cog', x: 'I took your Cloud Jar apart, because I have a better idea for the cloud. Here it is back. Keep it until you hear from me.', i: [['candy_cloud', jars]] });
}
{ const plain = beginGame; beginGame = (s, fresh) => { if (!fresh) swapOld(s); return plain(s, fresh); }; }
