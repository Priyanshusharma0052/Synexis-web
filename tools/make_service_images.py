#!/usr/bin/env python3
"""Renders the 'What we do' card images into src/img/services/<key>.webp.

Needs Python 3, Pillow and Playwright with Chromium (only to regenerate them).
To use your own photo for a card instead, save it over src/img/services/<key>.webp
(keys: web, marketing, social, seo, paid, shop, design, app, leads). 960x640 works best.
"""
import io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).resolve().parent.parent / 'src' / 'img' / 'services'
OUT.mkdir(parents=True, exist_ok=True)

CSS = '''
*{box-sizing:border-box;margin:0;padding:0}
body{width:960px;height:640px;overflow:hidden;font-family:"DM Sans","Inter",sans-serif;color:#0b0d16;position:relative;background:var(--bg)}
.glow{position:absolute;border-radius:50%;filter:blur(90px);opacity:.55}
.grid{position:absolute;inset:0;background-image:linear-gradient(#ffffff0d 1px,transparent 1px),linear-gradient(90deg,#ffffff0d 1px,transparent 1px);background-size:48px 48px;mask-image:radial-gradient(70% 70% at 50% 50%,#000,transparent)}
.abs{position:absolute}
.win{position:absolute;background:#f6f7fc;border-radius:20px;box-shadow:0 40px 80px #0009,0 0 0 1px #ffffff22;overflow:hidden}
.bar{height:34px;background:#e3e6f2;display:flex;align-items:center;gap:7px;padding:0 14px}
.bar i{width:10px;height:10px;border-radius:50%;background:#ff6b3d}.bar i+i{background:#ffc247}.bar i+i+i{background:#2bbf8a}
.bar span{margin-left:10px;background:#fff;border-radius:99px;padding:3px 16px;font-size:12px;color:#5a6078}
.phone{position:absolute;background:#fff;border:9px solid #06070d;border-radius:44px;box-shadow:0 40px 70px #000a,0 0 0 2px #ffffff1f;overflow:hidden}
.phone:before{content:"";position:absolute;left:50%;top:8px;translate:-50% 0;width:70px;height:18px;background:#06070d;border-radius:20px;z-index:3}
.chip{position:absolute;background:#fff;border-radius:99px;padding:12px 22px;font-weight:700;font-size:20px;box-shadow:0 18px 40px #0008;display:flex;align-items:center;gap:10px;white-space:nowrap}
.chip b{width:14px;height:14px;border-radius:50%;background:#2bbf8a;display:block}
.card{position:absolute;background:#fff;border-radius:18px;box-shadow:0 24px 50px #0007;padding:18px}
.ln{height:10px;border-radius:9px;background:#d3d7e8;margin-top:10px}
.blue{background:#2b4cff}.coral{background:#ff6b3d}.purple{background:#7c5cff}.yellow{background:#ffc247}.green{background:#2bbf8a}.ink{background:#0b0d16}
h4{font:700 26px/1.05 "DM Sans";letter-spacing:-.03em}
'''

def page(bg, glows, body):
    g = ''.join(f'<div class="glow" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{c}"></div>' for x, y, s, c in glows)
    return f'<html><head><style>{CSS}</style></head><body style="--bg:{bg}">{g}<div class="grid"></div>{body}</body></html>'

def polyline(vals, w, h, pad=10):
    mx, mn = max(vals), min(vals)
    pts = [(pad + i * (w - 2 * pad) / (len(vals) - 1), h - pad - (v - mn) / (mx - mn) * (h - 2 * pad)) for i, v in enumerate(vals)]
    return ' '.join(f'{x:.0f},{y:.0f}' for x, y in pts), pts

SCENES = {}

# 1 web development
SCENES['web'] = page('linear-gradient(135deg,#0b0d16,#14205c)', [(480, -80, 420, '#2b4cff'), (-60, 380, 300, '#7c5cff')], '''
<div class="win" style="left:70px;top:90px;width:600px;height:420px"><div class="bar"><i></i><i></i><i></i><span>yourbusiness.com</span></div>
 <div style="padding:22px 28px;display:grid;grid-template-columns:1.2fr 1fr;gap:20px;height:386px">
  <div><div style="display:flex;gap:10px;align-items:center;margin-bottom:34px"><div class="blue" style="width:80px;height:20px;border-radius:9px"></div><div class="ln" style="width:44px;margin:0"></div><div class="ln" style="width:44px;margin:0"></div><div class="ink" style="width:70px;height:26px;border-radius:14px;margin-left:auto"></div></div>
   <h4 style="font-size:40px">Your business,<br>beautifully online</h4><div class="ln" style="width:90%;margin-top:22px"></div><div class="ln" style="width:70%"></div><div class="coral" style="width:130px;height:40px;border-radius:22px;margin-top:26px"></div></div>
  <div style="border-radius:20px;background:linear-gradient(135deg,#2b4cff,#7c5cff);position:relative;overflow:hidden"><div class="abs coral" style="width:110px;height:110px;border-radius:50%;left:30px;top:50px"></div><div class="abs" style="width:60px;height:60px;border-radius:50%;background:#fff;right:34px;top:150px"></div><div class="abs yellow" style="width:36px;height:36px;border-radius:50%;right:70px;top:36px"></div></div>
 </div></div>
<div class="phone" style="left:610px;top:200px;width:210px;height:380px;transform:rotate(4deg)"><div style="padding:38px 16px 16px"><div style="height:130px;border-radius:16px;background:linear-gradient(160deg,#ff6b3d,#7c5cff)"></div><h4 style="font-size:20px;margin-top:14px">Mobile ready</h4><div class="ln"></div><div class="ln" style="width:70%"></div><div class="blue" style="height:32px;border-radius:18px;margin-top:18px"></div></div></div>
<div class="chip" style="left:520px;top:70px"><span style="font:700 20px monospace;color:#2b4cff">&lt;/&gt;</span>Clean code</div>
<div class="chip" style="left:90px;top:530px;background:#ff6b3d"><b style="background:#0b0d16"></b>SSL secured</div>''')

# 2 digital marketing
vals = [20, 26, 24, 38, 44, 41, 58, 66, 62, 82, 94]
pl, pts = polyline(vals, 440, 190)
SCENES['marketing'] = page('linear-gradient(135deg,#0b0d16,#1d1550)', [(600, 300, 380, '#7c5cff'), (-60, -60, 300, '#2b4cff')], f'''
<div class="win" style="left:80px;top:80px;width:620px;height:430px;background:#fff"><div class="bar"><i></i><i></i><i></i><span>analytics</span></div>
 <div style="padding:22px 26px">
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px">
   <div style="background:#eef1ff;border-radius:14px;padding:14px"><small style="color:#5a6078;font-weight:600">Visitors</small><h4 style="font-size:32px;margin-top:4px">12.4k</h4></div>
   <div style="background:#fff1ec;border-radius:14px;padding:14px"><small style="color:#5a6078;font-weight:600">Leads</small><h4 style="font-size:32px;margin-top:4px">386</h4></div>
   <div style="background:#e9f9f2;border-radius:14px;padding:14px"><small style="color:#5a6078;font-weight:600">Conversion</small><h4 style="font-size:32px;margin-top:4px">3.1%</h4></div></div>
  <svg width="568" height="220" viewBox="0 0 440 190" style="margin-top:16px"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b4cff" stop-opacity=".35"/><stop offset="1" stop-color="#2b4cff" stop-opacity="0"/></linearGradient></defs>
   <polygon points="10,190 {pl} 430,190" fill="url(#g)"/><polyline points="{pl}" fill="none" stroke="#2b4cff" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="{pts[-1][0]:.0f}" cy="{pts[-1][1]:.0f}" r="9" fill="#ff6b3d" stroke="#fff" stroke-width="4"/></svg></div></div>
<div class="card" style="left:640px;top:150px;width:240px"><small style="color:#5a6078;font-weight:700">TRAFFIC SOURCES</small>
 <svg width="200" height="150" viewBox="0 0 200 150" style="margin-top:6px"><g transform="translate(100 75) rotate(-90)" fill="none" stroke-width="30"><circle r="48" stroke="#eef0f8"/><circle r="48" stroke="#2b4cff" stroke-dasharray="130 302"/><circle r="48" stroke="#ff6b3d" stroke-dasharray="80 302" stroke-dashoffset="-130"/><circle r="48" stroke="#ffc247" stroke-dasharray="50 302" stroke-dashoffset="-210"/></g></svg>
 <div style="display:flex;gap:8px;font-size:13px;font-weight:600"><span style="color:#2b4cff">● Search</span><span style="color:#ff6b3d">● Social</span><span style="color:#c88a00">● Ads</span></div></div>
<div class="chip" style="left:690px;top:430px"><b></b>ROI, tracked</div>''')

# 3 social media
SCENES['social'] = page('linear-gradient(135deg,#1a0f3a,#5a1d6e 55%,#ff6b3d)', [(60, 360, 340, '#ff6b3d'), (620, -60, 340, '#7c5cff')], '''
<div class="phone" style="left:330px;top:34px;width:300px;height:580px;transform:rotate(-3deg)">
 <div style="padding:44px 0 0"><div style="display:flex;gap:10px;align-items:center;padding:0 16px 12px;font-weight:700"><div style="width:36px;height:36px;border-radius:50%;background:conic-gradient(#ff6b3d,#7c5cff,#2b4cff,#ff6b3d)"></div>yourbusiness</div>
 <div style="height:300px;background:#2b4cff;position:relative;overflow:hidden"><div class="abs coral" style="width:210px;height:210px;border-radius:50%;right:-50px;top:-40px"></div><div class="abs purple" style="width:230px;height:230px;border-radius:50%;left:-80px;bottom:-110px"></div><h4 style="position:absolute;left:24px;bottom:30px;color:#fff;font-size:36px">Something<br>worth sharing</h4></div>
 <div style="padding:14px 16px;font-size:26px">♥ &nbsp;💬 &nbsp;↗</div><div class="ln" style="margin:6px 16px;width:60%"></div><div class="ln" style="margin:10px 16px;width:40%"></div></div></div>
<div class="chip" style="left:90px;top:130px"><span style="color:#ff3d7a;font-size:26px">♥</span>Likes and shares</div>
<div class="chip" style="left:640px;top:230px;background:#ff6b3d"><span style="font-size:22px">💬</span>New comment</div>
<div class="chip" style="left:130px;top:460px;background:#0b0d16;color:#fff"><b></b>Growing audience</div>
<div class="abs" style="left:700px;top:90px;font-size:56px;color:#ff6b3d">♥</div><div class="abs" style="left:790px;top:360px;font-size:40px;color:#ff9ac1">♥</div><div class="abs" style="left:190px;top:330px;font-size:34px;color:#fff">♥</div>''')

# 4 SEO
SCENES['seo'] = page('linear-gradient(135deg,#06141f,#0b3a4a)', [(560, -60, 420, '#2bbf8a'), (-80, 400, 320, '#2b4cff')], '''
<div class="win" style="left:90px;top:90px;width:700px;height:440px;background:#fff"><div class="bar"><i></i><i></i><i></i><span>search</span></div>
 <div style="padding:26px 34px"><div style="border-radius:40px;box-shadow:0 0 0 2px #dfe3f1,0 8px 24px #0b0d1614;padding:16px 28px;font-size:22px;color:#333">your service near me <span style="float:right;color:#2b4cff">&#9906;</span></div>
 <div style="margin-top:22px;background:#eef1ff;border-radius:18px;padding:18px 22px;box-shadow:0 0 0 3px #2b4cff;position:relative"><div class="abs blue" style="right:18px;top:-16px;color:#fff;font-weight:700;padding:5px 16px;border-radius:20px;font-size:15px">#1</div><div style="font:700 22px DM Sans;color:#1a3bd1">Your business | Dehradun</div><div style="color:#1f7a4d;font-size:14px;margin:3px 0">yourbusiness.com</div><div class="ln" style="width:92%"></div><div class="ln" style="width:70%"></div></div>
 <div style="margin-top:14px;padding:12px 22px"><div class="ln" style="width:42%;background:#b9bfd8"></div><div class="ln" style="width:90%"></div></div>
 <div style="padding:6px 22px"><div class="ln" style="width:38%;background:#b9bfd8"></div><div class="ln" style="width:84%"></div></div></div></div>
<div class="card" style="left:640px;top:360px;width:250px"><small style="color:#5a6078;font-weight:700">KEYWORD RANKING</small><div style="display:flex;align-items:flex-end;gap:10px;height:120px;margin-top:12px"><div class="blue" style="width:30px;height:30%;border-radius:8px"></div><div class="blue" style="width:30px;height:46%;border-radius:8px"></div><div class="blue" style="width:30px;height:62%;border-radius:8px"></div><div class="blue" style="width:30px;height:80%;border-radius:8px"></div><div class="green" style="width:30px;height:100%;border-radius:8px"></div></div></div>
<div class="chip" style="left:610px;top:60px"><b></b>Google Business Profile</div>''')

# 5 paid marketing
SCENES['paid'] = page('linear-gradient(135deg,#1c1203,#4a2a06 60%,#7a3a0c)', [(560, 280, 400, '#ffc247'), (-60, -80, 320, '#ff6b3d')], '''
<div class="win" style="left:70px;top:90px;width:560px;height:340px;background:#fff"><div class="bar"><i></i><i></i><i></i><span>search results</span></div>
 <div style="padding:22px 30px"><div style="border-radius:40px;box-shadow:0 0 0 2px #dfe3f1;padding:12px 24px;font-size:19px;color:#333">best service in dehradun</div>
  <div style="margin-top:18px;padding:14px 4px;border-bottom:1px solid #eee"><div style="font-size:14px;font-weight:700"><span style="border:1.5px solid #222;border-radius:4px;padding:0 5px;font-size:12px">Ad</span> &nbsp;yourbusiness.com</div><div style="font:700 22px DM Sans;color:#1a3bd1;margin:4px 0">Get a free quote today</div><div class="ln" style="width:90%"></div></div>
  <div style="padding:14px 4px"><div class="ln" style="width:40%;background:#b9bfd8"></div><div class="ln" style="width:80%"></div></div></div></div>
<div class="card" style="left:560px;top:330px;width:330px;padding:22px"><small style="color:#5a6078;font-weight:700">CAMPAIGN PERFORMANCE</small>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px"><div style="background:#fff4e0;border-radius:12px;padding:12px"><small>Clicks</small><h4 style="font-size:30px">4,208</h4></div><div style="background:#e9f9f2;border-radius:12px;padding:12px"><small>CTR</small><h4 style="font-size:30px">5.6%</h4></div></div></div>
<div class="abs" style="left:150px;top:420px;width:330px">
 <div class="blue" style="height:62px;border-radius:14px;color:#fff;font:700 21px DM Sans;display:grid;place-items:center">Right audience</div>
 <div class="purple" style="height:62px;border-radius:14px;color:#fff;font:700 21px DM Sans;display:grid;place-items:center;margin:10px 40px 0">Ad click</div>
 <div class="coral" style="height:62px;border-radius:14px;font:700 21px DM Sans;display:grid;place-items:center;margin:10px 80px 0">Enquiry</div></div>
<div class="chip" style="left:600px;top:60px;background:#ffc247"><span style="font-size:22px">▲</span>Google Ads</div>''')

# 6 ecommerce
prod = lambda c, n, p: f'<div style="background:#fff;border-radius:16px;padding:12px;box-shadow:0 0 0 1px #0b0d1614"><div style="height:112px;border-radius:12px;background:{c}"></div><div style="font-weight:700;margin-top:10px;font-size:16px">{n}</div><div style="color:#2b4cff;font-weight:700">{p}</div></div>'
SCENES['shop'] = page('linear-gradient(135deg,#1a0a05,#5a2108 60%,#c2410c)', [(580, 260, 400, '#ff6b3d'), (-60, -60, 300, '#ffc247')], f'''
<div class="win" style="left:70px;top:80px;width:600px;height:440px"><div class="bar"><i></i><i></i><i></i><span>yourstore.com/shop</span></div>
 <div style="padding:20px 26px"><div style="display:flex;align-items:center;margin-bottom:18px"><h4 style="font-size:24px">Shop the collection</h4><div class="ink" style="margin-left:auto;color:#fff;padding:8px 18px;border-radius:20px;font-weight:700;font-size:15px">Cart (3)</div></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px">{prod('linear-gradient(135deg,#2b4cff,#7c5cff)','Classic bag','₹1,499')}{prod('linear-gradient(135deg,#ff6b3d,#ffc247)','Sneakers','₹2,299')}{prod('linear-gradient(135deg,#2bbf8a,#2b4cff)','Watch','₹3,999')}</div>
 <div class="blue" style="margin-top:16px;color:#fff;border-radius:26px;padding:13px;text-align:center;font-weight:700;font-size:17px">Checkout securely →</div></div></div>
<div class="phone" style="left:660px;top:190px;width:210px;height:390px;transform:rotate(4deg)"><div style="padding:40px 14px 14px"><div style="height:150px;border-radius:14px;background:linear-gradient(135deg,#ff6b3d,#ffc247)"></div><h4 style="font-size:20px;margin-top:12px">Sneakers</h4><div style="color:#2b4cff;font-weight:700;margin-top:4px">₹2,299</div><div class="blue" style="height:36px;border-radius:20px;margin-top:16px"></div><div class="ln"></div></div></div>
<div class="chip" style="left:560px;top:50px"><b></b>Easy checkout</div>''')

# 7 graphic design
SCENES['design'] = page('linear-gradient(135deg,#150b2e,#3b1d7a 60%,#7c5cff)', [(560, 280, 400, '#ff6b3d'), (-80, -60, 340, '#2b4cff')], '''
<div class="win" style="left:70px;top:70px;width:560px;height:470px;background:#fff"><div class="bar"><i></i><i></i><i></i><span>brand-identity.fig</span></div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:22px 26px">
  <div style="grid-row:span 2;border-radius:18px;background:#2b4cff;position:relative;overflow:hidden;height:330px"><div class="abs coral" style="width:150px;height:150px;border-radius:50%;left:70px;top:50px"></div><div class="abs yellow" style="width:80px;height:80px;border-radius:22px;left:150px;top:150px;rotate:18deg"></div><div class="abs" style="width:44px;height:44px;border-radius:50%;background:#fff;left:60px;top:190px"></div><h4 style="position:absolute;left:24px;bottom:22px;color:#fff;font-size:34px">Your<br>brand</h4></div>
  <div style="border-radius:18px;background:#f1f2f8;padding:16px"><div style="font:700 76px/1 DM Sans;letter-spacing:-.05em">Aa</div><div class="ln" style="width:70%"></div></div>
  <div style="display:flex;gap:10px;align-items:center"><div class="blue" style="width:64px;height:64px;border-radius:50%"></div><div class="coral" style="width:64px;height:64px;border-radius:50%"></div><div class="yellow" style="width:64px;height:64px;border-radius:50%"></div><div class="ink" style="width:64px;height:64px;border-radius:50%"></div></div>
  <div style="grid-column:span 2;display:flex;gap:10px"><div class="ln" style="flex:1;margin:0"></div></div></div></div>
<div class="card" style="left:620px;top:120px;width:260px;transform:rotate(3deg)"><div style="height:150px;border-radius:12px;background:linear-gradient(135deg,#ff6b3d,#7c5cff)"></div><h4 style="font-size:22px;margin-top:12px">Social creative</h4><div class="ln"></div></div>
<div class="card" style="left:640px;top:360px;width:250px;transform:rotate(-4deg);background:#0b0d16;color:#fff"><small style="color:#aeb5d8;font-weight:700">INFOGRAPHIC</small><div style="display:flex;align-items:flex-end;gap:10px;height:90px;margin-top:10px"><div class="coral" style="width:36px;height:40%;border-radius:8px"></div><div class="yellow" style="width:36px;height:70%;border-radius:8px"></div><div class="blue" style="width:36px;height:100%;border-radius:8px"></div></div></div>
<div class="chip" style="left:90px;top:30px;background:#ffc247"><span style="font-size:20px">✎</span>Pen tool</div>''')

# 8 application development
SCENES['app'] = page('linear-gradient(135deg,#04131a,#0a3a52 60%,#0f8f7e)', [(560, 300, 400, '#2bbf8a'), (-60, -60, 340, '#2b4cff')], '''
<div class="phone" style="left:150px;top:60px;width:260px;height:520px;transform:rotate(-5deg)"><div style="padding:46px 16px 0"><h4 style="font-size:26px">Hello, Asha</h4><div class="ln" style="width:50%"></div>
 <div class="blue" style="height:120px;border-radius:18px;margin-top:18px;position:relative;overflow:hidden"><div class="abs coral" style="width:100px;height:100px;border-radius:50%;right:-20px;top:-30px"></div><div style="position:absolute;left:16px;bottom:14px;color:#fff;font:700 20px DM Sans">Today's tasks</div></div>
 <div style="display:flex;gap:12px;margin-top:14px"><div style="flex:1;height:84px;border-radius:16px;background:#fff1ec"></div><div style="flex:1;height:84px;border-radius:16px;background:#e9f9f2"></div></div><div style="height:60px;border-radius:16px;background:#f1f2f8;margin-top:12px"></div></div>
 <div style="position:absolute;bottom:0;left:0;right:0;height:64px;border-top:1px solid #eee;display:flex;justify-content:space-around;align-items:center"><div class="blue" style="width:26px;height:26px;border-radius:8px"></div><div style="width:26px;height:26px;border-radius:8px;background:#d3d7e8"></div><div style="width:26px;height:26px;border-radius:8px;background:#d3d7e8"></div></div></div>
<div class="phone" style="left:470px;top:110px;width:240px;height:480px;transform:rotate(4deg)"><div style="padding:46px 16px 0"><h4 style="font-size:24px">Dashboard</h4>
 <svg width="190" height="130" viewBox="0 0 190 130" style="margin-top:16px"><polyline points="5,110 40,80 75,92 115,40 150,52 185,12" fill="none" stroke="#2bbf8a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div class="ln"></div><div class="ln" style="width:70%"></div><div class="green" style="height:36px;border-radius:20px;margin-top:20px"></div></div></div>
<div class="card" style="left:690px;top:70px;width:230px;background:#0b0d16;color:#7fe0ff;font:600 15px/1.7 monospace;padding:16px 18px">const app = launch();<br><span style="color:#ffc247">await</span> app.ship();</div>
<div class="chip" style="left:700px;top:520px"><b></b>iOS · Android · Web</div>''')

# 9 lead generation
dot = lambda x, y, c: f'<div class="abs" style="left:{x}px;top:{y}px;width:22px;height:22px;border-radius:50%;background:{c}"></div>'
SCENES['leads'] = page('linear-gradient(135deg,#0b0d16,#13265f 60%,#2b4cff)', [(560, 280, 420, '#ff6b3d'), (-60, -60, 320, '#7c5cff')], f'''
<svg class="abs" style="left:60px;top:70px" width="460" height="480" viewBox="0 0 460 480"><polygon points="0,0 460,0 330,160 130,160" fill="#ffffff22"/><polygon points="130,175 330,175 280,320 180,320" fill="#ffffff33"/><polygon points="180,335 280,335 255,450 205,450" fill="#ff6b3d"/></svg>
{dot(110,20,'#ffc247')}{dot(190,48,'#fff')}{dot(280,12,'#7c5cff')}{dot(350,52,'#2bbf8a')}{dot(150,98,'#fff')}{dot(240,80,'#ffc247')}{dot(320,104,'#fff')}{dot(220,190,'#fff')}{dot(280,210,'#ffc247')}{dot(248,300,'#fff')}
<div class="card" style="left:560px;top:90px;width:330px"><div style="display:flex;gap:12px;align-items:center"><div class="green" style="width:44px;height:44px;border-radius:50%"></div><div><div style="font-weight:700">New enquiry</div><div style="color:#5a6078;font-size:14px">Website form · just now</div></div></div></div>
<div class="card" style="left:600px;top:230px;width:310px"><div style="display:flex;gap:12px;align-items:center"><div class="blue" style="width:44px;height:44px;border-radius:50%"></div><div><div style="font-weight:700">Call request</div><div style="color:#5a6078;font-size:14px">Google Ads · 2 min ago</div></div></div></div>
<div class="card" style="left:560px;top:370px;width:330px"><div style="display:flex;gap:12px;align-items:center"><div class="coral" style="width:44px;height:44px;border-radius:50%"></div><div><div style="font-weight:700">Quote request</div><div style="color:#5a6078;font-size:14px">Social media · 9 min ago</div></div></div></div>
<div class="chip" style="left:90px;top:540px;background:#ffc247"><b style="background:#0b0d16"></b>Qualified leads</div>''')

if __name__ == '__main__':
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={'width': 960, 'height': 640})
        for k, html in SCENES.items():
            pg.set_content(html)
            pg.wait_for_timeout(150)
            im = Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
            im.save(OUT / f'{k}.webp', quality=82, method=6)
            print('saved', k)
        br.close()
