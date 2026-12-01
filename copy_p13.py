"""Copy pass 2: sharper, problem-first leads and CTAs. Overrides product lead, industry lead/cta, and adds solution hook/cta.
Imported by build_site.py after industries_data and solutions_data_p8. No figures, no customer claims."""
from products_data import P
from industries_data import IN
from solutions_data_p8 import S

LEAD = {
 'enroll': 'Every enquiry answered late is an admission handed to another institute. Enroll gives every enquiry an owner, a first reply and a daily call list.',
 'supply': 'Retyped orders. Schemes applied differently. Dues nobody chases. That is where a distributor loses margin every week. Supply puts orders, reps and collections on one board.',
 'estate': 'The buyer you call on Thursday signed elsewhere on Tuesday. Estate gives every lead an owner, a stage and a due follow-up.',
 'care': 'Empty slots. Forgotten patients. A phone that never stops. Care runs the schedule, the reminders and the follow-ups from one place.',
 'cargo': 'One lost enquiry or one missing document can cost a whole shipment. Cargo keeps enquiries, quotations, shipments and paperwork in one place.',
 'fleet': 'A dispatch desk that answers "where is the truck?" all day is not dispatching. Fleet puts every booking, trip and delivery receipt on one board.',
 'works': 'A shortage found at the machine costs a day of production. Works puts orders, materials and job work on one board, so problems surface before the line stops.',
 'talent': 'A candidate who waits takes another offer. An invoice nobody raises is cash you wait for. Talent keeps vacancies, candidates and placements moving.',
}
for k, v in LEAD.items(): P[k]['lead'] = v

IND_LEAD = {
 'education-training': 'Admissions are won in the first hour and lost in the first day. Most institutes run that hour on phones and memory.',
 'wholesale-distribution': 'Distribution margin leaks in small places: a retyped order, an uneven scheme, a due nobody chased. Together they make a bad month.',
 'real-estate': 'A property sale is a long chain of calls, visits and promises. Break one link and the buyer is gone.',
 'healthcare': 'A clinic loses its day at the front desk: ringing phones, empty slots and patients who never came back.',
 'export-trade': 'Export orders are won on speed and lost on paperwork. Between the first buyer email and the last payment, a dozen things can slip.',
 'logistics-transportation': 'Transport runs on phone calls and trust. When a truck is late or a receipt goes missing, the desk spends the day explaining instead of dispatching.',
 'manufacturing': 'The floor runs on what it was told. When orders, materials and job work live in different places, the plan fails quietly until a machine stops.',
 'recruitment-staffing': 'Staffing is a race. The candidate who waits and the client who is not updated both end up with your competitor.',
}
for k, v in IND_LEAD.items():
    IN[k]['lead'] = v
    IN[k]['cta'] = (f'Find the leaks in your {IN[k]["short"]} operations.', f'Book a short demo. We walk through a normal working day in {IN[k]["short"]}, using the product built for it.')

SOL_HOOK = {
 'admission-management': 'A student left waiting a day goes to another institute. Give every enquiry an owner and every file a next step.',
 'student-fee-follow-up': 'Chasing fees from a notebook is awkward, uneven and late. Give every instalment a due date, a reminder and a person.',
 'student-retention-engagement': 'Students rarely quit loudly. They stop attending, then stop paying. Catch the silence while the seat can still be saved.',
 'retailer-order-management': 'An order retyped three times is wrong at least once. Collect it once, track it to dispatch and end the status calls.',
 'distributor-sales-management': 'You cannot manage reps you cannot see. Put visits, orders and targets on one board before month-end surprises you.',
 'outstanding-payment-collection': 'The oldest dues are the ones nobody wants to call about. List them by age and chase them in order.',
 'real-estate-lead-management': 'Every lead is hot until nobody calls. Assign each one, stage it and date the next call, and the serious buyers surface themselves.',
 'site-visit-management': 'A visit fixed in chat and forgotten wastes a buyer\'s day and your reputation. Schedule it, confirm it, follow up the same day.',
 'clinic-appointment-management': 'An empty slot is a doctor paid to wait. Run the schedule, the reminders and the rebooking from one place.',
 'patient-follow-up': 'A patient who misses a visit rarely calls back. Put every missed and repeat visit on a list with a name beside it.',
 'export-order-management': 'An export order passes through many hands. Track it from confirmation to payment so nothing waits on someone\'s memory.',
 'export-document-coordination': 'One missing document can hold a whole container. Know what is pending, and from whom, before cut-off.',
 'buyer-enquiry-management': 'The overseas buyer who writes to three people hears back from none. Give every enquiry one owner and one deadline.',
 'vehicle-dispatch-management': 'If the desk spends the day answering where the truck is, nobody is dispatching. Put every booking and trip on one board.',
 'proof-of-delivery-management': 'No receipt, no bill. Track every proof of delivery until it is back in your hands.',
 'production-workflow-management': 'Production fails quietly: a late order, a missing material, a plan with two versions. Keep one plan that everyone reads.',
 'job-work-tracking': 'Material sent out for job work is easy to lose track of. Know what is where, and what is due back.',
 'candidate-interview-management': 'A candidate left waiting is a candidate lost. Schedule, confirm and follow up every interview with a clear next step.',
 'placement-management': 'A placement is won in days and lost in silence. Track each candidate from interview to joining to invoice.',
 'client-vacancy-management': 'A client who is not updated looks for another agency. Keep every vacancy, shortlist and update on record.',
}
for k, d in S.items():
    if k in SOL_HOOK: d['hook'] = SOL_HOOK[k]
    d['cta'] = (f'Memory should not run your {d["topic"]}.', '')

H1 = {
 'enroll': 'Enroll: stop losing admissions to a slow reply',
 'supply': 'Supply: stop retyping orders and chasing old dues',
 'estate': 'Estate: stop handing warm buyers to the next builder',
 'care': 'Care: stop paying doctors to wait for patients who forgot',
 'cargo': 'Cargo: stop shipments stalling on one missing document',
 'fleet': 'Fleet: stop running dispatch on phone calls',
 'works': 'Works: stop finding shortages at the machine',
 'talent': 'Talent: stop losing candidates and placements to silence',
}
for k, v in H1.items(): P[k]['h1'] = v
