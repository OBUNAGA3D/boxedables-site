import sys,base64,time,functools,threading,http.server,io
from playwright.sync_api import sync_playwright
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def serve():
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/vid')); threading.Thread(target=s.serve_forever,daemon=True).start(); return s.server_port
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[2:]]; port=serve()
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={'width':1920,'height':1080}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(f'http://127.0.0.1:{port}/film.html'); g.evaluate('()=>window.ready.then(()=>1)')
        T0=time.time(); ims=[Image.open(io.BytesIO(base64.b64decode(g.evaluate('t=>window.grab(t,8)',t)))).convert('RGB') for t in ts]; print('s/frame',round((time.time()-T0)/len(ts),2),er[:3])
    c=4; w=640; h=360; o=Image.new('RGB',(c*w,((len(ims)+c-1)//c)*h))
    from PIL import ImageDraw
    for i,m in enumerate(ims):
        m=m.resize((w,h)); ImageDraw.Draw(m).text((6,4),str(ts[i]),fill='red'); o.paste(m,((i%c)*w,(i//c)*h))
    o.save(sys.argv[1])
