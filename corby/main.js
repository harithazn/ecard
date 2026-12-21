import * as THREE from 'three';
import { WebGLPathTracer, PhysicalCamera } from 'three-gpu-pathtracer';
import { bakeSky } from './sky.js';
import { createBeach } from './beach.js';
import { createCorby } from './phone.js';

// ?w= &h= image size, ?q= mesh detail, ?spp= samples, ?tiles= split each sample to keep the GPU responsive
const opt = new URLSearchParams(location.search), num = (k, d) => Number(opt.get(k) ?? d);
const W = num('w', 1080), H = num('h', 1350), target = num('spp', 400), status = document.getElementById('status');

const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = num('ev', 0.31);
document.getElementById('view').append(renderer.domElement);

const scene = new THREE.Scene();
scene.environment = scene.background = bakeSky(renderer, num('sky', 4096));
scene.add(createBeach(num('q', 1)));

const phone = createCorby(), pivot = new THREE.Group();
phone.position.y = 5.0; phone.rotation.z = 0.035;
pivot.add(phone); pivot.rotation.set(-0.30, 0.52, 0, 'YXZ'); scene.add(pivot);

const camera = new PhysicalCamera(34, W / H, 1, 1e6);
const cam = (opt.get('cam') ?? '0.6,9.6,34,0.9,8.6,0').split(',').map(Number);
camera.position.set(cam[0], cam[1], cam[2]); camera.lookAt(cam[3], cam[4], cam[5]);
if (opt.has('fov')) { camera.fov = num('fov'); camera.updateProjectionMatrix(); }
camera.focusDistance = num('focus', 33.2); camera.bokehSize = num('bokeh', 230); camera.apertureBlades = 0;
// ?crop=x,y,w,h renders a window of a larger w x h frame
if (opt.has('crop')) {
  const [x, y, cw, ch] = opt.get('crop').split(',').map(Number);
  renderer.setSize(cw, ch, false); camera.setViewOffset(W, H, x, y, cw, ch);
}
scene.updateMatrixWorld(true);

const pt = new WebGLPathTracer(renderer);
pt.bounces = num('bounces', 6); pt.filterGlossyFactor = 0.6; pt.renderScale = 1; pt.minSamples = 1; pt.fadeDuration = 0;
pt.rasterizeScene = false; pt.dynamicLowRes = false; pt.renderDelay = 0;
pt.tiles.set(num('tiles', 3), num('tiles', 3)); pt.textureSize.set(1536, 2816);
pt.setScene(scene, camera);

window.app = { renderer, pt, scene, camera };
function frame() {
  pt.renderSample();
  status.textContent = `${Math.floor(pt.samples)} / ${target} samples`;
  if (pt.samples < target) requestAnimationFrame(frame); else window.done = true;
}
frame();
