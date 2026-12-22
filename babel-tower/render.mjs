// node render.mjs [fps] [workers] | node render.mjs still w t1,t2,...
import http from 'http'; import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
const root = path.dirname(new URL(import.meta.url).pathname), ty = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(root, path.normalize(new URL(q.url, 'http://x').pathname)); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': ty[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
const port = srv.address().port, A = process.argv.slice(2), still = A[0] === 'still';
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const open = async w => { const p = await b.newPage(); p.on('console', m => m.type() !== 'log' && !/GPU stall/.test(m.text()) && console.log(m.text().slice(0, 600))); p.on('pageerror', e => console.log('ERR', e.message)); await p.goto(`http://localhost:${port}/index.html?w=${w}`); await p.waitForFunction('window.ready', null, { timeout: 120000 }); p.setDefaultTimeout(0); return p; };
const save = (d, f) => fs.writeFileSync(f, Buffer.from(d.split(',')[1], 'base64'));
if (still) { const p = await open(+A[1]); console.log(await p.evaluate('JSON.stringify({top:TOWER.top,pieces:TOWER.pieces,n:TOWER.impacts.length})')); for (const t of A[2].split(',')) { const s = Date.now(); save(await p.evaluate(`renderAt(${t})`), `${root}/preview_${t}.jpg`); console.log(t, Date.now() - s, 'ms'); } }
else {
  const fps = +(A[0] || 30), n = fps * 10, dir = root + '/frames'; fs.mkdirSync(dir, { recursive: true }); let i = 0;
  await Promise.all(Array.from({ length: +(A[1] || 4) }, async () => { const p = await open(1080); for (let k; (k = i++) < n;) { const f = `${dir}/${String(k).padStart(4, '0')}.jpg`; if (fs.existsSync(f)) continue; save(await p.evaluate(`renderAt(${k / fps})`), f); if (k % 30 === 0) console.log(k, '/', n); } }));
  fs.writeFileSync(root + '/impacts.json', JSON.stringify(await (await open(270)).evaluate('TOWER.impacts')));
}
await b.close(); srv.close();
