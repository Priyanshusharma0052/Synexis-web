"""Run once on your own computer to save your logo into the codebase, then run build.py."""
import pathlib, sys, urllib.request
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from content import LOGO
out=pathlib.Path(__file__).resolve().parents[1]/'src/img/logo.webp'
req=urllib.request.Request(LOGO,headers={'User-Agent':'Mozilla/5.0'})
if out.exists():
    sys.exit(print('Logo already saved'))
try:
    with urllib.request.urlopen(req,timeout=30) as res:
        if not res.headers.get_content_type().startswith('image/'): raise ValueError('the address did not return an image')
        out.write_bytes(res.read())
    print('Saved',out)
except Exception as err:  # never stop the build over the logo
    print('Logo not saved:',err)
