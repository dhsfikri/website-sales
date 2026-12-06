// Render semua HTML dalam html/ ke png/ (saiz ikut lebar 1080, tinggi ikut fail)
const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{ const dir=path.join(__dirname,'html'), out=path.join(__dirname,'png'); fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch();
 for (const f of fs.readdirSync(dir).filter(f=>f.endsWith('.html'))) {
  const h = /-45\.html$/.test(f) ? 1350 : 1920;
  const p=await b.newPage({viewport:{width:1080,height:h}});
  await p.goto('file://'+path.join(dir,f)); await p.waitForTimeout(250);
  await p.screenshot({path:path.join(out,f.replace('.html','.png'))}); await p.close(); }
 await b.close(); })();
