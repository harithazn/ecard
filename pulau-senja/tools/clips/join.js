// Joins the best seconds of the ten clips into one film, with short sound fades at the cuts. node join.js FOLDER   reads and writes there
const { execFileSync } = require('child_process'), path = require('path'), fs = require('fs');
// [clip, from second, length]
const BEST = exports.BEST = JSON.parse(fs.readFileSync(path.join(__dirname, 'best.json'), 'utf8'));
if (require.main === module) {
  const dir = process.argv[2], X = .12, L = BEST.map(([f, a, d], i) => ({ f: path.join(dir, f + '.mp4'), a, d, tail: i < BEST.length - 1 ? X : 0 })); let t = 0;
  const V = L.map((q, i) => `[${i}:v]trim=${q.a}:${q.a + q.d},setpts=PTS-STARTPTS[v${i}]`), A = L.map((q, i) => `[${i}:a]atrim=${q.a}:${q.a + q.d + q.tail},asetpts=PTS-STARTPTS[a${i}]`), J = []; let last = 'a0';
  for (let i = 1; i < L.length; i++) { J.push(`[${last}][a${i}]acrossfade=d=${X}:c1=tri:c2=tri[x${i}]`); last = 'x' + i; } for (const q of L) t += q.d; // every sound is a bit longer than its picture, and the fade eats that bit
  const out = path.join(dir, 'all-ten.mp4'); execFileSync('ffmpeg', ['-y', '-loglevel', 'error', ...L.flatMap(q => ['-i', q.f]), '-filter_complex', [...V, `${L.map((q, i) => `[v${i}]`).join('')}concat=n=${L.length}:v=1:a=0[v]`, ...A, ...J, `[${last}]afade=t=out:st=${t - .6}:d=0.6[a]`].join(';'), '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out], { stdio: 'inherit' }); console.log(out, t.toFixed(1) + ' s');
}
