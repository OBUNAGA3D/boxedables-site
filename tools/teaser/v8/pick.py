import sys; sys.path.insert(0,'/home/claude/vid7'); from ten import *
h=open('/home/claude/work/studio7.html',encoding='utf-8').read(); assert h.count('var size = 220, r = new')==1; open('/home/claude/work/studio8.html','w',encoding='utf-8').write(h.replace('var size = 220, r = new','var size = 520, r = new'))
import harness; SD.open_page=lambda p,f,*a:harness.open_page(p,'/home/claude/work/studio8.html',*a)
FIX={'Bluebell':{'446581':'#5C8CC4','35526E':'#4A78AE','F2FFF3':'#FFFFFF','FFF9EB':'#FFF9EB'},'Mallow':{'F8F1C7':'#F1F5F6','F6EFBA':'#F1F5F6','4097EC':'#1A1A17'}}
OUT='/home/claude/vid8/'
with sync_playwright() as p:
    b,g,e=studio(p,'Rocco')
    for w in ALL[1:]:
        i,n,f=FILES[w]
        g.evaluate("([i,n,k,d,o,fx])=>{var K=window.__K,bin=atob(d),u=new Uint8Array(bin.length);for(var j=0;j<bin.length;j++)u[j]=bin.charCodeAt(j);var parts=K.parse(u.buffer);parts.forEach(q=>{var h=String(q.filColor||'').replace('#','').slice(0,6).toUpperCase();if(fx[h])q.filColor=fx[h]});var z={id:i,name:n,nick:k,theme:'Animals',parts:parts,order:o};z.thumb=K.thumb(parts);K.LIB.push(z)}",[i,n,w,base64.b64encode(open(f,'rb').read()).decode(),ALL.index(w)+1,FIX.get(w,{})])
    print(g.evaluate("()=>__K.LIB.map(z=>[z.id,z.nick,z.name,!!z.thumb,z.order])"))
    c=g.context.new_cdp_session(g); c.send('Emulation.setDeviceMetricsOverride',dict(width=1440,height=900,deviceScaleFactor=2,mobile=False))
    g.evaluate("()=>{const x=[...document.querySelectorAll('button')].find(b=>/Browse all/.test(b.textContent));x.click()}"); g.wait_for_timeout(1200)
    print(g.evaluate("()=>[...document.querySelectorAll('.brwgrid .libtile')].slice(0,2).map(t=>t.outerHTML.replace(/data:image[^\"]*/g,'D')).join('\\n')+'\\n'+document.querySelector('.libtile.soon, .libtile:has(.ph)').outerHTML"))
    g.add_style_tag(content=".mpanel.wide{width:800px!important;max-width:800px!important}.brwtop,.brwlabel,.brwchips,.brwcount{display:none!important}.brwgrid{grid-template-columns:repeat(5,1fr)!important;gap:12px!important;padding:14px!important}.brwgrid .libtile{width:auto!important;transition:none!important}.brwgrid .libtile img,.brwgrid .libtile .ph{width:96px!important;height:96px!important}.brwgrid .libtile.soon .ph{font-size:52px!important;opacity:.85}")
    g.evaluate("()=>{const G=document.querySelector('.brwgrid'),q=[...document.querySelectorAll('.libtile')].find(t=>/More soon/.test(t.textContent));for(let i=0;i<5;i++)G.appendChild(q.cloneNode(true));document.activeElement&&document.activeElement.blur()}"); g.wait_for_timeout(400)
    for i in range(10):
        g.evaluate("i=>{const T=[...document.querySelectorAll('.brwgrid .libtile')];const on=T.find(t=>t.getAttribute('aria-selected')==='true'||t.getAttribute('aria-pressed')==='true');['aria-selected','aria-pressed'].forEach(a=>{if(on&&on.hasAttribute(a)){on.setAttribute(a,'false');T[i].setAttribute(a,'true')}});if(on&&on!==T[i]){const c=on.querySelector('.check,.tick,[class*=chk]');if(c)T[i].appendChild(c)}}",i); g.wait_for_timeout(250)
        g.locator('.mpanel.wide').screenshot(path=OUT+f'g/pick{i}.png')
    print(g.evaluate("()=>{const r=document.querySelector('.mpanel.wide').getBoundingClientRect();return [r.width,r.height,getComputedStyle(document.querySelector('.mpanel.wide')).borderRadius,[...document.querySelectorAll('.brwgrid .libtile')].map(t=>{const q=t.getBoundingClientRect();return [q.x-r.x,q.y-r.y,q.width,q.height].map(Math.round)})]}"))
