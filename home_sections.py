"""Homepage sections. All mockups are illustrations, not client work."""
from html import escape as e
from content import *

WORDS=['get chosen']
TABS=['Websites','SEO','Social media','Paid ads']

def home_hero(r):
    tabs=''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}"><span>{t}</span><i></i></button>' for i,t in enumerate(TABS))
    return f'''<div class="xhero" id="xhero"><canvas id="net" aria-hidden="true"></canvas>
<div class="xin">
 <div class="xcopy">
  <p class="kick">Web development &amp; digital marketing agency in Dehradun</p>
  <h1 aria-label="We help your business get chosen, get found, get shared and win leads"><span aria-hidden="true">We help your business<span class="roll"><b id="roll">{WORDS[0]}.</b></span></span></h1>
  <p class="sub">Driving business success through our web and digital solutions.</p>
  <div class="row"><a class="btn mag solid" href="{r}contact-us/">Start your project <span aria-hidden="true">→</span></a><a class="btn mag line" href="#concepts">Explore ideas</a></div>
 </div>
 <div class="scene" id="scene" role="img" aria-label="Animated illustration of a website, search results, a social media post and an ad campaign">
  <div class="world" id="world">
   <div class="glow"></div>
   <div class="view v0 on"><div class="win"><div class="chrome"><i></i><i></i><i></i><span>yourbusiness.com</span></div>
     <div class="site"><div class="p nav"><b></b><s></s><s></s><s></s><em></em></div><div class="p head"><strong>Your business,<br>beautifully online</strong><small></small><small></small><em>Get a quote</em></div><div class="p pic"><u></u><u></u><u></u></div><div class="p c1"></div><div class="p c2"></div><div class="p c3"></div></div></div>
     <div class="phone fl"><div class="p"><b></b><strong>Mobile ready</strong><small></small><small></small><em></em><u></u></div></div>
     <div class="chip fl k1">&lt;/&gt; Clean code</div><div class="chip fl k2">SSL secured</div></div>
   <div class="view v1"><div class="win light"><div class="query"><span>your service near me</span></div>
     <ol class="results"><li><b></b><small></small></li><li><b></b><small></small></li><li><b></b><small></small></li><li class="you"><strong>Your business</strong><small></small></li></ol></div>
     <div class="chip fl k1">Local SEO</div><div class="chip fl k2">Google Business Profile</div></div>
   <div class="view v2"><div class="phone big"><div class="post"><header><i></i>yourbusiness</header><div class="art2"><u></u><u></u><strong>Something<br>worth sharing</strong></div><footer>♥ &nbsp; 💬 &nbsp; ↗</footer></div></div>
     <div class="hearts"><i>♥</i><i>♥</i><i>♥</i><i>♥</i><i>♥</i><i>♥</i></div><div class="chip fl k1">Content calendar</div><div class="chip fl k2">New comment</div></div>
   <div class="view v3"><div class="win funnel"><div class="stage3 a"><span>Right audience</span></div><div class="stage3 b"><span>Ad click</span></div><div class="stage3 c"><span>Enquiry</span></div><div class="drops"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
     <div class="chip fl k1">Google Ads</div><div class="chip fl k2">Conversion tracking</div></div>
  </div>
 </div>
</div>
<div class="tabs" id="tabs" aria-label="Choose an illustration">{tabs}</div>
<div class="xknow"><button type="button" class="know mag" data-detail="about" aria-haspopup="dialog"><span class="kdot" aria-hidden="true"></span>Know about Synexis<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M5 12l7 7 7-7"/></svg></button></div></div>'''

def ticker():
    items=['Websites','Ecommerce','SEO','Social media','Google Ads','Graphic design','Apps','Lead generation']
    return '<div class="marq tick" aria-hidden="true"><div class="track" data-dir="-1">'+''.join(f'<span>{x}</span>' for x in items)+'</div></div>'

# industry: (colour, concept headline, button, website ideas, marketing ideas)
IDEAS={
'Logistics':('#2b4cff','Every shipment, clearly tracked','Get a freight quote',['Quote request form','Shipment tracking page','Service area map'],['Search ads for route enquiries','Local and service SEO','Company updates on LinkedIn']),
'Healthcare':('#0f8f7e','Care that is easy to reach','Book an appointment',['Appointment requests','Doctor and service pages','Clear location and hours'],['Local SEO','Google Business Profile','Helpful health content']),
'Government':('#334a7d','Public information, made simple','Find a service',['Accessible page layouts','Service and notice directory','Document downloads'],['Clear content structure','Search-friendly service pages','Campaign graphics']),
'E-Commerce':('#c2410c','Browse, choose, check out','Shop the collection',['Product catalogue','Cart and checkout','Order enquiries'],['Shopping campaigns','Social product posts','Product page SEO']),
'Energy':('#8a6100','Power your next project','Request a site visit',['Solution pages','Project enquiry form','Resource library'],['Lead generation campaigns','Search content','Case study design']),
'Education':('#6d3fd1','Help students find their course','Enquire about admission',['Course finder','Admission enquiry form','Events and notices'],['Admission season ads','Student-focused social posts','Course page SEO']),
'Manufacturing':('#374151','Show buyers what you can make','Request a catalogue',['Product specifications','Capability pages','Bulk enquiry form'],['B2B search campaigns','Technical content','LinkedIn presence']),
'Technology':('#1d4ed8','Explain your product in seconds','Request a demo',['Product feature pages','Demo request flow','Documentation area'],['Content marketing','Paid search','Launch campaigns'])}

def concepts(r):
    import json
    data={k:dict(zip(['c','h','b','w','m'],v)) for k,v in IDEAS.items()}
    chips=''.join(f'<button type="button" data-ind="{e(k)}" aria-pressed="{str(i==0).lower()}">{e(k)}</button>' for i,k in enumerate(INDUSTRIES))
    k=INDUSTRIES[0]; d=data[k]
    li=lambda xs:''.join(f'<li>{e(x)}</li>' for x in xs)
    return f'''<section class="wrap" id="concepts"><div class="head"><h2 class="split">Picture your industry</h2><p>Pick yours to see a concept. These are ideas to start a conversation, not past client projects.</p></div>
<div class="pick">{chips}</div>
<div class="concept rv" id="concept" style="--tone:{d['c']}">
 <div class="mock"><div class="chrome"><i></i><i></i><i></i><span>concept preview</span></div><div class="mbody"><div class="mnav"><b id="cind">{k}</b><s></s><s></s><s></s></div><h3 id="ch">{d['h']}</h3><em id="cb">{d['b']}</em><div class="shapes"><u></u><u></u><u></u></div><div class="mcards" id="cc">{''.join(f'<div>{e(x)}</div>' for x in d['w'])}</div></div></div>
 <div class="plan"><h4>On the website</h4><ul id="cw">{li(d['w'])}</ul><h4>To bring people in</h4><ul id="cm">{li(d['m'])}</ul><a class="btn mag" href="{r}contact-us/">Discuss this idea</a></div>
</div><script type="application/json" id="ideas">{json.dumps(data)}</script></section>'''

def compare(r):
    return f'''<section class="wrap"><div class="head"><h2 class="split">Redesign, made visible</h2><p>Drag the handle. An illustration of the kind of change a redesign aims for.</p></div>
<div class="ba rv" id="ba">
 <div class="after"><div class="a-nav"><b>yourbusiness</b><s></s><s></s><em></em></div><div class="a-main"><div><strong>Clear message.<br>Easy next step.</strong><i></i><i></i><em>Contact us</em></div><div class="a-art"></div></div></div>
 <div class="before" aria-hidden="true"><div class="b-top">WELCOME TO OUR WEBSITE!!!</div><div class="b-nav">Home | About | Products | More | Links | Misc</div><div class="b-main"><div class="b-side">NEWS<br>Click here<br>Click here<br>Click here</div><div class="b-text"><u>Best quality best price best service</u><i></i><i></i><i></i><i></i><i></i><span>CLICK NOW</span></div></div></div>
 <div class="handle" aria-hidden="true"><span>↔</span></div>
 <input id="barange" type="range" min="0" max="100" value="50" aria-label="Compare the old and redesigned illustration">
 <span class="tag l">Before</span><span class="tag rt">After</span>
</div></section>'''

JOURNEY=[('Understand','We learn your business, your customers and your goals.'),('Review','For existing sites, we look at what works and what needs improvement.'),('Design','UI and UX design for a modern layout that works on all devices.'),('Develop','Frontend and backend development with page speed and search basics built in.'),('Support','Updates, monitoring and maintenance if you want us to look after the site.'),('Grow','SEO, social media and paid campaigns, with regular reporting.')]

def playground():
    return '''<section class="wrap"><div class="head"><h2 class="split">Everything connects</h2><p>Design, code, search, social and ads work better as one plan. Push the pieces around.</p></div>
<div class="stage" id="stage"><canvas id="gl" role="img" aria-label="Floating 3D shapes that move away from your pointer"></canvas><div class="ui"><p>Move through the shapes, or click to scatter them.</p><button class="btn mag" id="shuffle" type="button">Change colours</button></div></div></section>'''

CHECKS=[('Works well on a phone','Web Development'),('Loads quickly','Web Development'),('Uses a secure https address','Web Development'),('Makes it obvious how to contact you','Web Development'),('Shows up when people search your service','SEO Services'),('Has an up-to-date Google Business Profile','SEO Services'),('Is backed by regular social media posts','Social Media Marketing'),('Tracks where enquiries come from','Digital Marketing')]

def healthcheck(r):
    boxes=''.join(f'<label><input type="checkbox" id="hc{i}" data-s="{s}"><span>{t}</span></label>' for i,(t,s) in enumerate(CHECKS))
    return f'''<section class="wrap"><div class="head"><h2 class="split">Quick website check</h2><p>Tick what is true for your business today. This is a self-check, not a technical audit.</p></div>
<div class="check"><fieldset><legend>My website or business…</legend>{boxes}</fieldset>
<div class="score"><div class="ring" id="ring"><b id="num">0</b><small>of {len(CHECKS)}</small></div><p id="advice" role="status">Tick the items that apply to see where to start.</p><a class="btn mag" id="hcta" href="{r}contact-us/">Ask us about it</a></div></div></section>'''

BENTO=[('You own your website','Its content, design and code are your property once delivered.','wide tone1'),('Mobile friendly','Layouts that adapt to phones, tablets and desktops.',''),('Search ready','Clean code, proper meta tags and speed optimisation.',''),('Secure','SSL certificates and secure coding practices.','tone2'),('Clear reporting','Traffic, rankings, leads, conversions and ROI for marketing work.','wide'),('Hosting available','Ask us about hosting plans.',''),('Maintenance option','Look after it yourself or have us do it.','wide tone3')]

def bento():
    more='<span class="more" aria-hidden="true">Learn more <i>+</i></span>'
    return '<div class="bento">'+''.join(f'<article class="box rv {c}" data-detail="bento-{i}" role="button" tabindex="0" aria-haspopup="dialog"><h3>{a}</h3><p>{b}</p>{more}</article>' for i,(a,b,c) in enumerate(BENTO))+'</div>'

PHONE=[('Looks right on every phone','Layouts adapt to small screens, so visitors read and tap easily.'),
('Easy to browse','Clear service pages and short paths to what people came for.'),
('Easy to find','Search-friendly pages, with a Google Business Profile for local visibility.'),
('Easy to contact','A visible call, email or enquiry option on every page.')]

def phone_story(r):
    caps=''.join(f'<div class="cap2"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a,b in PHONE)
    dots=''.join('<i></i>' for _ in PHONE)
    return f'''<div class="ps" id="ps"><div class="pspin"><div class="wrap psgrid">
<div class="pstext"><p class="kick2">Mobile first</p><h2 class="split">Made for the phone in their hand</h2><div class="caps">{caps}</div><div class="psdots">{dots}</div></div>
<div class="psstage" role="img" aria-label="Animated phone showing a home screen, services, search and contact screens"><div class="psglow"></div>
<div class="handset" id="handset"><div class="notch"></div>
 <div class="scr s0"><div class="hb"></div><strong>Your business,<br>beautifully online</strong><small></small><small></small><em>Get a quote</em><div class="two"><u></u><u></u></div></div>
 <div class="scr s1"><b class="ttl">Services</b><div class="li"><u></u><span></span></div><div class="li"><u></u><span></span></div><div class="li"><u></u><span></span></div><div class="li"><u></u><span></span></div></div>
 <div class="scr s2"><div class="sq">near me</div><div class="rs you2"><b>Your business</b><small></small></div><div class="rs"><b></b><small></small></div><div class="rs"><b></b><small></small></div><div class="pin3">📍</div></div>
 <div class="scr s3"><b class="ttl">Contact</b><div class="fld"></div><div class="fld"></div><div class="fld tall"></div><em>Send enquiry</em></div>
</div>
<div class="bub b0">Fast</div><div class="bub b1">Clear</div><div class="bub b2">Found</div><div class="bub b3">Call us</div></div>
</div></div></div>'''

from content import TOOLS
TOOL_ICON={'HTML':('&lt;/&gt;','#ff6b3d','#0b0d16'),'WordPress':('W','#2b4cff','#fff'),'Google Ads':('▲','#ffc247','#0b0d16'),'Shopify':('S','#7fb13a','#0b0d16'),'Meta':('∞','#2b7bff','#fff'),'Photoshop':('Ps','#31a8ff','#0b0d16'),'Ahrefs':('a','#ff8a3d','#0b0d16'),'Python':('Py','#3b6fa8','#fff')}

def toolbelt(r):
    tile=lambda t:f'<div class="tl"><b style="background:{TOOL_ICON[t][1]};color:{TOOL_ICON[t][2]}">{TOOL_ICON[t][0]}</b><small>{e(t)}</small></div>'
    row=lambda xs,d:f'<div class="trow" aria-hidden="true"><div class="track" data-dir="{d}">'+''.join(tile(t) for t in xs)+'</div></div>'
    half=len(TOOLS)//2
    return f'''<section class="wrap"><div class="belt rv" aria-label="Tools we work with: {", ".join(TOOLS)}"><div class="bglow"></div>
<div class="bcopy"><h2 class="split">Built with the tools you know</h2><p>Websites, ads, search and design, handled with the platforms your business already uses.</p><a class="btn mag" href="{r}our-services/">Explore our services <span aria-hidden="true">›</span></a></div>
<div class="rows">{row(TOOLS[:half]+TOOLS[:half],-1)}{row(TOOLS[half:]+TOOLS[half:],1)}</div></div></section>'''

def showreel(r):
    return f'''<div class="lt" id="lt"><div class="ltpin">
<video id="ltv" src="{r}assets/video/reel.mp4" poster="{r}assets/video/poster.jpg" autoplay muted loop playsinline preload="auto" aria-label="Synexis Technology brand film: glowing circuit lines burst outward and form the Synexis Technology wordmark, Innovation beyond limits"></video>
<button class="ltplay" id="ltplay" type="button" hidden>Play brand film</button>
<div class="ltmask" id="ltmask" aria-hidden="true"><span id="ltS">S</span></div>
<p class="lthint" id="lthint">Scroll to open <i aria-hidden="true"></i></p>
<div class="ltcap" id="ltcap"><p class="kick2">Synexis in motion</p><h2>Websites, search, social and ads. One team.</h2><p>Our brand film, not client footage.</p></div>
</div></div>'''


def about_tpl(r):
    """Content of the 'Know about Synexis' pop-up (cloned by details.js)."""
    svc=''.join(f'<button type="button" class="svb" data-detail="svc-{k}"><img src="{r}assets/img/services/{k}.webp" alt="" width="96" height="64" loading="lazy"><span><b>{e(n)}</b><small>{e(d)}</small></span><i aria-hidden="true">→</i></button>' for k,n,d in SERVICES)
    chips=lambda xs:''.join(f'<li>{e(x)}</li>' for x in xs)
    return f'''<template id="tpl-about"><div class="ab">
<p class="dk">About Synexis</p><h2 id="dlg-t" class="dt">Synexis Technologies</h2>
<p class="dl">A digital marketing and web development agency based in Dehradun, serving businesses across Uttarakhand and India.</p>
<p>We provide expert, cost-effective web development and digital marketing built to improve business performance, with a real commitment to customer service. Whether you are a startup, a local business or an established enterprise, we plan the work around your goals and your budget, and show you how it performs.</p>
<div class="vm"><div><h4>Our vision</h4><p>{e(VISION)}</p></div><div><h4>Our mission</h4><p>{e(MISSION)}</p></div></div>
<h3 class="dh">What we do</h3><p class="dn">Choose a service to see what is included.</p>
<div class="svlist">{svc}</div>
<h3 class="dh">What sets us apart</h3><ul class="pills">{chips(a for a,_ in WHY)}</ul>
<h3 class="dh">Our strengths</h3><ul class="pills alt">{chips(a for a,_ in STRENGTHS)}</ul>
<h3 class="dh">Industries we serve</h3><ul class="pills alt">{chips(INDUSTRIES)}</ul>
<div class="dcta"><a class="btn solid" href="{r}contact-us/">Start your project <span aria-hidden="true">→</span></a><a class="btn ghost" href="{r}about-us/">More about us</a><a class="btn ghost" href="{r}our-services/">All services</a></div>
<p class="dn">{e(ADDRESS)}<br><a href="tel:{PHONES[0][0]}">{PHONES[0][1]}</a> · <a href="tel:{PHONES[1][0]}">{PHONES[1][1]}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></template>'''
