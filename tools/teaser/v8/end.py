import sys; sys.path[:0]=['/home/claude/vid7','/home/claude/vid8']; from ten import *; from cams8 import *
with sync_playwright() as p:
    for w in sys.argv[1:]:
        b,g,e=studio(p,w); st(g,w); save(g,f'/home/claude/vid8/g/END/{w}',at(END,EN[w])); print(w,flush=True); b.close()
