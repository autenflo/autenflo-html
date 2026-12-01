"""Phase 9B: six original guides under /resources/<slug>/. All copy lives here; the template is guide_page() in build_site.py.
Inline link tokens (resolved by the template): {p:enroll} product, {i:education-training} industry, {s:admission-management} solution,
{g:guide-slug} guide. Body items: str = paragraph, ('ul', [...]) or ('ol', [...]) = list.
Rules: English, no statistics, no customer stories, nothing claimed live that is not. Guides explain method, not features."""

G = {}

G['choose-first-workflow-to-automate'] = {
 'title': 'How to Choose the First Workflow to Automate | autenflo',
 'desc': 'A practical guide to picking the first workflow to automate: five tests, a simple scoring method, poor first choices and how to run a small pilot.',
 'h1': 'How to choose the first workflow to automate',
 'answer': 'Pick a workflow that repeats often, follows rules your team already agrees on, involves few people and has a clear start and end. Score each candidate against those tests, start with the winner, and run it small before extending. A narrow first success teaches more than a broad first attempt.',
 'sections': [
  {'h': 'Five tests for a good first workflow', 'b': [
   'Run each candidate through the same five questions. A good first workflow answers yes to most of them.',
   ('ol', [
    'Does it repeat often? A task that happens daily or weekly gives you quick feedback and a visible saving. A task that happens twice a year gives you neither.',
    'Are the rules stable? If two experienced people would handle the same case the same way, the rules are clear enough to write down. If every case needs a judgement call, the rules are not ready.',
    'Are few people involved? Each extra team, approver or outside party adds a handover, and handovers are where work gets lost. Start where one team owns most of the steps.',
    'Is the cost of a mistake small and visible? Early on you will get some things wrong. Pick a workflow where a wrong reminder or a late status update is annoying, not damaging, and where you will notice quickly.',
    'Does it have a clear start and a clear end? You should be able to say what triggers the workflow and what counts as finished. Without that, you cannot tell whether the change helped.'])]},
  {'h': 'Score candidates side by side', 'b': [
   'List every repetitive task you can think of, then keep the six or seven that come up most often. Give each one a score from one to five on each of the five tests, using your own honest judgement. Add the scores. The result is not a precise measurement, and you should not treat it as one. Its job is to force a comparison and to surface disagreement.',
   'Ask two or three people who do the work to score independently, then compare. Differences are useful. If an owner scores a task as stable and the person doing it scores it as chaotic, you have learned something about the workflow before touching any software.',
   'Keep a note of the second and third place candidates. They become your roadmap. Teams that choose a first workflow well usually already know what they will do second, because the scoring exercise makes the order obvious.']},
  {'h': 'Workflows that usually make a poor first choice', 'b': [
   'Some processes look attractive and then resist every attempt to organise them. Treat these with caution as a first project.',
   ('ul', [
    'Anything that touches money movement or legal commitments, where an error has a real cost and approvals are strict.',
    'Processes that span many departments and have no single owner.',
    'Workflows that depend on judgement more than rules, such as negotiating a custom deal.',
    'Processes that are about to change for other reasons, such as a reorganisation or a new pricing structure.',
    'Anything that replaces a system of record, such as accounting or stock control. Purpose-built operations software works alongside those systems; it does not replace them.']),
   'None of these is off limits forever. They are simply better second or third projects, once the team has a working habit of using a shared system.']},
  {'h': 'Run the first workflow as a small pilot', 'b': [
   'Once you have chosen, write down what done looks like before you begin. For example, every new enquiry has an owner within a working day, or every order has a visible status. Choose one or two observable measures, record where you are today, and agree a review date a few weeks away.',
   'Keep the group small. One team, one owner, and one person who is allowed to say that something is not working. Let the team keep any parallel record, such as the old spreadsheet, for the pilot period so that nobody feels exposed. Retire it only when the new approach has held up for a full cycle of the work.',
   'At the review, ask three questions. What did the team stop doing? What new work did the system create? What did we get wrong in the rules? Fix the rules before expanding. A workflow with clean rules scales to more people easily, and one with unclear rules gets worse as it grows.']},
  {'h': 'Common mistakes to avoid', 'b': [
   ('ul', [
    'Choosing by seniority of the complaint instead of by suitability.',
    'Skipping the written definition of done, which makes success impossible to confirm.',
    'Adding exceptions during the pilot instead of recording them and deciding later.',
    'Treating the first workflow as a permanent design rather than a learning exercise.',
    'Expecting software to settle a disagreement about how the work should be done. It will only make the disagreement more visible.']),
   'If you want to see what a structured workflow looks like in software, the {p:enroll}, {p:supply} and {p:estate} demos are a place to start. For a wider view of limits, read {g:what-automation-can-and-cannot-do}.']},
 ],
 'faq': [
  ('How many workflows should I automate at once?', 'One. A single workflow gives you a clear before and after, and it keeps the team focused. Add the second only when the first has run for a full cycle of the work without constant correction.'),
  ('What if the most painful process fails the tests?', 'Keep it on the list, but do not start there. Ask whether a smaller piece of it, such as the first handover, passes the five tests. Often a narrow slice does, and it still relieves some of the pain.'),
  ('Do I need to map the whole process first?', 'No. You need to know the start, the end and the main steps in between. Detailed mapping can come later, once the pilot shows where the real exceptions are.'),
  ('How long should a pilot run?', 'Long enough to see a complete cycle of the work and at least one unusual case. For a daily workflow that may be a few weeks. For a monthly workflow it is longer, which is another reason to start with frequent ones.'),
  ('Should the first workflow involve customers?', 'It can, as long as the cost of a mistake is small. Reminders and status updates are usually safe starting points. Anything involving payments or commitments is better left until the team has more experience.')],
 'products': [('enroll', 'Admissions and fee follow-up are frequent, staged workflows.'), ('supply', 'Order status is a clear, repeated sequence.'), ('estate', 'Lead follow-up and visits have a short, defined path.')],
 'industries': [('education-training', 'Enquiry-to-enrolment is a common first workflow.'), ('wholesale-distribution', 'Retailer orders repeat daily.'), ('real-estate', 'Visits and follow-up repeat on every lead.')],
 'solutions': [('admission-management', 'A staged pipeline with one owner.'), ('retailer-order-management', 'Orders from intake to delivery status.'), ('site-visit-management', 'Scheduling, reminders and follow-up.')],
 'related': ['spreadsheets-vs-operations-software', 'what-automation-can-and-cannot-do'],
}

G['spreadsheets-vs-operations-software'] = {
 'title': 'Spreadsheets vs Operations Software: When to Move | autenflo',
 'desc': 'Spreadsheets are excellent until coordination grows. Learn where they work, where they strain and when purpose-built operations software is worth adopting.',
 'h1': 'Spreadsheets versus purpose-built operations software',
 'answer': 'Spreadsheets suit one person or a small team tracking a stable list. Purpose-built operations software suits shared work: several people updating the same records, with ownership, status, reminders and history. Switch when coordination, not calculation, becomes the main job of the file.',
 'sections': [
  {'h': 'What a spreadsheet does well', 'b': [
   ('ul', [
    'Calculation and analysis, where its formulas are hard to beat.',
    'One-off lists and quick experiments that nobody else needs to maintain.',
    'Tracking where the structure is simple and changes rarely.',
    'Sharing a snapshot with someone outside the team.',
    'Working while you are still working out what the process should be.']),
   'That last point deserves emphasis. A spreadsheet is a good place to discover a process. You can try a column, drop it and try another. Moving to structured software before you understand the process often locks in the wrong design.']},
  {'h': 'Where spreadsheets start to strain', 'b': [
   'Strain appears when a file stops being a record and becomes a coordination tool. These are the usual signs.',
   ('ol', [
    'Ownership is unclear. A row says what happened, but not who is responsible for the next step, and nothing prompts that person.',
    'Status means different things to different people. One person writes pending, another writes waiting, a third leaves the cell blank.',
    'Reminders live in people\'s heads. If someone is away, the follow-up silently does not happen.',
    'History is overwritten. When a cell changes, the previous value and the reason for the change are gone.',
    'Access is all or nothing. Everyone who can open the file can see and edit everything, including data they do not need.',
    'Copies multiply. Someone saves a local version to work offline, and now two files disagree.'])]},
  {'h': 'What purpose-built operations software adds', 'b': [
   'Purpose-built software is organised around a workflow rather than a grid. A record has an owner, a defined set of statuses and a trail of what changed. The system can prompt the right person when a step is due, and it can show a manager the state of the whole pipeline without anyone compiling a report.',
   'It also separates what different roles can see and do. A field team member may update their own records without being able to edit the whole list. That reduces accidental damage and makes it easier to handle sensitive information responsibly. For more on that topic, see {g:data-handling-basics-for-operations-software}.',
   'Finally, it keeps structure consistent. A status field offers a fixed list of choices, so reports mean the same thing every month. The cost is less flexibility: changing the structure takes a deliberate decision rather than a quick edit.']},
  {'h': 'A comparison you can use', 'b': [
   'Think about the dimension that matters most for the work in question. The table below summarises the typical difference.',
   ('table', ['Question', 'Spreadsheet', 'Purpose-built software'], [
    ['Who owns the next step?', 'Convention, if anyone wrote it down', 'A named owner on each record'],
    ['What does a status mean?', 'Whatever the person typed', 'A defined list shared by everyone'],
    ['Who is reminded?', 'Whoever remembers', 'The responsible person, prompted by the system'],
    ['Can I see past changes?', 'Rarely', 'A history of changes on the record'],
    ['Who can see what?', 'Usually everyone with the file', 'Access by role'],
    ['How easy is a quick change?', 'Very easy', 'Needs a decision and sometimes configuration']])]},
  {'h': 'When to switch, and when not to', 'b': [
   'Consider moving when two or more of the strain signs above appear in the same workflow and the workflow involves three or more people. Move one workflow at a time, starting with one that passes the tests in {g:choose-first-workflow-to-automate}. Keep the spreadsheet as a parallel record until the new approach has held for a full cycle.',
   'Do not switch if the real problem is that the team has not agreed how the work should be done. Software will make that disagreement visible but will not settle it. Also do not switch for a list that one person maintains and nobody else touches. The spreadsheet is fine.',
   'If you do move, plan the data. Clean the sheet first: merge duplicates, standardise statuses and remove columns nobody uses. Importing a messy file into structured software simply moves the mess. A short list of statuses and owners, agreed before the move, makes the new system easier to adopt.']},
  {'h': 'The honest limits of purpose-built software', 'b': [
   'Purpose-built operations software is not a replacement for a calculation tool, an accounting package or a stock control system. It coordinates the work around them. A distribution team will still need its accounting records, and an operations product should say clearly that it does not replace them.',
   'It also asks more of the team. Records need owners, statuses need discipline and someone has to maintain the configuration. If nobody has time for that, a well-kept spreadsheet will outperform a neglected system.',
   'To see what structured workflows look like, try the {p:supply} or {p:talent} interactive demos. Related industry views are available for {i:wholesale-distribution} and {i:recruitment-staffing}.']},
 ],
 'faq': [
  ('Can spreadsheets handle a team of ten?', 'They can, if the structure is simple and one person looks after it. Problems usually come from unclear ownership and status, not from the number of people, so check those first.'),
  ('Is purpose-built software always better?', 'No. For analysis, one-off lists and processes you are still discovering, a spreadsheet is often better. Software pays off when many people share and update the same records.'),
  ('What should I do with my existing spreadsheet?', 'Clean it before any move. Standardise statuses, merge duplicates and remove unused columns. Keep it read-only as a reference during the changeover.'),
  ('Will I lose flexibility?', 'Some, yes. Structured software asks you to decide the fields and statuses in advance. That is the trade for consistent reports and clear ownership.'),
  ('Does autenflo import spreadsheets today?', 'No.')],
 'products': [('supply', 'Order and dealer follow-up often starts in a spreadsheet.'), ('talent', 'Candidate and vacancy tracking is a common sheet.'), ('works', 'Production and job work registers are often kept in files.')],
 'industries': [('wholesale-distribution', 'Dealer lists and order sheets are typical.'), ('recruitment-staffing', 'Candidate trackers grow quickly.'), ('manufacturing', 'Work orders and job work are tracked by hand in many plants.')],
 'solutions': [('outstanding-payment-collection', 'Ageing lists are a classic sheet-to-system move.'), ('candidate-interview-management', 'Screening and interviews need clear ownership.'), ('job-work-tracking', 'Material out and back needs a trail of changes.')],
 'related': ['choose-first-workflow-to-automate', 'data-handling-basics-for-operations-software'],
}

G['whatsapp-business-app-vs-platform'] = {
 'title': 'WhatsApp Business App vs Platform: Which Fits? | autenflo',
 'desc': 'Compare the WhatsApp Business app with the WhatsApp Business Platform: who each suits, what changes with shared inboxes, templates and consent.',
 'h1': 'WhatsApp Business app versus the WhatsApp Business Platform',
 'answer': 'The WhatsApp Business app is a free app on a phone, suited to one person or a very small team answering customers by hand. The WhatsApp Business Platform connects a number to software, so many people can share conversations, use approved templates and link messages to records.',
 'sections': [
  {'h': 'What the Business app is good at', 'b': [
   'The app is designed for a person at a phone. It lets you set up a business profile, keep a simple catalogue, save quick replies for common questions, label conversations and set greeting and away messages. It costs nothing to start, there is almost nothing to configure and a new owner can be answering customers within an hour.',
   'For a business with a handful of daily conversations, that simplicity is a real advantage. The owner sees every message, replies in their own voice and needs no training. If your volume is low and one or two people handle all of it, the app may be all you need for a long time.']},
  {'h': 'Where the app starts to limit you', 'b': [
   'The limits appear when conversations become a team activity.',
   ('ul', [
    'Shared ownership is awkward. The app can be used on a small number of linked devices, but it has no real way to assign a conversation to a person or to see who is handling what.',
    'There is no record of the customer beyond the chat. Nothing connects a message to an order, a visit or an admission.',
    'Reminders and follow-ups depend on people remembering. Labels help, but nothing prompts the right person at the right time.',
    'Reporting is minimal. Managers cannot easily see response times or how many enquiries are waiting.',
    'Automation is limited to simple greeting, away and quick-reply features.'])]},
  {'h': 'What the Platform adds', 'b': [
   'With the Platform, your number is connected to software. That software might be a shared inbox, a workflow product or something you build. Conversations can be assigned to people, linked to records and handled by several team members at once. Messages can be sent from a workflow, for example a reminder triggered when a visit is booked.',
   'The Platform also changes how first contact works. Within a limited window after a customer messages you, you can usually reply freely. To start a conversation yourself, or to reply after that window closes, you generally use a message template that has been approved in advance. This keeps unsolicited messaging in check, but it means you need to plan wording and categories ahead of time.',
   'Access normally goes through Meta or an authorised provider, and the arrangement has its own onboarding, business verification and costs. Because the exact steps and pricing change, confirm them directly. This guide does not quote prices.']},
  {'h': 'Consent and quality', 'b': [
   'Whichever route you choose, you need the customer\'s permission to message them. Collect it clearly, record when and how it was given and honour opt-outs promptly. Platform accounts are also subject to quality signals: if many recipients block or report your messages, your sending ability can be restricted.',
   'This is the reason to design messages carefully. Send things that people expect and find useful, such as an appointment confirmation or an order status, and avoid bulk promotional blasts to people who never asked for them. Local rules about marketing and consent vary, so speak with your own adviser. Autenflo does not give legal advice.']},
  {'h': 'A short checklist for deciding', 'b': [
   'Answer these questions honestly. The more you answer yes to the first group, the longer the app is likely to serve you. The more you answer yes to the second, the more the Platform will help.',
   ('ul', [
    'Stay with the app if one or two people handle every conversation, volume is low, you do not need messages linked to records and you are happy with manual reminders.',
    'Consider the Platform if several people need to share conversations, you want messages triggered by events, you need to see response times, or messages must be tied to a customer record.']),
   'Also ask whether you have the ownership to run it. A connected number needs someone responsible for templates, consent records and monitoring. If you do not have that person yet, tidy your process first using {g:choose-first-workflow-to-automate}.']},
  
 ],
 'faq': [
  ('Can I use the same number on the app and the Platform?', 'Historically a number had to be used on one or the other. Options have changed over time, so check the current rules with WhatsApp or your provider before planning a move.'),
  ('Do I need to be a large company for the Platform?', 'No. Size matters less than how work is shared. A small team with several people answering one number and wanting messages linked to records may benefit.'),
  ('Do I always need templates?', 'Usually only when you start a conversation or reply after the free-reply window has closed. Within the window you can generally reply in your own words. Confirm current rules with your provider.'),
  ('Is automation allowed on the Business app?', 'Only the simple built-in features, such as greeting, away messages and quick replies. Triggered or workflow-based messages need the Platform.'),
  ('Does autenflo connect to WhatsApp?', 'No. Today the site only offers click-to-chat links, and the demos send nothing.')],
 'products': [('estate', 'Visit reminders and lead follow-up are message-heavy.'), ('enroll', 'Fee and admission follow-up relies on timely messages.'), ('care', 'Administrative reminders only, with no clinical content.')],
 'industries': [('real-estate', 'Property enquiries arrive on messaging first.'), ('education-training', 'Parents and students prefer quick replies.'), ('healthcare', 'Administrative reminders need extra care with privacy.')],
 'solutions': [('site-visit-management', 'Reminders before and after a visit.'), ('student-fee-follow-up', 'Fee reminders without awkward calls.'), ('clinic-appointment-management', 'Appointment reminders, administrative only.')],
 'related': ['data-handling-basics-for-operations-software', 'what-automation-can-and-cannot-do'],
}

G['data-handling-basics-for-operations-software'] = {
 'title': 'Data Handling Basics for Operations Software | autenflo',
 'desc': 'Core data handling practices for operations software: collect less, control access, know where data lives, set retention and question vendors.',
 'h1': 'Data handling basics for operations software',
 'answer': 'Good data handling starts with collecting only what a workflow needs. Then control who can see it, know where it is stored and who processes it, decide how long to keep it, and plan for export and deletion. Ask any vendor to explain each of these in writing before you start.',
 'sections': [
  {'h': 'Start by collecting less', 'b': [
   'Every field you collect is a field you have to protect, explain and eventually delete. Before adding a field to a form or a record, ask what decision or action depends on it. If nothing does, leave it out.',
   'This habit pays off in several ways. There is less to lose in an incident, less to correct when details change and less to explain to the people who gave it. It also keeps the software easier to use, since staff are not asked to fill in fields that nobody reads.',
   'Look especially hard at sensitive categories. Health details, identity numbers and payment card details need a strong reason and a careful setup. In many cases the better design is not to hold them at all. For example, payment card details are best left with a payment provider that is built to handle them.']},
  {'h': 'Control who can see and change what', 'b': [
   'Give each role the access it needs and no more. A person who updates visit outcomes does not need to see fee balances. A manager who reviews pipelines does not need to edit every record. Role-based access reduces both accidents and temptation.',
   ('ul', [
    'Give each person their own login. Shared accounts make it impossible to tell who did what.',
    'Review access when people change roles and remove it when they leave, on the same day if possible.',
    'Prefer a history of changes on records, so corrections can be traced.',
    'Be careful with exports. A downloaded file leaves every control the software provided.']),
   'Spreadsheets are weak on these points, which is one of the reasons teams outgrow them. See {g:spreadsheets-vs-operations-software}.']},
  {'h': 'Know where data lives and who handles it', 'b': [
   'You should be able to answer three plain questions about any system that holds your data. Where is it stored? Who, besides the vendor, can touch it, such as hosting companies or messaging providers? What happens to it if you stop using the service?',
   'Vendors often rely on other companies to deliver their service. That is normal, but you are entitled to know who those companies are in broad terms and what they do with the data. A vendor that cannot answer clearly is giving you information in itself.',
   'If you serve customers who care about where their data is kept, find out how the vendor handles location. Ask whether you can choose it, and ask for the answer in writing.']},
  {'h': 'Decide how long to keep data', 'b': [
   'Data you no longer need is a liability. Decide, for each kind of record, how long it serves a purpose and what happens after. A lead who never replied may need to be deleted after a few months. A completed order may need to be kept longer for your own records or because a rule requires it.',
   'Write the schedule down, even if it is half a page. Then check that the software can follow it: can you delete a record, can you anonymise one, and does deletion extend to backups and to anything sent to other systems? Ask a vendor how and when deleted data is actually removed.']},
  {'h': 'Messaging, consent and transparency', 'b': [
   'If your workflow sends messages, record that the person agreed to receive them, when and in what context. Make opting out simple and respect it quickly. Tell people in plain words what you do with their details, where to ask questions and how to have details corrected or removed.',
   'Messages themselves are data. A reminder that names a service can reveal something private if a family member sees the screen. For healthcare and similar settings, keep messages administrative and discreet. The {s:patient-follow-up} sample messages are written that way, and {p:care} is intended for administrative operations only, never clinical decisions.']},
  {'h': 'Export, backup and what happens if something goes wrong', 'b': [
   'Check three things before relying on any system. Can you export your own data in a usable form? Is data backed up, and have restores been tested? What will the vendor do and tell you if there is an incident?',
   'On your side, write a one-page plan: who decides, who contacts affected people and who talks to the vendor. You will be calmer if you have rehearsed it once.',
   ]},
 ],
 'faq': [
  ('What is the single most useful habit?', 'Collect less. Every field you avoid is one you never have to secure, explain or delete, and it keeps your records easier to work with.'),
  ('Should payment card details be stored in operations software?', 'Usually not. It is safer to leave card details with a payment provider built for them and keep only a status or reference in your records.'),
  ('How do I know if a vendor handles data responsibly?', 'Ask specific questions and expect specific written answers about storage location, who else processes the data, retention, deletion, export and incident handling.'),
  ('Is a spreadsheet less safe than software?', 'Often, because access is all or nothing and copies spread. A carefully controlled spreadsheet can be acceptable, but software with roles and change history gives more control.'),
  ('Can autenflo tell me which laws apply to me?', 'No. Autenflo does not give legal advice. Speak with a qualified adviser about the rules that apply to your business and your customers.')],
 'products': [('care', 'Administrative operations with patient privacy as a priority.'), ('enroll', 'Student and parent details need careful access.'), ('talent', 'Candidate records and consent need clear handling.')],
 'industries': [('healthcare', 'Personal details need the most careful handling.'), ('education-training', 'Records about students and guardians.'), ('recruitment-staffing', 'Candidate details and consent to share.')],
 'solutions': [('patient-follow-up', 'Discreet, administrative messages only.'), ('student-retention-engagement', 'Engagement records about students.'), ('candidate-interview-management', 'Candidate details moving between recruiters.')],
 'related': ['how-to-evaluate-operations-software', 'spreadsheets-vs-operations-software'],
}

G['how-to-evaluate-operations-software'] = {
 'title': 'How to Evaluate Operations Software Vendors | autenflo',
 'desc': 'A step-by-step way to evaluate operations software vendors: define the problem, test with your own scenario, ask the right questions and check the limits.',
 'h1': 'How to evaluate operations software vendors',
 'answer': 'Define the problem in one sentence, then judge each vendor by how well it handles one real scenario from your own work. Ask about roles, data, support and exit terms, check what is live rather than promised, and compare the effort of adopting each option, not only the price.',
 'sections': [
  {'h': 'Begin with the problem, not the product list', 'b': [
   'Software selection often starts with a search for the best tool, which quickly becomes a spreadsheet of feature checkboxes. Feature lists favour whichever vendor has the longest one. They tell you little about whether your team will use the thing every day.',
   'Start instead with a single sentence describing the problem. For example, new enquiries are not followed up within a day, or we cannot see which orders are waiting on a decision. If you cannot write that sentence, you are not ready to evaluate vendors yet. A useful companion is {g:choose-first-workflow-to-automate}, which helps you pick the right scope.',
   'Then write down who will use the software, how often and on what device. A tool for a field team using phones is judged differently from one for an office team on large screens.']},
  {'h': 'Build a short, honest scorecard', 'b': [
   'Keep the scorecard small. Six to eight criteria you genuinely care about are more useful than thirty. Weight them by importance before you see any demo, so a polished presentation does not rewrite your priorities.',
   ('table', ['Criterion', 'What to look for'], [
    ['Workflow fit', 'Can it follow your real steps and statuses without contortions?'],
    ['Ease of daily use', 'Can a new team member complete a task after a short walkthrough?'],
    ['Roles and access', 'Can different people see and change only what they should?'],
    ['Data handling', 'Clear answers on storage, processors, retention, export and deletion'],
    ['Fit with your tools', 'Does it work alongside the tools your team already uses?'],
    ['Support and change', 'Who helps when something breaks or when your process changes?'],
    ['Effort to adopt', 'Setup, data cleanup and training, not just the subscription']])]},
  {'h': 'Test with one scenario of your own', 'b': [
   'A demonstration of a vendor\'s favourite example proves little. Bring one scenario from your own operation, including an awkward case, and ask the vendor to show how it would be handled. A vendor that is good at your kind of work will be comfortable with this. One that is not will return to the standard tour.',
   'Pick an exception on purpose. What happens when an order is changed after confirmation, when a visit is rescheduled twice, or when a task is handed to a colleague halfway through? Exceptions are where daily frustration lives, and they reveal how flexible the structure really is.',
   'Where possible, let someone who will actually use the tool try it, not only the person who will sign the contract.']},
  {'h': 'Questions worth asking every vendor', 'b': [
   ('ul', [
    'What is live today, and what is planned? Ask for the planned items separately, with no promised dates treated as commitments.',
    'Where is our data stored, who else processes it and how is it removed when we leave?',
    'How do roles and permissions work, and can we see a history of changes on a record?',
    'What can we export, in what format and at what point in the contract?',
    'What does setup involve, who does the work and what do we need to prepare?',
    'How are changes to the product communicated and how often does the structure change?',
    'What does the software not do? A good vendor can answer this quickly.']),
   'The last question is the most telling. Operations software that claims to do everything usually does a few things adequately. Software that states its limits clearly lets you plan around them. See {g:data-handling-basics-for-operations-software} for more on the data questions.']},
  {'h': 'Check what exists, not what is promised', 'b': [
   'Product pages and sales conversations mix three different things: what is available now, what is in progress and what is only an idea. Keep a running note of which category each claim falls into. Be cautious about any feature you cannot see working, and treat dates for unreleased items as estimates.',
   'Be equally wary of surprising statistics and unnamed testimonials. A claim that a tool delivers a fixed percentage improvement in every business ignores how different businesses are. Prefer to see the workflow running, and to speak to a real user in a business similar to yours if the vendor offers it.',
   'Look for honest scope statements too. A distribution tool should say it does not replace accounting or stock control. A manufacturing tool should say whether it replaces planning systems. A logistics tool should be clear about whether it tracks vehicle location. Those boundaries are the sign of a vendor that understands the work.']},
  {'h': 'Count the effort, not only the price', 'b': [
   'The subscription is often the smaller cost. Add the time to clean existing data, configure statuses and roles, train people and run the old and new approaches in parallel. Ask each vendor to describe a typical first month and who does what.',
   'Include the cost of leaving. If you had to move away in two years, how would you get your data out and in what shape? A vendor with a clear answer is usually confident in its product.',
   'A short paid or free pilot with defined success measures is a better test than a long procurement exercise. Agree the measures in advance, such as every order having a visible status, and review them at the end.']},
  
 ],
 'faq': [
  ('How many vendors should I compare?', 'Three is usually enough. More than that produces comparison fatigue, and the differences blur. Choose three that look relevant to your workflow and test each with the same scenario.'),
  ('Should I involve my team?', 'Yes, especially the people who will use the software daily. Their reactions to a trial are the best predictor of whether the tool will be used.'),
  ('Is the cheapest option a good starting point?', 'Not automatically. Compare the effort to adopt and the cost of leaving as well as the subscription. A cheap tool that nobody uses is expensive.'),
  ('What is the biggest red flag?', 'A vendor that cannot say what its product does not do, or that blurs live features with planned ones. Clear limits are a sign of honesty.'),
  ('Can autenflo show my scenario?', 'Yes. Book a demo, describe a real scenario from your work and we will walk through it with you. Nothing you describe is stored in the demo.')],
 'products': [('supply', 'Does not replace accounting or inventory systems.'), ('works', 'Does not replace ERP or MRP.'), ('fleet', 'Makes no claims about vehicle tracking.')],
 'industries': [('wholesale-distribution', 'Orders, dealer visits and collections.'), ('manufacturing', 'Production orders and job work.'), ('logistics-transportation', 'Dispatch and delivery confirmation.')],
 'solutions': [('distributor-sales-management', 'Rep activity and dealer visit coordination.'), ('production-workflow-management', 'Planning and work in progress.'), ('vehicle-dispatch-management', 'Allocation of vehicles and drivers.')],
 'related': ['choose-first-workflow-to-automate', 'whatsapp-business-app-vs-platform'],
}

G['what-automation-can-and-cannot-do'] = {
 'title': 'What Automation Can and Cannot Do in Operations | autenflo',
 'desc': 'A clear explainer on business automation: tasks it handles well, what still needs people, how it fails and how to keep control of automated workflows.',
 'h1': 'What automation can and cannot do',
 'answer': 'Automation is good at repeating clear rules without forgetting: routing, reminders, status changes and data copying. It cannot fix an unclear process, supply judgement, create missing information or guarantee compliance. Treat it as a way to remove repetitive work, with people still owning decisions and exceptions.',
 'sections': [
  {'h': 'What we mean by automation', 'b': [
   'In operations software, automation means the system carries out a step on its own when a defined condition is met. A new enquiry is assigned to a team member. A reminder goes out two days before a visit. A record moves to the next status when a task is marked complete. The rules are written by people, and the software applies them consistently.',
   'Some tools also use artificial intelligence to help draft text or summarise information. That can be useful, but it is a different capability from rule-based automation, and the two should be judged separately. This explainer is mostly about the rule-based kind, with a note on assisted drafting below.']},
  {'h': 'What automation does well', 'b': [
   ('ul', [
    'Routing: sending each new item to the right owner based on clear criteria.',
    'Reminders: prompting people and customers at the right moment, every time.',
    'Status updates: moving records forward when conditions are met, so a pipeline stays accurate.',
    'Copying and checking: carrying information between steps and flagging missing fields.',
    'Consistency: applying the same rule on a busy Friday afternoon as on a quiet Monday morning.',
    'Visibility: producing an up-to-date view of what is waiting, without a manual report.']),
   'Notice what these have in common. Each depends on a rule that people already agree on. Automation takes a good process and makes it dependable. If you are choosing where to begin, {g:choose-first-workflow-to-automate} explains how to find the steps that qualify.']},
  {'h': 'What automation cannot do', 'b': [
   'It cannot fix a process nobody understands. If two people handle the same situation differently, software will either force one version or ask a person each time. In both cases the underlying disagreement remains.',
   'It cannot supply judgement. Deciding whether to extend a deadline for a valued client, whether a candidate suits a role or whether an order should be prioritised depends on context that rules cannot capture well.',
   'It cannot create information that is missing. A reminder is only as good as the contact detail behind it, and a report is only as good as the status people entered.',
   'It cannot guarantee compliance. Software can help you coordinate a checklist, but whether a document is correct or a step satisfies a regulation is a matter for qualified people. For example, {s:export-document-coordination} is a coordination aid and does not tell you which documents a shipment needs.',
   'And it cannot replace relationships. A well-timed automated reminder is helpful. A sensitive conversation with a customer or a candidate deserves a human.']},
  {'h': 'How automation fails in practice', 'b': [
   'Understanding the typical failures helps you design against them.',
   ('ol', [
    'Silent failure. A rule stops firing because a field changed or a connection broke, and nobody notices until a customer complains.',
    'Fast spread of errors. If the source data is wrong, automation copies the error everywhere quickly.',
    'Over-messaging. Reminders that were sensible individually add up to noise, and recipients start ignoring or blocking them.',
    'Rigid handling of exceptions. A rule written for the usual case mishandles the unusual one.',
    'Forgotten rules. Months later, nobody remembers why a rule exists, so nobody dares to change it.'])]},
  {'h': 'Keeping control of automated work', 'b': [
   'A few habits keep automation safe and useful.',
   ('ul', [
    'Keep a person in the loop for anything that commits money, changes a customer\'s situation or involves sensitive information.',
    'Write each rule down in plain language, with an owner and a reason.',
    'Make it easy to see what the system did and when, through a visible history.',
    'Provide a way to pause a rule quickly.',
    'Review rules periodically, especially after the process or the team changes.',
    'Start with internal reminders before customer-facing messages.']),
   'If messages go to customers, consent and tone matter as much as timing. See {g:whatsapp-business-app-vs-platform} and {g:data-handling-basics-for-operations-software}.']},
  {'h': 'A note on AI-assisted drafting', 'b': [
   'Some products offer drafting help, such as suggesting a reply or summarising a long thread. Treat the output as a first draft written by a quick but fallible assistant. It can be wrong, overconfident or off in tone, so a person should review anything that matters before it is sent or relied on.',
   'Sensitive details need particular care. Think about what information is passed to any assistant and whether you are permitted to share it. When in doubt, leave it out.']},
  
 ],
 'faq': [
  ('Is automation the same as artificial intelligence?', 'No. Automation applies rules that people define. Artificial intelligence can help with tasks like drafting text, but it is a separate capability with its own risks, and its output should be reviewed.'),
  ('Will automation replace my staff?', 'Day-to-day business automation mostly removes repetitive chasing and copying. Judgement, relationships and exceptions still need people, and those usually become a larger share of their time.'),
  ('What should I never automate?', 'Be cautious with anything that commits money, makes a legal or compliance judgement, or delivers sensitive news. Keep a person involved in those steps.'),
  ('How do I know an automated rule is working?', 'Look at its history regularly, check a sample of outcomes by hand and give people a simple way to report something odd. Silent failures are the common risk.'),
  ('Does autenflo promise savings?', 'No. The demos show how workflows are structured. We do not promise time or cost savings, and we do not publish statistics we cannot support.')],
 'products': [('cargo', 'A coordination aid, with no automatic compliance.'), ('talent', 'Not an HR or payroll system.'), ('care', 'Administrative operations only.')],
 'industries': [('export-trade', 'Checklists and handovers between parties.'), ('recruitment-staffing', 'Candidates, offers and joining.'), ('healthcare', 'Administrative follow-up with privacy in mind.')],
 'solutions': [('export-document-coordination', 'Shows where a checklist helps and where it stops.'), ('placement-management', 'Offer-to-joining stages and a replacement window.'), ('patient-follow-up', 'Reminders that stay administrative.')],
 'related': ['choose-first-workflow-to-automate', 'how-to-evaluate-operations-software'],
}

CTA = {
 'choose-first-workflow-to-automate': ('Bring your shortlist to a demo.', 'Tell us the workflows you scored highest and we will show how a staged version looks in a demo with invented data.'),
 'spreadsheets-vs-operations-software': ('Show us the spreadsheet you rely on.', 'Describe the sheet your team shares today and we will walk through how the same work looks as owned, staged records.'),
 'whatsapp-business-app-vs-platform': ('Planning your messaging flow?', 'Book a demo to see where reminders and replies sit inside a workflow, before you settle on a messaging route.'),
 'data-handling-basics-for-operations-software': ('Have questions about your data?', 'Book a demo and raise your data questions. We will answer what the demos show and say what would be agreed in writing.'),
 'how-to-evaluate-operations-software': ('Put us through your scorecard.', 'Book a demo, bring your criteria and test one awkward situation from your own operation against it.'),
 'what-automation-can-and-cannot-do': ('Want to see the limits for yourself?', 'Book a demo and ask about the exceptions in your process. We will show where a rule helps and where a person decides.'),
}
for _k, _v in CTA.items(): G[_k]['cta'] = _v

REF = {
 'choose-first-workflow-to-automate': 'the guide to choosing a first workflow',
 'spreadsheets-vs-operations-software': 'the comparison of spreadsheets and operations software',
 'whatsapp-business-app-vs-platform': 'the guide to the WhatsApp app and the Platform',
 'data-handling-basics-for-operations-software': 'the data handling basics guide',
 'how-to-evaluate-operations-software': 'the guide to evaluating vendors',
 'what-automation-can-and-cannot-do': 'the explainer on what automation can and cannot do',
}
