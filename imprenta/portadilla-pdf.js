const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
for (const lib of ['libro1','libro2']) { await p.goto('file://' + process.argv[2] + '/portadilla-' + lib + '.html'); await p.waitForTimeout(300);
  await p.pdf({ path: process.argv[2] + '/portadilla-' + lib + '.pdf', width: '154mm', height: '216mm', printBackground: true, pageRanges: '1' }); }
await b.close(); })();
