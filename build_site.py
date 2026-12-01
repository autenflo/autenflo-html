#!/usr/bin/env python3
"""autenflo: static site generator.
Run:  python3 build_site.py   (output: ../autenflo-site/, the deploy folder)
Structure (products, industries, solutions, resources, hubs, URL helpers) lives in site_data.py.
Redirects are generated from docs/URL_MAP.csv by redirects.py.
"""
# Contact form endpoint. Empty: the form opens a prefilled WhatsApp message or email in the visitor's own app and says so.
# Set to a URL (for example a Formspree or Netlify Forms address): the form submits with fetch and shows success only on a 2xx response.
FORM_ENDPOINT = ''

import hashlib, json, os, re, shutil, urllib.parse as U
from html import escape as E
import site_data as D
import redirects
from products_data import P as PD
import pages_p5 as P5
import products_data_p4  # noqa: F401  (adds Cargo, Fleet, Works, Talent to PD)
import copy_p12  # noqa: F401  (owner-facing product copy overrides)
from industries_data import IN
from solutions_data_p8 import S as SD
from guides_data import G as GD, REF as GREF
from dash_data import DASH
from dash_data_p4 import DASH4
import copy_p13  # noqa: F401  (copy pass 2: sharper leads and CTAs)
DASH.update(DASH4)
import demos as DM
import product_logos as PL
from site_data import (SITE, U_HOME, U_ABOUT, U_CONTACT, U_DEMO, U_TRAIN, U_PRIVACY, U_TERMS, U_BLOG, U_PRODUCTS,
                       U_INDUSTRIES, U_SOLUTIONS, U_RESOURCES, PRODUCTS, INDUSTRIES, SOLUTIONS,
                       RESOURCES, HUBS, IND_BY_SLUG, PROD_BY_SLUG, u_product, u_industry, u_solution,
                       u_resource, u_post, fp)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..', 'autenflo-site'))
R = lambda n: open(os.path.join(HERE, n), encoding='utf-8').read()
TODAY = '2026-11-30'
AI = '<b class="aih">AI</b>'
WA = lambda t: 'https://wa.me/918849031907?text=' + U.quote(t)
WI = '<svg class="wi" viewBox="0 0 24 24" aria-hidden="true"><use href="#wa"></use></svg>'
SPRITE, BG, LEARN = R('sprite.html'), R('bg.html'), R('learn.svg')
HL = {'lang': 'hi-Latn', 'locale': 'hi_IN'}   # pages whose copy is still Hinglish (legal, training, blog)
URL_ROWS = D.load_url_map()

def crumbs_html(items):
    parts = [f'<a href="{u}">{E(n)}</a>' for n, u in items[:-1]] + [f'<span aria-current="page">{E(items[-1][0])}</span>']
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' / '.join(parts) + '</nav>'
def crumbs_ld(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items, 1)]}
ORG = {'@type': 'Organization', 'name': 'autenflo', 'url': SITE}

def write(path, s):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)

# ---------- legacy links: old URLs that now redirect or are gone must not be linked ----------
_LEG = {x['src']: x for x in redirects.collect(URL_ROWS)}
def relink(html):
    """Rewrite links to legacy URLs to their final target. Links to removed pages (410) and to the old
    city/state hubs (which redirect to the WhatsApp guide) are unwrapped to plain text."""
    def sub(m):
        pre, path, suf, post, inner = m.group(1), m.group(2), m.group(3) or '', m.group(4), m.group(5)
        x = _LEG.get(path)
        if not x: return m.group(0)
        if x['status'] != 301: return inner
        return f'<a{pre}href="{x["dst"]}{suf}"{post}>{inner}</a>'
    html = html.replace('href="/#plans"', 'href="/products/"')   # the homepage pricing section was removed in Phase 5
    return re.sub(r'<a\b([^>]*?)href="(/[^"#?]*)([#?][^"]*)?"([^>]*)>(.*?)</a>', sub, html, flags=re.S)

# ---------- header: Home, Products, Industries, Solutions, Resources, About, Contact + Book a Demo ----------
CHV = '<svg class="chv" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
_WAQ = WA('Hello autenflo, I would like to know more about your products.')
_TOP_SOL = [s for s in SOLUTIONS if s['top']]
def _mgi(i, href, name, lines, logo=None):
    small = ''.join(f'<small{c}>{E(t)}</small>' for t, c in lines)
    tile = f'<span class="mn mn-logo">{PL.mark(logo)}</span>' if logo else f'<span class="mn">{i:02d}</span>'
    return f'<a class="mgi" href="{href}">{tile}<span><b>{E(name)}</b>{small}</span></a>'
def _menu(mid, label, head, grid, aside):
    return (f'<div class="mi"><button class="mt" type="button" aria-expanded="false" aria-controls="mm-{mid}">{label}{CHV}</button>'
            f'<div class="mm" id="mm-{mid}"><div class="mm-in"><div class="mm-l"><p class="mh">{head}</p><div class="mg2">{grid}</div></div>{aside}</div></div></div>')
def _aside(title, text, link_href, link_text, btn=True):
    b = f'<a class="btn" href="{U_DEMO}">Book a Demo</a>' if btn else ''
    return f'<aside class="mm-r"><b>{title}</b>{b}<a class="ul" href="{link_href}">{link_text} →</a></aside>'
def _mega_menu():
    prod = ''.join(_mgi(i, u_product(p['slug']), p['name'], [(p['industry'], ' class="pi"'), (p['purpose'], '')], p['slug']) for i, p in enumerate(PRODUCTS, 1))
    ind = ''.join(_mgi(i, D.u_industry(x['slug']), x['name'], [(x['blurb'], '')]) for i, x in enumerate(INDUSTRIES, 1))
    sol = ''.join(_mgi(i, u_solution(s['slug']), s['name'], [(IND_BY_SLUG[s['industry_slug']]['name'], ' class="pi"'), (s['blurb'], '')]) for i, s in enumerate(_TOP_SOL, 1))
    res = ''.join(_mgi(i, u_resource(r['slug']), r['short'], [(r['kind'], ' class="pi"')]) for i, r in enumerate(RESOURCES, 1))
    return (_menu('prod', 'Products', 'Eight products, one for each industry', prod,
                  _aside('See a product in your industry', 'Book a short demo and we will walk through the product that fits how your team works.', U_PRODUCTS, 'All products'))
            + _menu('ind', 'Industries', 'Choose your industry', ind,
                    _aside('Not sure where you fit?', 'Tell us how your operations run today and we will point you to the closest product.', U_INDUSTRIES, 'All industries'))
            + _menu('sol', 'Solutions', 'Popular workflows, one per industry', sol,
                    _aside('Start from the workflow', 'Each solution page covers one stage of a workflow: what goes wrong, and how the product helps.', U_SOLUTIONS, 'All solutions'))
            + _menu('res', 'Resources', 'Guides for choosing and using operations software', res,
                    _aside('More to read', 'Practical guides and the blog.', U_RESOURCES, 'All resources', btn=False)
                    .replace('</aside>', f'<a class="ul" href="{U_BLOG}">Blog →</a></aside>')))
def _mobile_menu():
    d = lambda t, inner: f'<details class="ms"><summary>{t}</summary><div>{inner}</div></details>'
    a = lambda h, t: f'<a href="{h}">{t}</a>'
    return (a('/', 'Home')
            + d('Products', ''.join(a(u_product(p['slug']), f'{PL.mark(p["slug"])}{p["name"]} <small>{E(p["industry"])}</small>') for p in PRODUCTS) + a(U_PRODUCTS, 'All products →'))
            + d('Industries', ''.join(a(D.u_industry(x['slug']), E(x['name'])) for x in INDUSTRIES) + a(U_INDUSTRIES, 'All industries →'))
            + d('Solutions', a(U_SOLUTIONS, 'All solutions →') + ''.join(a(u_solution(s['slug']), E(s['name'])) for s in _TOP_SOL))
            + d('Resources', a(U_RESOURCES, 'All resources →') + ''.join(a(u_resource(r['slug']), E(r['short'])) for r in RESOURCES) + a(U_BLOG, 'Blog'))
            + a(U_ABOUT, 'About') + a(U_CONTACT, 'Contact')
            + f'<a class="btn" href="{U_DEMO}">Book a Demo</a>')
HEADER = ('<header><div class="wrap"><a class="wm" href="/" aria-label="autenflo home"><img src="/logo.png" alt="autenflo" width="176" height="29"></a><nav aria-label="Main">'
          '<a class="ul" href="/">Home</a>' + _mega_menu()
          + ''.join(f'<a class="ul" href="{h}">{t}</a>' for h, t in ((U_ABOUT, 'About'), (U_CONTACT, 'Contact')))
          + f'<a class="btn" href="{U_DEMO}">Book a Demo</a></nav>'
          '<details class="mnav"><summary aria-label="Menu"><span></span><span></span><span></span></summary><div class="mp">' + _mobile_menu() + '</div></details></div></header>')

# ---------- footer: Products, Industries, Solutions, Resources, Company ----------
def _footer():
    col = lambda h, items, logos=None: f'<div class="fc"><h4>{h}</h4><ul>' + ''.join(f'<li><a{c} href="{u}">{(logos or {}).get(u, "")}{E(t)}</a></li>' for u, t, c in items) + '</ul></div>'
    plain = lambda pairs: [(u, t, '') for u, t in pairs]
    prod = plain((u_product(p['slug']), p['name']) for p in PRODUCTS)
    ind = plain((D.u_industry(x['slug']), x['name']) for x in INDUSTRIES)
    sol = [(U_SOLUTIONS, 'All solutions →', ' class="all"')] + plain((u_solution(s['slug']), s['name']) for s in _TOP_SOL)
    res = [(U_RESOURCES, 'All resources →', ' class="all"')] + plain([(U_BLOG, 'Blog')] + [(u_resource(r['slug']), r['short']) for r in RESOURCES])
    com = plain([(U_ABOUT, 'About'), (U_CONTACT, 'Contact'), (U_PRIVACY, 'Privacy Policy'), (U_TERMS, 'Terms of Service'), (U_TRAIN, 'AI Training')])
    return ('<footer class="ft"><div class="wrap">'
      '<div class="fcta glass"><div><h3>See how autenflo fits your operations.</h3></div>'
      f'<a class="btn" href="{U_DEMO}">Book a Demo</a></div>'
      '<div class="fgrid">'
      '<div class="fb0"><a class="wm" href="/" aria-label="autenflo home"><img src="/logo.png" alt="autenflo" width="250" height="42" loading="lazy"></a>'
      '<p>Business Operations, Automated.</p>'
      f'<div class="fct"><a class="ul" href="mailto:hello@autenflo.com">hello@autenflo.com</a><a class="ul" href="{_WAQ}">WhatsApp: +91 88490 31907</a></div></div>'
      + col('Products', prod, {u_product(p['slug']): PL.mark(p['slug']) for p in PRODUCTS}) + col('Industries', ind) + col('Solutions', sol) + col('Resources', res) + col('Company', com) + '</div>'
      '<div class="fbot"><p>© <span id="yr">2026</span> autenflo. All rights reserved.</p>'
      '<p><a class="ul" href="https://www.instagram.com/autenfloai/" target="_blank" rel="me noopener">Instagram</a> · <a class="ul" href="https://www.linkedin.com/company/autenflo/" target="_blank" rel="me noopener">LinkedIn</a></p>'
      '<a class="ul" href="#top">Back to top ↑</a></div>'
      '</div></footer>')
FOOTER = _footer()
FAB = f'<a class="fab" href="{_WAQ}" aria-label="Chat on WhatsApp">{WI}</a>'

NOINDEX = set()
def aih(t): return re.sub(r'\bAI\b', AI, E(t))

# ---------- SEO overrides for pages whose copy is still the old text (later phases rewrite them) ----------
SEO_OV = {
 '/privacy-policy/': ('Privacy Policy: Aapka Data Kaise Use Hota Hai | autenflo', 'autenflo kaun si jaankari leta hai, kyun leta hai, kitne samay rakhta hai aur kin ke saath share karta hai. Aapke adhikar aur sampark ki details yahan.'),
 '/terms-of-service/': ('Terms of Service: Charges, AI Seema, Cancellation | autenflo', 'autenflo ki service, charges, AI ki seema, payment aur cancellation ke niyam. Shuru karne se pehle ye saari shartein ek baar dhyan se padh lijiye.'),
}
PAGES = {}
ORG_LD = {'@context': 'https://schema.org', '@type': 'Organization', '@id': SITE + '/#organization', 'name': 'autenflo', 'url': SITE, 'logo': SITE + '/logo.png', 'image': SITE + '/og.png',
          'description': 'autenflo is a software company. It builds connected, industry-specific products that help businesses organise operations, coordinate teams, automate repetitive work and improve visibility.',
          'sameAs': ['https://www.instagram.com/autenfloai/', 'https://www.linkedin.com/company/autenflo/'], 'email': 'hello@autenflo.com', 'telephone': '+918849031907',
          'contactPoint': [{'@type': 'ContactPoint', 'contactType': 'sales', 'telephone': '+91-88490-31907', 'email': 'hello@autenflo.com', 'availableLanguage': ['English', 'Hindi']}]}
WEB_LD = {'@context': 'https://schema.org', '@type': 'WebSite', '@id': SITE + '/#website', 'name': 'autenflo', 'url': SITE, 'publisher': {'@id': SITE + '/#organization'}}

def page(path, title, desc, main, jsonld=(), extra_js=(), og='website', noindex=False, crumbs=None, image=None, lang='en', locale='en_US'):
    if noindex: NOINDEX.add(path)
    url = SITE + '/' + path.replace('index.html', '').lstrip('/')
    ov = SEO_OV.get('/' + path.replace('index.html', '').lstrip('/'))
    if ov: title, desc = ov[0] or title, ov[1] or desc
    PAGES[url] = (title, desc)
    if '<article' not in main: main = re.sub(r'(<main[^>]*>)(.*)(</main>)', r'\1<article>\2</article>\3', main, count=1, flags=re.S)
    main = relink(main)
    jl = list(jsonld) + ([crumbs_ld(crumbs)] if crumbs else []) + ([] if noindex else [ORG_LD, WEB_LD])
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jl)
    js = ''.join(f'<script defer src="{s}"></script>' for s in ('/assets/site.js', '/assets/ux.js', '/assets/demo-drawer.js', *extra_js))
    rb = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    img = image or SITE + '/og.png'
    html = (f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'{rb}<title>{E(title)}</title><meta name="description" content="{E(desc, quote=True)}"><link rel="canonical" href="{url}"><link rel="icon" type="image/png" sizes="512x512" href="/favicon.png"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/favicon.png">'
            f'<meta name="theme-color" content="#ffffff"><meta property="og:type" content="{og}"><meta property="og:site_name" content="autenflo"><meta property="og:title" content="{E(title, quote=True)}">'
            f'<meta property="og:description" content="{E(desc, quote=True)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta property="og:locale" content="{locale}"><meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:title" content="{E(title, quote=True)}"><meta name="twitter:description" content="{E(desc, quote=True)}"><meta name="twitter:image" content="{img}">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" media="print" onload="this.media=\'all\'"><noscript><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"></noscript><script>document.documentElement.className="js"</script>'
            f'<link rel="stylesheet" href="/assets/style.css">{ld}'
            '<script async src="https://www.googletagmanager.com/gtag/js?id=G-6012ZHG9SS"></script>'
            "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-6012ZHG9SS');</script></head>\n"
            f'<body>{SPRITE}'
            f'{HEADER}\n{main}\n{FOOTER}{FAB}{js}</body></html>')
    write(path, html)
    return url


# ---------- blog (Phase 10A: categories, article template) ----------
from blog_data import POSTS
import blog_categories as BC
BLOG_IMG = lambda slug: f'/assets/blog/{slug}.webp'
POST_BY = {p['slug']: p for p in POSTS}
for _p in POSTS: _p['category'] = BC.POST_CATEGORY[_p['slug']]
CAT_POSTS = {c['slug']: [p for p in POSTS if p['category'] == c['slug']] for c in BC.CATEGORIES}
LIVE_CATS = [c for c in BC.CATEGORIES if CAT_POSTS[c['slug']]]      # only categories that have posts get a page
def _wc(h): return len(re.sub(r'<[^>]+>', ' ', h).split())
def _body_toc(body):
    heads = re.findall(r'<h2>(.*?)</h2>', body)
    for i, h in enumerate(heads, 1): body = body.replace(f'<h2>{h}</h2>', f'<h2 id="s{i}">{h}</h2>', 1)
    toc = '<nav class="toc" aria-label="Is article me"><b>Is article me</b><ol>' + ''.join(f'<li><a href="#s{i}">{h}</a></li>' for i, h in enumerate(heads, 1)) + '</ol></nav>'
    return body, toc
def _related(p):
    """Same keyword group first, then the rest of the same category, then a fixed rotation (deterministic)."""
    kw = [q for q in POSTS if q['kw'] == p['kw'] and q['slug'] != p['slug']]
    cat = [q for q in CAT_POSTS[p['category']] if q['slug'] != p['slug'] and q not in kw]
    idx = POSTS.index(p)
    rot = [POSTS[(idx + k) % len(POSTS)] for k in (2, 5, 9)]
    out = kw + cat + [q for q in rot if q['slug'] != p['slug'] and q not in kw and q not in cat]
    return out[:3]
def _cat_name(p): return BC.CAT_BY_SLUG[p['category']]['name']

def _cat_nav(current=None):
    items = [(U_BLOG, 'All articles', len(POSTS), current is None)] + [(D.u_blog_category(c['slug']), c['name'], len(CAT_POSTS[c['slug']]), current == c['slug']) for c in LIVE_CATS]
    cur = ' aria-current="page"'
    return ('<nav class="bcn" aria-label="Blog categories"><ul>' + ''.join(f'<li><a href="{u}"{cur if c_ else ""}>{E(n)} <span>{k}</span></a></li>' for u, n, k, c_ in items) + '</ul></nav>')
def _post_card(p):
    return (f'<a class="bc glass" href="{u_post(p["slug"])}"><img src="{BLOG_IMG(p["slug"])}" alt="{E(p["alt"], quote=True)}" width="1600" height="900" loading="lazy" decoding="async">'
            f'<div><p class="meta">{E(_cat_name(p))} · {p["dlabel"]}</p><h3 lang="hi-Latn">{E(p["title"])}</h3><p lang="hi-Latn">{E(p["desc"])}</p></div></a>')
def _rel_boxes(p):
    pr, so = BC.POST_RELATED[p['slug']]
    pd_, sd_ = PROD_BY_SLUG[pr], D.SOL_BY_SLUG[so]
    ind = IND_BY_SLUG[pd_['industry_slug']]
    lim = BC.PRODUCT_LIMIT.get(pr)
    b1 = (f'<div class="glass pd-p rb"><h2>Related product</h2><p class="rb-n"><a href="{u_product(pr)}">{PL.full(pr, "sm")}</a><span class="tg2">{E(pd_["status"])}</span></p>'
          f'<p class="pi">{E(pd_["industry"])}</p><p>{E(pd_["purpose"])}</p>' + (f'<p class="rb-l">{E(lim)}</p>' if lim else '')
          + f'<p class="rb-a"><a class="ul" href="{u_product(pr)}#dashboard" {DM.trigger(pr)}>Try the {pd_["name"]} demo →</a><a class="ul" href="{u_product(pr)}">See {pd_["name"]} →</a><a class="ul" href="{D.u_industry(ind["slug"])}">{E(ind["name"])} industry →</a></p></div>')
    b2 = (f'<div class="glass pd-p rb"><h2>Related solution</h2><p class="rb-n"><a href="{u_solution(so)}">{E(sd_["name"])}</a></p>'
          f'<p class="pi">{E(IND_BY_SLUG[sd_["industry_slug"]]["name"])} · {pd_["name"] if sd_["product"] == pr else PROD_BY_SLUG[sd_["product"]]["name"]}</p><p>{E(sd_["blurb"])}</p>'
          f'<p class="rb-a"><a class="ul" href="{u_solution(so)}">See this solution →</a><a class="ul" href="{U_SOLUTIONS}">All solutions →</a></p></div>')
    return f'<aside class="rbg" aria-label="Related product and solution">{b1}{b2}</aside>'

def blog_pages():
    urls = [SITE + U_BLOG]
    for p in POSTS:
        url = SITE + u_post(p['slug']); urls.append(url)
        img = SITE + BLOG_IMG(p['slug'])
        cat = BC.CAT_BY_SLUG[p['category']]
        CR = [('Home', '/'), ('Blog', U_BLOG), (cat['name'], D.u_blog_category(cat['slug'])), (p['title'], u_post(p['slug']))]
        body, toc = _body_toc(p['body'])
        faq = ''.join(f'<details class="pfq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in p['faq'])
        rel = ''.join(f'<a class="rc" href="{u_post(q["slug"])}"><span class="meta">{E(_cat_name(q))}</span><b lang="hi-Latn">{E(q["title"])}</b></a>' for q in _related(p))
        words = _wc(p['answer']) + _wc(p['body']) + sum(_wc(q + ' ' + a) for q, a in p['faq'])
        p['_words'] = words
        main = f'''<main id="top" class="sec"><div class="wrap">{crumbs_html(CR)}
<article lang="hi-Latn"><header class="post-head"><p class="meta"><a lang="en" href="{D.u_blog_category(cat['slug'])}">{E(cat['name'])}</a> · {p['dlabel']} · {max(4, round(words / 200))} min padhne me</p><h1 class="h1s">{E(p['title'])}</h1><p class="sub">{E(p['desc'])}</p></header>
<figure class="post-fig"><img src="{BLOG_IMG(p['slug'])}" alt="{E(p['alt'], quote=True)}" width="1600" height="900" fetchpriority="high" decoding="async"></figure>
<div class="prose">

{toc}
{body}
<h2 class="faqh">Aksar poochhe jaane wale sawal</h2>
{faq}
</div></article>
{_rel_boxes(p)}
<aside class="relw" aria-label="Related articles"><h2>Related articles</h2><div class="relg">{rel}</div></aside>
<div class="glass fin2"><div><h2>See the Autenflo products.</h2><p class="sub">Eight industries, each with an interactive demo that uses illustrative sample data.</p></div><a class="btn" href="{D.U_DEMO}">Book a Demo</a></div></div></main>'''
        pub = {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'autenflo', 'url': SITE, 'logo': {'@type': 'ImageObject', 'url': SITE + '/logo.png'}}
        ld = [{'@context': 'https://schema.org', '@type': 'Article', '@id': url + '#article', 'headline': p['title'], 'description': p['desc'], 'datePublished': p['date'], 'dateModified': p['date'], 'inLanguage': 'hi-Latn',
               'image': [img], 'url': url, 'wordCount': words, 'keywords': p['kw'], 'articleSection': cat['name'], 'mainEntityOfPage': {'@type': 'WebPage', '@id': url},
               'author': ORG, 'publisher': pub, 'isPartOf': {'@type': 'Blog', '@id': SITE + U_BLOG}},
              {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]}]
        page(fp(u_post(p['slug'])), p['seo_title'], p['desc'], main, ld, og='article', crumbs=CR, image=img)
    blog_index(); blog_category_pages()
    return urls

def _blog_shell(url, CR, eyebrow, h1, lead, answer, body, title, desc, ld_extra):
    main = (f'<main id="top"><section class="chero"><div class="wrap">{crumbs_html(CR)}<span class="eyebrow">{eyebrow}</span><h1 class="h1s">{h1}</h1>'
            f'</div></section>{body}'
            f'<section class="sec"><div class="wrap">{_cta("See the products behind the articles.", "Book a demo and we walk through the product for your industry using illustrative sample data.")}</div></section></main>')
    page(fp(url), title, desc, main, ld_extra, crumbs=CR)

def blog_index():
    I = BC.INDEX
    CR = [('Home', '/'), ('Blog', U_BLOG)]
    cats = ''.join(_card(D.u_blog_category(c['slug']), c['name'], f'{len(CAT_POSTS[c["slug"]])} articles', c['blurb']) for c in LIVE_CATS)
    body = (_sec('Categories', 'Browse by industry.', f'<div class="cgrid">{cats}</div>')
            + _sec('All articles', 'Every article, with its category.', _cat_nav(None) + '<div class="bgrid">' + ''.join(_post_card(p) for p in POSTS) + '</div>'))
    bl = SITE + U_BLOG
    ld = [{'@context': 'https://schema.org', '@type': 'Blog', '@id': bl, 'url': bl, 'name': 'autenflo Blog', 'description': I['desc'], 'inLanguage': 'en', 'publisher': {'@id': SITE + '/#organization'},
           'blogPost': [{'@type': 'BlogPosting', 'headline': p['title'], 'url': SITE + u_post(p['slug']), 'datePublished': p['date'], 'inLanguage': 'hi-Latn', 'image': SITE + BLOG_IMG(p['slug'])} for p in POSTS]}]
    _blog_shell(U_BLOG, CR, 'Blog', I['h1'], I['lead'], I['answer'], body, I['title'], I['desc'], ld)

def _cat_related(c):
    if c['industry']:
        ind = IND_BY_SLUG[c['industry']]; pr = PROD_BY_SLUG[ind['product']]
        cards = [_card(D.u_industry(ind['slug']), ind['name'], 'Industry', ind['blurb']), _card(u_product(pr['slug']), pr['name'], pr['industry'], pr['purpose'], pr['status'])]
        cards += [_card(u_solution(s['slug']), s['name'], 'Solution', s['blurb']) for s in SOLUTIONS if s['industry_slug'] == ind['slug']]
        return _sec('Related pages', f'The {ind["name"]} product, industry and solutions.', f'<div class="cgrid">{"".join(cards)}</div>',
                    'These pages are in English. They show what the software covers, using illustrative sample data.')
    cards = [_card(U_PRODUCTS, 'All products', 'Eight products', 'One interactive demo for each industry, with illustrative sample data.'),
             _card(U_SOLUTIONS, 'All solutions', '20 workflows', 'One page for each stage of a workflow, with a sample asset you can copy.')]
    cards += [_card(u_resource(s), next(r['title'] for r in RESOURCES if r['slug'] == s), 'Guide', next(r['kind'] for r in RESOURCES if r['slug'] == s)) for s in ('choose-first-workflow-to-automate', 'whatsapp-business-app-vs-platform', 'what-automation-can-and-cannot-do')]
    return _sec('Related pages', 'Products, solutions and guides for everyday operations.', f'<div class="cgrid">{"".join(cards)}</div>',
                'Each general article links to the product and solution that fits it best. The guides are in English.')

def blog_category_pages():
    for c in LIVE_CATS:
        url = D.u_blog_category(c['slug'])
        CR = [('Home', '/'), ('Blog', U_BLOG), (c['name'], url)]
        posts = CAT_POSTS[c['slug']]
        body = (_sec('Articles', f'Articles in {c["name"]}.', _cat_nav(c['slug']) + '<div class="bgrid">' + ''.join(_post_card(p) for p in posts) + '</div>',
                     'The articles are written in Hinglish.') + _cat_related(c))
        ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', '@id': SITE + url, 'url': SITE + url, 'name': c['title'], 'description': c['desc'], 'inLanguage': 'en',
               'isPartOf': {'@id': SITE + '/#website'},
               'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': p['title'], 'url': SITE + u_post(p['slug'])} for i, p in enumerate(posts, 1)]}}]
        _blog_shell(url, CR, 'Blog category', c['h1'], c['lead'], c['answer'], body, c['title'], c['desc'], ld)


# ---------- trust pages: about, privacy, terms ----------
def trust_pages():
    # DRAFT: have a lawyer review both against India's DPDP Act 2023; fill the [ ] business decisions in Terms.
    def shell(slug, eyebrow, h1, body, title, desc, typ='WebPage'):
        CRT = [('Home', '/'), (eyebrow, slug)]
        main = f'<main id="top" class="sec"><div class="wrap">{crumbs_html(CRT)}<span class="eyebrow">{eyebrow}</span><h1 class="h1s">{h1}</h1><div class="prose">{body}</div></div></main>'
        pu = SITE + slug
        ld = [{'@context': 'https://schema.org', '@type': typ, '@id': pu, 'url': pu, 'name': title, 'description': desc, 'inLanguage': 'hi-Latn', 'isPartOf': {'@type': 'WebSite', 'name': 'autenflo', 'url': SITE}}]
        if typ == 'AboutPage': ld[0]['about'] = ORG
        page(fp(slug), title, desc, main, ld, crumbs=CRT, **HL)
        return pu
    privacy = """<p>Antim update: 12 November 2026</p>
<h2>Hum kya jaankari lete hain</h2>
<p>Website ke form me aap naam, phone number aur business ki jaankari dete hain. Aap jo message bhejte hain, wo bhi hum dekhte hain. Website par Google Analytics se anonymous visit data (kaun sa page, kitni der) liya jata hai.</p>
<h2>Hum ise kyun use karte hain</h2>
<p>Aapse baat karne, demo dikhane, service dene, aur website behtar karne ke liye. Hum aapki jaankari bechte nahi.</p>
<h2>Kin ke saath share hota hai</h2>
<p>Sirf un tools ke saath jo kaam ke liye zaroori hain: messaging platform providers, AI aur automation tools, Google Analytics, aur website form ka hosting provider. Client ke customers ka data client ke agreement ke hisaab se hi handle hota hai.</p>
<h2>Kitne din rakhte hain</h2>
<p>Jab tak aapse baat ya service chal rahi hai, aur uske baad zaroori kaam (hisaab, agreement) ke liye jitna chahiye. Aap kabhi bhi jaankari hatane ko keh sakte hain.</p>
<h2>Aapke adhikar</h2>
<p>Aap apni jaankari dekhne, sudharne ya hatane ke liye <a href="mailto:hello@autenflo.com">hello@autenflo.com</a> par likh sakte hain.</p>
<h2>Cookies</h2>
<p>Hum analytics ke liye cookies use karte hain. Browser settings se aap ise rok sakte hain.</p>"""
    terms = """<p>Antim update: 12 November 2026</p>
<h2>Hamari service</h2>
<p>autenflo AI se business ke repetitive processes (reply, follow-up, entry, reminder, reports aur sambandhit kaam) sambhalta hai, jaisa aapke plan ya agreement me likha ho. Naye kaam ya add-on alag se tay hote hain.</p>
<h2>Charges</h2>
<p>Ek baar ka installation aur monthly charge plan ke hisaab se. Messaging platform aur API ke charges, AI usage aur domain jaise third-party kharche aapke apne account se jaate hain aur hamare charge me shamil nahi hain.</p>
<h2>AI aur uski seema</h2>
<p>AI kabhi-kabhi galat reply de sakta hai. Hum galat jawab ke rules aur insaan tak handover set karte hain aur replies par nazar rakhte hain, par poori guarantee nahi de sakte. Customer ko AI sahayak hone ki baat saaf dikhaai jaati hai.</p>
<h2>Aapki zimmedari</h2>
<p>Aap sahi jaankari (rate, offer, FAQ) dete hain, aur sirf un logon ko message bhejte hain jinhone sampark kiya ho ya jinki anumati ho. Platform ke niyam todne par account ban ho sakta hai, jiske liye hum zimmedar nahi honge.</p>
<h2>Data</h2>
<p>Aapke business aur customers ka data aapka hai. Hum use sirf service dene ke liye use karte hain.</p>
<h2>Band karna</h2>
<p>Koi lamba contract nahi. Aap [30 din ke notice] par service band kar sakte hain. Us mahine tak ka monthly charge lagta hai. [Refund ka niyam yahan likhein.]</p>
<h2>Seema aur kanoon</h2>
<p>Hamari zimmedari us mahine ke monthly charge tak seemit rahegi. Ye shartein Bharat ke kanoon ke adheen hain. [Vivad ke liye adhikar-kshetra yahan likhein.]</p>
<h2>Sampark</h2>
<p><a href="mailto:hello@autenflo.com">hello@autenflo.com</a></p>"""
    return [shell(U_PRIVACY, 'Privacy', 'Privacy Policy: aapka data, saaf shabdon me', privacy, 'Privacy Policy | autenflo', 'autenflo kaun si jaankari leta hai, kyun, aur kin ke saath share karta hai.'),
            shell(U_TERMS, 'Terms', 'Terms: kya milta hai, kya nahi, aur band kaise karein', terms, 'Terms of Service | autenflo', 'autenflo ki service, charges, AI ki seema aur cancellation ke niyam.')]


# ---------- home + training ----------
def _faq_ld(html):
    out = []
    for q, a in re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', html, re.S):
        strip = lambda t: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip()
        out.append({'@type': 'Question', 'name': strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}})
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': out} if out else None

def training_form(endpoint):
    """Training enquiry form. Same rules as the Contact form: without an endpoint it only opens the visitor's own WhatsApp or email app
    and says so; with an endpoint it shows success only after a 2xx response. Honeypot in both modes."""
    mode = 'endpoint' if endpoint else 'app'
    action = f' action="{E(endpoint, quote=True)}"' if endpoint else ''
    hidden = '<input type="hidden" name="form-name" value="training"><input type="hidden" name="_subject" value="AI Training enquiry">' if endpoint else ''
    hp = '<p class="ct-hp" aria-hidden="true"><label>Is field ko khali rakhein <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'
    if endpoint:
        buttons = '<button class="btn mag" type="submit">Sampark karein</button>'
        note = '<p class="ct-note">Hum aapki details sirf aapko jawab dene ke liye use karte hain. <a class="ul" href="/privacy-policy/">Privacy Policy</a> dekhein.</p>'
        nos = ''
    else:
        buttons = (f'<button class="btn wab" type="submit" data-app="wa">{WI}WhatsApp me details kholein</button>'
                   '<button class="btn ghost" type="button" data-app="mail">Email se bhejein</button>')
        note = ('<p class="ct-note"><b>Ye form aise kaam karta hai.</b> Ye kisi server se jura nahi hai. Button dabane par aapka WhatsApp ya email app aapki details ke saath khulta hai. '
                'Jab tak aap wahan send nahi dabate, hamare paas kuch nahi pahunchta. <a class="ul" href="/privacy-policy/">Privacy Policy</a> dekhein.</p>')
        nos = '<noscript><p class="ct-note">Is form ke liye JavaScript chahiye. Aap hello@autenflo.com par likh sakte hain ya WhatsApp par message kar sakte hain.</p></noscript>'
    netl = ' data-netlify="true" netlify-honeypot="bot-field"' if endpoint else ''
    return (f'<form id="training-form" class="ct-form" method="post"{action} data-mode="{mode}" data-endpoint="{E(endpoint, quote=True)}" data-wa="918849031907" data-mail="hello@autenflo.com"{netl}>{hidden}{hp}'
            '<label>Aapka naam<input name="name" required autocomplete="name"></label>'
            '<label>Institution ka naam aur type<input name="institution" required autocomplete="organization"></label>'
            '<label>Phone number<input name="phone" type="tel" required autocomplete="tel" inputmode="tel"></label>'
            '<label>Students ya staff ki sankhya <span class="ct-opt">(optional)</span><input name="count" inputmode="numeric"></label>'
            f'<div class="cta ct-btns">{buttons}</div><p class="ct-status" role="status" aria-live="polite" hidden></p>{note}{nos}</form>')

def home_training():
    hm = P5.home_main(DASH)
    page('index.html', P5.HOME_TITLE, P5.HOME_DESC, hm, P5.home_ld() + [_faq_ld(hm)], ('/assets/home.js',))
    CRT = [('Home', '/'), ('AI Training', U_TRAIN)]
    tr = R('training.html').replace('<div class="hv">', '<div class="hv"><div class="tart">' + LEARN + '</div>').replace('<div class="hl">', '<div class="hl">' + crumbs_html(CRT), 1)
    tu = SITE + U_TRAIN
    tld = [{'@context': 'https://schema.org', '@type': 'Service', 'name': 'AI Training for Schools, Colleges and Institutions', 'url': tu, 'serviceType': 'Live online AI training', 'provider': ORG,
            'description': 'Daily 1 ghante ki live online AI class, Hindi me, schools, colleges, ITIs, workplaces aur institutions ke liye.',
            'offers': [{'@type': 'Offer', 'name': n, 'price': pr, 'priceCurrency': 'INR', 'description': 'per month', 'url': tu} for n, pr in (('Schools', '6999'), ('Colleges', '9999'), ('Others', '8999'))]}]
    tr = re.sub(r'<form name="training".*?</form>', lambda m: training_form(FORM_ENDPOINT), tr, flags=re.S)
    page(fp(U_TRAIN), 'AI Training for Schools, Colleges & ITIs | autenflo', 'Daily 1 ghante ki live online AI class: Schools ₹6,999, Colleges ₹9,999, Others ₹8,999 per month. ITIs, workplaces aur institutions ke liye.', tr, tld, ('/assets/training.js',), crumbs=CRT, **HL)
    return [SITE + '/', tu]


def about_contact():
    m, CR = P5.about_main()
    page(fp(U_ABOUT), P5.ABOUT_TITLE, P5.ABOUT_DESC, m, P5.about_ld(), crumbs=CR)
    m, CR = P5.contact_main(FORM_ENDPOINT)
    page(fp(U_CONTACT), P5.CONTACT_TITLE, P5.CONTACT_DESC, m, P5.contact_ld(), ('/assets/contact.js',), crumbs=CR)



# ---------- hub pages (real lists; noindex until the owning phase sets HUBS[key]['noindex'] = False) ----------
def _card(href, name, kicker, text, status=None, demo=None):
    return (f'<a class="cc glass" href="{href}"' + (f' {DM.trigger(demo)}' if demo else '') + f'><div><h3>{PL.card_title(href, name)}</h3>' + (f'<p class="pi">{E(kicker)}</p>' if kicker else '')
            + f'<p>{E(text)}</p>' + (f'<span class="tg2">{E(status)}</span>' if status else '') + ('<span class="cc-go">Try the live demo →</span>' if demo else '') + '</div></a>')
def _cta(h, p):
    return f'<div class="glass fin2"><div><h2>{h}</h2>' + f'</div><a class="btn" href="{D.U_DEMO}">Book a Demo</a></div>'
def _table(caption, head, rows):
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tw"><table class="tbl"><caption class="eyebrow">{caption}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
def _links(items): return ', '.join(f'<a href="{u}">{E(t)}</a>' for u, t in items)
def _hub_shell(key, eyebrow, h1, lead, answer, body, cta, title, desc, ld_items):
    url = '/' + key + '/'
    CR = [('Home', '/'), (eyebrow, url)]
    main = (f'<main id="top"><section class="chero"><div class="wrap">{crumbs_html(CR)}<span class="eyebrow">{eyebrow}</span><h1 class="h1s">{h1}</h1><p class="lead">{lead}</p>'
            f'</div></section>{body}'
            f'<section class="sec"><div class="wrap">{cta}</div></section></main>')
    ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', '@id': SITE + url, 'url': SITE + url, 'name': title, 'description': desc, 'inLanguage': 'en',
           'isPartOf': {'@id': SITE + '/#website'},
           'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'url': SITE + u} for i, (n, u) in enumerate(ld_items, 1)]}}]
    return page(fp(url), title, desc, main, ld, crumbs=CR, noindex=HUBS[key]['noindex'])
_subp = lambda t: f'<p class="sub">{t}</p>' if t else ''
_sec = lambda eyebrow, h2, inner, sub='': f'<section class="sec"><div class="wrap"><span class="eyebrow">{eyebrow}</span><h2 class="wide">{h2}</h2>{_subp(sub)}{inner}</div></section>'

def products_hub():
    cards = ''.join(_card(u_product(p['slug']), p['name'], p['industry'], p['purpose'], p['status'], demo=p['slug']) for p in PRODUCTS)
    rows = [[f'<a href="{u_product(p["slug"])}">{p["name"]}</a>', f'<a href="{D.u_industry(p["industry_slug"])}">{E(p["industry"])}</a>',
             _links((u_solution(s['slug']), s['name']) for s in SOLUTIONS if s['product'] == p['slug'])] for p in PRODUCTS]
    body = _sec('The product line', 'One product for each industry.', f'<div class="cgrid">{cards}</div>')
    return _hub_shell('products', 'Products', 'Operations software, one product for each industry.',
        'autenflo builds connected products that help a team organise operations, coordinate work, automate repetitive tasks and see what is happening.',
        'autenflo has eight products: Enroll, Supply, Estate, Care, Cargo, Fleet, Works and Talent. Each is built for one industry and covers its day-to-day workflows. '
        'All eight have an interactive demo on their own page.',
        body, _cta('See the product for your industry.', ''),
        'Autenflo Products: Enroll, Supply, Estate, Care & More',
        'Eight autenflo products for eight industries: Enroll, Supply, Estate, Care, Cargo, Fleet, Works and Talent. See what each covers and how they connect.',
        [(p['name'], u_product(p['slug'])) for p in PRODUCTS])

def industries_hub():
    cards = ''.join(_card(D.u_industry(i['slug']), i['name'], f'Product: {PROD_BY_SLUG[i["product"]]["name"]}', i['blurb']) for i in INDUSTRIES)
    rows = [[f'<a href="{D.u_industry(i["slug"])}">{E(i["name"])}</a>', f'<a href="{u_product(i["product"])}">{PROD_BY_SLUG[i["product"]]["name"]}</a>',
             _links((u_solution(s['slug']), s['name']) for s in SOLUTIONS if s['industry_slug'] == i['slug'])] for i in INDUSTRIES]
    body = (_sec('Eight industries', 'Find your industry.', f'<div class="cgrid">{cards}</div>')
            + _sec('Industry to product', 'Which product and workflows apply.', _table('Industries, their product and workflows', ['Industry', 'Product', 'Workflows'], rows)))
    return _hub_shell('industries', 'Industries', 'Eight industries, each with its own operations product.',
        'Every industry runs on different workflows. Pick yours to see the problems we focus on and the product built for them.',
        'autenflo serves eight industries: education and training, wholesale and distribution, real estate, healthcare, export and international trade, logistics and transportation, manufacturing, and recruitment and staffing. Each industry has one product and a set of workflow solutions, and each page links to both.',
        body, _cta('Not sure which industry fits?', ''),
        'Industries We Serve | Autenflo Operations Software',
        'Browse the eight industries Autenflo serves, the operations problems we focus on in each, and the product, solutions and sample workflows built for them.',
        [(i['name'], D.u_industry(i['slug'])) for i in INDUSTRIES])

def solutions_hub():
    blocks = ''
    for i in INDUSTRIES:
        cards = ''.join(_card(u_solution(s['slug']), s['name'], None, s['blurb']) for s in SOLUTIONS if s['industry_slug'] == i['slug'])
        blocks += (f'<section class="sec"><div class="wrap"><h2 class="wide"><a href="{D.u_industry(i["slug"])}">{E(i["name"])}</a></h2>'
                   f'<div class="cgrid">{cards}</div></div></section>')
    return _hub_shell('solutions', 'Solutions', 'Solutions for the workflows that slow teams down.',
        'A solution page covers one stage of a workflow, such as admissions, order tracking or proof of delivery, and shows how the product handles it.',
        'autenflo has 20 workflow solutions across eight industries. Each solution page focuses on one stage of a workflow, for example admission management, retailer order management or placement management, and links up to the product and the industry it belongs to, so you can follow the path.',
        blocks, _cta('Start from the workflow that hurts most.', ''),
        'Operations Solutions by Workflow and Industry | Autenflo',
        'Twenty workflow solutions across eight industries, from admission management to proof of delivery and placements. Find the workflow you want to fix.',
        [(s['name'], u_solution(s['slug'])) for s in SOLUTIONS])

def resources_hub():
    gcard = lambda r: _card(u_resource(r['slug']), r['title'], r['kind'], GD[r['slug']]['desc'])
    by = lambda *kinds: ''.join(gcard(r) for r in RESOURCES if r['kind'] in kinds)
    gl = _card(U_SOLUTIONS, 'All solution pages', '20 workflows', 'One page for each stage of a workflow.')
    bcards = ''.join(_card(D.u_blog_category(c['slug']), c['name'], f'Blog · Hinglish · {len(CAT_POSTS[c["slug"]])} articles', c['blurb']) for c in LIVE_CATS)
    bcards += _card(U_BLOG, 'All blog articles', f'Blog · Hinglish · {len(POSTS)} articles', 'The full list.')
    body = (_sec('Workflow guides', 'Start from the workflow.', f'<div class="cgrid">{by("Workflow guide")}{gl}</div>')
            + _sec('Business operations guides', 'Choose, check and protect.', f'<div class="cgrid">{by("Operations guide")}</div>')
            + _sec('Automation explainers', 'What it is, and what it is not.', f'<div class="cgrid">{by("Explainer", "Automation explainer")}</div>')
            + _sec('Blog by industry', 'Articles in Hinglish.', f'<div class="cgrid">{bcards}</div>')
            + _sec('Training', 'AI training for schools and colleges.', f'<div class="cgrid">{_card(U_TRAIN, "AI training for schools and colleges", "Live online classes", "For students and staff.")}</div>'))
    return _hub_shell('resources', 'Resources', 'Guides for running operations with software.',
        'Practical reading for owners and operations leads: how to choose a first workflow, compare spreadsheets with software and evaluate vendors.',
        'This hub gathers autenflo guides by industry, workflow, operations topic and automation, with illustrative scenarios and the Hinglish blog. Six original English guides cover choosing a first workflow, spreadsheets versus software, WhatsApp, data handling, vendor evaluation and automation limits.',
        body, _cta('Want help applying a guide?', ''),
        'Autenflo Resources: Practical Guides on Operations Software',
        'Guides by industry and workflow, six original guides on choosing, evaluating and running operations software, plus scenarios and the Hinglish blog.',
        [(r['title'], u_resource(r['slug'])) for r in RESOURCES])

def not_found():
    main = ('<main id="top" class="sec"><div class="wrap"><span class="eyebrow">404</span><h1 class="h1s">This page is not available.</h1>'
            f'<div class="cta"><a class="btn" href="/">Go to home</a><a class="btn ghost" href="{U_PRODUCTS}">Products</a><a class="btn ghost" href="{U_INDUSTRIES}">Industries</a></div></div></main>')
    page('404.html', 'Page Not Found or Removed | Autenflo Business Software', 'This page is not available. It may have moved or been removed. Go to the autenflo home page or browse our products, industries and solutions.', main, noindex=True)



# ---------- product pages (spec: docs/PRODUCT_SPEC.md; copy: products_data.py; dashboards: dash_data.py) ----------
def _wk(t): return len(re.sub(r'<[^>]+>', ' ', t).split())
def _plist(items, cls): return f'<ul class="{cls}">' + ''.join(items) + '</ul>'

GUARD = {
    'enroll': 'Enroll is for admissions and student follow-up, not a learning management system.',
    'supply': 'Supply does not replace your accounting software or inventory ERP.',
    'estate': 'Estate manages leads and visits; it gives no legal or financial advice.',
    'care': 'Care covers administrative operations only, with no clinical decisions, and treats patient data as high priority.',
    'cargo': 'Cargo coordinates people and papers; it does not promise legal or customs compliance.',
    'fleet': 'Fleet organises dispatch and delivery proof; it has no GPS tracking.',
    'works': 'Works tracks production work; it does not replace your ERP or MRP.',
    'talent': 'Talent manages hiring work; it is not an HRMS or payroll system.',
}

def product_page(p):
    slug, name, ind = p['slug'], p['name'], p['industry']
    d, url = PD[slug], u_product(slug)
    CR = [('Home', '/'), ('Products', U_PRODUCTS), (name, url)]
    assert 50 <= len(d['title']) <= 60 and 140 <= len(d['desc']) <= 155 and 40 <= _wk(d['answer']) <= 60, slug
    notice = f'<p class="pd-notice">{E(GUARD[slug])}</p>'
    hero = (f'<section class="chero pd-hero"><div class="wrap">{crumbs_html(CR)}<div class="pd-logo">{PL.full(slug, "lg", lazy=False)}</div><span class="eyebrow">The {E(ind)} operations system to have first</span><h1 class="h1s pd-h1">{E(d["h1"])}</h1>'
            f'<p class="lead">{E(d.get("lead") or p["purpose"])}</p><div class="cta"><a class="btn" href="{D.U_DEMO}">Book a Demo</a><a class="btn ghost" href="#dashboard">See the dashboard</a>'
            f'<span class="tg2 pd-badge">Interactive demo</span></div>{notice}</div></section>')
    caps = _sec('Capabilities', f'What {name} covers.', '<div class="pd-caps">' + ''.join(f'<div class="glass pd-p"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in d['caps'][:6]) + '</div>')
    dash = (f'<section class="sec pd-dash" id="dashboard"><div class="wrap"><span class="eyebrow">Dashboard preview</span><h2 class="wide">Open {name}.</h2>'
            f'{DM.frame(slug)}</div></section>')
    flow = ''.join(f'<li><span class="pd-n" aria-hidden="true">{i}</span><div class="pd-b"><h3>{E(t)}</h3><p>{E(w)} {E(o)}</p></div></li>' for i, (t, w, a_, o) in enumerate(d['stages'][:6], 1))
    who = _sec('Who it is for', f'Teams that use {name}.', '<div class="pd-prob">' + ''.join(f'<div class="glass pd-p"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in d['who'][:4]) + '</div>')
    work = _sec('How it works', f'The {name} workflow.', f'<ol class="pd-flow">{flow}</ol>')
    faq_html = '<div class="pd-faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in d['faq'][:5]) + '</div>'
    faq = _sec('FAQ', f'Questions about {name}.', faq_html)
    sols = [(u_solution(s['slug']), s['name']) for s in SOLUTIONS if s['product'] == slug]
    li = lambda items: ''.join(f'<li><a class="ul" href="{u}">{E(t)}</a></li>' for u, t in items)
    rel = _sec('Related', f'More around {name}.',
               f'<div class="pd-rel"><div class="glass pd-p"><h3>Industry</h3><ul class="sl">{li([(D.u_industry(p["industry_slug"]), ind)])}</ul></div>'
               f'<div class="glass pd-p"><h3>Solutions</h3><ul class="sl">{li(sols)}</ul></div></div>')
    cta = f'<section class="sec"><div class="wrap">{_cta(f"See {name} on your own workflow.", "")}</div></section>'
    main = f'<main id="top">{hero}{who}{caps}{dash}{work}{faq}{rel}{cta}</main>'
    words = _wk(re.sub(r'<section class="sec pd-dash".*?</section>', '', main, flags=re.S))
    assert words >= 300, f'{slug}: only {words} visible words'
    sw = {'@context': 'https://schema.org', '@type': 'SoftwareApplication', '@id': SITE + url + '#software', 'name': name, 'applicationCategory': 'BusinessApplication',
          'description': d['desc'], 'url': SITE + url, 'image': SITE + PL.src(slug), 'provider': {'@id': SITE + '/#organization'}}
    page(fp(url), d['title'], d['desc'], main, [sw, _faq_ld(main)], crumbs=CR)
    return words

def product_pages():
    return {p['slug']: product_page(p) for p in PRODUCTS if p['slug'] in PD}

def industry_page(i):
    slug, name = i['slug'], i['name']
    d, url, p = IN[slug], D.u_industry(slug), PROD_BY_SLUG[i['product']]
    pname, low = p['name'], d['short']
    CR = [('Home', '/'), ('Industries', D.U_INDUSTRIES), (name, url)]
    sols = [s for s in SOLUTIONS if s['industry_slug'] == slug]
    assert 50 <= len(d['title']) <= 60 and 140 <= len(d['desc']) <= 155 and 40 <= _wk(d['answer']) <= 60, slug
    assert set(d['solutions']) == {s['slug'] for s in sols}, slug
    cards = lambda items, wrap, card: f'<div class="{wrap}">' + ''.join(f'<div class="{card}"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in items) + '</div>'
    hero = (f'<section class="chero pd-hero"><div class="wrap">{crumbs_html(CR)}<span class="eyebrow">{E(name)}</span><h1 class="h1s pd-h1">{E(d["h1"])}</h1>'
            f'<p class="lead">{E(d["lead"])}</p><div class="cta"><a class="btn" href="{D.U_DEMO}">Book a Demo</a><a class="btn ghost" href="#processes">See the processes</a></div></div></section>')
    chal = _sec('Challenges', f'Where {low} operations get stuck.', cards(d['challenges'][:4], 'pd-prob', 'glass pd-p'))
    procs = ''.join(f'<div class="in-proc glass"><h3>{E(t)}</h3><ol>' + ''.join(f'<li><b>{E(a)}</b><span>{E(b)}</span></li>' for a, b in steps) + '</ol></div>'
                    for t, intro, steps in d['processes'])
    proc = f'<section class="sec" id="processes"><div class="wrap"><span class="eyebrow">Processes</span><h2 class="wide">Core {low} processes.</h2><div class="in-procs">{procs}</div></div></section>'
    covers = ''.join(f'<li><b>{E(a)}:</b> {E(b)}.</li>' for a, b in d['covers'])
    fit = _sec('Product', f'{pname} for {d["audience"]}.',
               f'<div class="in-fit glass"><div><div class="plg-row">{PL.full(p["slug"])}</div><span class="tg2">{E(p["status"])}</span><p>{E(d["fit"])}</p><p class="pd-notice">{E(d["limit"])}</p><p><a class="btn ghost" href="{u_product(p["slug"])}">Explore {pname}</a></p></div>'
               f'<div><h3>What {pname} covers</h3><ul class="sl">{covers}</ul></div></div>')
    li = lambda u, t: f'<li><a class="ul" href="{u}">{E(t)}</a></li>'
    sl = ''.join(li(u_solution(s_['slug']), s_['name']) for s_ in sols)
    rel = _sec('Solutions', f'{low.capitalize()} workflow solutions.', f'<div class="in-rel"><div class="glass pd-p"><ul class="in-links">{sl}</ul></div></div>')
    faq = _sec('FAQ', f'Questions about {low} operations.', '<div class="pd-faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in d['faq'][:5]) + '</div>')
    cta = f'<section class="sec"><div class="wrap">{_cta(E(d["cta"][0]), "")}</div></section>'
    dmb = DM.band(p['slug'], f'Open {pname} and click through a working day.', '')
    main = f'<main id="top">{hero}{chal}{proc}{fit}{dmb}{rel}{faq}{cta}</main>'
    wp = {'@context': 'https://schema.org', '@type': 'WebPage', '@id': SITE + url, 'url': SITE + url, 'name': d['title'], 'description': d['desc'], 'inLanguage': 'en',
          'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@type': 'Thing', 'name': name}}
    page(fp(url), d['title'], d['desc'], main, [wp, _faq_ld(main)], crumbs=CR)
    return _wk(main)

def industry_pages():
    return {i['slug']: industry_page(i) for i in INDUSTRIES}

def solution_page(s):
    slug = s['slug']
    d, url, p, ind = SD[slug], u_solution(slug), PROD_BY_SLUG[s['product']], D.IND_BY_SLUG[s['industry_slug']]
    pname, topic = p['name'], d['topic']
    CR = [('Home', '/'), ('Solutions', D.U_SOLUTIONS), (s['name'], url)]
    assert 50 <= len(d['title']) <= 60 and 140 <= len(d['desc']) <= 155 and 40 <= _wk(d['answer']) <= 60, slug
    assert 6 <= len(d['steps']) <= 8, slug
    assert d['asset']['h'].startswith('Sample ') and all(len(r) == len(d['asset']['cols']) for r in d['asset']['rows']), slug
    hero = (f'<section class="chero pd-hero"><div class="wrap">{crumbs_html(CR)}<span class="eyebrow">{E(ind["name"])}</span><h1 class="h1s pd-h1">{E(d["h1"])}</h1>'
            f'<p class="lead">{E(d.get("hook") or d["answer"])}</p></div></section>')
    steps = ''.join(f'<li id="step-{n}"><span class="pd-n" aria-hidden="true">{n}</span><div class="pd-b"><h3>{E(t)}</h3><p>{E(what)}</p></div></li>'
                    for n, (t, who, what) in enumerate(d['steps'], 1))
    flow = _sec('Steps', f'The {topic} workflow.', f'<ol class="pd-flow so-flow">{steps}</ol>')
    a = d['asset']
    thead = ''.join(f'<th scope="col">{E(c)}</th>' for c in a['cols'])
    tbody = ''.join(f'<tr><th scope="row">{E(r[0])}</th>' + ''.join(f'<td data-label="{E(h_, quote=True)}">{E(c)}</td>' for h_, c in zip(a['cols'][1:], r[1:])) + '</tr>' for r in a['rows'][:4])
    asset = _sec('Template', E(a['h']) + '.', f'<div class="tw so-asset" tabindex="0" role="region" aria-label="{E(a["h"], quote=True)}"><table class="tbl"><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table></div>')
    fit = _sec('Product', f'{pname} and {topic}.', f'<div class="glass so-fit"><div class="plg-row">{PL.full(p["slug"])}</div><span class="tg2">{E(p["status"])}</span><p>{E(d["fit"])}</p><p class="pd-notice">{E(d["limit"])}</p>'
               f'<p><a class="btn ghost" href="{u_product(p["slug"])}">View {pname}</a></p></div>')
    faq = _sec('FAQ', f'{topic[0].upper() + topic[1:]} questions.', '<div class="pd-faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(x)}</p></details>' for q, x in d['faq'][:4]) + '</div>')
    li = lambda u, t: f'<li><a class="ul" href="{u}">{E(t)}</a></li>'
    rs = ''.join(li(u_solution(k), D.SOL_BY_SLUG[k]['name']) for k, why in d['related'][:3])
    core = li(D.u_industry(ind['slug']), ind['name'] + ' industry') + li(u_product(p['slug']), pname + ' product')
    rel = _sec('Related', f'Beyond {topic}.', f'<div class="pd-rel"><div class="glass pd-p"><h3>Related solutions</h3><ul class="in-links">{rs}</ul></div>'
               f'<div class="glass pd-p"><h3>Industry and product</h3><ul class="in-links">{core}</ul></div></div>')
    cta = f'<section class="sec"><div class="wrap">{_cta(E(d["cta"][0]), "")}</div></section>'
    sv = DM.SOL_VIEW[slug]
    dmb = DM.band(p['slug'], f'See {topic} inside {pname}.', '', view=sv, label=f'Open {pname} on {DM.view_label(p["slug"], sv)}')
    main = f'<main id="top">{hero}{flow}{dmb}{asset}{fit}{faq}{rel}{cta}</main>'
    howto = {'@context': 'https://schema.org', '@type': 'HowTo', '@id': SITE + url + '#howto', 'name': d['h1'], 'description': d['answer'], 'inLanguage': 'en',
             'step': [{'@type': 'HowToStep', 'position': n, 'name': t, 'text': f'{who}: {what}', 'url': f'{SITE}{url}#step-{n}'} for n, (t, who, what) in enumerate(d['steps'], 1)]}
    page(fp(url), d['title'], d['desc'], main, [howto, _faq_ld(main)], crumbs=CR)
    return _wk(main)

def solution_pages():
    return {s['slug']: solution_page(s) for s in SOLUTIONS if s['slug'] in SD}



# ---------- resources: guides (Phase 9B) ----------
_GTOK = re.compile(r'\{([pisg]):([a-z0-9-]+)\}')
def _lc(t): return t if t.startswith('WhatsApp') else t[0].lower() + t[1:]
def _gtok(m):
    k, slug = m.group(1), m.group(2)
    if k == 'p': u, t = u_product(slug), PROD_BY_SLUG[slug]['name']
    elif k == 'i': u, t = D.u_industry(slug), D.IND_BY_SLUG[slug]['name']
    elif k == 's': u, t = u_solution(slug), D.SOL_BY_SLUG[slug]['name']
    else: u, t = u_resource(slug), GREF[slug]
    return f'<a class="ul" href="{u}">{E(t)}</a>'
def _gtxt(t): return _GTOK.sub(_gtok, E(t))
_slug = lambda t: re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def guide_page(r):
    slug, d = r['slug'], GD[r['slug']]
    url = u_resource(slug)
    CR = [('Home', '/'), ('Resources', U_RESOURCES), (r['short'], url)]
    assert 50 <= len(d['title']) <= 60 and 140 <= len(d['desc']) <= 155 and 40 <= _wk(d['answer']) <= 60, slug
    assert 4 <= len(d['faq']) <= 6 and len(d['products']) >= 2 and len(d['industries']) >= 2 and len(d['solutions']) >= 2, slug
    def body(items):
        out = ''
        for it in items:
            if isinstance(it, str): out += f'<p>{_gtxt(it)}</p>'
            elif it[0] in ('ul', 'ol'): out += f'<{it[0]}>' + ''.join(f'<li>{_gtxt(x)}</li>' for x in it[1]) + f'</{it[0]}>'
            elif it[0] == 'table': out += _table('Summary', [E(h) for h in it[1]], [[_gtxt(c) for c in row] for row in it[2]]).replace('class="tw"', 'class="tw gd-tw"')
        return out
    hero = (f'<section class="chero gd-hero"><div class="wrap">{crumbs_html(CR)}<span class="eyebrow">{E(r["kind"])}</span>'
            f'<h1 class="h1s">{E(d["h1"])}</h1><p class="gd-meta">By autenflo · Published and last reviewed {E("30 November 2026")}</p>'
            f'<div class="glass ans"><b>Short answer</b><p>{E(d["answer"])}</p></div></div></section>')
    secs = ''.join(f'<section class="sec gd-sec" id="{_slug(x["h"])}"><div class="wrap gd-body"><h2>{E(x["h"])}</h2>{body(x["b"])}</div></section>' for x in d['sections'])
    faq = _sec('FAQ', 'Questions about this guide.', '<div class="pd-faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in d['faq']) + '</div>')
    li = lambda u, t: f'<li><a class="ul" href="{u}">{E(t)}</a></li>'
    box = lambda h, items: f'<div class="glass pd-p"><h3>{h}</h3><ul class="in-links">{"".join(items)}</ul></div>'
    more = [li(u_resource(k), next(x['short'] for x in RESOURCES if x['slug'] == k)) for k in d['related']] + [li(U_RESOURCES, 'All resources')]
    rel = _sec('Related', f'Explore further: {r["short"]}.', '<div class="pd-rel">'
        + box('Products', [li(u_product(k), PROD_BY_SLUG[k]['name'] + ' · ' + PROD_BY_SLUG[k]['industry']) for k, _n in d['products']])
        + box('Industries', [li(D.u_industry(k), D.IND_BY_SLUG[k]['name']) for k, _n in d['industries']])
        + box('Solution pages', [li(u_solution(k), D.SOL_BY_SLUG[k]['name']) for k, _n in d['solutions']])
        + box('More guides', more) + '</div>')
    cta = f'<section class="sec"><div class="wrap">{_cta(E(d["cta"][0]), "")}</div></section>'
    main = f'<main id="top">{hero}{secs}{faq}{rel}{cta}</main>'
    art = {'@context': 'https://schema.org', '@type': 'Article', '@id': SITE + url + '#article', 'mainEntityOfPage': {'@type': 'WebPage', '@id': SITE + url},
           'headline': d['h1'], 'description': d['desc'], 'inLanguage': 'en', 'datePublished': TODAY, 'dateModified': TODAY,
           'author': {'@type': 'Organization', 'name': 'autenflo', 'url': SITE}, 'publisher': {'@type': 'Organization', 'name': 'autenflo', 'url': SITE, 'logo': {'@type': 'ImageObject', 'url': SITE + '/logo.png'}},
           'image': SITE + '/og.png', 'articleSection': r['kind'], 'isPartOf': {'@id': SITE + '/#website'}}
    page(fp(url), d['title'], d['desc'], main, [art, _faq_ld(main)], crumbs=CR, og='article')
    return _wk(main)

def guide_pages():
    assert set(GD) == {r['slug'] for r in RESOURCES}
    return {r['slug']: guide_page(r) for r in RESOURCES}

# ---------- registry-driven outputs ----------
def _is_noindex(u):
    return any(u == SITE + '/' + p.replace('index.html', '').lstrip('/') for p in NOINDEX)

_DM = re.compile(r'("dateModified":\s*")[^"]*(")')
def finalize_dates():
    """Accurate lastmod. lastmod.json (kept in generator/) stores a content hash and the date each page last changed.
    A page unchanged since the last build keeps its date; a changed or new page gets TODAY.
    The Article/BlogPosting dateModified inside the page is set to the same date, so schema and sitemap agree."""
    mp = os.path.join(HERE, 'lastmod.json')
    old = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else {}
    new, dates = {}, {}
    for u in PAGES:
        rel = u[len(SITE):]
        if rel.endswith('/'): rel += 'index.html'
        fp_ = os.path.join(OUT, rel.lstrip('/'))
        html = open(fp_, encoding='utf-8').read()
        h = hashlib.sha256(_DM.sub(r'\1\2', html).encode('utf-8')).hexdigest()[:16]
        d = old[u]['date'] if u in old and old[u]['hash'] == h else TODAY
        new[u] = {'hash': h, 'date': d}; dates[u] = d
        if '"dateModified"' in html:
            open(fp_, 'w', encoding='utf-8').write(_DM.sub(lambda m: m.group(1) + d + m.group(2), html))
    json.dump(new, open(mp, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    return dates

def write_seo_files():
    urls = [u for u in PAGES if not _is_noindex(u)]
    LM = finalize_dates()
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc><lastmod>{LM[u]}</lastmod></url>' for u in urls) + '</urlset>')
    bots = ['Googlebot', 'Bingbot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'anthropic-ai', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot-Extended', 'CCBot']
    write('robots.txt', ''.join(f'User-agent: {b}\nAllow: /\nDisallow: /404.html\nDisallow: /assets/demos/\n\n' for b in bots) + f'User-agent: *\nAllow: /\nDisallow: /404.html\nDisallow: /assets/demos/\n\nSitemap: {SITE}/sitemap.xml\n')
    head = ('# autenflo\n\n> autenflo is a software company. Tagline: "Business Operations, Automated." It builds connected, industry-specific products that help businesses '
            'organise operations, coordinate teams, automate repetitive work and improve visibility. Product line: Enroll (Education & Training), Supply (Wholesale & Distribution), '
            'Estate (Real Estate), Care (Healthcare), Cargo (Export & International Trade), Fleet (Logistics & Transportation), Works (Manufacturing) and Talent (Recruitment & Staffing). '
            'Contact: hello@autenflo.com.\n\n')
    def sect(title, pred, full=True):
        lines = ''.join(f'- [{PAGES[u][0]}]({u})' + (f': {PAGES[u][1]}' if full else '') + '\n' for u in urls if pred(u[len(SITE):]))
        return f'## {title}\n\n{lines}\n' if lines else ''
    fam = lambda pre: (lambda p: p.startswith(pre))
    groups = [('Main pages', lambda p: p in ('/', U_ABOUT, U_CONTACT, U_TRAIN)), ('Products', fam('/products/')), ('Industries', fam('/industries/')),
              ('Solutions', fam('/solutions/')), ('Resources', fam('/resources/')),
              ('Blog index and categories', lambda p: p == U_BLOG or p.startswith('/blog/category/')),
              ('Blog articles (Hinglish)', lambda p: p.startswith('/blog/') and p != U_BLOG and not p.startswith('/blog/category/')),
              ('Policies', lambda p: p in (U_PRIVACY, U_TERMS))]
    sections = ''.join(sect(t, f) for t, f in groups)
    short = ''.join(sect(t, f, False) for t, f in groups if not t.startswith('Blog articles'))
    write('llms.txt', head + short + f'## Full version\n\n- [llms-full.txt]({SITE}/llms-full.txt): all indexable pages with descriptions.\n')
    scope = ('## Scope and limits\n\n'
             '- Product demos are interactive and use simulated data.\n'
             '- Supply does not replace accounting or inventory ERP. Care covers administrative operations only, with no clinical decisions. Cargo does not promise automatic legal or customs compliance. '
             'Fleet makes no GPS tracking claims. Works does not replace ERP or MRP. Talent is not an HRMS or payroll system.\n'
             '- Blog articles are written in Hinglish (Hindi in Latin script); all other pages are in English.\n\n')
    write('llms-full.txt', head + scope + sections + f'## Files\n\n- [sitemap.xml]({SITE}/sitemap.xml)\n- [llms.txt]({SITE}/llms.txt)\n')

def write_redirects():
    built = {u[len(SITE):] for u in PAGES}
    files, rules = redirects.build_all(URL_ROWS, built)
    write('_redirects', files['_redirects']); write('.htaccess', files['.htaccess'])
    open(os.path.join(HERE, 'redirect-map.csv'), 'w', encoding='utf-8').write(files['redirect-map.csv'])
    return len(rules)

README = """autenflo deploy folder (generated). Do not edit by hand.
Rebuild: cd generator && python3 build_site.py
Checks: python3 docs/tools/check_site.py --phase 11
Hosting: _redirects for Netlify or Cloudflare Pages (410 lines are Netlify only); .htaccess for Apache.
After deploying, submit sitemap.xml in Google Search Console.
Before going live: fill the [ ] placeholders in Terms and get Privacy and Terms reviewed by a lawyer.
"""

if __name__ == '__main__':
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT + '/assets')
    write('assets/style.css', R('global.css') + '\n' + R('extra.css'))
    write('assets/site.js', 'var y=document.getElementById("yr");if(y)y.textContent=new Date().getFullYear();document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href*=\'wa.me\']");if(a&&window.gtag)gtag("event","whatsapp_click",{page_path:location.pathname,link_text:(a.textContent||"").trim().slice(0,40)})});var mi=[].slice.call(document.querySelectorAll(".mi"));function mc(x){mi.forEach(function(m){if(m!==x){m.classList.remove("open");m.querySelector(".mt").setAttribute("aria-expanded","false")}})}mi.forEach(function(m){var b=m.querySelector(".mt");b.addEventListener("click",function(e){var o=(matchMedia("(hover:hover)").matches&&e.detail>0)?true:!m.classList.contains("open");mc(m);m.classList.toggle("open",o);b.setAttribute("aria-expanded",o)});m.addEventListener("mouseenter",function(){if(matchMedia("(hover:hover)").matches){mc(m);m.classList.add("open");b.setAttribute("aria-expanded","true")}});m.addEventListener("mouseleave",function(){if(matchMedia("(hover:hover)").matches){m.classList.remove("open");b.setAttribute("aria-expanded","false")}});m.addEventListener("focusout",function(e){if(!m.contains(e.relatedTarget)){m.classList.remove("open");b.setAttribute("aria-expanded","false")}})});document.addEventListener("keydown",function(e){if(e.key==="Escape")mc(null)});document.addEventListener("click",function(e){if(!e.target.closest(".mi"))mc(null)});var f=document.querySelector("form[name=contact]");if(f)f.addEventListener("submit",function(){if(window.gtag)gtag("event","form_submit",{page_path:location.pathname})});')
    write('assets/home.js', R('home.js'))
    write('assets/ux.js', R('ux.js'))
    DM.write_all(write, R('demo-drawer.js'))
    write('assets/contact.js', R('contact.js'))
    write('assets/training.js', R('training.js'))
    shutil.copy(os.path.join(HERE, 'og.png'), os.path.join(OUT, 'og.png'))
    shutil.copytree(os.path.join(HERE, PL.DIR), os.path.join(OUT, 'assets', 'logos'))
    shutil.copytree(os.path.join(HERE, 'blog_images'), os.path.join(OUT, 'assets', 'blog'))
    for lg in ('logo.png', 'logo.webp', 'favicon.png', 'favicon.ico'):
        if os.path.exists(os.path.join(HERE, lg)): shutil.copy(os.path.join(HERE, lg), os.path.join(OUT, lg))
    home_training(); about_contact(); blog_pages(); trust_pages()
    IWORDS = industry_pages()
    SWORDS = solution_pages()
    RWORDS = guide_pages()
    WORDS = product_pages(); products_hub(); industries_hub(); solutions_hub(); resources_hub(); not_found()
    write_seo_files()
    nred = write_redirects()
    write('README.txt', README)
    print('product pages visible words (excl. dashboard):', WORDS)
    print('industry pages visible words (all of main):', IWORDS)
    print('solution pages visible words:', SWORDS)
    print('guide pages visible words:', RWORDS)
    print(len(PAGES), 'pages,', len(PAGES) - len(NOINDEX), 'indexable,', nred, 'redirect/gone rules')
