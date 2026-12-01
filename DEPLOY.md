# Deploy

The site is static. Deploy the contents of `autenflo-site/` (the folder itself is the web root). Do not deploy interim phase zips.

## Before going live

1. Fill the placeholders in About, Privacy and Terms and have Privacy and Terms reviewed by a lawyer (Phase 11 notes in `PHASE_LOG.md`).
2. Decide on `FORM_ENDPOINT` (below) and rebuild if you set it.
3. Run `python3 docs/tools/check_site.py --phase 11` from the project root. It must report 0 errors.

## Run locally

```
cd autenflo-site
python3 -m http.server 8000
```

Open http://localhost:8000/. Redirect and 410 rules are not applied by this server; they only work on the real host.

## Netlify

Drag `autenflo-site/` into a new site, or connect a repo with publish directory `autenflo-site` and no build command. `_redirects` is read automatically, including the 410 lines (Netlify serves `404.html` with status 410).

## Cloudflare Pages

Create a project with output directory `autenflo-site` and no build command. `_redirects` works for the 301 rules. Cloudflare ignores the 410 lines, so those old URLs return 404 with `404.html`. That is acceptable: Google drops 404 and 410 URLs after recrawl (410 is a little faster). For true 410s use a small Cloudflare Worker that returns 410 for the paths marked 410 in `generator/redirect-map.csv`.

## Apache

Upload the contents of `autenflo-site/` to the document root, including the hidden `.htaccess`. It carries the same 301 and 410 rules as `_redirects`. Requires `mod_rewrite` and `AllowOverride All` (or move the rules into the vhost).

## Other hosts (nginx, S3, GitHub Pages and similar)

`_redirects` and `.htaccess` are not read. Convert `generator/redirect-map.csv` (columns `old_url`, `new_url`, `status`) into the host's own rules. If the host cannot send 410, let the removed URLs return 404: the result for search engines is the same in time. Make sure `404.html` is served for unknown paths and that `robots.txt` and `sitemap.xml` stay at the root.

## Search Console

1. Add the domain property for autenflo.com and verify it (DNS record).
2. Submit `https://autenflo.com/sitemap.xml` under Sitemaps (84 URLs).
3. Use URL Inspection on `/`, `/products/`, `/industries/`, `/solutions/` and a product page, then Request indexing.
4. Spot-check three old URLs from `URL_CHANGES.md`: one redirect should land on its new page, one removed city page should return 410 or 404.
5. Over the next weeks watch Pages (indexing) and expect "Not found (404)" or "Gone" entries for the removed city URLs. They are intentional; do not request their removal.
6. Do not use the Removals tool for the 410 URLs. It is temporary and unnecessary.

## FORM_ENDPOINT (contact and training forms)

In `generator/build_site.py`, near the top:

```
FORM_ENDPOINT = ''
```

- Empty (default): the forms open a prefilled WhatsApp message or email in the visitor's own app and say that nothing has been sent until they press send in that app.
- A URL: set it to a service that accepts a POST of form fields and answers 2xx, for example a Formspree address (`https://formspree.io/f/your-id`). The form then submits with `fetch` and shows success only on a 2xx response; any other result shows a visible error. A honeypot field is included.

Then rebuild (`cd generator && python3 build_site.py`) and redeploy. Test once with a real submission on the live site. Add the form service to the Privacy Policy as a data processor.
