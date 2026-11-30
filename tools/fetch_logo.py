"""Saves your original logo from synexis.in into src/img/logo.webp. Never stops the build."""
import pathlib, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from content import LOGO
out = ROOT/'src/img/logo.webp'
if out.exists():
    sys.exit(print('Logo already saved'))
try:
    req = urllib.request.Request(LOGO, headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=30) as res:
        if not res.headers.get_content_type().startswith('image/'):
            raise ValueError('the address did not return an image')
        out.write_bytes(res.read())
    print('Saved', out)
except Exception as err:
    print('Logo not saved:', err)
