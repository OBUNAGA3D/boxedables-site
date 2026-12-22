import sys; sys.path.insert(0,'/home/claude/vid4'); import base64,io,time,functools,threading,http.server
from playwright.sync_api import sync_playwright; from PIL import Image,ImageFilter
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def serve():
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/vid4')); threading.Thread(target=s.serve_forever,daemon=True).start(); return s.server_port
def page(p):
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']); g=b.new_page(); er=[]; g.set_default_timeout(300000); g.on('pageerror',lambda e:er.append(str(e))); g.goto(f'http://127.0.0.1:{serve()}/world.html'); g.evaluate('()=>window.ready.then(()=>1)'); return b,g,er
if __name__=='__main__':
    with sync_playwright() as p:
        b,g,er=page(p); out=[]
        T=[({'th':'day','face':16,'stage':['#01948C','#FFE27A','#0B6B66'],'text':[{'s':'TARO','h':60,'w':176,'y':40,'az':16,'z':-50}]},dict(az=16,el=13,d=212,x=0,y=20,z=0,sy=60),'P_Taro'),
           ({'th':'night','face':10,'seed':3},dict(az=14,el=8,d=300,x=0,y=50,z=0,fov=30),None),
           ({'th':'sunset','face':-14,'seed':5,'text':[{'s':'CLICK','h':62,'w':150,'y':44,'az':-14,'z':-48,'side':'#E2401F'}]},dict(az=-14,el=5,d=168,x=0,y=21,z=0,sy=130),'C1'),
           ({'th':'candy','face':0,'army':[17,13],'bill':1,'seed':9,'towers':30,'big':30},dict(az=0,el=16,d=420,x=0,y=60,z=0,fov=30),None)]
        for o,c,h in T:
            t=time.time(); g.evaluate('o=>build(o)',o); t1=time.time(); a,m=g.evaluate('c=>snap(c,.12)',c); print(round(t1-t,1),round(time.time()-t1,1)); a=Image.open(io.BytesIO(base64.b64decode(a))).resize((1920,1080)).filter(ImageFilter.GaussianBlur(2.5)).convert('RGBA')
            if m: a.alpha_composite(Image.open(io.BytesIO(base64.b64decode(m))).convert('RGBA'))
            if h: x=Image.open(f'r/{h}/0014.webp').convert('RGBA'); q=Image.new('RGBA',(1920,1080)); q.paste(x,(0,-60 if h[0]=='P' else 130)); a.alpha_composite(q)
            out.append(a.convert('RGB').resize((960,540)))
        o=Image.new('RGB',(1920,1080)); [o.paste(m,((i%2)*960,(i//2)*540)) for i,m in enumerate(out)]; o.save('look/w1.jpg'); print(er[:3])
