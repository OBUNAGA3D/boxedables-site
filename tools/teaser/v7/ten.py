import sys,os,math; sys.path.insert(0,'/home/claude/vid3'); sys.path.insert(0,'/home/claude/vid7'); os.chdir('/home/claude/vid3')
import studio as SD; from studio import *; from playwright.sync_api import sync_playwright
_h=open('/home/claude/work/studio.html',encoding='utf-8').read(); _a='return BX.parse3MF(b);'; assert _h.count(_a)==1
open('/home/claude/work/studio7.html','w',encoding='utf-8').write(_h.replace(_a,"var r=BX.parse3MF(b);window.__pp=r;return r.filter?r.filter(function(p){return !/note|switch/i.test([p.group,p.name,p.groupName].join(' '))}):r;"))
_op=SD.open_page; SD.open_page=lambda p,f,*a:_op(p,'/home/claude/work/studio7.html',*a)
U='/mnt/user-data/uploads/'
FILES.update({'Rocco':('c-kong','Gorilla',U+'d367193b-KingKong_Boxedables.3mf'),'Nugget':('c-chick','Chicken',U+'861b3d7e-Chicken_Boxedables.3mf'),'Mochi':('c-mouse','Mouse',U+'80adecb5-Mouse_Boxedables.3mf'),'Finn':('c-shark','Shark',U+'19e65f0b-Shark_Boxedables.3mf'),'Mallow':('c-bear','Polar Bear',U+'21a93837-Polar_Bear_Boxedables.3mf'),'Churro':('c-capy','Capybara',U+'567b6b9c-Capybara_Boxedables.3mf'),'Peanut':('c-ele','Elephant',U+'affa9e26-Boxedable-Elephant-Clicker-Peanut-Character.3mf')})
ALL=['Rocco','Mochi','Nugget','Taro','Pebble','Bluebell','Churro','Peanut','Mallow','Finn']
DARK='#1D1E22'; LT='#F4F4F2'
# box color, texture, rounded, name color
BX={'Rocco':('#E5484D','bricks',0,LT),'Mochi':('#B28CFF','quilted',1,LT),'Nugget':('#FF8A3D','ribbed',0,LT),'Taro':('#F9C22B',None,0,DARK),'Pebble':('#F7E3BF','bamboo',0,DARK),'Bluebell':('#FF7E9E',None,1,LT),'Churro':('#A6D93B','scales',0,DARK),'Peanut':('#F9C22B','honeycomb',1,DARK),'Mallow':('#7A4CC9','waves',0,LT),'Finn':('#F4F4F2','ribbed',0,DARK)}
COL={'Bluebell':CAT,'Mallow':{'slot3':'#F1F5F6','slot7':'#F1F5F6','slot5':'#1A1A17'},'Finn':{'slot3':'#4A9BE8','slot4':'#3F8ADF','slot5':'#3F8ADF'}}
def st(g,who,cols=None,box=None,tex='=',rnd=None,name=None,nc=None,wait=None):
    b,t,r,n=BX[who]; b=box or b; t=t if tex=='=' else tex; r=r if rnd is None else rnd
    g.evaluate(ST,{'colors':dict(COL.get(who,{}),**(cols or {}),box=b,texture=b,name=nc or n),'name':name or who,'boxShape':{'shape':'rounded' if r else 'classic'},'texture':{'on':bool(t),'kind':t or 'ribbed','depth':'bold'}})
    g.wait_for_timeout(wait or(4500 if t else 2200)); g.evaluate("()=>{__K.ready();__K.lit(1.2,.3,.85,.36,.36,48,48)}")
def save(g,path,c,w=2560,h=1440):
    g.evaluate("([w,h])=>__K.size(w,h)",[w,h]); os.makedirs(os.path.dirname(path),exist_ok=True); d,b=os.path.split(path)
    open(f'{d}/{b}.webp','wb').write(base64.b64decode(g.evaluate('c=>__K.solo(c,.95)',c))); open(f'{d}/s{b}.png','wb').write(base64.b64decode(g.evaluate('c=>__K.sh(c)',c)))
def at(c,pos):
    X,Z,f=pos; q=math.radians(f); dx,dz=c['x']-X,c['z']-Z; return dict(c,x=dx*math.cos(q)-dz*math.sin(q),z=dx*math.sin(q)+dz*math.cos(q),az=c['az']-f)
