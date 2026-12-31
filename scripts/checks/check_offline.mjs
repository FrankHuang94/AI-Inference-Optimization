// Every interactive page must work from a downloaded copy: no outside files, no script errors with the network off.
import { createRequire } from 'module';
import fs from 'fs'; import path from 'path';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const dir = 'docs/interactive', files = [...fs.readdirSync(dir).filter(f => f.endsWith('.html')), '../database.html']; let bad = 0;
const b = await pw.chromium.launch(), found = new Map(files.map(f => [f, []]));
for (const f of files) if (/<(script|link|img|iframe)[^>]+(src|href)=["']https?:/i.test(fs.readFileSync(path.join(dir, f), 'utf8'))) found.get(f).push('loads an outside file');
const size = f => fs.statSync(path.join(dir, f)).size, jobs = [...files].sort((a, c) => size(c) - size(a)).flatMap(f => [1000, 390].map(width => [f, width, 0])); let clicks = 0;
async function worker() {            // four at a time, each page in a context of its own; the buttons of a page with more than 100 are shared by four
  for (let job; (job = jobs.shift());) {
    const [f, width, share] = job, errs = found.get(f), ctx = await b.newContext({ offline: true, viewport: { width, height: 800 } }), p = await ctx.newPage();
    p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
    await p.goto('file://' + path.resolve(dir, f));
    for (const el of await p.$$('input[type=range]')) { for (const k of ['End', 'Home', 'ArrowRight']) { await el.focus(); await p.keyboard.press(k); } }
    const all = await p.$$('button'), many = all.length > 100;
    if (many && share === 0) jobs.unshift([f, width, 1], [f, width, 2], [f, width, 3]);
    for (const el of all.filter((_, i) => !many || i % 4 === share)) { await el.click(); clicks++; }
    const t = await p.evaluate(() => { let s = document.body.innerText; for (const n of new Set([...document.querySelectorAll('[data-i]')].map(q => q.textContent).filter(n => /Infinity/.test(n)))) s = s.replaceAll(n, ''); return s; });      // one company is called Infinity
    if (/NaN|undefined|Infinity|∞/.test(t)) errs.push('shows NaN, undefined or an infinite number');
    if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)) errs.push(`scrolls sideways at ${width}px`);
    await ctx.close();
  }
}
await Promise.all([1, 2, 3, 4].map(worker));
for (const [f, errs] of found) { console.log(`  ${f}: ${errs.length ? 'ERROR ' + [...new Set(errs)].join('; ') : 'ok'}`); bad += errs.length; }
await b.close(); console.log(`[${bad ? 'FAIL' : 'ok'}] offline pages: ${files.length} checked, ${clicks} buttons pressed`); process.exit(bad ? 1 : 0);
