"""Makes the three looping hero background videos (abstract concept scenes, no client work).
Needs Playwright (python) + ffmpeg. Output goes to src/video/hero/."""
import pathlib,subprocess,tempfile,shutil
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent
OUT=R/'src/video/hero';OUT.mkdir(parents=True,exist_ok=True)
BASE="""<meta charset=utf-8><style>*{box-sizing:border-box;margin:0}body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:Inter,Arial,sans-serif;color:#fff;background:radial-gradient(900px 600px at 70% 20%,var(--a),transparent 60%),radial-gradient(800px 600px at 10% 90%,var(--b),transparent 60%),#070b24}
.o{position:absolute;border-radius:50%;filter:blur(2px);background:#ffffff0d;animation:fl 6s ease-in-out infinite alternate}
@keyframes fl{to{transform:translate(30px,-40px)}}
.win{position:absolute;border-radius:18px;background:#fff;box-shadow:0 40px 90px #0009;overflow:hidden;animation:fl 5s ease-in-out infinite alternate}
.win .t{height:28px;background:#e9ecf6;display:flex;gap:6px;align-items:center;padding:0 12px}.win .t i{width:9px;height:9px;border-radius:50%;background:#ff6b5d}.win .t i+i{background:#ffc247}.win .t i+i+i{background:#2bbf8a}
.win .b{padding:18px}.win s{display:block;height:10px;border-radius:6px;background:#dfe4f4;margin:9px 0}.win .h{height:22px;width:60%;background:#0b0d16;border-radius:7px;margin-bottom:14px}.win .p{height:120px;border-radius:12px;margin:12px 0;background:linear-gradient(135deg,var(--c1),var(--c2))}
.ph{position:absolute;width:250px;height:520px;border-radius:44px;background:#05060b;padding:10px;box-shadow:0 50px 90px #000a;animation:fl 5s ease-in-out infinite alternate}
.ph .s{height:100%;border-radius:34px;background:#f6f7fb;padding:22px 14px;color:#0b0d16}.ph h4{font-size:22px;margin:24px 4px 12px}.ph .hd{height:120px;border-radius:18px;background:linear-gradient(135deg,var(--c1),var(--c2));margin-bottom:12px}.ph .r{display:flex;gap:10px;align-items:center;background:#fff;border-radius:14px;padding:12px;margin-bottom:9px;box-shadow:0 2px 8px #0b0d1614;font-size:14px;font-weight:600}.ph .r i{width:26px;height:26px;border-radius:8px;background:var(--c1)}
.chip{position:absolute;padding:12px 20px;border-radius:99px;background:#fff;color:#0b0d16;font-weight:700;font-size:22px;box-shadow:0 20px 50px #0007;animation:pop 3s ease-in-out infinite alternate}
@keyframes pop{from{transform:translateY(8px)}to{transform:translateY(-14px)}}
.bars{position:absolute;display:flex;gap:18px;align-items:flex-end;height:300px}.bars i{display:block;width:44px;border-radius:12px 12px 4px 4px;background:linear-gradient(#7da4ff,#2b4cff);animation:up 3.2s ease-in-out infinite alternate}
@keyframes up{from{transform:scaleY(.55)}}.bars i{transform-origin:bottom}
.card{position:absolute;width:380px;border-radius:18px;background:#ffffff14;border:1px solid #ffffff2a;backdrop-filter:blur(8px);padding:18px 20px;animation:fl 5s ease-in-out infinite alternate}.card b{font-size:20px}.card small{display:block;margin-top:6px;color:#ffffffaa;font-size:15px}
</style>"""
def scene(a,b,c1,c2,body): return BASE+f'<body style="--a:{a};--b:{b};--c1:{c1};--c2:{c2}"><div class=o style="width:360px;height:360px;left:60px;top:80px"></div><div class=o style="width:220px;height:220px;right:120px;bottom:60px;animation-delay:-2s"></div>{body}</body>'
def win(x,y,w,d,h='Your business, beautifully online'):
    return f'<div class=win style="left:{x}px;top:{y}px;width:{w}px;animation-delay:{d}s"><div class=t><i></i><i></i><i></i></div><div class=b><div class=h></div><s></s><s style="width:70%"></s><div class=p></div><s></s></div></div>'
SC={
 'h1':scene('#2b4cff55','#6b3fd444','#2b4cff','#4aa3ff',win(520,70,430,0)+win(850,250,360,-1.5)+win(300,330,380,-3)+'<div class=chip style="left:700px;top:520px">Mobile ready</div><div class=chip style="left:430px;top:200px;animation-delay:-1s">Fast &amp; secure</div>'),
 'h2':scene('#0fa3a355','#2b4cff44','#0fa3a3','#7be0d6','<div class=bars style="left:560px;top:260px">'+''.join(f'<i style="height:{h}px;animation-delay:-{i*.4}s"></i>' for i,h in enumerate([120,170,150,230,200,290]))+'</div><div class=card style="left:130px;top:120px"><b>your service near me</b><small>Your business · Top result</small></div><div class=card style="left:150px;top:330px;animation-delay:-2s"><b>+248% enquiries</b><small>Last 90 days</small></div><div class=chip style="left:900px;top:130px">#1 on Google</div><div class=chip style="left:920px;top:480px;animation-delay:-1.4s">Cost per lead ↓</div>'),
 'h3':scene('#e6762b44','#6b3fd455','#6b3fd4','#b79bff',''.join(f'<div class=ph style="left:{x}px;top:{y}px;animation-delay:{d}s;transform:rotate({r}deg)"><div class=s><h4>{t}</h4><div class=hd></div><div class=r><i></i>Booked</div><div class=r><i></i>Out for delivery</div></div></div>' for x,y,d,r,t in [(300,120,0,-8,'Home'),(600,70,-2,0,'Orders'),(900,140,-3.5,9,'Profile')])+'<div class=chip style="left:500px;top:610px">Android · iOS · Web</div>'),
}
tmp=pathlib.Path(tempfile.mkdtemp())
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,h in SC.items():
        f=tmp/f'{k}.html';f.write_text(h)
        c=b.new_context(viewport={'width':1280,'height':720},record_video_dir=str(tmp/'v'),record_video_size={'width':1280,'height':720})
        pg=c.new_page();pg.goto('file://'+str(f));pg.wait_for_timeout(8000);pg.screenshot(path=str(tmp/f'{k}.jpg'),type='jpeg',quality=85);vp=pg.video.path();c.close()
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','1','-i',vp,'-t','6','-an','-c:v','libx264','-preset','veryfast','-crf','29','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/f'{k}.mp4')],check=True)
        shutil.copy(tmp/f'{k}.jpg',OUT/f'{k}.jpg')
    b.close()
print('ok')
