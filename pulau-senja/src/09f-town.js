// ---------- living in tents: where people are while their houses are broken ----------
// anybody who would be under a broken roof stands beside the tent by day, and sleeps inside it at night
{ const plain = npcPlan, order = Object.keys(NPCS); npcPlan = id => {
  const p = plain(id); if (!p || typeof p[0] !== 'string' || !p[0].startsWith('in:')) return p; const [, pm, k] = p[0].split(':'); if (!ruined(k)) return p; const b = getMap(pm).blds.find(b => b.k === k), h = S.time / 60; if (!b) return p;
  if (h < 6.5 || h >= 22) return null; const crew = residents(p[0]), i = Math.max(0, crew.indexOf(id)); if (crew.length > 1 || !crew.length) return [pm, b.x + 2 + (crew.length ? i : order.indexOf(id) % 5), b.y + 1 + (i & 1)]; return [pm, b.x + 5, b.y + 1];
}; }
