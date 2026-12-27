// Ajan karakterleri. Hepsinin başında logodaki bağlı iki nokta var; renk birimi, elindeki alet görevi anlatır.
import { Scene, OrthographicCamera, PerspectiveCamera, Group, Mesh, Color, Vector2, Vector3, Raycaster, BoxGeometry, CylinderGeometry, SphereGeometry, TorusGeometry, ConeGeometry, CapsuleGeometry, CircleGeometry, LatheGeometry, ExtrudeGeometry, Shape, TubeGeometry, CatmullRomCurve3, MeshBasicMaterial, MeshStandardMaterial } from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mesh, mat, box, lights, ease, reduce, stage } from './sahne.src.js';
const TEAL = 0x2cc5bd, AMBER = 0xf2a33a;
const m = (c, r = .62) => mat(c, { roughness: r });
const cyl = (a, b, h, mt, x = 0, y = 0, z = 0, n = 36) => mesh(new CylinderGeometry(a, b, h, n), mt, x, y, z);
const sph = (r, mt, x = 0, y = 0, z = 0) => mesh(new SphereGeometry(r, 32, 24), mt, x, y, z);
const tor = (r, t, mt, x = 0, y = 0, z = 0, arc = Math.PI * 2) => mesh(new TorusGeometry(r, t, 16, 56, arc), mt, x, y, z);
const rb = (w, h, d, mt, x, y, z, r) => mesh(new RoundedBoxGeometry(w, h, d, r > .1 ? 8 : 3, Math.min(r, w / 2.02, h / 2.02, d / 2.02)), mt, x, y, z);
const tube = (pts, r, mt) => mesh(new TubeGeometry(new CatmullRomCurve3(pts.map(p => new Vector3(...p))), 48, r, 10), mt);

// kafa: [genişlik, yükseklik, derinlik, köşe], beden: [üst, alt, boy], goz tipi
const T = {
  koordinator: { kafa: [1.2, 1.0, .95, .44], beden: [.5, .36, .85], goz: 'yay', boy: 1.14 },
  surec: { kafa: [1.12, .86, .9, .4], beden: [.4, .33, .72], goz: 'nokta' },
  sektor: { kafa: [1.2, .84, .86, .24], beden: [.46, .36, .72], goz: 'durbun' },
  olcum: { kafa: [.98, .98, .9, .47], beden: [.38, .44, .74], goz: 'cizgi' },
  mimar: { kafa: [.92, 1.12, .86, .3], beden: [.36, .3, .92], goz: 'nokta' },
  entegrasyon: { kafa: [1.3, .8, .88, .2], beden: [.5, .42, .7], goz: 'cizgi' },
  belge: { kafa: [1.02, 1.02, .9, .49], beden: [.4, .34, .72], goz: 'tek' },
  test: { kafa: [1.2, .86, .92, .16], beden: [.58, .5, .72], goz: 'ciddi' },
  guvenlik: { kafa: [1.08, .92, .9, .34], beden: [.52, .4, .82], goz: 'bant' },
  nobet: { kafa: [1.0, .94, .9, .42], beden: [.4, .36, .74], goz: 'buyuk' },
  rapor: { kafa: [1.06, .88, .88, .38], beden: [.42, .32, .76], goz: 'yay' },
};
export function ajan(id) {
  const t = T[id], lead = id === 'koordinator', ac = TEAL, g = new Group(), bob = new Group(), head = new Group(), anims = []; g.add(bob);
  const W = m(0xf1f5fb), A = m(ac), D = m(0x0f1f45, .4), G = m(0x9fb3d6), N = m(0x3c5f9b), L = new MeshBasicMaterial({ color: new Color(ac).lerp(new Color(0xffffff), .62) }), P = m(0xffffff, .6);
  const [kw, kh, kd, kr] = t.kafa, [bu, ba, bh] = t.beden, by = .72, hy = by + bh / 2 + .12 + kh / 2;
  // beden, göğüste halka
  bob.add(cyl(bu, ba, bh, W, 0, by), sph(bu, W, 0, by + bh / 2 - .0).translateY(0)); bob.children[1].scale.y = .3; const alt = sph(ba, W, 0, by - bh / 2); alt.scale.y = .55; bob.add(alt);
  const bel = tor((bu + ba) / 2 + .012, .055, A, 0, by - .1); bel.rotation.x = Math.PI / 2; bob.add(bel);
  bob.add(cyl(.17, .2, .2, D, 0, by + bh / 2 + .1));
  const zf = bu * .97; bob.add(tor(.11, .032, A, 0, by + .17, zf));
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
  // eller
  const hx = bu + .32, el = (x, y, z) => { const h = sph(.155, A, x, y, z); bob.add(h); return h; }; let sol = el(-hx, by - .02, .16), sag = el(hx, by + .02, .22); const tut = new Group(); bob.add(tut); tut.position.set(hx, by + .02, .22);
  // aletler
  if (id === 'koordinator') { // pusula ve çevresinde dört birim
    const d = new Group(); d.add(cyl(.36, .36, .1, A).rotateX(Math.PI / 2), cyl(.3, .3, .112, P).rotateX(Math.PI / 2)); const n = new Group(), a = mesh(new ConeGeometry(.07, .23, 4), A, 0, .115, .08), b = mesh(new ConeGeometry(.07, .23, 4), N, 0, -.115, .08); b.rotation.z = Math.PI; n.add(a, b, sph(.045, D, 0, 0, .09)); d.add(n); d.position.set(.05, .28, .12); tut.add(d); anims.push(q => { n.rotation.z = Math.sin(q * 1.3) * .5 + Math.sin(q * 3.1) * .12; });
    const or = new Group(); or.position.y = by + .12; [W, A, W, A].forEach((c, i) => { const s = sph(.12, c); s.position.set(Math.cos(i * Math.PI / 2) * 1.02, 0, Math.sin(i * Math.PI / 2) * 1.02); or.add(s); }); const y = new Mesh(new TorusGeometry(1.02, .012, 8, 90), new MeshBasicMaterial({ color: 0x9fb3d6, transparent: true, opacity: .7 })); y.rotation.x = Math.PI / 2; or.add(y); or.rotation.z = .12; bob.add(or); anims.push(q => { or.rotation.y = q * .55; });
  }
  if (id === 'surec') { // açılmış rota haritası
    const h = new Group(); h.add(rb(1.05, .74, .05, P, 0, 0, 0, .04)); [-.53, .53].forEach(x => h.add(cyl(.065, .065, .86, A, x, 0, 0))); const yol = [[-.36, -.2, .04], [-.15, .12, .04], [.1, -.1, .04], [.34, .2, .04]]; h.add(tube(yol, .018, N)); yol.forEach((p, i) => h.add(sph(.055, i === 3 ? A : A, ...p))); const iz = sph(.075, m(0x0a1431), 0, 0, .06); h.add(iz); const cv = new CatmullRomCurve3(yol.map(p => new Vector3(...p))); anims.push(q => { cv.getPoint((q * .28) % 1, iz.position); iz.position.z = .07; });
    h.position.set(0, by + .02, bu + .42); h.rotation.x = -.28; bob.add(h); sol.position.set(-.62, by - .06, bu + .42); sag.position.set(.62, by - .06, bu + .42);
  }
  if (id === 'sektor') { // küre
    const k = new Group(); k.add(sph(.33, N)); [[.1, .12, .29, .13], [-.16, .02, .27, .1], [.05, -.17, .26, .09], [-.05, .1, -.3, .14], [.27, -.02, -.15, .11]].forEach(([x, y, z, r]) => { const c = sph(r, A, x, y, z); c.scale.set(1, .8, .5); c.lookAt(0, 0, 0); k.add(c); }); const a = new Group(); a.add(k, tor(.42, .028, G, 0, 0, 0, Math.PI * 1.1)); a.children[1].rotation.z = -1.2; a.position.set(.1, .5, .05); a.add(cyl(.025, .025, .2, G, 0, -.44)); tut.add(a); anims.push(q => { k.rotation.y = q * .8; });
  }
  if (id === 'olcum') { // terazi
    const z = new Group(); z.add(cyl(.03, .04, .86, G, 0, .3), sph(.06, A, 0, .75)); const k = new Group(); k.position.y = .7; k.add(cyl(.024, .024, .92, A).rotateZ(Math.PI / 2)); const kap = [-1, 1].map(s => { const c = new Group(); c.add(cyl(.2, .1, .07, A, 0, -.36), ...[-.15, .15].map(x => { const i = cyl(.008, .008, .36, G, x / 2, -.18); i.rotation.z = x < 0 ? -.42 : .42; return i; })); if (s < 0) c.add(rb(.15, .15, .15, N, 0, -.25, 0, .02)); else c.add(sph(.09, A, 0, -.25)); c.position.x = s * .46; k.add(c); return c; }); z.add(k); z.position.set(.2, 0, .08); tut.add(z); anims.push(q => { const a = Math.sin(q * 1.2) * .16; k.rotation.z = a; kap.forEach(c => { c.rotation.z = -a; }); });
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
    const o = new Group(); o.add(rb(.62, .17, .32, N, 0, .38, 0, .04), mesh(new ConeGeometry(.13, .32, 20), N, -.43, .39, 0), rb(.26, .22, .24, N, 0, .2, 0, .03), rb(.46, .11, .34, N, 0, .05, 0, .03), rb(.2, .09, .2, A, 0, .51, 0, .03)); o.children[1].rotation.z = Math.PI / 2; o.position.set(-hx + .12, by - .42, .62); bob.add(o); sol.position.set(-hx + .1, by + .3, .55);
  }
  if (id === 'guvenlik') { // kalkan ve anahtar deliği
    const s = new Shape(); s.moveTo(0, .56); s.bezierCurveTo(.2, .47, .32, .44, .46, .43); s.bezierCurveTo(.48, -.05, .35, -.38, 0, -.58); s.bezierCurveTo(-.35, -.38, -.48, -.05, -.46, .43); s.bezierCurveTo(-.32, .44, -.2, .47, 0, .56); const x = (mt, d, k) => { const q = mesh(new ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelSize: .03, bevelThickness: .03, bevelSegments: 3, curveSegments: 24 }), mt); q.scale.set(k, k, 1); return q; }; const k = new Group(); k.add(x(A, .08, 1.12)); const ic = x(W, .06, .88); ic.position.z = .07; k.add(ic); k.add(cyl(.1, .1, .05, D, 0, .08, .17).rotateX(Math.PI / 2), rb(.085, .26, .05, D, 0, -.06, .17, .02)); k.position.set(.12, -.02, .3); k.rotation.y = -.22; tut.add(k); anims.push(q => { k.position.z = .3 + Math.max(0, Math.sin(q * 1.4)) * .1; });
  }
  if (id === 'nobet') { // fener
    const f = new Group(); f.add(cyl(.2, .24, .08, N, 0, -.26), cyl(.24, .16, .1, N, 0, .24), tor(.12, .022, G, 0, .37)); const cam = new Mesh(new CylinderGeometry(.18, .18, .42, 28, 1, true), new MeshStandardMaterial({ color: 0xcfe9f2, transparent: true, opacity: .35, roughness: .1 })); f.add(cam); const a = new Mesh(new SphereGeometry(.11, 20, 16), new MeshBasicMaterial({ color: 0xd8fffb })); a.scale.y = 1.35; f.add(a); f.position.set(.14, .42, .16); tut.position.y += .1; sag.position.y += .1; const kol = cyl(.02, .02, .2, G, .14, .84, .16); tut.add(f, kol); f.position.y = .36; kol.position.y = .8; anims.push(q => { f.rotation.z = Math.sin(q * 1.5) * .12; const v = 1 + Math.sin(q * 5) * .08; a.scale.set(v, v * 1.35, v); });
  }
  if (id === 'rapor') { // dev kalem ve grafikli rapor
    const k = new Group(); k.add(cyl(.1, .1, 1.05, A, 0, .1, 0, 6), mesh(new ConeGeometry(.1, .24, 6), W, 0, -.545).rotateX(Math.PI), mesh(new ConeGeometry(.035, .085, 6), D, 0, -.63).rotateX(Math.PI), cyl(.105, .105, .1, G, 0, .67, 0, 24), cyl(.095, .095, .13, W, 0, .78, 0, 24)); k.position.set(.1, .3, .14); k.rotation.z = -.32; tut.add(k); anims.push(q => { k.rotation.z = -.32 + Math.sin(q * 3) * .06; k.position.x = .1 + Math.sin(q * 3) * .03; });
    const r = new Group(); r.add(rb(.62, .78, .05, P, 0, 0, 0, .04), rb(.24, .09, .07, A, 0, .39, .01, .02)); [.16, .28, .22, .4].forEach((h, i) => r.add(rb(.085, h, .03, i === 3 ? A : G, -.2 + i * .133, -.27 + h / 2, .03, .01))); r.position.set(-hx - .12, by + .2, .28); r.rotation.set(-.08, .35, .07); bob.add(r);
  }
  tut.scale.setScalar(id === 'guvenlik' || id === 'test' ? .8 : .88);
  g.scale.setScalar(t.boy ? 1.08 : 1); g.userData = { id, bob, head, anims, ph: Object.keys(T).indexOf(id) * 1.37, by: 0 };
  return g;
}
function canlan(a, t, on = 1, egim = 0) { const u = a.userData, q = t + u.ph; u.bob.position.y = Math.sin(q * 1.5) * .03; u.head.rotation.set(-egim, Math.sin(q * .5) * .12, 0); u.saat = (u.saat || u.ph) + (on ? Math.max(0, t - (u.son ?? t)) : 0); u.son = t; u.anims.forEach(f => f(u.saat)); }
// Kurucu: ekipteki tek insan. Kısa koyu saç, kısa sakal, beyaz tişört, elinde tablet.
function kurucu() {
  const g = new Group(), ten = m(0xe6b592, .7), sac = m(0x2b211d, .8), sakal = m(0x8d6650, .95), biyik = m(0x5e4336, .95), W = m(0xf6f8fc, .75), J = m(TEAL, .7), P = m(0x14264f, .75), S = m(0xf1f5fb), D = m(0x1a1512, .5);
  const kap = (r, l, mt, x, y, z) => mesh(new CapsuleGeometry(r, l, 8, 24), mt, x, y, z);
  // bacaklar, ayakkabılar
  [-1, 1].forEach(k => { g.add(kap(.155, .72, P, k * .185, .62, 0)); const a = kap(.13, .17, S, k * .195, .13, .08); a.rotation.x = Math.PI / 2; a.scale.y = 1; g.add(a); });
  // gövde: beyaz tişört, önü açık ceket
  const ust = new Group(); g.add(ust); const t = kap(.4, .42, J, 0, 1.45, 0); t.scale.z = .74; ust.add(t); const ts = kap(.19, .5, W, 0, 1.52, .15); ts.scale.z = .95; ust.add(ts);
  const kemer = cyl(.33, .34, .24, P, 0, .98, 0); kemer.scale.z = .76; ust.add(kemer);
  // kollar: biri yanda, biri tableti tutuyor
  const kol = new Group(); kol.position.set(-.45, 1.74, 0); kol.add(kap(.115, .5, J, 0, -.33, 0), sph(.115, ten, 0, -.76, .02)); kol.rotation.z = -.13; ust.add(kol);
  const k1 = kap(.115, .28, J, .47, 1.53, .04); k1.rotation.set(-.3, 0, .16); const k2 = kap(.105, .3, J, .42, 1.3, .29); k2.rotation.set(1.2, 0, -.45); ust.add(k1, k2, sph(.11, ten, .32, 1.36, .53));
  const tab = new Group(); tab.add(rb(.52, .38, .04, P, 0, 0, 0, .03), rb(.45, .31, .02, new MeshBasicMaterial({ color: 0x8ff0ea }), 0, 0, .022, .01)); tab.position.set(.12, 1.42, .56); tab.rotation.set(-.55, -.12, 0); ust.add(tab);
  // baş
  ust.add(cyl(.14, .16, .22, ten, 0, 2.08, 0)); const h = new Group(); h.position.y = 2.6; h.scale.setScalar(1.36); ust.add(h); const yuz = sph(.4, ten); yuz.scale.set(.92, 1.08, .94); h.add(yuz);
  [-1, 1].forEach(k => { const o = sph(.085, ten, k * .375, -.02, -.01); o.scale.set(.55, 1, .8); h.add(o); const e = kap(.036, .035, D, k * .14, .045, .355); e.scale.z = .5; h.add(e); const b = kap(.021, .1, sac, k * .145, .155, .355); b.rotation.set(0, k * .35, Math.PI / 2 + k * .06); h.add(b); });
  const tepe = mesh(new SphereGeometry(.425, 48, 32, 0, Math.PI * 2, 0, 1.2), sac, 0, .012, -.012); tepe.scale.set(.95, 1.09, .97); tepe.rotation.x = -.2; h.add(tepe);
  const arka = mesh(new SphereGeometry(.42, 48, 32, Math.PI, Math.PI, 0, 1.95), sac, 0, .01, .0); arka.scale.set(.945, 1.085, .97); h.add(arka);
  const perc = sph(.2, sac, .02, .345, .13); perc.scale.set(1.35, .62, 1.05); perc.rotation.set(.25, 0, -.06); h.add(perc);
  const sk = mesh(new SphereGeometry(.41, 40, 30, 0, Math.PI, 2.02, 1.12), sakal, 0, .0, .008); sk.scale.set(.925, 1.085, .945); h.add(sk);
  [-1, 1].forEach(k => { const f = kap(.035, .2, sakal, k * .345, -.09, .1); f.scale.x = .5; h.add(f); });
  const by = mesh(new TorusGeometry(.105, .026, 10, 28, Math.PI), biyik, 0, -.158, .366); by.scale.y = .55; h.add(by); const bu = sph(.052, ten, 0, -.045, .395); bu.scale.set(.9, 1.15, .9); h.add(bu);
  const ag = new Mesh(new CircleGeometry(.092, 28, Math.PI, Math.PI), new MeshBasicMaterial({ color: 0xffffff })); ag.position.set(0, -.162, .412); ag.scale.y = .72; ag.rotation.x = .12; h.add(ag);
  const cene = sph(.06, m(0x74523f, .95), 0, -.335, .26); cene.scale.set(1.15, .7, .75); h.add(cene);
  g.userData = { id: 'kurucu', canlan(q) { ust.scale.y = 1 + Math.sin(q * 1.6) * .006; h.rotation.set(-.2, Math.sin(q * .45) * .16, 0); kol.rotation.x = Math.sin(q * .8) * .06; } }; return g;
}

// Ekip maketi: ortada kurucu ve Pusula, çevresinde dört birim. Açısı, ışığı ve malzemesi şirket haritasıyla aynı.
const B = 3.3, YER = { kurucu: [-.35, 1.2], koordinator: [1.35, -.7] };
const BIRIM = { kesif: [-1, -1, ['sektor', 'surec', 'olcum']], gelistirme: [1, -1, ['mimar', 'entegrasyon', 'belge']], guvence: [1, 1, ['test', 'guvenlik']], takip: [-1, 1, ['nobet', 'rapor']] };
// Ekrana paralel dizilim: (1,-1) yönü ekranda yatay eksen
for (const [x, z, l] of Object.values(BIRIM)) l.forEach((id, i) => { const n = l.length, k = (i - (n - 1) / 2) * (n === 3 ? 1.45 : 1.6), d = n === 3 && i === 1 ? -.7 : .35, o = x === z ? .25 : .62; YER[id] = [x * (B + o) + k + d * .7, z * (B + o) - k + d * .7]; });
export function kadro(root, { onSelect } = {}) {
  const canvas = root.querySelector('canvas'), labels = [...root.querySelectorAll('[data-ajan]')], units = [...root.querySelectorAll('[data-birim]')], scene = new Scene(), cam = new OrthographicCamera(-9, 9, 9, -9, .1, 100), world = new Group(); scene.add(world); lights(scene, 11);
  world.add(box(B * 4 + .9, .35, B * 4 + .9, mat(0x16294f), 0, -.75, 0, .17));
  const karo = {}, lo = new Color(0x24406f), hi = new Color(0x1f7f86); for (const [k, [x, z]] of Object.entries(BIRIM)) { const tm = mat(0x24406f); karo[k] = tm; world.add(box(B * 2 - .3, .4, B * 2 - .3, tm, x * B, -.4, z * B, .16)); }
  const orta = cyl(2.25, 2.35, .34, mat(0x2f5590), 0, .13, 0, 64); world.add(orta);
  const A = {}; for (const [id, [x, z]] of Object.entries(YER)) { const a = id === 'kurucu' ? kurucu() : ajan(id), y = id === 'kurucu' || id === 'koordinator' ? .3 : 0; a.position.set(x, y, z); a.userData.y0 = y; a.userData.by = 0; a.scale.multiplyScalar(id === 'kurucu' ? 1.12 : .78); world.add(a); A[id] = a; }
  const birimi = id => Object.keys(BIRIM).find(k => BIRIM[k][2].includes(id));
  // akıştaki iş: turuncu başlar, onaylanınca yeşil olur
  const kagit = box(.62, .1, .84, mat(AMBER, { roughness: .5 }), 0, 0, 0, .03); kagit.visible = false; world.add(kagit); let yol = null; const kc = [new Color(AMBER), new Color(0x55e6dd)];
  let t = 0, W = 1, H = 1, half = 9, yaw = Math.PI / 4, yawT = yaw, drag = null, moved = 0, sel = null; const v = new Vector3(), look = new Vector3(0, .6, 0), E = .66;
  const ust = (id, o) => { const a = A[id]; return o.set(a.position.x, a.position.y + (id === 'kurucu' ? 3.72 : 3 * a.scale.y), a.position.z); };
  const st = stage(canvas, cam, scene, (w, h) => { W = w; H = h; half = Math.max(7.6, 10.6 * h / w); }, dt => {
    t += dt; yaw = ease(yaw, yawT + (drag ? 0 : Math.sin(t * .16) * .08), dt, 5);
    for (const [id, a] of Object.entries(A)) { const u = a.userData, on = id === sel; u.by = ease(u.by, on ? .4 : 0, dt, 6); a.position.y = u.y0 + u.by; a.rotation.y = yaw; if (id === 'kurucu') u.canlan(t); else canlan(a, t, on || !sel, .2); }
    for (const [k, tm] of Object.entries(karo)) tm.color.lerp(birimi(sel) === k ? hi : lo, 1 - Math.exp(-6 * dt));
    if (yol) { yol.u = Math.min(1, yol.u + dt / 1.1); const e = yol.u * yol.u * (3 - 2 * yol.u); kagit.position.lerpVectors(yol.a, ust(yol.id, v), e); kagit.position.y += Math.sin(e * Math.PI) * 1.4 + 1.25; kagit.rotation.set(0, yaw + e * Math.PI * 2, 0); kagit.material.color.copy(kc[yol.son ? 1 : 0]); }
    cam.position.set(look.x + Math.sin(yaw) * 30 * Math.cos(E), look.y + 30 * Math.sin(E), look.z + Math.cos(yaw) * 30 * Math.cos(E)); cam.lookAt(look); const hw = half * W / H; Object.assign(cam, { left: -hw, right: hw, top: half, bottom: -half }); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    const yaz = (l, o, y) => { o.project(cam); l.style.transform = `translate(-50%,${y}) translate(${((o.x + 1) / 2 * W).toFixed(1)}px,${((1 - o.y) / 2 * H).toFixed(1)}px)`; };
    labels.forEach(l => yaz(l, ust(l.dataset.ajan, v), '-100%')); units.forEach(l => { const [x, z] = BIRIM[l.dataset.birim]; yaz(l, l.dataset.birim === 'kesif' ? v.set(-2.85 * B, 0, -.75 * B) : v.set(x * B + B * .8, 0, z * B + B * .8), '-50%'); });
  });
  const ray = new Raycaster(), p = new Vector2(); canvas.addEventListener('pointerdown', e => { drag = { x: e.clientX, y: yawT }; moved = 0; canvas.setPointerCapture(e.pointerId); }); canvas.addEventListener('pointermove', e => { if (!drag) return; const d = e.clientX - drag.x; moved = Math.max(moved, Math.abs(d)); yawT = drag.y - d * .006; });
  const up = e => { if (drag && moved < 5 && e.type === 'pointerup') { const b = canvas.getBoundingClientRect(); p.set((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2); ray.setFromCamera(p, cam); let o = ray.intersectObjects(Object.values(A), true)[0]?.object; while (o && !o.userData.id) o = o.parent; if (o && onSelect) onSelect(o.userData.id); } drag = null; }; canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  labels.forEach(l => l.addEventListener('click', () => onSelect && onSelect(l.dataset.ajan)));
  st.still(); return { canvas, select(id) { sel = A[id] ? id : null; labels.forEach(l => l.setAttribute('aria-pressed', String(l.dataset.ajan === sel))); if (reduce) st.still(); }, gonder(id, son) { if (!id) { kagit.visible = false; yol = null; return; } yol = { a: kagit.visible ? kagit.position.clone() : ust(id, new Vector3()), id, son, u: 0 }; kagit.visible = true; if (reduce) st.still(); }, step(s) { for (let i = 0; i < s * 30; i++) st.tick(1 / 30); st.draw(0); }, stop: st.stop, level: st.level };
}
// Duran görseller (tools/portre.py bununla webp üretir)
export function portre(root, id) {
  if (id === 'hepsi') { const k = kadro(root); k.stop(); k.step(1); return { canvas: k.canvas, draw() { k.step(.04); } }; }
  const canvas = root.querySelector('canvas'), scene = new Scene(), cam = new PerspectiveCamera(22, 1, .1, 60), a = id === 'kurucu' ? kurucu() : ajan(id); a.rotation.y = -.2; scene.add(a); lights(scene, 5);
  const st = stage(canvas, cam, scene, (w, h) => { cam.aspect = w / h; cam.position.set(0, 2.6, 10.3); cam.lookAt(0, 1.55, 0); cam.updateProjectionMatrix(); }, () => { if (id === 'kurucu') a.userData.canlan(1); else canlan(a, 1.1); }); st.stop(); st.draw(0); return st;
}
