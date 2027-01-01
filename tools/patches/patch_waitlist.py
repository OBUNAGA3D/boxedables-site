"""Admin > Email list: people who left their email on the landing page (January 1, 2027)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100]); s = s.replace(a, b)
rep("  if (window.BX_ADMINS) ADM_SECS.splice(5, 0, ['admins', 'Admins', 'crown', adminAdmins, 'People']);", "  if (window.BX_ADMINS) ADM_SECS.splice(5, 0, ['emails', 'Email list', 'clipboard', adminEmails, 'People'], ['admins', 'Admins', 'crown', adminAdmins, 'People']);")
rep("  function adminAdmins(body) {\n", r"""  // everyone who left their email on the landing page ("Tell me when it opens"). The same email counts once, with its newest plan
  function adminEmails(body) {
    body.appendChild(el('p', 'note', 'Loading…'));
    DBX.collection('waitlist').orderBy('t', 'desc').limit(5000).get().then(function (snap) {
      if (!body.isConnected) return; body.textContent = '';
      var by = {}, rows = [];
      snap.docs.forEach(function (d) { var x = d.data(), k = String(x.email || '').toLowerCase(); if (!k) return; if (!by[k]) { by[k] = { email: k, t: x.t, plan: '', ids: [] }; rows.push(by[k]); } by[k].ids.push(d.id); by[k].plan = by[k].plan || x.plan || ''; by[k].t = Math.min(by[k].t || x.t, x.t); });
      var n = function (p) { return rows.filter(function (r) { return r.plan === p; }).length; };
      body.appendChild(el('b', 'admsub', rows.length === 1 ? '1 person is waiting' : rows.length + ' people are waiting'));
      if (!rows.length) { body.appendChild(el('p', 'note', 'When someone leaves their email on the landing page, it shows up here.')); return; }
      body.appendChild(el('p', 'note', n('Maker') + ' asked about Maker, ' + n('Commercial') + ' about Commercial. When you email them, put the addresses in BCC or use an email service, so nobody sees the others. Always add a way to unsubscribe, and delete people here when they ask.'));
      var bar = el('div', 'mdline'), cp = el('button', 'galdel', 'Copy all emails'), csv = el('button', 'galdel', 'Download CSV'); cp.type = csv.type = 'button';
      cp.addEventListener('click', function () { admCopy(cp, rows.map(function (r) { return r.email; }).join(', '), 'Copy all emails'); });
      csv.addEventListener('click', function () { admFile('Boxedables-emails-' + new Date().toISOString().slice(0, 10) + '.csv', 'email,plan,date\r\n' + rows.map(function (r) { var e = r.email.replace(/"/g, '""'); return '"' + (/^[=+\-@]/.test(e) ? "'" : '') + e + '",' + r.plan + ',' + new Date(r.t || 0).toISOString().slice(0, 10); }).join('\r\n')); });
      bar.appendChild(cp); bar.appendChild(csv); body.appendChild(bar);
      var list = el('div'), shown = 0; body.appendChild(list);
      function more() {
        rows.slice(shown, shown += 100).forEach(function (r) {
          var d = el('div', 'admrow'), t = el('div', 'admrowt'); t.appendChild(el('b', '', r.email)); t.appendChild(el('small', '', new Date(r.t || 0).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' }))); d.appendChild(t);
          if (r.plan) d.appendChild(el('span', 'mtag', r.plan));
          var x = el('button', 'galdel danger', 'Delete'); x.type = 'button';
          x.addEventListener('click', function () {
            if (x.dataset.sure !== '1') { x.dataset.sure = '1'; x.textContent = 'Sure? Delete'; return; }
            x.disabled = true; Promise.all(r.ids.map(function (id) { return DBX.collection('waitlist').doc(id).delete(); })).then(function () { d.remove(); toast('Deleted.'); }, function () { x.disabled = false; toast('Couldn’t delete it. Please try again.'); });
          });
          d.appendChild(x); list.appendChild(d);
        });
        mb.hidden = shown >= rows.length;
      }
      var mb = el('button', 'galdel', 'Show more'); mb.type = 'button'; mb.addEventListener('click', more); body.appendChild(mb); more();
    }, function () { if (body.isConnected) { body.textContent = ''; body.appendChild(el('p', 'note', 'Couldn’t load the list. Check that the new database rules are published in Firebase.')); } });
  }
  function adminAdmins(body) {
""")
open(p, 'w', encoding='utf-8').write(s)
