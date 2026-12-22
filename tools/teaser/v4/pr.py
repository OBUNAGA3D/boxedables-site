# a character printed layer by layer, with a nozzle riding on top
import os,math; from studio import *; from playwright.sync_api import sync_playwright
cz=lambda u:max(0,min(1,u)); eo=lambda u,p=3:1-(1-cz(u))**p; L=lambda a,b,u:a+(b-a)*u; os.makedirs('r4/PR',exist_ok=True)
with sync_playwright() as p:
    b,g,e=studio(p,'Taro'); g.evaluate(ST,{'colors':{'box':'#F9C22B','name':'#1D1E22'}}); g.wait_for_timeout(1800)
    g.evaluate("""()=>{const K=__K,T=K.T;K.ready();K.size(1920,1080);K.renderer.localClippingEnabled=true;K.pl=new T.Plane(new T.Vector3(0,-1,0),0);K.model.traverse(o=>{if(o.isMesh)[].concat(o.material).forEach(m=>{m.clippingPlanes=[K.pl];m.side=T.DoubleSide;m.needsUpdate=true})});
     const G=new T.Group(),st=new T.MeshStandardMaterial({color:0xdfe7ea,metalness:.9,roughness:.25,envMapIntensity:1.3}),gd=new T.MeshStandardMaterial({color:0xffb52e,metalness:.7,roughness:.3,envMapIntensity:1.2}),dk=new T.MeshStandardMaterial({color:0x10201f,roughness:.5});const a=(ge,m,x,y,z)=>{const q=new T.Mesh(ge,m);q.position.set(x,y,z);G.add(q);return q};a(new T.CylinderGeometry(2.6,.7,5,24),gd,0,2.5,0);a(new T.CylinderGeometry(4.2,4.2,4,6),gd,0,7,0);a(new T.BoxGeometry(15,14,13),dk,0,16,0);a(new T.BoxGeometry(15.4,3,13.4),new T.MeshBasicMaterial({color:0x2fe0cf}),0,15,0);a(new T.CylinderGeometry(3,3,16,20),st,0,30,0);K.noz=G;K.rail=a(new T.CylinderGeometry(1.6,1.6,320,16),st,0,20,-9);K.rail.rotation.z=Math.PI/2;K.scene.add(G);const hot=new T.PointLight(0xffc060,2.2,60);G.add(hot);__K.lit(1.25,.25,1.1,.3,.36,48,45)}""")
    for f in range(36):
        t=f/30; u=f/35; h=44.5*(1-(1-cz(t/.98))**1.35); done=cz((t-.98)/.2)
        g.evaluate("([h,x,z,up])=>{const K=__K;K.pl.constant=h;K.noz.position.set(x,h+.4+up*70,z)}",[h if done==0 else 60,17*math.sin(t*41),11*math.sin(t*27+1),done**2])
        c=dict(az=L(34,8,eo(u,1.6)),el=L(14,9,u),d=L(196,172,eo(u,1.6)),x=0,y=22,z=0,fov=26,sx=290,sy=0)
        open(f'r4/PR/{f:04d}.webp','wb').write(base64.b64decode(g.evaluate('c=>__K.solo(c,.95)',c))); open(f'r4/PR/s{f:04d}.png','wb').write(base64.b64decode(g.evaluate('c=>__K.sh(c)',c)))
    print('PR done',[x for x in e if '404' not in x][:3])
