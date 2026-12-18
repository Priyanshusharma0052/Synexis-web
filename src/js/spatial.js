/* Spatial UI for the rest of the site: pointer-driven depth, 3D tilt and specular glare */
(function(){if(document.querySelector('.sp'))return;
if(matchMedia('(prefers-reduced-motion:reduce)').matches||!matchMedia('(hover:hover) and (min-width:901px)').matches)return;
var $$=function(s){return[].slice.call(document.querySelectorAll(s))};
// hero: layers drift at different depths
var hero=document.querySelector('.ahero');
if(hero){var ly=[['.ah-in',10,6],['.planet-canvas',-14,-8],['.ahero .kick',18,10]];
hero.addEventListener('mousemove',function(e){var r=hero.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
ly.forEach(function(l){var el=document.querySelector(l[0]);if(el)el.style.translate=(x*l[1]*2)+'px '+(y*l[2]*2)+'px'})});
hero.addEventListener('mouseleave',function(){ly.forEach(function(l){var el=document.querySelector(l[0]);if(el)el.style.translate=''})})}
// cards: tilt + glare
$$('.rvc,.fq,.sc-web,.sc-app,.sc-reel,.nstats .st,.ss-prose,.ss-item').forEach(function(c){
c.classList.add('sp3d');
c.addEventListener('mousemove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
c.style.setProperty('--tx',(-y*8).toFixed(2)+'deg');c.style.setProperty('--ty',(x*10).toFixed(2)+'deg');c.style.setProperty('--gx',(x+.5)*100+'%');c.style.setProperty('--gy',(y+.5)*100+'%')});
c.addEventListener('mouseleave',function(){c.style.setProperty('--tx','0deg');c.style.setProperty('--ty','0deg')})});
})();
