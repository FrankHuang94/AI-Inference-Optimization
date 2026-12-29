// Render SVG or HTML files to PNG so they can be looked at. Usage: node scripts/viz/shoot.mjs OUTDIR FILE[@seconds] ...
import { createRequire } from 'module';
import path from 'path';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const [out, ...files] = process.argv.slice(2);
const b = await pw.chromium.launch();
for (const spec of files) {
  const [f, t] = spec.split('@');
  const page = await b.newPage({ viewport: { width: 1000, height: 700 } });
  await page.goto('file://' + path.resolve(f));
  if (t !== undefined) await page.evaluate(s => { const r = document.documentElement; if (r.pauseAnimations) { r.pauseAnimations(); r.setCurrentTime(+s); } }, t);
  else await page.waitForTimeout(150);
  const name = path.basename(f).replace(/\.\w+$/, '') + (t !== undefined ? `-t${t}` : '') + '.png';
  const el = f.endsWith('.svg') ? await page.$('svg') : null;
  if (el) await el.screenshot({ path: path.join(out, name) }); else await page.screenshot({ path: path.join(out, name), fullPage: true });
  await page.close();
}
await b.close();
