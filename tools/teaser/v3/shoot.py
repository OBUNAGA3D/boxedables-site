import sys,os; from studio import *; from playwright.sync_api import sync_playwright
who=sys.argv[1]; only=set(sys.argv[2:])
L=lambda a,b,u:a+(b-a)*u
cz=lambda u:max(0,min(1,u)); eo=lambda u,p=3:1-(1-cz(u))**p; ss=lambda u:cz(u)**2*(3-2*cz(u))
B=dict(az=0,el=10,d=200,x=0,y=18,z=0,fov=26,sx=0,sy=0)
K=lambda **o:dict(B,**o)
DK="__K.lit(1.3,.2,1.1,.26,.36,48,42)"; LT="__K.lit(1.2,.3,.85,.36,.36,48,48)"
CAT={'slot3':'#6F9FD6','slot5':'#5B8AC2','slot8':'#FFFFFF'}; dark='#1D1E22'; W='#F4F4F2'
V={'Taro':({},'#F9C22B',None,'Taro',0),'Coco':({'slot3':'#4CB7A5','slot5':'#F7E3BF','slot4':'#8fd4c8'},'#FF7E9E','quilted','Coco',1),'Mango':({'slot3':'#EDA25A','slot5':'#F7E3BF','slot4':'#c97a35'},'#2F62DB','waves','Mango',0),
'Pebble':({},'#2FC4B8','scales','Pebble',0),'Boulder':({'slot3':'#C9CDD3','slot5':'#8b9099','slot6':'#5A7197'},'#E5484D',None,'Boulder',1),'Moss':({'slot3':'#7E9A5B','slot5':'#566b3c','slot6':'#566b3c'},'#F7E3BF','bamboo','Moss',0),
'Honey':(dict(CAT,slot3='#F2B544',slot5='#cf9430'),'#01948C','honeycomb','Honey',1),'Midnight':(dict(CAT,slot3='#33363d',slot5='#22242a'),'#B28CFF',None,'Midnight',0)}
with sync_playwright() as p:
    b,g,e=studio(p,who); base=g.evaluate("()=>__K.cap()")
    def st(col,box,tex=None,name=None,rnd=0,w=None,depth='bold'):
        s={'colors':dict(base['colors'],**dict(col,box=box,texture=box,name=dark if box in('#F9C22B','#F4F4F2','#F7E3BF','#FFD45C') else W)),'boxShape':{'shape':'rounded' if rnd else 'classic'},'texture':{'on':bool(tex),'kind':tex or 'ribbed','depth':depth}}
        if name is not None: s['name']=name
        g.evaluate(ST,s); g.wait_for_timeout(w or (4500 if tex else 2200)); g.evaluate("()=>__K.ready()"); g.evaluate("()=>__K.size(1920,1080)")
    def roll(name,n,cam,lit=DK,fn=None,prep=None):
        if only and name not in only: return
        if prep: prep()
        g.evaluate("()=>{"+lit+"}"); D=f'r/{name}'; os.makedirs(D,exist_ok=True)
        for f in range(n):
            if fn: fn(f)
            c=cam(f/max(1,n-1),f/30)
            open(f'{D}/{f:04d}.webp','wb').write(base64.b64decode(g.evaluate('c=>__K.solo(c,.95)',c))); open(f'{D}/s{f:04d}.png','wb').write(base64.b64decode(g.evaluate('c=>__K.sh(c)',c)))
        print(name,'done',flush=True)
    spin=lambda s=1,**o:(lambda u,t:K(**dict(dict(az=s*(16+82*(1-eo(t/.42,3))-10*t),el=13+10*(1-eo(t/.42)),d=212+60*(1-eo(t/.42)),y=20,sy=120),**o)))
    if who=='Taro':
        roll('T1',32,lambda u,t:K(az=L(-62,-24,eo(u,2.4)),el=L(3,9,u),d=L(150,96,eo(u,2.2)),y=31,fov=24),prep=lambda:st(*V['Taro']))
        def cprep():
            st(*V['Taro']); g.evaluate("()=>{__K.clawOn()}"); g.wait_for_timeout(800)
            g.evaluate("()=>{__K.sim(1);const pl=__K.plate();if(pl)pl.visible=false;__K.model.parent.children.forEach(o=>{if(o.type==='Group'&&(o.children.length===5||o.children.length===1))o.visible=false});const D=__K.CLAW.debug;D.luck('strong');D.moveTo(0,0);D.grab()}"); cprep.c=0
        def cfn(f):   # game time: quick drop, a beat on the grip, quick lift
            t=f/30; G=[(0,0.05),(.85,1.38),(1.2,1.9),(2.3,3.5)]
            for (a,x),(b2,y) in zip(G,G[1:]):
                if t<=b2: want=x+(y-x)*cz((t-a)/(b2-a)); break
            else: want=3.5
            if want>cprep.c: g.evaluate("s=>__K.sim(s)",want-cprep.c); cprep.c=want
            g.evaluate("()=>{const pl=__K.plate();if(pl)pl.visible=false;__K.model.parent.children.forEach(o=>{if(o.type==='Group'&&(o.children.length===5||o.children.length===1))o.visible=false;if(o.type==='Mesh'&&o!==__K.ground)o.visible=false})}")
        def ccam(u,t):
            k=ss(t/1.0); q=ss((t-1.15)/1.1)
            return K(az=L(L(48,14,k),-14,q),el=L(L(22,6,k),2,q),d=L(L(330,205,k),225,q),y=L(L(62,34,k),66,q),fov=30)
        roll('CLAW',69,ccam,fn=cfn,prep=cprep); 
        if not only or 'CLAW' in only: g.evaluate("()=>{__K.CLAW.setOn(false)}"); b.close(); b,g,e=studio(p,who)
        for n,s in(('Taro',1),('Mango',-1),('Coco',1)): roll('P_'+n,17,spin(s),LT,prep=lambda n=n:st(*V[n]))
        for nm,tog,cols,cm in(('E1',['dbL'],[('dbColBody','Teal'),('dbColLid','White')],dict(d=272,y=42)),('E2',['bbL'],[('bbColCarton','Grape'),('bbColText','White'),('bbColQ','White')],dict(d=268,y=38)),('E3',['bbL','trL'],[('bbColCarton','Grape'),('bbColText','White'),('trColTray','Teal'),('trColLogo','White')],dict(d=730,x=25,y=76,z=-85))):
            if only and nm not in only: continue
            st({},'#2FC4B8',None,'Taro')
            for l in('dbL','trL','bbL'): g.evaluate("l=>{try{__K.tog(l,false)}catch(e){}}",l)
            g.wait_for_timeout(1500)
            for l in tog: g.evaluate("l=>__K.tog(l,true)",l); g.wait_for_timeout(5000)
            for h,c in cols: g.evaluate("([h,c])=>{const b=[...document.querySelectorAll('#'+h+' button')].find(b=>(b.title||'')===c);if(b)b.click()}",[h,c]); g.wait_for_timeout(1500)
            g.wait_for_timeout(2500); g.evaluate("()=>{const p=__K.plate();if(p)p.visible=false}")
            sg={'E1':1,'E2':-1,'E3':1}[nm]
            roll(nm,22,lambda u,t:K(**dict(dict(az=sg*(20+80*(1-eo(t/.45))-9*t),el=12+8*(1-eo(t/.45)),sx=0,sy=30),**dict(cm,d=cm['d']*(1+.3*(1-eo(t/.45)))))),LT)
    if who=='Pebble':
        roll('T2',17,lambda u,t:K(az=L(72,38,eo(u,2.4)),el=L(12,6,u),d=L(128,92,eo(u,2)),y=33,fov=24),prep=lambda:st(*V['Pebble']))
        pr=lambda f:g.evaluate("v=>{__K.setLift(0);__K.press(v)}",(lambda t:ss((t-.04)/.07) if t<.13 else 1-ss((t-.17)/.16))(f/30))
        y=lambda:st({},'#F9C22B',None,'Pebble')
        roll('C1',17,lambda u,t:K(az=L(-18,-10,u),el=5,d=L(176,160,eo(u)),y=21),LT,pr,y)
        roll('C2',17,lambda u,t:K(az=L(34,44,u),el=L(48,44,u),d=L(196,178,eo(u)),y=17),LT,pr)
        roll('C3',17,lambda u,t:K(az=L(66,58,u),el=9,d=L(150,136,eo(u)),y=26),LT,pr)
        def lf(f): g.evaluate("v=>{__K.press(0);const m=__K.sw();m.opacity=.96;m.color.set('#01948C').convertSRGBToLinear();m.depthWrite=true;__K.setLift(v)}",27*eo((f/30-.02)/.5,3.2))
        roll('C4',47,lambda u,t:K(az=L(-34,40,eo(t/1.3,2.2)),el=L(12,33,eo(t/.8)),d=L(190,222,eo(t/.6)),y=L(20,29,eo(t/.6)),sx=300),LT,lf); g.evaluate("()=>__K.setLift(0)")
        for n,s in(('Moss',-1),('Pebble',1),('Boulder',-1)): roll('P_'+n,17,spin(s),LT,prep=lambda n=n:st(*V[n]))
    if who=='Bluebell':
        roll('T3',17,lambda u,t:K(az=L(-42,-8,eo(u,2.4)),el=L(16,7,eo(u)),d=L(150,104,eo(u,2)),y=28,fov=24),prep=lambda:st(CAT,'#FF7E9E',None,'Bluebell',1))
        for n,s in(('Midnight',1),('Honey',-1)): roll('P_'+n,17,spin(s),LT,prep=lambda n=n:st(*V[n]))
        Q=[(CAT,'#2FC4B8',None,'Bluebell',0),(dict(CAT,slot3='#F2B544',slot5='#cf9430'),'#2F62DB',None,'Bluebell',0),(dict(CAT,slot3='#8E8F98',slot5='#70717b'),'#FF7E9E',None,'Bluebell',0),
           (CAT,'#F9C22B','honeycomb','Bluebell',1),(CAT,'#7A4CC9','knitted','Bluebell',1),(CAT,'#E5484D','bricks','Bluebell',0),(CAT,'#2FC4B8','bubbles','Bluebell',1),
           (dict(CAT,slot3='#33363d',slot5='#22242a'),'#F9C22B',None,'Luna',0),(dict(CAT,slot3='#F2B544',slot5='#cf9430'),'#01948C',None,'Max',1),(CAT,'#FF7E9E',None,'You',1)]
        import math
        for i,q in enumerate(Q):
            nm=f'Q{i}'
            if only and nm not in only: continue
            def cam(u,t,i=i):
                T=i*.5+t; return K(az=38*math.sin(math.pi*T/1.0+math.pi/2*0)*(.55 if i>6 else 1),el=14+7*math.sin(T*1.7),d=196-14*eo(t/.3) if i<7 else 168-10*eo(t/.3),y=19,sx=290)
            roll(nm,16,cam,LT,prep=lambda q=q:st(*q))
    print(who,'finished',[x for x in e if '404' not in x][:3],flush=True)
