# Declutter: prompts for part 2 and part 3

Upload the latest project zip (autenflo-part-1.zip, or the zip from part 2) to the new chat, then paste ONE prompt below. Do part 2 first, then part 3.

---

## PROMPT FOR PART 2 (home page and hub pages)

You are continuing work on the Autenflo static site project in the uploaded zip. Read docs/RULES.md and the end of docs/PHASE_LOG.md first (use grep/sed/head, do not cat large files). Edit only the Python generator, CSS and JS, then rebuild with `cd generator && python3 build_site.py`. Never hand-edit autenflo-site/. Do not ask questions; decide and log.

Context: this is the FINAL live site, not a demo. The owner is tired of explanation text everywhere (for example "How this form works...", repeated "illustrative sample data" sentences, "Nothing here is connected to a real system", "Click anything in X, it runs on...", small subtitle lines under every section heading, "Every product page includes a dashboard..."). Part 1 is already done (address removed everywhere, contact page decluttered, form note removed). Do NOT add any postal address anywhere.

Your job, PART 2 of 3: declutter these pages only: Home, Products hub, Industries hub, Solutions hub, Resources hub, About, Guides index, footer, header/mega menu, the sticky "Book a Demo" bar, demo launcher bands (demos.band / demos.tryout_grid), and home_ux.py/home.js hero text.
1. Remove every explanatory/disclaimer sentence in body copy, sub-headings (`sub`/`lead` lines that only explain the section), notes, captions and helper text. Keep a short heading plus the content itself.
2. Remove repeated sections that say the same thing (for example two or three "how it works", "why Autenflo", "honest demos", "what to expect", "explore on your own" style blocks on one page). Keep at most one short proof-free section per idea. Pages should feel short and scannable.
3. Keep only what rules require: the label "Illustrative sample data" stays INSIDE dashboard/demo previews and the drawer (small label, once per dashboard), and status labels stay "Interactive demo" or "Planned". Do not add claims, customers, stats or testimonials. Keep product guardrail wording only where a product is described (one short line, not repeated).
4. Keep SEO basics on every page: unique title and meta description, one H1, canonical, breadcrumbs and BreadcrumbList, FAQ with FAQPage schema only if the FAQ stays visible. If you delete a visible FAQ, delete its schema too.
5. Do not change URLs. Do not touch product, industry, solution, guide detail pages or blog posts (that is part 3).
6. check_site.py has word-count and duplicate rules that will fail after trimming. Lower the minimums only for the pages you changed, log each change in PHASE_LOG.md, and do not weaken checks for other pages.
7. Rebuild, run `python3 docs/tools/check_site.py --phase 11` and `python3 docs/tools/smoke_demos.py`. Fix errors.
8. Phase end: append "Declutter part 2 of 3" to docs/PHASE_LOG.md (status, files changed, decisions, what remains). Zip the whole project (root folder autenflo-project/) as autenflo-part-2.zip and present it. Final reply: at most 10 lines.
If budget runs low, stop starting new work, log what is done, zip, and mark PARTIAL with exact resume steps.

---

## PROMPT FOR PART 3 (detail pages, checks, docs, final QA)

You are continuing work on the Autenflo static site project in the uploaded zip. Read docs/RULES.md and the end of docs/PHASE_LOG.md first (use grep/sed/head, do not cat large files). Edit only the Python generator, CSS and JS, then rebuild with `cd generator && python3 build_site.py`. Never hand-edit autenflo-site/. Do not ask questions; decide and log.

Context: FINAL live site, not a demo. The owner wants no explanation clutter. Parts 1 and 2 are done (address removed everywhere, contact, home, hubs, about, footer, menus decluttered). Do NOT add any postal address anywhere.

Your job, PART 3 of 3:
1. Declutter the detail pages: 8 product pages (generator/products_data*.py, products template in build_site.py), 8 industry pages (industries_data.py), 20 solution pages (solutions_data*.py), 6 guide pages (guides_data.py), privacy-policy and terms (only remove filler, keep legal substance), 404, llms.txt, llms-full.txt, autenflo-site/README.txt source. For each: remove explanatory sub-lines, repeated disclaimers ("runs on illustrative sample data", "nothing is connected", "this page explains..."), duplicate sections and padding. Keep the core: what the product/solution does, who it is for, a short list of capabilities or steps, one dashboard preview, a short FAQ (visible FAQ + FAQPage schema together), related links, and one short guardrail line per product as required by RULES.md rule 3.
2. Keep "Illustrative sample data" label inside every dashboard/demo (once), status labels only "Interactive demo" or "Planned". No invented customers, stats, ratings.
3. Keep SEO basics: unique title (50-60 chars), meta description (140-155 chars), one H1, canonical, breadcrumbs, JSON-LD, internal links to related product/industry/solution. Keep URLs unchanged.
4. Update docs/SOLUTION_SPEC.md, docs/PRODUCT_SPEC.md and RULES.md so the new shorter length targets are the rule (for example solution pages 350 to 600 words, product pages 600 to 900, industry pages 600 to 900), and adjust docs/tools/check_site.py thresholds to match. Log every threshold change in PHASE_LOG.md.
5. Search the built site for leftovers and fix them in the generator: `grep -ril "how this form works\|not connected to a server\|Mishratola\|Gannipur" autenflo-site` must return nothing, and grep for repeated "illustrative sample data" in body copy outside dashboards.
6. Rebuild, run `python3 docs/tools/check_site.py --phase 11` (0 errors) and `python3 docs/tools/smoke_demos.py`. If Playwright is available, check the home, one product, one industry, one solution and Contact at 1280px and 390px for overflow and console errors.
7. Phase end: append "Declutter part 3 of 3" to docs/PHASE_LOG.md and docs/CHANGELOG.md. Zip the whole project (root folder autenflo-project/) as autenflo-final.zip and present it. Final reply: at most 10 lines.
If budget runs low, stop starting new work, log what is done, zip, and mark PARTIAL with exact resume steps.

## Next prompt: Part 3B-2 (final)

Continue the Autenflo static site project from the uploaded autenflo-part-3b1.zip. This is PART 3B-2 (FINAL). Read the end of docs/PHASE_LOG.md first (tail/grep, never cat large files). Edit only the Python generator, CSS, JS and docs; rebuild with `cd generator && python3 build_site.py`. Never hand-edit autenflo-site/. Do not ask questions; decide and log. Do NOT add any postal address anywhere. Steps 1 and 2 are DONE, do not redo them.

3. Update docs/RULES.md, docs/SOLUTION_SPEC.md and docs/PRODUCT_SPEC.md to the length targets: solution pages 350-600 words, product pages 550-900, industry pages 600-900, 5 FAQs on industry pages, 4-6 on solutions, guides 600-900 body words. Make sure these match docs/tools/check_site.py. Log every threshold change in PHASE_LOG.md (old values are in the step A entry; guide-words changed from minimum 800 to 600-900).
4. Rebuild, run `python3 docs/tools/check_site.py --phase 11` (0 errors) and `python3 docs/tools/smoke_demos.py`. With Playwright, check home, one product, one industry, one solution, one guide and Contact at 1280px and 390px for overflow and console errors.
5. Append "Declutter part 3 of 3 (step B)" with status DONE to docs/PHASE_LOG.md and docs/CHANGELOG.md. Run `grep -ril "how this form works\|not connected to a server\|Mishratola\|Gannipur" autenflo-site` (must return nothing). Zip the whole project (root folder autenflo-project/) as autenflo-final.zip and present it. Final reply: at most 10 lines. If budget runs low, stop new work, log, zip, and mark PARTIAL with exact resume steps.
