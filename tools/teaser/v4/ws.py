import sys,os,math; from wt import *
cz=lambda u:max(0,min(1,u)); eo=lambda u,p=3:1-(1-cz(u))**p; ss=lambda u:cz(u)**2*(3-2*cz(u)); L=lambda a,b,u:a+(b-a)*u
B=dict(az=0,el=10,d=200,x=0,y=18,z=0,fov=26,sx=0,sy=0); K=lambda **o:dict(B,**o)
spin=lambda s:(lambda u,t:K(az=s*(16+82*(1-eo(t/.42,3))-10*t),el=13+10*(1-eo(t/.42)),d=212+60*(1-eo(t/.42)),y=20,sy=120,oy=-60))
def ccam(u,t):
    k=ss(t/1.0); q=ss((t-1.15)/1.1); return K(az=L(L(48,14,k),-14,q),el=L(L(22,6,k),2,q),d=L(L(330,205,k),225,q),y=L(L(62,34,k),66,q),fov=30)
ST={'day':['#01948C','#FFE27A','#0B6B66'],'sunset':['#7A4CC9','#FFE27A','#5B2FB8'],'candy':['#7A4CC9','#FFE27A','#5B2FB8'],'night':['#2B1470','#6FF0E4','#1B0C4D']}
S={}
def add(n,f,cam,**o): S[n]=(f,cam,o)
add('T1',32,lambda u,t:K(az=L(-62,-24,eo(u,2.4)),el=L(3,9,u),d=L(150,96,eo(u,2.2)),y=31,fov=24),th='day',face=-35,seed=11)
add('T2',17,lambda u,t:K(az=L(72,38,eo(u,2.4)),el=L(12,6,u),d=L(128,92,eo(u,2)),y=33,fov=24),th='sunset',face=50,seed=12)
add('T3',17,lambda u,t:K(az=L(-42,-8,eo(u,2.4)),el=L(16,7,eo(u)),d=L(150,104,eo(u,2)),y=28,fov=24),th='candy',face=-20,seed=13)
add('CLAW',69,ccam,th='night',face=14,seed=3,clear=80,crowd=46,open=.8,reach=420)
add('LOGO',54,lambda u,t:K(az=L(6,-4,u),el=11,d=L(430,390,eo(t/.55)) ,y=62,fov=30),th='day',face=0,army=[19,12],az0=-70,bill=1,seed=9,towers=34,big=34,amp=16)
add('C1',17,lambda u,t:K(az=L(-18,-10,u),el=5,d=L(176,160,eo(u)),y=21,oy=130),th='sunset',face=-14,seed=5,text=[dict(s='CLICK',h=46,w=128,y=35,z=-48,az=-13,side='#E2401F')])
add('C2',17,lambda u,t:K(az=L(34,44,u),el=L(48,44,u),d=L(196,178,eo(u)),y=17,oy=170,s=.92),th='candy',face=40,seed=6,text=[dict(s='CLICK',h=44,w=146,y=4,z=-46,az=40,side='#7A2FD0')])
add('C3',17,lambda u,t:K(az=L(66,58,u),el=9,d=L(150,136,eo(u)),y=26,oy=150,s=.9),th='day',face=62,seed=7,text=[dict(s='CLICK',h=44,w=118,y=39,z=-42,az=61,side='#1B5FE0')])
add('C4',47,lambda u,t:K(az=L(-34,40,eo(t/1.3,2.2)),el=L(12,33,eo(t/.8)),d=L(190,222,eo(t/.6)),y=L(20,29,eo(t/.6)),sx=300),th='night',face=0,open=1.0,seed=8,stage=ST['night'])
for n,s,th,side in(('Taro',1,'day','#FFB000'),('Moss',-1,'sunset','#3E8E2E'),('Midnight',1,'candy','#7A2FD0'),('Mango',-1,'day','#FF7A1A'),('Pebble',1,'candy','#0C9C92'),('Honey',-1,'night','#FF9A1A'),('Coco',1,'sunset','#EE3F82'),('Boulder',-1,'night','#E23B3B')):
    add('P_'+n,17,spin(s),th=th,face=16*s,open=.9,seed=20+len(S),stage=ST[th],text=[dict(s=n.upper(),h=40,w=158,y=26,z=-48,az=13*s,side=side)])
for i in range(10):
    def cam(u,t,i=i):
        T=i*.5+t; return K(az=38*math.sin(math.pi*T)*(.55 if i>6 else 1),el=14+7*math.sin(T*1.7),d=196-14*eo(t/.3) if i<7 else 168-10*eo(t/.3),y=19,sx=290,ox=50)
    th=['day','sunset','candy','night','day','candy','sunset','night','candy','day'][i]; add(f'Q{i}',16,cam,th=th,face=0,open=1.05,seed=40+i,stage=ST[th])
for nm,cm,th,ox in(('E1',dict(d=272,y=42),'day',360),('E2',dict(d=268,y=38),'candy',360),('E3',dict(d=730,x=25,y=76,z=-85),'sunset',300)):
    sg={'E1':1,'E2':-1,'E3':1}[nm]
    add(nm,22,(lambda sg,cm,ox:lambda u,t:K(**dict(dict(az=sg*(20+80*(1-eo(t/.45))-9*t),el=12+8*(1-eo(t/.45)),sx=0,sy=30,ox=ox,s=1.06),**dict(cm,d=cm['d']*(1+.3*(1-eo(t/.45)))))))(sg,cm,ox),th=th,face=15*sg,open=.95,seed=60+len(S),clear=95 if nm!='E3' else 190,crowd=40)
add('PR',36,lambda u,t:K(az=L(34,8,eo(u,1.6)),el=L(14,9,u),d=L(196,172,eo(u,1.6)),y=22,sx=290),th='night',face=16,open=.95,seed=77,stage=ST['night'])
add('WIN',60,lambda u,t:K(az=L(-10,10,u),el=9,d=330,y=52,fov=30),th='day',face=0,seed=81,crowd=60,spread=330)
add('WIN2',38,lambda u,t:K(az=L(12,-6,u),el=9,d=330,y=52,fov=30),th='sunset',face=0,seed=82,crowd=60,spread=330)
add('ARMY',75,lambda u,t:dict(K(az=L(38,14,eo(u,1.7)),el=L(9,27,eo(u,2)),fov=34),d=L(150,620,eo(u,2.1)),x=0,y=L(26,30,u),z=-120),th='candy',face=20,army=[22,19],az0=150,bill=1,seed=91,towers=40,big=40,amp=15,cz=-60,lod=170,soon='Z')
add('END',92,lambda u,t:K(az=L(-7,7,u),el=13,d=L(560,500,eo(t/1.0)),y=118,fov=32),th='day',face=0,army=[23,13],az0=40,bill=1,seed=95,towers=36,big=36,amp=17,lod=120)
if __name__=='__main__':
    names=sys.argv[1:]
    with sync_playwright() as p:
        b,g,er=page(p)
        for n in names:
            f,cam,o=S[n]; o=dict(o); D=f'b/{n}'; os.makedirs(D,exist_ok=True); amp=o.pop('amp',11); soon=o.pop('soon',None)
            g.evaluate("([o,s])=>{if(s)o.soon=(i,p)=>(p[0]*.6-p[1])>330||((p[0]*.6-p[1])>60&&(i*7)%5<2);build(o)}",[o,soon])
            t0=time.time()
            for i in range(f):
                c=cam(i/max(1,f-1),i/30); a,m=g.evaluate('([c,t,o])=>snap(c,t,o)',[c,i/30+.1,{'amp':amp,'w':1280 if n in('LOGO','ARMY','END') else 1120}]); open(f'{D}/{i:04d}.jpg','wb').write(base64.b64decode(a))
                if m: open(f'{D}/n{i:04d}.webp','wb').write(base64.b64decode(m))
            print(n,f,round((time.time()-t0)/f,2),er[:2],flush=True)
