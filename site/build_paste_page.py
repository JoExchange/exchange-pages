"""Builds one page with Copy buttons for every GHL paste file: python3 build_paste_page.py <out.html>
Run after build.py live && build_ghl.py."""
import html, json, os, re, sys
G = 'ghl'
rd = lambda p: open(p, encoding='utf-8').read()
order = ['home','work-exchange','work-exchange-office','work-exchange--pricelist','work-exchange--boardroom-hire',
         'creative-exchange','creative-exchange--studio-hire','creative-exchange--podcast-studio-hire',
         'creative-exchange--portrait-photography','fashion-exchange','fashion-exchange-thrift-trail','book-collection',
         'contact-us','join--virtual-office']
pages = json.load(open(f'{G}/pages.json', encoding='utf-8'))
for p in pages:
    p['index'] = 'noindex' if 'noindex' in p['robots'] else 'index'
    p['code'] = rd(f"{G}/paste/{p['file']}.html")
    below = f"{G}/paste/{p['file']}--below-order-form.html"
    if os.path.exists(below): p['below'] = rd(below)
pages.sort(key=lambda p: (order.index(p['file']) if p['file'] in order else 99, p['index'] != 'index', p['path']))
site = {'head': rd(f'{G}/00-tracking-head.html') + '\n' + rd(f'{G}/01-site-head.html'),
        'body': '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-TX3QXKF6" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>'}
redirects = [[x.strip().strip('`') for x in l.strip('|').split('|')] for l in rd(f'{G}/redirects.md').splitlines() if l.startswith('| `/')]
data = json.dumps({'pages': pages, 'site': site, 'redirects': redirects}).replace('</', '<\\/')
tpl = rd('paste_page_template.html')
open(sys.argv[1], 'w', encoding='utf-8').write(tpl.replace('/*DATA*/null', data))
print(len(pages), 'pages')
