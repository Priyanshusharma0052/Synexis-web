const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file:///home/claude/reel3d/reel3d.html');await p.waitForTimeout(1500);
fs.mkdirSync('f',{recursive:true});const FPS=24,N=288;
for(let i=0;i<N;i++){const t=i/FPS;
 const x=640+Math.cos(t*.9)*430+Math.sin(t*2.3)*90,y=360+Math.sin(t*1.3)*240;
 await p.evaluate(([x,y,t,i])=>{ptr(x,y);if([72,144,216].includes(i)){burst2(x,y,.4);nextTheme()}
  adv(2);const g=document.getElementById('gl');g.style.transform='scale('+(1+t*.012)+')';
  const f=document.getElementById('fade');f.style.opacity=Math.max(0,1-t/.6,(t-11.4)/.6)},[x,y,t,i]);
 await p.screenshot({path:`f/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
await b.close();console.log('frames',N)})();