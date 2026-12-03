# Teste de fumaça (Playwright, Python): python3 tests/smoke.py URL
import sys
from playwright.sync_api import sync_playwright
url=sys.argv[1]; fails=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for W in (390,820,1280):
        pg=b.new_context(viewport={'width':W,'height':800}).new_page(); pg.goto(url,wait_until='networkidle')
        if pg.evaluate('document.documentElement.scrollWidth')>W: fails.append(f'overflow {W}')
        hrefs=pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href)")
        if not any('wa.me/55' in h for h in hrefs): fails.append(f'sem wa.me {W}')
        if not any('instagram.com/eletroshop.moto' in h for h in hrefs): fails.append(f'sem IG {W}')
        if pg.evaluate("document.querySelectorAll('#spin img').length")<8: fails.append(f'360 incompleto {W}')
    if 'noindex' not in pg.content(): fails.append('sem noindex')
    b.close()
print('FALHAS:',fails if fails else 'nenhuma'); sys.exit(1 if fails else 0)
