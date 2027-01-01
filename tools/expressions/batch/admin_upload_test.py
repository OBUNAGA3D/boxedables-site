import sys; sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
import harness as H
with sync_playwright() as p:
    b,g,e=H.open_page(p,'/home/claude/boxedables-site/src/customizer.html',1400,1000,seed=H.SEED.replace("window.__FAKE.STORE.characters=","window.BX_ADMINS={list:()=>Promise.resolve([])};window.__FAKE.STORE.characters="))
    g.click('#btnAdmin'); g.wait_for_timeout(800); g.evaluate("()=>document.querySelector('.admnavb[data-sec=characters]').click()"); g.wait_for_timeout(1500)
    print(g.evaluate("()=>[...document.querySelectorAll('.admbody input[type=file]')].map(i=>[i.id,i.accept,i.multiple,i.parentNode.textContent.trim().slice(0,60)])"))
    g.locator('.admbody input[type=file]').first.set_input_files('/mnt/user-data/outputs/Sheep_Boxedables.3mf'); g.wait_for_timeout(9000); g.screenshot(path='up1.png')
    nx=lambda:(g.evaluate("()=>[...document.querySelectorAll('.admbody button')].filter(x=>x.offsetParent&&/^Next/.test(x.textContent.trim()))[0].click()"),g.wait_for_timeout(1800))
    txt=lambda:g.evaluate("()=>{const a=document.querySelector('.admbody').innerText;return a.slice(a.indexOf('Publish')+7,a.indexOf('Publish')+1500)}")
    nx(); print('CHECK',txt()[:700]); nx(); g.screenshot(path='up3.png')
    N=['Eye whites','Pupils','Wool','Face','Eyelids','Ears','Horns','Hooves','Nose','Irises']
    I=g.locator('.admbody input[type=text],.admbody input:not([type])'); vis=[i for i in range(I.count()) if I.nth(i).is_visible()]; print('inputs',len(vis),[I.nth(i).input_value() for i in vis])
    for k,i in enumerate(vis[:10]): I.nth(i).fill(N[k]); I.nth(i).blur()
    g.wait_for_timeout(600); g.screenshot(path='up3.png'); print(g.evaluate("()=>[...document.querySelectorAll('.admbody input[type=checkbox],.admbody [role=switch]')].filter(x=>x.offsetParent).map(x=>[x.getAttribute('aria-label')||x.parentNode.textContent.trim().slice(0,30),x.checked??x.getAttribute('aria-checked')])"))
    nx(); g.screenshot(path='up4.png'); print('DETAILS',txt()[:500])
    nx(); g.screenshot(path='up5.png'); print('PUBLISH',txt()[:900])
    for n in (0,1): g.locator('.admbody input[type=checkbox]')
    g.evaluate("()=>[...document.querySelectorAll('.admbody button')].find(x=>/Publish to the library/.test(x.textContent)).click()"); g.wait_for_timeout(9000); print(g.evaluate("()=>Object.entries(__FAKE.STORE.characters).map(x=>[x[0],x[1].name,x[1].published])"))
    g.locator('#fxManyFile').set_input_files(['/home/claude/faces/out/Sheep %s.3mf'%n for n in('Sleepy','Angry','Surprised','Side-eye','Asleep')]); g.wait_for_timeout(26000); print(g.evaluate("()=>{const a=document.querySelector('.admbody').innerText,i=a.indexOf('Add expressions');return a.slice(i,i+1300)}")); print([x for x in e if '404' not in x][:3]); b.close()
