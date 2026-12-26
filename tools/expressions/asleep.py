from eyes import *; import itertools
def closed(P,up=-50,low=30,uz=0,lz=0,uy=0,ly=0,look=0,pu=1.06,pl=1.06):
    Q=copy.deepcopy(P)
    for i in EY:
        v=Q[i]['v']; s=1 if i in RI else -1; v[:,0]*=s
        if i in(5,15): v[:]=E0+(rot(rot(v,E0,rx=-low,ry=-ly),E0,rz=lz)-E0)*pl
        if i in(6,16): v[:]=E0+(rot(rot(v,E0,rx=-up,ry=-uy),E0,rz=uz)-E0)*pu
        if i in(7,8,2,17,18,3): v[:]=rot(v,E0,rx=look)
        v[:,0]*=s
    return Q
def white(Q):   # white / pupil pixels still visible from many sides
    T={i:dict(p,col=(255,0,0)) if i in(4,14,2,3,7,8,17,18) else dict(p,col=(0,0,255)) for i,p in Q.items()}; n=0
    for a,e in((0,8),(-35,10),(-70,10),(0,45),(-45,40),(-20,-15)):
        im=view(T,a,e,half=13,c=(0,-1,4),W=220).astype(int); n+=((im[...,0]>im[...,2]+40)&(im[...,1]<60)).sum()
    return n
if __name__=='__main__':
    P=load()
    best=[]
    for up,low,uz,lz,uy,ly in itertools.product((-46,-56),(26,36),(0,14,28),(0,16,32),(0,12),(0,14)):
        best.append((white(closed(P,up,low,uz,lz,uy,ly)),up,low,uz,lz,uy,ly))
    best.sort(); print(best[:8],white(P))
    I=[]
    for b in best[:3]: Q=closed(P,*b[1:]); I+=[view(Q,-20,12),view(Q,0,8),view(Q,60,10),view(Q,0,45)]
    sheet(I,'as.png')
