# PRODUCT SPEC: structure of every product page

Used by Phase 3 (Enroll, Supply, Estate, Care) and reused by Phase 4 (Cargo, Fleet, Works, Talent).
Content lives in `generator/products_data.py` (copy) and `generator/dash_data.py` (dashboard JSON). The template is `product_page()` in `generator/build_site.py`. The dashboard engine is `generator/previews.js`.

## Current page structure
The compact template is intentionally problem-led. Do not restore removed sections merely to increase word count.
1. **Hero**: product name, industry, problem-first H1, concise lead, the honest "Interactive demo" badge and one product-specific guardrail where needed.
2. **Who it is for**: four roles or business types.
3. **Key capabilities**: six specific capabilities drawn from the approved product scope.
4. **Interactive demo**: one dashboard preview with a heading; dashboard content is excluded from the word count. The demo itself identifies its data as illustrative.
5. **How it works**: six industry-specific stages, one useful paragraph each.
6. **FAQ**: five visible questions with honest answers, matched exactly by FAQPage schema.
7. **Related**: relevant industry and solution links. The page closes with the shared demo CTA.

## Schema
SoftwareApplication (name, applicationCategory BusinessApplication, description, provider; no price, no ratings), FAQPage, BreadcrumbList.

## Hard requirements
- 550-900 visible words per page, excluding the dashboard section (checked by `check_site.py`, check `product-words`).
- No sentence of more than 8 words may be shared between two products (check `dup-sentences`). Template sentences therefore carry the product name or come from per-product data.
- Sample data uses fictional names and neutral USD amounts, no region-specific places.
- Title 50-60 characters, description 140-155, one H1, 40-60 word answer block near the top.
- Exactly five FAQs, visible and matched by one FAQPage schema block.
- Status labels: "Interactive demo" or "Planned" only. The interactive demo carries its own illustrative-data label; do not add explanatory copy around it.
- Keep product guardrails explicit: Supply is not accounting or inventory ERP; Care is administrative only and makes no clinical decisions; Cargo makes no automatic compliance promise; Fleet makes no GPS claim; Works is not ERP or MRP; Talent is not HRMS or payroll.

## Product scopes and dashboards (Phase 3)
- **Enroll** (Education & Training). Scope: enquiry and lead capture; lead assignment and counselling follow-ups; admission tracking; student records and communication; fee follow-up coordination; student retention and engagement. Dashboard: KPI row (new enquiries, counselling booked, admissions, fees due); kanban Enquiry, Counselling, Application, Admitted, Fee pending; student drawer with follow-up timeline and fee status.
- **Supply** (Wholesale & Distribution). Scope: retailer and dealer management; sales representative coordination; order collection and tracking; schemes and offers; dispatch coordination; outstanding payments and collections; supplier coordination and reporting. Not a replacement for accounting or inventory ERP. Dashboard: KPI row; orders table filterable by status and area (dealer, order value, status, scheme applied); outstanding ageing bars (0-15, 16-30, 31-60, 60+ days); sales rep activity list; dispatch checklist.
- **Estate** (Real Estate). Scope: property enquiries and lead qualification; agent and sales team coordination; property inventory; site visit scheduling; negotiation and booking tracking; payment milestones and documentation; post-booking customer coordination. Dashboard: lead list with Hot/Warm/Cold badges and the rule behind each; inventory cards (Available, Held, Booked); day view of site visits; booking milestone stepper with payment schedule.
- **Care** (Healthcare). Scope: patient registration and enquiries; appointment coordination; doctor schedule management; reminders and follow-ups; missed-visit recovery; repeat-visit coordination; billing status and patient communication. Administrative operations only, no clinical diagnosis or treatment decisions. Privacy is a high-priority requirement: the page states how data is handled, without claiming certifications. Dashboard: schedule columns per doctor; missed-visit recovery list; reminder queue (Sent, Pending); a note that all patient data shown is fictional.

## Dashboard engine (`previews.js`)
Mount: `<div class="pv" data-preview="<slug>">` plus `<script type="application/json" id="pv-data-<slug>">`. No network calls. Components: `kpi`, `kanban`, `table`, `stepper`, `schedule` (layouts list, columns, day), `bars`, `checklist`, `cards`, `note`. Interactions: tabs, filters, row or card click opens the detail drawer, "Move to next stage" / "Mark done" style actions update the preview (KPIs bind to live counts), Reset restores the sample state.
