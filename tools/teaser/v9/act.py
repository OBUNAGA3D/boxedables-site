import sys; sys.path[:0]=['/home/claude/vid7','/home/claude/vid8']; from ten import *; from cams8 import *; import cams8
G='/home/claude/vid9/g/'; cz=lambda u:max(0,min(1,u)); ss=lambda u:cz(u)**2*(3-2*cz(u))
def lift(t): return 25*ss((t-.28)/.34) if t<1.08 else 25*(1-cz((t-1.08)/.15)**2)
def prs(t): return 0 if t<1.23 else ss((t-1.23)/.05) if t<1.3 else 1-ss((t-1.3)/.17)
with sync_playwright() as p:
    for w in sys.argv[1:]:
        b,g,e=studio(p,w); st(g,w)
        for k,v in enumerate([0,.25,.5,.75,1]):
            g.evaluate("v=>__K.press(v)",v)
            if w in OP: save(g,G+f'OPEN/{w}{k}',at(OPEN,OP[w]))
            save(g,G+f'END/{w}{k}',at(END,EN[w]))
        g.evaluate("()=>__K.press(0)")
        if w=='Rocco':
            g.evaluate("()=>{const m=__K.sw();m.opacity=1;m.color.set('#12B5A8').convertSRGBToLinear();m.depthWrite=true}")
            for f in range(46):
                t=f/30; g.evaluate("([l,p])=>{__K.press(p);__K.setLift(l)}",[lift(t),prs(t)]); save(g,G+f'SW/{f:04d}',SW(t),1920,1080)
        print(w,'done',[x for x in e if '404' not in x][:2],flush=True); b.close()
