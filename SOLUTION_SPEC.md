# SOLUTION SPEC: structure of every solution page

Used by Phase 7 (10 pages) and reused by Phase 8 (10 pages). Slugs and search intents: docs/IA.md section 2.
Content lives in `generator/solutions_data.py` (dict `S`). The template is `solution_page()` in `generator/build_site.py`. A page is built when its slug is in `S`.

## Page rules
350-600 visible words in `<main>` (breadcrumbs, headings, tables and related links included). One distinct search intent per page (IA.md). `lang="en"`.

## Sections, in order
1. **H1** stating the problem or workflow, then a **40-60 word direct answer**.
2. **Why this breaks in practice**: 4 concrete failure points.
3. **The workflow step by step**: 6-8 steps, each with who does what.
4. **One reusable asset**: a checklist, follow-up cadence table, status definitions, scorecard or message templates. Original, useful, labelled "Sample". A different form or subject on each page. Say that timings and wording must be adapted.
5. **How the product handles it**: link to the product page and the honest status badge ("Interactive demo" or "Planned"). Describe only what the demo really shows (check dash_data*.py) and name what it does not show. No live-integration claims.
6. **What to measure**: metric names and how to read them. No invented numbers, targets or benchmarks.
7. **Common mistakes**: 4.
8. **FAQs**: 4-6, visible, matched by FAQPage schema.
9. **Related** solutions, industry page, product page, blog posts (label Hinglish posts), then a demo CTA.

## Schema
HowTo (steps match the visible steps), FAQPage, BreadcrumbList, plus the global Organization and WebSite.

## Writing rules
- No sentence of more than 8 words shared with any other solution, industry or product page; no 7-word phrase shared either (blog titles used as link text excepted).
- Do not repeat headings from the linked product or industry page, or the industry page's one-line solution summaries. Section headings carry the page topic.
- The page covers its own stage only; point to the sibling page for adjacent stages (IA.md cannibalisation guard).
- Title 50-60 characters, description 140-155, exactly one H1.
- Guardrails from RULES.md apply. Healthcare: administrative only, privacy first, a "Please note" box, and messages that reveal no health information. Export: no compliance promise. Fleet: no GPS. Works: not ERP/MRP. Talent: not HRMS/payroll. Supply: not accounting or inventory ERP.

## Data keys
`title, desc, h1, topic` (lower-case phrase used in headings), `answer, notice?` , `fails[(heading,text)]`, `steps[(heading,who,what)]`, `asset{h, intro, cols, rows, note}`, `fit, limit`, `measures[(name,how to read)]`, `mistakes[(heading,text)]`, `faq[(q,a)]`, `related[(solution slug,reason)]`, `blogs[slug]`, `cta(heading,text)`.

## Checked by check_site.py
`solution-words` (350-600 visible words), `solution-parts` (steps, 4-6 FAQs and schema match, product and industry links, a "Sample" asset), `dup-sentences` and `dup-phrases` across solution, industry and product pages, and `dup-headings`.
