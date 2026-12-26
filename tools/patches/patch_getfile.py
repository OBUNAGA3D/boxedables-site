"""Admin > Characters: "Download file" gives back the exact 3MF that was uploaded (owner lost Peanut's original, Dec 26, 2026)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep("fx = btn('Expressions'), rp = btn('Replace file'), hs =", "fx = btn('Expressions'), gf = btn('Download file'), rp = btn('Replace file'), hs =")
rep("        if (hs) hs.addEventListener('click', function () { open('history'); });\n",
"""        gf.title = 'Your original 3MF, exactly as you uploaded it';
        // the stored file itself, unchanged (also for earlier files in History)
        function getFile(b, asset, extra) {
          if (!downloads) { toast('Downloads aren\\u2019t available in this view.'); return; }
          var t = b.textContent; b.disabled = true; b.textContent = 'Getting it\\u2026';
          fetchAsset(asset).then(function (buf) {
            return downloads.save({ filename: String(data.name || 'Character').replace(/[^\\w -]+/g, '').trim().replace(/\\s+/g, '_') + '_Boxedables' + (extra || '') + '.3mf', data: new Blob([buf], { type: 'model/3mf' }) });
          }).catch(function (e) { if (!(e && e.code === 'declined')) toast('Couldn\\u2019t get that file. Try again.'); }).then(function () { b.disabled = false; b.textContent = t; });
        }
        gf.addEventListener('click', function () { getFile(gf, data.asset); });
        if (hs) hs.addEventListener('click', function () { open('history'); });
""")
rep("var rb = el('button', 'galdel', 'Restore'); rb.type = 'button'; r.appendChild(rb); panel.appendChild(r);",
"var hg = el('button', 'galdel', 'Download'); hg.type = 'button'; r.appendChild(hg); hg.addEventListener('click', function () { getFile(hg, h.asset, '_' + new Date(h.at).toISOString().slice(0, 10)); });\n              var rb = el('button', 'galdel', 'Restore'); rb.type = 'button'; r.appendChild(rb); panel.appendChild(r);")
open(p, 'w', encoding='utf-8').write(s)
