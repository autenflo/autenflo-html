"""Central registry for the autenflo site: products, industries, solutions,
resources, hubs and URL helpers. build_site.py, redirects.py and docs/tools/check_site.py
(read-only) all rely on the slugs defined here. Source of truth for structure: docs/IA.md.

Status labels allowed on the site: "Interactive demo" (simulated data) and "Planned" only.
Every product starts as "Planned". The phase that builds a real interactive demo changes it.
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://autenflo.com'
TAGLINE = 'Business Operations, Automated.'
STATUS_DEMO, STATUS_PLANNED = 'Interactive demo', 'Planned'

# ---------- industries (slug = /industries/<slug>/) ----------
# (slug, name, one-line description, product slug)
INDUSTRIES = [
    {'slug': 'education-training', 'name': 'Education & Training', 'product': 'enroll', 'phase': 6,
     'blurb': 'Admissions, fees and student follow-up for institutes and training providers.'},
    {'slug': 'wholesale-distribution', 'name': 'Wholesale & Distribution', 'product': 'supply', 'phase': 6,
     'blurb': 'Retailer orders, sales rep activity and dealer outstanding payments.'},
    {'slug': 'real-estate', 'name': 'Real Estate', 'product': 'estate', 'phase': 6,
     'blurb': 'Property leads, site visits and follow-up for brokers and developers.'},
    {'slug': 'healthcare', 'name': 'Healthcare', 'product': 'care', 'phase': 6,
     'blurb': 'Administrative operations for clinics: appointments, reminders and follow-up.'},
    {'slug': 'export-trade', 'name': 'Export & International Trade', 'product': 'cargo', 'phase': 6,
     'blurb': 'International buyer enquiries, export orders and shipment document coordination.'},
    {'slug': 'logistics-transportation', 'name': 'Logistics & Transportation', 'product': 'fleet', 'phase': 6,
     'blurb': 'Vehicle and driver allocation, dispatch and proof of delivery.'},
    {'slug': 'manufacturing', 'name': 'Manufacturing', 'product': 'works', 'phase': 6,
     'blurb': 'Production orders, work in progress and job work with vendors.'},
    {'slug': 'recruitment-staffing', 'name': 'Recruitment & Staffing', 'product': 'talent', 'phase': 6,
     'blurb': 'Candidates, interviews, placements and client vacancies.'},
]
IND_BY_SLUG = {i['slug']: i for i in INDUSTRIES}

# ---------- products (slug = /products/<slug>/) ----------
_PURPOSE = {
    'enroll': 'Track admissions, student fees and follow-up in one place.',
    'supply': 'Coordinate retailer orders, sales reps and dealer payment follow-up.',
    'estate': 'Qualify property leads and manage site visits and follow-up.',
    'care': 'Handle clinic appointments, reminders and patient follow-up.',
    'cargo': 'Coordinate export enquiries, orders and shipment documents.',
    'fleet': 'Allocate vehicles and drivers and track proof of delivery.',
    'works': 'Plan production orders and see work in progress and job work.',
    'talent': 'Coordinate candidates, interviews, placements and client vacancies.',
}
# Products that have a published interactive demo (illustrative sample data). All eight since Phase 4.
DEMO_PRODUCTS = ('enroll', 'supply', 'estate', 'care', 'cargo', 'fleet', 'works', 'talent')
PRODUCTS = [
    {'slug': k, 'name': k.capitalize(), 'industry': IND_BY_SLUG[i['slug']]['name'], 'industry_slug': i['slug'],
     'purpose': _PURPOSE[k], 'status': STATUS_DEMO if k in DEMO_PRODUCTS else STATUS_PLANNED, 'phase': 3 if k in ('enroll', 'supply', 'estate', 'care') else 4}
    for i in INDUSTRIES for k in [i['product']]
]
PROD_BY_SLUG = {p['slug']: p for p in PRODUCTS}

# ---------- solutions (slug = /solutions/<slug>/); 20 pages, top=True is the menu pick per industry ----------
def _s(slug, name, ind, prod, blurb, top=False):
    return {'slug': slug, 'name': name, 'industry_slug': ind, 'product': prod, 'blurb': blurb, 'top': top,
            'phase': 7 if ind in ('education-training', 'wholesale-distribution', 'real-estate', 'healthcare') else 8}
SOLUTIONS = [
    _s('admission-management', 'Admission Management', 'education-training', 'enroll', 'Run admissions from first enquiry to enrolment with clear stages.', True),
    _s('student-fee-follow-up', 'Student Fee Follow-up', 'education-training', 'enroll', 'Track fees due and send reminders without awkward calls.'),
    _s('student-retention-engagement', 'Student Retention & Engagement', 'education-training', 'enroll', 'Keep enrolled students engaged and spot drop-off early.'),
    _s('retailer-order-management', 'Retailer Order Management', 'wholesale-distribution', 'supply', 'Collect retailer orders and track them through to delivery.', True),
    _s('distributor-sales-management', 'Distributor Sales Management', 'wholesale-distribution', 'supply', 'Coordinate sales reps, dealer visits and scheme communication.'),
    _s('outstanding-payment-collection', 'Outstanding Payment Collection', 'wholesale-distribution', 'supply', 'Track dealer outstanding payments by ageing and follow up.'),
    _s('real-estate-lead-management', 'Real Estate Lead Management', 'real-estate', 'estate', 'Qualify, assign and follow up property leads.', True),
    _s('site-visit-management', 'Site Visit Management', 'real-estate', 'estate', 'Schedule site visits, send reminders and follow up afterwards.'),
    _s('clinic-appointment-management', 'Clinic Appointment Management', 'healthcare', 'care', 'Manage doctor calendars, bookings and appointment reminders.', True),
    _s('patient-follow-up', 'Patient Follow-up', 'healthcare', 'care', 'Run follow-ups and recover missed visits through administrative reminders.'),
    _s('export-order-management', 'Export Order Management', 'export-trade', 'cargo', 'Manage export orders and supplier coordination up to shipment.', True),
    _s('export-document-coordination', 'Export Document Coordination', 'export-trade', 'cargo', 'Coordinate document checklists and handovers for each shipment.'),
    _s('buyer-enquiry-management', 'Buyer Enquiry Management', 'export-trade', 'cargo', 'Handle international buyer enquiries, quotations and follow-ups.'),
    _s('vehicle-dispatch-management', 'Vehicle Dispatch Management', 'logistics-transportation', 'fleet', 'Allocate vehicles and drivers and coordinate dispatch.', True),
    _s('proof-of-delivery-management', 'Proof of Delivery Management', 'logistics-transportation', 'fleet', 'Collect proof of delivery, handle exceptions and trigger billing.'),
    _s('production-workflow-management', 'Production Workflow Management', 'manufacturing', 'works', 'Plan production orders and see work in progress.', True),
    _s('job-work-tracking', 'Job Work Tracking', 'manufacturing', 'works', 'Track material sent to and returned from job work vendors.'),
    _s('candidate-interview-management', 'Candidate & Interview Management', 'recruitment-staffing', 'talent', 'Coordinate candidate screening and interview scheduling.', True),
    _s('placement-management', 'Placement Management', 'recruitment-staffing', 'talent', 'Track offers, joining and the replacement window.'),
    _s('client-vacancy-management', 'Client Vacancy Management', 'recruitment-staffing', 'talent', 'Manage client vacancies, invoicing and collections for staffing agencies.'),
]
SOL_BY_SLUG = {s['slug']: s for s in SOLUTIONS}

# ---------- resources: 6 original guides (Phase 9) ----------
def _r(slug, title, kind, short):
    return {'slug': slug, 'title': title, 'kind': kind, 'short': short, 'phase': 9}
RESOURCES = [
    _r('choose-first-workflow-to-automate', 'Choosing the first workflow to automate', 'Operations guide', 'First workflow to automate'),
    _r('spreadsheets-vs-operations-software', 'Spreadsheets versus purpose-built operations software', 'Explainer', 'Spreadsheets vs software'),
    _r('whatsapp-business-app-vs-platform', 'WhatsApp Business app versus the WhatsApp Business Platform', 'Workflow guide', 'WhatsApp app vs platform'),
    _r('data-handling-basics-for-operations-software', 'Data handling basics for operations software', 'Operations guide', 'Data handling basics'),
    _r('how-to-evaluate-operations-software', 'How to evaluate operations software vendors', 'Operations guide', 'Evaluating software vendors'),
    _r('what-automation-can-and-cannot-do', 'What automation can and cannot do', 'Automation explainer', 'What automation can do'),
]

# ---------- hubs: noindex until the owning phase flips 'noindex' to False ----------
HUBS = {
    'products': {'noindex': False, 'phase': 3},
    'industries': {'noindex': False, 'phase': 6},
    'solutions': {'noindex': False, 'phase': 7},
    'resources': {'noindex': False, 'phase': 9},
}

# ---------- URL helpers (one per URL family) ----------
U_HOME, U_ABOUT, U_CONTACT = '/', '/about-autenflo/', '/contact/'
U_DEMO = '/contact/#demo'
U_TRAIN, U_PRIVACY, U_TERMS, U_BLOG = '/ai-training-for-schools-and-colleges/', '/privacy-policy/', '/terms-of-service/', '/blog/'
U_PRODUCTS, U_INDUSTRIES, U_SOLUTIONS, U_RESOURCES = ('/products/', '/industries/', '/solutions/', '/resources/')
def u_product(slug): return f'/products/{slug}/'
def u_industry(slug): return f'/industries/{slug}/'
def u_solution(slug): return f'/solutions/{slug}/'
def u_resource(slug): return f'/resources/{slug}/'
def u_post(slug): return f'/blog/{slug}/'
def u_blog_category(cat): return f'/blog/category/{cat}/'
def abs_url(path): return SITE + path
def fp(url): return 'index.html' if url == '/' else url.strip('/') + '/index.html'

# ---------- URL map (docs/URL_MAP.csv): single source for redirects and "planned" detection ----------
def load_url_map(path=None):
    path = path or os.path.join(HERE, '..', 'docs', 'URL_MAP.csv')
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        digits = ''.join(ch for ch in r['phase'].strip().split(' ')[0] if ch.isdigit())
        r['phase_n'] = int(digits) if digits else 0
    return rows
