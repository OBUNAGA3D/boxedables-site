(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; }, mix = function (a, b, t) { return a + (b - a) * t; };
  var seg = function (v, a, b) { return clamp((v - a) / (b - a), 0, 1); }, ease = function (t) { return t * t * (3 - 2 * t); }, out = function (t) { return 1 - Math.pow(1 - t, 3); };
  var KIND = { Rocco: 'gorilla', Quack: 'duck', Bluebell: 'cat', Finn: 'shark', Taro: 'hippo', Nugget: 'chicken', Mochi: 'mouse', Peanut: 'elephant', Mallow: 'polar bear', Churro: 'capybara', Pebble: 'rhino' };

  // ---------- the click: same recipe as the customizer ----------
  var ctx = null, buf = null, sound = true;
  try { sound = localStorage.getItem('bx-sound') !== 'off'; } catch (e) {}
  function mute() { document.body.classList.toggle('mute', !sound); $('snd').setAttribute('aria-pressed', String(sound)); }
  mute();
  $('snd').addEventListener('click', function () { sound = !sound; try { localStorage.setItem('bx-sound', sound ? 'on' : 'off'); } catch (e) {} mute(); if (sound) click(); });
  function burst(at, len, type, f, q, vol) {
    var t = ctx.currentTime + at, s = ctx.createBufferSource(), b = ctx.createBiquadFilter(), g = ctx.createGain();
    s.buffer = buf; b.type = type; b.frequency.value = f; b.Q.value = q; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + len);
    s.connect(b); b.connect(g); g.connect(ctx.destination); s.start(t, Math.random() * 0.3); s.stop(t + len + 0.02);
  }
  function click(quiet) {   // quiet: from scrolling, only once the visitor has already pressed something
    if (!sound || (quiet && !ctx)) return;
    try {
      if (!ctx) { ctx = new (window.AudioContext || window.webkitAudioContext)(); buf = ctx.createBuffer(1, ctx.sampleRate / 2, ctx.sampleRate); var d = buf.getChannelData(0); for (var i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }
      if (ctx.state === 'suspended') ctx.resume();
      var j = 0.94 + Math.random() * 0.12, v = (0.9 + Math.random() * 0.2) * (quiet ? 0.5 : 1);
      burst(0, 0.016, 'highpass', 2600 * j, 0.7, 0.42 * v); burst(0, 0.012, 'bandpass', 4300 * j, 5, 0.38 * v);
      burst(0.05, 0.055, 'lowpass', 650 * j, 1.1, 0.5 * v); burst(0.05, 0.022, 'bandpass', 1500 * j, 2, 0.2 * v);
      burst(0.17, 0.013, 'highpass', 3000 * j, 0.7, 0.24 * v); burst(0.17, 0.035, 'bandpass', 1150 * j, 1.5, 0.18 * v);
    } catch (e) {}
  }
  var clicks = 0;
  function plus(b, txt) { var p = document.createElement('span'); p.className = 'plus out'; p.textContent = txt || '+1'; b.appendChild(p); setTimeout(function () { p.remove(); }, 780); }
  function counted(b) { clicks++; $('n').textContent = clicks + (clicks === 1 ? ' click' : ' clicks'); click(); plus(b); }

  // ---------- the small characters ----------
  var toys = [];
  function fill(b, name, lazy) {
    b.classList.add('toy'); b.insertAdjacentHTML('afterbegin', '<span class="pic"><img class="up" alt="" draggable="false"><img class="dn" alt="" draggable="false"><img class="z" alt="" draggable="false"></span>');
    [].forEach.call(b.querySelectorAll('img'), function (i, k) { if (lazy) i.loading = 'lazy'; i.src = 'img/' + (k === 2 ? 'z' + name : name + k) + '.webp'; });
    b.addEventListener('click', function () { counted(b); b.classList.add('press'); clearTimeout(b._t); b._t = setTimeout(function () { b.classList.remove('press'); }, 150); });
    toys.push(b); return b;
  }
  function toy(name) { var b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', 'Press ' + name + ' the ' + KIND[name]); return fill(b, name); }
  document.querySelectorAll('[data-toy]').forEach(function (b) { fill(b, b.dataset.toy, true); });

  // ---------- pictures for the big duck ----------
  var IM = {}, need = 0;
  function load(k, cb) { if (IM[k]) return; var i = IM[k] = new Image(); i.onload = function () { i.ok = true; dirty = true; if (cb) cb(); }; i.src = 'img/' + k + '.webp'; if (i.decode) i.decode().catch(function () {}); }
  var two = function (n) { return (n < 10 ? '0' : '') + n; }, FACE = ['Grumpy', 'Sleepy', 'Angry', 'Surprised', 'Side-eye', 'Asleep'], TEX = ['Waves', 'Bricks', 'Honeycomb', 'Knitted', 'Smooth'];
  var COL = [['Blue', '#2F62DB'], ['Pink', '#FF7E9E'], ['Lime', '#A6D93B'], ['Purple', '#7A4CC9'], ['Red', '#E5484D']], LOOKS = [[0, 0], [1, 0], [1, 2], [2, 4], [2, 1], [3, 3], [4, 1]];
  var LIST = ['up', 'dn', 'fAsleep'], i, j, dirty = true;
  for (i = 0; i < 48; i += 4) LIST.push('s' + two(i)); for (i = 0; i < 26; i += 3) LIST.push('l' + two(i));
  for (i = 0; i < 48; i++) LIST.push('s' + two(i)); for (i = 0; i < 26; i++) LIST.push('l' + two(i));
  FACE.slice(1).forEach(function (f) { LIST.push('f' + f); }); for (i = 0; i < 5; i++) LIST.push('n' + i); for (i = 0; i < 5; i++) for (j = 0; j < 5; j++) LIST.push('m' + i + j);
  (function next(k) { if (k >= LIST.length) return; var n = 0, m = Math.min(k + 6, LIST.length); for (var q = k; q < m; q++) { if (IM[LIST[q]]) { n++; continue; } (function (key) { load(key, function () { if (++n === m - k) next(m); }); IM[key].onerror = function () { if (++n === m - k) next(m); }; })(LIST[q]); } if (n === m - k) next(m); })(0);
  function near(k) {   // a frame that isn't here yet: use the closest one that is
    if (IM[k] && IM[k].ok) return IM[k]; var m = /^([sl])(\d\d)$/.exec(k), n, d, a;
    if (m) for (n = +m[2], d = 1; d < 6; d++) { a = IM[m[1] + two(Math.max(0, n - d))]; if (a && a.ok) return a; a = IM[m[1] + two(n + d)]; if (a && a.ok) return a; }
    return null;
  }
  var cv = $('cv'), g = cv.getContext('2d'), shown = '';
  function draw(k) { if (k === shown && !dirty) return; var im = near(k); if (!im) return; g.clearRect(0, 0, 900, 900); g.drawImage(im, 0, 0, 900, 900); shown = im === IM[k] ? k : ''; dirty = false; }

  // ---------- the cast ----------
  var SIDE = ['Mochi', 'Rocco', 'Finn', 'Taro'], ROW = ['Rocco', 'Bluebell', 'Finn', 'Nugget', 'Mochi', 'Peanut', 'Mallow', 'Churro', 'Pebble', 'Taro'], cast = $('cast');
  var side = SIDE.map(function (n) { var b = toy(n); cast.appendChild(b); return b; }), row = ROW.map(function (n) { var b = toy(n); cast.appendChild(b); return b; });
  var more = document.createElement('div'); more.className = 'more1'; more.innerHTML = '?<small>More soon</small>'; cast.appendChild(more);

  // ---------- controls inside the show ----------
  // the show runs on "beats"; a button jumps to its beat, so buttons and scrolling can never disagree
  var MOODS = ['grumpy', 'sleepy', 'angry', 'surprised', 'judging you', 'asleep'];
  var B = { hero: 0, spin: 1, lift: 2.35, mood: 4.05, yours: 6.35, cast: 8.9, end: 11.4 }, MOOD = 0.36;
  function chips(host, names, fn) { names.forEach(function (x, k) { var b = document.createElement('button'); b.type = 'button'; b.textContent = x; b.setAttribute('aria-pressed', String(!k)); b.addEventListener('click', function () { fn(k); }); host.appendChild(b); }); }
  function mark(host, k) { if (host._k === k) return; host._k = k; [].forEach.call(host.children, function (b, i) { b.setAttribute('aria-pressed', String(i === k)); }); }
  var pick = null, pickAt = 0;
  chips($('faces'), FACE, function (k) { go(B.mood + 0.12 + MOOD * (k + 0.5)); });
  chips($('tx'), TEX, function (k) { var l = look(); pick = [l[0], k]; pickAt = cur; dirty = true; });
  COL.forEach(function (c, k) { var b = document.createElement('button'); b.type = 'button'; b.style.setProperty('--c', c[1]); b.setAttribute('aria-label', c[0]); b.addEventListener('click', function () { var l = look(); pick = [k, l[1]]; pickAt = cur; dirty = true; }); $('sw').appendChild(b); });
  function look() { return pick || LOOKS[clamp(Math.floor((cur - B.yours - 0.75) / 0.24), 0, LOOKS.length - 1)]; }

  // ---------- layout ----------
  var show = $('show'), pin = $('pin'), W, H, T, wide, beat, cur = 0, goal = 0, mx = 0, my = 0, px = 0, py = 0, S, R, R2, midY, base;
  function size() {
    W = pin.clientWidth; H = pin.clientHeight; wide = W > 1000; T = show.offsetTop; beat = (show.offsetHeight - H) / B.end;
    S = wide ? Math.min(H * 1.04, W * 0.62) : Math.min(H * 0.66, W * 1.22);   // the big duck's picture (the duck fills a bit over half of it)
    R = wide ? Math.min(W * 0.25, H * 0.425) : Math.min(W * 0.56, H * 0.33);    // the other characters
    base = H * (wide ? 0.915 : 0.9);
    R2 = R; midY = wide ? Math.max(98, H * 0.13) : H * 0.115; R = clamp((base - H * (wide ? 0.075 : 0.02) - midY - $('c0').offsetHeight) / 0.83, Math.min(150, R), R);   // the line-up never covers the buttons
    $('main').style.width = $('main').style.height = S + 'px'; $('shade').style.width = S * 0.72 + 'px'; $('shade').style.height = S * 0.17 + 'px';
    side.forEach(function (b) { b.style.width = R + 'px'; }); row.forEach(function (b) { b.style.width = R2 + 'px'; }); more.style.width = R2 * 0.74 + 'px'; more.style.height = R2 * 0.66 + 'px';
    dirty = true; last = -1;
  }
  function go(b) { window.scrollTo({ top: T + b * beat, behavior: calm ? 'auto' : 'smooth' }); }
  document.querySelectorAll('[data-beat]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); go(+a.dataset.beat); }); });
  document.querySelectorAll('a[href^="#"]:not([data-beat])').forEach(function (a) { a.addEventListener('click', function (e) { var t = $(a.getAttribute('href').slice(1)); if (!t) return; e.preventDefault(); window.scrollTo({ top: t.id === 'top' ? 0 : t.getBoundingClientRect().top + scrollY - (t.id === 'features' ? 100 : 60), behavior: calm ? 'auto' : 'smooth' }); }); });

  // ---------- one frame of the show ----------
  var last = -1, wasDown = false, born = performance.now(), blinkUntil = 0, pressUntil = 0, idleKey = false;
  function cap(id, a, b, c, d, mid) {   // in from a to b, out from c to d
    var i = a < 0 ? 1 : ease(seg(cur, a, b)), o = ease(seg(cur, c, d)), v = i * (1 - o), e = $(id);
    e.style.visibility = v > 0.01 ? 'visible' : 'hidden'; e.style.opacity = v;
    var y = (1 - i) * 60 - o * 70, m = wide && !mid ? '' : 'translate3d(' + (mid || !wide ? '-50%' : '0') + ',0,0) ';
    e.style.transform = m + 'translate3d(0,' + (mid ? y + midY : y) + 'px,0)'; e.style.pointerEvents = v > 0.6 ? 'auto' : 'none';
  }
  function put(e, x, y, w, k) { e.style.transform = 'translate3d(' + (x - w / 2) + 'px,' + (y - w) + 'px,0) scale(' + (k == null ? 1 : k) + ')'; }
  function render(now) {
    var key, el = now - born, c = cur, away = ease(seg(c, 0.18, 0.95)), leave = ease(seg(c, B.cast - 0.45, B.cast + 0.35)), up = 0, i, q;
    // which picture of the duck
    idleKey = false;
    if (c < B.spin) { key = 'up'; idleKey = true; }
    else if (c < B.lift - 0.1) { q = Math.round(ease(seg(c, B.spin, B.lift - 0.15)) * 48) % 48; key = 's' + two(q); if (!q) { key = 'up'; idleKey = true; } }
    else if (c < B.mood - 0.12) { up = ease(seg(c, B.lift, B.lift + 0.6)) * (1 - Math.pow(seg(c, B.mood - 0.55, B.mood - 0.3), 2)); key = up > 0.005 ? 'l' + two(Math.round(up * 25)) : 'up'; if (c > B.mood - 0.3 && c < B.mood - 0.2) key = 'dn'; }
    else if (c < B.yours) { i = clamp(Math.floor((c - B.mood - 0.12) / MOOD), 0, 5); key = i ? 'f' + FACE[i] : 'up'; idleKey = !i; mark($('faces'), i); }
    else { q = Math.floor(seg(c, B.yours + 0.12, B.yours + 0.68) * 5.99); if (Math.abs(c - pickAt) > 0.2) pick = null; if (q < 1) key = 'up'; else if (q < 6 && !pick) key = 'n' + Math.min(4, q - 1); if (q >= 5 || pick) { i = look(); key = 'm' + i[0] + i[1]; mark($('sw'), i[0]); mark($('tx'), i[1]); } }
    var down = key === 'dn'; if (down && !wasDown) { click(true); plus($('main'), 'Click!'); } wasDown = down;
    if (idleKey && now < pressUntil) key = 'dn'; else if (idleKey && now < blinkUntil) key = 'fAsleep';
    draw(key);
    // where the duck stands
    var drop = calm ? 1 : out(seg(el, 150, 850)), hx = W * 0.5, fx = wide ? W * 0.71 : W * 0.5, k = mix(wide ? R / S * 1.42 : R / S * 1.5, 1, away) * (1 - up * (wide ? 0.23 : 0.12)), x = mix(hx, fx, away), y = base + (wide ? 0 : 0) - (1 - drop) * H;
    if (wide) x = mix(x, W * 0.71, 0); x -= leave * (W * 0.71 + S * 0.7);
    x += px * 14 * (0.4 + away * 0.6); y += py * 6;
    $('main').style.transform = 'translate3d(' + (x - S / 2) + 'px,' + (y - S * 0.985) + 'px,0) scale(' + k + ')'; $('main').style.transformOrigin = '50% 98.5%';
    $('shade').style.transform = 'translate3d(' + (x - S * 0.36) + 'px,' + (base - S * 0.115 * k - S * 0.03) + 'px,0) scale(' + k * drop + ')'; $('shade').style.opacity = drop;
    // the four beside him
    side.forEach(function (b, n) {
      var s = n < 2 ? -1 : 1, far = n === 0 || n === 3, d = calm ? 1 : out(seg(el, 260 + n * 110, 960 + n * 110)), gap = wide ? Math.min(W * 0.205, R * 0.98) : W * 0.46, bx = W / 2 + s * gap * (far ? 2 : 1), by = base - H * (far ? 0.035 : 0.075);
      bx += s * away * W * (far ? 0.55 : 0.75) + px * (far ? 22 : 9); b.style.visibility = away > 0.99 ? 'hidden' : 'visible'; put(b, bx, by - (1 - d) * H, R, far ? 1 : 0.94);
    });
    // the parade: the floor and the characters move together
    var ride = seg(c, B.cast - 0.35, B.end - 0.15), step = R2 * (wide ? 1.02 : 0.98), full = W * 1.1 + step * row.length - (wide ? W * 0.72 : W * 0.5), off = W * 1.1 + R2 * 0.5 - ride * full, on = c > B.cast - 0.5;
    row.forEach(function (b, n) { var bx = off + n * step, vis = on && bx > -R2 && bx < W + R2; b.style.visibility = vis ? 'visible' : 'hidden'; if (vis) put(b, bx, base - (n % 2 ? H * 0.05 : 0), R2); });
    q = off + row.length * step; more.style.visibility = on && q < W + R2 ? 'visible' : 'hidden'; more.style.transform = 'translate3d(' + (q - R2 * 0.37) + 'px,' + (base - R2 * 0.74) + 'px,0)';
    $('floor').firstElementChild.style.backgroundPosition = (px * 20 - (on ? ride * full : 0) - away * 60) + 'px ' + (c * 46) + 'px';
    // the mood in the headline
    var mo = clamp(Math.floor((c - B.mood - 0.12) / MOOD), 0, 5), mw = $('mood'); if (mw._m !== mo) { mw._m = mo; mw.textContent = MOODS[mo]; mw.classList.remove('go'); void mw.offsetWidth; if (!calm) mw.classList.add('go'); }
    // the note that points at the switch
    var tv = ease(seg(c, B.lift + 0.5, B.lift + 0.75)) * (1 - ease(seg(c, B.mood - 0.68, B.mood - 0.55))), tg = $('tag'); tg.style.visibility = tv > 0.01 ? 'visible' : 'hidden'; tg.style.opacity = tv; tg.style.transform = 'translate3d(' + (x + S * k * 0.015) + 'px,' + (y - S * k * 0.3 - 20) + 'px,0)'; tg.children[0].style.transform = 'scaleX(' + tv + ')'; tg.children[1].style.transform = 'scale(' + (0.7 + tv * 0.3) + ')';
    // words
    cap('c0', -1, 0, 0.1, 0.6, true); cap('c1', 0.85, 1.15, 1.9, 2.2); cap('c2', 2.35, 2.65, 3.45, 3.75); cap('c3', 3.95, 4.2, 6.1, 6.32); cap('c4', 6.32, 6.6, B.cast - 0.55, B.cast - 0.3); cap('c5', B.cast - 0.25, B.cast + 0.1, 99, 100, true);
    q = Math.max(1 - ease(seg(c, 0.3, 0.7)), ease(seg(c, B.cast - 0.1, B.cast + 0.2)) * (clicks ? 1 : 0)); $('hint').style.opacity = q; $('hint').style.visibility = q > 0.01 ? 'visible' : 'hidden'; $('hint').style.transform = 'translate3d(-50%,' + (1 - q) * 40 + 'px,0)';
  }
  $('main').addEventListener('click', function () {
    counted($('main')); if (idleKey) { pressUntil = performance.now() + 150; last = -1; }
    else if (cv.animate) cv.animate([{ transform: 'none' }, { transform: 'translateY(1.5%) scale(1.02,.965)' }, { transform: 'none' }], { duration: 190, easing: 'ease-out' });
  });

  // ---------- the rest of the page ----------
  var words = $('words'); words.innerHTML = words.textContent.split(' ').map(function (w) { return '<span>' + w + '</span>'; }).join(' ');
  var par = [].slice.call(document.querySelectorAll('[data-par]')), fcs = [].slice.call(document.querySelectorAll('.fc')), steps = $('steps'), lis = [].slice.call(steps.querySelectorAll('li')), vh = innerHeight;
  var mid = function (e) { var r = e.getBoundingClientRect(); return r.top + r.height / 2; };
  function flow() {
    vh = innerHeight; var r = words.getBoundingClientRect(), p, i;
    if (r.top < vh && r.bottom > -vh) { p = seg(vh * 0.86 - r.top, 0, r.height + vh * 0.28) * words.children.length; for (i = 0; i < words.children.length; i++) words.children[i].classList.toggle('lit', i < p); }
    par.forEach(function (e) { var h = e.parentElement.getBoundingClientRect(); if (h.bottom < -200 || h.top > vh + 200) return; var t = clamp((h.top + h.height / 2 - vh / 2) / vh, -1, 1); if (calm) t = 0; e.style.transform = 'translate3d(0,' + (-t * e.dataset.par) + 'px,0)' + (e.hasAttribute('data-zoom') ? ' scale(' + mix(1, 0.8, clamp(t, 0, 1)) + ')' : ''); });
    r = steps.getBoundingClientRect(); p = seg(vh * 0.78 - r.top, 0, Math.max(r.height, vh * 0.42)); steps.firstElementChild.style.transform = innerWidth > 640 ? 'scaleX(' + p + ')' : 'scaleY(' + p + ')'; lis.forEach(function (l, i) { l.classList.toggle('on', p > i / 3.1); });
    fcs.forEach(function (f, i) { var n = fcs[i + 1]; if (!n || calm) return; var a = f.getBoundingClientRect(), t = clamp(1 - (n.getBoundingClientRect().top - a.top) / f.offsetHeight, 0, 1); f.style.transform = 'scale(' + (1 - t * 0.055) + ')'; f.style.filter = t > 0.02 ? 'brightness(' + (1 - t * 0.28) + ')' : ''; });
    r = $('vid').getBoundingClientRect(); if (r.top < vh * 1.3 && r.bottom > -100) $('vid').style.transform = calm ? '' : 'scale(' + mix(0.62, 1, ease(seg(vh - r.top, 0, vh * 0.75))) + ')';
    r = $('last').getBoundingClientRect(); if (r.top < vh && !calm) $('last').firstElementChild.style.transform = 'translate3d(0,' + mix(-6, 5, seg(vh - r.top, 0, r.height + 100)) + '%,0)';
    $('bar').style.transform = 'scaleX(' + clamp(scrollY / (document.documentElement.scrollHeight - vh), 0, 1) + ')';
  }

  // things that start when they come into view
  function seen(e, fn, th) { var o = new IntersectionObserver(function (x) { x.forEach(function (n) { if (n.isIntersecting) { o.disconnect(); fn(); } }); }, { threshold: th || 0.25 }); o.observe(e); }
  document.querySelectorAll('.rv').forEach(function (e) { e.style.setProperty('--d', [].indexOf.call(e.parentElement.children, e) % 5); seen(e, function () { e.classList.add('in'); }, 0.12); });

  // print plan: four slicers
  var SL = ['Bambu Studio', 'OrcaSlicer', 'Creality Print', 'Snapmaker Orca'], auto = 0;
  $('plans').innerHTML = SL.map(function (n, i) { return '<img class="plan' + (i ? '' : ' on') + '" src="img/plan' + i + '.webp" loading="lazy" alt="The print plan set to ' + n + '">'; }).join('');
  function plan(k) { mark($('slicers'), k); [].forEach.call($('plans').children, function (x, i) { x.classList.toggle('on', i === k); }); }
  chips($('slicers'), SL, function (k) { clearInterval(auto); plan(k); });
  if (!calm) seen($('plans'), function () { var k = 0; auto = setInterval(function () { plan(++k % 4); if (k === 4) clearInterval(auto); }, 2200); }, 0.6);

  // display box: turns with the scroll, or by hand
  var tc = $('turn'), tg = tc.getContext('2d'), DF = [], ta = 0, tgoal = 0, held = null, hand = false, tshown = -1;
  seen(document.querySelector('#features'), function () { for (var i = 0; i < 13; i++) (function (i) { var im = new Image(); im.onload = function () { im.ok = true; tshown = -1; }; im.src = 'img/d' + two(i) + '.webp'; DF[i] = im; })(i); }, 0.01);
  tc.addEventListener('pointerdown', function (e) { held = [e.clientX, ta]; hand = true; tc.setPointerCapture(e.pointerId); });
  tc.addEventListener('pointermove', function (e) { if (held) tgoal = clamp(held[1] + (held[0] - e.clientX) / 22, 0, 12); });
  ['pointerup', 'pointercancel'].forEach(function (t) { tc.addEventListener(t, function () { held = null; }); });
  function turn() { var r = tc.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return; if (!hand) tgoal = seg(vh - r.top, vh * 0.15, vh * 1.25) * 12; ta += (tgoal - ta) * 0.14; var n = Math.round(ta), im = DF[n]; if (n !== tshown && im && im.ok) { tg.clearRect(0, 0, 900, 900); tg.drawImage(im, 0, 0, 900, 900); tshown = n; } }

  chips($('shelves'), ['My shelf', 'Community'], function (k) { mark($('shelves'), k); [].forEach.call($('shelfv').children, function (x, i) { x.classList.toggle('on', i === k); }); });

  var CH = [['Rocco', 'Who took my banana?'], ['Finn', 'Not me. I only eat fish. And compliments.'], ['Quack', 'I\u2019m not grumpy. This is just my face.', 1], ['Taro', 'Purple box or pink box? Wrong answers only.'], ['Mochi', '*click* *click* *click*']];
  $('chat1').innerHTML = CH.map(function (m) { return '<div class="msg' + (m[2] ? ' me' : '') + '"><i style="background-image:url(img/' + m[0] + '0.webp)"></i><p><b>' + m[0] + '</b>' + m[1] + '</p></div>'; }).join('');
  seen($('chat1'), function () { [].forEach.call($('chat1').children, function (m, i) { setTimeout(function () { m.classList.add('in'); }, calm ? 0 : 250 + i * 650); }); }, 0.4);

  var NUM = 'BXC-1234-5678', typing = 0;
  function check() { clearInterval(typing); $('lic').classList.remove('done'); $('licn').textContent = ''; var k = 0; if (calm) { $('licn').textContent = NUM; $('lic').classList.add('done'); return; } typing = setInterval(function () { $('licn').textContent = NUM.slice(0, ++k); if (k >= NUM.length) { clearInterval(typing); setTimeout(function () { $('lic').classList.add('done'); }, 350); } }, 75); }
  $('licb').addEventListener('click', check); seen($('lic'), check, 0.6);

  // questions
  [['Do I get a printed toy or files?', 'Files. You design your Boxedable on the website, download it, and print it on your own 3D printer.'],
   ['Which switch do I need?', 'Any MX-style keyboard switch. The switch isn\u2019t included, so pick the click you like best.'],
   ['Do I need a multi-color printer?', 'That\u2019s the easiest way. The files come with the colors already set. Every character uses up to 4 filaments in its standard colors, and the box adds the colors you choose.'],
   ['Which slicer can I use?', 'Bambu Studio, OrcaSlicer, Creality Print and Snapmaker Orca open the files with their colors. You also get STL files for other slicers.'],
   ['Can I sell what I print?', 'Yes, with a Commercial pass. It covers physical prints, not the files. Details come at launch.'],
   ['When does it launch?', 'Soon. We\u2019re finishing the last characters now.']].forEach(function (x, i) {
    var d = document.createElement('div'), b = document.createElement('button'), a = document.createElement('div'); d.className = 'qa rv'; b.type = 'button'; b.textContent = x[0]; b.setAttribute('aria-expanded', String(!i)); a.innerHTML = '<p><span></span></p>'; a.firstChild.firstChild.textContent = x[1];
    b.addEventListener('click', function () { b.setAttribute('aria-expanded', String(b.getAttribute('aria-expanded') !== 'true')); }); d.appendChild(b); d.appendChild(a); $('qas').appendChild(d); d.style.setProperty('--d', i); seen(d, function () { d.classList.add('in'); }, 0.1);
  });

  // blinking, one at a time, only those on screen
  if (!calm) (function blink() {
    setTimeout(function () {
      if (Math.random() < 0.4 && idleKey) { blinkUntil = performance.now() + 140; setTimeout(function () { last = -1; }, 150); last = -1; }
      else { var on = toys.filter(function (b) { if (b.style.visibility === 'hidden') return false; var r = b.getBoundingClientRect(); return r.right > 0 && r.left < innerWidth && r.bottom > 0 && r.top < innerHeight; }), b = on[Math.floor(Math.random() * on.length)]; if (b) { b.classList.add('blink'); setTimeout(function () { b.classList.remove('blink'); }, 140); } }
      blink();
    }, 500 + Math.random() * 900);
  })();

  // ---------- run ----------
  if (matchMedia('(hover: hover)').matches && !calm) addEventListener('pointermove', function (e) { mx = e.clientX / innerWidth * 2 - 1; my = e.clientY / innerHeight * 2 - 1; }, { passive: true });
  var lastY = -1;
  pin.addEventListener('scroll', function () { pin.scrollLeft = pin.scrollTop = 0; });   // older browsers without overflow: clip
  function tick(now) {
    requestAnimationFrame(tick);
    goal = clamp((scrollY - T) / beat, 0, B.end);
    cur = calm || Math.abs(goal - cur) < 0.0006 ? goal : cur + (goal - cur) * 0.13; px += (mx - px) * 0.06; py += (my - py) * 0.06;
    var inShow = scrollY < T + show.offsetHeight, moving = Math.abs(cur - last) > 1e-5 || Math.abs(mx - px) + Math.abs(my - py) > 0.004 || dirty || now - born < 1600 || now < pressUntil + 80 || now < blinkUntil + 80;
    if (inShow && moving) { render(now); last = cur; }
    if (scrollY !== lastY) { flow(); lastY = scrollY; }
    if (!inShow) turn();
  }
  addEventListener('resize', function () { size(); lastY = -1; }); if (document.fonts && document.fonts.ready) document.fonts.ready.then(size); size(); cur = goal = clamp((scrollY - T) / beat, 0, B.end); requestAnimationFrame(tick);
  window.__show = { go: function (b) { window.scrollTo(0, T + b * beat); cur = b; last = -1; }, B: B };
})();
