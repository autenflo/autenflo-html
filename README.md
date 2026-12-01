# Autenflo site project

```
autenflo-project/
  autenflo-site/   generated deploy folder (never edit by hand)
  generator/       Python generator, CSS, JS, content data modules
  docs/            rules, specs, phase log, URL map, tools
  backup/          archive of the original site (not part of the output)
```

Read `RULES.md` first. It applies to every change.

## Rebuild

```
cd generator
python3 build_site.py          # writes ../autenflo-site/
cd ..
python3 docs/tools/check_site.py --phase 11    # must report 0 errors
python3 docs/tools/make_url_changes.py         # only after editing docs/URL_MAP.csv
```

Python 3 standard library only. `generator/lastmod.json` keeps each page's last-changed date for the sitemap; keep it with the generator. Optional browser smoke test: `python3 docs/tools/smoke_11c1.py` (needs Playwright with Chromium).

## Add a blog post

1. Add an entry with `mk(...)` to `generator/blog_posts_4.py`: `slug, title, seo_title, desc, cat, kw, alt, answer, body, faq`. Body in Hinglish. Do not put a city or state in the title.
2. Put a WebP image at `generator/blog_images/<slug>.webp`.
3. In `generator/blog_categories.py` add the post to `POST_CATEGORY` and to `POST_RELATED` (product, solution).
4. Rebuild and run `check_site.py`.

## Add a solution page

1. Add `_s(slug, name, industry_slug, product, blurb)` to `SOLUTIONS` in `generator/site_data.py`.
2. Add the copy to `generator/solutions_data_p8.py` as `S['<slug>'] = dict(...)`. Required keys and length rules are in `docs/SOLUTION_SPEC.md` (700 to 1000 visible words, 6 to 8 steps, 5 to 6 FAQs).
3. Add a `new` row for `/solutions/<slug>/` to `docs/URL_MAP.csv`, rebuild, run `check_site.py`, then re-run `make_url_changes.py`.

## Add a product

The eight product names are fixed by `RULES.md`; a ninth needs that rule changed first. Each product belongs to one industry, so you add both:

1. `generator/site_data.py`: an entry in `INDUSTRIES` (with `product` set), a line in `_PURPOSE`, and `DEMO_PRODUCTS` if it has a demo.
2. Copy: the product page in `generator/products_data_p4.py` (keys as in `docs/PRODUCT_SPEC.md`), the industry page in `generator/industries_data.py`.
3. Demo data in `generator/dash_data_p4.py` (labelled "Illustrative sample data"), if a demo is published.
4. URL_MAP rows for `/products/<slug>/` and `/industries/<slug>/`, then rebuild, check, and update `URL_CHANGES.md`.

Keep status labels to "Interactive demo" or "Planned", and add the product's guardrail wording to the page.

## Edit other things

- Look and feel: `generator/global.css`, `generator/extra.css` (reuse existing tokens).
- Site-wide data and URLs: `generator/site_data.py`.
- Redirects and 410s: edit `docs/URL_MAP.csv` only; the build writes `_redirects`, `.htaccess` and `redirect-map.csv`.

## Product demos

Each product's app lives in `generator/demos/<slug>.html` (standalone, simulated data). `generator/demos.py` patches and copies them to `autenflo-site/assets/demos/`. Add `data-demo="<slug>"` (optionally `data-view="<view id>"`) to any link to open it in the side drawer, or use `demos.frame()` for an inline frame and `demos.band()` for a launcher band. Browser test: `python3 docs/tools/smoke_demos.py`.

## Product logos

SVG masters are in `generator/logo_source/`. The site uses WebP renders in `generator/product_logos/`: `<slug>.webp` (full logo, transparent, 160px tall) and `<slug>-mark.webp` (mark only, 96x96). To change one, export both from the new artwork under the same names, update `WIDTH` in `generator/product_logos.py` if the full logo's width changes, then rebuild.
