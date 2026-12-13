"""Saves each client's own logo into src/img/clients/<key>.<ext>. Run once with normal internet: python3 tools/fetch_client_logos.py
Order tried per site: <img> whose src/class/alt mentions logo, then apple-touch-icon, then og:image, then favicon."""
import pathlib, re, sys, urllib.request, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sites import SITES
OUT = pathlib.Path(__file__).resolve().parent.parent / 'src/img/clients'
OUT.mkdir(parents=True, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25)
for key, name, _d, url in SITES:
    try:
        html = get(url).read().decode('utf8', 'ignore')
        cands = []
        for m in re.finditer(r'<img[^>]+>', html, re.I):
            tag = m.group(0)
            if re.search(r'logo', tag, re.I):
                s = re.search(r'(?:data-src|src)=["\']([^"\']+)', tag)
                if s and not s.group(1).startswith('data:'): cands.append(s.group(1))
        for pat in (r'<link[^>]+rel=["\'][^"\']*apple-touch-icon[^>]*href=["\']([^"\']+)', r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)', r'<link[^>]+rel=["\'][^"\']*icon[^>]*href=["\']([^"\']+)'):
            cands += re.findall(pat, html, re.I)
        for c in cands:
            u = urllib.parse.urljoin(url, c)
            try:
                r = get(u); data = r.read(); ct = r.headers.get('content-type', '')
                ext = 'svg' if 'svg' in ct or u.endswith('.svg') else 'webp' if 'webp' in ct else 'jpg' if 'jp' in ct else 'png' if 'png' in ct else None
                if ext and len(data) > 300:
                    (OUT / f'{key}.{ext}').write_bytes(data); print('saved', key, u); break
            except Exception: continue
        else: print('no logo found', key)
    except Exception as e: print('failed', key, e)
