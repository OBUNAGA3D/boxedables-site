import sys,re,glob,zipfile,json; sys.path.insert(0,'/home/claude/duck')
import numpy as np, xml.etree.ElementTree as ET
from rend import *
NS='{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'; U='/mnt/user-data/uploads/'
FILES={'Rocco':'d367193b-KingKong_Boxedables.3mf','Mochi':'80adecb5-Mouse_Boxedables.3mf','Nugget':'861b3d7e-Chicken_Boxedables.3mf','Churro':'567b6b9c-Capybara_Boxedables.3mf','Peanut':'57aae541-Elephant_Boxedables.3mf','Mallow':'21a93837-Polar_Bear_Boxedables.3mf','Finn':'19e65f0b-Shark_Boxedables.3mf','Bluebell':'41caf578-Cat_Boxedables.3mf','Pebble':'5fb9c44e-Rhino_Boxedables.3mf','Taro':'e8eae383-Hippo_Boxedables.3mf','Cow':'../outputs/Cow_Boxedables.3mf','Sheep':'../outputs/Sheep_Boxedables.3mf'}
def loadc(n):
    z=zipfile.ZipFile(U+FILES[n]); cfg=z.read('Metadata/model_settings.config').decode(); col=json.loads(z.read('Metadata/project_settings.config'))['filament_colour']
    ob=cfg[:cfg.index('<part ')]; dfl=re.findall(r'key="extruder" value="(\d+)"',ob); dfl=int(dfl[-1]) if dfl else 1; ext={}
    for b in re.findall(r'<part .*?</part>',cfg,re.S): m=re.search(r'key="extruder" value="(\d+)"',b); e=int(m.group(1)) if m else dfl; ext[int(re.search(r'<part id="(\d+)"',b).group(1))]=e or dfl   # parts without their own filament use the object's
    nm={int(a):b for a,b in re.findall(r'<part id="(\d+)".*?key="name" value="([^"]*)"',cfg,re.S)}
    M={}; main=z.read('3D/3dmodel.model').decode()
    for m in re.finditer(r'<component [^>]*?/>',main):
        s=m.group(0); i=int(re.search(r'objectid="(\d+)"',s).group(1)); t=re.search(r'transform="([^"]+)"',s); pth=re.search(r'path="/([^"]+)"',s)
        M[(pth.group(1) if pth else '',i)]=np.array([float(x) for x in t.group(1).split()]).reshape(4,3) if t else np.vstack([np.eye(3),np.zeros(3)])
    P={}
    for f in [x for x in z.namelist() if x.startswith('3D/Objects') and x.endswith('.model')]:
        for o in ET.fromstring(z.read(f)).iter(NS+'object'):
            me=o.find(NS+'mesh'); i=int(o.get('id'))
            if me is None or (f,i) not in M: continue
            v=np.array([[float(a.get(k)) for k in 'xyz'] for a in me.find(NS+'vertices')]); q=np.array([[int(a.get(k)) for k in('v1','v2','v3')] for a in me.find(NS+'triangles')]); T=M[(f,i)]; e=ext.get(i,1); h=col[e-1].lstrip('#')
            P[i]=dict(v=v@T[:3]+T[3],f=q,e=e,T=T,file=f,name=nm.get(i,''),col=tuple(int(h[k:k+2],16) for k in(0,2,4)))
    return P
