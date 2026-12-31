// Render every Mermaid block with the real library. Needs `npm install` once (mermaid is a dev dependency).
import { createRequire } from 'module';
import fs from 'fs'; import path from 'path';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const lib = [process.env.MERMAID_JS, 'node_modules/mermaid/dist/mermaid.min.js'].find(p => p && fs.existsSync(p));
if (!lib) { console.log('[FAIL] mermaid: run `npm install` first'); process.exit(1); }
const out = process.argv[2]; const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]);
const b = await pw.chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
await p.setContent('<div id="x"></div>'); await p.addScriptTag({ path: lib });
let n = 0, bad = 0;
for (const f of ['README.md', ...['docs', 'zh-CN'].filter(d => fs.existsSync(d)).flatMap(walk).filter(f => f.endsWith('.md'))]) {
  if (!fs.existsSync(f)) continue; let i = 0;
  for (const m of fs.readFileSync(f, 'utf8').matchAll(/^```mermaid\n([\s\S]*?)^```/gm)) {
    n++; i++;
    const r = await p.evaluate(async s => { mermaid.initialize({ startOnLoad: false }); try { const { svg } = await mermaid.render('g' + Math.random().toString(36).slice(2), s); document.getElementById('x').innerHTML = svg; return null } catch (e) { return e.message } }, m[1]);
    if (r) { bad++; console.log(`  ERROR ${f} block ${i}: ${r.split('\n')[0]}`); }
    else if (out) await (await p.$('#x svg')).screenshot({ path: path.join(out, path.basename(f, '.md') + `-mermaid${i}.png`) });
  }
}
await b.close(); console.log(`[${bad ? 'FAIL' : 'ok'}] mermaid: ${n} blocks`); process.exit(bad ? 1 : 0);
