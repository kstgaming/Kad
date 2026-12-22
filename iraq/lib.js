import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { FontLoader } from 'three/addons/loaders/FontLoader.js';
import { TextGeometry } from 'three/addons/geometries/TextGeometry.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const q = new URLSearchParams(location.search);
const W = +(q.get('w') || 1080), H = Math.round(W * 16 / 9);
const V3 = THREE.Vector3, TAU = Math.PI * 2;
let seed = 7;
const rnd = () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const rr = (a, b) => a + (b - a) * rnd();
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
const lerp = (a, b, x) => a + (b - a) * x;


export { THREE, TextGeometry, FontLoader, mergeGeometries, V3, TAU, rnd, rr, clamp, smooth, lerp };
export const reseed = s => { seed = s; };
export const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.localClippingEnabled = true;
export const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(50, W / H, 0.2, 900);
export const sunDir = new V3(Math.sin(.7), 0.42, Math.cos(.7)).normalize();
// ---------- textures (all procedural) ----------
function noiseTex(n, oct) {
  const out = new Float32Array(n * n);
  let amp = 1, tot = 0;
  for (let o = 0, f = 4; o < oct; o++, f *= 2, amp *= .55) {
    const g = Array.from({ length: f * f }, rnd); tot += amp;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const fx = x / n * f, fy = y / n * f, x0 = fx | 0, y0 = fy | 0;
      let a = fx - x0, b = fy - y0; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b);
      const G = (i, j) => g[(j % f) * f + (i % f)];
      out[y * n + x] += amp * lerp(lerp(G(x0, y0), G(x0 + 1, y0), a), lerp(G(x0, y0 + 1), G(x0 + 1, y0 + 1), a), b);
    }
  }
  return out.map(v => v / tot);
}
function toTex(n, fn, srgb) {
  const d = new Uint8Array(n * n * 4);
  for (let i = 0; i < n * n; i++) { const c = fn(i % n, i / n | 0, i); for (let j = 0; j < 3; j++) d[i * 4 + j] = clamp(c[j]) * 255; d[i * 4 + 3] = (c[3] ?? 1) * 255; }
  const t = new THREE.DataTexture(d, n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.generateMipmaps = true;
  t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = 8;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; return t;
}
const N = 512, n1 = noiseTex(N, 7), n2 = noiseTex(N, 5);
const ROWS = 8, COLS = 4, tone = Array.from({ length: ROWS * (COLS + 1) }, rnd);
const brickH = new Float32Array(N * N), brickT = new Float32Array(N * N);
for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
  const r = y / N * ROWS | 0, fy = (y / N * ROWS) % 1, cx = (x / N * COLS + (r % 2) * .5) % COLS, c = cx | 0, fx = cx % 1, i = y * N + x;
  const wob = (n1[i] - .5) * .1;
  const e = Math.min(Math.min(fy, 1 - fy) / 2, Math.min(fx, 1 - fx)) + wob * .35;
  brickH[i] = smooth(.012, .07, e) * (.75 + .25 * tone[r * COLS + c]) - (n1[i] < .4 ? (.4 - n1[i]) * 2.2 : 0) + n2[i] * .15;
  brickT[i] = tone[r * COLS + c];
}
const normalOf = (h, s) => toTex(N, (x, y) => {
  const g = (a, b) => h[((b + N) % N) * N + (a + N) % N];
  const v = new V3((g(x - 1, y) - g(x + 1, y)) * s, (g(x, y - 1) - g(x, y + 1)) * s, 1).normalize();
  return [v.x * .5 + .5, v.y * .5 + .5, v.z * .5 + .5];
});
const brickMap = toTex(N, (x, y, i) => { const k = clamp(brickH[i]) * .3 + .58 + (brickT[i] - .5) * .16 + (n2[i] - .5) * .45; return [k, k * .97, k * .93]; }, true);
const brickN = normalOf(brickH, 2.6);
const sandMap = toTex(N, (x, y, i) => { const k = .72 + (n1[i] - .5) * .7; return [k, k * .96, k * .9]; }, true), sandN = normalOf(n1, 5);

// box-projected UVs that follow each instance's real size, so no block is stretched
function boxUV(mat, k) {
  mat.onBeforeCompile = s => {
    s.vertexShader = s.vertexShader.replace('#include <uv_vertex>', `#include <uv_vertex>
    { vec3 sc=vec3(1.), of=vec3(0.);
      #ifdef USE_INSTANCING
      sc=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));
      of=vec3(fract(float(gl_InstanceID)*.37),fract(float(gl_InstanceID)*.61),0.);
      #endif
      vec3 pp=position*sc, an=abs(normal);
      vec2 u=an.y>.6?pp.xz:(an.x>an.z?pp.zy:pp.xy); u=u*${k.toFixed(3)}+of.xy;
      #ifdef USE_MAP
      vMapUv=u;
      #endif
      #ifdef USE_NORMALMAP
      vNormalMapUv=u;
      #endif
    }`);
  }; mat.customProgramCacheKey = () => 'box' + k; return mat;
}
const std = o => new THREE.MeshStandardMaterial(o);
const stoneM = boxUV(std({ map: brickMap, normalMap: brickN, roughness: .93, normalScale: new THREE.Vector2(.9, .9) }), .62);
const glazeM = boxUV(std({ map: brickMap, normalMap: brickN, roughness: .28, metalness: .1 }), .6);
const goldM = std({ color: 0xffb648, roughness: .28, metalness: 1 });
const woodM = std({ color: 0x6b4424, roughness: .9 });
const clothM = std({ color: 0x7d130f, roughness: .85, side: THREE.DoubleSide });
const glowM = new THREE.MeshBasicMaterial({ color: 0xffffff });

// ---------- sky ----------
const skyU = { sun: { value: sunDir }, storm: { value: 0 }, flash: { value: 0 }, tm: { value: 0 }, nz: { value: toTex(N, (x, y, i) => [n1[i], n2[i], 0]) } };
const sky = new THREE.Mesh(new THREE.SphereGeometry(700, 48, 32), new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, uniforms: skyU,
  vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `varying vec3 d;uniform vec3 sun;uniform float storm,flash,tm;uniform sampler2D nz;
  void main(){vec3 n=normalize(d);float h=max(n.y,0.);
  vec3 c=mix(vec3(.92,.45,.2),vec3(.40,.40,.50),smoothstep(0.,.28,h));c=mix(c,vec3(.07,.17,.38),smoothstep(.18,.85,h));
  float s=max(dot(n,sun),0.);c+=vec3(1.,.5,.18)*(pow(s,6.)*.45+pow(s,60.)*.9);c+=vec3(1.,.8,.5)*smoothstep(.9988,.9994,s)*14.*(1.-storm);
  vec2 u=n.xz/(n.y+.22);float a=texture2D(nz,u*.22+tm*.004).r*.62+texture2D(nz,u*.6-tm*.006).r*.38;
  float cl=smoothstep(.5,.72,a)*smoothstep(.02,.25,n.y);
  c=mix(c,mix(vec3(.95,.62,.45),vec3(1.5,1.,.65),pow(s,3.)),cl*.65*(1.-storm));
  vec3 st=mix(vec3(.30,.17,.13),vec3(.035,.045,.075),smoothstep(0.,.35,h));st*=.55+1.3*smoothstep(.3,.75,a);
  st+=vec3(.55,.22,.08)*pow(s,5.)*.5; st+=vec3(.55,.65,1.)*flash*(.25+a*.9);
  gl_FragColor=vec4(mix(c,st,storm),1.);}`
}));
scene.add(sky);
const pm = new THREE.PMREMGenerator(renderer); { const s = new THREE.Scene(); s.add(sky.clone()); scene.environment = pm.fromScene(s, 0, 1, 900).texture; }
scene.fog = new THREE.FogExp2(0xd99a68, .0052);

const sun = new THREE.DirectionalLight(0xffc58a, 5.2); sun.castShadow = true;
sun.shadow.mapSize.set(3072, 3072); sun.shadow.bias = -.0006; sun.shadow.normalBias = .05;
Object.assign(sun.shadow.camera, { left: -30, right: 30, top: 34, bottom: -22, near: 1, far: 190 });
sun.target.position.set(0, 12, 0); sun.position.copy(sunDir).multiplyScalar(90).add(sun.target.position);
scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight(0x9db4e0, 0x9a6a40, .7); scene.add(hemi);
const bolt = new THREE.PointLight(0xbcd0ff, 0, 0, 1.2); scene.add(bolt);

const O = new THREE.Object3D(), C = new THREE.Color();
function inst(geo, mat, list, shadow = true) {
  const m = new THREE.InstancedMesh(geo, mat, list.length); m.frustumCulled = false; m.castShadow = shadow; m.receiveShadow = shadow;
  list.forEach((o, i) => { O.position.set(...o.p); O.rotation.set(...(o.r || [0, 0, 0])); O.scale.set(...o.s); O.updateMatrix(); m.setMatrixAt(i, O.matrix); if (o.c) m.setColorAt(i, o.c); });
  scene.add(m); return m;
}
const box = new THREE.BoxGeometry(1, 1, 1);
const puff = toTex(256, (x, y) => { const dx = x / 128 - 1, dy = y / 128 - 1, r = Math.hypot(dx, dy), i = (y * 2) * N + x * 2; const a = clamp(1 - r); return [1, 1, 1, clamp(a * a * (3 - 2 * a) * (n1[i] * 3.4 - .85))]; });
function billboards(n, additive) {
  const g = new THREE.InstancedBufferGeometry(); const pl = new THREE.PlaneGeometry(1, 1); g.index = pl.index; g.setAttribute('position', pl.attributes.position); g.setAttribute('uv', pl.attributes.uv);
  const a = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4), c = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); g.setAttribute('ip', a); g.setAttribute('ic', c); g.instanceCount = n;
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: additive ? THREE.AdditiveBlending : THREE.NormalBlending, uniforms: { map: { value: puff }, fc: { value: scene.fog.color }, fd: { value: 0 } },
    vertexShader: `attribute vec4 ip,ic;varying vec2 v;varying vec4 c;varying float dz,ly;void main(){v=uv;c=ic;vec4 p=viewMatrix*vec4(ip.xyz,1.);float r=ip.x*3.1+ip.z*1.7;mat2 R=mat2(cos(r),sin(r),-sin(r),cos(r));vec2 q=R*position.xy;ly=q.y;p.xy+=q*ip.w;dz=-p.z;gl_Position=projectionMatrix*p;}`,
    fragmentShader: `uniform sampler2D map;uniform vec3 fc;uniform float fd;varying vec2 v;varying vec4 c;varying float dz,ly;void main(){float a=${additive ? 'smoothstep(.5,.0,length(v-.5))' : 'texture2D(map,v).a'}*c.a*smoothstep(.5,5.,dz);vec3 k=c.rgb*(1.+ly*${additive ? '0.' : '.75'});k=mix(k,fc,1.-exp(-dz*dz*fd*fd));gl_FragColor=vec4(k,a);}` }));
  m.frustumCulled = false; scene.add(m); m.a = a; m.c = c; m.n = n; return m;
}

export { noiseTex, toTex, normalOf, N, n1, n2, brickMap, brickN, sandMap, sandN, boxUV, std, stoneM, glazeM, goldM, woodM, clothM, glowM, sky, skyU, sun, hemi, bolt, inst, box, billboards };
export const setSun = (az, el, shadow = {}) => { sunDir.set(Math.sin(az), Math.tan(el), Math.cos(az)).normalize(); Object.assign(sun.shadow.camera, shadow); sun.shadow.camera.updateProjectionMatrix(); sun.position.copy(sunDir).multiplyScalar(90).add(sun.target.position); };

// bevelled block shared by every monument
export const block = (() => { const s = new THREE.Shape(), b = .03, a = .5 - b; s.moveTo(-a, -a); s.lineTo(a, -a); s.lineTo(a, a); s.lineTo(-a, a); const g = new THREE.ExtrudeGeometry(s, { depth: 1 - 2 * b, bevelSize: b, bevelThickness: b, bevelSegments: 1 }); g.translate(0, 0, -a); return g; })();
export const archGeo = (r = .27, top = .8, depth = 1) => { const s = new THREE.Shape(); s.moveTo(-.5, -.5); s.lineTo(-r, -.5); for (let i = 0; i <= 18; i++) { const a = Math.PI - i / 18 * Math.PI; s.lineTo(Math.cos(a) * r, -.5 + Math.sin(a) * top); } s.lineTo(.5, -.5); s.lineTo(.5, .5); s.lineTo(-.5, .5); const g = new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: false }); g.translate(0, 0, -depth); return g; };

// flying-block assembler: add() pieces, bake(), then update(t)
export class Builder {
  constructor(kinds) { this.k = kinds; this.p = Object.fromEntries(Object.keys(kinds).map(k => [k, []])); this.m = {}; }
  add(kind, p, s, t, o = {}) { const a = rr(0, TAU), d = rr(...(o.out || [3, 13]));
    this.p[kind].push({ p: new V3(...p), s: new V3(...s), q: new THREE.Quaternion().setFromEuler(new THREE.Euler(...(o.r || [0, 0, 0]))), c: o.c, t: t + rr(-.06, .06), d: rr(...(o.d || [.9, 1.6])),
      o: o.off ? new V3(...o.off) : new V3(Math.sin(a) * d, rr(2, 12), Math.cos(a) * d), ax: new V3(rr(-1, 1), rr(-1, 1), rr(-1, 1)).normalize(), an: o.off ? 0 : rr(1.5, 5) }); }
  bake() { for (const k in this.p) { const [g, m, sh = true] = this.k[k], im = new THREE.InstancedMesh(g, m, this.p[k].length); im.frustumCulled = false; im.castShadow = im.receiveShadow = sh; this.p[k].forEach((o, i) => o.c && im.setColorAt(i, o.c)); scene.add(im); this.m[k] = im; } return this; }
  get impacts() { return Object.values(this.p).flat().map(o => o.t).filter((_, i) => i % 7 === 0); }
  update(t) { const Z = Builder.Z, M = Builder.M, vp = Builder.a, vs = Builder.b, q = Builder.q;
    for (const k in this.p) { const im = this.m[k]; this.p[k].forEach((o, i) => { const x = (t - o.t + o.d) / o.d; if (x <= 0) return im.setMatrixAt(i, Z); if (x >= 1) { im.setMatrixAt(i, M.compose(o.p, o.q, o.s)); return; }
      const r = Math.pow(1 - x, 2.6); vp.copy(o.p).addScaledVector(o.o, r); vp.y += Math.sin(x * Math.PI) * (o.an ? 1 : 0); q.setFromAxisAngle(o.ax, o.an * r).multiply(o.q); vs.copy(o.s).multiplyScalar(clamp(x / .18)); im.setMatrixAt(i, M.compose(vp, q, vs)); }); im.instanceMatrix.needsUpdate = true; } }
}
Object.assign(Builder, { Z: new THREE.Matrix4().makeScale(0, 0, 0), M: new THREE.Matrix4(), a: new V3(), b: new V3(), q: new THREE.Quaternion() });

// keyframed camera: [t, px,py,pz, lx,ly,lz, fov], cubic hermite
export function camPath(K) { K = [[2 * K[0][0] - K[1][0], ...K[0].slice(1)], ...K, [2 * K.at(-1)[0] - K.at(-2)[0], ...K.at(-1).slice(1)]];
  return t => { let i = 1; while (i < K.length - 3 && t > K[i + 1][0]) i++; const [a, b, c, d] = [K[i - 1], K[i], K[i + 1], K[i + 2]], h = c[0] - b[0], x = clamp((t - b[0]) / h), x2 = x * x, x3 = x2 * x;
    const v = b.map((_, j) => (2 * x3 - 3 * x2 + 1) * b[j] + (x3 - 2 * x2 + x) * (c[j] - a[j]) / (c[0] - a[0]) * h + (3 * x2 - 2 * x3) * c[j] + (x3 - x2) * (d[j] - b[j]) / (d[0] - b[0]) * h);
    camera.position.set(v[1], v[2], v[3]); camera.fov = v[7]; camera.lookAt(v[4], v[5], v[6]); camera.updateProjectionMatrix(); camera.updateMatrixWorld(); }; }

// simple robed people: list of {pos(t) -> [x,y,z,heading], c, load}
export function crowd(list) {
  const robe = new THREE.LatheGeometry([[.2, 0], [.19, .1], [.13, .5], [.15, .72], [.17, .85], [.1, .98], [.05, 1.02]].map(p => new THREE.Vector2(...p)), 10);
  const head = mergeGeometries([new THREE.SphereGeometry(.095, 10, 8).translate(0, 1.13, 0)]), hair = mergeGeometries([new THREE.SphereGeometry(.112, 12, 9).scale(1, 1.02, .92).translate(0, 1.155, -.03), new THREE.CapsuleGeometry(.075, .07, 3, 10).scale(1.15, 1, .7).translate(0, 1.04, -.055)]), belt = mergeGeometries([new THREE.CylinderGeometry(.148, .144, .05, 12).translate(0, .6, 0), new THREE.CylinderGeometry(.203, .207, .045, 12).translate(0, .05, 0), new THREE.BoxGeometry(.05, .36, .02).rotateX(-.1).translate(.05, .42, .165)]);
  const arm = new THREE.CapsuleGeometry(.036, .4, 3, 6).translate(0, -.2, 0), n = list.length, mk = (g, c, k = 1) => { const m = new THREE.InstancedMesh(g, std({ color: c, roughness: .9 }), n * k); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; scene.add(m); return m; };
  const R = mk(robe, 0xffffff), B = mk(head, 0x7d5037), Hh = mk(hair, 0x17100c), S = mk(belt, 0xc08a34), A = mk(arm, 0x7d5037, 2); list.forEach((p, i) => R.setColorAt(i, p.c));
  const o = new THREE.Object3D(), c = new THREE.Object3D(); o.add(c);
  return t => { list.forEach((p, i) => { const [x, y, z, h] = p.pos(t), w = t * 7 + i * 1.9, s = p.s || 1.65; o.position.set(x, y + Math.abs(Math.sin(w)) * .035 * (p.still ? 0 : 1), z); o.rotation.set(0, h, p.still ? 0 : Math.sin(w) * .035); o.scale.setScalar(s); o.updateMatrix(); for (const m of [R, B, Hh, S]) m.setMatrixAt(i, o.matrix);
    for (const k of [0, 1]) { c.position.set(k ? .17 : -.17, .86, 0); c.rotation.set(p.still ? -.25 : Math.sin(w + k * Math.PI) * .5, 0, k ? .14 : -.14); c.updateMatrix(); A.setMatrixAt(i * 2 + k, new THREE.Matrix4().multiplyMatrices(o.matrix, c.matrix)); } }); for (const m of [R, B, Hh, A, S]) m.instanceMatrix.needsUpdate = true; };
}
export function palms(list) { const fr = []; for (let k = 0; k < 13; k++) { const g = new THREE.PlaneGeometry(.34, 1.8, 2, 6); g.translate(0, .9, 0); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const v = p.getY(i) / 1.8; p.setXYZ(i, p.getX(i) * (1 - v * v * .9), .55 * Math.sin(v * 2.6) - v * .5 - Math.abs(p.getX(i)) * .5, v * 1.6); } g.rotateY(k / 13 * TAU); fr.push(g); } const lg = mergeGeometries(fr); lg.computeVertexNormals();
  inst(new THREE.CylinderGeometry(.09, .15, 1, 8), woodM, list.map(([x, z, h, y = 0]) => ({ p: [x, y + h / 2, z], s: [1, h, 1] }))); inst(lg, std({ roughness: .8, side: THREE.DoubleSide }), list.map(([x, z, h, y = 0]) => ({ p: [x, y + h, z], r: [0, rr(0, 6), 0], s: [1.2, 1.2, 1.2].map(v => v * h / 4.5), c: new THREE.Color().setHSL(rr(.2, .27), .45, rr(.2, .3)) }))); }
export const sandC = (l = 0) => new THREE.Color().setHSL(rr(.06, .084), rr(.34, .46), rr(.5, .66) + l);

// canvas painting -> colour + relief maps
export function paintTex(w, h, paint, strength = 3) { const mk = () => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }; const a = mk(), b = mk(); paint(a.getContext('2d'), b.getContext('2d'));
  const d = b.getContext('2d').getImageData(0, 0, w, h).data, g = (x, y) => d[(clamp(y, 0, h - 1) * w + clamp(x, 0, w - 1)) * 4] / 255, o = new Uint8Array(w * h * 4), v = new V3();
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { v.set((g(x - 1, y) - g(x + 1, y)) * strength, (g(x, y + 1) - g(x, y - 1)) * strength, 1).normalize(); const i = ((h - 1 - y) * w + x) * 4; o[i] = v.x * 127 + 128; o[i + 1] = v.y * 127 + 128; o[i + 2] = v.z * 127 + 128; o[i + 3] = 255; }
  const n = new THREE.DataTexture(o, w, h), m = new THREE.CanvasTexture(a); m.colorSpace = THREE.SRGBColorSpace; n.needsUpdate = true; for (const t of [m, n]) { t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = 8; } return { map: m, normalMap: n }; }

// ---------- post + chapter card ----------
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const comp = new EffectComposer(renderer, rt); comp.addPass(new RenderPass(scene, camera));
export const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .3, .6, 1.0); comp.addPass(bloom); comp.addPass(new OutputPass());
const grade = new ShaderPass({ uniforms: { tDiffuse: { value: null }, t: { value: 0 }, fl: { value: 0 } }, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader: `uniform sampler2D tDiffuse;uniform float t,fl;varying vec2 v;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*7.)*43758.5453);}
  void main(){vec3 c=texture2D(tDiffuse,v).rgb;float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.1);c=mix(c,c*c*(3.-2.*c),.35);c+=vec3(-.012,.002,.022)*(1.-l);
  vec2 d=v-.5;c*=1.-dot(d,d)*.75;c+=vec3(.7,.8,1.)*fl*.16;c+=(h(floor(gl_FragCoord.xy)*.0131)-.5)*.03;gl_FragColor=vec4(c,1.);}` }); comp.addPass(grade);


const fin = document.createElement('canvas'); fin.width = W; fin.height = H; document.body.appendChild(fin); const X = fin.getContext('2d');
export function finish(t, { title, sub, t0 = .5, t1 = 4.5, flash = 0, fade = 0 } = {}) {
  grade.uniforms.t.value = t % 3; grade.uniforms.fl.value = flash; comp.render(); X.globalAlpha = 1; X.drawImage(renderer.domElement, 0, 0); const k = W / 1080;
  const a = smooth(t0, t0 + .6, t) * (1 - smooth(t1 - .5, t1, t));
  if (title && a > 0 && !q.has('clean')) { const y = H * .7; const g = X.createLinearGradient(0, y - 260 * k, 0, y + 260 * k); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.5, 'rgba(8,5,3,.55)'); g.addColorStop(1, 'rgba(0,0,0,0)'); X.globalAlpha = a; X.fillStyle = g; X.fillRect(0, y - 260 * k, W, 520 * k); X.textAlign = 'center'; X.shadowColor = 'rgba(0,0,0,.8)'; X.shadowBlur = 18 * k;
    let fs = 118; X.letterSpacing = 8 * k + 'px'; do X.font = `700 ${fs * k}px Cinzel`; while (X.measureText(title).width > W * .86 && --fs); X.fillStyle = '#f2c36b'; X.fillText(title, W / 2, y + 10 * k); X.letterSpacing = 5 * k + 'px'; X.font = `600 ${50 * k}px Cormorant Garamond`; X.fillStyle = '#fff4e0'; X.fillText(sub, W / 2, y + 90 * k); X.shadowBlur = 0; }
  if (fade > 0) { X.globalAlpha = fade; X.fillStyle = '#000'; X.fillRect(0, 0, W, H); }
  return fin.toDataURL('image/jpeg', .96);
}
