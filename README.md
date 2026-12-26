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
    home_sections.py homepage hero, industry concepts, comparison, self-check
    src/js/studio.js  new hero and homepage interactions
    src/css/home.css  new hero and homepage section styles
    build.py         page templates and layout
    src/css/         base.css (core look), site.css (pages and motion)
    src/js/hero.js   3D shapes section ("Everything connects")
    src/js/morph.js  particle words: WEB, SEO, ADS, APP
    src/js/art.js    animated service artwork and flowing lines
    src/js/scroll.js smooth scroll, parallax, stacked section reveals
    src/video/       reel.mp4 + poster (Synexis logo reveal; tools/reel3d is the old 3D piece)
    src/js/motion.js loader, transitions, reveals, scrolling, cursor, form
    dist/            built site (generated; do not edit by hand)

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

## Latest changes

- **Light theme** (`src/css/theme.css`, loaded last). White pages, light-blue tints, blue-gradient buttons. Change `--grad`, `--stage`, `--paper` at the top of that file to retune the whole site. The scroll-story sections and canvas panels stay deep blue on purpose (their animations are drawn for dark backgrounds).
- **Hero** is centred: badge, headline with a rotating blue word, two buttons, trust row, then a framed stage with the animated scene, the four tabs and a **Know about Synexis** button. The horizontal ticker under it is gone.
- **Showreel video** is now the Synexis logo reveal (`src/video/reel.mp4` + `poster.jpg`, audio removed). The file has a small "Veo" watermark in the bottom-right corner; replace it with a watermark-free export when you have one.
- **What we do photos**: nine illustrations in `src/img/services/` (made by `tools/make_service_images.py`). To use a real photo, save it as `src/img/services/<key>.jpg` (keys: web, marketing, social, seo, paid, shop, design, app, leads); the build prefers .jpg/.png over the generated .webp.
- **Every card opens a pop-up** (service tiles, journey steps, "What you get", "Why Synexis", strengths, vision and mission, and the cards on the Web and Marketing pages). The text lives in `details.py`; **please review it before going live**. `src/js/dialogs.js` builds the pop-ups from `assets/js/data.js`, which `build.py` generates.
- The first-visit intro now plays once per session.

## Latest changes (round 2)
- Homepage rebuilt in a cleaner, ecomposer-style flow: stats, alternating feature sections (Build / Get found / Grow / Measure), service grid, audience tabs, "Why Synexis", final call to action.
- New "Designs that already convert. Now yours." section with Reels / Websites / Apps tabs (pagepilot-style). Reels play on hover or tap.
- Photo strip at the bottom of the hero (debutify-style). All images and reels are **concept illustrations with invented brands**, generated by `tools/make_showcase.py` into `src/img/showcase` and `src/video/reels`. Swap in real work by replacing those files (same names).
- Removed: horizontal services scroller, particle morph section, custom cursor, magnetic buttons, card tilt, letter-by-letter headings, skewing marquees, parallax and grow-on-scroll, CTA flow canvas.
- Kept: letter-reveal video, hero scenes, phone story, preloader, smooth scroll.

## Latest changes (round 3)
- **Services no longer blink.** The sticky services story marked the current item with the class `cur`, which `theme.css` also uses to hide the old cursor dot, so the current item collapsed to zero height, the page jumped and the left text flipped back and forth. The class is now `is-cur` (`src/js/lean.js`, `src/css/lean.css`), and the cursor rule only matches `body > .cur`. If you add new classes, avoid `cur`, `big` and `curtain`-style names that older rules use.
- **"Know more"** replaces "What is included" under every service. The pop-up now also shows What you get, How we work (4 steps), Typical timing, Tools we use and Common questions, with the action buttons pinned at the bottom. The text is in `details.py` (function `M(...)` at the end of the file) and reuses the site FAQ. Please check it before going live.
- **Footer wordmark**: `src/js/footerdots.js` draws "synexis" as a dot matrix under the footer links. It writes on left to right when scrolled into view, then keeps a soft wave and light sweep, and the dots swell near the pointer. Static with reduced motion. Dot size and spacing are set near the top of `build()` (`gap`, `R`); colours are in `draw()`.

## Ascend page (`/ascend/`)
- A separate immersive landing page, kept as one self-contained file: `src/ascend/index.html`. `build.py` copies it to `dist/ascend/`. It is not linked from the main menu and not in the sitemap.
- It loads Three.js r143 and Lenis from unpkg, and the planet model, night-lights model and cloud texture from the `api.getlayers.ai` bucket named at the top of the module script (`ASSET_BASE_URL`). If that bucket ever goes away the planet disappears (the page still works). To be safe, download the three files into `src/ascend/` and change the three `PLANET_*` constants.
- It is a demo for a made-up product, so the copy and numbers (11k+ teams, $2.1B, logos) are not Synexis facts. Replace the text before you link to it or let search engines index it.

## Latest changes (round 3: Ascend look)
- Whole site restyled dark "Ascend": deep-space navy, mint accent, glass cards, Inter font. Colours are the variables at the top of `src/css/ascend.css` (loaded last).
- A fixed 3D planet (`src/js/planet.js`, same scene as `/ascend/`) sits behind every page. It loads Three.js from unpkg and the model from the `api.getlayers.ai` bucket; if either is unreachable the page simply shows the dark gradient. Hidden when the visitor prefers reduced motion.
- New hero without pictures (`ascend_hero` in `lean_sections.py`). Same wording as before.
- Reels / video, Websites and Apps are now three separate sections (`work_reels`, `work_web`, `work_apps`). On phones they become swipe rows.
- Mobile menu is a flyout drawer from the right with a dimmed backdrop.
- Content (services text, pop-ups, footer, contact details) is unchanged.

- Reels / Websites / Apps rows now move by themselves AND can be dragged, swiped, wheel-scrolled or moved with the arrow buttons. Auto-motion pauses while you touch or hover and resumes afterwards.
- The "Built with the tools you know" rows get the same automatic + manual scrolling.
- Stats section rebuilt ("Synexis at a glance"): count-up numbers with a live visual in each card. Only real facts (5 services, 8 industries, 4 channels, 1 team), no invented results.

## Round 4: reviews, FAQ, quick-contact buttons
- **Reviews:** `reviews.py`. Paste your real Google reviews into the `REVIEWS` list (name, stars, text, when). Until you do, the section shows a "Read reviews on Google" card. Optional `RATING` / `COUNT` show a rating line. Google does not allow automated copying of its reviews, so none are invented.
- **FAQ:** 16 questions in `trust_sections.py` (`FAQ16`), 8 on the left and 8 on the right, with FAQ search markup. Answers only use facts from the existing site.
- **Quick-contact rail:** WhatsApp, Instagram, Call and Map buttons, fixed on every page. Numbers and links come from `content.py` (`PHONES`, `SOCIAL`, `MAP`).
- Scrolling rows: arrow buttons removed. They move automatically (time-based, also with reduce-motion on) and by finger or pointer; auto-motion resumes about 2 s after a touch.

## Round 5 notes
- `sites.py` lists the 8 live client sites; cards in the Websites section link to them (new tab).
- Hero screenshots: run `python3 tools/capture_sites.py` on your own computer (needs playwright + pillow). It saves `src/img/sites/<key>.webp`; rebuild and the cards use them. Until then a styled placeholder shows.
- Readability: planet opacity is `.planet-canvas{opacity:.5}` and the dark veil is `body::after` in `src/css/ascend.css` - tweak both there.
- Reels: `tools/make_reels.py` regenerates the 5 reels (each animates what its title says). Output is committed to src/.

## Round 8: blank space and brightness on service pages
- **Blank space fixed.** The light sections on the Social media and App pages used the class `lt`, which `home.css` still defines as `height:380vh` for the old homepage video section. Every light section was stretched to 3.8 screens tall with about 3,000px of empty space. They now use `sp-lt` (set in `svc2.py`, styled in `ascend.css`). Rule of thumb: do not reuse short class names (`lt`, `cur`, `big`) that older CSS may already define.
- **Calmer light sections.** The pastel bands are blended with each page's own dark colour and accent (`--ltbg0` near the end of `ascend.css`; the first percentage is the brightness, raise it for brighter, lower it for darker). White cards and dark text now stand out; small labels in those bands are darker. Text on cards and chips was checked at 4.5:1 contrast or better.
- All 10 pages were scanned at desktop and phone width for large empty areas under or between sections; none remain.
