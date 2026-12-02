"""Box icon stays on the flat part of the box face (clear of the rounded corners). python3 patch_emofit.py in out"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
a = "var fe = info.faces[fn], eu2 = Math.max(0, (fe.width - ES.size) / 2 - 1), ev2"
b = "var fe = info.faces[fn], eu2 = Math.max(0, (fe.width - ES.size) / 2 - 1 - (info.r || 0)), ev2"   # rounded box: keep clear of the curved corners (r mm each side)
if s.count(a) != 1: sys.exit('anchor not found')
s = s.replace(a, b)
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('ok')
