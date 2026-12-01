# IA: final information architecture

Status labels allowed: "Interactive demo" and "Planned" only. Language: new pages English (`lang="en"`); existing blogs Hinglish (`lang="hi-Latn"`).

## 1. URL tree

```
/                                   Home (update, Phase 5)
/products/                          Products hub
  /products/enroll/ /supply/ /estate/ /care/ /cargo/ /fleet/ /works/ /talent/
/industries/                        Industries hub (replaces /ai-automation-for-businesses/)
  /industries/education-training/
  /industries/wholesale-distribution/
  /industries/real-estate/
  /industries/healthcare/
  /industries/export-trade/
  /industries/logistics-transportation/
  /industries/manufacturing/
  /industries/recruitment-staffing/
/solutions/                         Solutions hub
  /solutions/<slug>/                20 pages (section 2)
/integrations/                      Integrations hub
  /integrations/whatsapp/ email/ spreadsheets/ payment-gateways/ crm/ accounting-software/
/resources/                         Resources hub
  /resources/<guide-slug>/          6 original guides (section 4)
/blog/                              Blog index (update)
  /blog/<existing 20 slugs>/        kept
  /blog/category/<category>/        education-training, healthcare, real-estate, general
/about-autenflo/                    About (kept URL, rewritten Phase 5)
/contact/                           Contact and Book a Demo (new, #demo anchor)
/ai-training-for-schools-and-colleges/   kept, moved out of main nav (Phase 9)
/privacy-policy/  /terms-of-service/     kept
/404.html
```

Hubs are created as noindex stubs in Phase 2 and made indexable by their owning phase (see PHASE_PLAN.md).

## 2. Solution pages (20)

| Slug | Industry | Product | Search intent | Why distinct |
|---|---|---|---|---|
| /solutions/admission-management/ | Education & Training | Enroll | how to manage admissions end to end (enquiry to enrolment) | Covers the full pipeline and stage definitions; not follow-up cadence or fees |
| /solutions/student-fee-follow-up/ | Education & Training | Enroll | how to chase student fees without awkwardness | Fees and reminders only; no admission pipeline content |
| /solutions/student-retention-engagement/ | Education & Training | Enroll | how to keep enrolled students engaged and reduce drop-off | Post-admission engagement; distinct from admissions and fees |
| /solutions/retailer-order-management/ | Wholesale & Distribution | Supply | how to collect and track retailer orders | Order intake to delivery status; not sales rep management or collections |
| /solutions/distributor-sales-management/ | Wholesale & Distribution | Supply | how to coordinate sales reps and dealer visits | Rep activity, beats, schemes; not order tracking |
| /solutions/outstanding-payment-collection/ | Wholesale & Distribution | Supply | how to track and recover dealer outstanding payments | Ageing and collection follow-up; not order intake |
| /solutions/real-estate-lead-management/ | Real Estate | Estate | how to qualify and follow up property leads | Lead qualification and assignment; not visit scheduling |
| /solutions/site-visit-management/ | Real Estate | Estate | how to schedule and follow up site visits | Visit scheduling, reminders, post-visit follow-up; not lead intake |
| /solutions/clinic-appointment-management/ | Healthcare | Care | how a clinic should manage appointment scheduling and reminders | Scheduling, doctor calendars, reminders; administrative only |
| /solutions/patient-follow-up/ | Healthcare | Care | how to run patient follow-ups and missed-visit recovery | Post-visit and missed-visit communication; not scheduling |
| /solutions/export-order-management/ | Export & International Trade | Cargo | how to manage export orders from enquiry to shipment | Order lifecycle and supplier coordination; not documents |
| /solutions/export-document-coordination/ | Export & International Trade | Cargo | how to coordinate export documentation checklists | Checklist and handover coordination; coordination aid, not compliance advice |
| /solutions/buyer-enquiry-management/ | Export & International Trade | Cargo | how to handle international buyer enquiries and follow-ups | Buyer CRM, quotations and follow-up; pre-order stage |
| /solutions/vehicle-dispatch-management/ | Logistics & Transportation | Fleet | how to allocate vehicles and drivers and coordinate dispatch | Allocation and dispatch; not proof of delivery |
| /solutions/proof-of-delivery-management/ | Logistics & Transportation | Fleet | how to collect and track proof of delivery | POD capture, exceptions, billing trigger; no GPS claims |
| /solutions/production-workflow-management/ | Manufacturing | Works | how to plan production orders and see work in progress | Planning, work orders, WIP; not job work |
| /solutions/job-work-tracking/ | Manufacturing | Works | how to track job work sent to and returned from vendors | Outward/inward job work only |
| /solutions/candidate-interview-management/ | Recruitment & Staffing | Talent | how to coordinate screening and interviews | Screening to interview scheduling; not placements |
| /solutions/placement-management/ | Recruitment & Staffing | Talent | how to track offers, joining and replacements | Offer to joining and replacement window; not interviews |
| /solutions/client-vacancy-management/ | Recruitment & Staffing | Talent | how staffing agencies manage client vacancies and invoicing | Client side: vacancies, invoicing, collections |

Cannibalisation guard: each solution page targets one stage of the workflow; the industry page targets the industry term, the product page targets the product name. Solutions must link up to both and not repeat their headings.

## 3. Integration pages

| URL | Integration | Status | Basis |
|---|---|---|---|
| /integrations/whatsapp/ | WhatsApp | Planned | No working integration found in the codebase; site only uses wa.me click-to-chat links |
| /integrations/email/ | Email | Planned | No working integration found in the codebase; site only uses wa.me click-to-chat links |
| /integrations/spreadsheets/ | Spreadsheets (CSV / Excel / Google Sheets import and export) | Planned | No working integration found in the codebase; site only uses wa.me click-to-chat links |
| /integrations/payment-gateways/ | Payment gateways | Planned | No working integration found in the codebase; site only uses wa.me click-to-chat links |
| /integrations/crm/ | CRM | Planned | No working integration found in the codebase; site only uses wa.me click-to-chat links |
| /integrations/accounting-software/ | Accounting software | Planned | No working integration found in the codebase; site only uses wa.me click-to-chat links |

Each page separates: what works today, what is planned, what it needs. Phase 9 may upgrade a status to "Interactive demo" only if a demo exists on the site.

## 4. Resources and blog structure

`/resources/` hub sections: Industry guides (links to industry pages and category pages), Workflow guides, Business operations guides, Automation explainers, Integration guides (links to /integrations/), Illustrative scenarios (section on the hub only, clearly labelled illustrative; no case-study pages and no customer claims), Blog by industry.

New original guides (Phase 9):

- /resources/choose-first-workflow-to-automate/ : Operations guide: choosing the first workflow to automate
- /resources/whatsapp-business-app-vs-platform/ : Workflow guide: WhatsApp Business app versus the WhatsApp Business Platform (replaces the earlier process-mapping guide, Phase 9B)
- /resources/spreadsheets-vs-operations-software/ : Explainer: spreadsheets versus purpose-built operations software
- /resources/data-handling-basics-for-operations-software/ : Operations guide: data handling basics for operations software
- /resources/how-to-evaluate-operations-software/ : Operations guide: how to evaluate operations software vendors
- /resources/what-automation-can-and-cannot-do/ : Automation explainer: what automation can and cannot do

The WhatsApp guide is English and product-neutral; the Hinglish blog post on the same theme stays separate (Phase 10 renames its regional title).

Blog categories: one per industry plus General. Only categories with posts get pages (built in Phase 10A, mapping in generator/blog_categories.py):

| Category | Posts |
|---|---|
| education-training | 4: bihar-schools-ai-training, coaching-admission-enquiry-reply-templates, coaching-institute-whatsapp-automation-admission-fees, college-students-ai-training |
| healthcare | 2: clinic-no-show-kam-karne-ke-tareeke, clinic-whatsapp-appointment-reminder-setup |
| real-estate | 2: real-estate-lead-follow-up-automation-guide, site-visit-follow-up-property-dealer-templates |
| general | 12: ai-se-business-manual-kaam-automate, bihar-business-whatsapp-automation-guide, business-me-ai-ka-use-kaise-karein, customer-follow-up-message-template-hindi, follow-up-kab-karein-bina-pareshan-kiye, muzaffarpur-retail-transport-ai-use, muzaffarpur-vyapari-ai-automation, patna-ai-automation-kharcha-staff-vs-ai, patna-business-ai-automation-kahan-se-shuru-karein, whatsapp-business-app-vs-api-bihar, whatsapp-customer-reply-ready-templates, whatsapp-par-customer-ko-reply-kaise-dein-rules |

Industries with no existing post (wholesale-distribution, export-trade, logistics-transportation, manufacturing, recruitment-staffing): no category page yet; recommend new posts after the 11 phases.

Regional-title posts to neutralise in Phase 10 (slugs kept): patna-business-ai-automation-kahan-se-shuru-karein, patna-ai-automation-kharcha-staff-vs-ai, muzaffarpur-vyapari-ai-automation, muzaffarpur-retail-transport-ai-use, bihar-business-whatsapp-automation-guide, bihar-schools-ai-training, whatsapp-business-app-vs-api-bihar.

## 5. Navigation
Home, Products, Industries, Solutions, Resources, About, Contact, Book a Demo (primary, links to /contact/#demo). Products mega menu: 8 items. Industries: 8. Solutions: hub plus top solution per industry. Resources: hub, guides, blog, integrations. Footer Company: About, Contact, Privacy, Terms, Training.

