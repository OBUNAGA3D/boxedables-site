"""Wording: 'Check a license' on the top bar button; 'pass code' in the redeem box (matches the campaign). python3 patch_words.py in out"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1 of %r, found %d' % (a[:80], s.count(a)))
    s = s.replace(a, b)
rep('<span>Check license</span></button>', '<span>Check a license</span></button>')
rep("inp.placeholder = 'Your code, like BX-7K4Q-92MD';", "inp.placeholder = 'Your pass code, like BX-7K4Q-92MD';")
rep("'Got a code from the campaign? Type it here.'", "'Got a pass code from the campaign? Type it here.'")
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('ok')
