"""Homepage retouch (experience-first). Builders for the interactive hero and the shorter homepage sections.
Imported by pages_p5.py. Positioning: the operations system a business should have first. Scoped to operations,
so the product guardrails (no ERP, accounting, HRMS, GPS or clinical claims) still hold. No statistics, no customers.
Every board is labelled "Illustrative sample"."""
import json
from html import escape as E
import site_data as D
import demos as DM
import product_logos as PL
from site_data import PRODUCTS, INDUSTRIES, PROD_BY_SLUG, u_product, u_industry

ARROW = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path/></svg>'

# slug: (noun used in the headline, picker label, [(time, gap, badge, what changes)])
HERO = {
    'enroll': ('institute', 'Education', [
        ('9:40 PM', 'Admission enquiry. No reply yet', 'Waiting', 'Counsellor assigned. Reply drafted for approval'),
        ('11:15 AM', 'Fee instalment overdue', 'Overdue', 'Reminder queued. Accounts owns it'),
        ('2:00 PM', 'Campus visit. No follow-up set', 'Cooling', 'Follow-up due tomorrow, 10 AM'),
        ('4:30 PM', 'Parent call-back never made', 'Missed', 'On today\'s call list')]),
    'supply': ('distribution business', 'Wholesale', [
        ('10:10 AM', 'Order retyped from a chat message', 'Risk', 'Captured once. Goes straight to dispatch'),
        ('12:30 PM', 'Oldest dealer due. Nobody chased', 'Overdue', 'Ranked by age. Collections owns it'),
        ('3:00 PM', 'Two reps quoted two schemes', 'Clash', 'One scheme sheet. Same rule for every rep'),
        ('5:45 PM', 'Rep visit never logged', 'Unknown', 'Visit logged with a next step')]),
    'estate': ('real estate firm', 'Real Estate', [
        ('11:00 AM', 'Walk-in lead. Nobody called back', 'Cooling', 'Agent assigned. Call due today'),
        ('1:20 PM', 'Site visit done. No follow-up', 'Cooling', 'Follow-up set for Thursday'),
        ('4:00 PM', 'Booking amount promised. Not chased', 'Overdue', 'Payment follow-up on the owner\'s list'),
        ('6:10 PM', 'One lead handed to two agents', 'Clash', 'One lead. One owner')]),
    'care': ('clinic', 'Healthcare', [
        ('10:00 AM', 'The 11:30 slot is empty. Patient forgot', 'No-show', 'Reminder queued for the front desk to approve'),
        ('12:15 PM', 'Follow-up visit never booked', 'Missed', 'Follow-up booked for next week'),
        ('2:40 PM', 'Phone ringing. Desk is busy', 'Missed', 'Call-back list ready'),
        ('5:00 PM', 'Report collection not communicated', 'Waiting', 'Message queued for approval')]),
    'cargo': ('export business', 'Export', [
        ('9:30 AM', 'Buyer enquiry unanswered', 'Waiting', 'Owner assigned. Quotation due today'),
        ('1:00 PM', 'Packing list missing. Cut-off near', 'Risk', 'Document task assigned before cut-off'),
        ('3:30 PM', 'Quotation sent. No follow-up', 'Cooling', 'Follow-up date set'),
        ('6:00 PM', 'Shipment update not shared', 'Late', 'Update queued for approval')]),
    'fleet': ('transport business', 'Logistics', [
        ('3:00 PM', 'Owner phones the driver again', 'Risk', 'Trip status on one board'),
        ('4:20 PM', 'Delivery receipt still in a bag', 'Waiting', 'Marked pending. Owner assigned'),
        ('10:40 AM', 'Booking has no vehicle yet', 'Waiting', 'Vehicle assigned to the booking'),
        ('7:00 PM', 'Freight bill waits on paperwork', 'Overdue', 'Bill follows the receipt checklist')]),
    'works': ('factory', 'Manufacturing', [
        ('8:15 AM', 'Material not ordered for tomorrow\'s job', 'Risk', 'Shortage flagged a day early'),
        ('11:30 AM', 'Job work sent out. Return date unknown', 'Unknown', 'Return date tracked'),
        ('2:10 PM', 'Order change never reached the floor', 'Clash', 'Change pushed to the job board'),
        ('5:30 PM', 'Dispatch ready. Sales not told', 'Waiting', 'Status visible to sales')]),
    'talent': ('staffing agency', 'Staffing', [
        ('10:30 AM', 'Candidate waiting for feedback', 'Waiting', 'Recruiter assigned. Update due today'),
        ('1:45 PM', 'Client not updated on the shortlist', 'Cooling', 'Update queued for approval'),
        ('4:15 PM', 'Offer accepted. Invoice not raised', 'Overdue', 'Invoice task assigned'),
        ('6:20 PM', 'Replacement window ignored', 'Missed', 'Window tracked with a due date')]),
}

HERO_DATA = [{'slug': s, 'name': PROD_BY_SLUG[s]['name'], 'noun': h[0], 'label': h[1], 'ind': PROD_BY_SLUG[s]['industry'],
              'url': u_product(s), 'items': [list(x) for x in h[2]]} for s in (p['slug'] for p in PRODUCTS) for h in [HERO[s]]]

# the fixed side of each need card (short)
FIX = {
    'enroll': 'Every enquiry gets an owner and a drafted first reply. The call list is ready each morning.',
    'supply': 'Orders, dealer dues and rep visits sit on one board. The oldest due is always on top.',
    'estate': 'Every lead gets an owner, a stage and a dated next call. Warm buyers stop slipping.',
    'care': 'Reminders go out for approval and the empty slots get a call list.',
    'cargo': 'Every shipment shows which document is missing, who owns it and when it is due.',
    'fleet': 'Bookings, trips and receipts on one board. Status calls stop.',
    'works': 'Orders, materials and job work on one board. Shortages show up a day early.',
    'talent': 'Candidates, clients and placements all have a next step and a due date.',
}


def hero(leaks_anchor='#leaks'):
    first = HERO_DATA[0]
    chips = ''.join(f'<button type="button" class="hp-c" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}" aria-label="{E(d["label"])}, {E(d["name"])}">{PL.mark(d["slug"])}<b>{E(d["label"])}</b></button>'
                    for i, d in enumerate(HERO_DATA))
    rows = ''.join(f'<button type="button" class="tk gap" data-k="{k}"><time>{E(t)}</time><span>{E(s)}</span><i class="ok bad">{E(b)}</i></button>'
                   for k, (t, s, b, _f) in enumerate(first['items']))
    data = json.dumps(HERO_DATA, ensure_ascii=False).replace('</', '<\\/')
    return ('<section class="hero hm-hero"><div class="wrap hg"><div class="hl"><span class="eyebrow">Business Operations, Automated.</span>'
            f'<h1 class="hm-h1">Stop running your <span class="swapw" id="swapW">{E(first["noun"])}</span> on memory.</h1>'
                        '<p class="lead">Enquiries, follow-ups, dues, dispatch. When every task has an owner, nothing slips.</p>'
            f'<div class="cta"><a class="btn" href="{D.U_DEMO}">Book a Demo</a><a class="btn ghost" href="#heroBoard">Close the gaps {ARROW}</a></div>'
            f'<div class="hp" role="group" aria-label="Choose your industry">{chips}</div></div>'
            '<div class="hv"><div class="board bad hm-board" id="heroBoard"><div class="board-h"><span id="hbTitle">What slipped today</span><small>Illustrative sample</small></div>'
            f'<div class="board-b" id="hbRows">{rows}</div>'
            f'<div class="board-f" id="hbFoot"><span>Gaps still open</span><b id="hbCount">{len(first["items"])}</b></div>'
            f'<div class="hb-win" id="hbWin" hidden><p id="hbMsg"></p><a class="btn" id="hbDemo" href="{u_product(first["slug"])}" {DM.trigger(first["slug"])}>Open the {E(first["name"])} demo</a></div>'
            '</div></div></div>'
            f'<script type="application/json" id="heroData">{data}</script></section>')


def needs(sec, leaks):
    cards = ''
    for t, scene, cost, prod, _sol in leaks:
        p = PROD_BY_SLUG[prod]
        cards += (f'<article class="glass nd" data-state="gap"><div class="nd-t"><time>{E(t)}</time><span>{E(p["industry"])}{PL.mark(prod)}</span></div>'
                  f'<div class="nd-gap"><h3>{E(scene)}</h3><p class="lk-c">{E(cost)}</p></div>'
                  f'<div class="nd-fix"><h3>{PL.full(prod)}</h3><p>{E(FIX[prod])}</p>'
                  f'<div class="nd-l"><a class="btn sm" href="{u_product(prod)}" {DM.trigger(prod)}>Try the demo</a><a class="ul" href="{u_product(prod)}">Product page</a></div></div>'
                  f'<button type="button" class="nd-b" aria-pressed="false" data-n="{E(p["name"])}">Fix it with {E(p["name"])}</button></article>')
    return sec('Eight industries. Eight needs.', 'Find your gap. Tap to close it.', f'<div class="nds">{cards}</div>', sid='leaks')


def versus(sec, rows):
    body = ''.join(f'<div class="vs-r"><b>{E(a)}</b><p class="vs-l"><span>Chats and memory</span>{E(l)}</p><p class="vs-g"><span>One system</span>{E(g)}</p></div>' for a, l, g in rows)
    sw = ('<div class="vs-sw" role="group" aria-label="Compare how work runs"><button type="button" class="on" data-m="l" aria-pressed="true">Chats and memory</button>'
          '<button type="button" data-m="g" aria-pressed="false">One system</button></div>')
    return sec('Same Monday', 'Flip the switch.', f'{sw}<div class="vs vs-t" data-mode="l">{body}</div>', sid='versus')


def steps(sec, items):
    cells = ''.join(f'<button type="button" class="st" data-s="{i}" aria-pressed="{"true" if i == 1 else "false"}"><span class="ft">{i}</span><strong>{E(t)}</strong><p>{E(b)}</p></button>' for i, (t, b) in enumerate(items, 1))
    return sec('How it works', 'Four moves to a calmer week.', f'<div class="fy hm-steps st-row"><span class="st-bar" aria-hidden="true"><i></i></span>{cells}</div>', sid='how-it-works')


def industries(sec):
    chips = ''.join(f'<a class="chip" href="{u_industry(i["slug"])}">{E(i["name"])}</a>' for i in INDUSTRIES)
    return sec('Your industry', 'Go straight to your trade.', f'<div class="chips hm-ind">{chips}</div>', sid='industries')


def trust(sec, trust_items, scope):
    tiles = ''.join(f'<div class="tr"><h3>{E(h)}</h3><p>{E(p)}</p></div>' for h, p in trust_items)
    sc = ''.join(f'<details class="sc"><summary><a class="ul" href="{u_product(s)}">{E(PROD_BY_SLUG[s]["name"])}</a><span>Not this</span></summary><p>{E(t)}</p></details>' for s, t in scope)
    return sec('Straight talk', 'What it does. What it leaves to you.', f'<div class="trs">{tiles}</div><div class="scs" aria-label="What each product leaves to your existing tools">{sc}</div>', sid='trust')

