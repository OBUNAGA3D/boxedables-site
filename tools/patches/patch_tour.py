"""First-visit guide on the real screen: 5 small steps people do themselves, always with Skip (owner, Dec 29, 2026)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)
rep(".tiprow { display: flex;", """.tour { position: fixed; inset: 0; z-index: 45; pointer-events: none; transition: opacity .25s; }
.tour[hidden] { display: none; }
.tourspot { position: absolute; left: 0; top: 0; border-radius: 20px; box-shadow: 0 0 0 200vmax rgba(3,34,32,.62); transition: transform .4s cubic-bezier(.3,.9,.3,1), width .4s cubic-bezier(.3,.9,.3,1), height .4s cubic-bezier(.3,.9,.3,1); }
.tourspot.live { transition: none; }
.tourspot.none { box-shadow: 0 0 0 200vmax rgba(3,34,32,.7); }
.tourspot:not(.none)::after { content: ""; position: absolute; inset: -5px; border: 5px solid #FFD000; border-radius: 24px; animation: tourGlow 1.3s ease-in-out infinite; }
.tourspot.ok::after { border-color: #5BDC6A; animation: none; }
@keyframes tourGlow { 0%, 100% { box-shadow: 0 0 0 0 rgba(255,208,0,.75); } 50% { box-shadow: 0 0 0 11px rgba(255,208,0,0); } }
.tourcard { position: absolute; left: 0; top: 0; width: min(330px, calc(100vw - 24px)); box-sizing: border-box; pointer-events: auto; padding: 16px 18px 14px; border: 4px solid var(--ink-dark); border-radius: 20px; background: linear-gradient(180deg, #FFFFFF, #EEF5F4); box-shadow: 0 6px 0 var(--ink-dark), 0 18px 34px rgba(0,0,0,.35); transition: transform .4s cubic-bezier(.3,.9,.3,1); }
.tourcard h3 { margin: 0; color: var(--ink-dark); font: 400 24px/1.15 "Lilita One", "Fredoka", sans-serif; }
.tourcard p { margin: 6px 0 0; color: var(--ink-dark); font-size: 16px; line-height: 1.4; }
.tourcard .tipdots { justify-content: flex-start; margin: 0 0 8px; }
.tourcard .tiprow { justify-content: space-between; margin-top: 14px; }
.tourcard .toursk { padding: 10px 6px; border: 0; background: none; color: var(--ink-dark); font: 700 15px "Figtree", sans-serif; text-decoration: underline; text-underline-offset: 3px; cursor: pointer; }
.tourcard.big { width: min(400px, calc(100vw - 24px)); text-align: center; }
.tourcard.big h3 { font-size: 29px; }
.tourcard.big img { display: block; width: 132px; height: 132px; margin: -84px auto 2px; object-fit: contain; filter: drop-shadow(0 5px 0 rgba(11,59,56,.35)); }
.tourcard .tourok { color: #14833B; }
@media (max-width: 700px) { .tourcard h3 { font-size: 21px; } .tourcard p { font-size: 15px; } .tourcard { padding: 13px 15px 12px; } }
@media (prefers-reduced-motion: reduce) { .tourspot, .tourcard { transition: none; } .tourspot::after { animation: none !important; } }
.tiprow { display: flex;""")
a = s.index("  // first-visit tips (3 steps, once)"); b = s.index("  // ---------- preview light ----------", a)
s = s[:a] + r"""  // ---------- first-visit guide: points at the real buttons, and each step moves on when the member has done it ----------
  var TOUR = { on: false };
  function tourSeen(v) { try { if (v) localStorage.setItem('bx-tips', 'done'); return localStorage.getItem('bx-tips') === 'done'; } catch (e) { return true; } }
  function maybeTips() {
    var ask = /[?&]tour=1\b/.test(location.search);   // boxedables.com/customize?tour=1 always shows it
    if (admHashSec() || (ADMP.root && !ADMP.root.hidden)) return;   // not on top of the Admin page (they get it on a normal visit)
    if (!ask && (tourSeen() || CLK.mine > 30)) return;   // a regular on a new device doesn't need it
    tourStart();
  }
  function tourStart() {
    if (TOUR.on) return; TOUR.on = true;
    if (panelHidden) { panelHidden = false; syncPanel(); }
    var $ = function (id) { return document.getElementById(id); }, side = document.querySelector('.side'), phone = function () { return !FLOAT_MQ.matches; };
    var root = el('div', 'tour'), spot = el('div', 'tourspot none'), card = el('div', 'tourcard big'); card.setAttribute('role', 'dialog'); card.setAttribute('aria-live', 'polite'); card.setAttribute('aria-label', 'Quick guide');
    root.appendChild(spot); root.appendChild(card); document.body.appendChild(root);
    function nick() { return shownName(libOf(libSel)) || 'your character'; }
    function cols() { return S.groupOrder.map(function (g) { return S.groups[g].color; }).join(); }
    function openSec(id) { var d = $(id); if (d && !d.open) d.open = true; }
    var base = {}, picked = false, lastType = 0;
    var STEPS = [
      { t: 'Pick a character', p: function () { return pendingPick ? 'Opening it now\u2026' : 'Tap one you like. You can switch any time.'; }, at: function () { return $('libGrid'); },
        go: function () { base.char = libSel; picked = false; }, ok: function () { return !pendingPick && (picked || libSel !== base.char); }, yes: function () { return 'Good choice! Say hi to ' + nick() + '.'; }, wait: 1500 },
      { t: 'Change a color', p: function () { return 'Tap a color and watch ' + nick() + ' change.'; }, at: function () { return $('colors').querySelector('.crow') || $('charColSec'); }, skip: function () { return $('charColSec').hidden; },
        go: function () { tabChar.click(); openSec('charColSec'); var g = S.groupOrder.filter(function (x) { return x !== 'support' && !S.locked[x] && !SUB[x] && !onBox(x); })[0]; if (g) { openGroup = g; renderColors(); } base.char = libSel; base.cols = cols(); },
        ok: function () { if (libSel !== base.char) { base.char = libSel; base.cols = cols(); } return cols() !== base.cols; }, yes: function () { return 'Looks great!'; }, wait: 1500 },
      { t: 'Put a name on the box', p: function () { return 'Type a name here, or keep this one.'; }, at: function () { return $('name').closest('.namerow') || $('name'); },
        go: function () { tabBox.click(); openSec('nameSec'); base.name = S.name; lastType = 0; }, ok: function () { return S.name !== base.name && performance.now() - lastType > 1300; }, yes: function () { return S.name.trim() ? '\u201c' + S.name.trim() + '\u201d is on the box!' : 'A box with no name works too.'; }, wait: 1500 },
      { t: function () { return 'Press ' + nick() + '!'; }, p: function () { return 'The real one sits on a clicky keyboard switch. Try it here!'; },
        at: function () { var r = $('stage').getBoundingClientRect(), w = r.width - panelCover(), k = Math.min(w * .62, r.height * .74); return { left: r.left + (w - k) / 2, top: r.top + r.height * (phone() ? .5 : .52) - k / 2, width: k, height: k }; }, scroll: function () { return $('stage'); },
        go: function () { base.clk = CLK.mine; }, ok: function () { return CLK.mine > base.clk; }, yes: function () { return 'Click! That feels good.'; }, wait: 1900 },
      { t: 'Print it', p: function () { return 'When your box is ready, get your files here. The print plan above shows what your printer needs.'; }, at: function () { return $('download'); }, go: function () {}, ok: function () { return false; }, last: true }
    ], i = -1, T = {}, doneAt = 0, shown = '', raf = 0, still = 0;
    function onPick(e) { var t = e.target.closest && e.target.closest('.libtile[data-id]'); if (t && i === 0) picked = true; }
    function onType() { lastType = performance.now(); }
    function onKey(e) { if (e.key === 'Escape' && !root.hidden) end(); }
    document.addEventListener('click', onPick, true); $('name').addEventListener('input', onType); document.addEventListener('keydown', onKey);
    function end(all) {
      if (!TOUR.on) return; TOUR.on = false; tourSeen(true); cancelAnimationFrame(raf);
      document.removeEventListener('click', onPick, true); $('name').removeEventListener('input', onType); document.removeEventListener('keydown', onKey);
      root.style.opacity = 0; setTimeout(function () { root.remove(); }, 260);
      if (phone()) window.scrollTo({ top: 0, behavior: REDUCE_MOTION ? 'auto' : 'smooth' }); else if (side) side.scrollTo({ top: 0, behavior: REDUCE_MOTION ? 'auto' : 'smooth' });
      if (all) { SFX.play('reward'); toast('Have fun! You can open this guide again from your account.'); }
    }
    function reveal(x) {   // brings the spot into view: the page on phones, the panel on computers
      if (!x || !x.getBoundingClientRect) return; var r = x.getBoundingClientRect(), vh = innerHeight, m = REDUCE_MOTION ? 'auto' : 'smooth';
      if (phone()) window.scrollBy({ top: r.top + r.height / 2 - vh * (r.height > vh * .45 ? .4 : .6), behavior: m });
      else if (side && side.contains(x)) { var q = side.getBoundingClientRect(); side.scrollBy({ top: r.top + r.height / 2 - (q.top + q.height / 2), behavior: m }); }
    }
    function step(n) {
      while (STEPS[n] && STEPS[n].skip && STEPS[n].skip()) n++;
      if (!STEPS[n]) return end(true);
      i = n; T = STEPS[n]; doneAt = 0; shown = ''; card.classList.remove('big'); spot.classList.remove('none', 'ok', 'live'); still = performance.now();
      T.go(); setTimeout(function () { reveal(T.scroll ? T.scroll() : T.at()); }, 60); paint();
    }
    function paint() {
      var text = doneAt ? T.yes() : T.p(), title = typeof T.t === 'function' ? T.t() : T.t, key = i + text + title + !!doneAt; if (key === shown) return; shown = key;
      var had = card.contains(document.activeElement); card.textContent = '';
      var dots = el('div', 'tipdots'); STEPS.forEach(function (_, k) { dots.appendChild(el('i', k <= i ? 'on' : '')); }); card.appendChild(dots);
      card.appendChild(el('h3', '', title)); card.appendChild(el('p', doneAt ? 'tourok' : '', text));
      var row = el('div', 'tiprow'), sk = el('button', 'toursk', T.last ? '' : 'Skip the guide'), nx = el('button', 'go', T.last ? 'Start creating!' : 'Next'); sk.type = nx.type = 'button';
      sk.addEventListener('click', function () { end(); }); nx.addEventListener('click', function () { if (T.last) end(true); else step(i + 1); });
      if (T.last) row.appendChild(el('span')); else row.appendChild(sk); row.appendChild(nx); card.appendChild(row); if (had) nx.focus();
    }
    function place() {
      raf = requestAnimationFrame(place);
      var busy = !modal.hidden || document.body.classList.contains('admopen') || (CLAW && CLAW.on); if (root.hidden !== !!busy) root.hidden = !!busy; if (busy) return;   // steps aside for windows and the claw game
      var vw = document.documentElement.clientWidth, vh = innerHeight, cw = card.offsetWidth, ch = card.offsetHeight;
      if (i < 0) { card.style.transform = 'translate(' + (vw - cw) / 2 + 'px,' + ((vh - ch) / 2 + 30) + 'px)'; spot.style.transform = 'translate(' + vw / 2 + 'px,' + vh / 2 + 'px)'; return; }
      if (!T.last && !doneAt && T.ok()) { doneAt = performance.now(); spot.classList.add('ok'); SFX.play('sparkle'); }
      if (doneAt && performance.now() - doneAt > T.wait) { step(i + 1); return; }
      paint();
      var a = T.at(), r = a.getBoundingClientRect ? a.getBoundingClientRect() : a, pad = 7, x = r.left - pad, y = r.top - pad, w = r.width + pad * 2, h = r.height + pad * 2;
      if (!phone() && side && a.getBoundingClientRect && side.contains(a)) { var q = side.getBoundingClientRect(), y2 = Math.min(y + h, q.bottom - 6); y = Math.max(y, q.top + 6); h = Math.max(30, y2 - y); }   // never past the panel's edge
      x = Math.max(6, x); w = Math.min(w, vw - x - 6);
      if (performance.now() - still > 520) spot.classList.add('live');   // after the slide it follows scrolling exactly
      spot.style.width = w + 'px'; spot.style.height = h + 'px'; spot.style.transform = 'translate(' + x + 'px,' + y + 'px)';
      var cx, cy, gap = 18;
      if (!phone()) {   // computers: next to the spot, on the preview side
        if (x - gap - cw > 8) { cx = x - gap - cw; cy = y + h / 2 - ch / 2; } else { cx = x + w + gap; cy = y + h / 2 - ch / 2; }
      } else { cx = (vw - cw) / 2; cy = y - gap - ch > 8 ? y - gap - ch : y + h + gap + ch < vh - 8 ? y + h + gap : vh - ch - 16; }
      cx = Math.max(12, Math.min(vw - cw - 12, cx)); cy = Math.max(12, Math.min(vh - ch - 18, cy));
      card.style.transform = 'translate(' + Math.round(cx) + 'px,' + Math.round(cy) + 'px)';
    }
    // hello card
    var me = libOf(libSel); if (me && me.thumb) { var im = el('img'); im.alt = ''; im.src = me.thumb; card.appendChild(im); }
    card.appendChild(el('h3', '', 'Welcome to Boxedables!')); card.appendChild(el('p', '', 'Want a quick look around? You\u2019ll make your first box along the way.'));
    var r0 = el('div', 'tiprow'), s0 = el('button', 'toursk', 'Skip'), g0 = el('button', 'go', 'Show me!'); s0.type = g0.type = 'button';
    s0.addEventListener('click', function () { end(); }); g0.addEventListener('click', function () { step(0); }); r0.appendChild(s0); r0.appendChild(g0); card.appendChild(r0);
    place(); g0.focus({ preventScroll: true });
  }

""" + s[b:]
rep("    // 5. sign out\n", "    var stg = sec('Quick guide'); btn(stg, 'Show me around', '', function () { closeModal(); setTimeout(tourStart, 80); });\n    // 5. sign out\n")
rep("      if (IS_ADMIN) { var ab = document.createElement('button'); ab.type = 'button'; ab.className = 'go'; ab.textContent = 'Open the admin page';", "      var tg = document.createElement('button'); tg.type = 'button'; tg.className = 'go'; tg.textContent = 'Show me around'; tg.style.marginTop = '10px'; tg.style.marginRight = '8px'; tg.addEventListener('click', function () { closeModal(); setTimeout(tourStart, 80); }); b.appendChild(tg);\n      if (IS_ADMIN) { var ab = document.createElement('button'); ab.type = 'button'; ab.className = 'go'; ab.textContent = 'Open the admin page';")
open(p, 'w', encoding='utf-8').write(s)
