"""Plain STL (one file, many closed parts) -> colored Bambu 3MF with the same build-up as the other characters. Colors by part, read from the owner's picture."""
from parts13 import *; import zipfile,re,json,io,uuid; from rend import view; from PIL import Image
NAME='Sheep'; TPL='/mnt/user-data/outputs/Cow_Boxedables.3mf'; DST='/mnt/user-data/outputs/Sheep_Boxedables.3mf'
SLOT=[('Eye whites','#FFF9EB'),('Pupils','#23221F'),('Wool','#FAF8F1'),('Face & ears','#EFBB91'),('Eyelids','#EFBB91'),('Horns','#7A563B'),('Nose & hooves','#7A563B'),('Irises','#7A563B')]
# bottom to top: part in the STL -> (name, slot)
ORD=[(0,'Body',3),(1,'Head',3),(6,'Arm L',3),(7,'Arm R',3),(8,'Leg L',3),(9,'Leg R',3),(14,'Ear L',4),(15,'Ear R',4),(4,'Horn L',6),(5,'Horn R',6),(3,'Face',4),(12,'Hand hoof L',7),(13,'Hand hoof R',7),(18,'Foot hoof L',7),(19,'Foot hoof R',7),(16,'Eyeball L',1),(17,'Eyeball R',1),(26,'Lower eyelid L',5),(27,'Lower eyelid R',5),(24,'Upper eyelid L',5),(25,'Upper eyelid R',5),(20,'Iris L',8),(21,'Iris R',8),(22,'Pupil L',2),(23,'Pupil R',2),(10,'Shine L',1),(11,'Shine R',1),(2,'Nose',7)]
hx=lambda h:tuple(int(h[k:k+2],16) for k in(1,3,5))
def main():
    P=load(); a=np.concatenate([p['v'] for p in P.values()]); C=(a.min(0)+a.max(0))/2; assert sorted(o[0] for o in ORD)==list(range(28))
    R={}
    for k,(i,n,s) in enumerate(ORD,1): v=P[i]['v']-C; R[k]=dict(v=v,f=P[i]['f'],n=n,e=s,c=(v.min(0)+v.max(0))/2,col=hx(SLOT[s-1][1]))
    z=zipfile.ZipFile(TPL); F={n:z.read(n) for n in z.namelist()}
    o=['<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">\n <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n']
    for k,p in R.items():
        o.append(f'  <object id="{k}" p:UUID="{k:04x}0000-81cb-4c03-9d28-80fed5dfa1dc" type="model">\n   <mesh>\n    <vertices>\n'+''.join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n'%tuple(q) for q in p['v']-p['c'])+'    </vertices>\n    <triangles>\n'+''.join('     <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(q) for q in p['f'])+'    </triangles>\n   </mesh>\n  </object>\n')
    o.append(' </resources>\n <build/>\n</model>\n'); del F['3D/Objects/object_42.model']; F['3D/Objects/object_1.model']=''.join(o)
    F['3D/_rels/3dmodel.model.rels']=F['3D/_rels/3dmodel.model.rels'].decode().replace('object_42','object_1')
    N=len(R)+1; m=F['3D/3dmodel.model'].decode(); T=lambda c:'1 0 0 0 1 0 0 0 1 %.6f %.6f %.6f'%tuple(c)
    m=re.sub(r'<components>.*?</components>',lambda _:'<components>\n'+''.join(f'    <component p:path="/3D/Objects/object_1.model" objectid="{k}" p:UUID="{k:04x}0001-b206-40ff-9872-83e8017abed1" transform="{T(p["c"])}"/>\n' for k,p in R.items())+'   </components>',m,flags=re.S)
    m=m.replace('<object id="39"',f'<object id="{N}"').replace('<item objectid="39"',f'<item objectid="{N}"'); m=re.sub(r'(<item [^>]*transform=")[^"]+',r'\g<1>1 0 0 0 1 0 0 0 1 128 128 %.6f'%(-R[1]['v'][:,2].min()),m); m=re.sub(r'(Date">)[\d-]+',r'\g<1>2027-01-02',m); F['3D/3dmodel.model']=m
    c=F['Metadata/model_settings.config'].decode(); pl=c[c.index('  <plate>'):c.index('  <assemble>')].replace('Cow_Boxedables','Sheep_Boxedables').replace('key="object_id" value="39"',f'key="object_id" value="{N}"')
    nt=sum(len(p['f']) for p in R.values())
    c=f'<?xml version="1.0" encoding="UTF-8"?>\n<config>\n  <object id="{N}">\n    <metadata key="name" value="13_Sheep_-_Boxedables_2026.stl"/>\n    <metadata key="extruder" value="3"/>\n    <metadata face_count="{nt}"/>\n'
    for k,p in R.items(): c+=f'    <part id="{k}" subtype="normal_part" uuid="{uuid.uuid5(uuid.NAMESPACE_URL,"boxedables-sheep-%d"%k)}">\n      <metadata key="name" value="13_Sheep_-_Boxedables_2026.stl_{k}"/>\n      <metadata key="matrix" value="1 0 0 {p["c"][0]:.6f} 0 1 0 {p["c"][1]:.6f} 0 0 1 {p["c"][2]:.6f} 0 0 0 1"/>\n      <metadata key="extruder" value="{p["e"]}"/>\n      <mesh_stat face_count="{len(p["f"])}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n    </part>\n'
    c+='  </object>\n'+pl+f'  <assemble>\n   <assemble_item object_id="{N}" instance_id="0" transform="1 0 0 0 1 0 0 0 1 0 0 {-R[1]["v"][:,2].min():.6f}" offset="0 0 0" />\n  </assemble>\n</config>\n'; F['Metadata/model_settings.config']=c
    j=json.loads(zipfile.ZipFile('/mnt/user-data/uploads/41caf578-Cat_Boxedables.3mf').read('Metadata/project_settings.config')); assert len(j['filament_colour'])==len(SLOT); H=[s[1] for s in SLOT]; j['filament_colour']=H; j['filament_multi_colour']=H; F['Metadata/project_settings.config']=json.dumps(j,indent=4)
    def pic(az,el,S):
        A,B=[view(R,az,el,c=(0,0,0),half=23,W=512,bg=(q,)*3).astype(float) for q in(0,255)]; al=np.clip(255-(B-A).mean(2),0,255); rgb=np.where(al[...,None]>0,A*255/np.maximum(al,1)[...,None],0).clip(0,255); b=io.BytesIO(); Image.fromarray(np.dstack([rgb,al]).astype(np.uint8)).resize((S,S),3).save(b,'PNG'); return b.getvalue()
    F['Metadata/plate_1.png']=F['Metadata/plate_no_light_1.png']=pic(-20,18,512); F['Metadata/plate_1_small.png']=pic(-20,18,128); F['Metadata/top_1.png']=F['Metadata/pick_1.png']=pic(0,89,512)
    with zipfile.ZipFile(DST,'w',zipfile.ZIP_DEFLATED) as zo:
        for n,d in F.items(): zo.writestr(n,d)
    return P,R,C
if __name__=='__main__':
    import os; P,R,C=main(); sys.path.insert(0,'/home/claude/faces'); import chars; chars.FILES['Sheep']='../outputs/Sheep_Boxedables.3mf'; Q=chars.loadc('Sheep')
    import collections
    op=lambda f:(lambda e:sum(1 for (a,b),k in e.items() if e.get((b,a),0)!=k))(collections.Counter(map(tuple,f[:,[0,1,1,2,2,0]].reshape(-1,2).tolist())))
    print('parts',len(Q),'tri',sum(len(q['f']) for q in Q.values()),'max error mm',max(np.abs(Q[k]['v']-(P[o[0]]['v']-C)).max() for k,o in enumerate(ORD,1)),'open',sum(op(q['f']) for q in Q.values()),'slots',[q['e'] for q in Q.values()],os.path.getsize(DST)/1e6)
    ref=Image.open('/mnt/user-data/uploads/9d27b62e-image.png').convert('RGB').crop((280,300,1030,1080)).resize((577,600)); o=Image.new('RGB',(2400,1200),(75,72,70)); o.paste(ref,(10,0))
    for k,(a,e) in enumerate([(-24,24),(0,8),(90,8),(180,10),(-90,8),(0,70)],1): o.paste(Image.fromarray(view(Q,a,e,c=(0,0,0),half=21,W=600,bg=(75,72,70))),(k%4*600,k//4*600))
    o.save('b.png')
