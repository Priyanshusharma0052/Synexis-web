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

/* ---- horizontal rows: automatic, and manual (drag, swipe, wheel, arrows). Loops forever. ---- */
(()=>{
const rows=$$('.trow');rows.forEach(r=>{const t=r.querySelector('.track');if(t&&!t.dataset.x3){t.dataset.x3=1;t.innerHTML=t.innerHTML.repeat(3)}});
const lanes=[...$$('.lane'),...rows];if(!lanes.length)return;
lanes.forEach(lane=>{
 const tr=lane.querySelector('.ltrack,.track'),isRow=lane.classList.contains('trow'),rev=isRow?+tr.dataset.dir>0:lane.classList.contains('rev'),dir=rev?-1:1,third=()=>tr.scrollWidth/3;
 let pos=rev?third():0,paused=false,vis=false,hold=0,sx=0,sl=0,moved=0,down=false;
 const wrap=()=>{const t=third();if(pos>=2*t)pos-=t;else if(pos<=0)pos+=t;lane.scrollLeft=pos};
 const pause=(ms=0)=>{paused=true;clearTimeout(hold);if(ms)hold=setTimeout(()=>paused=false,ms)};
 lane._pause=pause;requestAnimationFrame(()=>{lane.scrollLeft=pos});
 new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(lane);
 lane.addEventListener('scroll',()=>{if(Math.abs(lane.scrollLeft-pos)>1.5){pos=lane.scrollLeft;const t=third();if(pos>=2*t){pos-=t;lane.scrollLeft=pos}else if(pos<=1){pos+=t;lane.scrollLeft=pos}}},{passive:true});
 lane.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')pause()});
 lane.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse'&&!down){paused=false}});
 lane.addEventListener('focusin',()=>pause());lane.addEventListener('focusout',()=>paused=false);
 lane.addEventListener('touchstart',()=>pause(),{passive:true});lane.addEventListener('touchend',()=>pause(2200),{passive:true});
 lane.addEventListener('wheel',()=>pause(1800),{passive:true});
 lane.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button)return;down=true;moved=0;sx=e.clientX;sl=lane.scrollLeft;pause()});
 addEventListener('pointermove',e=>{if(!down)return;const dx=e.clientX-sx;moved=Math.max(moved,Math.abs(dx));if(moved>5)lane.classList.add('drag');lane.scrollLeft=sl-dx});
 addEventListener('pointerup',()=>{if(!down)return;down=false;lane.classList.remove('drag');pause(1500)});
 lane.addEventListener('click',e=>{if(moved>5){e.stopPropagation();e.preventDefault();moved=0}},true);
 if(!calm)(function f(){if(vis&&!paused&&!down){pos+=dir*.6;wrap()}requestAnimationFrame(f)})();
 /* arrows (desktop) */
 const nav=document.createElement('div');nav.className='lane-nav';
 nav.innerHTML='<button type="button" aria-label="Scroll left">←</button><button type="button" aria-label="Scroll right">→</button>';
 const group=isRow?lane.parentNode.querySelectorAll('.trow'):[lane],host=isRow?lane.parentNode:null;
 if(isRow){if(lane!==group[group.length-1])return;host.after(nav)}else lane.after(nav);
 [-1,1].forEach((d,k)=>nav.children[k].onclick=()=>{group.forEach(l=>{l._pause(2500);l.scrollBy({left:d*l.clientWidth*.7,behavior:'smooth'})})});
});
})();
})();
