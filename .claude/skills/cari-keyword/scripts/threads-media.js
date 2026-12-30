// Post 24 jam terakhir dari media Malaysia di Threads, ikut jumlah interaksi.
// Guna: node threads-media.js [akaun,dipisah,koma]
const { chromium } = require('playwright');
const akaun = (process.argv[2] || 'saysdotcom,worldofbuzz,kosmo_online,sinarharian,rotikaya,siakapkeli,thestaronline,malaysiakini,hmetromy').split(',');
const nilai = s => parseFloat(s.replace(',', '')) * (/K/.test(s) ? 1e3 : /M/.test(s) ? 1e6 : 1);
(async () => {
  setTimeout(() => { console.error('Tamat masa'); process.exit(1); }, 50000);
  const b = await chromium.launch(), out = [];
  await Promise.all(akaun.map(async a => {
    const p = await b.newPage({ locale: 'ms-MY', viewport: { width: 900, height: 2200 } });
    await p.route(/\.(jpg|png|mp4|webp|woff2?)/, r => r.abort());
    try {
      await p.goto('https://www.threads.com/@' + a, { timeout: 18000, waitUntil: 'domcontentloaded' });
      await p.waitForTimeout(3500);
      for (let i = 0; i < 3; i++) { await p.mouse.wheel(0, 2500); await p.waitForTimeout(900); }
      if (/login/.test(p.url())) return console.log(`(${a}: minta login, dilangkau)`);
      const L = (await p.innerText('body')).split('\n').map(s => s.trim()).filter(Boolean);
      for (let i = 0; i < L.length; i++) if (L[i] === a && /^\d+[mj]$/.test(L[i + 1] || '')) {
        const teks = [], kira = [];
        for (let j = i + 2; j < L.length && L[j] !== a && j < i + 30; j++) {
          if (/^[\d.,]+[KM]?$/.test(L[j])) kira.push(L[j]); else if (L[j].length > 12) teks.push(L[j]);
        }
        out.push([kira.reduce((x, y) => x + nilai(y), 0), a, L[i + 1], kira.join('/'), teks.join(' ').slice(0, 140)]);
      }
    } catch (e) { console.log(`(${a}: ${e.message.slice(0, 60)})`); }
  }));
  out.sort((x, y) => y[0] - x[0]).slice(0, 25).forEach(o => console.log(o.join(' | ')));
  process.exit(0);
})();
