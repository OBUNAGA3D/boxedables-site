"""Admin dashboard, "At a glance" (Dec 22, 2026): needs-you strip, 4 big numbers, campaign codes, 2 charts, lists with something in them, the rest folded."""
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# chart: whole dates at both ends, total in the title, short note instead of an empty frame
rep("var sec = el('div', 'statsec wide'); sec.appendChild(el('b', '', title));\n    var svg","var sum = counts.reduce(function (a, b) { return a + b; }, 0), sec = el('div', 'statsec wide'), hd = el('b', 'dayh', title); hd.appendChild(el('small', '', memNum(sum) + ' total')); sec.appendChild(hd);\n    if (!sum) { sec.appendChild(el('p', 'note', 'Nothing in the last 30 days yet.')); host.appendChild(sec); return; }\n    var svg")
rep("t.setAttribute('x', i * bw + bw / 2); t.setAttribute('y', H + 14); t.setAttribute('text-anchor', 'middle');","var end = i === 0 ? 'start' : i === days - 1 ? 'end' : 'middle'; t.setAttribute('x', end === 'start' ? 2 : end === 'end' ? W - 2 : i * bw + bw / 2); t.setAttribute('y', H + 14); t.setAttribute('text-anchor', end);")
a=s.index("  function adminDashboard(body) {"); b=s.index("  // ---------- Admin: members (everyone who has visited",a)
s=s[:a]+r"""  function adminDashboard(body) {
    if (!DBX) { body.appendChild(el('p', 'note', 'Sign in on the live page to see this.')); return; }
    var bad = {}, done = loading(body, 'Gathering numbers…'), get = function (c, n) { return DBX.collection(c).limit(n).get().catch(function () { bad[c] = true; return { docs: [] }; }); };
    var ready = new Promise(function (ok) { var n = 0; (function w() { if (admLoad.fresh || ++n > 24) ok(); else setTimeout(w, 250); })(); });   // which inbox items are done lives in the settings record
    Promise.all([get('stats', 1000), get('feedback', 500), get('chat', 500), get('community', 500), memLoad().catch(function () { bad.members = true; return []; }), get('codes', 2000), ready]).then(function (r) {
      if (!body.isConnected) return;
      var now = Date.now(), day = 864e5, wk = 7 * day, mem = r[4], evs = [];
      r[0].docs.forEach(function (d) { evs = evs.concat(d.data().events || []); });
      done('');
      var num = function (l, f) { return l.filter(f).length; }, many = function (n, one, more) { return memNum(n) + ' ' + (n === 1 ? one : more); };
      var on = function (m) { return m.ps === 'maker' || m.ps === 'commercial'; }, soonF = function (m) { return on(m) && m.pass.end - now < 30 * day; };
      var ago = function (t, a, b) { return t && now - t >= a && now - t < b; };
      function versus(cur, prev) { var d = cur - prev; return !cur && !prev ? 'none last week either' : d > 0 ? '▲ ' + memNum(d) + ' more than last week' : d < 0 ? '▼ ' + memNum(-d) + ' fewer than last week' : 'same as last week'; }
      function goMem(act, pass) { return function () { MEMV.act = act; MEMV.pass = pass; MEMV.q = ''; MEMV.tag = ''; MEMV.page = 0; admShow('members'); }; }
      // 1. what needs you
      var open = [], reports = 0, soon = mem.filter(soonF).sort(function (a, b) { return a.pass.end - b.pass.end; });
      r[1].docs.forEach(function (d) { (d.data().items || []).forEach(function (x) { if ((ADM.fb[x.by + ':' + x.t] || 'new') !== 'done') { open.push(x); if (x.kind === 'Report') reports++; } }); });
      var todo = [], inbox = function () { admShow('inbox'); };
      if (reports) todo.push(['shield', many(reports, 'chat report', 'chat reports') + ' to check', inbox]);
      if (open.length - reports) todo.push(['bubble', many(open.length - reports, 'message', 'messages') + ' in the inbox', inbox]);
      if (soon.length) todo.push(['stopwatch', many(soon.length, 'pass ends', 'passes end') + ' in 30 days', goMem('all', 'soon')]);
      var fail = bad.feedback || bad.members, need = el('div', 'dneed' + (todo.length || fail ? ' has' : '')); body.appendChild(need);
      need.appendChild(el('b', 'dneedh', todo.length ? 'Needs you' : fail ? 'Couldn’t check everything' : 'All clear ✓'));
      if (fail) need.appendChild(el('span', 'dneedt', 'Some numbers didn’t load. Open the Dashboard again in a moment.'));
      else if (!todo.length) need.appendChild(el('span', 'dneedt', 'Nothing is waiting for you.'));
      todo.forEach(function (t) { var b = el('button', 'dneedb'), i = i3(t[0]); b.type = 'button'; if (i) b.appendChild(i); b.appendChild(el('span', '', t[1])); b.addEventListener('click', t[2]); need.appendChild(b); });
      // 2. four big numbers
      var top = el('div', 'kpis dbig'); body.appendChild(top);
      var nw = num(mem, function (m) { return ago(m.joined, 0, wk); }), dw = num(evs, function (x) { return ago(x.t, 0, wk); });
      kpi(top, memNum(mem.length), 'members', nw ? '+' + memNum(nw) + ' new this week' : 'no new ones this week', goMem('all', 'any'));
      kpi(top, memNum(num(mem, function (m) { return ago(m.last, 0, wk); })), 'active this week', memNum(num(mem, function (m) { return ago(m.last, 0, day); })) + ' today', goMem('week', 'any'));
      kpi(top, memNum(num(mem, on)), 'active passes', memNum(num(mem, function (m) { return m.ps === 'maker'; })) + ' Maker · ' + memNum(num(mem, function (m) { return m.ps === 'commercial'; })) + ' Commercial', goMem('all', 'active'));
      kpi(top, memNum(dw), 'downloads this week', versus(dw, num(evs, function (x) { return ago(x.t, wk, 2 * wk); })));
      // 3. campaign codes (codes with the Founder tick)
      var codes = r[5].docs.map(function (d) { return d.data(); }).filter(function (x) { return x.founder && !x.off; }), used = num(codes, function (x) { return x.by; });
      if (codes.length || bad.codes) {
        var cb = el('button', 'dcamp'), ci = i3('codeTicket'), ct = el('div', 'dcampt'); cb.type = 'button'; if (ci) cb.appendChild(ci);
        ct.appendChild(el('b', '', 'Campaign codes'));
        if (bad.codes) ct.appendChild(el('small', '', 'Couldn’t load the codes.'));
        else {
          var pc = Math.round(used / codes.length * 100), tr = el('div', 'dcampbar'), fi = el('i'); fi.style.width = pc + '%'; tr.appendChild(fi); ct.appendChild(tr);
          ct.appendChild(el('small', '', codes.length === used ? 'Everyone has redeemed their code.' : many(codes.length - used, 'code', 'codes') + ' not redeemed yet'));
          cb.appendChild(ct); var cn = el('div', 'dcampn'); cn.appendChild(el('b', '', memNum(used) + ' of ' + memNum(codes.length))); cn.appendChild(el('small', '', 'redeemed (' + pc + '%)')); cb.appendChild(cn);
        }
        if (!ct.parentNode) cb.appendChild(ct);
        cb.addEventListener('click', function () { admShow('codes'); }); body.appendChild(cb);
      }
      // 4. charts
      var charts = el('div', 'dashcharts'); body.appendChild(charts);
      dayChart(charts, mem.map(function (m) { return { t: m.joined }; }), 'New members, last 30 days');
      dayChart(charts, evs, 'Downloads, last 30 days');
      // 5. short lists, only the ones with someone in them: click a name to open that member
      var lists = el('div', 'dashlists');
      function list(title, rows, sub, icon, medals) {
        if (!rows.length) return;
        var s = el('div', 'statsec dashlist'), hb = el('b', 'dashlh'), hi = i3(icon); if (hi) hb.appendChild(hi); hb.appendChild(document.createTextNode(title)); s.appendChild(hb);
        rows.slice(0, 5).forEach(function (m, k) {
          var b = el('button', 'dli' + (medals && k < 3 ? ' medal m' + k : '')); b.type = 'button'; var im = el('img'); im.alt = ''; im.loading = 'lazy'; im.src = m.avatar || DEFAULT_AV; b.appendChild(im);
          b.appendChild(el('span', '', m.name)); b.appendChild(el('small', '', sub(m))); b.addEventListener('click', function () { memOpen(m); }); s.appendChild(b);
        });
        lists.appendChild(s);
      }
      list('Passes ending soon', soon, function (m) { return PASS_NAME[m.ps] + ', ' + fmtDay(m.pass.end); }, 'warn');
      list('Newest members', mem.slice().sort(function (a, b) { return (b.joined || 0) - (a.joined || 0); }), function (m) { return memWhen(m.joined); }, 'sparkle');
      list('Top downloaders', mem.filter(function (m) { return m.dl; }).sort(function (a, b) { return b.dl - a.dl; }), function (m) { return many(m.dl, 'download', 'downloads'); }, 'trophy', true);
      if (lists.children.length) body.appendChild(lists);
      // 6. the rest, folded
      function fold(title, sub) { var d = el('details', 'dfold'), sm = el('summary'), box = el('div', 'dfoldb'); sm.appendChild(el('b', '', title)); sm.appendChild(el('small', '', sub)); d.appendChild(sm); d.appendChild(box); body.appendChild(d); return box; }
      if (evs.length) {
        var c = { char: {}, slicer: {}, printer: {}, boxColor: {}, texture: {}, pattern: {}, shape: {} };
        evs.forEach(function (x) { Object.keys(c).forEach(function (k) { var v = k === 'printer' ? printerOf(x[k]).name.replace('Bambu Lab ', '') : k === 'slicer' ? slicerOf(x[k]).name : x[k]; if (v) c[k][v] = (c[k][v] || 0) + 1; }); });
        var grid = el('div', 'statgrid'); fold('What members print', 'characters, printers, colors, textures').appendChild(grid);
        bars(grid, 'Characters', c.char); bars(grid, 'Slicers', c.slicer); bars(grid, 'Printers', c.printer); bars(grid, 'Box colors', c.boxColor);
        bars(grid, 'Textures', c.texture); bars(grid, 'Patterns', c.pattern); bars(grid, 'Box shapes', c.shape);
      }
      var msgs = 0, talkers = 0; r[2].docs.forEach(function (d) { if (d.id === '_meta') return; var n = num(d.data().msgs || [], function (x) { return now - x.t < wk; }); msgs += n; if (n) talkers++; });
      var tb = el('dl', 'dmore'); fold('More numbers', 'chat, community, passes, last 30 days').appendChild(tb);
      [['New members, last 30 days', num(mem, function (m) { return ago(m.joined, 0, 30 * day); })], ['Active members, last 30 days', num(mem, function (m) { return ago(m.last, 0, 30 * day); })],
        ['Founders', num(mem, function (m) { return m.pass && m.pass.founder && !m.pass.cancelled; })], ['Passes ended', num(mem, function (m) { return m.ps === 'ended'; })], ['Passes cancelled', num(mem, function (m) { return m.ps === 'cancelled'; })],
        ['All downloads', evs.length], ['Members who downloaded', num(r[0].docs, function (d) { return (d.data().events || []).length; })], ['Community designs', r[3].docs.length],
        ['Chat messages this week', msgs], ['Members who chatted this week', talkers]].forEach(function (x) { var row = el('div'); row.appendChild(el('dt', '', x[0])); row.appendChild(el('dd', '', memNum(x[1]))); tb.appendChild(row); });
    });
  }
"""+s[b:]
rep("'downloads': ['sky', 'printer'],","'downloads': ['sky', 'printer'], 'downloads this week': ['sky', 'printer'],")
rep(".dashcharts { display: grid;",""".dneed { display: flex; flex-wrap: wrap; align-items: center; gap: 10px 14px; margin: 0 0 16px; padding: 12px 16px; border: 3px solid var(--ink-dark); border-radius: 16px; background: #E3F7E7; box-shadow: 0 4px 0 var(--ink-dark); color: var(--ink-dark); }
.dneed.has { background: #FFE27A; }
.dneedh { font: 400 20px "Lilita One", sans-serif; letter-spacing: .3px; }
.dneedt { font: 600 14px "Figtree", sans-serif; }
.dneedb { display: inline-flex; align-items: center; gap: 8px; min-height: 40px; padding: 4px 14px 4px 8px; border: 2.5px solid var(--ink-dark); border-radius: 12px; background: #FFFFFF; box-shadow: 0 3px 0 var(--ink-dark); color: var(--ink-dark); font: 700 14px "Figtree", sans-serif; cursor: pointer; }
.dneedb img { width: 26px; height: 26px; }
.dneedb:hover { background: #FFFBEA; } .dneedb:active { transform: translateY(2px); box-shadow: 0 1px 0 var(--ink-dark); }
.dneedb:focus-visible, .dcamp:focus-visible, .dfold summary:focus-visible { outline: 3px solid var(--teal); outline-offset: 2px; }
.admpage .kpis.dbig { grid-template-columns: repeat(4, minmax(0, 1fr)); margin: 0 0 16px; }
.dcamp { display: flex; align-items: center; gap: 16px; width: 100%; box-sizing: border-box; margin: 0 0 16px; padding: 12px 18px 12px 14px; border: 3px solid var(--ink-dark); border-radius: 16px; background: #FFFFFF; box-shadow: 0 4px 0 var(--ink-dark); color: var(--ink-dark); text-align: left; cursor: pointer; }
.dcamp:hover { background: #FFFBEA; } .dcamp > img { width: 46px; height: 46px; flex: none; }
.dcampt { flex: 1; min-width: 0; } .dcamp b { font: 400 19px "Lilita One", sans-serif; } .dcamp small { display: block; font: 600 13px "Figtree", sans-serif; color: #4E6663; }
.dcampbar { height: 12px; margin: 6px 0 5px; border: 2.5px solid var(--ink-dark); border-radius: 99px; background: #E4EAEC; overflow: hidden; } .dcampbar i { display: block; height: 100%; background: #FFC93B; }
.dcampn { flex: none; text-align: right; } .dcampn b { font-size: 24px; }
.dayh { display: flex; justify-content: space-between; align-items: baseline; gap: 10px; } .dayh small { font: 700 13px "Figtree", sans-serif; color: #4E6663; white-space: nowrap; }
.admpage .dashcharts .statsec { align-content: start; }
.admpage .dfold { margin: 0 0 14px; padding: 0; border: 3px solid var(--ink-dark); border-radius: 16px; background: #FFFFFF; box-shadow: 0 4px 0 var(--ink-dark); color: var(--ink-dark); }
.dfold summary { display: flex; align-items: baseline; flex-wrap: wrap; gap: 2px 10px; padding: 13px 44px 13px 16px; position: relative; cursor: pointer; list-style: none; border-radius: 13px; } .dfold summary::-webkit-details-marker { display: none; }
.dfold summary::after { content: ""; position: absolute; right: 20px; top: 50%; width: 8px; height: 8px; margin-top: -7px; border: solid var(--ink-dark); border-width: 0 3px 3px 0; transform: rotate(45deg); } .dfold[open] summary::after { margin-top: -2px; transform: rotate(225deg); }
.dfold summary b { font: 400 19px "Lilita One", sans-serif; } .dfold summary small { font: 600 13px "Figtree", sans-serif; color: #4E6663; }
.admpage .dfold > summary { margin: 0; }
.admpage .dashlists { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
.dfoldb { padding: 2px 16px 16px; }
.dmore { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 0 28px; margin: 0; } .dmore div { display: flex; justify-content: space-between; gap: 12px; padding: 8px 0; border-top: 1.5px solid #E4EAEC; } .dmore dt { font: 600 14px "Figtree", sans-serif; } .dmore dd { margin: 0; font: 800 14px "Figtree", sans-serif; }
@media (max-width: 1100px) { .admpage .kpis.dbig { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 760px) { .admpage .kpis.dbig { gap: 10px; } .admpage .dbig .kpi { padding: 10px 10px 12px !important; } .admpage .dbig .kpii { display: none; } .dcamp { flex-wrap: wrap; gap: 8px 12px; } .dcamp > img { width: 34px; height: 34px; } .dcampn { width: 100%; text-align: left; } }
.dashcharts { display: grid;""")
open(p,'w',encoding='utf-8').write(s)
