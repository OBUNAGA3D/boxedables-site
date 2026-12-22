L=lambda a,b,u:a+(b-a)*u
eo=lambda u,p=3:1-(1-max(0,min(1,u)))**p
def LOGO(t): return dict(az=L(-9,5,eo(t/2,1.6)),el=L(15,11,eo(t/.8)),d=L(262,232,eo(t/.7))-3*t,x=0,y=33,z=0,fov=24,sx=0,sy=0)
def END(t): return dict(az=L(8,-6,t/3),el=11,d=L(345,318,eo(t/.6))-2*t,x=0,y=58,z=0,fov=24,sx=0,sy=-64)
N={'LOGO':60,'END':90}
POS={'Taro':(0,16,0),'Pebble':(-57,-4,15),'Bluebell':(57,-4,-15)}
