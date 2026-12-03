/* Shared motion: loader, transitions, reveals, scroll scenes, cursor */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));

/* open pages straight from disk too */
if(location.protocol==='file:')$$('a[href]').forEach(a=>{const h=a.getAttribute('href');if(!/^(https?:|mailto:|tel:|#)/.test(h))a.setAttribute('href',h.replace(/(^|\/)(?=(#.*)?$)/,'$1index.html'))});

/* logo: saved copy, then the live site, then text */
$$('.brand img').forEach(img=>{const next=()=>{if(img.dataset.remote){img.src=img.dataset.remote;delete img.dataset.remote}else img.replaceWith('Synexis')};img.onerror=next;if(img.complete&&!img.naturalWidth)next()});

/* loader, on every load: words cycle, counter climbs, panels split open */
const L=$('.loader');
const ready=()=>document.body.classList.remove('wait-load');
const seen=document.documentElement.classList.contains('seen');
if(L){if(calm||seen){L.remove();ready()}
 else{
  const words=$$('.loader .words'),ns=$$('.loader .n'),bars=$$('.loader .line i');
  const set=i=>words.forEach(w=>{const b=[...w.children];b.forEach((x,k)=>{x.classList.toggle('out',k<i);x.classList.toggle('in',k===i)})});
  const D=2600,t0=performance.now();let shown=-1;
  try{sessionStorage.setItem('syn-intro','1')}catch(e){}
  setTimeout(ready,6500);
  (function f(t){const k=clamp((t-t0)/D),e=1-Math.pow(1-k,2.2),n=Math.round(e*100);
   ns.forEach(x=>x.textContent=n);bars.forEach(x=>x.style.transform=`scaleX(${e})`);
   const w=Math.min(4,Math.floor(k*5.2));if(w!==shown){shown=w;set(w)}
   if(k<1)requestAnimationFrame(f);
   else setTimeout(()=>{L.classList.add('done');setTimeout(ready,450);setTimeout(()=>L.remove(),1200)},350)})(t0)}}

/* page transition */
const cur_=$('.curtain');
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a||e.defaultPrevented||calm||e.metaKey||e.ctrlKey||e.shiftKey||a.target||e.button)return;const u=new URL(a.href);if(!/^(https?|file):$/.test(u.protocol)||u.origin!==location.origin||u.pathname===location.pathname)return;e.preventDefault();cur_.classList.add('go');setTimeout(()=>location.href=a.href,450)});
addEventListener('pageshow',()=>cur_.classList.remove('go'));

/* mobile menu */
const mb=$('.menu'),nv=$('nav.top');
mb.onclick=()=>mb.setAttribute('aria-expanded',nv.classList.toggle('open'));
nv.addEventListener('click',()=>{nv.classList.remove('open');mb.setAttribute('aria-expanded',false)});

const closeMenu=()=>{nv.classList.remove('open');mb.setAttribute('aria-expanded',false)};
addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu()});
document.addEventListener('pointerdown',e=>{if(!e.target.closest('header.bar'))closeMenu()});

/* split headings into letters */
$$('.split').forEach(h=>{let i=0;const text=h.textContent;h.setAttribute('aria-label',text);h.innerHTML=text.split(' ').map(w=>`<span class="wd" aria-hidden="true">${[...w].map(c=>`<span class="ch" style="--i:${i++}">${c==='&'?'&amp;':c}</span>`).join('')}</span>`).join(' ')});

/* reveal on scroll: only hide what starts below the screen */
if(!calm){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.remove('wait');io.unobserve(e.target)}}),{threshold:.08});
 $$('.rv,.split').forEach(el=>{if(el.getBoundingClientRect().top>innerHeight*.9||el.closest('.page-hero')){el.classList.add('wait');io.observe(el)}})}

/* counters */
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);if(calm)return;const end=+e.target.dataset.n,t0=performance.now();(function f(t){const k=clamp((t-t0)/1400);e.target.textContent=Math.round(end*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f)})(t0)}));
$$('[data-n]').forEach(n=>cio.observe(n));

/* spotlight, tilt */
$$('.tile,.box').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;c.style.setProperty('--mx',x+'px');c.style.setProperty('--my',y+'px');if(!calm&&e.pointerType==='mouse')c.style.transform=`perspective(800px) rotateY(${(x/r.width-.5)*10}deg) rotateX(${(.5-y/r.height)*10}deg)`});c.addEventListener('pointerleave',()=>c.style.transform='')});

/* cursor and magnetic buttons */
if(matchMedia('(pointer:fine)').matches&&!calm){const c=$('.cur');let x=0,y=0,tx=0,ty=0;
 addEventListener('pointermove',e=>{tx=e.clientX;ty=e.clientY;c.style.opacity=1;c.style.visibility='visible';c.classList.toggle('big',!!e.target.closest('a,button,summary,[data-detail]'))});
 (function f(){x+=(tx-x)*.2;y+=(ty-y)*.2;c.style.transform=`translate(${x}px,${y}px)`;requestAnimationFrame(f)})();
 $$('.mag').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.25}px,${(e.clientY-r.top-r.height/2)*.35}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')})}

/* chips */
$$('.chips button').forEach(b=>b.onclick=()=>b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true'));

/* word-by-word text */
const say=$$('.say').map(p=>{p.innerHTML=p.textContent.split(' ').map(w=>`<span>${w}</span>`).join(' ');return p});

/* orbit of tools */
const orb=$('.orbit'),ot=orb?[...orb.querySelectorAll('span')]:[];
function orbit(t){const w=orb.clientWidth,h=orb.clientHeight;ot.forEach((s,i)=>{const ring=i%2,a=i/ot.length*Math.PI*2+t*(ring?-.00022:.00016),rx=w*(ring?.27:.4),ry=h*(ring?.24:.39),z=(Math.sin(a)+1)/2;s.style.transform=`translate(-50%,-50%) translate(${Math.cos(a)*rx}px,${Math.sin(a)*ry}px) scale(${.75+z*.35})`;s.style.opacity=.55+z*.45})}

/* marquees + scroll scenes */
const tracks=$$('.track');tracks.forEach(t=>t.innerHTML=t.innerHTML.repeat(4));
const cards=$$('.card'),bar=$('.progress'),head=$('header.bar'),hz=$('.hz'),rail=$('.hz .rail'),steps=$$('.steps');
/* phones and tablets swipe the cards; wide screens scroll them sideways */
const swipe=matchMedia('(max-width:860px), (max-height:620px)');
const sizeHz=()=>{if(!hz||calm)return;if(swipe.matches){hz.style.height='';rail.style.transform=''}else hz.style.height=(rail.scrollWidth-innerWidth+innerHeight)+'px'};
sizeHz();addEventListener('resize',sizeHz);document.fonts&&document.fonts.ready.then(sizeHz);
/* keyboard users: bring a focused card into view */
rail&&rail.addEventListener('focusin',e=>{if(!calm&&!swipe.matches)scrollTo(0,hz.offsetTop+e.target.closest('.tile').offsetLeft)});
let last=scrollY,vel=0,off=0;
(function frame(t){
 const y=scrollY,vh=innerHeight,d=y-last;vel+=(d-vel)*.1;last=y;
 bar.style.transform=`scaleX(${clamp(y/(document.documentElement.scrollHeight-vh||1))})`;
 if(Math.abs(d)>3)head.classList.toggle('hide',d>0&&y>300&&!nv.classList.contains('open'));
 say.forEach(p=>{const r=p.getBoundingClientRect(),k=clamp((vh*.85-r.top)/(r.height+vh*.35));[...p.children].forEach((s,i,a)=>s.classList.toggle('on',i<k*a.length))});
 steps.forEach(s=>{const r=s.getBoundingClientRect();s.style.setProperty('--p',calm?1:clamp((vh*.7-r.top)/r.height))});
 if(orb)orbit(calm?0:t||0);
 if(!calm){off+=.7+Math.abs(vel)*.35;
  tracks.forEach(el=>{const q=el.scrollWidth/4,m=off%q;el.style.transform=`translateX(${el.dataset.dir<0?-m:m-q}px) skewX(${clamp(vel*.15,-8,8)}deg)`});
  if(hz&&!swipe.matches){const r=hz.getBoundingClientRect();rail.style.transform=`translateX(${-clamp(-r.top/(r.height-vh))*(rail.scrollWidth-innerWidth)}px)`}
  cards.forEach((c,i)=>{const n=cards[i+1];if(n)c.style.transform=`scale(${1-clamp(1-(n.getBoundingClientRect().top-c.getBoundingClientRect().top)/c.offsetHeight)*.05})`});
 }
 requestAnimationFrame(frame);
})();

/* enquiry form: opens an email draft (no server) */
const form=$('#form');
if(form){const v=id=>$('#'+id).value,st=$('#status');
 const q=new URLSearchParams(location.search).get('service');if(q)$('#fs').value=q;
 const msg=()=>`Name: ${v('fn')}\nEmail: ${v('fe')}\nPhone: ${v('fp')}\nService: ${v('fs')}\n\n${v('fm')}`;
 form.addEventListener('submit',e=>{e.preventDefault();location.href=`mailto:synexistechnologies@gmail.com?subject=${encodeURIComponent('Enquiry: '+v('fs'))}&body=${encodeURIComponent(msg())}`;st.textContent='Send the draft from your email app. If nothing opened, use Copy message and email it to synexistechnologies@gmail.com.'});
 $('#copy').onclick=()=>{const fail=()=>{$('#fm').value=msg();$('#fm').select();st.textContent='Press Ctrl or Cmd + C to copy.'};navigator.clipboard?navigator.clipboard.writeText(msg()).then(()=>st.textContent='Message copied.',fail):fail()};
}
})();
