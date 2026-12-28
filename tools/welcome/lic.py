import sys,base64; sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
from harness import open_page
with sync_playwright() as p:
    b,g,e=open_page(p,'/home/claude/work/lt.html')
    r=g.evaluate("async()=>{var c=await window.__LC()({lic:'BXC-1234-5678',end:Date.now()+3e10,type:'commercial',start:Date.now()},'Your Shop',''); c=c.canvas||c; return c.toDataURL('image/png')}"); open('cap/lic.png','wb').write(base64.b64decode(r.split(',')[1])); b.close()
from PIL import Image
Image.open('cap/lic.png').convert('RGBA').resize((1000,571),3).save('site/img/lic.webp',quality=86,method=6)
