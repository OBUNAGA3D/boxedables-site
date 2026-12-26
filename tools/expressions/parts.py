import zipfile,re,numpy as np
import xml.etree.ElementTree as ET
SRC='/mnt/user-data/uploads/d4b1af97-Duck_Boxedables.3mf'
NS='{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'
def load(src=SRC):
    z=zipfile.ZipFile(src); cfg=z.read('Metadata/model_settings.config').decode()
    ext={int(a):int(b) for a,b in re.findall(r'<part id="(\d+)".*?key="extruder" value="(\d+)"',cfg,re.S)}
    main=z.read('3D/3dmodel.model').decode()
    M={}
    for m in re.finditer(r'<component [^>]*?/>',main):
        s=m.group(0); i=int(re.search(r'objectid="(\d+)"',s).group(1)); t=re.search(r'transform="([^"]+)"',s)
        M[i]=np.array([float(x) for x in t.group(1).split()]).reshape(4,3) if t else np.vstack([np.eye(3),np.zeros(3)])
    r=ET.fromstring(z.read('3D/Objects/object_41.model')); P={}
    for o in r.iter(NS+'object'):
        me=o.find(NS+'mesh')
        if me is None: continue
        i=int(o.get('id'))
        v=np.array([[float(a.get(k)) for k in 'xyz'] for a in me.find(NS+'vertices')])
        f=np.array([[int(a.get(k)) for k in('v1','v2','v3')] for a in me.find(NS+'triangles')])
        T=M[i]; P[i]=dict(v=v@T[:3]+T[3],f=f,e=ext.get(i),T=T)
    return P
if __name__=='__main__':
    for i,p in load().items(): print(i,p['e'],len(p['f']),p['v'].min(0).round(2),p['v'].max(0).round(2),'R' if np.allclose(p['T'][:3],np.eye(3)) else 'rot')
