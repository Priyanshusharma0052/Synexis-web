"""Pop-up content for every card on the site. Edit, then run: python3 build.py

Each entry:  key: (lead paragraph, [what is included], good for, typical timing or '', service for the enquiry form)
Titles and short descriptions come from content.py, so only the extra text lives here.
Keys:  svc-*  What we do      why-*  Why Synexis     str-*  Our strengths    bento-*  What you get
       webo-* Web development  dmo-*  Digital marketing   jr-*  From idea to growth   ws-*  Web steps   vm-*  Vision and mission
"""
WEBSITE_TIME = "A standard business website typically takes 2 to 4 weeks. Custom applications and ecommerce platforms can take 6 to 12 weeks or more."
SEO_TIME = "SEO typically takes 3 to 6 months to show results. Paid advertising and social media can produce faster returns."

D = {
# ---------------- What we do ----------------
'svc-web': ("Your website is often the first thing a customer sees. We design and build responsive, secure websites that load quickly, read well on any screen and are easy to use.",
  ["UI and UX design planned around your visitors", "Frontend and backend development with mobile-responsive pages", "Proper meta tags and page speed optimisation", "SSL certificates and secure coding practices", "Support after launch: updates, monitoring, security audits and uptime tracking"],
  "Business websites, redesigns of an existing site and custom web applications.", WEBSITE_TIME, "Web Development"),
'svc-marketing': ("Digital marketing works best when search, social, ads and content pull in the same direction. We plan multi-channel campaigns around your goals and budget, then report on what they deliver.",
  ["Search engine optimisation, including local SEO", "Social media marketing and content", "Google Ads (PPC) with performance tracking", "Content marketing and conversion optimisation", "Regular reports on traffic, rankings, leads, conversions and ROI"],
  "Startups, small businesses and established enterprises.", SEO_TIME, "Digital Marketing"),
'svc-social': ("Social media is where many customers first meet a brand. We create content and campaigns for the platforms your audience actually uses, so your brand builds trust and gets noticed.",
  ["Content planning and posting for the right platforms", "Campaigns that build engagement and brand loyalty", "Creatives designed to match your brand", "Paid social to reach new audiences", "Reports on reach, engagement and website traffic"],
  "Startups and local businesses that want to reach the right audience without a large spend.", "Social media and paid advertising can produce faster returns than SEO.", "Social Media Marketing"),
'svc-seo': ("SEO helps people find you when they search for what you offer. We build a custom search strategy, fix what holds your site back and track the results.",
  ["Keyword and competitor research", "On-page work: meta tags, content structure and page speed", "Local SEO and Google Business Profile optimisation", "Content that answers what customers search for", "Ranking and traffic reports"],
  "Any business that wants steady, organic traffic from search.", SEO_TIME, "SEO Services"),
'svc-paid': ("Paid campaigns put your business in front of people who are searching for, or likely to want, what you sell. We plan Google Ads and pay-per-click campaigns around your goals and track what each click returns.",
  ["Campaign planning around your goals and budget", "Ad copy and landing page guidance", "Conversion tracking, so you see which ads bring enquiries", "Ongoing optimisation of keywords, audiences and spend", "Clear reports on clicks, leads and ROI"],
  "Businesses that want enquiries sooner than organic search alone can deliver.", "Paid advertising can produce faster returns than SEO.", "Paid Marketing"),
'svc-shop': ("A good online store is easy to browse, simple to buy from and works well on a phone. We build ecommerce sites that are ready to grow with your catalogue.",
  ["Mobile-friendly storefront and product pages", "Cart and checkout flow", "Stores on platforms such as Shopify and WordPress", "Search-friendly product pages", "Secure setup with SSL"],
  "Shops moving online and existing sellers who want a better store.", WEBSITE_TIME, "Ecommerce Development"),
'svc-design': ("Consistent visuals make a business look established. We design branding, social media creatives, infographics and other visuals that carry your message clearly.",
  ["Branding: colours, type and visual style", "Social media creatives", "Infographics and presentation visuals", "Marketing material that matches your website", "Files delivered ready to use"],
  "New brands, refreshes and businesses that post regularly on social media.", "", "Graphic Designing"),
'svc-app': ("From first idea to launch, we build mobile and web applications around how your business works.",
  ["Planning your idea and requirements", "UI and UX design for screens people find easy to use", "Development for mobile and web", "Testing before launch", "Support and updates afterwards"],
  "Businesses with a process, product or service that needs its own tool.", WEBSITE_TIME, "Application Development"),
'svc-leads': ("More visitors only help if some of them get in touch. We use digital tactics to attract the right people and nurture them until they are ready to talk to you.",
  ["Landing pages and enquiry forms built to convert", "Search, social and paid campaigns aimed at your audience", "Follow-up ideas to nurture interest", "Tracking of where enquiries come from", "Reports on leads and conversions"],
  "Service businesses and B2B companies that live on enquiries.", "", "Lead Generation"),

# ---------------- Why Synexis ----------------
'why-0': ("We start from your goals, not a template. Two businesses rarely need the same plan, so we shape the services, channels and budget around yours.",
  ["A look at your business, customers and current website", "Channels chosen to fit your goals", "Packages customised to your budget"], "", "", "Digital Marketing"),
'why-1': ("We focus on outcomes you can see: enquiries, leads and sales, rather than activity for its own sake.",
  ["Goals agreed at the start", "Tracking set up so results can be measured", "Reports on traffic, rankings, leads, conversions and ROI"], "", "", "Digital Marketing"),
'why-2': ("You should always know what is being done and why. We keep communication clear and honest from the first call to the last report.",
  ["Clear, regular updates", "Honest insight into what is working and what is not", "Transparent processes, tracking and reports"], "", "", "Digital Marketing"),
'why-3': ("We use current technologies and platforms so your business can compete with bigger names.",
  ["WordPress, Shopify, Google Ads and Meta platforms", "Photoshop for design and Ahrefs for search research", "HTML and Python for custom work"], "", "", "Web Development"),

# ---------------- Our strengths ----------------
'str-0': ("We tie the work to outcomes you can check, so you can see what your investment is doing.", ["Goals set before work starts", "Tracking for traffic, leads and conversions", "Regular reports"], "", "", "Digital Marketing"),
'str-1': ("Good marketing needs ideas that make a brand look different from the next one.", ["Fresh campaign concepts", "Design and content that fit your brand", "Ideas tested against what your audience responds to"], "", "", "Social Media Marketing"),
'str-2': ("Decisions about your campaigns and website are guided by performance data, not guesswork.", ["Analytics review", "Keyword and audience data", "Changes made from what the numbers show"], "", "", "Digital Marketing"),
'str-3': ("Plans only help once they are live. We move from planning to launch without needless delay.", ["Clear timelines agreed up front", "A defined process from design to launch", "Quick answers when you need changes"], "", "", "Web Development"),
'str-4': ("Our team focuses on web development and digital marketing, so you work with people who do this every day.", ["Designers and developers", "Marketing and SEO specialists", "One team for site and campaigns"], "", "", "Web Development"),
'str-5': ("Launch is a milestone, not the end. We stay available to help after delivery.", ["Updates and monitoring", "Security audits and uptime tracking", "Help when your needs change"], "", "", "Web Development"),
'str-6': ("Markets move. We pay attention to what is changing in yours and adjust the plan to match.", ["Competitor and search trends", "Platform and algorithm updates", "Advice on where to put your effort next"], "", "", "Digital Marketing"),
'str-7': ("Start with what you need now. Campaigns are built so they can grow with your business.", ["Start small and add channels later", "Budgets that can be scaled", "Reporting that keeps pace as you grow"], "", "", "Digital Marketing"),

# ---------------- What you get ----------------
'bento-0': ("Once your website is delivered it belongs to you, including its content, design and code. You can maintain it yourself or choose our maintenance service.", ["Content, design and code are yours", "Choose to maintain it yourself", "Or let us look after it"], "", "", "Web Development"),
'bento-1': ("More visitors browse on phones than ever, so every layout we build adapts to phones, tablets and desktops.", ["Responsive layouts for every screen size", "Easy-to-tap buttons and readable text", "Tested on common devices"], "", "", "Web Development"),
'bento-2': ("A site that cannot be found cannot win business. We build search basics in from the start.", ["Clean code", "Proper meta tags", "Page speed optimisation"], "", "", "SEO Services"),
'bento-3': ("Visitors need to trust your site. We use SSL certificates and secure coding practices on what we build.", ["SSL certificate for a secure https address", "Secure coding practices", "Security audits as part of ongoing support"], "", "", "Web Development"),
'bento-4': ("For marketing work you get regular reports that show how it is performing.", ["Traffic and keyword rankings", "Leads and conversions", "ROI"], "", "", "Digital Marketing"),
'bento-5': ("Yes, we provide web hosting that keeps your site fast, secure and reliably available. Contact us about plans.", ["Fast, secure hosting", "Reliable availability", "Plans to suit your site"], "", "", "Web Development"),
'bento-6': ("Look after the site yourself or have us do it. Both are fine.", ["Regular updates", "Ongoing monitoring", "Security audits and uptime tracking"], "", "", "Web Development"),

# ---------------- Web development ----------------
'webo-0': ("A clear, fast home for your company online, designed to explain what you do and make it easy to get in touch.", ["Service and about pages", "Contact and enquiry forms", "Mobile-friendly design"], "Local businesses and growing companies.", WEBSITE_TIME, "Web Development"),
'webo-1': ("Stores built to sell on every screen, with easy browsing and a simple checkout.", ["Product catalogue and search", "Cart and checkout", "Secure setup"], "Shops moving online.", WEBSITE_TIME, "Ecommerce Development"),
'webo-2': ("Sites your team can update without needing a developer for every change.", ["Easy-to-edit pages", "Theme and layout set up for your brand", "Training and support on request"], "Teams that publish often.", WEBSITE_TIME, "Web Development"),
'webo-3': ("Tools built around how your business works, when an off-the-shelf website is not enough.", ["Planning your requirements", "Frontend and backend development", "Testing and launch"], "Businesses with a custom process or product.", WEBSITE_TIME, "Application Development"),
'webo-4': ("Interfaces planned around the people using them, so visitors find what they need quickly.", ["Layouts and user journeys", "Visual design that fits your brand", "Designs that work on phones first"], "New sites and redesigns.", "", "Web Development"),
'webo-5': ("Updates and monitoring after launch, so the site stays secure and available.", ["Regular updates", "Ongoing monitoring", "Security audits and uptime tracking"], "Anyone who prefers not to maintain the site alone.", "", "Web Development"),

# ---------------- Digital marketing ----------------
'dmo-0': ("Search engine optimisation helps customers find you when they search, including people nearby.", ["Local SEO", "Google Business Profile optimisation", "On-page and content improvements"], "Businesses that depend on local customers or search traffic.", SEO_TIME, "SEO Services"),
'dmo-1': ("Content and campaigns for the platforms your audience uses.", ["Content planning and posting", "Campaigns for engagement and loyalty", "Reports on reach and traffic"], "Brands that want awareness and community.", "", "Social Media Marketing"),
'dmo-2': ("Paid search campaigns that put you in front of people already looking, with tracking so you see the return.", ["Campaign setup and management", "Conversion tracking", "Performance reports"], "Businesses that want enquiries sooner.", "Paid advertising can produce faster returns than SEO.", "Paid Marketing"),
'dmo-3': ("Useful content that attracts and informs customers before they ever call.", ["Articles and guides", "Content that supports SEO", "Posts to share on social media"], "Businesses that want to be seen as helpful experts.", "", "Digital Marketing"),
'dmo-4': ("Website performance and conversion rate improvements, so more visitors become enquiries.", ["Review of your pages and forms", "Speed and layout improvements", "Tracking of what visitors do"], "Sites that get visits but few enquiries.", "", "Digital Marketing"),
'dmo-5': ("Regular reports on traffic, rankings, leads, conversions and ROI, explained in plain language.", ["Traffic and ranking reports", "Lead and conversion tracking", "ROI summaries"], "Anyone who wants to see what their marketing is doing.", "", "Digital Marketing"),

# ---------------- From idea to growth ----------------
'jr-0': ("Every project starts with a conversation. We learn what you sell, who buys it and what you want to achieve.", ["Questions about your business and customers", "Your goals and budget", "A plan for what comes next"], "", "", "Digital Marketing"),
'jr-1': ("For existing websites we look at what is working and what needs improvement before changing anything.", ["Review of design, content and speed", "Look at search visibility and navigation", "A list of improvements worth making"], "", "", "Web Development"),
'jr-2': ("UI and UX design for a modern layout that works on every device.", ["Layouts and user journeys", "Visual design that fits your brand", "Your feedback before development begins"], "", "", "Web Development"),
'jr-3': ("Frontend and backend development, with page speed and search basics built in from the start.", ["Clean, mobile-responsive code", "Meta tags and speed optimisation", "SSL and secure coding"], "", WEBSITE_TIME, "Web Development"),
'jr-4': ("Updates, monitoring and maintenance if you want us to look after the site.", ["Regular updates", "Security audits and uptime tracking", "Help when you need changes"], "", "", "Web Development"),
'jr-5': ("Once the site is live, SEO, social media and paid campaigns bring people to it, with regular reporting.", ["SEO and local search", "Social media and Google Ads", "Reports on traffic, leads and ROI"], "", SEO_TIME, "Digital Marketing"),

# ---------------- Web development steps ----------------
'ws-0': ("We shape the layout and user journey around your business and your visitors.", ["Page structure and navigation", "Visual design", "Mobile-first layouts"], "", "", "Web Development"),
'ws-1': ("Clean code and mobile-responsive pages, with proper meta tags and page speed optimisation.", ["Responsive pages", "Meta tags", "Speed optimisation"], "", WEBSITE_TIME, "Web Development"),
'ws-2': ("SSL certificates and secure coding practices keep your site and visitors safer.", ["SSL certificate", "Secure coding practices", "Security audits after launch"], "", "", "Web Development"),
'ws-3': ("Regular updates, ongoing monitoring, security audits and uptime tracking after launch.", ["Updates", "Monitoring", "Audits and uptime tracking"], "", "", "Web Development"),

# ---------------- Vision and mission ----------------
'vm-0': ("This is the kind of agency we want to be: one that businesses can rely on and that keeps finding better ways to help them.", ["Trusted by clients", "Innovative in method", "Focused on helping businesses succeed online"], "", "", ""),
'vm-1': ("This is how we get there, project by project.", ["Solutions that drive growth", "Work that builds engagement", "Value that lasts beyond launch"], "", "", ""),
}
