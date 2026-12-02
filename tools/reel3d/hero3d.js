(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=true;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
/* ---------- hero: hand-written WebGL + simple physics ---------- */
(function hero(){
if(!$('#gl'))return;
const cv=$('#gl'),stage=$('#stage'),gl=cv.getContext('webgl',{antialias:true,alpha:true});
if(!gl){$('#shuffle').hidden=true;return}
const vs=`attribute vec3 p,n;uniform mat4 P;uniform mat3 R;uniform vec3 T;uniform float S;varying vec3 N,W;
void main(){W=R*p*S+T;N=R*n;gl_Position=P*vec4(W-vec3(0.,0.,16.),1.);}`;
const fsrc=`precision mediump float;varying vec3 N,W;uniform vec3 C;uniform float M,G;
float box(vec3 r,vec3 d,float k){return pow(max(dot(r,normalize(d)),0.),k);}
void main(){vec3 n=normalize(N),v=normalize(vec3(0.,0.,16.)-W),r=reflect(-v,n),l=normalize(vec3(-.4,.8,.6));
float diff=max(dot(n,l),0.)*.65+(n.y*.5+.5)*.35+.12;
float f=pow(1.-max(dot(n,v),0.),3.);
vec3 env=vec3(1.)*box(r,vec3(-.5,.7,.5),18.)+vec3(.55,.65,1.)*box(r,vec3(.9,.1,.3),9.)+vec3(1.,.55,.4)*box(r,vec3(-.2,-.9,.2),7.)*.6;
vec3 col=C*diff*(1.-M*.55)+env*mix(vec3(G),C*1.6+.15,M)+f*vec3(.35,.42,.7);
col*=clamp(1.+W.z*.07,.45,1.1);
gl_FragColor=vec4(col,1.);}`;
const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(o));return o};
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fsrc));gl.linkProgram(pr);gl.useProgram(pr);
const U={};'PRTSCMG'.split('').forEach(k=>U[k]=gl.getUniformLocation(pr,k));
const aP=gl.getAttribLocation(pr,'p'),aN=gl.getAttribLocation(pr,'n');
function mesh(U_,V,fn){const d=[],ix=[];for(let j=0;j<=V;j++)for(let i=0;i<=U_;i++)d.push(...fn(i/U_,j/V,j));
 for(let j=0;j<V;j++)for(let i=0;i<U_;i++){const a=j*(U_+1)+i,b=a+U_+1;ix.push(a,b,a+1,b,b+1,a+1)}
 const vb=gl.createBuffer(),ib=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(d),gl.STATIC_DRAW);
 gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.STATIC_DRAW);return{vb,ib,n:ix.length}}
const TAU=Math.PI*2;
const dir=(u,v)=>{const a=u*TAU,b=v*Math.PI;return[Math.sin(b)*Math.cos(a),Math.cos(b),Math.sin(b)*Math.sin(a)]};
const torus=mesh(64,24,(u,v)=>{const a=u*TAU,b=-v*TAU,r=.34,x=Math.cos(a),y=Math.sin(a),c=Math.cos(b),s=Math.sin(b);return[(.78+r*c)*x,(.78+r*c)*y,r*s,c*x,c*y,s]});
const ball=mesh(40,28,(u,v)=>{const d=dir(u,v);return[...d,...d]});
const cube=mesh(64,48,(u,v)=>{const d=dir(u,v),k=Math.pow(d.reduce((s,q)=>s+Math.pow(Math.abs(q),6),0),-1/6),p=d.map(q=>q*k*.82),n=p.map(q=>Math.sign(q)*Math.pow(Math.abs(q),5)),L=Math.hypot(...n);return[...p,...n.map(q=>q/L)]});
const pill=mesh(32,29,(u,v,j)=>{const top=j<15,t=top?j/14*.5:.5+(j-15)/14*.5,d=dir(u,t);return[d[0]*.52,d[1]*.52+(top?.55:-.55),d[2]*.52,...d]});
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);
const themes=[['#2b4cff','#eef0f6','#1a1d2b','#ff6b3d'],['#ff6b3d','#f4f4f4','#17151c','#ffc247'],['#12b8a6','#e9fbf7','#10201f','#2b4cff'],['#7c5cff','#ffffff','#15131f','#ff5f9e']].map(t=>t.map(hex));
let theme=0,seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const small=innerWidth<700,N=small?26:44,types=[torus,torus,ball,cube,pill];
const bodies=Array.from({length:N},(_,i)=>{const s=(small?.52:.62)+rnd()*.45,slot=i%4;return{m:types[i%5],s,slot,col:themes[0][slot].slice(),p:[(rnd()-.5)*16,(rnd()-.5)*10,(rnd()-.5)*5],v:[0,0,0],a:[rnd()*6,rnd()*6,rnd()*6],w:[(rnd()-.5)*.012,(rnd()-.5)*.012,(rnd()-.5)*.008],r:s*(i%5==4?1.05:i%5==3?.92:.98),metal:i%7==0?1:0}});
let W=1,H=1,halfH=6,mouse=null,prev=null,P;
const fov=40*Math.PI/180;
function size(){const d=Math.min(devicePixelRatio||1,1.75),r=stage.getBoundingClientRect();W=cv.width=r.width*d;H=cv.height=r.height*d;gl.viewport(0,0,W,H);const f=1/Math.tan(fov/2),nr=1,fr=60;P=[f/(W/H),0,0,0,0,f,0,0,0,0,(fr+nr)/(nr-fr),-1,0,0,2*fr*nr/(nr-fr),0];halfH=Math.tan(fov/2)*16}
const at=e=>{const r=stage.getBoundingClientRect();return[((e.clientX-r.left)/r.width*2-1)*halfH*r.width/r.height,(1-(e.clientY-r.top)/r.height*2)*halfH]};
stage.addEventListener('pointermove',e=>mouse=at(e));stage.addEventListener('pointerleave',()=>mouse=prev=null);
stage.addEventListener('pointerup',e=>{if(e.pointerType!=='mouse')mouse=prev=null});
function burst(x,y,k){bodies.forEach(b=>{const dx=b.p[0]-x,dy=b.p[1]-y,d=Math.hypot(dx,dy)+.4;b.v[0]+=dx/d*k/d*2;b.v[1]+=dy/d*k/d*2;b.v[2]+=(rnd()-.5)*k*.5;b.w[0]+=(rnd()-.5)*.08;b.w[1]+=(rnd()-.5)*.08})}
stage.addEventListener('pointercancel',()=>mouse=prev=null);
stage.addEventListener('pointerdown',e=>{if(!e.target.closest('button'))burst(...at(e),.32)});
$('#shuffle').onclick=()=>{theme=(theme+1)%themes.length;burst(0,0,.28);if(calm)requestAnimationFrame(draw)};
function step(){
 const sx=clamp(W/H,.55,1.9);
 for(const b of bodies){for(let k=0;k<3;k++){const pull=k==0?.0011/sx:k==1?.0011*sx:.0034;b.v[k]-=b.p[k]*pull;b.v[k]*=.93;b.p[k]+=b.v[k];b.a[k]+=b.w[k];b.w[k]*=.99;if(Math.abs(b.w[k])<.003)b.w[k]=(k-1||1)*.003}
  if(mouse){const dx=b.p[0]-mouse[0],dy=b.p[1]-mouse[1],d=Math.hypot(dx,dy),R=2.1+b.r;if(d<R&&d>.001){const f=(R-d)*.028;b.v[0]+=dx/d*f;b.v[1]+=dy/d*f;if(prev){b.w[0]+=(mouse[1]-prev[1])*.006;b.w[1]-=(mouse[0]-prev[0])*.006}}}}
 for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){const a=bodies[i],b=bodies[j],d=[b.p[0]-a.p[0],b.p[1]-a.p[1],b.p[2]-a.p[2]],L=Math.hypot(...d),m=a.r+b.r;if(L<m&&L>.001){const o=(m-L)/L*.5;for(let k=0;k<3;k++){const q=d[k]*o;a.p[k]-=q*.7;b.p[k]+=q*.7;a.v[k]-=q*.09;b.v[k]+=q*.09}}}
 prev=mouse&&mouse.slice();
}
function bind(m){gl.bindBuffer(gl.ARRAY_BUFFER,m.vb);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,m.ib);gl.vertexAttribPointer(aP,3,gl.FLOAT,false,24,0);gl.vertexAttribPointer(aN,3,gl.FLOAT,false,24,12)}
gl.enableVertexAttribArray(aP);gl.enableVertexAttribArray(aN);gl.enable(gl.DEPTH_TEST);gl.enable(gl.CULL_FACE);gl.cullFace(gl.BACK);
gl.disable(gl.CULL_FACE);
function draw(){
 gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.uniformMatrix4fv(U.P,false,P);
 for(const b of bodies){const t=themes[theme][b.slot];for(let k=0;k<3;k++)b.col[k]+=calm?t[k]-b.col[k]:(t[k]-b.col[k])*.06;
  const[x,y,z]=b.a,cx=Math.cos(x),X=Math.sin(x),cy=Math.cos(y),Y=Math.sin(y),cz=Math.cos(z),Z=Math.sin(z);
  bind(b.m);gl.uniformMatrix3fv(U.R,false,[cy*cz,cy*Z,-Y,X*Y*cz-cx*Z,X*Y*Z+cx*cz,X*cy,cx*Y*cz+X*Z,cx*Y*Z-X*cz,cx*cy]);
  gl.uniform3fv(U.T,b.p);gl.uniform1f(U.S,b.s);gl.uniform3fv(U.C,b.col);gl.uniform1f(U.M,b.metal);gl.uniform1f(U.G,b.slot==2?.75:.5);gl.drawElements(gl.TRIANGLES,b.m.n,gl.UNSIGNED_SHORT,0)}
}
size();for(let i=0;i<(calm?260:70);i++)step();draw();
new ResizeObserver(()=>{size();draw()}).observe(stage);
window.adv=n=>{for(let i=0;i<n;i++)step();draw()};window.ptr=(x,y)=>{mouse=at({clientX:x,clientY:y})};window.noptr=()=>{mouse=prev=null};window.burst2=(x,y,k)=>burst(...at({clientX:x,clientY:y}),k);window.nextTheme=()=>{theme=(theme+1)%themes.length};
if(!calm){let vis=true;new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(stage);(function loop(){if(vis){step();draw()}requestAnimationFrame(loop)})()}
})();

})();
