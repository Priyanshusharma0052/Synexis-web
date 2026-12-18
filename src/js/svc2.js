(function(){var p=document.querySelector('.sp');if(!p)return;
var calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.12});
p.querySelectorAll('.rv,.sstage,.sp-stats,.stair,.git,.rings,.loop,.road,.orbit,.term').forEach(function(el){io.observe(el)});
function count(b){var n=+b.dataset.n,t0=null,s=b.textContent;if(calm){b.textContent=n.toLocaleString('en-IN');return}
requestAnimationFrame(function f(t){t0=t0||t;var q=Math.min(1,(t-t0)/1600);q=1-Math.pow(1-q,3);b.textContent=Math.round(n*q).toLocaleString('en-IN');if(q<1)requestAnimationFrame(f)})}
var co=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){count(x.target);co.unobserve(x.target)}})},{threshold:.4});
p.querySelectorAll('b[data-n]').forEach(function(b){co.observe(b)});
// tilt + glow on cards
p.querySelectorAll('.tilt').forEach(function(c){c.addEventListener('mousemove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.setProperty('--rx',(-y*6)+'deg');c.style.setProperty('--ry',(x*8)+'deg');c.style.setProperty('--mx',(x+.5)*100+'%');c.style.setProperty('--my',(y+.5)*100+'%')});c.addEventListener('mouseleave',function(){c.style.setProperty('--rx','0deg');c.style.setProperty('--ry','0deg')})});
// spatial UI: pointer-driven depth for stages and the hero form; tilt for cards
if(!calm&&matchMedia('(hover:hover) and (min-width:901px)').matches){
p.querySelectorAll('.sstage').forEach(function(s){var raf;s.addEventListener('mousemove',function(e){var r=s.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;cancelAnimationFrame(raf);raf=requestAnimationFrame(function(){s.style.setProperty('--px',(x*2).toFixed(3));s.style.setProperty('--py',(y*2).toFixed(3));s.style.setProperty('--gx',(x+.5)*100+'%');s.style.setProperty('--gy',(y+.5)*100+'%')})});s.addEventListener('mouseleave',function(){s.style.setProperty('--px',0);s.style.setProperty('--py',0)})});
var fm=p.querySelector('.sp-form');if(fm){fm.addEventListener('mousemove',function(e){var r=fm.getBoundingClientRect();fm.style.setProperty('--fx',((e.clientX-r.left)/r.width-.5).toFixed(3));fm.style.setProperty('--fy',((e.clientY-r.top)/r.height-.5).toFixed(3))});fm.addEventListener('mouseleave',function(){fm.style.setProperty('--fx',0);fm.style.setProperty('--fy',0)})}
p.querySelectorAll('.kpi,.fc,.ic,.bt,.cp,.side,.sp-stats>div,.rvs2 blockquote,.pn:not(.hot)').forEach(function(c){if(c.classList.contains('tilt'))return;c.classList.add('tilt');c.addEventListener('mousemove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.setProperty('--rx',(-y*7)+'deg');c.style.setProperty('--ry',(x*9)+'deg')});c.addEventListener('mouseleave',function(){c.style.setProperty('--rx','0deg');c.style.setProperty('--ry','0deg')})})}
// progress bar + background parallax
var bar=p.querySelector('.sp-prog'),bg=p.querySelector('.sp-bg svg');
addEventListener('scroll',function(){var h=document.documentElement,q=h.scrollTop/(h.scrollHeight-h.clientHeight||1);bar.style.transform='scaleX('+q+')';if(bg&&!calm)bg.style.transform='translateY('+(-h.scrollTop*.08)+'px)'},{passive:true});
// hero form
var f=p.querySelector('.sp-form');if(f){function msg(){var d=new FormData(f);return 'Hi Synexis, I am interested in '+f.dataset.svc+'.\nName: '+d.get('name')+'\nPhone: '+d.get('phone')+(d.get('email')?'\nEmail: '+d.get('email'):'')+'\n'+(d.get('msg')||'')}
f.onsubmit=function(e){e.preventDefault();location.href='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent(f.dataset.svc+' enquiry')+'&body='+encodeURIComponent(msg())};
f.querySelector('.sp-wa').onclick=function(e){e.preventDefault();window.open('https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(msg()),'_blank','noopener')}}
})();
