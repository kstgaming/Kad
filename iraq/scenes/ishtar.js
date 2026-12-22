// Babylon, c. 575 BC: the Ishtar Gate and the Processional Way
import * as L from '../lib.js';
const { THREE, V3, rr, rnd, clamp, smooth, lerp, std, inst, box, scene } = L;
export const dur = 22;
L.reseed(11);
L.setSun(.62, .62, { left: -34, right: 34, top: 34, bottom: -30, near: 1, far: 200 }); L.sun.target.position.set(0, 6, 8); L.setSun(.62, .62);
L.sun.intensity = 4.6; scene.environmentIntensity = .5; L.hemi.intensity = .75; scene.fog.density = .0034;

// ---------- glazed-brick animal reliefs ----------
const blob = (c, P) => { c.beginPath(); const n = P.length, m = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; c.moveTo(...m(P[n - 1], P[0])); P.forEach((p, i) => c.quadraticCurveTo(...p, ...m(p, P[(i + 1) % n]))); c.closePath(); c.fill(); };
const line = (c, P, w0, w1 = w0) => { for (let k = 0; k < P.length - 1; k++) for (let i = 0; i <= 24; i++) { const u = (k + i / 24) / (P.length - 1), a = P[k], b = P[k + 1]; c.beginPath(); c.arc(lerp(a[0], b[0], i / 24), lerp(a[1], b[1], i / 24), lerp(w0, w1, u) / 2, 0, 7); c.fill(); } };
const DRAW = {
  lion(c, C) {
    c.fillStyle = C('#b98a3a', .45); line(c, [[262, 150], [248, 200], [232, 246], [250, 252]], 26, 15); line(c, [[128, 150], [150, 196], [140, 246], [158, 252]], 30, 15);
    c.fillStyle = C('#e2b659', .7); blob(c, [[82, 112], [130, 96], [210, 104], [290, 84], [318, 116], [300, 160], [240, 166], [180, 152], [120, 166], [76, 146]]);
    line(c, [[290, 146], [306, 198], [322, 246], [342, 252]], 30, 16); line(c, [[104, 140], [84, 194], [62, 246], [82, 252]], 36, 16);
    line(c, [[84, 118], [56, 128], [44, 172], [26, 196]], 11, 9); c.fillStyle = C('#8a4a16', .8); blob(c, [[34, 186], [14, 196], [10, 218], [28, 208]]);
    blob(c, [[250, 74], [290, 40], [332, 44], [340, 84], [334, 130], [300, 168], [262, 140]]);
    c.fillStyle = C('#a65e1e', .9); for (let i = 0; i < 16; i++) blob(c, [[262 + (i % 4) * 18, 66 + (i >> 2) * 22], [274 + (i % 4) * 18, 76 + (i >> 2) * 22], [264 + (i % 4) * 18, 90 + (i >> 2) * 22]]);
    c.fillStyle = C('#efc870', 1); blob(c, [[312, 56], [342, 50], [376, 66], [382, 80], [352, 84], [374, 100], [350, 108], [320, 98]]); c.fillStyle = C('#fff8e6', 1); blob(c, [[356, 82], [366, 82], [361, 92]]); c.fillStyle = C('#23140a', .8); blob(c, [[340, 64], [349, 64], [345, 70]]);
  },
  bull(c, C) {
    c.fillStyle = C('#bf9d5c', .45); line(c, [[262, 160], [262, 206], [256, 250]], 26, 14); line(c, [[122, 150], [144, 204], [138, 250]], 32, 14);
    c.fillStyle = C('#ecd9a8', .75); blob(c, [[72, 102], [120, 88], [200, 96], [262, 72], [322, 84], [330, 126], [300, 166], [230, 178], [160, 166], [100, 166], [68, 142]]);
    line(c, [[292, 150], [310, 196], [300, 224], [308, 250]], 30, 15); line(c, [[98, 142], [76, 200], [78, 250]], 38, 15); line(c, [[72, 110], [52, 124], [46, 200]], 9, 7);
    blob(c, [[306, 74], [340, 70], [372, 104], [384, 140], [366, 148], [342, 126], [314, 122]]);
    c.fillStyle = C('#1a6a8c', .85); line(c, [[78, 100], [150, 92], [220, 90], [280, 74], [322, 74]], 11, 13); blob(c, [[38, 190], [54, 190], [52, 224], [40, 224]]); line(c, [[312, 124], [300, 150], [286, 170]], 14, 7);
    c.fillStyle = C('#d59a2c', 1); line(c, [[330, 74], [352, 52], [350, 26], [336, 14]], 11, 5); for (const x of [78, 138, 256, 308]) blob(c, [[x - 12, 244], [x + 10, 244], [x + 18, 262], [x - 14, 262]]); c.fillStyle = C('#23140a', .8); blob(c, [[344, 92], [354, 93], [348, 100]]);
  },
  dragon(c, C) {
    c.fillStyle = C('#bfa56a', .45); line(c, [[252, 164], [240, 206], [230, 250], [250, 254]], 18, 12); line(c, [[122, 158], [142, 200], [132, 250], [150, 254]], 24, 11);
    c.fillStyle = C('#f0e2bb', .75); blob(c, [[84, 128], [130, 118], [200, 124], [266, 112], [288, 140], [268, 172], [210, 166], [150, 160], [104, 172], [78, 156]]);
    line(c, [[266, 146], [292, 104], [296, 62], [312, 40]], 38, 18); line(c, [[270, 156], [286, 204], [300, 250], [320, 254]], 22, 12); line(c, [[100, 150], [78, 200], [62, 250], [84, 254]], 30, 11);
    line(c, [[86, 138], [58, 124], [44, 84], [52, 46], [40, 30]], 17, 6); blob(c, [[300, 30], [330, 22], [366, 38], [362, 48], [330, 52], [302, 50]]);
    c.fillStyle = C('#d59a2c', 1); line(c, [[314, 28], [308, 6]], 7, 4); line(c, [[364, 42], [384, 36]], 4, 2); for (let i = 0; i < 6; i++) line(c, [[284 - i * 1.5, 118 - i * 13], [270 - i * 0, 112 - i * 14]], 7, 4); for (const x of [68, 138]) blob(c, [[x - 10, 246], [x + 8, 244], [x + 26, 260], [x - 8, 262]]);
    c.fillStyle = C('#23140a', .8); blob(c, [[322, 32], [331, 32], [326, 39]]);
  }
};
const relief = k => { const S = 2.4, W = 400 * S, H = 270 * S, { map, normalMap } = L.paintTex(W, H, (a, b) => {
  a.scale(S, S); DRAW[k](a, col => col); b.fillStyle = '#000'; b.fillRect(0, 0, W, H); b.save(); b.filter = 'blur(9px)'; b.scale(S, S); DRAW[k](b, (_, h) => `rgb(${h * 255 | 0},0,0)`); b.restore(); b.filter = 'none'; b.globalAlpha = .55; b.scale(S, S); DRAW[k](b, (_, h) => `rgb(${h * 255 | 0},0,0)`); b.globalAlpha = 1;
  a.globalCompositeOperation = 'source-atop'; a.fillStyle = 'rgba(40,24,10,.5)'; b.fillStyle = 'rgba(0,0,0,.35)'; for (let y = 0; y < 270; y += 17) { for (const c of [a, b]) { c.fillRect(0, y, 400, 1.4); for (let x = (y / 17 % 2) * 22; x < 400; x += 44) c.fillRect(x, y, 1.4, 17); } }
}, 13);
  return new THREE.MeshStandardMaterial({ map, normalMap, alphaTest: .5, roughness: .34, normalScale: new THREE.Vector2(1.3, 1.3), side: THREE.DoubleSide }); };
const reliefM = { lion: relief('lion'), bull: relief('bull'), dragon: relief('dragon') };
const rosette = L.paintTex(1024, 256, (a, b) => { a.fillStyle = '#0b2c66'; a.fillRect(0, 0, 1024, 256); b.fillStyle = '#333'; b.fillRect(0, 0, 1024, 256);
  for (const [y, h, c] of [[0, 14, '#e9dcb4'], [14, 16, '#0a0f1c'], [30, 14, '#d99c2b'], [212, 14, '#d99c2b'], [226, 16, '#0a0f1c'], [242, 14, '#e9dcb4']]) { a.fillStyle = c; a.fillRect(0, y, 1024, h); }
  for (let i = 0; i < 6; i++) { const x = 85 + i * 170.6; for (let k = 0; k < 12; k++) for (const [c, f] of [[a, '#f3ead0'], [b, '#ccc']]) { c.save(); c.translate(x, 128); c.rotate(k / 12 * 6.283); c.fillStyle = f; c.beginPath(); c.ellipse(0, -42, 10, 24, 0, 0, 7); c.fill(); c.restore(); } for (const [c, f] of [[a, '#e0a02e'], [b, '#fff']]) { c.fillStyle = f; c.beginPath(); c.arc(x, 128, 17, 0, 7); c.fill(); } } }, 4);

// ---------- materials ----------
const blueM = L.boxUV(std({ map: L.brickMap, normalMap: L.brickN, roughness: .24, metalness: .05, normalScale: new THREE.Vector2(.55, .55) }), .8);
const bandM = std({ ...rosette, roughness: .35 }), quad = new THREE.PlaneGeometry(1, 1);
const flipQ = quad.clone(); { const u = flipQ.attributes.uv; for (let i = 0; i < 4; i++) u.setX(i, 1 - u.getX(i)); }
const B = new L.Builder({ blue: [L.block, blueM], sand: [L.block, L.stoneM], band: [quad, bandM], ...Object.fromEntries(['lion', 'bull', 'dragon'].flatMap(k => [[k, [quad, reliefM[k]]], [k + 'F', [flipQ, reliefM[k]]]])), gold: [box, L.goldM], arch: [L.archGeo(.5 - .5 / 6, 1, 1), std({ map: rosette.map, roughness: .4 })], spand: [L.archGeo(.5 - .02, .98, 1), blueM], wood: [L.block, std({ color: 0x4a2c17, roughness: .75 })] });
const blue = () => new THREE.Color().setHSL(rr(.612, .642), rr(.8, .94), rr(.2, .36)), cream = () => new THREE.Color().setHSL(.12, .5, rr(.68, .78));

// solid rectangular mass drawn as outer courses of blocks
function mass(x0, x1, z0, z1, h, t0, t1, kind = 'blue', skip, bh = .84) {
  const ny = Math.round(h / bh), c = kind === 'blue' ? blue : L.sandC, T = y => lerp(t0, t1, y / h);
  for (let r = 0; r < ny; r++) { const y = (r + .5) * h / ny, row = (a0, a1, f) => { const L0 = a1 - a0, n = Math.max(1, Math.round(L0 / 1.7)), w = L0 / n; for (let i = 0; i < n; i++) f(a0 + (i + .5) * w, w); };
    row(x0, x1, (x, w) => { if (!skip || !skip(x, y, w)) B.add(kind, [x, y, z1 - .45], [w * .995, h / ny * .99, .9], T(y) + rr(0, .5), { c: c(), out: [4, 14] }); });
    for (const X of [x0 + .45, x1 - .45]) row(z0, z1 - .9, (z, w) => B.add(kind, [X, y, z], [.9, h / ny * .99, w * .995], T(y) + rr(0, .5), { c: c(), out: [4, 14] })); }
  B.add(kind, [(x0 + x1) / 2, h - .15, (z0 + z1) / 2], [x1 - x0 - .2, .3, z1 - z0 - .2], t1 + .4, { c: c(), off: [0, 7, 0] });
}
function merlons(x0, x1, z, h, t, axis = 'x', kind = 'blue') { const n = Math.max(2, Math.round((x1 - x0) / 1.35)), w = (x1 - x0) / n, c = kind === 'blue' ? blue : L.sandC; for (let i = 0; i < n; i++) for (const [s, k] of [[.86, 0], [.56, 1], [.26, 2]]) { const u = x0 + (i + .5) * w, p = [w * s, .36, .6]; B.add(kind, axis === 'x' ? [u, h + .18 + k * .35, z] : [z, h + .18 + k * .35, u], axis === 'x' ? p : [p[2], p[1], p[0]], t + i * .06 + k * .12, { c: c() }); } }
const band = (x0, x1, y, z, t, ry = 0, hgt = .5) => { const n = Math.max(1, Math.round((x1 - x0) / 2)), w = (x1 - x0) / n; for (let i = 0; i < n; i++) { const u = x0 + (i + .5) * w; B.add('band', ry ? [z, y, u] : [u, y, z], [w, hgt, 1], t + i * .07, { r: [0, ry, 0], off: ry ? [Math.sign(Math.sin(ry)) * 5, 1, 0] : [0, 1, 7], d: [.8, 1.1] }); } };
const beast = (k, x, y, z, w, t, ry = 0, flip = 1) => B.add(flip < 0 ? k + 'F' : k, [x, y, z], [w, w * .675, 1], t, { r: [0, ry, 0], off: ry ? [Math.sin(ry) * 4, 0, 0] : [0, 0, 5], d: [.7, 1] });

// ---------- front gate ----------
const HF = 14.4, HB = 20.4, Z = 0, aw = 2.35, ah = 6.4; // arch half-width, springing height
const inArch = (x, y, w) => Math.abs(x) - w * .3 < aw + .55 && y < ah + aw + .75;
for (const s of [-1, 1]) {
  const a = s * 3.4, b = s * 8, x0 = Math.min(a, b), x1 = Math.max(a, b);
  mass(x0, x1, Z - 4, Z + 1.6, HF, -2.5, 6.6); merlons(x0, x1, Z + 1.3, HF, 7.2); merlons(Z - 4, Z + 1, s < 0 ? x1 - .3 : x0 + .3, HF, 7.6, 'z');
  for (const [y, t] of [[1.0, 2.2], [HF - .75, 7.6]]) band(x0, x1, y, Z + 1.62, t + .4);
  for (let r = 0; r < 5; r++) for (const u of [.27, .73]) beast(r % 2 ? 'dragon' : 'bull', lerp(x0, x1, u), 2.55 + r * 2.35, Z + 1.64, 2.05, 5.4 + r * .75 + u * .4, 0, -s);
}
mass(-3.4, 3.4, Z - 4, Z + .5, HF - 2.4, -1.5, 6.4, 'blue', inArch); merlons(-3.4, 3.4, Z + .2, HF - 2.4, 7.4); band(-3.4, 3.4, HF - 3.1, Z + .53, 7.9);
B.add('spand', [0, ah + 1.6, Z + .5], [6.7, 3.2, 1.6], 4.6, { c: blue(), off: [0, 9, 3], d: [1.2, 1.3] });
for (let i = 0; i < 17; i++) { const A = Math.PI * i / 16; B.add('band', [Math.cos(A) * (aw + .72), ah + Math.sin(A) * (aw + .72) * 1.1, Z + .56], [.62, .5, 1], 4.9 + i * .06, { r: [0, 0, A - Math.PI / 2], off: [Math.cos(A) * 5, Math.sin(A) * 5, 2], d: [.7, .9] }); }
for (const s of [-1, 1]) for (let i = 0; i < 10; i++) B.add('band', [s * (aw + .72), .4 + i * .63, Z + .56], [.62, .5, 1], 4 + i * .08, { r: [0, 0, Math.PI / 2], off: [0, 0, 5], d: [.7, .9] });
for (const x of [-1.6, 0, 1.6]) beast(x ? 'bull' : 'dragon', x * 1.18, HF - 4.15, Z + .55, 1.75, 8.2 + x * .1, 0, x > 0 ? -1 : 1);
// ---------- taller rear gate ----------
for (const s of [-1, 1]) { const x0 = s > 0 ? 3.9 : -10.4, x1 = s > 0 ? 10.4 : -3.9; mass(x0, x1, Z - 16, Z - 9, HB, -1.2, 9.2, 'blue', null, 1.02); merlons(x0, x1, Z - 9.3, HB, 9.6); band(x0, x1, HB - .8, Z - 8.97, 10); for (let r = 2; r < 6; r++) for (const u of [.2, .5, .8]) beast(r % 2 ? 'bull' : 'dragon', lerp(x0, x1, u), 4.2 + r * 2.5, Z - 8.95, 2, 8.4 + r * .4 + u * .3, 0, -s); }
mass(-3.9, 3.9, Z - 16, Z - 9.8, HB - 3, 0, 9, 'blue', (x, y, w) => Math.abs(x) - w * .3 < 2.6 && y < 9.4, 1.02); merlons(-3.9, 3.9, Z - 10.1, HB - 3, 9.7);
B.add('spand', [0, 8, Z - 9.8], [5.7, 3, 1.6], 7.6, { c: blue(), off: [0, 9, 3] });
// ---------- processional way ----------
for (const s of [-1, 1]) {
  const X = s * 9.4, x0 = s > 0 ? 9.4 : -11.4, x1 = s > 0 ? 11.4 : -9.4; const n = 26;
  for (let i = 0; i < n; i++) for (let r = 0; r < 8; r++) { const z = 2.6 + (i + .5) * 1.8, y = (r + .5) * .82; B.add(r < 1 || r > 5 ? 'sand' : 'blue', [s * 10.4, y, z], [2, .81, 1.79], -3 + (n - i) * .05 + r * .18 + rr(0, .5), { c: r < 1 || r > 5 ? L.sandC() : blue() }); }
  merlons(2.6, 49.4, X + s * .5, 6.56, 1.2, 'z', 'sand');
  band(2.6, 49.4, 1.12, X - s * .025, -1.2, -s * Math.PI / 2, .56); band(2.6, 49.4, 4.62, X - s * .025, -.6, -s * Math.PI / 2, .56);
  for (let i = 0; i < 14; i++) beast('lion', X - s * .04, 2.86, 5.2 + i * 3.2, 2.85, -.4 + (14 - i) * .16, -s * Math.PI / 2, -s * 1);
}
B.bake(); export const impacts = B.impacts;

// ---------- ground, paving, city, Etemenanki ----------
{ const g = new THREE.PlaneGeometry(900, 900, 90, 90).rotateX(-Math.PI / 2); L.sandMap.repeat.set(80, 80); L.sandN.repeat.set(80, 80); const m = new THREE.Mesh(g, std({ map: L.sandMap, normalMap: L.sandN, color: 0xcb9a66, roughness: 1 })); m.position.y = -.06; m.receiveShadow = true; scene.add(m); }
{ const P = []; for (let z = -34; z < 56; z += 1.25) for (let x = -9; x < 9; x += 1.5) { if (z < 2 && Math.abs(x + .75) > 2.6) continue; const red = Math.abs(x + .75) > 6; P.push({ p: [x + .75, -.12 + rr(-.012, .012), z], s: [1.47, .3, 1.22], c: red ? new THREE.Color().setHSL(.03, .35, rr(.34, .42)) : new THREE.Color().setHSL(.1, .2, rr(.56, .7)) }); } inst(L.block, L.boxUV(std({ map: L.sandMap, roughness: .72 }), .4), P); }
{ // square stepped tower of Marduk
  const Z0 = -105, X0 = -26, S = [[46, 13], [38, 8], [30, 5], [24, 5], [18, 5], [12, 5]]; let y = 0; const o = [], r = []; for (const [w, h] of S) { o.push({ p: [X0, y + h / 2, Z0], s: [w, h, w], c: new THREE.Color(.78, .55, .36) }); for (let i = 0; i < 15; i++) for (const q of [0, 1]) { const u = (i / 14 - .5) * w; o.push({ p: q ? [X0 + w / 2, y + h / 2, Z0 + u] : [X0 + u, y + h / 2, Z0 + w / 2], s: q ? [.8, h * .98, w * .035] : [w * .035, h * .98, .8], c: new THREE.Color(.84, .6, .4) }); } o.push({ p: [X0, y + h, Z0], s: [w + .5, .5, w + .5], c: new THREE.Color(.85, .64, .44) }); y += h; }
  o.push({ p: [X0, y + 3.5, Z0], s: [9, 7, 9], c: new THREE.Color(.04, .13, .42) }); for (let i = 0; i < 34; i++) r.push({ p: [X0, .6 + i * .62, Z0 + 23 + (34 - i) * .62], s: [6, 1.2, .7], c: new THREE.Color(.8, .6, .42) });
  inst(box, L.boxUV(std({ map: L.brickMap, normalMap: L.brickN, roughness: .9 }), .25), [...o, ...r]); }
{ const H = [], D = []; for (let i = 0; i < 900; i++) { const a = rr(0, 6.28), r = rr(16, 130), x = Math.sin(a) * r, z = Math.cos(a) * r - 12; if (Math.abs(x) < 14 && z > -40) continue; if (Math.abs(x) < 7 || (Math.abs(x + 26) < 27 && z < -78 && z > -132)) continue; const w = rr(3, 6), h = rr(2.4, 5.4), d = rr(3, 6), c = L.sandC(-.02); H.push({ p: [x, h / 2, z], s: [w, h, d], c }, { p: [x, h, z], s: [w + .25, .25, d + .25], c }); if (rnd() < .4) H.push({ p: [x + .5, h + .8, z], s: [w * .5, 1.6, d * .5], c }); D.push({ p: [x, h * .45, z + d / 2 + .02], s: [.6, 1.3, .05] }); } inst(box, L.boxUV(std({ map: L.brickMap, normalMap: L.brickN, roughness: .95 }), .6), H); inst(box, std({ color: 0x24170f }), D, false); }
{ const P = []; for (let i = 0; i < 170; i++) { const s = rnd() < .5 ? -1 : 1, x = s * (i < 60 ? rr(12.6, 17) : rr(17, 80)), z = rr(-90, 48); P.push([x, z, rr(5.5, 9.5)]); } L.palms(P); }
// braziers
const flames = []; { const o = []; for (const s of [-1, 1]) for (const z of [3.6, 13, 22.5, 32]) { o.push({ p: [s * 7.7, .75, z], s: [.5, 1.5, .5] }); flames.push([s * 7.7, 1.85, z]); } inst(new THREE.CylinderGeometry(.55, .32, 1, 14), std({ color: 0x8a5a24, metalness: .9, roughness: .38 }), o); }
const fl = L.billboards(flames.length * 9, true), dust = L.billboards(150), birds = [];
// procession
const pal = [[.02, .55, .4], [.6, .5, .36], [.11, .5, .72], [.09, .3, .8], [.78, .3, .34], [.13, .7, .5]], ppl = [];
for (let i = 0; i < 64; i++) { const row = i >> 2, x = ((i % 4) - 1.5) * 1.15 + rr(-.12, .12), z = 21 - row * 2.1 + rr(-.2, .2), c = pal[(row * 7) % 6]; ppl.push({ c: new THREE.Color().setHSL(...c), pos: t => [x, .03, z - t * .95, Math.PI] }); }
for (let i = 0; i < 90; i++) { const s = rnd() < .5 ? -1 : 1, z = s < 0 ? rr(3, 13) : rr(3, 42), x = s * rr(5.7, 7.1), c = pal[rnd() * 6 | 0]; ppl.push({ still: true, c: new THREE.Color().setHSL(c[0], c[1], c[2] * rr(.8, 1.1)), s: rr(1.5, 1.72), pos: () => [x, .03, z, -s * Math.PI / 2 + .4 * s] }); }
const walk = L.crowd(ppl);
const cam = L.camPath([[0, -4.6, 2.5, 31.5, -9.4, 3, 26.5, 60], [2.6, -4.4, 2.9, 25.5, -8.6, 3.4, 15, 60], [5.5, -.8, 3.1, 25, 0, 7.6, 0, 60], [9.5, 1.6, 5.2, 21, 0, 8.6, 0, 58], [13, 4.6, 9.2, 17.5, -1.2, 9, 0, 54], [16.5, 3, 15, 27, -1.5, 10.5, -8, 52], [22, 7, 27, 44, -4, 11.5, -20, 50]]);

export function renderAt(t) {
  B.update(t); walk(t); L.skyU.tm.value = t * 2;
  flames.forEach((f, i) => { for (let k = 0; k < 9; k++) { const x = (t * 1.7 + k / 9 + i * .37) % 1, j = i * 9 + k; fl.a.setXYZW(j, f[0] + Math.sin(t * 9 + k * 2 + i) * .09 * x, f[1] + x * 1.1, f[2], .75 * (1 - x * .75)); fl.c.setXYZW(j, 2.6 * (1 - x), .85 * (1 - x), .18 * (1 - x), .8); } });
  for (let i = 0; i < 150; i++) { const x = (t * .12 + i * .137) % 1, z = 30 - (i * 7.3 % 44), X = Math.sin(i * 5.1) * 8; dust.a.setXYZW(i, X + x * 3, .4 + x * 2.2 + (i % 5) * .3, z, 3.5 + x * 3); dust.c.setXYZW(i, .95, .72, .48, .055 * Math.sin(x * Math.PI)); }
  for (const m of [fl, dust]) m.a.needsUpdate = m.c.needsUpdate = true;
  cam(t); return L.finish(t, { title: 'BABYLON', sub: 'The Ishtar Gate · c. 575 BC', t0: 6, t1: 10.5 });
}
