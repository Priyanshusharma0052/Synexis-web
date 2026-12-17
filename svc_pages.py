"""Dedicated service pages: one builder per service, each with its own hero animation + reveal style."""
from html import escape as e
from urllib.parse import quote
from lean_sections import DETAIL, SERVICES5
from content import EMAIL, PHONES
from svc_extra import X, WHY, REVIEWS, INDUSTRIES

SLUG = {'Digital Marketing':'digital-marketing-services','Web Development':'web-development-services','Social Media Marketing':'social-media-marketing-services','Performance Marketing':'performance-marketing-services','App Development':'app-development-services'}
KEY = {n:k for k,n,_p,_d in SERVICES5}
ANIM = {'Digital Marketing':'zoom','Web Development':'left','Social Media Marketing':'pop','Performance Marketing':'flip','App Development':'rise'}
STEPTXT = {
 'Digital Marketing':["We audit your site, search presence and competitors.","One clear plan with channels, keywords and targets.","Pages, posts and campaigns go live on a calendar.","Plain-language monthly report on traffic and leads."],
 'Web Development':["We learn your customers, goals and what the site must do.","Wireframes and layouts, phone first, approved before code.","Fast, secure build with SEO basics and analytics inside.","Testing, launch day support and care afterwards."],
 'Social Media Marketing':["Audience, tone and content pillars agreed with you.","Posts, carousels and reels designed and edited.","Scheduled on a steady calendar, replies handled.","Insights on reach and engagement, then we adjust."],
 'Performance Marketing':["One measurable goal: calls, forms or sales.","Campaigns, audiences and tracking go live.","Weekly budget moves to what is working.","Raise spend on proven campaigns, cut the rest."],
 'App Development':["Features, users and budget scoped in writing.","Screens and flows you can click before we build.","Android, iOS or web build with regular demos.","Store launch, updates and bug-fix support."]}
STATS = {
 'Digital Marketing':[("3x","more enquiries is the aim"),("4","channels, one plan"),("100%","transparent reporting")],
 'Web Development':[("2-6","weeks typical launch"),("90+","speed score target"),("24/7","hosting care options")],
 'Social Media Marketing':[("12+","posts every month"),("4","reels a month"),("1","calendar, approved by you")],
 'Performance Marketing':[("1","goal per campaign"),("7","day optimisation cycle"),("0","guesswork on cost per lead")],
 'App Development':[("3","platforms covered"),("2","week demo cycle"),("30","days post-launch support")]}
FAQS = {
 'Digital Marketing':[("How soon will I see results?","Technical fixes and Google Business Profile changes can show within weeks. SEO growth usually builds over three to six months."),("Do I get reports?","Yes, a monthly report on traffic, leads and what we will do next."),("Can I start with one channel?","Yes. Many clients begin with SEO or ads and add channels later.")],
 'Web Development':[("How long does a website take?","A business website is usually two to six weeks, depending on pages and content."),("Can I edit it myself?","Yes. We build on WordPress or a simple CMS and show you how."),("Is it mobile friendly and SEO ready?","Every site is designed phone first with speed and search basics built in.")],
 'Social Media Marketing':[("Which platforms do you cover?","Instagram, Facebook, LinkedIn and YouTube Shorts, chosen around your customers."),("Do I approve posts?","Yes. You see the calendar and creatives before anything goes live."),("Do you create reels?","Yes, short video shoots, edits and captions are part of the plan.")],
 'Performance Marketing':[("What budget do I need?","We recommend a starting budget after learning your goal and market, and you control the cap."),("How do you track results?","Calls, forms and sales are tracked from click to enquiry."),("Is there a lock-in?","No long lock-in. The results should keep you.")],
 'App Development':[("Android, iOS or both?","We advise from your users. Cross-platform is often the cost-effective start."),("Do you build the backend?","Yes, APIs, admin panel and database are included in scope."),("Do you support after launch?","Yes, updates, fixes and store changes are available.")]}

def visual(n):
    if n=='Digital Marketing':
        bars=''.join(f'<i style="--h:{h}%;--d:{i*.12}s"></i>' for i,h in enumerate([30,42,38,58,66,80,92]))
        return f'<div class="sx v-dm"><div class="bars">{bars}</div><svg viewBox="0 0 300 140" aria-hidden="true"><path class="ln" pathLength="1" d="M5 120 C45 110 60 90 95 88 S150 70 185 50 S250 25 295 10"/></svg><span class="chip ck1">#1 on Google</span><span class="chip ck2">+248% leads</span></div>'
    if n=='Web Development':
        return '<div class="sx v-web"><div class="win"><div class="bar"><i></i><i></i><i></i><u></u></div><div class="pg"><b class="b1"></b><b class="b2"></b><b class="b3"></b><b class="b4"></b><b class="b5"></b><b class="b6"></b></div></div><code>&lt;/&gt; building<em>_</em></code></div>'
    if n=='Social Media Marketing':
        cards=''.join(f'<div class="post p{i}"><span></span><b></b><b></b><em>♥</em></div>' for i in range(4))
        return f'<div class="sx v-soc">{cards}<span class="chip ck1">♥ 12.4k</span><span class="chip ck2">+3.2k followers</span></div>'
    if n=='Performance Marketing':
        dots=''.join(f'<i style="--x:{x}%;--d:{i*.5}s"></i>' for i,x in enumerate([20,40,60,80,35,65]))
        return f'<div class="sx v-perf"><div class="fun"><span>Clicks</span><span>Leads</span><span>Sales</span></div>{dots}<em class="roas">ROAS 4.2x</em></div>'
    return '<div class="sx v-app"><div class="ph"><div class="scr"><b></b><b></b><b></b><div class="row"><i></i><i></i></div></div></div><div class="ph ph2"><div class="scr"><b></b><b></b></div></div><span class="chip ck1">New order</span><span class="chip ck2">Booked ✓</span></div>'

def page(r, n):
    lab,h,txt,pts,items,steps = DETAIL[n]
    anim=ANIM[n]; k=KEY[n]
    chk=''.join(f'<li>{e(p)}</li>' for p in pts)
    stats=''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a,b in STATS[n])
    cards=''.join(f'<article class="sv-card" style="--i:{i}"><span class="sv-n">0{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i,(a,b) in enumerate(items))
    tl=''.join(f'<li style="--i:{i}"><span>0{i+1}</span><div><h3>{e(s)}</h3><p>{e(STEPTXT[n][i])}</p></div></li>' for i,s in enumerate(steps))
    x=X[n]
    fl=x['faq']; hh=(len(fl)+1)//2
    col=lambda it:'<div class="fq-col">'+''.join(f'<details class="fq"><summary><span>{e(q)}</span><i aria-hidden="true"></i></summary><div class="fq-a"><p>{e(a)}</p></div></details>' for q,a in it)+'</div>'
    faq=f'<div class="fq-grid">{col(fl[:hh])}{col(fl[hh:])}</div>'
    ov=''.join(f'<p>{e(t)}</p>' for t in x['ov']); fit=''.join(f'<li>{e(t)}</li>' for t in x['fit'])
    why=''.join(f'<article class="sv-card" style="--i:{i}"><span class="sv-n">0{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i,(a,b) in enumerate(WHY))
    tools=''.join(f'<span>{e(t)}</span>' for t in x['tools']); inds=''.join(f'<span>{e(t)}</span>' for t in INDUSTRIES)
    enq0=f'{r}contact-us/?service={quote(n)}'
    plans=''.join(f'<article class="sv-plan{" hot" if i==1 else ""}" style="--i:{i}"><h3>{e(a)}</h3><p>{e(b)}</p><ul>{"".join(f"<li>{e(f)}</li>" for f in fs)}</ul><a class="btn{" solid" if i==1 else ""}" href="{enq0}">Get a quote</a></article>' for i,(a,b,fs) in enumerate(x['plans']))
    rv=''.join(f'<blockquote class="rvx">“{e(t)}”<cite>{e(a)} · Google review</cite></blockquote>' for a,t in REVIEWS)
    others=''.join(f'<a href="{r}service/{SLUG[m]}/"><span>{e(m)}</span>→</a>' for _k,m,_p,_d in SERVICES5 if m!=n)
    enq=f'{r}contact-us/?service={quote(n)}'
    return (f'<div class="svp" data-anim="{anim}" data-svc="{k}">'
      f'<section class="wrap sv-hero"><div class="sv-copy"><p class="eyebrow">{e(lab)} · {e(n)}</p><h1>{e(h)}</h1><p class="sv-lead">{e(txt)}</p><ul class="sv-chk">{chk}</ul>'
      f'<div class="sv-act"><a class="btn" href="{r}our-services/">All services</a></div></div>'
      f'<form class="sv-form" data-svc="{e(n)}" data-mail="{EMAIL}" data-wa="{PHONES[0][0].lstrip("+")}">{visual(n)}<h2>Get a free {e(n.lower())} quote</h2><p>Tell us about your project. We reply within one working day.</p>'
      f'<div class="two"><input name="name" placeholder="Your name" required autocomplete="name"><input name="phone" type="tel" placeholder="Phone" required autocomplete="tel"></div>'
      f'<input name="email" type="email" placeholder="Email (optional)" autocomplete="email"><textarea name="msg" rows="3" placeholder="What do you need?"></textarea>'
      f'<button class="btn solid" type="submit">Send enquiry →</button><small>Opens your email app. Prefer chat? <a href="#" class="sv-wa">WhatsApp us</a></small></form></section>'
      f'<section class="wrap sv-stats">{stats}</section>'
      f'<section class="wrap"><div class="head cen"><p class="eyebrow">Overview</p><h2>{e(n)} that fits your business</h2></div><div class="sv-ov"><div>{ov}</div><aside class="sv-side"><h3>Best for</h3><ul>{fit}</ul></aside></div></section>'
      f'<section class="wrap"><div class="head cen"><p class="eyebrow">What is included</p><h2>Everything in {e(n.lower())}</h2></div><div class="sv-grid">{cards}</div></section>'
      f'<section class="wrap"><div class="head cen"><p class="eyebrow">Why Synexis</p><h2>Why businesses choose us</h2></div><div class="sv-grid">{why}</div></section>'
      f'<section class="wrap"><div class="head cen"><p class="eyebrow">Tools and platforms</p><h2>What we work with</h2></div><div class="sv-chips">{tools}</div></section>'
      f'<section class="wrap"><div class="head cen"><p class="eyebrow">Plans</p><h2>Choose how to start</h2></div><div class="sv-plans">{plans}</div></section>'
      f'<section class="wrap"><div class="head cen"><p class="eyebrow">How we work</p><h2>From first call to results</h2></div><ol class="sv-tl">{tl}</ol></section>'
      f'<section class="wrap"><div class="head cen"><p class="eyebrow">Industries</p><h2>Who we work with</h2></div><div class="sv-chips">{inds}</div></section>'
      f'<section class="wrap"><div class="head cen"><p class="eyebrow">Client reviews</p><h2>What clients say</h2></div><div class="sv-rv">{rv}</div></section>'
      f'<section class="wrap sv-faq"><div class="head cen"><p class="eyebrow">FAQ</p><h2>Questions we hear most</h2></div>{faq}</section>'
      f'<section class="wrap"><div class="sv-cta"><h2>Ready to start with {e(n.lower())}?</h2><a class="btn solid" href="{enq}">Start a conversation →</a></div><nav class="sv-more" aria-label="Other services">{others}</nav></section></div>')
