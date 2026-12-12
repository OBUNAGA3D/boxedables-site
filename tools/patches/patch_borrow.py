"""Someone else's design: a bar on the preview ('You're editing a copy of X by Y' + Back to my design / Keep this copy),
and the box name follows a new character unless the member typed it. python3 patch_borrow.py in out"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('expected %d of %r, found %d' % (n, a[:90], s.count(a)))
    s = s.replace(a, b)

# ---- 1. the bar's markup, inside the preview
rep('  <div class="stage" id="stage">',
    '  <div class="stage" id="stage">\n'
    '    <div class="borrowbar" id="borrowBar" role="status" hidden><span class="bxe" data-bxi="person" aria-hidden="true"></span><span class="bbtext" id="borrowText"></span>'
    '<span class="bbbtns"><button type="button" class="bbback" id="borrowBack">Back to my design</button><button type="button" class="bbkeep" id="borrowKeep">Keep this copy</button></span></div>')

# ---- 2. the logic, next to openShared
JS = r"""
  // ---------- someone else's design: a bar says whose copy this is, with a way back to what you had ----------
  var BORROW = { on: false, before: null, title: '', by: '' };
  function borrowStart(st, info) {   // info: { title, by }; opens st as a copy of someone else's design
    info = info || {};
    if (info.by && info.by === UID) { borrowEnd(); applyState(st); return; }   // your own design: no bar
    if (!BORROW.on) { try { BORROW.before = captureState(); } catch (e) { BORROW.before = null; } }   // what you had before the first one you opened
    BORROW.on = true; BORROW.title = info.title || 'a Boxedable'; BORROW.by = info.by || '';
    applyState(st); S.nameTyped = false; borrowPaint();
    if (BORROW.by && USR && USR.profiles) USR.profiles([BORROW.by]).then(function (p) { var n = p && p[BORROW.by] && p[BORROW.by].name; if (n && BORROW.on) { BORROW.who = n; borrowPaint(); } }).catch(function () {});
  }
  function borrowPaint() {
    var bar = document.getElementById('borrowBar'), tx = document.getElementById('borrowText'); if (!bar) return;
    bar.hidden = !BORROW.on; if (!BORROW.on) return;
    tx.textContent = '';
    tx.appendChild(document.createTextNode('You’re editing a copy of '));
    tx.appendChild(el('b', '', BORROW.title));
    var who = BORROW.who || (BORROW.by && typeof chatName === 'function' && chatName(BORROW.by) !== 'Member' ? chatName(BORROW.by) : '');
    if (who) { tx.appendChild(document.createTextNode(' by ')); tx.appendChild(el('b', '', who)); }
    tx.appendChild(document.createTextNode('.'));
    document.getElementById('borrowBack').hidden = !BORROW.before;
    bxFill(bar);
  }
  function borrowEnd() {
    BORROW.on = false; BORROW.before = null; BORROW.who = ''; borrowPaint();
    if (/^#s-/.test(location.hash)) try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}   // so a reload doesn't open it again
  }
  document.getElementById('borrowBack').addEventListener('click', function () {
    var st = BORROW.before; borrowEnd();
    if (st) { applyState(st); S.nameTyped = true; histCheck(); toast('Back to your design.'); }
  });
  document.getElementById('borrowKeep').addEventListener('click', function () { borrowEnd(); toast('It’s your copy now. Save it to keep it.'); });
"""
rep("  // shared link: #s-...\n  function openShared() {", JS + "  // shared link: #s-...\n  function openShared() {")
rep("      applyState(d.data().state); toast('Loaded a shared design: ' + (d.data().title || 'Boxedable') + '.');",
    "      borrowStart(d.data().state, { title: d.data().title || 'a shared design', by: d.data().by }); toast('Loaded a shared design: ' + (d.data().title || 'Boxedable') + '.');")
# community gallery (window)
rep("          open.addEventListener('click', function () { applyState(data.state); closeModal(); toast('Loaded \\u201c' + (data.title || 'Boxedable') + '\\u201d. Change it and save your own copy.'); });",
    "          open.addEventListener('click', function () { borrowStart(data.state, { title: data.title || 'Boxedable', by: data.by }); closeModal(); toast('Loaded \\u201c' + (data.title || 'Boxedable') + '\\u201d. Change it and save your own copy.'); });")
# own gallery (window): opening your own design ends any copy
rep("          open.addEventListener('click', function () { applyState(data.state); closeModal(); toast('Loaded \\u201c' + (data.title || 'My design') + '\\u201d.'); });",
    "          open.addEventListener('click', function () { borrowEnd(); applyState(data.state); closeModal(); toast('Loaded \\u201c' + (data.title || 'My design') + '\\u201d.'); });")
# 3D shelf
rep("      closeShelf(it.data.state, function () { toast(com ? 'Loaded",
    "      if (com && it.data.by !== UID) { closeShelf(null, function () { borrowStart(it.data.state, { title: nm, by: it.data.by }); toast('Loaded “' + nm + '”. Change it and save your own copy.'); }); return; }\n"
    "      borrowEnd(); closeShelf(it.data.state, function () { toast(com ? 'Loaded")
# Admin: open a member's design
rep("o.addEventListener('click', function () { applyState(x.state); admClose(); });",
    "o.addEventListener('click', function () { borrowStart(x.state, { title: x.title || 'their design', by: x.by }); admClose(); });")
# saving makes it yours
rep("          .then(function (r) { closeModal(); toast(r === 'posted' ? 'Saved, and posted to the community gallery.' : 'Saved to your gallery.'); })",
    "          .then(function (r) { closeModal(); borrowEnd(); toast(r === 'posted' ? 'Saved, and posted to the community gallery.' : 'Saved to your gallery.'); })")

# ---- 3. box name: stays on a character switch only if the member typed it (and it isn't a character's name)
rep("  document.getElementById('name').addEventListener('input', function (e) { S.name = e.target.value; rebuildName(); });",
    "  document.getElementById('name').addEventListener('input', function (e) { S.name = e.target.value; S.nameTyped = true; rebuildName(); });")
rep("    var typed = S.name.trim(), customName = typed && typed !== (S.defaultName || '') ? S.name : null;",
    "    var typed = S.name.trim(), lc = typed.toLowerCase();\n"
    "    var isCharName = LIB.some(function (x) { return [x.nick, x.name].some(function (n) { return n && String(n).trim().toLowerCase() === lc; }); });   // 'Gorilla', 'Rocco'...: follows the character\n"
    "    var customName = typed && typed !== (S.defaultName || '') && !isCharName && (S.nameTyped || !(typeof BORROW !== 'undefined' && BORROW && BORROW.on)) ? S.name : null;   // someone else's name doesn't stick to your new character")

# ---- 4. styles
CSS = (".borrowbar { position: absolute; z-index: 6; left: 12px; top: 76px; display: flex; align-items: center; gap: 10px; flex-wrap: wrap; justify-content: flex-start;"
       " max-width: min(720px, calc(100% - 24px)); padding: 8px 10px 8px 12px; border-radius: 16px; border: 3px solid #0B3B38; background: linear-gradient(180deg, #FFFFFF, #E6EEF0); box-shadow: 0 4px 0 #0B3B38; color: #10302D; font: 600 14px/1.3 Figtree, sans-serif; }\n"
       ".borrowbar[hidden] { display: none; }\n.borrowbar .bxe .emi { width: 24px; height: 24px; }\n.borrowbar b { font-weight: 800; }\n.borrowbar .bbtext { min-width: 0; }\n"
       ".borrowbar .bbbtns { display: flex; gap: 6px; flex: none; }\n"
       ".borrowbar button { min-height: 36px; padding: 0 12px; border-radius: 11px; border: 2.5px solid #0B3B38; box-shadow: 0 3px 0 #0B3B38; font: 400 14px \"Lilita One\", sans-serif; color: #0B3B38; cursor: pointer; white-space: nowrap; }\n"
       ".borrowbar .bbback { background: linear-gradient(180deg, #FFFFFF, #D7DEE0); }\n.borrowbar .bbkeep { background: linear-gradient(180deg, #FFF09A 0%, #FFD84A 47%, #F7B500 53%, #E99E00 100%); }\n"
       ".borrowbar button:active { transform: translateY(2px); box-shadow: 0 1px 0 #0B3B38; }\n.borrowbar button:focus-visible { outline: 3px solid #1E8FE0; outline-offset: 2px; }\n"
       "@media (max-width: 640px) { .borrowbar { left: 8px; right: 8px; top: auto; bottom: 10px; font-size: 13px; padding: 7px 8px; gap: 6px; } .borrowbar button { min-height: 34px; padding: 0 10px; font-size: 13px; } }\n")
rep('.bxe { display: inline-flex;', CSS + '.bxe { display: inline-flex;')
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('ok')
