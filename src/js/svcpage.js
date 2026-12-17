(function(){var p=document.querySelector('.svp');if(!p)return;
var els=p.querySelectorAll('.sv-card,.sv-plan,.sv-rv blockquote,.sv-chips span,.sv-tl li,.sv-stats>div,.sv-faq details,.sv-cta,.sv-hero .sv-copy>*');
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.15});
els.forEach(function(el){el.classList.add('rvx');io.observe(el)});
p.querySelectorAll('.sv-stats b').forEach(function(b){var m=b.textContent.match(/^(\d+)(.*)$/);if(!m||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var n=+m[1],s=m[2],t0=null;var o=new IntersectionObserver(function(e){if(!e[0].isIntersecting)return;o.disconnect();
(function f(t){t0=t0||t;var q=Math.min(1,(t-t0)/1200);b.textContent=Math.round(n*q)+s;if(q<1)requestAnimationFrame(f)})(performance.now())});o.observe(b)});
})();
