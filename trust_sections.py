"""Testimonials (Google reviews), 16-question FAQ in two columns, and the floating contact rail."""
from html import escape as e
from urllib.parse import quote
from content import PHONES, SOCIAL, MAP
from reviews import REVIEWS, RATING, COUNT

STAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2.5 2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3 6.1 20.6l1.3-6.6L2.5 9.4l6.6-.8z"/></svg>'
G='<b class="gmark" aria-hidden="true">G</b>'
def stars(n): return '<span class="stars" role="img" aria-label="%d out of 5 stars">%s</span>'%(n,STAR*int(n))

def testimonials(r):
    head=('<div class="wrap head cen"><p class="eyebrow" data-rise>Client reviews</p>'
          '<h2 class="words">What our clients say about working with us.</h2>')
    if RATING and COUNT: head+=f'<p class="gsum" data-rise><span class="g">{G}</span> <b>{e(str(RATING))}</b> {stars(5)} <span>{e(str(COUNT))} reviews on Google</span></p>'
    else: head+='<p data-rise>Real reviews from real customers, shown as they appear on our Google listing.</p>'
    head+='</div>'
    link=f'<a class="btn solid" href="{MAP}" target="_blank" rel="noopener">Read reviews on Google <span aria-hidden="true">→</span></a>'
    if not REVIEWS:
        body=(f'<div class="wrap"><div class="rv-empty" data-rise><span class="g">{G}</span><div><h3>See what clients say on Google</h3>'
              f'<p>Our latest reviews are on our Google Maps listing. Read them, or tell us how we did.</p></div>{link}</div></div>')
        return f'<section class="rvs" id="reviews">{head}{body}</section>'
    def card(nm,st,tx,wh=''):
        ini=''.join(w[0] for w in nm.split()[:2]).upper()
        more=f' <a class="rv-more" href="{MAP}" target="_blank" rel="noopener">Read full review on Google</a>' if tx.endswith('…') else ''
        source = stars(st) if st else '<span class="rv-src">Google review</span>'
        return (f'<article class="rvc"><div class="rv-top">{source}<span class="g">{G}</span></div><blockquote>{e(tx)}{more}</blockquote>'
                f'<footer><b class="av" aria-hidden="true">{e(ini)}</b><span><strong>{e(nm)}</strong><small>{e(wh) if wh else "Google reviewer"}</small></span></footer></article>')
    cards=''.join(card(*x) for x in REVIEWS)
    if len(REVIEWS)>=4:
        dup=cards.replace('<article','<article aria-hidden="true"',).replace('<article aria-hidden="true"','<article aria-hidden="true"')
        body=f'<div class="lane rvlane"><div class="ltrack">{cards}{dup}{dup.replace("aria-hidden","data-x")}</div></div>'
    else: body=f'<div class="wrap rvgrid">{cards}</div>'
    return f'<section class="rvs" id="reviews">{head}{body}<p class="sc-cta">{link}</p></section>'

FAQ16=[
("What services does Synexis Technologies offer?","Web development, digital marketing, SEO, social media marketing, Google Ads (PPC), ecommerce, graphic design, mobile and web applications, and lead generation. Everything is handled by one team."),
("Where are you based and who do you work with?","We are in Dehradun, Uttarakhand, and work with startups, local businesses and enterprises across Uttarakhand and India, in industries from e-commerce to healthcare, logistics and government."),
("How do we get started?","Contact us by call, WhatsApp, email or the contact form. We learn about your business and goals, suggest a plan and a clear timeline, and begin once you are happy with it."),
("How much do your services cost?","It depends on your needs and goals. Packages are customised to your business and budget. Contact us for a quote."),
("What are the benefits of hiring a digital marketing agency?","Experienced people, proven strategies, access to advanced tools, careful use of your budget, time saved for your core business and services that scale as you grow."),
("How do you measure success?","Through traffic growth, keyword rankings, leads, conversions and ROI, shared in regular reports."),
("How long before digital marketing shows results?","SEO typically takes 3 to 6 months. Paid advertising and social media can produce faster returns."),
("Do startups benefit from social media marketing?","Yes. It reaches the right audience without a large spend, builds awareness and brings website traffic."),
("How long does it take to build a website?","It depends on scope. A standard business website typically takes 2 to 4 weeks. Custom applications and ecommerce platforms can take 6 to 12 weeks or more."),
("Can you redesign our existing website?","Yes. We learn your needs, review your current site, then create a modern design that works on all devices, with better search visibility and easier navigation."),
("Will my website work on mobile and be secure?","Yes. Sites are designed to work on every screen size, with SSL, backups and fast load times as standard parts of the build."),
("Do you provide web hosting?","Yes. Our hosting keeps your site fast, secure and reliably available. Contact us about plans."),
("Who owns and maintains the website?","You own the completed website, including its content, design and code. You can maintain it yourself or choose our maintenance service."),
("Do you build mobile apps?","Yes. We build Android and iOS apps, plus web apps and dashboards, from first concept and design through to launch."),
("Do you help with local SEO?","Yes, including Google Business Profile optimisation, so nearby customers find you when they search."),
("Do you offer support after launch?","Yes. We provide updates, fixes and ongoing support after launch, and can continue with marketing and reporting."),
]
def faq16(r):
    def col(items,off):
        return '<div class="fq-col">'+''.join(f'<details class="fq"{" open" if off+i==0 else ""}><summary><span>{e(q)}</span><i aria-hidden="true"></i></summary><div class="fq-a"><p>{e(a)}</p></div></details>' for i,(q,a) in enumerate(items))+'</div>'
    ld=','.join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'%(__import__('json').dumps(q),__import__('json').dumps(a)) for q,a in FAQ16)
    return (f'<section class="faqs wrap" id="faq"><div class="head cen"><p class="eyebrow" data-rise>FAQ</p><h2 class="words">Questions we hear most.</h2>'
            f'<p data-rise>Sixteen quick answers. Still curious? Message us on WhatsApp.</p></div><div class="fq-grid">{col(FAQ16[:8],0)}{col(FAQ16[8:],8)}</div>'
            f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{ld}]}}</script></section>')

def _ic(p): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
def rail(r):
    num=PHONES[0][0];ig=[u for t,u in SOCIAL if t=='Instagram'][0]
    wa=f'https://wa.me/{num.lstrip("+")}?text='+quote('Hi Synexis, I would like to know more about your services.')
    items=[('wa','WhatsApp',wa,_ic('<path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.4L3 21l1.9-5.7A8.4 8.4 0 1 1 21 11.5Z"/><path d="M9 8.5c.3 2.6 2.700 5 5.500 5.700l1.300-1.400-2-1-1 .8c-.8-.3-1.700-1.200-2-2l.8-1-1-2Z"/>')),
           ('ig','Instagram',ig,_ic('<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.500 6.500h.01"/>')),
           ('call','Call us','tel:'+num,_ic('<path d="M22 16.9v3a2 2 0 0 1-2.200 2 19.800 19.800 0 0 1-8.600-3.100 19.500 19.500 0 0 1-6-6A19.800 19.800 0 0 1 2.100 4.200 2 2 0 0 1 4.100 2h3a2 2 0 0 1 2 1.700c.1 1 .4 1.900.7 2.800a2 2 0 0 1-.5 2.100L8.100 9.900a16 16 0 0 0 6 6l1.300-1.300a2 2 0 0 1 2.100-.4c.9.300 1.800.6 2.800.7A2 2 0 0 1 22 16.900Z"/>')),
           ('map','Find us on the map',MAP,_ic('<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>'))]
    ext=lambda h:' target="_blank" rel="noopener"' if h.startswith('http') else ''
    return '<aside class="crail" aria-label="Quick contact">'+''.join(f'<a class="rb {k}" href="{h}"{ext(h)} aria-label="{l}">{ic}<span>{l}</span></a>' for k,l,h,ic in items)+'</aside>'
