"""Lean homepage: services (5 only), reels/web showcase (pagepilot style) and footer (ecomposer style)."""
from html import escape as e
from urllib.parse import quote
SLUGS={'Digital Marketing':'digital-marketing-services','Web Development':'web-development-services','Social Media Marketing':'social-media-marketing-services','Performance Marketing':'performance-marketing-services','App Development':'app-development-services'}
from content import SOCIAL, PHONES, EMAIL, ADDRESS, MAP, LOGO
from details import dc
from new_sections import WEBS, REELS, APPS, IMG

# (image key, name, pop-up key, description)
SERVICES5 = [
    ("marketing", "Digital Marketing", "Digital Marketing", "Data-driven, multi-channel campaigns that raise your online presence and return on investment."),
    ("web", "Web Development", "Web Development", "Fast, secure, mobile-friendly websites built to turn visitors into enquiries."),
    ("social", "Social Media Marketing", "Social Media Marketing", "Content and campaigns that build brand loyalty, engagement and conversions."),
    ("paid", "Performance Marketing", "Paid Marketing", "Google Ads and paid campaigns planned around a goal, tracked down to the enquiry."),
    ("app", "App Development", "Application Development", "Mobile and web applications, from first concept to launch and support."),
]

# per service: label, heading, text, checklist, panel items (title, text), outcome line
DETAIL = {
 "Digital Marketing": ("Grow", "Be found online, with a plan behind every channel", "Search, content, email and ads working together, planned around your goal and reported in plain language.",
   ["Local and technical SEO with Google Business Profile", "Content that answers what customers ask", "Monthly reports on traffic, leads and ROI"],
   [("SEO audit and fixes", "What is holding your site back, fixed in order of impact."), ("Google Business Profile", "Show up on maps and in 'near me' searches."), ("Content and blogs", "Pages and articles that answer real customer questions."), ("Email campaigns", "Simple sequences that bring past visitors back."), ("Analytics setup", "Know which channel brings which enquiry."), ("Monthly reporting", "A two-minute read, not a spreadsheet dump.")],
   ["Audit", "Plan", "Publish", "Report"]),
 "Web Development": ("Build", "Build a website in weeks, made to turn visitors into enquiries", "Fast, secure, mobile-friendly websites designed around your customers and built to grow with you.",
   ["Business, ecommerce and WordPress websites", "UI and UX design for every screen size", "Speed, security and search basics built in"],
   [("Business websites", "Clear pages that explain what you do and get calls."), ("Ecommerce stores", "Catalogue, cart and payments that are easy to manage."), ("WordPress and CMS", "Edit your own content without calling a developer."), ("UI and UX design", "Layouts planned for phones first."), ("Speed and security", "SSL, backups and fast load times."), ("Support and care", "Updates and fixes after launch.")],
   ["Brief", "Design", "Build", "Launch"]),
 "Social Media Marketing": ("Engage", "Content people stop scrolling for, and share", "Posts, reels and stories on a steady calendar, built to grow loyal followers and real conversations.",
   ["Monthly content calendar and designed creatives", "Short-form reels and video edits", "Community replies and engagement tracking"],
   [("Content calendar", "A month of posts planned around your offers."), ("Post and carousel design", "On-brand creatives, ready to publish."), ("Reels and short video", "Edited clips for Instagram and Facebook."), ("Community management", "Replies and messages handled in your voice."), ("Page setup", "Profiles, highlights and bios that look finished."), ("Monthly insights", "What worked, what to do more of.")],
   ["Strategy", "Create", "Post", "Review"]),
 "Performance Marketing": ("Convert", "Ads that pay back, tracked down to the enquiry", "Google and Meta ad campaigns planned around a goal and a budget, with conversion tracking from click to lead.",
   ["Google Ads and Meta ads built around your goal", "Conversion tracking and landing pages", "Weekly optimisation and clear cost per lead"],
   [("Google Search ads", "Reach people already searching for you."), ("Meta ads", "Facebook and Instagram campaigns with clear targeting."), ("Retargeting", "Bring back visitors who did not enquire."), ("Landing pages", "One page, one goal, built to convert."), ("Conversion tracking", "Calls, forms and sales measured properly."), ("Weekly optimisation", "Budget moved to what is working.")],
   ["Goal", "Launch", "Optimise", "Scale"]),
 "App Development": ("Launch", "Put your idea in your customers' hands", "Mobile and web applications, from first concept and design through launch and ongoing support.",
   ["Android, iOS and web applications", "Booking, tracking, ordering and dashboards", "Scope first, then design, build and support"],
   [("Android apps", "Native and cross-platform builds."), ("iOS apps", "App Store ready, tested on real devices."), ("Web apps and dashboards", "Admin panels and customer portals."), ("Booking and ordering", "Appointments, orders and payments in one flow."), ("APIs and backend", "Secure servers that keep the app fast."), ("Launch and support", "Store listing, updates and bug fixes.")],
   ["Scope", "Design", "Build", "Support"]),
}

def _copy(r, i, n, pk):
    lab, h, txt, pts, _, _ = DETAIL[n]
    checks = ''.join(f'<li><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M7.5 12.5l3 3 6-7" stroke-linecap="round" stroke-linejoin="round"/></svg><span>{e(p)}</span></li>' for p in pts)
    return (f'<span class="ss-num">0{i+1}</span><p class="ss-lab">{lab}</p><h3>{e(h)}</h3><p class="ss-txt">{e(txt)}</p><ul class="ss-chk">{checks}</ul>'
            f'<div class="ss-act"><a class="btn solid" href="{r}contact-us/?service={quote(n)}">Start enquiry <span aria-hidden="true">→</span></a>'
            f'<a class="ss-more" href="{r}contact-us/?service={quote(n)}"{dc(pk, False)}>Know more <span aria-hidden="true">→</span></a><a class="ss-more" href="{r}service/{SLUGS[n]}/">Full page <span aria-hidden="true">→</span></a></div>')

def services5(r):
    stick = ''.join(f'<div class="ss-copy{" on" if i == 0 else ""}" data-i="{i}">{_copy(r, i, n, pk)}</div>' for i, (k, n, pk, d) in enumerate(SERVICES5))
    dots = ''.join(f'<button type="button" data-go="{i}" aria-label="Go to {e(n)}"{" class=on" if i == 0 else ""}><i></i></button>' for i, (k, n, pk, d) in enumerate(SERVICES5))
    panels = ''
    for i, (k, n, pk, d) in enumerate(SERVICES5):
        lab, h, txt, pts, items, steps = DETAIL[n]
        runin = ' '.join(f'<b>{e(a)}.</b> {e(b)}' for a, b in items)
        flow = ' → '.join(e(s) for s in steps)
        panels += (f'<article class="ss-item" id="svc-{i}" data-i="{i}"><div class="ss-mc">{_copy(r, i, n, pk)}</div>'
                   f'<div class="ss-prose"><p class="ss-kick"><span>0{i+1}</span> {e(lab)}</p><h3 class="ss-svc">{e(n)}</h3>'
                   f'<p>{e(txt)}</p><p class="ss-runin">{runin}</p><p class="ss-how"><em>How we work</em> {flow}</p></div></article>')
    return (f'<section class="wrap" id="services"><div class="head cen"><p class="eyebrow">What we do</p>'
            f'<h2 class="split">Services built to grow your business</h2>'
            f'<p>Five services, one team. Scroll to read what each one includes.</p></div>'
            f'<div class="ss"><aside class="ss-stick" aria-live="polite"><div class="ss-rail"><div class="ss-copies">{stick}</div><div class="ss-dots">{dots}</div></div></aside>'
            f'<div class="ss-list">{panels}</div></div></section>')

import pathlib
_ROOT = pathlib.Path(__file__).resolve().parent
# Three simple looping background videos made by tools/make_hero_videos.py (saved in src/video/hero/)
HERO_SLIDES = [("h1", "Websites and apps built around your customers"), ("h2", "Marketing that gets you found"), ("h3", "Growth you can measure, month after month")]

def video_hero(r):
    vids = ''.join(f'<video class="vh-v{" on" if i == 0 else ""}" muted playsinline preload="{"auto" if i == 0 else "none"}" poster="{r}assets/video/hero/{k}.jpg" data-src="{r}assets/video/hero/{k}.mp4" aria-hidden="true" tabindex="-1"></video>' for i, (k, c) in enumerate(HERO_SLIDES))
    dots = ''.join(f'<button type="button" data-v="{i}" aria-label="Show video {i+1}: {e(c)}"{" aria-current=true" if i == 0 else ""}><i></i></button>' for i, (k, c) in enumerate(HERO_SLIDES))
    caps = ''.join(f'<span{" class=on" if i == 0 else ""}>{e(c)}</span>' for i, (k, c) in enumerate(HERO_SLIDES))
    return f'''<section class="vhero" id="xhero" aria-label="Introduction"><div class="vh-vids">{vids}</div><div class="vh-shade"></div>
<div class="wrap vh-in"><p class="kick" data-rise><b aria-hidden="true">✦</b> Web development &amp; digital marketing agency in Dehradun</p>
<h1 class="words" aria-label="We help your business get chosen, get found and win leads.">{words("We help your business get chosen, get found and win leads.")}</h1>
<p class="sub" data-rise>Driving business success through our web and digital solutions.</p>
<div class="row" data-rise><a class="btn solid" href="{r}contact-us/">Start your project <span aria-hidden="true">→</span></a><a class="btn glass" href="#work">See our work</a></div>
<ul class="xtrust" data-rise><li>Mobile-friendly websites</li><li>SEO and Google Ads</li><li>Clear reporting</li></ul></div>
<div class="wrap vh-ctl"><button type="button" class="vh-arrow" data-dir="-1" aria-label="Previous video">←</button><div class="vh-dots">{dots}</div><button type="button" class="vh-arrow" data-dir="1" aria-label="Next video">→</button><p class="vh-cap">{caps}</p></div></section>'''

def words(s):
    return ''.join(f'<span class="w" aria-hidden="true"><span style="--i:{i}">{e(w)}</span></span> ' for i, w in enumerate(s.split()))

def _reel(r, n, t, c):
    return (f'<figure class="sc-reel"><div class="vid"><img src="{IMG(r,n)}" alt="" loading="lazy" width="270" height="480">'
            f'<video muted loop playsinline preload="none" poster="{IMG(r,n)}" data-src="{r}assets/video/reels/{n}.mp4"></video>'
            f'<span class="pl" aria-hidden="true">▶</span></div><figcaption><b>{e(t)}</b><span>{e(c)}</span></figcaption></figure>')

def _web(r, n, t, c):
    return (f'<figure class="sc-web"><img src="{IMG(r,n)}" alt="Concept website: {e(t)}" loading="lazy" width="600" height="400">'
            f'<figcaption><b>{e(t)}</b><span>{e(c)}</span></figcaption></figure>')

def _app(r, n, t, c):
    photos={
        'a-orders':'https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?auto=format&fit=crop&w=700&q=80',
        'a-clinic':'https://images.unsplash.com/photo-1576091160550-2173dba999ef?auto=format&fit=crop&w=700&q=80',
        'a-fleet':'https://images.unsplash.com/photo-1494412519320-aa613dfb7738?auto=format&fit=crop&w=700&q=80',
        'a-fit':'https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=700&q=80',
    }
    return (f'<figure class="sc-app real-app"><img src="{photos[n]}" alt="{e(t)} app used in everyday life" loading="lazy" decoding="async" width="700" height="700">'
            f'<figcaption><b>{e(t)}</b><span>{e(c)}</span></figcaption></figure>')

def reels_section(r):
    def track(items, fn, rev=''):
        one = ''.join(fn(r, *x) for x in items)
        dup = one.replace('<figure', '<figure aria-hidden="true"')
        return f'<div class="lane {rev}"><div class="ltrack">{one}{dup}{dup.replace("aria-hidden","data-x")}</div></div>'
    tabs = [('reels', 'Videos / Reels'), ('web', 'Websites / Apps')]
    bar = ''.join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{str(i==0).lower()}">{n}</button>' for i, (k, n) in enumerate(tabs))
    return (f'<section class="showc" id="work"><div class="wrap head cen"><p class="eyebrow">Our work</p>'
            f'<h2 class="split">Videos, websites and apps that already convert. Now yours.</h2>'
            f'<p>Pick a starting point and we make it fit your brand. Hover a reel to play it. All shown are concept designs with made-up brands.</p></div>'
            f'<div class="sc-tabs" role="tablist" aria-label="Type of work">{bar}</div>'
            f'<div class="sc-panel" id="p-reels" role="tabpanel" aria-labelledby="t-reels">{track(REELS, _reel)}</div>'
            f'<div class="sc-panel" id="p-web" role="tabpanel" aria-labelledby="t-web" hidden>{track(WEBS, _web)}{track(APPS, _app, "rev")}</div>'
            f'<p class="sc-cta"><a class="btn solid" href="{r}contact-us/">Get yours made <span aria-hidden="true">→</span></a></p></section>')

# ---------- footer (brand + link columns + legal row) ----------
ICON = {
 'Instagram': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 'LinkedIn': '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M4.5 9h3.8v11H4.5zM6.4 3.5a2.2 2.2 0 110 4.4 2.2 2.2 0 010-4.4zM10.5 9h3.6v1.6c.6-1 1.8-1.9 3.7-1.9 3.6 0 4.2 2.4 4.2 5.4V20h-3.8v-5.2c0-1.3 0-2.9-1.8-2.9s-2.1 1.4-2.1 2.8V20h-3.8z"/></svg>',
 'Facebook': '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21z"/></svg>',
}

def footer(r):
    ab = {'Instagram': 'ig', 'LinkedIn': 'in', 'Facebook': 'f', 'GoodFirms': 'GF', 'DesignRush': 'DR'}
    soc = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener" aria-label="{t}" title="{t}">{ab.get(t, t[:2])}</a></li>' for t, u in SOCIAL)
    a = lambda items: ''.join(f'<li><a href="{r}{h}">{t}</a></li>' for t, h in items)
    quick = f'<li><a href="{r or "./"}">Home</a></li>' + a([('About Us', 'about-us/'), ('Our Services', 'our-services/'), ('Our Work', 'our-work/'), ('Blog', 'blogs/'), ('Contact Us', 'contact-us/')])
    svc = ''.join(f'<li><a href="{r}service/{SLUGS[n]}/">{e(n)}</a></li>' for _, n, _, _ in SERVICES5)
    return f'''<footer class="foot"><div class="wrap"><div class="fline" aria-hidden="true"></div>
<div class="fgrid">
 <div class="fbrand"><a class="brand" href="{r or './'}" aria-label="Synexis Technologies home"><img src="{r}assets/img/logo.webp" data-remote="{LOGO}" alt="Synexis Technologies"></a>
  <p class="ftag">Building brands. Driving growth. Your trusted partner for digital marketing, development and more.</p><ul class="fsoc" aria-label="Connect">{soc}</ul></div>
 <nav class="fcol" aria-label="Quick Links"><h4>Quick Links</h4><ul>{quick}</ul></nav>
 <nav class="fcol" aria-label="Our Services"><h4>Our Services</h4><ul>{svc}</ul></nav>
 <div class="fcol"><h4>Contact</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{PHONES[0][0]}">{PHONES[0][1]}</a></li><li><a href="tel:{PHONES[1][0]}">{PHONES[1][1]}</a></li></ul><a class="fbook" href="{r}contact-us/">Book a free call <i aria-hidden="true">→</i></a></div>
</div>
<div class="flegal"><span>Copyright © 2027 Synexis Technologies. All rights reserved.</span><a href="{r}sitemap.xml">Sitemap</a><a class="ftop" href="#">Back to top <i aria-hidden="true">↑</i></a></div>
</div><div class="fword" role="img" aria-label="Synexis"><canvas aria-hidden="true"></canvas><span aria-hidden="true">synexis</span></div></footer>'''


TICK = [("Web development", "Building"), ("SEO", "Running"), ("Social media", "Scheduled"), ("Google Ads", "Optimising"), ("App development", "In review"), ("Reels", "Rendering"), ("Reports", "Sent")]

def ticker():
    one = ''.join(f'<span class="tk"><i aria-hidden="true"></i><b>{e(a)}</b> {e(b)}</span>' for a, b in TICK)
    return f'<div class="tick" aria-hidden="true"><div class="tick-track">{one}{one}{one}</div></div>'


# ================= Ascend-inspired hero and separate work sections =================
def _hl(text, accent):
    ws=text.split();k=len(ws)-accent
    return ''.join(f'<span class="w{" hl" if i>=k else ""}" aria-hidden="true"><span style="--i:{i}">{e(w)}</span></span> ' for i,w in enumerate(ws))

def ascend_hero(r):
    t="We help your business get chosen, get found and win leads."
    chips=''.join(f'<li>{e(x)}</li>' for x in ["Websites","SEO","Social media","Google Ads","Apps"])
    visuals=''.join(f'<img src="{r}assets/img/showcase/{n}.webp" alt="" loading="eager" width="600" height="400">' for n in ['w-clinic','a-orders','r-launch','w-shop','a-clinic','w-logi','r-social','a-fit'])
    return f'''<header class="ahero" id="xhero" aria-label="Introduction"><div class="ahero-wall" aria-hidden="true">{visuals}</div><div class="ah-in">
<p class="kick" data-rise><b aria-hidden="true">▲</b> Web development &amp; digital marketing agency in Dehradun</p>
<h1 class="words" aria-label="{e(t)}">{_hl(t,2)}</h1>
<p class="sub" data-rise>Driving business success through our web and digital solutions.</p>
<div class="row" data-rise><a class="btn solid" href="{r}contact-us/">Start your project <span aria-hidden="true">→</span></a><a class="btn glass" href="#work">See our work</a></div></div>
<div class="ah-logos" data-rise><p>What we do</p><ul>{chips}</ul></div></header>'''

def hero_collage(r):
    visuals=''.join(f'<img src="{r}assets/img/showcase/{n}.webp" alt="" loading="lazy" width="600" height="400">' for n in ['w-clinic','a-orders','r-launch','w-shop','a-clinic','w-logi','r-social','a-fit'])
    return f'<section class="hero-collage" aria-label="Synexis work preview"><div class="ahero-wall">{visuals}</div><p>Concept designs by Synexis. Brands shown are made up.</p></section>'

def _lane(r, items, fn, rev=''):
    one=''.join(fn(r,*x) for x in items)
    dup=one.replace('<figure','<figure aria-hidden="true"')
    return f'<div class="lane {rev}"><div class="ltrack">{one}{dup}{dup.replace("aria-hidden","data-x")}</div></div>'

def _work(r, sid, eyebrow, title, text, body, cta=True, note=''):
    c=f'<p class="sc-cta"><a class="btn solid" href="{r}contact-us/">Get yours made <span aria-hidden="true">→</span></a></p>' if cta else ''
    return (f'<section class="showc" id="{sid}"><div class="wrap head cen"><p class="eyebrow" data-rise>{eyebrow}</p>'
            f'<h2 class="words">{words(title)}</h2><p data-rise>{e(text)}</p></div><div class="sc-panel">{body}</div>{note}{c}</section>')

def work_reels(r):
    return _work(r,'work','Reels &amp; video','Reels and videos that get watched and shared.',
      'Short, scroll-stopping videos for your brand. Hover or tap a reel to play it. All shown are concept designs with made-up brands.',_lane(r,REELS,_reel),cta=False)
def work_web(r):
    return _work(r,'websites','Websites','Websites that look sharp and turn visitors into enquiries.',
      'Fast, mobile-friendly websites for clinics, shops, stays, schools and more. Concept designs with made-up brands.',_lane(r,WEBS,_web),cta=False)
def work_apps(r):
    return _work(r,'apps','Apps','Apps your customers will use every day.',
      'Booking, ordering, tracking and wellness apps, from first idea to launch. Concept designs with made-up brands.',_lane(r,APPS,_app,'rev'))


# ---- real websites: cards link to the live sites; picture = hero section screenshot (tools/capture_sites.py) ----
from sites import SITES
_ROOT=pathlib.Path(__file__).resolve().parent
def _site(r,k,n,t,u):
    host=u.split('//')[1].replace('www.','').rstrip('/')
    hue=sum(map(ord,k))*37%360
    if (_ROOT/'src'/'img'/'sites'/f'{k}.webp').exists():
        pic=f'<img src="{r}assets/img/sites/{k}.webp" alt="Hero section of {e(n)}" loading="lazy" width="600" height="375">'
    else:
        pic=f'<div class="sf-ph" style="--h:{hue}"><b>{e(n)}</b><span>{e(t)}</span></div>'
    return (f'<figure class="sc-web livesite"><a href="{u}" target="_blank" rel="noopener" aria-label="Visit {e(n)} ({host})">'
            f'<div class="sf"><div class="sf-bar"><i></i><i></i><i></i><u>{host}</u></div>{pic}</div>'
            f'<figcaption><b>{e(n)} <span class="ext" aria-hidden="true">↗</span></b><span>{e(t)}</span></figcaption></a></figure>')
def work_web(r):
    one=''.join(_site(r,*x) for x in SITES)
    dup=one.replace('<figure','<figure aria-hidden="true"').replace('<a href','<a tabindex="-1" href')
    lane=f'<div class="lane"><div class="ltrack">{one}{dup}{dup.replace("aria-hidden","data-x")}</div></div>'
    return _work(r,'websites','Websites','Websites we have built, live on the web.',
      'Tap a card to open the live site. Real projects for real estate, travel, healthcare, beauty and more.',lane,cta=True)


# ================= Client logos: moving strip (auto-scroll + manual drag/scroll/arrows) =================
def clients(r):
    root = pathlib.Path(__file__).resolve().parent / 'src/img/clients'
    def item(key, name):
        f = next(iter(sorted(root.glob(key + '.*'))), None) if root.exists() else None
        if f:
            v = 'cl-dark' if key in ('evas', 'platinum') else 'cl-bleed' if key in ('heavenhills', 'rentkaro') else ''
            return f'<li class="cl {v}"><img src="{r}assets/img/clients/{f.name}" alt="{e(name)}" loading="lazy" decoding="async" draggable="false"></li>'
        return f'<li class="cl cl-txt"><b aria-hidden="true">{e(name[0])}</b><span>{e(name)}</span></li>'
    one = ''.join(item(k, n) for k, n, _d, _u in SITES)
    dup = one.replace('<li class="cl', '<li aria-hidden="true" class="cl')
    return (f'<section class="wrap clients" aria-label="Our clients"><div class="head cen"><p class="eyebrow">Our clients</p>'
            f'<h2 class="split">Brands that trust Synexis</h2></div>'
            f'<div class="cl-wrap"><button type="button" class="cl-arrow" data-cl="-1" aria-label="Scroll clients left">←</button>'
            f'<div class="lane" tabindex="0" role="region" aria-label="Client logos, scrolls automatically; drag, swipe or use the arrows"><ul class="ltrack cl-track">{one}{dup}{dup}</ul></div>'
            f'<button type="button" class="cl-arrow" data-cl="1" aria-label="Scroll clients right">→</button></div></section>')
