/* Showcase: tab groups, and reels that play on hover / tap / when in view */
(()=>{
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
$$('[role=tablist]').forEach(list=>{
 const tabs=$$('[role=tab]',list),panel=t=>document.getElementById(t.getAttribute('aria-controls'));
 const pick=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);panel(x).hidden=!on});$$('video',document).forEach(v=>v.pause())};
 tabs.forEach((t,i)=>{t.onclick=()=>pick(t);t.onkeydown=e=>{const k={ArrowRight:1,ArrowLeft:-1}[e.key];if(!k)return;const n=tabs[(i+k+tabs.length)%tabs.length];n.focus();pick(n)}})});
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const play=v=>{if(calm)return;if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.parentNode.classList.add('on')).catch(()=>{})};
const stop=v=>{v.pause();v.parentNode.classList.remove('on')};
$$('.sc-reel .vid').forEach(box=>{const v=box.querySelector('video');
 box.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')play(v)});box.addEventListener('pointerleave',()=>stop(v));
 box.addEventListener('click',()=>v.paused?play(v):stop(v))});
if('IntersectionObserver'in window&&matchMedia('(pointer:coarse)').matches){const io=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target.querySelector('video');e.isIntersecting?play(v):stop(v)}),{threshold:.7});$$('.sc-reel .vid').forEach(b=>io.observe(b))}
})();
