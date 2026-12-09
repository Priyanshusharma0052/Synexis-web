/* Hero background videos (3, changeable) and the sticky services story */
(()=>{
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---- hero slider ---- */
const hero=document.getElementById('xhero');
if(hero){
 const vids=$$('.vh-v',hero),dots=$$('.vh-dots button',hero),caps=$$('.vh-cap span',hero);let cur=0,timer;
 const show=i=>{
  cur=(i+vids.length)%vids.length;
  vids.forEach((v,k)=>{const on=k===cur;v.classList.toggle('on',on);
   if(on){if(!v.src&&v.dataset.src)v.src=v.dataset.src;v.currentTime=0;if(!calm)v.play().catch(()=>{})}else v.pause()});
  dots.forEach((d,k)=>{k===cur?d.setAttribute('aria-current','true'):d.removeAttribute('aria-current')});
  caps.forEach((c,k)=>c.classList.toggle('on',k===cur));
  clearTimeout(timer);if(!calm)timer=setTimeout(()=>show(cur+1),7500);
  const nx=vids[(cur+1)%vids.length];if(nx&&!nx.src&&nx.dataset.src){nx.preload='auto';nx.src=nx.dataset.src}
 };
 vids.forEach((v,k)=>v.addEventListener('ended',()=>{if(k===cur)show(cur+1)}));
 dots.forEach((d,k)=>d.onclick=()=>show(k));
 $$('.vh-arrow',hero).forEach(a=>a.onclick=()=>show(cur+ +a.dataset.dir));
 document.addEventListener('visibilitychange',()=>{if(document.hidden){vids[cur].pause();clearTimeout(timer)}else show(cur)});
 if('IntersectionObserver'in window)new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting){vids[cur].pause();clearTimeout(timer)}else if(!calm){vids[cur].play().catch(()=>{});clearTimeout(timer);timer=setTimeout(()=>show(cur+1),7500)}}),{threshold:.15}).observe(hero);
 show(0);
}

/* ---- sticky services: left stays, right scrolls ---- */
const ss=document.querySelector('.ss');
if(ss&&'IntersectionObserver'in window){
 const copies=$$('.ss-copy',ss),dots=$$('.ss-dots button',ss),items=$$('.ss-item',ss);
 const set=i=>{copies.forEach((c,k)=>c.classList.toggle('on',k===i));dots.forEach((d,k)=>d.classList.toggle('on',k===i))};
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)set(+e.target.dataset.i)}),{rootMargin:'-42% 0px -48% 0px'});
 items.forEach(it=>io.observe(it));
 dots.forEach(d=>d.onclick=()=>{const t=document.getElementById('svc-'+d.dataset.go);t&&t.scrollIntoView({behavior:calm?'auto':'smooth',block:'center'})});
}
})();
