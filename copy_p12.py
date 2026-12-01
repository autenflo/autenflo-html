"""Post-launch copy pass 1: owner-facing product copy. Overrides 'lead' and 'problems' of each product in
products_data.P (see build_site.py: imported after products_data_p4). No invented figures; demos stay labelled."""
from products_data import P

LEAD = {
 'enroll': 'Every enquiry you reply to late is an admission you hand to another institute. Enroll gives every enquiry an owner, a first reply and a daily call list, so counsellors close instead of chase.',
 'supply': 'Orders retyped, schemes applied differently, dues nobody chases: this is where a distributor loses margin every week. Supply puts retailer orders, rep activity and dealer collections on one board.',
 'estate': 'The buyer you call back on Thursday signed with someone else on Tuesday. Estate gives every lead an owner, a stage and a due follow-up, so serious buyers never wait in a queue.',
 'care': 'Empty slots, forgotten patients and a phone that never stops cost a clinic its day. Care keeps the doctor schedule, reminders and follow-ups in one place, so the front desk runs on a plan.',
 'cargo': 'One lost enquiry or one missing document can cost a whole shipment. Cargo keeps buyer enquiries, quotations, shipments and paperwork in one place, so nothing waits for someone to remember.',
 'fleet': 'A dispatch desk that spends the day answering "where is the truck?" is not dispatching. Fleet shows every booking and trip on one board, with exceptions and proof of delivery tracked to a person.',
 'works': 'A shortage found at the machine or an order nobody told the floor about costs you a day of production. Works puts orders, materials and job work on one shared board, so problems show up before the line stops.',
 'talent': 'A candidate who waits for the next step takes another offer, and an invoice nobody raises is cash you wait for. Talent keeps vacancies, candidates, interviews and placements moving, with a next step for each.',
}

PROB = {
 'enroll': [
  ('Enquiries scattered across channels', 'Calls, forms, messages and walk-ins land in different places. Nobody knows who replied to whom, and the enquiry that mattered gets buried.'),
  ('A slow first reply', 'A prospective student who waits a day for an answer usually asks another institute. Every hour of delay puts an admission at risk.'),
  ('Counselling follow-ups that slip', 'Counsellors promise a callback and rely on memory. Warm leads cool down while the team is busy with the next one.'),
  ('Applications stuck for missing papers', 'Files wait weeks for one document nobody asked for again, and the seat stays blocked.'),
  ('Awkward fee chasing', 'Instalments are tracked in notebooks, so reminders come late, uneven and uncomfortable for staff and parents.'),
  ('Quiet drop-off after admission', 'Students who stop attending or paying are noticed late, after the fee is already lost.')],
 'supply': [
  ('Orders arriving in pieces', 'Retailers send orders by call, message and rep notes. Someone retypes them, and every retype is a chance to get a quantity wrong.'),
  ('Unclear order status', 'Retailers keep asking where their order is, and answering takes three calls inside your own team.'),
  ('Schemes applied inconsistently', 'Different people apply different schemes to the same retailer, and the margin you meant to protect leaks away quietly.'),
  ('Reps working in the dark', 'Owners cannot see which retailers were visited, which orders came in and which reps are idle until month-end.'),
  ('Dispatch slips', 'Orders wait for a truck because nobody has the full list in one place, and a late delivery becomes a lost reorder.'),
  ('Old outstanding balances', 'Dues older than anyone remembers sit with a few dealers while fresh credit keeps going out.')],
 'estate': [
  ('Enquiries from every direction', 'Portals, calls, walk-ins and referrals reach different phones. One buyer is called twice and another is never called.'),
  ('Everyone is a hot lead', 'With no stages, the team cannot tell a serious buyer from a browser, and the best prospects wait in the same queue.'),
  ('Double promises on a unit', 'Two agents promise the same unit to two buyers, and you lose the trust of both.'),
  ('Site visits that do not happen', 'Visits are fixed in chat and forgotten, so a keen buyer travels to find nobody ready.'),
  ('Silence after the visit', 'The visit goes well and then nobody follows up. Interest cools and another builder gets the call.'),
  ('Payment milestones tracked in notebooks', 'Booking amounts and milestone dues are chased from memory, so collections slow down whenever the team is busy.')],
 'care': [
  ('Phones that never stop', 'The front desk answers calls all day just to book and move appointments, while patients in the room wait.'),
  ('Gaps in the doctor schedule', 'Cancelled and unfilled slots go unnoticed, and doctor time is wasted.'),
  ('Patients who forget', 'Without a reminder, some patients simply forget, and the slot is lost for everyone.'),
  ('Missed visits that are never followed up', 'A patient who misses a visit disappears, because nobody is assigned to call.'),
  ('Repeat visits left to memory', 'Review and follow-up visits depend on someone remembering, so returning patients drift away.'),
  ('Billing status unclear at the desk', 'At the counter nobody can say quickly what is paid and what is pending, and the queue builds up.')],
 'cargo': [
  ('Buyer enquiries buried in inboxes', 'Overseas buyers write to several people, and the reply that wins the order slips down the inbox.'),
  ('Quotations that drift', 'Versions of the same quotation circulate, and the buyer holds the one you meant to change.'),
  ('Costing done in side sheets', 'Costs live in personal spreadsheets, so nobody can be sure a quote still protects the margin.'),
  ('Suppliers who go quiet', 'A delayed supplier is discovered days before the shipment, when no fix is left.'),
  ('Paperwork assembled at the last minute', 'Documents are chased the day before cut-off, and one missing paper can hold the whole container.'),
  ('Payments that nobody chases', 'Balances from overseas buyers sit unchased because follow-up depends on who remembers.')],
 'fleet': [
  ('Bookings taken over phone calls', 'Trip requests arrive as calls and are written on scraps, so details go missing before the vehicle moves.'),
  ('Guesswork about who is free', 'Dispatch guesses which vehicle and driver are available, and trucks run empty or double-booked.'),
  ('Status questions all day', 'Customers and owners keep asking where a delivery is, and the dispatch desk answers instead of dispatching.'),
  ('Delivery receipts that never come back', 'Proof of delivery stays in a driver\'s bag, so billing waits and disputes are hard to settle.'),
  ('Exceptions buried in chat threads', 'A delay or damage is reported in a group chat and lost, with nobody responsible for the fix.'),
  ('Freight bills and dues chased late', 'Bills go out late and dues are chased from memory, so cash arrives later than the work.')],
 'works': [
  ('Sales orders that reach the floor late', 'Orders are passed on by word of mouth, so production starts late and promised dates are already at risk.'),
  ('Material shortages found at the machine', 'Shortages surface when the job is already scheduled, and the line stands idle.'),
  ('Work in progress nobody can see', 'Owners keep asking supervisors where each order stands, because no single board shows it.'),
  ('Job work that disappears', 'Material sent to outside units is tracked in notebooks and comes back late or short.'),
  ('Quality results kept on paper', 'Inspection results sit in files, so repeated defects are noticed late.'),
  ('Dispatch without a clear signal', 'Finished goods wait because nobody tells dispatch an order is ready.')],
 'talent': [
  ('Client briefs that vanish', 'A client gives requirements by call and chat, and the real brief is lost between recruiters.'),
  ('Candidate lists nobody can search', 'Good candidates sit in old sheets and phones, so you source again people you already know.'),
  ('Interviews that clash or get forgotten', 'Interview slots are fixed in chat, and candidates or clients turn up to nobody.'),
  ('Offers that go cold', 'A selected candidate waits for the next step and accepts another offer.'),
  ('Replacement periods that lapse', 'Replacement periods are tracked from memory, so a free replacement is missed or a claim is lost.'),
  ('Invoices raised late', 'The placement is confirmed, but invoicing waits for someone to remember, and cash arrives late.')],
}
for k, v in PROB.items():
    assert len(P[k]['problems']) == len(v) == 6, k
    P[k]['problems'] = [list(x) for x in v]
    P[k]['lead'] = LEAD[k]
