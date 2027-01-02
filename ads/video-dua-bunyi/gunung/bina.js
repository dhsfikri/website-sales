// Gabung asal.mp4 + hook + sari kata + kad penutup -> ../out/gunung-916.mp4 dan gunung-45.mp4
const {chromium}=require('playwright'),{execFileSync:x}=require('child_process'),fs=require('fs');process.chdir(__dirname);
const T=[[0,1.79,'Dah tengok, tapi belum ambil?','pink'],[6.42,8.41,'Bawah RM12','ink'],[11.5,12.79,'Ada lagi!','pink']];
const C=[[0,1.79,'Ebook Threads hari tu, dah beli?'],[1.85,3.2,'Belum. Nantilah.'],[3.3,5.08,'Gunung boleh panjat. Beli, nanti?'],[5.2,6.4,'Berapa harga dia?'],[6.42,8.41,'Guna voucher, bawah dua belas ringgit.'],[8.5,9.7,'Ada lagi ke?'],[9.71,11.5,'Kalau nasib baik, ada lagi.'],[11.7,12.79,'Eh, ada lagi!'],[12.9,15,'Cubalah. Tekan butang di bawah.']];
const E=14.95,D=18.2;
(async()=>{fs.mkdirSync('png',{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
const shot=async(n,q)=>{await p.goto('file://'+__dirname+'/lapisan.html?'+new URLSearchParams(q));await p.evaluate(async()=>{await document.fonts.load('50px Anton');await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});await p.screenshot({path:`png/${n}.png`,omitBackground:true})};
const L=[];for(const[i,t]of T.entries()){await shot('t'+i,{k:'t',x:t[2],c:t[3]});L.push(['t'+i,t[0],t[1]])}
for(const[i,c]of C.entries()){await shot('c'+i,{k:'c',x:c[2]});L.push(['c'+i,c[0],c[1]])}
await shot('e',{k:'e'});L.push(['e',E,D+1]);await b.close();
let f=`[0:v]scale=1080:1920:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=5[v0];`;
L.forEach((l,i)=>f+=`[v${i}][${i+1}:v]overlay=enable='gte(t,${l[1]})*lt(t,${l[2]})'[v${i+1}];`);
f+=`[v${L.length}]trim=0:${D},format=yuv420p,split[a][b0];[b0]crop=1080:1350:0:170[b];[0:a]atrim=0:${E},afade=t=out:st=${E-.15}:d=0.15,apad=whole_dur=${D}[d];sine=f=1568:d=1,volume=0.5,afade=t=out:d=0.9:curve=exp,adelay=${E*1000}:all=1,apad=whole_dur=${D}[s];[d][s]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5,aresample=44100,asplit[m][n]`;
const e=['-c:v','libx264','-crf','19','-preset','medium','-c:a','aac','-b:a','160k','-t',String(D),'-movflags','+faststart'];
x('ffmpeg',['-y','-loglevel','error','-i','asal.mp4',...L.flatMap(l=>['-i',`png/${l[0]}.png`]),'-filter_complex',f,'-map','[a]','-map','[m]',...e,'../out/gunung-916.mp4','-map','[b]','-map','[n]',...e,'../out/gunung-45.mp4'],{stdio:'inherit'});
for(const k of['916','45'])x('ffmpeg',['-y','-loglevel','error','-i',`../out/gunung-${k}.mp4`,'-frames:v','1',`../out/cover-gunung-${k}.png`])})()
