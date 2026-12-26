"""Admin > Characters: one box for all expression files, sorted by file name; Gorilla accepts faces whose lids have other triangle counts (Dec 26, 2026)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
# ---- Gorilla: twins by triangle count first, the rest by place and size; names follow the filament
a = s.index("      parts = parts.map(function (p) {\n        var c = mid(p.geom), best = null, bd = 1e9;"); b = s.index("    } else { parts = applySlotNames(parts, e.slots);")
s = s[:a] + """      if (parts.length !== base.length) throw new Error('parts');
      var twin = [], far = function (x, y) { var d = mid(x).distanceTo(mid(y)), m = x.boundingBox.getSize(new THREE.Vector3()), n = y.boundingBox.getSize(new THREE.Vector3()); return d + m.distanceTo(n) * 0.5; };
      parts.forEach(function (p, i) {
        var best = null, bd = 1e9; free.forEach(function (b) { if (triCountOf(b.geom) !== triCountOf(p.geom)) return; var d = mid(b.geom).distanceTo(mid(p.geom)); if (d < bd) { bd = d; best = b; } });
        if (best) { twin[i] = best; free.splice(free.indexOf(best), 1); }
      });
      var pairs = []; parts.forEach(function (p, i) { if (!twin[i]) free.forEach(function (b) { pairs.push([far(b.geom, p.geom), i, b]); }); });   // eyelids and closed eyes are cut differently: the nearest one of about the same size
      pairs.sort(function (x, y) { return x[0] - y[0]; }).forEach(function (q) { if (q[0] < 9 && !twin[q[1]] && free.indexOf(q[2]) >= 0) { twin[q[1]] = q[2]; free.splice(free.indexOf(q[2]), 1); } });
      if (parts.some(function (p, i) { return !twin[i]; })) throw new Error('parts');
      var votes = {}, reps = {}; parts.forEach(function (p, i) { var g = BX.classify(twin[i].name).group, v = votes[p.slot] = votes[p.slot] || {}; v[g] = (v[g] || 0) + 1; reps[g] = reps[g] || twin[i]; });
      parts = parts.map(function (p, i) {   // a closed eye is printed with the skin filament, so it takes the skin's name and color
        var t = twin[i], v = votes[p.slot], g = BX.classify(t.name).group, top = Object.keys(v).sort(function (x, y) { return v[y] - v[x]; })[0], from = v[top] > v[g] ? reps[top] : t, q = {};
        Object.keys(from).forEach(function (k) { q[k] = from[k]; }); q.geom = p.geom; q.k = base.indexOf(t); return q;
      });
""" + s[b:]
rep("var parts = BX.parse3MF(buf), base = e.parts, free = base.slice();", "var parts = BX.parse3MF(buf), base = e.parts, free = base.slice(); if (!parts.length) return parts;")
# ---- the panel can be filled and saved from outside
rep("      host.appendChild(list); host.appendChild(fi); host.appendChild(dz); host.appendChild(bar);\n",
    "      host.appendChild(list); if (cx.many) bar = el('div', 'fxsave'), bar.appendChild(msg); else { host.appendChild(fi); host.appendChild(dz); } host.appendChild(bar);\n")
rep("rows.some(function (r) { return r.bad; }) ? 'Remove the files marked in red first.' : dirty ? 'Not saved yet.' : ''; }",
    "rows.some(function (r) { return r.bad; }) ? 'Remove the files marked in red first.' : dirty ? 'Not saved yet.' : ''; if (cx.changed) cx.changed(); }")
rep("(r.buf ? 'New. Checked: fits like the standard one.'", "(r.buf ? (r.again ? 'New file for this face. Checked: fits like the standard one.' : 'New. Checked: fits like the standard one.')")
rep("            if (rows.length >= 12) { toast('Up to 12 expressions per character.'); return; }\n", "")
rep("var r = { id: newId(), name: guess(f.name), buf: buf }; check(r); rows.push(r); touch(); paint(); res(); }, 20); }); });",
    """var nm = guess(f.name), at = -1; rows.forEach(function (x, i) { if (x.name.trim().toLowerCase() === nm.toLowerCase()) at = i; });
              if (at < 0 && rows.length >= 12) { toast('Up to 12 expressions per character.'); res(); return; }
              var r = at < 0 ? { id: newId(), name: nm, buf: buf } : { id: rows[at].id, name: rows[at].name, off: rows[at].off, buf: buf, again: true };   // the same name again is a newer file for that face: saved designs keep it
              check(r); if (at >= 0) rows[at] = r; else { rows.push(r); sortNew(r); } touch(); paint(); res(); }, 20); }); });""")
rep("      function add(files) {\n        [].slice.call(files || []).reduce(function (q, f) {",
    """      function sortNew(r) {   // new faces line up in the usual order: Sleepy, Angry, Surprised, Side-eye, Asleep
        var U = ['sleepy', 'angry', 'surprised', 'side-eye', 'asleep'], n = function (x) { return U.indexOf(x.name.trim().toLowerCase()); }, i = rows.length - 1;
        if (n(r) >= 0) while (i > 0 && rows[i - 1].buf && !rows[i - 1].again && n(rows[i - 1]) > n(r)) { rows[i] = rows[i - 1]; rows[--i] = r; }
      }
      function add(files) {
        return [].slice.call(files || []).reduce(function (q, f) {""")
rep("      sv.addEventListener('click', function () {\n        var names = [zero].concat(rows)", "      function saveAll() {\n        var names = [zero].concat(rows)")
rep("{ toast('Give every expression a name.'); return; }", "{ toast('Give every expression a name.'); return Promise.resolve(false); }")
rep("{ toast('Two expressions have the same name.'); return; }", "{ toast('Two expressions have the same name.'); return Promise.resolve(false); }")
rep("        fresh.reduce(function (q, r) { return q.then(function () { msg.textContent = 'Uploading '", "        return fresh.reduce(function (q, r) { return q.then(function () { msg.textContent = 'Uploading '")
rep("rows.forEach(function (r) { delete r.buf; delete r.parts; }); busy = false;", "rows.forEach(function (r) { delete r.buf; delete r.parts; delete r.again; }); busy = false;")
rep("cx.saved(faces, face0);\n          });\n        }).catch(function (e) { busy = false; paintBar(); msg.textContent = e && e.message === 'no-assets' ? 'Uploading files needs editor access to this page.' : 'That didn\\u2019t work. Try again.'; });\n      });\n      paint();",
    """cx.saved(faces, face0); return true;
          });
        }).catch(function (e) { busy = false; paintBar(); msg.textContent = e && e.message === 'no-assets' ? 'Uploading files needs editor access to this page.' : 'That didn\\u2019t work. Try again.'; return false; });
      }
      sv.addEventListener('click', saveAll);
      paint();
      if (cx.many) cx.many({ add: add, save: saveAll, bad: function () { return rows.some(function (r) { return r.bad; }); }, dirty: function () { return dirty; } });""")
rep("    }).catch(function () { wait.className = 'planwarn'; wait.textContent = 'Couldn\\u2019t load the standard file. Reload the page and try again.'; });\n  }\n",
    """    }).catch(function () { wait.className = 'planwarn'; wait.textContent = 'Couldn\\u2019t load the standard file. Reload the page and try again.'; if (cx.many) cx.many(null); });
  }
  // One box for the expression files of all characters: the file name says whose face it is ("Mochi Sleepy.3mf"), then one Save for everything
  function facesBox(box, listHost) {
    box.appendChild(el('b', 'admsub', 'Add expressions'));
    box.appendChild(el('p', 'note', 'Drop the faces of all your characters at once. The site sorts them by file name, so start each name with the character, like \\u201cMochi Sleepy.3mf\\u201d.'));
    var fi = el('input'), dz = el('label', 'dropzone'), out = el('div', 'fxmany'), miss = el('div'), bar = el('div', 'fxsave'), sv = el('button', 'go', 'Save all expressions'), msg = el('p', 'note'), G = {}, busy = false;
    fi.type = 'file'; fi.accept = '.3mf'; fi.multiple = true; fi.id = 'fxManyFile'; dz.htmlFor = fi.id; sv.type = 'button'; msg.setAttribute('role', 'status');
    dz.appendChild(el('b', '', 'Drop expression 3MF files here')); dz.appendChild(el('span', '', 'or click to choose. All characters together.'));
    bar.appendChild(sv); bar.appendChild(msg); bar.hidden = true;
    [fi, dz, miss, out, bar].forEach(function (x) { box.appendChild(x); });
    var plain = function (t) { return ' ' + String(t || '').toLowerCase().replace(/\\.3mf$/, '').replace(/[^a-z0-9]+/g, ' ').trim() + ' '; };
    var groups = function () { return Object.keys(G).map(function (k) { return G[k]; }); };
    function paint(keep) {
      var g = groups(), bad = g.some(function (x) { return x.api && x.api.bad(); }), todo = g.filter(function (x) { return x.api && x.api.dirty(); }).length;
      bar.hidden = !g.length; sv.disabled = busy || bad || !todo;
      if (!busy && !keep) msg.textContent = bad ? 'Remove the files marked in red first.' : todo ? 'Ready: ' + todo + (todo === 1 ? ' character.' : ' characters.') + ' Not saved yet.' : '';
    }
    function group(c) {
      if (G[c.id]) return G[c.id].ready;
      var g = G[c.id] = { c: c, host: el('div', 'admbox') }; out.appendChild(g.host);
      g.ready = new Promise(function (res) {
        facesPanel(g.host, { ref: DBX.collection('characters').doc(c.doc), name: c.name, nick: c.nick, faces: c.data.faces, face0: c.data.face0, changed: function () { paint(); }, saved: function () {},
          entry: function () { return libOf(c.id); },
          base: function () { var e = libOf(c.id); if (c.id === 'kingkong') { e.file = KONG.asset; return Promise.resolve(e); } return e ? Promise.resolve(e) : fetchAsset(c.data.asset).then(function (buf) { var ps = applySlotNames(BX.parse3MF(buf), c.data.slots); if (!ps.length) throw new Error('empty'); return { id: c.id, parts: ps, slots: c.data.slots, file: c.data.asset }; }); },
          many: function (api) { g.api = api; res(g); } });
      });
      return g.ready;
    }
    function add(files) {
      files = [].slice.call(files || []); if (!files.length || busy) return; busy = true; miss.textContent = ''; bar.hidden = false; sv.disabled = true; msg.textContent = 'Reading the file names\\u2026';
      var lost = [], n = 0;
      DBX.collection('characters').get().then(function (snap) {
        var cs = [], kk = libOf('kingkong');
        snap.docs.forEach(function (d) { if (d.id.charAt(0) !== '_') { var x = d.data(); cs.push({ id: 'c-' + d.id, doc: d.id, name: x.name, nick: x.nick || '', data: x }); } });
        if (kk) cs.push({ id: 'kingkong', doc: '_kingkong', name: 'Gorilla', nick: kk.nick || '', data: kk });
        var jobs = {};
        files.forEach(function (f) {
          var t = plain(f.name), best = null, len = 0, tie = false;
          cs.forEach(function (c) { [c.nick, c.name].forEach(function (nm) { var k = plain(nm); if (k.length < 3 || t.indexOf(k) < 0) return; if (k.length > len) { best = c; len = k.length; tie = false; } else if (k.length === len && best !== c) tie = true; }); });
          if (!/\\.3mf$/i.test(f.name) || !best || tie) lost.push(f.name); else (jobs[best.id] = jobs[best.id] || { c: best, files: [] }).files.push(f);
        });
        var total = files.length - lost.length;
        return Object.keys(jobs).reduce(function (q, k) {
          return q.then(function () { return group(jobs[k].c); }).then(function (g) {
            if (!g.api) return;
            return jobs[k].files.reduce(function (q2, f) { return q2.then(function () { msg.textContent = 'Checking ' + (++n) + ' of ' + total + ': ' + f.name; return g.api.add([f]); }); }, Promise.resolve());
          });
        }, Promise.resolve());
      }).then(function () {
        if (lost.length) miss.appendChild(el('p', 'planwarn', 'Not added, because the name doesn\\u2019t match one of your characters: ' + lost.join(', ') + '. Rename them like \\u201cMochi Sleepy.3mf\\u201d and drop them again.'));
        busy = false; paint();
      }).catch(function () { busy = false; paint(); msg.textContent = 'That didn\\u2019t work. Try again.'; });
    }
    fi.addEventListener('change', function () { var f = [].slice.call(fi.files); fi.value = ''; add(f); });
    ['dragenter', 'dragover'].forEach(function (t) { dz.addEventListener(t, function (e) { e.preventDefault(); dz.classList.add('over'); }); });
    ['dragleave', 'dragend'].forEach(function (t) { dz.addEventListener(t, function () { dz.classList.remove('over'); }); });
    dz.addEventListener('drop', function (e) { e.preventDefault(); dz.classList.remove('over'); add(e.dataTransfer && e.dataTransfer.files); });
    sv.addEventListener('click', function () {
      var todo = groups().filter(function (g) { return g.api && g.api.dirty(); }), n = 0, bad = []; busy = true; paint();
      todo.reduce(function (q, g) {
        return q.then(function () { msg.textContent = 'Saving ' + (g.c.nick || g.c.name) + ' (' + (++n) + ' of ' + todo.length + ')\\u2026 Keep this page open.'; return g.api.save(); })
          .then(function (ok) { if (ok) { g.host.remove(); delete G[g.c.id]; } else bad.push(g.c.nick || g.c.name); });
      }, Promise.resolve()).then(function () {
        busy = false; var ok = todo.length - bad.length; paint(true); bar.hidden = false; miss.textContent = '';
        msg.textContent = (ok ? 'Saved ' + ok + (ok === 1 ? ' character' : ' characters') + '. Members can pick the new faces now.' : '') + (bad.length ? ' Not saved: ' + bad.join(', ') + '. Press Save again.' : ''); if (ok && !bad.length) goFlash(sv);
        adminList(listHost);
      });
    });
  }
""")
rep("    body.appendChild(el('b', 'admsub', 'Published characters'));\n    var listHost = el('div'); body.appendChild(listHost); adminList(listHost);",
    "    var listHost = el('div');\n    if (DBX) { var fxb = el('div', 'admbox admadd'); body.appendChild(fxb); facesBox(fxb, listHost); }\n    body.appendChild(el('b', 'admsub', 'Published characters'));\n    body.appendChild(listHost); adminList(listHost);")
rep(".fxsave .note { margin: 0; }", ".fxsave .note { margin: 0; }\n.fxsave[hidden] { display: none; }\n#fxManyFile { position: absolute; width: 1px; height: 1px; opacity: 0; pointer-events: none; }\n.fxmany > .admbox { margin-top: 12px; }")
open(p, 'w', encoding='utf-8').write(s)
# ---- small pictures: a closed eye has no eye parts left, so frame it like the standard face
s = open(p, encoding='utf-8').read()
rep("function makeThumb(parts, view, face) {", "function makeThumb(parts, view, face, std) {")
rep("        var eb = new THREE.Box3();", "        if (std) { var em = std.filter(function (p) { return /^(eyes?|eyewhites?|eyeballs?|whites?|sclera|iris(es)?|pupils?|eyelids?|lids?)$/.test(BX.classify(p.name).group); }); if (em.length) eyeM = em.map(function (p) { var m = new THREE.Mesh(p.geom); m.matrixAutoUpdate = false; m.matrix.copy(grp.matrixWorld); m.updateMatrixWorld(true); return m; }); }\n        var eb = new THREE.Box3();")
rep("r.thumb = makeThumb(ps, null, true) || '';", "r.thumb = makeThumb(ps, null, true, base.parts) || '';")
rep("    host.appendChild(el('p', 'note', 'The same character with another face.", "    if (!cx.many) host.appendChild(el('p', 'note', 'The same character with another face.")
rep("' parts instead of ' + base.parts.length + '. Look at it in the preview after saving.'", "' parts instead of ' + base.parts.length + '. Is it the right character? Look at it in the preview after saving.'")
open(p, 'w', encoding='utf-8').write(s)
