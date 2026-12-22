// Tower of Babel, built block by block. Everything is a pure function of time t (seconds): window.renderAt(t)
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

const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
renderer.setSize(W, H); document.body.appendChild(renderer.domElement);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.localClippingEnabled = true;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(50, W / H, 0.3, 900);
const sunDir = new V3(Math.sin(.7), 0.42, Math.cos(.7)).normalize();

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

// ---------- ground, river, mountains, city ----------
const riverX = z => 40 + Math.sin(z * .03) * 13 + Math.sin(z * .011 + 1) * 16;
{
  const g = new THREE.PlaneGeometry(900, 900, 220, 220); g.rotateX(-Math.PI / 2); const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i), r = Math.hypot(x, z);
    let y = (Math.sin(x * .05) * Math.cos(z * .043) + Math.sin(x * .021 + z * .03)) * smooth(28, 110, r) * 1.6;
    const dr = Math.abs(x - riverX(z)); y = lerp(-2.2, y, smooth(6, 13, dr)); p.setY(i, y);
  }
  g.computeVertexNormals(); sandMap.repeat.set(70, 70); sandN.repeat.set(70, 70);
  const m = new THREE.Mesh(g, std({ map: sandMap, normalMap: sandN, color: 0xd0a06a, roughness: 1 })); m.receiveShadow = true; scene.add(m);
  const wn = sandN.clone(); wn.repeat.set(60, 60); wn.needsUpdate = true;
  const w = new THREE.Mesh(new THREE.PlaneGeometry(900, 900).rotateX(-Math.PI / 2), std({ color: 0x1f4450, roughness: .12, metalness: .55, normalMap: wn, normalScale: new THREE.Vector2(.18, .18) })); w.position.y = -.75; scene.add(w);
}
const O = new THREE.Object3D(), C = new THREE.Color();
function inst(geo, mat, list, shadow = true) {
  const m = new THREE.InstancedMesh(geo, mat, list.length); m.frustumCulled = false; m.castShadow = shadow; m.receiveShadow = shadow;
  list.forEach((o, i) => { O.position.set(...o.p); O.rotation.set(...(o.r || [0, 0, 0])); O.scale.set(...o.s); O.updateMatrix(); m.setMatrixAt(i, O.matrix); if (o.c) m.setColorAt(i, o.c); });
  scene.add(m); return m;
}
const box = new THREE.BoxGeometry(1, 1, 1);
const mud = () => new THREE.Color().setHSL(rr(.065, .095), rr(.32, .5), rr(.5, .68));
{
  const L = [], dark = [], trunks = [], leaves = [], glow = [];
  for (let i = 0; i < 2100; i++) {
    const a = rr(0, TAU), r = 25 + Math.pow(rnd(), 1.5) * 95, x = Math.sin(a) * r, z = Math.cos(a) * r;
    if (Math.abs(x - riverX(z)) < 12) continue;
    const near = r < 34, w = rr(1.1, 2.6) * (near ? .72 : 1), d = rr(1.1, 2.6) * (near ? .72 : 1), h = rr(.8, 2.4) * (near ? .7 : 1), ry = a + rr(-.12, .12), c = mud();
    L.push({ p: [x, h / 2 - .3, z], r: [0, ry, 0], s: [w, h + .6, d], c });
    if (rnd() < .5) L.push({ p: [x + rr(-.2, .2), h + .3, z + rr(-.2, .2)], r: [0, ry, 0], s: [w * .5, .8, d * .55], c });
    L.push({ p: [x, h + .05, z], r: [0, ry, 0], s: [w + .12, .12, d + .12], c });
    for (const sg of [-1, 1]) { const o = d / 2 + .015, X = x + Math.sin(ry) * o * sg, Z = z + Math.cos(ry) * o * sg; (rnd() < .35 ? glow : dark).push({ p: [X, h * .45, Z], r: [0, ry, 0], s: [.26, .5, .03], c: new THREE.Color(1.3, .42, .08) }); }
  }
  inst(box, boxUV(std({ map: brickMap, normalMap: brickN, roughness: .95 }), 1.3), L); inst(box, std({ color: 0x2a1a10 }), dark, false); inst(box, glowM, glow, false);
  for (let i = 0; i < 420; i++) {
    let x, z; if (i < 260) { z = rr(-120, 120); x = riverX(z) + (rnd() < .5 ? -1 : 1) * rr(12, 16); } else { const a = rr(0, TAU), r = rr(28, 75); x = Math.sin(a) * r; z = Math.cos(a) * r; if (Math.abs(x - riverX(z)) < 11) continue; }
    const h = rr(2, 3.8); trunks.push({ p: [x, h / 2 - .2, z], r: [rr(-.08, .08), 0, rr(-.08, .08)], s: [1, h, 1] });
    leaves.push({ p: [x, h - .2, z], r: [0, rr(0, 6), 0], s: [1, 1, 1].map(() => rr(.85, 1.2)), c: new THREE.Color().setHSL(rr(.2, .27), .45, rr(.2, .32)) });
  }
  const fr = []; for (let k = 0; k < 11; k++) { const g = new THREE.PlaneGeometry(.3, 1.7, 2, 5); g.translate(0, .85, 0); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const v = p.getY(i) / 1.7; p.setXYZ(i, p.getX(i) * (1 - v * v * .9), .5 * Math.sin(v * 2.6) * 1.1 - v * .5 - Math.abs(p.getX(i)) * .4, v * 1.5); } g.rotateY(k / 11 * TAU + (k % 2) * .1); fr.push(g); }
  const lg = mergeGeometries(fr); lg.computeVertexNormals();
  inst(new THREE.CylinderGeometry(.07, .12, 1, 6), woodM, trunks); inst(lg, std({ roughness: .8, side: THREE.DoubleSide }), leaves);
  // distant ridges: a displaced ring, not cones
  const g = new THREE.RingGeometry(190, 470, 260, 26); g.rotateX(-Math.PI / 2); const p = g.attributes.position, nz = (x, y) => n1[((y % N + N) % N | 0) * N + ((x % N + N) % N | 0)];
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), r = Math.hypot(x, z), k = 1 - Math.abs(nz(x * .55 + 900, z * .55 + 900) - .5) * 5; p.setY(i, -6 + smooth(200, 330, r) * (12 + 46 * Math.max(0, k) * nz(x * .2 + 99, z * .2) * 1.4)); }
  g.computeVertexNormals(); scene.add(new THREE.Mesh(g, std({ color: 0x8a5d44, roughness: 1 })));
}

// ---------- the tower: modules laid along one continuous spiral ----------
const TURNS = 8.4, T0 = -3.45, T1 = 6.9;
const RAD = u => 10.6 - 7.9 * Math.pow(u, .92);
const PITCH = u => lerp(4.3, 2.7, u);
const mods = []; { let a = 0, y = 0; while (a < TURNS * TAU) { const u = a / (TURNS * TAU), R = RAD(u), w = lerp(1.95, 1.15, u), da = w / R; mods.push({ a: a + da / 2, u, R, w: w * 1.02, y, h: PITCH(u) }); y += PITCH(u) * da / TAU; a += da; } mods.top = y; }
const M = mods.length, TOPY = mods.top + PITCH(1) * .55;
mods.forEach((m, i) => m.t = lerp(T0, T1, Math.pow(i / (M - 1), .86)) + (i < M - 8 ? rr(-.1, .4) : 0));
const P = { stone: [], arch: [], glaze: [], glow: [], gold: [], cloth: [], wood: [], flame: [] };
const Yq = new THREE.Quaternion(), UP = new V3(0, 1, 0);
function piece(kind, m, x, y, z, sx, sy, sz, c, ord) {
  const s = Math.sin(m.a), k = Math.cos(m.a), z0 = m.R + z;
  const out = rr(3, 13), tang = rr(-13, 13), up = rr(2, 13) + (rnd() < .2 ? -3 : 0);
  P[kind].push({
    p: new V3(s * z0 + k * x, m.y + y, k * z0 - s * x), s: new V3(sx, sy, sz), q: new THREE.Quaternion().setFromAxisAngle(UP, m.a), c,
    o: new V3(s * out + k * tang, up, k * out - s * tang), ax: new V3(rr(-1, 1), rr(-1, 1), rr(-1, 1)).normalize(), an: rr(1.5, 5), t: m.t + ord * .42 + rr(-.05, .05), d: rr(.9, 1.7)
  });
}
const sand = (u, l = 0) => new THREE.Color().setHSL(rr(.06, .084), rr(.34, .46), rr(.5, .68) + l);
mods.forEach((m, i) => {
  const { w, h, u } = m, k = w / 1.95, D = 1.5, hw = w / 2;
  // stone courses
  for (const s of [-1, 1]) piece('stone', m, s * hw / 2, h * .02, -D / 2 + .16, hw * .98, h * .3, D, sand(u, -.05), 0);
  const pier = w * .23, ow = w - 2 * pier;
  for (let r = 0; r < 3; r++) for (const s of [-1, 1]) piece('stone', m, s * (hw - pier / 2), h * (.17 + .105 * (r + .5)), -D / 2, pier, h * .103, D, sand(u), .15 + r * .13);
  piece('arch', m, 0, h * .605, 0, w, h * .245, D * .9, sand(u, .02), .55);
  for (const s of [-1, 0, 1]) piece('stone', m, s * w / 3, h * .77, -D / 2, w * .325, h * .1, D, sand(u), .68);
  const blue = Math.floor(m.a / TAU) % 2 === 0;
  piece('glaze', m, 0, h * .845, -D / 2 + .04, w, h * .06, D, new THREE.Color(...(blue ? [.03, .16, .5] : [.02, .3, .36])), .78);
  if (i % 2) piece('gold', m, 0, h * .845, .06, .17 * k, .17 * k, .06, null, .85);
  // ramp slab: runs under the next turn so the interior is always closed
  piece('stone', m, 0, h * .915, -1.55 + .32, w * 1.03, h * .075, 3.1, sand(u, .06), .85);
  for (const s of [-1, 1]) piece('stone', m, s * w * .25, h * 1.02, .16, w * .28, h * .13, .26 * k, sand(u, .04), 1);
  // plinth: the first turn climbs off the ground, so wall it down to the sand
  if (m.y > .1 && m.a < TAU * 1.02) { const n = Math.ceil(m.y / 1.05), bh = m.y / n; for (let r = 0; r < n; r++) for (const s of [-1, 1]) piece('stone', m, s * hw / 2, -m.y + (r + .5) * bh - h * .1, -D / 2 + .16 + (n - r) * .05, hw * .98, bh * .98, D, sand(u, -.04), -.6 + r * .1); }
  // buttress
  piece('stone', m, hw, h * .38, .12, .3 * k, h * .8, .4, sand(u, .03), .5);
  piece('glow', m, 0, h * .42, -D * .85, ow * 1.05, h * .56, .08, new THREE.Color(1.5, .42, .07).multiplyScalar(rr(.1, 1)), .3);
  if (i % 7 === 3) { piece('cloth', m, hw, h * .5, .36, .5 * k, h * .62, .03, null, 1.1); piece('gold', m, hw, h * .82, .38, .62 * k, .07, .07, null, 1.05); }
  if (i % 3 === 0) { piece('wood', m, -hw, h * 1.13, .16, .07, h * .2, .07, null, 1.05); piece('flame', m, -hw, h * 1.27, .16, .15, .26, .15, new THREE.Color(5, 1.9, .45), 1.2); }
});
// summit shrine
{
  const f = { a: 0, R: 0, y: TOPY - .4, u: 1, t: T1 - .1 };
  const ring = (n, R, y, sx, sy, sz, kind, c, o) => { for (let i = 0; i < n; i++) piece(kind, { ...f, a: i / n * TAU, R }, 0, y, 0, sx, sy, sz, c && c(), o); };
  ring(10, 1.45, .2, 1.25, .9, 1.9, 'stone', () => sand(1, .04), 0);
  ring(8, 1.25, 1.55, .32, 1.9, .32, 'glaze', () => new THREE.Color(.03, .16, .5), .5);
  ring(8, .75, 2.65, 1.2, .35, 1.5, 'stone', () => sand(1, .07), .8);
  ring(6, .45, 3.05, .72, .45, .85, 'gold', null, 1.05);
  ring(1, 0, 3.75, .32, 1.1, .32, 'gold', null, 1.25);
  piece('flame', f, 0, 1.4, 0, .8, 1.1, .8, new THREE.Color(5, 2, .5), .6);
}
const archG = (() => {
  const s = new THREE.Shape(); s.moveTo(-.5, -.5); s.lineTo(-.27, -.5); for (let i = 0; i <= 14; i++) { const a = Math.PI - i / 14 * Math.PI; s.lineTo(Math.cos(a) * .27, -.5 + Math.sin(a) * .8); }
  s.lineTo(.5, -.5); s.lineTo(.5, .5); s.lineTo(-.5, .5); const g = new THREE.ExtrudeGeometry(s, { depth: 1, bevelEnabled: false }); g.translate(0, 0, -1); return g;
})();
const flameG = new THREE.SphereGeometry(.5, 8, 8); { const p = flameG.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i) + .5; p.setX(i, p.getX(i) * (1.15 - y * .95)); p.setZ(i, p.getZ(i) * (1.15 - y * .95)); } }
const bevel = (() => { const s = new THREE.Shape(), b = .035, a = .5 - b; s.moveTo(-a, -a); s.lineTo(a, -a); s.lineTo(a, a); s.lineTo(-a, a); const g = new THREE.ExtrudeGeometry(s, { depth: 1 - 2 * b, bevelSize: b, bevelThickness: b, bevelSegments: 1 }); g.translate(0, 0, -a); return g; })();
const glowG = box.clone(), glowV = new THREE.MeshBasicMaterial({ vertexColors: true }); { const p = glowG.attributes.position, c = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) c.fill(p.getY(i) > 0 ? .04 : 1, i * 3, i * 3 + 3); glowG.setAttribute('color', new THREE.BufferAttribute(c, 3)); }
const GM = { stone: [bevel, stoneM], arch: [archG, stoneM], glaze: [box, glazeM], glow: [glowG, glowV], gold: [box, goldM], cloth: [box, clothM], wood: [box, woodM], flame: [flameG, glowM] };
const TM = {};
for (const k in P) { const [g, m] = GM[k], im = new THREE.InstancedMesh(g, m, P[k].length); im.frustumCulled = false; im.castShadow = im.receiveShadow = !['glow', 'flame'].includes(k); P[k].forEach((o, i) => o.c && im.setColorAt(i, o.c)); scene.add(im); TM[k] = im; }
// solid core, revealed as the walls climb
const clip = new THREE.Plane(new V3(0, -1, 0), 0);
{ const pts = []; for (let i = 0; i < M; i += 6) pts.push(new THREE.Vector2(Math.max(.3, mods[i].R - 2.0), mods[i].y)); const c = new THREE.Mesh(new THREE.LatheGeometry(pts, 48), boxUV(std({ map: brickMap, normalMap: brickN, color: 0x8a5a38, roughness: 1, side: THREE.DoubleSide, clippingPlanes: [clip], clipShadows: true }), .4)); c.castShadow = c.receiveShadow = true; scene.add(c); }
const cap = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, .1, 40), std({ map: sandMap, color: 0x9a6c44, roughness: 1 })); cap.receiveShadow = true; scene.add(cap);

// workers climbing the ramp
const wk = Array.from({ length: 230 }, () => ({ m: rnd() * (M - 3), v: rr(1.1, 2) * (rnd() < .85 ? 1 : -1), z: rr(-.75, -.25), ph: rr(0, 6), c: new THREE.Color().setHSL(rr(.02, .12), rr(.2, .7), rr(.3, .75)) }));
const bodyG = new THREE.CapsuleGeometry(.12, .3, 3, 8).translate(0, .28, 0), headG = new THREE.SphereGeometry(.09, 8, 6).translate(0, .64, 0);
const bodies = new THREE.InstancedMesh(bodyG, std({ roughness: .9 }), wk.length), heads = new THREE.InstancedMesh(headG, std({ color: 0x7a4a2c }), wk.length), loads = new THREE.InstancedMesh(box, stoneM, wk.length);
wk.forEach((w, i) => { bodies.setColorAt(i, w.c); loads.setColorAt(i, sand(0)); });
for (const m of [bodies, heads, loads]) { m.frustumCulled = false; m.castShadow = true; scene.add(m); }

// ---------- soft billboards: dust, clouds, embers ----------
const puff = toTex(256, (x, y) => { const dx = x / 128 - 1, dy = y / 128 - 1, r = Math.hypot(dx, dy), i = (y * 2) * N + x * 2; const a = clamp(1 - r); return [1, 1, 1, clamp(a * a * (3 - 2 * a) * (n1[i] * 3.4 - .85))]; });
function billboards(n, additive) {
  const g = new THREE.InstancedBufferGeometry(); const pl = new THREE.PlaneGeometry(1, 1); g.index = pl.index; g.setAttribute('position', pl.attributes.position); g.setAttribute('uv', pl.attributes.uv);
  const a = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4), c = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); g.setAttribute('ip', a); g.setAttribute('ic', c); g.instanceCount = n;
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: additive ? THREE.AdditiveBlending : THREE.NormalBlending, uniforms: { map: { value: puff }, fc: { value: scene.fog.color }, fd: { value: 0 } },
    vertexShader: `attribute vec4 ip,ic;varying vec2 v;varying vec4 c;varying float dz,ly;void main(){v=uv;c=ic;vec4 p=viewMatrix*vec4(ip.xyz,1.);float r=ip.x*3.1+ip.z*1.7;mat2 R=mat2(cos(r),sin(r),-sin(r),cos(r));vec2 q=R*position.xy;ly=q.y;p.xy+=q*ip.w;dz=-p.z;gl_Position=projectionMatrix*p;}`,
    fragmentShader: `uniform sampler2D map;uniform vec3 fc;uniform float fd;varying vec2 v;varying vec4 c;varying float dz,ly;void main(){float a=${additive ? 'smoothstep(.5,.0,length(v-.5))' : 'texture2D(map,v).a'}*c.a*smoothstep(.5,5.,dz);vec3 k=c.rgb*(1.+ly*${additive ? '0.' : '.75'});k=mix(k,fc,1.-exp(-dz*dz*fd*fd));gl_FragColor=vec4(k,a);}` }));
  m.frustumCulled = false; scene.add(m); m.a = a; m.c = c; m.n = n; return m;
}
const dust = billboards(M * 2), emb = billboards(500, true), cl = billboards(992);
dust.renderOrder = 3; emb.renderOrder = 4; cl.renderOrder = 2;
const dd = Array.from({ length: M * 2 }, (_, i) => ({ m: mods[i >> 1], r: rr(.8, 1.8), dx: rr(-1, 1), s: rr(1.6, 3.4), up: rr(.2, 1) }));
const ee = Array.from({ length: 500 }, () => ({ m: mods[rnd() * M | 0], ph: rr(0, 3), l: rr(1.4, 3), a: rr(0, 6), o: rr(.2, 2.6) }));
const cc = []; for (let i = 0; i < 62; i++) { const a = rr(0, TAU), r = i < 16 ? rr(9, 15) : rr(17, 85), y = i < 16 ? rr(18.5, 21.5) : rr(17, 27), S = i < 16 ? .62 : rr(1, 2); for (let j = 0; j < 16; j++) cc.push({ a: a + rr(-4, 4) * S / r, r: r + rr(-2, 2) * S, y: y + rr(-.7, 1) * S, s: rr(3.5, 7) * S, b: rr(.85, 1.1) }); }

// ---------- lightning + title ----------
const boltM = new THREE.MeshBasicMaterial({ color: new THREE.Color(7, 9, 16), transparent: true });
function mkBolt(from, to, w, depth = 0) {
  const pts = [], n = 22; for (let i = 0; i <= n; i++) { const p = from.clone().lerp(to, i / n), k = Math.sin(i / n * Math.PI) * from.distanceTo(to) * .055; p.x += rr(-k, k); p.z += rr(-k, k); p.y += rr(-k, k) * .4; pts.push(p); }
  const g = [new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'catmullrom', .05), 90, w, 5)];
  if (depth < 2) for (let i = 0; i < 4; i++) { const s = pts[3 + (rnd() * 14 | 0)]; g.push(...mkBolt(s, s.clone().add(new V3(rr(-9, 9), rr(-11, -3), rr(-9, 9))), w * .45, depth + 1)); }
  return g;
}
const tip = new V3(0, TOPY + 4, 0);
const bolts = [[8.0, 0], [8.62, 1]].map(([t, i]) => { const m = new THREE.Mesh(mergeGeometries(mkBolt(new V3(i ? 16 : -10, 66, i ? -12 : 8), tip, .13)), boltM.clone()); m.t = t; m.visible = false; scene.add(m); return m; });
const flashAt = t => { let f = 0; for (const [t0, k] of [[8.0, 1], [8.13, .7], [8.62, 1], [8.78, .6]]) if (t >= t0) f = Math.max(f, k * Math.exp(-(t - t0) * 9)); return f; };
let title; const font = await new FontLoader().loadAsync('node_modules/three/examples/fonts/gentilis_bold.typeface.json');
{ title = new THREE.Group(); let x = 0; const L = [...'BABEL'].map(ch => { const g = new TextGeometry(ch, { font, size: 6.2, depth: 1, curveSegments: 10, bevelEnabled: true, bevelSize: .12, bevelThickness: .15, bevelSegments: 3 }); g.computeBoundingBox(); const m = new THREE.Mesh(g, std({ color: 0xffc061, metalness: .9, roughness: .3, envMap: scene.environment, envMapIntensity: 1.5, emissive: 0xff7a1e, emissiveIntensity: .55, fog: false })); m.position.x = x - g.boundingBox.min.x; x += g.boundingBox.max.x - g.boundingBox.min.x + .8; title.add(m); return m; }); L.forEach(m => m.position.x -= (x - .8) / 2); title.w = x - .8; scene.add(title); }

// ---------- camera ----------
//        t   ang   dist  y    lookY fov
const K = [[-1, -.6, 20, 1.6, 8, 64], [0, -.3, 20.5, 2.2, 9.5, 64], [2.2, .25, 22.5, 9, 13.5, 60], [4.4, .85, 26, 19, 20, 57], [6.3, 1.4, 34, 28, 22.5, 52], [8, 1.85, 58, 23, 18.8, 48], [10, 2.12, 66, 19, 19.5, 47], [11, 2.2, 68, 18, 19.7, 47]];
function cam(t) { let i = 1; while (i < K.length - 3 && t > K[i + 1][0]) i++; const [a, b, c, d] = [K[i - 1], K[i], K[i + 1], K[i + 2] || K[i + 1]], h = c[0] - b[0], x = clamp((t - b[0]) / h); return b.map((_, j) => { const m0 = (c[j] - a[j]) / (c[0] - a[0]) * h, m1 = (d[j] - b[j]) / ((d[0] - b[0]) || 1) * h, x2 = x * x, x3 = x2 * x; return (2 * x3 - 3 * x2 + 1) * b[j] + (x3 - 2 * x2 + x) * m0 + (-2 * x3 + 3 * x2) * c[j] + (x3 - x2) * m1; }); }

// ---------- post ----------
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const comp = new EffectComposer(renderer, rt); comp.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .38, .6, 1.0); comp.addPass(bloom); comp.addPass(new OutputPass());
const grade = new ShaderPass({ uniforms: { tDiffuse: { value: null }, t: { value: 0 }, fl: { value: 0 } }, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader: `uniform sampler2D tDiffuse;uniform float t,fl;varying vec2 v;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*7.)*43758.5453);}
  void main(){vec3 c=texture2D(tDiffuse,v).rgb;float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.1);c=mix(c,c*c*(3.-2.*c),.35);c+=vec3(-.012,.002,.022)*(1.-l);
  vec2 d=v-.5;c*=1.-dot(d,d)*.75;c+=vec3(.7,.8,1.)*fl*.16;c+=(h(floor(gl_FragCoord.xy)*.0131)-.5)*.03;gl_FragColor=vec4(c,1.);}` }); comp.addPass(grade);

const q1 = new THREE.Quaternion(), mat = new THREE.Matrix4(), vp = new V3(), vs = new V3(), ZERO = new THREE.Matrix4().makeScale(0, 0, 0);
const golden = new THREE.Color(0xd99a68), stormC = new THREE.Color(0x3a2b2c);
window.TOWER = { impacts: mods.map(m => m.t + .4), top: TOPY, pieces: Object.values(P).reduce((a, b) => a + b.length, 0) };
window.renderAt = t => {
  for (const k in P) {
    const im = TM[k];
    P[k].forEach((o, i) => {
      const x = (t - (o.t - o.d)) / o.d; if (x <= 0) return im.setMatrixAt(i, ZERO);
      if (x >= 1) { vs.copy(o.s); if (k === 'flame') { vs.y *= 1 + .3 * Math.sin(t * 17 + i * 2.1); vs.x *= 1 + .15 * Math.sin(t * 23 + i); } if (k === 'glow') vs.multiplyScalar(1); return im.setMatrixAt(i, mat.compose(o.p, o.q, vs)); }
      const e = 1 - Math.pow(1 - x, 2.6), r = 1 - e, g = clamp(x / .18);
      vp.copy(o.p).addScaledVector(o.o, r); vp.y += Math.sin(x * Math.PI) * 1.2;
      q1.setFromAxisAngle(o.ax, o.an * r).multiply(o.q); vs.copy(o.s).multiplyScalar(g); im.setMatrixAt(i, mat.compose(vp, q1, vs));
    }); im.instanceMatrix.needsUpdate = true;
  }
  let f = 0; while (f < M - 1 && mods[f].t + .3 < t) f++;
  const fm = mods[Math.max(0, f - 1)], cy = f >= M - 1 ? TOPY : Math.max(.1, fm.y - fm.h * .55);
  clip.constant = cy; cap.position.y = cy; cap.scale.set(Math.max(.4, fm.R - 1.9), 1, Math.max(.4, fm.R - 1.9));
  wk.forEach((w, i) => {
    let p = w.m + w.v * t; const j = Math.floor(p), fr = p - j, a = mods[j], b = mods[j + 1];
    if (!a || !b || b.t + 1.1 > t) { bodies.setMatrixAt(i, ZERO); heads.setMatrixAt(i, ZERO); loads.setMatrixAt(i, ZERO); return; }
    const A = lerp(a.a, b.a, fr), R = lerp(a.R, b.R, fr) + w.z * .8, y = a.y + a.h * .952 + Math.abs(Math.sin(t * 9 + w.ph)) * .05;
    O.position.set(Math.sin(A) * R, y, Math.cos(A) * R); O.rotation.set(0, A + (w.v > 0 ? Math.PI / 2 : -Math.PI / 2), Math.sin(t * 9 + w.ph) * .06); O.scale.setScalar(1.1); O.updateMatrix(); bodies.setMatrixAt(i, O.matrix); heads.setMatrixAt(i, O.matrix);
    if (i % 2) { O.position.y += .9; O.scale.set(.36, .2, .24); O.updateMatrix(); loads.setMatrixAt(i, O.matrix); } else loads.setMatrixAt(i, ZERO);
  });
  for (const m of [bodies, heads, loads]) m.instanceMatrix.needsUpdate = true;

  const st = smooth(6.9, 7.95, t), fl = flashAt(t); skyU.storm.value = st; skyU.flash.value = fl; skyU.tm.value = t;
  scene.fog.color.copy(golden).lerp(stormC, st).lerp(C.set(0x8fa4d8), fl * .4);
  sun.intensity = lerp(4.7, 1.5, st); sun.color.set(0xffc58a).lerp(C.set(0xff8a4a), st); hemi.intensity = lerp(.7, .35, st); scene.environmentIntensity = lerp(.42, .2, st);
  bolt.intensity = fl * 900; bolt.position.copy(tip).add(vp.set(0, 3, 0)); bolts.forEach(b => { const x = t - b.t; b.visible = x >= 0 && x < .34; b.material.opacity = x < .05 || (x > .1 && x < .2) ? 1 : .35; });

  dd.forEach((d, i) => { const x = (t - d.m.t - .35) / 1.5, on = x > 0 && x < 1; const R = d.m.R + .4 + x * d.r * 1.6, A = d.m.a + d.dx * .08; dust.a.setXYZW(i, Math.sin(A) * R, d.m.y + .3 + x * d.up, Math.cos(A) * R, on ? d.s * (.4 + x) : 0); dust.c.setXYZW(i, .95, .7, .47, on ? .34 * (1 - x) * clamp(x * 8) : 0); });
  ee.forEach((e, i) => { const x = ((t + e.ph) / e.l) % 1, on = e.m.t + 1.6 < t; const A = e.m.a + Math.sin(x * 5 + e.a) * .06, R = e.m.R + .3 + x * e.o; emb.a.setXYZW(i, Math.sin(A) * R, e.m.y + e.m.h + x * 3.5, Math.cos(A) * R, on ? .1 : 0); emb.c.setXYZW(i, 6, 2.2, .5, on ? (1 - x) : 0); });
  const cv = smooth(1.5, 5, t);
  // clouds are sorted back to front for correct blending
  const c = cam(t); camera.fov = c[5]; const sh = (t < 7.2 ? .035 : 0) + fl * .28;
  camera.position.set(Math.sin(c[1]) * c[2] + Math.sin(t * 31) * sh, c[3] + Math.sin(t * 37 + 1) * sh, Math.cos(c[1]) * c[2] + Math.sin(t * 29 + 2) * sh);
  camera.lookAt(0, c[4], 0); camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  const cs = cc.map(o => { const A = o.a + t * .012 * 20 / o.r; return { o, x: Math.sin(A) * o.r, z: Math.cos(A) * o.r }; }); cs.forEach(s => s.d = (s.x - camera.position.x) ** 2 + (s.o.y - camera.position.y) ** 2 + (s.z - camera.position.z) ** 2); cs.sort((a, b) => b.d - a.d);
  cs.forEach((s, i) => { const b = s.o.b * (1 - st * .8), dl = Math.sqrt(s.d), near = smooth(14, 30, dl) * lerp(1, smooth(c[2] - 17, c[2] - 7, dl), smooth(5.5, 6.4, t)); cl.a.setXYZW(i, s.x, s.o.y, s.z, s.o.s); cl.c.setXYZW(i, 1.12 * b + fl * .55, .8 * b + fl * .65, (.62 + st * .15) * b + fl * .95, .34 * cv * near); });
  cl.material.uniforms.fd.value = .004;
  for (const m of [dust, emb, cl]) { m.a.needsUpdate = m.c.needsUpdate = true; }

  // title stands behind the summit, always facing the lens
  const tt = t - 8.05; title.visible = tt > 0;
  if (title.visible) { const dir = vp.set(-camera.position.x, 0, -camera.position.z).normalize(); title.position.set(dir.x * 6, TOPY + 7.2, dir.z * 6); title.rotation.y = Math.atan2(-dir.x, -dir.z); const vis = 2 * (c[2] + 6) * Math.tan(c[5] * Math.PI / 360) * W / H; title.scale.setScalar(vis * .8 / title.w * (1 + .5 * Math.exp(-tt * 9))); title.children.forEach(m => m.material.emissiveIntensity = .12 + 2.2 * Math.exp(-tt * 4) + fl * .5); }
  grade.uniforms.t.value = t % 3; grade.uniforms.fl.value = fl;
  comp.render(); return renderer.domElement.toDataURL('image/jpeg', .96);
};
window.ready = true;
