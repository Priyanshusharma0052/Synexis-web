/* Card pop-ups and the "Know about Synexis" panel.
   Content comes from data.js, which build.py generates from details.py.
   Without JavaScript the cards are still normal links to the contact page. */
(()=>{
const S=window.SYN;
const dlg=document.createElement('dialog');
if(!S||typeof dlg.showModal!=='function')return;
const R=document.body.dataset.r||'';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const img=k=>{const s=S.services.find(x=>x.key===k);return s?`${R}assets/img/services/${s.img}`:''};

dlg.className='dlg';dlg.setAttribute('aria-labelledby','dlgT');
dlg.innerHTML='<div class="dlg-in"><button class="dlg-x" type="button" aria-label="Close">×</button><div class="dlg-body" id="dlgB"></div></div>';
document.body.appendChild(dlg);
const body=dlg.querySelector('#dlgB'),scroller=body;
let current=null;

const tick='<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M7.5 12.5l3 3 6-7" stroke-linecap="round" stroke-linejoin="round"/></svg>';
function moreView(m){
 if(!m)return '';
 return `<h3 class="dlg-h">What you get</h3><ul class="dlg-get">${m.get.map(x=>`<li>${tick}<span>${esc(x)}</span></li>`).join('')}</ul>
 <h3 class="dlg-h">How we work</h3><ol class="dlg-steps">${m.steps.map(([a,b],i)=>`<li><b>${i+1}</b><div><h4>${esc(a)}</h4><p>${esc(b)}</p></div></li>`).join('')}</ol>
 ${m.time?`<p class="dlg-fit"><b>Typical timing</b> ${esc(m.time)}</p>`:''}
 <h3 class="dlg-h">Tools we use</h3><ul class="dlg-chips">${m.tools.map(t=>`<li>${esc(t)}</li>`).join('')}</ul>
 <h3 class="dlg-h">Common questions</h3>${m.faq.map(([q,a])=>`<details class="dlg-q"><summary>${esc(q.trim())}</summary><p>${esc(a)}</p></details>`).join('')}`}
const points=list=>`<ul class="dlg-pts">${list.map(([a,b])=>`<li><b>${esc(a)}</b><span>${esc(b)}</span></li>`).join('')}</ul>`;

function cardView(key,fromAbout){
 const c=S.cards[key];if(!c)return '';
 const pic=c.img?img(c.img):'';
 const href=`${R}contact-us/${c.svc?'?service='+encodeURIComponent(c.svc):''}`;
 return `${fromAbout?'<button class="dlg-back" type="button" data-back>← About Synexis</button>':''}
 ${pic?`<div class="dlg-ph"><img src="${pic}" alt=""></div>`:''}
 <p class="dlg-k">${esc(c.kind)}</p><h2 id="dlgT">${esc(c.title)}</h2><p class="dlg-lead">${esc(c.lead)}</p>
 ${points(c.pts)}
 ${moreView(c.more)}
 ${c.fit?`<p class="dlg-fit"><b>Good for</b> ${esc(c.fit)}</p>`:''}
 <div class="dlg-act"><a class="btn" href="${href}">${c.svc?'Discuss this with us':'Talk to us'} <span aria-hidden="true">→</span></a>${c.page?`<a class="btn ghost" href="${R}${c.page[0]}">${esc(c.page[1])}</a>`:''}</div>`;
}

function aboutView(){
 const a=S.about;
 return `<p class="dlg-k">${esc(a.kind)}</p><h2 id="dlgT">${esc(a.title)}</h2><p class="dlg-lead">${esc(a.lead)}</p>
 <div class="dlg-facts">${a.facts.map(([k,v])=>`<div><small>${esc(k)}</small><b>${esc(v)}</b></div>`).join('')}</div>
 <h3 class="dlg-h">What we do</h3>
 <div class="dlg-svcs">${S.services.map(s=>`<button type="button" class="dlg-svc" data-card="${esc(s.name.toLowerCase())}"><img src="${R}assets/img/services/${s.img}" alt="" width="52" height="52"><span>${esc(s.name)}</span></button>`).join('')}</div>
 <div class="dlg-two"><div><h3 class="dlg-h">Our vision</h3><p>${esc(a.vision)}</p></div><div><h3 class="dlg-h">Our mission</h3><p>${esc(a.mission)}</p></div></div>
 <h3 class="dlg-h">Why businesses work with us</h3>${points(a.why)}
 <div class="dlg-act"><a class="btn" href="${R}contact-us/">Start a conversation <span aria-hidden="true">→</span></a><a class="btn ghost" href="${R}about-us/">Read the full About page</a></div>`;
}

function show(key,fromAbout){
 current=key;
 body.innerHTML=key==='about'?aboutView():cardView(key,fromAbout);
 if(!dlg.open){const root=document.documentElement,sw=innerWidth-root.clientWidth;if(sw>0)root.style.paddingRight=sw+'px';dlg.showModal();root.classList.add('dlg-open')}
 scroller.scrollTop=0;
 const x=dlg.querySelector('.dlg-x');x.focus({preventScroll:true});
}

/* capture phase, so the page-transition handler in motion.js never sees these clicks */
document.addEventListener('click',e=>{
 const know=e.target.closest('[data-know]');
 if(know){e.preventDefault();e.stopPropagation();show('about');return}
 const back=e.target.closest('[data-back]');
 if(back&&dlg.contains(back)){e.preventDefault();show('about');return}
 const card=e.target.closest('[data-card]');
 if(card&&S.cards[card.dataset.card]){e.preventDefault();e.stopPropagation();show(card.dataset.card,dlg.contains(card)&&current==='about')}
},true);

/* links inside the pop-up: close it, then let the normal page transition run */
dlg.addEventListener('click',e=>{
 if(e.target===dlg||e.target.closest('.dlg-x')){dlg.close();return}
 if(e.target.closest('a[href]'))dlg.close();
});
dlg.addEventListener('close',()=>{document.documentElement.classList.remove('dlg-open');document.documentElement.style.paddingRight='';current=null});

/* keyboard: Enter or Space on a card */
document.addEventListener('keydown',e=>{
 if(e.key!=='Enter'&&e.key!==' ')return;
 const card=e.target.closest&&e.target.closest('[data-card][role=button]');
 if(card&&S.cards[card.dataset.card]){e.preventDefault();show(card.dataset.card,false)}
});
addEventListener('pageshow',()=>{if(dlg.open)dlg.close()});
})();
