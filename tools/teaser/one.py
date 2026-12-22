import sys,base64; from shot import serve; from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto(f'http://127.0.0.1:{serve()}/film.html'); g.evaluate('()=>window.ready.then(()=>1)')
    for t in sys.argv[1:]: open(f'look/t{t}.jpg','wb').write(base64.b64decode(g.evaluate('t=>window.grab(t,8)',float(t))))
