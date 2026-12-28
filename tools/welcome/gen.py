import http.server,threading,functools,base64,sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='www')); threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(); g.set_default_timeout(1700000)
    g.on('console',lambda m:print('>',m.text[:600],flush=True)); g.on('pageerror',lambda e:print('ERR',e,flush=True)); g.goto(f'http://127.0.0.1:{s.server_port}/'); g.wait_for_function('window.ready')
    open('hand.glb','wb').write(base64.b64decode(g.evaluate("o=>go(o)",dict(color='#c98e6b')))); print('ok')
