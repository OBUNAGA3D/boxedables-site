"""3D market stall for the "Start selling yours" section: stall.webp + three sets of goods, all seen by the same camera."""
import sys; PT=sys.argv[1]; sys.argv=['sc.py','none']; exec(open('/home/claude/land/sc.py').read())
D='/home/claude/land/st/'; os.makedirs(D,exist_ok=True); C=dict(az=0,el=11,d=1080,x=0,y=78,z=0,fov=20); EXT=[-190,0,1480,1150]
def out(g,n,off=(0,0,0),k=1.6):
    c=dict(C,x=C['x']-off[0],y=C['y']-off[1],z=C['z']-off[2],ext=EXT); g.evaluate("k=>{const X=__X;X.setp();X.ps*=k}",k)
    open(D+n+'.webp','wb').write(base64.b64decode(g.evaluate("c=>__X.ren(c,false,0)",c)))
STALL="""()=>{const K=__K,T=K.T,X=__X;X.model.visible=false;K.scene.children.forEach(o=>{if(!o.isLight&&o!==X.st)o.visible=false});const G=new T.Group();
 const M=(c,o)=>new T.MeshStandardMaterial(Object.assign({color:new T.Color(c).convertSRGBToLinear(),roughness:.7,envMapIntensity:.45},o||{}));
 const wood=(a,b,w,h,n)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');let r=7;const R=()=>(r=(r*16807)%2147483647)/2147483647;for(let i=0;i<n;i++){const y=i*h/n;g.fillStyle=i%2?a:b;g.fillRect(0,y,w,h/n);for(let k=0;k<26;k++){g.strokeStyle='rgba(70,32,8,'+(.05+R()*.1)+')';g.lineWidth=1+R()*3;const q=y+R()*h/n;g.beginPath();g.moveTo(0,q);g.bezierCurveTo(w*.3,q+R()*10-5,w*.6,q+R()*10-5,w,q+R()*8-4);g.stroke()}g.fillStyle='rgba(50,22,5,.55)';g.fillRect(0,y,w,4)}const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.encoding=T.sRGBEncoding;t.anisotropy=16;return t};
 const box=(w,h,d,r,m)=>{const s=new T.Shape(),x=w/2-r,y=h/2-r;s.moveTo(-x,-h/2);s.lineTo(x,-h/2);s.absarc(x,-y,r,-Math.PI/2,0);s.lineTo(w/2,y);s.absarc(x,y,r,0,Math.PI/2);s.lineTo(-x,h/2);s.absarc(-x,y,r,Math.PI/2,Math.PI);s.lineTo(-w/2,-y);s.absarc(-x,-y,r,Math.PI,Math.PI*1.5);const g=new T.ExtrudeGeometry(s,{depth:d-3,bevelEnabled:true,bevelThickness:1.5,bevelSize:1.5,bevelOffset:-1.5,bevelSegments:4,curveSegments:10});g.translate(0,0,-(d-3)/2);const u=g.attributes.uv,p=g.attributes.position;for(let i=0;i<u.count;i++)u.setXY(i,p.getX(i)/w+.5,(p.getY(i)+p.getZ(i))/h+.5);const e=new T.Mesh(g,m);e.castShadow=e.receiveShadow=true;return e};
 const add=(m,x,y,z)=>{m.position.set(x,y,z);G.add(m);return m};
 const w1=M('#FFFFFF',{map:wood('#F0BC82','#E6AE72',1024,512,5)}),w2=M('#FFFFFF',{map:wood('#D69A62','#CB8E55',1024,256,2)}),teal=M('#12908A'),cream=M('#FFF8EA'),dark=M('#0B4F4A');
 add(box(392,12,150,4,w2),0,-6.2,-12);add(box(372,62,132,3,w1),0,-42,-14);add(box(344,36,56,3,w2),0,18,-54);
 [-181,181].forEach(x=>add(box(11,228,11,3,w2),x,60,-80));[-181,181].forEach(x=>add(box(9,182,9,3,w2),x,85,48));add(box(352,136,4,2,dark),0,64,-86);
 // awning: stripes bent over a curve, scallops at the front
 const n=11,W=404,sw=W/n;for(let i=0;i<n;i++){const m=(i%2?cream:teal).clone();m.side=T.DoubleSide;const P=[],N=18,z0=-96,z1=74,yb=212,yf=172;const pos=[],idx=[];for(let k=0;k<=N;k++){const t=k/N,z=z0+(z1-z0)*t,y=yb-(yb-yf)*Math.pow(t,1.7)+Math.sin(t*Math.PI)*7;pos.push(-W/2+i*sw,y,z,-W/2+(i+1)*sw,y,z);if(k<N){const a=k*2;idx.push(a,a+2,a+1,a+1,a+2,a+3)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();const a=new T.Mesh(g,m);a.castShadow=a.receiveShadow=true;G.add(a);
  const s=new T.Shape();s.moveTo(-sw/2,0);s.lineTo(sw/2,0);s.lineTo(sw/2,-12);s.absarc(0,-12,sw/2,0,-Math.PI,true);s.lineTo(-sw/2,0);const v=new T.Mesh(new T.ExtrudeGeometry(s,{depth:2,bevelEnabled:false,curveSegments:24}),m);v.castShadow=v.receiveShadow=true;v.position.set(-W/2+(i+.5)*sw,yf+.5,73);G.add(v)}
 add(box(206,44,7,9,cream),0,-41,56);const rim=box(214,52,5,11,dark);add(rim,0,-41,54);
 // little lights
 for(let i=0;i<13;i++){const x=-168+i*28,b=new T.Mesh(new T.SphereGeometry(3.4,20,16),new T.MeshStandardMaterial({color:0xFFF0B0,emissive:0xFFC23A,emissiveIntensity:.9,roughness:.3}));b.position.set(x,126-Math.sin((i%4)/4*Math.PI)*6,-79);G.add(b)}
 K.scene.add(G);X.stall=G;X.shadow=()=>{const c=K.key.shadow.camera;c.left=-280;c.right=280;c.top=280;c.bottom=-280;c.near=1;c.far=900;c.updateProjectionMatrix();K.key.shadow.mapSize.set(4096,4096);if(K.key.shadow.map){K.key.shadow.map.dispose();K.key.shadow.map=null}};
 X.o2=X.board;X.board=()=>{X.o2(false);X.catch().visible=false};K.ground.visible=false}"""
if PT=='stall':
    def f(g): stl(g,'Quack',name=' '); g.evaluate(STALL); out(g,'stall')
    run('Quack','Quack',Q,f)
if PT=='one':   # characters with buyers' names, also inside display boxes
    N=[('Finn','Leo'),('Bluebell','Mia'),('Nugget','Emma'),('Taro','Zoe'),('Mochi','Noah'),('Peanut','Ella'),('Rocco','Max'),('Pebble','Sam'),('Churro','Ivy')]
    P=dict(Finn=(-140,0,16),Bluebell=(-70,0,16),Nugget=(0,0,16),Taro=(70,0,16),Mochi=(140,0,16),Peanut=(-105,36.2,-54),Rocco=(-35,36.2,-54),Pebble=(35,36.2,-54),Churro=(105,36.2,-54))
    DB=dict(Bluebell=((-118,0,4),'#7A4CC9','#FF7E9E'),Finn=((0,0,4),'#FF8A3D','#F7E3BF'),Mochi=((118,0,4),'#12908A','#F9C22B'),Rocco=((-59,36.2,-54),'#2F62DB','#F4F4F2'),Taro=((59,36.2,-54),'#F9C22B','#E5484D'))
    for w,n in N:
        def f(g):
            stl(g,w,name=n); out(g,'a_'+w,P[w])
            if w in DB: o,a,b=DB[w]; dbon(g,a,b); g.evaluate(DBX,dict(duck=0,lid=0,sheet=0)); out(g,'b_'+w,o)
        run(w,w,Q if w=='Quack' else None,f)
if PT=='set':
    def f(g):
        stl(g,'Quack',name='Quack')
        for w in('Mochi','Finn','Bluebell','Taro','Nugget'): lib(g,w)
        A=dict(count=4,tex='none'); 
        for n,o,p in(('c_1',dict(tpl='rounded',color='#6EC6FF',slots=['c-duck','c-mouse','c-shark','c-cat']),(-94,0,-4)),('c_2',dict(tpl='fence',color='#FF7E9E',acc='#F4F4F2',slots=['c-hippo','c-cat','c-chick','c-duck']),(94,0,-4)),('c_3',dict(tpl='keycap',color='#7A4CC9',acc='#F9C22B',slots=['c-mouse','c-chick','c-shark','c-hippo']),(0,36.2,-50))): stset(g,dict(A,**o)); out(g,n,p,1.9)
    run('Quack','Quack',Q,f)
