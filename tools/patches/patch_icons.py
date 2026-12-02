"""Swap every icon in the customizer to the flat game-style drawings. python3 patch_icons.py in.html out.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
ICONS = json.load(open('/home/claude/work/icons.min.json'))

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit('expected %d of %r, found %d' % (count, old[:90], n))
    s = s.replace(old, new)

# ---- 1. the icon drawings and helpers, at the top of the main script
helpers = '''
  // ---------- icons: flat game-style drawings (thick outline, shine, shade). Every icon on the page comes from here ----------
  var BXI = ''' + json.dumps(ICONS, separators=(',', ':'), ensure_ascii=True) + ''';
  var BXI_U = {};
  function icoUrl(k) { if (!BXI[k]) return ''; return BXI_U[k] || (BXI_U[k] = 'data:image/svg+xml,' + encodeURIComponent(BXI[k])); }
  function icoHTML(k, cls) { var u = icoUrl(k); return u ? '<img class="bxi' + (cls ? ' ' + cls : '') + '" alt="" src="' + u + '">' : ''; }
  function bxFill(root) {   // <span class="bxe" data-bxi="name"> placeholders in the page get their picture
    (root || document).querySelectorAll('.bxe[data-bxi]').forEach(function (sp) { if (!sp.firstChild) sp.innerHTML = icoHTML(sp.getAttribute('data-bxi'), 'emi'); });
  }
  bxFill(document);
  try { document.documentElement.style.setProperty('--bxi-padlock', 'url("' + icoUrl('padlock') + '")'); } catch (e) {}
'''
rep('<script>\n(function () {\n  var fonts = {', '<script>\n(function () {' + helpers + '  var fonts = {')

# ---- 2. the old 3D icon maker hands out the drawings instead
rep('    function render(kind) {\n      var R = getR(),', '    function render(kind) {\n      if (BXI[kind]) return icoUrl(kind);   // flat drawings replaced the 3D renders\n      var R = getR(),')
rep("btnLeader: 'trophy', tabChar: 'charHead',",
    "btnLeader: 'trophy', toolsBtn: 'tools', undoBtn: 'undo', redoBtn: 'redo', panelTog: 'panel', shBack: 'backArrow', shFindBtn: 'search', libMore: 'search', surpriseBtn: 'dice',\n      stL: 'storage', dlTray: 'tray', dlStorage: 'storage', btnAccount: 'person', tabChar: 'charHead',")
rep("        var cp = document.getElementById('clickPill');", "        bxFill(document);\n        var cp = document.getElementById('clickPill');")

# ---- 3. emoji used as icons in the page markup
B = lambda k: '<span class="bxe" data-bxi="%s" aria-hidden="true"></span>' % k
rep('aria-selected="true">💬 Chat</button>', 'aria-selected="true">' + B('bubble') + ' Chat</button>')
rep('aria-selected="false">📸 Prints &amp; designs</button>', 'aria-selected="false">' + B('camera') + ' Prints &amp; designs</button>')
rep('<span aria-hidden="true">📷</span><span class="sr">Share a picture</span>', B('camera') + '<span class="sr">Share a picture</span>')
rep('aria-label="Share the box you\'re making">🎨</button>', 'aria-label="Share the box you\'re making">' + B('palette') + '</button>')
rep('title="Emoji">😊</button>', 'title="Emoji">' + B('smile') + '</button>')
rep('<span class="cbico" aria-hidden="true">💬<span class="chatbadge"', '<span class="cbico" aria-hidden="true">' + B('bubble') + '<span class="chatbadge"')
rep('<i aria-hidden="true">🏆</i>', '<i aria-hidden="true">' + B('trophy') + '</i>')
rep('id="clawLb">🏆 Leaderboard</button>', 'id="clawLb">' + B('trophy') + ' Leaderboard</button>')
rep('<b>🎉 You got it!</b>', '<b>' + B('party') + ' You got it!</b>')
rep('id="clawWinLb">🏆 See the leaderboard</button>', 'id="clawWinLb">' + B('trophy') + ' See the leaderboard</button>')
rep('<span aria-hidden="true">🎲</span>', B('dice'), 3)
rep('.wzcol.locked::after { content: "🔒"; font-size: 10px; }', '.wzcol.locked::after { content: ""; flex: none; width: 13px; height: 13px; background: var(--bxi-padlock) center / contain no-repeat; }')

# ---- 4. emoji used as icons in code
rep("if (state.when === 'all') return '∞ Never resets';", "if (state.when === 'all') return 'Never resets';")
rep("return '⏱ Resets in ' + left(", "return 'Resets in ' + left(", 2)
rep("reset.textContent = resetText();", "reset.innerHTML = icoHTML(state.when === 'all' ? 'infinity' : 'stopwatch', 'emi') + resetText();", 2)
rep("var BADGES = [[1, 'First print', '\\u2b50'], [20, 'Collector', '\\ud83c\\udfc5'], [50, 'Super collector', '\\ud83c\\udfc6'], [100, 'Boxedables legend', '\\ud83d\\udc51']];",
    "var BADGES = [[1, 'First print', 'sparkle'], [20, 'Collector', 'medal'], [50, 'Super collector', 'trophy'], [100, 'Boxedables legend', 'crown']];\n  function badgeIco(k) { var b = el('b'); b.innerHTML = icoHTML(k, 'bdi'); return b; }")
rep("fb.appendChild(el('b', '', '\\u2605')); fb.appendChild(el('span', '', 'Founder'));", "fb.appendChild(badgeIco('starBadge')); fb.appendChild(el('span', '', 'Founder'));")
rep("x.appendChild(el('b', '', b[2])); x.appendChild(el('span', '', b[1]));", "x.appendChild(badgeIco(b[2])); x.appendChild(el('span', '', b[1]));")
rep("c.appendChild(el('b', '', '\\ud83c\\udf89')); c.appendChild(el('span', '', 'Complete set'));", "c.appendChild(badgeIco('party')); c.appendChild(el('span', '', 'Complete set'));")
rep("function msgSummary(m) { return m.text || (m.design ? '\\ud83c\\udfa8 shared a box design' : (m.img ? '\\ud83d\\udcf7 shared a picture' : '')); }",
    "function msgSummary(m) { return m.text || (m.design ? 'shared a box design' : (m.img ? 'shared a picture' : '')); }\n  function msgIco(m) { return m.text ? '' : m.design ? icoHTML('palette', 'emi') : m.img ? icoHTML('camera', 'emi') : ''; }")
rep("chatLine.appendChild(el('b', '', chatName(last.by) + ': ')); chatLine.appendChild(document.createTextNode(msgSummary(last)));",
    "chatLine.appendChild(el('b', '', chatName(last.by) + ': ')); chatLine.insertAdjacentHTML('beforeend', msgIco(last)); chatLine.appendChild(document.createTextNode(msgSummary(last)));")
rep("var q = CHAT.byId[m.re], qd = el('div', 'quote', q ? chatName(q.by) + ': ' + msgSummary(q) : 'An earlier message');",
    "var q = CHAT.byId[m.re], qd = el('div', 'quote', q ? chatName(q.by) + ': ' + msgSummary(q) : 'An earlier message'); if (q) qd.insertAdjacentHTML('afterbegin', msgIco(q));")
rep("t.appendChild(el('b', '', '\\ud83d\\udccc ' + chatName(p.by) + ': '));", "var pb = el('b'); pb.innerHTML = icoHTML('pin', 'emi'); pb.appendChild(document.createTextNode(' ' + chatName(p.by) + ': ')); t.appendChild(pb);")
rep("e.appendChild(el('i', '', '\\ud83d\\udc4b'));", "var wi = el('i'); wi.innerHTML = icoHTML('wave'); e.appendChild(wi);")
rep("e.appendChild(document.createTextNode('Say hi, show a photo of your print with \\ud83d\\udcf7, or share the box you\\u2019re making with \\ud83c\\udfa8.'));",
    "e.appendChild(document.createTextNode('Say hi, show a photo of your print with ')); e.insertAdjacentHTML('beforeend', icoHTML('camera', 'emi')); e.appendChild(document.createTextNode(', or share the box you\\u2019re making with ')); e.insertAdjacentHTML('beforeend', icoHTML('palette', 'emi')); e.appendChild(document.createTextNode('.'));")
rep("e.appendChild(el('i', '', '\\ud83d\\udcf8'));", "var ci = el('i'); ci.innerHTML = icoHTML('camera'); e.appendChild(ci);")
rep("function actBtn(label, txt, fn) { var b = el('button', '', txt);", "function actBtn(label, txt, fn) { var b = el('button', '', BXI[txt] ? '' : txt); if (BXI[txt]) b.innerHTML = icoHTML(txt, 'emi');")
rep("actBtn('Reply', '\\u21a9\\ufe0f',", "actBtn('Reply', 'reply',")
rep("actBtn('Report this message', '\\ud83d\\udea9',", "actBtn('Report this message', 'flag',")
rep("actBtn('Pin this message', '\\ud83d\\udccc',", "actBtn('Pin this message', 'pin',")
rep("actBtn('Delete this message', '\\ud83d\\uddd1\\ufe0f',", "actBtn('Delete this message', 'trash',")

rep("if (isStaff(m.by)) who.appendChild(el('span', 'crown', '\\ud83d\\udc51 Creator'));",
    "if (isStaff(m.by)) { var cw = el('span', 'crown'); cw.innerHTML = icoHTML('crown', 'emi') + ' Creator'; who.appendChild(cw); }")
rep("function msgIco(m) { return m.text ? '' : m.design ? icoHTML('palette', 'emi') : m.img ? icoHTML('camera', 'emi') : ''; }", "function msgIco(m) { return m.text ? '' : (m.design ? icoHTML('palette', 'emi') : m.img ? icoHTML('camera', 'emi') : '') + ' '; }")

rep("btnLicense: 'clipboard',", "btnLicense: 'license',")
rep("['codes', 'Codes', 'clipboard', adminCodes, 'People'],", "['codes', 'Codes', 'codeTicket', adminCodes, 'People'],")
rep("'active passes': ['gold', 'clipboard'], 'with an active pass': ['gold', 'clipboard'],", "'active passes': ['gold', 'codeTicket'], 'with an active pass': ['gold', 'codeTicket'],")

# ---- the magnifier inside search boxes
import re as _re
_m = _re.findall(r'url\("data:image/svg\+xml,%3Csvg[^"]*?circle cx=\'10\.5\' cy=\'10\.5\' r=\'6\.5\'[^"]*"\)', s)
_m += _re.findall(r'url\("data:image/svg\+xml,%3Csvg[^"]*?%3Ccircle cx=\'10\.5\' cy=\'10\.5\' r=\'6\.5\'/%3E[^"]*"\)', s)
_m = sorted(set(_m))
if len(_m) != 2: sys.exit('search icons: %d' % len(_m))
for u in _m: rep(u, 'var(--bxi-search)')
rep("try { document.documentElement.style.setProperty('--bxi-padlock',", "try { document.documentElement.style.setProperty('--bxi-search', 'url(\"' + icoUrl('search') + '\")'); document.documentElement.style.setProperty('--bxi-padlock',")

# ---- 5. sizes for the new inline icons
css = ('.bxe { display: inline-flex; vertical-align: middle; } .emi { width: 1.3em; height: 1.3em; vertical-align: -0.3em; display: inline-block; flex: none; }\n'
       '.bxe .emi { vertical-align: 0; } .chatempty i .bxi { width: 60px; height: 60px; display: block; margin: 0 auto; } .badge b .bdi { width: 34px; height: 34px; display: block; margin: 0 auto; }\n')
rep('</style>\n</head>', css + '</style>\n</head>')

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
