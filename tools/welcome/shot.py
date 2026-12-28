from playwright.sync_api import sync_playwright
import http.server,threading,functools
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.webp':'image/webp','.woff2':'font/woff2'}
s=http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(Q,directory='site')); threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in((1440,900),(390,844)):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1); g=c.new_page(); e=[]
        g.on('console',lambda m:e.append(m.text) if m.type=='error' else None); g.on('pageerror',lambda x:e.append(str(x))); g.on('response',lambda r:e.append(f'{r.status} {r.url}') if r.status>=400 else None)
        g.goto('http://127.0.0.1:8123/'); g.wait_for_timeout(2500)
        H=g.evaluate('document.documentElement.scrollHeight')
        for y in range(0,H,700): g.evaluate(f'window.scrollTo(0,{y})'); g.wait_for_timeout(120)
        g.evaluate('window.scrollTo(0,0)'); g.wait_for_timeout(300)
        g.locator('#line .toy').nth(2).click(); g.wait_for_timeout(60); g.screenshot(path=f'v{w}.png')
        g.locator('#sw button').nth(3).click(); g.locator('#tx button').nth(1).click(); g.locator('#faces button').nth(3).click(); g.locator('#lib .toy').nth(4).click(); g.wait_for_timeout(900); g.evaluate('window.scrollTo(0,0)'); g.wait_for_timeout(300)
        g.screenshot(path=f'f{w}.png',full_page=True); print(w,H,e,g.inner_text('#n'),g.evaluate("[document.documentElement.scrollWidth,innerWidth,document.fonts.check('500 18px Figtree'),document.fonts.check('20px \"Lilita One\"')]"),g.evaluate("[...document.querySelectorAll('img')].filter(i=>!i.naturalWidth).map(i=>i.src)"))
    b.close()
