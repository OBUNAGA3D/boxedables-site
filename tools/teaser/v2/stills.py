import os; from studio import *; from playwright.sync_api import sync_playwright
os.makedirs('w',exist_ok=True); C=dict(az=28,el=33,d=205,x=0,y=17,z=0,fov=24); H=dict(az=0,el=11,d=205,x=0,y=18,z=0,fov=24)
def save(g,n,c,lit):
    g.evaluate("()=>{"+lit+"}"); open(f'w/{n}.png','wb').write(base64.b64decode(g.evaluate('c=>__K.solo(c)',c))); open(f'w/s_{n}.png','wb').write(base64.b64decode(g.evaluate('c=>__K.sh(c)',c)))
DK="__K.lit(1.2,.22,.9,.26,.32,48,45)"
V={'Taro':[({},'#F9C22B',None,'Taro'),({'slot3':'#4CB7A5','slot5':'#F7E3BF','slot4':'#8fd4c8'},'#FF7E9E','quilted','Coco'),({'slot3':'#EDA25A','slot5':'#F7E3BF','slot4':'#c97a35'},'#2F62DB','waves','Mango')],
'Pebble':[({},'#2FC4B8','scales','Pebble'),({'slot3':'#C9CDD3','slot5':'#8b9099','slot6':'#5A7197'},'#E5484D',None,'Boulder'),({'slot3':'#7E9A5B','slot5':'#566b3c','slot6':'#566b3c'},'#F7E3BF','bamboo','Moss')],
'Bluebell':[(CAT,'#F4F4F2','ribbed','Bluebell'),(dict(CAT,slot3='#F2B544',slot5='#cf9430'),'#01948C','honeycomb','Honey'),(dict(CAT,slot3='#33363d',slot5='#22242a'),'#B28CFF',None,'Midnight')]}
with sync_playwright() as p:
    for who in V:
        b,g,e=studio(p,who)
        for i,(col,box,tex,nm) in enumerate(V[who]):
            g.evaluate(ST,{'colors':dict(col,box=box,texture=box,name='#1D1E22' if box in('#F9C22B','#F4F4F2','#F7E3BF') else '#F4F4F2'),'name':nm,'boxShape':{'shape':'rounded' if i%2 else 'classic'},'texture':{'on':bool(tex),'kind':tex or 'ribbed','depth':'bold'}}); g.wait_for_timeout(4500); g.evaluate("()=>{__K.ready();__K.size(1000,1000)}"); save(g,f'{who}{i}',C,DK)
            if i==0:
                g.evaluate("()=>__K.size(1200,1200)")
                for a,t in ((-24,'L'),(0,'C'),(24,'R')): save(g,f'h_{who}{t}',dict(H,az=a),DK)
        if who=='Taro':
            for i,box in enumerate(['#2FC4B8','#F9C22B','#7A4CC9','#FF7E9E','#2F62DB']):
                g.evaluate(ST,{'colors':dict(box=box,name='#1D1E22' if i==1 else '#F4F4F2'),'name':'Soon','texture':{'on':False},'boxShape':{'shape':'classic'}}); g.wait_for_timeout(1800); g.evaluate("()=>{__K.HIDE[0]=true;__K.sw().visible=false;__K.ready();__K.size(1000,1000)}"); save(g,f'soon{i}',C,DK); g.evaluate("()=>{__K.HIDE[0]=false;__K.sw().visible=true}")
        b.close()
print('stills done',flush=True)
