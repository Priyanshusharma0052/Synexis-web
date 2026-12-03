# Synexis Technologies website

Static, multi-page, animated website. No packages or frameworks. Needs Python 3 to build.

## Run
    python3 tools/fetch_logo.py        # once: saves your original logo
    python3 build.py                   # creates dist/
    python3 -m http.server -d dist 8000   # open http://localhost:8000

## Put it in your folder and push to GitHub
Needs Git and Python 3. Unzip this codebase somewhere outside your website folder, open a
terminal in the unzipped synexis-web folder and run:

    python tools/publish.py "C:/path/to/synexis website"

(On Mac use python3 and your own path.) It lists the folder, asks you to type REPLACE,
saves a backup next to it, replaces the contents, saves your original logo from synexis.in
and pushes. If the folder is not yet linked
to GitHub it asks for the repository address, so create the repository on github.com first.

## Deploy on Render
1. Push this folder to a GitHub repository (render.yaml must be at the top level).
2. In the Render dashboard choose New > Blueprint, connect the repository and apply.
3. Render runs the build and publishes dist/. Later pushes redeploy automatically.

If you create a Static Site by hand instead, use build command
`python3 tools/fetch_logo.py && python3 build.py` and publish directory `dist`.
The redirects and headers in render.yaml then need adding in the dashboard.

## Structure
    content.py       services, FAQs, blog list, contacts and shared text
    details.py       the pop-up text behind every card (edit here to change what opens)
    home_sections.py homepage hero, industry concepts, comparison, self-check
    src/js/studio.js  new hero and homepage interactions
    src/js/details.js card pop-ups and the "Know about Synexis" overview
    src/css/home.css  new hero and homepage section styles
    build.py         page templates and layout
    src/css/         base.css (core look), site.css (pages and motion)
    src/js/hero.js   3D shapes section ("Everything connects")
    src/js/morph.js  particle words: WEB, SEO, ADS, APP
    src/js/art.js    animated service artwork and flowing lines
    src/js/scroll.js smooth scroll, parallax, stacked section reveals
    src/video/       reel.mp4 + poster: the Synexis brand film shown in the scroll reveal
    src/img/services/ one image per "What we do" card (see below)
    src/js/motion.js loader, transitions, reveals, scrolling, cursor, form
    dist/            built site (generated; do not edit by hand)

## Cards, pop-ups and images
- Every card (What we do, Why Synexis, What you get, strengths, offers, journey steps) opens a
  pop-up. Its text is in details.py, keyed like svc-web, why-0, bento-2.
- The hero button "Know about Synexis" opens an overview (template in home_sections.py,
  about_tpl) with every service listed.
- Card images are illustrations drawn by tools/make_service_images.py. To use a real photo,
  save it over src/img/services/<key>.webp (web, marketing, social, seo, paid, shop, design,
  app, leads; 960x640 works best) and run build.py again.
- To change the video, replace src/video/reel.mp4 and src/video/poster.jpg.

The morph captions are in morph.js. The home headline and intro text are in build.py.

## Before going live
- Logo: make sure src/img/logo.webp is saved and committed. Until then pages load it from
  synexis.in, which may stop working once you replace the old site.
- Blog links open the posts on synexis.in. Removing WordPress would break them.
  Move or keep the posts first.
- Page addresses match your current main pages. Four footer links on the old site
  (SEO, social media, ecommerce, PPC) did not open when checked; set redirects
  to /our-services/ if those addresses are in use.
- The form opens an email draft. Connect a form service or server for direct sending.
- Copy over analytics/tracking codes, sitemap and robots.txt.
- Text was rewritten and expanded from your site. Check that every claim is accurate.
- dist/ uses relative links, so it can sit in a subfolder for testing.
