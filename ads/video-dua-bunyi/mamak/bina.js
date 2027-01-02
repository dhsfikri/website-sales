// Gabung asal.mp4 + hook + sari kata + kad penutup -> ../out/mamak-916.mp4 dan mamak-45.mp4
const {chromium}=require('playwright'),{execFileSync:x}=require('child_process'),fs=require('fs');process.chdir(__dirname);
const T=[[0,4.75,'Post awak bunyi macam ni?','pink'],[4.75,9.42,'Cuba dengar yang ni','ink'],[9.42,12.04,'AI + suara awak','pink'],[12.04,14.8,'Bawah RM12','ink']];
const C=[[0,1.35,'Memulakan perjalanan media sosial'],[1.35,2.95,'anda adalah langkah strategik.'],[3.25,4.7,'Robot mana tulis ni?'],[4.8,5.65,'Yang ni pulak.'],[5.65,6.8,'Berapa lama awak tenung skrin,'],[6.8,7.8,'lepas tu padam balik?'],[8.1,9.4,'Eh. Tu aku.'],[9.45,10.25,'Dua-dua AI.'],[10.25,12,'Yang ni dah belajar cara aku cakap.'],[12.4,13.6,'Nak buat macam ni?'],[13.6,14.8,'Tekan butang di bawah.']];
const E=14.8,D=18.2;
(async()=>{fs.mkdirSync('png',{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
const shot=async(n,q)=>{await p.goto('file://'+__dirname+'/lapisan.html?'+new URLSearchParams(q));await p.evaluate(async()=>{await document.fonts.load('50px Anton');await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});await p.screenshot({path:`png/${n}.png`,omitBackground:true})};
const L=[];for(const[i,t]of T.entries()){await shot('t'+i,{k:'t',x:t[2],c:t[3]});L.push(['t'+i,t[0],t[1]])}
for(const[i,c]of C.entries()){await shot('c'+i,{k:'c',x:c[2]});L.push(['c'+i,c[0],c[1]])}
await shot('e',{k:'e'});L.push(['e',E,D+1]);await b.close();
let f=`[0:v]scale=1080:1920:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=5[v0];`;
L.forEach((l,i)=>f+=`[v${i}][${i+1}:v]overlay=enable='gte(t,${l[1]})*lt(t,${l[2]})'[v${i+1}];`);
f+=`[v${L.length}]trim=0:${D},format=yuv420p,split[a][b0];[b0]crop=1080:1350:0:170[b];[0:a]atrim=0:${E},afade=t=out:st=${E-.15}:d=0.15,apad=whole_dur=${D}[d];sine=f=1568:d=1,volume=0.5,afade=t=out:d=0.9:curve=exp,adelay=${E*1000}:all=1,apad=whole_dur=${D}[s];[d][s]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5,aresample=44100,asplit[m][n]`;
const e=['-c:v','libx264','-crf','19','-preset','medium','-c:a','aac','-b:a','160k','-t',String(D),'-movflags','+faststart'];
x('ffmpeg',['-y','-loglevel','error','-i','asal.mp4',...L.flatMap(l=>['-i',`png/${l[0]}.png`]),'-filter_complex',f,'-map','[a]','-map','[m]',...e,'../out/mamak-916.mp4','-map','[b]','-map','[n]',...e,'../out/mamak-45.mp4'],{stdio:'inherit'});
for(const k of['916','45'])x('ffmpeg',['-y','-loglevel','error','-i',`../out/mamak-${k}.mp4`,'-frames:v','1',`../out/cover-mamak-${k}.png`])})()
