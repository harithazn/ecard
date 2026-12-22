// ---------- icons for what the well gives and what is made of it ----------
Object.assign(ICON, {
  drumcan(p, a, b) { p.box(3, 2, 10, 12, a).ell(7.5, 2, 5, 1.6, tone(a, 1)).rect(3, 5, 10, 1, tone(a, -1.6)).rect(3, 10, 10, 1, tone(a, -1.6)).rect(6, 6, 4, 4, b).set(7, 7, tone(b, -2)).set(8, 8, tone(b, -2)).set(9, 1, '222'); },
  pellets(p, a, b) { p.poly([[3, 6], [12, 6], [13, 14], [2, 14]], b, x => tone(b, x > 10 ? -1 : 0)).rect(4, 4, 8, 2, tone(b, -1)); for (const [x, y] of [[4, 8], [7, 7], [10, 8], [5, 11], [8, 10], [11, 11], [7, 13], [3, 13], [10, 13]]) p.set(x, y, a).set(x + 1, y, tone(a, 1)); p.set(14, 14, a).set(1, 14, a); },
  tarpot(p, a, b) { p.ell(7.5, 10, 6, 5, b).ell(7.5, 6, 6, 2.4, tone(b, 1)).ell(7.5, 6, 4.6, 1.6, a).line(12, 7, 13, 12, a, 2).line(3, 3, 9, 7, 'a86').set(6, 6, tone(a, 2)); },
  waxblock(p, a, b) { p.box(2, 8, 8, 6, a).box(6, 4, 8, 6, tone(a, .4)).line(3, 11, 8, 11, b).line(8, 7, 12, 7, b).line(10, 1, 10, 4, 'a86').set(10, 1, 'fa4'); },
  g_motor(p, a, b) { p.box(4, 1, 8, 6, a).rect(5, 2, 5, 1, tone(a, 2)).rect(7, 7, 2, 6, b).ell(7.5, 13.5, 4.4, 1.4, tone(b, -1)).line(12, 4, 15, 3, '432', 2).rect(3, 8, 5, 1, b); },
  g_hood(p, a, b) { p.ell(7.5, 7, 6, 6, a).ell(7.5, 7, 3.4, 3.4, tone(a, -1.6)).ell(7.5, 7, 2.6, 2.6, b).set(6, 6, 'fff').box(3, 12, 10, 3, tone(a, -.6)).ell(1.8, 7, 1.2, 1.6, tone(a, -1)).ell(13.4, 7, 1.2, 1.6, tone(a, -1)); },
  g_seal(p, a, b) { p.box(2, 3, 12, 8, b).line(2, 3, 8, 8, 'cba').line(13, 3, 8, 8, 'cba').ell(8, 10, 3.6, 3.6, a).ell(8, 10, 1.8, 1.8, tone(a, 1.4)).set(8, 10, tone(a, -2)); },
});
