// Exporta el flyer: feed 1080×1350 y historia 1080×1920 (una página por formato).
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const [id, h, out] of [['feed', 1350, 'flyer-4x5.png'], ['story', 1920, 'flyer-9x16.png']]) {
    const p = await b.newPage({ viewport: { width: 1080, height: h } });
    await p.goto('file://' + path.join(__dirname, 'flyer.html')); await p.evaluate(() => document.fonts.ready);
    await p.addStyleTag({ content: `body{background:none} .fl{margin:0} .fl:not(#${id}){display:none}` });
    await p.screenshot({ path: path.join(__dirname, out) }); await p.close();
  }
  await b.close();
})();
