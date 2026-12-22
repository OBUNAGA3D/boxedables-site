# renders one 3D shot (transparent colour frames + small shadow frames): python3 jobs.py NAME start end
import sys,os,threading; from studio import *; from playwright.sync_api import sync_playwright
name,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); D=f'r/{name}'; os.makedirs(D,exist_ok=True)
L=lambda a,b,u:a+(b-a)*u
def cam(k0,k1,u): return {k:L(k0[k],k1[k],u) for k in k0}
def ss(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def ez(u): u=max(0,min(1,u)); return u*u*u*(u*(6*u-15)+10)
def hexl(a,b,u): A=[int(a[i:i+2],16) for i in (1,3,5)];B=[int(b[i:i+2],16) for i in (1,3,5)]; return '#%02x%02x%02x'%tuple(round(L(x,y,u)) for x,y in zip(A,B))
def seq(ks,t):  # [(time,hex)...] smooth steps of .7 s
    c=ks[0][1]
    for tt,h in ks[1:]: c=hexl(c,h,ez((t-tt)/.7))
    return c
K0=lambda **o:dict(dict(az=0,el=10,d=200,x=0,y=18,z=0,fov=24,sx=0,sy=0),**o)
LIT={'dark':"__K.lit(1.25,.16,1.0,.2,.32,48,40)",'light':"__K.lit(1.15,.32,.7,.4,.34,48,48)"}
with sync_playwright() as p:
    who={'A1':'Taro','A2':'Bluebell','B':'Pebble'}.get(name[:2] if name[:2] in('A1','A2') else name[0],'Bluebell')
    if name.startswith('E'): who='Taro'
    b,g,e=studio(p,who)
    def st(o,w=1500): g.evaluate(ST,o); g.wait_for_timeout(w); g.evaluate("()=>__K.ready()")
    lit='dark'; fn=None
    if name=='A1': st({'colors':{'box':'#F4B62A'}}); c0,c1=K0(az=-46,el=10,d=112,y=31,fov=22,sx=60),K0(az=-24,el=7,d=126,y=30,fov=22,sx=20)
    elif name=='A2': st({'colors':dict(CAT,box='#2FC4B8')}); c0,c1=K0(az=52,el=7,d=140,y=22,z=0,fov=24,sx=-60),K0(az=30,el=11,d=150,y=22,z=0,fov=24,sx=0)
    elif name=='B':
        st({'colors':{'box':'#F4B62A'}}); lit='light'; c0,c1=K0(az=16,el=20,d=225,y=26,sx=330),K0(az=34,el=30,d=235,y=27,sx=330)
        def fn(t):
            pr=0
            for t0 in (1.0,1.7): 
                q=t-t0
                if 0<=q<.42: pr=ez(q/.13) if q<.13 else 1-ez((q-.17)/.25)
            li=ez((t-2.7)/1.1)*(1-ez((t-5.1)/1.0))*23
            g.evaluate("([a,b])=>{__K.press(a);__K.setLift(b)}",[pr,li])
    elif name=='D1':  # colours
        st({'colors':dict(CAT,box='#2FC4B8')}); c0,c1=K0(az=-6,el=16,d=205,y=19,sx=330),K0(az=17,el=16,d=205,y=19,sx=330)
        F=[(0,'#6F9FD6'),(1.5,'#F2B544'),(3.6,'#8E8F98')]; X=[(0,'#2FC4B8'),(1.5,'#2F62DB'),(3.6,'#FF7E9E')]; N=[(0,'#F87AC7'),(2.4,'#F87AC7')]
        def fn(t): g.evaluate("([f,l,b])=>{const G=__K.S.groups,s=(k,h)=>G[k].mat.color.set(h).convertSRGBToLinear();s('slot3',f);s('slot5',l);s('box',b)}",[seq(F,t),hexl(seq(F,t),'#20242c',.18),seq(X,t)])
    elif name in('D2','D3','D4'):  # textures, continuing the same move
        tx={'D2':('honeycomb','#F4B62A'),'D3':('knitted','#7A4CC9'),'D4':('bricks','#C4553A')}[name]
        st({'colors':dict(CAT,slot3='#8E8F98',slot5='#7b7c86',box=tx[1],texture=tx[1]),'boxShape':{'shape':'rounded' if name!='D4' else 'classic'},'texture':{'on':True,'kind':tx[0],'depth':'bold'}},5000)
        i=int(name[1])-2; c0,c1=K0(az=17+i*8,el=16,d=205,y=19,sx=330),K0(az=17+i*8+11,el=16,d=205,y=19,sx=330)
    elif name[:2]=='N_':  # the name, one still camera
        st({'colors':dict(CAT,box='#01948C'),'name':name[2:] ,'size':6.5,'boxShape':{'shape':'rounded'}},2500); c0=c1=K0(az=9,el=9,d=150,y=17,sx=300)
    elif name[0]=='E':
        lit='light'; st({'colors':{'box':'#F9E11B' if 0 else '#2FC4B8'}})
        want={'E1':('dbL','#ffffff','#01948C'),'E2':('bbL','#01948C',None),'E3':('bbL','#01948C',None)}[name]
        g.evaluate("l=>__K.tog(l,true)",want[0]); g.wait_for_timeout(4000)
        if name=='E3': g.evaluate("()=>__K.tog('trL',true)"); g.wait_for_timeout(6000)
        print(g.evaluate("()=>[...document.querySelectorAll('#bbColCarton button')].slice(0,30).map(b=>b.title||b.getAttribute('aria-label')||b.textContent)") if name=='E2' else '')
        for host,col in {'E1':[('dbColBody','Teal'),('dbColLid','White')],'E2':[('bbColCarton','Grape'),('bbColText','White'),('bbColQ','White')],'E3':[('bbColCarton','Grape'),('bbColText','White'),('trColTray','Teal'),('trColLogo','White')]}[name]:
            print(host,col,g.evaluate("([h,c])=>{const b=[...document.querySelectorAll('#'+h+' button')].find(b=>new RegExp('(^|\\\\W)'+c+'$','i').test((b.title||b.getAttribute('aria-label')||b.textContent).trim()));if(b)b.click();return !!b}",[host,col])); g.wait_for_timeout(1500)
        g.wait_for_timeout(3500)
        g.evaluate("()=>{const p=__K.plate();if(p)p.visible=false}")
        c0,c1={'E1':(K0(az=-4,el=13,d=272,y=41,z=4,sx=300),K0(az=26,el=13,d=262,y=41,z=4,sx=300)),'E2':(K0(az=-6,el=11,d=268,y=37,sx=300),K0(az=22,el=11,d=258,y=37,sx=300)),'E3':(K0(az=4,el=17,d=715,x=25,y=76,z=-85,sx=300),K0(az=27,el=17,d=685,x=25,y=76,z=-85,sx=300))}[name]
    g.evaluate("()=>__K.size(1920,1080)"); g.evaluate("()=>{"+LIT[lit]+"}")
    if name=='B': g.evaluate("()=>{const m=__K.sw();m.opacity=.95;m.color.set('#01948C').convertSRGBToLinear();m.depthWrite=true;m.needsUpdate=true}")
    n=int(os.environ.get('N',z)); print(name,'ready',g.evaluate("()=>__K.cols()") if name[0]=='E' else '',flush=True)
    for f in range(a,z):
        c=cam(c0,c1,f/max(1,n-1))
        if fn: fn(f/30)
        open(f'{D}/{f:04d}.webp','wb').write(base64.b64decode(g.evaluate('c=>__K.solo(c,.96)',c))); open(f'{D}/s{f:04d}.png','wb').write(base64.b64decode(g.evaluate('c=>__K.sh(c)',c)))
    print(name,'done',[x for x in e if '404' not in x][:2],flush=True)
