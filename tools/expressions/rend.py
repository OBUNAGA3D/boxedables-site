import numpy as np,ctypes,cv2
R=ctypes.CDLL('/home/claude/duck/rast.so')
COL={1:(245,245,242),2:(20,20,22),3:(255,205,60),4:(243,125,44),5:(70,72,78),6:(243,110,40)}
def vn(v,f):
    a=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); n=np.zeros_like(v)
    for k in range(3): np.add.at(n,f[:,k],a)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
def view(P,az=-20,el=12,c=(0,-2,2),half=17,W=600,skip=(),only=None,bg=(47,180,175)):
    S=W*2; a,e=np.radians([az,el]); d=np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)])
    r=np.array([np.cos(a),np.sin(a),0]); u=np.cross(r,-d)  # up
    V=[];N=[];C=[]
    for i,p in P.items():
        if i in skip or(only and i not in only): continue
        v=p['v']-np.array(c); n=vn(p['v'],p['f']); B=np.stack([r,u,d],1)
        q=v@B; s=np.stack([S/2+q[:,0]*S/2/half,S/2-q[:,1]*S/2/half,q[:,2]],1)
        V.append(s[p['f']]);N.append((n@B)[p['f']]);C.append(np.tile(np.array(p.get('col') or COL[p['e']],float)/255,(len(p['f']),1)))
    V,N,C=[np.ascontiguousarray(np.concatenate(x),np.float32) for x in(V,N,C)]
    z=np.full(S*S,-1e9,np.float32); im=np.tile(np.array(bg,np.float32)/255,(S*S,1)).astype(np.float32).copy()
    f=lambda x:x.ctypes.data_as(ctypes.c_void_p)
    R.rast(len(V),f(V),f(N),f(C),S,S,f(z),f(im))
    return cv2.resize((im.reshape(S,S,3)*255).astype(np.uint8),(W,W),interpolation=cv2.INTER_AREA)
def sheet(ims,path,cols=4,cap=None):
    if cap: ims=[cv2.putText(i.copy(),t,(12,30),0,.8,(255,255,255),2,16) for i,t in zip(ims,cap)]
    while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(path,np.vstack([np.hstack(ims[k:k+cols]) for k in range(0,len(ims),cols)])[...,::-1])
