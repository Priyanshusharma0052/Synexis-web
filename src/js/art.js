/* Generative animated artwork: <canvas class="art" data-art="web"> ; flowing field: <canvas data-flow> */
(()=>{
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches,TAU=Math.PI*2;
const B='#6f86ff',C='#ff6b3d',W='#eef0f6';
const rr=(g,x,y,w,h,r,c)=>{g.fillStyle=c;g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.fill()};
const dot=(g,x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()};
const line=(g,pts,c,w=2)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.stroke()};
const art={
 web(g,w,h,t){const x=w*.14,y=h*.14,a=w*.72,b=h*.72;rr(g,x,y,a,b,12,'#1b2036');[C,B,W].forEach((c,i)=>dot(g,x+18+i*14,y+15,4,c));for(let i=0;i<4;i++){const k=(Math.sin(t*1.6-i*.7)+1)/2;rr(g,x+16,y+34+i*(b-46)/4,(a-32)*(.3+.7*k),(b-46)/4-8,6,[B,W,C,B][i])}},
 marketing(g,w,h,t){const n=9,s=w*.7/n,p=[];for(let i=0;i<n;i++){const v=h*(.12+.5*(i/n)+.07*Math.sin(t*2+i));rr(g,w*.15+i*s,h*.86-v,s*.6,v,5,i%3==2?C:B);p.push([w*.15+i*s+s*.3,h*.76-v])}line(g,p,W,3);dot(g,...p[n-1],6,C)},
 social(g,w,h,t){const cx=w/2,cy=h/2;for(let i=0;i<9;i++){const a=i/9*TAU+t*.35,R=h*(.25+.12*(i%3)/2),x=cx+Math.cos(a)*R*1.6,y=cy+Math.sin(a)*R;line(g,[[cx,cy],[x,y]],'#ffffff33',1.5);dot(g,x,y,9+4*Math.sin(t*3+i),[B,C,W][i%3])}dot(g,cx,cy,24,W)},
 design(g,w,h,t){g.globalCompositeOperation='screen';[B,C,'#7c5cff'].forEach((c,i)=>dot(g,w/2+Math.cos(t*.8+i*TAU/3)*h*.22,h/2+Math.sin(t*.8+i*TAU/3)*h*.18,h*.27,c));g.globalCompositeOperation='source-over';const p=[];for(let x=0;x<=40;x++)p.push([w*.15+x/40*w*.7,h/2+Math.sin(x/6+t*2)*h*.2]);line(g,p,W,2)},
 app(g,w,h,t){const pw=h*.46,ph=h*.86,x=w/2-pw/2,y=h*.07;rr(g,x,y,pw,ph,18,W);rr(g,x+6,y+6,pw-12,ph-12,13,'#1b2036');g.save();g.beginPath();g.rect(x+6,y+16,pw-12,ph-30);g.clip();for(let i=0;i<8;i++){const yy=y+16+((i*34-t*30)%272+272)%272-34;rr(g,x+14,yy,pw-28,27,7,[B,C,'#394066'][i%3])}g.restore()},
 seo(g,w,h,t){for(let i=0;i<5;i++){const top=Math.floor(t)%5===i;rr(g,w*.14,h*.12+i*h*.16,w*(.5-i*.04),h*.11,8,top?C:'#2a3050')}const x=w*.68+Math.cos(t*1.4)*w*.07,y=h*.46+Math.sin(t*1.4)*h*.18;g.strokeStyle=W;g.lineWidth=8;g.beginPath();g.arc(x,y,h*.19,0,TAU);g.stroke();line(g,[[x+h*.135,y+h*.135],[x+h*.28,y+h*.28]],W,10)},
 leads(g,w,h,t){line(g,[[w*.2,h*.12],[w*.45,h*.62],[w*.45,h*.9]],'#ffffff55');line(g,[[w*.8,h*.12],[w*.55,h*.62],[w*.55,h*.9]],'#ffffff55');for(let i=0;i<40;i++){const k=(t*.22+i/40)%1,s=k<.62?1-k/.62:0;dot(g,w/2+Math.sin(i*12.9)*(w*.05*(k<.62?1:.3)+w*.23*s),h*.1+k*h*.82,4.5,k>.62?C:B)}},
 shop(g,w,h,t){for(let i=0;i<8;i++){const x=w*.16+(i%4)*w*.18,y=h*.14+Math.floor(i/4)*h*.39+Math.sin(t*2+i)*6;rr(g,x,y,w*.14,h*.31,9,'#222844');dot(g,x+w*.07,y+h*.12,h*.07,[B,C,W][i%3]);rr(g,x+10,y+h*.23,w*.14-20,7,3,W)}},
 paid(g,w,h,t){const cx=w/2,cy=h/2;for(let i=4;i>0;i--)dot(g,cx,cy,i*h*.1,i%2?C:'#1b2036');const k=(t*.6)%1,e=Math.min(1,k*1.8),x=w*.05+(cx-w*.05)*e,y=h*.9+(cy-h*.9)*e;line(g,[[x-w*.1,y+h*.13],[x,y]],W,5);dot(g,x,y,7,W);if(e===1){g.strokeStyle=W;g.lineWidth=2;g.beginPath();g.arc(cx,cy,(k-.55)*h,0,TAU);g.stroke()}}
};
const flow=(g,w,h,t,m)=>{for(let j=0;j<26;j++){const p=[];for(let x=0;x<=w+20;x+=18){const base=h*j/25,pull=Math.exp(-((x-m[0])**2+(base-m[1])**2)/9000)*60;p.push([x,base+Math.sin(x*.008+t+j*.35)*26+Math.sin(x*.019-t*.7+j)*11-pull])}line(g,p,j%7==0?'#ff6b3d88':'#6f86ff55',1.3)}};
const items=[...document.querySelectorAll('canvas[data-art],canvas[data-flow]')].map(c=>{const o={c,g:c.getContext('2d'),vis:false,m:[-999,-999]};c.parentNode.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();o.m=[e.clientX-r.left,e.clientY-r.top]});return o});
function paint(o,t){const r=o.c.getBoundingClientRect(),w=o.c.offsetWidth,h=o.c.offsetHeight,d=Math.min(devicePixelRatio||1,1.75);if(o.c.width!==Math.round(w*d)||o.c.height!==Math.round(h*d)){o.c.width=w*d;o.c.height=h*d}o.g.setTransform(d,0,0,d,0,0);o.g.clearRect(0,0,w,h);o.g.lineCap='round';(o.c.dataset.art?art[o.c.dataset.art]:flow)(o.g,w,h,t,o.m)}
const io=new IntersectionObserver(es=>es.forEach(e=>{const o=items.find(i=>i.c===e.target);o.vis=e.isIntersecting;if(o.vis)paint(o,1.3)}));
items.forEach(o=>{paint(o,1.3);io.observe(o.c)});
if(!calm)(function f(t){items.forEach(o=>o.vis&&paint(o,t/1000));requestAnimationFrame(f)})(0);
})();
