import sys; sys.path.insert(0,'/home/claude/vid7'); part=sys.argv[1]; from ten import *
import json
_p='/home/claude/work/studio7.html'; _t=open(_p,encoding='utf-8').read(); _a="  window.__K = { T: THREE,"; assert _t.count(_a)==1
_t=_t.replace(_a,"  window.__X = { get ST() { return ST; }, stRender: function () { stRender(); }, get st() { return stGroup; }, get slots() { return stSlotsG; }, get DB() { return DB; }, dbRender: function () { dbRender(); }, get db() { return dbGroup; }, lid: function () { return dbLid; }, sheet: function () { return dbSheet; }, cradle: function () { return dbCradle; }, get model() { return model; } };\n"+_a); open('/home/claude/work/studio8.html','w',encoding='utf-8').write(_t)
from harness import open_page as _hp
import studio as SD
SD.open_page=lambda p,f,*a:_hp(p,'/home/claude/work/studio8.html',*a)
O='/home/claude/land/k/'; FD='/home/claude/duck/out/'; Q='/mnt/user-data/uploads/d4b1af97-Duck_Boxedables.3mf'
W0,H0=1100,1150; CAM=dict(az=-24,el=24,d=462,x=0,y=48,z=0,fov=20)
FILES['Peanut']=('c-ele','Elephant',U+'57aae541-Elephant_Boxedables.3mf')
FILES['Sheep']=('c-sheep','Sheep','/mnt/user-data/outputs/Sheep_Boxedables.3mf'); BX['Sheep']=('#7FD8A8','knitted',0,LT)
BX.update(Quack=('#2F62DB','waves',0,LT),Rocco=('#F9C22B',None,1,DARK),Mochi=('#B28CFF','quilted',1,LT),Finn=('#FF8A3D','scales',0,LT),Nugget=('#E5484D','bricks',0,LT),Taro=('#FF7E9E',None,0,LT),Pebble=('#A6D93B','ribbed',0,DARK),Bluebell=('#F7E3BF','bamboo',1,DARK),Churro=('#12908A','scales',0,LT),Peanut=('#F9C22B','honeycomb',1,DARK),Mallow=('#7A4CC9','waves',0,LT))
COL['Quack']={'slot4':'#F37D2C'}; e=lambda t:t*t*(3-2*t)
INIT="""()=>{const K=__K,T=K.T,X=__X;
 X.catch=()=>{const p=K.plate();if(!X.pm){X.pm=p.material;X.sm=new T.ShadowMaterial({opacity:.36})}return p};
 X.board=(on)=>{const p=X.catch();p.scale.set(X.ps,1,X.ps);p.position.x=0;p.position.z=0;p.visible=true;p.material=on?X.pm:X.sm;if(on){X.pm.opacity=1;X.pm.depthWrite=true;if(X.pm.map)X.pm.map.anisotropy=16}K.ground.visible=false};
 X.setp=()=>{const p=X.catch();p.geometry.computeBoundingBox();X.ps=52/p.geometry.boundingBox.max.x};
 X.shadow=()=>{const c=K.key.shadow.camera;c.left=-120;c.right=120;c.top=150;c.bottom=-120;c.near=1;c.far=700;c.updateProjectionMatrix();K.key.shadow.mapSize.set(4096,4096);if(K.key.shadow.map){K.key.shadow.map.dispose();K.key.shadow.map=null}};
 X.ren=(c,on,ang)=>{const hid=[];if(on)K.scene.children.forEach(o=>{if(o.visible&&o!==K.plate()&&!o.isLight){hid.push(o);o.visible=false}});ang=ang||0;K.light.dir=48+ang;K.light.height=52;K.placeLight();X.shadow();const cc=Object.assign({},c,{az:c.az+ang});K.cam(cc);if(c.ext){const E=c.ext;K.renderer.setSize(E[2],E[3],false);K.camera.aspect=1100/1150;K.camera.setViewOffset(1100,1150,E[0],E[1],E[2],E[3])}else K.renderer.setSize(1100,1150,false);K.applyHide();X.board(on);if(ang&&!on)X.catch().rotation.y=ang*Math.PI/180;else X.catch().rotation.y=0;K.renderer.render(K.scene,K.camera);hid.forEach(o=>o.visible=true);return K.renderer.domElement.toDataURL('image/webp',.96).split(',')[1]};
 X.setp()}"""
def init(g):
    g.evaluate("([w,h])=>{__K.size(w,h)}",[W0,H0]); g.evaluate(INIT)
def shot(g,n,c=CAM,on=False,ang=0): open(O+n+'.webp','wb').write(base64.b64decode(g.evaluate("([c,o,a])=>__X.ren(c,o,a)",[c,on,ang])))
def run(key,who,file,f):
    FILES[key]=(FILES.get(who,('c-duck','Duck',0))[0],FILES.get(who,('c-duck','Duck',0))[1],file) if file else FILES[key]; BX[key]=BX[who]; COL[key]=COL.get(who,{})
    with sync_playwright() as p: b,g,er=studio(p,key); init(g); f(g); print(key,[x for x in er if '404' not in x][:2],flush=True); b.close()
UP=lambda g:g.evaluate("()=>{__K.press(1);__K.press(0);__X.setp()}")
def stl(g,who,**k): st(g,who,**k); UP(g); g.evaluate("()=>__K.size(%d,%d)"%(W0,H0))
HAND="""async (d)=>{const K=__K,T=K.T,X=__X;const b=s=>{const x=atob(s),u=new Uint8Array(x.length);for(let i=0;i<x.length;i++)u[i]=x.charCodeAt(i);return u.buffer};const V=new Float32Array(b(d.v)),N=new Float32Array(b(d.nn));const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(d.n*3),3));g.setAttribute('normal',new T.BufferAttribute(new Float32Array(d.n*3),3));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(b(d.uv)),2));g.setIndex(new T.BufferAttribute(new Uint32Array(b(d.f)),1));
 const tx=await Promise.all(d.tex.map(s=>new Promise((r,q)=>{const i=new Image();i.onload=()=>{const t=new T.Texture(i);t.flipY=false;t.anisotropy=16;t.needsUpdate=true;r(t)};i.onerror=q;i.src=s})));tx[0].encoding=T.sRGBEncoding;
 const mat=new T.MeshPhysicalMaterial({map:tx[0],normalMap:tx[1],roughnessMap:tx[2],metalness:0,roughness:1,envMapIntensity:.35,color:new T.Color(.98,1.02,1.1)});mat.normalScale.set(2.4,2.4);const m=new T.Mesh(g,mat);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;const G=new T.Group();G.add(m);X.hm=mat;
 const w=new T.Vector3(...d.wrist),n=new T.Vector3(...d.dir).normalize();
 const prof=[[29,44],[33,43],[36.5,45],[38,50],[38,64],[36.5,68],[34.5,70],[36,76],[39,110],[46,300]].map(p=>new T.Vector2(p[0],p[1]));const c=new T.Mesh(new T.LatheGeometry(prof,96),new T.MeshPhysicalMaterial({color:new T.Color('#12908A').convertSRGBToLinear(),roughness:.75,envMapIntensity:.3,side:T.DoubleSide}));c.scale.set(1.0,1,.86);c.castShadow=true;c.frustumCulled=false;c.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),n);c.position.copy(w);G.add(c);
 K.scene.add(G);X.G=G;X.pose=(o)=>{o=Math.max(0,Math.min(1,o))*4;const i=Math.min(3,Math.floor(o)),t=o-i,a=g.attributes.position.array,q=g.attributes.normal.array,A=i*d.n*3,B=A+d.n*3;for(let k=0;k<d.n*3;k++){a[k]=V[A+k]*(1-t)+V[B+k]*t;q[k]=N[A+k]*(1-t)+N[B+k]*t}g.attributes.position.needsUpdate=true;g.attributes.normal.needsUpdate=true};X.pose(0)}"""
MOVE="""(y)=>{const X=__X,K=__K;if(X.my===undefined)X.my=X.model.position.y;const sw=0;X.model.position.y=X.my+y;K.model.updateMatrixWorld(true)}"""
DBX="""(o)=>{const X=__X,K=__K,T=K.T;if(!X.dk){X.dk=X.model.children.filter(c=>c!==X.db).map(c=>[c,c.position.clone()]);X.dl=X.lid().position.clone();X.ds=X.sheet().position.clone()}
 const up=new T.Vector3(0,0,1).applyQuaternion(X.db.quaternion);X.dk.forEach(a=>a[0].position.copy(a[1]).addScaledVector(up,o.duck));X.lid().position.z=X.dl.z+o.lid;X.sheet().position.z=X.ds.z+o.sheet;X.sheet().material.opacity=o.so||.26;X.db.traverse(m=>{m.castShadow=m.isMesh&&m!==X.sheet()});X.model.updateMatrixWorld(true)}"""
def dbon(g,body,lid): g.evaluate("([b,l])=>{const X=__X;X.DB.on=true;X.DB.body=b;X.DB.lid=l;X.dbRender();__K.ready();__K.lit(1.2,.3,.85,.36,.36,48,48)}",[body,lid]); g.wait_for_timeout(300)
def stset(g,o): g.evaluate("""(o)=>{const X=__X,K=__K,T=K.T;Object.assign(X.ST,{on:true,gap:3,wall:2.4,depth:14,stem:true},o);X.stRender();X.st.position.set(0,.02,0);X.model.visible=false;K.ready();X.slots.traverse(m=>{if(m.isMesh&&m.material&&m.material.map&&m.material.transparent&&m.renderOrder===2)m.visible=false});X.chars=X.slots.children.filter(c=>c.type==='Group'&&c.userData.onSwitch);X.st.updateMatrixWorld(true)}""",o); g.wait_for_timeout(200)
def lib(g,who):
    i,n,f=FILES[who]; g.evaluate("([i,n,k,d,c])=>{var K=window.__K,bin=atob(d),u=new Uint8Array(bin.length);for(var j=0;j<bin.length;j++)u[j]=bin.charCodeAt(j);var parts=K.parse(u.buffer);parts.forEach(p=>{const h=c['slot'+p.slot];if(h)p.filColor=h});K.LIB.push({id:i,name:n,nick:k,theme:'Animals',parts:parts,order:1})}",[i,n,who,base64.b64encode(open(f,'rb').read()).decode(),COL.get(who,{})])
if part=='test':
    def f(g):
        stl(g,'Quack',name='Quack'); print(g.evaluate("()=>[__K.box(),new __K.T.Box3().setFromObject(__K.plate()).max.toArray(),__K.model===__X.model]"))
        shot(g,'board',on=True); shot(g,'t0'); shot(g,'t1',ang=90)
        g.evaluate(HAND,json.load(open('/home/claude/hand/hand2.json'))); g.evaluate("()=>{__X.G.position.y=__K.box()[0][1]}"); shot(g,'t2')
        g.evaluate(MOVE,48); g.evaluate("()=>{__X.G.position.y+=48}"); shot(g,'t3'); g.evaluate(MOVE,0); g.evaluate("()=>{__X.pose(1);__X.G.position.y-=30}"); shot(g,'t4')
        g.evaluate("()=>{__X.G.visible=false;__K.setLift(33)}"); shot(g,'t5')
    run('Quack','Quack',Q,f)

if part=='test2':
    def f(g):
        stl(g,'Quack',name='Quack'); shot(g,'board',on=True); dbon(g,'#FF8A3D','#F7E3BF'); g.evaluate(DBX,dict(duck=52,lid=112,sheet=60)); shot(g,'t0'); g.evaluate(DBX,dict(duck=0,lid=0,sheet=0)); shot(g,'t1')
        g.evaluate("()=>{__X.DB.on=false;__X.dbRender()}")
        for w in('Mochi','Finn','Bluebell'): lib(g,w)
        stset(g,dict(count=4,tpl='rounded',color='#6EC6FF',slots=['c-duck','c-mouse','c-shark','c-cat'])); print(g.evaluate("()=>__X.chars.length")); shot(g,'t2')
        stset(g,dict(count=4,tpl='fence',color='#FF7E9E',acc='#F4F4F2')); shot(g,'t3'); stset(g,dict(count=4,tpl='egg',color='#F7E3BF',acc='#F9C22B')); shot(g,'t4'); stset(g,dict(count=4,tpl='keycap',color='#7A4CC9',acc='#F9C22B')); shot(g,'t5')
    run('Quack','Quack',Q,f)

EX=dict(CAM,ext=[-150,-750,1400,1900])
if part=='A':
    def f(g):
        stl(g,'Quack',name='Quack'); shot(g,'board',on=True); shot(g,'up'); g.evaluate("()=>__K.press(1)"); shot(g,'dn'); UP(g)
        for i in range(36): shot(g,f'r{i:02d}',ang=-i*10)
        for i in range(22):
            t=i/21; c=dict(CAM,el=24+15*e(t),y=48+4*e(t)); g.evaluate("v=>__K.setLift(v)",31*e(t)); shot(g,f'l{i:02d}',c); shot(g,f'b{i:02d}',c,on=True)
        g.evaluate("()=>__K.setLift(0)"); UP(g); g.evaluate(HAND,json.load(open('/home/claude/hand/hand2.json')))
        for i in range(44):
            t=i/43; y=46*(1-e(min(1,t/.5))); op=e(max(0,min(1,(t-.52)/.16))); aw=max(0,(t-.6)/.4); up=5*op+175*aw*aw*(1.6-.6*aw)
            g.evaluate(MOVE,y); g.evaluate("([y,x,z,o])=>{__X.G.position.set(x,y,z);__X.pose(o)}",[y+up,-10*aw-1.5*op,-18*aw,op*(1-.5*aw)]); shot(g,f'h{i:02d}',EX)
    run('Quack','Quack',Q,f)
    for n in('Sleepy','Angry','Surprised','Side-eye','Asleep'): run(n,'Quack',f'{FD}Duck {n}.3mf',lambda g:(stl(g,n,name='Quack'),shot(g,'f'+n)))
if part=='B':
    def f(g):
        for i,n in enumerate(['Quac','Qu','','Lu','Luna']): stl(g,'Quack',name=n or ' '); shot(g,f'n{i}')
        for i,(c,n) in enumerate([('#2F62DB',LT),('#FF7E9E',LT),('#A6D93B',DARK),('#7A4CC9',LT),('#E5484D',LT)]):
            for j,t in enumerate(['waves','bricks','honeycomb','knitted',None]): stl(g,'Quack',box=c,tex=t,name='Luna',nc=n); shot(g,f'm{i}{j}')
        stl(g,'Quack',name='Quack'); dbon(g,'#FF8A3D','#F7E3BF'); c=lambda v:max(0,min(1,v))
        for i in range(34): t=i/33; g.evaluate(DBX,dict(duck=62*(1-e(c(t/.42))),sheet=78*(1-e(c((t-.34)/.34))),lid=100*(1-e(c((t-.64)/.34))))); shot(g,f'd{i:02d}')
        for i,(a,b) in enumerate([('#12908A','#F9C22B'),('#7A4CC9','#FF7E9E'),('#F4F4F2','#2F62DB')]): dbon(g,a,b); g.evaluate(DBX,dict(duck=0,lid=0,sheet=0)); shot(g,f'dv{i}')
    run('Quack','Quack',Q,f)
if part=='C':
    def f(g):
        stl(g,'Quack',name='Quack')
        for w in('Mochi','Finn','Bluebell'): lib(g,w)
        S4=dict(count=4,tpl='rounded',tex='none',color='#6EC6FF',slots=['c-duck','c-mouse','c-shark','c-cat']); stset(g,S4)
        for n,k in enumerate((2,3,0,1)):
            for j,h in enumerate((74,50,30,14,4,0)):
                g.evaluate("([k,h,o])=>{const X=__X;X.chars.forEach((c,i)=>{if(c._z===undefined)c._z=c.position.z;const at=o.indexOf(i),me=o.indexOf(k);c.visible=at<=me;c.position.z=c._z+(i===k?h:0)});X.st.updateMatrixWorld(true)}",[k,h,[2,3,0,1]]); shot(g,f't{n}{j}')
        g.evaluate("()=>__X.chars.forEach(c=>c.visible=false)"); shot(g,'te')
        for i,o in enumerate([dict(tpl='keycap',color='#7A4CC9',acc='#F9C22B'),dict(tpl='fence',color='#FF7E9E',acc='#F4F4F2'),dict(tpl='egg',color='#F7E3BF',acc='#F9C22B'),dict(tpl='crate',tex='planks',color='#C98A4B',acc='#F7E3BF'),dict(tpl='classic',tex='hearts',color='#FFB59E',acc='#E5484D')]): stset(g,dict(S4,**o)); shot(g,f'tv{i}')
    run('Quack','Quack',Q,f)
    for w in ALL:
        run(w,w,None,lambda g:(stl(g,w,name=w),shot(g,'c'+w),g.evaluate("()=>__K.press(1)"),shot(g,'p'+w)))
        run(w+'Z',w,f'/home/claude/faces/out/{w} Asleep.3mf',lambda g:(stl(g,w+'Z',name=w),shot(g,'z'+w)))

if part=='H':
    def f(g):
        stl(g,'Quack',name='Quack'); g.evaluate(HAND,json.load(open('/home/claude/hand/hand2.json')))
        for i in range(21,44):
            t=i/43; y=46*(1-e(min(1,t/.5))); op=e(max(0,min(1,(t-.52)/.16))); aw=max(0,(t-.6)/.4); up=5*op+175*aw*aw*(1.6-.6*aw)
            g.evaluate(MOVE,y); g.evaluate("([y,x,z,o])=>{__X.G.position.set(x,y,z);__X.pose(o)}",[y+up,-10*aw-1.5*op,-18*aw,op*(1-.5*aw)]); shot(g,f'h{i:02d}',EX)
    run('Quack','Quack',Q,f)

if part=='L':
    def f(g):
        stl(g,'Quack',name='Quack')
        for i in range(22):
            t=i/21; c=dict(CAM,el=24+13*e(t),y=48+2*e(t),d=462+70*e(t)); g.evaluate("v=>__K.setLift(v)",31*e(t)); g.evaluate("()=>{const m=__K.sw();m.opacity=1;m.transparent=false;m.color.set('#9BF3EA').convertSRGBToLinear();m.depthWrite=true;m.needsUpdate=true}"); shot(g,f'l{i:02d}',c); shot(g,f'b{i:02d}',c,on=True)
    run('Quack','Quack',Q,f)

if part=='T':
    def f(g):
        stl(g,'Quack',name='Quack'); shot(g,'zz_b',on=True); g.evaluate(HAND,json.load(open('/home/claude/hand/hand2.json')))
        for i,(y,o) in enumerate([(46,0),(0,0),(0,1)]): g.evaluate(MOVE,y); g.evaluate("([y,o])=>{__X.G.position.set(0,y,0);__X.pose(o)}",[y,o]); shot(g,f'zz{i}',EX)
    run('Quack','Quack',Q,f)

# ---- every moving part as frames for the two videos: v/hand_000.png, v/show_000.png (made by vid.py)
import os; V='/home/claude/land/v/'; os.makedirs(V,exist_ok=True)
def sv(g,n,c=CAM,on=False,ang=0): open(V+n+'.webp','wb').write(base64.b64decode(g.evaluate("([c,o,a])=>__X.ren(c,o,a)",[c,on,ang])))
cl=lambda v:max(0,min(1,v))
if part=='V1':
    def f(g):
        stl(g,'Quack',name='Quack'); g.evaluate(HAND,json.load(open('/home/claude/hand/hand2.json')))
        n=160
        for i in range(n):
            t=i/(n-1); y=46*(1-e(min(1,t/.5))); op=e(cl((t-.53)/.17)); aw=max(0,(t-.62)/.38); up=6*op+190*aw*aw*(1.6-.6*aw)
            g.evaluate(MOVE,y); g.evaluate("([y,x,z,o])=>{__X.G.position.set(x,y,z);__X.pose(o)}",[y+up,-12*aw,-20*aw,op*(1-.35*aw)]); sv(g,f'h{i:03d}',EX)
    run('Quack','Quack',Q,f)
if part=='V2':
    def f(g):
        stl(g,'Quack',name='Quack')
        for i in range(72): sv(g,f'r{i:03d}',ang=-i*5)
        for i in range(36):
            t=i/35; c=dict(CAM,el=24+13*e(t),y=48+2*e(t),d=462+70*e(t)); g.evaluate("v=>__K.setLift(v)",31*e(t)); g.evaluate("()=>{const m=__K.sw();m.opacity=1;m.transparent=false;m.color.set('#9BF3EA').convertSRGBToLinear();m.depthWrite=true;m.needsUpdate=true}"); sv(g,f'l{i:03d}',c); sv(g,f'b{i:03d}',c,on=True)
    run('Quack','Quack',Q,f)
LOW=dict(CAM,el=9,y=46)   # the display box is seen from lower down, or the lid hides the eyes
mixc=lambda a,b,t:{k:a[k]+(b[k]-a[k])*t for k in a}
if part=='V3':
    def f(g):
        stl(g,'Quack',name='Quack'); dbon(g,'#FF8A3D','#F7E3BF')
        for i in range(56): t=i/55; c=mixc(CAM,LOW,e(cl(t/.34))); g.evaluate(DBX,dict(duck=62*(1-e(cl(t/.42))),sheet=78*(1-e(cl((t-.34)/.34))),lid=100*(1-e(cl((t-.64)/.34))))); sv(g,f'd{i:03d}',c); sv(g,f'bd{i:03d}',c,on=True)
        shot(g,'d33',LOW); shot(g,'boardlow',LOW,on=True)
        for i,(a,b) in enumerate([('#12908A','#F9C22B'),('#7A4CC9','#FF7E9E'),('#F4F4F2','#2F62DB')]): dbon(g,a,b); g.evaluate(DBX,dict(duck=0,lid=0,sheet=0)); shot(g,f'dv{i}',LOW)
        g.evaluate("()=>{__X.DB.on=false;__X.dbRender()}")
        for w in('Mochi','Finn','Bluebell'): lib(g,w)
        stset(g,dict(count=4,tpl='rounded',tex='none',color='#6EC6FF',slots=['c-duck','c-mouse','c-shark','c-cat']))
        g.evaluate("()=>__X.chars.forEach(c=>c.visible=false)")
        for i in range(12): c=mixc(LOW,CAM,e(i/11)); sv(g,f't{i:03d}',c); sv(g,f'bt{i:03d}',c,on=True)   # the camera comes back up over the empty tray
        for n,k in enumerate((2,3,0,1)):
            for q in range(11):
                g.evaluate("([k,h,o])=>{const X=__X;X.chars.forEach((c,i)=>{if(c._z===undefined)c._z=c.position.z;const at=o.indexOf(i),me=o.indexOf(k);c.visible=at<=me;c.position.z=c._z+(i===k?h:0)});X.st.updateMatrixWorld(true)}",[k,78*(1-e(q/10)),[2,3,0,1]]); sv(g,f't{12+n*11+q:03d}')
    run('Quack','Quack',Q,f)
CW='/mnt/user-data/outputs/'
FILES['Domino']=('c-cow','Cow',CW+'Cow_Boxedables.3mf'); BX['Domino']=('#E5484D','planks',0,LT)
if part=='DOM':
    import time
    def f(g):
        t=time.time(); stl(g,'Domino',name='Domino'); print('set',time.time()-t); t=time.time(); shot(g,'cDomino'); print('shot',time.time()-t); g.evaluate("()=>__K.press(1)"); shot(g,'pDomino')
    run('Domino','Domino',None,f)
    run('DominoZ','Domino','/home/claude/land/faces/Cow Asleep.3mf',lambda g:(stl(g,'DominoZ',name='Domino'),shot(g,'zDomino')))
if part=='DT':
    def f(g):
        stl(g,'Quack',name='Quack'); dbon(g,'#FF8A3D','#F7E3BF'); g.evaluate(DBX,dict(duck=0,lid=0,sheet=0))
        for i,(el,az,y,d) in enumerate([(24,-24,48,462),(14,-24,46,462),(9,-24,46,462),(5,-22,46,462)]):
            c=dict(CAM,el=el,az=az,y=y,d=d); shot(g,f'zzt{i}',c,on=True); shot(g,f'zzu{i}',c)
    run('Quack','Quack',Q,f)
if part=='SZ':
    run('Quack','Quack',Q,lambda g:(st(g,'Quack',tex=None,name='Quack'),print('box',g.evaluate("()=>__K.box()"))))
if part=='SH':
    FILES['Sheep']=('c-sheep','Sheep','/mnt/user-data/outputs/Sheep_Boxedables.3mf'); BX['Sheep']=('#7FD8A8','knitted',0,LT)
    M="""(v)=>{const K=__K,T=K.T;K.press(v);K.model.updateMatrixWorld(true);const out={};K.S.parts.forEach((p,i)=>{if(!p.mesh.visible)return;const a=p.mesh.geometry.attributes.position,m=p.mesh.matrixWorld,w=new T.Vector3(),b=[];for(let k=0;k<a.count;k++){w.fromBufferAttribute(a,k).applyMatrix4(m);b.push(+w.x.toFixed(3),+w.y.toFixed(3),+w.z.toFixed(3))}out[i]={g:p.group,n:p.name||'',v:b}});return out}"""
    import numpy as np
    for w in sys.argv[2:]:
        def f(g):
            st(g,w,tex=None,name=' ',rnd=0)
            for v in(0,1):
                D=g.evaluate(M,v); bx=[np.array(d['v']).reshape(-1,3) for d in D.values() if d['n']=='Box']; ch=[np.array(d['v']).reshape(-1,3) for d in D.values() if d['n'] not in('Box','Latch','ClickerAttach','fixed-slot3','character','')]
                if not v and w==sys.argv[2]: print({(d['g'],d['n'][:14]) for d in D.values()})
                if not ch or len(ch)<5: print([d['n'] for d in D.values()])
                B=np.concatenate(bx); C=np.concatenate(ch); rim=B[:,1].max(); q=C[C[:,1]<rim]
                print(w,'pressed' if v else 'at rest','rim y',rim,'bottom',C[:,1].min().round(2),'inside box x',q[:,0].min().round(2),q[:,0].max().round(2),'front/back',q[:,2].max().round(2),q[:,2].min().round(2),'| box inner x/z',[sorted(set(np.round(B[(B[:,1]>rim-3)][:,k],1)))[::1][:3]+['..']+sorted(set(np.round(B[(B[:,1]>rim-3)][:,k],1)))[-3:] for k in(0,2)] if not v and w==sys.argv[2] else '')
        run(w,w,None,f)
if part=='SI':
    import numpy as np
    M="""(v)=>{const K=__K,T=K.T;K.press(v);K.model.updateMatrixWorld(true);return K.S.parts.map(p=>{const a=p.mesh.geometry.attributes.position,m=p.mesh.matrixWorld,w=new T.Vector3(),b=[];for(let k=0;k<a.count;k++){w.fromBufferAttribute(a,k).applyMatrix4(m);b.push(+w.x.toFixed(3),+w.y.toFixed(3),+w.z.toFixed(3))}return {n:p.name||'',vis:p.mesh.visible,v:b}})}"""
    for w in sys.argv[2:]:
        def f(g):
            st(g,w,tex=None,name=' ',rnd=0)
            for v in(0,1):
                D=[(d['n'],d['vis'],np.array(d['v']).reshape(-1,3)) for d in g.evaluate(M,v)]
                if not v: [print('   ',n,vis,len(a),a.min(0).round(1),a.max(0).round(1)) for n,vis,a in D if n in('character','fixed-slot3','ClickerAttach','','Box','Body') or len(a)>30000]
                C=np.concatenate([a for n,vis,a in D if n not in('Box','Latch','ClickerAttach') and vis]); q=C[C[:,1]<22.58]; print(w,'PRESSED' if v else 'REST','bottom',C[:,1].min().round(2),'x',q[:,0].min().round(2),q[:,0].max().round(2),'front/back',q[:,2].max().round(2),q[:,2].min().round(2))
        run(w,w,None,f)
if part=='SB':
    def f(g):
        st(g,'Sheep',name='Pretzel'); g.evaluate("()=>{__K.press(1);__K.press(0)}")
        import base64 as B
        g.evaluate("()=>__K.size(900,900)"); open('/home/claude/sheep/box0.png','wb').write(B.b64decode(g.evaluate("()=>__K.solo({az:-16,el:14,d:215,x:0,y:25,z:0,fov:20})"))); open('/home/claude/sheep/box1.png','wb').write(B.b64decode(g.evaluate("()=>__K.solo({az:140,el:22,d:215,x:0,y:25,z:0,fov:20})")))
        print(g.evaluate("()=>{const p=document.getElementById('planBtn')||[...document.querySelectorAll('button')].find(b=>/Print plan/.test(b.textContent));p.click();return p.textContent}")); g.wait_for_timeout(3500); print(g.evaluate("()=>{const m=document.getElementById('modal');return m.innerText.slice(0,900)}"))
    run('Sheep','Sheep',None,f)

def handat(g,t):
    y=46*(1-e(min(1,t/.5))); op=e(cl((t-.53)/.17)); aw=max(0,(t-.62)/.38); up=6*op+190*aw*aw*(1.6-.6*aw)
    g.evaluate(MOVE,y); g.evaluate("([y,x,z,o])=>{__X.G.position.set(x,y,z);__X.pose(o)}",[y+up,-12*aw,-20*aw,op*(1-.35*aw)])
if part=='HC':
    def f(g):
        stl(g,'Quack',name='Quack'); g.evaluate(HAND,json.load(open('/home/claude/hand/hand2.json')))
        for i in (0,30,45,60,70): handat(g,i/79); shot(g,f'hc{i:02d}',EX)
    run('Quack','Quack',Q,f)
