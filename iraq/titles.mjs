// renders every title / caption in texts.js to a transparent 1080x1920 PNG in titles/
import fs from 'fs'; import { createRequire } from 'module'; import { FILM } from './texts.js';
const { chromium } = createRequire(import.meta.url)('playwright'), root = new URL('.', import.meta.url).pathname; fs.mkdirSync(root + 'titles', { recursive: true });
const b64 = f => 'data:font/woff2;base64,' + fs.readFileSync(root + 'node_modules/@fontsource/' + f).toString('base64');
const css = `@font-face{font-family:Cz;font-weight:700;src:url(${b64('cinzel/files/cinzel-latin-700-normal.woff2')})}@font-face{font-family:Cg;font-weight:600;src:url(${b64('cormorant-garamond/files/cormorant-garamond-latin-600-normal.woff2')})}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;text-align:center;background:transparent}
.b{position:absolute;left:0;right:0;top:1130px;height:470px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:linear-gradient(transparent,rgba(8,5,3,.62) 35%,rgba(8,5,3,.62) 65%,transparent)}
h1{font:700 118px/1.1 Cz;letter-spacing:8px;white-space:nowrap;background:linear-gradient(#ffe9b0,#f0b64f 55%,#b97a24);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 4px 10px rgba(0,0,0,.85))}
p{font:600 54px/1.2 Cg;letter-spacing:4px;color:#fff4e0;text-shadow:0 3px 14px #000,0 0 4px #000;margin-top:14px}.c p{font-size:66px;letter-spacing:.5px;width:860px;text-wrap:balance;margin:0}
.k{top:1090px;height:560px}.k p{font-size:62px;letter-spacing:8px;margin:0 0 6px}.k i{display:block;width:360px;height:3px;margin-top:26px;background:linear-gradient(90deg,transparent,#f0b64f,transparent)}
.i{top:640px;height:640px}.i h1{font-size:250px;letter-spacing:16px}.i p{font-size:66px}`;
const br = await chromium.launch(), pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
const shot = async (n, cls, html) => { await pg.setContent(`<style>${css}</style><div class="b ${cls}">${html}</div>`); await pg.evaluate(async () => { await document.fonts.ready; const h = document.querySelector('h1'); if (h) { let s = parseFloat(getComputedStyle(h).fontSize); while (h.scrollWidth > 960 && s > 30) h.style.fontSize = --s + 'px', h.style.width = 'max-content'; } }); await pg.waitForTimeout(80); await pg.screenshot({ path: `${root}titles/${n}.png`, omitBackground: true }); };
const cues = []; let T = 0; const cue = async (id, a, b, cls, html) => { await shot(id, cls, html); cues.push([id, +(T + a).toFixed(3), +(T + b).toFixed(3)]); };
for (const [s, d, t, sub, a, b, caps, x] of FILM) {
  if (s === 'intro') await cue('intro', 5, 7.9, 'i', '<h1>IRAQ</h1><p>5,000 years in three minutes</p>');
  if (t) await cue(s, a, b, '', `<h1>${t}</h1><p>${sub}</p>`);
  for (const [i, c] of caps.entries()) await cue(`${s}_${i}`, c[0], c[1], 'c', `<p>${c[2]}</p>`);
  if (x) s === 'finale' ? await cue('credit', x[2], x[3] + 1, 'k', `<p>${x[1]}</p><h1>${x[0]}</h1><i></i>`) : await cue(s + '_x', x[2], x[3], '', `<h1>${x[0]}</h1><p>${x[1]}</p>`);
  T += d; }
fs.writeFileSync(root + 'titles/cues.json', JSON.stringify(cues)); console.log(cues.length, 'cards, film', T, 's'); await br.close();
