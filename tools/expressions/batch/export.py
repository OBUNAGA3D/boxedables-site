"""Write the 5 faces of each character as 3MF files: only the eye parts change, everything else stays byte for byte."""
from carry import *
from PIL import Image as I
import io,os,collections
def write(n,x,dst):
    P=loadc(n); Q=carry(P,x,n); E=eyes_of(P); EY=[i for s in E.values() for i in s.values()]; zi=zipfile.ZipFile(U+FILES[n]); cfg=zi.read('Metadata/model_settings.config').decode(); mod={}
    for i in EY:
        f=P[i]['file']; t=mod.get(f) or zi.read(f).decode(); T=P[i]['T']; v=(Q[i]['v']-T[3])@np.linalg.inv(T[:3])
        m=re.search(r'<object id="%d"[^>]*>\s*<mesh>\s*'%i,t); e=t.index('</triangles>',m.end())+12
        if 'paint' in t[m.end():e]: print('  painted part',n,i)
        mod[f]=t[:m.end()]+'<vertices>\n'+''.join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n'%tuple(a) for a in v)+'    </vertices>\n    <triangles>\n'+''.join('     <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(a) for a in Q[i]['f'])+'    </triangles>'+t[e:]
        b=re.search(r'<part id="%d" .*?</part>'%i,cfg,re.S); s=re.sub(r'(<mesh_stat face_count=")\d+',r'\g<1>%d'%len(Q[i]['f']),b.group(0))
        if Q[i]['e']!=P[i]['e']:
            s2,c=re.subn(r'(key="extruder" value=")\d+',r'\g<1>%d'%Q[i]['e'],s)
            s=s2 if c else re.sub(r'(<part [^>]*>\n)',r'\g<1>      <metadata key="extruder" value="%d"/>\n'%Q[i]['e'],s)
        cfg=cfg[:b.start()]+s+cfg[b.end():]
    cfg=re.sub(r'<metadata face_count="\d+"/>','<metadata face_count="%d"/>'%sum(len(p['f']) for p in Q.values()),cfg)
    a=np.concatenate([p['v'] for p in Q.values()]); c=(a.min(0)+a.max(0))/2; h=np.abs(a-c).max()*1.12
    A,B=[view(Q,-20,18,c=c,half=h,W=512,bg=(q,)*3).astype(float) for q in(0,255)]; al=np.clip(255-(B-A).mean(2),0,255); rgb=np.where(al[...,None]>0,A*255/np.maximum(al,1)[...,None],0).clip(0,255); T=I.fromarray(np.dstack([rgb,al]).astype(np.uint8))
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as zo:
        for f in zi.infolist():
            d=zi.read(f.filename); s={'Metadata/plate_1.png':512,'Metadata/plate_1_small.png':128}.get(f.filename)
            if s: o=io.BytesIO(); T.resize((s,s),I.LANCZOS).save(o,'PNG'); d=o.getvalue()
            d=mod.get(f.filename,cfg if f.filename=='Metadata/model_settings.config' else d); zo.writestr(f.filename,d)
    return P,Q,EY
def edges(f): f=np.asarray(f); e=collections.Counter(map(tuple,f[:,[0,1,1,2,2,0]].reshape(-1,2).tolist())); return sum(1 for (a,b),k in e.items() if e.get((b,a),0)!=k)
FILES.pop('_',None)
if __name__=='__main__':
    for n in sys.argv[1:]:
        for x in NAMES:
            d=f'out/{n} {x}.3mf'; P,Q,EY=write(n,x,d); k=FILES[n]; u=U; import chars; FILES[n]='../../../home/claude/faces/'+d; R=loadc(n); FILES[n]=k
            a,b=[np.concatenate([p['v'] for p in W.values()]) for W in(P,R)]
            print(n,x,'open',sum(edges(R[i]['f']) for i in EY),'pos err %.5f'%max(np.abs(R[i]['v']-Q[i]['v']).max() for i in R),'size diff %.3f'%np.abs(np.r_[a.min(0)-b.min(0),a.max(0)-b.max(0)]).max(),'others same',all(np.array_equal(P[i]['v'],R[i]['v']) for i in P if i not in EY),'slots',sorted({p['e'] for p in R.values()}),'MB %.1f'%(os.path.getsize(d)/1e6),flush=True)
