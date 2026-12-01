# URL changes: old site to new site

Generated from `docs/URL_MAP.csv` by `docs/tools/make_url_changes.py`. Do not edit by hand; edit the CSV and re-run the script.

Use this file for Search Console, analytics annotations and checking that old links still land somewhere sensible.

## Summary

| Action | Count | What it means |
|---|---|---|
| Removed | 42 | Returns 410 Gone (or 404 on hosts that cannot send 410). No replacement page. |
| Redirected | 28 | 301 to the closest relevant page. |
| Updated | 30 | Same URL, new content or layout. |
| New | 58 | URL did not exist before. |
| Kept | 1 | Unchanged. |

## Removed (42)

Old city and state landing pages with no genuinely relevant replacement. Each has rules for the URL with and without `index.html` where applicable.

| URL | Status | Reason |
|---|---|---|
| /ai-whatsapp-automation-arrah/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-ayodhya/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-azamgarh/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-bhagalpur/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-bihar-sharif/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-bokaro/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-darbhanga/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-deoghar/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-dhanbad/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-gaya/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-gorakhpur/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-jamshedpur/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-jaunpur/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-lucknow/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-mirzapur/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-muzaffarpur/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-patna/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-prayagraj/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-purnia/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-ranchi/ | 410 | City landing page removed; no genuinely relevant replacement |
| /ai-whatsapp-automation-varanasi/ | 410 | City landing page removed; no genuinely relevant replacement |
| /bihar/arrah/ | 410 | Legacy source of removed city page; 410 to match |
| /bihar/bhagalpur/ | 410 | Legacy source of removed city page; 410 to match |
| /bihar/bihar-sharif/ | 410 | Legacy source of removed city page; 410 to match |
| /bihar/darbhanga/ | 410 | Legacy source of removed city page; 410 to match |
| /bihar/gaya/ | 410 | Legacy source of removed city page; 410 to match |
| /bihar/muzaffarpur/ | 410 | Legacy source of removed city page; 410 to match |
| /bihar/patna/ | 410 | Legacy source of removed city page; 410 to match |
| /bihar/purnia/ | 410 | Legacy source of removed city page; 410 to match |
| /jharkhand/bokaro/ | 410 | Legacy source of removed city page; 410 to match |
| /jharkhand/deoghar/ | 410 | Legacy source of removed city page; 410 to match |
| /jharkhand/dhanbad/ | 410 | Legacy source of removed city page; 410 to match |
| /jharkhand/jamshedpur/ | 410 | Legacy source of removed city page; 410 to match |
| /jharkhand/ranchi/ | 410 | Legacy source of removed city page; 410 to match |
| /uttar-pradesh/ayodhya/ | 410 | Legacy source of removed city page; 410 to match |
| /uttar-pradesh/azamgarh/ | 410 | Legacy source of removed city page; 410 to match |
| /uttar-pradesh/gorakhpur/ | 410 | Legacy source of removed city page; 410 to match |
| /uttar-pradesh/jaunpur/ | 410 | Legacy source of removed city page; 410 to match |
| /uttar-pradesh/lucknow/ | 410 | Legacy source of removed city page; 410 to match |
| /uttar-pradesh/mirzapur/ | 410 | Legacy source of removed city page; 410 to match |
| /uttar-pradesh/prayagraj/ | 410 | Legacy source of removed city page; 410 to match |
| /uttar-pradesh/varanasi/ | 410 | Legacy source of removed city page; 410 to match |

## Redirected (28)

| Old URL | New URL | Status | Reason |
|---|---|---|---|
| /about/ | /about-autenflo/ | 301 | Legacy; unchanged |
| /ai-automation-for-businesses/ | /industries/ | 301 | Old industries hub replaced by new hub |
| /ai-automation-for-clinics-and-hospitals/ | /industries/healthcare/ | 301 | Direct equivalent |
| /ai-automation-for-coaching-institutes/ | /industries/education-training/ | 301 | Direct equivalent |
| /ai-automation-for-d2c-and-retail/ | /industries/ | 301 | No matching industry in new lineup; hub is closest relevant page |
| /ai-automation-for-hotels-and-travel/ | /industries/ | 301 | Legacy; previously -> transport page; hotels/travel is not logistics, so hub |
| /ai-automation-for-professional-services-and-agencies/ | /industries/ | 301 | No matching industry in new lineup; hub is closest relevant page |
| /ai-automation-for-real-estate/ | /industries/real-estate/ | 301 | Direct equivalent |
| /ai-automation-for-retail-shops/ | /industries/ | 301 | Legacy; previously -> d2c-and-retail (now redirected); point straight to hub, no chain |
| /ai-automation-for-transport-and-logistics/ | /industries/logistics-transportation/ | 301 | Direct equivalent |
| /ai-automation-for-wholesale-and-hardware/ | /industries/wholesale-distribution/ | 301 | Legacy; wholesale is now a genuine equivalent industry page |
| /ai-training/ | /ai-training-for-schools-and-colleges/ | 301 | Legacy; unchanged |
| /ai-whatsapp-automation-bihar-up-jharkhand/ | /integrations/whatsapp/ | 301 | Cities hub removed; same topic maps to WhatsApp integration page |
| /ai-whatsapp-automation-bihar/ | /integrations/whatsapp/ | 301 | State hub removed; topic (AI WhatsApp automation) maps to WhatsApp integration page |
| /ai-whatsapp-automation-jharkhand/ | /integrations/whatsapp/ | 301 | State hub removed; topic (AI WhatsApp automation) maps to WhatsApp integration page |
| /ai-whatsapp-automation-uttar-pradesh/ | /integrations/whatsapp/ | 301 | State hub removed; topic (AI WhatsApp automation) maps to WhatsApp integration page |
| /bihar/ | /integrations/whatsapp/ | 301 | Legacy source; previously -> state hub (removed); rewritten to avoid chain |
| /blog/customer-follow-up-1-3-7-din-rule-templates/ | /blog/follow-up-kab-karein-bina-pareshan-kiye/ | 301 | Legacy blog slug (also .html and no-slash variants); unchanged |
| /blog/follow-up-1-3-7-din-ka-rule/ | /blog/follow-up-kab-karein-bina-pareshan-kiye/ | 301 | Legacy blog slug (also .html and no-slash variants); unchanged |
| /blog/missed-enquiry-check-khud-kaise-karein/ | /blog/whatsapp-par-customer-ko-reply-kaise-dein-rules/ | 301 | Legacy blog slug (also .html and no-slash variants); unchanged |
| /blog/missed-whatsapp-enquiry-kaise-check-karein-7-din/ | /blog/whatsapp-par-customer-ko-reply-kaise-dein-rules/ | 301 | Legacy blog slug (also .html and no-slash variants); unchanged |
| /blog/whatsapp-par-60-second-me-reply/ | /blog/whatsapp-customer-reply-ready-templates/ | 301 | Legacy blog slug (also .html and no-slash variants); unchanged |
| /blog/whatsapp-par-customer-ko-60-second-me-reply-kaise-dein/ | /blog/whatsapp-customer-reply-ready-templates/ | 301 | Legacy blog slug (also .html and no-slash variants); unchanged |
| /cities/ | /integrations/whatsapp/ | 301 | Legacy source; previously -> cities hub (now removed); rewritten to avoid chain |
| /jharkhand/ | /integrations/whatsapp/ | 301 | Legacy source; previously -> state hub (removed); rewritten to avoid chain |
| /privacy/ | /privacy-policy/ | 301 | Legacy; unchanged |
| /terms/ | /terms-of-service/ | 301 | Legacy; unchanged |
| /uttar-pradesh/ | /integrations/whatsapp/ | 301 | Legacy source; previously -> state hub (removed); rewritten to avoid chain |

## Updated (30)

Same URL, rebuilt content. Ask Search Console to re-crawl the important ones after deploy.

| URL | What changed |
|---|---|
| / | Rewrite around 8-product ecosystem |
| /404.html | New chrome, English copy, links to products |
| /about-autenflo/ | Keep URL for equity; rewrite as software company; fix Patna/Muzaffarpur inconsistency |
| /ai-training-for-schools-and-colleges/ | Keep URL; out of main nav; keep own pricing; form without fake success |
| /blog/ | Category navigation, neutral copy |
| /blog/ai-se-business-manual-kaam-automate/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/bihar-business-whatsapp-automation-guide/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/bihar-schools-ai-training/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/business-me-ai-ka-use-kaise-karein/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/clinic-no-show-kam-karne-ke-tareeke/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/clinic-whatsapp-appointment-reminder-setup/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/coaching-admission-enquiry-reply-templates/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/coaching-institute-whatsapp-automation-admission-fees/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/college-students-ai-training/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/customer-follow-up-message-template-hindi/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/follow-up-kab-karein-bina-pareshan-kiye/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/muzaffarpur-retail-transport-ai-use/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/muzaffarpur-vyapari-ai-automation/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/patna-ai-automation-kharcha-staff-vs-ai/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/patna-business-ai-automation-kahan-se-shuru-karein/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/real-estate-lead-follow-up-automation-guide/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/site-visit-follow-up-property-dealer-templates/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/whatsapp-business-app-vs-api-bihar/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/whatsapp-customer-reply-ready-templates/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /blog/whatsapp-par-customer-ko-reply-kaise-dein-rules/ | Keep URL; category, related product, schema; market-neutral title/intro where regional |
| /llms-full.txt | Rewrite for new products/industries |
| /llms.txt | Rewrite for software positioning |
| /privacy-policy/ | New chrome; fill placeholders (owner/lawyer); remove regional wording |
| /sitemap.xml | Regenerate from new registry |
| /terms-of-service/ | New chrome; remove fixed pricing/offers; owner/lawyer review |

## New (58)

| URL | Purpose |
|---|---|
| /blog/category/education-training/ | Blog category page |
| /blog/category/general/ | Blog category page |
| /blog/category/healthcare/ | Blog category page |
| /blog/category/real-estate/ | Blog category page |
| /contact/ | Contact and Book a Demo (#demo) |
| /industries/ | Industries hub |
| /industries/education-training/ | Education & Training industry page |
| /industries/export-trade/ | Export & International Trade industry page |
| /industries/healthcare/ | Healthcare industry page |
| /industries/logistics-transportation/ | Logistics & Transportation industry page |
| /industries/manufacturing/ | Manufacturing industry page |
| /industries/real-estate/ | Real Estate industry page |
| /industries/recruitment-staffing/ | Recruitment & Staffing industry page |
| /industries/wholesale-distribution/ | Wholesale & Distribution industry page |
| /integrations/ | Integrations hub |
| /integrations/accounting-software/ | Integration page (Planned) |
| /integrations/crm/ | Integration page (Planned) |
| /integrations/email/ | Integration page (Planned) |
| /integrations/payment-gateways/ | Integration page (Planned) |
| /integrations/spreadsheets/ | Integration page (Planned) |
| /integrations/whatsapp/ | Integration page (Planned) |
| /products/ | Products hub |
| /products/care/ | Care product page |
| /products/cargo/ | Cargo product page |
| /products/enroll/ | Enroll product page |
| /products/estate/ | Estate product page |
| /products/fleet/ | Fleet product page |
| /products/supply/ | Supply product page |
| /products/talent/ | Talent product page |
| /products/works/ | Works product page |
| /resources/ | Resources hub |
| /resources/choose-first-workflow-to-automate/ | Operations guide: choosing the first workflow to automate |
| /resources/data-handling-basics-for-operations-software/ | Operations guide: data handling basics for operations software |
| /resources/how-to-evaluate-operations-software/ | Operations guide: how to evaluate operations software vendors |
| /resources/spreadsheets-vs-operations-software/ | Explainer: spreadsheets versus purpose-built operations software |
| /resources/what-automation-can-and-cannot-do/ | Automation explainer: what automation can and cannot do |
| /resources/whatsapp-business-app-vs-platform/ | Workflow guide: WhatsApp Business app versus the WhatsApp Business Platform |
| /solutions/ | Solutions hub |
| /solutions/admission-management/ | Education & Training: solution page |
| /solutions/buyer-enquiry-management/ | Export & International Trade: solution page |
| /solutions/candidate-interview-management/ | Recruitment & Staffing: solution page |
| /solutions/client-vacancy-management/ | Recruitment & Staffing: solution page |
| /solutions/clinic-appointment-management/ | Healthcare: solution page |
| /solutions/distributor-sales-management/ | Wholesale & Distribution: solution page |
| /solutions/export-document-coordination/ | Export & International Trade: solution page |
| /solutions/export-order-management/ | Export & International Trade: solution page |
| /solutions/job-work-tracking/ | Manufacturing: solution page |
| /solutions/outstanding-payment-collection/ | Wholesale & Distribution: solution page |
| /solutions/patient-follow-up/ | Healthcare: solution page |
| /solutions/placement-management/ | Recruitment & Staffing: solution page |
| /solutions/production-workflow-management/ | Manufacturing: solution page |
| /solutions/proof-of-delivery-management/ | Logistics & Transportation: solution page |
| /solutions/real-estate-lead-management/ | Real Estate: solution page |
| /solutions/retailer-order-management/ | Wholesale & Distribution: solution page |
| /solutions/site-visit-management/ | Real Estate: solution page |
| /solutions/student-fee-follow-up/ | Education & Training: solution page |
| /solutions/student-retention-engagement/ | Education & Training: solution page |
| /solutions/vehicle-dispatch-management/ | Logistics & Transportation: solution page |

## Kept (1)

| URL | Note |
|---|---|
| /robots.txt | Keep AI crawler allow rules |
