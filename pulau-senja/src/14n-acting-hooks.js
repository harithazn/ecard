// ---------- drawn people answer with their bodies too ----------
const bodyOf = id => npcs.find(n => n.id === id);
{ const plain = speak; speak = (id, text) => { const n = bodyOf(id); if (n && n.dir === 0 && !n.seatAt) doAct(n, 'gesture'); return plain(id, text); }; }
{ const plain = giftTo; giftTo = id => { const s = held(), t = s ? giftTaste(id, s.id) : 0, r = plain(id), n = bodyOf(id); if (n) n.next = t === 2 ? 'joy' : t < 0 ? 'upset' : 0; return r; }; }
