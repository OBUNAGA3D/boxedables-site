"""Box tab and 'Box only' icons follow the box shape (rounded box icon when Rounded is picked). python3 patch_round.py in out"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1 of %r, found %d' % (a[:80], s.count(a)))
    s = s.replace(a, b)
rep("  function bxFill(root) {",
    "  function boxIcoSync() {   // the Box tab and 'Box only' download show the shape the member picked\n    var k = (typeof BOXSHAPE !== 'undefined' && BOXSHAPE && BOXSHAPE.shape === 'rounded') ? 'cubeRound' : 'cube';\n    document.querySelectorAll('#tabBox img, #dlBox img').forEach(function (im) { if (im.getAttribute('src') !== icoUrl(k)) im.src = icoUrl(k); });\n  }\n  function bxFill(root) {")
rep("  function applyBoxShape() {\n    if (!libSel) return;", "  function applyBoxShape() {\n    boxIcoSync();\n    if (!libSel) return;")
rep("      BOXSHAPE.shape = st.boxShape.shape || 'classic'; BOXSHAPE.tag = false;", "      BOXSHAPE.shape = st.boxShape.shape || 'classic'; BOXSHAPE.tag = false; boxIcoSync();")
rep("        bxFill(document);\n        var cp = document.getElementById('clickPill');", "        bxFill(document); boxIcoSync();\n        var cp = document.getElementById('clickPill');")
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('ok')
