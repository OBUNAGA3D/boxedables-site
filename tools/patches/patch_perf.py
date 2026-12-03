"""Faster preview: saturation inside the renderer instead of a CSS filter; lower the preview resolution on slow screens. python3 patch_perf.py in out"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1 of %r, found %d' % (a[:80], s.count(a)))
    s = s.replace(a, b)
# 1. the CSS filter re-applied to the whole canvas every frame: gone
rep('.stage canvas.mainview { filter: saturate(1.15); }\n', '')
# 2. same +15% saturation (sRGB, CSS saturate() weights) done in the main renderer's shader, through the otherwise unused Cineon slot
rep("  var SOFT_TONE = THREE.CustomToneMapping || THREE.NoToneMapping;",
    "  var SOFT_TONE = THREE.CustomToneMapping || THREE.NoToneMapping, SAT_TONE = SOFT_TONE;\n"
    "  if (THREE.ShaderChunk && THREE.CustomToneMapping && THREE.CineonToneMapping) {   // main preview only: soft tone + 15% more saturation (was a CSS filter, which cost a full extra pass every frame)\n"
    "    var tpf = THREE.ShaderChunk.tonemapping_pars_fragment, tpf2 = tpf.replace(/vec3 OptimizedCineonToneMapping\\( vec3 color \\) \\{[\\s\\S]*?\\n\\}/, 'vec3 CustomToneMapping( vec3 color );\\nvec3 OptimizedCineonToneMapping( vec3 color ) { vec3 c = CustomToneMapping( color ); vec3 g = pow( max( c, vec3( 0.0 ) ), vec3( 1.0 / 2.2 ) ); float L = dot( g, vec3( 0.2126, 0.7152, 0.0722 ) ); g = clamp( mix( vec3( L ), g, 1.15 ), 0.0, 1.0 ); return pow( g, vec3( 2.2 ) ); }');\n"
    "    if (tpf2 !== tpf) { THREE.ShaderChunk.tonemapping_pars_fragment = tpf2; SAT_TONE = THREE.CineonToneMapping; }\n"
    "  }")
rep("  renderer.toneMapping = SOFT_TONE;", "  renderer.toneMapping = SAT_TONE;")
# 3. lower the preview resolution step by step when frames are slow (high-DPI laptops); never below 1
rep("  (function loop() {\n    if (SHELF.open) { requestAnimationFrame(loop); return; }",
    "  var PR = { cap: Math.min(window.devicePixelRatio || 1, 2), t0: 0, n: 0, slow: 0 }; PR.cur = PR.cap;\n"
    "  function prTick(now) {   // average frame time over 2 s; two slow windows in a row: a quarter step sharper image less\n"
    "    if (document.hidden || PR.cur <= 1) return;\n"
    "    if (!PR.t0) { PR.t0 = now; PR.n = 0; return; }\n"
    "    PR.n++; if (now - PR.t0 < 2000) return;\n"
    "    var avg = (now - PR.t0) / PR.n; PR.t0 = now; PR.n = 0;\n"
    "    if (avg > 26) { if (++PR.slow >= 2) { PR.slow = 0; PR.cur = Math.max(1, PR.cur - 0.25); renderer.setPixelRatio(PR.cur); } } else PR.slow = 0;\n"
    "  }\n"
    "  (function loop() {\n    if (SHELF.open) { requestAnimationFrame(loop); return; }\n    prTick(performance.now());")
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('ok')
