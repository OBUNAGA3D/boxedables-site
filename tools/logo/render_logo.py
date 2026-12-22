import cv2,numpy as np,json,math,sys
from playwright.sync_api import sync_playwright
K=4
al=cv2.imread('/mnt/user-data/uploads/d2f839be-image.png',-1)[...,3]
al=cv2.copyMakeBorder(al,6,6,6,6,cv2.BORDER_CONSTANT,value=0)
big=cv2.GaussianBlur(cv2.resize(al,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC),(0,0),3)
cs,hi=cv2.findContours((big>127).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
L=[]
for i,(c,h) in enumerate(zip(cs,hi[0])):
    if h[3]<0: L.append([c[:,0].astype(float)]+[cs[j][:,0].astype(float) for j in range(len(cs)) if hi[0][j][3]==i])
L.sort(key=lambda l:l[0][:,0].min()); assert len(L)==10
def smooth(p,n=9):
    q=np.vstack([p[-n:],p,p[:n]]);k=np.ones(n)/n;return np.stack([np.convolve(q[:,a],k,'same')[n:-n] for a in(0,1)],1)[::6]
def layout(stacked):
    rows=[L[:5],L[5:]] if stacked else [L]; out=[]
    for r,row in enumerate(rows):
        x=0; ws=[l[0][:,0].max()-l[0][:,0].min() for l in row]; gap=50; tot=sum(ws)+gap*(len(row)-1)
        for i,l in enumerate(row):
            cx=(l[0][:,0].max()+l[0][:,0].min())/2; cy=(big.shape[0])/2; t=(x+ws[i]/2)/tot*2-1
            big_=1.0+(.10*t*t if not stacked else .04*(1 if (i+r)%2 else 0)); an=math.radians([-3,2.5,-2,3,-2.5][i%5] if not stacked else [-4,3,-2,3,4][i])
            dy=(-46*(1-t*t) if not stacked else -34*(1-t*t))+(8 if i%2 else -8)+r*800
            ox=-tot/2+x+ws[i]/2; R=np.array([[math.cos(an),-math.sin(an)],[math.sin(an),math.cos(an)]])
            out.append([(smooth(p)-[cx,cy])*big_@R.T+[ox,dy] for p in l]); x+=ws[i]+gap
    return out
def polys(mask,ox,oy,mn=60):
    c,h=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); r=[]
    for i in range(len(c)):
        if h[0][i][3]<0 and len(c[i])>mn: r.append([(smooth(c[i][:,0].astype(float))+[ox,oy]).round(1).tolist()]+[(smooth(c[j][:,0].astype(float))+[ox,oy]).round(1).tolist() for j in range(len(c)) if h[0][j][3]==i and len(c[j])>mn])
    return r
def data(st):
    A=layout(st); al=np.vstack([p for l in A for p in l]); mn=al.min(0)-160; sz=(al.max(0)-mn+160).astype(int); m=np.zeros((sz[1],sz[0]),np.uint8)
    for l in A:
        t=np.zeros_like(m); cv2.fillPoly(t,[np.round(p-mn).astype(np.int32) for p in l],255); m|=t
    e=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    out=cv2.dilate(m,e(42)); out=cv2.morphologyEx(out,cv2.MORPH_CLOSE,e(30)); out=cv2.drawContours(out,cv2.findContours(out,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],-1,255,-1)
    inn=cv2.erode(m,e(26)); sh=np.zeros_like(inn); sh[20:,9:]=inn[:-20,:-9]; g=cv2.bitwise_and(inn,cv2.bitwise_not(sh)); g=cv2.morphologyEx(g,cv2.MORPH_OPEN,e(5))
    return {'letters':[[p[::1].round(1).tolist() for p in l] for l in A],'plate':polys(out,*mn),'gloss':polys(g,*mn,120)}
html='''<body style="margin:0;background:transparent"><script src="http://local.test/three.js"></script><script>
var D=__D__,O=__O__,W=O.w,H=O.h,r=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});r.setClearColor(0,0);r.setSize(W,H);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.outputEncoding=THREE.sRGBEncoding;document.body.appendChild(r.domElement);
var s=new THREE.Scene(),G=new THREE.Group();s.add(G);function C(h){return new THREE.Color(h).convertSRGBToLinear()}
function shp(p){function v(q){return q.map(function(a){return new THREE.Vector2(a[0]/100,-a[1]/100)})}var S=new THREE.Shape(v(p[0]));for(var i=1;i<p.length;i++)S.holes.push(new THREE.Path(v(p[i])));return S}
function ex(p,z,d,b,m){var g=new THREE.ExtrudeGeometry(shp(p),{depth:d,bevelEnabled:true,bevelThickness:b,bevelSize:b*.8,bevelOffset:-b*.8,bevelSegments:6,curveSegments:1});var o=new THREE.Mesh(g,m);o.position.z=z;o.castShadow=o.receiveShadow=true;G.add(o);return o}
var dark=new THREE.MeshPhysicalMaterial({color:C('#073a36'),roughness:1,clearcoat:0,reflectivity:0}),teal=new THREE.MeshPhysicalMaterial({color:C('#14958c'),roughness:.4,clearcoat:.5});
D.plate.forEach(function(p){ex(p,-1.35,1.45,.12,dark)});
D.letters.forEach(function(p){
  var b=new THREE.Box2();p[0].forEach(function(a){b.expandByPoint(new THREE.Vector2(a[0]/100,-a[1]/100))});
  var o=ex(p,-.35,1.0,.24,[new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.32,clearcoat:.8,clearcoatRoughness:.2}),new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.35,clearcoat:.6})]),g=o.geometry,P=g.attributes.position,c=new Float32Array(P.count*3),N=g.attributes.normal,t=C(O.top),m=C(O.mid),lo=C(O.low),sd=C(O.side),q=new THREE.Color();
  for(var i=0;i<P.count;i++){var k=(P.getY(i)-b.min.y)/(b.max.y-b.min.y);q.copy(lo).lerp(t,k);var f=Math.min(1,Math.max(0,(P.getZ(i)-1.0)/.12));var z=sd.clone().lerp(q,f);c[i*3]=z.r;c[i*3+1]=z.g;c[i*3+2]=z.b}
  g.setAttribute('color',new THREE.BufferAttribute(c,3))});
D.gloss.forEach(function(p){var m=new THREE.Mesh(new THREE.ShapeGeometry(shp(p)),new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:O.gl}));m.position.z=.905;G.add(m)});
s.add(new THREE.HemisphereLight('#ffffff',O.gnd,.66));var L=new THREE.DirectionalLight('#fff6e0',.55);L.position.set(-6,14,18);L.castShadow=true;L.shadow.mapSize.set(4096,4096);L.shadow.bias=-.002;L.shadow.radius=4;var a=L.shadow.camera;a.left=-40;a.right=40;a.top=30;a.bottom=-30;s.add(L);var F=new THREE.DirectionalLight('#8fe8ff',.22);F.position.set(10,-6,8);s.add(F);
var bb=new THREE.Box3().setFromObject(G),ce=bb.getCenter(new THREE.Vector3());G.position.sub(ce);var piv=new THREE.Group();piv.add(G);s.add(piv);piv.rotation.set(O.rx,O.ry,0);
var cam=new THREE.PerspectiveCamera(26,W/H,.1,500),wd=bb.max.x-bb.min.x,hh=bb.max.y-bb.min.y;cam.position.z=Math.max(wd/2/Math.tan(13*Math.PI/180)/(W/H),hh/2/Math.tan(13*Math.PI/180))*1.13;
r.render(s,cam);document.title='ok'</script>'''
sets={'white':dict(top='#ffffff',mid='#f4fbfb',low='#7ccbd9',side='#1c9d94',gl=.9,gnd='#7fc7c0'),'yellow':dict(top='#ffe836',mid='#ffd02e',low='#ff7f0a',side='#d9601a',gl=.75,gnd='#c79a5a')}
import re
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for st in(0,1):
        d=json.dumps(data(st)); w,h=(3000,800) if not st else (2200,1500)
        for n,o in sets.items():
            o=dict(o,w=w,h=h,rx=-.2,ry=.1 if not st else .16); pg=b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:print(e)); pgh=html.replace('__D__',d).replace('__O__',json.dumps(o))
            pg.route('**/*',lambda r:r.fulfill(path='/home/claude/work/node_modules/three/build/three.min.js') if 'three.js' in r.request.url else r.fulfill(body=pgh,content_type='text/html'))
            pg.goto('http://local.test/'); pg.wait_for_function("document.title=='ok'",timeout=120000); f='Boxedables 3D logo %s%s.png'%(n,' stacked' if st else ''); pg.screenshot(path=f,omit_background=True); pg.close()
            im=Image.open(f); x=im.getbbox(); im.crop((x[0]-20,x[1]-20,x[2]+20,x[3]+20)).save(f)
    b.close()
bg=Image.open('/mnt/user-data/uploads/775ec9f6-image.jpg').convert('RGB').resize((1920,1080)); W=Image.new('RGB',(1920,1500),'#4aa8ee'); y=20
for n in('white','yellow'):
    i=Image.open('Boxedables 3D logo %s.png'%n); i.thumbnail((1250,400)); W.paste(i,(20,y),i); j=Image.open('Boxedables 3D logo %s stacked.png'%n); j.thumbnail((560,400)); W.paste(j,(1310,y),j); y+=410
t=[]
for n in('white','yellow'):
    q=bg.copy(); i=Image.open('Boxedables 3D logo %s stacked.png'%n); i.thumbnail((600,420)); q.paste(i,(30,25),i); t.append(q.resize((950,534)))
W.paste(t[0],(5,900));W.paste(t[1],(965,900));W.save('logo_check.png')
