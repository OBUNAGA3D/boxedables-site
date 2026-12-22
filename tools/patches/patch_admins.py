"""Admin > Admins: the owner gives and removes admin access (real site only, needs window.BX_ADMINS) (Dec 22, 2026)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep("""    ['settings', 'Settings', 'puzzle', adminSettings, 'Setup']
  ];
""", """    ['settings', 'Settings', 'puzzle', adminSettings, 'Setup']
  ];
  if (window.BX_ADMINS) ADM_SECS.splice(5, 0, ['admins', 'Admins', 'crown', adminAdmins, 'People']);   // only on the real site, which has its own admin list
""")
rep("  function memBadges(host, r) {\n", """  // ---------- Admin > Admins: who has admin access. Only the owner can change it (the database rules check that too). ----------
  var ADMS = { role: '', map: {}, wait: null };
  function admsLoad() {
    if (!window.BX_ADMINS) return Promise.resolve([]);
    return Promise.all([window.BX_ADMINS.role(), window.BX_ADMINS.list()]).then(function (r) {
      ADMS.role = r[0]; ADMS.map = {}; r[1].forEach(function (a) { ADMS.map[a.uid] = a.owner === true ? 'owner' : 'admin'; }); return r[1];
    });
  }
  function adminAdmins(body) {
    body.appendChild(el('p', 'note', 'Loading…'));
    Promise.all([admsLoad(), memLoad().catch(function () { return []; })]).then(function (r) {
      if (!body.isConnected) return;
      body.textContent = '';
      var list = r[0], rows = r[1] || [], by = {}, boss = ADMS.role === 'owner'; rows.forEach(function (x) { by[x.uid] = x; });
      function again() { if (body.isConnected) admShow('admins'); }
      function who(a) {
        var m = by[a.uid] || {}, d = el('div', 'admrow'), im = el('img'); im.alt = ''; im.src = m.avatar || DEFAULT_AV; d.appendChild(im);
        var t = el('div', 'admrowt'); t.appendChild(el('b', '', m.name || a.name || 'Member')); t.appendChild(el('small', '', m.email || a.email || 'User ID ' + a.uid)); d.appendChild(t);
        return d;
      }
      // everyone with access
      body.appendChild(el('b', 'admsub', 'People with admin access (' + list.length + ')'));
      list.sort(function (x, y) { return (y.owner === true) - (x.owner === true) || (x.t || 0) - (y.t || 0); }).forEach(function (a) {
        var d = who(a), own = a.owner === true;
        d.appendChild(el('span', 'mtag ' + (own ? 'own' : 'adm'), own ? 'Owner' : 'Admin')); if (a.uid === UID) d.appendChild(el('span', 'mtag', 'You'));
        if (boss && !own && a.uid !== UID) {
          var x = el('button', 'galdel danger', 'Remove'); x.type = 'button';
          x.addEventListener('click', function () {
            if (x.dataset.sure !== '1') { x.dataset.sure = '1'; x.textContent = 'Sure? Remove access'; return; }
            x.disabled = true; window.BX_ADMINS.remove(a.uid).then(function () { toast('Admin access removed.'); again(); }, function () { x.disabled = false; toast('Couldn’t remove it. Check the new database rules are published.'); });
          });
          d.appendChild(x);
        }
        body.appendChild(d);
      });
      // give access
      body.appendChild(el('b', 'admsub', 'Give admin access'));
      if (!boss) {
        var hasOwner = list.some(function (a) { return a.owner === true; });
        body.appendChild(el('p', 'note', hasOwner ? 'Only the owner can add or remove admins.' : 'No owner is set yet. In Firebase, open Firestore, then Data, then admins, then your own user ID, and add a field named owner, type boolean, value true. Then reload this page.'));
        if (!hasOwner) { var cr = el('div', 'mdline'); cr.appendChild(el('span', '', 'Your user ID')); cr.appendChild(el('code', '', UID)); var cb = el('button', 'galdel', 'Copy'); cb.type = 'button'; cb.addEventListener('click', function () { admCopy(cb, UID, 'Copy'); }); cr.appendChild(cb); body.appendChild(cr); }
        return;
      }
      body.appendChild(el('p', 'note', 'They need to sign in to the site once first. Then type their email or name here.'));
      var q = el('input', 'inboxq admfind'), out = el('div', 'admfound'); q.type = 'search'; q.placeholder = 'Email or name'; q.setAttribute('aria-label', 'Find a member by email or name'); q.autocomplete = 'off';
      body.appendChild(q); body.appendChild(out);
      q.addEventListener('input', function () {
        out.textContent = ''; var t = q.value.trim().toLowerCase(); if (t.length < 2) return;
        var hit = rows.filter(function (x) { return !ADMS.map[x.uid] && ((x.email || '').toLowerCase().indexOf(t) >= 0 || (x.name || '').toLowerCase().indexOf(t) >= 0); }).slice(0, 6);
        if (!hit.length) { out.appendChild(el('p', 'note', 'No member found. Ask them to open the site and sign in once, then reload this page.')); return; }
        hit.forEach(function (m) {
          var d = who(m), g = el('button', 'galdel give', 'Make admin'); g.type = 'button';
          g.addEventListener('click', function () {
            if (g.dataset.sure !== '1') { g.dataset.sure = '1'; g.textContent = 'Sure? Give full access'; return; }
            g.disabled = true; window.BX_ADMINS.add(m.uid, m.name, m.email).then(function () { toast((m.name || 'They') + ' is an admin now. They need to reload the page.'); again(); }, function () { g.disabled = false; toast('Couldn’t add them. Check the new database rules are published.'); });
          });
          d.appendChild(g); out.appendChild(d);
        });
      });
      body.appendChild(el('b', 'admsub', 'What an admin can do'));
      body.appendChild(el('p', 'note', 'Everything in Admin: see members and their emails, make and delete codes, change passes, upload and delete characters, moderate chat, and change settings. Only the owner can add or remove admins.'));
    }).catch(function () { if (body.isConnected) { body.textContent = ''; body.appendChild(el('p', 'note', 'Couldn’t load the admin list right now.')); } });
  }
  function memBadges(host, r) {
""")
rep("    var now = Date.now(), b = memBlocked(r);\n", "    var now = Date.now(), b = memBlocked(r);\n    if (ADMS.map[r.uid]) host.appendChild(el('span', 'mtag ' + (ADMS.map[r.uid] === 'owner' ? 'own' : 'adm'), ADMS.map[r.uid] === 'owner' ? 'Owner' : 'Admin'));\n")
rep("if (IS_ADMIN) { admBadgeStart(); admRoute(); }", "if (IS_ADMIN) { admsLoad().catch(function () {}).then(function () { ADMS.ready = true; chatStaffCheck(); }); admBadgeStart(); admRoute(); }")
# the Creator crown in chat is for the owner, not for helpers
rep("    if (!IS_ADMIN || !UID || !CHAT.loaded || isStaff(UID) || chatStaffCheck.busy) return;", "    if (!IS_ADMIN || !UID || !CHAT.loaded || isStaff(UID) || chatStaffCheck.busy) return;\n    if (window.BX_ADMINS && ADMS.role !== 'owner') return;   // only the owner is the Creator")
rep(".mditem { border-left: 5px solid #2FC4B8; }", """.mditem { border-left: 5px solid #2FC4B8; }
.admrow { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin: 8px 0; padding: 8px 10px; border: 2.5px solid var(--ink-dark); border-radius: 14px; background: #FFFFFF; }
.admrow img { width: 42px; height: 42px; flex: none; object-fit: cover; border: 2.5px solid var(--ink-dark); border-radius: 50%; background: #E3F4F2; }
.admrowt { display: grid; flex: 1 1 150px; min-width: 0; color: var(--ink-dark); } .admrowt b { font: 400 17px "Lilita One", sans-serif; } .admrowt small { font: 600 13px "Figtree", sans-serif; color: #4E6663; overflow-wrap: anywhere; }
.mtag.own { background: #FFD84A !important; color: var(--ink-dark) !important; } .mtag.adm { background: #BFE3FF !important; color: var(--ink-dark) !important; }
.admrow .mtag { flex: none !important; width: auto !important; } .admrow .galdel { flex: none; margin: 0; }
.admfind { display: block; width: 100%; box-sizing: border-box; margin: 14px 0 12px !important; }
.galdel.give { background: linear-gradient(180deg, #6BEA7F 0%, #34C759 50%, #1E8E3E 100%) !important; color: #FFFFFF !important; text-shadow: 0 1px 0 var(--ink-dark); }""")
open(p, 'w', encoding='utf-8').write(s)
