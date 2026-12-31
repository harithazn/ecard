// Makes the Windows app and the Android app out of dist/index.html:   node apps/build-apps.js   (run node build.js first)
// Windows needs Go and go-winres (go install github.com/tc-hib/go-winres@latest).
// Android needs a JDK, aapt2, dalvik-exchange, zipalign, apksigner (Ubuntu packages) and an android.jar in ANDROID_JAR (Android 13 works:
// repo1.maven.org, org.robolectric android-all 13-robolectric-9030017).
// The signing key is apps/key/banana-creek.p12. It is never committed: an update installs over the old app only when it is signed with the same key.
const fs = require('fs'), path = require('path'), os = require('os'), { execFileSync } = require('child_process'), A = __dirname, R = path.join(A, '..'), D = path.join(R, 'dist'), T = fs.mkdtempSync(path.join(os.tmpdir(), 'bc-apps-')), only = process.argv[2];
const run = (cmd, args, o = {}) => { try { return execFileSync(cmd, args, { stdio: ['ignore', 'pipe', 'pipe'], ...o }).toString(); } catch (e) { console.error(cmd, 'failed\n' + (e.stderr || e)); process.exit(1); } };
const size = f => console.log(path.basename(f), (fs.statSync(f).size / 1048576).toFixed(1) + ' MB'), page = path.join(D, 'index.html');
if (only !== 'android') {
  const W = path.join(A, 'windows'), out = path.join(D, 'Banana Creek 2.exe'); fs.copyFileSync(page, path.join(W, 'game.html'));
  run(path.join(os.homedir(), 'go/bin/go-winres'), ['make', '--arch', 'amd64'], { cwd: W });
  run('go', ['build', '-trimpath', '-ldflags', '-s -w -H windowsgui', '-o', out, '.'], { cwd: W, env: { ...process.env, GOOS: 'windows', GOARCH: 'amd64', CGO_ENABLED: '0' } }); size(out);
}
if (only !== 'windows') {
  const N = path.join(A, 'android'), jar = process.env.ANDROID_JAR, key = path.join(A, 'key/banana-creek.p12'), out = path.join(D, 'Banana Creek 2.apk'), t = f => path.join(T, f); if (!jar) { console.error('Set ANDROID_JAR'); process.exit(1); }
  if (!fs.existsSync(key)) { console.error('No signing key at ' + key + '. Put the saved one there; a new one cannot update apps that are already installed.'); process.exit(1); }
  fs.cpSync(path.join(N, 'res'), t('res'), { recursive: true }); fs.mkdirSync(t('res/mipmap-xxxhdpi')); fs.mkdirSync(t('res/mipmap-xxhdpi')); fs.mkdirSync(t('assets')); fs.mkdirSync(t('cls')); fs.copyFileSync(page, t('assets/index.html'));
  for (const [from, to, by] of [['bg', 'xxxhdpi/icon_back', 800], ['fg', 'xxxhdpi/icon_front', 800], ['app', 'xxhdpi/ic_launcher', 400]]) run('convert', [path.join(A, 'icon', from + '.png'), '-scale', by + '%', t(`res/mipmap-${to}.png`)]);
  run('aapt2', ['compile', '--dir', t('res'), '-o', t('res.zip')]);
  run('aapt2', ['link', '-I', jar, '--manifest', path.join(N, 'AndroidManifest.xml'), '-A', t('assets'), '-o', t('a.apk'), t('res.zip')]);
  run('javac', ['-nowarn', '--release', '8', '-cp', jar, '-d', t('cls'), path.join(N, 'src/com/bananacreek/game/MainActivity.java')]);
  run('dalvik-exchange', ['--dex', '--min-sdk-version=24', '--output=' + t('classes.dex'), t('cls')]);
  run('zip', ['-qj', t('a.apk'), t('classes.dex')]); run('zipalign', ['-f', '-p', '4', t('a.apk'), t('b.apk')]);
  run('apksigner', ['sign', '--ks', key, '--ks-pass', 'pass:banana-creek', '--min-sdk-version', '24', '--out', out, t('b.apk')]); for (const f of fs.readdirSync(D)) if (f.endsWith('.idsig')) fs.rmSync(path.join(D, f)); size(out);
}
if (!only) fs.writeFileSync(path.join(A, 'made-from.txt'), require('crypto').createHash('sha1').update(fs.readFileSync(page, 'utf8')).digest('hex') + '\n');
fs.rmSync(T, { recursive: true, force: true });
