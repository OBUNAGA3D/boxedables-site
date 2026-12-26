from own import *; from final import rmax,dirs; import PIL.Image,io
src=open('make_asleep.py').read(); g={}; ns=dict(globals(),I=PIL.Image,io=io,ASLEEP=False)
exec(src[src.index('def export2'):src.index("export2(Q,'out/Duck Asleep")].replace('for i in EY:\n        cfg,c','for i in (EY if ASLEEP else ()):\n        cfg,c'),ns); ex=ns['export2']
P=load(); b=np.concatenate([p['v'] for p in P.values()]); I=[]; C=[]
for n in OWN:
    Q=build(P,n); ns['ASLEEP']=n=='Asleep'; f=f'out/Duck {n}.3mf'; ex(Q,f); R=load(f); a=np.concatenate([p['v'] for p in R.values()])
    s=[]; D=dirs(); r={i:np.nan_to_num(rmax(R[i],D,E0)) for i in(5,6,7,8,2)}; u=np.maximum.reduce([r[7],r[8],r[2]])
    if n!='Asleep':
        for l in(5,6): m=(r[l]>5.2)&(u>0); t=(r[l]-u)[m]; s.append((l,len(t),t.min().round(2) if len(t) else None,np.percentile(t,10).round(2) if len(t) else None))
    print(n,'open',sum(openedges(R[i]['f']) for i in EY),'slots',[R[i]['e'] for i in EY[:6]],'size diff',np.abs(np.r_[a.min(0)-b.min(0),a.max(0)-b.max(0)]).max().round(3),'tris',sum(len(p['f']) for p in R.values()),'lid volume',round(vol(R[6]),1),'over pupil',s)
    I+=[view(R,-20,12),view(R,0,8),view(R,65,10),view(R,-65,10)]; C+=[n,'','','']
sheet(I,'o5.png',cap=C)
