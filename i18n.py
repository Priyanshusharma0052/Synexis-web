"""Build-time translation. Languages live in i18n/<file>.json as {"English text": "translation"}.
To add a language: drop a new JSON file in i18n/ and add a line to LANGS."""
import json, re, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
# URL prefix -> (html lang, json file, label shown in the switcher)
LANGS = {'jp': ('ja', 'ja', '日本語'), 'ch': ('zh-CN', 'zh', '中文')}
_T = {}
def table(f):
    if f not in _T: _T[f] = json.loads((ROOT/'i18n'/f'{f}.json').read_text(encoding='utf-8'))
    return _T[f]

def translate(doc, code):
    lang, f, _ = LANGS[code]; T = table(f)
    g = lambda s: T.get(html.unescape(s).strip())
    def node(m):
        t = g(m.group(2))
        return m.group(1) + html.escape(t, quote=False) + m.group(3) if t else m.group(0)
    def attr(m):
        t = g(m.group(2))
        return m.group(1) + html.escape(t) + '"' if t else m.group(0)
    def h1(m):   # animated word-by-word hero heading: one block per translated sentence
        t = g(m.group(1))
        if not t: return m.group(0)
        return f'<h1 class="words" aria-label="{html.escape(t)}"><span class="w" aria-hidden="true"><span style="--i:0">{html.escape(t, quote=False)}</span></span></h1>'
    parts = re.split(r'(<script[\s\S]*?</script>|<style[\s\S]*?</style>)', doc)
    for i in range(0, len(parts), 2):
        p = re.sub(r'<h1 class="words" aria-label="([^"]*)">[\s\S]*?</h1>', h1, parts[i])
        p = re.sub(r'(>)([^<>]{3,})(<)', node, p)
        p = re.sub(r'((?:alt|aria-label|title|placeholder)=")([^"]{3,})"', attr, p)
        parts[i] = p
    doc = ''.join(parts)
    doc = re.sub(r'<title>([^<]*)</title>', lambda m: '<title>' + html.escape(g(m.group(1)) or html.unescape(m.group(1)), quote=False) + '</title>', doc, 1)
    doc = re.sub(r'(<meta name="description" content=")([^"]*)"', attr, doc, 1)
    return doc.replace('<html lang="en"', f'<html lang="{lang}"', 1)

def relink(doc, r, code):
    """Point internal page links at the translated copy of the site."""
    def fix(m):
        h = m.group(1)
        if h == r: return f'href="{r}{code}/"'
        if h.startswith(r):
            rest = h[len(r):]
            if rest.startswith(('assets/', 'ascend/', code + '/')) or re.search(r'\.\w{2,5}($|[#?])', rest): return m.group(0)
            return f'href="{r}{code}/{rest}"'
        return m.group(0)
    return re.sub(r'href="([^"#:][^"]*|)"', lambda m: fix(m) if r and (m.group(1) == r or m.group(1).startswith(r)) else m.group(0), doc)

def extras(doc, r, path, cur, site):
    """hreflang tags + a small language switcher."""
    alt = f'<link rel="alternate" hreflang="en" href="{site}/{path}">' + ''.join(f'<link rel="alternate" hreflang="{v[0]}" href="{site}/{c}/{path}">' for c, v in LANGS.items())
    items = [(('English', f'{r}{path}' or './', cur == ''))] + [(v[2], f'{r}{c}/{path}', cur == c) for c, v in LANGS.items()]
    box = '<nav class="langsw" aria-label="Language">' + ''.join(f'<a href="{h}"{" aria-current=true" if on else ""}>{l}</a>' for l, h, on in items) + '</nav>'
    return doc.replace('</head>', alt + '</head>', 1).replace('</body>', box + '</body>', 1)
