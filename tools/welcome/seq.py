import sys; sys.path.insert(0,'/home/claude/vid7'); part=sys.argv[1]; from ten import *
D='/home/claude/land/q/'; FD='/home/claude/duck/out/'; Q='/mnt/user-data/uploads/d4b1af97-Duck_Boxedables.3mf'; N=900
FILES['Peanut']=('c-ele','Elephant',U+'57aae541-Elephant_Boxedables.3mf')
BASE=dict(az=-16,el=13,d=262,x=0,y=35,z=0,fov=20)
BX.update(Quack=('#2F62DB','waves',0,LT),Rocco=('#F9C22B',None,1,DARK),Mochi=('#B28CFF','quilted',1,LT),Finn=('#FF8A3D','scales',0,LT),Nugget=('#E5484D','bricks',0,LT),Taro=('#FF7E9E',None,0,LT),Pebble=('#A6D93B','ribbed',0,DARK),Bluebell=('#F7E3BF','bamboo',1,DARK),Churro=('#12908A','scales',0,LT),Peanut=('#F9C22B','honeycomb',1,DARK),Mallow=('#7A4CC9','waves',0,LT))
OR={'slot4':'#F37D2C'}; COL['Quack']=OR
e=lambda t:t*t*(3-2*t)
def snap(g,n,c=BASE,w=N):
    g.evaluate("([w,h])=>__K.size(w,h)",[w,w]); open(D+n+'.webp','wb').write(base64.b64decode(g.evaluate('c=>__K.solo(c,.95)',c)))
def run(key,who,file,f):
    FILES[key]=(FILES.get(who,('c-duck','Duck',0))[0],FILES.get(who,('c-duck','Duck',0))[1],file) if file else FILES[key]; BX[key]=BX[who]; COL[key]=COL.get(who,{})
    with sync_playwright() as p: b,g,er=studio(p,key); f(g); print(key,[x for x in er if '404' not in x][:2],flush=True); b.close()
UP=lambda g:g.evaluate("()=>{__K.press(1);__K.press(0)}")
def liftcam(t): u=e(t); return dict(BASE,el=13+27*u,az=-16+12*u,d=262+20*u,y=35+3*u)
if part=='test':
    def f(g):
        st(g,'Quack',name='Quack'); UP(g); snap(g,'t0')
        for i,v in enumerate((.35,.7,1)): g.evaluate("v=>__K.setLift(v)",v*46); snap(g,f't{i+1}',liftcam(v))
        g.evaluate("()=>__K.setLift(0)"); UP(g); snap(g,'t4',dict(BASE,az=130)); snap(g,'t5',dict(BASE,az=250))
    run('Quack','Quack',Q,f)
if part=='seq':
    def f(g):
        st(g,'Quack',name='Quack'); UP(g); snap(g,'up'); g.evaluate("()=>__K.press(1)"); snap(g,'dn'); UP(g)
        for i in range(48): snap(g,f's{i:02d}',dict(BASE,az=-16-360*i/48))
        g.evaluate("()=>{const m=__K.sw();m.opacity=1;m.transparent=false;m.color.set('#9BF3EA').convertSRGBToLinear();m.depthWrite=true;m.needsUpdate=true}")
        for i in range(26): t=i/25; g.evaluate("v=>__K.setLift(v)",e(t)*LM); snap(g,f'l{i:02d}',liftcam(t))
    LM=33.0; run('Quack','Quack',Q,f)
    for n in('Sleepy','Angry','Surprised','Side-eye','Asleep'): run(n,'Quack',f'{FD}Duck {n}.3mf',lambda g:(st(g,n,name='Quack'),UP(g),snap(g,'f'+n)))
if part=='mix':
    def f(g):
        for i,n in enumerate(['Quac','Qu','','Lu','Luna']): st(g,'Quack',name=n or ' '); UP(g); snap(g,f'n{i}')
        for i,(c,n) in enumerate([('#2F62DB',LT),('#FF7E9E',LT),('#A6D93B',DARK),('#7A4CC9',LT),('#E5484D',LT)]):
            for j,t in enumerate(['waves','bricks','honeycomb','knitted',None]): st(g,'Quack',box=c,tex=t,name='Luna',nc=n); UP(g); snap(g,f'm{i}{j}')
    run('Quack','Quack',Q,f)
if part=='blink':
    C2=dict(az=-16,el=13,d=200,x=0,y=26,z=0,fov=20)
    for w in ALL: run(w+'Z',w,f'/home/claude/faces/out/{w} Asleep.3mf',lambda g:(st(g,w+'Z',name=w),UP(g),snap(g,'z'+w,C2,760)))
if part=='extra':
    def f(g):
        tg=lambda i:g.evaluate("i=>{const t=document.getElementById(i);t.click();return t.getAttribute('aria-checked')}",i)
        st(g,'Quack',name='Quack'); UP(g); print(tg('dbToggle')); g.wait_for_timeout(4000); g.evaluate("()=>{__K.ready();__K.lit(1.2,.3,.85,.36,.36,48,48)}"); print(g.evaluate("()=>__K.box()"))
        pass
        print(tg('dbToggle'),tg('stToggle')); g.wait_for_timeout(4000); g.evaluate("()=>{__K.ready();__K.lit(1.2,.3,.85,.36,.36,48,48)}"); g.evaluate("()=>__K.scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.map&&o.material.transparent)o.visible=false})")
        for k,(x,a) in enumerate(((118,-22),)): snap(g,f'st{k}',dict(az=a,el=34,d=440,x=x,y=16,z=0,fov=20),1000)
    run('Quack','Quack',Q,f)
