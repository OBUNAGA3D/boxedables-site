"""Claw game, step one (Dec 22, 2026): several characters on the plate, a Caught collection, golden boxes (x5), clear grab messages, a win moment with the real model."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# ---- saved score: which characters were caught
rep("var CLAWS = { total: 0, wk: '', wn: 0, last: 0 };   // claw catches: all time and this week", "var CLAWS = { total: 0, wk: '', wn: 0, last: 0, got: {} };   // claw catches: all time, this week, and how often each character was caught")
rep("CLAWS = cs && typeof cs.total === 'number' ? cs : { total: 0, wk: '', wn: 0, last: 0 };", "CLAWS = cs && typeof cs.total === 'number' ? cs : { total: 0, wk: '', wn: 0, last: 0 }; if (!CLAWS.got || typeof CLAWS.got !== 'object') CLAWS.got = {};")
rep("wn: CLAWS.wk === weekKey() ? CLAWS.wn : 0 } });\n    });", "wn: CLAWS.wk === weekKey() ? CLAWS.wn : 0, got: CLAWS.got || {} } });\n    });")
rep("var cw = doc.data().claw; if (cw && +cw.total > CLAWS.total)", "var cw = doc.data().claw; if (cw && cw.got && typeof cw.got === 'object') { var gm = CLAWS.got || (CLAWS.got = {}); Object.keys(cw.got).slice(0, 300).forEach(function (k) { gm[k] = Math.max(+gm[k] || 0, +cw.got[k] || 0); }); clawStore(); }\n        if (cw && +cw.total > CLAWS.total)")
# ---- page
rep('<b id="clawMsg">Move the claw, then GRAB!</b><span>Catches <em id="clawScore">0</em> <button type="button" class="clawlb" id="clawLb"><span class="bxe" data-bxi="trophy" aria-hidden="true"></span> Leaderboard</button></span>',
    '<b id="clawMsg">Move the claw, then GRAB!</b><span>Catches <em id="clawScore">0</em></span><span class="clawbtns"><button type="button" class="clawlb" id="clawGot"><span class="bxe" data-bxi="charHead" aria-hidden="true"></span> Caught <u id="clawGotN">0</u></button><button type="button" class="clawlb" id="clawLb" aria-label="Leaderboard" title="Leaderboard"><span class="bxe" data-bxi="trophy" aria-hidden="true"></span></button></span>')
a = s.index('<div class="clawwin" id="clawWin"'); b = s.index('\n', a)
s = s[:a] + '<div class="clawwin" id="clawWin" hidden role="status"><i class="cwtag" id="clawWinTag"></i><b id="clawWinName"></b><span id="clawWinTxt"></span><div class="cwtiles" id="clawWinTiles" aria-hidden="true"></div></div>' + s[b:]
a = s.index('.clawwin { position: absolute;'); b = s.index('\n', a)
s = s[:a] + '''.clawwin { position: absolute; z-index: 8; left: 50%; bottom: 150px; transform: translateX(-50%); display: grid; justify-items: center; gap: 5px; min-width: 250px; max-width: min(430px, calc(100% - 24px)); box-sizing: border-box; padding: 14px 20px 12px; border: 4px solid var(--ink-dark); border-radius: 22px; background: linear-gradient(180deg, #FFF09A 0%, #FFD84A 47%, #F7B500 53%, #E99E00 100%); box-shadow: inset 0 3px 0 rgba(255,255,255,.55), 0 6px 0 var(--ink-dark), 0 22px 36px -12px rgba(0,0,0,.6); text-align: center; pointer-events: none; }
.cwtag { position: absolute; top: -17px; left: 50%; transform: translateX(-50%); padding: 3px 14px; border: 3px solid var(--ink-dark); border-radius: 999px; background: linear-gradient(180deg, #FF9ACB, #E8408F); color: #FFFFFF; font: 400 16px "Lilita One", sans-serif; font-style: normal; white-space: nowrap; letter-spacing: .4px; }
.cwtag.gold { background: linear-gradient(180deg, #FFFBD6, #FFC928); color: var(--ink-dark); } .cwtag:empty { display: none; }
.cwtiles { display: flex; flex-wrap: wrap; justify-content: center; gap: 4px; margin-top: 3px; }
.cwt { width: 32px; height: 32px; box-sizing: border-box; border: 2.5px solid var(--ink-dark); border-radius: 9px; background: #BFE9FF; overflow: hidden; } .cwt img { width: 100%; height: 100%; object-fit: cover; display: block; }
.cwt.no { background: #C7A23A; } .cwt.no img { filter: brightness(0); opacity: .38; } .cwt.now { background: #FFFFFF; animation: clawTile .6s .35s cubic-bezier(.2,1.8,.4,1) backwards; }
@keyframes clawTile { from { transform: scale(0) rotate(-40deg); } }
body.clawon .stage .tools, body.clawon #modelName, body.clawon .stage .quickbar { visibility: hidden; }
.clawbtns { display: flex; flex-wrap: nowrap !important; } .clawbtns u { text-decoration: none; } .clawlb { display: inline-flex; align-items: center; gap: 4px; white-space: nowrap; }
.cgot { display: grid; grid-template-columns: repeat(auto-fill, minmax(104px, 1fr)); gap: 12px; margin-top: 12px; }
.cgt { position: relative; display: grid; justify-items: center; gap: 2px; padding: 8px 6px 9px; border: 3px solid var(--ink-dark); border-radius: 16px; background: linear-gradient(180deg, #D6F1FF, #8FD3FF); box-shadow: 0 4px 0 var(--ink-dark); color: var(--ink-dark); text-align: center; }
.cgt img { width: 78px; height: 78px; object-fit: contain; } .cgt b { font: 400 17px/1.1 "Lilita One", sans-serif; } .cgt small { font: 700 12px "Figtree", sans-serif; }
.cgt.no { background: #D3DADC; } .cgt.no img { filter: brightness(0); opacity: .25; }
.cgbar { height: 16px; margin-top: 8px; border: 3px solid var(--ink-dark); border-radius: 99px; background: #FFFFFF; overflow: hidden; } .cgbar i { display: block; height: 100%; background: linear-gradient(180deg, #FFE36B, #F7B500); }''' + s[b:]
rep(".clawmid b { font-size: 14px; }\nbody.clawon", ".clawmid b { font-size: 14px; }\n.clawwin { bottom: 122px; min-width: 210px; padding: 12px 12px 10px; } .clawwin b { font-size: 23px !important; } .cwt { width: 27px; height: 27px; }\nbody.clawon")
rep("winTxt = document.getElementById('clawWinTxt')", "winTxt = document.getElementById('clawWinTxt'), winName = document.getElementById('clawWinName'), winTag = document.getElementById('clawWinTag'), winTiles = document.getElementById('clawWinTiles')")
rep("    document.getElementById('clawWinLb').addEventListener('click', function () { winEl.hidden = true; openLeaderboard('claw'); });\n", "    document.getElementById('clawGot').addEventListener('click', openGot);\n")
# ---- plate: a little more room, sizes of the plate itself kept apart from the play area
rep("CH.ground = ground.position.y; CH.plateTop = pb.max.y; CH.half = ph;", "CH.ground = ground.position.y; CH.plateTop = pb.max.y; CH.geo = ph; ph = CH.half = Math.max(ph, PRIZES.want() ? 76 : 0);   // room for the prizes")
rep("plate.scale.set(half / ph, 1, half / ph); plate.position.set(cx, plateSave.p.y, cz);\n      CH.ext", "plate.scale.set(half / CH.geo, 1, half / CH.geo); plate.position.set(cx, plateSave.p.y, cz);\n      CH.ext")
rep("    function buildSolids() { SOLIDS = [{ min: new V3(-CH.half, CH.ground - 50, -CH.half), max: new V3(CH.half, CH.plateTop, CH.half) }]; }   // the plate", """    function buildSolids() {   // the plate, and every Boxedable standing on it except the one in the claw
      SOLIDS = [{ min: new V3(-CH.half, CH.ground - 50, -CH.half), max: new V3(CH.half, CH.plateTop, CH.half) }];
      PRIZES.list.forEach(function (q) { if (!body || body.prize !== q) SOLIDS.push(q.bb); });
      if (body && body.prize) { var mb = mineBox(); if (!mb.isEmpty()) SOLIDS.push(mb); }
    }""")
prizes = r'''    // ---- prizes: other characters from the library, as light copies (small points merged, one mesh each) in simple boxes
    var PRIZES = { list: [], cache: {}, t: 0, busy: false, spots: [[-1, -1], [1, -1], [-1, 1], [1, 1]] };
    function pool() { return LIB.filter(function (e) { return (e.id === 'kingkong' || /^c-/.test(e.id)) && e.parts && e.parts.length; }); }
    PRIZES.want = function () { return Math.min(window.innerWidth < 700 ? 2 : 3, pool().filter(function (e) { return e.id !== libSel; }).length); };
    function lite(e) {   // about a tenth of the triangles: points in the same small cell become one
      var key0 = e.id + '|' + (e.asset || ''); if (PRIZES.cache[key0]) return PRIZES.cache[key0];
      var P = [], N = [], K = [], I = [], base = 0, seen = {}, idx = 0, ab = new V3(), ac = new V3();
      e.parts.forEach(function (p) {
        var c = BX.classify(p.name); if (c.group === 'support' || c.optional || c.pick || !p.geom) return;
        if (seen[c.group] === undefined) seen[c.group] = BX.defaultColor(c.group, idx++);
        var co = softWhite(new THREE.Color(p.filColor || seen[c.group]).convertSRGBToLinear()), g = p.geom, pos = g.attributes.position, ix = g.index, n = ix ? ix.count : pos.count;
        g.computeBoundingBox(); var bb = g.boundingBox, sz = bb.getSize(new V3()), cell = Math.max(0.16, Math.min(1.05, Math.max(sz.x, sz.y, sz.z) / 9));
        var m = new Map(), cnt = [], sum = [], vi = new Int32Array(pos.count).fill(-1), tri = [0, 0, 0];
        for (var t = 0; t < n; t++) {
          var v = ix ? ix.getX(t) : t, w = vi[v];
          if (w < 0) {
            var x = pos.getX(v), y = pos.getY(v), z = pos.getZ(v), kk = Math.floor((x - bb.min.x) / cell) + 1024 * (Math.floor((y - bb.min.y) / cell) + 1024 * Math.floor((z - bb.min.z) / cell));
            w = m.get(kk); if (w === undefined) { w = cnt.length; m.set(kk, w); cnt.push(0); sum.push(0, 0, 0); }
            cnt[w]++; sum[w * 3] += x; sum[w * 3 + 1] += y; sum[w * 3 + 2] += z; vi[v] = w;
          }
          tri[t % 3] = w;
          if (t % 3 === 2 && tri[0] !== tri[1] && tri[1] !== tri[2] && tri[0] !== tri[2]) I.push(base + tri[0], base + tri[1], base + tri[2]);
        }
        for (var q = 0; q < cnt.length; q++) { P.push(sum[q * 3] / cnt[q], sum[q * 3 + 1] / cnt[q], sum[q * 3 + 2] / cnt[q]); K.push(co.r, co.g, co.b); }
        base += cnt.length;
      });
      var out = new THREE.BufferGeometry(); out.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); out.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); out.setIndex(I); out.computeVertexNormals(); out.computeBoundingBox();
      var A = [0, 0, 0]; try { A = fitChar(e.parts).assemble; } catch (er) {}
      return (PRIZES.cache[key0] = { g: out, A: A, rest: typeof e.rest === 'number' ? e.rest : 5 });
    }
    var boxGeo = null;
    function prizeBox() {   // floor, walls and latch of the classic box
      if (boxGeo) return boxGeo;
      var d = boxDims('rounded'), r = d.r, sh = new THREE.Shape(), ho = new THREE.Path();
      function rr(q, x0, y0, x1, y1, c) { q.moveTo(x0 + c, y0); q.lineTo(x1 - c, y0); q.quadraticCurveTo(x1, y0, x1, y0 + c); q.lineTo(x1, y1 - c); q.quadraticCurveTo(x1, y1, x1 - c, y1); q.lineTo(x0 + c, y1); q.quadraticCurveTo(x0, y1, x0, y1 - c); q.lineTo(x0, y0 + c); q.quadraticCurveTo(x0, y0, x0 + c, y0); }
      rr(sh, -d.x, d.y0, d.x, d.y1, r); rr(ho, -d.ix, d.iy0, d.ix, d.iy1, 1.8); sh.holes.push(ho);
      var wall = new THREE.ExtrudeGeometry(sh, { depth: d.top - d.z0, bevelEnabled: false, curveSegments: 6 }); wall.translate(0, 0, d.z0);
      var fs = new THREE.Shape(); rr(fs, -d.x, d.y0, d.x, d.y1, r); var floor = new THREE.ExtrudeGeometry(fs, { depth: 1, bevelEnabled: false, curveSegments: 6 }); floor.translate(0, 0, d.z0);
      var latch = new THREE.BoxGeometry(8, 3.6, 8.4); latch.translate(0, d.y0 + 0.7, d.top - 3.6);
      return (boxGeo = { wall: wall, floor: floor, latch: latch, d: d });
    }
    function nameTex(t, dark) {
      var c = document.createElement('canvas'); c.width = 512; c.height = 160; var x = c.getContext('2d'), px = 120; x.textAlign = 'center'; x.textBaseline = 'middle';
      do { x.font = '400 ' + px + 'px "Lilita One", "Fredoka", sans-serif'; px -= 6; } while (x.measureText(t).width > 490 && px > 30);
      x.fillStyle = dark ? '#2A2A2E' : '#FFFFFF'; x.fillText(t, 256, 84); var tx = new THREE.CanvasTexture(c); tx.encoding = THREE.sRGBEncoding; tx.anisotropy = 4; return tx;
    }
    function nickOf(e) { return e.nick || e.name; }
    function addPrize() {
      var on = PRIZES.list.map(function (q) { return q.e.id; }), free = pool().filter(function (e) { return on.indexOf(e.id) < 0 && e.id !== libSel; }); if (!free.length) return false;
      var fresh = free.filter(function (e) { return !CLAWS.got[e.id] && e.id !== PRIZES.lastId; }); if (fresh.length && Math.random() < 0.7) free = fresh;   // ones you don't have yet come up more often
      else if (free.length > 1) free = free.filter(function (e) { return e.id !== PRIZES.lastId; });
      var e = free[Math.floor(Math.random() * free.length)], spots = PRIZES.spots.filter(function (sp) { return !PRIZES.list.some(function (q) { return q.spot === sp; }); }); if (!spots.length) return false;
      var spot = spots[Math.floor(Math.random() * spots.length)], L = lite(e), B = prizeBox();
      var gold = !PRIZES.list.some(function (q) { return q.gold; }) && (PRIZES.forceGold || Math.random() < 0.14);
      var pal = SWATCHES.filter(function (x) { return START_BOX.indexOf(x[0]) >= 0 && x[0] !== 'Butter' && !PRIZES.list.some(function (q) { return q.color === x[1]; }); }), color = gold ? '#FFD02E' : pal[Math.floor(Math.random() * pal.length)][1];
      var env = 0.28 * light.bright, boxM = gold ? new THREE.MeshPhysicalMaterial({ color: col(color), metalness: 0.34, roughness: 0.16, clearcoat: 1, clearcoatRoughness: 0.05, envMapIntensity: 1.1 * light.bright, emissive: col('#FFA600'), emissiveIntensity: 0.3 })
        : new THREE.MeshPhysicalMaterial({ color: softWhite(col(color)), roughness: 0.48, clearcoat: 0.6, clearcoatRoughness: 0.25, envMapIntensity: env });
      var charM = new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.48, clearcoat: 0.6, clearcoatRoughness: 0.25, envMapIntensity: env });
      var light0 = new THREE.Color(color), dark = gold || light0.r * 0.3 + light0.g * 0.59 + light0.b * 0.11 > 0.74, tex = nameTex(nickOf(e), dark);
      var nameM = new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, toneMapped: false });
      var inner = new THREE.Group(); inner.rotation.x = -Math.PI / 2;
      inner.add(new THREE.Mesh(B.wall, boxM), new THREE.Mesh(B.floor, boxM), new THREE.Mesh(B.latch, inkM));
      var tagG = new THREE.PlaneGeometry(27, 8.4); tagG.rotateX(Math.PI / 2); tagG.translate(0, B.d.y0 - 0.12, -4.4); inner.add(new THREE.Mesh(tagG, nameM));
      var ch = new THREE.Mesh(L.g, charM); ch.position.set(L.A[0], L.A[1], L.A[2] + L.rest); inner.add(ch);
      var bb = new THREE.Box3(new V3(-B.d.x, B.d.y0, B.d.z0), new V3(B.d.x, B.d.y1, B.d.top)).union(L.g.boundingBox.clone().translate(ch.position));   // in the file's directions: z is up
      var c = bb.getCenter(new V3()), sz = bb.getSize(new V3()), half = new V3(sz.x / 2, sz.z / 2, sz.y / 2);
      inner.position.set(-c.x, -c.z, c.y);
      var g = new THREE.Group(); g.add(inner); inner.traverse(function (m) { if (m.isMesh && m.material !== nameM) { m.castShadow = true; m.receiveShadow = true; } });
      var off = CH.half - 27, home = new V3(spot[0] * off + (Math.random() - 0.5) * 7, CH.plateTop + half.y, spot[1] * off + (Math.random() - 0.5) * 7), q0 = new THREE.Quaternion().setFromAxisAngle(new V3(0, 1, 0), (Math.random() - 0.5) * 0.5);
      if (gold) {   // a floating x5
        var sc = document.createElement('canvas'); sc.width = 192; sc.height = 128; var sx2 = sc.getContext('2d'); sx2.font = '400 92px "Lilita One", "Fredoka", sans-serif'; sx2.textAlign = 'center'; sx2.textBaseline = 'middle'; sx2.lineJoin = 'round'; sx2.lineWidth = 22; sx2.strokeStyle = '#0B3B38'; sx2.strokeText('\u00d75', 96, 66); sx2.fillStyle = '#FFE14D'; sx2.fillText('\u00d75', 96, 66);
        var spM = new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(sc), depthWrite: false, toneMapped: false }), five = new THREE.Sprite(spM); spM.map.encoding = THREE.sRGBEncoding; five.scale.set(27, 18, 1); five.position.y = half.y + 13; g.add(five);
      }
      g.position.copy(home); g.quaternion.copy(q0); g.scale.setScalar(0.01); scene.add(g);
      var ex = half.x + 1.5, ez = half.z + 1.5, q = { e: e, g: g, half: half, home: home, q: q0, gold: gold, color: color, spot: spot, five: gold ? five : null, mats: [boxM, charM, nameM].concat(gold ? [spM] : []), tex: tex, tagG: tagG, born: performance.now(),
        bb: new THREE.Box3(new V3(home.x - ex, CH.plateTop, home.z - ez), new V3(home.x + ex, home.y + half.y, home.z + ez)),
        boxB: new THREE.Box3(new V3(home.x - B.d.x, CH.plateTop, home.z - B.d.x), new V3(home.x + B.d.x, CH.plateTop + B.d.top - B.d.z0, home.z + B.d.x)) };
      PRIZES.list.push(q); buildSolids(); SFX.play('pop');
      if (gold) msg('A golden box! Worth 5 catches!');
      return true;
    }
    function dropPrize(q) { PRIZES.list = PRIZES.list.filter(function (x) { return x !== q; }); PRIZES.lastId = q.e.id; scene.remove(q.g); q.mats.forEach(function (m) { m.dispose(); }); q.tex.dispose(); q.tagG.dispose(); }
    function prizeTick(now) {   // fill the plate one at a time (making a light copy takes a moment), and let new ones pop up
      if (!PRIZES.busy && now - PRIZES.t > 420 && !(body && body.show) && PRIZES.list.length < PRIZES.want()) {
        PRIZES.busy = true; setTimeout(function () { PRIZES.busy = false; PRIZES.t = performance.now(); if (C.on) try { addPrize(); } catch (e) { PRIZES.t = 1e15; if (window.console) console.warn('claw prize', e); } }, 0);
      }
      PRIZES.list.forEach(function (q) {
        if (q.up) { if (q.gold) { q.mats[0].emissiveIntensity = 0.3 + 0.16 * Math.sin(now / 260); q.five.visible = !(body && body.prize === q); q.five.position.y = q.half.y + 13 + 2 * Math.sin(now / 320); } return; }
        var k = Math.min(1, (now - q.born) / 420), e = 1 + 2.2 * Math.pow(k - 1, 3) + 1.2 * Math.pow(k - 1, 2); q.g.scale.setScalar(Math.max(0.01, e)); if (k >= 1) { q.g.scale.setScalar(1); q.up = true; }
      });
    }
    // ---- the Caught collection
    function gotN() { return pool().filter(function (e) { return CLAWS.got[e.id]; }).length; }
    function paintGot() { document.getElementById('clawGotN').textContent = gotN() + '/' + pool().length; }
    function openGot() {
      openModal('Caught in the claw game', function (b) {
        var P = pool(), n = gotN();
        b.appendChild(el('p', 'note', !P.length ? 'The characters are still loading. Try again in a moment.' : n >= P.length ? 'You caught them all! New characters will show up here when they arrive.' : 'You caught ' + n + ' of ' + P.length + '. Drop a character in the prize hole to add it. Golden boxes are worth 5 catches.'));
        var bar = el('div', 'cgbar'), f = el('i'); f.style.width = (P.length ? n / P.length * 100 : 0) + '%'; bar.appendChild(f); b.appendChild(bar);
        var g = el('div', 'cgot'); b.appendChild(g);
        P.forEach(function (e) { var k = +CLAWS.got[e.id] || 0, t = el('div', 'cgt' + (k ? '' : ' no')), im = el('img'); im.alt = ''; im.src = e.thumb || ''; t.appendChild(im); t.appendChild(el('b', '', k ? nickOf(e) : '???')); t.appendChild(el('small', '', k ? 'Caught ' + k + (k === 1 ? ' time' : ' times') : 'Not caught yet')); g.appendChild(t); });
      });
    }
    // ---- light rays behind the catch
    var rays = null;
    function raysMesh() {
      if (rays) return rays;
      var c = document.createElement('canvas'); c.width = c.height = 256; var x = c.getContext('2d'); x.translate(128, 128);
      for (var k = 0; k < 12; k++) { x.rotate(Math.PI / 6); x.fillStyle = 'rgba(255,240,150,.85)'; x.beginPath(); x.moveTo(0, 0); x.lineTo(-20, -128); x.lineTo(20, -128); x.fill(); }
      x.globalCompositeOperation = 'destination-in'; var gr = x.createRadialGradient(0, 0, 10, 0, 0, 126); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(0.55, 'rgba(0,0,0,.6)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); x.setTransform(1, 0, 0, 1, 128, 128); x.fillStyle = gr; x.fillRect(-128, -128, 256, 256);
      rays = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false, toneMapped: false })); rays.visible = false; scene.add(rays); return rays;
    }
    var mbT = 0, mbC = null;
    function mineBox() { var n = performance.now(); if (!mbC || n - mbT > 300) { if (!(body && !body.prize)) { mbC = modelBox(); mbT = n; } } return mbC || new THREE.Box3(); }
'''
rep("    // ---- the character as a body\n    var body = null, G = 1500;\n    function makeBody() {\n", "    // ---- the character as a body\n    var body = null, G = 1500;\n" + prizes + """    function makeBody(prize) {
      if (prize) {
        var h2 = prize.half, pp = []; [-1, 0, 1].forEach(function (sx) { [-1, 0, 1].forEach(function (sy) { [-1, 0, 1].forEach(function (sz) { if (sx || sy || sz) pp.push(new V3(sx * h2.x * 0.96, sy * h2.y * 0.98, sz * h2.z * 0.96)); }); }); });
        prize.g.scale.setScalar(1); prize.up = true;
        return { prize: prize, g: prize.g, x: prize.home.clone(), v: new V3(), q: prize.q.clone(), w: new V3(), half: h2, pts: pp, invI: new V3(3 / (h2.y * h2.y + h2.z * h2.z), 3 / (h2.x * h2.x + h2.z * h2.z), 3 / (h2.x * h2.x + h2.y * h2.y)), home: prize.home.clone(), q0: prize.q.clone(), free: false, rest: 0, t0: performance.now(), won: false };
      }
""")
rep("      if (!body) return; scene.remove(body.g); body = null; model.visible = true;", """      if (!body) return; var b0 = body; body = null; if (rays) rays.visible = false;
      if (b0.prize) { b0.g.scale.setScalar(1); if (b0.won) dropPrize(b0.prize); else { b0.g.position.copy(b0.home); b0.g.quaternion.copy(b0.q0); } }
      else { scene.remove(b0.g); model.visible = true; }
      if (C.on) buildSolids();""")
# ---- what's under the claw: outlines instead of every triangle (also much lighter on slow computers)
a = s.index("    function groundAt(x, z) {"); b = s.index("    function bounds() {", a)
s = s[:a] + """    function groundAt(x, z) {   // the height of whatever is under the claw, and which Boxedable it is
      var best = null;
      function test(bb, tgt) { if (bb.isEmpty() || x < bb.min.x - 2 || x > bb.max.x + 2 || z < bb.min.z - 2 || z > bb.max.z + 2) return; var d = Math.hypot((bb.min.x + bb.max.x) / 2 - x, (bb.min.z + bb.max.z) / 2 - z); if (!best || d < best.d) best = { d: d, y: bb.max.y, tgt: tgt, hw: Math.max(bb.max.x - bb.min.x, bb.max.z - bb.min.z) / 2 }; }
      PRIZES.list.forEach(function (q) { if (!body || body.prize !== q) test(q.bb, q); });
      if (!body || body.prize) test(mineBox(), 'mine');
      if (best) return { y: best.y, char: true, tgt: best.tgt, off: best.d / best.hw };
      var rr = Math.hypot(x - CH.x, z - CH.z);
      return { y: rr < CH.r ? CH.rim - 10 : rr < CH.R + 2 ? CH.rim : CH.plateTop, char: false };
    }
""" + s[b:]
# ---- grabbing
rep("      if (st === 'idle' && !(body && body.free)) {\n        var gnd = groundAt(pos.x, pos.z), bx = boxBox(), mb = charBox(); hitChar = gnd.char; plan = null;", """      if (body && body.show) { endRound(); return; }
      if (st === 'idle' && !body) {
        var gnd = groundAt(pos.x, pos.z), pz = gnd.tgt && gnd.tgt !== 'mine' ? gnd.tgt : null, bx = pz ? pz.boxB : boxBox(), mb = pz ? pz.bb : charBox(); hitChar = gnd.char; plan = null;""")
rep("          if (!plan) stopY = gnd.y + TIP - 1;", "          if (!plan) stopY = gnd.y + TIP - 1; else plan.prize = pz;")
rep("            body = makeBody();\n", "            body = makeBody(plan.prize);\n")
rep("              body.attached = true; var tipW", "              buildSolids(); body.attached = true; var tipW")
rep("Math.max(0.3, Math.min(0.88, 0.35 + 0.55 * (1 - d / reach))) : 0.12;   // round the sides holds well; on the rim it usually slips", "Math.max(0.3, Math.min(0.96, 0.33 + 0.68 * (1 - d / reach))) : 0.12, perfect = plan.kind === 'around' && d / reach < 0.2;   // the closer to the middle, the better it holds; on the rim it usually slips")
rep("slipRate: C.forceGrip === 'strong' ? 0 : 0.05 }", "slipRate: C.forceGrip === 'strong' ? 0 : perfect ? 0.012 : 0.05 }")
rep("msg(plan.kind === 'around' ? 'Got it\\u2026 hold on!' : 'Only one prong on the rim\\u2026'); SFX.play('pop');", "msg(perfect ? 'Perfect grab!' : plan.kind !== 'around' ? 'Weak grab! Aim for the middle.' : d / reach < 0.45 ? 'Good grab\\u2026 hold on!' : 'Loose grab\\u2026 careful!'); SFX.play(perfect ? 'sparkle' : 'pop');")
rep("msg('Take it to the prize hole, then GRAB to drop!');", "msg('Take it to the prize hole, then DROP!');")
rep("aim.material.color.set(g2.char ? 0x7CEDE3 : 0xFFD84A);", "aim.material.color.set(!g2.char ? 0xFFD84A : g2.off < 0.2 ? 0x3BE36B : 0x7CEDE3);   // green: right over the middle, the best grab")
rep("body.grip = tipW.clone().sub(body.x);   // where the prongs hold it", "body.grip = tipW.clone().sub(body.x);   // where the prongs hold it\n              if (plan.kind === 'around') { var gy = body.half.y * 0.5; body.hup = gy - body.grip.y; body.grip.y = gy; }   // hugged from all sides: it hangs from above its middle, so it swings but doesn't turn over")
rep("var holdAt = new V3(pos.x, cy - TIP + 5, pos.z);", "var holdAt = new V3(pos.x, cy - TIP + 5 + (body.hup || 0), pos.z);")
# ---- winning
a = s.index("    function win() {"); b = s.index("    function startReset() {", a)
s = s[:a] + """    function win() {
      body.won = true; var now = Date.now(), q = body.prize, P = pool(), e = q ? q.e : P.filter(function (x) { return x.id === libSel; })[0], pts = q && q.gold ? 5 : 1, isNew = !!(e && !CLAWS.got[e.id]);
      if (now - (CLAWS.last || 0) > 2500) {   // one prize per round: quick repeats aren't counted
        CLAWS.last = now; CLAWS.total += pts; if (CLAWS.wk !== weekKey()) { CLAWS.wk = weekKey(); CLAWS.wn = 0; } CLAWS.wn += pts;
        if (e) CLAWS.got[e.id] = (+CLAWS.got[e.id] || 0) + 1;
        clawStore(); CLK.dirty = true; clkSave();
      }
      scoreEl.textContent = CLAWS.total; paintGot();
      var n = gotN(), all = P.length > 1 && n >= P.length;
      winTag.textContent = q && q.gold ? 'GOLDEN BOX! +5' : isNew ? 'NEW!' : ''; winTag.className = 'cwtag' + (q && q.gold ? ' gold' : '');
      winName.textContent = 'You got ' + (q ? nickOf(e) : (S.name && S.name.trim()) || (e ? nickOf(e) : S.title)) + '!';
      winTxt.textContent = P.length > 1 ? (isNew && all ? 'You caught them all!' : 'Caught ' + n + ' of ' + P.length) + ' \\u00b7 ' + CLAWS.wn + (CLAWS.wn === 1 ? ' catch' : ' catches') + ' this week' : CLAWS.total + ' in total \\u00b7 ' + CLAWS.wn + ' this week';
      winTiles.textContent = ''; if (P.length > 1 && P.length <= 24) P.forEach(function (x) { var t = el('i', 'cwt' + (CLAWS.got[x.id] ? '' : ' no') + (e && x.id === e.id ? ' now' : '')), im = el('img'); im.alt = ''; im.src = x.thumb || ''; t.appendChild(im); winTiles.appendChild(t); });
      confetti(); SFX.play('reward'); if (navigator.vibrate) try { navigator.vibrate([30, 40, 60]); } catch (er) {}
      msg('You got it! \\u{1F389}');
    }
    function startShow() {   // the catch comes up big in front of the view and turns around
      body.free = false; body.show = { s: performance.now() }; raysMesh().visible = true; raysMesh().material.color.set(body.prize && body.prize.gold ? 0xFFFFFF : 0xFFF6C8);
      winEl.hidden = false; winEl.classList.remove('pop'); void winEl.offsetWidth; winEl.classList.add('pop'); SFX.play('whoosh');
    }
    function showTick(now) {
      var t = (now - body.show.s) / 1000, se = stageEl(), wr = document.querySelector('.wrap.floatui'), w = se.clientWidth, h = se.clientHeight, cov = wr && !wr.classList.contains('panelhid') && w > 900 ? 432 : 0;
      var tn = Math.tan(camera.fov * Math.PI / 360), R = body.half.length(), d = 90, up = winEl.offsetHeight + (w < 700 ? 126 : 156), room = Math.max(120, h - up - 20), px = Math.min(room, (w - cov) * 0.8);
      var sc = (px * 0.5) / (h / 2) * d * tn / (R * 1.06), in0 = Math.min(1, t / 0.45), out = REDUCE_MOTION ? 1 : 1 + 2.2 * Math.pow(in0 - 1, 3) + 1.2 * Math.pow(in0 - 1, 2);
      var at = new V3(((w - cov) / 2 - w / 2) / (w / 2) * d * tn * camera.aspect, ((h / 2) - (20 + room / 2)) / (h / 2) * d * tn, -d);
      body.x.copy(at).applyMatrix4(camera.matrixWorld); body.g.scale.setScalar(Math.max(0.001, sc * out));
      body.q.copy(camera.quaternion).multiply(new THREE.Quaternion().setFromAxisAngle(new V3(1, 0, 0), 0.38)).multiply(new THREE.Quaternion().setFromAxisAngle(new V3(0, 1, 0), REDUCE_MOTION ? -0.35 : -0.35 + Math.PI * 2 * txStep(0.5, 2.5, t) + 0.16 * Math.sin(t * 2)));
      var ry = raysMesh(); ry.position.copy(at.setZ(-d * 1.25).multiply(new V3(1.25, 1.25, 1))).applyMatrix4(camera.matrixWorld); ry.quaternion.copy(camera.quaternion).multiply(new THREE.Quaternion().setFromAxisAngle(new V3(0, 0, 1), REDUCE_MOTION ? 0 : t * 0.5)); ry.scale.setScalar(R * sc * out * 3.6);
      if (t > 4) endRound();
    }
    function endRound() { if (!body) return; dropBody(); winEl.hidden = true; PRIZES.t = performance.now(); placeChar(); mbC = null; homing = true; buildChute(); buildSolids(); frameCam(); msg('The hole moved! Find it and GRAB!'); SFX.play('pop'); }
""" + s[b:]
rep("var rk = Math.min(1, (now - body.resetting.s) / 850)", "var rk = Math.min(1, (now - body.resetting.s) / 850)")
rep("slerp(new THREE.Quaternion(), re);", "slerp(body.q0 || new THREE.Quaternion(), re);")
rep("if (rk >= 1) { var wasWon = body.won; dropBody(); placeChar(); if (wasWon) { buildChute(); buildSolids(); frameCam(); msg('The hole moved! Find it and GRAB!'); } else msg('Move the claw, then GRAB!'); SFX.play('pop'); }", "if (rk >= 1) { dropBody(); placeChar(); msg('Try again! Aim for the middle.'); SFX.play('pop'); }\n        } else if (body.show) {\n          showTick(now);")
rep("if ((body.won && now - body.t0 > 1400) || body.rest > 1.4 || now - body.t0 > 7000 || body.x.y < CH.ground - 300) { setTimeout(startReset, body.won ? 900 : 300); body.free = false; }", "if (body.won) { if (!body.wt) body.wt = now; if (now - body.wt > 520) startShow(); }\n          else if (body.rest > 1.0 || now - body.t0 > 7000 || body.x.y < CH.ground - 300) { setTimeout(startReset, 300); body.free = false; }")
rep("document.getElementById('clawGo').disabled = !(st === 'idle' || st === 'carry') || !!(body && !body.attached);", "var showing = !!(body && body.show); document.getElementById('clawGo').disabled = !showing && (!(st === 'idle' || st === 'carry') || !!(body && !body.attached));")
rep("textContent = st === 'carry' ? 'DROP' : 'GRAB';", "textContent = showing ? 'NEXT' : st === 'carry' ? 'DROP' : 'GRAB';")
rep("      if (CH.glow) CH.glow.material.opacity", "      prizeTick(now);\n      if (CH.glow) CH.glow.material.opacity")
# ---- the view: zoom and slide together until the plate really sits above the controls
i0 = s.index("      for (i = 0; i < 80; i++) { look(); if (mx[0] - mn[0] <= rx - lx"); i1 = s.index("      camAnim = { p0: camera.position.clone(), t0: controls.target.clone(), p1: cam.position.clone()", i0)
s = s[:i0] + """      d = 900; look();   // from far away, so nothing is behind the view, then closer
      for (i = 0; i < 90; i++) {
        var halfH = d * Math.tan(cam.fov * Math.PI / 360), up = new V3(0, 1, 0).applyQuaternion(cam.quaternion), rt = new V3(1, 0, 0).applyQuaternion(cam.quaternion);
        var ey = (mn[1] + mx[1]) / 2 - (lo + hi) / 2, ex2 = (mn[0] + mx[0]) / 2 - (lx + rx) / 2, fill = Math.max((mx[0] - mn[0]) / (rx - lx), (mx[1] - mn[1]) / (hi - lo));
        if (fill <= 1 && fill > 0.97 && Math.abs(ey) < 0.01 && Math.abs(ex2) < 0.01) break;
        tgt.addScaledVector(up, ey * halfH * 0.8).addScaledVector(rt, ex2 * halfH * cam.aspect * 0.8); d *= Math.max(0.9, Math.min(1.1, 1 + (fill - 0.985) * 0.7)); look();
      }
""" + s[i1:]
rep("var want = new V3().addScaledVector(right, fx).addScaledVector(fwd, -fz); if (want.length() > 1) want.normalize();", "var want = new V3().addScaledVector(right, fx).addScaledVector(fwd, -fz); if (want.length() > 1) want.normalize();\n      if (homing) { if (want.length() > 0.1 || st !== 'idle' || Math.hypot(pos.x, pos.z) < 3) homing = false; else { want.set(-pos.x / 25, 0, -pos.z / 25); if (want.length() > 1) want.normalize(); } }   // back to the middle after a win")
rep("    var joy = { x: 0, y: 0 }, keys = {}", "    var homing = false, joy = { x: 0, y: 0 }, keys = {}")
# ---- on and off
rep("        C.on = true; buildChute(); buildSolids();", "        C.on = true; C.maxD = controls.maxDistance; controls.maxDistance = 5000; mbC = null; PRIZES.t = 0; buildChute(); buildSolids(); paintGot();")
rep("        C.on = false; st = 'off'; dropBody(); shrinkPlate();", "        C.on = false; st = 'off'; if (C.maxD) controls.maxDistance = C.maxD; dropBody(); PRIZES.list.slice().forEach(dropPrize); shrinkPlate();")
rep("    C.setOn = setOn;\n", "    C.setOn = setOn; C.prizes = PRIZES;\n")
open(p, 'w', encoding='utf-8').write(s)
