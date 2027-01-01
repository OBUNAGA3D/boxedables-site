// In-memory stand-in for window.claude.use(...) so the customizer runs headless.
(function () {
  var STORE = {};   // path -> {id: data}
  var subs = [];
  function clone(v) { return v === undefined ? undefined : JSON.parse(JSON.stringify(v)); }
  function col(path) { return STORE[path] || (STORE[path] = {}); }
  function notify() { subs.forEach(function (f) { try { f(); } catch (e) { console.error(e); } }); }
  function rid() { return Math.random().toString(36).slice(2, 12); }
  function get(o, k) { return k.split('.').reduce(function (a, p) { return a == null ? a : a[p]; }, o); }
  function docRef(path, id) {
    var r = {
      id: id, path: path + '/' + id, _r: { path: path, id: id },
      collection: function (sub) { return colRef(path + '/' + id + '/' + sub); },
      get: function () { return Promise.resolve(snap(path, id)); },
      set: function (d, o) { var c = col(path); c[id] = (o && o.merge && c[id]) ? Object.assign(c[id], clone(d)) : clone(d); notify(); return Promise.resolve(); },
      update: function (d) { var c = col(path); c[id] = Object.assign(c[id] || {}, clone(d)); notify(); return Promise.resolve(); },
      delete: function () { delete col(path)[id]; notify(); return Promise.resolve(); },
      onSnapshot: function (f) { var fn = function () { f(snap(path, id)); }; subs.push(fn); setTimeout(fn, 0); return function () { subs = subs.filter(function (x) { return x !== fn; }); }; }
    };
    return r;
  }
  function snap(path, id) { var d = col(path)[id]; return { id: id, exists: d !== undefined, metadata: { hasPendingWrites: false, fromCache: false }, ref: docRef(path, id), data: function () { return clone(d); } }; }
  function query(path, ops) {
    return {
      where: function (a, op, b) { return query(path, ops.concat([['w', a, op, b]])); },
      orderBy: function (a, dir) { return query(path, ops.concat([['o', a, dir]])); },
      limit: function (n) { return query(path, ops.concat([['l', n]])); },
      get: function () { return Promise.resolve(run(path, ops)); },
      onSnapshot: function (f) { var fn = function () { f(run(path, ops)); }; subs.push(fn); setTimeout(fn, 0); return function () { subs = subs.filter(function (x) { return x !== fn; }); }; }
    };
  }
  function run(path, ops) {
    var c = col(path), ids = Object.keys(c);
    ops.forEach(function (o) {
      if (o[0] === 'w') ids = ids.filter(function (id) {
        var v = o[1] === '__name__' ? id : get(c[id], o[1]), b = o[3];
        switch (o[2]) { case '==': return v === b; case '!=': return v !== b; case '>': return v > b; case '>=': return v >= b; case '<': return v < b; case '<=': return v <= b;
          case 'in': return b.indexOf(v) >= 0; case 'array-contains': return Array.isArray(v) && v.indexOf(b) >= 0; default: return true; }
      });
      if (o[0] === 'o') ids.sort(function (x, y) { var a = get(c[x], o[1]), b = get(c[y], o[1]); var r = a < b ? -1 : a > b ? 1 : 0; return o[2] === 'desc' ? -r : r; });
      if (o[0] === 'l') ids = ids.slice(0, o[1]);
    });
    var docs = ids.map(function (id) { return snap(path, id); });
    return { docs: docs, size: docs.length, empty: !docs.length, metadata: {}, forEach: function (f) { docs.forEach(f); }, docChanges: function () { return docs.map(function (d) { return { type: 'added', doc: d }; }); } };
  }
  function colRef(path) { var q = query(path, []); q.doc = function (id) { return docRef(path, id || rid()); }; q.add = function (d) { var id = rid(); col(path)[id] = clone(d); notify(); return Promise.resolve(docRef(path, id)); }; q.id = path.split('/').pop(); return q; }
  var DB = { collection: colRef, batch: function () { var j = []; return { set: function (d, x, o) { j.push(function () { return d.set(x, o); }); }, update: function (d, x) { j.push(function () { return d.update(x); }); }, delete: function (d) { j.push(function () { return d.delete(); }); }, commit: function () { j.forEach(function (f) { f(); }); return Promise.resolve(); } }; } };
  var ASSETS = {}, USER = {
    id: function () { return Promise.resolve('owner-uid'); }, isOwner: function () { return Promise.resolve(true); }, canEdit: function () { return Promise.resolve(true); },
    me: function () { return Promise.resolve({ id: 'owner-uid', name: 'Obunaga3D' }); },
    profiles: function (ids) { var o = {}; (ids || []).forEach(function (i) { o[i] = { name: i === 'owner-uid' ? 'Obunaga3D' : 'Member ' + i.slice(0, 3) }; }); return Promise.resolve(o); },
    info: function () { return { uid: 'owner-uid', name: 'Obunaga3D', email: 'owner@example.com', provider: 'google' }; }
  };
  var API = {
    db: DB, user: USER, downloads: { download: function () { return Promise.resolve(); }, save: function () { return Promise.resolve(); } },
    assets: { upload: function (b) { return b.text().then(function (t) { var id = rid(); ASSETS[id] = t; return { id: id, url: '/_blob/' + id }; }); } }
  };
  window.__FAKE = { STORE: STORE, ASSETS: ASSETS, notify: notify };
  window.claude = { use: function (k) { return Promise.resolve(API[k] || null); } };
})();
