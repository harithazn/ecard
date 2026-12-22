// ---------- sprites for the inventions. Placed things are 16 by 23 and stand on their bottom edge ----------
Object.assign(ICON, {
  stormcell(p, a, b) { p.rect(5, 1, 6, 2, 'a86').ell(7.5, 9, 5, 5.4, b).ell(6.5, 8, 3, 3.6, tone(b, 1), 1); p.line(9, 4, 6, 9, a).line(6, 9, 9, 9, a).line(9, 9, 6, 13, a).set(4, 6, 'fff'); },
  g_knife(p, a, b) { p.line(2, 13, 7, 8, '853', 3).line(3, 12, 7, 8, b); p.poly([[7, 8], [12, 2], [14, 2], [12, 7], [9, 10]], a, (x, y) => tone(a, x + y < 15 ? 1 : -1)); },
  g_trowel(p, a, b) { p.line(2, 13, 6, 9, b, 3).line(6, 9, 8, 7, '888', 2); p.poly([[7, 6], [11, 1], [14, 4], [13, 6], [9, 9]], a, (x, y) => tone(a, x + y < 15 ? 1 : -1)); },
  g_grapple(p, a, b) { p.ell(6, 10, 4.6, 4.2, a).ell(6, 10, 2.4, 2, tone(a, -2)).line(9, 7, 12, 4, a, 2).line(12, 4, 14, 6, b, 2).line(12, 4, 10, 1, b, 2).line(12, 4, 14, 1, b); },
  g_wayang(p, a, b) { p.line(7, 8, 7, 15, '642').ell(8, 3.5, 2.4, 2.4, a).poly([[5, 6], [11, 6], [12, 12], [4, 12]], b, (x) => tone(b, x < 7 ? 1 : 0)).line(5, 7, 1, 10, a).line(11, 7, 14, 4, a).set(9, 3, '222').rect(6, 1, 4, 1, 'fc4'); },
  g_whistle(p, a, b) { p.poly([[2, 8], [10, 5], [14, 8], [10, 11], [3, 11]], a, (x, y) => tone(a, y < 8 ? 1 : -1)).ell(5, 8, 2.6, 2.6, b).set(4, 7, 'fff').line(8, 4, 12, 4, tone(a, 1), 2).line(1, 12, 5, 14, 'c33'); },
  g_glass(p, a, b) { p.rect(3, 1, 10, 2, 'c90').rect(3, 13, 10, 2, 'c90').poly([[4, 3], [11, 3], [8, 8], [7, 8]], 'def').poly([[7, 8], [8, 8], [11, 12], [4, 12]], 'def').poly([[6, 5], [9, 5], [8, 8], [7, 8]], a).poly([[5, 12], [7, 10], [10, 12]], b); },
});
Object.assign(PLACED, {
  gate(p, a, b) { p.rect(0, 7, 2, 15, b).rect(14, 7, 2, 15, b).rect(2, 10, 12, 2, a).rect(2, 17, 12, 2, a); for (let i = 3; i < 13; i += 3) p.rect(i, 8, 2, 12, tone(a, 1)); p.set(11, 14, 'fc4').set(12, 14, 'fc4'); },
  d_table(p, a, b) { p.rect(1, 13, 3, 9, '7a4a24').rect(12, 13, 3, 9, '7a4a24').rect(3, 18, 10, 2, '8a5a2c'); p.box(0, 10, 16, 4, a); for (let i = 2; i < 15; i += 4) p.set(i, 12, tone(a, -1.6)); p.rect(1, 6, 4, 4, tone(b, -.6)).rect(0, 5, 6, 2, b).set(1, 5, 'e8f0f8'); p.line(9, 9, 13, 5, 'a86a30', 2).rect(12, 3, 3, 4, b).set(12, 3, 'e8f0f8'); p.rect(6, 15, 4, 3, 'c8583a').rect(6, 15, 4, 1, 'e87a50'); },
  d_mast(p, a, b) { p.rect(3, 19, 10, 3, '765').rect(5, 17, 6, 2, '876').rect(7, 3, 2, 14, a).line(3, 9, 12, 9, a).line(4, 13, 11, 13, a).ell(7.5, 2, 2, 2, b).set(3, 8, b).set(12, 8, b); },
  d_coil(p, a, b) { p.box(2, 17, 12, 5, '654').rect(6, 6, 4, 11, '432'); for (let i = 0; i < 5; i++) p.ell(7.5, 7.5 + i * 2, 4.6, 1.2, i % 2 ? tone(a, -1) : a); p.ell(7.5, 4, 3.4, 3.2, b).set(6, 3, 'fff'); },
  d_jar(p, a, b) { p.ell(7.5, 14, 6.6, 7.6, a).ell(7.5, 16, 5, 4.4, b).rect(4, 5, 8, 3, 'a86').ell(5, 15, 2.6, 2, 'fff').ell(9, 14, 3, 2.4, 'fff').set(3, 11, 'fff').set(3, 12, 'fff'); },
  d_dome(p, a, b) { p.box(1, 18, 14, 4, '876').ell(7.5, 13, 7, 8, a).rect(1, 18, 14, 1, 'a98').ell(7.5, 15, 3.4, 3, b).line(7, 17, 7, 12, tone(b, -2)).set(4, 8, 'fff').set(3, 10, 'fff').set(5, 7, 'fff').set(9, 13, 'f7a').set(5, 14, 'fc4'); },
  d_gate(p, a, b) { p.rect(1, 5, 3, 17, '667').rect(12, 5, 3, 17, '667').rect(1, 3, 14, 3, '778').ell(7.5, 14, 4, 7.6, a).ell(7.5, 14, 2.2, 5, tone(a, 2)).set(2, 8, b).set(13, 8, b).set(7, 4, b).set(8, 4, b); },
  d_crab(p, a, b) { p.box(4, 6, 8, 6, 'b87').ell(7.5, 15, 6, 4.2, a).ell(6, 14, 3, 1.6, tone(a, 1), 1).ell(1.6, 11, 1.8, 2.2, a).ell(13.4, 11, 1.8, 2.2, a).line(3, 18, 1, 21, a).line(12, 18, 14, 21, a).line(5, 19, 4, 21, a).line(10, 19, 11, 21, a).set(5, 13, '222').set(10, 13, '222').set(6, 16, b).set(9, 16, b); },
  d_monkey(p, a, b) { p.ell(7.5, 17, 4.6, 5, a).ell(7.5, 18, 2.6, 3, b).ell(7.5, 8, 5, 4.6, a).ell(7.5, 9, 3.4, 3, b).ell(2.4, 8, 1.4, 1.8, b).ell(12.6, 8, 1.4, 1.8, b).rect(3, 3, 9, 2, 'fc3').rect(5, 1, 5, 2, 'fc3').set(6, 8, '222').set(9, 8, '222').line(6, 11, 9, 11, '732').line(12, 18, 15, 13, a); },
  d_golem(p, a, b) { p.box(3, 10, 10, 8, a).box(4, 4, 8, 6, tone(a, 1)).rect(6, 6, 1, 2, b).rect(9, 6, 1, 2, b).ell(7.5, 14, 2, 2, b).rect(0, 11, 3, 7, a).rect(13, 11, 3, 7, a).rect(4, 18, 3, 4, tone(a, -1)).rect(9, 18, 3, 4, tone(a, -1)).line(7, 3, 9, 1, '5a4').set(10, 1, '7c5'); },
});
