import sys,os; sys.path.insert(0,'/home/claude/work'); os.chdir('/home/claude/work'); O='/home/claude/land/cap/'; sys.argv=['x','box.html']
import t_face as TF
h=open('faces_t.html',encoding='utf-8').read()
import re
print(re.findall(r'function (\w*[lL]ic\w*|\w*[cC]ard\w*)\(',h))
from t_face import *
with sync_playwright() as p:
    b,g,e=start(p,1500,980,1.4)
    g.evaluate("()=>{__FAKE.STORE.characters.duck1.nick='Quack';__T.LIB.find(x=>x.id==='c-duck1').nick='Quack';const s=__T.cap();s.name='Quack';s.colors.box='#2F62DB';__T.app(s)}"); g.wait_for_timeout(1500); g.click('#planBtn'); g.wait_for_timeout(1500)
    for i,k in enumerate(['bambu','orca','creality','snapmaker']):
        g.evaluate("k=>{const s=[...document.querySelectorAll('#modal select')].find(x=>[...x.options].some(o=>o.value===k));s.value=k;s.dispatchEvent(new Event('change',{bubbles:true}))}",k); g.wait_for_timeout(900)
        g.locator('#modal .mpanel').screenshot(path=O+f'plan{i}.png')
    print(bad(e)); b.close()
