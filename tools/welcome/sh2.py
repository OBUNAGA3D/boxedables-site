from playwright.sync_api import sync_playwright
import http.server,threading,functools,sys
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',8124),functools.partial(Q,directory='site')); threading.Thread(target=s.serve_forever,daemon=True).start()
W,H=(390,844) if 'm' in sys.argv else (1440,860)
BT=[0,.45,1.05,1.6,2.75,3.2,3.75,4.3,4.75,5.4,6.0,6.6,6.95,7.5,8.2,8.9,9.8,11.4]
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':W,'height':H},has_touch='m' in sys.argv,is_mobile='m' in sys.argv); g=c.new_page(); e=[]
    g.on('console',lambda m:e.append(m.text) if m.type=='error' else None); g.on('pageerror',lambda x:e.append(str(x))); g.on('response',lambda r:e.append(f'{r.status} {r.url}') if r.status>=400 else None)
    g.goto('http://127.0.0.1:8124/'); g.wait_for_timeout(3500); im=[]
    for i,t in enumerate(BT): g.evaluate('t=>__show.go(t)',t); g.wait_for_timeout(700); g.screenshot(path='x.png'); im.append(Image.open('x.png').convert('RGB'))
    n=6 if W>1000 else 9; w=480 if W>1000 else 260; h=round(H*w/W); o=Image.new('RGB',(n*w,-(-len(im)//n)*h)); [o.paste(x.resize((w,h),3),(k%n*w,k//n*h)) for k,x in enumerate(im)]; o.save('S1.jpg',quality=90)
    im=[]; y=g.evaluate("document.getElementById('show').offsetHeight"); end=g.evaluate('document.documentElement.scrollHeight')
    while y<end:
        for q in range(4): g.evaluate('y=>scrollTo(0,y)',y+q*H*.22); g.wait_for_timeout(140)
        y+=H*.88; g.evaluate('y=>scrollTo(0,y)',y-H*.0); g.wait_for_timeout(1700 if W>1000 else 1200); g.screenshot(path='x.png'); im.append(Image.open('x.png').convert('RGB'))
    o=Image.new('RGB',(n*w,-(-len(im)//n)*h)); [o.paste(x.resize((w,h),3),(k%n*w,k//n*h)) for k,x in enumerate(im)]; o.save('S2.jpg',quality=90)
    print(len(im),e[:6],g.evaluate("[document.documentElement.scrollWidth,innerWidth]")); b.close()
