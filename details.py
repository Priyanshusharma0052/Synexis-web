"""Pop-up content for every card, and the "Know about Synexis" panel.
Edit the text here, then run: python3 build.py
Written from the facts already on the site (content.py). Please check every line before going live.
Each card is found by its title (lower case). Fields:
  kind   small label above the title        lead  one or two sentences
  pts    list of (heading, text)            fit   "Good for ..." line (optional)
  svc    service to pre-select on the contact form (must match a name in SERVICES)
  img    image key in src/img/services (optional)
  page   (path, label) link to a fuller page (optional)"""
from content import VISION, MISSION, WHY

DETAILS = {}
WEB = ('service/web-development-services/', 'See web development in detail')
DM = ('service/digital-marketing-services/', 'See digital marketing in detail')

def D(title, kind, lead, pts, fit='', svc='', img='', page=None):
    DETAILS[title.lower()] = dict(title=title, kind=kind, lead=lead, pts=pts, fit=fit, svc=svc, img=img, page=page)

# ---- What we do (service cards) -------------------------------------------
D('Web Development', 'Service',
  'Responsive, secure websites built with modern technologies for performance, user experience and scale. We take a project from UI and UX design through frontend and backend development to support after launch.',
  [('Design first', 'UI and UX planning around your business and your visitors.'),
   ('Built to perform', 'Clean code, mobile-responsive pages, proper meta tags and page speed optimisation.'),
   ('Secure', 'SSL certificates and secure coding practices.'),
   ('Supported after launch', 'Regular updates, monitoring, security audits and uptime tracking, if you want them.')],
  'Business websites, redesigns, WordPress sites and custom web applications.', 'Web Development', 'web', WEB)
D('Digital Marketing', 'Service',
  'Data-driven, multi-channel campaigns that raise your online presence and your return on investment, shaped around your goals and budget.',
  [('Search visibility', 'SEO, including local SEO and Google Business Profile optimisation.'),
   ('Social and content', 'Campaigns and content for the platforms your audience uses.'),
   ('Paid campaigns', 'Google Ads with performance tracking.'),
   ('Reporting you can read', 'Regular reports on traffic, rankings, leads, conversions and ROI.')],
  'Startups, small businesses and established enterprises.', 'Digital Marketing', 'marketing', DM)
D('Social Media Marketing', 'Service',
  'Content and campaigns that build brand loyalty, engagement and conversions on the platforms your customers already use.',
  [('Content planning', 'A posting plan shaped around your brand and your audience.'),
   ('Creatives', 'Posts, graphics and campaign visuals designed to stand out.'),
   ('Engagement', 'Campaigns built to start conversations, not only to collect views.'),
   ('Reporting', 'Clear updates on what is working, so the plan can keep improving.')],
  'Brands that want a steady, consistent presence on social media.', 'Social Media Marketing', 'social', DM)
D('SEO Services', 'Service',
  'Custom search strategies to improve rankings and bring organic traffic from people who are already looking for what you offer.',
  [('Local SEO', 'Google Business Profile optimisation and stronger local visibility.'),
   ('On-page basics', 'Clean code, proper meta tags and speed optimisation.'),
   ('Content', 'Useful pages and articles that answer what customers search for.'),
   ('Tracking', 'Traffic and rankings reported regularly, so progress is visible.')],
  'Local businesses, and any website that depends on being found.', 'SEO Services', 'seo', DM)
D('Paid Marketing', 'Service',
  'Google Ads and pay-per-click campaigns planned around your goals, with tracking so you can see what each campaign returns.',
  [('Campaign planning', 'Audience, keywords and budget shaped around your goal.'),
   ('Ad creation', 'Ad copy and creatives made for the platform they run on.'),
   ('Conversion tracking', 'See which clicks turn into enquiries.'),
   ('Ongoing optimisation', 'Results reviewed and adjusted so spend goes where it works.')],
  'Businesses that want enquiries sooner than organic search alone can bring.', 'Paid Marketing', 'paid', DM)
D('Ecommerce Development', 'Service',
  'Online stores that are mobile friendly, easy to browse and ready to grow with your catalogue.',
  [('Product catalogue', 'Clear product pages and simple browsing.'),
   ('Cart and checkout', 'A short, easy checkout path.'),
   ('Mobile friendly', 'Layouts that adapt to phones, tablets and desktops.'),
   ('Ready to grow', 'A structure that can take more products and campaigns later.')],
  'Shops and makers who want to sell online. We work with platforms such as Shopify and WordPress.', 'Ecommerce Development', 'shop', WEB)
D('Graphic Designing', 'Service',
  'Branding, social media creatives, infographics and other visuals that make your business look consistent and professional.',
  [('Branding', 'Logos, colours and typography that fit your business.'),
   ('Social creatives', 'Visuals designed for posts and campaigns.'),
   ('Infographics', 'Complex information made easy to read.'),
   ('Marketing material', 'Graphics that match your website and campaigns.')],
  'New brands, and businesses refreshing how they look.', 'Graphic Designing', 'design')
D('Application Development', 'Service',
  'Mobile and web applications, from concept to launch, built around how your business works.',
  [('Concept and scope', 'Turning an idea into a clear plan.'),
   ('Design', 'App screens planned around the people who will use them.'),
   ('Development', 'Mobile and web builds with secure coding practices.'),
   ('Launch and support', 'Help getting live, and updates afterwards.')],
  'Businesses with a tool or workflow they want to put in people\'s hands.', 'Application Development', 'app', WEB)
D('Lead Generation', 'Service',
  'Digital tactics to attract and nurture potential customers, so more of your visitors turn into conversations.',
  [('Attract', 'Search, social and paid campaigns that bring in the right people.'),
   ('Capture', 'Enquiry forms and clear calls to action on your site.'),
   ('Nurture', 'Follow-up content that keeps your business in mind.'),
   ('Measure', 'Tracking that shows where your enquiries come from.')],
  'Businesses that grow through enquiries and quotes.', 'Lead Generation', 'leads', DM)

# ---- From idea to growth (journey steps) ----------------------------------
D('Understand', 'How a project moves',
  'Every project starts with a conversation about your business, your customers and what you want the website or campaign to achieve.',
  [('What we do', 'Ask about your business, your audience and your goals.'),
   ('What helps from you', 'Examples you like, your current marketing, and who you most want to reach.'),
   ('What you get', 'A clear, shared understanding of the goal before design or build begins.')])
D('Review', 'How a project moves',
  'If you already have a website, we look at what works and what needs improvement before changing anything.',
  [('What we look at', 'Layout, mobile experience, speed, search basics and how easy it is to contact you.'),
   ('What helps from you', 'A link to your current site, and any analytics you already have.'),
   ('What you get', 'A clear picture of what to keep, what to fix and what to rebuild.')], svc='Web Development')
D('Design', 'How a project moves',
  'UI and UX design for a modern layout that works on every device.',
  [('What we do', 'Shape the layout and the visitor journey around your business.'),
   ('What helps from you', 'Your logo, colours and content, and feedback on the direction.'),
   ('What you get', 'A design you can react to before development begins.')], svc='Web Development')
D('Develop', 'How a project moves',
  'Frontend and backend development, with page speed and search basics built in from the start.',
  [('What we do', 'Clean code, mobile-responsive pages, proper meta tags and speed optimisation.'),
   ('Security', 'SSL certificates and secure coding practices.'),
   ('What you get', 'A working website whose pages adapt to phones, tablets and desktops.')], svc='Web Development')
D('Support', 'How a project moves',
  'Updates, monitoring and maintenance, if you want us to look after the site.',
  [('What can be included', 'Regular updates, ongoing monitoring, security audits and uptime tracking.'),
   ('Your choice', 'Look after the site yourself, or have us do it.'),
   ('Hosting', 'Ask us about hosting plans.')], svc='Web Development')
D('Grow', 'How a project moves',
  'SEO, social media and paid campaigns with regular reporting, to bring more of the right people to your business.',
  [('Search', 'SEO, including local SEO and Google Business Profile.'),
   ('Social and paid', 'Social media marketing and Google Ads.'),
   ('Reporting', 'Traffic, rankings, leads, conversions and ROI, reported regularly.')], svc='Digital Marketing', page=DM)

# ---- What you get (bento) --------------------------------------------------
D('You own your website', 'What you get',
  'Its content, design and code are your property once delivered.',
  [('What this means', 'The finished website belongs to you.'),
   ('Why it matters', 'You can host, update or move it as your business needs.'),
   ('Good to know', 'Ask us about the details for your project when we talk.')], svc='Web Development')
D('Mobile friendly', 'What you get',
  'Layouts that adapt to phones, tablets and desktops.',
  [('Why it matters', 'A lot of visitors will find you on a phone first.'),
   ('How we do it', 'Responsive layouts, planned for small screens from the start.'),
   ('What it covers', 'Readable text, easy taps and short paths to contact you.')], svc='Web Development')
D('Search ready', 'What you get',
  'Clean code, proper meta tags and speed optimisation, so search engines can understand your pages.',
  [('Clean code', 'Pages built so search engines can read them properly.'),
   ('Meta tags', 'Titles and descriptions set for each page.'),
   ('Speed', 'Optimised so pages load quickly.')], svc='SEO Services', page=DM)
D('Secure', 'What you get',
  'SSL certificates and secure coding practices.',
  [('SSL', 'A secure https address for your website.'),
   ('Secure coding', 'Security considered from the first line of code.'),
   ('After launch', 'Security audits and monitoring are available as part of support.')], svc='Web Development')
D('Clear reporting', 'What you get',
  'Traffic, rankings, leads, conversions and ROI for your marketing work.',
  [('What you see', 'Regular reports on traffic, rankings, leads, conversions and ROI.'),
   ('Why it matters', 'You can see what the work is doing for your business.'),
   ('Transparent', 'Clear processes and honest updates throughout.')], svc='Digital Marketing', page=DM)
D('Hosting available', 'What you get',
  'Ask us about hosting plans.',
  [('What this means', 'We can talk through hosting options for your website.'),
   ('Why it matters', 'Hosting affects speed, security and uptime.'),
   ('Next step', 'Tell us about your site and we will discuss what suits it.')], svc='Web Development')
D('Maintenance option', 'What you get',
  'Look after the website yourself, or have us do it.',
  [('On your own', 'Choose a build your own team can update.'),
   ('With us', 'Regular updates, monitoring, security audits and uptime tracking.'),
   ('Flexible', 'You can start one way and change later.')], svc='Web Development')

# ---- Why Synexis (stacked cards; same on the About page) ------------------
D('Customised strategies', 'Why Synexis',
  'No one-size-fits-all. Every solution is tailored to your business goals.',
  [('Starts with you', 'We learn your business before we suggest a plan.'),
   ('Shaped to your budget', 'Packages built around your goals and your budget.'),
   ('Changes as you grow', 'Plans can adapt as your business does.')])
D('A results-driven approach', 'Why Synexis',
  'We focus on measurable outcomes: leads and sales that grow your business.',
  [('Clear goals', 'Agreed at the start, so progress can be judged.'),
   ('Tracked', 'Leads, conversions and ROI reported regularly.'),
   ('Reviewed', 'Results checked so the plan keeps improving.')], svc='Digital Marketing', page=DM)
D('Transparent communication', 'Why Synexis',
  'Clear, regular updates and honest insights throughout the project.',
  [('Regular updates', 'You stay informed as the work moves forward.'),
   ('Honest insights', 'Plain explanations of what is working and what is not.'),
   ('Easy to reach', 'Call, email or visit us at Doon IT Park, Dehradun.')])
D('Cutting-edge tools', 'Why Synexis',
  'Current technologies and platforms to give your business a competitive edge.',
  [('Platforms', 'Including WordPress, Shopify, Google Ads, Meta and Ahrefs.'),
   ('Design', 'Photoshop for graphics and creatives.'),
   ('Code', 'HTML and Python for custom work.')])

# ---- About page: vision, mission, strengths --------------------------------
D('Our vision', 'Where we are headed', VISION,
  [('In practice', 'Honest advice, clear communication and work that helps your business grow online.')])
D('Our mission', 'Where we are headed', MISSION,
  [('In practice', 'Solutions planned around measurable growth and long-term value.')])
D('Measurable results', 'Our strengths', 'Work tracked against outcomes you can see.',
  [('What we track', 'Traffic, rankings, leads, conversions and ROI.'), ('Why it matters', 'You can judge the work by what it delivers.')], svc='Digital Marketing', page=DM)
D('Creative strategy', 'Our strengths', 'Fresh ideas that help your brand stand out.',
  [('Where it shows', 'Campaign ideas, creatives and website concepts.'), ('Why it matters', 'People notice and remember brands that look and sound distinct.')])
D('Data-driven decisions', 'Our strengths', 'Choices guided by performance data.',
  [('How', 'We look at how campaigns and pages perform before deciding what to change.'), ('Why it matters', 'Spend and effort go to what works.')], svc='Digital Marketing', page=DM)
D('Fast execution', 'Our strengths', 'Plans turned into live work without needless delay.',
  [('How', 'A clear plan and regular check-ins keep projects moving.'), ('Why it matters', 'Your website or campaign starts working for you sooner.')])
D('Expert team', 'Our strengths', 'People focused on web and digital marketing.',
  [('Web', 'Design and development, from UI and UX to launch.'), ('Marketing', 'SEO, social media, paid campaigns and reporting.')])
D('Ongoing support', 'Our strengths', 'Help that continues after delivery.',
  [('After launch', 'Updates, monitoring, security audits and uptime tracking.'), ('Your choice', 'Use it when you need it.')], svc='Web Development')
D('Market insight', 'Our strengths', 'Attention to what is changing in your market.',
  [('What we watch', 'How customers search, what competitors do and where attention is moving.'), ('Why it matters', 'Plans stay relevant instead of going stale.')])
D('Scalable campaigns', 'Our strengths', 'Campaigns that can grow with your business.',
  [('Start small', 'Begin with the channels that suit your budget.'), ('Grow when ready', 'Add search, social, paid and content over time.')], svc='Digital Marketing', page=DM)

# ---- Web development page --------------------------------------------------
D('Business websites', 'What we build', 'A clear, fast home for your company online.',
  [('What it includes', 'Service pages, an about page, contact details and enquiry options.'), ('Built for', 'Phones first, with sensible page speed and search basics.')], 'Companies that need a professional website.', 'Web Development', 'web')
D('WordPress development', 'What we build', 'Sites your team can update.',
  [('Why WordPress', 'A familiar editor, so your team can change text and images themselves.'), ('What we do', 'Design, build and set up the site, with support if you want it.')], 'Teams that want to manage their own content.', 'Web Development', 'web')
D('Custom web applications', 'What we build', 'Tools built around how your business works.',
  [('What it can be', 'Dashboards, booking tools, internal systems or customer portals.'), ('How we work', 'Scope first, then design, build and launch.')], 'Businesses with a process that off-the-shelf software does not fit.', 'Application Development', 'app')
D('UI and UX design', 'What we build', 'Interfaces planned around the people using them.',
  [('UI', 'Layout, colour and type that look modern and clear.'), ('UX', 'Journeys that make it easy to find things and get in touch.'), ('How we work', 'We shape the layout and user journey around your business and your visitors.')], '', 'Web Development', 'design')
D('Maintenance and support', 'What we build', 'Updates and monitoring after launch.',
  [('Included', 'Regular updates, monitoring, security audits and uptime tracking.'), ('Your choice', 'Look after it yourself or have us do it.')], '', 'Web Development')
D('Frontend and backend development', 'What goes into it', 'Clean code and mobile-responsive pages, with proper meta tags and page speed optimisation.',
  [('Frontend', 'What visitors see and use, built to work on phones, tablets and desktops.'), ('Backend', 'The logic and data behind the site, built securely.')], svc='Web Development')
D('Security', 'What goes into it', 'SSL certificates and secure coding practices.',
  [('SSL', 'A secure https address.'), ('Secure coding', 'Careful handling of forms, data and access.')], svc='Web Development')
D('Support after launch', 'What goes into it', 'Regular updates, ongoing monitoring, security audits and uptime tracking.',
  [('Updates', 'Keeping software and content current.'), ('Monitoring', 'Watching uptime and security after you go live.')], svc='Web Development')

# ---- Digital marketing page ------------------------------------------------
D('Search engine optimisation', 'What is included', 'Including local SEO and Google Business Profile optimisation.',
  [('Local SEO', 'Help local customers find you.'), ('Google Business Profile', 'A complete, accurate profile for search and maps.')], '', 'SEO Services', 'seo', DM)
D('Google Ads (PPC)', 'What is included', 'Paid search campaigns with performance tracking.',
  [('Campaigns', 'Planned around your goal and budget.'), ('Tracking', 'See which ads bring enquiries.')], '', 'Paid Marketing', 'paid', DM)
D('Content marketing', 'What is included', 'Useful content that attracts and informs customers.',
  [('What it is', 'Articles, pages and posts that answer customer questions.'), ('Why it matters', 'It supports search visibility and builds trust.')], '', 'Digital Marketing', 'marketing', DM)
D('Conversion optimisation', 'What is included', 'Website performance and conversion rate improvements.',
  [('What we look at', 'Page speed, layout, calls to action and forms.'), ('Why it matters', 'More of your visitors become enquiries.')], '', 'Digital Marketing', 'leads', DM)
D('Analytics and reporting', 'What is included', 'Regular reports on traffic, rankings, leads, conversions and ROI.',
  [('What you see', 'What is working, and what is not.'), ('How often', 'Regular reports, with clear explanations.')], '', 'Digital Marketing', 'marketing', DM)

# ---- "Know about Synexis" panel -------------------------------------------
ABOUT = dict(
    kind='About us',
    title='Synexis Technologies',
    lead='We are a digital marketing and web development agency based in Dehradun, serving startups, local businesses and enterprises across Uttarakhand and India. We provide expert, cost-effective web development and digital marketing built to improve business performance, with a real commitment to customer service.',
    facts=[('Based in', 'Doon IT Park, Dehradun'), ('Serving', 'Uttarakhand and India'), ('Work for', 'Startups, local businesses and enterprises')],
    vision=VISION, mission=MISSION,
    why=[(a, b) for a, b in WHY],
)

# ---- helper used by build.py and home_sections.py --------------------------
from html import escape as _e
MISSING = set()
def dc(title, role=True):
    """HTML attributes that make a card open its pop-up."""
    k = title.lower()
    if k not in DETAILS:
        MISSING.add(title); return ''
    extra = ' role="button" tabindex="0" aria-haspopup="dialog"' if role else ' aria-haspopup="dialog"'
    return f' data-card="{_e(k)}"{extra}'


# ---- Extra detail for the service pop-ups ("Know more") ----------------------
# Shown below the short points: what you get, how we work, tools, timing, common questions.
# Answers reuse the FAQ on the site (content.py), so check any new line before going live.
from content import FAQ as _FAQ, TOOLS as _TOOLS
_f = lambda i: _FAQ[i]
_WEBT = 'A standard business website typically takes 2 to 4 weeks. Custom applications and ecommerce platforms can take 6 to 12 weeks or more.'
_SEOT = 'SEO typically takes 3 to 6 months to show results. Paid advertising and social media can produce faster returns.'

def M(title, get, steps, tools, faq, time=''):
    DETAILS[title.lower()]['more'] = dict(get=get, steps=steps, tools=tools, faq=[list(x) for x in faq], time=time)

M('Web Development',
  ['A responsive website designed around your visitors', 'Clean code, proper meta tags and page speed optimisation', 'SSL certificate and secure coding practices', 'The finished website, including its content, design and code, is yours', 'Optional maintenance, hosting and support after launch'],
  [('Understand', 'We learn about your business, your customers and your goals, and review your current site if you have one.'), ('Design', 'UI and UX layouts planned for phones first, shown to you before any development starts.'), ('Develop', 'Frontend and backend development, with speed, search basics and security built in.'), ('Launch and support', 'Go live, then updates, monitoring, security audits and uptime tracking if you want them.')],
  ['HTML', 'WordPress', 'Shopify', 'Python', 'Photoshop'], [_f(2), _f(1), _f(9), _f(8)], _WEBT)
M('Digital Marketing',
  ['One plan that connects search, social, paid and content to your goal', 'Local SEO, including Google Business Profile optimisation', 'Google Ads with performance tracking', 'Regular reports on traffic, rankings, leads, conversions and ROI', 'Packages customised to your business and budget'],
  [('Audit', 'We look at your website, your search presence and your competitors.'), ('Plan', 'Channels, budget and targets agreed with you before spending starts.'), ('Run', 'Campaigns, content and optimisation, week by week.'), ('Report', 'Plain-language reports on what is working and what happens next.')],
  ['Google Ads', 'Meta', 'Ahrefs', 'Photoshop'], [_f(0), _f(3), _f(4), _f(7)], _SEOT)
M('Social Media Marketing',
  ['A posting plan shaped around your brand and your audience', 'Posts, graphics and campaign visuals designed to stand out', 'Campaigns built to start conversations, not only to collect views', 'Paid social to reach new audiences', 'Reports on reach, engagement and website traffic'],
  [('Strategy', 'We pick the platforms and themes that fit your audience and your offers.'), ('Create', 'Posts, graphics and campaign visuals made to match your brand.'), ('Post', 'Content goes out on a steady plan, with campaigns when you have something to promote.'), ('Review', 'We check what worked and adjust the plan.')],
  ['Meta', 'Photoshop'], [_f(6), _f(3), _f(7)], 'Social media can produce faster returns than SEO.')
M('SEO Services',
  ['Keyword and competitor research', 'On-page work: meta tags, content structure and page speed', 'Local SEO and Google Business Profile optimisation', 'Content that answers what customers search for', 'Ranking and traffic reports'],
  [('Research', 'Keywords, competitors and what is holding your site back.'), ('Fix', 'On-page and technical improvements, in order of impact.'), ('Publish', 'Useful pages and articles that answer real searches.'), ('Track', 'Traffic and rankings reported regularly, so progress is visible.')],
  ['Ahrefs', 'WordPress', 'HTML'], [_f(5), _f(3), _f(4)], _SEOT)
M('Paid Marketing',
  ['Campaign planning around your goal and budget', 'Ad copy and creatives made for the platform they run on', 'Conversion tracking, so you see which clicks become enquiries', 'Ongoing optimisation of keywords, audiences and spend', 'Reports on clicks, leads and ROI'],
  [('Goal', 'We agree the goal, the audience and the budget.'), ('Launch', 'Campaigns go live with conversion tracking in place.'), ('Optimise', 'Results are reviewed and spend moves to what works.'), ('Report', 'Clear numbers on what each campaign returned.')],
  ['Google Ads', 'Meta'], [_f(3), _f(4), _f(7)], 'Paid advertising can produce faster returns than SEO.')
M('Ecommerce Development',
  ['A mobile-friendly storefront with clear product pages', 'Cart and checkout built to be short and easy', 'Stores on platforms such as Shopify and WordPress', 'Search-friendly product pages', 'Secure setup with SSL'],
  [('Plan', 'Your catalogue, categories and how customers will browse.'), ('Design', 'Store layouts planned for phones first.'), ('Build', 'Product pages, cart and checkout, connected and tested.'), ('Launch and support', 'Go live, then updates and help as your catalogue grows.')],
  ['Shopify', 'WordPress', 'HTML'], [_f(2), _f(9), _f(8)], 'Ecommerce platforms can take 6 to 12 weeks or more.')
M('Graphic Designing',
  ['Branding visuals that carry a consistent look', 'Social media creatives', 'Infographics and presentation visuals', 'Marketing material that matches your website', 'Files delivered ready to use'],
  [('Brief', 'We learn about your brand, your audience and where the designs will be used.'), ('Concepts', 'First ideas shown to you early.'), ('Refine', 'We adjust the design with your feedback.'), ('Deliver', 'Final files, ready to use.')],
  ['Photoshop'], [('Can you design for my social media?', 'Yes. Social media creatives are part of our graphic design work, and we can match them to your campaigns.'), _f(7)])
M('Application Development',
  ['Planning of your idea and requirements', 'UI and UX design for screens people find easy to use', 'Development for mobile and web', 'Testing before launch', 'Support and updates afterwards'],
  [('Scope', 'We agree what the app must do and who will use it.'), ('Design', 'Screens and user journeys, shared with you before building.'), ('Build', 'Development for mobile and web, tested along the way.'), ('Support', 'Launch, then updates and fixes.')],
  ['Python', 'HTML'], [('Do you build for mobile and web?', 'Yes. We build mobile and web applications, from first concept and design through launch and ongoing support.'), _f(2), _f(7)], 'Custom applications can take 6 to 12 weeks or more.')
M('Lead Generation',
  ['Landing pages and enquiry forms built to convert', 'Search, social and paid campaigns aimed at your audience', 'Follow-up ideas to nurture interest', 'Tracking of where enquiries come from', 'Reports on leads and conversions'],
  [('Target', 'Who you want to reach and what they need.'), ('Attract', 'Search, social and paid campaigns that bring the right people.'), ('Capture', 'Pages and forms that make getting in touch easy.'), ('Follow up', 'Tracking and reports show which sources bring enquiries.')],
  ['Google Ads', 'Meta', 'Ahrefs'], [_f(4), _f(7)])
assert all(set(d['more']['tools']) <= set(_TOOLS) for d in DETAILS.values() if 'more' in d)
