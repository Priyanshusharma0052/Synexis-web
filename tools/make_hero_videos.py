"""Makes three simple, looping 16:9 hero background videos (soft animated gradients and lines, no people, no text).
Needs Playwright (python), Pillow and ffmpeg. Output: src/video/hero/h1.mp4, h2.mp4, h3.mp4 (+ .jpg posters)."""
import pathlib, subprocess, tempfile
from playwright.sync_api import sync_playwright
from PIL import Image

R = pathlib.Path(__file__).resolve().parent.parent
OUT = R / 'src/video/hero'
OUT.mkdir(parents=True, exist_ok=True)

BASE = """<meta charset=utf-8><style>*{margin:0;box-sizing:border-box}html,body{width:1280px;height:720px;overflow:hidden;background:#060a22}
.l{position:absolute;inset:0}
@keyframes a{to{transform:translate(var(--x),var(--y)) scale(var(--s,1))}}
.b{position:absolute;border-radius:50%;filter:blur(90px);opacity:.75;animation:a 8s ease-in-out infinite alternate}
</style>"""

S = {}
# 1: slow aurora blobs
S['h1'] = BASE + """<div class=l><i class=b style="width:760px;height:760px;left:-120px;top:-200px;background:#2b4cff;--x:380px;--y:140px;--s:1.2"></i>
<i class=b style="width:640px;height:640px;right:-100px;top:60px;background:#7a4dff;--x:-300px;--y:90px"></i>
<i class=b style="width:700px;height:700px;left:260px;bottom:-380px;background:#1fb6ff;--x:260px;--y:-120px;--s:1.15"></i></div>
<div class=l style="background:radial-gradient(ellipse at 50% 50%,transparent 40%,#060a22cc)"></div>"""
# 2: flowing wave lines
paths = ''.join(
    f'<path d="M-40 {330+i*22} C 260 {190+i*18}, 520 {520-i*10}, 820 {330+i*12} S 1180 {200+i*20}, 1340 {300+i*16}" '
    f'stroke="rgba({120+i*8},{150+i*5},255,{.55-i*.03:.2f})" style="animation-delay:-{i*.5}s"/>' for i in range(12))
S['h2'] = BASE + """<style>svg{position:absolute;inset:0}path{fill:none;stroke-width:2;animation:w 8s ease-in-out infinite alternate}@keyframes w{to{transform:translateY(46px)}}</style>
<div class=l style="background:radial-gradient(800px 500px at 75% 30%,#2b4cff55,transparent 70%),radial-gradient(700px 500px at 15% 90%,#6b3fd444,transparent 70%)"></div>
<svg viewBox="0 0 1280 720">""" + paths + "</svg>"
# 3: rising soft dots
dots = ''.join(
    f'<i class=d style="left:{(i*97)%1280}px;top:{600+(i*53)%160}px;width:{3+i%4*2}px;height:{3+i%4*2}px;'
    f'animation-delay:-{(i*0.37)%8:.2f}s;animation-duration:{6+i%5}s"></i>' for i in range(70))
S['h3'] = BASE + """<style>.d{position:absolute;border-radius:50%;background:#8fb4ff;animation:r 8s linear infinite}@keyframes r{from{transform:translateY(40px);opacity:0}15%{opacity:.8}85%{opacity:.8}to{transform:translateY(-760px);opacity:0}}</style>
<div class=l style="background:radial-gradient(900px 600px at 30% 80%,#1fb6ff44,transparent 70%),radial-gradient(800px 600px at 80% 20%,#2b4cff55,transparent 70%)"></div>""" + dots

tmp = pathlib.Path(tempfile.mkdtemp())
with sync_playwright() as p:
    b = p.chromium.launch()
    for k, h in S.items():
        f = tmp / f'{k}.html'
        f.write_text(h)
        c = b.new_context(viewport={'width': 1280, 'height': 720}, record_video_dir=str(tmp / 'v'), record_video_size={'width': 1280, 'height': 720})
        pg = c.new_page()
        pg.goto('file://' + str(f))
        pg.wait_for_timeout(9500)
        pg.screenshot(path=str(tmp / f'{k}.png'))
        vp = pg.video.path()
        c.close()
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '1.2', '-i', vp, '-t', '8', '-an', '-c:v', 'libx264', '-preset', 'veryfast',
                        '-crf', '30', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(OUT / f'{k}.mp4')], check=True)
        Image.open(tmp / f'{k}.png').convert('RGB').save(OUT / f'{k}.jpg', quality=70)
    b.close()
print('ok')
