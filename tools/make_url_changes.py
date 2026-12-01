#!/usr/bin/env python3
"""Generate docs/URL_CHANGES.md from docs/URL_MAP.csv.
Run from the project root:  python3 docs/tools/make_url_changes.py
Standard library only. Re-run whenever URL_MAP.csv changes."""
import csv, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.normpath(os.path.join(HERE, '..'))
rows = list(csv.DictReader(open(os.path.join(DOCS, 'URL_MAP.csv'), newline='', encoding='utf-8')))
by = collections.defaultdict(list)
for r in rows:
    by[r['action'].strip()].append(r)

def cell(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ').strip()

def table(head, items, cols):
    out = ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
    for r in items:
        out.append('| ' + ' | '.join(cell(c(r)) if callable(c) else cell(r[c]) for c in cols) + ' |')
    return '\n'.join(out)

srt = lambda L: sorted(L, key=lambda r: r['url'])
L = ['# URL changes: old site to new site', '',
     'Generated from `docs/URL_MAP.csv` by `docs/tools/make_url_changes.py`. Do not edit by hand; edit the CSV and re-run the script.', '',
     'Use this file for Search Console, analytics annotations and checking that old links still land somewhere sensible.', '',
     '## Summary', '',
     '| Action | Count | What it means |', '|---|---|---|',
     f'| Removed | {len(by["remove"])} | Returns 410 Gone (or 404 on hosts that cannot send 410). No replacement page. |',
     f'| Redirected | {len(by["redirect"])} | 301 to the closest relevant page. |',
     f'| Updated | {len(by["update"])} | Same URL, new content or layout. |',
     f'| New | {len(by["new"])} | URL did not exist before. |',
     f'| Kept | {len(by["keep"])} | Unchanged. |', '']
L += [f'## Removed ({len(by["remove"])})', '',
      'Old city and state landing pages with no genuinely relevant replacement. Each has rules for the URL with and without `index.html` where applicable.', '',
      table(['URL', 'Status', 'Reason'], srt(by['remove']), ['url', lambda r: r['status_code'] or '410', 'reason']), '']
L += [f'## Redirected ({len(by["redirect"])})', '',
      table(['Old URL', 'New URL', 'Status', 'Reason'], srt(by['redirect']), ['url', 'target', lambda r: r['status_code'] or '301', 'reason']), '']
L += [f'## Updated ({len(by["update"])})', '',
      'Same URL, rebuilt content. Ask Search Console to re-crawl the important ones after deploy.', '',
      table(['URL', 'What changed'], srt(by['update']), ['url', 'reason']), '']
L += [f'## New ({len(by["new"])})', '',
      table(['URL', 'Purpose'], srt(by['new']), ['url', 'reason']), '']
if by['keep']:
    L += [f'## Kept ({len(by["keep"])})', '',
          table(['URL', 'Note'], srt(by['keep']), ['url', 'reason']), '']
open(os.path.join(DOCS, 'URL_CHANGES.md'), 'w', encoding='utf-8').write('\n'.join(L).rstrip() + '\n')
print({k: len(v) for k, v in by.items()}, 'rows', len(rows))
