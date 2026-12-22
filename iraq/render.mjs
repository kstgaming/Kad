// node render.mjs <scene> [fps] [workers] | node render.mjs <scene> still <width> t1,t2,...
import http from 'http'; import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
const root = path.dirname(new URL(import.meta.url).pathname), ty = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(root, path.normalize(new URL(q.url, 'http://x').pathname)); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': ty[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
const port = srv.address().port, name = process.argv[2], A = process.argv.slice(3), still = A[0] === 'still';
const bs = [], launch = async () => { const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); bs.push(b); return b; };
const open = async w => { const p = await (await launch()).newPage(); // one browser per worker: pages of one browser share a single GPU process
  p.on('console', m => m.type() !== 'log' && !/GPU stall/.test(m.text()) && console.log(m.text().slice(0, 600))); p.on('pageerror', e => { console.log('ERR', e.message, e.stack?.slice(0, 400)); process.exit(1); }); await p.goto(`http://localhost:${port}/index.html?s=${name}&w=${w}`); await p.waitForFunction('window.ready', null, { timeout: 120000 }); p.setDefaultTimeout(0); return p; };
const save = (d, f) => fs.writeFileSync(f, Buffer.from(d.split(',')[1], 'base64'));
if (still) { const p = await open(+A[1]); console.log(await p.evaluate('JSON.stringify({dur:S.dur,impacts:S.impacts.length})')); for (const t of A[2].split(',')) { const s = Date.now(); save(await p.evaluate(`renderAt(${t})`), `${root}/preview_${name}_${t}.jpg`); console.log(t, Date.now() - s, 'ms'); } }
else {
  const fps = +(A[0] || 30), meta = await (await open(270)).evaluate('({dur:S.dur,impacts:S.impacts})'), n = Math.round(fps * meta.dur), dir = root + '/frames/' + name; fs.mkdirSync(dir, { recursive: true }); let i = 0;
  await Promise.all(Array.from({ length: +(A[1] || 4) }, async () => { const p = await open('1080&clean=1'); for (let k; (k = i++) < n;) { const f = `${dir}/${String(k).padStart(4, '0')}.jpg`; if (fs.existsSync(f)) continue; save(await p.evaluate(`renderAt(${k / fps})`), f + '.tmp'); fs.renameSync(f + '.tmp', f); if (k % 30 === 0) console.log(k, '/', n); } }));
  fs.writeFileSync(`${root}/scenes/${name}.json`, JSON.stringify(meta));
}
await Promise.all(bs.map(b => b.close())); srv.close();
