// Ajan karakterleri. Hepsinin başında logodaki bağlı iki nokta var; renk birimi, elindeki alet görevi anlatır.
import { Scene, PerspectiveCamera, Group, Mesh, Color, Vector2, Vector3, Raycaster, BoxGeometry, CylinderGeometry, SphereGeometry, TorusGeometry, ConeGeometry, CapsuleGeometry, CircleGeometry, LatheGeometry, ExtrudeGeometry, Shape, TubeGeometry, CatmullRomCurve3, MeshBasicMaterial, MeshStandardMaterial, HemisphereLight, DirectionalLight, PointLight, PMREMGenerator, AdditiveBlending } from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mesh, ease, reduce, stage } from './sahne.src.js';
const R = { pusula: 0xffffff, kesif: 0x2cc5bd, gelistirme: 0xf7a531, guvence: 0x7d9bff, takip: 0xff7a68 };
const m = (c, r = .34, o = {}) => new MeshStandardMaterial({ color: c, roughness: r, metalness: .05, envMapIntensity: .75, ...o });
const cyl = (a, b, h, mt, x = 0, y = 0, z = 0, n = 36) => mesh(new CylinderGeometry(a, b, h, n), mt, x, y, z);
const sph = (r, mt, x = 0, y = 0, z = 0) => mesh(new SphereGeometry(r, 32, 24), mt, x, y, z);
const tor = (r, t, mt, x = 0, y = 0, z = 0, arc = Math.PI * 2) => mesh(new TorusGeometry(r, t, 16, 56, arc), mt, x, y, z);
const rb = (w, h, d, mt, x, y, z, r) => mesh(new RoundedBoxGeometry(w, h, d, r > .1 ? 8 : 3, Math.min(r, w / 2.02, h / 2.02, d / 2.02)), mt, x, y, z);
const tube = (pts, r, mt) => mesh(new TubeGeometry(new CatmullRomCurve3(pts.map(p => new Vector3(...p))), 48, r, 10), mt);

// kafa: [genişlik, yükseklik, derinlik, köşe], beden: [üst, alt, boy], goz tipi
const T = {
  koordinator: { b: 'pusula', kafa: [1.2, 1.0, .95, .44], beden: [.5, .36, .85], goz: 'yay', boy: 1.14 },
  surec: { b: 'kesif', kafa: [1.12, .86, .9, .4], beden: [.4, .33, .72], goz: 'nokta' },
  sektor: { b: 'kesif', kafa: [1.2, .84, .86, .24], beden: [.46, .36, .72], goz: 'durbun' },
  olcum: { b: 'kesif', kafa: [.98, .98, .9, .47], beden: [.38, .44, .74], goz: 'cizgi' },
  mimar: { b: 'gelistirme', kafa: [.92, 1.12, .86, .3], beden: [.36, .3, .92], goz: 'nokta' },
  entegrasyon: { b: 'gelistirme', kafa: [1.3, .8, .88, .2], beden: [.5, .42, .7], goz: 'cizgi' },
  belge: { b: 'gelistirme', kafa: [1.02, 1.02, .9, .49], beden: [.4, .34, .72], goz: 'tek' },
  test: { b: 'guvence', kafa: [1.2, .86, .92, .16], beden: [.58, .5, .72], goz: 'ciddi' },
  guvenlik: { b: 'guvence', kafa: [1.08, .92, .9, .34], beden: [.52, .4, .82], goz: 'bant' },
  nobet: { b: 'takip', kafa: [1.0, .94, .9, .42], beden: [.4, .36, .74], goz: 'buyuk' },
  rapor: { b: 'takip', kafa: [1.06, .88, .88, .38], beden: [.42, .32, .76], goz: 'yay' },
};
export function ajan(id) {
  const t = T[id], lead = id === 'koordinator', ac = lead ? 0x2cc5bd : R[t.b], g = new Group(), bob = new Group(), head = new Group(), anims = []; g.add(bob);
  const W = m(0xf3f6fc), A = m(ac, .3), D = m(0x0a1431, .16, { envMapIntensity: 1.2 }), G = m(0x9fb0cf, .4), N = m(0x24406f, .4), L = new MeshBasicMaterial({ color: new Color(ac).lerp(new Color(0xffffff), .62) }), P = m(0xffffff, .6);
  const [kw, kh, kd, kr] = t.kafa, [bu, ba, bh] = t.beden, by = .72, hy = by + bh / 2 + .12 + kh / 2;
  // beden, göğüste halka
  bob.add(cyl(bu, ba, bh, W, 0, by), sph(bu, W, 0, by + bh / 2 - .0).translateY(0)); bob.children[1].scale.y = .3; const alt = sph(ba, W, 0, by - bh / 2); alt.scale.y = .55; bob.add(alt);
  const bel = tor((bu + ba) / 2 + .012, .055, A, 0, by - .1); bel.rotation.x = Math.PI / 2; bob.add(bel);
  bob.add(cyl(.17, .2, .2, D, 0, by + bh / 2 + .1));
  const zf = bu * .97; bob.add(tor(.11, .032, A, 0, by + .17, zf));
  // süzülme halkaları
  [[.3, .26, .05], [.2, .12, .035]].forEach(([r, y, k], i) => { const h = new Mesh(new TorusGeometry(r, k * .5, 10, 48), new MeshBasicMaterial({ color: ac, transparent: true, opacity: .85 - i * .35 })); h.rotation.x = Math.PI / 2; h.position.y = y - .06; bob.add(h); anims.push(q => { h.scale.setScalar(1 + Math.sin(q * 3 + i * 1.6) * .09); }); });
  // kafa, vizör, gözler
  head.position.y = hy; bob.add(head); head.add(rb(kw, kh, kd, W, 0, 0, 0, kr));
  const vz = kd / 2 - .02; head.add(rb(kw * .8, kh * .62, .16, D, 0, -.02, vz, Math.min(kh * .3, .26)));
  [-1, 1].forEach(s => { const k = cyl(.15, .15, .1, A, s * (kw / 2 + .02), 0, 0); k.rotation.z = Math.PI / 2; head.add(k); });
  const ez = vz + .088, eyes = new Group(); eyes.position.set(0, -.02, ez); head.add(eyes); const e = (geo, x, y = 0) => { const k = new Mesh(geo, L); k.position.set(x, y, 0); eyes.add(k); return k; }, ex = kw * .19;
  if (t.goz === 'nokta') [-ex, ex].forEach(x => e(new CapsuleGeometry(.062, .1, 6, 16), x).scale.z = .3);
  if (t.goz === 'buyuk') [-ex, ex].forEach(x => { e(new CircleGeometry(.135, 32), x); const k = new Mesh(new CircleGeometry(.055, 24), D); k.position.set(x + .03, .03, .004); eyes.add(k); });
  if (t.goz === 'yay') [-ex, ex].forEach(x => { const k = e(new TorusGeometry(.095, .03, 10, 24, Math.PI), x, -.04); k.scale.z = .3; });
  if (t.goz === 'cizgi') [-ex, ex].forEach(x => e(new BoxGeometry(.2, .062, .01), x));
  if (t.goz === 'ciddi') [-ex, ex].forEach(x => { e(new BoxGeometry(.21, .085, .01), x).rotation.z = x < 0 ? -.24 : .24; });
  if (t.goz === 'bant') { e(new BoxGeometry(kw * .62, .1, .01), 0); const s = new Mesh(new BoxGeometry(.1, .1, .02), new MeshBasicMaterial({ color: 0xffffff })); eyes.add(s); anims.push(q => { s.position.x = Math.sin(q * 1.8) * kw * .26; }); }
  if (t.goz === 'tek') { const k = tor(.31, .075, A, 0, 0, .02); k.scale.z = .8; eyes.add(k); e(new CircleGeometry(.24, 40), 0).position.z = .01; const p = new Mesh(new CircleGeometry(.12, 32), D); p.position.z = .016; const w = new Mesh(new CircleGeometry(.04, 20), new MeshBasicMaterial({ color: 0xffffff })); w.position.set(.045, .05, .02); eyes.add(p, w); anims.push(q => { p.position.x = Math.sin(q * .9) * .06; w.position.x = p.position.x + .045; }); }
  if (t.goz === 'durbun') [-ex, ex].forEach(x => { const c = cyl(.2, .23, .3, A, x, 0, .1); c.rotation.x = Math.PI / 2; eyes.add(c); const k = e(new CircleGeometry(.16, 32), x); k.position.z = .256; });
  if (t.goz !== 'bant') anims.push(q => { const c = (q + kw * 7) % 4.2; eyes.scale.y = t.goz === 'durbun' ? 1 : c < .13 ? Math.max(.08, Math.abs(c - .065) / .065) : 1; });
  // logodaki bağlı iki nokta
  const ay = kh / 2 + .27, ax = .26, l = cyl(.032, .032, ax * 2, A); l.rotation.z = Math.PI / 2; l.position.y = ay; head.add(l, sph(.098, A, -ax, ay), sph(.098, A, ax, ay)); head.add(cyl(.026, .036, .22, G, 0, kh / 2 + .13));
  const pulse = new Mesh(new SphereGeometry(.05, 16, 12), L); pulse.position.y = ay; head.add(pulse); anims.push(q => { pulse.position.x = Math.sin(q * 2.4) * ax; });
  // eller
  const hx = bu + .32, el = (x, y, z) => { const h = sph(.155, A, x, y, z); bob.add(h); return h; }; let sol = el(-hx, by - .02, .16), sag = el(hx, by + .02, .22); const tut = new Group(); bob.add(tut); tut.position.set(hx, by + .02, .22);
  // aletler
  if (id === 'koordinator') { // pusula ve çevresinde dört birim
    const d = new Group(); d.add(cyl(.36, .36, .1, A).rotateX(Math.PI / 2), cyl(.3, .3, .112, P).rotateX(Math.PI / 2)); const n = new Group(), a = mesh(new ConeGeometry(.07, .23, 4), m(0xff7a68), 0, .115, .08), b = mesh(new ConeGeometry(.07, .23, 4), N, 0, -.115, .08); b.rotation.z = Math.PI; n.add(a, b, sph(.045, D, 0, 0, .09)); d.add(n); d.position.set(.05, .28, .12); tut.add(d); anims.push(q => { n.rotation.z = Math.sin(q * 1.3) * .5 + Math.sin(q * 3.1) * .12; });
    const or = new Group(); or.position.y = by + .12; [R.kesif, R.gelistirme, R.guvence, R.takip].forEach((c, i) => { const s = sph(.12, m(c, .25)); s.position.set(Math.cos(i * Math.PI / 2) * 1.28, 0, Math.sin(i * Math.PI / 2) * 1.28); or.add(s); }); const y = new Mesh(new TorusGeometry(1.28, .012, 8, 90), new MeshBasicMaterial({ color: 0x9fd9e6, transparent: true, opacity: .5 })); y.rotation.x = Math.PI / 2; or.add(y); or.rotation.z = .12; bob.add(or); anims.push(q => { or.rotation.y = q * .55; });
  }
  if (id === 'surec') { // açılmış rota haritası
    const h = new Group(); h.add(rb(1.05, .74, .05, P, 0, 0, 0, .04)); [-.53, .53].forEach(x => h.add(cyl(.065, .065, .86, A, x, 0, 0))); const yol = [[-.36, -.2, .04], [-.15, .12, .04], [.1, -.1, .04], [.34, .2, .04]]; h.add(tube(yol, .018, N)); yol.forEach((p, i) => h.add(sph(.055, i === 3 ? m(0xff7a68) : A, ...p))); const iz = sph(.075, m(0x0a1431), 0, 0, .06); h.add(iz); const cv = new CatmullRomCurve3(yol.map(p => new Vector3(...p))); anims.push(q => { cv.getPoint((q * .28) % 1, iz.position); iz.position.z = .07; });
    h.position.set(0, by + .02, bu + .42); h.rotation.x = -.28; bob.add(h); sol.position.set(-.62, by - .06, bu + .42); sag.position.set(.62, by - .06, bu + .42);
  }
  if (id === 'sektor') { // küre
    const k = new Group(); k.add(sph(.33, m(0x2b62b8, .3))); [[.1, .12, .29, .13], [-.16, .02, .27, .1], [.05, -.17, .26, .09], [-.05, .1, -.3, .14], [.27, -.02, -.15, .11]].forEach(([x, y, z, r]) => { const c = sph(r, A, x, y, z); c.scale.set(1, .8, .5); c.lookAt(0, 0, 0); k.add(c); }); const a = new Group(); a.add(k, tor(.42, .028, G, 0, 0, 0, Math.PI * 1.1)); a.children[1].rotation.z = -1.2; a.position.set(.1, .5, .05); a.add(cyl(.025, .025, .2, G, 0, -.44)); tut.add(a); anims.push(q => { k.rotation.y = q * .8; });
  }
  if (id === 'olcum') { // terazi
    const z = new Group(); z.add(cyl(.03, .04, .86, G, 0, .3), sph(.06, A, 0, .75)); const k = new Group(); k.position.y = .7; k.add(cyl(.024, .024, .92, A).rotateZ(Math.PI / 2)); const kap = [-1, 1].map(s => { const c = new Group(); c.add(cyl(.2, .1, .07, A, 0, -.36), ...[-.15, .15].map(x => { const i = cyl(.008, .008, .36, G, x / 2, -.18); i.rotation.z = x < 0 ? -.42 : .42; return i; })); if (s < 0) c.add(rb(.15, .15, .15, N, 0, -.25, 0, .02)); else c.add(sph(.09, m(0xf7a531), 0, -.25)); c.position.x = s * .46; k.add(c); return c; }); z.add(k); z.position.set(.2, 0, .08); tut.add(z); anims.push(q => { const a = Math.sin(q * 1.2) * .16; k.rotation.z = a; kap.forEach(c => { c.rotation.z = -a; }); });
  }
  if (id === 'mimar') { // pergel
    const p = new Group(); const bac = s => { const b = new Group(); b.add(cyl(.045, .03, .95, s < 0 ? G : A, 0, -.48), mesh(new ConeGeometry(.032, .16, 16), s < 0 ? D : N, 0, -1.02).rotateX(Math.PI)); b.rotation.z = s * .27; return b; }; const b1 = bac(-1), b2 = bac(1); p.add(b1, b2, sph(.1, A), cyl(.035, .035, .2, G, 0, .16)); p.position.set(.22, .72, .1); tut.add(p); anims.push(q => { const a = .27 + Math.sin(q * 1.1) * .1; b1.rotation.z = -a; b2.rotation.z = a; p.rotation.y = Math.sin(q * .7) * .5; });
  }
  if (id === 'entegrasyon') { // iki fişi birbirine bağlayan kablo köprüsü
    sol.position.set(-.92, by + .3, .24); sag.position.set(.92, by + .3, .24); const top = hy + kh / 2 + .72, y0 = by + .52; bob.add(tube([[-.92, y0, .24], [-1.08, hy + .1, .1], [-.62, top - .12, 0], [0, top, 0], [.62, top - .12, 0], [1.08, hy + .1, .1], [.92, y0, .24]], .05, A)); const cv = new CatmullRomCurve3([[-.92, y0, .24], [-1.08, hy + .1, .1], [-.62, top - .12, 0], [0, top, 0], [.62, top - .12, 0], [1.08, hy + .1, .1], [.92, y0, .24]].map(p => new Vector3(...p)));
    [-1, 1].forEach(s => { bob.add(rb(.27, .24, .22, N, s * .92, by + .5, .24, .05)); [-.06, .06].forEach(x => bob.add(cyl(.022, .022, .18, G, s * .92 + x, by + .12, .24))); }); [0, .33, .66].forEach(o => { const v = new Mesh(new SphereGeometry(.09, 16, 12), L); bob.add(v); anims.push(q => cv.getPoint((q * .3 + o) % 1, v.position)); });
  }
  if (id === 'belge') { // büyüteç ve evrak
    const b = new Group(); b.add(tor(.29, .055, A)); const c = new Mesh(new CircleGeometry(.27, 40), new MeshStandardMaterial({ color: 0xcfefff, transparent: true, opacity: .32, roughness: .05 })); b.add(c); const s = cyl(.05, .06, .42, N, 0, -.52); b.add(s); b.position.set(.12, .5, .16); b.rotation.z = -.25; tut.add(b);
    const k = new Group(); k.add(rb(.56, .74, .035, P, 0, 0, 0, .02)); [.2, .08, -.04, -.16].forEach((y, i) => k.add(rb(i === 3 ? .22 : .38, .045, .02, i === 1 ? A : G, i === 3 ? -.08 : 0, y, .022, .01))); k.position.set(-hx - .12, by + .22, .26); k.rotation.set(-.1, .35, .1); bob.add(k); anims.push(q => { b.position.x = .12 + Math.sin(q * 1.2) * .07; b.rotation.z = -.25 + Math.sin(q * 1.2) * .08; });
  }
  if (id === 'test') { // çekiç ve örs
    const c = new Group(); c.add(cyl(.05, .06, .85, G, 0, .22), rb(.54, .3, .3, A, 0, .7, 0, .06), rb(.08, .32, .32, N, .24, .7, 0, .03)); c.position.set(.06, 0, .08); tut.add(c); anims.push(q => { const f = (q * .8) % 1; c.rotation.z = -.35 + (f < .25 ? f * 4 * .35 : f < .35 ? .35 - (f - .25) * 10 * .85 : -.5 + (f - .35) / .65 * .5); });
    const o = new Group(); o.add(rb(.62, .17, .32, N, 0, .38, 0, .04), mesh(new ConeGeometry(.13, .32, 20), N, -.43, .39, 0), rb(.26, .22, .24, N, 0, .2, 0, .03), rb(.46, .11, .34, N, 0, .05, 0, .03), rb(.2, .09, .2, m(0x7dffcf, .3), 0, .51, 0, .03)); o.children[1].rotation.z = Math.PI / 2; o.position.set(-hx + .12, by - .42, .62); bob.add(o); sol.position.set(-hx + .1, by + .3, .55);
  }
  if (id === 'guvenlik') { // kalkan ve anahtar deliği
    const s = new Shape(); s.moveTo(0, .56); s.bezierCurveTo(.2, .47, .32, .44, .46, .43); s.bezierCurveTo(.48, -.05, .35, -.38, 0, -.58); s.bezierCurveTo(-.35, -.38, -.48, -.05, -.46, .43); s.bezierCurveTo(-.32, .44, -.2, .47, 0, .56); const x = (mt, d, k) => { const q = mesh(new ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelSize: .03, bevelThickness: .03, bevelSegments: 3, curveSegments: 24 }), mt); q.scale.set(k, k, 1); return q; }; const k = new Group(); k.add(x(A, .08, 1.12)); const ic = x(W, .06, .88); ic.position.z = .07; k.add(ic); k.add(cyl(.1, .1, .05, D, 0, .08, .17).rotateX(Math.PI / 2), rb(.085, .26, .05, D, 0, -.06, .17, .02)); k.position.set(.12, -.02, .3); k.rotation.y = -.22; tut.add(k); anims.push(q => { k.position.z = .3 + Math.max(0, Math.sin(q * 1.4)) * .1; });
  }
  if (id === 'nobet') { // fener
    const f = new Group(); f.add(cyl(.2, .24, .08, N, 0, -.26), cyl(.24, .16, .1, N, 0, .24), tor(.12, .022, G, 0, .37)); const cam = new Mesh(new CylinderGeometry(.18, .18, .42, 28, 1, true), new MeshStandardMaterial({ color: 0xffe2b0, transparent: true, opacity: .35, roughness: .1 })); f.add(cam); const a = new Mesh(new SphereGeometry(.11, 20, 16), new MeshBasicMaterial({ color: 0xfff0c2 })); a.scale.y = 1.35; f.add(a); const halo = new Mesh(new SphereGeometry(.36, 24, 18), new MeshBasicMaterial({ color: 0xffb35c, transparent: true, opacity: .16, blending: AdditiveBlending, depthWrite: false })); f.add(halo); const pl = new PointLight(0xffb35c, 2.2, 3.2); f.add(pl); f.position.set(.14, .42, .16); tut.position.y += .1; sag.position.y += .1; const kol = cyl(.02, .02, .2, G, .14, .84, .16); tut.add(f, kol); f.position.y = .36; kol.position.y = .8; anims.push(q => { f.rotation.z = Math.sin(q * 1.5) * .12; const v = 1 + Math.sin(q * 5) * .08; a.scale.set(v, v * 1.35, v); pl.intensity = 2 + Math.sin(q * 5) * .4; });
  }
  if (id === 'rapor') { // dev kalem ve grafikli rapor
    const k = new Group(); k.add(cyl(.1, .1, 1.05, A, 0, .1, 0, 6), mesh(new ConeGeometry(.1, .24, 6), m(0xffe3c2), 0, -.545).rotateX(Math.PI), mesh(new ConeGeometry(.035, .085, 6), D, 0, -.63).rotateX(Math.PI), cyl(.105, .105, .1, G, 0, .67, 0, 24), cyl(.095, .095, .13, m(0xffb7c4), 0, .78, 0, 24)); k.position.set(.1, .3, .14); k.rotation.z = -.32; tut.add(k); anims.push(q => { k.rotation.z = -.32 + Math.sin(q * 3) * .06; k.position.x = .1 + Math.sin(q * 3) * .03; });
    const r = new Group(); r.add(rb(.62, .78, .05, P, 0, 0, 0, .04), rb(.24, .09, .07, A, 0, .39, .01, .02)); [.16, .28, .22, .4].forEach((h, i) => r.add(rb(.085, h, .03, i === 3 ? A : G, -.2 + i * .133, -.27 + h / 2, .03, .01))); r.position.set(-hx - .12, by + .2, .28); r.rotation.set(-.08, .35, .07); bob.add(r);
  }
  g.scale.setScalar(t.boy || 1); g.userData = { id, bob, head, anims, ph: Object.keys(T).indexOf(id) * 1.37, by: 0 };
  return g;
}
function canlan(a, t, look = 0) { const u = a.userData, q = t + u.ph; u.bob.position.y = Math.sin(q * 1.7) * .055; u.head.rotation.set(Math.sin(q * .8) * .05, Math.sin(q * .55) * .2 + look, Math.sin(q * .9) * .035); u.anims.forEach(f => f(q)); }
function isik(scene, r) {
  const p = new PMREMGenerator(r); scene.environment = p.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .42;
  scene.add(new HemisphereLight(0xdfe9ff, 0x22386b, .55)); const s = new DirectionalLight(0xffffff, 1.9); s.position.set(-6, 8, 5); scene.add(s); const k = new DirectionalLight(0x58d8ff, 1.5); k.position.set(6, 3, -5); scene.add(k); return s;
}
// Canlı kadro: önde ve arkada iki sıra; tıklanınca seçilir, imlece bakarlar.
const SIRA = [['sektor', -4.7, -2.3, 1.55], ['mimar', -2.35, -2.3, 1.55], ['koordinator', 0, -2.3, 1.55], ['test', 2.45, -2.3, 1.55], ['rapor', 4.85, -2.3, 1.55], ['surec', -5.9, .3, 0], ['olcum', -3.6, .3, 0], ['entegrasyon', -1.2, .3, 0], ['belge', 1.3, .3, 0], ['guvenlik', 3.55, .3, 0], ['nobet', 5.9, .3, 0]];
function podyum(w) { const M = m(0x1d3566, .55), k = m(0x2a4a86, .5); w.add(rb(12.6, .5, 2.3, k, 0, 1.2, -2.35, .16), rb(12.2, 1.5, 2.0, M, 0, .4, -2.4, .12), rb(14.6, .3, 2.5, M, 0, -.24, .25, .14)); }
export function kadro(root, { onSelect } = {}) {
  const canvas = root.querySelector('canvas'), ad = root.querySelector('.ad'), scene = new Scene(), cam = new PerspectiveCamera(24, 1, .1, 80), world = new Group(); scene.add(world); podyum(world); let t = 0, mx = 0, W = 1, H = 1, sel = null, hov = null, cx = 0, dar = false; const v = new Vector3();
  const A = SIRA.map(([id, x, z, y0]) => { const a = ajan(id); a.userData.y0 = y0; a.position.set(x, y0, z); world.add(a); const g = new Mesh(new CircleGeometry(.62, 40), new MeshBasicMaterial({ color: 0x050b1f, transparent: true, opacity: .42, depthWrite: false })); g.rotation.x = -Math.PI / 2; g.position.set(x, y0 ? y0 - .09 : -.08, z); world.add(g); a.userData.z0 = z; a.userData.x0 = x; a.userData.golge = g; return a; });
  const st = stage(canvas, cam, scene, (w, h) => { W = w; H = h; cam.aspect = w / h; dar = w / h < 1.5; const d = dar ? 17 : Math.max(16, 16.2 / (w / h) / .425); cam.position.set(0, 4, d); cam.lookAt(0, 2.5, -1); cam.updateProjectionMatrix(); }, dt => {
    t += dt; const hedef = dar ? -(A.find(a => a.userData.id === (sel || 'koordinator')).userData.x0) : -mx * .35; cx = ease(cx, hedef, dt, 4); world.position.x = cx;
    for (const a of A) { const u = a.userData, on = u.id === (hov || sel); a.position.z = ease(a.position.z, u.z0 + (on ? .55 : 0), dt); u.by = ease(u.by, on ? .3 : 0, dt); a.position.y = u.y0 + u.by; canlan(a, t, dar ? 0 : Math.max(-.6, Math.min(.6, (mx * 8 - u.x0) * .06))); u.golge.position.z = a.position.z; }
    const h = A.find(a => a.userData.id === (hov || sel)); if (ad) { ad.hidden = !h; if (h) { h.getWorldPosition(v); v.y += 3.1 * h.scale.y; v.project(cam); ad.style.transform = `translate(-50%,-100%) translate(${((v.x + 1) / 2 * W).toFixed(1)}px,${Math.max(44, (1 - v.y) / 2 * H).toFixed(1)}px)`; ad.textContent = root.dataset[h.userData.id] || ''; } }
  }, r => isik(scene, r));
  const ray = new Raycaster(), p = new Vector2(), bul = e => { const b = canvas.getBoundingClientRect(); p.set((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2); ray.setFromCamera(p, cam); const h = ray.intersectObjects(A, true)[0]; let o = h && h.object; while (o && !o.userData.id) o = o.parent; return o ? o.userData.id : null; };
  canvas.addEventListener('pointermove', e => { if (e.pointerType === 'touch') return; hov = bul(e); mx = p.x; canvas.style.cursor = hov ? 'pointer' : 'default'; }); canvas.addEventListener('pointerleave', () => { hov = null; mx = 0; }); canvas.addEventListener('click', e => { const id = bul(e); if (id && onSelect) onSelect(id); });
  st.still(); return { select(id) { sel = T[id] ? id : null; if (reduce) st.still(); }, step(s) { for (let i = 0; i < s * 30; i++) st.tick(1 / 30); st.draw(0); }, stop: st.stop, level: st.level };
}
// Tek karakterin duran görseli (tools/portre.py bununla webp üretir)
export function portre(root, id) {
  const canvas = root.querySelector('canvas'), scene = new Scene(), cam = new PerspectiveCamera(22, 1, .1, 60), a = id === 'hepsi' ? null : ajan(id); if (a) { a.rotation.y = -.2; scene.add(a); } else { podyum(scene); SIRA.forEach(([k, x, z, y]) => { const q = ajan(k); q.position.set(x, y, z); scene.add(q); canlan(q, 1.1); }); }
  const st = stage(canvas, cam, scene, (w, h) => { cam.aspect = w / h; if (a) { cam.position.set(0, 2.1, 10.3); cam.lookAt(0, 1.55, 0); } else { cam.position.set(0, 4, 16.2 / (w / h) / .385); cam.lookAt(0, 2.35, -1); } cam.updateProjectionMatrix(); }, () => { if (a) canlan(a, 1.1); }, r => isik(scene, r)); st.stop(); st.draw(0); return st;
}
