#!/usr/bin/env python3
"""Make the GoHighLevel paste pack for "The Exchange V2" from the live build.

  python3 build.py live && python3 build_ghl.py

Writes ghl/:
  00-tracking-head.html   Google tag, GTM and Meta pixel. Website settings > Head tracking code (first).
  01-site-head.html       Fonts + the whole design system, scoped under .xn. Website settings > Head tracking code (second).
  paste/<name>.html       The WHOLE page (header, page, footer, phone bar). One Custom Code element per page.
  pages.json              Per page: SEO title, description, social image, canonical, robots (for the paste page).
  page-settings.md        Every page: GHL path, SEO title, meta description, social image, index or noindex.
  redirects.md            301 redirects to add in GHL.
Images: put GHL media URLs in ghl/image-urls.json ({"hero.jpg": "https://assets.cdn.filesafe.space/..."}) and re-run.
Until then images show as REPLACE-IMAGE-<name>.
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
OUT = os.path.join(ROOT, 'ghl')
SITE = 'https://www.theexchangenoosa.com.au'
for d in ('paste',):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)
for f in glob.glob(os.path.join(OUT, 'paste', '*')) + glob.glob(os.path.join(OUT, 'head', '*')):
    os.remove(f)

if not os.path.exists(os.path.join(DIST, 'CNAME')):
    raise SystemExit('Run "python3 build.py live" first (the pack is made from the live build).')

imgmap = {}
p = os.path.join(OUT, 'image-urls.json')
if os.path.exists(p):
    imgmap = json.load(open(p))
RESIZE = 'https://images.leadconnectorhq.com/image/f_webp/q_80/r_1600/u_'


def img_url(name, resize=True):
    u = imgmap.get(name)
    if not u:
        return 'REPLACE-IMAGE-' + name
    return (RESIZE + u) if resize and not name.endswith('.png') else u


def imgs(s):
    return re.sub(r'(?:https://www\.theexchangenoosa\.com\.au)?/assets/img/([\w.-]+)', lambda m: img_url(m.group(1)), s)


# ---------- CSS, scoped under .xn ----------
def scope_sel(sel):
    sel = sel.strip()
    if sel in (':root', 'html', 'body'):
        return '.xn'
    if sel == '*':
        return '.xn,.xn *'
    if sel in ('*::before', '*::after'):
        return '.xn ' + sel
    m = re.match(r'(?:body)?(\.t-(?:home|work|creative|fashion))(.*)$', sel)
    if m:
        return '.xn' + m.group(1) + m.group(2)
    if sel.startswith('body '):
        sel = sel[5:]
    return '.xn ' + sel


def scope(css):
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        head = re.sub(r'/\*.*?\*/', '', css[i:j], flags=re.S).strip()
        d, k = 1, j + 1
        while d and k < n:
            d += {'{': 1, '}': -1}.get(css[k], 0)
            k += 1
        inner = css[j + 1:k - 1]
        if head.startswith('@media') or head.startswith('@supports'):
            out.append(head + '{' + scope(inner) + '}')
        elif head.startswith('@'):
            out.append(head + '{' + inner + '}')
        elif head:
            out.append(','.join(scope_sel(s) for s in head.split(',')) + '{' + inner.strip() + '}')
        i = k
    return '\n'.join(out)


css = re.sub(r'/\*.*?\*/', '', open(os.path.join(DIST, 'assets', 'site.css')).read(), flags=re.S)
scoped = scope(css)
scoped = re.sub(r'\s*\n\s*', '', scoped)
scoped = re.sub(r'\s*([{};,>])\s*', r'\1', scoped)
# GHL wraps code elements in sections, rows and columns with their own padding and max widths: open them up.
WRAPFIX = ('.c-section:has(.xn),.c-row:has(.xn),.c-column:has(.xn),.c-wrapper:has(.xn){padding:0!important;margin:0!important;'
           'max-width:none!important;width:100%!important}'
           '.c-section:has(.xn)>.inner,.c-row:has(.xn)>.inner,.c-column:has(.xn)>.inner{max-width:none!important;width:100%!important;padding:0!important}'
           'body:has(.xn){background:#FBFAF7}')

# GHL's own theme styles hit bare elements (p, h1, a...). Make our text inherit from .xn first; our own rules come after and win.
RESET = ('.xn :where(h1,h2,h3,h4,h5,h6,p,a,li,ul,ol,span,b,strong,em,i,small,blockquote,figcaption,figure,label,button,input,select,textarea,td,th,summary,details,nav,header,footer,main,section,div)'
         '{font-family:inherit;color:inherit;letter-spacing:inherit;text-transform:none;box-sizing:border-box}'
         '.xn :where(p,h1,h2,h3,h4,ul,ol,figure,blockquote,button){margin:revert;padding:revert;font-size:revert;font-weight:revert;line-height:inherit;background:revert;border:revert}')
home = open(os.path.join(DIST, 'index.html')).read()
fonts = re.search(r'<link href="https://fonts\.googleapis\.com/css2[^>]*>', home).group(0)
open(os.path.join(OUT, '01-site-head.html'), 'w').write(
    '<!-- The Exchange V2: site-wide head code. Paste into Website settings > Head tracking code, BELOW the tracking code. -->\n'
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    + fonts + '\n<style>\n/* The Exchange Noosa design system (exchange-pages CLAUDE.md). Scoped under .xn so GHL styles are untouched. */\n'
    + RESET + scoped + '\n' + WRAPFIX + '\n</style>\n')

track = home[home.index('<script async src="https://www.googletagmanager.com/gtag'):home.index('</head>')].strip()
open(os.path.join(OUT, '00-tracking-head.html'), 'w').write(
    '<!-- The Exchange Noosa tracking: GA4 G-5DLDR0P31R, GTM-TX3QXKF6, Meta pixel 4468678450068342.\n'
    '     Paste ONCE at the top of Website settings > Head tracking code. If the old website already has these at the\n'
    '     sub-account level, do not add them twice. -->\n' + track + '\n')

site_js = open(os.path.join(DIST, 'assets', 'site.js')).read().strip()
trail_js = open(os.path.join(DIST, 'assets', 'trail.js')).read().strip()

rows = []
pages_json = []
for f in sorted(glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True)):
    s = open(f).read()
    if 'http-equiv="refresh"' in s or '<main' not in s:
        continue  # redirect stubs: handled as GHL URL redirects
    canon = re.search(r'<link rel="canonical" href="(.*?)">', s).group(1)
    path = canon.replace(SITE, '') or '/'
    name = 'home' if path == '/' else path.strip('/').replace('/', '--')
    theme = re.search(r'<body class="([^"]*)"', s).group(1)
    title = re.search(r'<title>(.*?)</title>', s).group(1)
    desc = re.search(r'<meta name="description" content="(.*?)">', s).group(1)
    og = re.search(r'<meta property="og:image" content="(.*?)">', s).group(1)
    robots = re.search(r'<meta name="robots" content="(.*?)">', s)
    robots = robots.group(1) if robots else ''
    lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    body = s[s.index('<header class="top"'):s.index('<script src="/assets/site.js"')]
    scripts = '<script>' + site_js + '</script>'
    if '/assets/trail.js' in body:
        body = body.replace('<script src="/assets/trail.js" defer></script>', '')
        scripts += '\n<script>' + trail_js + '</script>'
    body = imgs(body)
    body = re.sub(r'\n\s*', '\n', body)
    if path == '/join/virtual-office':
        # This page is the GHL order-form page (funnel "WE - Virtual Office"). The code goes ABOVE the native
        # order form, the footer goes in a second code element BELOW it, and the buy button jumps down to the form.
        body = body.replace('href="https://www.theexchangenoosa.com.au/join/virtual-office"', 'href="#xn-order"')
        cut = body.index('</main>') + len('</main>')
        top, bottom = body[:cut], body[cut:]
        open(os.path.join(OUT, 'paste', name + '--below-order-form.html'), 'w').write(
            f'<!-- {path} : SECOND code element, BELOW the GHL order form (footer and phone bar). -->\n'
            f'<div class="xn {theme}">\n{bottom}</div>\n')
        body = top + '\n<div id="xn-order"></div>\n'
    schema = ''.join('<script type="application/ld+json">' + json.dumps(json.loads(imgs(ld)), ensure_ascii=False, separators=(',', ':')) + '</script>\n' for ld in lds)
    # Schema (JSON-LD) rides inside the page code: Google reads it anywhere on the page, so no per-page head paste.
    # Canonical and noindex go in the page's SEO panel in GHL (listed in page-settings.md / pages.json).
    open(os.path.join(OUT, 'paste', name + '.html'), 'w').write(
        f'<!-- {path} : the WHOLE page. Paste into ONE Custom Code element in a full-width section. -->\n'
        f'<div class="xn {theme}">\n{body}</div>\n{scripts}\n{schema}')
    pages_json.append({'path': path, 'file': name, 'title': html.unescape(title), 'desc': html.unescape(desc),
                       'img': imgs(og).replace(RESIZE, ''), 'canonical': canon, 'robots': robots or 'index, follow'})
    rows.append((path, name, title, desc, imgs(og).replace(RESIZE, ''), 'noindex' if 'noindex' in robots else 'index'))

order = lambda r: (r[0] != '/', r[0])
rows.sort(key=order)
with open(os.path.join(OUT, 'page-settings.md'), 'w') as fh:
    fh.write('# Page settings for The Exchange V2\n\nOne row per page. In GHL: page path, SEO title, meta description, social image, index. '
             'Paste `paste/<file>.html` into the page (it carries the page schema). Canonical and noindex go in the page SEO panel (see pages.json). No per-page head code.\n\n'
             '| GHL path | File | SEO title | Meta description | Social image | Index |\n| --- | --- | --- | --- | --- | --- |\n')
    for r in rows:
        fh.write(f'| `{r[0]}` | `{r[1]}` | ' + ' | '.join(x.replace('|', '/') for x in r[2:]) + ' |\n')

json.dump(sorted(pages_json, key=lambda p: (p['path'] != '/', p['path'])), open(os.path.join(OUT, 'pages.json'), 'w'), ensure_ascii=False, indent=1)

redir = json.load(open(os.path.join(ROOT, 'redirects.json')))
with open(os.path.join(OUT, 'redirects.md'), 'w') as fh:
    fh.write('# 301 redirects to add on launch day\n\nWebsite settings > URL redirects (Permanent / 301). Old address on the left.\n\n| From | To |\n| --- | --- |\n')
    for a, b in redir.items():
        fh.write(f'| `{a}` | `{b}` |\n')

missing = sorted(set(re.findall(r'REPLACE-IMAGE-([\w.-]+)', ''.join(open(x).read() for x in glob.glob(os.path.join(OUT, '*', '*.html'))))))
print('pages', len(rows), '| redirects', len(redir), '| images still to upload:', ' '.join(missing) or 'none')
