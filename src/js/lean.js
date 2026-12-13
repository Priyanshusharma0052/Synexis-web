/* Hero background videos (3, changeable) and the sticky services story */
(()=>{
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.documentElement.classList.add('js');

/* ---- hero slider ---- */
const hero=document.getElementById('xhero');
if(hero&&hero.querySelector('.vh-v')){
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
/* ---- scroll reveals (cards, words, lines) ---- */
const rise=$$('[data-rise],.words,.fline,.ss-item .ss-cards li');
$$('.ss-cards').forEach(ul=>$$('li',ul).forEach((li,k)=>li.style.setProperty('--k',k)));
$$('[data-rise]').forEach((el,k)=>{if(!el.style.getPropertyValue('--d'))el.style.setProperty('--d',(k%4)*.08+'s')});
if('IntersectionObserver'in window){
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.2,rootMargin:'0px 0px -6% 0px'});
 $$('[data-rise],.words,.fline').forEach(el=>io.observe(el));
}else $$('[data-rise],.words,.fline').forEach(el=>el.classList.add('in'));

/* ---- services timeline: line fills as you scroll, nodes light up ---- */
const list=document.querySelector('.ss-list');
if(list){
 const items=$$('.ss-item',list);
 const upd=()=>{
  const r=list.getBoundingClientRect(),mid=innerHeight*.5;
  list.style.setProperty('--p',Math.max(0,Math.min(1,(mid-r.top)/r.height)).toFixed(3));
  let cur=-1;items.forEach((it,k)=>{const b=it.getBoundingClientRect(),c=b.top+b.height/2;it.classList.toggle('done',c<mid+40);if(b.top<mid&&b.bottom>mid)cur=k});
  items.forEach((it,k)=>it.classList.toggle('is-cur',k===cur));
 };
 addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});addEventListener('resize',upd);upd();
}

/* ---- back to top ---- */
$$('.ftop').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();scrollTo({top:0,behavior:calm?'auto':'smooth'})}));

/* ---- card spotlight and tilt that follow the cursor ---- */
if(matchMedia('(pointer:fine)').matches&&!calm){
 $$('.ss-cards li').forEach(li=>li.addEventListener('pointermove',e=>{const r=li.getBoundingClientRect();li.style.setProperty('--mx',(e.clientX-r.left)+'px');li.style.setProperty('--my',(e.clientY-r.top)+'px')}));
 $$('.ss-panel').forEach(p=>{p.addEventListener('pointermove',e=>{const r=p.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;p.style.setProperty('--ry',(x*5).toFixed(2)+'deg');p.style.setProperty('--rx',(-y*5).toFixed(2)+'deg')});p.addEventListener('pointerleave',()=>{p.style.setProperty('--ry','0deg');p.style.setProperty('--rx','0deg')})});
}

/* ---- client logos: automatic scroll that also works by hand (drag, wheel/trackpad, touch, arrows) ---- */
const lane=document.querySelector('.cl-lane');
if(lane){
 const tr=lane.firstElementChild;let paused=false,drag=false,sx=0,sl=0,raf=0;
 const third=()=>tr.scrollWidth/3;
 const wrapL=()=>{const w=third();if(lane.scrollLeft>=2*w)lane.scrollLeft-=w;else if(lane.scrollLeft<=0)lane.scrollLeft+=w};
 const step=()=>{if(!paused&&!drag&&!calm){lane.scrollLeft+=.6;wrapL()}raf=requestAnimationFrame(step)};
 lane.scrollLeft=third();
 lane.addEventListener('scroll',wrapL,{passive:true});
 lane.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')paused=true});
 lane.addEventListener('pointerleave',()=>{paused=false});
 lane.addEventListener('focusin',()=>paused=true);lane.addEventListener('focusout',()=>paused=false);
 lane.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;drag=true;sx=e.clientX;sl=lane.scrollLeft;lane.classList.add('drag');lane.setPointerCapture(e.pointerId)});
 lane.addEventListener('pointermove',e=>{if(drag){lane.scrollLeft=sl-(e.clientX-sx);wrapL()}});
 const end=()=>{drag=false;lane.classList.remove('drag')};lane.addEventListener('pointerup',end);lane.addEventListener('pointercancel',end);
 $$('.cl-arrow').forEach(a=>a.onclick=()=>lane.scrollBy({left:+a.dataset.cl*280,behavior:calm?'auto':'smooth'}));
 if('IntersectionObserver'in window)new IntersectionObserver(es=>es.forEach(e=>{cancelAnimationFrame(raf);if(e.isIntersecting)raf=requestAnimationFrame(step)})).observe(lane);else step();
}
})();
