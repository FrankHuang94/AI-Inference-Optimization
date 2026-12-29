// Every interactive page must work from a downloaded copy: no outside files, no script errors with the network off.
import { createRequire } from 'module';
import fs from 'fs'; import path from 'path';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const dir = 'docs/interactive', files = fs.readdirSync(dir).filter(f => f.endsWith('.html')); let bad = 0;
const b = await pw.chromium.launch(); const ctx = await b.newContext({ offline: true, viewport: { width: 1000, height: 800 } });
for (const f of files) {
  const src = fs.readFileSync(path.join(dir, f), 'utf8'), errs = [];
  if (/<(script|link|img|iframe)[^>]+(src|href)=["']https?:/i.test(src)) errs.push('loads an outside file');
  for (const width of [1000, 390]) {
    const p = await ctx.newPage(); await p.setViewportSize({ width, height: 800 });
    p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
    await p.goto('file://' + path.resolve(dir, f));
    for (const el of await p.$$('input[type=range]')) { for (const k of ['End', 'Home', 'ArrowRight']) { await el.focus(); await p.keyboard.press(k); } }
    for (const el of await p.$$('button')) await el.click();
    const t = await p.evaluate(() => document.body.innerText);
    if (/NaN|undefined|Infinity/.test(t)) errs.push('shows NaN, undefined or Infinity');
    if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)) errs.push(`scrolls sideways at ${width}px`);
    await p.close();
  }
  console.log(`  ${f}: ${errs.length ? 'ERROR ' + [...new Set(errs)].join('; ') : 'ok'}`); bad += errs.length;
}
await b.close(); console.log(`[${bad ? 'FAIL' : 'ok'}] offline pages: ${files.length} checked`); process.exit(bad ? 1 : 0);
