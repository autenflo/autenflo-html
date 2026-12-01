"""Phase 11C-1 smoke test: overflow + console errors, forms with no endpoint, demo click-through."""
import subprocess, time, sys, socket
from playwright.sync_api import sync_playwright

s = socket.socket(); s.bind(('127.0.0.1', 0)); PORT = s.getsockname()[1]; s.close()
srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT), '--bind', '127.0.0.1', '--directory', 'autenflo-site'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
B = f'http://127.0.0.1:{PORT}'
PAGES = ['/', '/products/enroll/', '/industries/healthcare/', '/solutions/admission-management/', '/integrations/whatsapp/',
         '/resources/choose-first-workflow-to-automate/', '/contact/', '/ai-training-for-schools-and-colleges/',
         '/blog/clinic-no-show-kam-karne-ke-tareeke/']
problems = []
def add(test, page, w, msg): problems.append((test, page, w, str(msg)[:110]))

def watch(page, test, pg, w):
    # external hosts (fonts, gtag) are unreachable in the sandbox: abort them quietly and ignore their failures
    page.route(lambda u: not u.startswith(B), lambda r: r.abort())
    page.on('console', lambda m: m.type == 'error' and 'ERR_FAILED' not in m.text and 'ERR_NAME_NOT_RESOLVED' not in m.text and add(test, pg, w, 'console: ' + m.text))
    page.on('pageerror', lambda e: add(test, pg, w, 'pageerror: ' + str(e)))
    page.on('requestfailed', lambda r: r.url.startswith(B) and add(test, pg, w, 'requestfailed: ' + r.url.replace(B, '')))

OVER = """() => { const de = document.documentElement, W = de.clientWidth, bad = [];
  if (de.scrollWidth > W + 1) { for (const e of document.querySelectorAll('body *')) { const r = e.getBoundingClientRect();
    if (r.width && r.right > W + 1 && getComputedStyle(e).position !== 'fixed') { bad.push(e.tagName.toLowerCase() + '.' + (e.className||'').toString().split(' ')[0]); if (bad.length > 2) break; } }
    return 'scrollWidth ' + de.scrollWidth + ' > ' + W + ' ' + bad.join(',') } return '' }"""

def run():
    with sync_playwright() as p:
        br = p.chromium.launch()
        # 1. overflow + console
        for w in (360, 1280):
            for pg in PAGES:
                ctx = br.new_context(viewport={'width': w, 'height': 800}); page = ctx.new_page()
                watch(page, 'overflow/console', pg, w)
                try:
                    page.goto(B + pg, wait_until='load'); page.wait_for_timeout(300)
                    page.evaluate('window.scrollTo(0, document.body.scrollHeight)'); page.wait_for_timeout(300)
                    o = page.evaluate(OVER)
                    if o: add('overflow/console', pg, w, 'overflow ' + o)
                except Exception as e: add('overflow/console', pg, w, 'load: ' + e)
                ctx.close()
        # 2. forms without endpoint
        for pg, fid in (('/contact/', '#demo-form'), ('/ai-training-for-schools-and-colleges/', '#training-form')):
            ctx = br.new_context(viewport={'width': 1280, 'height': 900}); page = ctx.new_page()
            watch(page, 'form', pg, 1280)
            page.goto(B + pg)
            f = page.locator(fid)
            for el in f.locator('input:not([type=hidden]):not([type=checkbox]):not([type=radio]), textarea').all():
                if el.is_visible() and not el.input_value() and el.get_attribute('name') != 'bot-field':
                    t = el.get_attribute('type') or 'text'
                    try: el.fill('a@b.co' if t == 'email' else '9999999999' if t == 'tel' else 'Test')
                    except Exception: pass
            for el in f.locator('select').all():
                try: el.select_option(index=1)
                except Exception: pass
            for el in f.locator('input[type=checkbox]').all():
                try: el.check()
                except Exception: pass
            popups = []; ctx.on('page', lambda np: popups.append(np))
            f.locator('button[type=submit]').first.click(); page.wait_for_timeout(600)
            txt = f.locator('.ct-status').inner_text() if f.locator('.ct-status').count() else ''
            low = txt.lower()
            if not txt.strip(): add('form', pg, 1280, 'no status message after submit')
            elif 'nothing has been sent' not in low and 'kuch bheja nahi' not in low: add('form', pg, 1280, 'no "nothing sent yet" wording: ' + txt)
            if any(k in low for k in ('thank you', 'received', 'submitted', 'success')): add('form', pg, 1280, 'fake success: ' + txt)
            if page.locator('.ct-status.ok').count(): add('form', pg, 1280, 'ok-styled status shown')
            ctx.close()
        # 3. demos
        for pg in ('/', '/products/enroll/', '/products/care/'):
            ctx = br.new_context(viewport={'width': 1280, 'height': 900}); page = ctx.new_page()
            watch(page, 'demo', pg, 1280)
            page.goto(B + pg); page.wait_for_timeout(300)
            clicks = 0
            def safe(loc):
                nonlocal clicks
                try:
                    if loc.is_visible() and loc.is_enabled():
                        loc.scroll_into_view_if_needed(timeout=2000); loc.click(timeout=2000); clicks += 1; page.wait_for_timeout(60)
                except Exception as e: add('demo', pg, 1280, 'click: ' + e)
            def close_drawer():
                x = page.locator('.pv-x')
                for _ in range(3):
                    if x.count() and x.first.is_visible():
                        for a in page.locator('.pv-act').all():  # drawer actions (advance / done)
                            pass
                        safe(x.first)
            def work(root):
                n = root.locator('.pv-chip').count()
                for i in range(n): safe(root.locator('.pv-chip').nth(i))
                for i in range(root.locator('select').count()):
                    try:
                        sel = root.locator('select').nth(i)
                        for k in range(sel.locator('option').count()): sel.select_option(index=k); clicks_inc()
                    except Exception as e: add('demo', pg, 1280, 'select: ' + e)
                n = root.locator('button.pv-rowbtn, .pv-cards button, .pv-card button, button[data-rec]').count()
                for i in range(n):
                    safe(root.locator('button.pv-rowbtn, .pv-cards button, .pv-card button, button[data-rec]').nth(i))
                    # drawer: press every action button, then close
                    for j in range(6):
                        a = page.locator('.pv-act-main')
                        if a.count() and a.first.is_visible(): safe(a.first)
                    for a in page.locator('.pv-act').all(): safe(a)
                    close_drawer()
                for i in range(root.locator('button.pv-act').count()): safe(root.locator('button.pv-act').nth(i))
                close_drawer()
            def clicks_inc():
                nonlocal clicks; clicks += 1
            page.evaluate('window.scrollTo(0, document.body.scrollHeight)'); page.wait_for_timeout(300); page.evaluate('window.scrollTo(0,0)')
            if pg == '/':
                for i in range(page.locator('.hm-tab').count()):
                    safe(page.locator('.hm-tab').nth(i)); page.wait_for_timeout(250)
                    work(page.locator('.hm-panel:visible, [role=tabpanel]:visible').first if page.locator('[role=tabpanel]:visible').count() else page)
            else:
                for pv in range(page.locator('.pv').count()):
                    root = page.locator('.pv').nth(pv)
                    for t in range(root.locator('.pv-tab').count()):
                        safe(root.locator('.pv-tab').nth(t)); work(root)
                    safe(root.locator('.pv-reset').first) if root.locator('.pv-reset').count() else None
            if clicks < 10: add('demo', pg, 1280, f'only {clicks} interactions found (selectors?)')
            print(f'  demo {pg}: {clicks} interactions')
            ctx.close()
        br.close()

try: run()
finally: srv.terminate()
print(f'{len(problems)} problem(s)')
print(f'{"test":<17}{"page":<46}{"w":<6}problem')
seen = set()
for t, pg, w, m in problems:
    k = (t, pg, m)
    if k in seen: continue
    seen.add(k); print(f'{t:<17}{pg:<46}{w:<6}{m}')
