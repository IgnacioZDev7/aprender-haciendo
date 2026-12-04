// Exporta la portada (panel frontal de la tapa) como PNG de 1240 x 1754 px para los libros y la web.
// Uso: node portada-png.js <carpeta_con_tapas_html> <carpeta_salida>
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ deviceScaleFactor: 1240 / (148 * 96 / 25.4), viewport: { width: 1400, height: 900 } });
  for (const lib of ['libro1', 'libro2']) {
    await p.goto('file://' + process.argv[2] + '/tapa-' + lib + '.html'); await p.waitForTimeout(500);
    await p.locator('.panel.frente').screenshot({ path: process.argv[3] + '/portada-' + lib + '.png' });
  }
  await b.close();
})();
