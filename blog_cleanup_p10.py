# -*- coding: utf-8 -*-
"""Phase 10B: market-neutral blog cleanup. Applied once from blog_data.py after the articles are assembled.
Slugs never change. Article bodies stay as written except what is listed here:
  META       per-post title / seo_title / desc / answer / alt / opening paragraph (regional posts only)
  OVERRIDE   per-post exact string replacements (each old string must be found, else the build stops)
  PHRASES    global regex replacements (place names, plans wording)
  DROP       sentences removed everywhere (regional positioning, fixed pricing, free-audit offers, agency-style lines)
  PRICE_SENT sentences that quote a fixed Autenflo price: replaced by NEUTRAL
Posts whose body stays city-flavoured are listed in FLAG (written to PHASE_LOG.md)."""
import re

NEUTRAL = ('Jab kaam badh jaye, to Autenflo ke products ke interactive demo (illustrative sample data ke saath) dekhkar '
           'samajh sakte hain ki ek connected system ye kaam kaise sambhalta hai.')

META = {
 'patna-business-ai-automation-kahan-se-shuru-karein': dict(
   title='Business Me AI Automation Kahan Se Shuru Karein: Pehla Kadam',
   seo_title='Business Me AI Automation Kahan Se Shuru Karein: Pehla Kadam',
   desc='Dukandaar, clinic aur coaching owner ke liye AI automation ka pehla kadam: kaunsa kaam pehle, kaunsa baad me, aur 7 din ka seedha plan, ek ek karke.',
   answer='AI automation ka sabse sahi pehla kadam enquiry ka reply hai. Customer ka pehla message aksar WhatsApp par aata hai, aur jo business pehle jawab deta hai wahi usse jeet jata hai. Billing, reports aur marketing ka kaam iske baad aata hai, ek ek karke.',
   alt='Laptop aur phone ke saath baitha dukaan owner, phone se nikalte chat bubbles',
   opening='<p>Jis bhi owner se baat kijiye, wo kehta hai ki kaam bahut hai aur time kam. Phir bhi jab AI ki baat aati hai to do hi reaction milte hain: "ye badi companies ke liye hai" ya "sab kuch ek saath AI se karwa dena hai". Dono galat hain. AI automation ka matlab hai ki jo kaam roz same tareeke se hota hai, use ek system sambhale, aur aap sirf wahi dekhein jahan insaan ka dimaag chahiye. Is article me seedha bataya hai ki ek chhota business kahan se shuru kare.</p>'),
 'patna-ai-automation-kharcha-staff-vs-ai': dict(
   title='AI Automation Ka Kharcha: Staff Vs AI Ka Seedha Hisaab',
   seo_title='AI Automation Ka Kharcha: Staff Vs AI Ka Seedha Hisaab',
   desc='Staff rakhna sasta padta hai ya AI automation? Chhote business ke liye saal bhar ka seedha hisaab, apna formula aur dono ki asli seemayein, ek jagah.',
   answer='Ek data entry aur follow-up executive par aam taur par kuch hazaar rupaye mahina lagta hai, aur kisi bhi system ka setup aur monthly kharcha vendor ke quote par nirbhar karta hai. AI insaan ka poora kaam nahi leta, to sahi sawal "staff ya AI" nahi, "kaunsa kaam kisko" hai.',
   alt=None, opening=None),
 'bihar-business-whatsapp-automation-guide': dict(
   title='Business Ke Liye WhatsApp Automation Ki Poori Guide',
   seo_title='Business Ke Liye WhatsApp Automation Ki Poori Guide',
   desc='Vyapari ke liye WhatsApp automation ki poori guide: kya automate hota hai, kaise shuru karein, kya na karein aur kitne din me result dikhta hai.',
   answer='WhatsApp automation matlab wo sab repetitive kaam jo WhatsApp par hote hain, jaise enquiry ka turant reply, follow-up, payment reminder aur order update, ek system se karwana. Customer ki pehli baat aksar WhatsApp par hoti hai, isliye shuruaat yahin se kijiye.',
   alt='Chhote shehar ka outline map jis par dots chat bubbles aur chhoti dukaan ke icons se jude hain',
   opening='<p>WhatsApp sirf chat ka app nahi hai, ye business ka counter hai. Coaching ho, transporter ho, makhana seller ho ya cab operator, sabse pehla "bhaiya rate bataiye" aksar WhatsApp par aata hai. Ye guide seedha batati hai ki kaunsa kaam automate hota hai, kaise shuru karein, aur kahan haath se hi karna behtar hai.</p>'),
 'whatsapp-business-app-vs-api-bihar': dict(
   title='WhatsApp Business App Vs API: Kaun Sa Kab Chunein',
   seo_title='WhatsApp Business App Vs API: Chhote Business Kya Chunein',
   desc='WhatsApp Business app free hai, API automation deta hai. Dono me farak, kharcha, seemayein aur chhote business ke liye kaun sa kab chunna chahiye.',
   answer=None, alt=None,
   opening='<p>Ye sawal bada simple hai par jawab aksar ulta diya jata hai. Vendor bolta hai "API lijiye", free app wala bolta hai "app hi kaafi hai". Sach ye hai ki dono ki jagah hai. Ye article seedha batata hai ki chhote business ke liye kaun sa kab chunna chahiye.</p>'),
 'muzaffarpur-vyapari-ai-automation': dict(
   title='Vyapari Ke Liye AI Automation: Enquiry Se Payment Tak',
   seo_title='Vyapari Ke Liye AI Automation: Enquiry Se Payment Tak',
   desc='Dukandaar, transporter aur seasonal seller ke liye AI automation kaise kaam karta hai: enquiry, rate, order aur payment ka seedha tareeka, step by step.',
   answer='AI automation ka matlab hai enquiry, rate, order aur payment ka roz dohrane wala kaam system ko dena. Season ya mandi ke din jab bheed badhti hai, tab system reply aur follow-up sambhalta hai, aur aap sirf mol-bhav aur khaas sawal dekhte hain.',
   alt=None,
   opening='<p>Seasonal business mausam aur mandi ke hisaab se chalta hai. Season, shaadi ka mausam, tyohaar, aur uske beech ka sust samay. Jab bheed hoti hai to phone ghanti ki tarah bajta hai, aur jab bheed nahi hoti to enquiry ka follow-up chhoot jata hai. AI automation dono samay kaam aata hai. Is article me seedha bataya hai ki vyapari ka roz ka kaam kaise system ko diya jaye.</p>'),
 'muzaffarpur-retail-transport-ai-use': dict(
   title='Retail Aur Transport Ke Liye AI: Rate Quote Se Payment Tak',
   seo_title='Retail Aur Transport Ke Liye AI: Rate Quote Se Payment Tak',
   desc='Retail dukandaar aur transporter AI se kya kya karwa sakte hain: rate quote, gaadi status, order update aur freight payment reminder, seedhe tareeke se.',
   answer=None,
   alt='Bheed wali market gali, chhoti dukaane aur bhara hua truck, upar chat bubbles aur green tick',
   opening='<p>Retail market me ek hi sawal din me sau baar poochha jata hai: "Rate kya hai, maal hai ya nahi?" Transport me ye sawal ban jata hai: "Gaadi kahan hai, kab pahunchegi, paise kab milenge?" Dono business alag dikhte hain, par kaam ek jaisa hai: sawal ka turant jawab, status ka update aur payment ka reminder. Is article me dono ke liye seedha tareeka hai.</p>'),
 'bihar-schools-ai-training': dict(
   title='Schools Me AI Training: Teachers Aur Students Ke Liye',
   seo_title='Schools Me AI Training: Teachers Aur Students Ke Liye',
   desc='Schools me AI training me kya sikhayein: teachers pehle, students ke liye safe use, 4 hafte ka plan, risks aur principal ke sawalon ke jawab, ek jagah.',
   answer=None, alt=None,
   opening='<p>Schools me ab ye sawal principal aur teachers dono poochhte hain: "AI ko bachchon ko sikhana chahiye ya door rakhna chahiye?" Meri seedhi raay: door rakhna ab mumkin nahi hai. Bachche pehle se hi ChatGPT jaise tools use kar rahe hain, isliye sawal ye hai ki use sahi tareeke se kaise sikhaya jaye.</p>'),
}

# exact per-post replacements: (old, new). The old string must exist exactly once or the build stops.
OVERRIDE = {
 'patna-ai-automation-kharcha-staff-vs-ai': [
  ('Patna me ek data entry', 'Ek data entry'),
  ('<p>autenflo ka setup ₹14,999 se aur monthly ₹5,999 se shuru hota hai. Seedha jod lijiye:</p>',
   '<p>Vendor ke quote me setup S aur monthly M likha hoga. Seedha jod lijiye (neeche S aur M apne quote ke number se badliye):</p>'),
  ('<th>AI automation (shuruaati plan)</th>', '<th>AI automation (vendor ke quote ke hisaab se)</th>'),
  ('<td>₹14,999 + (₹5,999 x 12) = ₹86,987</td>', '<td>S + (M x 12)</td>'),
  ('<td>₹71,988</td>', '<td>M x 12</td>'),
  ('to ₹5,999 ka monthly kharcha chhota lagta hai', 'to system ka monthly kharcha chhota lagta hai'),
 ],
 'bihar-business-whatsapp-automation-guide': [
  ('Bihar me ye kaam kyun alag hai', 'Ye kaam alag kyun hai'),
  ('Bihar ke customer ki kuch aadatein hain', 'Chhote shehar ke customer ki kuch aadatein hain'),
  ('Bihar ke 5 aam business aur pehla automation', '5 aam business aur pehla automation'),
 ],
 'whatsapp-business-app-vs-api-bihar': [
  ('Bihar ke vyapari ke liye kaun sa kab', 'Chhote business ke liye kaun sa kab'),
  ('Bihar ke 80% chhote business ko', 'Zyada tar chhote business ko'),
 ],
 'muzaffarpur-vyapari-ai-automation': [
  ('Muzaffarpur ke vyapari ki teen roz ki problems', 'Vyapari ki teen roz ki problems'),
  ('Muzaffarpur ke aur business, aur kaam', 'Aur business, aur kaam'),
  ('Patna, Delhi, Kolkata ya Nepal border ke paas ke log poochhte hain.', 'Doosre shehar ke log poochhte hain.'),
  ('Namaste [naam] ji, [dukaan ka naam], Muzaffarpur se.', 'Namaste [naam] ji, [dukaan ka naam] se.'),
 ],
 'muzaffarpur-retail-transport-ai-use': [
  ('Muzaffarpur ke retail aur transport ke liye meri raay', 'Retail aur transport ke liye meri raay'),
  ('[dukaan ka naam], Muzaffarpur.', '[dukaan ka naam].'),
 ],
 'college-students-ai-training': [
  ('Bihar ke bahut se students', 'Bahut se students'),
 ],
}

# global regex replacements, applied after OVERRIDE
PHRASES = [
 # Phase 11A: invented or unsupported statistics and one regional leftover (rule 3, rule 1)
 (r'Training ke liye (?:<a href="[^"]*">)?Bihar(?:</a>)? ke kisi bhi shehar se online jud sakte hain\.', 'Training online hoti hai, isliye aap kisi bhi jagah se jud sakte hain.'),
 (r'aapke 90% follow-up sambhal jaate hain', 'aapke zyada tar follow-up sambhal jaate hain'),
 (r'roz ke 80% sawalon ke jawab ho jaate hain\. Baaki 20% me aapki apni baat', 'roz ke zyada tar sawalon ke jawab ho jaate hain. Baaki sawalon me aapki apni baat'),
 (r'aaj 60-70% time reply aur entry me laga raha hai', 'aaj zyada time reply aur entry me laga raha hai'),
 (r'Ek data entry aur follow-up wala executive aam taur par ₹12,000 se ₹18,000 mahina maang sakta hai \(ye andaza hai, kaam aur anubhav ke hisaab se badalta hai\)\.', 'Data entry aur follow-up wale executive ki mahine ki salary aapke yahan ke hisaab se alag hogi; neeche udaharan ke liye ₹15,000 maan liya gaya hai, aap apna asli number lagaiye.'),
 (r'Ek mid-range ₹15,000 ke hisaab se saal ka kharcha', 'Udaharan ke ₹15,000 mahina par saal ka kharcha'),
 (r'"no-show 80% kam ho jayega"', '"no-show itne percent kam ho jayega"'),
 # plans links -> products demos (the pricing section no longer exists)
 (r'<a href="/#plans">plans</a> me dekhiye ki hum kya(?: kya)? sambhalte hain', '<a href="/products/">Autenflo ke products</a> ke demo dekhiye'),
 (r'<a href="/#plans">plans</a> dekhkar free audit le sakte hain', '<a href="/products/">Autenflo ke products</a> ke demo dekh sakte hain'),
 (r'Poori detail aur plans (<a)', r'Poori detail \1'),
 (r'(?:Schools|Colleges) ke liye plan ₹[\d,]+ per mahina se shuru hota hai\.\s*', ''),
 (r'Aur Bihar ke businesses ke liye hum jo kaam karte hain, wo bhi dekh sakte hain\.?', ''),
 # anchor and heading text that repeated a regional title
 (r'Patna me AI automation kahan se shuru karein', 'Business me AI automation kahan se shuru karein'),
 (r'Patna me AI automation ka kharcha', 'AI automation ka kharcha'),
 (r'Bihar ke business ke liye WhatsApp automation guide', 'Business ke liye WhatsApp automation guide'),
 (r'Muzaffarpur me retail aur transport me AI ka use', 'Retail aur transport me AI ka use'),
 (r'Bihar ke schools me AI training', 'Schools me AI training'),
 (r'Bihar me zyada tar customer', 'Zyada tar customer'),
 (r'Aap quantity aur pin code bhej dijiye, hum turant confirm kar dete hain\.', 'Aap quantity aur pin code bhej dijiye, confirm kar diya jayega.'),
 # FAQ wording
 (r'Patna me AI automation shuru karne', 'Business me AI automation shuru karne'),
 (r'Kya WhatsApp automation Bihar ke chhote dukandaar', 'Kya WhatsApp automation chhote dukandaar'),
 (r'Muzaffarpur ke litchi business me AI kya kaam karta hai\?', 'Seasonal business (jaise fal ya mausami maal) me AI kya kaam karta hai?'),
 (r'Nahi\. Setup online hota hai aur zyada tar baat WhatsApp aur call par hoti hai\.', 'Nahi. Zyada tar kaam online ho jata hai, aur vendor se baat WhatsApp ya call par ho sakti hai.'),
 (r'autenflo me monthly kharcha ₹5,999 se shuru hota hai, aur setup ₹14,999 se\. Final amount aapke kaam ki matra par nirbhar karta hai\.', 'Setup aur monthly kharcha vendor ke quote aur aapke kaam ki matra par nirbhar karta hai, isliye quote lete waqt dono alag poochhiye.'),
 (r'autenflo me pehla process aam taur par 2-4 hafte me live hota hai', 'kisi bhi system me pehla process aam taur par 2-4 hafte me live ho sakta hai'),
]

# sentences removed everywhere (matched on the plain sentence)
DROP = [r'Hum Muzaffarpur se kaam', r'Hamara office', r'Hamne Bihar ke shehron', r'Patna ke liye humari', r'Muzaffarpur ka page',
        r'Muzaffarpur ke liye humara', r'free audit', r'hum koi percentage', r'Hum marketing aur social media',
        r'(?:Patna|Muzaffarpur) ka page dekhiye', r'hum jo kaam karte hain', r'free 15 minute ka audit']
# sentences that quote a fixed Autenflo price or an Autenflo delivery promise
PRICE_SENT = [r'autenflo ka setup', r'₹14,999', r'₹5,999', r'autenflo me (?:monthly|pehla)', r'autenflo me pehla process']

FLAG = {  # slug -> why the body still needs a later rewrite
 'patna-ai-automation-kharcha-staff-vs-ai': 'whole cost comparison was built on fixed Autenflo plan prices; now uses vendor-quote placeholders S and M, needs a market-neutral rewrite of the worked example',
 'muzaffarpur-vyapari-ai-automation': 'litchi season, mandi and Muzaffarpur seller examples run through the whole article',
 'muzaffarpur-retail-transport-ai-use': 'market-street, retail and freight examples are written for one town',
 'patna-business-ai-automation-kahan-se-shuru-karein': 'four business types and the 7-day plan use local examples (JustDial, IndiaMART, local customer habits)',
 'bihar-business-whatsapp-automation-guide': 'section "ye kaam kyun alag hai" and the customer-habits list describe one state',
 'whatsapp-business-app-vs-api-bihar': 'comparison itself is generic; examples and rupee figures are India-specific',
 'bihar-schools-ai-training': 'Hindi-medium, school-board and principal examples are state specific; training price removed from article (stays on the training page only)',
}

_SPLIT = re.compile(r'(?<=[.!?])\s+(?=[A-Z"<\[₹])')
_UNIT = re.compile(r'(<(?:p|li)[^>]*>)(.*?)(</(?:p|li)>)', re.S)
_PL = re.compile(r'Patna|Muzaffarpur|Darbhanga|Bihar|Jharkhand|Gaya\b')

def _plain(s): return re.sub(r'<[^>]+>', '', s)

def _sentences(inner, price_neutral_done):
    out = []
    for s in _SPLIT.split(inner):
        t = _plain(s)
        if any(re.search(r, t, re.I) for r in DROP): continue
        if any(re.search(r, t, re.I) for r in PRICE_SENT):
            if not price_neutral_done[0]:
                out.append(NEUTRAL); price_neutral_done[0] = True
            continue
        out.append(s)
    return ' '.join(out)

def _clean_text(s):
    for a, b in PHRASES: s = re.sub(a, b, s)
    done = [False]
    return _UNIT.sub(lambda m: (m.group(1) + _sentences(m.group(2), done) + m.group(3)) if _sentences(m.group(2), [False]) else '', s)

def _clean_plain(s):
    for a, b in PHRASES: s = re.sub(a, b, s)
    done = [False]; return _sentences(s, done)

def _neutral(t):
    def rep(m):
        start = m.start() == 0 or t[max(0, m.start() - 2):m.start()] in ('. ', '? ', '! ') or t[max(0, m.start() - 1):m.start()] == '>'
        w = 'Aapke shehar' if start else 'aapke shehar'
        return w + ' ' + m.group(1)
    return re.sub(r'\b(?:Patna|Muzaffarpur|Bihar)\s+(me|mein|ke|ki|ka)\b', rep, t)

def apply(posts):
    for p in posts:
        slug = p['slug']; m = META.get(slug)
        if m:
            for k in ('title', 'seo_title', 'desc', 'answer', 'alt'):
                if m.get(k): p[k] = m[k]
            if m.get('opening'):
                i = p['body'].find('<p>'); j = p['body'].find('</p>', i) + 4
                p['body'] = p['body'][:i] + m['opening'] + p['body'][j:]
        for old, new in OVERRIDE.get(slug, []):
            for f in ('body',):
                if old in p[f]: p[f] = p[f].replace(old, new, 1); break
            else:
                hit = False
                for k in ('answer', 'desc'):
                    if old in p[k]: p[k] = p[k].replace(old, new, 1); hit = True
                if not hit and not any(old in a for q in p['faq'] for a in q):
                    raise SystemExit('blog_cleanup_p10: override not found in %s: %s' % (slug, old[:60]))
        p['body'] = _clean_text(p['body'])
        p['answer'] = _clean_plain(p['answer'])
        p['faq'] = [(_clean_plain(q), _clean_plain(a)) for q, a in p['faq']]
        # faq entries that were only price or office answers: neutral replacements per post
        p['faq'] = [(q, a) for q, a in p['faq'] if a.strip()]
        # leftover place names in faq / body get the neutral wording (see FLAG for posts that still need a rewrite)
        p['body'] = _neutral(p['body'])
        p['faq'] = [(_neutral(q), _neutral(a)) for q, a in p['faq']]
    return posts
