// node render.mjs stills | node render.mjs chunk <i> <n>
import {chromium} from 'playwright';import http from 'http';import fs from 'fs';import {execSync} from 'child_process';
import {SHOTS} from './web/shots.js';
const PV=!!process.env.PV,FPS=PV?15:30,[mode,I=0,N=1]=process.argv.slice(2);
const T={'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png'};
const sv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);p=(p.startsWith('/node_modules')?'.':'web')+p;
 fs.readFile(p,(e,d)=>{r.writeHead(e?404:200,{'content-type':T[p.slice(p.lastIndexOf('.'))]||'application/octet-stream'});r.end(d)})}).listen(8123);
const b=await chromium.launch({executablePath:process.env.CHROME||undefined,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await b.newPage({viewport:PV?{width:360,height:640}:{width:1080,height:1920}});pg.on('pageerror',e=>console.log(e.message));
await pg.goto('http://localhost:8123/index.html');await pg.waitForFunction('window.ready',null,{timeout:180000});
let dur=46.3;try{dur=+execSync('ffprobe -v error -show_entries format=duration -of csv=p=0 audio.mp3').toString()}catch{}
const cut=SHOTS.map((s,i)=>[i?SHOTS[i-1].end:0,s.end]);
const shot=async(t,path)=>{let i=cut.findIndex(c=>t<c[1]);if(i<0)i=SHOTS.length-1;const[a,z]=cut[i];
 await pg.evaluate(x=>window.draw(...x),[i,Math.min(1,(t-a)/(z-a)),t,t-a]);await pg.screenshot({path,type:'jpeg',quality:92})};
fs.mkdirSync('out',{recursive:true});
if(mode==='stills'){for(let i=0;i<SHOTS.length;i++)await shot(cut[i][0]+(cut[i][1]-cut[i][0])*.8,`out/still_${i+1}.jpg`)}
else{const n=Math.ceil(dur*FPS),f0=Math.floor(n*I/N),f1=Math.floor(n*(+I+1)/N);for(let f=f0;f<f1;f++)await shot(f/FPS,`out/f_${String(f).padStart(5,'0')}.jpg`)}
await b.close();sv.close();
