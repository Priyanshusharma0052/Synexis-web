"""Saves the three free Mixkit hero clips into src/video/hero/ so the site serves them itself.
Run once on a machine with normal internet access, then run build.py. Mixkit free licence: https://mixkit.co/license/ (check each clip page before commercial use)."""
import pathlib,urllib.request
R=pathlib.Path(__file__).resolve().parent.parent;D=R/'src/video/hero';D.mkdir(parents=True,exist_ok=True)
for k,u in {'h1':'https://assets.mixkit.co/videos/5396/5396-720.mp4','h2':'https://assets.mixkit.co/videos/5437/5437-720.mp4','h3':'https://assets.mixkit.co/videos/5424/5424-720.mp4'}.items():
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    (D/f'{k}.mp4').write_bytes(urllib.request.urlopen(req,timeout=60).read());print('saved',k)
