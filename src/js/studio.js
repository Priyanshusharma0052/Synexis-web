/* Homepage interactions: hero illustrations, industry concepts, compare slider, self-check */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* hero: rotate through the four services */
const hero=$('#xhero'),views=$$('.view'),tabs=$$('#tabs button'),roll=$('#roll');
/* word shown with each illustration: websites, SEO, social, ads */
const order=['get chosen.','get found.','get shared.','win leads.'];
let cur=0,t=0,last=performance.now(),hold=false,seen=true,swapId;
roll.textContent=order[0];
function show(i){cur=i;t=0;views.forEach((v,k)=>v.classList.toggle('on',k===i));tabs.forEach((b,k)=>{b.setAttribute('aria-pressed',k===i);b.style.setProperty('--t',calm?1:0)});
 clearTimeout(swapId);if(calm){roll.textContent=order[i];return}
 roll.classList.add('out');swapId=setTimeout(()=>{roll.textContent=order[i];roll.className='pre';roll.offsetWidth;roll.className=''},380)}
tabs.forEach((b,i)=>b.onclick=()=>show(i));
const world=$('#world');
hero.addEventListener('pointermove',e=>{if(calm||e.pointerType!=='mouse')return;const r=hero.getBoundingClientRect();world.style.setProperty('--ry',((e.clientX-r.left)/r.width-.7)*22+'deg');world.style.setProperty('--rx',(.5-(e.clientY-r.top)/r.height)*14+'deg')});
$('#tabs').addEventListener('focusin',()=>hold=true);$('#tabs').addEventListener('focusout',()=>hold=false);
new IntersectionObserver(e=>seen=e[0].isIntersecting).observe(hero);

/* hero background: connected points */
const cv=$('#net'),g=cv.getContext('2d');let w=0,h=0,m=[-999,-999],pts=[];
function size(){const r=cv.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,1.5);w=r.width;h=r.height;cv.width=w*d;cv.height=h*d;g.setTransform(d,0,0,d,0,0);const n=Math.min(80,Math.round(w*h/12000));pts=Array.from({length:n},(_,i)=>[(i*137.5)%w,(i*91.7)%h,Math.sin(i*7)*.25,Math.cos(i*3)*.25])}
function net(){g.clearRect(0,0,w,h);pts.forEach((p,i)=>{p[0]=(p[0]+p[2]+w)%w;p[1]=(p[1]+p[3]+h)%h;g.fillStyle='#aab6ff66';g.fillRect(p[0],p[1],2,2);
 for(let j=i+1;j<pts.length;j++){const q=pts[j],d=Math.hypot(p[0]-q[0],p[1]-q[1]);if(d<105){g.strokeStyle=`rgba(140,160,255,${(1-d/105)*.22})`;g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(q[0],q[1]);g.stroke()}}
 const d=Math.hypot(p[0]-m[0],p[1]-m[1]);if(d<170){g.strokeStyle=`rgba(255,107,61,${1-d/170})`;g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(...m);g.stroke()}})}
hero.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();m=[e.clientX-r.left,e.clientY-r.top]});hero.addEventListener('pointerleave',()=>m=[-999,-999]);
new ResizeObserver(()=>{size();net()}).observe(hero);
if(!calm)(function loop(now){const d=Math.min(now-last,100);last=now;if(seen){net();if(!hold){t+=d/5500;tabs[cur].style.setProperty('--t',Math.min(t,1));if(t>=1)show((cur+1)%views.length)}}requestAnimationFrame(loop)})(last);
else tabs[0].style.setProperty('--t',1);

/* industry concepts */
const ideas=JSON.parse($('#ideas').textContent),box=$('#concept');
$$('.pick button').forEach(b=>b.onclick=()=>{const k=b.dataset.ind,d=ideas[k];$$('.pick button').forEach(x=>x.setAttribute('aria-pressed',x===b));
 const fill=(el,xs,tag)=>{el.replaceChildren(...xs.map(x=>{const n=document.createElement(tag);n.textContent=x;return n}))};
 box.classList.remove('swap');box.style.setProperty('--tone',d.c);$('#cind').textContent=k;$('#ch').textContent=d.h;$('#cb').textContent=d.b;fill($('#cc'),d.w,'div');fill($('#cw'),d.w,'li');fill($('#cm'),d.m,'li');box.offsetWidth;box.classList.add('swap')});

/* compare slider: eases in once, then follows the handle */
const ba=$('#ba'),range=$('#barange');let touched=false;
range.addEventListener('input',()=>{touched=true;ba.style.setProperty('--cut',range.value+'%')});
if(!calm){const io=new IntersectionObserver(e=>{if(!e[0].isIntersecting)return;io.disconnect();const s=performance.now();(function f(n){if(touched)return;const k=Math.min((n-s)/2200,1),v=50+Math.sin(k*Math.PI*2)*32;ba.style.setProperty('--cut',v+'%');if(k<1)requestAnimationFrame(f)})(s)},{threshold:.5});io.observe(ba)}

/* self-check */
const checks=$$('.check input'),cta=$('#hcta'),base=cta.getAttribute('href');
function score(){const yes=checks.filter(c=>c.checked).length,missing=checks.find(c=>!c.checked);$('#num').textContent=yes;$('#ring').style.setProperty('--k',yes/checks.length*100);
 $('#advice').textContent=!yes?'Tick the items that apply to see where to start.':!missing?'You have ticked every item. Ask us about your next growth step.':`A place to start: “${missing.parentNode.textContent.trim()}” is not ticked yet. Related service: ${missing.dataset.s}.`;
 cta.setAttribute('href',yes&&missing?base+(base.includes('?')?'&':'?')+'service='+encodeURIComponent(missing.dataset.s):base)}
checks.forEach(c=>c.addEventListener('change',score));score();
})();

/* phone story: scroll drives the screens, phone turn and bubbles */
(()=>{
const ps=document.querySelector('#ps');if(!ps)return;
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const scr=[...ps.querySelectorAll('.scr')],cap=[...ps.querySelectorAll('.cap2')],dots=[...ps.querySelectorAll('.psdots i')],bub=[...ps.querySelectorAll('.bub')],ph=ps.querySelector('#handset');
let vis=false,cur=-1;
new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(ps);
function upd(){const r=ps.getBoundingClientRect(),k=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight||1))),i=Math.min(scr.length-1,Math.floor(k*scr.length));
 if(i!==cur){cur=i;[scr,cap,bub].forEach(a=>a.forEach((x,j)=>x.classList.toggle('on',j===i)));dots.forEach((d,j)=>d.classList.toggle('on',j<=i))}
 ph.style.setProperty('--ry',(-16+k*32)+'deg');ph.style.setProperty('--rx',(6-Math.sin(k*Math.PI)*8)+'deg');ph.style.setProperty('--rz',(Math.sin(k*Math.PI*2)*3)+'deg')}
if(calm){scr[0].classList.add('on');cap[0].classList.add('on')}
else{upd();(function f(){if(vis)upd();requestAnimationFrame(f)})()}
})();

/* letter reveal driven by scroll */
(()=>{const lt=document.querySelector('#lt');if(!lt)return;
const v=document.querySelector('#ltv'),m=document.querySelector('#ltmask'),S=document.querySelector('#ltS'),cap=document.querySelector('#ltcap'),hint=document.querySelector('#lthint'),play=document.querySelector('#ltplay');
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const manual=()=>{v.controls=true;play.hidden=false};
play.addEventListener('click',()=>v.play().catch(manual));
v.addEventListener('playing',()=>{play.hidden=true});
v.addEventListener('error',()=>{play.textContent='Brand film unavailable';play.disabled=true;play.hidden=false});
if(calm){v.controls=true;return}
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=t=>1-Math.pow(1-clamp(t),3);
let vis=false;new IntersectionObserver(e=>{vis=e[0].isIntersecting;if(vis){v.play().catch(manual)}else v.pause()},{threshold:.01}).observe(lt);
const MAX=Math.log(34);
function frame(){if(vis){const r=lt.getBoundingClientRect(),k=clamp(-r.top/(r.height-innerHeight||1));
 const g=clamp(k/.56);S.style.transform=`scale(${Math.exp(MAX*g*g*(3-2*g)*1)})`;
 m.style.opacity=1-ease((k-.5)/.16);hint.style.opacity=1-clamp(k/.06);
 const c=ease((k-.7)/.15);cap.style.opacity=c;cap.style.transform=`translateY(${(1-c)*40}px)`;
 v.style.transform=`scale(${1+(1-ease((k-.45)/.4))*.08})`;v.style.filter=`brightness(${.74+.26*ease((k-.42)/.3)})`}
 requestAnimationFrame(frame)}
frame();})();
