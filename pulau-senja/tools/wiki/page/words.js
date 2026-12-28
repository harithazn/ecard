// ---------- every text in the book ----------
// Calls f for each text a reader can see and keeps what it gives back. The build and the page walk the same way, so the n-th different text here is the n-th line of the Malay list.
const eachText = (W, f) => { const g = s => typeof s === 'string' && s ? f(s) : s;
  const block = b => { if (typeof b === 'string') return g(b); const k = b[0]; if (k === 'h' || k === 'h3') b[1] = g(b[1]); else if (k === 'ul' || k === 'ol') b[1] = b[1].map(g); else if (k === 't') { b[1] = b[1].map(g); b[2] = b[2].map(r => r.map(g)); } else if (k === 'pics' || k === 'go' || k === 'faces') b[1].forEach(q => { q[1] = g(q[1]); }); else if (k === 'sp') { b[1] = g(b[1]); b[2] = b[2].map(block); } else if (k === 'q') { b[1] = g(b[1]); b[2] = g(b[2]); } else if (k === 'map') { b[2] = g(b[2]); (b[3] || []).forEach(q => { q[2] = g(q[2]); }); } return b; };
  W.front.forEach(q => { q[1] = g(q[1]); q[2] = g(q[2]); });
  for (const p of W.pages) { p.t = g(p.t); p.s = g(p.s); p.f = p.f.map(r => r.map(g)); p.b = p.b.map(block); }
  const N = {}; for (const n of Object.keys(W.names)) { const t = g(n); if (!(t in N)) N[t] = W.names[n]; } W.names = N; };
