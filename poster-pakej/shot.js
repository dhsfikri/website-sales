// Render poster pakej ke PNG 1080x1350. Jalankan: node poster-pakej/shot.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of ['toolkit','3pakej','kupon']){await p.goto('file://'+__dirname+'/'+n+'.html');await p.waitForTimeout(300);await p.screenshot({path:__dirname+'/'+n+'.png'});}
await b.close();})();
