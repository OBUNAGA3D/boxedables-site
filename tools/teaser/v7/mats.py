import sys,os,time; sys.path.insert(0,'/home/claude/vid4'); import base64; import cams; from cams import *
from cams import *
from playwright.sync_api import sync_playwright
src=open('/home/claude/vid4/wt.py').read().split("if __name__")[0].replace("/vid4'))","/vid7'))").replace('world.html','mat.html'); exec(src)

AL=['Rocco','Mochi','Nugget','Taro','Pebble','Bluebell','Churro','Peanut','Mallow','Finn']
SIDE=dict(Rocco='#C42F34',Mochi='#7A4CC9',Nugget='#E0601A',Taro='#E09A00',Pebble='#5A7197',Bluebell='#E2447A',Churro='#5E9A12',Peanut='#E09A00',Mallow='#5A2FA8',Finn='#2F62DB')
def sv(n,b): os.makedirs(os.path.dirname('g/'+n),exist_ok=True); open('g/'+n+'.webp','wb').write(base64.b64decode(b))
with sync_playwright() as p:
    b,g,er=page(p); go=lambda n,o,c,w=2560:(g.evaluate('o=>build(o)',o),sv(n,g.evaluate('([c,w])=>snap([c,w])',[c,w])))
    go('M/P',{},P); go('M/Q',{},cams.Q); go('M/OPEN',dict(w=300,h=260,z=20),OPEN); go('M/CLK',dict(w=230,h=150),CLK); go('M/END',dict(w=360,h=210,z=-14),END)
    for n in AL: go('N/'+n,dict(only=1,text=[dict(s=n.upper(),h=36,w=172,y=48,az=-14,z=-46,side=SIDE[n])]),P)
    for nm,o in(('SW',{}),('E1',{}),('E2',{}),('E3',dict(w=420,z=-85,x=25)),('PR',{})):
        g.evaluate('o=>build(o)',o)
        for f in range(FR[nm]): sv(f'M/{nm}/{f:04d}',g.evaluate('([c,w])=>snap([c,w])',[getattr(cams,nm)(f/30),1920]))
    # the long board of the line-up glides at one calm speed
    g.evaluate('o=>build(o)',dict(w=2200,h=120,x=500))
    for f in range(80): sv(f'M/NEW/{f:04d}',g.evaluate('([c,w])=>snap([c,w])',[dict(az=0,el=33,d=1140,x=(960-(330-560*f/30))/6.77,y=62,z=0,fov=8,sx=0,sy=0),1920]))
    print('mats done',er[:2])
