from playwright.sync_api import sync_playwright
import http.server,threading,functools
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',8125),functools.partial(Q,directory='site')); threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':1440,'height':860}).new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x))); g.on('response',lambda r:e.append(r.url) if r.status>=400 else None)
    g.goto('http://127.0.0.1:8125/'); g.wait_for_timeout(2500); g.screenshot(path='a0.png')
    g.locator('#main').click(position={'x':450,'y':600}); g.wait_for_timeout(300); print('press',g.inner_text('#n'))
    g.evaluate('__show.go(4.3)'); g.wait_for_timeout(500); g.locator('#faces button').nth(4).click(); g.wait_for_timeout(1800); print('mood',g.inner_text('#mood'),g.locator('#faces [aria-pressed=true]').inner_text())
    g.evaluate('__show.go(7.3)'); g.wait_for_timeout(600); g.locator('#sw button').nth(3).click(); g.locator('#tx button').nth(2).click(); g.wait_for_timeout(500); print('look',g.locator('#tx [aria-pressed=true]').inner_text()); g.screenshot(path='a1.png')
    g.evaluate('__show.go(3.2)'); g.wait_for_timeout(600); g.screenshot(path='a2.png')
    g.evaluate("""()=>{window.__c=[];const r=window.requestAnimationFrame;window.requestAnimationFrame=f=>r(t=>{const a=performance.now();f(t);__c.push(performance.now()-a)})}""")
    for i in range(60): g.mouse.wheel(0,220); g.wait_for_timeout(30)
    c=sorted(g.evaluate('__c')); print('script per frame ms: median %.2f  worst5%% %.2f'%(c[len(c)//2],c[int(len(c)*.95)]),len(c))
    y=g.evaluate("(()=>{const f=document.querySelectorAll('.fc');return document.getElementById('features').getBoundingClientRect().top+scrollY+document.querySelector('.pile h2').offsetHeight+3*(f[0].offsetHeight+innerHeight*.42)})()"); g.evaluate("y=>scrollTo(0,y-40)",y); g.wait_for_timeout(1500); g.locator('#shelves button').nth(1).click(); g.wait_for_timeout(700); g.screenshot(path='a3.png')
    g.locator('.qa button').nth(3).click(); g.wait_for_timeout(500); print('faq',g.locator('.qa button').nth(3).get_attribute('aria-expanded')); print(e); b.close()
    b=p.chromium.launch(); g=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True).new_page(); g.goto('http://127.0.0.1:8125/'); g.wait_for_timeout(2500); g.evaluate('__show.go(3.2)'); g.wait_for_timeout(700); g.screenshot(path='a4.png'); b.close()
a=[Image.open(f'a{k}.png').convert('RGB').resize((1080,645)) for k in range(4)]; o=Image.new('RGB',(2160+400,1290)); [o.paste(i,(k%2*1080,k//2*645)) for k,i in enumerate(a)]; o.paste(Image.open('a4.png').convert('RGB'),(2165,0)); o.save('A.jpg',quality=90)
