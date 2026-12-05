"""Lean homepage: services (5 only), reels/web showcase (pagepilot style) and footer (ecomposer style)."""
from html import escape as e
from urllib.parse import quote
from content import SOCIAL, PHONES, EMAIL, ADDRESS, MAP, LOGO
from details import dc
from new_sections import WEBS, REELS, IMG

# (image key, name, pop-up key, description)
SERVICES5 = [
    ("marketing", "Digital Marketing", "Digital Marketing", "Data-driven, multi-channel campaigns that raise your online presence and return on investment."),
    ("web", "Web Development", "Web Development", "Fast, secure, mobile-friendly websites built to turn visitors into enquiries."),
    ("social", "Social Media Marketing", "Social Media Marketing", "Content and campaigns that build brand loyalty, engagement and conversions."),
    ("paid", "Performance Marketing", "Paid Marketing", "Google Ads and paid campaigns planned around a goal, tracked down to the enquiry."),
    ("app", "App Development", "Application Development", "Mobile and web applications, from first concept to launch and support."),
]

def services5(r):
    cards = ''.join(
        f'<a class="sv5" href="{r}contact-us/?service={quote(n)}"{dc(pk, False)}>'
        f'<img src="{r}assets/img/services/{k}.webp" alt="" width="1200" height="660" loading="lazy" decoding="async">'
        f'<div><span class="sv5-n">0{i+1}</span><h3>{e(n)}</h3><p>{e(d)}</p><b class="sv5-go">Start enquiry <i aria-hidden="true">→</i></b></div></a>'
        for i, (k, n, pk, d) in enumerate(SERVICES5))
    return (f'<section class="wrap" id="services"><div class="head cen"><p class="eyebrow">What we do</p>'
            f'<h2 class="split">Services built to grow your business</h2>'
            f'<p>Five services, one team. Choose a card to start an enquiry.</p></div><div class="sv5-grid">{cards}</div></section>')

def _reel(r, n, t, c):
    return (f'<figure class="sc-reel"><div class="vid"><img src="{IMG(r,n)}" alt="" loading="lazy" width="270" height="480">'
            f'<video muted loop playsinline preload="none" poster="{IMG(r,n)}" data-src="{r}assets/video/reels/{n}.mp4"></video>'
            f'<span class="pl" aria-hidden="true">▶</span></div><figcaption><b>{e(t)}</b><span>{e(c)}</span></figcaption></figure>')

def _web(r, n, t, c):
    return (f'<figure class="sc-web"><img src="{IMG(r,n)}" alt="Concept website: {e(t)}" loading="lazy" width="600" height="400">'
            f'<figcaption><b>{e(t)}</b><span>{e(c)}</span></figcaption></figure>')

def reels_section(r):
    def track(items, fn):
        one = ''.join(fn(r, *x) for x in items)
        dup = one.replace('<figure', '<figure aria-hidden="true"')
        return f'<div class="lane"><div class="ltrack">{one}{dup}{dup.replace("aria-hidden","data-x")}</div></div>'
    tabs = [('reels', 'Reels'), ('web', 'Websites')]
    bar = ''.join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{str(i==0).lower()}">{n}</button>' for i, (k, n) in enumerate(tabs))
    return (f'<section class="showc" id="work"><div class="wrap head cen"><p class="eyebrow">Our work</p>'
            f'<h2 class="split">Reels and websites that already convert. Now yours.</h2>'
            f'<p>Pick a starting point and we make it fit your brand. Hover a reel to play it. All shown are concept designs with made-up brands.</p></div>'
            f'<div class="sc-tabs" role="tablist" aria-label="Type of work">{bar}</div>'
            f'<div class="sc-panel" id="p-reels" role="tabpanel" aria-labelledby="t-reels">{track(REELS, _reel)}</div>'
            f'<div class="sc-panel" id="p-web" role="tabpanel" aria-labelledby="t-web" hidden>{track(WEBS, _web)}</div>'
            f'<p class="sc-cta"><a class="btn solid" href="{r}contact-us/">Get yours made <span aria-hidden="true">→</span></a></p></section>')

# ---------- footer (ecomposer layout: brand + 4 link columns, CTA block, legal row) ----------
ICON = {
 'Instagram': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 'LinkedIn': '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M4.5 9h3.8v11H4.5zM6.4 3.5a2.2 2.2 0 110 4.4 2.2 2.2 0 010-4.4zM10.5 9h3.6v1.6c.6-1 1.8-1.9 3.7-1.9 3.6 0 4.2 2.4 4.2 5.4V20h-3.8v-5.2c0-1.3 0-2.9-1.8-2.9s-2.1 1.4-2.1 2.8V20h-3.8z"/></svg>',
 'Facebook': '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21z"/></svg>',
}

def footer(r):
    soc = ''.join(f'<a class="fsoc" href="{u}" target="_blank" rel="noopener" aria-label="{t}">{ICON[t]}</a>' for t, u in SOCIAL if t in ICON)
    badges = ''.join(f'<a class="fbadge" href="{u}" target="_blank" rel="noopener">{t} profile <i aria-hidden="true">↗</i></a>' for t, u in SOCIAL if t not in ICON)
    svc = ''.join(f'<li><a href="{r}contact-us/?service={quote(n)}">{e(n)}</a></li>' for _, n, _, _ in SERVICES5)
    col = lambda h, items: f'<nav class="fcol" aria-label="{h}"><h4>{h}</h4><ul>{items}</ul></nav>'
    res = ''.join(f'<li><a href="{r}{h}">{t}</a></li>' for t, h in [('Reels', '#work'), ('Websites', '#work'), ('Blogs', 'blogs/'), ('Get a quote', 'contact-us/')])
    com = ''.join(f'<li><a href="{r}{h}">{t}</a></li>' for t, h in [('About us', 'about-us/'), ('Contact us', 'contact-us/'), ('All services', 'our-services/'), ('Sitemap', 'sitemap.xml')])
    con = (f'<li><a href="tel:{PHONES[0][0]}">{PHONES[0][1]}</a></li><li><a href="tel:{PHONES[1][0]}">{PHONES[1][1]}</a></li>'
           f'<li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{MAP}" target="_blank" rel="noopener">Doon IT Park, Dehradun ↗</a></li>')
    return f'''<footer class="foot"><div class="wrap">
<div class="fgrid">
 <div class="fbrand"><a class="brand" href="{r or './'}" aria-label="Synexis Technologies home"><img src="{r}assets/img/logo.webp" data-remote="{LOGO}" alt="Synexis Technologies"></a>
  <p>Web development and digital marketing agency in Dehradun. Websites, apps, social and performance campaigns, built to bring you enquiries.</p>
  <div class="fsocs">{soc}</div></div>
 {col('Services', svc)}{col('Resources', res)}{col('Company', com)}{col('Contact', con)}
</div>
<div class="fcta"><div><h3>Ready to grow online?</h3><p>Tell us about your business. We reply with a clear plan and pricing.</p></div>
 <div class="fbtns"><a class="btn solid" href="{r}contact-us/">Start your project <span aria-hidden="true">→</span></a><a class="btn line" href="tel:{PHONES[0][0]}">Call {PHONES[0][1]}</a></div></div>
<div class="flegal"><span>© 2026 Synexis Technologies. All rights reserved.</span><span class="fb">{badges}</span></div>
</div></footer>'''
