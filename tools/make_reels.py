"""Makes the 5 homepage reels so each video shows what its title says.
Needs Playwright + ffmpeg. Output is committed to src/, Render does not run this.
All brands/numbers are invented illustrations."""
import os,subprocess,json,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
T=pathlib.Path('/tmp/syn-reels');T.mkdir(exist_ok=True)
BASE="""<meta charset=utf-8><style>*{box-sizing:border-box;margin:0}
body{width:540px;height:960px;overflow:hidden;position:relative;font-family:Inter,'Segoe UI',Arial,sans-serif;color:#fff;background:linear-gradient(170deg,var(--a),var(--b))}
.o{position:absolute;border-radius:50%;background:#ffffff14;width:420px;height:420px;left:-120px;top:120px}
.k{position:absolute;left:36px;top:52px;padding:9px 20px;border-radius:99px;background:#fff;color:var(--a);font-weight:800;font-size:22px;animation:in .6s both}
h1{position:absolute;left:36px;right:36px;top:118px;font-size:62px;line-height:1;letter-spacing:-.04em;animation:in .7s .15s both}
.lg{position:absolute;left:36px;bottom:44px;font-weight:800;font-size:24px;letter-spacing:-.02em;opacity:.9}
.stage{position:absolute;left:36px;right:36px;top:300px;height:540px}
@keyframes in{from{opacity:0;transform:translateY(40px)}}
@keyframes pop{0%{opacity:0;transform:scale(.6)}70%{transform:scale(1.06)}100%{opacity:1;transform:none}}
@keyframes grow{from{height:0}}@keyframes wide{from{width:0}}@keyframes fade{from{opacity:0}}
.card{background:#fff;color:#0b0d16;border-radius:22px;box-shadow:0 30px 60px -20px #0006}
"""
def doc(a,b,k,t,body,extra=''):
    return f'{BASE}{extra}</style><body style="--a:{a};--b:{b}"><div class="o"></div><div class="k">{k}</div><h1>{t}</h1><div class="stage">{body}</div><div class="lg">Synexis · concept</div></body>'

# 1 LAUNCH: a site builds itself, then goes live
launch=doc('#2b4cff','#4aa3ff','NEW','Your website is live',
'''<div class="card" style="position:absolute;inset:0 0 70px 0;overflow:hidden">
<div style="height:44px;background:#eef1ff;display:flex;align-items:center;gap:7px;padding:0 16px"><i style="width:10px;height:10px;border-radius:50%;background:#ff5f57"></i><i style="width:10px;height:10px;border-radius:50%;background:#febc2e"></i><i style="width:10px;height:10px;border-radius:50%;background:#28c840"></i><u style="margin-left:10px;flex:1;height:24px;border-radius:12px;background:#fff;font:600 13px/24px Inter,Arial;color:#667;padding-left:12px;text-decoration:none">yourbusiness.in</u></div>
<div class="b" style="margin:16px;height:26px;border-radius:8px;background:#dfe5ff;animation:wide .6s .5s both"></div>
<div style="margin:22px 16px 0;font:800 36px/1.05 Inter,Arial;letter-spacing:-.03em;color:#0b0d16;animation:in .6s 1s both">Customers find you here.</div>
<div style="margin:12px 16px 0;height:12px;width:80%;border-radius:6px;background:#e3e6f1;animation:wide .6s 1.4s both"></div><div style="margin:8px 16px 0;height:12px;width:58%;border-radius:6px;background:#e3e6f1;animation:wide .6s 1.6s both"></div>
<div style="margin:22px 16px 0;width:170px;height:50px;border-radius:25px;background:#2b4cff;color:#fff;font:800 18px/50px Inter,Arial;text-align:center;animation:pop .5s 2s both">Book now</div>
<div style="display:flex;gap:12px;margin:26px 16px 0"><i style="flex:1;height:130px;border-radius:16px;background:linear-gradient(135deg,#6a8bff,#b8c8ff);animation:pop .5s 2.4s both"></i><i style="flex:1;height:130px;border-radius:16px;background:linear-gradient(135deg,#4aa3ff,#a9dbff);animation:pop .5s 2.6s both"></i></div></div>
<div style="position:absolute;left:0;right:0;bottom:0;display:flex;gap:12px;animation:pop .6s 3.2s both">
<div class="card" style="flex:1;padding:14px 18px"><div style="font:600 13px Inter,Arial;color:#667">Status</div><div style="font:800 24px Inter,Arial;color:#12a150">● Live</div></div>
<div class="card" style="flex:1;padding:14px 18px"><div style="font:600 13px Inter,Arial;color:#667">Visitors today</div><div style="font:800 24px Inter,Arial" id="n">0</div></div></div>
<script>let t0=performance.now();(function f(){let p=Math.max(0,Math.min(1,(performance.now()-t0-3400)/1400));document.getElementById('n').textContent=Math.round(p*248);requestAnimationFrame(f)})()</script>''')

# 2 SEO: result climbs to #1
rows=''.join(f'<div class="card" style="position:absolute;left:0;right:0;top:{76+i*78}px;height:68px;padding:10px 16px;border-radius:16px"><div style="height:11px;width:{55+i*6}%;border-radius:6px;background:#cfd6ee"></div><div style="margin-top:9px;height:9px;width:{80-i*7}%;border-radius:6px;background:#e5e8f4"></div></div>' for i in range(4))
seo=doc('#0b1030','#2b4cff','#1','Found on page one',
f'''<div class="card" style="height:56px;border-radius:28px;padding:0 22px;font:600 20px/56px Inter,Arial;color:#0b0d16;overflow:hidden;white-space:nowrap"><span style="display:inline-block;overflow:hidden;vertical-align:top;animation:wide 1.6s .5s steps(24) both">best salon near me</span></div>
{rows}
<div class="card" style="position:absolute;left:0;right:0;height:84px;padding:12px 16px;border:3px solid #5df0a8;animation:climb 1.8s 2s cubic-bezier(.6,0,.2,1) both;z-index:3;background:#fff">
<div style="display:flex;align-items:center;gap:10px"><b style="font:800 22px Inter,Arial;color:#12a150" id="rk">#5</b><div style="font:700 17px Inter,Arial">Your Business · Dehradun</div></div><div style="margin-top:8px;font:600 14px Inter,Arial;color:#667">★ 4.9 · Open now · Call · Directions</div></div>
<div style="position:absolute;right:0;top:420px;padding:12px 20px;border-radius:99px;background:#5df0a8;color:#04210f;font:800 20px Inter,Arial;animation:pop .5s 3.9s both">Page 1 · Position 1</div>
<script>setTimeout(()=>{{let r=5,i=setInterval(()=>{{r--;document.getElementById('rk').textContent='#'+r;if(r<=1)clearInterval(i)}},430)}},2000)</script>''',
'@keyframes climb{from{top:396px}to{top:76px}}')

# 3 ADS: spend vs leads, rising chart
bars=''.join(f'<i style="position:relative;flex:1;height:{h}%;border-radius:10px 10px 0 0;background:linear-gradient(#fff,#ffd9b8);transform-origin:bottom;animation:grow .7s {1+i*.35}s both"></i>' for i,h in enumerate((18,26,38,50,66,86)))
ads=doc('#6b3fd4','#e6762b','₹ → leads','Ads that pay back',
'''<div style="display:flex;gap:12px"><div class="card" style="flex:1;padding:16px 18px"><div style="font:600 13px Inter,Arial;color:#667">Ad spend</div><div style="font:800 28px Inter,Arial">₹<span id="s">0</span></div></div>
<div class="card" style="flex:1;padding:16px 18px;animation:pop .5s .2s both"><div style="font:600 13px Inter,Arial;color:#667">New leads</div><div style="font:800 28px Inter,Arial;color:#12a150"><span id="l">0</span></div></div></div>
<div style="position:absolute;left:0;right:0;top:120px;height:300px;display:flex;align-items:flex-end;gap:10px;border-bottom:3px solid #fff8">'''+bars+'''</div>
<svg viewBox="0 0 400 300" style="position:absolute;left:0;top:120px;width:100%;height:300px;overflow:visible"><polyline points="30,260 95,235 160,200 225,150 290,95 370,30" fill="none" stroke="#5df0a8" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" style="animation:dr 2.4s 1.2s both"/></svg>
<div style="position:absolute;left:0;right:0;top:450px;display:flex;gap:10px;animation:pop .6s 3.4s both"><div class="card" style="flex:1;padding:14px 18px;text-align:center"><div style="font:600 13px Inter,Arial;color:#667">Cost per lead</div><div style="font:800 26px Inter,Arial;color:#12a150">↓ 38%</div></div></div>
<script>let t0=performance.now();(function f(){let p=Math.max(0,Math.min(1,(performance.now()-t0-1200)/2400));document.getElementById('s').textContent=(Math.round(p*25)*1000).toLocaleString('en-IN');document.getElementById('l').textContent=Math.round(p*186);requestAnimationFrame(f)})()</script>''',
'@keyframes dr{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}')

# 4 SOCIAL: feed card, likes, shares
social=doc('#e6762b','#b3261e','Post · Reel · Story','Content that gets shared',
'''<div class="card" style="position:absolute;left:0;right:0;top:0;padding:16px;animation:pop .6s .4s both">
<div style="display:flex;align-items:center;gap:12px"><i style="width:46px;height:46px;border-radius:50%;background:linear-gradient(135deg,#e6762b,#b3261e)"></i><div><div style="font:800 17px Inter,Arial">yourbrand</div><div style="font:600 13px Inter,Arial;color:#667">Sponsored · Dehradun</div></div></div>
<div style="margin-top:14px;height:230px;border-radius:16px;background:linear-gradient(135deg,#ffb36b,#ff6a4d);position:relative;overflow:hidden"><div style="position:absolute;left:20px;bottom:18px;font:800 34px/1 Inter,Arial;color:#fff;letter-spacing:-.03em">New this<br>week ✨</div></div>
<div style="display:flex;gap:22px;margin-top:14px;font:800 20px Inter,Arial"><span>♥ <b id="h">0</b></span><span>💬 <b id="c">0</b></span><span>↗ <b id="sh">0</b></span></div></div>
<div style="position:absolute;left:0;right:0;top:400px;display:flex;gap:10px">
<div class="card" style="flex:1;padding:16px 8px;text-align:center;font:800 17px Inter,Arial;animation:pop .5s 1.6s both">Post</div>
<div class="card" style="flex:1;padding:16px 8px;text-align:center;font:800 17px Inter,Arial;animation:pop .5s 1.9s both">Reel ▶</div>
<div class="card" style="flex:1;padding:16px 8px;text-align:center;font:800 17px Inter,Arial;animation:pop .5s 2.2s both">Story</div></div>
<div style="position:absolute;right:30px;top:300px;font-size:46px;animation:fl 2.4s 1.2s infinite both">❤️</div><div style="position:absolute;right:90px;top:320px;font-size:36px;animation:fl 2.4s 1.9s infinite both">❤️</div><div style="position:absolute;right:60px;top:330px;font-size:40px;animation:fl 2.4s 2.5s infinite both">❤️</div>
<script>let t0=performance.now();(function f(){let p=Math.max(0,Math.min(1,(performance.now()-t0-900)/3000));document.getElementById('h').textContent=Math.round(p*1284).toLocaleString();document.getElementById('c').textContent=Math.round(p*96);document.getElementById('sh').textContent=Math.round(p*342);requestAnimationFrame(f)})()</script>''',
'@keyframes fl{0%{opacity:0;transform:translateY(60px) scale(.6)}20%{opacity:1}100%{opacity:0;transform:translateY(-220px) scale(1.2)}}')

# 5 APP: phone with app, notification
app=doc('#0fa3a3','#6b3fd4','APP','Your app, in their hands',
'''<div style="position:absolute;left:50%;top:0;width:290px;height:530px;margin-left:-145px;border-radius:44px;background:#0b0d16;padding:12px;box-shadow:0 40px 70px -20px #0008;animation:up .9s .3s both">
<div style="height:100%;border-radius:34px;background:#f3f5fb;color:#0b0d16;overflow:hidden;position:relative">
<div style="height:120px;background:linear-gradient(135deg,#0fa3a3,#6b3fd4);padding:34px 20px 0;color:#fff"><div style="font:600 13px Inter,Arial;opacity:.85">Good morning</div><div style="font:800 24px Inter,Arial">Your Business</div></div>
<div style="margin:14px;display:grid;grid-template-columns:1fr 1fr;gap:10px">
<i style="height:84px;border-radius:16px;background:#fff;box-shadow:0 6px 16px -8px #0003;animation:pop .5s 1.3s both"></i><i style="height:84px;border-radius:16px;background:#fff;box-shadow:0 6px 16px -8px #0003;animation:pop .5s 1.5s both"></i><i style="height:84px;border-radius:16px;background:#fff;box-shadow:0 6px 16px -8px #0003;animation:pop .5s 1.7s both"></i><i style="height:84px;border-radius:16px;background:#fff;box-shadow:0 6px 16px -8px #0003;animation:pop .5s 1.9s both"></i></div>
<div style="margin:0 14px;height:54px;border-radius:27px;background:#0fa3a3;color:#fff;font:800 18px/54px Inter,Arial;text-align:center;animation:pop .5s 2.2s both">Order now</div>
<div style="position:absolute;left:10px;right:10px;top:10px;padding:12px 14px;border-radius:18px;background:#fff;box-shadow:0 14px 30px -10px #0006;font:700 14px/1.3 Inter,Arial;animation:drop .6s 3.1s both">🔔 Your order is on its way<div style="font:500 12px Inter,Arial;color:#667;margin-top:2px">Arriving in 12 min</div></div></div></div>
<div style="position:absolute;left:0;right:0;bottom:-6px;text-align:center;font:800 20px Inter,Arial;animation:fade .6s 3.6s both">Available on Android and iOS</div>''',
'@keyframes up{from{transform:translateY(120px);opacity:0}}@keyframes drop{from{transform:translateY(-90px);opacity:0}}')

REELS={'r-launch':launch,'r-seo':seo,'r-ads':ads,'r-social':social,'r-app':app}
jobs=[]
for n,h in REELS.items():
    p=T/f'{n}.html';p.write_text(h);jobs.append([n,str(p)])
(T/'run.js').write_text("""const {chromium}=require('playwright');const fs=require('fs');const jobs=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();for(const [n,p] of jobs){
 const c=await b.newContext({viewport:{width:540,height:960},recordVideo:{dir:'/tmp/syn-reels/v',size:{width:540,height:960}}});const pg=await c.newPage();await pg.goto('file://'+p);await pg.waitForTimeout(4600);await pg.screenshot({path:p.replace('.html','.png')});await pg.waitForTimeout(900);const v=pg.video();await c.close();fs.renameSync(await v.path(),p.replace('.html','.webm'))}
await b.close()})()""")
(T/'jobs.json').write_text(json.dumps(jobs))
env=dict(os.environ,NODE_PATH=subprocess.check_output(['npm','root','-g'],text=True).strip())
subprocess.run(['node',str(T/'run.js'),str(T/'jobs.json')],check=True,env=env)
from PIL import Image
for n,p in jobs:
    p=pathlib.Path(p)
    im=Image.open(p.with_suffix('.png')).convert('RGB');im.thumbnail((540,960));im.save(R/'src/img/showcase'/f'{n}.webp',quality=82)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','0.5','-i',str(p.with_suffix('.webm')),'-t','5','-an','-c:v','libx264','-preset','veryfast','-crf','28','-pix_fmt','yuv420p','-movflags','+faststart','-vf','scale=360:-2',str(R/'src/video/reels'/f'{n}.mp4')],check=True)
print('ok')
