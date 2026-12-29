#!/usr/bin/env python3
"""Builds the static site into dist/. No packages needed."""
import shutil, pathlib, json
from html import escape as e
from urllib.parse import quote
from content import *
from details import DETAILS, ABOUT, dc, MISSING
from trust_sections import testimonials, faq16, rail
from new_sections import hero_strip,stats,features,showcase,service_grid,audiences,why_grid,final_cta
from i18n import LANGS, translate, relink, extras
from svc2 import page as svc_page
from svc_pages import SLUG as SVC_SLUG
from lean_sections import services5, reels_section, video_hero, ticker, ascend_hero, hero_collage, work_reels, work_web, work_apps, footer as lean_footer, DETAIL
from home_sections import home_hero, concepts, compare, playground, healthcheck, bento, JOURNEY, phone_story, toolbelt, showreel
from sites import SITES
ROOT=pathlib.Path(__file__).parent; OUT=ROOT/'dist'
def svc_img(k):
    """File name for a service image. Save your own photo as src/img/services/<key>.jpg to replace the generated one."""
    for ext in ('jpg','jpeg','png','avif','webp'):
        if (ROOT/'src'/'img'/'services'/f'{k}.{ext}').exists(): return f'{k}.{ext}'
    return f'{k}.webp'
NAV=[("Home",""),("About Us","about-us/"),("Our Service","our-services/"),("Our Work","our-work/"),("Blog","blogs/"),("Contact Us","contact-us/")]

def h2(t): return f'<h2 class="split">{e(t)}</h2>'
def sec(title,body,note='',id=''):
    n=f'<p>{e(note)}</p>' if note else ''
    return f'<section class="wrap"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><div class="head">{h2(title)}{n}</div>{body}</section>'
def boxes(items): return '<div class="grid">'+''.join(f'<article class="box rv"{dc(a)}><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a,b in items)+'</div>'
def plain_boxes(items): return '<div class="grid">'+''.join(f'<article class="box"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a,b in items)+'</div>'
def tile(r,k,n,d): return f'<a class="tile" href="{r}contact-us/?service={quote(n)}"{dc(n,False)}><img class="ph" src="{r}assets/img/services/{svc_img(k)}" alt="" width="1200" height="660" decoding="async"><div><h3>{e(n)}</h3><p>{e(d)}</p></div></a>'
def say(t): return f'<section class="wrap"><p class="say">{e(t)}</p></section>'
def steps(items): return '<ol class="steps">'+''.join(f'<li class="rv"{dc(a)}><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in items)+'</ol>'
def faqs(items): return ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in items)
def stack():
    cols=[('#fff','#0b0d16'),('#e6eeff','#0b0d16'),('linear-gradient(135deg,#2b4cff,#4aa3ff)','#fff'),('linear-gradient(160deg,#1c2a7a,#0b1030)','#fff')]
    return '<div class="stack">'+''.join(f'<article class="card" style="--n:{i};--bg:{cols[i][0]};--fg:{cols[i][1]}"{dc(a)}><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i,(a,b) in enumerate(WHY))+'</div>'
def marquee():
    row=lambda xs,d,c='': f'<div class="marq {c}" aria-hidden="true"><div class="track" data-dir="{d}">'+''.join(f'<span>{e(x)}</span>' for x in xs)+'</div></div>'
    return f'<div aria-label="Tools: {", ".join(TOOLS)}">'+row(TOOLS[:4],-1)+row(TOOLS[4:],1,'alt')+'</div>'
def orbit(): return sec('Our toolkit','<div class="orbit"><strong>Synexis</strong>'+''.join(f'<span>{e(t)}</span>' for t in TOOLS)+'</div>')
INDUSTRY_PHOTOS={
    'Logistics':'https://images.unsplash.com/photo-1553413077-190dd305871c?auto=format&fit=crop&w=800&q=78',
    'Healthcare':'https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?auto=format&fit=crop&w=800&q=78',
    'Government':'https://images.unsplash.com/photo-1529107386315-e1a2ed48a620?auto=format&fit=crop&w=800&q=78',
    'E-Commerce':'https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?auto=format&fit=crop&w=800&q=78',
    'Energy':'https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?auto=format&fit=crop&w=800&q=78',
    'Education':'https://images.unsplash.com/photo-1509062522246-3755977927d7?auto=format&fit=crop&w=800&q=78',
    'Manufacturing':'https://images.unsplash.com/photo-1504917595217-d4dc5ebe6122?auto=format&fit=crop&w=800&q=78',
    'Technology':'https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=800&q=78',
}
def industries():
    cards=''.join(f'<article><img src="{INDUSTRY_PHOTOS[i]}" alt="{e(i)} workplace" loading="lazy" decoding="async" width="800" height="520"><div><b>{e(i)}</b><small>Digital solutions tailored to your sector.</small></div></article>' for i in INDUSTRIES)
    dup=cards.replace('<article','<article aria-hidden="true"')
    return f'<section class="wrap industries"><div class="head cen"><p class="eyebrow">Sectors</p>{h2("Industries we serve.")}<p>Focused digital support for businesses with different customers, journeys and goals.</p></div><div class="industry-lane lane"><div class="industry-track ltrack">{cards}{dup}{dup.replace("aria-hidden","data-x")}</div></div></section>'
def posts(items): return '<div class="posts">'+''.join(f'<a class="rv" href="{SITE}/{s}/" target="_blank" rel="noopener"><time>{d}</time><h3>{e(t)}</h3><span aria-hidden="true">↗</span></a>' for d,t,s in items)+'</div>'
def cta(r): return f'<div class="flow"><div class="flow-copy">{h2("Have a project in mind?")}<a class="btn mag" href="{r}contact-us/">Start a conversation</a></div><div class="cta-companion" aria-hidden="true"><i class="companion-orbit"></i><i class="companion-body"><b></b><em></em></i><i class="companion-star star-a">✦</i><i class="companion-star star-b">✦</i></div></div>'
def hero(title,intro): return f'<div class="wrap page-hero"><h1 class="split">{e(title)}</h1><p class="rv">{e(intro)}</p></div>'
def project_gallery(r):
    picks = SITES[:3]
    cards = ''.join(f'<a href="{u}" target="_blank" rel="noopener"><img src="{r}assets/img/sites/{k}.webp" alt="{e(n)} website" loading="lazy" width="600" height="375"><span>{e(n)} <b aria-hidden="true">↗</b></span></a>' for k,n,_t,u in picks)
    return f'<section class="wrap project-gallery"><div class="head"><p class="eyebrow">Recent work</p><h2 class="split">Real work for real businesses.</h2></div><div>{cards}</div></section>'
def perspective(title, intro, items):
    """A compact, content-led section for inner pages—no decorative image cards."""
    return f'<section class="wrap perspective"><div class="head"><p class="eyebrow">How we think</p>{h2(title)}<p>{e(intro)}</p></div>{plain_boxes(items)}</section>'
def signal(items):
    return '<section class="wrap signal"><div class="signal-grid">'+''.join(f'<article><b>{e(a)}</b><p>{e(b)}</p></article>' for a,b in items)+'</div></section>'
def foundation():
    return '''<section class="wrap foundation"><div class="foundation-copy"><p class="eyebrow">The foundation</p><h2 class="split">A connected digital presence.</h2><p>Website, search and campaigns should make one clear journey for the people you want to reach.</p><a class="btn ghost" href="our-services/">Explore our services <span aria-hidden="true">→</span></a></div><div class="foundation-list"><article><b>01</b><div><h3>Clarity first</h3><p>Pages that explain what you do, why it matters and what a visitor should do next.</p></div></article><article><b>02</b><div><h3>Built to be found</h3><p>Search, local visibility and useful content working together from day one.</p></div></article><article><b>03</b><div><h3>Measured growth</h3><p>Campaigns and reports focused on enquiries, not vanity numbers.</p></div></article></div></section>'''
def home_contact(r):
    opts=''.join(f'<option>{e(s[1])}</option>' for s in SERVICES)
    return f'''<section class="home-contact"><div class="wrap home-contact-grid"><div class="home-contact-copy"><p class="eyebrow">Contact us</p><h2>Any query? Let’s talk.</h2><p>Tell us what you are planning. Our team will help you find the best next step.</p><a href="tel:{PHONES[0][0]}">{PHONES[0][1]}</a><a href="mailto:{EMAIL}">{EMAIL}</a></div><form class="home-contact-form" action="mailto:{EMAIL}" method="post" enctype="text/plain"><label>Your name<input name="Name" required autocomplete="name"></label><label>Email<input name="Email" type="email" required autocomplete="email"></label><label>Phone<input name="Phone" type="tel" autocomplete="tel"></label><label>Service<select name="Service">{opts}</select></label><label class="home-message">How can we help?<textarea name="Message" rows="3" required></textarea></label><button class="btn solid" type="submit">Start a conversation <span aria-hidden="true">→</span></button></form></div></section>'''

def about_values():
    return f'''<section class="about-values"><div class="wrap about-value-grid"><article><p class="eyebrow">Our vision</p><h2>Digital progress for every ambitious business.</h2><p>{e(VISION)}</p></article><article><p class="eyebrow">Our mission</p><h2>Make digital work clear, useful and measurable.</h2><p>{e(MISSION)}</p></article></div></section>'''

def about_intro():
    return '''<section class="about-intro"><div class="wrap about-intro-grid"><div><p class="eyebrow">About Synexis Technologies</p><h2>Partner with us to elevate your online presence and drive measurable success.</h2><p>At Synexis Technologies, we provide expert, cost-effective web development and digital marketing solutions designed to improve your business performance and align with your goals.</p><p><b>Innovative solutions.</b> We stay ahead with practical technology and creative ideas tailored to your needs.</p><p><b>Transparent communication.</b> We maintain clear, regular communication throughout every project.</p></div><img src="https://synexis.in/wp-content/uploads/2026/06/synexis-technologies-about-1024x1024.webp" alt="Synexis Technologies digital services" loading="lazy" decoding="async" width="1024" height="1024"></div></section>'''
def instagram_reels(r):
    reels=(('instagram-01','Digital marketing'),('instagram-02','Web development'),('instagram-03','Social media marketing'),('instagram-04','Performance campaigns'),('instagram-05','Brand storytelling'),('instagram-06','Product launch'),('instagram-07','Growth strategy'),('instagram-08','Creative design'),('instagram-09','Business solutions'))
    cards=''.join(f'<figure class="ig-reel"><video data-src="{r}assets/video/reels/{name}.mp4" muted loop playsinline preload="none" aria-label="Synexis {title} reel"></video></figure>' for name,title in reels)
    hidden=cards.replace('<figure','<figure aria-hidden="true"')
    repeated=cards+hidden+hidden.replace('aria-hidden="true"','data-x="true"')
    return f'<section class="instagram-reels"><div class="wrap head cen"><p class="eyebrow">Latest reels</p>{h2("Creative work in motion.")}<p>Original short-form videos created by Synexis Technologies.</p></div><div class="ig-lane lane"><div class="ig-track ltrack">{repeated}</div></div></section>'

def home(r):
    return ascend_hero(r)+hero_collage(r)+stats()+services5(r)+foundation()+instagram_reels(r)+work_web(r)+work_apps(r)+toolbelt(r)+faq16(r)+home_contact(r)

def about(r):
    return '<div class="about-page">'+hero('About Synexis','A connected web and digital marketing team for businesses ready to move forward.')+\
    signal([('Based in Dehradun','Working with ambitious businesses across India.'),('One connected team','Strategy, creative, development and marketing together.'),('Built for progress','Clear work and practical decisions that support growth.')])+about_intro()+about_values()+\
    perspective('Useful work, thoughtfully made.','We start with the business goal, then make the digital work clear and useful.',[('Start with the goal','No predefined package—just the work that fits the outcome.'),('Make it useful','Clear, fast experiences that earn attention over time.'),('Keep improving','Measure what matters and make the next step smarter.')])+'<section class="wrap about-strengths"><div class="head cen"><p class="eyebrow">Our strengths</p>'+h2('The people and practices behind the work.')+'</div>'+boxes(STRENGTHS)+'</section>'+industries()+cta(r)+'</div>'

def services(r):
    return hero('Our services','From your first website to ongoing campaigns. Choose a card to start an enquiry.')+\
    '<section class="wrap"><div class="grid">'+''.join(tile(r,*s) for s in SERVICES)+'</div></section>'+marquee()+industries()+cta(r)

def our_work(r):
    return hero('Our work','Websites, reels and apps shaped for real people and real business goals.')+signal([('Websites','Clear journeys that make the next action easy.'),('Reels','Short stories built for attention and recall.'),('Apps','Useful tools for everyday customer tasks.')])+perspective('From brief to launch.','Every project begins with the audience, the desired action and a clear plan.',[('Plan','Map the journey before designing a screen.'),('Create','Build a consistent system across each touchpoint.'),('Launch','Measure the work and keep improving it.')])+instagram_reels(r)+work_web(r)+work_apps(r)

def webdev(r):
    return hero('Web development','End-to-end work in Dehradun, from UI and UX design through development to support after launch.')+\
    '<div class="wrap"><canvas class="art rv" data-art="web" style="height:380px;border-radius:28px" aria-hidden="true"></canvas></div>'+\
    sec('What we build',boxes(WEB_OFFER))+sec('What goes into it',steps(WEB_STEPS))+sec('Questions',faqs([FAQ[1],FAQ[2],FAQ[8],FAQ[9]]))+cta(r)

def dm(r):
    return hero('Digital marketing','Packages for startups, small businesses and established enterprises, shaped around your goals and budget.')+\
    '<div class="wrap"><canvas class="art rv" data-art="marketing" style="height:380px;border-radius:28px" aria-hidden="true"></canvas></div>'+\
    sec('What is included',boxes(DM_OFFER))+say('You see how the work is performing, with transparent processes, tracking and regular reports.')+\
    sec('Questions',faqs([FAQ[0],FAQ[3],FAQ[4],FAQ[5],FAQ[7]]))+cta(r)

def blogs(r):
    return hero('Blogs','Clear ideas for websites, marketing and digital growth.')+signal([('Search','Be easier to find.'),('Web','Make each visit count.'),('Growth','Connect creative work to results.')])+perspective('Ideas for clearer growth.','Practical guidance for your next website, campaign or product decision.',[('Search visibility','Become easier to find.'),('Campaign thinking','Connect goals and creative work.'),('Web experiences','Make the next action easy.')])+f'<section class="wrap reading-list"><div class="head cen"><p class="eyebrow">Latest reading</p>{h2("Guides for better digital decisions.")}</div>{posts(POSTS)}</section>'+cta(r)

def contact(r):
    tel=''.join(f'<a class="big" href="tel:{a}">{b}</a><br>' for a,b in PHONES)
    opts=''.join(f'<option>{e(s[1])}</option>' for s in SERVICES)
    return f'''<section class="contact"><div class="wrap contact-shell"><div class="contact-intro"><p class="eyebrow">Start a conversation</p><h1 class="split" style="font-size:clamp(54px,12vw,190px)">Let's talk.</h1><p>Tell us what you want to improve. We will help you choose the right first step.</p></div><div class="cgrid"><div class="info contact-info"><div><small>Call us</small>{tel}</div><div><small>Email</small><a class="big" href="mailto:{EMAIL}">{EMAIL}</a></div><div><small>Visit</small><a href="{MAP}" target="_blank" rel="noopener">{ADDRESS} ↗</a></div></div>
<form id="form"><label for="fn">Your name<input id="fn" required autocomplete="name"></label><label for="fe">Email<input id="fe" type="email" required autocomplete="email"></label><label for="fc">Country code<input id="fc" type="tel" inputmode="tel" placeholder="e.g. +91" autocomplete="tel-country-code" aria-describedby="country-help"></label><p id="country-help" class="form-help">Enter your country code. Japanese (+81) and Chinese (+86) site versions are available; all other codes use the global English version.</p><label for="fp">Phone<input id="fp" type="tel" autocomplete="tel-national"></label><label for="fs">Service<select id="fs">{opts}</select></label><label for="fm">How can we help?<textarea id="fm" rows="3" required></textarea></label><div class="row"><button class="btn" type="submit">Open email draft</button><button class="btn ghost" type="button" id="copy">Copy message</button></div><p id="status" role="status"></p></form></div></div></section>{perspective('What happens next.','A clear, useful first conversation—not a sales pitch.',[('Tell us the goal','Share what you need to improve, launch or fix.'),('Get a practical response','We will suggest the right service and the next step.'),('Move with clarity','You receive a plan, timeline and a straightforward way forward.')])}'''

PAGES={ # path: (builder, title, description, extra scripts)
'':(home,'Synexis Technologies - Digital Marketing Company in Dehradun','Web development and digital marketing agency in Dehradun: SEO, Google Ads, social media, websites and ecommerce.',['showcase','lean']),
'about-us/':(about,'About Us | Synexis Technologies','About Synexis Technologies, a web and digital marketing agency in Dehradun.',['showcase']),
'our-services/':(services,'Our Services | Synexis Technologies','Web development, digital marketing, SEO, social media, design, apps and lead generation.',[]),
'our-work/':(our_work,'Our Work | Synexis Technologies','A selection of Synexis websites, apps, reels and digital experiences.',['showcase']),
**{f'service/{SVC_SLUG[n]}/':((lambda n:(lambda r:svc_page(r,n)))(n),f'{n} Services in Dehradun | Synexis',DETAIL[n][2],['svc2']) for n in SVC_SLUG},
'blogs/':(blogs,'Blogs | Synexis Technologies','Digital marketing and web development articles from Synexis Technologies.',[]),
'contact-us/':(contact,'Contact Us | Synexis Technologies','Call, email or visit Synexis Technologies at Doon IT Park, Dehradun.',[]),
}

LOADER='<div class="loader" aria-hidden="true">'+''.join(f'<div class="half {c}"><div class="inner"><div class="lab"><i></i>Synexis Technologies</div><div class="words"><b>WEB</b><b>SEO</b><b>ADS</b><b>APP</b><b>SYNEXIS</b></div><p class="tag">Web development and digital marketing, Dehradun.</p><div class="count"><span class="n">0</span><small>%</small></div><div class="line"><i></i></div></div></div>' for c in ('top','bot'))+'</div>'

def layout(path,r,body,title,desc,extra):
    nav=''.join(f'<a href="{r}{h or "./"}"{" aria-current=page" if h==path else ""}>{t}</a>' for t,h in NAV)
    dd=''.join(f'<a href="{r}service/{SVC_SLUG[n]}/"{" aria-current=page" if path=="service/"+SVC_SLUG[n]+"/" else ""}>{n}</a>' for n in SVC_SLUG)
    nav=nav.replace(f'<a href="{r}our-services/">Our Service</a>',f'<div class="dd"><button type="button" class="ddb" aria-expanded="false" aria-haspopup="true">Our Service <i aria-hidden="true">▾</i></button><div class="ddm">{dd}<a class="all" href="{r}our-services/">All services →</a></div></div>')
    soc=''.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in SOCIAL)
    js=''.join(f'<script src="{r}assets/js/{s}.js"></script>\n' for s in extra+['art','motion','scroll','data','dialogs','footerdots','navdd'])
    world='<div class="liquid-field" aria-hidden="true"><i class="liquid-blob blob-a"></i><i class="liquid-blob blob-b"></i><i class="liquid-blob blob-c"></i><i class="liquid-sheet"></i><i class="liquid-line line-a"></i><i class="liquid-line line-b"></i><i class="liquid-dot dot-a"></i><i class="liquid-dot dot-b"></i></div>' if path=='' else ''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap">
<link rel="stylesheet" href="{r}assets/css/base.css">
<link rel="stylesheet" href="{r}assets/css/site.css">
<link rel="stylesheet" href="{r}assets/css/home.css">
<link rel="stylesheet" href="{r}assets/css/theme.css">
<link rel="stylesheet" href="{r}assets/css/lean.css">
<link rel="stylesheet" href="{r}assets/css/ascend.css">
<style>img{{max-width:100%}}[hidden]{{display:none!important}}</style>
<script>try{{sessionStorage.getItem('syn-intro')&&document.documentElement.classList.add('seen')}}catch(e){{}}</script>
</head>
<body data-r="{r}">
<div class="curtain" aria-hidden="true"></div><div class="progress" aria-hidden="true"></div>
{world}
<header class="bar"><a class="brand" href="{r or './'}" aria-label="Synexis Technologies home"><img src="{r}assets/img/logo.webp" data-remote="{LOGO}" alt="Synexis Technologies"></a><button class="menu" type="button" aria-expanded="false" aria-label="Menu"><span class="mb" aria-hidden="true"><i></i><i></i><i></i></span></button><nav class="top">{nav}<a class="btn dcta" href="{r}contact-us/">Let's connect</a></nav><a class="btn mag" href="{r}contact-us/">Let's connect</a></header>
<main>
{body}
</main>
{lean_footer(r)}
{js}{rail(r)}
</body>
</html>
'''

if __name__=='__main__':
    shutil.rmtree(OUT,ignore_errors=True)
    for d in ('css','js','img','video'): shutil.copytree(ROOT/'src'/d,OUT/'assets'/d)
    (OUT/'assets'/'js'/'data.js').write_text('/* generated by build.py from details.py */\nwindow.SYN='+json.dumps(dict(cards=DETAILS,about=ABOUT,services=[dict(name=x[1],key=x[0],img=svc_img(x[0])) for x in SERVICES]),ensure_ascii=False)+';\n',encoding='utf-8')
    for path,(fn,title,desc,extra) in PAGES.items():
        r='../'*path.count('/')
        (OUT/path).mkdir(parents=True,exist_ok=True)
        (OUT/path/'index.html').write_text(extras(layout(path,r,fn(r),title,desc,extra),r,path,'',SITE),encoding='utf-8')
        for code in LANGS:   # translated copies at /jp/, /ch/ ...
            lp=f'{code}/{path}'; lr='../'*lp.count('/')
            doc=relink(layout(path,lr,fn(lr),title,desc,extra),lr,code)
            (OUT/lp).mkdir(parents=True,exist_ok=True)
            (OUT/lp/'index.html').write_text(extras(translate(doc,code),lr,path,code,SITE),encoding='utf-8')
    nf='<div class="wrap page-hero"><h1>Page not found</h1><p>That address does not exist.</p><a class="btn" href="/">Go to the homepage</a></div>'
    (OUT/'404.html').write_text(layout('404.html','/',nf,'Page not found | Synexis Technologies','Page not found',[]),encoding='utf-8')
    (OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}/{p}</loc></url>\n' for p in [q for c in ['']+list(LANGS) for q in [(c+'/' if c else '')+k for k in PAGES]])+'</urlset>\n')
    (OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    print('Built',len(PAGES),'pages into dist/')
    if MISSING: print('WARNING: cards without pop-up content (add them to details.py):',sorted(MISSING))
