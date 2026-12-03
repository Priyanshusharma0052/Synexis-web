#!/usr/bin/env python3
"""Builds the static site into dist/. No packages needed."""
import shutil, pathlib
from html import escape as e
from urllib.parse import quote
from content import *
from home_sections import home_hero, concepts, compare, playground, healthcheck, bento, BENTO, JOURNEY, phone_story, toolbelt, showreel, about_tpl
from details import D
import json, re
ROOT=pathlib.Path(__file__).parent; OUT=ROOT/'dist'
NAV=[("About","about-us/"),("Services","our-services/"),("Web","service/web-development-services/"),("Marketing","service/digital-marketing-services/"),("Blogs","blogs/"),("Contact","contact-us/")]

def h2(t): return f'<h2 class="split">{e(t)}</h2>'
def sec(title,body,note='',id=''):
    n=f'<p>{e(note)}</p>' if note else ''
    return f'<section class="wrap"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><div class="head">{h2(title)}{n}</div>{body}</section>'
MORE='<span class="more" aria-hidden="true">Learn more <i>+</i></span>'
def dd(key): return f' data-detail="{key}" role="button" tabindex="0" aria-haspopup="dialog"'
def boxes(items,pref=''): return '<div class="grid">'+''.join(f'<article class="box rv"{dd(f"{pref}-{i}") if pref else ""}><h3>{e(a)}</h3><p>{e(b)}</p>{MORE if pref else ""}</article>' for i,(a,b) in enumerate(items))+'</div>'
def tile(r,k,n,d): return f'<a class="tile" href="{r}contact-us/?service={quote(n)}" data-detail="svc-{k}" aria-haspopup="dialog"><img class="ph" src="{r}assets/img/services/{k}.webp" alt="" width="960" height="640" loading="lazy" decoding="async"><div><h3>{e(n)}</h3><p>{e(d)}</p>{MORE}</div></a>'
def say(t): return f'<section class="wrap"><p class="say">{e(t)}</p></section>'
def steps(items,pref=''): return '<ol class="steps">'+''.join(f'<li class="rv"{dd(f"{pref}-{i}") if pref else ""}><h3>{e(a)}</h3><p>{e(b)}</p>{MORE if pref else ""}</li>' for i,(a,b) in enumerate(items))+'</ol>'
def faqs(items): return ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in items)
def stack():
    cols=[('#fff','#0b0d16'),('#ff6b3d','#0b0d16'),('#2b4cff','#fff'),('#0b0d16','#fff')]
    return '<div class="stack">'+''.join(f'<article class="card" style="--n:{i};--bg:{cols[i][0]};--fg:{cols[i][1]}"{dd(f"why-{i}")}><h3>{e(a)}</h3><p>{e(b)}</p>{MORE}</article>' for i,(a,b) in enumerate(WHY))+'</div>'
def marquee():
    row=lambda xs,d,c='': f'<div class="marq {c}" aria-hidden="true"><div class="track" data-dir="{d}">'+''.join(f'<span>{e(x)}</span>' for x in xs)+'</div></div>'
    return f'<div aria-label="Tools: {", ".join(TOOLS)}">'+row(TOOLS[:4],-1)+row(TOOLS[4:],1,'alt')+'</div>'
def orbit(): return sec('Our toolkit','<div class="orbit"><strong>Synexis</strong>'+''.join(f'<span>{e(t)}</span>' for t in TOOLS)+'</div>')
def industries(): return sec('Industries we serve','<div class="chips">'+''.join(f'<button type="button" aria-pressed="false">{e(i)}</button>' for i in INDUSTRIES)+'</div>')
def posts(items): return '<div class="posts">'+''.join(f'<a class="rv" href="{SITE}/{s}/" target="_blank" rel="noopener"><time>{d}</time><h3>{e(t)}</h3><span aria-hidden="true">↗</span></a>' for d,t,s in items)+'</div>'
def cta(r): return f'<div class="flow"><canvas data-flow aria-hidden="true"></canvas><div>{h2("Have a project in mind?")}<a class="btn mag" href="{r}contact-us/">Start a conversation</a></div></div>'
def hero(title,intro): return f'<div class="wrap page-hero"><h1 class="split">{e(title)}</h1><p class="rv">{e(intro)}</p></div>'

def home(r):
    return home_hero(r)+\
    say('We help startups, local businesses and enterprises grow online with data-driven strategy, transparent reporting and results you can measure.')+\
    showreel(r)+concepts(r)+phone_story(r)+\
    f'<div class="hz"><div class="pin2"><div class="wrap">{h2("What we do")}</div><div class="rail">'+''.join(tile(r,*x) for x in SERVICES)+'</div></div></div>'+\
    '<div class="morph" id="morph"><div class="pin"><canvas id="dotsc" aria-hidden="true"></canvas><div class="cap"><div><h3 id="mh">Build it</h3><p id="mp">Custom, responsive websites made for performance, user experience and scale.</p></div><div class="dots"><i class="on"></i><i></i><i></i><i></i></div></div></div></div>'+\
    compare(r)+sec('From idea to growth',steps(JOURNEY,'jr'),'How a project can move from first conversation to ongoing marketing.')+\
    playground()+healthcheck(r)+sec('What you get',bento())+sec('Why Synexis',stack())+marquee()+toolbelt(r)+\
    sec('Latest thinking',posts(POSTS[:3]))+sec('Questions',faqs(FAQ))+cta(r)

def about(r):
    return hero('About Synexis','A digital marketing and web development agency based in Dehradun, serving businesses across Uttarakhand and India.')+\
    say('We provide expert, cost-effective web development and digital marketing built to improve business performance, with a real commitment to customer service.')+\
    sec('Where we are headed',boxes([('Our vision',VISION),('Our mission',MISSION)],'vm'))+sec('Our strengths',boxes(STRENGTHS,'str'))+sec('How we work with you',stack())+orbit()+industries()+cta(r)

def services(r):
    return hero('Our services','From your first website to ongoing campaigns. Choose a card to see what is included.')+\
    '<section class="wrap"><div class="grid">'+''.join(tile(r,*s) for s in SERVICES)+'</div></section>'+marquee()+industries()+cta(r)

def webdev(r):
    return hero('Web development','End-to-end work in Dehradun, from UI and UX design through development to support after launch.')+\
    '<div class="wrap"><canvas class="art rv" data-art="web" style="height:380px;border-radius:28px" aria-hidden="true"></canvas></div>'+\
    sec('What we build',boxes(WEB_OFFER,'webo'))+sec('What goes into it',steps(WEB_STEPS,'ws'))+sec('Questions',faqs([FAQ[1],FAQ[2],FAQ[8],FAQ[9]]))+cta(r)

def dm(r):
    return hero('Digital marketing','Packages for startups, small businesses and established enterprises, shaped around your goals and budget.')+\
    '<div class="wrap"><canvas class="art rv" data-art="marketing" style="height:380px;border-radius:28px" aria-hidden="true"></canvas></div>'+\
    sec('What is included',boxes(DM_OFFER,'dmo'))+say('You see how the work is performing, with transparent processes, tracking and regular reports.')+\
    sec('Questions',faqs([FAQ[0],FAQ[3],FAQ[4],FAQ[5],FAQ[7]]))+cta(r)

def blogs(r):
    return hero('Blogs','Articles on digital marketing and web development. Each one opens on synexis.in.')+f'<section class="wrap">{posts(POSTS)}</section>'+cta(r)

def contact(r):
    tel=''.join(f'<a class="big" href="tel:{a}">{b}</a><br>' for a,b in PHONES)
    opts=''.join(f'<option>{e(s[1])}</option>' for s in SERVICES)
    return f'''<section class="contact"><div class="wrap"><h1 class="split" style="font-size:clamp(54px,12vw,190px)">Let's talk.</h1><p>Questions about our services or how we work? Contact us directly.</p><div class="cgrid"><div class="info"><div><small>Call us</small>{tel}</div><div><small>Email</small><a class="big" href="mailto:{EMAIL}">{EMAIL}</a></div><div><small>Visit</small><a href="{MAP}" target="_blank" rel="noopener">{ADDRESS} ↗</a></div></div>
<form id="form"><label for="fn">Your name<input id="fn" required autocomplete="name"></label><label for="fe">Email<input id="fe" type="email" required autocomplete="email"></label><label for="fp">Phone<input id="fp" type="tel" autocomplete="tel"></label><label for="fs">Service<select id="fs">{opts}</select></label><label for="fm">How can we help?<textarea id="fm" rows="3" required></textarea></label><div class="row"><button class="btn" type="submit">Open email draft</button><button class="btn ghost" type="button" id="copy">Copy message</button></div><p id="status" role="status"></p></form></div></div></section>'''

PAGES={ # path: (builder, title, description, extra scripts)
'':(home,'Synexis Technologies - Digital Marketing Company in Dehradun','Web development and digital marketing agency in Dehradun: SEO, Google Ads, social media, websites and ecommerce.',['hero','morph','studio']),
'about-us/':(about,'About Us | Synexis Technologies','About Synexis Technologies, a web and digital marketing agency in Dehradun.',[]),
'our-services/':(services,'Our Services | Synexis Technologies','Web development, digital marketing, SEO, social media, design, apps and lead generation.',[]),
'service/web-development-services/':(webdev,'Web Development Services in Dehradun | Synexis','Business websites, ecommerce, WordPress, web applications, UI/UX and support.',[]),
'service/digital-marketing-services/':(dm,'Digital Marketing Services in Dehradun | Synexis','SEO, social media, Google Ads, content, conversion optimisation and reporting.',[]),
'blogs/':(blogs,'Blogs | Synexis Technologies','Digital marketing and web development articles from Synexis Technologies.',[]),
'contact-us/':(contact,'Contact Us | Synexis Technologies','Call, email or visit Synexis Technologies at Doon IT Park, Dehradun.',[]),
}

LOADER='<div class="loader" aria-hidden="true">'+''.join(f'<div class="half {c}"><div class="inner"><div class="lab"><i></i>Synexis Technologies</div><div class="words"><b>WEB</b><b>SEO</b><b>ADS</b><b>APP</b><b>SYNEXIS</b></div><p class="tag">Web development and digital marketing, Dehradun.</p><div class="count"><span class="n">0</span><small>%</small></div><div class="line"><i></i></div></div></div>' for c in ('top','bot'))+'</div>'

KICK={'svc':'What we do','why':'Why Synexis','str':'Our strengths','bento':'What you get','webo':'Web development','dmo':'Digital marketing','jr':'From idea to growth','ws':'Web development','vm':'About Synexis'}
def meta(r):
    m={}
    for k,n,d in SERVICES: m[f'svc-{k}']=(n,d,f'{r}assets/img/services/{k}.webp')
    for pref,items in (('why',WHY),('str',STRENGTHS),('bento',[(a,b) for a,b,_ in BENTO]),('webo',WEB_OFFER),('dmo',DM_OFFER),('jr',JOURNEY),('ws',WEB_STEPS),('vm',[('Our vision',VISION),('Our mission',MISSION)])):
        for i,(a,b) in enumerate(items): m[f'{pref}-{i}']=(a,b,'')
    return m
def detail_json(r,body):
    keys=sorted(set(re.findall(r'data-detail="([^"]+)"',body))-{'about'}); m=meta(r); out={}
    for k in keys:
        t,short,img=m[k]; lead,pts,fit,when,svc=D[k]
        out[k]={'k':KICK[k.split('-')[0]],'t':t,'d':short,'l':lead,'p':pts,'f':fit,'m':when,'s':svc,'i':img}
    return json.dumps({'items':out,'tel':PHONES[0][0],'telt':PHONES[0][1],'contact':f'{r}contact-us/','cta':'Start an enquiry'},ensure_ascii=False).replace('</','<\\/')

def layout(path,r,body,title,desc,extra):
    nav=''.join(f'<a href="{r}{h}"{" aria-current=page" if h==path else ""}>{t}</a>' for t,h in NAV)
    soc=''.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in SOCIAL)
    js=''.join(f'<script src="{r}assets/js/{s}.js"></script>\n' for s in extra+['art','motion','scroll','details'])
    dj=detail_json(r,body); tpl=about_tpl(r) if path=='' else ''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;600;700&family=Instrument+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{r}assets/css/base.css">
<link rel="stylesheet" href="{r}assets/css/site.css">
<link rel="stylesheet" href="{r}assets/css/home.css">
<style>img{{max-width:100%}}[hidden]{{display:none!important}}</style>
<script>try{{sessionStorage.getItem('syn-intro')&&document.documentElement.classList.add('seen')}}catch(e){{}}</script>
</head>
<body{' class="wait-load"' if path=="" else ""}>
{LOADER if path=='' else ''}<div class="curtain" aria-hidden="true"></div><div class="progress" aria-hidden="true"></div><div class="cur" aria-hidden="true"></div>
<header class="bar"><a class="brand" href="{r or './'}" aria-label="Synexis Technologies home"><img src="{r}assets/img/logo.webp" data-remote="{LOGO}" alt="Synexis Technologies"></a><button class="menu" type="button" aria-expanded="false">Menu</button><nav class="top">{nav}</nav><a class="btn mag" href="{r}contact-us/">Let's connect</a></header>
<main>
{body}
</main>
{tpl}<script type="application/json" id="details">{dj}</script>
<div class="giant" aria-hidden="true">{''.join(f'<span>{c}</span>' for c in 'SYNEXIS')}</div>
<footer><div class="wrap"><span>© 2026 Synexis Technologies. All rights reserved.<br>{ADDRESS}<br>{PHONES[0][1]} · {PHONES[1][1]} · {EMAIL}</span><nav>{soc}</nav></div></footer>
{js}</body>
</html>
'''

if __name__=='__main__':
    shutil.rmtree(OUT,ignore_errors=True)
    for d in ('css','js','img','video'): shutil.copytree(ROOT/'src'/d,OUT/'assets'/d)
    for path,(fn,title,desc,extra) in PAGES.items():
        r='../'*path.count('/')
        (OUT/path).mkdir(parents=True,exist_ok=True)
        (OUT/path/'index.html').write_text(layout(path,r,fn(r),title,desc,extra),encoding='utf-8')
    nf='<div class="wrap page-hero"><h1>Page not found</h1><p>That address does not exist.</p><a class="btn" href="/">Go to the homepage</a></div>'
    (OUT/'404.html').write_text(layout('404.html','/',nf,'Page not found | Synexis Technologies','Page not found',[]),encoding='utf-8')
    (OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}/{p}</loc></url>\n' for p in PAGES)+'</urlset>\n')
    (OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    print('Built',len(PAGES),'pages into dist/')
