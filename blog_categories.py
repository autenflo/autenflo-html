# -*- coding: utf-8 -*-
"""Blog taxonomy (Phase 10A). One category per post: an industry category or General.

Source of truth for: which post belongs to which category, which product and solution each post links to,
and the copy of the category pages and the blog index chrome (English; the articles themselves stay Hinglish).
Only categories that have posts get a page. To move a post, change POST_CATEGORY and rebuild.
Industry names, product purposes and solution blurbs come from site_data.py (nothing is repeated here).
"""

# ---------- categories (order = order in navigation) ----------
# 'industry' links the category to an industry page and its product; None = General (no single industry).
CATEGORIES = [
    {'slug': 'education-training', 'name': 'Education & Training', 'industry': 'education-training',
     'title': 'Education & Training Blog Articles | Autenflo Blog',
     'desc': 'Hinglish articles for institutes: admission enquiry replies, WhatsApp follow-up for admissions and fees, and AI training for schools and college students.',
     'h1': 'Education & Training articles',
     'lead': 'Hinglish articles for coaching institutes, schools and colleges.',
     'answer': 'These articles are written in Hinglish for coaching institutes, schools and colleges. They cover how to reply to admission enquiries, how to follow up on admissions and fees on WhatsApp, and what AI training for students can include. For the software side, see the Enroll product and the Education & Training industry page.',
     'blurb': 'Admission enquiries, fee follow-up and AI training for students.'},
    {'slug': 'healthcare', 'name': 'Healthcare', 'industry': 'healthcare',
     'title': 'Healthcare Blog Articles for Clinics | Autenflo Blog',
     'desc': 'Hinglish articles on clinic appointment reminders and reducing no-shows. Administrative messaging only, with links to the Care product and solutions.',
     'h1': 'Healthcare articles',
     'lead': 'Hinglish articles on clinic appointments, reminders and no-shows.',
     'answer': 'These articles are written in Hinglish for clinic owners and front desk teams. They cover appointment reminders and ways to reduce no-shows. They deal with administrative messages only, such as reminders and rescheduling, and give no medical advice. For the software side, see the Care product and the Healthcare industry page.',
     'blurb': 'Clinic appointment reminders and fewer no-shows.'},
    {'slug': 'real-estate', 'name': 'Real Estate', 'industry': 'real-estate',
     'title': 'Real Estate Blog Articles for Dealers | Autenflo Blog',
     'desc': 'Hinglish articles for property dealers: lead follow-up automation and message templates for site visit follow-up, with links to the Estate product.',
     'h1': 'Real Estate articles',
     'lead': 'Hinglish articles on property leads and site visit follow-up.',
     'answer': 'These articles are written in Hinglish for property dealers and brokers. One explains how lead follow-up can be organised and automated, and the other gives message templates for following up after a site visit. For the software side, see the Estate product and the Real Estate industry page.',
     'blurb': 'Property lead follow-up and site visit message templates.'},
    {'slug': 'general', 'name': 'General', 'industry': None,
     'title': 'General Blog Articles on Replies and Follow-up | Autenflo',
     'desc': 'Hinglish articles on WhatsApp customer replies, follow-up templates and everyday uses of AI in business, with links to guides, products and solutions.',
     'h1': 'General articles on replies, follow-up and AI',
     'lead': 'Hinglish articles that apply to any business that works through enquiries.',
     'answer': 'These articles are written in Hinglish and are not tied to one industry. They cover how to reply to customers on WhatsApp, when and how to follow up, how the WhatsApp Business app differs from the API, and where to start with AI in a business. Each links to the product and solution that fits best.',
     'blurb': 'Customer replies, follow-up, WhatsApp basics and everyday AI.'},
]
CAT_BY_SLUG = {c['slug']: c for c in CATEGORIES}

# ---------- post -> category (all 20 posts) ----------
POST_CATEGORY = {
    # education-training (4)
    'bihar-schools-ai-training': 'education-training',
    'coaching-admission-enquiry-reply-templates': 'education-training',
    'coaching-institute-whatsapp-automation-admission-fees': 'education-training',
    'college-students-ai-training': 'education-training',
    # healthcare (2)
    'clinic-no-show-kam-karne-ke-tareeke': 'healthcare',
    'clinic-whatsapp-appointment-reminder-setup': 'healthcare',
    # real-estate (2)
    'real-estate-lead-follow-up-automation-guide': 'real-estate',
    'site-visit-follow-up-property-dealer-templates': 'real-estate',
    # general (12)
    'ai-se-business-manual-kaam-automate': 'general',
    'bihar-business-whatsapp-automation-guide': 'general',
    'business-me-ai-ka-use-kaise-karein': 'general',
    'customer-follow-up-message-template-hindi': 'general',
    'follow-up-kab-karein-bina-pareshan-kiye': 'general',
    'muzaffarpur-retail-transport-ai-use': 'general',
    'muzaffarpur-vyapari-ai-automation': 'general',
    'patna-ai-automation-kharcha-staff-vs-ai': 'general',
    'patna-business-ai-automation-kahan-se-shuru-karein': 'general',
    'whatsapp-business-app-vs-api-bihar': 'general',
    'whatsapp-customer-reply-ready-templates': 'general',
    'whatsapp-par-customer-ko-reply-kaise-dein-rules': 'general',
}

# ---------- post -> (related product slug, related solution slug) ----------
# Industry posts: the product of their industry and the solution closest to the article's topic.
# General posts are not tied to one industry: they use the product that already links the post from its own
# product page (Phases 3 and 4), so links are reciprocal; posts with no such link use the closest topic match.
POST_RELATED = {
    'coaching-institute-whatsapp-automation-admission-fees': ('enroll', 'admission-management'),
    'coaching-admission-enquiry-reply-templates': ('enroll', 'admission-management'),
    'bihar-schools-ai-training': ('enroll', 'student-retention-engagement'),
    'college-students-ai-training': ('enroll', 'student-retention-engagement'),
    'clinic-whatsapp-appointment-reminder-setup': ('care', 'clinic-appointment-management'),
    'clinic-no-show-kam-karne-ke-tareeke': ('care', 'patient-follow-up'),
    'real-estate-lead-follow-up-automation-guide': ('estate', 'real-estate-lead-management'),
    'site-visit-follow-up-property-dealer-templates': ('estate', 'site-visit-management'),
    'follow-up-kab-karein-bina-pareshan-kiye': ('supply', 'outstanding-payment-collection'),
    'whatsapp-customer-reply-ready-templates': ('supply', 'retailer-order-management'),
    'customer-follow-up-message-template-hindi': ('cargo', 'buyer-enquiry-management'),
    'ai-se-business-manual-kaam-automate': ('works', 'production-workflow-management'),
    'business-me-ai-ka-use-kaise-karein': ('fleet', 'vehicle-dispatch-management'),
    'whatsapp-par-customer-ko-reply-kaise-dein-rules': ('talent', 'candidate-interview-management'),
    'muzaffarpur-vyapari-ai-automation': ('supply', 'retailer-order-management'),
    'muzaffarpur-retail-transport-ai-use': ('fleet', 'vehicle-dispatch-management'),
    'patna-business-ai-automation-kahan-se-shuru-karein': ('supply', 'retailer-order-management'),
    'patna-ai-automation-kharcha-staff-vs-ai': ('supply', 'distributor-sales-management'),
    'bihar-business-whatsapp-automation-guide': ('supply', 'retailer-order-management'),
    'whatsapp-business-app-vs-api-bihar': ('supply', 'retailer-order-management'),
}

# One-line limit shown in the product box (RULES.md section 3 guardrails). Enroll and Estate have none.
PRODUCT_LIMIT = {
    'supply': 'Does not replace accounting or inventory ERP.',
    'care': 'Administrative operations only, with no clinical decisions.',
    'cargo': 'A coordination aid, with no legal, tax or customs advice.',
    'fleet': 'No GPS or live tracking.',
    'works': 'Does not replace ERP or MRP.',
    'talent': 'Not an HRMS or payroll system.',
}

# ---------- blog index chrome (English) ----------
INDEX = {
    'title': 'Autenflo Blog: Practical Articles by Industry and Topic',
    'desc': 'Hinglish articles on WhatsApp replies, follow-up, clinic appointments, admissions and property leads. Browse by industry and find the related product.',
    'h1': 'Practical articles on replies, follow-up and daily operations.',
    'lead': 'Twenty Hinglish articles with copy-paste templates and direct answers.',
    'answer': 'The Autenflo blog is written in Hinglish for teams that run on enquiries and follow-up. Articles are grouped into industry categories, with a General category for topics that apply everywhere. Each article links to the product and solution that fits it. Product and solution pages are in English.',
}
