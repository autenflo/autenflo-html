#!/usr/bin/env python3
"""check_site.py: QA scan of the generated site (autenflo-site/). Standard library only.

Usage:  python3 docs/tools/check_site.py [--phase N] [--verbose]

Checks
  title        length 50-60 characters, no duplicates
  description  length 140-155 characters, no duplicates
  h1           exactly one H1 per page
  canonical    present and equal to the page's own URL
  jsonld       every JSON-LD block parses
  img-alt      every <img> has an alt attribute
  links        internal links resolve to a file. A link to a URL that docs/URL_MAP.csv marks as
               new and that is not built yet is reported as "planned". A link to a URL that
               redirects or is gone is an error (update the link to the final URL).
  assets       internal src/stylesheet files exist
  forbidden    n8n, "voice agent", every city name in backup/cities.json, and Patna/Muzaffarpur
               anywhere except the contact page, the about page, the footer and JSON-LD
  redirects    every _redirects target exists (or is planned); no chains or loops
  sitemap      sitemap lists only existing, indexable pages and lists all indexable pages
  dup-sentences  sentences of more than 8 words shared between product and industry detail pages
  industry-words  industry pages need 600-900 unique words in sentences found on no other product or industry page
  solution-words  solution pages have 350-600 visible words in <main>
  solution-parts  4+ related checks: 6-8 steps matching HowTo, 4-6 FAQs matching FAQPage, BreadcrumbList, own product and industry links,
                  a "Sample" asset
  dup-phrases  no 7-word phrase on a solution page also appears on another solution, industry or product page (blog link text excepted)
  dup-headings  no H2/H3 on a solution page repeats one on another solution, industry or product page
  guide-words  resource guides have 600-900 words in the guide body
  guide-parts  Article schema (headline, dates, author, publisher), BreadcrumbList, 4-6 FAQs matching FAQPage, 40-60 word Short answer block, product, industry and solution links, no live-sounding or case-study wording
  integration-words  integration pages need at least 500 words in sentences found on no other page
  integration-parts  5 FAQs matching FAQPage, BreadcrumbList, the three blocks (works today, planned, needs), status badge equal to IA.md, product and solution links, no live-sounding claims
  industry-parts  industry pages carry 5 FAQs in FAQPage schema, BreadcrumbList, their product link and all IA solution links
  product-words  product pages need 550-900 visible words excluding the dashboard section
  product-preview  product pages mount a dashboard, show the hero badge and the "Illustrative sample data" label
  outcomes-digits  the Business outcomes (product) or Expected outcomes (industry) section contains no digits

Status of a finding
  error     counts towards a non-zero exit code
  planned   target is a new page that a later phase builds (see docs/PHASE_PLAN.md)
  deferred  the page belongs to a later phase according to docs/URL_MAP.csv (its rewrite is due then)

Phase: --phase N, otherwise the first phase marked NOT STARTED in docs/PHASE_LOG.md.
Exit code: 1 if there is at least one error, else 0.
"""
import csv, json, os, re, sys
from collections import defaultdict
from html import unescape
from html.parser import HTMLParser

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SITE_DIR = os.path.join(ROOT, 'autenflo-site')
SITE = 'https://autenflo.com'
TITLE_RANGE, DESC_RANGE = (50, 60), (140, 155)
ALLOWED_HERE = ('/contact/', '/about-autenflo/')       # Patna / Muzaffarpur allowed on these pages (plus footer and JSON-LD)
LOCAL_TERMS = ('Patna', 'Muzaffarpur')


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = self.desc = self.canonical = None
        self.robots = ''
        self.h1 = 0
        self.ld, self.imgs, self.links, self.assets = [], [], [], []
        self._in_title = self._in_ld = self._in_script = False
        self._in_main = 0
        self._cta = 0   # inside <div class="cta"> (buttons and badges): UI chrome, not prose
        self._buf = []
        self.main_text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title': self._in_title = True; self.title = ''
        elif tag == 'meta' and a.get('name') == 'description': self.desc = a.get('content', '')
        elif tag == 'meta' and a.get('name') == 'robots': self.robots = a.get('content', '')
        elif tag == 'link' and a.get('rel') == 'canonical': self.canonical = a.get('href')
        elif tag == 'link' and a.get('rel') == 'stylesheet' and a.get('href'): self.assets.append(a['href'])
        elif tag == 'script' and a.get('type') == 'application/ld+json': self._in_ld = True; self._buf = []
        elif tag == 'script': self._in_script = True
        elif tag == 'script' and a.get('src'): self.assets.append(a['src'])
        elif tag == 'h1': self.h1 += 1
        elif tag == 'img': self.imgs.append(a); self.assets.append(a.get('src', ''))
        elif tag == 'a' and a.get('href') is not None: self.links.append(a['href'])
        elif tag == 'main': self._in_main += 1
        if tag == 'div':
            if self._cta: self._cta += 1
            elif 'cta' in a.get('class', '').split(): self._cta = 1

    def handle_endtag(self, tag):
        if tag == 'title': self._in_title = False
        elif tag == 'script' and self._in_ld: self._in_ld = False; self.ld.append(''.join(self._buf))
        elif tag == 'script': self._in_script = False
        elif tag == 'main': self._in_main -= 1
        if tag == 'div' and self._cta: self._cta -= 1

    def handle_data(self, data):
        if self._in_title: self.title += data
        elif self._in_ld: self._buf.append(data)
        elif self._in_main > 0 and not self._in_script and not self._cta: self.main_text.append(data)


def html_main_links(html):
    m = re.search(r'<main.*?</main>', html, re.S)
    return re.findall(r'<a\b[^>]*?href="([^"]*)"', m.group(0)) if m else []


# industry slug -> the solution URLs docs/IA.md plans for it
def solutions_by_industry():
    ia = open(os.path.join(ROOT, 'docs', 'IA.md'), encoding='utf-8').read()
    names = {'Education & Training': 'education-training', 'Wholesale & Distribution': 'wholesale-distribution', 'Real Estate': 'real-estate', 'Healthcare': 'healthcare',
             'Export & International Trade': 'export-trade', 'Logistics & Transportation': 'logistics-transportation', 'Manufacturing': 'manufacturing', 'Recruitment & Staffing': 'recruitment-staffing'}
    out = defaultdict(set)
    for u, n in re.findall(r'^\| (/solutions/[a-z-]+/) \| ([^|]+?) \|', ia, re.M): out[names[n]].add(u)
    assert sum(map(len, out.values())) == 20, 'IA.md solution table changed'
    return out


SOL_FOR = solutions_by_industry()
PRODUCT_OF = {'education-training': 'enroll', 'wholesale-distribution': 'supply', 'real-estate': 'estate', 'healthcare': 'care',
              'export-trade': 'cargo', 'logistics-transportation': 'fleet', 'manufacturing': 'works', 'recruitment-staffing': 'talent'}
SOL_META = {u.split('/')[2]: (ind, PRODUCT_OF[ind]) for ind, us in SOL_FOR.items() for u in us}


def read_url_map():
    path = os.path.join(ROOT, 'docs', 'URL_MAP.csv')
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        d = ''.join(ch for ch in r['phase'].strip().split(' ')[0] if ch.isdigit())
        r['phase_n'] = int(d) if d else 0
    return rows


def read_ia_integration_status():
    out = {}
    try:
        for line in open(os.path.join(ROOT, 'docs', 'IA.md'), encoding='utf-8'):
            m = re.match(r'\|\s*/integrations/([^/]+)/\s*\|[^|]*\|\s*([^|]+?)\s*\|', line)
            if m: out[m.group(1)] = m.group(2)
    except OSError:
        pass
    return out

def current_phase(arg):
    if arg: return arg
    try:
        log = open(os.path.join(ROOT, 'docs', 'PHASE_LOG.md'), encoding='utf-8').read()
        for m in re.finditer(r'^## Phase (\d+):.*?:\s*(NOT STARTED|DONE|PARTIAL|IN PROGRESS)\s*$', log, re.M):
            if m.group(2) == 'NOT STARTED': return int(m.group(1))
    except OSError:
        pass
    return 99


def url_of(rel):
    rel = rel.replace(os.sep, '/')
    if rel == 'index.html': return '/'
    if rel.endswith('/index.html'): return '/' + rel[:-len('index.html')]
    return '/' + rel


def exists(path):
    p = path.split('#')[0].split('?')[0]
    cands = [p.lstrip('/')] if os.path.splitext(p)[1] else [p.strip('/') + '/index.html' if p.strip('/') else 'index.html', p.strip('/') + '.html']
    return any(os.path.isfile(os.path.join(SITE_DIR, c)) for c in cands)


def norm_internal(href):
    """-> internal path (no query/fragment) or None for external / non-page links."""
    if href.startswith(('mailto:', 'tel:', 'javascript:', '#', 'data:')): return None
    if href.startswith(SITE): href = href[len(SITE):] or '/'
    if not href.startswith('/') or href.startswith('//'): return None
    return href.split('#')[0].split('?')[0] or '/'


def main():
    verbose = '--verbose' in sys.argv
    arg = int(sys.argv[sys.argv.index('--phase') + 1]) if '--phase' in sys.argv else None
    phase = current_phase(arg)
    if not os.path.isdir(SITE_DIR):
        print('autenflo-site/ not found. Run: cd generator && python3 build_site.py'); return 2
    rows = read_url_map()
    owner = {r['url']: r['phase_n'] for r in rows if r['action'] in ('new', 'update')}
    planned_urls = {r['url'] for r in rows if r['action'] == 'new'}
    legacy = {r['url']: r for r in rows if r['action'] in ('redirect', 'remove')}
    try:
        cities = json.load(open(os.path.join(ROOT, 'backup', 'cities.json'), encoding='utf-8'))['cities']
    except OSError:
        cities = []
    city_terms = []
    for c in cities:
        city_terms.append(c['name'])
        if c['name'] == 'Bokaro Steel City': city_terms.append('Bokaro')
    city_terms = sorted(set(city_terms))

    findings = []          # (check, status, url, message)   status: error | planned | deferred
    def add(check, url, msg, deferrable=True, planned=False):
        if planned: status = 'planned'
        elif deferrable and owner.get(url, 0) > phase: status = f'deferred'
        else: status = 'error'
        findings.append((check, status, url, msg))

    pages = {}
    for dp, dn, fn in os.walk(SITE_DIR):
        if os.path.relpath(dp, SITE_DIR).split(os.sep)[0] == 'assets': continue  # assets/demos/*.html are app files for iframes, not pages
        for f in fn:
            if f.endswith('.html'):
                full = os.path.join(dp, f)
                rel = os.path.relpath(full, SITE_DIR)
                html = open(full, encoding='utf-8').read()
                p = Page(); p.feed(html)
                pages[url_of(rel)] = (p, html)

    titles, descs = defaultdict(list), defaultdict(list)
    sentences = defaultdict(set)
    industry_text = {}
    integration_text = {}
    IA_INTEGRATION_STATUS = read_ia_integration_status()
    heads, grams = {}, {}
    for url, (p, html) in sorted(pages.items()):
        t, d = (p.title or '').strip(), (p.desc or '').strip()
        if not (TITLE_RANGE[0] <= len(t) <= TITLE_RANGE[1]): add('title', url, f'{len(t)} chars: {t[:60]}')
        if not (DESC_RANGE[0] <= len(d) <= DESC_RANGE[1]): add('description', url, f'{len(d)} chars')
        titles[t].append(url); descs[d].append(url)
        if p.h1 != 1: add('h1', url, f'{p.h1} H1 tags')
        want = SITE + url
        if not p.canonical: add('canonical', url, 'missing')
        elif p.canonical != want: add('canonical', url, f'is {p.canonical}, expected {want}')
        for i, raw in enumerate(p.ld, 1):
            try: json.loads(raw)
            except ValueError as e: add('jsonld', url, f'block {i}: {e}')
        for im in p.imgs:
            if 'alt' not in im: add('img-alt', url, f'missing alt: {im.get("src", "")[:60]}')
        seen = set()
        for href in p.links:
            path = norm_internal(href)
            if path is None or path in seen: continue
            seen.add(path)
            if path in legacy:
                add('links', url, f'links to {path}, which is a {legacy[path]["action"]} URL (use the final URL)')
            elif not exists(path):
                if path in planned_urls: add('links', url, f'planned: {path}', planned=True)
                else: add('links', url, f'broken: {path}')
        for a in p.assets:
            path = norm_internal(a)
            if path and not exists(path): add('assets', url, f'missing file: {path}')
        # forbidden terms (footer and JSON-LD are stripped for the local-term rule)
        body = re.sub(r'<script type="application/ld\+json">.*?</script>', '', html, flags=re.S)
        nofoot = re.sub(r'<footer.*?</footer>', '', body, flags=re.S)
        for term in ('n8n', 'voice agent'):
            if re.search(re.escape(term), body, re.I): add('forbidden', url, f'term "{term}"')
        for c in city_terms:
            if c in LOCAL_TERMS: continue
            if re.search(r'(?<![A-Za-z])' + re.escape(c) + r'(?![A-Za-z])', body): add('forbidden', url, f'city name "{c}"')
        if url not in ALLOWED_HERE:
            for c in LOCAL_TERMS:
                if re.search(r'(?<![A-Za-z])' + c + r'(?![A-Za-z])', nofoot): add('forbidden', url, f'"{c}" outside contact/footer/about/schema')
        # industry pages
        mi = re.fullmatch(r'/industries/([^/]+)/', url)
        if mi:
            text = re.sub(r'\s+', ' ', ' '.join(p.main_text))
            industry_text[url] = [s.strip().lower() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]
            for s in industry_text[url]:
                if len(s.split()) > 8: sentences[s].add(url)
            blocks = [json.loads(x) for x in p.ld]
            faqs = [b for b in blocks if b.get('@type') == 'FAQPage']
            if len(faqs) != 1 or len(faqs[0]['mainEntity']) != 5 or html.count('<details>') != 5: add('industry-parts', url, 'needs 5 visible FAQs matching one FAQPage block', deferrable=False)
            if not any(b.get('@type') == 'BreadcrumbList' for b in blocks): add('industry-parts', url, 'BreadcrumbList missing', deferrable=False)
            for r in rows:
                if r['url'].startswith('/solutions/') and r['url'] != '/solutions/' and r['url'] in SOL_FOR.get(mi.group(1), ()) and r['url'] not in p.links:
                    add('industry-parts', url, f'solution link missing: {r["url"]}', deferrable=False)
            if not any(re.fullmatch(r'/products/[^/]+/', h) for h in html_main_links(html)): add('industry-parts', url, 'product link missing', deferrable=False)
            mo = re.search(r'<span class="eyebrow">Expected outcomes</span>.*?</section>', html, re.S)
            if mo and re.search(r'\d', re.sub(r'<[^>]+>', ' ', mo.group(0))): add('outcomes-digits', url, 'Expected outcomes contains digits', deferrable=False)
        # solution pages
        ms = re.fullmatch(r'/solutions/([^/]+)/', url)
        if ms:
            text = re.sub(r'\s+', ' ', ' '.join(p.main_text))
            for s in re.split(r'(?<=[.!?])\s+', text):
                if len(s.split()) > 8: sentences[s.strip().lower()].add(url)
            n = len(text.split())
            if not 350 <= n <= 600: add('solution-words', url, f'{n} visible words (350-600)', deferrable=False)
            blocks = {b.get('@type'): b for b in (json.loads(x) for x in p.ld)}
            steps = len(re.findall(r'<li id="step-\d+">', html)); faqs = html.count('<details>')
            bad = []
            if not (6 <= steps <= 8 and 'HowTo' in blocks and len(blocks['HowTo']['step']) == steps): bad.append('steps / HowTo')
            if not (4 <= faqs <= 6 and 'FAQPage' in blocks and len(blocks['FAQPage']['mainEntity']) == faqs): bad.append('FAQ / FAQPage')
            if 'BreadcrumbList' not in blocks: bad.append('BreadcrumbList')
            ind_, prod_ = SOL_META[ms.group(1)]
            for need in (f'/industries/{ind_}/', f'/products/{prod_}/'):
                if need not in html_main_links(html): bad.append('link ' + need)
            if not re.search(r'<h2 class="wide">Sample ', html): bad.append('sample asset')
            for b in bad: add('solution-parts', url, b, deferrable=False)
        # integration pages (Phase 9A)
        mg = re.fullmatch(r'/integrations/([^/]+)/', url)
        if mg:
            text = re.sub(r'\s+', ' ', ' '.join(p.main_text))
            ss = [x.strip().lower() for x in re.split(r'(?<=[.!?])\s+', text) if x.strip()]
            integration_text[url] = ss
            for x in ss:
                if len(x.split()) > 8: sentences[x].add(url)
            blocks = {b.get('@type'): b for b in (json.loads(x) for x in p.ld)}
            bad = []
            if html.count('<details>') != 5 or 'FAQPage' not in blocks or len(blocks['FAQPage']['mainEntity']) != 5: bad.append('5 FAQs matching FAQPage')
            if 'BreadcrumbList' not in blocks: bad.append('BreadcrumbList')
            for eb in ('What works today', 'What is planned', 'What it needs'):
                if f'<span class="eyebrow">{eb}</span>' not in html: bad.append('block missing: ' + eb)
            m_st = re.search(r'<span class="eyebrow">Integration</span> <span class="tg2">([^<]+)</span>', html)
            want = IA_INTEGRATION_STATUS.get(mg.group(1))
            if not m_st or m_st.group(1) not in ('Planned', 'Interactive demo') or (want and m_st.group(1) != want): bad.append('status badge missing or differs from IA.md')
            if not any(re.fullmatch(r'/products/[^/]+/', h) for h in html_main_links(html)): bad.append('product link missing')
            if not any(re.fullmatch(r'/solutions/[^/]+/', h) for h in html_main_links(html)): bad.append('solution link missing')
            if re.search(r'\b(is now live|now available|fully integrated|seamless(ly)? integrat)', text, re.I): bad.append('live-sounding claim')
            for b_ in bad: add('integration-parts', url, b_, deferrable=False)
        # resource guides (Phase 9B)
        mr = re.fullmatch(r'/resources/([^/]+)/', url)
        if mr:
            text = re.sub(r'\s+', ' ', ' '.join(p.main_text))
            for x in re.split(r'(?<=[.!?])\s+', text):
                if len(x.split()) > 8: sentences[x.strip().lower()].add(url)
            body_w = sum(len(re.sub(r'<[^>]+>', ' ', b).split()) for b in re.findall(r'<div class="wrap gd-body">(.*?)</div></section>', html, re.S))
            if not 600 <= body_w <= 900: add('guide-words', url, f'{body_w} words in the guide body (target 600-900)', deferrable=False)
            blocks = {b.get('@type'): b for b in (json.loads(x) for x in p.ld)}
            bad = []
            art = blocks.get('Article', {})
            for k in ('headline', 'datePublished', 'dateModified', 'author', 'publisher', 'mainEntityOfPage'):
                if k not in art: bad.append('Article schema lacks ' + k)
            if 'BreadcrumbList' not in blocks: bad.append('BreadcrumbList')
            nfaq = html.count('<details>')
            if not (4 <= nfaq <= 6 and 'FAQPage' in blocks and len(blocks['FAQPage']['mainEntity']) == nfaq): bad.append('FAQ matching FAQPage')
            hl = html_main_links(html)
            for pat, name in ((r'/products/[^/]+/', 'product'), (r'/industries/[^/]+/', 'industry'), (r'/solutions/[^/]+/', 'solution')):
                if not any(re.fullmatch(pat, h) for h in hl): bad.append(name + ' link missing')
            if re.search(r'\b(is now live|now available|fully integrated|seamless(ly)? integrat)', text, re.I): bad.append('live-sounding claim')
            if re.search(r'\b(case study|customers? (say|saw|reported))\b', text, re.I): bad.append('guarantee or case-study wording')
            for b_ in bad: add('guide-parts', url, b_, deferrable=False)
        if re.fullmatch(r'/(solutions|industries|products|integrations|resources)/[^/]+/', url):
            core_ = re.search(r'<main.*?</main>', html, re.S).group(0)
            core_ = re.sub(r'<section class="sec pd-dash".*?</section>|<script.*?</script>', '', core_, flags=re.S)
            heads[url] = {unescape(re.sub(r'<[^>]+>', '', h)).strip().lower().rstrip('.') for h in re.findall(r'<h[23][^>]*>(.*?)</h[23]>', core_, re.S)}
            core_ = re.sub(r'<p class="gd-meta">.*?</p>', '', core_)
            core_ = re.sub(r'<a\b[^>]*href="/resources/[^>]*>.*?</a>', '<x>', core_, flags=re.S)   # guide names used as link text may repeat
            core_ = re.sub(r'<a\b[^>]*href="/blog/[^>]*>.*?</a>', '<x>', core_, flags=re.S)
            gs = set()
            for part in re.split(r'<[^>]+>', core_):
                w = re.findall(r"[a-z0-9']+", unescape(part).lower())
                gs.update(' '.join(w[i:i + 7]) for i in range(len(w) - 6))
            grams[url] = gs
        # product page sentences
        if re.fullmatch(r'/products/[^/]+/', url):
            m_ = re.search(r'<main.*?</main>', html, re.S)
            if m_:
                core = re.sub(r'<section class="sec pd-dash".*?</section>', '', m_.group(0), flags=re.S)
                words = len(re.sub(r'<[^>]+>', ' ', core).split())
                if not 550 <= words <= 900: add('product-words', url, f'{words} visible words excluding the dashboard (550-900)', deferrable=False)
                dm_ = re.search(r'data-df="([a-z]+)"', html)
                if dm_:
                    f_ = os.path.join(SITE_DIR, 'assets', 'demos', dm_.group(1) + '.html')
                    d_ = open(f_, encoding='utf-8').read() if os.path.exists(f_) else ''
                    if not d_: add('product-preview', url, 'demo file missing in assets/demos', deferrable=False)
                    elif 'Illustrative sample data' not in d_ or 'Interactive demo' not in d_: add('product-preview', url, 'demo file lacks the "Interactive demo" or "Illustrative sample data" label', deferrable=False)
                    if 'pd-badge">Interactive demo<' not in html: add('product-preview', url, 'hero badge missing', deferrable=False)
                else: add('product-preview', url, 'no demo frame', deferrable=False)
                mo = re.search(r'<span class="eyebrow">Business outcomes</span>.*?</section>', core, re.S)
                if mo and re.search(r'\d', re.sub(r'<[^>]+>', ' ', mo.group(0))): add('outcomes-digits', url, 'digits in the Business outcomes section (qualitative only)', deferrable=False)
            text = re.sub(r'\s+', ' ', ' '.join(p.main_text))
            for s in re.split(r'(?<=[.!?])\s+', text):
                s = s.strip().lower()
                if len(s.split()) > 8: sentences[s].add(url)

    for t, us in titles.items():
        if t and len(us) > 1:
            for u in us: add('title', u, f'duplicate title shared with {len(us) - 1} page(s)')
    for d, us in descs.items():
        if d and len(us) > 1:
            for u in us: add('description', u, f'duplicate description shared with {len(us) - 1} page(s)')
    for s, us in sentences.items():
        if len(us) > 1:
            for u in sorted(us): add('dup-sentences', u, f'shared with {len(us) - 1} other page(s): "{s[:70]}..."', deferrable=False)

    for url, ss in industry_text.items():
        n = sum(len(s.split()) for s in ss if sentences.get(s, set()) <= {url})
        if not 600 <= n <= 900: add('industry-words', url, f'{n} unique words (600-900)', deferrable=False)

    for url, ss in integration_text.items():
        n = sum(len(x.split()) for x in ss if sentences.get(x, set()) <= {url})
        if n < 500: add('integration-words', url, f'{n} unique words (minimum 500)', deferrable=False)

    shared_h = {'related solutions', 'industry and product', 'blog reading', 'products', 'solution pages', 'other integrations', 'questions about this integration', 'industries', 'keep reading', 'more guides', 'questions about this guide', 'related', 'summary'}   # fixed labels of the related-links cards
    for url in sorted(u for u in grams if u.startswith(('/solutions/', '/integrations/', '/resources/'))):
        others = [u for u in grams if u != url]
        hit = grams[url] & set().union(*(grams[u] for u in others))
        for g in sorted(hit)[:5]: add('dup-phrases', url, f'"{g}" also on {next(u for u in others if g in grams[u])}', deferrable=False)
        hh = (heads[url] - shared_h) & set().union(*(heads[u] for u in others))
        for h in sorted(hh): add('dup-headings', url, f'heading "{h}" also on another page', deferrable=False)

    # redirects
    red_path = os.path.join(SITE_DIR, '_redirects')
    if os.path.isfile(red_path):
        rules = {}
        for line in open(red_path, encoding='utf-8'):
            parts = line.split()
            if len(parts) == 3 and not line.startswith('#'): rules[parts[0]] = (parts[1], parts[2])
        for src, (dst, code) in rules.items():
            if code != '301': continue
            if dst in rules: add('redirects', src, f'chain: {src} -> {dst} -> {rules[dst][0]}', deferrable=False)
            elif dst == src: add('redirects', src, 'loop', deferrable=False)
            elif not exists(dst):
                if dst in planned_urls: add('redirects', src, f'planned target {dst}', planned=True)
                else: add('redirects', src, f'target does not exist: {dst}', deferrable=False)
    else:
        add('redirects', '/_redirects', 'file missing', deferrable=False)
    if not os.path.isfile(os.path.join(SITE_DIR, '.htaccess')): add('redirects', '/.htaccess', 'file missing', deferrable=False)

    # sitemap
    sm = os.path.join(SITE_DIR, 'sitemap.xml')
    listed = set()
    if os.path.isfile(sm):
        listed = {u[len(SITE):] for u in re.findall(r'<loc>(.*?)</loc>', open(sm, encoding='utf-8').read())}
    indexable = {u for u, (p, _) in pages.items() if 'noindex' not in p.robots and u != '/404.html'}
    for u in sorted(listed - indexable): add('sitemap', u, 'listed but not an existing indexable page', deferrable=False)
    for u in sorted(indexable - listed): add('sitemap', u, 'indexable page missing from sitemap', deferrable=False)

    # ---- Phase 11A checks ----
    # noindex: only the 404 page may carry it
    for u, (p, _) in pages.items():
        if 'noindex' in p.robots and u != '/404.html': add('noindex', u, 'page has noindex but is not the 404 page', deferrable=False)
    # breadcrumb: visible nav exists, BreadcrumbList starts at home and ends at the canonical URL
    for u, (p, h) in sorted(pages.items()):
        if u in ('/', '/404.html'): continue
        crumbs = []
        for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try: d = json.loads(blk)
            except ValueError: continue
            for x in (d.get('@graph') or [d]) if isinstance(d, dict) else d:
                if isinstance(x, dict) and x.get('@type') == 'BreadcrumbList': crumbs = [i['item'] for i in x['itemListElement']]
        own = SITE + u
        if not crumbs: add('breadcrumb', u, 'no BreadcrumbList', deferrable=False); continue
        if crumbs[0] != SITE + '/': add('breadcrumb', u, 'BreadcrumbList does not start at the homepage', deferrable=False)
        if crumbs[-1] != own: add('breadcrumb', u, f'BreadcrumbList ends at {crumbs[-1]}, not the page URL', deferrable=False)
        if 'aria-label="Breadcrumb"' not in h: add('breadcrumb', u, 'no visible breadcrumb nav', deferrable=False)
    # cannibal: title / H1 / description overlap between any two pages
    stop = set('a an and the of for to in on with your you how what is are be by from at as or it its this that into vs our we can do does not no autenflo'.split())
    def _tok(x):
        x = re.sub(r'\|?\s*autenflo\s*$', '', (x or '').lower())
        return {w[:-1] if w.endswith('s') and len(w) > 4 else w for w in re.findall(r'[a-z0-9]+', x) if w not in stop}
    tk = {u: (_tok(p.title), _tok(re.sub(r'<[^>]+>', ' ', (re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S) or [None, ''])[1])), _tok(p.desc)) for u, (p, h) in pages.items() if u != '/404.html'}
    ul = sorted(tk)
    for i, a in enumerate(ul):
        for b in ul[i + 1:]:
            for k, th, nm in ((0, .55, 'title'), (1, .55, 'H1'), (2, .5, 'description')):
                x, y = tk[a][k], tk[b][k]
                if x and y and len(x & y) / len(x | y) >= th: add('cannibal', a, f'{nm} overlaps with {b} ({len(x & y) / len(x | y):.2f})', deferrable=False)
    # redirect-files: _redirects, .htaccess and redirect-map.csv must describe the same rules
    rd, ht, cv = {}, [], {}
    try:
        for ln in open(os.path.join(SITE_DIR, '_redirects'), encoding='utf-8'):
            q = ln.split('#')[0].split()
            if len(q) >= 2: rd[q[0]] = 'GONE' if q[-1].startswith('410') else re.sub(r'^https://autenflo\.com', '', q[1])
        for m in re.finditer(r'^RedirectMatch\s+(\w+)\s+(\S+)(?:[ \t]+(\S+))?', open(os.path.join(SITE_DIR, '.htaccess'), encoding='utf-8').read(), re.M):
            ht.append((m.group(1), re.compile(m.group(2)), m.group(3)))
        import csv as _csv
        for r in _csv.DictReader(open(os.path.join(ROOT, 'generator', 'redirect-map.csv'), encoding='utf-8')):
            cv[re.sub(r'^https://autenflo\.com', '', r['old_url'])] = 'GONE' if r['status'] == '410' else re.sub(r'^https://autenflo\.com', '', r['new_url'])
    except OSError:
        pass
    def _ht(path):
        for k, rx, t in ht:
            if rx.search(path): return 'GONE' if k == 'gone' else t
    for src_, tgt in rd.items():
        if _ht(src_) != tgt: add('redirect-files', src_, f'.htaccess gives {_ht(src_)!r}, _redirects gives {tgt!r}', deferrable=False)
        if tgt == '/': add('redirect-files', src_, 'redirects to the homepage', deferrable=False)
        if tgt != 'GONE' and tgt in rd: add('redirect-files', src_, f'redirect chain via {tgt}', deferrable=False)
    cvn = {re.sub(r'(/index\.html|\.html)$', '/', k).rstrip('/') + '/': v for k, v in cv.items()}
    rdn = {re.sub(r'(/index\.html|\.html)$', '/', k).rstrip('/') + '/': v for k, v in rd.items()}
    if cvn != rdn: add('redirect-files', '/_redirects', 'redirect-map.csv and _redirects differ', deferrable=False)
    for c in cities:
        for pth in (f"/ai-whatsapp-automation-{c['slug']}/", f"/{c['state']}/{c['slug']}/"):
            if rd.get(pth) != 'GONE': add('redirect-files', pth, 'removed city page has no 410 rule', deferrable=False)
    # lastmod: valid date for every sitemap entry
    if os.path.isfile(sm):
        for lm in re.findall(r'<lastmod>(.*?)</lastmod>', open(sm, encoding='utf-8').read()):
            if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', lm): add('sitemap', '/sitemap.xml', f'bad lastmod {lm}', deferrable=False)

    # ---- report ----
    checks = ['title', 'description', 'h1', 'canonical', 'jsonld', 'img-alt', 'links', 'assets', 'forbidden', 'redirects', 'redirect-files', 'sitemap', 'noindex', 'breadcrumb', 'cannibal', 'dup-sentences', 'product-words', 'product-preview', 'outcomes-digits', 'industry-words', 'industry-parts', 'solution-words', 'solution-parts', 'dup-phrases', 'dup-headings', 'integration-words', 'integration-parts']
    print(f'check_site: {len(pages)} pages scanned, {len(indexable)} indexable, phase {phase}')
    print(f'{"check":<15}{"errors":>8}{"planned":>9}{"deferred":>10}')
    print('-' * 42)
    tot = {'error': 0, 'planned': 0, 'deferred': 0}
    for c in checks:
        n = {k: sum(1 for f in findings if f[0] == c and f[1] == k) for k in tot}
        for k in tot: tot[k] += n[k]
        print(f'{c:<15}{n["error"]:>8}{n["planned"]:>9}{n["deferred"]:>10}')
    print('-' * 42)
    print(f'{"total":<15}{tot["error"]:>8}{tot["planned"]:>9}{tot["deferred"]:>10}')
    errs = [f for f in findings if f[1] == 'error']
    if errs:
        print('\nERRORS')
        for c, s, u, m in errs[: (None if verbose else 60)]: print(f'  [{c}] {u}  {m}')
        if not verbose and len(errs) > 60: print(f'  ... {len(errs) - 60} more (use --verbose)')
    pl = sorted({m.replace('planned: ', '').replace('planned target ', '') for c, s, u, m in findings if s == 'planned'})
    if pl: print(f'\nPLANNED targets not built yet ({len(pl)}): ' + ', '.join(pl[:12]) + (' ...' if len(pl) > 12 else ''))
    de = defaultdict(set)
    for c, s, u, m in findings:
        if s == 'deferred': de[owner.get(u, 0)].add(u)
    if de: print('DEFERRED pages by owning phase: ' + '; '.join(f'phase {k}: {len(v)} page(s)' for k, v in sorted(de.items())))
    if verbose:
        for c, s, u, m in findings:
            if s == 'deferred': print(f'  (deferred) [{c}] {u}  {m}')
    print('\nRESULT: ' + ('FAIL' if errs else 'PASS (no unplanned errors)'))
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
