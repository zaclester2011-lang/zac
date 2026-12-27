// Rasterise an SVG through headless Chromium:  node render.js in.svg out.png [scale]
const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const [svg, out, scale = '1'] = process.argv.slice(2);
  const source = fs.readFileSync(svg, 'utf8');
  const [, w, h] = source.match(/viewBox="0 0 (\d+) (\d+)"/).map(Number);
  const browser = await chromium.launch();
  const page = await browser.newPage({
    viewport: { width: w, height: h },
    deviceScaleFactor: Number(scale),
  });
  await page.setContent('<style>html,body{margin:0}svg{display:block}</style>' + source);
  await page.screenshot({ path: out, clip: { x: 0, y: 0, width: w, height: h } });
  await browser.close();
})();
