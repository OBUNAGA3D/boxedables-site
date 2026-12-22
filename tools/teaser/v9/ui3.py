import sys,json; sys.path[:0]=['/home/claude/vid7','/home/claude/vid8']; from ten import *; import cams8
G='/home/claude/vid9/g/'; meta={}
with sync_playwright() as p:
    b,g,e=studio(p,'Mochi'); st(g,'Mochi',{},'#B28CFF',None,1)
    g.evaluate("()=>document.getElementById('tabBox').click()"); g.wait_for_timeout(500); os.makedirs(G+'ui',exist_ok=True)
    op=lambda s:(g.evaluate("s=>{['boxColSec','texSec','nameSec'].forEach(k=>document.getElementById(k).open=k===s);document.getElementById(s).scrollIntoView({block:'center'})}",s),g.wait_for_timeout(900))
    pos=lambda s,js:g.evaluate("([s,js])=>{const r=document.getElementById(s).getBoundingClientRect(),q=eval(js).getBoundingClientRect();return [q.x-r.x+q.width/2,q.y-r.y+q.height/2,r.width,r.height]}",[s,js])
    def snap(n,s,hero=True,wait=700):
        g.wait_for_timeout(wait); g.mouse.move(5,5); g.locator('#'+s).screenshot(path=G+f'ui/{n}.png')
        if 0: g.evaluate("()=>{__K.ready();__K.lit(1.2,.3,.85,.36,.36,48,48)}"); save(g,G+f'Q/{n}',cams8.Q); g.evaluate("()=>window.dispatchEvent(new Event('resize'))")
    op('boxColSec'); g.evaluate("()=>[...document.querySelectorAll('#boxColSec button')].find(b=>/Box/.test(b.textContent)).click()"); g.wait_for_timeout(600)
    T=g.evaluate("()=>[...document.querySelectorAll('#boxColSec button')].map(b=>b.title||b.getAttribute('aria-label')||'')"); print(T)
    snap('c0','boxColSec')
    for i,n in enumerate(['Bubblegum','Royal Blue','Tangerine']):
        js=f"[...document.querySelectorAll('#boxColSec button')].find(b=>((b.title||b.getAttribute('aria-label')||'').startsWith('{n}')))"
        meta[f'c{i+1}']=pos('boxColSec',js); g.evaluate("js=>eval(js).click()",js); snap(f'c{i+1}','boxColSec')
    op('texSec'); g.locator('#texSec').screenshot(path=G+'ui/t0.png')
    g.evaluate("()=>{const w=document.querySelector('#texSec [role=switch]');if(w.getAttribute('aria-checked')!=='true')w.click()}"); g.wait_for_timeout(600)
    g.evaluate("()=>{const b=[...document.querySelectorAll('#texSec button')].find(b=>b.textContent.trim()==='Bold');b&&b.click()}")
    for i,n in enumerate(['Honeycomb','Bricks','Knitted']):
        js=f"[...document.querySelectorAll('#texSec button')].find(b=>b.textContent.trim()==='{n}'||b.title==='{n}')"
        g.evaluate("js=>eval(js).click()",js); snap(f't{i+1}','texSec',wait=5000); meta[f't{i+1}']=pos('texSec',js)
    op('nameSec'); snap('n0','nameSec'); meta['n']=pos('nameSec',"document.getElementById('name')")
    for i in range(5):
        g.evaluate("v=>{const n=document.getElementById('name');n.value=v;n.dispatchEvent(new Event('input',{bubbles:true}))}",'Luna'[:i] if i else ''); snap(f'n{i+1}','nameSec',wait=1500)
    json.dump(meta,open(G+'ui/meta.json','w')); print(meta,e[:3])
