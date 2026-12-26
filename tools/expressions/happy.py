from parts import *; from rend import *; import copy
E0=np.array([5.816,1.595,5.233])
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def rot(v,c,rx=0,ry=0,rz=0):
    a,b,g=np.radians([rx,ry,rz]); X=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);Y=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]);Z=np.array([[np.cos(g),-np.sin(g),0],[np.sin(g),np.cos(g),0],[0,0,1]])
    return (v-c)@(Z@Y@X).T+c
RS=dict(R=4.6,D=2.6,pw=2.0,low=16,up=12,uy=-8,look=0,cheek=.9,lipo=0)
def happy(P,**k):
    o=dict(RS,**k); Q=copy.deepcopy(P)
    b=Q[11]['v']; ax=abs(b[:,0]); wf=ss(1.5,7.5,-b[:,1])
    cen=1-ss(4,10.7,ax)                     # the middle of the bill tips down, the corners lift
    b[:,2]+=o['R']*(ax/10.7)**o['pw']-o['D']*wf*cen
    b[:,1]-=o['lipo']*ss(6,10,ax)
    for i in(4,5,6,7,8,2,14,15,16,17,18,3):
        v=Q[i]['v']; s=1 if i in(4,5,6,7,8,2) else -1; v[:,0]*=s
        if i in(5,15): v[:]=rot(v,E0,rx=-o['low'])      # minus lifts the front
        if i in(6,16): v[:]=rot(v,E0,rx=-o['up'],ry=o['uy'])
        if i in(7,8,2,17,18,3) and o['look']: v[:]=rot(v,E0,rx=o['look'])
        v[:,0]*=s
    h=Q[13]['v']; n=vn(h,Q[13]['f'])
    d=((abs(h[:,0])-10.2)/4.2)**2+((h[:,2]-o.get('cz',.6))/3.6)**2; w=np.exp(-d)*ss(6,1,h[:,1])
    h+=n*(o['cheek']*w)[:,None]; h[:,2]+=.8*o['cheek']*w
    return Q
from scipy.spatial import cKDTree
def curve(c,a,p=2,n=4001,X=15,flat=0):
    x=np.linspace(-X,X,n); z=c+a*(np.abs(x)/10)**p; d=np.gradient(z,x); t=np.stack([np.ones(n),d],1)/np.sqrt(1+d*d)[:,None]
    s=np.concatenate([[0],np.cumsum(np.hypot(np.diff(x),np.diff(z)))]); s-=np.interp(0,x,s); return x,z,t,s
def bend(b,a0=-4.9,a1=1.6,p1=2,c0=3.9,c1=3.9,wide=1.,taper=0):
    x,z,t,s=curve(c0,a0); _,k=cKDTree(np.stack([x,z],1)).query(b[:,[0,2]])
    q=b[:,[0,2]]-np.stack([x,z],1)[k]; N=np.stack([-t[k,1],t[k,0]],1); h=(q*N).sum(1); r=(q*t[k]).sum(1); S=(s[k]+r); S=S*(1-(1-wide)*ss(1,7,abs(S)))
    x2,z2,t2,s2=curve(c1,a1,p1); h=h*(1-taper*ss(5.5,11,abs(S))); px,pz,tx,tz=[np.interp(S,s2,u) for u in(x2,z2,t2[:,0],t2[:,1])]
    o=b.copy(); o[:,0]=px-tz*h; o[:,2]=pz+tx*h; return o
RS.update(a1=1.6,p1=2,D2=2.2,wide=.97,fwd=0,side=.7,taper=.35)
def happy2(P,**k):
    o=dict(RS,**k); Q=happy(P,**dict(k,R=0,D=0,lipo=0))
    b=bend(P[11]['v'],a1=o['a1'],p1=o['p1'],wide=o['wide'],taper=o['taper']); wf=ss(1.0,8,-b[:,1]); ax=abs(b[:,0])
    b[:,2]-=o['D2']*np.maximum(wf,ss(0,8,ax)*o['side']); b[:,1]-=o['fwd']*ss(7,9.6,ax)
    b[:,1]+=o.get('tip',0)*ss(8.6,11.4,abs(b[:,0])); Q[11]['v']=b; return Q
A=dict(wide=.88,a1=2.7,D2=3.4,side=.78,fwd=-.6,low=11,up=16,uy=-4,cheek=1.2,taper=.2)
B=dict(wide=.9,a1=3.4,D2=3.4,side=.74,fwd=-1.5,low=13,up=18,uy=-2,cheek=1.3,taper=.3)
A=dict(A); B=dict(wide=.92,a1=3.2,D2=3.7,side=.86,fwd=-.45,low=12,up=17,uy=-2,cheek=1.2,taper=.3)
def export(Q,dst,src=SRC):
    zi=zipfile.ZipFile(src); x=zi.read('3D/Objects/object_41.model').decode()
    def fix(m):
        i=int(m.group(2)); 
        if i not in Q: return m.group(0)
        v=(Q[i]['v']-Q[i]['T'][3]) ; s=''.join('     <vertex x="%.6f" y="%.6f" z="%.6f"/>\n'%tuple(a) for a in v)
        return m.group(1)+'<vertices>\n'+s+'    </vertices>'
    y,n=re.subn(r'(<object id="(\d+)"[^>]*>\s*<mesh>\s*)<vertices>.*?</vertices>',fix,x,flags=re.S); assert n==20,n
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as zo:
        for f in zi.infolist(): zo.writestr(f.filename, y if f.filename.endswith('object_41.model') else zi.read(f.filename))
def vol(p): a,b,c=[p['v'][p['f'][:,k]] for k in range(3)]; return (np.cross(a,b)*c).sum()/6
B=dict(wide=.92,a1=3.0,D2=3.2,side=.74,fwd=-.35,low=11,up=17,uy=-2,cheek=1.2,taper=.3)
B['tip']=1.6
