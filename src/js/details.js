/* Card pop-ups: every element with data-detail="key" opens a dialog with its content.
   Content comes from <script id="details"> (see details.py); "about" clones <template id="tpl-about">. */
(()=>{
const raw=document.getElementById('details');if(!raw)return;
let data;try{data=JSON.parse(raw.textContent)}catch(e){return}
const root=document.documentElement,items=data.items||{};
const el=(tag,cls,txt)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(txt!=null)n.textContent=txt;return n};

/* dialog shell, built once */
const dlg=el('div','dlg');dlg.id='dlg';dlg.hidden=true;dlg.setAttribute('role','dialog');dlg.setAttribute('aria-modal','true');dlg.setAttribute('aria-labelledby','dlg-t');
const bg=el('div','dlg-bg');bg.dataset.close='';
const box=el('div','dlg-box');box.tabIndex=-1;
const x=el('button','dlg-x');x.type='button';x.dataset.close='';x.setAttribute('aria-label','Close');x.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
const body=el('div','dlg-body');
box.append(x,body);dlg.append(bg,box);document.body.appendChild(dlg);

let opener=null,viaKey=false,current=null,from=null,hideT=0;

/* ---------- builders ---------- */
function group(key){const g=key.split('-')[0];const seen=[];document.querySelectorAll(`[data-detail^="${g}-"]`).forEach(n=>{if(n.closest('#dlg'))return;const k=n.dataset.detail;if(items[k]&&!seen.includes(k))seen.push(k)});return seen}

function build(key){
 const d=items[key];if(!d)return null;
 const wrap=el('div','dd'+(d.i?' has-img':''));
 if(d.i){const f=el('div','dimg'),im=el('img');im.src=d.i;im.alt='';im.width=960;im.height=640;f.appendChild(im);wrap.appendChild(f)}
 const t=el('div','dtxt');
 if(from==='about'){const b=el('button','dback','← Back to Synexis overview');b.type='button';b.dataset.go='about';t.appendChild(b)}
 t.append(el('p','dk',d.k));
 const h=el('h2','dt',d.t);h.id='dlg-t';t.appendChild(h);
 t.appendChild(el('p','dl',d.l));
 if(d.p&&d.p.length){t.appendChild(el('h4','dsub',d.i||/^(svc|webo|dmo)/.test(key)?'What is included':'What this means for you'));const u=el('ul','dp');d.p.forEach(p=>u.appendChild(el('li',null,p)));t.appendChild(u)}
 if(d.f){const p=el('p','df');p.append(el('b',null,'Good for '),d.f);t.appendChild(p)}
 if(d.m){const p=el('p','df');p.append(el('b',null,'Typical timing '),d.m);t.appendChild(p)}
 const side=d.i?el('div','dside'):t;
 const cta=el('div','dcta');
 const a=el('a','btn solid');a.href=data.contact+(d.s?'?service='+encodeURIComponent(d.s):'');a.append(data.cta+' ',el('span',null,'→'));a.lastChild.setAttribute('aria-hidden','true');cta.appendChild(a);
 const c=el('a','btn ghost','Call '+data.telt);c.href='tel:'+data.tel;cta.appendChild(c);
 side.appendChild(cta);
 const list=group(key),i=list.indexOf(key);
 if(list.length>1&&i>-1){const nav=el('div','dnav');
  const mk=(k,label,cls)=>{const b=el('button',cls);b.type='button';b.dataset.go=k;const s=el('span',null,items[k].t);b.append(el('small',null,label),s);return b};
  nav.append(mk(list[(i+list.length-1)%list.length],'← Previous','dprev'),mk(list[(i+1)%list.length],'Next →','dnext'));side.appendChild(nav)}
 wrap.appendChild(t);if(side!==t)wrap.appendChild(side);return wrap}

function buildAbout(){
 const tpl=document.getElementById('tpl-about');if(!tpl)return null;
 return tpl.content.cloneNode(true)}

function render(key){
 let n=key==='about'?buildAbout():build(key);if(!n)return false;
 current=key;body.replaceChildren(n);body.scrollTop=0;
 return true}

/* ---------- open / close ---------- */
const focusables=()=>[...box.querySelectorAll('a[href],button:not([disabled]),[tabindex]:not([tabindex="-1"])')].filter(n=>n.offsetParent!==null);
function open(key,trigger){
 /* opened from inside the About overview? then offer a way back */
 from=(!dlg.hidden&&trigger&&dlg.contains(trigger)&&current==='about'&&key!=='about')?'about':null;
 if(!render(key))return;
 clearTimeout(hideT);                       /* a pending "finish closing" must not hide the new content */
 if(dlg.hidden||!dlg.classList.contains('on')){if(dlg.hidden)opener=trigger||null;dlg.hidden=false;root.classList.add('modal-open');dlg.offsetWidth;dlg.classList.add('on')}
 box.focus({preventScroll:true})}
function close(){
 if(dlg.hidden)return;dlg.classList.remove('on');root.classList.remove('modal-open');
 hideT=setTimeout(()=>{dlg.hidden=true;body.replaceChildren();current=null},matchMedia('(prefers-reduced-motion: reduce)').matches?0:260);
 if(viaKey&&opener&&document.contains(opener))opener.focus({preventScroll:true});opener=null;viaKey=false}

/* ---------- events ---------- */
document.addEventListener('click',e=>{
 const go=e.target.closest('[data-go]');
 if(go&&dlg.contains(go)){e.preventDefault();const k=go.dataset.go;if(k==='about')from=null;render(k);box.focus({preventScroll:true});return}
 if(e.target.closest('[data-close]')&&dlg.contains(e.target)){close();return}
 const t=e.target.closest('[data-detail]');if(!t)return;
 const key=t.dataset.detail;if(key!=='about'&&!items[key])return;
 e.preventDefault();e.stopImmediatePropagation();
 open(key,t)},true);

document.addEventListener('keydown',e=>{
 if(dlg.hidden){
  const t=e.target.closest&&e.target.closest('[data-detail][role="button"]');
  if(t&&(e.key==='Enter'||e.key===' ')&&e.target===t){e.preventDefault();viaKey=true;open(t.dataset.detail,t)}
  else if(e.key==='Enter'&&e.target.closest&&e.target.closest('a[data-detail],button[data-detail]'))viaKey=true;
  return}
 if(e.key==='Escape'){e.preventDefault();close();return}
 if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const n=box.querySelector(e.key==='ArrowRight'?'.dnext':'.dprev');if(n&&!e.target.closest('input,textarea,select')){e.preventDefault();n.click()}}
 if(e.key==='Tab'){const f=focusables();if(!f.length)return;const a=f[0],z=f[f.length-1];
  if(e.shiftKey&&(document.activeElement===a||document.activeElement===box)){e.preventDefault();z.focus()}
  else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}
},true);
document.addEventListener('pointerdown',()=>{viaKey=false},true);
})();
