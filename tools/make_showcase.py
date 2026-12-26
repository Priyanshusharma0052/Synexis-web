"""Makes the concept images and short reels used in the homepage showcase.
Needs Playwright + ffmpeg. Output is committed to src/, so Render does NOT need to run this.
Every brand below is invented: these are illustrations, not client work."""
import os,subprocess,sys,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
T=pathlib.Path('/tmp/syn-showcase');T.mkdir(exist_ok=True)
CSS="""*{box-sizing:border-box;margin:0}body{font-family:Inter,'Segoe UI',Arial,sans-serif;color:#0b0d16}
.bg{position:absolute;inset:0;background:var(--bg)}"""
WEB=[ # file, brand, headline, button, c1, c2, cards
('w-clinic','Doon Smile Clinic','Gentle dental care for the whole family','Book a visit','#0fa3a3','#e6fbfa',['Check-ups','Braces','Whitening']),
('w-stay','Himalaya Stays','Wake up above the clouds','Check dates','#e6762b','#fff1e4',['Cottages','Treks','Food']),
('w-food','Kumaon Kitchen','Pahadi flavours, delivered warm','Order now','#b3261e','#ffecea',['Thali','Momos','Sweets']),
('w-logi','RouteWise Logistics','Track every shipment in one place','Get a quote','#2b4cff','#e8edff',['Fleet','Warehouse','Live map']),
('w-shop','Loomline Store','Handwoven pieces, made to last','Shop now','#6b3fd4','#f0eaff',['Shawls','Bags','Decor']),
('w-edu','BrightPath Academy','Learning that fits every child','Enrol today','#1b8a4b','#e6f7ed',['Classes','Teachers','Events']),
]
def web(f,b,h,btn,c1,c2,cards):
    cs=''.join(f'<div class="c"><i></i><b>{c}</b><s></s><s style="width:55%"></s></div>' for c in cards)
    return f"""<style>{CSS}
body{{width:1200px;height:800px;overflow:hidden;position:relative;--bg:linear-gradient(135deg,{c2},#fff)}}
.win{{position:absolute;inset:44px 60px;border-radius:22px;background:#fff;box-shadow:0 30px 70px #0b1a5a33;overflow:hidden}}
.top{{height:38px;background:#eceef5;display:flex;gap:7px;align-items:center;padding:0 16px}}.top i{{width:11px;height:11px;border-radius:50%;background:#ff6b5d}}.top i+i{{background:#ffc247}}.top i+i+i{{background:#2bbf8a}}
.nav{{display:flex;align-items:center;gap:26px;padding:22px 44px;font-size:18px;color:#444}}.nav strong{{font-size:24px;color:{c1};margin-right:auto}}.nav em{{font-style:normal;background:{c1};color:#fff;padding:10px 22px;border-radius:99px;font-weight:600}}
.hero{{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;padding:26px 44px}}h1{{font-size:56px;line-height:1.04;letter-spacing:-.03em}}p{{margin:18px 0 26px;color:#667;font-size:19px;max-width:30ch}}.btn{{display:inline-block;background:{c1};color:#fff;padding:15px 30px;border-radius:99px;font-weight:700;font-size:18px}}
.pic{{border-radius:26px;background:linear-gradient(145deg,{c1},{c2});position:relative;min-height:290px;overflow:hidden}}.pic u{{position:absolute;border-radius:50%;background:#fff8}}.pic u:nth-child(1){{width:190px;height:190px;left:14%;top:14%}}.pic u:nth-child(2){{width:100px;height:100px;right:12%;bottom:12%;background:#fff5}}.pic u:nth-child(3){{width:54px;height:54px;right:26%;top:12%;background:#fffb}}
.cards{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:6px 44px}}.c{{border-radius:18px;background:{c2};padding:20px;position:relative;height:112px}}.c i{{display:block;width:34px;height:34px;border-radius:10px;background:{c1}}}.c b{{display:block;margin-top:10px;font-size:18px}}.c s{{position:absolute;left:20px;bottom:16px;height:7px;width:80%;border-radius:9px;background:#0002}}
</style><div class="bg"></div><div class="win"><div class="top"><i></i><i></i><i></i></div>
<div class="nav"><strong>{b}</strong><span>Home</span><span>Services</span><span>About</span><em>{btn}</em></div>
<div class="hero"><div><h1>{h}</h1><p>Concept design by Synexis.</p><span class="btn">{btn} →</span></div><div class="pic"><u></u><u></u><u></u></div></div>
<div class="cards">{cs}</div></div>"""
APPS=[('a-orders','Order tracker','#2b4cff','#4aa3ff',['Out for delivery','Packed','Confirmed']),
('a-clinic','Clinic booking','#0fa3a3','#7be0d6',['Dr. Rao 10:30','Dr. Sen 12:00','Dr. Iyer 4:15']),
('a-fleet','Fleet live','#6b3fd4','#b79bff',['Truck 12 · 64 km/h','Truck 07 · idle','Truck 03 · arrived']),
('a-fit','Daily habits','#e6762b','#ffc247',['Walk 6,200','Water 5/8','Sleep 7h 20m'])]
def app(f,t,c1,c2,rows):
    r=''.join(f'<div class="row"><i></i><b>{x}</b></div>' for x in rows)
    return f"""<style>{CSS}body{{width:900px;height:900px;overflow:hidden;position:relative;background:linear-gradient(150deg,{c1},{c2})}}
.ph{{position:absolute;left:290px;top:80px;width:330px;height:700px;border-radius:52px;background:#05060b;padding:12px;box-shadow:0 40px 80px #0006;transform:rotate(-6deg)}}
.ph.b{{left:80px;top:150px;transform:rotate(7deg) scale(.92);opacity:.92}}.ph.c{{left:540px;top:170px;transform:rotate(9deg) scale(.9);opacity:.92}}
.sc{{height:100%;border-radius:42px;background:#f6f7fb;padding:24px 18px;overflow:hidden}}.sc h2{{font-size:28px;margin:34px 6px 16px;letter-spacing:-.02em}}
.hd{{height:150px;border-radius:24px;background:linear-gradient(135deg,{c1},{c2});margin-bottom:16px}}.row{{display:flex;align-items:center;gap:12px;background:#fff;border-radius:18px;padding:16px;margin-bottom:12px;box-shadow:0 2px 8px #0b0d1614}}.row i{{width:38px;height:38px;border-radius:12px;background:{c1}}}.row b{{font-size:16px}}
.bt{{margin-top:14px;text-align:center;padding:16px;border-radius:99px;background:{c1};color:#fff;font-weight:700}}
</style><div class="ph b"><div class="sc"><h2>Home</h2><div class="hd" style="opacity:.5"></div><div class="row"><i></i><b>···</b></div></div></div>
<div class="ph c"><div class="sc"><h2>Profile</h2><div class="row"><i></i><b>···</b></div><div class="row"><i></i><b>···</b></div></div></div>
<div class="ph"><div class="sc"><h2>{t}</h2><div class="hd"></div>{r}<div class="bt">Continue</div></div></div>"""
REELS=[('r-launch','NEW','Your website is live','#2b4cff','#4aa3ff'),
('r-seo','#1','Found on page one','#0b1030','#2b4cff'),
('r-ads','₹ → leads','Ads that pay back','#6b3fd4','#e6762b'),
('r-social','Post · Reel · Story','Content that gets shared','#e6762b','#b3261e'),
('r-app','APP','Your app, in their hands','#0fa3a3','#6b3fd4')]
def reel(f,k,t,c1,c2):
    return f"""<style>{CSS}body{{width:540px;height:960px;overflow:hidden;position:relative;background:linear-gradient(170deg,{c1},{c2});color:#fff}}
.o{{position:absolute;border-radius:50%;background:#fff2;animation:f 5s ease-in-out infinite}}.o1{{width:380px;height:380px;left:-90px;top:90px}}.o2{{width:240px;height:240px;right:-60px;bottom:200px;animation-delay:-2s}}@keyframes f{{50%{{transform:translateY(-40px) scale(1.08)}}}}
.k{{position:absolute;left:40px;top:70px;padding:10px 22px;border-radius:99px;background:#fff;color:{c1};font-weight:800;font-size:24px;animation:in .7s both}}
h1{{position:absolute;left:40px;right:40px;top:300px;font-size:92px;line-height:.98;letter-spacing:-.04em;animation:in .9s .3s both}}
.bar{{position:absolute;left:40px;right:40px;bottom:130px;height:12px;border-radius:9px;background:#fff4;overflow:hidden}}.bar i{{display:block;height:100%;background:#fff;animation:g 5s linear both}}
.lg{{position:absolute;left:40px;bottom:60px;font-weight:800;font-size:26px;letter-spacing:-.02em;animation:in .8s .8s both}}
@keyframes in{{from{{opacity:0;transform:translateY(60px)}}}}@keyframes g{{from{{width:0}}}}
</style><div class="o o1"></div><div class="o o2"></div><div class="k">{k}</div><h1>{t}</h1><div class="bar"><i></i></div><div class="lg">Synexis · concept</div>"""
def page(name,html):
    p=T/f'{name}.html';p.write_text('<meta charset=utf-8>'+html);return p
jobs=[]
for x in WEB: jobs.append(('shot',x[0],page(x[0],web(*x)),1200,800))
for x in APPS: jobs.append(('shot',x[0],page(x[0],app(*x)),900,900))
for x in REELS: jobs.append(('reel',x[0],page(x[0],reel(*x)),540,960))
(T/'run.js').write_text("""const {chromium}=require('playwright');const fs=require('fs');const jobs=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();for(const [k,n,p,w,h] of jobs){
 if(k==='shot'){const pg=await b.newPage({viewport:{width:w,height:h}});await pg.goto('file://'+p);await pg.screenshot({path:p.replace('.html','.png')});await pg.close()}
 else{const c=await b.newContext({viewport:{width:w,height:h},recordVideo:{dir:'/tmp/syn-showcase/v',size:{width:w,height:h}}});const pg=await c.newPage();await pg.goto('file://'+p);await pg.waitForTimeout(1500);await pg.screenshot({path:p.replace('.html','.png')});await pg.waitForTimeout(3800);const v=pg.video();await c.close();fs.renameSync(await v.path(),p.replace('.html','.webm'))}}
await b.close()})()""")
import json;(T/'jobs.json').write_text(json.dumps([[k,n,str(p),w,h] for k,n,p,w,h in jobs]))
env=dict(os.environ,NODE_PATH=subprocess.check_output(['npm','root','-g'],text=True).strip())
subprocess.run(['node',str(T/'run.js'),str(T/'jobs.json')],check=True,env=env)
from PIL import Image
for k,n,p,w,h in jobs:
    png=p.with_suffix('.png')
    if k=='shot':
        im=Image.open(png).convert('RGB');im.thumbnail((900,900));im.save(R/'src/img/showcase'/f'{n}.webp',quality=82)
    else:
        im=Image.open(png).convert('RGB');im.thumbnail((540,960));im.save(R/'src/img/showcase'/f'{n}.webp',quality=82)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','1.2','-i',str(p.with_suffix('.webm')),'-t','4','-an','-c:v','libx264','-preset','veryfast','-crf','30','-pix_fmt','yuv420p','-movflags','+faststart','-vf','scale=360:-2',str(R/'src/video/reels'/f'{n}.mp4')],check=True)
print('ok')
