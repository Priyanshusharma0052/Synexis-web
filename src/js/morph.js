(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
if(!document.querySelector('#dotsc'))return;
/* ---------- particle word morph ---------- */
const mc=$('#dotsc'),m2=mc.getContext('2d'),sec=$('#morph');
const stages=[['WEB','Build it','Custom, responsive websites made for performance, user experience and scale.'],
['SEO','Get found','Search optimisation and content that bring high-quality organic traffic.'],
['ADS','Grow it','Paid and social campaigns aimed at measurable leads and sales.'],
['APP','Extend it','Mobile and web applications, taken from concept to launch.']];
let mw=0,mh=0,sets=[],parts=[],cur=-1,pt=null;
function build(){
 const d=Math.min(devicePixelRatio||1,1.75),r=mc.getBoundingClientRect();mw=r.width;mh=r.height;mc.width=mw*d;mc.height=mh*d;m2.setTransform(d,0,0,d,0,0);
 const o=document.createElement('canvas');o.width=mw|0;o.height=mh|0;const g=o.getContext('2d',{willReadFrequently:true});
 const gap=Math.max(5,Math.round(mw/190));
 sets=stages.map(([t])=>{g.clearRect(0,0,mw,mh);g.font=`700 100px "Familjen Grotesk", Arial, sans-serif`;const fs_=Math.min(100*mw*.84/g.measureText(t).width,mh*.5);g.font=`700 ${fs_}px "Familjen Grotesk", Arial, sans-serif`;g.textAlign='center';g.textBaseline='middle';g.fillText(t,mw/2,mh*.4);
  const px=g.getImageData(0,0,o.width,o.height).data,a=[];for(let y=0;y<o.height;y+=gap)for(let x=0;x<o.width;x+=gap)if(px[(y*o.width+x)*4+3]>128)a.push([x,y]);
  for(let i=a.length-1;i>0;i--){const j=(i*7919)%(i+1);[a[i],a[j]]=[a[j],a[i]]}return a});
 const n=Math.max(...sets.map(s=>s.length));
 parts=Array.from({length:n},(_,i)=>{const s=sets[Math.max(cur,0)][i%sets[Math.max(cur,0)].length]||[0,0];return{x:s[0],y:s[1],vx:0,vy:0,k:.012+(i%13)*.0016,c:i%9==0?'#ff6b3d':i%3==0?'#6f86ff':'#eef0f6',s:gap*.55}});
}
function setStage(i){if(i===cur)return;const first=cur<0;cur=i;$('#mh').textContent=stages[i][1];$('#mp').textContent=stages[i][2];$$('.dots i').forEach((d,k)=>d.classList.toggle('on',k===i));if(!first&&!calm)parts.forEach(p=>{p.vx+=(Math.random()-.5)*22;p.vy+=(Math.random()-.5)*22})}
function paint(){const s=sets[cur];m2.clearRect(0,0,mw,mh);parts.forEach((p,i)=>{const t=s[i%s.length];if(!t)return;
 if(calm){p.x=t[0];p.y=t[1]}else{p.vx+=(t[0]-p.x)*p.k;p.vy+=(t[1]-p.y)*p.k;if(pt){const dx=p.x-pt[0],dy=p.y-pt[1],q=dx*dx+dy*dy;if(q<8100&&q>1){const f=(8100-q)/8100*2.4/Math.sqrt(q);p.vx+=dx*f;p.vy+=dy*f}}p.vx*=.84;p.vy*=.84;p.x+=p.vx;p.y+=p.vy}
 m2.fillStyle=p.c;m2.fillRect(p.x,p.y,p.s,p.s)})}
mc.parentNode.addEventListener('pointermove',e=>{const r=mc.getBoundingClientRect();pt=[e.clientX-r.left,e.clientY-r.top]});
mc.parentNode.addEventListener('pointerleave',()=>pt=null);
setStage(0);build();paint();
(document.fonts?document.fonts.ready:Promise.resolve()).then(()=>{build();paint()});
let rt,lw=innerWidth;addEventListener('resize',()=>{if(innerWidth===lw&&Math.abs(mc.getBoundingClientRect().height-mh)<120)return;lw=innerWidth;clearTimeout(rt);rt=setTimeout(()=>{build();paint()},150)});
let mvis=false;new IntersectionObserver(e=>mvis=e[0].isIntersecting).observe(sec);


(function f(){if(mvis){const r=sec.getBoundingClientRect();setStage(clamp(Math.floor(-r.top/(r.height-innerHeight)*stages.length),0,stages.length-1));paint()}requestAnimationFrame(f)})();
})();
