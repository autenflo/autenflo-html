"""Browser smoke test for the product demos (side drawer, inline frames, launcher bands).
Run from the project root: python3 docs/tools/smoke_demos.py   (needs Playwright with Chromium)
Serves autenflo-site/ locally, aborts external hosts, fails on console errors, overflow or a demo that does not render."""
import os, sys, shutil, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'autenflo-site')
SLUGS = ['enroll', 'supply', 'estate', 'care', 'cargo', 'fleet', 'works', 'talent']
problems = []
def bad(m): problems.append(m); print('PROBLEM:', m)

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), functools.partial(Q, directory=ROOT))
base = f'http://127.0.0.1:{srv.server_address[1]}'
threading.Thread(target=srv.serve_forever, daemon=True).start()

def frame_of(page, sel): return page.frame_locator(sel)

with sync_playwright() as pw:
    chromium = os.environ.get("CHROMIUM_PATH") or shutil.which("chromium") or shutil.which("chromium-browser")
    br = pw.chromium.launch(executable_path=chromium) if chromium else pw.chromium.launch()
    for w, h in ((1280, 800), (390, 800)):
        ctx = br.new_context(viewport={'width': w, 'height': h})
        pg = ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
        pg.route('**/*', lambda r: r.abort() if not r.request.url.startswith(base) else r.continue_())

        # 1. homepage: every product card opens the drawer with a working app
        for s in SLUGS:
            pg.goto(base + '/', wait_until='domcontentloaded')
            pg.locator('.nd').filter(has=pg.locator(f'a[data-demo="{s}"]')).locator('.nd-b').click(); pg.locator(f'.nd a[data-demo="{s}"]').first.click()
            pg.wait_for_selector('#dd.on', timeout=4000)
            fr = frame_of(pg, '#dd iframe.dd-f:not([hidden])')
            fr.locator('.nav').first.wait_for(timeout=5000)
            n = fr.locator('.nav').count()
            fr.locator('.nav').nth(1).click()
            for sel in ('.item', '.btn', '.slot', '.u', 'tbody tr', '.fc'):
                if fr.locator(sel).count():
                    try: fr.locator(sel).first.click(timeout=1500)
                    except Exception: pass
            if n < 4: bad(f'{w}px home {s}: only {n} nav items in demo')
            if 'illustrative sample data' not in fr.locator('.top').inner_text().lower(): bad(f'{w}px {s}: label missing in demo')
            pg.keyboard.press('Escape')
            pg.wait_for_selector('#dd', state='hidden', timeout=3000)
        # product switcher + reset + hash
        pg.goto(base + '/', wait_until='domcontentloaded')
        pg.locator('.nd').filter(has=pg.locator('a[data-demo="care"]')).locator('.nd-b').click(); pg.locator('.nd a[data-demo="care"]').first.click()
        pg.wait_for_selector('#dd.on')
        pg.locator('.dd-sw button', has_text='Fleet').click()
        if pg.locator('#dd-ti img').get_attribute('alt') != 'Fleet': bad('switcher did not change product')
        pg.locator('.dd-h .dd-b', has_text='Reset').click()
        if '#demo-fleet' not in pg.url: bad('hash not set')
        pg.screenshot(path=f'/tmp/drawer_{w}.png')
        pg.locator('.dd-x').click()
        # 2. homepage showcase tabs mount a frame
        pg.goto(base + '/', wait_until='domcontentloaded')
        pg.locator('.hm-tab').nth(3).click()
        pg.wait_for_selector('#hm-panel-care:not([hidden]) iframe[src]')
        pg.frame_locator('#hm-panel-care iframe').locator('.nav').first.wait_for(timeout=5000)
        # 3. product pages: inline frame renders
        for s in SLUGS:
            pg.goto(f'{base}/products/{s}/', wait_until='domcontentloaded')
            pg.locator('.pd-dash iframe').scroll_into_view_if_needed()
            pg.frame_locator('.pd-dash iframe').locator('.nav').first.wait_for(timeout=5000)
            if pg.evaluate('document.documentElement.scrollWidth > innerWidth + 1'): bad(f'{w}px /products/{s}/ horizontal overflow')
        # 4. solution page opens on its own view; industry band and contact tile open the drawer
        pg.goto(base + '/solutions/vehicle-dispatch-management/', wait_until='domcontentloaded')
        pg.locator('.dm-band .btn').click()
        pg.wait_for_selector('#dd.on')
        fr = frame_of(pg, '#dd iframe.dd-f:not([hidden])')
        fr.locator('#ttl').wait_for()
        if fr.locator('#ttl').inner_text() != 'Trips': bad('solution did not open on the Trips view: ' + fr.locator('#ttl').inner_text())
        pg.keyboard.press('Escape')
        pg.goto(base + '/industries/healthcare/', wait_until='domcontentloaded')
        pg.locator('.dm-chip', has_text='Missed visits').click()
        pg.wait_for_selector('#dd.on')
        if frame_of(pg, '#dd iframe.dd-f:not([hidden])').locator('#ttl').inner_text() != 'Missed visits': bad('industry chip did not open Missed visits')
        pg.keyboard.press('Escape')
        pg.goto(base + '/products/', wait_until='domcontentloaded')
        pg.locator('a.cc[data-demo]').nth(2).click()
        pg.wait_for_selector('#dd.on')
        pg.keyboard.press('Escape')
        for u in ('/', '/products/', '/contact/', '/industries/real-estate/', '/solutions/site-visit-management/'):
            pg.goto(base + u, wait_until='domcontentloaded')
            if pg.evaluate('document.documentElement.scrollWidth > innerWidth + 1'): bad(f'{w}px {u} horizontal overflow')
        if errs: bad(f'{w}px console errors: {errs[:3]}')
        ctx.close()
    br.close()
srv.shutdown()
print('RESULT:', 'PASS' if not problems else f'{len(problems)} problem(s)')
sys.exit(1 if problems else 0)
