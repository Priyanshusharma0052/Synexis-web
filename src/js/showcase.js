/* Showcase: tab groups, and reels that play on hover / tap / when in view */
(()=>{
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
$$('[role=tablist]').forEach(list=>{
 const tabs=$$('[role=tab]',list),panel=t=>document.getElementById(t.getAttribute('aria-controls'));
 const pick=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);panel(x).hidden=!on});$$('.sc-reel video').forEach(v=>v.pause())};
 tabs.forEach((t,i)=>{t.onclick=()=>pick(t);t.onkeydown=e=>{const k={ArrowRight:1,ArrowLeft:-1}[e.key];if(!k)return;const n=tabs[(i+k+tabs.length)%tabs.length];n.focus();pick(n)}})});
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const play=v=>{if(calm)return;if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.parentNode.classList.add('on')).catch(()=>{})};
const stop=v=>{v.pause();v.parentNode.classList.remove('on')};
$$('.sc-reel .vid').forEach(box=>{const v=box.querySelector('video');
 box.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')play(v)});box.addEventListener('pointerleave',()=>stop(v));
 box.addEventListener('click',()=>v.paused?play(v):stop(v))});
if('IntersectionObserver'in window&&matchMedia('(pointer:coarse)').matches){const io=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target.querySelector('video');e.isIntersecting?play(v):stop(v)}),{threshold:.7});$$('.sc-reel .vid').forEach(b=>io.observe(b))}

/* Self-hosted reel strip: load video bytes only when a card approaches the viewport.
   This keeps the page fast while each visible reel still starts silently on its own. */
if('IntersectionObserver'in window){
 const ig=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){if(!v.src){v.src=v.dataset.src;v.load()}v.play().catch(()=>{})}else v.pause()}),{rootMargin:'180px 0px',threshold:.35});
 $$('.ig-reel video').forEach(v=>ig.observe(v));
}

/* ---- horizontal rows: move by themselves, and can be dragged / swiped / wheel-scrolled. Loop forever. ----
   Notes for phones: movement is time-based (same speed at 60 or 120 Hz), it is NOT switched off by "reduce motion"
   or battery-saver settings (it is slow and stops the moment you touch), and it resumes by itself ~2 s after
   a touch, even if the browser cancelled the touch to scroll the page. */
(()=>{
const rows=$$('.trow');rows.forEach(r=>{const t=r.querySelector('.track');if(t&&!t.dataset.x3){t.dataset.x3=1;t.innerHTML=t.innerHTML.repeat(3)}});
const lanes=[...$$('.lane'),...rows];if(!lanes.length)return;
const SPEED=34; /* pixels per second */
const st=lanes.map(lane=>{
 const tr=lane.querySelector('.ltrack,.track'),isRow=lane.classList.contains('trow');
 const rev=isRow?+tr.dataset.dir>0:lane.classList.contains('rev');
 const o={lane,tr,dir:rev?-1:1,pos:0,vis:false,hold:0,hover:false,down:false,moved:0,sx:0,sl:0,ready:false};
 const third=()=>tr.scrollWidth/3;o.third=third;
 new IntersectionObserver(e=>o.vis=e[0].isIntersecting,{rootMargin:'120px'}).observe(lane);
 const touchHold=()=>{o.hold=performance.now()+2200};
 lane.addEventListener('scroll',()=>{if(!o.ready)return;const t=third();if(Math.abs(lane.scrollLeft-o.pos)>1.5){o.pos=lane.scrollLeft;if(o.pos>=2*t){o.pos-=t;lane.scrollLeft=o.pos}else if(o.pos<=1){o.pos+=t;lane.scrollLeft=o.pos}}},{passive:true});
 lane.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')o.hover=true});
 lane.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')o.hover=false});
 ['touchstart','touchmove','touchend','touchcancel','pointercancel','wheel'].forEach(n=>lane.addEventListener(n,touchHold,{passive:true}));
 lane.addEventListener('focusin',e=>{if(e.target.matches&&e.target.matches(':focus-visible'))o.hold=performance.now()+4000});
 lane.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button)return;o.down=true;o.moved=0;o.sx=e.clientX;o.sl=lane.scrollLeft});
 addEventListener('pointermove',e=>{if(!o.down)return;const dx=e.clientX-o.sx;o.moved=Math.max(o.moved,Math.abs(dx));if(o.moved>5)lane.classList.add('drag');lane.scrollLeft=o.sl-dx});
 addEventListener('pointerup',()=>{if(!o.down)return;o.down=false;lane.classList.remove('drag');o.hold=performance.now()+1500});
 lane.addEventListener('click',e=>{if(o.moved>5){e.stopPropagation();e.preventDefault();o.moved=0}},true);
 return o});
const start=()=>{st.forEach(o=>{const t=o.third();if(!t)return;o.pos=o.dir<0?t:0;o.lane.scrollLeft=o.pos;o.ready=true})};
let last=performance.now();
const frame=now=>{const dt=Math.min(.1,(now-last)/1000);last=now;
 for(const o of st){if(!o.ready){if(o.third()>0)start();continue}
  if(!o.vis||o.hover||o.down||now<o.hold)continue;
  o.pos+=o.dir*SPEED*dt;const t=o.third();if(o.pos>=2*t)o.pos-=t;else if(o.pos<=0)o.pos+=t;o.lane.scrollLeft=o.pos}
 requestAnimationFrame(frame)};
addEventListener('load',start);requestAnimationFrame(frame);
})();
})();
