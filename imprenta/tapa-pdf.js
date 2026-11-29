const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
for (const lib of ['libro1','libro2']) {
  await p.goto('file://' + process.argv[2] + '/tapa-' + lib + '.html'); await p.waitForTimeout(400);
  await p.pdf({ path: process.argv[2] + '/tapa-' + lib + '.pdf', width: process.argv[3] + 'mm', height: '216mm', printBackground: true, pageRanges: '1' });
  await p.setViewportSize({width: 1400, height: 700}); await p.screenshot({path: process.argv[2] + '/tapa-' + lib + '.png', fullPage: false});
}
await b.close(); })();
