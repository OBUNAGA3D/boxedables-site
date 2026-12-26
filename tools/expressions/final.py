from eyes import *; import io; from asleep import closed
from PIL import Image
FACES={'Sleepy':dict(up=-26,low=1,look=6,puff=(1.05,1.03)),'Angry':dict(up=-17,upt=30,low=5,look=3,puff=(1.055,1.025)),'Surprised':dict(up=30,low=-10,look=8),'Side-eye':dict(up=-18,side=24,look=7,low=2,puff=(1.05,1.04)),'Asleep':None}
HID=(4,14,2,3,7,8,17,18)   # under closed lids everything prints in the eyelid color
def rmax(p,D,c):
    a,b,d=[p['v'][p['f'][:,k]]-c for k in range(3)]; e1,e2=b-a,d-a; out=np.full(len(D),np.nan)
    for j,r in enumerate(D):
        h=np.cross(r,e2); A=(e1*h).sum(1); A[abs(A)<1e-12]=1e-12; u=(-a*h).sum(1)/A; q=np.cross(-a,e1); w=(q@r)/A; t=(e2*q).sum(1)/A
        k=(u>=0)&(w>=0)&(u+w<=1)&(t>0)
        if k.any(): out[j]=t[k].max()
    return out
def dirs(n=2600):
    k=np.arange(n)+.5; ph=np.arccos(1-2*k/n); th=np.pi*(1+5**.5)*k; d=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1); return d[(d[:,1]<.35)]
def report(n,Q):
    D=dirs(); R={i:rmax(Q[i],D,E0) for i in(4,5,6,7,8,2,13,11)}; g=lambda i:np.nan_to_num(R[i],nan=0)
    under=np.maximum.reduce([g(7),g(8),g(2)]); s=n
    for lid in(5,6):
        m=(g(lid)>0)&(under>0)&(g(lid)>under); th=(g(lid)-under)[m]; b=(g(lid)>0)&(under>g(lid))
        s+=f' | lid{lid}: over pupil {m.sum()} rays, skin min {th.min() if m.any() else 0:.2f} p10 {np.percentile(th,10) if m.any() else 0:.2f}, pupil pokes {b.sum()}'
        e=(g(lid)>0)&(g(4)>0); s+=f' over eye min {np.nanmin((g(lid)-g(4))[e]):.2f}'
    # exposed lid = beyond eye, head, beak ; depth sunk into head
    print(s)
if __name__=='__main__':
    P=load(); report('Original',P); base=np.concatenate([p['v'] for p in P.values()])
    from PIL import Image as I
    z=zipfile.ZipFile(SRC); print({k:I.open(io.BytesIO(z.read('Metadata/'+k))).size for k in('plate_1.png','plate_1_small.png')})
    for n,k in FACES.items():
        Q=eyes(P,**k) if k else closed(P,-54,30,14,6,0,8)
        if not k:
            for i in HID: Q[i]['e']=4
        report(n,Q); a=np.concatenate([p['v'] for p in Q.values()])
        print('   box size change',(a.min(0)-base.min(0)).round(3),(a.max(0)-base.max(0)).round(3),'| moved parts',[i for i in P if abs(Q[i]['v']-P[i]['v']).max()>1e-9])
        A,B=[view(Q,-20,18,c=(0,0,0),half=21,W=512,bg=(q,)*3).astype(float) for q in(0,255)]
        al=np.clip(255-(B-A).mean(2),0,255); rgb=np.where(al[...,None]>0,A*255/np.maximum(al,1)[...,None],0).clip(0,255); T=I.fromarray(np.dstack([rgb,al]).astype(np.uint8))
        f='out/Duck '+n+'.3mf'; export(Q,'t.3mf'); zi=zipfile.ZipFile('t.3mf')
        with zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED) as zo:
            for x in zi.infolist():
                d=zi.read(x.filename)
                if n=='Asleep' and x.filename=='Metadata/model_settings.config':
                    d=d.decode()
                    for i in HID: d,c=re.subn(r'(<part id="%d".*?key="extruder" value=")\d+'%i,r'\g<1>4',d,count=1,flags=re.S); assert c==1
                    d=d.encode()
                h={'Metadata/plate_1.png':512,'Metadata/plate_1_small.png':128}.get(x.filename)
                if h: o=io.BytesIO(); T.resize((h,h),I.LANCZOS).save(o,'PNG'); d=o.getvalue()
                zo.writestr(x.filename,d)
        R=load(f); assert all(len(R[i]['f'])==len(P[i]['f']) and R[i]['e']==Q[i]['e'] and abs(R[i]['v']-Q[i]['v']).max()<1e-5 for i in P)
        assert all((np.unique(np.sort(np.concatenate([R[i]['f'][:,[0,1]],R[i]['f'][:,[1,2]],R[i]['f'][:,[2,0]]]),1),axis=0,return_counts=True)[1]%2==0).all() for i in R); print('   file ok',f)
