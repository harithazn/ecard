// ---------- the trees that were drawn one by one (tools/art/hand/woods.py). Every number of a kind is another tree, and every one has its own year ----------
const TREEFOLK = { jungle: ['kapok', 'fig', 'breadfruit', 'orchidtree', 'evergreen', 'lianatree'] };
// a picture with its foot in the middle of the lower edge, as all that moves trees expects it
function standTree(k) { const c = two(k); if (!c) return null; if (c.asTree) return c.asTree; const W = Math.ceil(Math.max(c.ax, c.hi.width / 2 - c.ax)) * 4, H = Math.round(c.ay * 2) + 6, o = mk(W, H); o.getContext('2d').drawImage(c.hi, Math.round(W / 2 - c.ax * 2), 0); const t = fine(o); t.two = k; t.body = c.body; return c.asTree = t; }
{ const plain = treeSprite; treeSprite = (kind, v, fruit, st) => { const L = !fruit && twoOn && TREEFOLK[kind]; return L && standTree('p/' + ofYear(L[(v || 0) % L.length])) || plain(kind, v, fruit, st); }; }
