"""Claw game, step two (Dec 22, 2026): chrome claw like the campaign picture, and the 60-second challenge with its own leaderboard."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# ---- chrome claw (same joints and lengths as before, so it grabs exactly the same)
a = s.index("    var hub = new THREE.Mesh(new THREE.CylinderGeometry(7, 8, 7, 28), goldM);"); b = s.index("    rig.traverse(function (m) { if (m.isMesh) m.castShadow = true; });", a)
s = s[:a] + """    // chrome like the claw in the campaign picture: it mirrors a small painted sky, so it shines the same in any light
    var steelM = new THREE.MeshStandardMaterial({ color: 0xFFFFFF, metalness: 1, roughness: 0.13 }), steel2M = new THREE.MeshStandardMaterial({ color: col('#AEBBCB'), metalness: 1, roughness: 0.24 });
    (function () {
      var c = document.createElement('canvas'); c.width = 256; c.height = 128; var x = c.getContext('2d'), g = x.createLinearGradient(0, 0, 0, 128);
      [[0, '#FFFFFF'], [0.2, '#F4FAFF'], [0.36, '#B9D3EA'], [0.47, '#7F98B4'], [0.51, '#2B3B52'], [0.57, '#5E7590'], [0.72, '#C3D3E2'], [1, '#F1F6FA']].forEach(function (q) { g.addColorStop(q[0], q[1]); });
      x.fillStyle = g; x.fillRect(0, 0, 256, 128); x.fillStyle = 'rgba(255,255,255,.95)'; x.fillRect(38, 14, 34, 40); x.fillRect(158, 18, 22, 34); x.fillStyle = 'rgba(30,44,66,.55)'; x.fillRect(104, 40, 26, 46); x.fillRect(214, 36, 18, 50);
      var t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.encoding = THREE.sRGBEncoding;
      try { var pm = new THREE.PMREMGenerator(renderer), env = pm.fromEquirectangular(t).texture; steelM.envMap = steel2M.envMap = env; steelM.envMapIntensity = 1.15; steel2M.envMapIntensity = 1; pm.dispose(); } catch (e) {}
      t.dispose();
    })();
    function part(geo, mat, y) { var m = new THREE.Mesh(geo, mat); m.position.y = y; rig.add(m); return m; }
    part(new THREE.CylinderGeometry(6.6, 7.6, 3.4, 36), steelM, 1.2); part(new THREE.CylinderGeometry(7.9, 7.9, 1.5, 36), steel2M, 3.6); part(new THREE.CylinderGeometry(5.6, 6.4, 4.6, 36), steelM, 6.6);
    part(new THREE.TorusGeometry(6.7, 0.42, 10, 40).rotateX(Math.PI / 2), inkM, 4.55); part(new THREE.CylinderGeometry(4.4, 4.4, 1.2, 32), inkM, 9.4); part(new THREE.CylinderGeometry(2.6, 3.8, 5, 28), steelM, 12.4); part(new THREE.SphereGeometry(3, 24, 12), steel2M, -0.6);
    var prongs = [], armG = new THREE.CylinderGeometry(1.75, 1.35, 15, 18), tipG = new THREE.CylinderGeometry(1.35, 0.42, 10.4, 18), ballG = new THREE.SphereGeometry(1.95, 20, 14), pinG = new THREE.CylinderGeometry(1.05, 1.05, 4.5, 16);
    armG.scale(1, 1, 1.3); tipG.scale(1, 1, 1.3); armG.translate(0, -7.5, 0); tipG.translate(0, -5, 0); pinG.rotateX(Math.PI / 2);
    for (var i = 0; i < 3; i++) {
      var a = i * Math.PI * 2 / 3 + Math.PI / 6, pv = new THREE.Group();
      pv.position.set(Math.cos(a) * 5.5, 0.5, Math.sin(a) * 5.5); pv.rotation.set(0, -a, 0.5, 'YXZ');
      pv.add(new THREE.Mesh(armG, steelM)); pv.add(new THREE.Mesh(ballG, steel2M));
      var el2 = new THREE.Mesh(ballG, steel2M); el2.position.y = -15; pv.add(el2); var pin = new THREE.Mesh(pinG, inkM); pin.position.y = -15; pv.add(pin);
      var tip = new THREE.Group(); tip.position.y = -15; tip.rotation.z = -0.95; tip.add(new THREE.Mesh(tipG, steelM)); pv.add(tip);
      rig.add(pv); prongs.push(pv);
    }
""" + s[b:]
rep("cable.scale.y = 900 / SCL; cable.position.y = 10 + 450 / SCL;", "cable.scale.y = 900 / SCL; cable.position.y = 14 + 450 / SCL;")
# ---- page
rep('<button type="button" class="clawlb" id="clawGot">', '<button type="button" class="clawlb rush" id="clawRush" aria-label="60-second challenge" title="60-second challenge"><span class="bxe" data-bxi="stopwatch" aria-hidden="true"></span> <u>60 s</u></button><button type="button" class="clawlb" id="clawGot">')
rep('aria-hidden="true"></span> Caught <u id="clawGotN">0</u>', 'aria-hidden="true"></span> <span class="cgw">Caught</span> <u id="clawGotN">0</u>')
rep("    <div class=\"clawwin\" id=\"clawWin\"", """    <div class="clawhud" id="clawHud" hidden><span class="chtime"><i id="clawHudBar"></i><b id="clawHudT">60</b></span><span class="chn"><b id="clawHudN">0</b><small>caught</small></span></div>
    <div class="clawcount" id="clawCount" hidden aria-live="assertive"></div>
    <div class="clawend" id="clawEnd" hidden role="dialog" aria-label="60-second challenge result"><i class="cwtag" id="clawEndTag"></i><small>Time’s up!</small><b id="clawEndN"></b><span id="clawEndT"></span><div class="cebtns"><button type="button" class="go" id="clawAgain">Play again</button><button type="button" class="clawlb" id="clawEndLb"><span class="bxe" data-bxi="trophy" aria-hidden="true"></span> Leaderboard</button><button type="button" class="clawlb" id="clawDone">Done</button></div></div>
    <div class="clawwin" id="clawWin\"""")
rep(".clawbtns { display: flex; flex-wrap: nowrap !important; }", """.clawlb.rush { background: linear-gradient(180deg, #7FF0B0, #22B85A); } .clawlb.rush.stop { background: linear-gradient(180deg, #FF9A9A, #E5484D); color: #FFFFFF; }
body.clawrush #clawGot, body.clawrush #clawLb { display: none; }
.clawhud { position: absolute; z-index: 9; top: 14px; left: 50%; transform: translateX(-50%); display: flex; align-items: center; gap: 10px; padding: 7px 10px; border: 4px solid var(--ink-dark); border-radius: 20px; background: linear-gradient(180deg, #E8EEF0, #AEB9BC); box-shadow: inset 0 3px 0 rgba(255,255,255,.6), 0 5px 0 var(--ink-dark); pointer-events: none; }
.clawhud[hidden], .clawend[hidden], .clawcount[hidden] { display: none; }
.wrap.floatui:not(.panelhid) .clawhud, .wrap.floatui:not(.panelhid) .clawcount, .wrap.floatui:not(.panelhid) .clawend { left: calc((100% - 432px) / 2); }
.chtime { position: relative; width: 190px; height: 44px; border: 3px solid var(--ink-dark); border-radius: 13px; background: #0B3B38; overflow: hidden; } .chtime i { position: absolute; inset: 0; transform-origin: 0 50%; background: linear-gradient(180deg, #FFF09A, #FFD23A 45%, #F0A800); }
.chtime b { position: absolute; inset: 0; display: grid; place-items: center; font: 400 28px "Lilita One", sans-serif; color: #FFFFFF; -webkit-text-stroke: 5px var(--ink-dark); paint-order: stroke fill; }
.clawhud.low .chtime i { background: linear-gradient(180deg, #FF9A9A, #E5484D); } .clawhud.low .chtime b { animation: chBeat 1s infinite; } @keyframes chBeat { 0% { transform: scale(1.25); } 40% { transform: none; } }
.chn { display: grid; justify-items: center; min-width: 54px; } .chn b { font: 400 30px/1 "Lilita One", sans-serif; color: #FFD84A; -webkit-text-stroke: 5px var(--ink-dark); paint-order: stroke fill; } .chn small { font: 800 11px "Figtree", sans-serif; color: var(--ink-dark); } .chn.bump b { animation: clawTile .4s cubic-bezier(.2,1.8,.4,1); }
.clawcount { position: absolute; z-index: 9; left: 50%; top: 38%; transform: translate(-50%, -50%); font: 400 120px "Lilita One", sans-serif; color: #FFE14D; -webkit-text-stroke: 18px var(--ink-dark); paint-order: stroke fill; pointer-events: none; } .clawcount.pop { animation: clawPop2 .45s cubic-bezier(.2,1.6,.4,1); } @keyframes clawPop2 { from { transform: translate(-50%, -50%) scale(2); opacity: 0; } }
.clawend { position: absolute; z-index: 10; left: 50%; top: 45%; transform: translate(-50%, -50%); display: grid; justify-items: center; gap: 6px; width: min(360px, calc(100% - 28px)); box-sizing: border-box; padding: 22px 18px 18px; border: 4px solid var(--ink-dark); border-radius: 24px; background: linear-gradient(180deg, #FFF09A 0%, #FFD84A 47%, #F7B500 53%, #E99E00 100%); box-shadow: inset 0 3px 0 rgba(255,255,255,.55), 0 7px 0 var(--ink-dark), 0 26px 40px -12px rgba(0,0,0,.65); text-align: center; color: var(--ink-dark); }
.clawend > small { font: 400 20px "Lilita One", sans-serif; } .clawend > b { font: 400 38px/1.05 "Lilita One", sans-serif; color: #FFFFFF; -webkit-text-stroke: 7px var(--ink-dark); paint-order: stroke fill; } .clawend > span { font: 700 15px "Figtree", sans-serif; }
.cebtns { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-top: 8px; } .cebtns .go { flex: 1 0 100%; margin: 0; } .cebtns .clawlb { padding: 7px 14px; font-size: 14px; }
@media (max-width: 640px) { .chtime { width: 140px; height: 38px; } .clawcount { font-size: 90px; } .clawlb { padding: 3px 7px; } .cgw { display: none !important; } .clawbtns { gap: 5px !important; } .lb2game { padding: 6px !important; gap: 6px !important; } .lb2game i { width: 30px !important; height: 30px !important; } .lb2game b { font-size: 15px !important; } }
.clawbtns { display: flex; flex-wrap: nowrap !important; }""")
# ---- the challenge
rep("    function win() {\n", r"""    // ---- 60-second challenge: a faster claw, a hole that stays put, no pause after a catch
    var RUSH = { phase: '', left: 0, n: 0, cd: 0, last: -1 }, hud = document.getElementById('clawHud'), hudT = document.getElementById('clawHudT'), hudB = document.getElementById('clawHudBar'), hudN = document.getElementById('clawHudN'), cntEl = document.getElementById('clawCount'), endEl = document.getElementById('clawEnd'), rushB = document.getElementById('clawRush');
    function fast() { return RUSH.phase === 'run' || RUSH.phase === 'last'; }
    function rushPaint() { var t = Math.max(0, Math.ceil(RUSH.left)); hudT.textContent = t; hudB.style.transform = 'scaleX(' + Math.max(0, RUSH.left / 60).toFixed(4) + ')'; hud.classList.toggle('low', RUSH.phase === 'run' && t <= 10); hudN.textContent = RUSH.n; }
    function count(t) { cntEl.textContent = t; cntEl.hidden = false; cntEl.classList.remove('pop'); void cntEl.offsetWidth; cntEl.classList.add('pop'); }
    function rushStart() {
      endEl.hidden = true; if (body && body.show) endRound(); else if (body) { dropBody(); placeChar(); }
      grip = null; plan = null; angGoal = OPEN; homing = false; st = 'enter';
      RUSH.phase = 'count'; RUSH.cd = 3.2; RUSH.last = 4; RUSH.left = 60; RUSH.n = 0; hud.hidden = false; rushPaint(); document.body.classList.add('clawrush');
      rushB.classList.add('stop'); rushB.querySelector('u').textContent = 'Stop'; rushB.setAttribute('aria-label', 'Stop the challenge'); msg('Get ready…'); rushB.blur();
    }
    function rushOff() {
      RUSH.phase = ''; hud.hidden = true; cntEl.hidden = true; document.body.classList.remove('clawrush');
      rushB.classList.remove('stop'); rushB.querySelector('u').textContent = '60 s'; rushB.setAttribute('aria-label', '60-second challenge');
    }
    function rushEnd() {
      var n = RUSH.n, old = +CLAWS.rb || 0, best = n > old, wk = weekKey(); rushOff(); if (body) { dropBody(); placeChar(); } grip = null; angGoal = OPEN; if (st !== 'idle') st = 'enter';
      if (CLAWS.rw !== wk) { CLAWS.rw = wk; CLAWS.rwn = 0; } CLAWS.rwn = Math.max(+CLAWS.rwn || 0, n); if (best) CLAWS.rb = n; clawStore(); CLK.dirty = true; clkSave();
      document.getElementById('clawEndTag').textContent = best ? 'NEW BEST!' : ''; document.getElementById('clawEndN').textContent = 'You caught ' + n + '!';
      document.getElementById('clawEndT').textContent = best ? (old ? 'Your old best was ' + old + '.' : 'Your first score. Can you beat it?') : n === old && n ? 'Same as your best. One more to beat it!' : 'Your best is ' + old + '. ' + (n ? 'Try again!' : 'Aim for the middle of the box.');
      endEl.hidden = false; endEl.classList.remove('pop'); document.getElementById('clawAgain').focus(); if (best) confetti(); SFX.play(best ? 'reward' : 'pop'); msg('Move the claw, then GRAB!');
    }
    function rushTick(dt) {   // counts game time, so a slow computer doesn't lose seconds
      if (!RUSH.phase) return;
      if (RUSH.phase === 'count') {
        RUSH.cd -= dt; var k = Math.ceil(RUSH.cd); if (k !== RUSH.last && k > 0 && k <= 3) { RUSH.last = k; count(k); SFX.play('click'); }
        if (RUSH.cd <= 0) { RUSH.phase = 'run'; RUSH.last = 99; count('GO!'); SFX.play('sparkle'); msg('Catch as many as you can!'); setTimeout(function () { if (RUSH.phase !== 'count') cntEl.hidden = true; }, 650); }
        return;
      }
      if (RUSH.phase === 'run') {
        RUSH.left -= dt; var s2 = Math.ceil(RUSH.left); if (s2 !== RUSH.last) { RUSH.last = s2; if (s2 <= 5 && s2 > 0) SFX.play('tap'); } rushPaint();
        if (RUSH.left <= 0) { RUSH.left = 0; RUSH.phase = 'last'; RUSH.cd = 1.4; rushPaint(); msg('Time’s up!'); }
      } else { RUSH.cd -= dt; if (RUSH.cd <= 0 || !body || !(body.free || body.won)) rushEnd(); }   // a box already falling still counts
    }
    function rushCatch() {   // straight on to the next one
      dropBody(); placeChar(); mbC = null; PRIZES.t = 0; if (RUSH.phase === 'run') msg('Next one!');
    }
    rushB.addEventListener('click', function () { if (RUSH.phase) { rushOff(); if (body) { dropBody(); placeChar(); } grip = null; angGoal = OPEN; st = 'enter'; msg('Move the claw, then GRAB!'); } else rushStart(); });
    document.getElementById('clawAgain').addEventListener('click', rushStart);
    document.getElementById('clawDone').addEventListener('click', function () { endEl.hidden = true; });
    document.getElementById('clawEndLb').addEventListener('click', function () { openLeaderboard('rush'); });
    function win() {
""")
rep("if (now - (CLAWS.last || 0) > 2500) {", "if (now - (CLAWS.last || 0) > (fast() ? 500 : 2500)) { if (fast()) RUSH.n += pts;")
rep("      confetti(); SFX.play('reward'); if (navigator.vibrate)", "      if (fast()) { rushPaint(); var hn = hudN.parentNode; hn.classList.remove('bump'); void hn.offsetWidth; hn.classList.add('bump'); SFX.play(pts > 1 ? 'reward' : 'sparkle'); if (pts > 1) confetti(); msg(pts > 1 ? 'Golden box! +5' : '+1!'); return; }\n      confetti(); SFX.play('reward'); if (navigator.vibrate)")
rep("if (now - body.wt > 520) startShow(); }", "if (fast()) { if (now - body.wt > 160) rushCatch(); } else if (now - body.wt > 520) startShow(); }")
rep("else if (body.rest > 1.0 || now - body.t0 > 7000", "else if (body.rest > (fast() ? 0.25 : 1.0) || now - body.t0 > (fast() ? 1800 : 7000)")
rep("{ setTimeout(startReset, 300); body.free = false; }", "{ if (fast()) startReset(); else setTimeout(startReset, 300); if (body) body.free = false; }")
rep("(now - body.resetting.s) / 850)", "(now - body.resetting.s) / (fast() ? 380 : 850))")
rep("canMove ? 62 : 0), Math.min(1, dt * 8));", "RUSH.phase === 'count' || RUSH.phase === 'last' || !canMove ? 0 : fast() ? 118 : 62), Math.min(1, dt * (fast() ? 12 : 8)));")
rep("cy -= 48 * dt;", "cy -= (fast() ? 135 : 48) * dt;")
rep("if (now - t0 > 520) {", "if (now - t0 > (fast() ? 230 : 520)) {")
rep("cy += 40 * dt;", "cy += (fast() ? 125 : 40) * dt;")
rep("(angGoal - ang) * Math.min(1, dt * 9)", "(angGoal - ang) * Math.min(1, dt * (fast() ? 18 : 9))")
rep("now - PRIZES.t > 420 &&", "now - PRIZES.t > (fast() ? 60 : 420) &&")
rep("      // move: joystick and keys, relative to the camera", "      rushTick(dt);\n      // move: joystick and keys, relative to the camera")
rep("    function grab() {\n", "    function grab() {\n      if (RUSH.phase === 'count' || RUSH.phase === 'last' || !endEl.hidden) return;\n")
rep("document.getElementById('clawGo').disabled = !showing && (", "document.getElementById('clawGo').disabled = RUSH.phase === 'count' || RUSH.phase === 'last' || !endEl.hidden || !showing && (")
rep("if (k === ' ' || k === 'enter') { e.preventDefault();", "if ((k === ' ' || k === 'enter') && !endEl.hidden) return;   // the result card's buttons\n      if (k === ' ' || k === 'enter') { e.preventDefault();")
rep("        C.on = false; st = 'off';", "        rushOff(); endEl.hidden = true; C.on = false; st = 'off';")
rep("C.setOn = setOn; C.prizes = PRIZES;", "C.setOn = setOn; C.prizes = PRIZES; C.rush = RUSH; RUSH.start = rushStart;")
rep("hi = 0.84, lx = -0.86", "hi = 0.72, lx = -0.86")   # room for the timer
# ---- saving
rep("got: CLAWS.got || {} } });", "got: CLAWS.got || {}, rb: +CLAWS.rb || 0, rw: CLAWS.rw || '', rwn: +CLAWS.rwn || 0 } });")
rep("        if (cw && +cw.total > CLAWS.total)", "        if (cw && +cw.rb) { CLAWS.rb = Math.max(+CLAWS.rb || 0, +cw.rb); if (cw.rw === weekKey()) { CLAWS.rwn = Math.max(CLAWS.rw === cw.rw ? +CLAWS.rwn || 0 : 0, +cw.rwn || 0); CLAWS.rw = cw.rw; } clawStore(); }\n        if (cw && +cw.total > CLAWS.total)")
# ---- leaderboard
rep("var state = { game: start === 'clicks' ? 'clicks' : 'claw',", "var state = { game: start === 'clicks' || start === 'rush' ? start : 'claw',")
rep("s: 'Catches', one: 'catch', many: 'catches' }, clicks:", "s: 'Catches', one: 'catch', many: 'catches' }, rush: { ic: '\\u23F1\\uFE0F', t: '60 seconds', s: 'Best score', one: 'catch', many: 'catches' }, clicks:")
rep("state.when = k === 'claw' ? 'week' : 'today'; draw();", "state.when = k !== 'clicks' ? 'week' : 'today'; draw();")
rep("(state.game === 'claw' ? [['week', 'This week']", "(state.game !== 'clicks' ? [['week', 'This week']")
rep("          else v = state.when === 'today' ?", "          else if (state.game === 'rush') v = !r.claw ? 0 : state.when === 'week' ? (r.claw.rw === wk ? +r.claw.rwn || 0 : 0) : +r.claw.rb || 0;\n          else v = state.when === 'today' ?")
rep("else tip = state.game === 'claw' ?", "else tip = state.game === 'rush' ? 'Play the 60-second challenge to join.' : state.game === 'claw' ?")
rep("        if (state.game === 'claw') {\n          var play", "        if (state.game !== 'clicks') {\n          var play")
rep("wn: CLAWS.wk === weekKey() ? CLAWS.wn : 0 }; } });", "wn: CLAWS.wk === weekKey() ? CLAWS.wn : 0, rb: +CLAWS.rb || 0, rw: CLAWS.rw || '', rwn: +CLAWS.rwn || 0 }; } });")
rep(".lb2games { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }", ".lb2games { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }")
open(p, 'w', encoding='utf-8').write(s)
