// Vector PDF from an SVG:  node topdf.js in.svg out.pdf
const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const [svg, out] = process.argv.slice(2);
  const source = fs.readFileSync(svg, 'utf8');
  const [, w, h] = source.match(/viewBox="0 0 (\d+) (\d+)"/).map(Number);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  await page.setContent(
    `<style>@page{size:${w}px ${h}px;margin:0}html,body{margin:0}svg{display:block}</style>` + source
  );
  await page.pdf({ path: out, width: `${w}px`, height: `${h}px`, printBackground: true,
                   margin: { top: 0, right: 0, bottom: 0, left: 0 }, pageRanges: '1' });
  await browser.close();
})();
