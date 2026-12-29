import sys; sys.path.insert(0,'/home/claude/faces'); from export import *; import manifold3d as m3
MF=lambda p:m3.Manifold(m3.Mesh64(vert_properties=np.asarray(p['v'],float),tri_verts=np.asarray(p['f'],np.uint64)))
def arr(M): q=M.to_mesh64(); return np.asarray(q.vert_properties)[:,:3],np.asarray(q.tri_verts).astype(int)
def clean(p):
    u,i=np.unique(np.round(p['v'],6),axis=0,return_inverse=True); f=i.ravel()[p['f']]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; return dict(v=u,f=f)
FILES['Cow']='b4eda306-Cow_Boxedables.3mf'; P=loadc('Cow'); a=np.concatenate([p['v'] for p in P.values()]); z0=a[:,2].min(); HX,HY=.33,.56; DX,DY=-.33,-.23
B=MF(clean(P[14])); print('body',B.status(),round(B.volume(),1),'genus',B.genus())
bx=lambda h,za,zb,x=HX,y=HY:m3.Manifold.cube((2*h,2*h,zb-za)).translate((x-h,y-h,za))
H=[c for c in (bx(12.4,z0,z0+12.5)-B).decompose()]; H.sort(key=lambda c:-c.volume()); print('voids',[round(c.volume(),2) for c in H[:4]]); H=H[0]; print('hole box',np.round(H.bounding_box(),3),'z0',round(z0,3))
c=H.bounding_box(); print('true center',(c[0]+c[3])/2,(c[1]+c[4])/2)
for i,p in P.items():
    try:
        x=(MF(clean(p))^H).volume()
        if i!=14 and x>.01: print('  part',i,'pokes into the hole, mm3',round(x,2),np.round((MF(clean(p))^H).bounding_box(),2)-[0,0,z0.round(2),0,0,z0.round(2)])
    except Exception as e: print(i,e)
N=H.translate((DX,DY,0)); B2=(B+H)-N; print('new body',B2.status(),round(B2.volume(),2),'genus',B2.genus(),'pieces',[round(c.volume(),3) for c in B2.decompose()],'bbox same',np.round(np.array(B2.bounding_box())-np.array(B.bounding_box()),4))
H5=MF(clean(P[5])); P52=H5-N; print('head',H5.status(),round(H5.volume(),2),'->',round(P52.volume(),2),'pieces',[round(c.volume(),3) for c in P52.decompose()])

print('others in the new hole',[(i,round((MF(clean(p))^N).volume(),2)) for i,p in P.items() if i not in(5,14) and (MF(clean(p))^N).volume()>.01])
if __name__=='__main__':
    import pickle; NEW={14:arr(B2),5:arr(P52),**pickle.load(open('/home/claude/cow/patch.pkl','rb'))}; dst='/home/claude/cow/Cow_Boxedables.3mf'; zi=zipfile.ZipFile(U+FILES['Cow']); cfg=zi.read('Metadata/model_settings.config').decode(); mod={}
    for i,(v,f) in NEW.items():
        fn=P[i]['file']; t=mod.get(fn) or zi.read(fn).decode(); T=P[i]['T']; w=(v-T[3])@np.linalg.inv(T[:3]); m=re.search(r'<object id="%d"[^>]*>\s*<mesh>\s*'%i,t); e=t.index('</triangles>',m.end())+12
        t=t[:m.end()]+'<vertices>\n'+''.join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n'%tuple(a) for a in w)+'    </vertices>\n    <triangles>\n'+''.join('     <triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(a) for a in f)+'    </triangles>'+t[e:]; mod[fn]=t
        b=re.search(r'<part id="%d" .*?</part>'%i,cfg,re.S); cfg=cfg[:b.start()]+re.sub(r'(<mesh_stat face_count=")\d+',r'\g<1>%d'%len(f),b.group(0))+cfg[b.end():]
    b=re.search(r'<part id="38" .*?</part>',cfg,re.S); s2,c=re.subn(r'(key="extruder" value=")\d+',r'\g<1>6',b.group(0)); assert c==1; cfg=cfg[:b.start()]+s2+cfg[b.end():]
    n=sum(len(NEW[i][1]) if i in NEW else len(p['f']) for i,p in P.items()); cfg=re.sub(r'<metadata face_count="\d+"/>','<metadata face_count="%d"/>'%n,cfg)
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as zo:
        for f in zi.infolist(): zo.writestr(f.filename,mod.get(f.filename,cfg if f.filename=='Metadata/model_settings.config' else zi.read(f.filename)))
    FILES['Cow']='../../../home/claude/cow/Cow_Boxedables.3mf'; R=loadc('Cow'); print('open edges',{i:edges(p['f']) for i,p in R.items() if edges(p['f'])},'same others',all(np.array_equal(P[i]['v'],R[i]['v']) for i in P if i not in NEW),'foot slots',R[13]['e'],R[38]['e'])
    a,b=[np.concatenate([p['v'] for p in W.values()]) for W in(P,R)]; print('size diff',np.abs(np.r_[a.min(0)-b.min(0),a.max(0)-b.max(0)]).max().round(5))
