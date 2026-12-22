L=lambda a,b,u:a+(b-a)*u
P=dict(az=-14,el=12,d=250,x=0,y=35,z=0,fov=26)          # one locked camera for every character
Q=dict(az=-16,el=14,d=226,x=0,y=33,z=0,fov=26)          # locked too: only the box changes
OPEN=dict(az=0,el=13,d=338,x=0,y=46,z=0,fov=26)
CLK=dict(az=0,el=15,d=270,x=0,y=37,z=0,fov=26)
END=dict(az=0,el=19,d=425,x=0,y=24,z=-25,fov=26)
C=dict(az=28,el=33,d=205,x=0,y=17,z=0,fov=24)
def SW(t): return dict(az=L(-26,-16,t/1.5),el=29,d=248,x=0,y=39,z=0,fov=26)
def E1(t): return dict(az=L(24,18,t/.85),el=12,d=288,x=0,y=47,z=0,fov=26)
def E2(t): return dict(az=L(24,18,t/.85),el=12,d=288,x=0,y=47,z=0,fov=26)
def E3(t): return dict(az=L(24,18,t/.85),el=14,d=790,x=25,y=99,z=-85,fov=26)
def PR(t): return dict(az=L(26,18,t/1.5),el=12,d=240,x=0,y=31,z=0,fov=26,sx=300,sy=0)
FR={'SW':46,'E1':26,'E2':26,'E3':26,'PR':46}
OP={'Nugget':(-104,-6,14),'Rocco':(-53,4,7),'Taro':(0,12,0),'Mochi':(53,4,-7),'Finn':(104,-6,-14)}
CK={'Bluebell':(-60,0,10),'Pebble':(0,8,0),'Mallow':(60,0,-10)}
EN={'Rocco':(-78,18,9),'Taro':(-26,22,3),'Bluebell':(26,22,-3),'Finn':(78,18,-9),'Nugget':(-130,-46,14),'Pebble':(-78,-46,9),'Churro':(-26,-46,3),'Mochi':(26,-46,-3),'Mallow':(78,-46,-9),'Peanut':(130,-46,-14)}
# how far each shot is moved on screen (px) so the caption always has the same free space below
SH={'P':(-510,-150),'Q':(0,-135),'CLK':(0,-85),'SW':(0,-115),'E1':(0,-165),'E2':(0,-165),'E3':(0,-115),'PR':(-300,-85),'NEW':(0,-170)}
