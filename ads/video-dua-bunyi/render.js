// node render.js 916|45 out.mp4   |   node render.js 916|45 shots folder
const {chromium}=require('playwright'),path=require('path'),{spawn}=require('child_process');
let prog=()=>{};try{prog=require(path.join(process.env.CLAUDE_PROGRESS_DIR,'claude-progress.js')).claudeProgress||prog}catch{}
(async()=>{const [f,out,dir]=process.argv.slice(2),H=f==='45'?1350:1920,FPS=30,D=21;
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:H}});
await p.goto('file://'+path.join(__dirname,'video.html')+'?f='+f);await p.evaluate(()=>window.ready);await p.waitForTimeout(300);
if(out==='shots'){for(const t of [0,2,6.5,12,16.3,20]){await p.evaluate(t=>seek(t),t);await p.screenshot({path:`${dir}/${f}-${String(t).padStart(4,'0')}.png`})}return b.close()}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',path.join(__dirname,'out/audio.wav'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<FPS*D;i++){await p.evaluate(t=>seek(t),i/FPS);const s=await p.screenshot({type:'jpeg',quality:93});
if(!ff.stdin.write(s))await new Promise(r=>ff.stdin.once('drain',r));if(i%30==0)prog('-n','video '+f,`${i}/${FPS*D}`)}
ff.stdin.end();const code=await new Promise(r=>ff.on('close',r));prog('-n','video '+f,code?'fail':'done');await b.close();process.exit(code)})()
