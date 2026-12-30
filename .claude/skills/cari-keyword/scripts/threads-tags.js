// Jumlah post Threads setiap keyword. Guna: node threads-tags.js "shopee,gaji,chatgpt"
const { chromium } = require('playwright');
const ks = (process.argv[2] || '').split(',').map(s => s.trim()).filter(Boolean);
if (!ks.length) { console.error('Beri keyword, dipisah koma'); process.exit(1); }
(async () => {
  setTimeout(() => { console.error('Tamat masa, baki: ' + ks.join(', ')); process.exit(1); }, 55000);
  const b = await chromium.launch();
  const c = await b.newContext({ locale: 'en-US' });
  await c.route(/\.(jpg|png|mp4|webp|woff2?|css)/, r => r.abort());
  const kerja = async () => {
    const p = await c.newPage();
    while (ks.length) {
      const k = ks.shift();
      try {
        await p.goto('https://www.threads.com/tag/' + encodeURIComponent(k.replace(/ /g, '-')), { timeout: 12000, waitUntil: 'domcontentloaded' });
        await p.waitForTimeout(1200);
        const t = await p.evaluate(() => document.title + ' ' + [...document.querySelectorAll('meta[name="description"],meta[property="og:description"]')].map(m => m.content).join(' '));
        const all = (t.match(/([\d.,]+[KMB]?) threads/) || [])[1], recent = (t.match(/([\d.,]+[KMB]?) recent threads/) || [])[1];
        console.log(`${k} | recent ${recent || 'tiada'} | semua ${all || 'tiada'}`);
      } catch (e) { console.log(`${k} | gagal: ${e.message.slice(0, 60)}`); }
    }
  };
  await Promise.all(Array.from({ length: 6 }, kerja));
  process.exit(0);
})();
