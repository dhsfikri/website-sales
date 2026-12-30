// Google Trends Malaysia, 25 teratas. Guna: node trends.js [jam: 24|48|168]
const { chromium } = require('playwright');
(async () => {
  setTimeout(() => { console.error('Tamat masa'); process.exit(1); }, 40000);
  const b = await chromium.launch();
  const p = await b.newPage({ locale: 'ms-MY' });
  await p.goto('https://trends.google.com/trending?geo=MY&hl=ms&sort=search-volume&hours=' + (process.argv[2] || 48), { timeout: 20000, waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(6000);
  const rows = await p.evaluate(() => [...document.querySelectorAll('table tbody tr')]
    .map(t => t.innerText.split('\n').map(s => s.trim()).filter(Boolean)).filter(c => c.length > 2)
    .map(c => [c[0], c[1], c.find(s => /lalu|semalam/.test(s)) || '', c.includes('Aktif') ? 'aktif' : 'tamat'].join(' | ')));
  console.log(rows.length ? rows.join('\n') : 'Tiada data (mungkin disekat atau 429)');
  process.exit(rows.length ? 0 : 1);
})().catch(e => { console.error(e.message); process.exit(1); });
