// ---------- behind the face in the talk window: the very place where that person stands, twice as far away and a little pale ----------
{
  let last = '', pic = null;
  const here = id => npcs.find(n => n.id === id) || P;
  const view = id => {
    const n = here(id), m = MAP, W = Math.min(160, m.w * T), tx = clamp(n.x / T, 5, Math.max(5, m.w - 5)), ty = clamp(n.y / T - 3, 5, Math.max(5, m.h - 5)), hour = S.time < 1080 ? 0 : S.time < 1170 ? 1 : 2, key = [m.id, tx / 2 | 0, ty / 2 | 0, hour, S.days].join();
    if (key === last) return pic; const a = snapMap(m.id, tx, ty, W, W), c = mk(PS, PS), g = c.getContext('2d'); g.imageSmoothingEnabled = true; g.drawImage(a, 0, 0, W, W, 0, 0, PS, PS);
    const d = g.getImageData(0, 0, PS, PS), p = d.data, veil = m.room ? [232, 200, 150] : [[214, 236, 232], [248, 196, 142], [44, 50, 104]][hour], k = m.room ? .3 : [.4, .46, .62][hour];
    for (let i = 0; i < p.length; i += 4) { const empty = p[i + 3] < 9; for (let j = 0; j < 3; j++) p[i + j] = Math.round(((empty ? veil[j] : p[i + j]) * (1 - k) + veil[j] * k) / 10) * 10; p[i + 3] = 255; } // steps of ten, so that it stays a drawing and does not turn into a blur
    g.putImageData(d, 0, 0); last = key; return pic = c;
  };
  const plain = backdrop; let who = null; backdrop = (map, hour) => { if (!who || !S.two || !MAP || MAP.dun) return plain(map, hour); try { return view(who); } catch (e) { return plain(map, hour); } };
  const face0 = liveFace; liveFace = (id, text, mood) => { who = id; try { return face0(id, text, mood); } finally { who = null; } };
}
