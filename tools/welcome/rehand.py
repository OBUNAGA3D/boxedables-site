"""Only the hand video again (v/h*.webp from sc.py V1): new hand.mp4/.webm and its positions in show.js."""
import re,json,vid,subprocess,base64,os
J='site/show.js'; js=open(J,encoding='utf-8').read(); m=re.search(r'var R = (\{.*?\}), IM',js); R=json.loads(m.group(1)); ns=vid.names('h'); print(len(ns),'pictures')
R['hand']=vid.make('site/hand',ns); R['at']['h']=[0,len(ns)]
src=open('repack.py').read(); exec(src[src.index('def one(f):'):src.index("R['ix']['scenes']=one")]); R['ix']['hand']=one('hand')
h=R['hand']; c=vid.comp(ns[0]); c.crop((h[0]+150,h[1]+750,h[0]+150+h[2],h[1]+750+h[3])).save('site/img/hand.webp',quality=86,method=5)
open(J,'w',encoding='utf-8').write(js[:m.start(1)]+json.dumps(R)+js[m.end(1):]); print(R['hand'],R['at'],{f:os.path.getsize('site/'+f)//1000 for f in('hand.mp4','hand.webm','img/hand.webp')})
