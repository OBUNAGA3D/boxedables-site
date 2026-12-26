from clean import *; from final import rmax,dirs; import re as _re
src=open('make_asleep.py').read(); exec(src[src.index('def export2'):src.index("export2(Q,'out/Duck Asleep")].replace('for i in EY:\n        cfg,c','for i in (EY if ASLEEP else ()):\n        cfg,c'),dict(globals(),I=__import__('PIL.Image',fromlist=['x']),io=__import__('io'),ASLEEP=False),g:={}); 
P=load(); b=np.concatenate([p['v'] for p in P.values()])
import PIL.Image,io
G=g['export2'].__globals__
for n,k in CLEAN.items():
    Q=face(P,**k); G['ASLEEP']=False; f=f'out/Duck {n}.3mf'; g['export2'](Q,f); R=load(f)
    a=np.concatenate([p['v'] for p in R.values()]); D=dirs(); r={i:np.nan_to_num(rmax(R[i],D,E0)) for i in(4,5,6,7,8,2)}; u=np.maximum.reduce([r[7],r[8],r[2]]); s=[]
    for l in(5,6): m=(r[l]>5.2)&(u>0); s.append((l,int(m.sum()),round(float((r[l]-u)[m].min()),2) if m.any() else None))
    print(n,'open',sum(openedges(R[i]['f']) for i in EY),'slots same',all(R[i]['e']==P[i]['e'] for i in P),'size',np.abs(np.r_[a.min(0)-b.min(0),a.max(0)-b.max(0)]).max().round(3),'tris',sum(len(p['f']) for p in R.values()),'lid over pupil (part, rays, thinnest mm):',s)
