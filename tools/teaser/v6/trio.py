import sys,os,math; sys.path.insert(0,'/home/claude/vid3'); os.chdir('/home/claude/vid3'); from studio import *; from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/claude/vid6'); from cams import *
B={'Taro':({},'#F9C22B',None),'Pebble':({},'#2FC4B8','scales'),'Bluebell':(CAT,'#F4F4F2','ribbed')}
with sync_playwright() as p:
  for who in sys.argv[1:]:
    b,g,e=studio(p,who); col,box,tex=B[who]
    g.evaluate(ST,{'colors':dict(col,box=box,texture=box,name='#1D1E22' if who!='Pebble' else '#F4F4F2'),'name':who,'boxShape':{'shape':'classic'},'texture':{'on':bool(tex),'kind':tex or 'ribbed','depth':'bold'}}); g.wait_for_timeout(5000); g.evaluate("()=>{__K.ready();__K.size(1920,1080);__K.lit(1.2,.3,.85,.36,.36,48,48)}")
    X,Z,f=POS[who]; q=math.radians(f)
    for nm,fn in(('LOGO',LOGO),('END',END)):
        D=f'/home/claude/vid6/g/{nm}_{who}'; os.makedirs(D,exist_ok=True)
        for i in range(N[nm]):
            c=fn(i/30); dx,dz=c['x']-X,c['z']-Z; c.update(x=dx*math.cos(q)-dz*math.sin(q),z=dx*math.sin(q)+dz*math.cos(q),az=c['az']-f)
            open(f'{D}/{i:04d}.webp','wb').write(base64.b64decode(g.evaluate('c=>__K.solo(c,.95)',c))); open(f'{D}/s{i:04d}.png','wb').write(base64.b64decode(g.evaluate('c=>__K.sh(c)',c)))
        print(who,nm,flush=True)
    b.close()
