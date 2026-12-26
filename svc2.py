"""Service pages v2: every service has its own theme, hero stage and section layouts."""
from html import escape as e
from urllib.parse import quote
from content import EMAIL, PHONES
from lean_sections import DETAIL
from svc_pages import SLUG, KEY, STEPTXT, STATS
from svc_extra import X, WHY, REVIEWS, INDUSTRIES

LABEL = {'Digital Marketing': 'Growth marketing', 'Web Development': 'Web engineering', 'Social Media Marketing': 'Social studio', 'Performance Marketing': 'Performance lab', 'App Development': 'App studio'}
HASH = ['a3f9c21', '7be40d8', 'c1d92f5', '5e8a0b3']

def sec(cls, eb, h2, body, lt=False):
    return f'<section class="sp-s {cls}{" sp-lt" if lt else ""}"><div class="sp-in"><div class="sp-h rv"><p class="sp-eb">{e(eb)}</p><h2>{e(h2)}</h2></div>{body}</div></section>'

def spans(s): return ''.join(f'<span>{e(t)}</span>' for t in s)


def _p(d, c='', st=''): return f'<path class="{c}" pathLength="1" d="{d}" {st}/>'
def bgart(n):
    if n == 'Digital Marketing':   # rising growth lines + soft grid
        ls = ''.join(_p(f'M-50 {900-i*40} C250 {820-i*60} 500 {780-i*70} 760 {600-i*55} S1200 {380-i*45} 1500 {120-i*25}', 'gl', f'style="--d:{i*1.3}s"') for i in range(6))
        return f'<svg viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice"><g class="bggrid">' + ''.join(f'<path d="M0 {y}H1440"/>' for y in range(150, 900, 150)) + f'</g>{ls}</svg>'
    if n == 'Web Development':     # circuit traces with data pulses
        ps = ['M0 120H260V300H520V180H900V360H1440', 'M0 520H180V680H620V560H1000V760H1440', 'M300 0V140H680V420H1100V240H1440', 'M0 820H400V740H760V880', 'M900 0V90H1200V300', 'M120 0V260H340V460H0']
        return '<svg viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice"><g class="base">' + ''.join(_p(p) for p in ps) + '</g>' + ''.join(_p(p, 'pulse', f'style="--d:{i*1.1}s"') for i, p in enumerate(ps)) + ''.join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x, y in ((260, 120), (520, 300), (900, 180), (180, 520), (620, 680), (1000, 560), (680, 140), (1100, 420))) + '</svg>'
    if n == 'Social Media Marketing':  # flowing waves
        ws = ''.join(_p(f'M-100 {200+i*130} C200 {80+i*130} 400 {320+i*130} 720 {200+i*130} S1240 {80+i*130} 1560 {220+i*130}', 'wave', f'style="--d:{i*-2.4}s"') for i in range(6))
        return f'<svg viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice">{ws}</svg>'
    if n == 'Performance Marketing':   # scrolling signal line + radar rings + horizontal gridlines
        z = 'M0 600 L60 560 L120 590 L180 470 L240 500 L300 380 L360 420 L420 300 L480 340 L540 220 L600 260 L660 140 L720 180'
        return ('<svg viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice"><g class="bggrid">' + ''.join(f'<path d="M0 {y}H1440"/>' for y in range(100, 900, 100)) + '</g>'
                '<g class="rad"><circle cx="1150" cy="300" r="90"/><circle cx="1150" cy="300" r="190"/><circle cx="1150" cy="300" r="300"/><path d="M1150 300 L1450 300" class="sweep"/></g>'
                f'<g class="sig"><g class="sg"><path d="{z}"/><path transform="translate(720 -540)" d="{z}"/><path transform="translate(1440 -1080)" d="{z}"/></g></g></svg>')
    el = ''.join(f'<ellipse class="orbl" cx="720" cy="450" rx="{rx}" ry="{ry}" style="--d:{i*-6}s;--r:{rot}deg"/>' for i, (rx, ry, rot) in enumerate(((620, 220, 20), (520, 300, -25), (700, 160, 60), (400, 400, 0))))
    return f'<svg viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice">{el}<circle class="dot d1" r="7"/><circle class="dot d2" r="5"/></svg>'

# ---------------------------------------------------------------- hero stages
def stage(n):
    if n == 'Digital Marketing':
        return ('<div class="sstage st-dm"><div class="srch"><i>⌕</i><b class="typ">best digital marketing company in dehradun</b></div>'
                '<ul class="res"><li class="r0"><s></s><s></s></li><li class="r1"><u>Synexis Technologies</u><small>Digital marketing, SEO and ads · Dehradun</small><p>Plans that join SEO, content, email and ads, with reports you can read.</p><em>Top result</em></li><li class="r2"><s></s><s></s></li></ul>'
                '<div class="gr"><svg viewBox="0 0 320 150" aria-hidden="true"><defs><linearGradient id="dmg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffb84d" stop-opacity=".5"/><stop offset="1" stop-color="#ffb84d" stop-opacity="0"/></linearGradient></defs>'
                '<path class="ar" d="M0 130 C40 120 60 100 100 96 S160 70 200 52 S270 26 320 10 V150 H0Z" fill="url(#dmg)"/><path class="ln" pathLength="1" d="M0 130 C40 120 60 100 100 96 S160 70 200 52 S270 26 320 10"/></svg>'
                '<div class="kp"><span><b data-n="248">0</b>%<i>more enquiries</i></span><span><b data-n="12">0</b><i>keywords on page one</i></span><span><b data-n="4">0</b>x<i>return on spend</i></span></div></div><small class="scap">Illustrative example of a monthly growth view</small></div>')
    if n == 'Web Development':
        code = ['&lt;section class="hero"&gt;', '  &lt;h1&gt;Your business, online.&lt;/h1&gt;', '  &lt;a class="cta" href="/contact"&gt;Get a quote&lt;/a&gt;', '&lt;/section&gt;', '', '/* mobile first, fast by default */', '@media (min-width: 768px) {', '  .hero { grid-template-columns: 1fr 1fr; }', '}']
        lines = ''.join(f'<span class="cdl" style="--i:{i}">{c or "&nbsp;"}</span>' for i, c in enumerate(code))
        rings = ''.join(f'<div class="rg"><svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15.9"/><circle class="vv" cx="18" cy="18" r="15.9" style="--p:{p}"/></svg><b data-n="{p}">0</b><i>{l}</i></div>' for p, l in ((98, 'Speed'), (100, 'Access'), (100, 'Practice'), (100, 'SEO')))
        return (f'<div class="sstage st-web"><div class="ed"><div class="tb"><i></i><i></i><i></i><span>index.html</span></div><pre>{lines}</pre></div>'
                '<div class="br"><div class="tb"><i></i><i></i><i></i><u>yourbusiness.com</u></div><div class="wpg"><b class="b1"></b><b class="b2"></b><b class="b3"></b><b class="b4"></b><b class="b5"></b></div></div>'
                f'<div class="lh">{rings}</div></div>')
    if n == 'Social Media Marketing':
        posts = ''.join(f'<div class="po q{i}"><span></span><b></b><b></b><em>♥ {c}</em></div>' for i, c in enumerate(('2.4k', '1.1k', '3.8k', '960')))
        story = ''.join(f'<i class="s{i}"></i>' for i in range(5))
        fl = ''.join(f'<span class="fl" style="--x:{x}%;--d:{d}s">{g}</span>' for x, d, g in ((12, 0, '❤'), (30, 1.2, '🔥'), (70, .6, '💬'), (86, 1.8, '👍'), (50, 2.4, '❤'), (20, 3, '✨')))
        return (f'<div class="sstage st-soc">{fl}<div class="phone"><div class="notch"></div><div class="story">{story}</div><div class="feed"><div class="trk">{posts}{posts}</div></div></div>'
                '<div class="pill pl1"><b data-n="12400">0</b> followers</div><div class="pill pl2">+38% reach this month</div></div>')
    if n == 'Performance Marketing':
        tiles = ''.join(f'<div class="kt"><i>{l}</i><b data-n="{v}">0</b><small>{s}</small></div>' for l, v, s in (('Leads', 312, '+18% vs last week'), ('Cost per lead', 142, 'down every week'), ('ROAS', 4, 'x on ad spend'), ('Conversion', 7, '% of clicks')))
        return ('<div class="sstage st-perf"><div class="kts">' + tiles + '</div><div class="cht"><svg viewBox="0 0 400 140" aria-hidden="true"><path class="ln" pathLength="1" d="M0 120 L40 100 L80 108 L120 78 L160 84 L200 56 L240 62 L280 34 L320 40 L360 16 L400 8"/><path class="ln l2" pathLength="1" d="M0 126 L40 122 L80 118 L120 112 L160 110 L200 100 L240 96 L280 90 L320 84 L360 80 L400 72"/></svg></div>'
                '<div class="fnl"><span style="--w:100%">Clicks</span><span style="--w:64%">Leads</span><span style="--w:34%">Sales</span></div><small class="scap">Sample dashboard, for illustration</small></div>')
    ph = lambda c, inner: f'<div class="pph {c}"><div class="pnt"></div>{inner}</div>'
    a = '<div class="pap"><b class="hd"></b><b></b><b></b><b></b><div class="prow"><i></i><i></i></div></div>'
    b = '<div class="pap"><b class="hd"></b><div class="pchart"><i style="--h:40%"></i><i style="--h:70%"></i><i style="--h:55%"></i><i style="--h:90%"></i><i style="--h:65%"></i></div><b></b><b></b></div>'
    c = '<div class="pap"><b class="hd"></b><div class="pmap"><em></em></div><b></b><div class="tg"><u></u></div></div>'
    return ('<div class="sstage st-app">' + ph('ph1', b) + ph('ph2', a) + ph('ph3', c) + '<div class="pnf pn1"><i>✓</i>Booking confirmed</div><div class="pnf pn2"><i>₹</i>Payment received</div><div class="pnf pn3"><i>🔔</i>Order on the way</div><div class="stores"><span>Android</span><span>iOS</span><span>Web</span></div></div>')

# ---------------------------------------------------------------- unique sections
def included(n, items):
    if n == 'Digital Marketing':
        orb = ''.join(f'<li style="--i:{i}"><span>{e(a)}</span></li>' for i, (a, b) in enumerate(items))
        lst = ''.join(f'<li class="rv"><b>{e(a)}</b><p>{e(b)}</p></li>' for a, b in items)
        return sec('dm-inc', 'Channels', 'Six channels, one plan', f'<div class="orbw"><div class="dm-orbit"><div class="dm-core">Your<br>brand</div><ul class="dm-orb">{orb}</ul></div><ul class="olist">{lst}</ul></div>')
    if n == 'Web Development':
        files = ['corporate.html', 'store.php', 'cms.config', 'design.fig', 'speed.js', 'support.md']
        cards = ''.join(f'<article class="cp rv tilt" style="--i:{i}"><div class="tb"><i></i><i></i><i></i><span>{files[i]}</span></div><div class="bd"><code>// 0{i+1}</code><h3>{e(a)}</h3><p>{e(b)}</p></div></article>' for i, (a, b) in enumerate(items))
        return sec('web-inc', 'Deliverables', 'What ships in every build', f'<div class="cps">{cards}</div>')
    if n == 'Social Media Marketing':
        cards = ''.join(f'<article class="pol rv" style="--i:{i};--rot:{(-3,2,-2,3,-1,2)[i]}deg"><span class="tape"></span><h3>{e(a)}</h3><p>{e(b)}</p><em>♥ {(12,48,27,63,35,90)[i]}</em></article>' for i, (a, b) in enumerate(items))
        return sec('soc-inc', 'What we post', 'Content your audience will save and share', f'<div class="pols">{cards}</div>', lt=True)
    if n == 'Performance Marketing':
        tiles = ''.join(f'<article class="kpi rv" style="--i:{i}"><i>0{i+1}</i><h3>{e(a)}</h3><p>{e(b)}</p><div class="kbar"><u style="--w:{(92,78,86,70,95,82)[i]}%"></u></div></article>' for i, (a, b) in enumerate(items))
        return sec('perf-inc', 'Campaign stack', 'Everything we put behind your budget', f'<div class="kpis">{tiles}</div>')
    cards = ''.join(f'<article class="fc rv" style="--i:{i}"><div class="no">0{i+1}</div><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i, (a, b) in enumerate(items))
    return sec('app-inc', 'Features', 'What we build into your app', f'<div class="fcs">{cards}</div><p class="hint">Swipe or scroll sideways →</p>', lt=True)

def why(n):
    if n == 'Digital Marketing':
        rows = ''.join(f'<li class="rv"><span>0{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(WHY))
        return sec('dm-why', 'Why Synexis', 'Why teams stay with us', f'<ol class="drows">{rows}</ol>')
    if n == 'Web Development':
        t = ''.join(f'<article class="bt rv tilt b{i}"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i, (a, b) in enumerate(WHY))
        return sec('web-why', 'Why Synexis', 'Built like engineers, run like partners', f'<div class="bento">{t}</div>')
    if n == 'Social Media Marketing':
        t = ''.join(f'<div class="sbub rv {"me" if i % 2 else ""}"><b>{e(a)}</b><p>{e(b)}</p></div>' for i, (a, b) in enumerate(WHY))
        return sec('soc-why', 'Why Synexis', 'What brands tell us they love', f'<div class="sbchat">{t}</div>')
    if n == 'Performance Marketing':
        rows = ''.join(f'<tr class="rv"><td>{e(a)}</td><td class="no">{("Reports after the month ends","Offshore, anonymous support","Vague scope and add-ons","Lock-in contracts","Slow replies","Disappears after launch")[i]}</td><td class="yes">{e(b)}</td></tr>' for i, (a, b) in enumerate(WHY))
        return sec('perf-why', 'Why Synexis', 'Typical agency vs Synexis', f'<div class="cmp"><table><thead><tr><th></th><th>Typical agency</th><th>Synexis</th></tr></thead><tbody>{rows}</tbody></table></div>')
    t = ''.join(f'<article class="ic rv" style="--i:{i}"><u>{"★◆●▲✦☗"[i]}</u><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i, (a, b) in enumerate(WHY))
    return sec('app-why', 'Why Synexis', 'Why founders pick us for their app', f'<div class="ics">{t}</div>', lt=True)

def tools(n, tl):
    if n == 'Digital Marketing':
        r1 = spans(tl) * 3; r2 = spans(tl[::-1]) * 3
        return sec('dm-tools', 'Platforms', 'Tools we run your growth on', f'<div class="mq"><div class="mr">{r1}</div><div class="mr rev">{r2}</div></div>')
    if n == 'Web Development':
        ls = ''.join(f'<span class="tln" style="--i:{i}"><b>✓</b> {e(t)}</span>' for i, t in enumerate(tl))
        return sec('web-tools', 'Stack', 'The stack we ship with', f'<div class="term"><div class="tb"><i></i><i></i><i></i><span>zsh · synexis</span></div><div class="tbd"><p class="cmd">$ synexis stack --list</p>{ls}<p class="cmd">$ <em></em></p></div></div>')
    if n == 'Social Media Marketing':
        b = ''.join(f'<span class="bl" style="--i:{i}">{e(t)}</span>' for i, t in enumerate(tl))
        return sec('soc-tools', 'Platforms', 'Where your audience lives', f'<div class="bls">{b}</div>')
    if n == 'Performance Marketing':
        r = ''.join(f'<span>{e(t)} <b>▲ {(2.1,4.8,1.6,3.3,5.2,2.7,3.9,1.2)[i % 8]}%</b></span>' for i, t in enumerate(tl))
        return sec('perf-tools', 'Tracking', 'Tools that measure every click', f'<div class="pf-tick"><div class="trk2">{r*3}</div></div>')
    t = ''.join(f'<span class="ti" style="--i:{i}"><u>{e(x[:2])}</u>{e(x)}</span>' for i, x in enumerate(tl))
    return sec('app-tools', 'Tech', 'Technology behind your app', f'<div class="tis">{t}</div>')

def process(n, steps):
    tx = STEPTXT[n]
    if n == 'Digital Marketing':
        s = ''.join(f'<li class="rv" style="--i:{i}"><div class="stp"><b>0{i+1}</b></div><h3>{e(st)}</h3><p>{e(tx[i])}</p></li>' for i, st in enumerate(steps))
        return sec('dm-proc', 'Process', 'Four steps that compound', f'<ol class="stair">{s}</ol>')
    if n == 'Web Development':
        s = ''.join(f'<li class="rv"><code>{HASH[i]}</code><div><b>{("feat: brief","feat: design","feat: build","release: launch")[i]}</b><h3>{e(st)}</h3><p>{e(tx[i])}</p></div></li>' for i, st in enumerate(steps))
        return sec('web-proc', 'Workflow', 'From first commit to launch', f'<ol class="git">{s}</ol>')
    if n == 'Social Media Marketing':
        s = ''.join(f'<li class="rv"><div class="sring"><div class="ri">0{i+1}</div></div><h3>{e(st)}</h3><p>{e(tx[i])}</p></li>' for i, st in enumerate(steps))
        return sec('soc-proc', 'Monthly rhythm', 'Our story, every month', f'<ol class="rings">{s}</ol>', lt=True)
    if n == 'Performance Marketing':
        s = ''.join(f'<li class="rv" style="--i:{i}"><b>W{i+1}</b><h3>{e(st)}</h3><p>{e(tx[i])}</p></li>' for i, st in enumerate(steps))
        return sec('perf-proc', 'Optimisation loop', 'Test, learn, scale, repeat', f'<ol class="loop"><span class="pulse"></span>{s}</ol><p class="rpt">↻ and then we run the loop again, every week</p>')
    s = ''.join(f'<li class="rv {"up" if i % 2 else ""}"><em>{("Week 1","Week 2-3","Week 4-8","Launch")[i]}</em><h3>{e(st)}</h3><p>{e(tx[i])}</p></li>' for i, st in enumerate(steps))
    return sec('app-proc', 'Roadmap', 'From idea to the app store', f'<ol class="road"><span class="rk">🚀</span>{s}</ol>', lt=True)

def plans(n, pl, enq):
    c = ''.join(f'<article class="pn rv tilt{" hot" if i == 1 else ""}"><em>{e(b)}</em><h3>{e(a)}</h3><ul>{"".join(f"<li>{e(f)}</li>" for f in fs)}</ul><a class="sp-btn{" solid" if i == 1 else ""}" href="{enq}">Get a quote</a></article>' for i, (a, b, fs) in enumerate(pl))
    return sec('plans', 'Plans', 'Choose how to start', f'<div class="pns">{c}</div>')

# ---------------------------------------------------------------- page
def page(r, n):
    lab, h, txt, pts, items, steps = DETAIL[n]
    k = KEY[n]; x = X[n]
    enq = f'{r}contact-us/?service={quote(n)}'
    chk = ''.join(f'<li>{e(p)}</li>' for p in pts)
    hero = (f'<section class="sp-hero"><div class="sp-in sp-hg"><div class="sp-copy"><p class="sp-eb rv">{e(lab)} · {e(LABEL[n])}</p><h1 class="rv">{e(h)}</h1><p class="sp-lead rv">{e(txt)}</p><ul class="sp-chk rv">{chk}</ul>'
            f'<div class="sp-act rv"><a class="sp-btn solid" href="#quote">Get a free quote</a><a class="sp-btn" href="{r}our-services/">All services</a></div></div>'
            f'<form class="sp-form rv" id="quote" data-svc="{e(n)}" data-mail="{EMAIL}" data-wa="{PHONES[0][0].lstrip("+")}"><h2>Get a free {e(n.lower())} quote</h2><p>Tell us about your project. We reply within one working day.</p>'
            f'<div class="two"><input name="name" placeholder="Your name" required autocomplete="name"><input name="phone" type="tel" placeholder="Phone" required autocomplete="tel"></div>'
            f'<input name="email" type="email" placeholder="Email (optional)" autocomplete="email"><textarea name="msg" rows="3" placeholder="What do you need?"></textarea>'
            f'<button class="sp-btn solid" type="submit">Send enquiry →</button><small>Opens your email app. Prefer chat? <a href="#" class="sp-wa">WhatsApp us</a></small></form></div></section>')
    st = f'<section class="sp-stage"><div class="sp-in">{stage(n)}</div></section>'
    stats = '<section class="sp-stats"><div class="sp-in">' + ''.join(f'<div class="rv"><b data-n="{e(a)}">{e(a)}</b><span>{e(b)}</span></div>' for a, b in STATS[n]) + '</div></section>'
    stats = stats.replace('data-n="', 'data-t="')  # text stats animate only through data-n numbers in stage
    visual = f'<section class="sp-s svc-visual"><div class="sp-in svc-visual-in"><div class="svc-visual-copy"><p class="sp-eb">In focus</p><h2>Designed around the work that matters.</h2><p>Every plan combines clear goals, practical creative work and measurable next steps—so your digital presence earns attention and turns it into action.</p></div><img src="{r}assets/img/services/{k}.webp" alt="{e(n)} service visual" loading="lazy" width="1200" height="660"></div></section>'
    fit = ''.join(f'<li>{e(t)}</li>' for t in x['fit'])
    ov = sec('ov', 'Overview', f'{n} that fits your business', f'<div class="ovg"><div>{"".join(f"<p class=rv>{e(t)}</p>" for t in x["ov"])}</div><aside class="side rv"><h3>Best for</h3><ul>{fit}</ul></aside></div>')
    ind = sec('ind', 'Industries', 'Who we work with', '<div class="schips">' + spans(INDUSTRIES) + '</div>')
    fl = x['faq']; hh = (len(fl) + 1) // 2
    col = lambda it: '<div class="fq-col">' + ''.join(f'<details class="fq rv"><summary><span>{e(q)}</span><i aria-hidden="true"></i></summary><div class="fq-a"><p>{e(a)}</p></div></details>' for q, a in it) + '</div>'
    faq = sec('faq', 'FAQ', 'Questions we hear most', f'<div class="fq-grid">{col(fl[:hh])}{col(fl[hh:])}</div>')
    others = ''.join(f'<a href="{r}service/{SLUG[m]}/">{e(m)} →</a>' for m in SLUG if m != n)
    cta = f'<section class="sp-cta"><div class="sp-in"><h2 class="rv">Ready to start with {e(n.lower())}?</h2><a class="sp-btn solid rv" href="#quote">Get a free quote →</a><nav class="more" aria-label="Other services">{others}</nav></div></section>'
    P = dict(ov=ov, inc=included(n, items), why=why(n), tools=tools(n, x['tools']), proc=process(n, steps), plans=plans(n, x['plans'], enq), ind=ind, faq=faq)
    order = {'Digital Marketing': 'ov inc why proc tools plans ind faq', 'Web Development': 'ov inc tools proc why plans ind faq',
             'Social Media Marketing': 'ov why inc proc tools plans ind faq', 'Performance Marketing': 'ov why inc proc tools plans ind faq',
             'App Development': 'ov inc proc why tools plans ind faq'}[n].split()
    body = visual + ''.join(P[o] for o in order)
    return f'<div class="sp" data-svc="{k}"><div class="sp-prog"></div><div class="sp-bg" aria-hidden="true">{bgart(n)}</div>{hero}{st}{stats}{body}{cta}</div>'
