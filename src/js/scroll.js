/* Scroll experience: inertial smooth scroll (mouse wheel), parallax layers,
   sections that scale in, and a hero that recedes. Touch scrolling stays native. */
(()=>{
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(calm)return;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const root=document.documentElement;

/* 1. inertial wheel scrolling (desktop mouse only) */
if(matchMedia('(pointer:fine)').matches){
 root.classList.add('sm');
 let target=scrollY,cur=scrollY,running=false;
 const max=()=>root.scrollHeight-innerHeight;
 const tick=()=>{cur+=(target-cur)*.1;if(Math.abs(target-cur)<.5){cur=target;running=false}scrollTo(0,cur);if(running)requestAnimationFrame(tick)};
 const go=()=>{if(!running){running=true;cur=scrollY;requestAnimationFrame(tick)}};
 addEventListener('wheel',e=>{
  if(e.ctrlKey||e.defaultPrevented||root.classList.contains('modal-open')||e.target.closest('textarea,select,input[type=range],nav.top.open'))return;
  e.preventDefault();
  if(!running)target=scrollY;
  target=clamp(target+e.deltaY*(e.deltaMode===1?16:1),0,max());go()},{passive:false});
 addEventListener('scroll',()=>{if(!running){target=cur=scrollY}},{passive:true});
 document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a||e.defaultPrevented)return;const id=a.getAttribute('href').slice(1),el=id&&document.getElementById(id);if(!el)return;e.preventDefault();target=clamp(el.getBoundingClientRect().top+scrollY-20,0,max());go()});
}

/* 2. layers */
const par=[['.xhero .scene',.07],['.page-hero h1',.1],['.bcopy',.05],['.flow>div',.08],['.concept .plan',-.04],['.mock',.03]]
 .flatMap(([s,k])=>$$(s).map(el=>({el,k})));
const grow=$$('.belt,.flow,.ba,.stage,.concept,.check,.orbit');
const xh=$('.xhero'),xin=$('.xin');
const hz=$('.hz');

/* 3. stacked reveals (homepage): each section stops at the end of its content
      and the next one slides over it */
const main=$('main');
if(xh&&main){
 const kids=[...main.children].slice(1);
 const sticky=kids.filter(el=>el.matches('section.wrap')&&!el.querySelector('.stack,.say')&&el.id!=='about');
 kids.forEach(el=>el.classList.add('lay'));
 sticky.forEach((el,i)=>{el.classList.add('cover');if(i%2)el.classList.add('alt')});
 const place=()=>sticky.forEach(el=>{el.style.top=Math.min(0,innerHeight-el.offsetHeight)+'px'});
 place();addEventListener('resize',place);document.fonts&&document.fonts.ready.then(place);
 const ro=new ResizeObserver(place);sticky.forEach(el=>ro.observe(el));
 const dim=()=>sticky.forEach(el=>{const nx=el.nextElementSibling;if(!nx)return;const t=nx.getBoundingClientRect().top,vh=innerHeight,p=clamp(1-t/vh);
  const stuck=el.getBoundingClientRect().bottom<=vh+2;const k=stuck?p:0;el.style.scale=1-k*.05;el.style.filter=k>0?`brightness(${1-k*.3})`:'';el.style.transformOrigin='50% 0'});
 addEventListener('scroll',dim,{passive:true});dim();
}
let ticking=false;
function frame(){
 const vh=innerHeight,y=scrollY;
 par.forEach(({el,k})=>{const r=el.getBoundingClientRect();if(r.bottom<-200||r.top>vh+200)return;el.style.translate=`0 ${((r.top+r.height/2)-vh/2)*-k}px`});
 grow.forEach(el=>{const r=el.getBoundingClientRect();if(r.bottom<-100||r.top>vh+100)return;const k=clamp((vh-r.top)/(vh*.55));el.style.scale=.9+.1*k;el.style.transformOrigin='50% 100%'});
 if(xh){const k=clamp(y/(vh*.9));xh.style.scale=1-k*.07;xh.style.transformOrigin='50% 0';xh.style.borderRadius=(32+k*40)+'px';xin.style.opacity=1-k*.85}
 ticking=false}
const req=()=>{if(!ticking){ticking=true;requestAnimationFrame(frame)}};
addEventListener('scroll',req,{passive:true});addEventListener('resize',req);frame();
})();
