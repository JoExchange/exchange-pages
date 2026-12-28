#!/usr/bin/env python3
"""Build The Exchange Noosa static site.

  python3 build.py preview   -> dist/ with noindex and relative links (for review previews)
  python3 build.py live      -> dist/ ready for GitHub Pages on www.theexchangenoosa.com.au

Each page in pages/ starts with a JSON block inside <!--{ ... }--> and then the page HTML.
Front matter keys:
  path         live URL path, e.g. "/work-exchange/boardroom-hire" ("/" for home)
  title        <title> (keep the live title unless Jo approves a change)
  description  meta description
  theme        work | creative | fashion | home (accent colours)
  crumbs       optional list of [name, path] for the breadcrumb trail (home is added)
  schema       optional list of extra JSON-LD objects for this page
  faq          optional {"heading": "...", "groups": [{"title": "...", "items": [[q, a], ...]}]}
               rendered where {{faq}} sits, and turned into FAQPage schema
  masterclass  true to show the masterclass button strip under the header (take it off after 20 Feb 2027)
  noindex      true for thank-you pages
  og_image     optional absolute image URL
Placeholders in the HTML: {{faq}}, {{trial}}, {{reviews:work|creative|fashion|all}}.
"""
import json, os, re, shutil, sys, html

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
SITE = 'https://www.theexchangenoosa.com.au'
MODE = sys.argv[1] if len(sys.argv) > 1 else 'preview'
LIVE = MODE == 'live'
# Pages that stay in GHL (checkouts with payment). Until launch they live on the main domain.
# At launch, point this at the GHL subdomain (e.g. https://book.theexchangenoosa.com.au) and rebuild.
GHL_BASE = 'https://www.theexchangenoosa.com.au'
# Thrift Trail widget settings (from Jo's GHL code block, 14 Dec 2026). Live build only:
# the Maps key is restricted to the website, so it can't work on previews anyway.
TRAIL_MAPS_KEY = 'AIzaSyA4DCF6kQ7KvROFBRBK8v60UKwkSxAje4g'
TRAIL_HOURS_URL = 'https://script.google.com/macros/s/AKfycbyf0rKwkH3qMxfTXHKnZrZn3cDUVwHpaWpm69BvIhOxdd1zz_2shoSOmS9wVIps0EHcPA/exec'

def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()

PARTS = {n: read('partials/%s.html' % n) for n in ['header', 'footer', 'sticky', 'visit', 'trial', 'masterclass']}
REVIEWS = json.loads(read('reviews.json'))
BUSINESS = json.loads(read('business.json'))
REDIRECTS = json.loads(read('redirects.json'))

TRACK_HEAD = '''<script async src="https://www.googletagmanager.com/gtag/js?id=G-5DLDR0P31R"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-5DLDR0P31R');</script>
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-TX3QXKF6');</script>
<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','4468678450068342');fbq('track','PageView');</script>
<noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id=4468678450068342&ev=PageView&noscript=1" alt=""></noscript>'''
TRACK_BODY = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-TX3QXKF6" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>'


def parse(src):
    m = re.match(r'\s*<!--(\{.*?\})-->\s*', src, re.S)
    if not m:
        raise SystemExit('missing front matter')
    return json.loads(m.group(1)), src[m.end():]


def out_file(path):
    if path == '/':
        return 'index.html'
    return path.strip('/') + '.html'


def esc(t):
    return html.escape(t, quote=True)


def strip_tags(t):
    t = re.sub(r'(?:<br\s*/?>\s*)+', '. ', t)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()


def render_faq(faq):
    groups = faq['groups']
    head = faq.get('heading', 'Your Questions,<em>Answered.</em>')
    hid = 'faq-h'
    out = ['  <section class="faq" aria-labelledby="%s">' % hid, '    <div class="wrap">',
           '      <div class="faq-side"><h2 id="%s">%s</h2>' % (hid, head)]
    if faq.get('intro'):
        out.append('      <p>%s</p>' % faq['intro'])
    out.append('      </div>')
    out.append('      <div class="qs">')
    for g in groups:
        if g.get('title') and len(groups) > 1:
            out.append('        <h3 class="qgroup">%s</h3>' % g['title'])
        for q, a in g['items']:
            body = a if a.lstrip().startswith('<') else '<p>%s</p>' % a
            out.append('        <details><summary>%s</summary>%s</details>' % (q, body))
    out.append('      </div>')
    out += ['    </div>', '  </section>']
    return '\n'.join(out)


def faq_schema(faq):
    ents = []
    for g in faq['groups']:
        for q, a in g['items']:
            ents.append({"@type": "Question", "name": strip_tags(q),
                         "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}})
    return {"@type": "FAQPage", "mainEntity": ents}


def render_reviews(arm, meta):
    picks = [r for r in REVIEWS if arm == 'all' or r['arm'] == arm]
    if arm != 'all' and len(picks) < 3:
        picks += [r for r in REVIEWS if r not in picks][: 3 - len(picks)]
    if meta.get('reviews_first'):
        key = meta['reviews_first'].lower()
        picks.sort(key=lambda r: key not in r['text'].lower())
    head = meta.get('reviews_heading', 'Why You&rsquo;ll <em>Love Us</em>')
    out = ['  <section class="reviews" aria-labelledby="reviews-h">',
           '    <div class="wrap reviews-head">',
           '      <h2 id="reviews-h">%s</h2>' % head,
           '      <a href="https://maps.app.goo.gl/ZrCDMDpSQFQ7XWkR8">Read all our Google reviews</a>',
           '    </div>',
           '    <div class="strip" tabindex="0" aria-label="Google reviews, scroll sideways for more">']
    for r in picks:
        out.append('      <figure class="quote" style="--q:var(--%s)"><div class="stars" aria-label="5 stars">★★★★★</div>'
                   '<blockquote>%s</blockquote><figcaption><b>%s</b><span>%s</span></figcaption></figure>'
                   % (r['arm'], r['text'], r['name'], r['label']))
    out += ['    </div>', '  </section>']
    return '\n'.join(out)


def breadcrumbs(meta):
    crumbs = meta.get('crumbs')
    if not crumbs:
        return '', None
    items = [['Home', '/']] + crumbs
    links = []
    for i, (name, p) in enumerate(items):
        if i == len(items) - 1:
            links.append('<span aria-current="page">%s</span>' % name)
        else:
            links.append('<a href="%s">%s</a>' % (p, name))
    nav = '<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap">%s</div></nav>' % ' <span aria-hidden="true">/</span> '.join(links)
    schema = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": strip_tags(n), "item": SITE + (p if p != '/' else '/')}
        for i, (n, p) in enumerate(items)]}
    return nav, schema


def relativise(doc, path):
    """Preview: turn root links into relative links that work from any folder."""
    depth = 0 if path == '/' else path.strip('/').count('/')
    up = '../' * depth

    def fix(m):
        attr, url = m.group(1), m.group(2)
        frag = ''
        if '#' in url:
            url, frag = url.split('#', 1)
            frag = '#' + frag
        if url == '/' or url == '':
            target = 'index.html' if url == '/' else ''
        elif url.startswith('/assets/'):
            target = url[1:]
        else:
            target = url.strip('/') + '.html'
        if url == '' and frag:
            return '%s="%s"' % (attr, frag)
        return '%s="%s%s%s"' % (attr, up, target, frag)
    return re.sub(r'(href|src)="(/(?!/)[^"]*)"', fix, doc)


def page_html(meta, body):
    path = meta['path']
    canonical = SITE + (path if path != '/' else '/')
    theme = meta.get('theme', 'home')
    body = body.replace('{{trial}}', PARTS['trial']).replace('{{ghl}}', GHL_BASE)
    body = body.replace('{{trail_maps_key}}', TRAIL_MAPS_KEY if LIVE else '').replace('{{trail_hours_url}}', TRAIL_HOURS_URL if LIVE else '')
    graph = [BUSINESS]
    if '{{faq}}' in body:
        body = body.replace('{{faq}}', render_faq(meta['faq']))
        graph.append(faq_schema(meta['faq']))
    body = re.sub(r'\{\{reviews:(\w+)\}\}', lambda m: render_reviews(m.group(1), meta), body)
    nav, crumb_schema = breadcrumbs(meta)
    if crumb_schema:
        graph.append(crumb_schema)
    graph += meta.get('schema', [])
    if path == '/':
        graph.append({"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "The Exchange Noosa",
                      "inLanguage": "en-AU", "publisher": {"@id": SITE + "/#localbusiness"}})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=0)
    robots = ''
    if not LIVE:
        robots = '<meta name="robots" content="noindex, nofollow">\n'
    elif meta.get('noindex'):
        robots = '<meta name="robots" content="noindex, follow">\n'
    og_img = meta.get('og_image', SITE + '/assets/img/hero.jpg')
    preload = ''
    if meta.get('preload'):
        preload = '<link rel="preload" as="image" href="%s">\n' % meta['preload']
    header, sticky, visit = PARTS['header'], PARTS['sticky'], PARTS['visit']
    if meta.get('cta'):
        label, href = meta['cta']
        trial = 'https://api.leadconnectorhq.com/booking/the-exchange/bp/free-trial">Locals Free Desk Trial'
        header = header.replace('btn btn-ink" href="' + trial, 'btn btn-ink" href="%s">%s' % (href, label))
        sticky = sticky.replace('btn btn-work" href="' + trial, 'btn btn-ink" href="%s">%s' % (href, label))
        visit = visit.replace('btn btn-ink" href="' + trial, 'btn btn-ink" href="%s">%s' % (href, label))
    head = f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(meta['title'])}</title>
<meta name="description" content="{esc(meta['description'])}">
<link rel="canonical" href="{canonical}">
{robots}<meta property="og:title" content="{esc(meta.get('og_title', meta['title']))}">
<meta property="og:description" content="{esc(meta['description'])}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="The Exchange Noosa">
<meta property="og:locale" content="en_AU">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,400;1,500;1,600;1,700&family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;1,9..40,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
{preload}<script type="application/ld+json">
{ld}
</script>
{TRACK_HEAD if LIVE else ''}
</head>
<body class="t-{theme}">
{TRACK_BODY if LIVE else ''}
{header}
{PARTS['masterclass'] if meta.get('masterclass') else ''}{nav}
<main id="main">
{body.strip()}
{visit if not meta.get('no_visit') else ''}
</main>
{PARTS['footer']}
{sticky}
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    if not LIVE:
        head = relativise(head, path)
    return head


def redirect_html(src, dest):
    url = SITE + dest
    target = dest
    doc = f'''<!DOCTYPE html>
<html lang="en-AU"><head><meta charset="utf-8"><title>Moved</title>
<link rel="canonical" href="{url}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace("{target}"+location.search+location.hash)</script></head>
<body><p>This page has moved to <a href="{target}">{url}</a>.</p></body></html>
'''
    if not LIVE:
        doc = relativise(doc, src)
    return doc


def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(DIST, 'assets'))
    built = []
    for name in sorted(os.listdir(os.path.join(ROOT, 'pages'))):
        if not name.endswith('.html'):
            continue
        meta, body = parse(read('pages/' + name))
        out = os.path.join(DIST, out_file(meta['path']))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, 'w', encoding='utf-8') as f:
            f.write(page_html(meta, body))
        built.append(meta)
    for src, dest in REDIRECTS.items():
        out = os.path.join(DIST, out_file(src))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, 'w', encoding='utf-8') as f:
            f.write(redirect_html(src, dest))
    if LIVE:
        with open(os.path.join(DIST, 'CNAME'), 'w') as f:
            f.write('www.theexchangenoosa.com.au\n')
        urls = [m['path'] for m in built if not m.get('noindex')]
        with open(os.path.join(DIST, 'sitemap.xml'), 'w') as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
            for u in urls:
                f.write('  <url><loc>%s%s</loc></url>\n' % (SITE, u if u != '/' else '/'))
            f.write('</urlset>\n')
        with open(os.path.join(DIST, 'robots.txt'), 'w') as f:
            f.write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE)
    else:
        with open(os.path.join(DIST, 'robots.txt'), 'w') as f:
            f.write('User-agent: *\nDisallow: /\n')
    print('built %d pages, %d redirects (%s)' % (len(built), len(REDIRECTS), MODE))


if __name__ == '__main__':
    main()
