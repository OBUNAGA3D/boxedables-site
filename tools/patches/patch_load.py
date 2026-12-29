"""Loading screen covers the whole library: saved tile pictures, real progress, files load quietly behind (owner, Dec 29, 2026)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)
# --- the bar follows real progress
rep("transform: translateX(-100%); animation: splLoad 14s cubic-bezier(.08,.72,.25,1) forwards; }", "transform: translateX(-100%); animation: splLoad 5s cubic-bezier(.1,.7,.3,1) forwards; }\n.splbar i.live { animation: none; transition: transform .45s ease-out; }")
rep("100% { transform: translateX(-6%); } }", "100% { transform: translateX(-88%); } }")
rep("<small>Getting your box ready…</small>", '<small id="splTxt">Getting your box ready…</small>')
rep("#splash.out .splbar i { animation: none; transform: none; }", "#splash.out .splbar i { animation: none; transform: none !important; }")
rep(".libtile.pending { position: relative; cursor: progress; }", ".libtile.pending { position: relative; }\n.libtile.pending.busy { cursor: progress; }")
rep(".libtile.pending img { opacity: .6; }", ".libtile.pending.busy img { opacity: .6; }")
rep('.libtile.pending::before { content', '.libtile.pending.busy::before { content')
rep("""  function hideSplash() {
""", """  // loading screen: the bar shows what has really arrived. It waits for the first character and for the whole library's names and pictures
  var SPL = { v: 12, kong: false, list: false, t: 0 };
  function splSet(v, text) {
    var sp = document.getElementById('splash'); if (!sp || sp.dataset.gone) return;
    var i = sp.querySelector('.splbar i'), tx = document.getElementById('splTxt'); if (v > SPL.v) SPL.v = Math.min(100, v);
    i.classList.add('live'); i.style.transform = 'translateX(' + (SPL.v - 100) + '%)'; if (text && tx && tx.textContent !== text) tx.textContent = text;
  }
  function splCheck(force) {   // a slow library list never holds the page up for more than 5 seconds after the first character
    if (SPL.kong && !SPL.wait) SPL.wait = setTimeout(function () { splCheck(true); }, 5000);
    if (SPL.kong && (SPL.list || force)) { splSet(100, 'Ready!'); setTimeout(hideSplash, 220); }
  }
  function splGuard(ms) {   // never leave it up for good (it stays behind the sign-in card, so the library is ready right after signing in)
    clearTimeout(SPL.t); SPL.t = setTimeout(function () { var g = document.querySelector('.bxg'); if (g && !g.hidden) splGuard(3000); else hideSplash(); }, ms);
  }
  function hideSplash() {
""")
rep("  setTimeout(hideSplash, 20000);   // never leave the splash up\n", "  splGuard(20000);\n")
rep("claude.use('db').then(function (d) { DBX = d; kongLoad();", "claude.use('db').then(function (d) { DBX = d; if (d) { splGuard(45000); splSet(20, 'Waking up the characters\\u2026'); pubGet(); } kongLoad();")
# --- file progress
rep("""  function assetText(id) {
    return FCACHE.get(id).then(function (hit) {
      if (typeof hit === 'string' && hit.length > 100) return hit;
""", """  function assetText(id, onPart) {   // onPart(0..1): how much of the file has arrived
    return FCACHE.get(id).then(function (hit) {
      if (typeof hit === 'string' && hit.length > 100) return hit;
      if (onPart) (window.BX_PARTS = window.BX_PARTS || {})[id] = onPart;   // the real site's bridge calls this for each piece of the file
""")
# --- pictures saved with the characters
rep("  function pendingDone(id) {", """  // tile pictures are saved with each character, so a first visit shows the whole library right away. An admin's browser saves missing or outdated ones by itself
  function picSig(asset, slots) {
    var k = Object.keys(slots || {}).sort().map(function (n) { var x = slots[n] || {}; return [n, x.name || '', x.lock ? 1 : 0, String(x.color || '').toUpperCase()].join(','); }).join(';');
    return THUMB_V + '|' + fileSig(asset, k);
  }
  var PICS = {}, picT = 0;   // library id -> { ref: document id, sig: what the picture should be, saved: what the database has }
  function picGot(d, asset, slots) { return d && d.pic && d.picSig === picSig(asset, slots) ? d.pic : null; }
  function picNote(id, ref, d, asset, slots) { PICS[id] = { ref: ref, sig: picSig(asset, slots), saved: (d && d.pic && d.picSig) || '' }; clearTimeout(picT); picT = setTimeout(picSweep, 1500); }
  function picSmall(url) {
    return new Promise(function (res) {
      var im = new Image(); im.onerror = function () { res(''); };
      im.onload = function () { try { var c = document.createElement('canvas'); c.width = c.height = 220; c.getContext('2d').drawImage(im, 0, 0, 220, 220); var u = c.toDataURL('image/webp', 0.9); res(u.length < 150000 ? u : ''); } catch (e) { res(''); } };
      im.src = url;
    });
  }
  function picSweep() {
    if (!IS_ADMIN || !DBX) return Promise.resolve();
    return Object.keys(PICS).reduce(function (q, id) {
      var x = PICS[id], e = LIB.filter(function (l) { return l.id === id; })[0]; if (!e || !e.thumb || x.saved === x.sig || x.busy) return q;
      x.busy = true;
      return q.then(function () { return picSmall(e.thumb); }).then(function (u) {
        if (!u) return; return DBX.collection('characters').doc(x.ref).update({ pic: u, picSig: x.sig }).then(function () { x.saved = x.sig; if (id === 'kingkong') { KONG.pic = u; KONG.picSig = x.sig; } });
      }).catch(function () {}).then(function () { x.busy = false; });
    }, Promise.resolve());
  }
  function pendingDone(id) {""")
rep("document.body.classList.toggle('is-admin', IS_ADMIN); if (IS_ADMIN) {", "document.body.classList.toggle('is-admin', IS_ADMIN); if (IS_ADMIN) { setTimeout(picSweep, 3000);")
rep("thumb: seen || makeThumb(parts), note: data.note", "thumb: seen || picGot(data, data.asset, data.slots) || makeThumb(parts), note: data.note")
rep("    var wanted = pendingPick === 'c-' + id; pendingDone('c-' + id);\n", "    if (data.asset) picNote('c-' + id, id, data, data.asset, data.slots);\n    var wanted = pendingPick === 'c-' + id; pendingDone('c-' + id);\n")
# --- Gorilla
rep("thumb: (KONG.asset && seenThumb('kingkong', fileSig(KONG.asset, null))) || makeThumb(kong)", "thumb: (KONG.asset && (seenThumb('kingkong', fileSig(KONG.asset, null)) || picGot(KONG, KONG.asset, null))) || makeThumb(kong)")
rep("KONG.faces = (o.faces || []).map(function (f) { return f.asset; });\n      if (o.asset) return assetText(o.asset);",
    "KONG.faces = (o.faces || []).map(function (f) { return f.asset; }); KONG.pic = o.pic; KONG.picSig = o.picSig;\n      var who = 'Unboxing ' + (String(o.nick || '').trim() || 'Gorilla') + '\\u2026'; splSet(30, who);\n      if (o.asset) return assetText(o.asset, function (f) { splSet(30 + 55 * f, who); });")
rep("      kongBuild(JSON.parse(txt)); builtInSet(o); KONG.state = 'ready';\n", "      splSet(88); kongBuild(JSON.parse(txt)); builtInSet(o); KONG.state = 'ready'; if (KONG.asset) picNote('kingkong', '_kingkong', o, KONG.asset, null);\n")
rep("if (KONG.asset) doc.asset = KONG.asset;   // keep the link to his file", "if (KONG.asset) doc.asset = KONG.asset;   // keep the link to his file\n            if (KONG.pic) { doc.pic = KONG.pic; doc.picSig = KONG.picSig; }")
rep("selectChar('kingkong'); setTimeout(hideSplash, 200);", "selectChar('kingkong'); SPL.kong = true; splSet(94); setTimeout(splCheck, 60);")
# --- the list: asked for at once, used when the first character is in
rep("  function loadPublished() {\n", "  var pubP = null;\n  function pubGet() { if (!pubP) { pubP = DBX.collection('characters').where('published', '==', true).get(); pubP.catch(function () {}); } return pubP; }\n  function loadPublished() {\n")
rep("    DBX.collection('characters').where('published', '==', true).get().then(function (snap) {\n      var docs", "    pubGet().then(function (snap) {\n      var docs")
rep("theme: data.theme || 'Animals', thumb: old.thumb || null, asset: old.asset || '', tv: old.tv, badge", "theme: data.theme || 'Animals', thumb: picGot(data, data.asset, data.slots) || old.thumb || null, asset: picGot(data, data.asset, data.slots) ? fileSig(data.asset, data.slots) : old.asset || '', tv: picGot(data, data.asset, data.slots) ? THUMB_V : old.tv, badge")
rep("      renderLib();\n      if (!docs.length) libCacheSave();\n", "      renderLib(); SPL.list = true; splCheck();\n      libCacheSave();\n")
rep("      LOADQ.kick = next; next();\n    }).catch(function () {});", "      LOADQ.kick = next; setTimeout(next, 900);   // after the loading screen has faded, so it stays smooth\n    }).catch(function () { SPL.list = true; splCheck(); });")
# --- tiles that are still downloading look finished; only the one that was tapped shows a spinner
rep("pb.className = 'libtile pending';", "var pbusy = e.id === pendingPick || !e.thumb; pb.className = 'libtile pending' + (pbusy ? ' busy' : '');")
rep("pb.title = shownName(e) + ' (loading)'; pb.setAttribute('aria-label', shownName(e) + ', loading');", "pb.title = e.nick ? e.nick + ' the ' + e.name : e.name; pb.setAttribute('aria-label', shownName(e) + (pbusy ? ', loading' : ''));")
rep("pth.textContent = 'Loading…'; pb.appendChild(pth);", "pth.textContent = e.id === pendingPick ? 'Opening…' : pbusy ? 'Loading…' : e.nick ? e.name : e.theme; pb.appendChild(pth);\n      if (e.badge) { var pbd = document.createElement('i'); pbd.className = 'libbadge ' + e.badge; pbd.textContent = e.badge === 'new' ? 'NEW' : '★'; pb.appendChild(pbd); }")
# a tapped character downloads right away and the others wait for it; otherwise one at a time, so a tap never shares the connection with many files
rep("        while (busy < 2 && queue.length) {\n          var k = pendingPick ? queue.findIndex(function (d) { return 'c-' + d.id === pendingPick; }) : -1;\n",
    "        while (queue.length) {\n          var k = pendingPick ? queue.findIndex(function (d) { return 'c-' + d.id === pendingPick; }) : -1;\n          if (k < 0 && (busy > 0 || pendingPick)) break;\n")
open(p, 'w', encoding='utf-8').write(s)
