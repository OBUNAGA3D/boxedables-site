import sys,base64,time
sys.path.insert(0,'/home/claude/work')
from harness import open_page
s=open('/home/claude/work/adm.html',encoding='utf-8').read(); a="  // ---------- account, save, share, gallery ----------"; assert s.count(a)==1
s=s.replace(a,"""  window.__K = { T: THREE, scene: scene, camera: camera, renderer: renderer, model: model, ground: ground, light: light, placeLight: placeLight, get S() { return S; }, get LIB() { return LIB; }, key: key, fill: fill, rim: rim, hemi: hemi, controls: controls, get HIDE() { return HIDE; },
    plate: function () { return plate; }, parse: function (b) { return BX.parse3MF(b); }, thumb: makeThumb, select: selectChar, cap: captureState, apply: applyState, color: setColor, see: setSeeInside, get AO() { return AO; },
    press: function (v) { press = v * CLICK_REST; placeChar(); }, lift: function (v) { applyLift(v); }, applyHide: applyHide, get CLAW() { return CLAW; }, get LIFT() { return LIFT; }, setLift: function (v) { liftTarget = v; applyLift(v); }, sw: function () { return switchMat; }, get TEX() { return TEXTURES; } };
"""+a)
b="  (function loop() {\n    if (SHELF.open)"; assert s.count(b)==1; s=s.replace(b,"  (function loop() {\n    if (window.__stop) return;\n    if (SHELF.open)")
open('/home/claude/work/studio.html','w',encoding='utf-8').write(s)
FILES={'Taro':('c-hippo','Hippo','/mnt/user-data/uploads/e8eae383-Hippo_Boxedables.3mf'),'Pebble':('c-rhino','Rhino','/mnt/user-data/uploads/5fb9c44e-Rhino_Boxedables.3mf'),'Bluebell':('c-cat','Cat','/mnt/user-data/uploads/41caf578-Cat_Boxedables.3mf')}
ENG=r"""()=>{const K=window.__K,T=K.T,R=K.renderer;window.__stop=true;
 K.ready=()=>{const p=K.plate();if(p)p.visible=false;K.ground.material.opacity=K.shadow??.34;if(K.AO)K.AO.now();};
 K.size=(w,h)=>{R.setPixelRatio(1);R.setSize(w,h,false);K.camera.aspect=w/h;K.camera.updateProjectionMatrix()};
 // az degrees from the front, el degrees up, d distance (mm), tx ty tz target, fov, roll
 K.cam=c=>{const a=c.az*Math.PI/180,e=c.el*Math.PI/180,C=K.camera;C.fov=c.fov||24;C.position.set(c.x+Math.sin(a)*Math.cos(e)*c.d,c.y+Math.sin(e)*c.d,c.z+Math.cos(a)*Math.cos(e)*c.d);C.up.set(0,1,0);C.lookAt(c.x,c.y,c.z);if(c.sx||c.sy)C.setViewOffset(R.domElement.width,R.domElement.height,-(c.sx||0),-(c.sy||0),R.domElement.width,R.domElement.height);else C.clearViewOffset();C.updateProjectionMatrix()};
 K.box=()=>{const b=new T.Box3();K.S.parts.forEach(p=>{if(p.mesh.visible)b.expandByObject(p.mesh)});return [b.min.toArray(),b.max.toArray()]};
 // soft floor shadow on its own, small, to be blurred later
 K.sh=c=>{const w=R.domElement.width,h=R.domElement.height,ms=[];K.scene.traverse(o=>{if(o.isMesh&&o!==K.ground&&o.material){[].concat(o.material).forEach(m=>{if(!ms.some(a=>a[0]===m))ms.push([m,m.colorWrite,m.depthWrite])})}});ms.forEach(a=>{a[0].colorWrite=false;a[0].depthWrite=false});K.ground.visible=true;K.ground.material.opacity=1;K.size(640,360);const cc=Object.assign({},c);if(c.sx)cc.sx=c.sx/3;if(c.sy)cc.sy=c.sy/3;K.cam(cc);R.render(K.scene,K.camera);const u=R.domElement.toDataURL('image/png').split(',')[1];ms.forEach(a=>{a[0].colorWrite=a[1];a[0].depthWrite=a[2]});K.size(w,h);return u};
 K.solo=(c,q)=>{K.cam(c);K.applyHide();K.ground.visible=false;R.render(K.scene,K.camera);return R.domElement.toDataURL(q?'image/webp':'image/png',q||undefined).split(',')[1]};
 K.tog=(l,on)=>{const b=document.querySelector('[role=switch][aria-labelledby='+l+']');if((b.getAttribute('aria-checked')==='true')!==on)b.click()};
 K.lit=(k,f,r,h,env,dir,ht)=>{K.light.dir=dir??35;K.light.height=ht??50;K.placeLight();K.key.intensity=k;K.fill.intensity=f;K.rim.intensity=r;K.hemi.intensity=h;K.scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.envMapIntensity!=null)o.material.envMapIntensity=o.material.metalness>.6?1.35:env})};
 K.recol=(from,to)=>{let n=0;const f=new T.Color(from).convertSRGBToLinear(),own=new Set(K.S.parts.map(p=>p.mesh));K.model.parent.traverse(o=>{if(o.isMesh&&!own.has(o)&&o.material&&o.material.color){const c=o.material.color;if(Math.abs(c.r-f.r)+Math.abs(c.g-f.g)+Math.abs(c.b-f.b)<.02){c.set(to).convertSRGBToLinear();n++}}});return n};
 K.clock=0;K.pn=performance.now.bind(performance);
 K.sim=sec=>{const n=Math.round(sec*60);for(let i=0;i<n;i++){K.clock+=1000/60;K.CLAW.tick(K.clock)}};
 K.clawOn=()=>{K.clock=K.pn();performance.now=()=>K.clock;K.CLAW.setOn(true);K.sim(3)};
 K.cols=()=>{const own=new Set(K.S.parts.map(p=>p.mesh)),r={};K.model.parent.traverse(o=>{if(o.isMesh&&o.visible&&!own.has(o)&&o.material&&o.material.color){const h='#'+o.material.color.clone().convertLinearToSRGB().getHexString();r[h]=(r[h]||0)+1}});return r};
 K.shot=(c,q)=>{K.cam(c);K.applyHide();K.ground.material.opacity=K.shadow??.34;R.render(K.scene,K.camera);return R.domElement.toDataURL(q?'image/webp':'image/png',q||undefined).split(',')[1]};
}"""
def studio(p,who='Taro'):
    b,g,e=open_page(p,'/home/claude/work/studio.html',1440,900); g.set_default_timeout(300000)
    g.evaluate("()=>{var s=[...document.querySelectorAll('button')].find(x=>/^Skip$/.test(x.textContent.trim()));if(s)s.click()}")
    i,n,f=FILES[who]
    g.evaluate("([i,n,k,d])=>{var K=window.__K,bin=atob(d),u=new Uint8Array(bin.length);for(var j=0;j<bin.length;j++)u[j]=bin.charCodeAt(j);var parts=K.parse(u.buffer);var z={id:i,name:n,nick:k,theme:'Animals',parts:parts,order:1};z.thumb=K.thumb(parts);K.LIB.push(z);K.select(i)}",[i,n,who,base64.b64encode(open(f,'rb').read()).decode()])
    g.wait_for_timeout(2500); g.evaluate(ENG); return b,g,e

import io
from PIL import Image,ImageFilter
ST="(o)=>{const K=__K,s=K.cap();o=JSON.parse(JSON.stringify(o));Object.assign(s.colors,o.colors||{});delete o.colors;for(const k in o)s[k]=(o[k]&&typeof o[k]==='object')?Object.assign({},s[k],o[k]):o[k];K.apply(s);}"
def im(x): return Image.open(io.BytesIO(base64.b64decode(x))).convert('RGBA')
def comp(g,c,bg,size=(960,540)):
    a=im(g.evaluate('c=>__K.sh(c)',c)).getchannel('A').filter(ImageFilter.GaussianBlur(7)).resize((1920,1080)).point(lambda v:int(v*.5)); o=Image.new('RGBA',(1920,1080),bg); s=Image.new('RGBA',(1920,1080),(2,24,22,255)); s.putalpha(a); o.alpha_composite(s); o.alpha_composite(im(g.evaluate('c=>__K.solo(c)',c))); return o.convert('RGB').resize(size)
CAT={'slot3':'#6F9FD6','slot5':'#5B8AC2','slot8':'#FFFFFF'}
