import sys; sys.path.insert(0,'/home/claude/vid7'); from ten import *
D='/home/claude/duck/'
for n in ('Grumpy','Sleepy','Angry','Surprised','Side-eye','Asleep'):
    FILES[n]=('c-duck','Duck',D+('in/duck.3mf' if n=='Grumpy' else f'out/Duck {n}.3mf')); BX[n]=('#2F62DB','waves',0,LT)
    with sync_playwright() as p:
        b,g,e=studio(p,n); st(g,n,name='Duck',cols={'slot4':'#F37D2C'})
        save(g,D+'r/F'+n,dict(az=-16,el=13,d=200,x=0,y=26,z=0,fov=20),900,900)
        print(n,g.evaluate("()=>Object.keys(__K.cap().colors).join()"),[x for x in e if '404' not in x][:3],flush=True); b.close()
