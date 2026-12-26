from happy import *
EY=(4,5,6,7,8,2,14,15,16,17,18,3); RI=(4,5,6,7,8,2)
def eyes(P,low=0,lowt=0,up=0,upt=0,look=0,side=0,cheek=0,cz=.6,one=None,puff=(1,1),**_):
    """low/up: lids lifted (deg), lowt/upt: tilt (+ = outer end up), look: pupils down (deg), side: pupils to viewer's right"""
    Q=copy.deepcopy(P)
    for i in EY:
        v=Q[i]['v']; s=1 if i in RI else -1; v[:,0]*=s
        if i in(5,15): v[:]=rot(v,E0,rx=-low,ry=-lowt)
        if i in(6,16): v[:]=rot(v,E0,rx=-up,ry=-upt)
        if i in(7,8,2,17,18,3): v[:]=rot(v,E0,rx=look,rz=side*s)
        if i in(5,15): v[:]=E0+(v-E0)*puff[0]
        if i in(6,16): v[:]=E0+(v-E0)*puff[1]
        v[:,0]*=s
    if one:
        for i in(4,5,6,7,8,2): Q[i]=copy.deepcopy(eyes(P,**one)[i])
    if cheek:
        h=Q[13]['v']; n=vn(h,Q[13]['f']); d=((abs(h[:,0])-9.6)/3.6)**2+((h[:,2]-cz)/2.6)**2; w=np.exp(-d)*ss(6,1,h[:,1]); h+=n*(cheek*w)[:,None]; h[:,2]+=.6*cheek*w
    return Q
