"""Card reveal animation after redeeming a code (game-style: fly in, glow, flash, flip, rays, Founder stamp).
python3 patch_cardfx.py in.html out.html"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('expected %d of %r, found %d' % (n, a[:80], s.count(a)))
    s = s.replace(a, b)

# ---- sounds: whoosh, sparkle, stamp
rep("      else if (kind === 'reward') [523, 659, 784, 1047].forEach(function (f, i) { tone(f, i * 0.09, 0.22, 'triangle', 0.11); });\n    }",
    """      else if (kind === 'reward') [523, 659, 784, 1047].forEach(function (f, i) { tone(f, i * 0.09, 0.22, 'triangle', 0.11); });
      else if (kind === 'whoosh') {   // filtered noise sweeping up
        var c = ac(); if (!c) return; var t = c.currentTime, s = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain();
        s.buffer = noiseOf(c); s.loop = true; f.type = 'bandpass'; f.Q.value = 1.2; f.frequency.setValueAtTime(350, t); f.frequency.exponentialRampToValueAtTime(2600, t + 0.38);
        g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.22, t + 0.12); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.45);
        s.connect(f); f.connect(g); g.connect(c.destination); s.start(t); s.stop(t + 0.5);
      }
      else if (kind === 'sparkle') { ping(2093, 0, 0.3, 0.05); ping(2637, 0.07, 0.3, 0.045); ping(3136, 0.14, 0.35, 0.045); ping(4186, 0.22, 0.4, 0.035); }
      else if (kind === 'stamp') { burst(0, 0.1, 'lowpass', 220, 1, 0.6); tone(98, 0, 0.18, 'sine', 0.16); }
    }""")

# ---- the reveal itself (next to the Membership card code)
JS = r"""
  // ---------- card reveal: plays after a code is redeemed (full) and when the license card is shown again (short) ----------
  // o: { kind: 'maker'|'commercial', img: dataURL of the license card (commercial), name, end, lic, founder, title, sub, short, from: element, to: element, download: fn }
  function cardReveal(o) {
    var old = document.getElementById('cfx'); if (old) old.remove();
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches, T = [], done = false;
    function at(ms, f) { T.push(setTimeout(f, reduce ? 0 : ms)); }
    var root = el('div', 'cfx' + (o.short ? ' short' : '') + (reduce ? ' still' : '')); root.id = 'cfx';
    root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-label', o.title || 'Your card');
    var dim = el('div', 'cfx-dim'), stage = el('div', 'cfx-stage'), title = el('b', 'cfx-title'), wrap = el('div', 'cfx-wrap');
    var rays = el('i', 'cfx-rays'), ring = el('i', 'cfx-ring'), ring2 = el('i', 'cfx-ring r2'), card = el('div', 'cfx-card'), flash = el('i', 'cfx-flash');
    var backF = el('div', 'cfx-face cfx-back'), front = el('div', 'cfx-face cfx-front'), burst = el('div', 'cfx-burst'), twk = el('div', 'cfx-twinkle');
    var sub = el('small', 'cfx-sub'), btns = el('div', 'cfx-btns');
    var lg = document.querySelector('.brandlogo');
    if (lg && lg.src) { var bl = el('img'); bl.alt = ''; bl.src = lg.src; backF.appendChild(bl); }
    backF.appendChild(el('span', 'cfx-q', '?'));
    if (o.img) { var fi = el('img'); fi.alt = o.title || 'Your license card'; fi.src = o.img; front.appendChild(fi); front.classList.add('img'); }
    else {   // the Maker pass card, drawn in the page
      front.classList.add('maker');
      var top = el('div', 'cfx-mtop'); if (lg && lg.src) { var ml = el('img'); ml.alt = 'Boxedables'; ml.src = lg.src; top.appendChild(ml); }
      top.appendChild(el('span', 'cfx-mtag', o.kind === 'commercial' ? 'COMMERCIAL PASS' : 'MAKER PASS')); front.appendChild(top);
      var pan = el('div', 'cfx-mpanel'); pan.appendChild(el('small', '', 'PASS HOLDER')); pan.appendChild(el('b', '', o.name || 'Boxedables member'));
      pan.appendChild(el('span', '', 'Valid until ' + fmtDay(o.end))); front.appendChild(pan);
    }
    card.appendChild(backF); card.appendChild(front);
    var stamp = el('span', 'cfx-stamp', '★ Founder');
    wrap.appendChild(rays); wrap.appendChild(ring); wrap.appendChild(ring2); wrap.appendChild(card); wrap.appendChild(flash); wrap.appendChild(burst); wrap.appendChild(twk);
    if (o.founder) { wrap.appendChild(stamp); wrap.classList.add('hasf'); }
    stage.appendChild(title); stage.appendChild(wrap); stage.appendChild(sub); stage.appendChild(btns);
    root.appendChild(dim); root.appendChild(stage); document.body.appendChild(root);
    // size: as big as fits, business-card shape
    var cw = Math.max(240, Math.min(520, window.innerWidth * 0.86, (window.innerHeight - 250) * 1.75));
    root.style.setProperty('--cw', cw + 'px'); root.style.setProperty('--ch', (cw / 1.75) + 'px');
    // where it flies in from and back to
    function vec(elm) { if (!elm || !elm.getBoundingClientRect) return null; var r = elm.getBoundingClientRect(), w = wrap.getBoundingClientRect(); if (!r.width) return null; return [r.left + r.width / 2 - (w.left + w.width / 2), r.top + r.height / 2 - (w.top + w.height / 2)]; }
    var v0 = vec(o.from) || [0, window.innerHeight * 0.45]; wrap.style.setProperty('--fx', v0[0] + 'px'); wrap.style.setProperty('--fy', v0[1] + 'px');
    function spray(n, big) {   // stars flying out from behind the card
      for (var i = 0; i < n; i++) {
        var a = Math.random() * Math.PI * 2, d = (big ? 0.62 : 0.45) * cw + Math.random() * cw * 0.35, st = el('i', 'cfx-star' + (i % 3 ? '' : ' w'));
        st.style.setProperty('--tx', Math.cos(a) * d + 'px'); st.style.setProperty('--ty', Math.sin(a) * d * 0.8 + 'px'); st.style.setProperty('--s', (0.6 + Math.random() * 0.9).toFixed(2));
        st.style.animationDelay = (Math.random() * 0.12).toFixed(2) + 's'; burst.appendChild(st);
      }
      setTimeout(function () { burst.textContent = ''; }, 1400);
    }
    function twinkles() {
      for (var i = 0; i < 9; i++) { var t = el('i', 'cfx-tw'); t.style.left = (Math.random() * 120 - 10) + '%'; t.style.top = (Math.random() * 130 - 15) + '%'; t.style.animationDelay = (Math.random() * 2).toFixed(2) + 's'; t.style.setProperty('--s', (0.5 + Math.random() * 0.8).toFixed(2)); twk.appendChild(t); }
    }
    function snd(k) { try { SFX.play(k); } catch (e) {} }
    function finish() {
      if (done) return; done = true; T.forEach(clearTimeout); document.removeEventListener('keydown', onKey, true);
      var v1 = vec(o.to);
      if (v1 && !reduce) { wrap.style.setProperty('--ex', v1[0] + 'px'); wrap.style.setProperty('--ey', v1[1] + 'px'); root.classList.add('out'); snd('whoosh'); setTimeout(function () { root.remove(); }, 520); }
      else { root.classList.add('fade'); setTimeout(function () { root.remove(); }, 260); }
      if (o.onClose) try { o.onClose(); } catch (e) {}
    }
    function onKey(e) { if (e.key === 'Escape') { e.stopPropagation(); e.preventDefault(); finish(); } }
    document.addEventListener('keydown', onKey, true);
    dim.addEventListener('click', function () { if (root.classList.contains('ready')) finish(); });
    function showButtons() {
      root.classList.add('ready');
      if (o.download) { var d1 = el('button', 'cfx-btn', 'Download card'); d1.type = 'button'; d1.addEventListener('click', function () { o.download(d1); }); btns.appendChild(d1); }
      var ok = el('button', 'cfx-btn cfx-ok', o.short ? 'Close' : 'Awesome!'); ok.type = 'button'; ok.addEventListener('click', finish); btns.appendChild(ok); ok.focus();
    }
    if (o.short) {
      root.classList.add('in', 'quick'); title.textContent = o.title || ''; sub.textContent = o.sub || '';
      at(30, function () { flash.classList.add('on'); snd('pop'); });
      at(180, function () { card.classList.add('flip'); rays.classList.add('on'); spray(10, false); snd('sparkle'); });
      at(520, function () { root.classList.add('shown'); twinkles(); showButtons(); });
      return;
    }
    // full: fly in, glow twice, flash, flip and burst, then the Founder stamp
    title.textContent = 'Unlocking your pass…';
    at(20, function () { root.classList.add('in'); snd('whoosh'); });
    at(650, function () { ring.classList.add('on'); card.classList.add('glow'); snd('pop'); });
    at(1150, function () { ring2.classList.add('on'); snd('pop'); });
    at(1650, function () { flash.classList.add('on'); card.classList.remove('glow'); });
    at(1800, function () { card.classList.add('flip'); rays.classList.add('on'); spray(16, true); snd('reward'); title.textContent = o.title || ''; title.classList.add('pop'); });
    at(2200, function () { root.classList.add('shown'); sub.textContent = o.sub || ''; twinkles(); snd('sparkle'); });
    if (o.founder) at(2750, function () { stamp.classList.add('on'); snd('stamp'); wrap.classList.add('shake'); setTimeout(function () { spray(8, false); }, 120); sub.textContent = (o.sub ? o.sub + ' ' : '') + 'Founder bonus: thanks for backing the campaign!'; });
    at(o.founder ? 3250 : 2600, showButtons);
  }
  // build the right card for this pass and play the reveal
  function revealPass(p, opt) {
    opt = opt || {};
    var meP = USR && USR.me ? USR.me().catch(function () { return null; }) : Promise.resolve(null);
    var shopP = p.lic ? DBX.collection('licenses').doc(p.lic).get().then(function (s) { return s.exists ? s.data().shop || '' : ''; }, function () { return ''; }) : Promise.resolve('');
    return Promise.all([meP, shopP]).then(function (r) {
      var name = (r[0] && r[0].name) || '', shop = opt.shop || r[1] || name || 'My shop';
      var o = { kind: p.type, name: name, end: p.end, lic: p.lic, founder: !!p.founder && !opt.short, short: !!opt.short, from: opt.from, to: opt.to, onClose: opt.onClose };
      if (p.type === 'commercial') {
        o.title = opt.short ? 'Your license card' : 'You’re an official seller!';
        o.sub = 'License ' + p.lic + ' · valid until ' + fmtDay(p.end) + '.';
        return (opt.canvas ? Promise.resolve(opt.canvas) : licenseCanvas(p, shop, name)).then(function (c) {
          o.img = c.toDataURL('image/png');
          o.download = opt.download || (downloads ? function (btn) {
            btn.disabled = true;
            c.toBlob(function (blob) { downloads.save({ filename: 'Boxedables-license-' + p.lic + '.png', data: blob }).then(function () { btn.textContent = 'Saved!'; }, function () { btn.disabled = false; }); }, 'image/png');
          } : null);
          cardReveal(o);
        }, function () { cardReveal(o); });
      }
      o.title = 'Welcome, Maker!'; o.sub = 'Your Maker pass is on until ' + fmtDay(p.end) + '. Every character you download stays yours.';
      cardReveal(o);
    });
  }
"""
rep('  // "Check a license": type the BXC- number from a seller', JS + '  // "Check a license": type the BXC- number from a seller')

# ---- play it after redeeming (instead of the plain confetti) ...
rep("        try { confetti(); SFX.play('reward'); } catch (e) {}\n        if (CHAT.loaded) chatRender();",
    "        try { revealPass(r.p, { from: go, to: document.getElementById('btnAccount') }).catch(function () { confetti(); SFX.play('reward'); }); } catch (e) { try { confetti(); SFX.play('reward'); } catch (e2) {} }\n        if (CHAT.loaded) chatRender();")
# ... and a short one when the license card is shown again
rep("          prev.appendChild(el('small', '', 'The PDF prints at 89 × 51 mm, the size of a business card. The image is for sharing online.'));",
    "          prev.appendChild(el('small', '', 'The PDF prints at 89 × 51 mm, the size of a business card. The image is for sharing online.'));\n          if (showCard.replay) { showCard.replay = false; try { revealPass(d, { short: true, canvas: c, to: im, download: function () { dl.click(); } }); } catch (e) {} }")
rep("cardB.textContent = 'Hide license card'; showCard(); });", "cardB.textContent = 'Hide license card'; showCard.replay = true; showCard(); });")

# ---- styles
CSS = r"""
/* card reveal */
.cfx { position: fixed; inset: 0; z-index: 80; display: grid; place-items: center; font-family: "Figtree", sans-serif; }
.cfx-dim { position: absolute; inset: 0; background: radial-gradient(70% 60% at 50% 45%, rgba(12, 60, 70, .78), rgba(2, 16, 22, .92)); opacity: 0; transition: opacity .35s; }
.cfx.in .cfx-dim { opacity: 1; }
.cfx-stage { position: relative; display: flex; flex-direction: column; align-items: center; gap: 18px; padding: 16px; max-width: 100vw; text-align: center; }
.cfx-title { font: 400 clamp(24px, 5vw, 40px)/1.1 "Lilita One", "Fredoka", sans-serif; color: #FFFFFF; -webkit-text-stroke: 6px #0B3B38; paint-order: stroke fill; text-shadow: 0 4px 0 #0B3B38; min-height: 1.1em; opacity: 0; transition: opacity .3s; }
.cfx.in .cfx-title { opacity: 1; }
.cfx-title.pop { animation: cfxPop .5s cubic-bezier(.3, 1.6, .5, 1); color: #FFD84A; }
.cfx-wrap { position: relative; width: var(--cw); height: var(--ch); perspective: 1400px; transform: translate(var(--fx), var(--fy)) scale(.12) rotate(-18deg); opacity: 0; }
.cfx.in .cfx-wrap { animation: cfxFly .6s cubic-bezier(.2, 1.25, .4, 1) forwards; }
.cfx.quick .cfx-wrap { animation: cfxQuick .28s ease-out forwards; }
.cfx-wrap.shake { animation: cfxShake .35s ease !important; opacity: 1; transform: none; }
.cfx.out .cfx-wrap { animation: cfxAway .5s cubic-bezier(.5, 0, .8, .4) forwards !important; }
.cfx.out .cfx-dim, .cfx.out .cfx-title, .cfx.out .cfx-sub, .cfx.out .cfx-btns, .cfx.fade { opacity: 0 !important; transition: opacity .3s; }
.cfx-card { position: absolute; inset: 0; transform-style: preserve-3d; transition: transform .6s cubic-bezier(.3, 1.4, .5, 1); }
.cfx-card.flip { transform: rotateY(180deg); }
.cfx-card.glow .cfx-back { box-shadow: 0 0 0 4px #FFFFFF, 0 0 40px 10px rgba(130, 255, 240, .9), 0 10px 0 #0B3B38; animation: cfxPulse .5s ease-in-out infinite alternate; }
.cfx-face { position: absolute; inset: 0; border-radius: calc(var(--cw) * .045); border: 5px solid #0B3B38; box-shadow: 0 10px 0 #0B3B38, 0 24px 50px -12px rgba(0, 0, 0, .7); overflow: hidden; backface-visibility: hidden; -webkit-backface-visibility: hidden; box-sizing: border-box; }
.cfx-back { display: grid; place-items: center; background: radial-gradient(circle, rgba(255,255,255,.14) 0 3px, transparent 3.5px) 0 0 / 22px 22px, radial-gradient(90% 90% at 50% 35%, #5EE0D4 0%, #01A096 55%, #017E77 100%); }
.cfx-back img { width: 62%; filter: drop-shadow(0 4px 0 #0B3B38); }
.cfx-q { position: absolute; right: 6%; bottom: 4%; font: 400 calc(var(--cw) * .12) "Lilita One", sans-serif; color: #FFD84A; -webkit-text-stroke: 5px #0B3B38; paint-order: stroke fill; transform: rotate(12deg); }
.cfx-front { transform: rotateY(180deg); background: #FFFFFF; }
.cfx-front.img { border: 0; background: transparent; box-shadow: 0 10px 0 rgba(11, 59, 56, .85), 0 24px 50px -12px rgba(0, 0, 0, .7); }
.cfx-front.img img { width: 100%; height: 100%; display: block; }
.cfx-front.maker { display: flex; flex-direction: column; gap: 4%; padding: 5% 5.5%; font-size: calc(var(--cw) / 26); background: radial-gradient(circle, rgba(255,255,255,.1) 0 3px, transparent 3.5px) 0 0 / 22px 22px, linear-gradient(180deg, #5EE0D4 0%, #01A096 50%, #017E77 100%); text-align: left; }
.cfx-mtop { display: flex; align-items: center; justify-content: space-between; gap: 4%; }
.cfx-mtop img { height: auto; max-height: 2.2em; max-width: 48%; filter: drop-shadow(0 3px 0 #0B3B38); }
.cfx-mtag { flex: none; font: 400 .85em "Lilita One", sans-serif; padding: .35em .8em; border-radius: 999px; border: 3px solid #0B3B38; background: linear-gradient(180deg, #FFF09A 0%, #FFD84A 47%, #F7B500 53%, #E99E00 100%); color: #0B3B38; box-shadow: 0 3px 0 #0B3B38; white-space: nowrap; }
.cfx-mpanel { flex: 1; display: flex; flex-direction: column; justify-content: center; gap: .25em; padding: 0 5%; border-radius: .9em; border: 4px solid #0B3B38; background: #FFFFFF; box-shadow: 0 5px 0 #0B3B38; min-height: 0; }
.cfx-mpanel small { font-weight: 800; font-size: .7em; color: #01948C; letter-spacing: .04em; }
.cfx-mpanel b { font: 400 1.9em/1.05 "Lilita One", sans-serif; color: #10302D; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.cfx-mpanel span { font-weight: 700; font-size: .78em; color: #4A6B86; }
.cfx-wrap.hasf { margin-bottom: calc(var(--ch) * .14); }
.cfx-flash { position: absolute; inset: 0; border-radius: calc(var(--cw) * .045); background: #FFFFFF; opacity: 0; pointer-events: none; }
.cfx-flash.on { animation: cfxFlash .45s ease-out; }
.cfx-rays { position: absolute; left: 50%; top: 50%; width: calc(var(--cw) * 2.4); height: calc(var(--cw) * 2.4); margin: calc(var(--cw) * -1.2) 0 0 calc(var(--cw) * -1.2); border-radius: 50%; pointer-events: none; opacity: 0; transform: scale(.4);
  background: repeating-conic-gradient(from 0deg, rgba(255, 232, 140, .42) 0deg 8deg, rgba(255, 255, 255, 0) 8deg 20deg); -webkit-mask: radial-gradient(circle, #000 0 18%, transparent 62%); mask: radial-gradient(circle, #000 0 18%, transparent 62%); transition: opacity .4s, transform .6s cubic-bezier(.2, 1.3, .4, 1); }
.cfx-rays.on { opacity: 1; transform: scale(1); animation: cfxSpin 14s linear infinite; }
.cfx-ring { position: absolute; left: 50%; top: 50%; width: calc(var(--cw) * 1.05); height: calc(var(--cw) * 1.05); margin: calc(var(--cw) * -.525) 0 0 calc(var(--cw) * -.525); border-radius: 50%; pointer-events: none; opacity: 0;
  background: radial-gradient(circle, transparent 52%, rgba(120, 255, 235, .95) 58%, rgba(255, 255, 255, .9) 61%, rgba(120, 255, 235, .5) 66%, transparent 72%); }
.cfx-ring.r2 { background: radial-gradient(circle, transparent 52%, rgba(255, 216, 74, .95) 58%, rgba(255, 255, 255, .9) 61%, rgba(255, 216, 74, .5) 66%, transparent 72%); }
.cfx-ring.on { animation: cfxRing .7s ease-out; }
.cfx-burst, .cfx-twinkle { position: absolute; inset: 0; pointer-events: none; }
.cfx-star, .cfx-tw { position: absolute; left: 50%; top: 50%; width: 22px; height: 22px; margin: -11px; background: #FFD84A; clip-path: polygon(50% 0, 62% 38%, 100% 50%, 62% 62%, 50% 100%, 38% 62%, 0 50%, 38% 38%); }
.cfx-star { animation: cfxStar 1.1s cubic-bezier(.15, .8, .3, 1) both; }
.cfx-star.w, .cfx-tw { background: #FFFFFF; }
.cfx-tw { left: auto; top: auto; opacity: 0; animation: cfxTw 2.2s ease-in-out infinite; }
.cfx:not(.shown) .cfx-tw { animation-play-state: paused; }
.cfx-stamp { position: absolute; right: -5%; bottom: -10%; padding: .3em .8em; font: 400 calc(var(--cw) * .06) "Lilita One", sans-serif; color: #0B3B38; border: 4px solid #0B3B38; border-radius: 999px;
  background: linear-gradient(180deg, #FFF09A 0%, #FFD84A 47%, #F7B500 53%, #E99E00 100%); box-shadow: 0 5px 0 #0B3B38, 0 0 24px 6px rgba(255, 216, 74, .6); transform: rotate(-12deg) scale(3); opacity: 0; pointer-events: none; }
.cfx-stamp.on { animation: cfxStamp .4s cubic-bezier(.5, 0, .6, 1.4) forwards; }
.cfx-sub { max-width: min(560px, 90vw); color: #E3F4F2; font-weight: 700; font-size: 15px; line-height: 1.4; opacity: 0; transition: opacity .4s; min-height: 1.4em; }
.cfx.shown .cfx-sub { opacity: 1; }
.cfx-btns { display: flex; gap: 10px; flex-wrap: wrap; justify-content: center; min-height: 52px; }
.cfx-btn { min-height: 48px; padding: 0 22px; border-radius: 14px; border: 3px solid #0B3B38; background: linear-gradient(180deg, #FFFFFF, #D7DEE0); color: #0B3B38; font: 400 19px "Lilita One", sans-serif; box-shadow: 0 4px 0 #0B3B38; cursor: pointer; animation: cfxPop .35s cubic-bezier(.3, 1.6, .5, 1); }
.cfx-btn.cfx-ok { background: linear-gradient(180deg, #FFF09A 0%, #FFD84A 47%, #F7B500 53%, #E99E00 100%); }
.cfx-btn:active { transform: translateY(3px); box-shadow: 0 1px 0 #0B3B38; }
.cfx-btn:focus-visible { outline: 4px solid #FFFFFF; outline-offset: 2px; }
@keyframes cfxFly { 0% { transform: translate(var(--fx), var(--fy)) scale(.12) rotate(-18deg); opacity: 0; } 15% { opacity: 1; } 70% { transform: translate(0, 0) scale(1.06) rotate(3deg); opacity: 1; } 100% { transform: none; opacity: 1; } }
@keyframes cfxQuick { from { transform: scale(.85); opacity: 0; } to { transform: none; opacity: 1; } }
@keyframes cfxAway { from { transform: none; opacity: 1; } to { transform: translate(var(--ex), var(--ey)) scale(.08) rotate(14deg); opacity: .2; } }
@keyframes cfxShake { 0%, 100% { transform: none; } 25% { transform: translate(-6px, 3px) rotate(-1deg); } 55% { transform: translate(5px, -2px) rotate(1deg); } 80% { transform: translate(-2px, 1px); } }
@keyframes cfxPulse { from { filter: brightness(1); } to { filter: brightness(1.25); } }
@keyframes cfxFlash { 0% { opacity: 0; } 25% { opacity: 1; } 100% { opacity: 0; } }
@keyframes cfxRing { 0% { transform: scale(.5); opacity: 0; } 30% { opacity: 1; } 100% { transform: scale(1.35); opacity: 0; } }
@keyframes cfxStar { 0% { transform: translate(0, 0) scale(0) rotate(0); opacity: 1; } 70% { opacity: 1; } 100% { transform: translate(var(--tx), var(--ty)) scale(var(--s)) rotate(160deg); opacity: 0; } }
@keyframes cfxTw { 0%, 100% { opacity: 0; transform: scale(calc(var(--s) * .3)); } 50% { opacity: .95; transform: scale(var(--s)) rotate(45deg); } }
@keyframes cfxSpin { from { transform: rotate(0); } to { transform: rotate(360deg); } }
@keyframes cfxStamp { 0% { transform: rotate(-12deg) scale(3); opacity: 0; } 70% { transform: rotate(-12deg) scale(.92); opacity: 1; } 100% { transform: rotate(-12deg) scale(1); opacity: 1; } }
@keyframes cfxPop { 0% { transform: scale(.6); } 100% { transform: scale(1); } }
.cfx.still .cfx-wrap { animation: none !important; transform: none; opacity: 1; }
.cfx.still .cfx-card { transition: none; }
.cfx.still .cfx-rays.on { animation: none; }
.cfx.still .cfx-star, .cfx.still .cfx-tw { display: none; }
@media (max-width: 640px) { .cfx-stage { gap: 14px; } .cfx-sub { font-size: 14px; } .cfx-face { border-width: 4px; } }
"""
rep('.bxe { display: inline-flex;', CSS.strip() + '\n.bxe { display: inline-flex;')
open(sys.argv[2], 'w', encoding='utf-8').write(s)
print('ok', len(s))
