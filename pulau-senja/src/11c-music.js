// ---------- the songs. Every one has its own style, beat, band and tune ----------
// key: the note "1" stands for. mode: scale. bar: sixteenth-steps in a bar (16 is 4/4, 12 is 3/4 or 6/8, 14 is 7/8). sw: swing. u: steps in one melody unit.
// A, B: a chord for each bar, then the tune. A tune note is a scale degree with ' up an octave, comma down, # or b, and ":n" units long. "-" rests.
// form: i intro, A and B sections, a and b the same tune on the second lead, D a break for the rhythm section.
// band: "instrument part pattern loudness pan sections". Parts: dr drum (x hard, o soft), ba bass and ar run (chord tone on each step), ch chord (x hard, o soft), pd held chord.
const MODE = { major: [0, 2, 4, 5, 7, 9, 11], minor: [0, 2, 3, 5, 7, 8, 10], dorian: [0, 2, 3, 5, 7, 9, 10], lydian: [0, 2, 4, 6, 7, 9, 11], mixo: [0, 2, 4, 5, 7, 9, 10], harm: [0, 2, 3, 5, 7, 8, 11], phryg: [0, 1, 3, 5, 7, 8, 10], hijaz: [0, 1, 4, 5, 7, 8, 10], pelog: [0, 1, 3, 7, 8] };
const SONGS = {}; const M_ = (id, n, style, o, band) => { SONGS[id] = Object.assign({ id, n, style, bar: 16, u: 2, sw: 0, oct: 0, form: 'iAABAbAB' }, o, { band: band.trim().split('\n').map(l => { const [inst, part, pat, v, pan, on = 'iABabD'] = l.trim().split(/\s+/); return { inst, part, pat, v: +v, pan: +pan, on }; }) }); };
M_('title', 'Banana Creek', 'calypso with steel pan', { bpm: 126, key: 62, mode: 'major', lead: 'pan', lead2: 'brass', A: ['1 1 4 5 1 6 5 1', "5 3 5 1':2 6 5:2 | 3 5 - 5 3 2 1:2 | 4 6 1' 6 - 4 6:2 | 5:3 -:5 | 5 3 5 1':2 6 5:2 | 1' 3' 1' 6 - 1' 6:2 | 7 2' 7 5 - 4 2:2 | 1:3 -:5"], B: ['4 5 3 6 4 5 1 1', "6:2 6 1' - 6 1':2 | 7:2 7 2' - 7 2':2 | 3' 2' 1' 7 1' 7 5:2 | 6:3 -:5 | 6:2 6 1' - 6 4:2 | 7:2 5 7 - 2' 4':2 | 3' - 1' - 5 - 3 5 | 1':3 -:5"] }, `
 uke ch x..xo.x.o.x.x.o. .4 -.35
 fbass ba 0.....2.0...2.4. .62 0 ABabD
 kick dr x.......x....... .7 0 ABabD
 rim dr ...x..x....x..x. .5 .2 ABabD
 congah dr x..o..x.x..o.... .4 .35
 congal dr ..........x.x... .45 .35
 shake dr o.x.o.x.o.x.o.x. .5 -.4
 stab ch ......x.......x. .22 .3 Bb
 pan ar 0.2.4.2.0.2.4.2. .22 .4 Bb`);
M_('bloom', 'First Shoots', 'skipping folk tune, whistle and claps', { bpm: 144, key: 67, mode: 'major', lead: 'whistle', lead2: 'fiddle', A: ['1 4 1 5 1 4 5 1', "5 5 6 5 3:2 1:2 | 4 4 5 4 6:4 | 5 5 6 5 3 1 3 5 | 2:2 -:2 5,:2 -:2 | 5 5 6 5 3:2 1':2 | 6 6 1' 6 4:4 | 7 6 5 4 3 2 7, 2 | 1:2 5:2 1':2 -:2"], B: ['6 3 4 1 6 3 2 5', "1':2 6:2 6 5 3:2 | 5:2 3:2 3 2 7,:2 | 1 4 6 1' 6:2 4:2 | 5 3 1 3 5:4 | 1' 1' 6:2 3' 3' 1':2 | 7 7 5:2 3:2 5:2 | 4 3 2 3 4 5 6 1' | 7:2 5:2 5:2 -:2"] }, `
 guitar ch ....x.......x... .42 -.3
 ubass ba 0.......2....... .65 0
 marimba ar 0.1.2.1.0.1.2.1. .32 .35 ABab
 clap dr ....x.......x... .5 .1 ABabD
 thump dr x.......x....... .55 0 ABabD
 tamb dr ..o...o...o...o. .5 -.4 Bb`);
M_('sun', 'High Noon, Slow Feet', 'reggae with an organ bubble', { bpm: 150, key: 65, mode: 'mixo', lead: 'harmon', lead2: 'brass', A: ['1 7 4 1 1 7 4 1', "-:2 5 5 6 5 - 3 | 4:2 2:2 -:4 | -:2 6 6 1' 6 - 4 | 5:3 -:5 | -:2 1' 1' 7 6 - 5 | 4 2 4 6 5:2 -:2 | -:2 6 5 4 3 2 1 | 1:4 -:4"], B: ['4 4 1 1 7 7 5 5', "1':2 1' 6 -:2 4 6 | 1' 1' - 6 4:4 | 5:2 5 3 -:2 1 3 | 5 5 - 3 1:4 | 2 4 - 4 2 4 - 4 | 7:2 4:2 2:4 | 5:2 2 5 -:2 5 7 | 2':4 -:4"] }, `
 guitar ch ....x.......x... .5 -.3
 organ ar ..1.2.1...1.2.1. .3 .35 ABabD
 sbass ba 0.....0.2...4.2. .7 0
 thump dr ........x....... .75 0 ABabD
 rim dr ........x....... .6 .1 ABabD
 hat dr x.o.x.o.x.o.x.oo .6 .25
 bongo dr ..............xx .4 -.4 ABabD`);
M_('monsoon', 'Tin Roof', 'rainy-day bossa nova', { bpm: 140, key: 69, mode: 'minor', v7: 1, lead: 'vibes', lead2: 'clar', oct: 0, A: ['1 4 7 3 6 2 5 1', "5:3 3 - 1 3:2 | 4:3 6 - 4 1':2 | 7:3 2' - 7 4:2 | 5:4 -:2 3 5 | 1':3 6 - 3 6:2 | 4 2 4 6 1':2 6:2 | 7 5 2 4 3 2 7,:2 | 1:4 -:4"], B: ['4 7 3 6 2 5 1 1', "6 1' 6 4 - 6 1':2 | 2' 7 4 2 - 4 7:2 | 3':2 1' 5 - 3 5:2 | 6:4 -:4 | 4 - 6 - 1' 6 4 2 | 5 - 7 - 2' 7 5 2 | 3 5 1':2 3':2 1':2 | 1':4 -:4"] }, `
 guitar ch x.....x...x.....x...x.....x..... .4 -.3
 ubass ba 0.....2.2.....0. .66 0
 rim dr x.....x.....x.......x.....x..... .55 .2
 brush dr o.x.o.x.o.x.o.x. .7 -.3 ABabD
 keys ch ....x.........x. .26 .35 Bb`);
M_('harvest', 'Baskets Full', 'fiddle jig', { bpm: 198, key: 62, mode: 'mixo', bar: 12, lead: 'fiddle', lead2: 'accord', form: 'iAABBAabBDAB', A: ['1 1 7 7 1 4 7 1', "1 3 5 5 3 5 | 6 5 3 5:2 3 | 7, 2 4 4 2 4 | 5 4 2 4:2 2 | 1 3 5 1' 7 5 | 6 1' 6 4 5 6 | 7 5 4 2 4 2 | 1:3 1:2 -"], B: ['4 1 4 5 4 1 7 1', "1' 6 4 1':2 6 | 5 3 5 1':3 | 6 4 6 1' 2' 1' | 7 5 2 5:3 | 4' 1' 6 1' 6 4 | 3' 1' 5 3 5 1' | 2' 7 4 7 4 2 | 1:3 1':2 -"] }, `
 guitar ch x...o.x...o. .45 -.35
 ubass ba 0.....2..... .62 0
 dum dr x.....x..... .55 .15
 tak dr ....x.....x. .45 .3
 clap dr ......x..... .4 -.1 Bb
 tamb dr o.o.x.o.o.x. .45 -.4 ABab`);
M_('night', 'Fireflies', 'sleepy hip-hop beat and a music box', { bpm: 88, key: 65, mode: 'major', sw: .3, v7: 1, lead: 'box', lead2: 'whistle', oct: 0, A: ['4 3 2 1 4 3 2 1', "- 6 1' 3' -:2 1' 6 | - 5 7 2' -:2 7 5 | - 4 6 1' - 6 4:2 | 3:3 -:5 | - 6 1' 3' - 4' 3':2 | - 2' 7 5 - 7 5:2 | 4 6 1' 6 4:2 2:2 | 1:3 -:5"], B: ['6 5 4 5', "1':2 3' 1' 6:4 | 7:2 2' 7 5:4 | 6 1' 4' 3' 1':2 6:2 | 5:4 -:4"] }, `
 keys ch x.....x...o..... .42 -.2
 fbass ba 0.....0...2..4.. .66 0
 kick dr x......x..x..... .75 0 ABabD
 snap dr ....x.......x... .7 .1 ABabD
 hat dr o.oxo.o.o.oxo.oo .5 .3 ABabD
 warm pd x .3 0 Bb`);
M_('village', 'Everybody Waves', 'fast ska-polka, accordion', { bpm: 168, key: 60, mode: 'major', lead: 'accord', lead2: 'xylo', oct: 0, A: ['1 1 5 5 5 5 1 1', "3 5 1' 5 3 5 1' 5 | 6 5 3 5 6:2 5:2 | 2 4 7 4 2 4 7 4 | 6 5 4 2 5:4 | 2 4 7 4 2 4 7 4 | 2' 7 6 5 4 5 6 7 | 1':2 5 3 5:2 3:2 | 1:2 1':2 1:2 -:2"], B: ['4 4 1 1 2 5 1 1', "6:2 6 5 6:2 1':2 | 6 5 4 5 6:4 | 5:2 5 4 5:2 1':2 | 5 4 3 4 5:4 | 4 6 2' 6 4 6 2' 6 | 7 5 7 2' 4':2 2':2 | 3' 2' 1' 5 6 7 1':2 | 1':2 5:2 1:2 -:2"] }, `
 tuba ba 0.......2....... .7 0
 stab ch ....x.......x... .36 -.3
 uke ch ....x.......x... .3 .35
 kick dr x.......x....... .65 0 ABabD
 snare dr ....x.......x.o. .5 .1 ABabD
 cowb dr x...x...x...x... .3 .35 Bb`);
M_('beach', 'Salt Hair', 'surf rock guitar', { bpm: 164, key: 64, mode: 'mixo', lead: 'twang', lead2: 'organ', A: ['1 1 7 7 4 4 1 1', "1 1 3 5:2 3 1:2 | 1 3 5 6 5:4 | 7, 7, 2 4:2 2 7,:2 | 7, 2 4 5 4:4 | 4 4 6 1':2 6 4:2 | 6 1' 2' 1' 6:4 | 5:2 3:2 4 3 2 3 | 1:4 -:4"], B: ['6 4 1 5', "3':3 1' 3':4 | 4':3 1' 6:4 | 5 6 1' 3' 1' 6 5 3 | 2:4 5:4"] }, `
 guitar ch x.xxx.xxx.xxx.xx .32 -.4
 fbass ba 0.0.2.2.4.4.2.2. .54 0
 kick dr x.......x.x..... .6 0 ABabD
 snare dr ....x.x.....x... .6 .08 ABabD
 ride dr x.x.x.x.x.x.x.x. .6 .3 Bb
 hat dr x.x.x.x.x.x.x.x. .55 .3 iAaD`);
M_('jungle', 'Green Cathedral', 'forest drums in twelve, pan pipes', { bpm: 172, key: 62, mode: 'dorian', bar: 12, lead: 'panpipe', lead2: 'marimba', form: 'DiAABAbDaBAB', A: ['1 1 1 7 1 1 4 1', "-:3 5 7 1' | 1':2 7 5:3 | -:3 4 5 7 | 4:3 -:3 | -:3 5 7 1' | 3':2 1' 7:3 | 5 4 3 1 3 4 | 1:3 -:3"], B: ['4 4 1 7', "1' 2' 1' 6 4 6 | 1':3 -:3 | 3' 1' 7 5 3 5 | 4:3 2:3"] }, `
 logl dr x...x...x... .6 -.3
 logh dr ..x...xx..x. .5 .3
 congal dr x.....x..x.. .55 .15
 slapc dr ....x.....x. .5 .35
 shake dr x.o.o.x.o.o. .5 -.4
 agogo dr x.x..x.x.x.. .3 .4 ABb
 ubass ba 0..0....2... .66 0 iABab
 marimba ar 0.2.4.3.2.4. .3 -.25 iABb`);
M_('mountain', 'Tea Terraces', 'rolling waltz for plucked strings', { bpm: 176, key: 67, mode: 'lydian', bar: 12, lead: 'sape', lead2: 'suling', form: 'iAABBaAbBA', A: ['1 1 2 2 1 6 2 1', "5:2 1':2 2':2 | 3':3 2' 1':2 | 6:2 2':2 3':2 | 4':4 3' 2' | 5':2 3':2 1':2 | 6:2 1':2 3':2 | 2' 1' 6 5 4 2 | 1:4 -:2"], B: ['6 6 3 3 2 2 5 5', "3':4 1':2 | 6 1' 3' 1' 6:2 | 2':4 7:2 | 5 7 2' 7 5:2 | 4 6 2' 6 4 6 | 2' 3' 4' 3' 2':2 | 7:4 2':2 | 5:4 -:2"] }, `
 harp ar 0.2.4.5.4.2. .42 -.35
 ubass ba 0........... .62 0
 strings pd x .3 .2 Bb
 bongo dr ....x...x... .45 .3 ABabD
 dum dr x........... .4 0 ABabD
 tri dr x........... .4 -.4 ABab`);
M_('mangrove', 'Low Tide', 'swamp blues shuffle', { bpm: 114, key: 64, mode: 'dorian', sw: .33, swu: 2, lead: 'harmon', lead2: 'twang', A: ['1 1 4 1 5 4 1 1', "- 1 3 4 - 5 4 3 | 1:3 -:5 | - 1 3 4 - 6 4 3 | 4:2 3 1 -:4 | 5 7 1' 7 5 4 3:2 | 4 4# 5 4 3 1 3:2 | 1:2 7, 1 -:4 | -:8"], B: ['4 4 1 1 7 7 5 5', "6:2 1' 6 -:2 4 6 | 1' 6 4 3 4:4 | 5:2 7 5 -:2 3 5 | 7 5 4 3 1:4 | 2 4 2 4 7:2 4:2 | 2':3 7 4:4 | 5 7 5 4 2 4 5 7 | 5:4 -:4"] }, `
 guitar ar 0.0.2.0.3.0.2.0. .48 -.3
 ubass ba 0...2...4...2... .7 0
 thump dr x.......x....... .7 0
 clap dr ....x.......x... .5 .1 ABabD
 brush dr x.o.x.o.x.o.x.o. .6 .3
 wood dr ......x.......x. .4 -.4 Bb`);
M_('bandar', 'Port of a Thousand Nets', 'harbour dangdut', { bpm: 132, key: 57, mode: 'hijaz', oct: 1, lead: 'serunai', lead2: 'fiddle', A: ['1 1 4 1 7 7 1 1', "5:2 4 3 4 3 2 1 | 3:3 2 1:4 | 4 5 6 5 4 3 4 2 | 3:4 -:4 | 7 6 5 4 5 6 5:2 | 4 3 2 3 4:4 | 3 2 1 2 3 4 3 2 | 1:4 -:4"], B: ['4 4 7 7 6 6 1 1', "1':2 1' 7 6 5 6:2 | 4 5 6 7 1':4 | 2':2 1' 7 2' 1' 7 6 | 7:4 -:4 | 1' 7 6 5 6 5 4 3 | 3:2 6:2 1':4 | 3' 2' 1' 7 6 5 4 2 | 3:4 1:4"] }, `
 na dr ..x.x.....x.x... .6 .25
 ge dr x.....x.......x. .7 0
 sbass ba 0.....2.0...0.2. .62 0 ABabD
 guitar ch ..o.x.o...o.x.o. .34 -.35
 strings pd x .26 .1 Bb
 stab ch x.....x......... .3 .3 Bb
 tamb dr x.o.x.o.x.o.x.o. .5 -.35 ABab`);
M_('mist', 'The Quiet Isle', 'clockwork in seven', { bpm: 134, key: 62, mode: 'lydian', bar: 14, lead: 'choir', lead2: 'suling', form: 'iAaBBAbBA', A: ['1 2 1 2 6 2 1 1', "5:4 3:3 | 6:4 4:3 | 1':4 7 5:2 | 6:7 | 3':4 1':3 | 2':4 6:3 | 7 5 3 5:4 | 1:7"], B: ['6 3 2 5', "1' 3' 1' 6:4 | 7 2' 7 5:4 | 4 6 2' 1' 6:3 | 7:4 -:3"] }, `
 box ar 4.2.0.2.5.4.2. .42 -.3
 harp ar 0.....2.....4. .4 .3
 ubass ba 0.......2..... .5 0 ABab
 tick dr x...o...x...o. .5 .35
 dum dr x.......x..... .3 0 ABab
 warm pd x .3 0`);
M_('ember', 'Black Sand', 'war drums and knobbed gongs', { bpm: 118, key: 60, mode: 'phryg', oct: -1, lead: 'brass', lead2: 'sape', form: 'DiABAbDAB', A: ['1 1 2 1', "1:2 1 2 3:2 1:2 | 5:3 4 3 2 1:2 | 2:2 2 4 6:2 4:2 | 3 2 1 7, 1:4"], B: ['6 2 7 1', "1':3 7 6:2 3:2 | 2':3 1' 6:4 | 7 7 4 4 2 2 4 7 | 1':4 5:2 1:2"] }, `
 taiko dr x..x..x.x..x.x.x .7 0
 tom dr ..x..x....x..... .5 .3
 tak dr ....x.xx....x.x. .45 -.3 ABab
 kulintang ar 0.0.1.0.2.0.1.0. .42 .35 iABab
 growl ba 0.....0.....0... .5 0 ABab
 gong dr x............... .5 0 Bb`);
M_('caves', 'Lamp Oil', 'tiptoeing with a lamp', { bpm: 112, key: 57, mode: 'harm', sw: .3, swu: 2, oct: 0, lead: 'clar', lead2: 'xylo', form: 'iAABAbBA', A: ['1 1 4 5', "1 - 3 - 5 - 4 4# | 5:2 - 1 3 - 1 - | 4 - 6 - 1' - 6 4 | 5:2 4# 5 7:2 -:2"], B: ['6 4 2 5', "6 - 6 5 6 - 1':2 | 4 - 4 3 4 - 6:2 | 2 4 2' 6 - 4 2:2 | 5 4 3 2 7,:2 -:2"] }, `
 pizz ba 0...2...4...2... .7 0
 pizz ch ..x...x...x...x. .34 -.3
 snap dr ....x.......x... .6 .2
 wood dr ..........x.x... .4 -.35 ABab
 brush dr o...o.o.o...o.o. .6 .3 ABabD
 bell ar 5............... .25 .4 Bb`);
M_('crystal', 'Something Shining', 'neon arpeggios', { bpm: 124, key: 64, mode: 'lydian', lead: 'lead', lead2: 'bell', A: ['1 2 6 5 1 2 6 5', "5:3 7:3 2':2 | 1':3 6:3 4:2 | 3':3 1':3 6:2 | 7:6 5 7 | 5:3 7:3 3':2 | 4':3 2':3 6:2 | 3' 2' 1' 6 3':4 | 2':6 -:2"], B: ['6 3 2 5', "3':2 1':2 3':2 5':2 | 7:2 5:2 7:2 3':2 | 4' 3' 2' 1' 2':4 | 7:4 5:4"] }, `
 arpy ar 0245420245424542 .36 -.35
 arpy ar 4.5.4.2.4.5.4.2. .24 .4 Bb
 sbass ba 0.00.00.0.00.00. .6 0
 warm pd x .32 0
 kick dr x...x...x...x... .75 0 ABabD
 snare dr ....x.......x... .55 0 ABabD
 hat dr ..x...x...x...x. .7 .25 ABabD`);
M_('temple', 'Drowned Court', 'gamelan', { bpm: 104, key: 62, mode: 'pelog', lead: 'saron', lead2: 'suling', form: 'iAABAbBA', A: ['1 1 4 1', "1:2 3:2 4:2 3:2 | 5:2 4:2 3:2 1:2 | 4:2 5:2 1':2 5:2 | 4:2 3:2 2:2 1:2"], B: ['4 5 4 1', "1':3 5 4:4 | 5 1' 2' 1' 5:4 | 4 5 4 3 1:2 3:2 | 4 3 2 3 1:4"] }, `
 kulintang ar 0.12.10.0.12.10. .34 -.4
 kulintang ar .2..2..2.2..2..2 .3 .4
 saron ar 0...1...2...1... .3 .1 iABb
 gong dr x............... .6 0
 dum dr x..x..x...x..... .5 .15 ABab
 tak dr ..x..x..x..x.xx. .38 -.2 ABab
 tick dr x.x.x.x.x.x.x.x. .35 .3`);
M_('volcano', 'Mount Ember', 'galloping guitars and war drums', { bpm: 154, key: 55, mode: 'harm', oct: 1, lead: 'brass', lead2: 'lead', A: ['1 1 6 5', "1 1 3 1 5 1 4 3 | 1 1 3 5 1':2 7:2 | 6:3 5 4:2 3:2 | 2:2 5:2 7:4"], B: ['4 1 4 5', "4':3 3' 1':4 | 3':3 2' 5:4 | 6 1' 4' 1' 6 1' 4' 1' | 7:4 2':4"] }, `
 dist ba 0.000.000.000.00 .5 -.2
 growl ba 0.000.000.000.00 .5 .15
 taiko dr x.....x.x.....x. .65 0
 thump dr x..xx..xx..xx..x .55 0 ABabD
 snare dr ....x.......x... .6 0 ABabD
 choir pd x .3 0 Bb
 crash dr x............................................................... .5 .2 ABab`);
M_('boss', 'It Woke Up', 'boss fight, full speed', { bpm: 178, key: 57, mode: 'harm', lead: 'lead', lead2: 'brass', form: 'DABDaBAb', A: ['1 1 6 5', "1 5 4# 5 1 5 6 5 | 1' 7 6 5 4 3 2 3 | 6 3 6 1' 6 3 6 1' | 7 5 7 2' 7:2 5:2"], B: ['4 1 6 5', "1':2 4':2 3':2 1':2 | 5':3 3' 1':4 | 6 1' 3' 6' 3' 1' 6 3 | 5 7 2' 4' 2':4"] }, `
 dist ba 0.0.0.4.0.0.3.2. .52 -.3
 growl ba 0.0.0.0.0.0.0.0. .55 .2
 thump dr x.x...x.x.x...x. .75 0
 snare dr ....x.......x..o .7 0
 hat dr x.x.x.x.x.x.x.x. .6 .3 ABab
 stab ch x.....x.....x... .4 .3 Bb
 strings pd x .3 0 ABab
 crash dr x............................................................... .55 .2`);
M_('festival', 'Lanterns Up', 'street parade samba', { bpm: 136, key: 62, mode: 'major', lead: 'brass', lead2: 'pan', form: 'DAABDAbB', A: ['1 4 5 1', "1' 1' - 1' - 6 1':2 | -:2 4 6 1' 6 4:2 | 2' 2' - 2' - 7 2':2 | -:2 5 6 5 3 1:2"], B: ['2 5 1 6', "4 4 6 2':2 6 4:2 | 5 5 7 2':2 7 5:2 | 3' - 3' 2' 1' - 5:2 | 6 1' 6 3 6:4"] }, `
 surdo dr o.......x....... .75 0
 dum dr x..x..x...x.x... .55 .2
 tak dr ..x..x.x.x.x..xx .5 .35
 agogo dr x.x..x.x..x.x.x. .4 -.4
 snare dr oxoooxooxooxooxo .32 -.15
 tuba ba 0.....2.4.....2. .6 0 ABab
 uke ch x..x..x...x..x.. .36 -.3 ABab
 clap dr ....x.......x... .5 .1 Bb`);
M_('shop', 'Ting Ting, Come In', 'ragtime xylophone', { bpm: 156, key: 65, mode: 'major', sw: .22, swu: 2, oct: 0, lead: 'xylo', lead2: 'clar', A: ['1 6 2 5 1 6 5 1', "5 4# 5 3:2 5 1':2 | 6 5# 6 3:2 6 1':2 | 2' 1' 6 4 2 4 6:2 | 5 4 2 7, 5,:2 -:2 | 5 4# 5 3:2 5 3':2 | 1' 7 6 5 6:2 3:2 | 4 6 2' 4' 7 2' 5 4 | 3:2 5 1':2 - -:2"], B: ['4 4 3 6 2 5 1 1', "6:2 4 6 1':2 6:2 | 1' 6 4 1 4:4 | 7:2 5 7 2':2 7:2 | 1' 6 3 1 3:4 | 2 4 6 4 2 4 6 1' | 7 5 4 2 5 4 2 7, | 1 3 5 1' 5 3 1:2 | 1':2 5:2 1:2 -:2"] }, `
 piano ba 0.......2....... .55 -.15
 piano ch ....x.......x... .4 -.15
 ubass ba 0.......2....... .5 .1 Bb
 brush dr x...x.o.x...x.o. .7 .3
 wood dr x.....x.....x... .35 -.4 Bb
 tri dr ............x... .4 .4 ABab`);
M_('city', 'New Sundown', 'city funk, slap bass', { bpm: 116, key: 60, mode: 'dorian', u: 1, v7: 1, lead: 'lead', lead2: 'brass', A: ['1 4 1 4', "5:3 5:1 -:2 7:2 1':4 -:4 | 1':2 7:2 5:2 4:2 6:4 -:4 | 3:3 4:1 -:2 5:2 7:2 5:2 4:2 3:2 | 4:3 2:3 1:2 -:8"], B: ['3 7 4 5', "7:3 5:3 3:2 5:4 7:4 | 4':3 2':3 7:2 2':8 | 1':2 1':2 -:2 6:2 1':2 -:2 3':4 | 2':3 7:3 5:2 -:8"] }, `
 slap ba 0..4..0.0.4.3.2. .68 0
 keys ch ..x..x....x..x.. .4 -.3
 guitar ch ....o.oo....o.oo .28 .4 ABab
 kick dr x.....x..xx..... .75 0
 snare dr ....x..o....x... .6 .05 ABabD
 hat dr xoxoxoxoxoxoxoxo .5 .3 ABabD
 stab ch ...............x .4 .2 Bb`);
M_('waste', 'What Was Here', 'lonely piano, a clock still running', { bpm: 100, key: 57, mode: 'minor', oct: 1, lead: 'fiddle', lead2: 'piano', form: 'iABaB', A: ['1 6 3 7', "5:4 3:2 4 5 | 3:3 1 6,:4 | 5:2 7:2 5:3 4 | 2:6 -:2"], B: ['4 1 6 5', "6:3 4 1':4 | 5:3 3 7:4 | 6:2 5:2 4:2 3:2 | 2:4 5:4"] }, `
 piano ar 0.2.4.5.4.5.4.2. .42 -.2
 tick dr x...o...x...o... .5 .4
 warm pd x .3 0
 fbass ba 0.......0....... .5 0 ABab
 dum dr x.........x..... .35 0 Bab`);
M_('wedding', 'Two Garlands', 'ballroom waltz', { bpm: 186, key: 65, mode: 'major', bar: 12, lead: 'fiddle', lead2: 'accord', A: ['1 1 4 4 5 5 1 1', "5 6 5 4# 5:2 | 1':4 5:2 | 6 7 6 5# 6:2 | 2':4 6:2 | 7:2 2':2 4':2 | 4' 3' 2' 1' 7:2 | 1':2 5:2 3:2 | 1:2 1':2 -:2"], B: ['6 6 3 3 4 1 2 5', "3':4 1':2 | 6 1' 3' 1' 6:2 | 2':4 7:2 | 5 7 2' 7 5:2 | 6:2 1':2 4':2 | 3':4 1':2 | 2' 1' 6 4 2 4 | 5:4 -:2"] }, `
 ubass ba 0........... .68 0
 pizz ch ....x...x... .42 -.3
 strings pd x .3 .15 ABab
 harp ar 0.1.2.4.5.6. .3 .35 Bb
 bell ar 4..........................................5.... .3 .4 ABab
 tamb dr ....o...o... .4 -.35 Bb`);
M_('ending', 'A Year in the Sun', 'the title tune as a big anthem', { bpm: 130, key: 62, mode: 'major', lead: 'brass', lead2: 'pan', form: 'iABaBDABB', A: ['1 5 6 4 1 5 6 4', "5 3 5 1':2 6 5:2 | 7 5 7 2':2 7 5:2 | 1' 3' 1' 6:2 5 3:2 | 4 6 1':2 6:4 | 5 3 5 1':2 6 5:2 | 2' 7 2' 5':2 4' 2':2 | 3':3 1' 6:2 5:2 | 6:4 -:4"], B: ['4 5 3 6 4 5 1 1', "1':3 1' 6:2 4':2 | 2':3 2' 7:2 5':2 | 3':2 2' 1' 7:2 5:2 | 6:6 -:2 | 1':3 3' 4':4 | 5':3 4' 2':4 | 3' 2' 1' 5 3':4 | 1':6 -:2"] }, `
 piano ch x..x..x.x..x..x. .3 -.2
 uke ch x.x.x.xxx.x.x.xx .26 .35 ABab
 fbass ba 0.0.0.0.0.0.0.2. .6 0 ABabD
 kick dr x...x...x...x... .75 0 ABabD
 clap dr ....x.......x... .6 .05 ABabD
 ohat dr ..x...x...x...x. .45 .3 ABab
 choir pd x .34 0 Bab
 strings ar 4.....4.....5... .3 .25 B
 crash dr x............................................................... .45 .2 B`);
const parseTune = (s, bar) => { const out = []; let t = 0; const bars = s.split('|').map(b => { let n = 0; for (const w of b.trim().split(/\s+/)) { const m = /^(-|\d)([#b]?)([,']*)(?::([\d.]+))?$/.exec(w); if (!m) throw Error('bad note ' + w); const d = +(m[4] || 1); if (m[1] !== '-') out.push({ t, d, g: +m[1], s: m[2] === '#' ? 1 : m[2] ? -1 : 0, o: [...m[3]].reduce((a, c) => a + (c === ',' ? -1 : 1), 0) }); t += d; n += d; } return n; }); return { notes: out, bars, ok: bars.every(b => b === bar) }; };
const songOk = s => 'AB'.split('').every(k => { const T = parseTune(s[k][1], s.bar / s.u), c = s[k][0].split(' ').length; return T.ok && c % T.bars.length === 0; }) && s.band.every(p => p.part === 'pd' || p.pat.length % s.bar === 0) && s.band.every(p => INST[p.inst]);
// Turns a song into timed notes. Sections bring players in and out, and touch and timing wander a little, so no two playings match.
function songEvents(id, seed = 1) {
  const s = SONGS[id], R = mulberry(seed * 991 + strSeed(id)), sc = MODE[s.mode], N = sc.length, st = 15 / s.bpm, ev = [], fit = (I, m) => { while (m < I.lo) m += 12; while (m > I.hi) m -= 12; return m; }, deg = (g, o = 0) => s.key + sc[((g - 1) % N + N) % N] + 12 * (Math.floor((g - 1) / N) + o);
  const w = s.swu || 1, at = t => { const c = t / w, i = Math.floor(c); return (t + (i & 1 ? s.sw * w : 0)) * st; }, add = (t, inst, m, d, v, pan, late = 0) => { const I = INST[inst]; ev.push({ t: Math.max(0, at(t) + late + (R() - .5) * .008), inst, m: I.drum ? 60 : fit(I, m), d: d * st, v: v * (.9 + R() * .2), pan }); };
  const tones = g => { const L = s.v7 ? [g, g + 2, g + 4, g + 6] : [g, g + 2, g + 4, g + N]; return [L[0], L[1], L[2], s.v7 ? L[3] : g + N - 1, g + N, g + N + 2, g + N + 4, g + N + 6]; }; let t0 = 0, plays = 0;
  [...s.form].forEach((c, si) => {
    const K = c === 'i' || c === 'D' ? 'A' : c.toUpperCase(), [cs, tn] = s[K], all = cs.split(' ').map(Number), ch = c === 'i' || c === 'D' ? all.slice(0, 4) : all, last = si === s.form.length - 1; if (/[Aa]/.test(c)) plays++;
    ch.forEach((g, b) => { const base = t0 + b * s.bar, C = tones(g), fill = b === ch.length - 1 && !last && c !== 'i';
      s.band.forEach((p, pi) => { if (!p.on.includes(c)) return; const I = INST[p.inst], thin = c === 'i' && b < 2 && pi > 1 && I.drum; if (thin) return; if (p.part === 'pd') { for (const n of [0, 1, 2]) add(base, p.inst, deg(C[n], -1), s.bar * .97, p.v, p.pan + n * .25 - .25); return; }
        const off = (b * s.bar) % p.pat.length; for (let i = 0; i < s.bar; i++) { let q = p.pat[off + i]; if (I.drum && fill && i >= s.bar - 4 && /snare|tak|tom|congah|slapc|bongo|na|logh/.test(p.inst)) q = i & 1 ? 'o' : 'x'; if (q === '.') continue; const soft = q === 'o' ? .55 : 1; if (soft < 1 && R() < .1) continue;
          let hold = 1; while (i + hold < s.bar && p.pat[off + i + hold] === '.') hold++; const acc = i === 0 ? 1.08 : 1;
          if (I.drum) add(base + i, p.inst, 60, 1, p.v * soft * acc, p.pan); else if (p.part === 'ch') { const up = q === 'o', V = s.v7 ? [0, 1, 2, 3] : [0, 1, 2, 4]; V.forEach((n, k) => add(base + i, p.inst, deg(C[n], p.inst === 'uke' ? 0 : -1), Math.min(hold, 3) * .9, p.v * soft * acc * .72, p.pan, (up ? 3 - k : k) * (/uke|guitar/.test(p.inst) ? .011 : .002))); } else { const ba = p.part === 'ba'; add(base + i, p.inst, deg(C[+q], ba ? -2 : -1), ba ? hold * .92 : Math.max(1.6, hold), p.v * acc * (ba ? .74 : .9), p.pan); } } }); });
    if (c !== 'i' && c !== 'D') { const low = c !== K, T = parseTune(tn, s.bar / s.u), reps = ch.length / T.bars.length, len = T.bars.length * s.bar, L = low ? s.lead2 : s.lead, other = low ? s.lead : s.lead2; for (let r = 0; r < reps; r++) for (const n of T.notes) { const t = t0 + r * len + n.t * s.u, m = deg(n.g, n.o + s.oct) + n.s; add(t, L, m, n.d * s.u * .94, (n.t * s.u) % s.bar === 0 ? .92 : .8, .06); if (K === 'B' && !low && plays > 1) add(t, other, deg(n.g - 2, n.o + s.oct) + n.s, n.d * s.u * .9, .3, .38); if (K === 'A' && plays > 2 && !low && n.d * s.u >= 4) add(t + n.d * s.u - 2, other, deg(n.g + 4, n.o + s.oct), 2, .28, -.38); } }
    t0 += ch.length * s.bar; });
  const chordal = s.band.find(p => p.part === 'ch') || s.band.find(p => p.part === 'ar') || s.band.find(p => p.part === 'ba'), low = s.band.find(p => p.part === 'ba'); [1, 3, 5, 1 + N].forEach((g, k) => add(t0, chordal.inst, deg(g, -1), 10, .42, -.2 + k * .1, k * .02)); if (low) add(t0, low.inst, deg(1, -2), 10, .6, 0); add(t0, s.lead, deg(1, s.oct + 1), 8, .6, .1); for (const p of s.band) if (INST[p.inst].drum && /kick|thump|taiko|dum|ge|surdo|gong|crash|clap/.test(p.inst)) add(t0, p.inst, 60, 1, .6, p.pan); ev.sort((a, b) => a.t - b.t); return { ev, len: at(t0) + 2.6 };
}
// which take of an instrument to use: one sample every third semitone, pitched to fit
const instKey = (id, m) => INST[id].drum ? [0, 1] : (b => [b, Math.pow(2, (m - b) / 12)])(Math.round(m / 3) * 3);
const renderInst = (id, b) => { const I = INST[id], o = sbuf(I.sec); I.gen(o, mulberry(strSeed(id) + b), 440 * Math.pow(2, (b - 69) / 12)); return finish(o, I.loud, I.drum ? .02 : .08); };
const renderSound = (id, v) => { const s = SOUND[id], o = sbuf(s.sec + .05); s.gen(o, mulberry(v * 77 + strSeed(id)), v); return finish(o, s.loud); }, renderLoop = id => { const l = LOOP[id], o = sbuf(l.sec + .8); l.gen(o, mulberry(strSeed(id))); return loopify(o, .8, l.loud); };
