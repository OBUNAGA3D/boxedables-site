"""Ready to print panel: dark slate grey instead of blue (game-UI reference). python3 patch_grey.py in out"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
rep('.actpanel { background: linear-gradient(180deg, #2F86F0 0%, #1E6FD9 45%, #1552B0 100%) !important; box-shadow: inset 0 0 0 4px rgba(255,255,255,.18),',
    '.actpanel { background: linear-gradient(180deg, #4A5162 0%, #3C4252 45%, #2E3340 100%) !important; box-shadow: inset 0 0 0 4px rgba(255,255,255,.10),')
rep('.actpanel #dlNote { color: #E6F1FF !important; }', '.actpanel #dlNote { color: #E3E7EE !important; }')
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('ok')
