"""Saves the hero section (top of page, 1440x900) of each site in sites.py as src/img/sites/<key>.webp.
Run on your own computer (needs: pip install playwright pillow ; playwright install chromium):
    python3 tools/capture_sites.py            # all sites
    python3 tools/capture_sites.py rentkaro   # just one
Then run build.py (or push) as usual."""
import sys,io,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent))
from sites import SITES
from playwright.sync_api import sync_playwright
from PIL import Image
OUT=pathlib.Path(__file__).resolve().parent.parent/'src'/'img'/'sites';OUT.mkdir(parents=True,exist_ok=True)
want=set(sys.argv[1:])
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=1)
    for k,n,t,u in SITES:
        if want and k not in want: continue
        try:
            pg.goto(u,wait_until='networkidle',timeout=45000);pg.wait_for_timeout(3500)  # let intro animations finish
            for s in ['[class*=cookie] button','#onetrust-accept-btn-handler']:
                try: pg.click(s,timeout=500)
                except Exception: pass
            im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');im=im.resize((1200,750));im.save(OUT/f'{k}.webp',quality=82);print('saved',k)
        except Exception as ex: print('FAILED',k,ex)
    b.close()
