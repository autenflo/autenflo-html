"""Redirect engine. Reads docs/URL_MAP.csv (via site_data.load_url_map) and produces:
  _redirects        Netlify / Cloudflare Pages format (301 and 410 lines)
  .htaccess         Apache (RedirectMatch 301 and gone)
  redirect-map.csv  audit table (absolute URLs, status, whether the target is live or planned)

Rules enforced here (build fails if broken): every redirect points to a final URL, so there are
no chains and no loops; no source is listed twice; no target is a removed (410) URL.
Cloudflare Pages does not support 410 in _redirects; those lines are ignored there (the URL then
returns 404 from 404.html). Netlify serves 404.html with status 410.
"""
import re
from site_data import SITE

GONE_PAGE = '/404.html'


def collect(rows):
    """-> list of dicts {src, dst, status, html_variant} from URL_MAP rows (redirect and remove)."""
    out = []
    for r in rows:
        if r['action'] == 'redirect':
            out.append({'src': r['url'], 'dst': r['target'].strip(), 'status': 301})
        elif r['action'] == 'remove':
            out.append({'src': r['url'], 'dst': '', 'status': int(r['status_code'] or 410)})
    return out


def validate(rules):
    srcs = [x['src'] for x in rules]
    dup = {s for s in srcs if srcs.count(s) > 1}
    if dup: raise ValueError(f'duplicate redirect sources: {sorted(dup)}')
    by_src = {x['src']: x for x in rules}
    for x in rules:
        if x['status'] == 301:
            if not x['dst'].startswith('/'): raise ValueError(f'bad target for {x["src"]}: {x["dst"]!r}')
            if x['dst'] == x['src']: raise ValueError(f'loop: {x["src"]}')
            nxt = by_src.get(x['dst'])
            if nxt is not None:
                kind = 'chain' if nxt['status'] == 301 else 'target removed (410)'
                raise ValueError(f'{kind}: {x["src"]} -> {x["dst"]}')


def variants(src):
    """URL spellings that must all hit the rule. Blog posts also had .html and slash-less forms."""
    base = src.rstrip('/')
    v = [src, base + '/index.html']
    if src.startswith('/blog/') and src.count('/') == 3:
        v += [base + '.html']
    return v


def netlify(rules):
    lines = ['# Generated from docs/URL_MAP.csv by generator/redirects.py. Do not edit by hand.',
             '# 301 = moved permanently. 410 = removed on purpose (served with 404.html content).',
             '# Cloudflare Pages ignores the 410 lines; those URLs then return 404.']
    for x in rules:
        for v in variants(x['src']):
            lines.append(f'{v} {x["dst"]} 301' if x['status'] == 301 else f'{v} {GONE_PAGE} {x["status"]}')
    return '\n'.join(lines) + '\n'


def apache(rules):
    lines = ['# Generated from docs/URL_MAP.csv by generator/redirects.py. Do not edit by hand.',
             '# Used only on Apache hosting. Netlify / Cloudflare Pages use _redirects and ignore this file.',
             'ErrorDocument 404 /404.html', f'ErrorDocument 410 {GONE_PAGE}', 'Options -Indexes', '']
    for x in rules:
        base = re.escape(x['src'].rstrip('/'))
        ext = r'(\.html|/|/index\.html)?' if (x['src'].startswith('/blog/') and x['src'].count('/') == 3) else r'(/|/index\.html)?'
        pat = f'^{base}{ext}$'
        lines.append(f'RedirectMatch 301 {pat} {x["dst"]}' if x['status'] == 301 else f'RedirectMatch gone {pat}')
    return '\n'.join(lines) + '\n'


def redirect_map_csv(rules, built):
    """built = set of site paths that exist in this build (for the live/planned column)."""
    out = ['old_url,new_url,status,target_state']
    for x in rules:
        if x['status'] == 301:
            state = 'live' if x['dst'] in built else 'planned'
            out.append(f'{SITE}{x["src"]},{SITE}{x["dst"]},301,{state}')
        else:
            out.append(f'{SITE}{x["src"]},,{x["status"]},gone')
    return '\n'.join(out) + '\n'


def build_all(rows, built):
    rules = collect(rows)
    validate(rules)
    return {'_redirects': netlify(rules), '.htaccess': apache(rules),
            'redirect-map.csv': redirect_map_csv(rules, built)}, rules
