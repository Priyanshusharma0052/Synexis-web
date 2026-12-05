#!/usr/bin/env python3
"""Renders the nine "What we do" images into src/img/services/<key>.webp.
They are original illustrations in the site's colours (not stock photos).
To use a real photo instead, save it as src/img/services/<key>.jpg (or .png/.webp)
and run build.py: the build picks the first file it finds for each key.
Needs: pip install playwright pillow && playwright install chromium"""
import pathlib, io, sys
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'src' / 'img' / 'services'
W, H = 1200, 660

GRAIN = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='260'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#000}
.s{position:relative;width:1200px;height:660px;overflow:hidden;font-family:Inter,'Helvetica Neue',Arial,'DejaVu Sans',sans-serif;color:#0b0d16;background:var(--bg)}
.s::after{content:'';position:absolute;inset:0;pointer-events:none;background:radial-gradient(120% 95% at 50% 42%,transparent 58%,#0007)}
.s::before{content:'';position:absolute;inset:0;z-index:50;pointer-events:none;background:GRAIN;opacity:.05;mix-blend-mode:soft-light}
.a{position:absolute}
.blob{position:absolute;border-radius:50%;filter:blur(80px);opacity:.55}
.win{position:absolute;background:#f4f6ff;border-radius:20px;box-shadow:0 50px 90px #000b,0 0 0 1px #ffffff2a;overflow:hidden}
.chrome{height:38px;background:#e1e5f6;display:flex;gap:8px;align-items:center;padding:0 16px}
.chrome i{width:11px;height:11px;border-radius:50%;background:#ff6b3d}.chrome i:nth-child(2){background:#ffc247}.chrome i:nth-child(3){background:#33c48d}
.chrome span{margin-left:14px;background:#fff;border-radius:99px;padding:5px 16px;font-size:13px;color:#6b7391}
.ln{height:11px;border-radius:6px;background:#cdd3ec;margin:10px 0}
.ln.d{background:#0b0d16}.ln.b{background:#2b4cff}.ln.o{background:#ff6b3d}
.btn2{display:inline-block;background:#ff6b3d;color:#0b0d16;font-weight:800;border-radius:99px;padding:12px 24px;font-size:16px}
.btn2.b{background:#2b4cff;color:#fff}.btn2.d{background:#0b0d16;color:#fff}
.chip{position:absolute;background:#fff;color:#0b0d16;font-weight:800;font-size:19px;border-radius:99px;padding:13px 24px;box-shadow:0 20px 44px #0008;white-space:nowrap}
.chip.o{background:#ff6b3d}.chip.b{background:#2b4cff;color:#fff}.chip.k{background:#0b0d16;color:#fff}
.phone{position:absolute;border-radius:44px;background:#fff;border:10px solid #0f1220;box-shadow:0 50px 90px #000c,0 0 0 2px #ffffff22;overflow:hidden}
.phone::before{content:'';position:absolute;left:50%;top:8px;width:84px;height:22px;margin-left:-42px;border-radius:99px;background:#0f1220;z-index:5}
.glass{position:absolute;background:linear-gradient(135deg,#ffffff2e,#ffffff0f);border:1px solid #ffffff40;border-radius:24px;backdrop-filter:blur(16px);box-shadow:0 30px 70px #0007}
.card{position:absolute;background:#fff;border-radius:22px;box-shadow:0 36px 70px #0009;padding:22px}
.row{display:flex;gap:12px;align-items:center}
.circle{border-radius:50%}
.ico{display:grid;place-items:center;border-radius:50%;color:#fff;font-weight:800}
.bars{display:flex;align-items:flex-end;gap:12px;height:100%}
.bars i{flex:1;border-radius:8px 8px 3px 3px;background:#2b4cff}
svg{display:block}
"""

def icon(name, color='#fff', size=34):
    p = {
        'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4.2-4.2"/>',
        'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
        'cursor': '<path d="M5 3l14 7-6 2-2 6z"/>',
        'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 7 9-7"/>',
        'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
        'heart': '<path d="M12 20s-8-5-8-11a4.5 4.5 0 018-2.6A4.5 4.5 0 0120 9c0 6-8 11-8 11z"/>',
        'share': '<path d="M5 12v7h14v-7M12 15V3M7 8l5-5 5 5"/>',
        'bag': '<path d="M5 8h14l-1 12H6zM9 8a3 3 0 016 0"/>',
        'star': '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
        'check': '<path d="M4 12l5 5L20 6"/>',
        'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.5 3.6-7 8-7s8 2.5 8 7"/>',
        'code': '<path d="M8 6l-6 6 6 6M16 6l6 6-6 6"/>',
        'pen': '<path d="M4 20l4-1 11-11-3-3L5 16zM14 6l3 3"/>',
        'bell': '<path d="M6 17V11a6 6 0 0112 0v6l2 2H4zM10 21h4"/>',
    }[name]
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'

def lines(n, widths=None, cls=''):
    widths = widths or [100, 82, 64, 90, 70]
    return ''.join(f'<div class="ln {cls}" style="width:{widths[i % len(widths)]}%"></div>' for i in range(n))

SCENES = {}

# 1 web ------------------------------------------------------------------
SCENES['web'] = ('radial-gradient(90% 100% at 75% 15%,#2b4cff 0,#131a52 45%,#070914 100%)', f'''
<div class="blob" style="left:700px;top:40px;width:420px;height:380px;background:#2b4cff"></div>
<div class="blob" style="left:40px;top:400px;width:360px;height:260px;background:#ff6b3d;opacity:.32"></div>
<div class="glass" style="left:48px;top:96px;width:330px;height:250px;transform:rotate(-7deg);padding:26px;font:600 15px/1.9 monospace;color:#cfe0ff">
<span style="color:#ff9b7a">&lt;section</span> <span style="color:#8fb0ff">class</span>=<span style="color:#9bf0c8">"hero"</span><span style="color:#ff9b7a">&gt;</span><br>&nbsp;&nbsp;<span style="color:#ff9b7a">&lt;h1&gt;</span>Your business<br>&nbsp;&nbsp;<span style="color:#ff9b7a">&lt;a</span> <span style="color:#8fb0ff">href</span>=<span style="color:#9bf0c8">"/contact"</span><span style="color:#ff9b7a">&gt;</span><br>&nbsp;&nbsp;&nbsp;&nbsp;Get a quote<br><span style="color:#ff9b7a">&lt;/section&gt;</span></div>
<div class="win" style="left:200px;top:120px;width:700px;height:440px;transform:rotate(-3deg)">
 <div class="chrome"><i></i><i></i><i></i><span>yourbusiness.com</span></div>
 <div style="padding:24px 36px"><div class="row" style="justify-content:space-between"><div class="ln b" style="width:110px;height:20px"></div><div class="row" style="gap:26px"><div class="ln" style="width:56px"></div><div class="ln" style="width:56px"></div><div class="ln" style="width:56px"></div></div><span class="btn2 d" style="padding:8px 20px;font-size:13px">Contact</span></div>
 <div class="row" style="gap:36px;margin-top:34px;align-items:flex-start"><div style="flex:1.2"><div style="font:800 40px/1.08 Inter,Arial,sans-serif;letter-spacing:-1px">Your business,<br>beautifully online</div><div style="margin-top:18px">{lines(2,[92,70])}</div><div style="margin-top:18px"><span class="btn2">Get a quote</span></div></div>
 <div style="flex:1;height:190px;border-radius:22px;background:linear-gradient(135deg,#2b4cff,#8b5cf6);position:relative"><div class="circle a" style="right:22px;top:22px;width:92px;height:92px;background:#ff6b3d"></div><div class="a" style="left:22px;bottom:-14px;width:120px;height:70px;border-radius:16px;background:#fff;box-shadow:0 12px 30px #0005"></div></div></div></div></div>
<div class="phone" style="left:850px;top:170px;width:250px;height:460px;transform:rotate(6deg)">
 <div style="padding:46px 22px 0"><div class="ln b" style="width:70px;height:14px"></div><div style="font:800 25px/1.12 Inter,Arial,sans-serif;margin-top:18px">Mobile<br>ready</div>{lines(2,[90,60])}
 <div style="height:130px;border-radius:20px;background:linear-gradient(135deg,#ff6b3d,#8b5cf6);margin-top:12px"></div><div style="margin-top:14px"><span class="btn2 b" style="font-size:14px;padding:10px 20px">Call us</span></div></div></div>
<div class="chip" style="left:150px;top:520px">&lt;/&gt; Clean code</div><div class="chip o" style="left:760px;top:70px">SSL secured</div>
''')

# 2 marketing ------------------------------------------------------------
def node(x, y, name, bg):
    return f'<div class="ico a" style="left:{x}px;top:{y}px;width:104px;height:104px;background:{bg};box-shadow:0 24px 50px #0009,inset 0 0 0 2px #ffffff44">{icon(name,"#fff",46)}</div>'
SCENES['marketing'] = ('radial-gradient(90% 100% at 30% 20%,#5b2bff 0,#1a1060 42%,#06061a 100%)', f'''
<div class="blob" style="left:330px;top:120px;width:480px;height:420px;background:#6d3fd1"></div>
<div class="blob" style="left:900px;top:380px;width:300px;height:260px;background:#ff6b3d;opacity:.35"></div>
<svg class="a" style="left:0;top:0" width="1200" height="660" fill="none" stroke="#ffffff55" stroke-width="2" stroke-dasharray="7 9"><path d="M470 330L220 150M470 330L240 500M470 330L700 120M470 330L720 520M470 330L470 330"/></svg>
<div class="circle a" style="left:370px;top:230px;width:200px;height:200px;background:radial-gradient(circle at 35% 30%,#fff,#a9b8ff 45%,#2b4cff);box-shadow:0 0 120px #6d8dff,0 30px 70px #000a"></div>
<div class="circle a" style="left:415px;top:275px;width:110px;height:110px;border:10px solid #0b0d16aa;background:transparent"></div>
{node(170,100,'search','#33a07f')}{node(190,450,'chat','#e1306c')}{node(650,70,'cursor','#ff9f1c')}{node(680,470,'mail','#2b7bff')}
<div class="card" style="left:830px;top:150px;width:300px;height:230px"><div style="font:700 15px Inter,Arial;color:#6b7391">Growth over time</div><div style="height:140px;margin-top:14px"><div class="bars"><i style="height:30%;background:#cdd3ec"></i><i style="height:42%;background:#aab6f5"></i><i style="height:55%;background:#7b8ff0"></i><i style="height:70%;background:#4a63ee"></i><i style="height:92%;background:#2b4cff"></i></div></div></div>
<div class="chip o" style="left:860px;top:90px">+ new enquiries</div><div class="chip" style="left:60px;top:310px">One plan</div>
''')

# 3 social ---------------------------------------------------------------
SCENES['social'] = ('radial-gradient(90% 100% at 50% 10%,#ff4d8d 0,#5a0f4a 42%,#12041a 100%)', f'''
<div class="blob" style="left:380px;top:60px;width:440px;height:420px;background:#ff6b3d"></div>
<div class="blob" style="left:60px;top:300px;width:300px;height:300px;background:#8b5cf6;opacity:.5"></div>
<div class="phone" style="left:420px;top:44px;width:360px;height:700px;transform:rotate(-3deg)">
 <div style="padding:46px 20px 0"><div class="row"><div class="circle" style="width:46px;height:46px;background:linear-gradient(135deg,#ff6b3d,#e1306c)"></div><div><div class="ln d" style="width:110px;height:12px;margin:0 0 6px"></div><div class="ln" style="width:70px;height:9px;margin:0"></div></div></div>
 <div style="margin-top:16px;height:300px;border-radius:24px;background:linear-gradient(135deg,#2b4cff,#e1306c 60%,#ff9f1c);position:relative;overflow:hidden"><div class="circle a" style="left:40px;top:50px;width:170px;height:170px;background:#ffffff33"></div><div class="a" style="left:140px;top:120px;width:150px;height:150px;border-radius:34px;background:#0b0d16aa;transform:rotate(14deg)"></div><div class="a" style="left:26px;bottom:22px;font:800 30px/1.1 Inter,Arial;color:#fff">Something<br>worth sharing</div></div>
 <div class="row" style="margin-top:16px;gap:20px">{icon('heart','#e1306c',32)}{icon('chat','#0b0d16',32)}{icon('share','#0b0d16',32)}</div>{lines(2,[90,60])}</div></div>
<div class="chip" style="left:170px;top:150px;transform:rotate(-6deg);display:flex;gap:10px;align-items:center">{icon('heart','#e1306c',26)} Loved by your audience</div>
<div class="chip k" style="left:820px;top:260px;transform:rotate(5deg)">New comment</div>
<div class="chip o" style="left:150px;top:470px;transform:rotate(4deg)">Content calendar</div>
<div class="ico a" style="left:860px;top:420px;width:100px;height:100px;background:#e1306c;box-shadow:0 24px 50px #000a">{icon('heart','#fff',46)}</div>
<div class="ico a" style="left:350px;top:360px;width:70px;height:70px;background:#ff6b3d;box-shadow:0 24px 50px #000a">{icon('heart','#fff',32)}</div>
''')

# 4 seo ------------------------------------------------------------------
SCENES['seo'] = ('radial-gradient(90% 100% at 25% 15%,#12b886 0,#0b3d4a 42%,#050f18 100%)', f'''
<div class="blob" style="left:60px;top:80px;width:400px;height:360px;background:#12b886;opacity:.45"></div>
<div class="blob" style="left:800px;top:300px;width:320px;height:300px;background:#2b4cff;opacity:.45"></div>
<div class="win" style="left:150px;top:110px;width:760px;height:450px;transform:rotate(-2deg)">
 <div class="chrome"><i></i><i></i><i></i><span>search</span></div>
 <div style="padding:26px 34px"><div class="row" style="background:#fff;border-radius:99px;padding:14px 22px;box-shadow:0 10px 30px #0002;gap:14px">{icon('search','#2b4cff',26)}<span style="font:600 20px Inter,Arial">best service near me</span></div>
 <div class="row" style="margin-top:26px;background:#e8fff6;border:2px solid #12b886;border-radius:18px;padding:18px 20px;gap:18px;box-shadow:0 16px 40px #12b88644"><div class="ico" style="width:54px;height:54px;background:#12b886;font-size:22px">#1</div><div style="flex:1"><div class="ln b" style="width:55%;height:14px;margin:0 0 10px"></div>{lines(2,[95,70])}</div>{icon('star','#ffb703',34)}</div>
 <div class="row" style="margin-top:16px;padding:14px 20px;gap:18px;opacity:.75"><div class="ico" style="width:46px;height:46px;background:#cdd3ec;color:#6b7391;font-size:18px">2</div><div style="flex:1"><div class="ln" style="width:45%;height:13px;margin:0 0 9px"></div>{lines(1,[85])}</div></div>
 <div class="row" style="padding:14px 20px;gap:18px;opacity:.55"><div class="ico" style="width:46px;height:46px;background:#cdd3ec;color:#6b7391;font-size:18px">3</div><div style="flex:1"><div class="ln" style="width:40%;height:13px;margin:0 0 9px"></div>{lines(1,[80])}</div></div></div></div>
<div class="circle a" style="left:800px;top:70px;width:230px;height:230px;border:20px solid #fff;background:#ffffff1f;backdrop-filter:blur(3px);box-shadow:0 40px 80px #000a,inset 0 0 40px #ffffff44"></div>
<div class="a" style="left:985px;top:250px;width:26px;height:150px;border-radius:14px;background:#fff;transform:rotate(-38deg);box-shadow:0 30px 60px #0008"></div>
<div class="card" style="left:830px;top:410px;width:290px;height:170px;padding:18px 22px"><div style="font:700 14px Inter,Arial;color:#6b7391">Organic traffic</div><svg width="246" height="100" viewBox="0 0 246 100" fill="none" stroke="#12b886" stroke-width="5" stroke-linecap="round"><path d="M4 90C40 84 60 70 90 66S140 52 160 38 215 14 242 6"/></svg></div>
<div class="chip o" style="left:80px;top:540px">Local SEO</div>
''')

# 5 paid -----------------------------------------------------------------
SCENES['paid'] = ('radial-gradient(90% 100% at 70% 15%,#ff9f1c 0,#6b2a0a 40%,#140805 100%)', f'''
<div class="blob" style="left:100px;top:100px;width:420px;height:380px;background:#ff6b3d;opacity:.5"></div>
<div class="blob" style="left:820px;top:380px;width:320px;height:260px;background:#2b4cff;opacity:.4"></div>
<div class="card" style="left:150px;top:90px;width:420px;height:480px;padding:0;overflow:hidden;transform:rotate(-4deg)">
 <div style="padding:16px 22px" class="row"><div class="circle" style="width:36px;height:36px;background:#0b0d16"></div><div><div class="ln d" style="width:100px;height:11px;margin:0 0 5px"></div><div style="font:600 12px Inter,Arial;color:#6b7391">Sponsored</div></div></div>
 <div style="height:250px;background:linear-gradient(135deg,#2b4cff,#8b5cf6 55%,#ff6b3d);position:relative"><div class="a circle" style="left:60px;top:50px;width:150px;height:150px;background:#ffffff30"></div><div class="a" style="left:190px;top:90px;width:150px;height:130px;border-radius:30px;background:#0b0d16b0;transform:rotate(-10deg)"></div><div class="a" style="left:26px;bottom:20px;font:800 32px/1.08 Inter,Arial;color:#fff">Your offer,<br>seen today</div></div>
 <div class="row" style="justify-content:space-between;padding:20px 22px"><div style="flex:1">{lines(2,[85,55])}</div><span class="btn2">Learn more</span></div></div>
<div class="circle a" style="left:470px;top:345px;width:120px;height:120px;border:4px solid #ffffffaa"></div><div class="circle a" style="left:440px;top:315px;width:180px;height:180px;border:3px solid #ffffff55"></div>
<svg class="a" style="left:500px;top:370px;filter:drop-shadow(0 12px 20px #0008)" width="90" height="90" viewBox="0 0 24 24" fill="#fff" stroke="#0b0d16" stroke-width="1.2" stroke-linejoin="round"><path d="M5 3l14 7-6 2-2 6z"/></svg>
<div class="card" style="left:700px;top:90px;width:410px;height:250px"><div style="font:700 15px Inter,Arial;color:#6b7391">Ad performance</div><svg width="366" height="150" viewBox="0 0 366 150" fill="none"><path d="M6 130C60 124 90 100 140 92S220 60 262 44 330 16 360 8" stroke="#ff6b3d" stroke-width="6" stroke-linecap="round"/><path d="M6 140C60 138 100 128 150 122S250 104 360 92" stroke="#cdd3ec" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 10"/></svg></div>
<svg class="a" style="left:760px;top:370px" width="330" height="230" viewBox="0 0 330 230"><path d="M0 0H330L270 70H60Z" fill="#ffffff33"/><path d="M60 80H270L225 140H105Z" fill="#ffffff55"/><path d="M105 150H225L195 210H135Z" fill="#ff6b3d"/></svg>
<div class="chip" style="left:760px;top:400px;transform:rotate(-3deg)">Right audience</div><div class="chip k" style="left:900px;top:490px">Enquiry</div>
''')

# 6 shop -----------------------------------------------------------------
def product(x, y, shape, c1, c2, name):
    shapes = {
        'sphere': f'<div class="circle a" style="left:46px;top:30px;width:118px;height:118px;background:radial-gradient(circle at 35% 30%,#fff,{c1} 40%,{c2});box-shadow:0 22px 30px #0004"></div>',
        'cube': f'<div class="a" style="left:48px;top:34px;width:114px;height:114px;border-radius:26px;background:linear-gradient(135deg,{c1},{c2});transform:rotate(12deg);box-shadow:0 22px 30px #0004"></div>',
        'cyl': f'<div class="a" style="left:66px;top:20px;width:80px;height:140px;border-radius:22px;background:linear-gradient(90deg,{c2},{c1} 45%,{c2});box-shadow:0 22px 30px #0004"></div>',
    }[shape]
    return f'<div class="card" style="left:{x}px;top:{y}px;width:210px;height:300px;padding:0;overflow:hidden"><div style="height:180px;background:#eef1ff;position:relative">{shapes}</div><div style="padding:14px 18px"><div style="font:700 16px Inter,Arial">{name}</div><div class="ln b" style="width:40%;margin:8px 0 12px"></div><span class="btn2 d" style="font-size:13px;padding:8px 16px">Add to cart</span></div></div>'
SCENES['shop'] = ('radial-gradient(90% 100% at 20% 10%,#ff6b3d 0,#5b1d52 42%,#10051a 100%)', f'''
<div class="blob" style="left:60px;top:60px;width:400px;height:380px;background:#ff6b3d;opacity:.5"></div>
<div class="blob" style="left:760px;top:300px;width:360px;height:320px;background:#8b5cf6;opacity:.5"></div>
{product(60,170,'sphere','#2b4cff','#0b1a6b','Product one')}{product(300,120,'cube','#ff6b3d','#a8300f','Product two')}{product(540,170,'cyl','#33c48d','#0b6b4a','Product three')}
<div class="a" style="left:830px;top:140px;width:290px;height:360px;transform:rotate(6deg);filter:drop-shadow(0 40px 50px #000a)"><svg width="290" height="360" viewBox="0 0 290 360"><path d="M20 90H270L252 340H38Z" fill="#fff"/><path d="M90 90V70a55 55 0 01110 0v20" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/><path d="M20 90H270L262 150H28Z" fill="#ffffff55"/></svg><div class="a circle" style="left:90px;top:170px;width:110px;height:110px;background:#ff6b3d;display:grid;place-items:center;font:800 46px Inter,Arial;color:#0b0d16">S</div></div>
<div class="ico a" style="left:1040px;top:120px;width:70px;height:70px;background:#0b0d16;font-size:30px;box-shadow:0 20px 40px #000a">3</div>
<div class="chip" style="left:90px;top:530px">Secure checkout</div><div class="chip o" style="left:420px;top:520px">Mobile friendly</div>
''')

# 7 design ---------------------------------------------------------------
SCENES['design'] = ('radial-gradient(90% 100% at 80% 15%,#e1306c 0,#3a1160 42%,#0a0618 100%)', f'''
<div class="blob" style="left:700px;top:60px;width:420px;height:380px;background:#e1306c;opacity:.5"></div>
<div class="blob" style="left:60px;top:360px;width:380px;height:300px;background:#2b4cff;opacity:.5"></div>
<div class="win" style="left:130px;top:90px;width:640px;height:470px;transform:rotate(-3deg);background:#fff">
 <div class="chrome"><i></i><i></i><i></i><span>brand-board</span></div>
 <div style="padding:30px 36px" class="row"><div style="width:240px;height:240px;border-radius:30px;background:linear-gradient(135deg,#0b0d16,#2b4cff);position:relative;flex:none"><div class="a circle" style="left:52px;top:46px;width:100px;height:100px;background:#ff6b3d"></div><div class="a" style="left:100px;top:100px;width:94px;height:94px;border-radius:18px;background:#fff;transform:rotate(14deg);mix-blend-mode:normal"></div></div>
 <div style="flex:1;padding-left:20px"><div style="font:800 70px/1 Inter,Arial;letter-spacing:-3px">Aa</div><div style="font:600 17px Inter,Arial;color:#6b7391;margin-top:6px">Brand typography</div><div class="row" style="margin-top:20px;gap:10px"><div class="circle" style="width:44px;height:44px;background:#2b4cff"></div><div class="circle" style="width:44px;height:44px;background:#ff6b3d"></div><div class="circle" style="width:44px;height:44px;background:#0b0d16"></div><div class="circle" style="width:44px;height:44px;background:#e1306c"></div></div></div></div>
 <div style="padding:0 36px"><svg width="560" height="110" viewBox="0 0 560 110" fill="none"><path d="M10 90C100 -10 200 130 300 50S470 10 550 70" stroke="#0b0d16" stroke-width="4" stroke-linecap="round"/><g fill="#fff" stroke="#2b4cff" stroke-width="3"><rect x="2" y="82" width="16" height="16"/><rect x="292" y="42" width="16" height="16"/><rect x="542" y="62" width="16" height="16"/></g><path d="M300 50L350 8M300 50L250 92" stroke="#2b4cff" stroke-width="2"/><circle cx="350" cy="8" r="6" fill="#2b4cff"/><circle cx="250" cy="92" r="6" fill="#2b4cff"/></svg></div></div>
<div class="card" style="left:830px;top:170px;width:270px;height:300px;transform:rotate(5deg)"><div style="font:700 15px Inter,Arial;color:#6b7391;margin-bottom:14px">Social creative</div><div style="height:200px;border-radius:18px;background:linear-gradient(135deg,#ff9f1c,#e1306c 60%,#8b5cf6);position:relative;overflow:hidden"><div class="a" style="left:24px;bottom:20px;font:800 30px/1.08 Inter,Arial;color:#fff">Make it<br>stand out</div><div class="a circle" style="right:-20px;top:-20px;width:120px;height:120px;background:#ffffff33"></div></div></div>
<div class="ico a" style="left:760px;top:470px;width:96px;height:96px;background:#0b0d16;box-shadow:0 24px 50px #000a">{icon('pen','#fff',42)}</div>
<div class="chip" style="left:90px;top:560px">Branding</div><div class="chip o" style="left:300px;top:565px">Creatives</div>
''')

# 8 app ------------------------------------------------------------------
SCENES['app'] = ('radial-gradient(90% 100% at 25% 15%,#4f46e5 0,#10215a 42%,#050a18 100%)', f'''
<div class="blob" style="left:460px;top:80px;width:420px;height:400px;background:#22b8e0;opacity:.45"></div>
<div class="blob" style="left:60px;top:380px;width:320px;height:260px;background:#8b5cf6;opacity:.5"></div>
<div class="phone" style="left:300px;top:70px;width:290px;height:560px;transform:rotate(-7deg)">
 <div style="padding:52px 22px 0"><div style="font:800 28px Inter,Arial">Services</div>{''.join(f'<div class="row" style="margin-top:14px;background:#f1f3ff;border-radius:18px;padding:12px"><div class="ico" style="width:46px;height:46px;border-radius:14px;background:{c}"></div><div style="flex:1"><div class="ln d" style="width:70%;height:10px;margin:0 0 7px"></div><div class="ln" style="width:48%;height:8px;margin:0"></div></div></div>' for c in ['#2b4cff','#ff6b3d','#33c48d','#8b5cf6'])}</div>
 <div class="row a" style="left:0;right:0;bottom:0;height:70px;background:#fff;border-top:1px solid #e1e5f6;justify-content:space-around"><div class="circle" style="width:26px;height:26px;background:#2b4cff"></div><div class="circle" style="width:26px;height:26px;background:#cdd3ec"></div><div class="circle" style="width:26px;height:26px;background:#cdd3ec"></div></div></div>
<div class="phone" style="left:640px;top:120px;width:290px;height:560px;transform:rotate(6deg)">
 <div style="padding:52px 22px 0"><div style="font:600 15px Inter,Arial;color:#6b7391">Overview</div><div style="font:800 40px Inter,Arial;letter-spacing:-1px">Dashboard</div>
 <div style="height:170px;margin-top:16px;border-radius:22px;background:linear-gradient(135deg,#2b4cff,#8b5cf6);padding:18px"><div class="bars" style="gap:10px"><i style="height:35%;background:#ffffff66"></i><i style="height:55%;background:#ffffff88"></i><i style="height:45%;background:#ffffff66"></i><i style="height:80%;background:#fff"></i><i style="height:65%;background:#ffffff88"></i></div></div>
 <div class="row" style="margin-top:16px;gap:12px"><div style="flex:1;height:90px;border-radius:18px;background:#ffece5"></div><div style="flex:1;height:90px;border-radius:18px;background:#e5fbf2"></div></div></div></div>
<div class="glass" style="left:90px;top:130px;width:230px;height:140px;padding:20px;transform:rotate(-5deg);font:600 17px/1.7 monospace;color:#d6e4ff"><span style="color:#ff9b7a">const</span> app = {{<br>&nbsp;&nbsp;mobile: <span style="color:#9bf0c8">true</span>,<br>&nbsp;&nbsp;web: <span style="color:#9bf0c8">true</span><br>}}</div>
<div class="ico a" style="left:960px;top:90px;width:96px;height:96px;background:#22b8e0;box-shadow:0 24px 50px #000a">{icon('code','#fff',44)}</div>
<div class="chip" style="left:80px;top:470px;transform:rotate(-3deg)">Mobile and web</div><div class="chip o" style="left:960px;top:470px;transform:rotate(4deg);display:flex;gap:10px;align-items:center">{icon('bell','#0b0d16',24)} New order</div>
''')

# 9 leads ----------------------------------------------------------------
dots = ''.join(f'<div class="circle a" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{c};box-shadow:0 10px 22px #0006"></div>' for x, y, s, c in [(60,70,40,'#ff6b3d'),(130,40,30,'#fff'),(200,95,44,'#8fb0ff'),(290,50,34,'#ff6b3d'),(350,115,40,'#fff'),(110,150,34,'#8fb0ff'),(240,170,38,'#ff6b3d'),(60,220,30,'#fff')])
SCENES['leads'] = ('radial-gradient(90% 100% at 20% 15%,#0ea5a4 0,#0b3a55 42%,#040e1a 100%)', f'''
<div class="blob" style="left:80px;top:100px;width:420px;height:380px;background:#22b8e0;opacity:.45"></div>
<div class="blob" style="left:820px;top:380px;width:320px;height:260px;background:#ff6b3d;opacity:.4"></div>
{dots}
<svg class="a" style="left:60px;top:250px;filter:drop-shadow(0 30px 40px #000a)" width="470" height="360" viewBox="0 0 470 360"><path d="M0 0H470L380 120H90Z" fill="#ffffff40"/><path d="M90 135H380L330 235H140Z" fill="#ffffff70"/><path d="M140 250H330L295 350H175Z" fill="#ff6b3d"/></svg>
<div class="card" style="left:640px;top:100px;width:440px;height:400px;transform:rotate(3deg)"><div class="row" style="justify-content:space-between"><div style="font:800 26px Inter,Arial">Enquiry</div><div class="ico" style="width:40px;height:40px;background:#33c48d">{icon('check','#fff',22)}</div></div>
 <div style="margin-top:18px;height:50px;border-radius:14px;background:#f1f3ff;padding:16px 18px"><div class="ln d" style="width:40%;height:10px;margin:0"></div></div>
 <div style="margin-top:12px;height:50px;border-radius:14px;background:#f1f3ff;padding:16px 18px"><div class="ln" style="width:55%;height:10px;margin:0"></div></div>
 <div style="margin-top:12px;height:96px;border-radius:14px;background:#f1f3ff;padding:16px 18px">{lines(2,[85,60])}</div><div style="margin-top:16px"><span class="btn2">Send enquiry</span></div></div>
<div class="chip k" style="left:560px;top:60px;display:flex;gap:10px;align-items:center;transform:rotate(-4deg)">{icon('bell','#fff',24)} New lead</div>
<div class="chip" style="left:760px;top:530px;display:flex;gap:10px;align-items:center">{icon('user','#0b0d16',24)} Ready to talk</div>
<div class="chip o" style="left:90px;top:560px">Attract. Nurture. Convert.</div>
''')

def build_html(key, bg, body):
    css = CSS.replace('GRAIN', GRAIN)
    return f'<!doctype html><meta charset="utf-8"><style>{css}</style><div class="s" style="--bg:{bg}">{body}</div>'

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[1:])
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        for key, (bg, body) in SCENES.items():
            if only and key not in only: continue
            pg.set_content(build_html(key, bg, body))
            pg.wait_for_timeout(150)
            png = pg.locator('.s').screenshot()
            Image.open(io.BytesIO(png)).convert('RGB').save(OUT / f'{key}.webp', 'WEBP', quality=80, method=6)
            print('wrote', OUT / f'{key}.webp')
        b.close()

if __name__ == '__main__':
    main()
