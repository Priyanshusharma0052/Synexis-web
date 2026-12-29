/* Footer wordmark: "synexis" drawn as a dot matrix.
   Writes itself on (left to right) when the footer scrolls into view, then keeps a soft wave and a
   light sweep running. Dots swell and shift near the pointer. Static when reduced motion is on. */
(()=>{
const wrap=document.querySelector('.fword');if(!wrap)return;
const cv=wrap.querySelector('canvas'),ctx=cv&&cv.getContext('2d');if(!ctx)return;
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const TEXT='synexis',FAM='"Familjen Grotesk","Instrument Sans",system-ui,-apple-system,"Segoe UI",sans-serif';
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const back=t=>{const c=1.70158,k=c+1;return 1+k*Math.pow(t-1,3)+c*Math.pow(t-1,2)};   /* ease-out-back */
let W=0,H=0,gap=12,R=4.2,dots=[],t0=null,raf=0,visible=false,mx=-999,my=-999,lastW=0;

function build(){
 const cssW=Math.round(wrap.clientWidth);if(!cssW)return;lastW=cssW;
 const dpr=Math.min(devicePixelRatio||1,2);
 gap=cssW>1100?13:cssW>760?10:cssW>460?7.5:5.5;R=gap*.38;
 /* measure the word, then scale the font so it fills the width */
 const off=document.createElement('canvas'),o=off.getContext('2d');
 let fs=200;o.font=`700 ${fs}px ${FAM}`;
 let m=o.measureText(TEXT);fs=fs*(cssW*.97)/m.width;o.font=`700 ${fs}px ${FAM}`;m=o.measureText(TEXT);
 const asc=m.actualBoundingBoxAscent,desc=m.actualBoundingBoxDescent,pad=gap*1.5;
 W=cssW;H=Math.ceil(asc+desc+pad*2);
 off.width=W;off.height=H;o.font=`700 ${fs}px ${FAM}`;o.fillStyle='#000';o.textBaseline='alphabetic';
 o.fillText(TEXT,(W-m.width)/2,pad+asc);
 const px=o.getImageData(0,0,W,H).data;dots=[];
 for(let y=gap/2;y<H;y+=gap)for(let x=gap/2;x<W;x+=gap){
  if(px[((y|0)*W+(x|0))*4+3]>110)dots.push({x,y,d:(x/W)*1.25+Math.random()*.3,s:Math.random()*6.28});
 }
 cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);cv.style.height=H+'px';ctx.setTransform(dpr,0,0,dpr,0,0);
 wrap.classList.add('ready');draw(performance.now());
}

function draw(now){
 ctx.clearRect(0,0,W,H);
 const t=t0==null?0:(now-t0)/1000,full=calm||t>2.4;
 const base=new Path2D(),hot=new Path2D();
 for(const p of dots){
  let k=calm?1:t0==null?0:back(clamp((t-p.d)/.6));if(k<=0.001)continue;
  let r=R*k,x=p.x,y=p.y;
  /* The word remains still until the pointer comes near it: dots gently juggle
     around the cursor, without the old light sweep or moving glass effect. */
  if(!calm){
   const dx=p.x-mx,dy=p.y-my,dd=dx*dx+dy*dy;
   let isHot=false;
   if(dd<36000){const f=1-Math.sqrt(dd)/190;r+=R*1.25*f;const n=Math.sqrt(dd)||1;x+=dx/n*13*f;y+=dy/n*13*f;isHot=f>.34}
   if(isHot){hot.moveTo(x+r,y);hot.arc(x,y,Math.max(r,.1),0,6.2832);continue}
  }
  base.moveTo(x+r,y);base.arc(x,y,Math.max(r,.1),0,6.2832);
 }
 ctx.fillStyle='#aebbd4';ctx.fill(base);ctx.fillStyle='#ffffff';ctx.fill(hot);
}

function loop(now){if(!visible){raf=0;return}draw(now);if(t0==null||now-t0<2600||mx>-900)raf=requestAnimationFrame(loop);else raf=0}
function start(){if(calm||raf)return;raf=requestAnimationFrame(loop)}

function init(){
 build();
 if(!('IntersectionObserver'in window)){t0=performance.now()-3000;draw(performance.now());return}
 new IntersectionObserver(es=>es.forEach(e=>{
  visible=e.isIntersecting;
  if(visible){if(t0==null)t0=performance.now();if(calm)draw(performance.now());else start()}
 }),{threshold:.25}).observe(wrap);
 wrap.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top;start()});
 wrap.addEventListener('pointerleave',()=>{mx=my=-999;draw(performance.now())});
 let rt;new ResizeObserver(()=>{clearTimeout(rt);rt=setTimeout(()=>{if(Math.round(wrap.clientWidth)!==lastW)build()},150)}).observe(wrap);
}
/* wait for the web font so the dots follow the real letter shapes */
const go=()=>init();
if(document.fonts&&document.fonts.load){Promise.race([document.fonts.load('700 120px "Familjen Grotesk"'),new Promise(r=>setTimeout(r,1500))]).then(go,go)}else go();
})();
