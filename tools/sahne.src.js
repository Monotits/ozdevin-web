// 3D sahneler: şirket haritası (departmanlar + iş akışı) ve Ö simgesi.
// Derleme: tools/README.md
import {
  WebGLRenderer, Scene, OrthographicCamera, PerspectiveCamera, Group, Mesh, InstancedMesh, Object3D, Color, Vector3,
  BoxGeometry, CylinderGeometry, SphereGeometry, TorusGeometry, TubeGeometry, ConeGeometry, PlaneGeometry,
  QuadraticBezierCurve3, MeshStandardMaterial, MeshBasicMaterial, HemisphereLight, DirectionalLight, PCFSoftShadowMap, Raycaster, Vector2,
} from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

const C = { base: 0x16294f, tile: 0x24406f, tileHi: 0x2f5590, white: 0xf1f5fb, soft: 0xb9c8e2, teal: 0x2cc5bd, tealHi: 0x55e6dd, amber: 0xf2a33a, line: 0x4a6ba3 };
const G = 4.3; // karo aralığı
const DEPTS = {
  satis: [-1, -1], uretim: [0, -1], disticaret: [1, -1],
  satinalma: [-1, 0], yonetim: [0, 0], depo: [1, 0],
  muhasebe: [-1, 1], ik: [0, 1], kalite: [1, 1],
};
const FLOWS = [
  ['satis', 'uretim'], ['satis', 'satinalma'], ['satinalma', 'muhasebe'], ['uretim', 'kalite'], ['kalite', 'depo'],
  ['depo', 'disticaret'], ['disticaret', 'muhasebe'], ['muhasebe', 'yonetim'], ['ik', 'yonetim'], ['yonetim', 'satis'],
];
export const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const ease = (a, b, dt, k = 6) => a + (b - a) * (1 - Math.exp(-k * dt));

export function mat(color, o = {}) { return new MeshStandardMaterial({ color, roughness: .62, metalness: .04, ...o }); }
export function mesh(geo, m, x = 0, y = 0, z = 0) { const k = new Mesh(geo, m); k.position.set(x, y, z); k.castShadow = true; k.receiveShadow = true; return k; }
export const box = (w, h, d, m, x, y, z, r = .06) => mesh(new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2.1, h / 2.1, d / 2.1)), m, x, y + h / 2, z);

// Her departman için küçük bir maket. anim(t) dönen parçaları döndürür.
function model(id, M) {
  const g = new Group(); let anim = null;
  if (id === 'satis') { // teklif dosyaları
    [0, 1, 2].forEach(i => { const p = box(.95, .07, 1.25, i === 1 ? M.teal : M.white, -.35 + i * .1, i * .1, -.1 + i * .06, .02); p.rotation.y = .15 - i * .16; g.add(p); });
    g.add(box(.5, .95, .5, M.white, .85, 0, -.45), box(.5, .16, .5, M.teal, .85, .95, -.45));
  } else if (id === 'satinalma') { // koliler
    g.add(box(.85, .75, .85, M.white, -.5, 0, -.25), box(.85, .75, .85, M.soft, .5, 0, .1), box(.7, .62, .7, M.white, -.05, .75, -.05));
    g.add(box(.16, .77, .87, M.teal, -.5, 0, -.25, .01), box(.13, .64, .72, M.teal, -.05, .75, -.05, .01));
  } else if (id === 'uretim') { // dişliler
    const gear = (r, n, m) => { const k = new Group(); k.add(mesh(new CylinderGeometry(r, r, .3, 40), m)); for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, t = mesh(new BoxGeometry(.2, .3, .2), m, Math.cos(a) * (r + .06), 0, Math.sin(a) * (r + .06)); t.rotation.y = -a; k.add(t); } const h = mesh(new CylinderGeometry(r * .32, r * .32, .34, 24), M.tile2); k.add(h); return k; };
    const a = gear(.72, 12, M.white), b = gear(.42, 7, M.teal); a.position.set(-.35, .32, -.1); b.position.set(.86, .32, .3); g.add(a, b);
    anim = t => { a.rotation.y = t * .6; b.rotation.y = -t * .6 * 12 / 7 + .2; };
  } else if (id === 'disticaret') { // konteynerler
    [[0, 0, -.45, M.white], [0, 0, .35, M.teal], [.12, .55, -.4, M.soft]].forEach(([x, y, z, m]) => { g.add(box(1.75, .52, .66, m, x, y, z, .03)); for (let i = -3; i <= 3; i++) g.add(mesh(new BoxGeometry(.03, .42, .68), M.shade, x + i * .24, y + .26, z)); });
  } else if (id === 'depo') { // raf
    [-.85, 0, .85].forEach(x => g.add(box(.08, 1.45, .7, M.soft, x, 0, 0, .02)));
    [.12, .62, 1.12].forEach((y, r) => { g.add(box(1.8, .06, .72, M.soft, 0, y, 0, .02)); [-.6, -.24, .24, .6].forEach((x, i) => { if ((i + r) % 4 !== 3) g.add(box(.3, .3, .46, (i + r) % 3 ? M.white : M.teal, x, y + .06, 0, .03)); }); });
  } else if (id === 'muhasebe') { // sütun grafik + madeni para
    [.45, .8, .6, 1.15].forEach((h, i) => g.add(box(.3, h, .3, i === 3 ? M.teal : M.white, -.75 + i * .42, 0, -.35)));
    [0, 1, 2, 3].forEach(i => g.add(mesh(new CylinderGeometry(.34, .34, .09, 32), i % 2 ? M.soft : M.white, .62, .05 + i * .1, .55)));
  } else if (id === 'ik') { // insanlar
    [[-.55, 0, .9, M.white], [.55, .1, .9, M.white], [0, -.35, 1.1, M.teal]].forEach(([x, z, s, m]) => { const p = new Group(); p.add(mesh(new CylinderGeometry(.16, .34, .62, 28), m, 0, .31, 0), mesh(new SphereGeometry(.22, 24, 18), m, 0, .82, 0)); p.scale.setScalar(s); p.position.set(x, 0, z); g.add(p); });
  } else if (id === 'kalite') { // büyüteç + onaylı parça
    g.add(box(1.0, .28, .8, M.white, -.35, 0, .25)); const l = new Group(); l.add(mesh(new TorusGeometry(.42, .085, 14, 40), M.teal)); const s = mesh(new CylinderGeometry(.07, .07, .62, 14), M.teal, .52, -.52, 0); s.rotation.z = Math.PI / 4; l.add(s); l.position.set(.1, 1.0, 0); g.add(l);
    anim = t => { l.position.x = -.25 + Math.sin(t * .9) * .4; };
  } else if (id === 'yonetim') { // yönetim binası, üstünde Ö
    g.add(box(1.25, .95, 1.25, M.white, 0, 0, 0), box(1.27, .1, 1.27, M.tile2, 0, .3, 0, .02), box(1.27, .1, 1.27, M.tile2, 0, .62, 0, .02));
    const o = symbol(M.white, M.teal, .5, .13); o.position.y = 1.72; g.add(o); g.userData.o = o;
    anim = t => { o.rotation.y = Math.PI / 4 + Math.sin(t * .5) * .5; };
  }
  g.userData.anim = anim; return g;
}
// Logodaki Ö: halka ve birbirine bağlı iki nokta
function symbol(mr, mt, R, r) {
  const g = new Group(); g.add(mesh(new TorusGeometry(R, r, 24, 72), mr));
  const y = R + r * 2.6, d = R * .62, dot = r * .98;
  g.add(mesh(new SphereGeometry(dot, 28, 20), mt, -d, y, 0), mesh(new SphereGeometry(dot, 28, 20), mt, d, y, 0));
  const l = mesh(new CylinderGeometry(dot * .36, dot * .36, d * 2, 14), mt, 0, y, 0); l.rotation.z = Math.PI / 2; g.add(l); return g;
}
export function lights(scene, size, shadow = true) {
  scene.add(new HemisphereLight(0xdfe9ff, 0x1a2f5c, 1.9)); const s = new DirectionalLight(0xffffff, 2.5); s.position.set(-6, 13, 7); s.castShadow = shadow;
  s.shadow.mapSize.set(1024, 1024); Object.assign(s.shadow.camera, { left: -size, right: size, top: size, bottom: -size, near: 1, far: 40 }); s.shadow.bias = -.0006; s.shadow.normalBias = .03; scene.add(s);
}
export function stage(canvas, cam, scene, fit, tick, init) {
  const r = new WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: !!window.__portre, powerPreference: 'low-power' });
  r.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); r.shadowMap.enabled = true; r.shadowMap.type = PCFSoftShadowMap; if (init) init(r);
  let on = false, last = 0, raf = 0;
  const draw = dt => { tick(dt); r.render(scene, cam); };
  // Yavaş cihazda kaliteyi kademeli düşür: önce çözünürlük, sonra gölge, en son çözünürlük tekrar.
  let slow = 0, seen = 0, level = 0;
  const ease2 = ms => { seen++; if (seen < 20 || ms > 400) return; slow = slow * .95 + ms * .05; if (slow > 45 && level < 3) { level++; seen = 0; slow = 16; if (level === 2) { r.shadowMap.enabled = false; scene.traverse(o => { if (o.isLight) o.castShadow = false; if (o.material) o.material.needsUpdate = true; }); } else r.setPixelRatio(level === 1 ? 1 : .75); size(); } };
  const loop = now => { raf = 0; if (!on) return; const ms = now - last, dt = Math.min(.05, ms / 1000 || 0); last = now; ease2(ms); draw(dt); raf = requestAnimationFrame(loop); };
  const run = v => { on = v && !document.hidden && !reduce; if (on && !raf) { last = performance.now(); raf = requestAnimationFrame(loop); } };
  const size = () => { const w = canvas.parentElement.clientWidth, h = canvas.parentElement.clientHeight; if (!w || !h) return; r.setSize(w, h, false); fit(w, h); draw(0); };
  let vis = false; new IntersectionObserver(e => { vis = e[0].isIntersecting; run(vis); }).observe(canvas);
  document.addEventListener('visibilitychange', () => run(vis)); new ResizeObserver(size).observe(canvas.parentElement); size();
  return { draw, tick, canvas, level: () => level, stop: () => run(false), still: () => { if (reduce) { for (let i = 0; i < 90; i++) tick(1 / 30); draw(0); } } };
}

export function sirketHaritasi(root, { onSelect } = {}) {
  const canvas = root.querySelector('canvas'), labels = [...root.querySelectorAll('[data-dept]')];
  const scene = new Scene(), cam = new OrthographicCamera(-10, 10, 10, -10, .1, 100), world = new Group(); scene.add(world); lights(scene, 11);
  const M = { white: mat(C.white), soft: mat(C.soft), teal: mat(C.teal), tile2: mat(0x3c5f9b), shade: mat(0x9fb3d6) };
  const base = box(G * 3 + .5, .35, G * 3 + .5, mat(C.base), 0, -.75, 0, .17); world.add(base);
  const D = {};
  for (const [id, [x, z]] of Object.entries(DEPTS)) {
    const g = new Group(), tm = mat(C.tile), t = box(3.35, .4, 3.35, tm, 0, -.4, 0, .16), m = model(id, M);
    m.scale.setScalar(1.12); m.position.set(-.12, 0, -.12); g.add(t, m); g.position.set(x * G, 0, z * G); world.add(g);
    t.userData.id = id; D[id] = { id, g, t, tm, m, lift: 0, flash: 0, focus: false, queue: [] };
  }
  // akış yolları
  const lineM = new MeshBasicMaterial({ color: C.line, transparent: true, opacity: .75 });
  const flows = FLOWS.map(([a, b], i) => {
    const s = D[a].g.position.clone(), e = D[b].g.position.clone(), dir = e.clone().sub(s), len = dir.length(); dir.normalize();
    s.addScaledVector(dir, 1.25); const side = new Vector3(-dir.z, 0, dir.x);
    const slot = D[b].slots = (D[b].slots || 0) + 1; e.addScaledVector(dir, -1.28).addScaledVector(side, slot === 1 ? -.75 : .75);
    const mid = s.clone().lerp(e, .5); mid.y = 1.3 + len * .22; s.y = .12; e.y = .12;
    const c = new QuadraticBezierCurve3(s, mid, e); world.add(new Mesh(new TubeGeometry(c, 40, .026, 6), lineM));
    return { a, b, c, end: e, q: 0, next: i * .37, serve: 0, yaw: Math.atan2(dir.x, dir.z) };
  });
  // evraklar
  const MAX = 150, paper = new InstancedMesh(new RoundedBoxGeometry(.5, .09, .68, 2, .03), new MeshStandardMaterial({ roughness: .5 }), MAX); paper.castShadow = true; paper.frustumCulled = false; world.add(paper);
  const col = [new Color(C.amber), new Color(C.tealHi)], tmp = new Object3D(), cc = new Color(); let packs = [], mode = 'bugun', mix = 0, sel = null, t = 0;
  for (let i = 0; i < MAX; i++) paper.setColorAt(i, col[0]);
  const CAP = 7;
  // başlangıçta yığınlar hazır olsun
  flows.forEach((f, i) => { f.q = 2 + (i * 3) % 5; });
  function sim(dt) {
    const oz = mode === 'ozdevin'; mix = ease(mix, oz ? 1 : 0, dt, 3);
    for (const f of flows) {
      f.next -= dt; if (f.next <= 0) { const waiting = packs.filter(p => p.f === f).length; if (oz || f.q + waiting < CAP) packs.push({ f, u: 0, v: oz ? .52 + Math.random() * .1 : .2 + Math.random() * .06, spin: Math.random() }); f.next = oz ? .95 + Math.random() * .5 : 1.7 + Math.random() * 1.6; }
      f.serve -= dt; if (f.q > 0 && f.serve <= 0) { f.q--; f.serve = oz ? .12 : 3.6 + Math.random() * 2.4; if (oz) D[f.b].flash = 1; }
    }
    for (const p of packs) { p.u += dt * (oz ? Math.max(p.v, .5) : p.v); if (p.u >= 1) { p.dead = true; if (oz) D[p.f.b].flash = 1; else p.f.q = Math.min(CAP, p.f.q + 1); } }
    packs = packs.filter(p => !p.dead);
  }
  const P = new Vector3(), T = new Vector3();
  function papers() {
    let n = 0; const put = (x, y, z, ry, rx, c, s = 1) => { if (n >= MAX) return; tmp.position.set(x, y, z); tmp.rotation.set(rx, ry, 0, 'YXZ'); tmp.scale.setScalar(s); tmp.updateMatrix(); paper.setMatrixAt(n, tmp.matrix); paper.setColorAt(n, c); n++; };
    cc.copy(col[0]).lerp(col[1], mix);
    for (const p of packs) { p.f.c.getPoint(p.u, P); p.f.c.getTangent(p.u, T); put(P.x, P.y + D[p.f.b].lift * p.u, P.z, Math.atan2(T.x, T.z), -Math.asin(T.y), cc, Math.min(1, p.u * 9, (1 - p.u) * 12 + .55)); }
    for (const f of flows) for (let i = 0; i < f.q; i++) put(f.end.x + Math.sin(i * 2.1) * .05, .05 + i * .115 + D[f.b].lift, f.end.z + Math.cos(i * 1.7) * .05, f.yaw + Math.sin(i * 3.3) * .22, 0, cc);
    paper.count = n; paper.instanceMatrix.needsUpdate = true; if (paper.instanceColor) paper.instanceColor.needsUpdate = true;
  }
  let yaw = Math.PI / 4, yawT = yaw, drag = null, zoom = 1, half = 10, W = 1, H = 1; const look = new Vector3(), lookT = new Vector3(), hi = new Color(C.tileHi), lo = new Color(C.tile), te = new Color(0x1f7f86), v = new Vector3();
  function tick(dt) {
    t += dt; sim(dt); papers();
    for (const d of Object.values(D)) {
      const act = sel === d.id; d.lift = ease(d.lift, act ? .55 : d.focus ? .22 : 0, dt); d.g.position.y = d.lift; d.flash = Math.max(0, d.flash - dt * 1.6);
      d.tm.color.lerp(act ? te : d.focus ? hi : lo, 1 - Math.exp(-6 * dt)); d.tm.emissive.setHex(C.teal); d.tm.emissiveIntensity = d.flash * .22; d.m.userData.anim?.(t * (1 + mix));
    }
    const o = D.yonetim.m.userData.o, s = .85 + mix * .35; o.scale.setScalar(ease(o.scale.x, s, dt, 5)); o.position.y = 1.55 + mix * .35;
    if (!drag && !reduce) yawT += 0; yaw = ease(yaw, yawT + (drag ? 0 : Math.sin(t * .16) * .12), dt, 5);
    lookT.set(0, .1, 0); if (sel) lookT.copy(D[sel].g.position).multiplyScalar(.16); look.lerp(lookT, 1 - Math.exp(-4 * dt)); zoom = ease(zoom, sel ? 1.03 : 1, dt, 4); place();
  }
  function place() {
    const e = .66; cam.position.set(look.x + Math.sin(yaw) * 30 * Math.cos(e), look.y + 30 * Math.sin(e), look.z + Math.cos(yaw) * 30 * Math.cos(e)); cam.lookAt(look);
    const hh = half / zoom, hw = hh * W / H; Object.assign(cam, { left: -hw, right: hw, top: hh, bottom: -hh }); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    for (const l of labels) { const d = D[l.dataset.dept]; v.set(d.g.position.x, d.lift + (d.id === 'yonetim' ? 3.1 : 2.05), d.g.position.z).project(cam); l.style.transform = `translate(-50%,-100%) translate(${((v.x + 1) / 2 * W).toFixed(1)}px,${((1 - v.y) / 2 * H).toFixed(1)}px)`; }
  }
  const st = stage(canvas, cam, scene, (w, h) => { W = w; H = h; half = Math.max(7.6, 10.2 * h / w); }, tick);
  const api = {
    select(id) { sel = id && D[id] ? id : null; labels.forEach(l => l.setAttribute('aria-pressed', String(l.dataset.dept === sel))); if (reduce) st.still(); },
    focus(ids) { for (const d of Object.values(D)) d.focus = ids.includes(d.id); labels.forEach(l => l.classList.toggle('oncelik', ids.includes(l.dataset.dept))); if (reduce) st.still(); },
    mode(m) { mode = m; flows.forEach((f, i) => { f.serve = m === 'ozdevin' ? i * .05 : 2 + i * .2; f.next = i * .12; }); if (reduce) st.still(); },
    step(s) { for (let i = 0; i < s * 30; i++) tick(1 / 30); st.draw(0); }, stop: st.stop, level: st.level,
  };
  labels.forEach(l => l.addEventListener('click', () => onSelect && onSelect(l.dataset.dept)));
  const ray = new Raycaster(), m2 = new Vector2(); let moved = 0;
  canvas.addEventListener('pointerdown', e => { drag = { x: e.clientX, y: yawT }; moved = 0; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => { if (!drag) return; const dx = e.clientX - drag.x; moved = Math.max(moved, Math.abs(dx)); yawT = drag.y - dx * .006; });
  const up = e => { if (drag && moved < 5 && e.type === 'pointerup') { const b = canvas.getBoundingClientRect(); m2.set((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2); ray.setFromCamera(m2, cam); const h = ray.intersectObjects(Object.values(D).map(d => d.t))[0]; if (h && onSelect) onSelect(h.object.userData.id); } drag = null; };
  canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  st.still(); return api;
}

// İsim sayfası: Ö simgesi. Halkanın içindeki top, dışarıdan itilmeden döner.
export function simge(root) {
  const canvas = root.querySelector('canvas'), scene = new Scene(), cam = new PerspectiveCamera(30, 1, .1, 60), g = new Group(); scene.add(g); lights(scene, 4, false);
  const s = symbol(mat(C.white, { roughness: .4 }), mat(C.teal, { roughness: .35 }), 1.35, .3); g.add(s);
  const ball = mesh(new SphereGeometry(.2, 32, 24), mat(C.teal, { roughness: .3 })); g.add(ball);
  const pulse = mesh(new SphereGeometry(.17, 24, 18), mat(C.white, { emissive: C.tealHi, emissiveIntensity: .7 })); g.add(pulse); g.position.y = -.28;
  let t = 0, a = 0, w = 2, yaw = 0, pitch = 0, dy = 0, dx = 0, drag = null;
  const st = stage(canvas, cam, scene, (W, H) => { cam.aspect = W / H; cam.position.set(0, .7, W / H < .9 ? 12 : 9.8); cam.lookAt(0, .12, 0); cam.updateProjectionMatrix(); }, dt => {
    t += dt; w = 1.9 + Math.sin(a) * -.75; a += w * dt; const R = 1.35 - .3 - .2; ball.position.set(Math.cos(a) * R, Math.sin(a) * R, 0);
    const y = 1.35 + .3 * 2.6, d = 1.35 * .62; pulse.position.set(Math.sin(t * 1.5) * d, y, 0);
    yaw = ease(yaw, dy + (drag ? 0 : Math.sin(t * .45) * .55), dt, 4); pitch = ease(pitch, dx + (drag ? 0 : Math.sin(t * .31) * .12), dt, 4); g.rotation.set(pitch, yaw, 0);
  });
  canvas.addEventListener('pointerdown', e => { drag = { x: e.clientX, y: dy }; canvas.setPointerCapture(e.pointerId); }); canvas.addEventListener('pointermove', e => { if (drag) dy = drag.y + (e.clientX - drag.x) * .01; }); ['pointerup', 'pointercancel'].forEach(n => canvas.addEventListener(n, () => { drag = null; dy = dy % (Math.PI * 2); }));
  st.still(); return { step(s) { for (let i = 0; i < s * 30; i++) cam && st.draw(1 / 30); }, stop: st.stop };
}
