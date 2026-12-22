from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen; import json
f=TTFont('/home/claude/work/node_modules/@fontsource/lilita-one/files/lilita-one-latin-400-normal.woff'); gs=f.getGlyphSet(); cm=f.getBestCmap(); o={}; mid=lambda a,b:[(a[0]+b[0])/2,(a[1]+b[1])/2]
for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ!.,?0123456789':
    n=cm.get(ord(c))
    if not n: continue
    p=DecomposingRecordingPen(gs); gs[n].draw(p); r=[]
    for a,b in p.value:
        if a=='qCurveTo':
            pts=list(b)
            if pts[-1] is None: off=pts[:-1]; st=mid(off[-1],off[0]); r.append(['moveTo',[st]]); pts=off+[st]
            for i in range(len(pts)-1): r.append(['qCurveTo',[list(pts[i]),list(pts[i+1]) if i==len(pts)-2 else mid(pts[i],pts[i+1])]])
        elif a in('moveTo','lineTo'): r.append([a,[list(b[0])]])
    o[c]={'w':gs[n].width,'p':r}
json.dump({'upm':f['head'].unitsPerEm,'g':o},open('m/font.json','w'))
