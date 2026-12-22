// The Great Ziggurat of Ur, c. 2100 BC, at moonrise: it was the house of Nanna, the moon god
import * as L from '../lib.js'; import * as Wd from '../world.js';
const { THREE, V3, rr, rnd, clamp, smooth, lerp, std, inst, box, scene } = L, C = Wd.C;
export const dur = 20; L.reseed(31);
L.sun.target.position.set(0, 8, 10); L.setSun(.95, .42, { left: -52, right: 52, top: 50, bottom: -36, near: 1, far: 240 });
scene.fog.density = .0034; Wd.ground(0xd0a270);
const B = new L.Builder({ mud: [L.block, Wd.brick(.6)], blue: [L.block, L.boxUV(std({ map: L.brickMap, normalMap: L.brickN, roughness: .3 }), .7)], gold: [box, L.goldM], bowl: [new THREE.CylinderGeometry(.4, .22, 1, 10), std({ color: 0x7a4e22, metalness: .8, roughness: .4 })] });
const mud = () => C(rr(.055, .08), rr(.36, .5), rr(.48, .62)), F = 21.5;
// three tiers (62.5 x 43 m base, as excavated)
Wd.tier(B, 'mud', { w: 62, d: 43, h: 11, batter: .13, t0: -1.5, t1: 5, butt: 4.6, bd: .7, bw: 3, bh: 1.2, c: mud });
Wd.tier(B, 'mud', { y: 11, w: 37, d: 24, h: 6, batter: .12, t0: 4.4, t1: 7.6, butt: 4, bd: .5, bw: 2.6, bh: 1.05, c: mud });
Wd.tier(B, 'mud', { y: 17, w: 21, d: 13, h: 4, batter: .1, t0: 7.2, t1: 9.4, butt: 3.4, bd: .4, bw: 2.2, bh: 1, c: mud });
Wd.tier(B, 'blue', { y: 21, w: 11, d: 8, h: 5, t0: 9, t1: 10.8, butt: 2.2, bd: .35, bw: 1.7, bh: .85, c: () => C(rr(.61, .64), .85, rr(.22, .34)) });
for (let i = 0; i < 8; i++) for (const s of [-1, 1]) B.add('gold', [-5 + i * 1.43, 26.3, s * 3.8], [.7, .7, .3], 11 + i * .06, { off: [0, 6, 0] });
B.add('gold', [0, 22.7, 4.1], [1.5, 3.2, .2], 11, { off: [0, 0, 6] });
// three converging stairways meeting at the gatehouse
const N = 38; for (let i = 0; i < N; i++) { const u = i / (N - 1), y = u * 10.8, t = 1.6 + u * 4.2;
  B.add('mud', [0, y, F + 21 - u * 20], [6, .62, 1.1], t, { c: C(.075, .4, .62), off: [0, 6, 4], d: [.7, 1] }); for (const s of [-1, 1]) { B.add('mud', [s * 3.3, y + .55, F + 21 - u * 20], [.7, 1.3, 1.1], t + .2, { c: mud() }); B.add('mud', [s * (25 - u * 21), y, F + 2], [1.15, .62, 4], t + .3, { c: C(.075, .4, .6), off: [s * 5, 6, 2], d: [.7, 1] }); B.add('mud', [s * (25 - u * 21), y + .55, F + 4.2], [1.15, 1.3, .6], t + .5, { c: mud() }); B.add('mud', [s * (25 - u * 21), y / 2 - .2, F + 2], [1.15, y + .1, 3.8], t + .1, { c: mud(), off: [0, -y - 1, 0] }); }
  B.add('mud', [0, y / 2 - .2, F + 21 - u * 20], [6, y + .1, 1.1], t - .1, { c: mud(), off: [0, -y - 1, 0] }); }
for (const s of [-1, 1]) for (let r = 0; r < 5; r++) B.add('mud', [s * 3.2, 11.5 + r, F + .4], [2.2, 1.04, 4], 5.4 + r * .2, { c: mud() });
B.add('mud', [0, 16.4, F + .4], [9, 1, 4.4], 6.8, { c: mud(), off: [0, 8, 0] }); for (let i = 0; i < 6; i++) B.add('mud', [-3.7 + i * 1.48, 17.3, F + 2.3], [.85, .8, .5], 7 + i * .08, { c: mud() });
for (let i = 0; i < 20; i++) B.add('mud', [0, 11.1 + i * .3, 19 - i * .36], [4.4, .6, .6], 6 + i * .09, { c: C(.075, .4, .6) });

Wd.houses(760, 50, 130, (x, z) => Math.abs(x) < 9 && z > 0, { glow: .55 });
{ const P = []; for (let i = 0; i < 120; i++) { const a = rr(0, 6.28), r = rr(48, 100); const x = Math.sin(a) * r, z = Math.cos(a) * r; if (Math.abs(x) < 10 && z > 0) continue; P.push([x, z, rr(5, 9)]); } for (let i = 0; i < 7; i++) for (const s of [1]) P.push([s * 11.5, 46 + i * 6, rr(5.5, 7)]); L.palms(P); }
{ const o = []; for (let z = 43; z < 100; z += 1.6) for (let x = -5; x <= 5; x += 2) o.push({ p: [x, -.1, z], s: [1.95, .22, 1.55], c: C(.08, .25, rr(.5, .62)) }); inst(L.block, Wd.plain(.4), o); }
const F0 = []; for (let i = 0; i < 6; i++) for (const s of [-1, 1]) F0.push([s * 6, 1.7, 44 + i * 6.5, 1.3]); for (const s of [-1, 1]) F0.push([s * 5.2, 12, F + 2.6, 1.5, 7.2], [s * 13, 11.6, 16, 1.4, 7.4], [s * 20, 11.6, 17, 1.4, 7.6], [s * 27, 11.6, 17, 1.4, 7.8], [s * 8, 17.6, 8, 1.3, 9.8], [s * 14, 17.6, 9, 1.3, 10], [s * 3, 21.6, 5, 1.2, 11.3], [s * 29, .8, 24, 1.6], [s * 18, .8, 28, 1.6]);
 const fire = Wd.flames(F0, 1.25);
for (const p of F0) B.add('bowl', [p[0], p[1] - .7, p[2]], [1, 1.3, 1], (p[4] ?? -5) - .1, { off: [0, 6, 0] });
B.bake(); export const impacts = B.impacts;
const lights = [[0, 14, F + 8], [0, 20.5, 14], [-22, 6, 30], [22, 6, 30], [0, 4, 52]].map(p => { const l = new THREE.PointLight(0xff8a35, 0, 42, 1.5); l.position.set(...p); scene.add(l); return l; });
// the moon, with maria and craters
const moonT = L.toTex(512, (x, y, i) => { let k = .92 - .55 * smooth(.48, .66, L.n2[i]) + (L.n1[i] - .5) * .5; return [k, k * .97, k * .9]; }, true);
const moon = new THREE.Mesh(new THREE.SphereGeometry(30, 48, 32), new THREE.MeshBasicMaterial({ map: moonT, color: new THREE.Color(1.02, .97, .86), fog: false })); scene.add(moon);
const stars = L.billboards(420, true), S = Array.from({ length: 420 }, () => { const a = rr(Math.PI - 1.5, Math.PI + 1.5), e = rr(.12, 1.25); return [Math.sin(a) * Math.cos(e) * 480, Math.sin(e) * 480, Math.cos(a) * Math.cos(e) * 480, rr(1.4, 3.6), rr(0, 6)]; });
const ppl = []; for (let i = 0; i < 76; i++) { const x = ((i % 4) - 1.5) * 1.25, z0 = 40 + (i >> 2) * 2.2; ppl.push({ c: i % 5 ? Wd.robe() : C(.1, .2, .82), pos: t => { const z = z0 - t * 1.25, u = clamp((F + 21.5 - z) / 20.5); return [x, u * 10.8 + .3 * (u > 0), Math.max(z, 19), Math.PI]; } }); }
for (let i = 0; i < 60; i++) { const s = rnd() < .5 ? -1 : 1, x = s * rr(7.5, 13), z = rr(42, 80); ppl.push({ still: true, c: Wd.robe(), pos: () => [x, 0, z, -s * 1.7 + Math.PI * 0] }); }
const walk = L.crowd(ppl);
const cam = L.camPath([[0, 2.2, 4.4, 74, 0, 9.5, 20, 58], [4, -5, 7, 63, 0, 12, 14, 58], [8, -20, 13, 58, 0, 14, 8, 56], [12, -15, 21, 62, 0, 16.5, 0, 54], [16, 4, 25, 68, 0, 19, 0, 52], [20, 9, 23, 74, 0, 21, 0, 50]]);
const dusk = new THREE.Color(0xd99a68), night = new THREE.Color(0x33292e), warm = new THREE.Color(0xffb070), cool = new THREE.Color(0x9db6ff);
export function renderAt(t) {
  B.update(t); walk(t); fire(t); const n = smooth(5, 12.5, t); L.skyU.tm.value = t * 2; L.skyU.storm.value = n * .92;
  scene.fog.color.copy(dusk).lerp(night, n); L.sun.color.copy(warm).lerp(cool, n); L.sun.intensity = lerp(4.3, 1.5, n); L.hemi.intensity = lerp(.7, .4, n); scene.environmentIntensity = lerp(.5, .2, n); lights.forEach((l, i) => l.intensity = n * 190 * (.92 + .08 * Math.sin(t * 13 + i * 2)));
  moon.position.set(10, lerp(-38, 92, smooth(6.5, 17.5, t)), -300); moon.rotation.set(.2, 1.1, .3); moon.visible = n > .1;
  S.forEach((s, i) => { stars.a.setXYZW(i, s[0], s[1], s[2], s[3]); const k = n * (.6 + .4 * Math.sin(t * 2.5 + s[4])); stars.c.setXYZW(i, 1.3, 1.35, 1.6, k); }); stars.a.needsUpdate = stars.c.needsUpdate = true;
  cam(t); return L.finish(t, { title: 'UR', sub: 'The Great Ziggurat · c. 2100 BC', t0: 1, t1: 5 });
}
