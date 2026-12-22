// Uruk, c. 3300 BC: the first writing, then the White Temple
import * as L from '../lib.js'; import * as Wd from '../world.js';
const { THREE, V3, rr, rnd, clamp, smooth, lerp, std, inst, box, scene } = L, C = Wd.C;
export const dur = 20; L.reseed(23);
L.sun.target.position.set(0, 4, 6); L.setSun(-.75, .5, { left: -46, right: 46, top: 44, bottom: -34, near: 1, far: 220 });
L.sun.intensity = 4.4; scene.environmentIntensity = .5; scene.fog.density = .0036;
const bank = (x, z) => { const r = 30 + Math.sin(z * .06) * 5 - x; return lerp(-2.4, 0, smooth(0, 7, Math.abs(x - 44 - Math.sin(z * .05) * 6) - 9)); };
Wd.ground(0xd6ab78, -.05, bank); const wat = Wd.water(-.7);
// ---- hero tablet on a parapet, overlooking the city ----
const TX = 0, TY = 13.2, TZ = 58, G = new THREE.Group(); G.position.set(TX, TY, TZ); G.rotation.x = -.95; scene.add(G);
const clayG = new THREE.BoxGeometry(1.5, 1.9, .34, 24, 30, 6); { const p = clayG.attributes.position; for (let i = 0; i < p.count; i++) { let x = p.getX(i) / .75, y = p.getY(i) / .95, z = p.getZ(i) / .17; const k = 1 - .1 * (Math.pow(Math.abs(x), 5) + 0) , j = 1 - .1 * Math.pow(Math.abs(y), 5); const e = Math.max(Math.abs(x), Math.abs(y)); p.setXYZ(i, x * .75 * j + Math.sin(y * 5) * .008, y * .95 * k + Math.sin(x * 4) * .008, z * .17 * (1 - .75 * Math.pow(e, 9)) + .05 * (1 - x * x) * (1 - y * y) * Math.sign(z)); } clayG.computeVertexNormals(); }
const cm = L.sandMap.clone(), cn = L.sandN.clone(); for (const t of [cm, cn]) { t.repeat.set(1, 1); t.needsUpdate = true; }
const clay = new THREE.Mesh(clayG, std({ map: cm, normalMap: cn, color: 0xc08a5c, roughness: .62, normalScale: new THREE.Vector2(.35, .35) })); clay.castShadow = clay.receiveShadow = true; G.add(clay);
const zAt = (x, y) => .17 + .05 * (1 - (x / .75) ** 2) * (1 - (y / .95) ** 2) + .003;
{ const l = []; for (let i = 0; i < 6; i++) l.push([0, .78 - i * .3, 1.36, .008]); const o = l.map(([x, y, w, h]) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h, 24, 1), std({ color: 0x5c3a22, roughness: 1 })); const p = m.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, zAt(p.getX(i), y)); m.position.y = y; G.add(m); }); }
const wd = []; for (let r = 0; r < 5; r++) { let x = -.62; while (x < .56) { const k = 3 + (rnd() * 4 | 0); for (let i = 0; i < k; i++) { const s = rr(.075, .115), wx = x + rr(0, .13), wy = .64 - r * .3 + rr(-.085, .075); wd.push({ x: wx, y: wy, s, r: [0, 0, Math.PI / 2, Math.PI / 2, .75][rnd() * 5 | 0] }); } x += .2; } }
wd.forEach((w, i) => w.t = -1.6 + 8 * Math.pow(i / wd.length, 1.1));
const wm = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), Wd.wedgeMat(['#3a2212', '#7a5233']), wd.length); wm.frustumCulled = false; wm.receiveShadow = true; G.add(wm);
const sty = new THREE.Group(); { const m = new THREE.Mesh(new THREE.CylinderGeometry(.034, .03, 1.5, 3).translate(0, .75, 0), std({ color: 0xc9a254, roughness: .5 })); m.castShadow = true; sty.add(m); for (const y of [.5, 1]) { const n = new THREE.Mesh(new THREE.CylinderGeometry(.038, .038, .025, 3).translate(0, y, 0), std({ color: 0x8a6428 })); sty.add(n); } G.add(sty); }
{ const o = []; for (let x = -5; x < 5; x += 1.3) for (let k = 0; k < 2; k++) o.push({ p: [TX + x + k * .6, TY - 1.35 - k * .55, TZ - .1], s: [1.28, .54, 2.6], c: L.sandC(-.05) }); o.push({ p: [TX, TY - .5, TZ - .12], s: [2.3, .3, 1.7], c: C(.07, .4, .3) }); inst(L.block, Wd.brick(1.1), o); inst(L.block, Wd.brick(.6), [{ p: [TX, 6, TZ - .1], s: [11, 12.2, 2.4], c: L.sandC(-.08) }]); 
  const bowl = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [.16, 0], [.26, .16], [.3, .3], [.27, .3], [.2, .1], [0, .08]].map(p => new THREE.Vector2(...p)), 24), std({ color: 0x9c5a34, roughness: .8, side: THREE.DoubleSide })); bowl.position.set(1.45, TY - .82, TZ + .3); bowl.scale.setScalar(1.2); bowl.castShadow = true; scene.add(bowl); }
// ---- White Temple on its high platform ----
const white = () => C(.1, rr(.12, .22), rr(.72, .8));
const B = new L.Builder({ mud: [L.block, Wd.brick(.55)], white: [L.block, Wd.plaster()], wood: [box, L.woodM], cone: [box, L.glazeM] });
Wd.tier(B, 'mud', { w: 38, d: 34, h: 11, batter: .16, t0: 5.2, t1: 10.2, butt: 3, bd: .5, bw: 2.8, bh: 1.2, skip: (x, y, z, ax, s) => !ax && s > 0 && Math.abs(x - 7) < 2.4 && false });
Wd.tier(B, 'white', { y: 11, w: 20, d: 14, h: 5.6, t0: 10, t1: 12.8, bh: .95, bw: 1.5, c: white, butt: 1.9, bd: .35 });
B.add('white', [0, 17.4, 0], [9, 2.2, 14], 13.4, { c: white(), off: [0, 9, 0] }); B.add('wood', [0, 12.8, 7.06], [2.1, 3.7, .3], 13, { off: [0, 0, 8] });
for (let i = 0; i < 30; i++) B.add('mud', [9.5, .2 + i * .365, 28 - i * .5], [3.6, .75, 1.4], 6 + i * .13, { c: L.sandC(.03), off: [6, 5, 2], d: [.8, 1.1] });
for (let i = 0; i < 26; i++) for (const s of [-1, 1]) B.add('cone', [s * (1.6 + (i % 13) * .62), 15.9 + (i > 12 ? .28 : 0), 7.12], [.26, .22, .1], 13.2 + (i % 13) * .07, { c: [C(.01, .7, .3), C(.6, .1, .06), C(.12, .4, .7)][i % 3], off: [0, 0, 5] });
B.bake(); export const impacts = [...B.impacts.filter(t => t > 4), ...wd.filter((_, i) => i % 5 == 0).map(w => w.t)];
Wd.houses(620, 26, 105, (x, z) => (Math.abs(x - 44 - Math.sin(z * .05) * 6) < 17) || (Math.abs(x) < 12 && z > 14 && z < 66) || (Math.abs(x) < 23 && Math.abs(z) < 22));
{ const P = []; for (let i = 0; i < 230; i++) { const z = rr(-90, 80), e = 44 + Math.sin(z * .05) * 6, s = rnd() < .6 ? -1 : 1; P.push([e + s * rr(15.5, 22), z, rr(4.5, 8)]); } for (let i = 0; i < 60; i++) { const a = rr(0, 6.28), r = rr(27, 80), x = Math.sin(a) * r, z = Math.cos(a) * r; if (x > 24 || (Math.abs(x) < 9 && z > 20)) continue; P.push([x, z, rr(5, 8)]); } L.palms(P); }
{ const o = []; for (let i = 0; i < 2600; i++) { const z = rr(-70, 80), e = 44 + Math.sin(z * .05) * 6, s = rnd() < .7 ? -1 : 1, h = rr(1, 2.6); o.push({ p: [e + s * rr(10.2, 14.5), h / 2 - 1, z], r: [rr(-.15, .15), rr(0, 3), rr(-.15, .15)], s: [.09, h, .03], c: C(rr(.14, .23), .5, rr(.24, .42)) }); } inst(box, std({ roughness: .9 }), o); }
{ // reed halls
  const g = new THREE.CylinderGeometry(1, 1, 1, 20, 1, false, 0, Math.PI).rotateZ(Math.PI / 2).rotateX(-Math.PI / 2), rib = new THREE.TorusGeometry(1, .07, 6, 20, Math.PI), a = [], b = []; for (let i = 0; i < 9; i++) { const z = -34 + i * 11, x = 25.5 + Math.sin(z * .05) * 6; a.push({ p: [x, 0, z], s: [8, 3.6, 2.2], c: C(.11, .45, rr(.42, .5)) }); for (let k = 0; k < 6; k++) b.push({ p: [x - 3.9 + k * 1.56, 0, z], r: [0, Math.PI / 2, 0], s: [2.25, 3.7, 2] }); }
  inst(g, Wd.plain(1.2, { side: THREE.DoubleSide }), a); inst(rib, std({ color: 0xc79d4e, roughness: .9 }), b); }
const hull = (() => { const g = new THREE.SphereGeometry(1, 20, 10, 0, 6.283, Math.PI / 2, Math.PI / 2), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i); p.setXYZ(i, x * 3.4, p.getY(i) * .55 + Math.pow(Math.abs(x), 4) * 1.5, p.getZ(i) * .75); } g.computeVertexNormals(); return g; })();
const boats = Array.from({ length: 11 }, (_, i) => ({ z: -60 + i * 13, v: rr(1, 1.8) * (i % 2 ? 1 : -1), o: rr(-4, 4) })), bm = inst(hull, std({ color: 0xa87f3e, roughness: .9, side: THREE.DoubleSide }), boats.map(() => ({ p: [0, 0, 0], s: [1, 1, 1] })));
const bp = (b, t) => { const z = b.z + b.v * t; return [44 + Math.sin(z * .05) * 6 + b.o, -.42, z, Math.atan(.3 * Math.cos(z * .05)) + (b.v < 0 ? Math.PI : 0)]; };
const ppl = boats.flatMap((b, i) => [{ still: true, c: Wd.robe(), pos: t => bp(b, t) }]); for (let i = 0; i < 70; i++) { const s = rnd() < .5 ? 1 : -1, x = rr(-10, 13), z0 = rr(20, 50), v = rr(.8, 1.3); ppl.push({ c: Wd.robe(), pos: t => [x + Math.sin(t * .2 + i) * .5, 0, z0 - v * s * t * .8 + 5 * s, s > 0 ? Math.PI : 0] }); } for (let i = 0; i < 9; i++) ppl.push({ still: true, c: C(.1, .2, .8), pos: t => [-6 + i * 1.5, t > 14 ? 11 : -9, 8.6, 0] });
const walk = L.crowd(ppl), hz = Wd.haze(90, [.95, .74, .5], [-40, 40, 1, 7, -30, 45], .05, 7);
const cam = L.camPath([[0, .55, 15.1, 59.7, -.02, 13.4, 57.95, 44], [3, .1, 15.5, 60.3, 0, 13.2, 57.8, 45], [5, 0, 16.4, 61.8, 0, 12.4, 50, 50], [7.4, -2, 19, 61, 0, 8.5, 8, 52], [11, -10, 17, 50, 0, 9, 0, 54], [15, -15, 23, 47, 3, 9.5, 0, 56], [20, -27, 33, 56, 13, 5, 0, 54]]);
const O = new THREE.Object3D();
export function renderAt(t) {
  B.update(t); walk(t); hz(t, smooth(5, 8, t)); wat.tick(t); L.skyU.tm.value = t * 2;
  let last = null, nx = null; wd.forEach((w, i) => { const k = clamp((t - w.t) / .06); if (k > 0) last = w; else if (!nx) nx = w; O.position.set(w.x, w.y, zAt(w.x, w.y)); O.rotation.set(0, 0, w.r); O.scale.set(Math.max(1e-4, w.s * k * .8), Math.max(1e-4, w.s * k * 1.7), 1); O.updateMatrix(); wm.setMatrixAt(i, O.matrix); }); wm.instanceMatrix.needsUpdate = true;
  if (last) { const n = nx || last, u = nx ? smooth(0, 1, (t - last.t) / Math.max(.02, n.t - last.t)) : 1, lift = .07 * Math.sin(u * Math.PI) + smooth(6.2, 7, t) * 3; sty.position.set(lerp(last.x, n.x, u), lerp(last.y, n.y, u), zAt(0, 0) - .02 + lift); sty.rotation.set(.95 + .08 * Math.sin(t * 9), 0, -.55); }
  boats.forEach((b, i) => { const p = bp(b, t); O.position.set(p[0], p[1] + Math.sin(t * 2 + i) * .04, p[2]); O.rotation.set(0, p[3] + Math.PI / 2, Math.sin(t * 1.6 + i) * .03); O.scale.setScalar(1); O.updateMatrix(); bm.setMatrixAt(i, O.matrix); }); bm.instanceMatrix.needsUpdate = true;
  cam(t); return L.finish(t, { title: 'SUMER', sub: 'Uruk · c. 3300 BC', t0: 1, t1: 5.5 });
}
