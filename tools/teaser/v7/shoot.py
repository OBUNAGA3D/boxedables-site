from ten import *; from cams import *; import cams
G='/home/claude/vid7/g/'; cz=lambda u:max(0,min(1,u)); eo=lambda u,p=3:1-(1-cz(u))**p; ss=lambda u:cz(u)**2*(3-2*cz(u))
def drift(g,nm,fn=None):
    for f in range(FR[nm]):
        if fn: fn(f)
        save(g,G+f'{nm}/{f:04d}',getattr(cams,nm)(f/30),1920,1080)
with sync_playwright() as p:
    for w in sys.argv[1:]:
        b,g,e=studio(p,w); st(g,w); save(g,G+f'P/{w}',P); save(g,G+f'R/{w}',C,1000,1000)
        if w in OP: save(g,G+f'OPEN/{w}',at(OPEN,OP[w]))
        save(g,G+f'END/{w}',at(END,EN[w]))
        if w in CK:
            for f in range(9): g.evaluate("v=>__K.press(v)",[0,.6,1,1,.8,.5,.25,.08,0][f]); save(g,G+f'CLK/{w}{f}',at(CLK,CK[w]))
            g.evaluate("()=>__K.press(0)")
        if w=='Rocco':
            g.evaluate("()=>{const m=__K.sw();m.opacity=1;m.color.set('#12B5A8').convertSRGBToLinear();m.depthWrite=true}")
            drift(g,'SW',lambda f:g.evaluate("v=>__K.setLift(v)",25*ss((f/30-.1)/.6))); g.evaluate("()=>__K.setLift(0)")
        if w=='Mochi':
            F=[({}, '#B28CFF'),({'slot4':'#6E9BD1','slot7':'#5A86BC'},'#FF7E9E'),({'slot4':'#A79BD6','slot7':'#9387C6'},'#F9C22B')]
            for i,(c,bx) in enumerate(F): st(g,w,c,bx,None,1,nc=DARK if i==2 else LT); save(g,G+f'Q/{i}',Q)
            for i,t in enumerate(['honeycomb','bricks','knitted']): st(g,w,F[2][0],F[2][1],t,1,nc=DARK); save(g,G+f'Q/{3+i}',Q)
            for i,n in enumerate(['Luna','Max','You']): st(g,w,F[2][0],F[2][1],'knitted',1,name=n,nc=DARK); save(g,G+f'Q/{6+i}',Q)
        for who,nm,tog,cols in(('Churro','E1',['dbL'],[('dbColBody','Orange'),('dbColLid','White')]),('Nugget','E2',['bbL'],[('bbColCarton','Grape'),('bbColText','White'),('bbColQ','White')]),('Peanut','E3',['bbL','trL'],[('bbColCarton','Grape'),('bbColText','White'),('trColTray','Teal'),('trColLogo','White')])):
            if who!=w: continue
            st(g,w,box='#F9C22B' if w!='Churro' else None,tex=None,nc=DARK)
            for l in tog: g.evaluate("l=>__K.tog(l,true)",l); g.wait_for_timeout(5000)
            for h,c in cols: g.evaluate("([h,c])=>{const b=[...document.querySelectorAll('#'+h+' button')].find(b=>(b.title||'')===c);if(b)b.click()}",[h,c]); g.wait_for_timeout(1500)
            g.wait_for_timeout(2500); g.evaluate("()=>{const p=__K.plate();if(p)p.visible=false}"); drift(g,nm)
        if w=='Taro':
            g.evaluate("()=>{__K.HIDE[0]=true;__K.sw().visible=false}"); st(g,w,box='#B28CFF',name='Soon',nc=LT); save(g,G+'END/Soon',at(END,EN['Soon'])); g.evaluate("()=>{__K.HIDE[0]=false;__K.sw().visible=true}")
        print(w,'done',[x for x in e if '404' not in x][:2],flush=True); b.close()
