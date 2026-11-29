const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://' + process.cwd() + '/video.html'); await p.waitForTimeout(500);
const dur = await p.evaluate(() => window.DUR); const fps = 30; const only = process.argv[2];
const ts = only ? only.split(',').map(Number) : [...Array(Math.round(dur*fps)).keys()].map(i => i/fps);
let k = 0;
for (const t of ts) { await p.evaluate(t => window.render(t), t);
  await p.screenshot({ path: (only ? 'snap-' + t : 'f/' + String(k).padStart(5,'0')) + '.jpg', type: 'jpeg', quality: 92 }); k++; }
await b.close(); })();
