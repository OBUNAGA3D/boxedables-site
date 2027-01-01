import sys; sys.path.insert(0,'/home/claude/vid7'); part=sys.argv[1]; from ten import *
D='/home/claude/land/r/'; FD='/home/claude/duck/out/'; Q='/mnt/user-data/uploads/d4b1af97-Duck_Boxedables.3mf'
FILES['Peanut']=('c-ele','Elephant',U+'57aae541-Elephant_Boxedables.3mf')
C=dict(az=-16,el=13,d=200,x=0,y=26,z=0,fov=20)
LOOK=dict(BX); LOOK.update(Quack=('#2F62DB','waves',0,LT),Rocco=('#F9C22B',None,1,DARK),Mochi=('#B28CFF','quilted',1,LT),Finn=('#FF8A3D','scales',0,LT),Nugget=('#E5484D','bricks',0,LT),Taro=('#FF7E9E',None,0,LT),Pebble=('#A6D93B','ribbed',0,DARK),Bluebell=('#F7E3BF','bamboo',1,DARK),Churro=('#12908A','scales',0,LT),Peanut=('#F9C22B','honeycomb',1,DARK),Mallow=('#7A4CC9','waves',0,LT)); BX.update(LOOK)
def run(who,file,f,key=None):
    if file: FILES[key or who]=('c-duck','Duck',file); BX[key or who]=BX[who]
    with sync_playwright() as p:
        b,g,e=studio(p,key or who); f(g); print(key or who,[x for x in e if '404' not in x][:2],flush=True); b.close()
def two(who):
    def f(g):
        st(g,who,name=who); g.evaluate("()=>{__K.press(1);__K.press(0)}"); save(g,D+who+'0',C,760,760); g.evaluate("()=>__K.press(1)"); save(g,D+who+'1',C,760,760)
    return f

LOOK2=('#E5484D','planks',0,LT); BX['Domino']=LOOK2; FILES['Domino']=('c-cow','Cow','/mnt/user-data/outputs/Cow_Boxedables.3mf')
run('Domino',None,two('Domino'))
