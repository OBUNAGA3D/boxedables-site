from asleep2 import *; from final import report; import io
from PIL import Image as I
P=load(); Q=asleep(P,**FINAL)
def export2(Q,dst):
    zi=zipfile.ZipFile(SRC); x=zi.read('3D/Objects/object_41.model').decode(); cfg=zi.read('Metadata/model_settings.config').decode()
    def fix(m):
        i=int(m.group(2)); v=Q[i]['v']-Q[i]['T'][3]
        return m.group(1)+'<vertices>\n'+''.join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n'%tuple(a) for a in v)+'    </vertices>\n    <triangles>\n'+''.join('     <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(a) for a in Q[i]['f'])+'    </triangles>'
    x,n=re.subn(r'(<object id="(\d+)"[^>]*>\s*<mesh>\s*)<vertices>.*?</triangles>',fix,x,flags=re.S); assert n==20
    for i in EY:
        cfg,c=re.subn(r'(<part id="%d".*?key="extruder" value=")\d+'%i,r'\g<1>4',cfg,count=1,flags=re.S); assert c==1
    for i in Q: cfg,c=re.subn(r'(<part id="%d".*?<mesh_stat face_count=")\d+'%i,r'\g<1>%d'%len(Q[i]['f']),cfg,count=1,flags=re.S); assert c==1
    cfg=re.sub(r'<metadata face_count="\d+"/>','<metadata face_count="%d"/>'%sum(len(p['f']) for p in Q.values()),cfg)
    A,B=[view(Q,-20,18,c=(0,0,0),half=21,W=512,bg=(q,)*3).astype(float) for q in(0,255)]; al=np.clip(255-(B-A).mean(2),0,255)
    rgb=np.where(al[...,None]>0,A*255/np.maximum(al,1)[...,None],0).clip(0,255); T=I.fromarray(np.dstack([rgb,al]).astype(np.uint8))
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as zo:
        for f in zi.infolist():
            d=zi.read(f.filename); h={'Metadata/plate_1.png':512,'Metadata/plate_1_small.png':128}.get(f.filename)
            if h: o=io.BytesIO(); T.resize((h,h),I.LANCZOS).save(o,'PNG'); d=o.getvalue()
            if f.filename.endswith('object_41.model'): d=x
            if f.filename=='Metadata/model_settings.config': d=cfg
            zo.writestr(f.filename,d)
export2(Q,'out/Duck Asleep.3mf'); R=load('out/Duck Asleep.3mf')
print({i:(p['e'],len(p['f']),openedges(p['f']),round(vol(p),1)) for i,p in R.items() if i in EY}); a=np.concatenate([p['v'] for p in R.values()]); b=np.concatenate([p['v'] for p in P.values()]); print('size change',(a.min(0)-b.min(0)).round(3),(a.max(0)-b.max(0)).round(3))
seen=0
T={i:dict(p,col=(255,0,0)) if i in(5,15,2,3,7,8,17,18) else dict(p,col=(0,0,255)) for i,p in R.items()}
for az in range(-90,91,30):
    for el in(-20,0,20,45,70): im=view(T,az,el,half=13,c=(0,-1,4),W=300).astype(int); seen+=((im[...,0]>im[...,2]+40)&(im[...,1]<60)).sum()
print('old eye pixels visible from 35 directions:',seen)
sheet([view(R,-20,12),view(R,0,8),view(R,65,10),view(R,0,45)],'as4.png')
