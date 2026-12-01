"""Product logos (ribbon monograms based on the Autenflo mark). SVG masters are in generator/logo_source/;
transparent WebP renders are in generator/product_logos/.

<slug>.webp       full lockup (mark + product name), 160px tall
<slug>-mark.webp  icon only, 96x96, for menus, chips and tabs

The build copies them to /assets/logos/. Use full() where the logo stands in for the product name
(its alt text is the name) and mark() beside a written name (decorative, empty alt).
"""
from html import escape as E
from site_data import PRODUCTS, u_product

DIR = 'product_logos'
URL = '/assets/logos'
# intrinsic width of each full lockup at 160px height
WIDTH = {'enroll': 552, 'supply': 629, 'estate': 606, 'care': 483, 'cargo': 560, 'fleet': 488, 'works': 578, 'talent': 573}
NAME = {p['slug']: p['name'] for p in PRODUCTS}
assert set(WIDTH) == set(NAME)


def src(slug, mark=False):
    return f'{URL}/{slug}{"-mark" if mark else ""}.webp'


def full(slug, size='md', lazy=True):
    """size: sm | md | lg (heights are set in extra.css)."""
    load = ' loading="lazy"' if lazy else ''
    return (f'<img class="plg plg-{size}" src="{src(slug)}" alt="{E(NAME[slug], quote=True)}" '
            f'width="{WIDTH[slug]}" height="160"{load} decoding="async">')


def mark(slug, cls=''):
    return (f'<img class="plm{(" " + cls) if cls else ""}" src="{src(slug, True)}" alt="" width="96" height="96" '
            'loading="lazy" decoding="async">')


def card_title(href, name):
    """Card heading: the logo when the card is a product's own card, otherwise the escaped text."""
    for slug, n in NAME.items():
        if n == name and href == u_product(slug):
            return full(slug)
    return E(name)
