"""Interactive product demos.

Each product has one standalone app in generator/demos/<slug>.html (simulated data, labelled
"Interactive demo" and "Illustrative sample data"). The build copies them to /assets/demos/<slug>.html
and the site shows them in three ways:
  1. a side drawer (assets/demo-drawer.js) opened from any [data-demo] link or button,
  2. an inline frame (frame()) on product pages and in the homepage showcase,
  3. a launcher band (band()) on industry and solution pages.
Same-origin iframes only: no network calls, no storage, no new dependencies.
"""
import os, re, json
from html import escape as E
from site_data import PRODUCTS, u_product
import product_logos as PL

HERE = os.path.dirname(os.path.abspath(__file__))
DEMO_DIR = os.path.join(HERE, 'demos')
OUT = 'assets/demos'
BY = {p['slug']: p for p in PRODUCTS}


def _src(slug):
    return open(os.path.join(DEMO_DIR, slug + '.html'), encoding='utf-8').read()


def _views(slug):
    m = re.search(r'var D=(\{.*?\}),S=\{', _src(slug), re.S)
    return [(n[0], n[1]) for n in json.loads(m.group(1))['nav']]


VIEWS = {p['slug']: _views(p['slug']) for p in PRODUCTS}

# Which view of the product app each solution page opens on.
SOL_VIEW = {
    'admission-management': 'adm', 'student-fee-follow-up': 'fee', 'student-retention-engagement': 'stu',
    'retailer-order-management': 'ord', 'distributor-sales-management': 'dea', 'outstanding-payment-collection': 'dea',
    'real-estate-lead-management': 'lea', 'site-visit-management': 'inv',
    'clinic-appointment-management': 'app', 'patient-follow-up': 'rec',
    'export-order-management': 'shp', 'export-document-coordination': 'doc', 'buyer-enquiry-management': 'enq',
    'vehicle-dispatch-management': 'trp', 'proof-of-delivery-management': 'trp',
    'production-workflow-management': 'wo', 'job-work-tracking': 'mat',
    'candidate-interview-management': 'can', 'placement-management': 'pla', 'client-vacancy-management': 'vac',
}


def view_label(slug, view):
    return dict(VIEWS[slug]).get(view, VIEWS[slug][0][1])


LOGO_CSS = ('.logo img{display:block;height:auto}.logo .lg-full{width:100%;max-width:184px;max-height:46px;object-fit:contain;object-position:left center;margin-bottom:6px}'
            '.logo .lg-mark{display:none}.logo small{display:block}'
            '@media(max-width:820px){.logo{flex:none}.logo .lg-full,.logo small{display:none}.logo .lg-mark{display:block;width:38px}}\n')


def prepare(slug):
    """Return the demo file ready for /assets/demos: light theme forced, not indexed, opens on #view."""
    s = _src(slug)
    reps = [
        ('<html lang="en">', '<html lang="en" data-theme="light">'),
        ('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">'),
        ('.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr))', '.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(138px,1fr))'),
        ('S={v:D.nav[0][0],q:"",f:"All"};',
         'S={v:(function(){var h=location.hash.slice(1);return D.views[h]?h:D.nav[0][0]})(),q:"",f:"All"};'),
    ]
    name = BY[slug]['name']
    reps += [
        # product logo in the app sidebar (icon only on narrow screens) and as the tab icon
        (f'<div class="logo"><i>{name[0]}</i><div><b>{name}</b>',
         f'<div class="logo"><div><img class="lg-full" src="{PL.src(slug)}" alt="{name}" width="{PL.WIDTH[slug]}" height="160">'
         f'<img class="lg-mark" src="{PL.src(slug, True)}" alt="{name}" width="96" height="96">'),
        ('</style></head>', LOGO_CSS + f'</style>\n<link rel="icon" href="{PL.src(slug, True)}"></head>'),
    ]
    for a, b in reps:
        assert s.count(a) == 1, (slug, a)
        s = s.replace(a, b)
    return s


def meta():
    return [{'slug': p['slug'], 'name': p['name'], 'logo': PL.src(p['slug']), 'mark': PL.src(p['slug'], True), 'w': PL.WIDTH[p['slug']], 'industry': p['industry'], 'url': u_product(p['slug']),
             'views': [list(v) for v in VIEWS[p['slug']]]} for p in PRODUCTS]


def write_all(write, drawer_js):
    for p in PRODUCTS:
        write(f'{OUT}/{p["slug"]}.html', prepare(p['slug']))
    write('assets/demo-drawer.js', drawer_js.replace('__DEMOS__', json.dumps(meta(), ensure_ascii=False)))


def href(slug, view=None):
    return f'/{OUT}/{slug}.html' + (f'#{view}' if view else '')


def trigger(slug, view=None):
    """Attributes that make a link open the drawer. The href stays a real page for crawlers and no-JS."""
    return f'data-demo="{slug}"' + (f' data-view="{view}"' if view else '')


def frame(slug, lazy=False, view=None):
    """Inline browser-style frame. lazy=True waits for AutenfloDemos.mount() (homepage tabs)."""
    name = BY[slug]['name']
    u = href(slug, view)
    src = f'data-src="{u}"' if lazy else f'src="{u}" loading="lazy"'
    return (f'<div class="df" data-df="{slug}"><div class="df-bar"><span class="df-t">{PL.full(slug, "sm")} app</span>'
            f'<span class="df-a"><button type="button" class="df-b" data-df-reset>Reset</button>'
            f'<a class="df-b" href="{u}" target="_blank" rel="noopener">Full screen</a></span></div>'
            f'<iframe class="df-f" title="{E(name)} interactive demo" {src}></iframe>'
            f'<noscript><p class="df-ns">The {E(name)} demo needs JavaScript.</p></noscript></div>')


def chips(slug):
    name = BY[slug]['name']
    return (f'<div class="dm-chips" role="group" aria-label="Open a part of {E(name)}">'
            + ''.join(f'<a class="dm-chip" href="{u_product(slug)}#dashboard" {trigger(slug, v)}>{E(l)}</a>' for v, l in VIEWS[slug]) + '</div>')


def band(slug, heading, sub, view=None, label=None):
    """Launcher band: heading, a chip per app view, and a primary button. Opens the side drawer. `sub` is accepted and ignored."""
    name = BY[slug]['name']
    label = label or f'Open the {name} demo'
    return (f'<section class="sec dm-band" id="try-{slug}"><div class="wrap"><div class="glass dm-cta"><div class="dm-tx"><div class="plg-row">{PL.full(slug)}</div><span class="eyebrow">Try it yourself</span>'
            f'<h2>{heading}</h2>{chips(slug)}</div>'
            f'<div class="dm-go"><a class="btn" href="{u_product(slug)}#dashboard" {trigger(slug, view)}>{E(label)}</a></div></div></div></section>')


def tryout_grid():
    """Eight buttons, one per product (contact page)."""
    return ('<div class="dm-grid">' + ''.join(
        f'<a class="dm-tile glass" href="{u_product(p["slug"])}#dashboard" {trigger(p["slug"])}>{PL.full(p["slug"])}<span>{E(p["industry"])}</span></a>' for p in PRODUCTS) + '</div>')
