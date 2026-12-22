// set-dressing shared by the scenes
import * as L from './lib.js';
const { THREE, rr, rnd, std, inst, box, scene, lerp } = L;
const C = (h, s, l) => new THREE.Color().setHSL(h, s, l);
export const brick = (k = .6, o = {}) => L.boxUV(std({ map: L.brickMap, normalMap: L.brickN, roughness: .93, ...o }), k);
export const plaster = (o = {}) => L.boxUV(std({ normalMap: L.sandN, roughness: .9, normalScale: new THREE.Vector2(.25, .25), ...o }), .25);
export const plain = (k = .3, o = {}) => L.boxUV(std({ map: L.sandMap, normalMap: L.sandN, roughness: .95, ...o }), k);
export function ground(color = 0xcb9a66, y = -.06, hf) {
  const n = hf ? 240 : 2, g = new THREE.PlaneGeometry(900, 900, n, n).rotateX(-Math.PI / 2); if (hf) { const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, hf(p.getX(i), p.getZ(i))); g.computeVertexNormals(); }
  const a = L.sandMap.clone(), b = L.sandN.clone(); for (const t of [a, b]) { t.repeat.set(80, 80); t.needsUpdate = true; }
  const m = new THREE.Mesh(g, std({ map: a, normalMap: b, color, roughness: 1 })); m.position.y = y; m.receiveShadow = true; scene.add(m); return m;
}
export function water(y = -.7, color = 0x1d4552, size = 900) {
  const n = L.sandN.clone(); n.repeat.set(70, 70); n.needsUpdate = true;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size).rotateX(-Math.PI / 2), std({ color, roughness: .13, metalness: .5, normalMap: n, normalScale: new THREE.Vector2(.22, .22) })); m.position.y = y; m.receiveShadow = true; scene.add(m); m.tick = t => n.offset.set(t * .012, t * .02); return m;
}
export function houses(n, r0, r1, avoid = () => false, { cx = 0, cz = 0, k = 1, glow = 0, y = 0, pal = () => L.sandC(-.02) } = {}) {
  const H = [], D = [], G = []; for (let i = 0; i < n; i++) { const a = rr(0, 6.283), r = lerp(r0, r1, Math.pow(rnd(), .8)), x = cx + Math.sin(a) * r, z = cz + Math.cos(a) * r; if (avoid(x, z)) continue;
    const w = rr(3, 6) * k, h = rr(2.4, 5.2) * k, d = rr(3, 6) * k, c = pal(), ry = (rnd() * 4 | 0) * Math.PI / 2 + rr(-.1, .1); H.push({ p: [x, y + h / 2 - .3, z], r: [0, ry, 0], s: [w, h + .6, d], c }, { p: [x, y + h, z], r: [0, ry, 0], s: [w + .25, .25, d + .25], c }); if (rnd() < .45) H.push({ p: [x + .4 * k, y + h + .7 * k, z], r: [0, ry, 0], s: [w * .5, 1.6 * k, d * .5], c });
    for (const s of [-1, 1]) { const o = d / 2 + .03; (rnd() < glow ? G : D).push({ p: [x + Math.sin(ry) * o * s, y + h * .45, z + Math.cos(ry) * o * s], r: [0, ry, 0], s: [.6 * k, 1.2 * k, .05], c: new THREE.Color(1.6, .62, .14) }); } }
  inst(box, brick(.6 / k), H); inst(box, std({ color: 0x24170f }), D, false); if (G.length) inst(box, L.glowM, G, false);
}
export function flames(list, k = 1, n = 9) { const f = L.billboards(list.length * n, true); return t => { list.forEach((p, i) => { const s = (p[3] || 1) * k * L.smooth(0, .5, t - (p[4] ?? -9)); for (let j = 0; j < n; j++) { const x = (t * 1.7 + j / n + i * .37) % 1, q = i * n + j; f.a.setXYZW(q, p[0] + Math.sin(t * 9 + j * 2 + i) * .09 * x * s, p[1] + x * 1.1 * s, p[2], .75 * (1 - x * .75) * s); f.c.setXYZW(q, 2.6 * (1 - x), .85 * (1 - x), .18 * (1 - x), .8); } }); f.a.needsUpdate = f.c.needsUpdate = true; }; }
export function haze(n, c, area, a = .055, size = 3.5) { const d = L.billboards(n), P = Array.from({ length: n }, () => [rr(area[0], area[1]), rr(area[2], area[3]), rr(area[4], area[5]), rnd()]); return (t, k = 1) => { P.forEach((p, i) => { const x = (t * .1 + p[3]) % 1; d.a.setXYZW(i, p[0] + x * 4, p[1] + x * 1.5, p[2], size * (1 + x)); d.c.setXYZW(i, ...c, a * k * Math.sin(x * Math.PI)); }); d.a.needsUpdate = d.c.needsUpdate = true; }; }
// battered (sloping) rectangular mass from flying courses, with buttresses
export function tier(B, kind, { x = 0, z = 0, y = 0, w, d, h, batter = 0, t0, t1, c = () => L.sandC(), bh = 1, bw = 2.2, butt = 0, bd = .5, skip, cap = kind, capC = c, out = [5, 16] }) {
  const ny = Math.max(1, Math.round(h / bh)), T = u => lerp(t0, t1, u);
  for (let r = 0; r < ny; r++) { const u = (r + .5) / ny, Y = y + u * h, hw = w / 2 - batter * u * h, hd = d / 2 - batter * u * h;
    for (const [len, ax] of [[hw * 2, 0], [hd * 2 - 1.6, 1]]) { const n = Math.max(1, Math.round(len / bw)), ww = len / n; for (let i = 0; i < n; i++) for (const s of [-1, 1]) { const q = -len / 2 + (i + .5) * ww, p = ax ? [x + s * (hw - .4), Y, z + q] : [x + q, Y, z + s * (hd - .4)]; if (skip && skip(...p, ax, s)) continue; B.add(kind, p, ax ? [.95, h / ny * 1.03, ww] : [ww, h / ny * 1.03, .95], T(u) + rr(0, .6), { c: c(), out }); } } }
  if (butt) for (const [W, D, ax] of [[w, d, 0], [d, w, 1]]) { const n = Math.round(W / butt); for (let i = 0; i <= n; i++) for (const s of [-1, 1]) { const q = lerp(-W / 2 + .7, W / 2 - .7, i / n), off = D / 2 - batter * h / 2 + bd * .3, p = ax ? [x + s * off, y + h / 2, z + q] : [x + q, y + h / 2, z + s * off]; if (skip && skip(...p, ax, s)) continue; const a = Math.atan(batter); B.add(kind, p, ax ? [bd + .5, h, 1.1] : [1.1, h, bd + .5], T(.9) + rr(0, .5), { c: c(), r: ax ? [0, 0, s * a] : [-s * a, 0, 0], off: [0, h + 3, 0] }); } }
  B.add(cap, [x, y + h - .12, z], [w - 2 * batter * h - .3, .3, d - 2 * batter * h - .3], t1 + .5, { c: capC(), off: [0, 9, 0] });
}
export const robes = [[.02, .5, .36], [.6, .4, .34], [.11, .45, .66], [.09, .3, .76], [.13, .6, .45], [.07, .35, .5]];
export const robe = () => { const c = robes[rnd() * 6 | 0]; return C(c[0], c[1], c[2] * rr(.8, 1.1)); };
export { C };
// one cuneiform wedge as an alpha sprite with relief
export function wedgeMat(color, o = {}) { const { map, normalMap } = L.paintTex(128, 128, (a, b) => { const d = (c, f) => { c.fillStyle = f; c.beginPath(); c.moveTo(18, 22); c.lineTo(110, 22); c.quadraticCurveTo(72, 40, 64, 124); c.quadraticCurveTo(56, 40, 18, 22); c.fill(); }; const g = a.createLinearGradient(0, 20, 0, 120); g.addColorStop(0, color[0]); g.addColorStop(1, color[1]); d(a, g); b.fillStyle = '#fff'; b.fillRect(0, 0, 128, 128); b.filter = 'blur(4px)'; d(b, '#000'); }, 5); return std({ map, normalMap, alphaTest: .35, roughness: .9, ...o }); }
