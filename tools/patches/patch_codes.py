"""Admin > Codes: delete unused or cancelled codes (one by one, or all unused ones in the list). python3 patch_codes.py in out"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('expected 1 of %r, found %d' % (a[:80], s.count(a)))
    s = s.replace(a, b)
rep("""        if (r.by) act('Cancel pass', function () { return cancelPass(r.by).then(function () { return DBX.collection('codes').doc(r.id).update({ off: true }); }); });""",
    """        if (r.by) act('Cancel pass', function () { return cancelPass(r.by).then(function () { return DBX.collection('codes').doc(r.id).update({ off: true }); }); });
        if (!r.by || r.off) act('Delete', function () { return DBX.collection('codes').doc(r.id).delete(); });   // a used code can go once its pass is cancelled (the pass record keeps the code number)""")
rep("""    var listCsv = []; csvBtn(tools, listCsv, 'Boxedables-all-codes.csv');""",
    """    var listCsv = []; csvBtn(tools, listCsv, 'Boxedables-all-codes.csv');
    var delAll = el('button', 'galdel danger', 'Delete unused & cancelled in this list'); delAll.type = 'button'; tools.appendChild(delAll);
    delAll.addEventListener('click', function () {   // unused and cancelled codes shown right now (search and filter apply)
      var ids = listCsv.filter(function (r) { return !r.by || r.off; }).map(function (r) { return r.id; });
      if (!ids.length) { toast('No unused or cancelled codes in this list.'); return; }
      if (delAll.dataset.sure !== String(ids.length)) { delAll.dataset.sure = String(ids.length); delAll.textContent = 'Delete ' + ids.length + ' code' + (ids.length === 1 ? '' : 's') + '? Click again'; return; }
      delAll.disabled = true; delAll.textContent = 'Deleting\\u2026';
      Promise.all(ids.map(function (id) { return DBX.collection('codes').doc(id).delete(); })).then(function () { toast('Deleted ' + ids.length + ' code' + (ids.length === 1 ? '' : 's') + '.'); }, function () { toast('Couldn\\u2019t delete some codes. Try again.'); })
        .then(function () { delAll.disabled = false; delAll.dataset.sure = ''; delAll.textContent = 'Delete unused & cancelled in this list'; load(); });
    });
    q.addEventListener('input', function () { delAll.dataset.sure = ''; delAll.textContent = 'Delete unused & cancelled in this list'; });""")
rep("""    body.appendChild(el('p', 'note', 'Cancel pass ends that member’s pass today and removes their Founder badge and license (use it after a refund). Characters they already downloaded stay theirs.'));""",
    """    body.appendChild(el('p', 'note', 'Cancel pass ends that member’s pass today and removes their Founder badge and license (use it after a refund). Characters they already downloaded stay theirs. Delete removes an unused code, or a used one after Cancel pass (the member’s pass record keeps the code number). Codes with an active pass can’t be deleted.'));""")
open(sys.argv[2], 'w', encoding='utf-8').write(s); print('ok')
