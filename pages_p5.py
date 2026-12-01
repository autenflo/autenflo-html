"""Phase 5 content: homepage, Contact and About.

Pure content and markup builders. build_site.py imports this module, calls the *_main() functions
and passes the result to page(). No page() or file writing happens here.
Status labels used on these pages: "Interactive demo" and "Planned" only. No customer logos, counts,
testimonials, ratings or case studies. Every dashboard preview is labelled "Illustrative sample data".
"""
import json, re
from html import escape as E
import urllib.parse as U
import site_data as D
import demos as DM
import home_ux as HX
import product_logos as PL
from site_data import PRODUCTS, INDUSTRIES, SOL_BY_SLUG, PROD_BY_SLUG, IND_BY_SLUG, u_product, u_industry, u_solution

WA_NUMBER = '918849031907'
MAIL = 'hello@autenflo.com'
INSTAGRAM, LINKEDIN = 'https://www.instagram.com/autenfloai/', 'https://www.linkedin.com/company/autenflo/'
wa = lambda t: f'https://wa.me/{WA_NUMBER}?text=' + U.quote(t)
words = lambda t: len(re.sub(r'<[^>]+>', ' ', t).split())
WI = '<svg class="wi" viewBox="0 0 24 24" aria-hidden="true"><use href="#wa"></use></svg>'
ARROW = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path/></svg>'

def crumbs(items):
    parts = [f'<a href="{u}">{E(n)}</a>' for n, u in items[:-1]] + [f'<span aria-current="page">{E(items[-1][0])}</span>']
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' / '.join(parts) + '</nav>'

def sec(eyebrow, h2, inner, sub='', cls='', sid=''):
    i = f' id="{sid}"' if sid else ''
    s = f'<p class="sub">{sub}</p>' if sub else ''
    return f'<section class="sec{(" " + cls) if cls else ""}"{i}><div class="wrap"><span class="eyebrow">{eyebrow}</span><h2 class="wide">{h2}</h2>{s}{inner}</div></section>'

def card(href, name, kicker, text, status=None, demo=None):
    return (f'<a class="cc glass" href="{href}"' + (f' {DM.trigger(demo)}' if demo else '') + f'><div><h3>{PL.card_title(href, name)}</h3>' + (f'<p class="pi">{E(kicker)}</p>' if kicker else '')
            + f'<p>{E(text)}</p>' + (f'<span class="tg2">{E(status)}</span>' if status else '') + ('<span class="cc-go">Try the live demo →</span>' if demo else '') + '</div></a>')

def tag_cards(items, cls):
    return f'<div class="{cls}">' + ''.join(f'<div class="pd-c"><h3>{E(h)}</h3><p>{E(p)}</p></div>' for h, p in items) + '</div>'

def faq_block(items):
    return '<div class="pd-faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items) + '</div>'

# =====================================================================================
# HOME
# =====================================================================================
HOME_TITLE = 'Autenflo | Business Operations, Automated Software'
HOME_DESC = 'Autenflo builds eight connected operations products for education, wholesale, real estate, healthcare, export, logistics, manufacturing and staffing.'
HOME_ANSWER = ('Autenflo is a software company. It builds eight connected products, one for each industry, that help teams capture work, track status, '
               'coordinate people and automate repetitive reminders. The products are Enroll, Supply, Estate, Care, Cargo, Fleet, Works and Talent, '
               'covering education, wholesale, real estate, healthcare, export, logistics, manufacturing and staffing.')

BOARD = [('9:40 PM', 'Admission enquiry. Nobody has replied', 'Waiting'), ('11:05 AM', 'Callback promised to a dealer. Never made', 'Missed'),
         ('1:20 PM', 'Site visit done. No follow-up set', 'Cooling'), ('3:10 PM', 'Invoice overdue. Nobody chased it', 'Overdue'),
         ('4:30 PM', 'Truck delayed. The customer found out first', 'At risk'), ('6:00 PM', 'Candidate still waiting for a next step', 'Lost')]

# scene, cost, product slug, solution slug
LEAKS = [
    ('9:40 PM', 'A parent asks about admission.', 'Your reply goes out tomorrow afternoon. Another institute answered tonight. The seat is gone.', 'enroll', 'admission-management'),
    ('Month-end', 'The oldest dues sit with dealers who still get fresh credit.', 'Margin you already earned, parked in someone else\'s account.', 'supply', 'outstanding-payment-collection'),
    ('Thursday', 'You call the buyer back. He signed on Tuesday.', 'The ad money, the travel and the weeks of effort went to whoever called first.', 'estate', 'real-estate-lead-management'),
    ('10:00 AM', 'The 11:30 slot stays empty. The patient forgot.', 'The doctor\'s hour is lost, and nobody was assigned to call.', 'care', 'clinic-appointment-management'),
    ('Cut-off eve', 'One document is missing. The container waits.', 'A late shipment, an unhappy buyer and a repeat order at risk.', 'cargo', 'export-document-coordination'),
    ('3:00 PM', 'The owner phones the driver to ask where the truck is. Again.', 'A dispatch desk that answers status calls is not dispatching. The bill waits for a receipt in a bag.', 'fleet', 'vehicle-dispatch-management'),
    ('Machine 4', 'The material was never ordered. The line stops.', 'You find the shortage at the machine, not a day before it.', 'works', 'production-workflow-management'),
    ('Friday', 'The candidate waits for feedback. Another agency makes an offer.', 'The placement is lost and the invoice never gets raised.', 'talent', 'placement-management'),
]

HOOKS = {
    'enroll': 'Stop losing admissions to a slow reply.',
    'supply': 'Stop retyping orders and chasing old dues.',
    'estate': 'Stop handing warm buyers to the next builder.',
    'care': 'Stop paying doctors to wait for patients who forgot.',
    'cargo': 'Stop shipments stalling on one missing document.',
    'fleet': 'Stop running dispatch on phone calls.',
    'works': 'Stop finding shortages at the machine.',
    'talent': 'Stop losing candidates and placements to silence.',
}

VERSUS = [
    ('An enquiry arrives after hours', 'Seen next morning. Answered by afternoon.', 'Owner assigned. First reply queued for approval.'),
    ('A follow-up falls due', 'Depends on who remembers.', 'On the owner\'s list. Overdue ones on top.'),
    ('A payment slips past its date', 'Found at month-end.', 'Flagged by age. Chased in order.'),
    ('Something goes wrong', 'The customer tells you first.', 'Flagged as an exception, with a name on it.'),
    ('The owner asks where things stand', 'Three phone calls and a guess.', 'One screen.'),
    ('The month closes', 'Rebuilt from memory and chat history.', 'Already on the board.'),
]

STEPS = [
    ('Capture everything', 'Enquiries, orders, bookings, requests. One place, not five.'),
    ('Give everything an owner', 'A stage, a person and a next step. Nothing sits with "someone".'),
    ('Let reminders do the chasing', 'Rules your team agrees. A person approves anything customer-facing or involving money.'),
    ('Manage by exception', 'See what is overdue and stuck. Decide. Skip the status calls.'),
]

TRUST = [
    ('Your data stays yours', 'Demos run on invented data and store nothing. For real use, data location, access and retention are agreed in writing first. No security certifications are claimed.'),
    ('People stay in charge', 'Automation prepares work and sends reminders. A person approves anything that reaches a customer, patient or candidate, or involves money.'),
    ('No fake proof', 'Every dashboard says Illustrative sample data. No made-up customers, ratings or numbers.'),
    ('Limits stated up front', 'Each product page says what it leaves to your existing tools. The big ones are below.'),
]
SCOPE = [('supply', 'Does not replace accounting software or inventory ERP.'), ('care', 'Administrative operations only. No clinical decisions, no clinical notes; patient data and privacy are treated as high priority.'),
         ('cargo', 'A coordination aid. No legal, tax or customs advice and no promise of compliance.'), ('fleet', 'No GPS tracking or live map. Trip status is entered by your team.'),
         ('works', 'Does not replace ERP or MRP and is not an inventory ledger.'), ('talent', 'Not an HRMS or payroll system.')]

HOME_FAQ = [
    ('What is Autenflo?', 'Autenflo is a software company. It builds connected, industry-specific products that help businesses organise operations, coordinate teams, automate repetitive work and improve visibility. The products are Enroll, Supply, Estate, Care, Cargo, Fleet, Works and Talent.'),
    ('Can I use the products today?', 'All eight products are interactive demos. Open any of them from this page or from its product page.'),
    ('Do the products replace my accounting, ERP or HR system?', 'No. They sit alongside your existing tools. Each product page states what it leaves to them.'),
    ('How do I book a demo?', 'Use the Book a Demo form on the contact page, name your industry and the product you want to see, and we will arrange a short walkthrough.'),
]

def _hero():
    rows = ''.join(f'<div class="tk"><time>{t}</time><span>{E(s)}</span><i class="ok bad">{E(b)}</i></div>' for t, s, b in BOARD)
    return ('<section class="hero"><div class="wrap hg"><div class="hl"><span class="eyebrow">Stop the quiet losses</span>'
            '<h1 class="hm-h1"><span class="hb">Business Operations,</span><span class="hb">Automated.</span></h1>'
            '<p class="lead">The enquiry nobody called back. The payment nobody chased. The truck nobody can find. Your business loses money in the gaps between people. Autenflo closes them.</p>'
            f'<div class="cta"><a class="btn" href="{D.U_DEMO}">Book a Demo</a><a class="btn ghost" href="#leaks">See what you are losing {ARROW}</a></div>'
            '<ul class="trust"><li>Every enquiry has an owner</li><li>Every follow-up has a due time</li><li>Every delay shows up before the customer complains</li></ul></div>'
            f'<div class="hv" aria-hidden="true"><div class="board bad"><div class="board-h"><span>What slipped today</span><small>Illustrative sample</small></div><div class="board-b" id="heroBoard">{rows}</div>'
            '<div class="board-f"><span>Items nobody is following up</span><b>6</b></div></div></div></div>'
            '</section>')

def _leaks():
    out = ''
    for t, scene, cost, prod, sol in LEAKS:
        pn = PROD_BY_SLUG[prod]['name']
        out += (f'<article class="glass leak"><div class="lk-t"><time>{E(t)}</time><span>{E(PROD_BY_SLUG[prod]["industry"])}</span></div>'
                f'<h3>{E(scene)}</h3><p class="lk-c">{E(cost)}</p>'
                f'<a class="lk-s" href="{u_product(prod)}">Plug this with {E(pn)} {ARROW}</a></article>')
    return sec('Where the money goes', 'Eight moments that cost businesses real money, every single week.', f'<div class="leaks">{out}</div>',
               'A typical day. Not a case study.', sid='leaks')

def _versus():
    rows = ''.join(f'<div class="vs-r"><b>{E(a)}</b><p class="vs-l"><span>Chats and memory</span>{E(l)}</p><p class="vs-g"><span>One system</span>{E(r)}</p></div>' for a, l, r in VERSUS)
    return sec('Two businesses. Same Monday.', 'The difference is not talent. It is whether work depends on memory.',
               f'<div class="vs">{rows}</div><p class="vs-end">Someone in your market will stop relying on memory first. Their customers will notice before you do.</p>',
               'The right-hand column is what the demos below show, on illustrative sample data.', sid='versus')

def _ecosystem():
    cards = ''.join(card(u_product(p['slug']), p['name'], p['industry'], HOOKS[p['slug']], p['status'], demo=p['slug']) for p in PRODUCTS)
    return sec('Eight products', 'One leak plugged in each industry.', f'<div class="cgrid hm-prod">{cards}</div>', sid='products')

def _showcase(dash):
    tabs = ''.join(f'<button type="button" class="hm-tab" role="tab" id="hm-tab-{p["slug"]}" aria-controls="hm-panel-{p["slug"]}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" data-slug="{p["slug"]}">'
                   f'{PL.mark(p["slug"])}<b>{E(p["name"])}</b><small>{E(p["industry"])}</small></button>' for i, p in enumerate(PRODUCTS))
    panels = ''
    for p in PRODUCTS:
        s = p['slug']
        panels += (f'<div class="hm-panel glass" role="tabpanel" id="hm-panel-{s}" aria-labelledby="hm-tab-{s}" hidden>'
                   f'<div class="hm-ph"><div><h3>{PL.full(s)} <span>for {E(p["industry"])}</span></h3><p>{E(HOOKS[s])}</p></div>'
                   f'<div class="hm-pb"><a class="ul" href="{u_product(s)}">Open the {E(p["name"])} page</a></div></div>'
                   f'{DM.frame(s, lazy=True)}</div>')
    nos = ('<noscript><p class="sub">'
           + ', '.join(f'<a class="ul" href="{u_product(p["slug"])}">{E(p["name"])}</a>' for p in PRODUCTS) + '</p></noscript>')
    inner = f'<div class="hm-tabs" role="tablist" aria-label="Choose a product">{tabs}</div><div class="hm-panels">{panels}</div>{nos}'
    return sec('See it work', 'Open it. Click it. Feel the difference.', inner, cls='hm-show', sid='showcase')

def _industries():
    chips = ''.join(f'<a class="chip" href="{u_industry(i["slug"])}">{E(i["name"])}</a>' for i in INDUSTRIES)
    return sec('Your industry', 'Find the problems in your own trade.', f'<div class="chips hm-ind">{chips}</div>', sid='industries')

def _how():
    cells = ''.join(f'<div class="fi"><span class="ft">Step {i}</span><strong>{E(t)}</strong><p>{E(b)}</p></div>' for i, (t, b) in enumerate(STEPS, 1))
    return sec('How it works', 'From scattered to under control, in four moves.', f'<div class="fy hm-steps">{cells}</div>', sid='how-it-works')

def _trust():
    cards = tag_cards(TRUST, 'pd-who hm-trust')
    rows = ''.join(f'<tr><td><a class="ul" href="{u_product(s)}">{PROD_BY_SLUG[s]["name"]}</a></td><td>{E(t)}</td></tr>' for s, t in SCOPE)
    table = f'<div class="tw"><table class="tbl hm-scope"><caption class="eyebrow">What each product leaves to your existing tools</caption><thead><tr><th scope="col">Product</th><th scope="col">What it does not do</th></tr></thead><tbody>{rows}</tbody></table></div>'
    return sec('Straight talk', 'What it does, and what it leaves to you.', cards + table, sid='trust')

def _faq():
    return sec('FAQ', 'Questions owners ask.', faq_block(HOME_FAQ), sid='faq')

def _cta():
    return ('<section class="sec fin" id="book"><div class="wrap"><div class="glass fb fb1"><div><h2>The business that has it first sets the pace.</h2>'
            f'<div class="cta"><a class="btn lg" href="{D.U_DEMO}">Book a Demo</a><a class="btn wab lg" href="{wa("Hello Autenflo, I would like to book a demo.")}">{WI}Message on WhatsApp</a></div></div></div></div></section>')

def home_main(dash):
    main = ('<main id="top">' + HX.hero() + HX.needs(sec, LEAKS) + _showcase(dash) + HX.steps(sec, STEPS) + HX.industries(sec)
            + _faq() + _cta() + '</main>')
    assert 50 <= len(HOME_TITLE) <= 60 and 140 <= len(HOME_DESC) <= 155, (len(HOME_TITLE), len(HOME_DESC))
    assert 40 <= words(HOME_ANSWER) <= 60, words(HOME_ANSWER)
    return main

def home_ld():
    return [{'@context': 'https://schema.org', '@type': 'WebPage', '@id': D.SITE + '/#webpage', 'url': D.SITE + '/', 'name': HOME_TITLE, 'description': HOME_DESC, 'inLanguage': 'en',
             'isPartOf': {'@id': D.SITE + '/#website'}, 'about': {'@id': D.SITE + '/#organization'}},
            {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Autenflo products',
             'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': p['name'], 'url': D.SITE + u_product(p['slug'])} for i, p in enumerate(PRODUCTS, 1)]}]

# =====================================================================================
# CONTACT
# =====================================================================================
CONTACT_TITLE = 'Book a Demo and Contact Autenflo | Operations Software'
CONTACT_DESC = 'Book a demo of an Autenflo product or send a question. Share your industry and product interest, or reach us on WhatsApp, email, Instagram or LinkedIn.'
CONTACT_ANSWER = ('Use this page to book a demo of any Autenflo product or to ask a question. Tell us your industry and the product you want to see, and we will '
                  'arrange a short walkthrough that uses illustrative sample data. You can also reach us directly on WhatsApp or by email.')

def _opts(items, first):
    return f'<option value="">{E(first)}</option>' + ''.join(f'<option value="{E(v)}">{E(v)}</option>' for v in items)

def contact_form(endpoint):
    mode = 'endpoint' if endpoint else 'app'
    ind = _opts([i['name'] for i in INDUSTRIES], 'Select your industry')
    prod = _opts([p['name'] + ' (' + p['industry'] + ')' for p in PRODUCTS] + ['Not sure yet'], 'Select a product')
    action = f' action="{E(endpoint, quote=True)}"' if endpoint else ''
    hidden = '<input type="hidden" name="form-name" value="demo"><input type="hidden" name="_subject" value="Autenflo demo request">' if endpoint else ''
    hp = '<p class="ct-hp" aria-hidden="true"><label>Leave this field empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'
    if endpoint:
        buttons = '<button class="btn lg" type="submit">Book a Demo</button>'
        note = '<p class="ct-note">We use these details only to reply to your request. See the <a class="ul" href="/privacy-policy/">Privacy Policy</a>.</p>'
        nos = ''
    else:
        buttons = (f'<button class="btn wab lg" type="submit" data-app="wa">{WI}Open WhatsApp with my details</button>'
                   '<button class="btn ghost lg" type="button" data-app="mail">Open email instead</button>')
        note = '<p class="ct-note"><a class="ul" href="/privacy-policy/">Privacy Policy</a></p>'
        nos = f'<noscript><p class="ct-note">This form needs JavaScript. You can write to <a class="ul" href="mailto:{MAIL}">{MAIL}</a> or message us on WhatsApp instead.</p></noscript>'
    netl = ' data-netlify="true" netlify-honeypot="bot-field"' if endpoint else ''
    return (f'<form id="demo-form" class="ct-form" method="post"{action} data-mode="{mode}" data-endpoint="{E(endpoint, quote=True)}" data-wa="{WA_NUMBER}" data-mail="{MAIL}"{netl}>{hidden}{hp}'
            '<div class="ct-two"><label>Name<input name="name" required autocomplete="name"></label>'
            '<label>Work email<input name="email" type="email" required autocomplete="email" inputmode="email"></label></div>'
            '<div class="ct-two"><label>Company<input name="company" required autocomplete="organization"></label>'
            f'<label>Industry<select name="industry" required>{ind}</select></label></div>'
            f'<label>Product interest<select name="product" required>{prod}</select></label>'
            '<label>Message <span class="ct-opt">(optional)</span><textarea name="message" rows="4" placeholder="What does your team want to organise or see more clearly?"></textarea></label>'
            f'<div class="cta ct-btns">{buttons}</div><p class="ct-status" role="status" aria-live="polite" hidden></p>{note}{nos}</form>')

def contact_main(endpoint):
    CR = [('Home', '/'), ('Contact', D.U_CONTACT)]
    hero = (f'<section class="chero"><div class="wrap">{crumbs(CR)}<span class="eyebrow">Contact</span><h1 class="h1s">Book a demo or get in touch.</h1>'
            '<p class="lead">Tell us your industry and the product you want to see.</p>'
            f'</div></section>')
    ways = (f'<div class="glass ct-card"><h2>Other ways to reach us</h2><ul class="ct-list">'
            f'<li><b>WhatsApp</b><a class="ul" href="{wa("Hello Autenflo, I would like to know more about your products.")}">+91 88490 31907</a></li>'
            f'<li><b>Email</b><a class="ul" href="mailto:{MAIL}">{MAIL}</a></li>'
            f'<li><b>Instagram</b><a class="ul" href="{INSTAGRAM}" target="_blank" rel="me noopener">@autenfloai</a></li>'
            f'<li><b>LinkedIn</b><a class="ul" href="{LINKEDIN}" target="_blank" rel="me noopener">Autenflo on LinkedIn</a></li></ul></div>')
    form = ('<section class="sec ct-sec" id="demo"><div class="wrap ct-grid"><div class="glass ct-card ct-main"><span class="eyebrow">Book a Demo</span><h2>Request a demo.</h2>'
            f'{contact_form(endpoint)}</div><div>{ways}</div></div></section>')
    expect = sec('What to expect', 'What a demo looks like.', tag_cards([
        ('You describe your workflow', 'Share the industry, the team and the part of the work that is hardest to follow today.'),
        ('You see the matching product', 'We open the interactive demo for your industry and click through it with illustrative sample data.'),
        ('You get clear scope', 'We state what the product covers and what it does not.')], 'pd-who'))
    tryit = sec('Try it first', 'Open any product and click around.', DM.tryout_grid(), 'Each demo opens in a side panel and runs on illustrative sample data.')
    nav = sec('Before you book', 'Explore on your own first.',
              '<div class="pd-rel"><div class="glass pd-p"><h3>Products</h3><ul class="sl">' + ''.join(f'<li><a class="ul" href="{u_product(p["slug"])}">{p["name"]}: {E(p["industry"])}</a></li>' for p in PRODUCTS[:4])
              + '</ul></div><div class="glass pd-p"><h3>More products</h3><ul class="sl">' + ''.join(f'<li><a class="ul" href="{u_product(p["slug"])}">{p["name"]}: {E(p["industry"])}</a></li>' for p in PRODUCTS[4:])
              + f'</ul></div><div class="glass pd-p"><h3>Learn more</h3><ul class="sl"><li><a class="ul" href="{D.U_PRODUCTS}">All products</a></li><li><a class="ul" href="{D.U_INDUSTRIES}">Industries</a></li>'
              f'<li><a class="ul" href="{D.U_SOLUTIONS}">Solutions</a></li><li><a class="ul" href="{D.U_ABOUT}">About Autenflo</a></li></ul></div></div>',
              'Every product page includes a dashboard you can click through.')
    assert 50 <= len(CONTACT_TITLE) <= 60 and 140 <= len(CONTACT_DESC) <= 155 and 40 <= words(CONTACT_ANSWER) <= 60, (len(CONTACT_TITLE), len(CONTACT_DESC), words(CONTACT_ANSWER))
    return f'<main id="top">{hero}{form}</main>', CR

def contact_ld():
    u = D.SITE + D.U_CONTACT
    return [{'@context': 'https://schema.org', '@type': 'ContactPage', '@id': u, 'url': u, 'name': CONTACT_TITLE, 'description': CONTACT_DESC, 'inLanguage': 'en',
             'isPartOf': {'@id': D.SITE + '/#website'}, 'about': {'@id': D.SITE + '/#organization'}}]

# =====================================================================================
# ABOUT
# =====================================================================================
ABOUT_TITLE = 'About Autenflo | Industry-Specific Operations Software'
ABOUT_DESC = 'Autenflo is a software company building one connected operations product for each of eight industries, with honest demos, a clear scope and care for data.'
ABOUT_ANSWER = ('Autenflo is a software company. It builds one connected product for each of eight industries, so teams can organise operations, coordinate people, '
                'automate repetitive work and see what is happening. The products are Enroll, Supply, Estate, Care, Cargo, Fleet, Works and Talent, and each page links to its industry and workflows.')
APPROACH = [
    ('Start from the industry workflow', 'Each product begins with how work actually moves in one industry: admissions in education, retailer orders in wholesale, trips in logistics. Stages and vocabulary come from that workflow, so your team recognises its own day.'),
    ('One product per industry', 'A focused product is easier to learn and easier to judge than a general tool that tries to do everything. Eight industries, eight products, each with a clear scope.'),
    ('A shared foundation', 'All products use the same building blocks, the same design system and the same way of showing status, so teams that learn one product recognise the others.'),
    ('Try it before you commit', 'Every product has an interactive demo on illustrative sample data. Click through it, test it against your own workflow and see its limits before any conversation about use.'),
]
PRINCIPLES = [
    ('Honest demos', 'Every dashboard is labelled Illustrative sample data. Nothing is called live unless it exists.'),
    ('Clear limits', 'Each product says what it leaves to your existing tools. Supply does not replace accounting or inventory ERP, Care covers administrative operations only, Cargo gives no legal or customs advice, Fleet makes no GPS claims, Works does not replace ERP or MRP, and Talent is not an HRMS or payroll system.'),
    ('Data care', 'Demos store nothing you type. For any real use, we would agree in writing what data is held, where, who can see it and how long it is kept. Patient data in Care is treated as high priority.'),
    ('People stay in charge', 'The system prepares work, queues reminders and flags exceptions. A person decides on anything that reaches a customer, patient or candidate, or that involves money.'),
]
WHO = [
    ('Owners and directors', 'People who need to see what is overdue, stuck or waiting without phoning round for updates.'),
    ('Operations and team leads', 'People who assign work, track stages and chase hand-offs across a team every day.'),
    ('Coordinators and front-desk teams', 'People who record enquiries, bookings, orders and requests and keep the next step moving.'),
]

def about_main():
    CR = [('Home', '/'), ('About', D.U_ABOUT)]
    hero = (f'<section class="chero"><div class="wrap">{crumbs(CR)}<span class="eyebrow">About Autenflo</span><h1 class="h1s">We build the software that runs the daily work of your business.</h1>'
            '<p class="lead">One connected system for the daily work of your industry.</p>'
            f'<div class="cta"><a class="btn" href="{D.U_DEMO}">Book a Demo</a><a class="btn ghost" href="{D.U_PRODUCTS}">Explore products {ARROW}</a></div>'
            f'</div></section>')
    rows = ''.join(f'<tr><td><a class="ul plm-a" href="{u_product(p["slug"])}">{PL.mark(p["slug"])}{p["name"]}</a></td><td><a class="ul" href="{u_industry(p["industry_slug"])}">{E(p["industry"])}</a></td><td>{E(p["purpose"])}</td></tr>' for p in PRODUCTS)
    table = f'<div class="tw"><table class="tbl ab-tbl"><caption class="eyebrow">The eight products</caption><thead><tr><th scope="col">Product</th><th scope="col">Industry</th><th scope="col">Purpose</th></tr></thead><tbody>{rows}</tbody></table></div>'
    build = sec('What Autenflo builds', 'One product for each industry.', table, sid='what-we-build')
    ind = ', '.join(f'<a class="ul" href="{u_industry(i["slug"])}">{E(i["name"])}</a>' for i in INDUSTRIES)
    who = sec('Who it is for', 'Built for the people who keep operations moving.', tag_cards(WHO, 'pd-who') + f'<p class="more">{ind}</p>', sid='who')
    cta = f'<section class="sec"><div class="wrap"><div class="glass fin2"><div><h2>See the product for your industry.</h2></div><a class="btn" href="{D.U_DEMO}">Book a Demo</a></div></div></section>'
    assert 50 <= len(ABOUT_TITLE) <= 60 and 140 <= len(ABOUT_DESC) <= 155 and 40 <= words(ABOUT_ANSWER) <= 60, (len(ABOUT_TITLE), len(ABOUT_DESC), words(ABOUT_ANSWER))
    return f'<main id="top">{hero}{build}{who}{cta}</main>', CR

def about_ld():
    u = D.SITE + D.U_ABOUT
    return [{'@context': 'https://schema.org', '@type': 'AboutPage', '@id': u, 'url': u, 'name': ABOUT_TITLE, 'description': ABOUT_DESC, 'inLanguage': 'en',
             'isPartOf': {'@id': D.SITE + '/#website'}, 'about': {'@id': D.SITE + '/#organization'}}]
