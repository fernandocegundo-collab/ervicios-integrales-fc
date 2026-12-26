// Exporta tarjeta.html a PDF y PNG con Chromium (Playwright).
const { chromium } = require('playwright');
const path = require('path');

const url = m => 'file://' + path.join(__dirname, 'tarjeta.html') + '?modo=' + m;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();

  async function abrir(m) {
    await page.goto(url(m));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForLoadState('networkidle');
  }

  // Imprenta: 90x50 mm + 3 mm de sangrado + 6 mm para marcas de corte
  await abrir('imprenta');
  await page.pdf({ path: path.join(__dirname, 'tarjeta_FC.pdf'), width: '108mm', height: '68mm', printBackground: true });

  // Hoja carta con 10 tarjetas
  await abrir('carta');
  await page.pdf({ path: path.join(__dirname, 'tarjeta_FC_hoja.pdf'), format: 'Letter', printBackground: true });

  // PNG en alta resolución (sin sangrado)
  const p2 = await browser.newPage({ deviceScaleFactor: 6 });
  await p2.goto(url('png'));
  await p2.evaluate(() => document.fonts.ready);
  const cards = await p2.$$('.card');
  await cards[0].screenshot({ path: path.join(__dirname, 'tarjeta_FC_frente.png') });
  await cards[1].screenshot({ path: path.join(__dirname, 'tarjeta_FC_reverso.png') });

  await browser.close();

  // quita el borde de medio pixel que deja el redondeo de mm a px
  const { execFileSync } = require('child_process');
  execFileSync('python3', ['-c', `
from PIL import Image
for n in ('frente', 'reverso'):
    f = 'tarjeta_FC_%s.png' % n
    im = Image.open(f); w, h = im.size
    im.crop((6, 6, w - 6, h - 6)).save(f)`], { cwd: __dirname });
})();
