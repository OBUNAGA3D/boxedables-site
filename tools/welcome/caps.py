import sys,os,time; sys.path.insert(0,'/home/claude/work'); os.chdir('/home/claude/work'); O='/home/claude/land/cap/'; os.makedirs(O,exist_ok=True); sys.argv=['x','box.html']
from t_face import *
U='/mnt/user-data/uploads/'; F=[('mo','Mouse','Mochi','80adecb5-Mouse_Boxedables.3mf'),('fi','Shark','Finn','19e65f0b-Shark_Boxedables.3mf'),('ca','Cat','Bluebell','41caf578-Cat_Boxedables.3mf'),('ch','Chicken','Nugget','861b3d7e-Chicken_Boxedables.3mf'),('ta','Hippo','Taro','e8eae383-Hippo_Boxedables.3mf'),('cp','Capybara','Churro','567b6b9c-Capybara_Boxedables.3mf')]
SL={'mo':{},'fi':{'3':'#4A9BE8','4':'#3F8ADF','5':'#3F8ADF'},'ca':{'3':'#6F9FD6','5':'#5B8AC2','8':'#FFFFFF'},'ch':{},'ta':{},'cp':{}}
with sync_playwright() as p:
    b,g,e=start(p,1500,900,1)
    g.evaluate("()=>{__FAKE.STORE.characters.duck1.nick='Quack';__T.LIB.find(x=>x.id==='c-duck1').nick='Quack'}")
    for id,nm,nk,f in F:
        sl={str(i):dict({'name':n,'lock':False},**({'color':SL[id][str(i)]} if str(i) in SL[id] else {})) for i,n in enumerate(['Eye whites','Pupils','Fur','Details','Eyelids','Irises','Belly','Paws'],1)}
        g.evaluate("""([id,nm,nk,d,sl])=>{const A=__FAKE.ASSETS;A['f'+id]=d;const data={name:nm,nick:nk,theme:'Animals',slots:sl,colorable:['fur','details','belly'],asset:'f'+id,published:true,created:Date.now(),order:1,note:''};__FAKE.STORE.characters[id]=data;const s=atob(d),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);__T.add(id,data,u.buffer)}""",[id,nm,nk,base64.b64encode(open(U+f,'rb').read()).decode(),sl])
    print('loaded',flush=True)
    LK=[('c-duck1','Quack','#2F62DB','waves'),('c-mo','Mochi','#B28CFF','quilted'),('c-fi','Finn','#FF8A3D','scales'),('c-ca','Luna','#FF7E9E',None),('c-ch','Nugget','#E5484D','bricks'),('c-ta','Taro','#F9C22B','honeycomb'),('c-cp','Churro','#12908A','knitted'),('c-duck1','Kiwi','#A6D93B',None),('c-ca','Milo','#7A4CC9','waves'),('c-fi','Splash','#F7E3BF','bamboo')]
    st=g.evaluate("""(L)=>{const base=__T.cap(),C=__FAKE.STORE.community={},M=__FAKE.STORE['data/users/owner-uid']={};L.forEach((x,i)=>{__T.sel(x[0]);const s=JSON.parse(JSON.stringify(__T.cap()));s.name=x[1];s.colors.box=x[2];s.colors.texture=x[2];s.texture=Object.assign({},s.texture,{on:!!x[3],kind:x[3]||'ribbed',depth:'bold'});const d={title:x[1],state:s,created:Date.now()-i*36e5,by:i%3?'m'+i:'owner-uid',likes:Array.from({length:(i*7)%11},(_,k)=>'z'+k)};C['c'+i]=d;M['d'+i]=Object.assign({},d,{by:'owner-uid'})});__FAKE.notify();return Object.keys(C).length}""",LK); print(st,flush=True)
    g.evaluate("()=>__T.sel('c-duck1')"); g.wait_for_timeout(1500)
    g.evaluate("()=>document.getElementById('btnGallery').click()"); g.wait_for_timeout(4000)
    g.evaluate("()=>{if(document.getElementById('shFindBtn').getAttribute('aria-expanded')==='true')document.getElementById('shFindBtn').click()}")
    for n in range(10):
        g.wait_for_timeout(30000); g.screenshot(path=O+'shelf.png')
    print('mine',flush=True)
    g.evaluate("()=>[...document.querySelectorAll('#shelf button')].find(b=>b.textContent.trim()==='Community').click()")
    for n in range(10):
        g.wait_for_timeout(30000); g.screenshot(path=O+'comm.png')
    print(bad(e)); b.close()
