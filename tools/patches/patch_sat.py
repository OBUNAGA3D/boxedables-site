"""Main 3D preview: colors 15% more saturated (display only). python3 patch_sat.py in out"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]; s = s.replace(a, b)
rep('  stage.prepend(renderer.domElement);\n', '  renderer.domElement.classList.add(\'mainview\');   // shown 15% more saturated (CSS); downloads and pictures are unchanged\n  stage.prepend(renderer.domElement);\n')
rep('.bxe { display: inline-flex;', '.stage canvas.mainview { filter: saturate(1.15); }\n.bxe { display: inline-flex;')
rep('.stage { background: radial-gradient(120% 90% at 50% 8%, #BFEAFF 0%, #5CC3FF 38%, #1E8FE0 72%, #0F5EA8 100%) !important; }', '.stage { background: radial-gradient(120% 90% at 50% 8%, #BAEBFF 0%, #4FC6FF 38%, #1092EF 72%, #0560B5 100%) !important; }   /* 15% more saturated, to match the preview */')
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('ok')
