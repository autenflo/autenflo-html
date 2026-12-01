# AUDIT: existing Autenflo site (as uploaded)

Source: autenflo-site-with-blogs zip. Generator: `generator/` (Python, 602-line `build_site.py`). Output: `autenflo-site/` (static HTML, 59 HTML files incl. 404). Findings below are from reading the code and generated HTML.

## 1. Key findings

- Site is generated: `build_site.py` + data modules (`industry_data.py`, `city_data.py`, `cities.json`, `blog_posts_1..4.py`, `blog_extra*.py`, `blog_data.py`) + static fragments (`home.html`, `training.html`, `sprite.html`, `bg.html`, `learn.svg`) + CSS/JS (`global.css`, `extra.css`, `home.js`; `site.js` is an inline string inside build_site.py).
- Everything shares one `page()` wrapper (head, GA tag, announcement bar `.ann`, HEADER, FOOTER, floating WhatsApp button FAB). **`<html lang="hi-Latn">` and `og:locale hi_IN` are hard-coded** in `page()`: new English pages need a per-page lang/locale parameter (Phase 2).
- Site chrome (header mega menu + mobile menu + footer) contains a Cities menu and city lists, so every one of the 59 pages links to city/state pages. Removing them means changing `_mega_menu`, `_mobile_menu`, `_footer` once, not editing pages.
- Pricing and service-model messaging is global: announcement bar offer ("Startups ... FREE Branding Consulting"), pricing section on home, setup Rs 14,999 / monthly Rs 5,999 in schema, llms.txt and many pages, "free process audit" CTA text.
- Forms use **Netlify Forms** (`data-netlify="true"`, `action="/"`, honeypot on the home form). No JS fetch handler: success is whatever Netlify shows after a native POST. This suggests the live host is Netlify (assumption; confirm in DEPLOY step).
- Analytics: Google tag `G-6012ZHG9SS` loaded on every page, plus a `whatsapp_click` gtag event for any `wa.me` link (in site.js). Keep when rebuilding the shell.
- Contact facts present in code: hello@autenflo.com; WhatsApp +91 88490 31907 (`wa.me/918849031907`); address Mishratola, Gannipur, Muzaffarpur, Bihar; Instagram and LinkedIn URLs (see About/footer).
- No forbidden internal-tooling or voice-product mentions found in any page (clean).
- Redirect system is generated at the bottom of `build_site.py` from `OLD` / `OLD_POST_REDIRECT` lists into `_redirects`, `.htaccess`, `generator/redirect-map.csv`. Several legacy redirects point at city pages, which will all be removed, so they must be rewritten (no chains).
- Legal pages (About, Privacy, Terms) still contain `[ ]` placeholders / HTML comments for the owner to fill and lawyer review (per README.txt). Flag for the final phase.
- No working integrations exist in this codebase (site is marketing-only; WhatsApp is click-to-chat links). All integration pages therefore default to "Planned".

## 2. Page inventory (59 generated files)

Sitemap: 58 URLs (all pages except 404.html). Types are inferred from URL patterns.

| URL | Type | Title | H1 | In sitemap | JSON-LD types |
|---|---|---|---|---|---|
| /404.html | other | Page nahi mila / autenflo | Ye page nahi mila. | no |  |
| /about-autenflo/ | about | About autenflo / AI Back-office for Business, Patna, Bihar | Hum kaun hain: Hindi me, aapke saath baith kar AI lagate hai | yes | AboutPage, BreadcrumbList, Organization, ProfessionalService, WebSite |
| /ai-automation-for-businesses/ | industries-hub | Industries ke liye AI WhatsApp Automation / autenflo | Aapke business ke liye AI: industry ke hisaab se. | yes | BreadcrumbList, Organization, ProfessionalService |
| /ai-automation-for-clinics-and-hospitals/ | industry | Clinic & Hospital AI WhatsApp Automation / autenflo | Clinic aur hospital ke reception ko calls se AI bachata hai. | yes | BreadcrumbList, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-automation-for-coaching-institutes/ | industry | Coaching Institute AI WhatsApp Automation / autenflo | Coaching aur school ke liye AI jo admission season me ek bhi | yes | BreadcrumbList, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-automation-for-d2c-and-retail/ | industry | D2C & Retail ke liye AI WhatsApp Automation / autenflo | D2C aur retail ke liye AI jo shaadi aur festival ki bheed me | yes | BreadcrumbList, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-automation-for-professional-services-and-agencies/ | industry | Professional Services & Agencies ke liye AI Automation / autenflo | CA, vakeel aur agencies ke liye AI jo documents, due date au | yes | BreadcrumbList, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-automation-for-real-estate/ | industry | Real Estate Agents ke liye AI WhatsApp Automation / autenflo | Real estate me AI jo har lead ko site visit tak le jata hai. | yes | BreadcrumbList, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-automation-for-transport-and-logistics/ | industry | Transport & Logistics ke liye AI WhatsApp Automation / autenflo | Transport aur logistics ke liye AI jo "gaadi kahan hai" ke h | yes | BreadcrumbList, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-training-for-schools-and-colleges/ | training | AI Training for Schools, Colleges & ITIs / autenflo | Apne students aur staff koAI sikhaiye, Hindi me. | yes | BreadcrumbList, Offer, Organization, ProfessionalService, Service |
| /ai-whatsapp-automation-arrah/ | city | AI Business Automation in Arrah / Retail / autenflo | Arrah me dukaan chalao, enquiry AI sambhale | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-ayodhya/ | city | AI Business Automation in Ayodhya / Cab / autenflo | Ayodhya ke cab aur dukaan: booking aur enquiry, 24x7 | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-azamgarh/ | city | AI Business Automation in Azamgarh / Coaching / autenflo | Azamgarh ke school aur coaching ke liye: enquiry se admissio | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-bhagalpur/ | city | AI Business Automation in Bhagalpur / Silk / autenflo | Bhagalpur ke silk aur garment seller ke liye: rate, catalogu | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-bihar-sharif/ | city | AI Business Automation in Bihar Sharif / Retail / autenflo | Bihar Sharif me chhota business, bada system | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-bihar-up-jharkhand/ | cities-hub | AI Business Automation in Bihar, UP, Jharkhand / autenflo | Apna shehar chuniye, dekhiye AI aapke business me kya badleg | yes | BreadcrumbList, CollectionPage, FAQPage, ItemList, Organization, ProfessionalService, WebSite |
| /ai-whatsapp-automation-bihar/ | state-hub | AI Business Automation in Bihar: 8 Cities / autenflo | Gaya se Purnia tak: har enquiry ka turant jawab. | yes | BreadcrumbList, CollectionPage, FAQPage, ItemList, Organization, ProfessionalService, WebSite |
| /ai-whatsapp-automation-bokaro/ | city | AI Business Automation in Bokaro / Transport / autenflo | Bokaro ke dukandaar aur coaching ke liye 24x7 reply | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-darbhanga/ | city | AI Business Automation in Darbhanga / Makhana / autenflo | Darbhanga ke makhana seller aur retail business ke liye AI | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-deoghar/ | city | AI Business Automation in Deoghar / Cab / autenflo | Deoghar ke cab aur peda dukaan ke liye AI assistant | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-dhanbad/ | city | AI Business Automation in Dhanbad / Transport / autenflo | Dhanbad ke dukandaar aur clinic ke liye: har customer ko jaw | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-gaya/ | city | AI Business Automation in Gaya / Cab / autenflo | Gaya ke cab aur tour operator ke liye AI booking assistant | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-gorakhpur/ | city | AI Business Automation in Gorakhpur / Clinics / autenflo | Gorakhpur ke hospital, dukaan aur coaching ke liye 24x7 repl | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-jamshedpur/ | city | AI Business Automation in Jamshedpur / Transport / autenflo | Jamshedpur ke chhote udyog ke liye AI jo hisaab aur reminder | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-jaunpur/ | city | AI Business Automation in Jaunpur / Coaching / autenflo | Jaunpur ke coaching aur dukandaar ke liye 24x7 assistant | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-jharkhand/ | state-hub | AI Business Automation in Jharkhand: 5 Cities / autenflo | Ranchi se Dhanbad tak: reply, follow-up, hisaab, sab AI se. | yes | BreadcrumbList, CollectionPage, FAQPage, ItemList, Organization, ProfessionalService, WebSite |
| /ai-whatsapp-automation-lucknow/ | city | AI Business Automation in Lucknow / Clinics / autenflo | Lucknow ka business ab customer ko nahi rukata | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-mirzapur/ | city | AI Business Automation in Mirzapur / Retail / autenflo | Mirzapur ke exporter ke liye: buyer ko turant jawab | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-muzaffarpur/ | city | AI Business Automation in Muzaffarpur / Retail / autenflo | Muzaffarpur ke trader ke liye, enquiry se dispatch tak | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-patna/ | city | AI Business Automation in Patna / Coaching / autenflo | Patna me enquiry aati hai har waqt. Jawab bhi do, har waqt | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-prayagraj/ | city | AI Business Automation in Prayagraj / Coaching / autenflo | Prayagraj ke coaching aur travel business ke liye AI assista | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-purnia/ | city | AI Business Automation in Purnia / Transport / autenflo | Purnia ke vyapari ke liye AI jo kabhi chhutti nahi leta | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-ranchi/ | city | AI Business Automation in Ranchi / Real Estate / autenflo | Ranchi ke clinic, coaching aur dukaan ke liye AI | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /ai-whatsapp-automation-uttar-pradesh/ | state-hub | AI Business Automation in Uttar Pradesh / autenflo | Lucknow se Gorakhpur tak: enquiry se payment tak, sab AI se. | yes | BreadcrumbList, CollectionPage, FAQPage, ItemList, Organization, ProfessionalService, WebSite |
| /ai-whatsapp-automation-varanasi/ | city | AI Business Automation in Varanasi / Tours / autenflo | Varanasi ke yatri aur khareedar, dono ko turant jawab | yes | BreadcrumbList, City, FAQPage, Offer, Organization, ProfessionalService, Service, WebPage, WebSite |
| /blog/ai-se-business-manual-kaam-automate/ | blog-post | AI Se Business Ke 5 Manual Kaam Automate Kaise Karein | AI Se Business Ke 5 Manual Kaam Automate Kaise Karein | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/bihar-business-whatsapp-automation-guide/ | blog-post | Bihar Business Ke Liye WhatsApp Automation: Poori Guide | Bihar Ke Business Ke Liye WhatsApp Automation: Poori Guide | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/bihar-schools-ai-training/ | blog-post | Bihar Ke Schools Me AI Training: Kya Sikhayein Aur Kaise | Bihar Ke Schools Me AI Training: Kya Sikhayein Aur Kaise | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/business-me-ai-ka-use-kaise-karein/ | blog-post | Business Me AI Ka Use Kaise Karein: 10 Aasaan Tareeke | Business Me AI Ka Use Kaise Karein: 10 Aasaan Tareeke | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/clinic-no-show-kam-karne-ke-tareeke/ | blog-post | Clinic Me No-Show Kaise Kam Karein: 5 Practical Tareeke | Clinic Me No-Show Kaise Kam Karein: 5 Practical Tareeke | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/clinic-whatsapp-appointment-reminder-setup/ | blog-post | Clinic Ke Liye WhatsApp Appointment Reminder: Setup Guide | Clinic Ke Liye WhatsApp Appointment Reminder: Setup Guide | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/coaching-admission-enquiry-reply-templates/ | blog-post | Coaching Admission Enquiry Ka Reply Kaise Karein: Templates | Coaching Me Admission Enquiry Ka Reply Kaise Karein (Templat | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/coaching-institute-whatsapp-automation-admission-fees/ | blog-post | Coaching Institute WhatsApp Automation: Admission Se Fees | Coaching Institute Ke Liye WhatsApp Automation: Admission Se | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/college-students-ai-training/ | blog-post | College Students Ke Liye AI Training: Kya Sikhna Chahiye | College Students Ke Liye AI Training: Kya Sikhna Chahiye | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/customer-follow-up-message-template-hindi/ | blog-post | Customer Follow Up Message Template Hindi Me (Copy-Paste) | Customer Follow Up Message Template Hindi Me (Copy-Paste) | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/follow-up-kab-karein-bina-pareshan-kiye/ | blog-post | Follow-up Kab Karein: Bina Pareshan Kiye Message Bhejein | Follow-up Kab Karein: Customer Ko Pareshan Kiye Bina Message | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/ | blog-index | Business, AI aur Marketing Tips / autenflo Blog Hindi | Leads, follow-up aur reply: seedhi bhasha me. | yes | Blog, BlogPosting, BreadcrumbList, Organization, ProfessionalService |
| /blog/muzaffarpur-retail-transport-ai-use/ | blog-post | Muzaffarpur Retail Aur Transport Business Me AI Ka Use | Muzaffarpur Me Retail Aur Transport Business Me AI Ka Use | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/muzaffarpur-vyapari-ai-automation/ | blog-post | Muzaffarpur Vyapari Ke Liye AI Automation Kaise Chalta Hai | Muzaffarpur Ke Vyapari Ke Liye AI Automation: Kaise Kaam Kar | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/patna-ai-automation-kharcha-staff-vs-ai/ | blog-post | Patna Me AI Automation Ka Kharcha: Staff Vs AI | Patna Me AI Automation Ka Kharcha: Staff Vs AI Ka Hisaab | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/patna-business-ai-automation-kahan-se-shuru-karein/ | blog-post | Patna Business Me AI Automation: Kahan Se Shuru Karein | Patna Ke Business Me AI Automation: Kahan Se Shuru Karein | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/real-estate-lead-follow-up-automation-guide/ | blog-post | Real Estate Lead Follow-up Automation: Dealer Ke Liye Guide | Real Estate Lead Follow-up Automation: Property Dealer Ke Li | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/site-visit-follow-up-property-dealer-templates/ | blog-post | Site Visit Ke Baad Follow-up: Property Dealer Ke Templates | Site Visit Ke Baad Follow-up: Property Dealer Ke Message Tem | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/whatsapp-business-app-vs-api-bihar/ | blog-post | WhatsApp Business App Vs API: Bihar Ke Vyapari Kya Chunein | WhatsApp Business App Vs API: Bihar Ke Vyapari Kya Chunein | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/whatsapp-customer-reply-ready-templates/ | blog-post | WhatsApp Par Customer Ko Professional Reply: 15 Templates | WhatsApp Par Customer Ko Professional Reply: 15 Ready Templa | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| /blog/whatsapp-par-customer-ko-reply-kaise-dein-rules/ | blog-post | WhatsApp Par Customer Ko Reply Kaise Dein: 7 Zaroori Rules | WhatsApp Par Customer Ko Reply Kaise Dein: 7 Zaroori Rules | yes | BlogPosting, BreadcrumbList, FAQPage, ImageObject, Organization, ProfessionalService, WebPage |
| / | home | autenflo: AI Business Automation for Bihar, UP, Jharkhand | Zyada bikri.Time par payment.Kam staff kharcha.Sab AI se. | yes | ContactPoint, FAQPage, Organization, ProfessionalService, WebSite |
| /privacy-policy/ | legal | Privacy Policy: Aapka Data Kaise Use Hota Hai / autenflo | Privacy Policy: aapka data, saaf shabdon me | yes | BreadcrumbList, Organization, ProfessionalService, WebPage, WebSite |
| /terms-of-service/ | legal | Terms of Service: Charges, AI Seema, Cancellation / autenflo | Terms: kya milta hai, kya nahi, aur band kaise karein | yes | BreadcrumbList, Organization, ProfessionalService, WebPage, WebSite |

Count by type: 21 city, 3 state hub, 1 cities hub, 6 industry, 1 industries hub, 20 blog posts, 1 blog index, home, about, training, privacy, terms, 404.

## 3. Design system (preserve)

CSS variables (`:root` in `generator/global.css`):

```css
--bg: #fff;
--ink: #1A2233;
--mut: #586275;
--line: #E4E8F0;
--tint: #F6F8FB;
--blue: #D9E8FF;
--lav: #E7E0FB;
--mint: #D6F2E4;
--peach: #FFE3D4;
--butter: #FFF1BF;
--blue-d: #2D60B5;
--lav-d: #6A4FC4;
--green-d: #1B7A53;
--coral: #E0583F;
--wa: #25D366;
--r: 18px;
--sh: 0 1px 2px rgba(26,34,51,.05),0 10px 28px rgba(26,34,51,.07);
--f: Inter,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
--display: var(--f);
--mono: var(--f);
--serif: var(--f);
```
Fonts: Inter 400-800 from Google Fonts (async stylesheet + preconnect); `--display/--mono/--serif` all map to Inter. Breakpoints: 1060px (desktop nav collapses to `.mnav`), 980, 820, 700, 560. `prefers-reduced-motion` handled in global.css. Style notes in file header: flat fills, soft borders and shadows, no gradients, no blobs, no italics.

Component class names (grouped from CSS and generator code; verify against markup before reuse):

- **Layout/type:** .wrap .sec .sub .lead .eyebrow .wide .h1s .rv (scroll reveal; `.in` added by home.js) .aih (yellow "AI" highlight) .stx
- **Announcement bar:** .ann (global top bar, contains .stx)
- **Header/nav:** header .wm (logo) nav .ul (text link) .btn .wab (WhatsApp CTA)
- **Mega menu:** .mi (item) .mt (toggle button, aria-expanded) .chv .mm (panel) .mm-in .mm-l .mm-r .mm-t .mm-c .mh (heading) .mg2 (grid) .mgi (link card) .mn (number) .mcg .mc .ms
- **Mobile menu:** .mnav (details toggle) .mp (panel) details.ms (accordion groups)
- **Buttons/links:** .btn .wab .ghost .lg .ul .wi (WhatsApp icon svg)
- **Cards:** .glass (base card) .cc .bc .three (3-col grid) .cgrid .bgrid .g3 .cost .tag .old .now
- **Hero:** .hero .hg .hl .hv .hb .go .ln .x .facts .trust .cta .chero .hart .hart-top .hart-rows .hart-sum
- **Board/task/chat components:** .board .board-h .board-b .board-f .tk (task row) .wa .wa-h .wa-b .msg .me .ai .sys .typing .av .chat .cb .chips .pipe .pn (pipeline step) .procs .proc .num
- **Tabs:** .biz .bl (tab list) .bt (tab) .bp (panel) .bp-h .bp-b .bp-f .pairs .pair
- **FAQ:** .fq .pfq (FAQ list) .ans (40-60 word answer block)
- **Timeline/steps:** .tl .st .dot .tm .line .trg .tc .tpr
- **Pricing/offer (to retire):** .plans .plan .pop .pricing-h .cmp .roi .rin .rout .offer .bonus .gift .tot .save .inc
- **Footer:** .ft .fgrid .fct .fbot .fcta .fb .fb0 .fab (floating WhatsApp button) .fin .fin2 .fyw .fy .fi
- **Blog/article:** .post-head .post-art .post-fig .prose .toc .tpl .relw .relg .rc .meta .crumbs (breadcrumbs) .stats .track
- **Trust/stats:** .trust .met .led .lr .hd .pe .ab .day .dr

JS behaviours:
- `site.js` (inline string in build_site.py): footer year `#yr`; gtag `whatsapp_click` on `a[href*="wa.me"]`; mega menu open/close (`.mi` / `.mt`, hover on pointer devices, click on touch, aria-expanded).
- `home.js` (89 lines): scroll reveal via IntersectionObserver for `.rv` (disabled under reduced motion); `#yr`; listeners for click, keydown and input; elements `#rw`, `#v1`, `#v2` (calculator-style inputs), business tabs, hero board ticker (`#heroBoard`). Attached to pages through the `extra_js` argument of `page()`.

## 4. Generator map (`generator/build_site.py`)

| Function / block | Generates | Fed by |
|---|---|---|
| `page()` | Shared HTML wrapper, meta, OG, JSON-LD, GA, announcement bar, header, footer, FAB; writes file; honours `noindex` and `SEO_OV` title/desc overrides | HEADER, FOOTER, BIZ_LD, SPRITE, FAB |
| `_mega_menu()`, `_mobile_menu()`, `HEADER` | Industries / Solutions / Cities menus, mobile accordion | `industry_data.IND`, `SOL_MENU`, `cities.json` |
| `_footer()` | Footer with city lists, contact, social | `cities.json`, constants |
| `home_training()` | Home page (`home.html`) and training page (`training.html`) | `home.html`, `training.html`, `home.js` |
| `industry_page(k)`, `industries_index()` | 6 industry pages + hub | `industry_data.py` (609 lines) |
| `city_page(c)`, `hub_page(st)`, `cities_index()`, `city_seo()` | 21 city pages, 3 state hubs, cities hub | `cities.json`, `city_data.py` (767 lines) |
| `blog_pages()` | Blog index + 20 posts, related posts, TOC, schema | `blog_data.py`, `blog_posts_1..4.py`, `blog_extra*.py`, `blog_images/` |
| `trust_pages()` | About, Privacy, Terms | inline strings in build_site.py |
| `__main__` block | Copies assets, writes style.css (global+extra), site.js, home.js, sitemap.xml, robots.txt, llms.txt, llms-full.txt, 404.html, `_redirects`, `.htaccess`, `redirect-map.csv`, README.txt | all of the above; `TODAY` constant = 2026-11-27 for lastmod |

## 5. Forms
- Home form (`name="contact"`) and training form (`name="training"`): `method="POST" action="/" data-netlify="true"`; home has `netlify-honeypot="bot-field"`. No fetch/XHR in `home.js`; no custom success state in code. Behaviour depends on Netlify (default success page after native POST).
- Contact CTAs elsewhere are `wa.me` links with prefilled Hinglish text and `mailto:hello@autenflo.com` on About.
- New Contact form (Phase 5) should keep Netlify Forms compatibility (hidden form-name field, honeypot) and show success only after a real 2xx, with a WhatsApp/mailto fallback.

## 6. Redirect system
- Source of truth: `OLD`, `OLDF` (from `OLD_POST_REDIRECT` in blog_data.py) in build_site.py. Outputs: `_redirects` (83 lines, each source also emitted with `index.html`; blogs emit `.html`, no-slash and slash variants), `.htaccess` (RedirectMatch), `redirect-map.csv`.
- Current rules: `/cities/` -> cities hub; `/ai-training/` -> training; `/about/`, `/privacy/`, `/terms/` -> long URLs; `/ai-automation-for-retail-shops/` -> d2c-and-retail; `/ai-automation-for-hotels-and-travel/` -> transport page; `/ai-automation-for-wholesale-and-hardware/` -> industries hub; `/bihar/`, `/uttar-pradesh/`, `/jharkhand/` -> state hubs; 21 legacy `/{state}/{city}/` -> city pages; 6 old blog slugs -> 3 current posts.
- Rewrite needed: everything pointing at city/state/cities pages (24 + 21 legacy rules) and the two industry rules (see URL_MAP.csv).

## 7. Pages that link to city or state pages
All 59 pages (53 links come from the header mega menu, mobile menu and footer; industry pages and about add 4 to 5 more in content). City pages cross-link each other heavily. Blog posts with regional titles: patna-business-..., patna-ai-automation-kharcha-..., muzaffarpur-vyapari-..., muzaffarpur-retail-transport-..., bihar-business-whatsapp-automation-guide, bihar-schools-ai-training, whatsapp-business-app-vs-api-bihar.

## 8. Existing structured data
- Every indexable page gets `BIZ_LD` from `page()`: a ProfessionalService with description "AI WhatsApp automation for businesses in Bihar, Uttar Pradesh and Jharkhand", PostalAddress (Muzaffarpur) and `areaServed` = Bihar, Uttar Pradesh, Jharkhand. It must be rewritten as a location-neutral Organization (address kept) in Phase 2.
- Home: WebSite, Organization, FAQPage, ContactPoint. Industry pages: Service + Offer + FAQPage + WebPage + BreadcrumbList. City pages: similar plus FAQ. Hubs: CollectionPage + ItemList. Blog: Blog index + BlogPosting, BreadcrumbList. About: AboutPage. Legal: WebPage. Training: Service + Offer + Country.
- `Offer` / pricing in schema must go (no product pricing exists).

## 9. Content that conflicts with the new positioning

| Item | Where | Action |
|---|---|---|
| Announcement bar "Startups ke liye khaas offer ... FREE Branding Consulting" | global `.ann` in `page()` | Remove (Phase 2) |
| Fixed pricing (setup Rs 14,999, monthly Rs 5,999, add-ons), plans, ROI/cost comparison | home.html pricing/plans/cost sections; `Offer` schema; llms.txt; city/industry pages; terms | Remove from home (Phase 5), schema (Phase 2), llms (Phase 2). Training price stays only on training page |
| "Free process audit" CTA text and prefilled WhatsApp messages | header/footer/CTAs on all pages (`_WAQ`) | Replace with Book a Demo (Phase 2 chrome, Phase 5 home) |
| Regional taglines and titles ("for Bihar, UP, Jharkhand", "Patna, Bihar") | home title/hero/eyebrow, About H1, org schema, llms.txt, 21 city + 3 state pages, 7 regional blog titles | Remove: city pages deleted; home/about rewritten; blogs neutralised (Phase 10) |
| Patna wording although office is Muzaffarpur | About H1, mega menu city list, blog titles, city page | Resolved by removal/rewrite |
| Agency/WhatsApp-agency framing ("AI back-office service", WhatsApp-first offer) | home, about, llms.txt, ProfessionalService schema | Reposition as software company (Phases 2 and 5) |
| Hinglish site copy and `lang="hi-Latn"` on all pages | `page()` | New pages English with `lang="en"`; blogs keep hi-Latn |
| Forbidden internal-tooling and voice-product terms | none found | None needed |
| Industries not in new lineup (D2C and retail, professional services and agencies) | 2 industry pages | 301 to /industries/ hub |
| Owner placeholders `[ ]` in About/Privacy/Terms | trust_pages() | Flag for owner and lawyer (Phase 11) |
