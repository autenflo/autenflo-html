"""Dashboard data for the interactive previews (rendered by previews.js).
All names are fictional and all amounts are neutral USD. No region-specific places. Illustrative sample data only.
Components: kpi, kanban, table, stepper, schedule, bars, checklist, cards, note. See docs/PRODUCT_SPEC.md."""


def det(title, sub, fields, tl=None, note=None, tt=None):
    d = {'title': title, 'sub': sub, 'fields': fields}
    if tl: d['timeline'] = [{'t': a, 'x': b} for a, b in tl]
    if tt: d['timelineTitle'] = tt
    if note: d['note'] = note
    return d


def kpi(*items):
    return {'type': 'kpi', 'items': [dict(label=a, bind=b, hint=h, **({'prefix': '$'} if p else {})) for a, b, h, p in items]}


def cnt(comp, field, val): return {'comp': comp, 'where': {field: val}}


# ---------------------------------------------------------------- Enroll
def _student(i, name, course, stage, counsellor, fee, due, tl):
    return {'id': i, 'title': name, 'sub': course, 'meta': 'Counsellor: ' + counsellor, 'stage': stage, 'amount': fee,
            'detail': det(name, course, [['Counsellor', counsellor], ['Current stage', stage], ['Fee balance', '$%d' % fee], ['Fee status', due]],
                          tl, tt='Follow-up timeline')}


_ENR = [
    _student('s1', 'Ava Brooks', 'Web Development Bootcamp', 'Enquiry', 'Dana', 420, 'Not yet applicable', [('Today 09:10', 'Enquiry received through the website form.'), ('Today 09:12', 'Assigned to Dana. First reply queued.')]),
    _student('s2', 'Noah Ellis', 'Graphic Design Diploma', 'Enquiry', 'Marco', 380, 'Not yet applicable', [('Today 08:40', 'Enquiry received by message.'), ('Today 08:41', 'Assigned to Marco.')]),
    _student('s3', 'Mia Turner', 'Accounting Basics', 'Enquiry', 'Dana', 300, 'Not yet applicable', [('Yesterday', 'Enquiry received.'), ('Today 10:00', 'Reminder to reply is due.')]),
    _student('s4', 'Liam Foster', 'Data Analytics Certificate', 'Counselling', 'Marco', 520, 'Not yet applicable', [('Mon', 'Counselling call booked for Thursday.'), ('Tue', 'Reminder sent to the student (sample).')]),
    _student('s5', 'Zoe Mercer', 'Spoken English Batch', 'Counselling', 'Dana', 210, 'Not yet applicable', [('Mon', 'Campus visit and counselling booked.')]),
    _student('s6', 'Ethan Price', 'Web Development Bootcamp', 'Application', 'Marco', 420, 'Not yet applicable', [('Last week', 'Application form sent.'), ('Tue', 'Two documents still missing; reminder queued.')]),
    _student('s7', 'Nora Hale', 'Graphic Design Diploma', 'Application', 'Dana', 380, 'Not yet applicable', [('Wed', 'Application received, under review.')]),
    _student('s8', 'Owen Blake', 'Data Analytics Certificate', 'Admitted', 'Marco', 520, 'Invoice not yet raised', [('Tue', 'Admission confirmed.'), ('Wed', 'Welcome message and batch details shared.')]),
    _student('s9', 'Ivy Stone', 'Accounting Basics', 'Admitted', 'Dana', 300, 'Invoice not yet raised', [('Wed', 'Admission confirmed. Orientation date shared.')]),
    _student('s10', 'Jack Rowan', 'Web Development Bootcamp', 'Fee pending', 'Dana', 450, 'First instalment overdue', [('Last week', 'Fee reminder 1 sent.'), ('Mon', 'Reminder 2 sent; no reply yet.'), ('Today', 'Counsellor asked to call.')]),
    _student('s11', 'Ruby Lane', 'Spoken English Batch', 'Fee pending', 'Marco', 300, 'Due this week', [('Mon', 'Fee reminder 1 sent.')]),
]

_FEES = [
    ('f1', 'Jack Rowan', 'Web Development Bootcamp', 'Overdue', 450, 'Reminder pending', 'Reminder 2 sent on Monday, no reply yet.'),
    ('f2', 'Ruby Lane', 'Spoken English Batch', 'Due this week', 300, 'Reminder pending', 'Reminder 1 sent on Monday.'),
    ('f3', 'Sam Archer', 'Accounting Basics', 'Due this week', 150, 'Reminder pending', 'Second instalment of two.'),
    ('f4', 'Leah Dunn', 'Graphic Design Diploma', 'Overdue', 190, 'Reminder pending', 'Parent asked for a revised date.'),
    ('f5', 'Theo Marsh', 'Data Analytics Certificate', 'Due next week', 260, 'Reminder pending', 'Reminder scheduled for Friday.'),
    ('f6', 'Cara Wynn', 'Web Development Bootcamp', 'Due next week', 210, 'Reminder pending', 'Paid first half on enrolment.'),
]

ENROLL = {
    'title': 'Enroll: admissions dashboard', 'theme': 'board',
    'tabs': [
        {'id': 'pipe', 'label': 'Admission pipeline', 'rows': [
            [kpi(('New enquiries', cnt('board', 'stage', 'Enquiry'), 'In the Enquiry column', 0),
                 ('Counselling booked', cnt('board', 'stage', 'Counselling'), 'Calls and visits booked', 0),
                 ('Admissions', cnt('board', 'stage', 'Admitted'), 'Admitted, awaiting fee', 0),
                 ('Fees due', {'comp': 'board', 'sum': 'amount', 'where': {'stage': 'Fee pending'}}, 'Open balance, fee pending', 1))],
            [{'id': 'board', 'type': 'kanban', 'title': 'Students by stage', 'sub': 'Select a student to see the follow-up timeline and fee status.',
              'field': 'stage', 'stages': ['Enquiry', 'Counselling', 'Application', 'Admitted', 'Fee pending'], 'advanceLabel': 'Move to next stage', 'cards': _ENR}]]},
        {'id': 'fees', 'label': 'Fee follow-up', 'rows': [
            [kpi(('Reminders pending', cnt('fees', 'status', 'Reminder pending'), 'Waiting to be sent', 0),
                 ('Reminders sent', cnt('fees', 'status', 'Reminder sent'), 'Sent in this demo', 0),
                 ('Paid', cnt('fees', 'status', 'Paid'), 'Marked paid in this demo', 0))],
            [{'id': 'fees', 'type': 'table', 'title': 'Fee follow-up list', 'sub': 'Filter by due state. Open a row, then move it along.',
              'columns': [{'key': 'student', 'label': 'Student'}, {'key': 'course', 'label': 'Course'}, {'key': 'due', 'label': 'Due state', 'badge': 1, 'tones': {'Overdue': 'peach', 'Due this week': 'butter', 'Due next week': 'blue'}},
                          {'key': 'amount', 'label': 'Amount', 'money': 1}, {'key': 'status', 'label': 'Follow-up', 'badge': 1, 'tones': {'Reminder pending': 'butter', 'Reminder sent': 'blue', 'Paid': 'mint'}}],
              'filters': [{'key': 'due', 'label': 'Due state'}, {'key': 'status', 'label': 'Follow-up'}],
              'advance': {'field': 'status', 'flow': ['Reminder pending', 'Reminder sent', 'Paid'], 'label': 'Follow-up'}, 'advanceLabel': 'Move to next step',
              'rows': [{'id': i, 'student': n, 'course': c, 'due': d, 'amount': a, 'status': st, 'title': n,
                        'detail': det(n, c, [['Amount', '$%d' % a], ['Due state', d], ['Note', nt]], [('Earlier', 'Fee schedule shared with the student.')], tt='Fee timeline')}
                       for i, n, c, d, a, st, nt in _FEES]}]]},
        {'id': 'today', 'label': "Today's follow-ups", 'rows': [
            [{'id': 'fu', 'type': 'schedule', 'layout': 'list', 'title': 'Counsellor follow-ups for today', 'advance': {'field': 'status', 'flow': ['To do', 'Called', 'Done'], 'label': 'Follow-up'},
              'advanceLabel': 'Move to next step', 'tones': {'To do': 'butter', 'Called': 'blue', 'Done': 'mint'},
              'groups': [{'title': 'Dana', 'sub': '3 follow-ups', 'items': [
                  {'id': 'u1', 'time': '10:00', 'title': 'Mia Turner', 'sub': 'First reply to enquiry', 'status': 'To do', 'detail': det('Mia Turner', 'First reply to enquiry', [['Course', 'Accounting Basics'], ['Source', 'Website form']], [('Yesterday', 'Enquiry received.')], tt='Timeline')},
                  {'id': 'u2', 'time': '11:30', 'title': 'Jack Rowan', 'sub': 'Fee call after two reminders', 'status': 'To do', 'detail': det('Jack Rowan', 'Fee call', [['Balance', '$450'], ['Reminders sent', 'Two']], [('Mon', 'Reminder 2 sent.')], tt='Timeline')},
                  {'id': 'u3', 'time': '14:00', 'title': 'Zoe Mercer', 'sub': 'Confirm campus visit', 'status': 'Called', 'detail': det('Zoe Mercer', 'Confirm campus visit', [['Course', 'Spoken English Batch']], [('Mon', 'Visit booked.')], tt='Timeline')}]},
                 {'title': 'Marco', 'sub': '2 follow-ups', 'items': [
                  {'id': 'u4', 'time': '10:30', 'title': 'Ethan Price', 'sub': 'Collect missing documents', 'status': 'To do', 'detail': det('Ethan Price', 'Missing documents', [['Missing', 'Two documents']], [('Tue', 'Reminder queued.')], tt='Timeline')},
                  {'id': 'u5', 'time': '15:30', 'title': 'Liam Foster', 'sub': 'Counselling call', 'status': 'Done', 'detail': det('Liam Foster', 'Counselling call', [['Course', 'Data Analytics Certificate']], [('Today', 'Call completed.')], tt='Timeline')}]}]}]]},
    ],
}

# ---------------------------------------------------------------- Supply
_ORD = [
    ('o1', 'Northgate Traders', 'North zone', 1840, 'Received', 'Festive bundle', 'Rep: Jonas. 24 cartons, mixed range.'),
    ('o2', 'Lakeview Stores', 'South zone', 960, 'Received', 'None', 'Rep: Mira. 12 cartons, repeat order.'),
    ('o3', 'Harbor Foods', 'East zone', 2720, 'Confirmed', 'Volume slab', 'Rep: Jonas. 36 cartons, stock check done.'),
    ('o4', 'Pioneer Mart', 'West zone', 1350, 'Confirmed', 'None', 'Rep: Elan. 18 cartons.'),
    ('o5', 'Greenfield Supplies', 'North zone', 3100, 'Dispatched', 'Volume slab', 'Rep: Mira. Loaded on vehicle B.'),
    ('o6', 'Summit Retail', 'South zone', 780, 'Dispatched', 'None', 'Rep: Elan. 9 cartons.'),
    ('o7', 'Crescent Traders', 'East zone', 2210, 'Delivered', 'Festive bundle', 'Rep: Jonas. Delivery note signed.'),
    ('o8', 'Redwood Stores', 'West zone', 1490, 'Received', 'Festive bundle', 'Rep: Mira. 20 cartons.'),
]
_DUES = [
    ('d1', 'Northgate Traders', '0-15', 1840, 'Open'), ('d2', 'Harbor Foods', '0-15', 2400, 'Open'), ('d3', 'Lakeview Stores', '16-30', 1900, 'Open'),
    ('d4', 'Pioneer Mart', '16-30', 1250, 'Open'), ('d5', 'Summit Retail', '31-60', 2100, 'Open'), ('d6', 'Crescent Traders', '31-60', 1600, 'Open'),
    ('d7', 'Redwood Stores', '60+', 2600, 'Open'), ('d8', 'Greenfield Supplies', '60+', 1500, 'Open'),
]
_BK = ['0-15', '16-30', '31-60', '60+']

SUPPLY = {
    'title': 'Supply: orders and collections dashboard', 'theme': 'table',
    'tabs': [
        {'id': 'orders', 'label': 'Orders', 'rows': [
            [kpi(('Received', cnt('orders', 'status', 'Received'), 'Awaiting confirmation', 0), ('Confirmed', cnt('orders', 'status', 'Confirmed'), 'Ready to dispatch', 0),
                 ('Dispatched', cnt('orders', 'status', 'Dispatched'), 'On the way', 0), ('Delivered', cnt('orders', 'status', 'Delivered'), 'Delivery note back', 0))],
            [{'id': 'orders', 'type': 'table', 'title': 'Retailer orders', 'sub': 'Filter by status or area, then open an order.',
              'columns': [{'key': 'dealer', 'label': 'Dealer'}, {'key': 'area', 'label': 'Area'}, {'key': 'value', 'label': 'Order value', 'money': 1},
                          {'key': 'status', 'label': 'Status', 'badge': 1, 'tones': {'Received': 'butter', 'Confirmed': 'lav', 'Dispatched': 'blue', 'Delivered': 'mint'}}, {'key': 'scheme', 'label': 'Scheme applied'}],
              'filters': [{'key': 'status', 'label': 'Status'}, {'key': 'area', 'label': 'Area'}],
              'advance': {'field': 'status', 'flow': ['Received', 'Confirmed', 'Dispatched', 'Delivered'], 'label': 'Order status'}, 'advanceLabel': 'Move to next stage',
              'rows': [{'id': i, 'dealer': d, 'area': a, 'value': v, 'status': st, 'scheme': sc, 'title': d,
                        'detail': det(d, 'Order ' + i.upper(), [['Area', a], ['Order value', '$%d' % v], ['Scheme applied', sc], ['Summary', nt]], [('Today', 'Order captured by the field rep.')], tt='Order timeline')}
                       for i, d, a, v, st, sc, nt in _ORD]}]]},
        {'id': 'dues', 'label': 'Outstanding', 'rows': [
            [{'id': 'age', 'type': 'bars', 'title': 'Outstanding by days since invoice', 'sub': 'Bars shrink as dues are marked collected.', 'prefix': '$',
              'items': [{'label': b + ' days', 'bind': {'comp': 'dues', 'sum': 'amount', 'where': {'bucket': b}, 'not': {'status': 'Collected'}}, 'value': 0} for b in _BK]},
             {'id': 'dues', 'type': 'table', 'title': 'Collection follow-up', 'sub': 'Open a dealer to record the next step.',
              'columns': [{'key': 'dealer', 'label': 'Dealer'}, {'key': 'bucket', 'label': 'Days'}, {'key': 'amount', 'label': 'Outstanding', 'money': 1},
                          {'key': 'status', 'label': 'Step', 'badge': 1, 'tones': {'Open': 'butter', 'Reminder sent': 'blue', 'Promise to pay': 'lav', 'Collected': 'mint'}}],
              'filters': [{'key': 'bucket', 'label': 'Days'}],
              'advance': {'field': 'status', 'flow': ['Open', 'Reminder sent', 'Promise to pay', 'Collected'], 'label': 'Collection step'}, 'advanceLabel': 'Move to next step',
              'rows': [{'id': i, 'dealer': d, 'bucket': b, 'amount': a, 'status': st, 'title': d,
                        'detail': det(d, 'Outstanding balance', [['Amount', '$%d' % a], ['Days since invoice', b]], [('Earlier', 'Invoice shared with the dealer.')], tt='Collection timeline')}
                       for i, d, b, a, st in _DUES]}]], 'split': '1-2'},
        {'id': 'field', 'label': 'Field and dispatch', 'rows': [
            [{'id': 'reps', 'type': 'schedule', 'layout': 'list', 'title': 'Sales rep activity', 'tones': {'Visit planned': 'butter', 'Order taken': 'mint', 'Follow-up due': 'peach'},
              'groups': [{'items': [
                  {'id': 'r1', 'time': '09:00', 'title': 'Jonas', 'sub': '6 dealer visits planned', 'status': 'Visit planned', 'detail': det('Jonas', 'North and East zones', [['Visits today', '6'], ['Scheme to push', 'Festive bundle']], [('08:30', 'Beat plan shared.')], tt='Activity')},
                  {'id': 'r2', 'time': '10:15', 'title': 'Mira', 'sub': 'Order taken from Lakeview Stores', 'status': 'Order taken', 'detail': det('Mira', 'South zone', [['Last order', 'Lakeview Stores, $960']], [('10:15', 'Order captured.')], tt='Activity')},
                  {'id': 'r3', 'time': '11:40', 'title': 'Elan', 'sub': 'Collection call to Pioneer Mart', 'status': 'Follow-up due', 'detail': det('Elan', 'West zone', [['Open balance', '$1,250']], [('11:40', 'Call due.')], tt='Activity')}]}]},
             {'id': 'disp', 'type': 'checklist', 'title': 'Dispatch checklist: vehicle B', 'actionLabel': 'Mark done',
              'items': [{'id': 'c1', 'label': 'Orders confirmed and grouped', 'sub': 'Four orders on this run'}, {'id': 'c2', 'label': 'Scheme items packed', 'sub': 'Festive bundle cartons'},
                        {'id': 'c3', 'label': 'Delivery notes printed', 'sub': 'One per dealer'}, {'id': 'c4', 'label': 'Vehicle loaded and counted', 'sub': 'Counted by the dispatch team'},
                        {'id': 'c5', 'label': 'Dealers told the expected time', 'sub': 'Message queued (sample)'}]}]], 'split': '1-1'},
    ],
}

# ---------------------------------------------------------------- Estate
_LEADS = [
    ('l1', 'Hannah Cole', '2-bedroom, Tower A', 'Hot', 'Budget matches and a visit was requested this week.', 'New'),
    ('l2', 'Victor Lang', '3-bedroom, Tower B', 'Hot', 'Replied within an hour and asked for a payment plan.', 'Contacted'),
    ('l3', 'Priya Nolan', 'Plot, Phase 2', 'Warm', 'Shared a budget range but no visit date yet.', 'Contacted'),
    ('l4', 'Gabe Ortiz', '2-bedroom, Tower A', 'Warm', 'Visited once and asked for a second look.', 'Visit booked'),
    ('l5', 'Elise Park', 'Shop unit, Block C', 'Cold', 'Enquired once, no reply to two follow-ups.', 'Contacted'),
    ('l6', 'Marcus Reed', '3-bedroom, Tower B', 'Cold', 'Budget below the lowest listed unit.', 'New'),
]
_UNITS = [
    ('u1', 'A-402', '2-bedroom, floor 4', 'Available', '$185,000'), ('u2', 'A-503', '2-bedroom, floor 5', 'Held', 'Held for Gabe Ortiz'),
    ('u3', 'B-701', '3-bedroom, floor 7', 'Booked', 'Booked by Victor Lang'), ('u4', 'B-305', '3-bedroom, floor 3', 'Available', '$240,000'),
    ('u5', 'C-12', 'Shop unit, ground floor', 'Held', 'Held for Elise Park'), ('u6', 'P2-18', 'Plot, 2,400 sq ft', 'Available', '$96,000'),
]

ESTATE = {
    'title': 'Estate: sales dashboard', 'theme': 'cards',
    'tabs': [
        {'id': 'leads', 'label': 'Leads', 'rows': [
            [{'id': 'leads', 'type': 'table', 'title': 'Qualified lead list', 'sub': 'The rule column shows why each lead got its label.',
              'columns': [{'key': 'name', 'label': 'Lead'}, {'key': 'interest', 'label': 'Interested in'}, {'key': 'temp', 'label': 'Label', 'badge': 1, 'tones': {'Hot': 'peach', 'Warm': 'butter', 'Cold': 'blue'}},
                          {'key': 'rule', 'label': 'Rule behind the label'}, {'key': 'step', 'label': 'Step', 'badge': 1, 'tones': {'New': 'lav', 'Contacted': 'blue', 'Visit booked': 'mint'}}],
              'filters': [{'key': 'temp', 'label': 'Label'}],
              'advance': {'field': 'step', 'flow': ['New', 'Contacted', 'Visit booked'], 'label': 'Follow-up step'}, 'advanceLabel': 'Move to next step',
              'rows': [{'id': i, 'name': n, 'interest': it, 'temp': t, 'rule': r, 'step': s, 'title': n,
                        'detail': det(n, it, [['Label', t], ['Rule', r], ['Assigned agent', 'Rotation: next available']], [('Today', 'Enquiry received and scored by the rule.')], tt='Lead timeline')}
                       for i, n, it, t, r, s in _LEADS]}]]},
        {'id': 'inv', 'label': 'Inventory', 'rows': [
            [kpi(('Available', cnt('inv', 'status', 'Available'), 'Open for new buyers', 0), ('Held', cnt('inv', 'status', 'Held'), 'Held for a buyer', 0), ('Booked', cnt('inv', 'status', 'Booked'), 'Booking recorded', 0))],
            [{'id': 'inv', 'type': 'cards', 'title': 'Property inventory', 'sub': 'Open a unit to hold it, then book it.', 'statuses': ['Available', 'Held', 'Booked'],
              'tones': {'Available': 'mint', 'Held': 'butter', 'Booked': 'lav'},
              'advance': {'field': 'status', 'flow': ['Available', 'Held', 'Booked'], 'label': 'Unit status'}, 'advanceLabel': 'Move to next status',
              'items': [{'id': i, 'title': n, 'sub': d, 'status': s, 'meta': m, 'detail': det(n, d, [['Status', s], ['Note', m]], [('Earlier', 'Unit listed in the inventory.')], tt='Unit timeline')} for i, n, d, s, m in _UNITS]}]]},
        {'id': 'visits', 'label': 'Site visits', 'rows': [
            [{'id': 'day', 'type': 'schedule', 'layout': 'day', 'title': 'Site visits today', 'tones': {'Booked': 'butter', 'Confirmed': 'blue', 'Visited': 'mint'},
              'advance': {'field': 'status', 'flow': ['Booked', 'Confirmed', 'Visited'], 'label': 'Visit status'}, 'advanceLabel': 'Move to next status',
              'groups': [{'title': 'Today', 'sub': 'Four visits', 'items': [
                  {'id': 'v1', 'time': '10:00', 'title': 'Hannah Cole', 'sub': 'A-402 with Agent Reyes', 'status': 'Confirmed', 'detail': det('Hannah Cole', 'A-402 with Agent Reyes', [['Meeting point', 'Sales office'], ['Reminder', 'Sent the evening before']], [('Yesterday', 'Visit booked.')], tt='Visit timeline')},
                  {'id': 'v2', 'time': '11:30', 'title': 'Gabe Ortiz', 'sub': 'A-503 second look with Agent Shah', 'status': 'Booked', 'detail': det('Gabe Ortiz', 'A-503 second look', [['Meeting point', 'Sales office']], [('Mon', 'Second visit requested.')], tt='Visit timeline')},
                  {'id': 'v3', 'time': '14:00', 'title': 'Priya Nolan', 'sub': 'P2-18 with Agent Reyes', 'status': 'Booked', 'detail': det('Priya Nolan', 'P2-18 plot visit', [['Meeting point', 'Plot entrance']], [('Tue', 'Visit booked.')], tt='Visit timeline')},
                  {'id': 'v4', 'time': '16:30', 'title': 'Victor Lang', 'sub': 'B-305 with Agent Shah', 'status': 'Visited', 'detail': det('Victor Lang', 'B-305 visit', [['Follow-up', 'Message after the visit']], [('Today', 'Visit completed.')], tt='Visit timeline')}]}]}]]},
        {'id': 'book', 'label': 'Booking', 'rows': [
            [{'id': 'ms', 'type': 'stepper', 'title': 'Booking milestones: unit B-701', 'sub': 'Buyer: Victor Lang. Mark each milestone done in order.', 'actionLabel': 'Mark next milestone done',
              'steps': [{'label': 'Token amount received', 'sub': 'Booking recorded', 'state': 'done', 'pay': {'amount': 5000, 'status': 'Paid'}},
                        {'label': 'Agreement drafted', 'sub': 'Shared with the buyer', 'state': 'todo'},
                        {'label': 'Documents verified', 'sub': 'Checklist reviewed by the team', 'state': 'todo'},
                        {'label': 'First instalment', 'sub': 'Due after agreement', 'state': 'todo', 'pay': {'amount': 40000, 'status': 'Due'}},
                        {'label': 'Second instalment', 'sub': 'Scheduled by milestone', 'state': 'todo', 'pay': {'amount': 60000, 'status': 'Scheduled'}},
                        {'label': 'Handover coordination', 'sub': 'Post-booking customer coordination', 'state': 'todo'}]}]]},
    ],
}

# ---------------------------------------------------------------- Care
_FICT = {'type': 'note', 'tone': 'butter', 'title': 'All patient data shown is fictional.', 'text': 'Names and times are invented for this demo. The dashboard covers administrative operations only and shows no clinical information.'}
_MISS = [
    ('m1', 'Alice Warren', 'Dr. Marsh', 'Monday', 'Missed'), ('m2', 'Ben Hollis', 'Dr. Okoro', 'Monday', 'Message sent'),
    ('m3', 'Clara Voss', 'Dr. Lindqvist', 'Tuesday', 'Missed'), ('m4', 'Dan Whitfield', 'Dr. Marsh', 'Tuesday', 'Rebooked'),
    ('m5', 'Edith Crane', 'Dr. Okoro', 'Wednesday', 'Missed'),
]
_REM = [
    ('q1', 'Frank Dole', 'Dr. Marsh, 09:00', 'Day-before reminder', 'Sent'), ('q2', 'Grace Pell', 'Dr. Okoro, 09:30', 'Day-before reminder', 'Pending'),
    ('q3', 'Henry Moss', 'Dr. Lindqvist, 10:00', 'Same-day reminder', 'Pending'), ('q4', 'Isla Frost', 'Dr. Marsh, 10:30', 'Repeat-visit reminder', 'Sent'),
    ('q5', 'Jonah Reeve', 'Dr. Okoro, 11:00', 'Day-before reminder', 'Pending'),
]


def _slot(i, t, p, kind, st):
    return {'id': i, 'time': t, 'title': p, 'sub': kind, 'status': st,
            'detail': det(p, kind + ' at ' + t, [['Visit type', kind], ['Status', st], ['Billing status', 'Not yet invoiced']], [('Earlier', 'Appointment booked by the front desk.')], tt='Appointment timeline')}


CARE = {
    'title': 'Care: front desk dashboard', 'theme': 'columns',
    'tabs': [
        {'id': 'sched', 'label': 'Doctor schedules', 'rows': [
            [_FICT],
            [{'id': 'sch', 'type': 'schedule', 'layout': 'columns', 'title': 'Today by doctor', 'tones': {'Booked': 'butter', 'Confirmed': 'blue', 'Checked in': 'mint'},
              'advance': {'field': 'status', 'flow': ['Booked', 'Confirmed', 'Checked in'], 'label': 'Appointment status'}, 'advanceLabel': 'Move to next status',
              'groups': [{'title': 'Dr. Marsh', 'sub': 'Room 1', 'items': [_slot('a1', '09:00', 'Frank Dole', 'Follow-up visit', 'Confirmed'), _slot('a2', '10:30', 'Isla Frost', 'Repeat visit', 'Booked')]},
                         {'title': 'Dr. Okoro', 'sub': 'Room 2', 'items': [_slot('a3', '09:30', 'Grace Pell', 'New patient visit', 'Booked'), _slot('a4', '11:00', 'Jonah Reeve', 'Follow-up visit', 'Booked')]},
                         {'title': 'Dr. Lindqvist', 'sub': 'Room 3', 'items': [_slot('a5', '10:00', 'Henry Moss', 'Follow-up visit', 'Checked in'), _slot('a6', '12:00', 'Kira Boone', 'New patient visit', 'Confirmed')]}]}]]},
        {'id': 'missed', 'label': 'Missed visits', 'rows': [
            [_FICT],
            [kpi(('Missed', cnt('miss', 'status', 'Missed'), 'Waiting for a message', 0), ('Message sent', cnt('miss', 'status', 'Message sent'), 'Waiting for a reply', 0), ('Rebooked', cnt('miss', 'status', 'Rebooked'), 'New slot booked', 0))],
            [{'id': 'miss', 'type': 'table', 'title': 'Missed-visit recovery list', 'sub': 'Administrative follow-up only: offer a new slot.',
              'columns': [{'key': 'patient', 'label': 'Patient'}, {'key': 'doctor', 'label': 'Doctor'}, {'key': 'day', 'label': 'Missed on'},
                          {'key': 'status', 'label': 'Recovery step', 'badge': 1, 'tones': {'Missed': 'peach', 'Message sent': 'blue', 'Rebooked': 'mint'}}],
              'filters': [{'key': 'doctor', 'label': 'Doctor'}],
              'advance': {'field': 'status', 'flow': ['Missed', 'Message sent', 'Rebooked'], 'label': 'Recovery step'}, 'advanceLabel': 'Move to next step',
              'rows': [{'id': i, 'patient': p, 'doctor': d, 'day': dy, 'status': st, 'title': p,
                        'detail': det(p, 'Missed visit with ' + d, [['Missed on', dy], ['Next action', 'Offer a new slot by message']], [(dy, 'Visit marked as missed by the front desk.')], tt='Recovery timeline')}
                       for i, p, d, dy, st in _MISS]}]]},
        {'id': 'rem', 'label': 'Reminder queue', 'rows': [
            [_FICT],
            [kpi(('Sent', cnt('rem', 'status', 'Sent'), 'Marked sent in this demo', 0), ('Pending', cnt('rem', 'status', 'Pending'), 'Waiting in the queue', 0))],
            [{'id': 'rem', 'type': 'table', 'title': 'Reminder queue', 'sub': 'Nothing is sent from this demo; the button only changes the label.',
              'columns': [{'key': 'patient', 'label': 'Patient'}, {'key': 'slot', 'label': 'Appointment'}, {'key': 'kind', 'label': 'Reminder'},
                          {'key': 'status', 'label': 'Status', 'badge': 1, 'tones': {'Pending': 'butter', 'Sent': 'mint'}}],
              'filters': [{'key': 'status', 'label': 'Status'}],
              'advance': {'field': 'status', 'flow': ['Pending', 'Sent'], 'label': 'Reminder status'}, 'advanceLabel': 'Mark as sent',
              'rows': [{'id': i, 'patient': p, 'slot': s, 'kind': k, 'status': st, 'title': p,
                        'detail': det(p, k, [['Appointment', s], ['Channel', 'Message (sample)']], [('Today', 'Reminder placed in the queue.')], tt='Reminder timeline')}
                       for i, p, s, k, st in _REM]}]]},
    ],
}

DASH = {'enroll': ENROLL, 'supply': SUPPLY, 'estate': ESTATE, 'care': CARE}
