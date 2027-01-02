// Every picture of the game on one list: node tools/review/list.js (after node build.js). Writes docs/REVIEW.tsv and keeps the marks that are already there.
// Columns: group, name, how it is drawn now (new: this hand, mid: the finer look of November, old: the big dots of the first game), review 1 to 5, note.
// The five reviews: 1 shape and size next to a person, 2 colour and shade, 3 line and every dot at large size, 4 in the game beside its neighbours and on its joints, 5 night, seasons, movement.
const fs = require('fs'), path = require('path'), L = require('../lab.js'), OUT = path.join(__dirname, '../../docs/REVIEW.tsv');
// What no list in the game names: ground, joints, weather, signs, whole places
const MORE = {
  'ground': 'grass;grass, tall and mown;sand;dirt path (walkway);stone square (pavement);planks of the jetty;planks of the bridge;cliff, face;cliff, top edge;jungle floor;mud;cave floor;cave wall;lava;ash;ice;dug soil, dry;dug soil, wet;soil, every joint (16);rice field and its bank;creek, deep;creek, shallow;creek bed, dry;pond;sea;sea foam and wet sand;tide pools;garden path, wood;garden path, stone;garden path, shell;garden path, terracotta;road;steps and stairs outside',
  'joints': 'grass to sand;grass to dirt path;grass to pavement;grass to cliff;grass to water;sand to water;sand to jetty;jetty, its posts in the water;jetty, its end and ladders;bridge, its rails;bridge to land on both sides;dirt path to bridge;pavement to dirt path;pavement to shop door;mud to water;jungle floor to grass;soil to grass;snow on every ground;edge of each map, way out',
  'light and weather': 'sun and shadow of things;cloud shadow;morning;evening;night;lamp light on ground;rain;puddles;storm and lightning;wind in grass;snow falling;snow lying;snow melting;fog;fireflies;blossom, leaves and seeds in the air;stars and moon in water;reflection in water;sparkles on ripe things;dust, chips and splashes;smoke and steam;footprints',
  'signs and menus': 'title picture;wooden frame of menus;buttons;slots of the bag;hot bar;clock and day panel;coins;hearts;energy bar;health bar;speech box;letters and newspaper;map of the island;tool tips;marks over heads;cursor;touch buttons;fishing ring;cooking and making screens;shop screens;calendar;quest list;letters of the font;app icon',
  'places as a whole': 'farm, each season;village, each season;beach, each season;jungle, each season;mountain, each season;mangrove, each season;sea by boat;under the sea;the rig;greenhouse;your house, every size;Rosie\'s store;bakery;fish shop;tailor;smith;carpenter;museum;hall;clinic;cafe;every home of the village;mine floors;temple;volcano;farm buildings inside',
  'festivals and scenes': 'each festival, its booths;each festival, its game;each festival, its lights;arrival scene;dinner scene;storm scene;wedding;election;burned and mended village;night scenes;dream and memory pictures;end of the year',
};
(async () => {
  const g = await L.open(); await g.fresh();
  const list = JSON.parse(await g.E(`(() => { const R = [], put = (g, n, s) => R.push([g, n, s]), two1 = k => !!(typeof twoRaw === 'function' && twoRaw(k));
    const M = TWOA.m, H = M['a/hen/0'][0], how = k => M[k][0] === H ? 'new' : 'mid';
    for (const i of Object.values(ITEMS)) put('icon', i.id, two1('i/' + i.id) ? how('i/' + i.id) : 'old');
    for (const i of Object.values(ITEMS)) if (i.place) { let c = null; try { c = i.id === 'fence' ? fenceSprite(0, 3) : placedCanvas(i.id); } catch (e) { } put('stands on the farm', i.id, c && c.hi ? 'mid' : 'old'); }
    const G = { b: 'building', p: 'thing outside', x: 'thing in a room', r: 'thing in a shop', w: 'winter', g: 'water plant', a: 'animal', f: 'fence', c: 'crop', d: 'crop, other' }, seen = {};
    for (const k in M) { const t = k.split('/')[0]; if (!G[t] || k.endsWith('*')) continue; const n = t === 'a' ? k.split('/')[1] : k.slice(2).replace(/\\/\\d+$/, '').replace(/^(c\\/.*?)[01]$/, '$1'); if (seen[t + n]) continue; seen[t + n] = 1; put(G[t], n, how(k)); }
    const W = {}; for (const k in WART.m) { const [t, n] = k.split('/'); if ('cMtowyL'.includes(t) && !W[t + n]) { W[t + n] = 1; put({ c: 'wild creature', M: 'monster', t: 'fruit tree', o: 'rig', w: 'wild tree', y: 'forest wonder', L: 'landmark' }[t], n, 'old'); } }
    for (const id in NPCS) { const q = NPCS[id].n; put('person', id + ', ' + q + ', body and walk', 'mid'); put('person', id + ', ' + q + ', face in talks', 'mid'); }
    return JSON.stringify(R); })()`));
  for (const [grp, t] of Object.entries(MORE)) for (const n of t.split(';')) list.push([grp, n, 'mid']);
  for (const n of ['you: body, each skin', 'you: walk, run, swim, row', 'you: every hair', 'you: every hat', 'you: every coat and trouser', 'you: every tool in the hand', 'you: fishing, eating, sleeping, joy', 'you: face in talks']) list.push(['person', n, 'mid']);
  const old = {}; if (fs.existsSync(OUT)) for (const l of fs.readFileSync(OUT, 'utf8').split('\n').slice(1)) { const c = l.split('\t'); if (c[1]) old[c[0] + '\t' + c[1]] = c; }
  let kept = 0; const rows = list.map(([a, b, s]) => { const o = old[a + '\t' + b]; if (o) { kept++; if (o[2] === 'new') s = 'new'; return [a, b, s, ...o.slice(3, 9)].join('\t'); } return [a, b, s, '', '', '', '', '', ''].join('\t'); });
  fs.writeFileSync(OUT, ['group', 'name', 'drawn', '1', '2', '3', '4', '5', 'note'].join('\t') + '\n' + rows.join('\n') + '\n');
  const n = {}; for (const [a, , s] of list) { const q = n[a] = n[a] || { old: 0, mid: 0, new: 0 }; q[s]++; } console.log(rows.length + ' pictures on the list, ' + kept + ' were there before'); for (const a in n) console.log(a.padEnd(22), 'old', n[a].old, ' mid', n[a].mid, ' new', n[a].new); process.exit(0);
})().catch(e => { console.log(String(e).slice(0, 600)); process.exit(1); });
