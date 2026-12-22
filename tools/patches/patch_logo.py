"""The white 3D logo everywhere people see it; the flat logo stays only as the shape for printed logos (Dec 22, 2026).
python3 patch_logo.py page.html logo3d.webp"""
import sys, re, base64
p, f = sys.argv[1:3]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
flat = re.search(r'class="brandlogo" src="(data:image/png;base64,[^"]+)"', s).group(1)
rep(flat, 'data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode())
rep("    img.src = document.querySelector('.brandlogo').src;", "    img.src = '" + flat + "';   // flat letters: this one is traced and printed, so not the 3D picture")
rep('.brandlogo { display: block; height: 40px; width: auto; filter: url(#bxOutline); }', '.brandlogo { display: block; height: 50px; width: auto; }')
rep('.logo .brandlogo { height: 34px; }', '.logo .brandlogo { height: 50px; margin: -8px 0; }')
rep('.logo .brandlogo { height: 26px !important; }', '.logo .brandlogo { height: 42px !important; margin: -8px 0; }')
rep('height: 50px !important; filter: url(#bxOutline) drop-shadow(0 4px 0 #0B3B38) drop-shadow(0 10px 10px rgba(110,95,0,.3)) !important; }', 'height: 74px !important; margin: -12px 0 -12px -6px; filter: drop-shadow(0 6px 7px rgba(110,95,0,.35)) !important; }')
rep('.admlogo { height: 36px !important; flex: none; }', '.admlogo { height: 54px !important; margin: -4px 0; flex: none; }')
rep('  .admlogo { height: 26px !important; }', '  .admlogo { height: 38px !important; }')
rep('.cfx-back img { width: 62%; filter: drop-shadow(0 4px 0 #0B3B38); }', '.cfx-back img { width: 70%; }')
rep('max-width: 48%; filter: drop-shadow(0 3px 0 #0B3B38); }', 'max-width: 52%; }')
open(p, 'w', encoding='utf-8').write(s)
