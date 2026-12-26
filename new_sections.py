"""Homepage sections (clean layout inspired by ecomposer / pagepilot / debutify). All images are concept illustrations."""
from html import escape as e
from content import SERVICES,WHY
from details import dc

IMG=lambda r,n:f'{r}assets/img/showcase/{n}.webp'
WEBS=[('w-clinic','Doon Smile Clinic','Clinic website'),('w-stay','Himalaya Stays','Travel and stays'),('w-food','Kumaon Kitchen','Restaurant ordering'),('w-logi','RouteWise Logistics','Logistics company'),('w-shop','Loomline Store','Ecommerce store'),('w-edu','BrightPath Academy','School website')]
APPS=[('a-orders','Order tracker','Delivery app'),('a-clinic','Clinic booking','Appointments app'),('a-fleet','Fleet live','Fleet tracking app'),('a-fit','Daily habits','Wellness app')]
REELS=[('r-launch','Your website is live','Launch reel'),('r-seo','Found on page one','SEO reel'),('r-ads','Ads that pay back','Ads reel'),('r-social','Content that gets shared','Social reel'),('r-app','Your app, in their hands','App reel')]

def hero_strip(r):
    cols=[['w-clinic','a-orders','r-launch','w-shop'],['r-seo','w-stay','a-fleet','w-logi'],['w-food','a-clinic','r-ads','w-edu'],['a-fit','w-shop','r-social','w-clinic'],['w-logi','r-launch','a-orders','w-stay'],['a-clinic','w-edu','r-seo','w-food']]
    out=''
    for i,c in enumerate(cols):
        one=''.join(f'<img src="{IMG(r,n)}" alt="" loading="lazy" decoding="async" width="300" height="200">' for n in c)
        out+=f'<div class="hcol{" up" if i%2 else ""}" style="--s:{46+i*5}s"><div class="hin">{one}</div><div class="hin" aria-hidden="true">{one}</div></div>'
    return f'<div class="hwall" aria-label="Concept designs: websites, apps and reels"><div class="hplane">{out}</div></div><p class="hnote">Concept designs by Synexis. Brands shown are made up.</p>'

def stats():
    from content import INDUSTRIES
    cards=[
     ('5','core services','Web, marketing, social, performance and apps under one roof.','<div class="v dots">'+'<i></i>'*5+'</div>'),
     ('8','industries served',' · '.join(INDUSTRIES[:4])+' and more.','<div class="v bars">'+''.join(f'<i style="--h:{h}%"></i>' for h in (40,70,55,90,62,80,48,74))+'</div>'),
     ('4','channels, one plan','Web, search, social and ads, planned together and reported together.','<div class="v radar"><i></i><i></i><i></i><i></i><u></u></div>'),
     ('1','team, start to finish','From first conversation to launch and ongoing support.','<div class="v node"><i></i><u></u><u></u><u></u></div>'),
    ]
    cs=''.join(f'<article class="st" data-rise><div class="st-top"><b data-n="{n}">{n}</b><span>{e(l)}</span></div><p>{e(t)}</p>{v}</article>' for n,l,t,v in cards)
    return (f'<section class="wrap stx" id="glance"><div class="head cen"><p class="eyebrow" data-rise>Synexis at a glance</p>'
            f'<h2 class="words">One team. Every channel that grows your business.</h2></div><div class="stgrid">{cs}</div></section>')

FEATS=[
('Build','Websites and apps people enjoy using','Responsive, secure and fast. Planned around your visitors, built to grow with your business.',['Business, ecommerce and WordPress sites','Custom web and mobile applications','UI and UX design for every screen size'],'Start a website','web','site'),
('Get found','Search that brings the right customers','Local SEO, Google Business Profile and content that helps people find you first.',['Local and technical SEO','Google Business Profile optimisation','Content that answers real questions'],'Get found on Google','seo','serp'),
('Grow','Social and paid campaigns that convert','Content, creatives and Google Ads planned around the goal you set.',['Social media marketing and design','Google Ads (PPC) with tracking','Lead generation and nurturing'],'Plan a campaign','leads','social'),
('Measure','Reports you can read in two minutes','Traffic, rankings, leads, conversions and ROI, explained plainly.',['Regular, transparent reporting','Conversion rate improvements','Decisions guided by data'],'See how we report','marketing','chart'),
]
def mock(k):
    if k=='site': return '<div class="m site"><i></i><i></i><i></i><b></b><s></s><s></s><em></em></div>'
    if k=='serp': return '<div class="m serp"><div class="q">best dentist near me</div><p class="you"><b>Your business</b><s></s></p><p><b></b><s></s></p><p><b></b><s></s></p></div>'
    if k=='social': return '<div class="m soc"><div class="post"><i></i><b></b><s></s></div><div class="post p2"><i></i><b></b><s></s></div><div class="ad">Ad · Book today</div></div>'
    return '<div class="m chart"><u style="--h:30%"></u><u style="--h:44%"></u><u style="--h:38%"></u><u style="--h:62%"></u><u style="--h:74%"></u><u style="--h:92%"></u></div>'
def features(r):
    out=''
    for i,(k,t,d,pts,cta,svc,m) in enumerate(FEATS):
        out+=f'<section class="wrap nfeat{" flip" if i%2 else ""}"><div class="nf-copy"><span class="nf-k">{k}</span><h2>{e(t)}</h2><p>{e(d)}</p><ul>'+''.join(f'<li>{e(p)}</li>' for p in pts)+f'</ul><a class="btn" href="{r}contact-us/">{e(cta)} <span aria-hidden="true">→</span></a></div><div class="nf-art">{mock(m)}</div></section>'
    return out

def service_grid(r):
    from urllib.parse import quote
    cells=''.join(f'<a class="ncell" href="{r}contact-us/?service={quote(n)}"{dc(n,False)}><h3>{e(n)}</h3><p>{e(d)}</p><span aria-hidden="true">→</span></a>' for k,n,d in SERVICES)
    return f'<section class="wrap" id="what"><div class="head"><h2 class="split">Everything your business needs online</h2><p>Nine services, one team. Choose a card to start an enquiry.</p></div><div class="ngrid">{cells}</div></section>'

def showcase(r):
    tabs=[('reels','Reels'),('web','Websites'),('apps','Apps')]
    bar=''.join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{str(i==0).lower()}">{n}</button>' for i,(k,n) in enumerate(tabs))
    reels=''.join(f'<figure class="sc-reel"><div class="vid"><img src="{IMG(r,n)}" alt="" loading="lazy" width="270" height="480"><video muted loop playsinline preload="none" poster="{IMG(r,n)}" data-src="{r}assets/video/reels/{n}.mp4"></video><span class="pl" aria-hidden="true">▶</span></div><figcaption><b>{e(t)}</b><span>{e(c)}</span></figcaption></figure>' for n,t,c in REELS)
    web=''.join(f'<figure class="sc-web"><img src="{IMG(r,n)}" alt="Concept website: {e(t)}" loading="lazy" width="600" height="400"><figcaption><b>{e(t)}</b><span>{e(c)}</span></figcaption></figure>' for n,t,c in WEBS)
    apps=''.join(f'<figure class="sc-app"><img src="{IMG(r,n)}" alt="Concept app: {e(t)}" loading="lazy" width="450" height="450"><figcaption><b>{e(t)}</b><span>{e(c)}</span></figcaption></figure>' for n,t,c in APPS)
    return f'''<section class="wrap showc" id="work"><div class="head"><h2 class="split">Designs that already convert. Now yours.</h2><p>Pick a starting point, then we make it fit your brand. Reels, websites and apps, all concept designs by Synexis.</p></div>
<div class="sc-tabs" role="tablist" aria-label="Type of work">{bar}</div>
<div class="sc-panel sc-reels" id="p-reels" role="tabpanel" aria-labelledby="t-reels">{reels}</div>
<div class="sc-panel sc-webs" id="p-web" role="tabpanel" aria-labelledby="t-web" hidden>{web}</div>
<div class="sc-panel sc-apps" id="p-apps" role="tabpanel" aria-labelledby="t-apps" hidden>{apps}</div>
<p class="sc-cta"><a class="btn" href="{r}contact-us/">Get yours made <span aria-hidden="true">→</span></a></p></section>'''

AUD=[('Startups','Launch fast with a clean website, a clear brand and your first campaigns.',['Landing page and website','Social presence from day one','Google Business Profile']),
('Local businesses','Be the first name people see when they search nearby.',['Local SEO','Google Ads for your area','Reviews and reporting']),
('Ecommerce','Stores that load fast, look good on phones and turn browsers into buyers.',['Store design and build','Product and search ads','Conversion improvements']),
('Enterprises','Scalable web applications and multi-channel campaigns with clear reporting.',['Custom web applications','Multi-channel campaigns','Analytics and ROI reports'])]
def audiences(r):
    bar=''.join(f'<button type="button" role="tab" id="a-{i}" aria-controls="ap-{i}" aria-selected="{str(i==0).lower()}">{n}</button>' for i,(n,_,_) in enumerate(AUD))
    pan=''.join(f'<div class="ap" id="ap-{i}" role="tabpanel" aria-labelledby="a-{i}"{"" if i==0 else " hidden"}><div><h3>{e(n)}</h3><p>{e(d)}</p><ul>'+''.join(f'<li>{e(x)}</li>' for x in pts)+f'</ul><a class="btn" href="{r}contact-us/">Talk to us <span aria-hidden="true">→</span></a></div></div>' for i,(n,d,pts) in enumerate(AUD))
    return f'<section class="wrap auds"><div class="head"><h2 class="split">Built for how you work</h2><p>Whatever the size of your business, we start with your goal.</p></div><div class="sc-tabs" role="tablist" aria-label="Who we help">{bar}</div>{pan}</section>'

def why_grid():
    return '<section class="wrap"><div class="head"><h2 class="split">Why Synexis</h2></div><div class="nwhy">'+''.join(f'<article><span>{i+1:02d}</span><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i,(a,b) in enumerate(WHY))+'</div></section>'

def final_cta(r):
    ims=''.join(f'<img src="{IMG(r,n)}" alt="" loading="lazy" width="300" height="200">' for n in ['w-clinic','a-orders','w-shop','r-launch'])
    return f'<section class="wrap ncta"><div><h2>Have a project in mind?</h2><ul><li>Free first conversation</li><li>Clear plan and pricing</li><li>Mobile-friendly from day one</li></ul><a class="btn" href="{r}contact-us/">Start a conversation <span aria-hidden="true">→</span></a></div><div class="mos" aria-hidden="true">{ims}</div></section>'
