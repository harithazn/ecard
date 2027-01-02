// ---------- the trees that were drawn one by one (tools/art/hand/woods.py). Every number of a kind is another tree, and every one has its own year ----------
const TREEFOLK = { jungle: ['kapok', 'fig', 'breadfruit', 'orchidtree', 'evergreen', 'lianatree'], fruit: ['almond', 'paperbark', 'tamarind', 'almond', 'willow', 'tamarind'], bloom: ['flametree', 'flametree', 'jacaranda', 'jacaranda', 'flametree', 'jacaranda'],
  pine: ['fir', 'oldpine', 'fir', 'spruce', 'fir', 'spruce'], palm: ['palm', 'palm2', 'palm3', 'palm', 'palm2', 'palm'], mangrove: ['mangrove', 'mangrove2', 'mangrove3', 'mangrove', 'mangrove2', 'mangrove3'] };
// a picture with its foot in the middle of the lower edge, as all that moves trees expects it
function standTree(k) { const c = two(k); if (!c) return null; if (c.asTree) return c.asTree; const W = Math.ceil(Math.max(c.ax, c.hi.width / 2 - c.ax)) * 4, H = Math.round(c.ay * 2) + 6, o = mk(W, H); o.getContext('2d').drawImage(c.hi, Math.round(W / 2 - c.ax * 2), 0); const t = fine(o); t.two = k; t.body = c.body; return c.asTree = t; }
{ const plain = treeSprite; treeSprite = (kind, v, fruit, st) => { const L = !fruit && twoOn && TREEFOLK[kind]; const n = L && L[(v || 0) % L.length]; return n && standTree('p/' + (kind === 'palm' && WARMLAND() ? n : ofYear(n))) || plain(kind, v, fruit, st); }; } // no snow on the beach
{ const plain = bananaPlant; bananaPlant = (v, st = 2) => twoOn && standTree('p/' + ofYear('banana' + (v || 0) % 3 + 'abc'[st])) || plain(v, st); }

// the fruit trees of the farm (tools/art/hand/orchard.py): the tree of the season, and over it what hangs on it now
const ORCHARD = { lime: 'lime', lychee: 'lychee', mango: 'mango', coconut: 'coconut', starfruit: 'starfruit', island_fig: 'figtree', cacao: 'cacao', mandarin: 'mandarin' };
function standFruit(n, st) { const k = ofYear(n), t = standTree('p/' + k); if (!t || st === 'l' || !st) return t; const o = (t.hang = t.hang || {})[st]; if (o) return o; const c = two('p/' + k), h = two('p/' + n + '_' + st); if (!h) return t; const q = mk(t.hi.width, t.hi.height), g = q.getContext('2d'); g.drawImage(t.hi, 0, 0); g.drawImage(h.hi, Math.round(q.width / 2 - h.ax * 2), Math.round((c.ay - h.ay) * 2)); const r = fine(q); r.two = k; r.body = t.body; return t.hang[st] = r; }
{ const plain = treeSprite; treeSprite = (kind, v, fruit, st) => fruit && twoOn && ORCHARD[fruit] && standFruit(ORCHARD[fruit], st || 'f') || plain(kind, v, fruit, st); }
const youngOne = k => { const c = standTree('p/' + ofYear(k)); if (!c || yearNow() !== 3 || WARMLAND() || /_3$/.test(c.two)) return c; const o = snowLay(c, 3); o.two = k; return o; };
{ const plain = youngTree; youngTree = (id, s) => twoOn && ORCHARD[id] && youngOne('young_' + ORCHARD[id] + s) || plain(id, s); }
{ const plain = saplingSprite; saplingSprite = s => twoOn && youngOne('young_wild' + Math.min(4, s + 1)) || plain(s); }
