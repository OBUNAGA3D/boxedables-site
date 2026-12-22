import sys,os,time; sys.path.insert(0,'/home/claude/vid8'); sys.path.insert(0,'/home/claude/vid4'); import base64; import cams8 as cams; from cams8 import *
from cams8 import *
from playwright.sync_api import sync_playwright
src=open('/home/claude/vid4/wt.py').read().split("if __name__")[0].replace("/vid4'))","/vid9'))").replace('world.html','mat.html'); exec(src)

AL=['Rocco','Mochi','Nugget','Taro','Pebble','Bluebell','Churro','Peanut','Mallow','Finn']
SIDE=dict(Rocco='#C42F34',Mochi='#7A4CC9',Nugget='#E0601A',Taro='#E09A00',Pebble='#5A7197',Bluebell='#E2447A',Churro='#5E9A12',Peanut='#E09A00',Mallow='#5A2FA8',Finn='#2F62DB')
def sv(n,b): os.makedirs(os.path.dirname('g/'+n),exist_ok=True); open('g/'+n+'.webp','wb').write(base64.b64decode(b))
with sync_playwright() as p:
    b,g,er=page(p); go=lambda n,o,c,w=2560:(g.evaluate('o=>build(o)',o),sv(n,g.evaluate('([c,w])=>snap([c,w])',[c,w])))
    B=dict(w=240,h=270,z=45); mv=lambda n,c:dict(c,sx=c.get('sx',0)+SH[n][0],sy=c.get('sy',0)+SH[n][1])
    go('M/Q',B,dict(cams.Q,sx=-430,sy=-135)); g.evaluate('o=>build(o)',B)
    for f in range(46): sv(f'M/SW/{f:04d}',g.evaluate('([c,w])=>snap([c,w])',[mv('SW',SW(f/30)),1920]))
