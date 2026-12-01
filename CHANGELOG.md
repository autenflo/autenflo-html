# Changelog

## After launch (post-1.0 changes, one at a time)

- New product logos: owner-approved ribbon monograms replace the earlier set (PHASE_LOG.md, change 7).
- Product logos: the eight supplied logos are now used across the site, demo drawer and demo dashboards (see PHASE_LOG.md, change 6).

1. Header: logo 230px to 176px; nav links and Book a Demo button smaller (about .88rem); nav gaps tightened; header height 68px to 64px. The mega menus no longer span the whole page: each is a compact panel (max 780px) right-aligned under the nav, with smaller type and two-line item descriptions. Files: `generator/global.css`, `generator/extra.css`, `generator/build_site.py` (logo width/height attributes). Rebuilt, `check_site.py` clean.
2. Copy pass 1 (owner-facing language). Removed every "In short" / "Short answer" / "Direct answer" box site-wide (answer text stays in meta and JSON-LD; on solution pages it now opens the page as a plain lead paragraph). Homepage rewritten around the daily, repetitive work that costs businesses money, with six problem-to-product cards, a new four-step routine, a firmer CTA and plainer trust and integration headings. About rewritten. All eight product pages got a new hero lead and six sharper problems (new module `generator/copy_p12.py`). `check_site.py` now ignores button/badge text when looking for duplicate sentences and no longer requires the answer block on guides. Still to rewrite in the same style: industries, solutions, guides, integrations, contact, remaining product sections.

Version 1.0 (2026-11-30): first full release of the rebuilt Autenflo site. Full detail per phase is in `PHASE_LOG.md`; every URL change is in `URL_CHANGES.md`.

## What changed

- **Positioning.** Autenflo is now presented as a software company: "Business Operations, Automated." Eight connected products, each for one industry: Enroll, Supply, Estate, Care, Cargo, Fleet, Works, Talent.
- **Structure.** 85 pages (84 indexable, `/404.html` is noindex): home, About, Contact, 8 products, 8 industries, 20 solutions, integrations, 6 resource guides, the blog (20 articles with category pages), the AI training page, Privacy and Terms.
- **Demos.** All eight products have an "Interactive demo" on illustrative sample data. Nothing else is labelled live. Status labels are only "Interactive demo" and "Planned".
- **Removed.** All city and state landing pages (42 URLs return 410). Legacy pages that had a relevant new home redirect with 301 (28 rules).
- **Blog.** Articles stay in Hinglish. Titles, invented statistics and regional wording were cleaned up. Posts are grouped into industry categories and link to a product and a solution.
- **Forms.** Contact and training forms never show fake success. With no `FORM_ENDPOINT` they open the visitor's own WhatsApp or email app and say so.
- **SEO.** Unique titles and descriptions, one H1, canonical, breadcrumbs with BreadcrumbList, JSON-LD, FAQPage where an FAQ is visible, per-page sitemap lastmod, refreshed `llms.txt` and `llms-full.txt`.
- **Tooling.** `docs/tools/check_site.py` (QA scan), `docs/tools/smoke_11c1.py` (browser smoke test), `docs/tools/make_url_changes.py` (writes `URL_CHANGES.md`).

## Known follow-ups

- About, Privacy and Terms still contain owner and lawyer placeholders (`[ ]` and an HTML comment on Privacy and Terms). Fill and review before going live.
- Seven blog bodies still use local examples without naming a place (listed in `PHASE_LOG.md`, Phase 11A).
- `FORM_ENDPOINT` is empty until a form service is chosen.

## Copy pass 2
Homepage rebuilt around problems and showcase; product, industry and solution heroes, H1s and CTAs rewritten; filler sections removed (Who it is for, How teams use it, Business outcomes, Expected outcomes, What to measure).

## Change 5: experience retouch
New interactive hero and homepage sections (home_ux.py), site-wide ux layer (ux.js), product hero eyebrow. See PHASE_LOG.

## Post-launch: integrations removed
Owner: the products are bespoke, branded systems, so integrations are not shown. Removed the /integrations/ hub and its six pages, every link to them (header, footer, Resources menu, resources hub, guides, blog), the homepage section, the product-page Integrations section, and the copy that mentioned integrations or "Planned" connections. Old /integrations/* URLs now return 410; the old city/state redirects point to /resources/whatsapp-business-app-vs-platform/. Deleted generator/integrations_data*.py.

## Declutter part 3 of 3 (step B), run 1 of 2
Shorter guides, legal page headers, 404, llms files and deploy README; leftover form comments and repeated sample-data sentences removed.

### Declutter part 3 of 3 (step B) — PARTIAL
- Updated RULES, SOLUTION_SPEC and PRODUCT_SPEC to the final compact templates and content ranges: product 550-900, solution 350-600, industry 600-900 unique words, guides 600-900 body words; industry FAQ count 5 and solution FAQ count 4-6.
- Updated the industry unique-word checker from minimum 450 to 600-900. Earlier step-A changes are documented in PHASE_LOG.md: product 450 minimum -> 550-900; solution 700-1000 -> 350-600; solution FAQs 5-6 -> 4-6; industry FAQs 8 -> 5. Guide minimum 800 -> 600-900 was completed in run 1.
- Rebuilt 78 pages. `check_site.py --phase 11` passes with 0 errors. Forbidden-string grep is empty. No postal address added; no URLs changed.
- Browser QA and `smoke_demos.py` remain unverified because this runtime blocks Playwright navigation to both local HTTP and file URLs (`net::ERR_BLOCKED_BY_ADMINISTRATOR`). Resume steps are in PHASE_LOG.md. Do not treat browser QA as passed.

- Added the supplied Autenflo favicon in PNG/ICO formats and wired favicon references into generated page heads.
