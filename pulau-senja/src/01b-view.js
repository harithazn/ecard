// ---------- the shape of the window. A touch screen held upright gets the whole game turned on its side, so it is always played wide ----------
// Every size and every finger position goes through here; the style sheet reads --vw, --vh and the class names set below.
const APP = typeof window !== 'undefined' && window.BananaApp || null, APPKIND = APP ? String(APP.kind()) : ''; // '', 'android' or 'windows'
const VIEW = { w: 1280, h: 720, turn: 0 };
function measureView() {
  const a = document.activeElement; if (VIEW.set && a && /^(input|textarea)$/i.test(a.tagName) && !/^(range|checkbox)$/.test(a.type) && VIEW.sw === innerWidth) return false; // a keyboard sliding up must not flip the game over
  const W = innerWidth, H = innerHeight, turn = H > W && matchMedia('(pointer: coarse)').matches ? 1 : 0; Object.assign(VIEW, { w: turn ? H : W, h: turn ? W : H, turn, sw: W, set: 1 });
  const { w, h } = VIEW, e = document.documentElement, short = h <= 430, wide = w > h; e.style.setProperty('--vw', w / 100 + 'px'); e.style.setProperty('--vh', h / 100 + 'px'); e.style.setProperty('--turnx', W + 'px');
  for (const [k, v] of Object.entries({ turned: turn, short, tallwide: !short && wide, slim: w < 720 && !(short && wide), slimtall: w < 720 && !wide, mid: w <= 860 && !(short && wide) })) e.classList.toggle(k, !!v); return true;
}
const viewXY = e => VIEW.turn ? [e.clientY, VIEW.sw - e.clientX] : [e.clientX, e.clientY]; // finger on the glass to place in the game
// phones that allow it also hide the browser bars and hold the screen wide; the others simply carry on
function goWide() { const d = document.documentElement; if (APP || OPT.wide === 0 || !matchMedia('(pointer: coarse)').matches || !d.requestFullscreen || document.fullscreenElement || !(screen.orientation && screen.orientation.lock)) return; try { d.requestFullscreen({ navigationUI: 'hide' }).then(() => screen.orientation.lock('landscape')).catch(() => {}); } catch (e) { /* the page still turns itself */ } }
