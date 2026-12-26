"""Expressions: other faces of the same character (Dec 26, 2026).
characters/{id}.faces = [{id, name, asset, thumb, off}], .face0 = {name, thumb} (the normal face). Saved states carry  face: id  ('' = normal)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)

# ---------- look ----------
rep(".libtile.soon .ph { font: 700 26px \"Fredoka\", sans-serif; }", """.libtile.soon .ph { font: 700 26px "Fredoka", sans-serif; }
.faces { margin: 2px 0 8px; padding: 8px 10px 9px; border: 3px solid var(--ink-dark); border-radius: 16px; background: #FFFFFF; box-shadow: 0 3px 0 var(--ink-dark); }
.faces[hidden] { display: none; }
.faces > b { display: block; margin: 0 0 6px; font: 400 15px "Lilita One", sans-serif; color: var(--ink-dark); }
.facegrid { display: flex; gap: 7px; overflow-x: auto; padding: 2px 2px 5px; scroll-snap-type: x proximity; }
.facebtn { flex: 0 0 66px; scroll-snap-align: start; position: relative; display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 4px 2px 5px; border: 2.5px solid var(--ink-dark); border-radius: 13px; background: radial-gradient(circle at 50% 30%, #EAF6FF 0%, #74C2F5 55%, #2A82D0 100%); box-shadow: 0 3px 0 var(--ink-dark); color: var(--ink-dark); font: 700 11.5px "Figtree", sans-serif; cursor: pointer; transition: transform .08s, box-shadow .08s; }
.facebtn:hover { transform: translateY(-1px); box-shadow: 0 4px 0 var(--ink-dark); }
.facebtn:active { transform: translateY(3px); box-shadow: 0 0 0 var(--ink-dark); }
.facebtn:focus-visible { outline: 3px solid var(--gold); outline-offset: 2px; }
.facebtn img, .facebtn .ph { width: 52px; height: 52px; object-fit: contain; display: grid; place-items: center; font: 700 22px "Fredoka", sans-serif; }
.facebtn span:last-child { max-width: 100%; padding: 0 2px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; line-height: 1.25; }
.facebtn[aria-pressed="true"] { background: radial-gradient(circle at 50% 30%, #FFFFFF 0%, #FFE45C 55%, #F5B000 100%); }
.facebtn.busy img { opacity: .45; }
.facebtn.busy::before { content: ""; position: absolute; z-index: 2; top: 24px; left: 50%; width: 16px; height: 16px; margin-left: -10px; border: 3px solid rgba(16,48,45,.25); border-top-color: var(--ink-dark); border-radius: 50%; animation: libSpin .8s linear infinite; }
@media (prefers-reduced-motion: reduce) { .facebtn.busy::before { animation: none; } .facebtn { transition: none; } }
@media (min-width: 901px) { .facegrid { display: grid; grid-template-columns: repeat(var(--fc, 4), minmax(0, 1fr)); overflow: visible; } .facebtn img, .facebtn .ph { width: 66px; height: 62px; object-fit: cover; object-position: 50% 30%; } }
.fxrow { display: grid; grid-template-columns: 60px minmax(0, 1fr) auto; align-items: center; gap: 10px; padding: 8px 0; border-top: 2px solid var(--parch-d); }
.fxrow img, .fxrow .ph { width: 60px; height: 60px; border-radius: 12px; border: 3px solid var(--ink-dark); background: radial-gradient(circle at 50% 30%, #EAF6FF 0%, #74C2F5 55%, #2A82D0 100%); object-fit: contain; }
.fxrow input[type="text"] { width: 100%; max-width: 240px; }
.fxrow small { display: block; margin-top: 4px; font: 500 12.5px "Figtree", sans-serif; color: #4E6663; }
.fxrow small.bad { color: #B3261E; font-weight: 700; }
.fxrow small.warn { color: #8A4B00; font-weight: 700; }
.fxrow.off img { opacity: .45; }
.fxacts { display: flex; flex-wrap: wrap; gap: 6px; justify-content: flex-end; }
.fxsave { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; margin-top: 12px; }
.fxsave .note { margin: 0; }
@media (max-width: 560px) { .fxrow { grid-template-columns: 60px minmax(0, 1fr); } .fxacts { grid-column: 1 / -1; justify-content: flex-start; } }""")

# ---------- the row under the characters ----------
rep("""      <input type="file" id="libFile" accept=".3mf,.stl" hidden>""", """      <div class="faces" id="faceRow" role="group" aria-labelledby="faceLab" hidden><b id="faceLab">Expression</b><div class="facegrid" id="faceGrid"></div></div>
      <input type="file" id="libFile" accept=".3mf,.stl" hidden>""")

# ---------- small face pictures: the same studio, camera on the eyes ----------
rep("  function makeThumb(parts, view) {", "  function makeThumb(parts, view, face) {")
rep("var size = 220, r = new THREE.WebGLRenderer(", "var eyeM = [], size = face ? 112 : 220, r = new THREE.WebGLRenderer(")
rep("""      r.render(sc, cam);
      var url = r.domElement.toDataURL('image/png');""", """      if (face) {   // straight on, zoomed in on the eyes and the mouth
        var eb = new THREE.Box3();
        eyeM.forEach(function (m) { m.geometry.computeBoundingBox(); eb.union(m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld)); });
        if (eb.isEmpty()) { eb.copy(bb); eb.min.y = ctr.y; }
        var ec = eb.getCenter(new THREE.Vector3()), es = eb.getSize(new THREE.Vector3()), half = Math.max(es.x * 0.6, es.y * 0.85, 7);
        ec.y -= half * 0.2; cam.position.copy(ec).add(new THREE.Vector3(-0.2, 0.2, 1).normalize().multiplyScalar(half / Math.tan(THREE.MathUtils.degToRad(14)))); cam.lookAt(ec);
      }
      r.render(sc, cam);
      var url = face ? r.domElement.toDataURL('image/webp', 0.86) : r.domElement.toDataURL('image/png');""")
i = s.index("var matte = /^(eyes?|pupils?|iris(es)?)$/.test(c.group);"); j = s.index("grp.add(new THREE.Mesh(p.geom,", i); k = s.index("\n      });", j)
seg = s[j:k]; assert seg.rstrip().endswith("})));"), seg[-60:]
s = s[:j] + seg + "\n        if (/^(eyes?|eyewhites?|eyeballs?|whites?|sclera|iris(es)?|pupils?|eyelids?|lids?)$/.test(c.group)) eyeM.push(grp.children[grp.children.length - 1]);" + s[k:]

# ---------- picking a face ----------
rep("  function selectChar(id) {\n    var e = LIB.filter(function (x) { return x.id === id; })[0]; if (!e) return;\n", """  // ---------- expressions: the same character with another face (Admin > Characters > Expressions) ----------
  var FACE = { next: '', tok: 0, want: null };
  function libOf(id) { return LIB.filter(function (x) { return x.id === id; })[0] || null; }
  function faceDef(e, id) { return (id && e && (e.faces || []).filter(function (f) { return f.id === id; })[0]) || null; }
  function faceReady(e, id) { return !id || !!(e.faceParts && e.faceParts[id]); }
  function partsOf(e) { return (e.face && e.faceParts && e.faceParts[e.face]) || e.parts; }
  function faceName0(e) { return (e.face0 && e.face0.name) || 'Grumpy'; }
  function faceTag() { var e = libOf(libSel), f = e && faceDef(e, e.face); return f ? f.name : ''; }
  function sameGeom(a, b) {
    var x = a.attributes.position, y = b.attributes.position; if (x.count !== y.count) return false;
    for (var i = 0, A = x.array, B = y.array; i < A.length; i++) if (Math.abs(A[i] - B[i]) > 1e-4) return false;
    return true;
  }
  function nearGeom(a, b) {   // Gorilla's stored file is rounded and ordered differently: compare size, place, surface and volume instead
    var f = function (g) {
      var p = g.attributes.position, ix = g.index, n = ix ? ix.count : p.count, A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(), ar = 0, vo = 0, at = function (v, k) { v.fromBufferAttribute(p, ix ? ix.getX(k) : k); };
      for (var i = 0; i < n; i += 3) { at(A, i); at(B, i + 1); at(C, i + 2); vo += A.dot(B.clone().cross(C)) / 6; ar += B.sub(A).cross(C.sub(A)).length() / 2; }
      g.computeBoundingBox(); return g.boundingBox.min.toArray().concat(g.boundingBox.max.toArray(), ar / 50, vo / 200);
    }, x = f(a), y = f(b); return x.every(function (v, i) { return Math.abs(v - y[i]) < 0.02; });
  }
  // read an expression file: color names come from the character, and parts that didn't change reuse the shapes already on screen
  // f.own lists the parts that differ from the standard file, f.base the standard file it was made for: when that file is replaced later, every other part comes from the new one
  function faceBuild(e, buf, f) {
    var parts = BX.parse3MF(buf), base = e.parts, free = base.slice();
    if (e.id === 'kingkong') {   // his stored file has named parts (Fur, Skin...): find each part's twin by size and place
      var mid = function (g) { g.computeBoundingBox(); return g.boundingBox.getCenter(new THREE.Vector3()); };
      parts = parts.map(function (p) {
        var c = mid(p.geom), best = null, bd = 1e9;
        free.forEach(function (b) { if (triCountOf(b.geom) !== triCountOf(p.geom)) return; var d = mid(b.geom).distanceTo(c); if (d < bd) { bd = d; best = b; } });
        if (!best) throw new Error('parts');
        free.splice(free.indexOf(best), 1); var q = {}; Object.keys(best).forEach(function (k) { q[k] = best[k]; }); q.geom = p.geom; q.k = base.indexOf(best); return q;
      });
    } else { parts = applySlotNames(parts, e.slots); if (parts.length === base.length) parts.forEach(function (p, i) { p.k = i; }); }
    if (f && f.own && f.base && e.file && f.base !== e.file && parts.length === base.length) return faceMerge(base, parts, f.own);
    parts.forEach(function (p) { var b = base.filter(function (x) { return x.geom !== p.geom && x.name === p.name && triCountOf(x.geom) === triCountOf(p.geom) && (e.id === 'kingkong' ? nearGeom : sameGeom)(x.geom, p.geom); })[0]; if (b) { p.geom = b.geom; p.same = true; } else p.same = false; });
    return parts;
  }
  function faceMerge(base, parts, own) {
    var by = {}, ds = [[], [], []], mid = function (g) { g.computeBoundingBox(); return g.boundingBox.getCenter(new THREE.Vector3()).toArray(); };
    parts.forEach(function (p) { by[p.k] = p; });
    base.forEach(function (b, k) { if (own.indexOf(k) >= 0 || !by[k]) return; var x = mid(b.geom), y = mid(by[k].geom); ds.forEach(function (d, i) { d.push(x[i] - y[i]); }); });
    var sh = ds.map(function (d) { d.sort(function (a, b) { return a - b; }); return d.length ? d[d.length >> 1] : 0; });   // a slicer may save the whole character a little shifted: most parts agree on how much
    return base.map(function (b, k) { if (own.indexOf(k) < 0 || !by[k]) return b; var p = by[k]; if (sh.some(function (v) { return Math.abs(v) > 1e-4; })) { p.geom = p.geom.clone(); p.geom.translate(sh[0], sh[1], sh[2]); } return p; });
  }
  function faceLoad(e, id) {
    var f = faceDef(e, id); if (!f) return Promise.reject(new Error('gone'));
    if (faceReady(e, id)) return Promise.resolve();
    e.faceLoads = e.faceLoads || {};
    if (!e.faceLoads[id]) e.faceLoads[id] = assetText(f.asset).then(function (t) {
      var ps = faceBuild(e, b64ToBuf(t.trim()), f); if (!ps.length) throw new Error('empty');
      e.faceParts = e.faceParts || {}; e.faceParts[id] = ps;
    }).catch(function (er) { delete e.faceLoads[id]; e.faceBad = e.faceBad || {}; e.faceBad[id] = true; throw er; });
    return e.faceLoads[id];
  }
  function faceSwap(e, id) {   // change only the face: colors, name and box stay
    if ((e.face || '') === id || e.id !== libSel) return;
    var st = captureState(); st.face = id;
    e.keepCols = Object.assign(e.keepCols || {}, st.colors); st.colors = Object.assign({}, e.keepCols);   // a sleeping face has no pupils: remember their color for when the eyes open again
    e.face = id; selectChar(libSel); applyState(st);
  }
  function facePick(e, id, byHand) {
    var tok = ++FACE.tok; FACE.want = { c: e.id, f: id };
    if (!faceReady(e, id)) renderFaces();
    return faceLoad(e, id).catch(function (er) { if (id) throw er; }).then(function () {
      if (tok !== FACE.tok) return; FACE.want = null;
      if (libSel === e.id) { faceSwap(e, id); if (byHand) { if (SFX) SFX.play('tap'); if (!reduce && !RIG.hopT) { RIG.hopT = performance.now(); } } histSoon(); }
      renderFaces();
    }, function () { if (tok !== FACE.tok) return; FACE.want = null; renderFaces(); if (byHand) toast('Couldn\\u2019t load that expression. Try again.'); });
  }
  // a saved design may ask for a face that isn't downloaded yet: show the normal one, then change when it arrives
  function faceForState(st) {
    var e = libOf(st.char || libSel), want = st.face || ''; FACE.next = ''; if (!e) return null;
    if (want && !faceDef(e, want)) want = '';   // removed in Admin since
    var ready = faceReady(e, want), now = ready ? want : '';
    if (e.id === libSel) { if ((e.face || '') !== now) { e.face = now; selectChar(libSel); } } else FACE.next = now;
    var w = FACE.want; if (w && !(w.c === e.id && (e.face || '') === now && ready)) { FACE.tok++; FACE.want = null; }   // another design opened: forget the face that was still loading
    return ready || SHELF.quiet ? null : function () { facePick(e, want); };
  }
  function renderFaces() {
    var row = document.getElementById('faceRow'), g = document.getElementById('faceGrid'), e = libOf(libSel);
    var list = e ? (e.faces || []).filter(function (f) { return !f.off || f.id === e.face; }) : [];
    row.hidden = !list.length; if (!list.length) { g.textContent = ''; return; }
    if (!(e.face0 && e.face0.thumb) && !e.thumb0) e.thumb0 = makeThumb(e.parts, null, true) || e.thumb;
    var was = g.contains(document.activeElement) ? document.activeElement.dataset.face : null, x = g.scrollLeft; g.textContent = '';
    [{ id: '', name: faceName0(e), thumb: (e.face0 && e.face0.thumb) || e.thumb0 }].concat(list).forEach(function (f) {
      var b = el('button', 'facebtn'); b.type = 'button'; b.dataset.face = f.id; b.title = f.name;
      var wait = FACE.want && FACE.want.c === e.id, on = wait ? FACE.want.f === f.id : (e.face || '') === f.id;
      b.setAttribute('aria-pressed', String(on)); if (wait && on && !faceReady(e, f.id)) { b.classList.add('busy'); b.setAttribute('aria-busy', 'true'); }
      if (f.thumb) { var im = el('img'); im.src = f.thumb; im.alt = ''; b.appendChild(im); } else b.appendChild(el('span', 'ph', f.name.charAt(0)));
      b.appendChild(el('span', '', f.name));
      b.addEventListener('click', function () { if ((e.face || '') === f.id && !FACE.want) return; facePick(e, f.id, true); });
      b.addEventListener('pointerenter', function (ev) { if (ev.pointerType === 'mouse') faceLoad(e, f.id).catch(function () {}); });   // start early, so the tap feels instant
      g.appendChild(b); if (was === f.id) b.focus({ preventScroll: true });
    });
    g.style.setProperty('--fc', list.length + 1 <= 4 ? 4 : list.length + 1 <= 6 ? 3 : 4); g.scrollLeft = x;
    var cur = g.querySelector('[aria-pressed="true"]'); if (cur && g.scrollWidth > g.clientWidth + 4) { var l = cur.offsetLeft - g.offsetLeft; if (l < g.scrollLeft || l + cur.offsetWidth > g.scrollLeft + g.clientWidth) g.scrollLeft = Math.max(0, l - 30); }
  }
  function selectChar(id) {
    var e = LIB.filter(function (x) { return x.id === id; })[0]; if (!e) return;
    if (id !== libSel) { e.keepCols = null; e.face = FACE.next && faceDef(e, FACE.next) && faceReady(e, FACE.next) ? FACE.next : ''; if (FACE.want && FACE.want.c !== id) { FACE.tok++; FACE.want = null; } }   // a new character starts with its normal face
    FACE.next = '';
""")
rep("    var place = fitChar(e.parts);\n    var objs", "    var place = fitChar(partsOf(e));\n    var objs")
rep("    renderColors(); syncDownload();\n    libNote.textContent = shownName(e)", "    renderColors(); syncDownload(); renderFaces();\n    libNote.textContent = shownName(e)")

# ---------- saved designs, share links, undo, community ----------
rep("      v: 1, char: libSel, colors: colors,", "      v: 1, char: libSel, face: (libOf(libSel) || {}).face || '', colors: colors,")
rep("  function applyState(st) {\n    if (!st) return;\n", "  function applyState(st) {\n    if (!st) return;\n    var later = applyState.inner ? null : faceForState(st);\n")
rep("    renderColors(); syncToggles(); updateHints();\n  }\n  function snapshot()", "    renderColors(); syncToggles(); updateHints();\n    if (later) later();\n  }\n  function snapshot()")
rep("      baking = true; SHELF.quiet = true; SHELF.dirty = true;\n      try { applyState(st); }", """      var fe = libOf(st.char);
      if (st.face && faceDef(fe, st.face) && !faceReady(fe, st.face) && !(fe.faceBad || {})[st.face]) { faceLoad(fe, st.face).catch(function () {}); it.wait = performance.now() + 700; return; }   // its expression is still downloading
      baking = true; SHELF.quiet = true; SHELF.dirty = true;
      try { applyState(st); }""")

# ---------- downloads ----------
rep("+ (S.name.trim() ? '-' + safe(S.name) : '');\n    if (which !== 'all') base +=", "+ (S.name.trim() ? '-' + safe(S.name) : '') + (faceTag() && which !== 'box' && which !== 'display' && which !== 'tray' && which !== 'storage' ? '-' + safe(faceTag()) : '');\n    if (which !== 'all') base +=")
rep("var ev = { t: Date.now(), char: S.title, which: which,", "var ev = { t: Date.now(), char: S.title, face: faceTag(), which: which,")
rep("set({ uid: UID, t: ev.t, char: S.title || '', charId:", "set({ uid: UID, t: ev.t, char: (S.title || '') + (ev.face ? ' (' + ev.face + ')' : ''), charId:")

# ---------- loading ----------
rep("theme: data.theme || 'Animals', colorable: data.colorable && data.colorable.length ? data.colorable : undefined, parts: parts,", "theme: data.theme || 'Animals', faces: data.faces || [], face0: data.face0 || null, file: data.asset, slots: data.slots, colorable: data.colorable && data.colorable.length ? data.colorable : undefined, parts: parts,")
rep("FCACHE.keep(docs.map(function (d) { return d.data().asset; }).concat(KONG.asset ? [KONG.asset] : []));", "FCACHE.keep(docs.reduce(function (a, d) { return a.concat(d.data().asset, (d.data().faces || []).map(function (f) { return f.asset; })); }, []).concat(KONG.asset ? [KONG.asset] : [], KONG.faces || []));")
rep("    if (o.asset) KONG.asset = o.asset;\n    if (Array.isArray(o.colorable)", "    if (o.asset) KONG.asset = o.asset;\n    if (Array.isArray(o.faces)) { k.file = o.asset || KONG.asset; k.faces = o.faces; k.face0 = o.face0 || null; if (libSel === 'kingkong') renderFaces(); }\n    if (Array.isArray(o.colorable)")
rep("o = d.exists ? d.data() : {}; if (o.asset) KONG.asset = o.asset;", "o = d.exists ? d.data() : {}; if (o.asset) KONG.asset = o.asset; KONG.faces = (o.faces || []).map(function (f) { return f.asset; });")
rep("if (KONG.asset) doc.asset = KONG.asset;   // keep the link to his file", "if (KONG.asset) doc.asset = KONG.asset;   // keep the link to his file\n            if ((kk.faces || []).length) { doc.faces = kk.faces; if (kk.face0) doc.face0 = kk.face0; }")

# ---------- Admin: Expressions panel ----------
rep("  function adminList(host) {\n", """  // host: the panel; cx: { ref (database document), entry (library entry or null), name, nick, base() -> Promise of an entry-like { id, parts, slots }, faces, face0, saved(faces, face0) }
  function facesPanel(host, cx) {
    host.textContent = '';
    host.appendChild(el('b', '', 'Expressions for ' + (cx.nick || cx.name)));
    host.appendChild(el('p', 'note', 'The same character with another face. Members pick one under the characters, and their colors stay. Color names come from the standard file, so there\\u2019s nothing else to set.'));
    var wait = el('p', 'note', 'Loading the standard file\\u2026'); host.appendChild(wait);
    cx.base().then(function (base) {
      wait.remove();
      var rows = (cx.faces || []).map(function (f) { return Object.assign({}, f); }), dirty = false, busy = false;
      var zero = { name: (cx.face0 && cx.face0.name) || 'Grumpy', thumb: makeThumb(base.parts, null, true) || '' };
      var list = el('div', 'fxlist'), fid = 'fxFile' + (++formSeq), fi = el('input'), dz = el('label', 'dropzone');
      fi.type = 'file'; fi.accept = '.3mf'; fi.multiple = true; fi.id = fid; dz.htmlFor = fid;
      dz.appendChild(el('b', '', 'Drop the expression 3MF files here')); dz.appendChild(el('span', '', 'or click to choose. You can add several at once.'));
      var bar = el('div', 'fxsave'), sv = el('button', 'go', 'Save expressions'), msg = el('p', 'note'); sv.type = 'button'; msg.setAttribute('role', 'status'); bar.appendChild(sv); bar.appendChild(msg);
      host.appendChild(list); host.appendChild(fi); host.appendChild(dz); host.appendChild(bar);
      function touch() { dirty = true; paintBar(); }
      function paintBar() { sv.disabled = busy || !dirty || rows.some(function (r) { return r.bad; }); msg.textContent = busy ? msg.textContent : rows.some(function (r) { return r.bad; }) ? 'Remove the files marked in red first.' : dirty ? 'Not saved yet.' : ''; }
      function rowOf(r, i) {
        var w = el('div', 'fxrow' + (r.off ? ' off' : ''));
        if (r.thumb) { var im = el('img'); im.src = r.thumb; im.alt = ''; w.appendChild(im); } else w.appendChild(el('span', 'ph'));
        var mid = el('div'), inp = el('input'); inp.type = 'text'; inp.maxLength = 16; inp.value = r.name; inp.setAttribute('aria-label', i < 0 ? 'Name of the standard face' : 'Name of this expression');
        inp.addEventListener('input', function () { r.name = inp.value; touch(); }); mid.appendChild(inp);
        mid.appendChild(el('small', r.bad ? 'bad' : r.warn ? 'warn' : '', i < 0 ? 'The standard file. Always first, and what everyone sees at the start.' : r.bad || r.warn || (r.buf ? 'New. Checked: fits like the standard one.' : r.off ? 'Hidden. Designs saved with it still work.' : 'Live')));
        w.appendChild(mid); var old = i >= 0 && !r.buf && r.base && base.file && r.base !== base.file && r.seen !== base.file;
        if (old) { var sm = mid.querySelector('small'); sm.className = 'warn'; sm.textContent = r.own ? 'The standard file was replaced. Only the eyes come from this file now, the rest is new. Check it in the preview: if the eyes don\\u2019t fit, add a new file.' : 'The standard file was replaced, and this one still shows the old body. Add a new file.'; }
        var ac = el('div', 'fxacts'); w.appendChild(ac); if (i < 0) return w;
        function b(t, fn, lab) { var x = el('button', 'galdel', t); x.type = 'button'; if (lab) x.setAttribute('aria-label', lab); x.addEventListener('click', fn); ac.appendChild(x); return x; }
        function mv(d) { var t = rows[i]; rows[i] = rows[i + d]; rows[i + d] = t; touch(); paint(); }
        b('\\u25b2', function () { mv(-1); }, 'Move ' + r.name + ' up').disabled = i === 0; b('\\u25bc', function () { mv(1); }, 'Move ' + r.name + ' down').disabled = i === rows.length - 1;
        if (old && r.own) b('Looks good', function () { r.seen = base.file; touch(); paint(); });
        if (!r.buf) b(r.off ? 'Show' : 'Hide', function () { r.off = !r.off; touch(); paint(); });
        var dl = b(r.buf ? 'Remove' : 'Delete', function () { if (!r.buf && dl.dataset.sure !== '1') { dl.dataset.sure = '1'; dl.textContent = 'Sure?'; return; } rows.splice(i, 1); touch(); paint(); }); dl.classList.add('danger');
        return w;
      }
      function paint() { list.textContent = ''; list.appendChild(rowOf(zero, -1)); rows.forEach(function (r, i) { list.appendChild(rowOf(r, i)); }); paintBar(); }
      function guess(fn) {
        var t = fn.replace(/\\.3mf$/i, '').replace(/\\(\\d+\\)/g, '').replace(/boxedables?|character/ig, '').replace(/_+/g, ' ');
        [cx.name, cx.nick].forEach(function (n) { if (n) t = t.replace(new RegExp(n.replace(/[^a-z0-9 ]/ig, '.'), 'ig'), ''); });
        t = t.replace(/^[\\s\\-\\u2013]+|[\\s\\-\\u2013]+$/g, '').replace(/\\s+/g, ' '); return (t.charAt(0).toUpperCase() + t.slice(1)).slice(0, 16) || 'New face';
      }
      function check(r) {   // the face has to sit in the box and on the switch exactly like the standard one
        var ps; try { ps = faceBuild(base, r.buf); } catch (e) { ps = []; if (e && e.message === 'parts') { r.bad = 'The parts don\\u2019t match the standard file, so the colors can\\u2019t be matched.'; return; } }
        if (!ps.length) { r.bad = 'Couldn\\u2019t read that file. Use a 3MF saved from Bambu Studio or OrcaSlicer.'; return; }
        r.parts = ps; r.base = base.file || ''; r.own = ps.every(function (p) { return p.k >= 0; }) ? ps.filter(function (p) { return !p.same; }).map(function (p) { return p.k; }) : null; r.thumb = makeThumb(ps, null, true) || '';
        var A = fileFacts(base.parts, fitChar(base.parts)), B = fileFacts(ps, fitChar(ps)), so = socketProbe(ps), sb = socketProbe(base.parts);
        if (Math.ceil(r.buf.byteLength / 3) * 4 > 20 * 1048576) r.bad = mb(r.buf.byteLength) + ' is over the upload limit.';
        else if (ps.length === base.parts.length && ps.every(function (p) { return p.same; })) r.bad = 'This is the standard face again. Nothing changed in it.';
        else if (sb && sb.share >= 0.6 && !(so && so.share >= 0.6)) r.bad = 'No socket hole under the body, so the switch won\\u2019t fit.';
        else if (Math.max(Math.abs(A.w - B.w), Math.abs(A.d - B.d), Math.abs(A.h - B.h)) > 6) r.bad = 'A very different size (' + B.w.toFixed(0) + ' \\u00d7 ' + B.d.toFixed(0) + ' \\u00d7 ' + B.h.toFixed(0) + ' mm). Is it the right character?';
        else if (B.over > A.over + 0.4) r.warn = 'Sticks out past the box by about ' + B.over.toFixed(1) + ' mm.';
        else {
          var have = {}, extra = {}; base.parts.forEach(function (p) { have[BX.classify(p.name).group + (isGenericName(p.name) ? p.slot : '')] = 1; });
          ps.forEach(function (p) { var k = BX.classify(p.name).group + (isGenericName(p.name) ? p.slot : ''); if (!have[k]) extra[k] = p.slot; });
          if (Object.keys(extra).length) r.warn = 'Uses a filament the standard file doesn\\u2019t have (' + Object.keys(extra).map(function (k) { return extra[k]; }).join(', ') + '). It keeps the color from the file.';
          else if (ps.length !== base.parts.length) r.warn = ps.length + ' parts instead of ' + base.parts.length + '. Look at it in the preview after saving.';
        }
      }
      function add(files) {
        [].slice.call(files || []).reduce(function (q, f) {
          return q.then(function () {
            if (!/\\.3mf$/i.test(f.name)) { toast(f.name + ' isn\\u2019t a 3MF file.'); return; }
            if (rows.length >= 12) { toast('Up to 12 expressions per character.'); return; }
            msg.textContent = 'Checking ' + f.name + '\\u2026';
            return f.arrayBuffer().then(function (buf) { return new Promise(function (res) { setTimeout(function () { var r = { id: newId(), name: guess(f.name), buf: buf }; check(r); rows.push(r); touch(); paint(); res(); }, 20); }); });
          });
        }, Promise.resolve()).catch(function () { toast('Couldn\\u2019t read that file.'); });
      }
      fi.addEventListener('change', function () { add(fi.files); fi.value = ''; });
      ['dragenter', 'dragover'].forEach(function (t) { dz.addEventListener(t, function (e) { e.preventDefault(); dz.classList.add('over'); }); });
      ['dragleave', 'dragend'].forEach(function (t) { dz.addEventListener(t, function () { dz.classList.remove('over'); }); });
      dz.addEventListener('drop', function (e) { e.preventDefault(); dz.classList.remove('over'); add(e.dataTransfer && e.dataTransfer.files); });
      sv.addEventListener('click', function () {
        var names = [zero].concat(rows).map(function (r) { return r.name.trim().toLowerCase(); });
        if (names.some(function (n) { return !n; })) { toast('Give every expression a name.'); return; }
        if (names.some(function (n, i) { return names.indexOf(n) !== i; })) { toast('Two expressions have the same name.'); return; }
        busy = true; paintBar(); var fresh = rows.filter(function (r) { return r.buf && !r.asset; }), n = 0;
        fresh.reduce(function (q, r) { return q.then(function () { msg.textContent = 'Uploading ' + (++n) + ' of ' + fresh.length + '\\u2026'; return uploadAsset(r.buf).then(function (up) { r.asset = up.id; }); }); }, Promise.resolve()).then(function () {
          msg.textContent = 'Saving\\u2026';
          var faces = rows.map(function (r) { return { id: r.id, name: r.name.trim(), asset: r.asset, thumb: r.thumb || '', off: !!r.off, own: r.own || null, base: r.base || '', seen: r.seen || '' }; }), face0 = { name: zero.name.trim(), thumb: zero.thumb };
          return cx.ref.update({ faces: faces, face0: face0 }).then(function () {
            var e = cx.entry(); cx.faces = faces; cx.face0 = face0;
            if (e) { e.faceParts = e.faceParts || {}; rows.forEach(function (r) { if (r.parts) e.faceParts[r.id] = r.parts; }); e.faces = faces; e.face0 = face0; if (e.face && !faceDef(e, e.face)) { if (libSel === e.id) faceSwap(e, ''); else e.face = ''; } renderFaces(); }
            rows.forEach(function (r) { delete r.buf; delete r.parts; }); busy = false; dirty = false; paint(); goFlash(sv); msg.textContent = 'Saved.' + (e ? ' Members can pick them now.' : ' They show up when the character is published.'); cx.saved(faces, face0);
          });
        }).catch(function (e) { busy = false; paintBar(); msg.textContent = e && e.message === 'no-assets' ? 'Uploading files needs editor access to this page.' : 'That didn\\u2019t work. Try again.'; });
      });
      paint();
    }).catch(function () { wait.className = 'planwarn'; wait.textContent = 'Couldn\\u2019t load the standard file. Reload the page and try again.'; });
  }
  function adminList(host) {
""")
rep("        if ((data.history || []).length) chChip(chips, (data.history", "        var fxN = (data.faces || []).filter(function (f) { return !f.off; }).length, fxChip = el('span', 'chchip', fxN + (fxN === 1 ? ' expression' : ' expressions')); fxChip.hidden = !fxN; chips.appendChild(fxChip);\n        if ((data.history || []).length) chChip(chips, (data.history")
rep("var ed = btn('Edit'), rp = btn('Replace file'),", "var ed = btn('Edit'), fx = btn('Expressions'), rp = btn('Replace file'),")
rep("          if (which === 'history') {\n", """          if (which === 'faces') {
            facesPanel(panel, { ref: DBX.collection('characters').doc(d.id), name: data.name, nick: data.nick, faces: data.faces, face0: data.face0,
              entry: function () { return libOf('c-' + d.id); },
              base: function () { var e = libOf('c-' + d.id); return e ? Promise.resolve(e) : fetchAsset(data.asset).then(function (buf) { var ps = applySlotNames(BX.parse3MF(buf), data.slots); if (!ps.length) throw new Error('empty'); return { id: 'c-' + d.id, parts: ps, slots: data.slots, file: data.asset }; }); },
              saved: function (f, f0) { data.faces = f; data.face0 = f0; fxN = f.filter(function (x) { return !x.off; }).length; fxChip.textContent = fxN + (fxN === 1 ? ' expression' : ' expressions'); fxChip.hidden = !fxN; } });
            return;
          }
          if (which === 'history') {
""")
rep("        ed.addEventListener('click', function () { open('edit'); });", "        ed.addEventListener('click', function () { open('edit'); });\n        fx.addEventListener('click', function () { open('faces'); });")
rep("        kb.addEventListener('click', function () {\n          kp.hidden = !kp.hidden; if (kp.hidden) return; kp.textContent = '';", """        var kf = el('button', 'galdel', 'Expressions'); kf.type = 'button'; ka.appendChild(kf);
        kf.addEventListener('click', function () {
          if (!kp.hidden && kp.dataset.which === 'faces') { kp.hidden = true; return; } kp.hidden = false; kp.dataset.which = 'faces';
          facesPanel(kp, { ref: DBX.collection('characters').doc('_kingkong'), name: 'Gorilla', nick: kk.nick, faces: kk.faces, face0: kk.face0, entry: function () { return kk; }, base: function () { kk.file = KONG.asset; return Promise.resolve(kk); }, saved: function () {} });
        });
        kb.addEventListener('click', function () {
          if (!kp.hidden && kp.dataset.which === 'edit') { kp.hidden = true; return; } kp.hidden = false; kp.dataset.which = 'edit'; kp.textContent = '';""")
rep("              var upd = Object.assign(out, extra || {}, { updated: Date.now() });", "              var upd = Object.assign(out, extra || {}, { updated: Date.now() }), fxOn = (data.faces || []).length;\n              if (fxOn) try { upd.face0 = { name: (data.face0 && data.face0.name) || 'Grumpy', thumb: makeThumb(applySlotNames(BX.parse3MF(buf), upd.slots || data.slots), null, true) || '' }; } catch (e) {}   // the normal face's small picture")
rep("'Replaced. Saved and shared designs keep working with the new file.'", "'Replaced. Saved and shared designs keep working with the new file.' + (fxOn ? ' Open Expressions to check the faces with it.' : '')")
open(p, 'w', encoding='utf-8').write(s)
