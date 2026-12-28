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
  function counted(b) { clicks++; click(); plus(b); }

  // ---------- the small characters ----------
  var toys = [];
  function fill(b, name, lazy) {
    b.classList.add('toy'); b.insertAdjacentHTML('afterbegin', '<span class="pic"><img class="up" alt="" draggable="false"><img class="dn" alt="" draggable="false"><img class="z" alt="" draggable="false"></span>');
    [].forEach.call(b.querySelectorAll('img'), function (i, k) { if (lazy) i.loading = 'lazy'; i.src = 'img/' + (k === 2 ? 's' + name : name + k) + '.webp'; });
    b.addEventListener('click', function () { counted(b); b.classList.add('press'); clearTimeout(b._t); b._t = setTimeout(function () { b.classList.remove('press'); }, 150); });
    toys.push(b); return b;
  }
  function toy(name) { var b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', 'Press ' + name + ' the ' + KIND[name]); return fill(b, name); }
  document.querySelectorAll('[data-toy]').forEach(function (b) { fill(b, b.dataset.toy, true); });

  // ---------- pictures of the scene ----------
  // every picture was taken by the same camera, so they stack: the board first, then what stands on it. R = where each group sits in the 1100 x 1150 frame
  var R = {"b": [115, 573, 911, 574], "board": [115, 675, 911, 472], "c": [180, 525, 568, 446], "d": [115, 0, 706, 1003], "q": [254, 545, 494, 426], "h": [-150, -750, 1118, 1721], "l": [173, 389, 575, 582], "r": [224, 541, 533, 437], "t": [115, 17, 868, 1089], "sw": [598, 752], "tags": [[782, 745], [338, 476], [776, 955]]}, IM = {}, two = function (n) { return (n < 10 ? '0' : '') + n; };
  function grp(k) { return k === 'board' ? 'board' : /^[bhrld]\d\d$/.test(k) ? k.charAt(0) : /^dv/.test(k) ? 'd' : /^t[ev\d]/.test(k) ? 't' : /^[cpz][A-Z]/.test(k) ? 'c' : 'q'; }
  var FACE = ['Grumpy', 'Sleepy', 'Angry', 'Surprised', 'Side-eye', 'Asleep'], MOODS = ['grumpy', 'sleepy', 'angry', 'surprised', 'judging you', 'asleep'], TEX = ['Waves', 'Bricks', 'Honeycomb', 'Knitted', 'Smooth'];
  var COL = [['Blue', '#2F62DB'], ['Pink', '#FF7E9E'], ['Lime', '#A6D93B'], ['Purple', '#7A4CC9'], ['Red', '#E5484D']], LOOKS = [[0, 0], [1, 0], [1, 2], [2, 4], [2, 1], [3, 3], [4, 1]];
  var CAST = ['Quack', 'Rocco', 'Bluebell', 'Finn', 'Mochi', 'Nugget', 'Taro', 'Peanut', 'Mallow', 'Churro', 'Pebble'];
  var DUO = [['Orange and cream', '#FF8A3D', '#F7E3BF', 'd33'], ['Teal and yellow', '#12908A', '#F9C22B', 'dv0'], ['Purple and pink', '#7A4CC9', '#FF7E9E', 'dv1'], ['White and blue', '#F4F4F2', '#2F62DB', 'dv2']];
  var TRAY = [['Rounded', 't35'], ['Keycap', 'tv0'], ['Fence', 'tv1'], ['Egg', 'tv2'], ['Crate', 'tv3'], ['Classic', 'tv4']];
  var N = { h: 44, r: 36, l: 22, b: 22, d: 34 }, LIST = ['board', 'h00', 'up'], i, j, dirty = true;
  function range(p, step) { for (var i = 0; i < N[p]; i += step) LIST.push(p + two(i)); }
  range('h', 4); range('h', 1); range('r', 3); range('r', 1); range('l', 3); range('b', 3); range('l', 1); range('b', 1); LIST.push('dn', 'fAsleep');
  FACE.slice(1).forEach(function (f) { LIST.push('f' + f); }); for (i = 0; i < 5; i++) LIST.push('n' + i); for (i = 0; i < 5; i++) for (j = 0; j < 5; j++) LIST.push('m' + i + j);
  CAST.slice(1).forEach(function (n) { LIST.push('c' + n); }); CAST.slice(1).forEach(function (n) { LIST.push('p' + n, 'z' + n); });
  range('d', 3); range('d', 1); LIST.push('dv0', 'dv1', 'dv2', 'te'); for (i = 0; i < 4; i++) for (j = 0; j < 6; j++) LIST.push('t' + i + j); for (i = 0; i < 5; i++) LIST.push('tv' + i);
  LIST = LIST.filter(function (k, i) { return LIST.indexOf(k) === i; });
  (function () { var at = 0; function next() { if (at >= LIST.length) return; var k = LIST[at++], m = IM[k] = new Image(); m.onload = function () { m.ok = true; dirty = true; next(); }; m.onerror = next; m.src = 'img/' + k + '.webp'; } for (var q = 0; q < 8; q++) next(); })();
  function near(k) {   // a frame that isn't here yet: use the closest one that is
    if (IM[k] && IM[k].ok) return IM[k]; var m = /^([hrlbd])(\d\d)$/.exec(k), n, d, a;
    if (m) for (n = +m[2], d = 1; d < 9; d++) { a = IM[m[1] + two(Math.max(0, n - d))]; if (a && a.ok) return a; a = IM[m[1] + two(n + d)]; if (a && a.ok) return a; }
    return null;
  }

  // ---------- chapters: the show runs on beats tied to the scroll ----------
  var B = { place: 0.35, spin: 1.95, lift: 3.05, mood: 4.75, yours: 7.0, cast: 9.5, disp: 12.35, tray: 15.0, end: 17.6 }, MOOD = 0.35, PER = 0.235;
  var CH = [['Start', 0], ['Quack', 2.1], ['Switch inside', 3.75], ['Moods', B.mood + 0.3], ['Make it yours', B.yours + 0.9], ['Characters', B.cast + 0.25], ['Display box', B.disp + 1.45], ['Storage', B.tray + 1.4]];
  function chips(host, names, fn) { names.forEach(function (x, k) { var b = document.createElement('button'); b.type = 'button'; b.textContent = x; b.setAttribute('aria-pressed', String(!k)); b.addEventListener('click', function () { fn(k); }); host.appendChild(b); }); }
  function mark(host, k) { if (host._k === k) return; host._k = k; [].forEach.call(host.children, function (b, i) { b.setAttribute('aria-pressed', String(i === k)); }); }
  var pick = {}, pickAt = {};   // what the visitor chose by hand; scrolling on takes over again
  function choose(what, v) { pick[what] = v; pickAt[what] = cur; dirty = true; }
  function chosen(what, auto) { if (pick[what] != null && Math.abs(cur - pickAt[what]) > 0.22) pick[what] = null; return pick[what] != null ? pick[what] : auto; }
  chips($('faces'), FACE, function (k) { choose('mood', k); });
  function autoLook() { return LOOKS[clamp(Math.floor((cur - B.yours - 0.8) / 0.22), 0, LOOKS.length - 1)]; }
  chips($('tx'), TEX, function (k) { choose('look', [chosen('look', autoLook())[0], k]); });
  function dot(host, name, c, c2, fn) { var b = document.createElement('button'); b.type = 'button'; b.style.setProperty('--c', c); if (c2) b.style.setProperty('--c2', c2); b.setAttribute('aria-label', name); b.addEventListener('click', fn); host.appendChild(b); }
  COL.forEach(function (c, k) { dot($('sw'), c[0], c[1], '', function () { choose('look', [k, chosen('look', autoLook())[1]]); }); });
  DUO.forEach(function (c, k) { dot($('duo'), c[0], c[1], c[2], function () { choose('duo', k); if (cur < B.disp + 1.4) go(B.disp + 1.5); }); });
  chips($('trays'), TRAY.map(function (t) { return t[0]; }), function (k) { choose('tray', k); if (cur < B.tray + 1.25) go(B.tray + 1.4); });
  CAST.forEach(function (n, k) { var b = document.createElement('button'); b.type = 'button'; b.className = 'tile'; b.setAttribute('aria-pressed', String(!k)); b.innerHTML = '<img src="img/' + n + '0.webp" alt=""><b></b>'; b.lastChild.textContent = n; b.addEventListener('click', function () { choose('cast', k); if (sound) click(); }); $('tiles').appendChild(b); });
  $('tiles').insertAdjacentHTML('beforeend', '<div class="tile soon"><i>?</i><b>Soon</b></div>');
  CH.forEach(function (c) { var b = document.createElement('button'); b.type = 'button'; b.title = c[0]; b.setAttribute('aria-label', c[0]); b.addEventListener('click', function () { go(c[1]); }); $('dots').appendChild(b); });

  // ---------- layout ----------
  var show = $('show'), pin = $('pin'), cv = $('cv'), g = cv.getContext('2d'), W, H, T, wide, beat, dpr, u, fx, fy, cur = 0, goal = 0, mx = 0, my = 0, px = 0, py = 0;
  function size() {
    W = pin.clientWidth; H = pin.clientHeight; wide = W > 1000; T = show.offsetTop; beat = (show.offsetHeight - H) / B.end; dpr = Math.min(devicePixelRatio || 1, 2, 2600 / Math.max(W, H));
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    // u: screen pixels per picture pixel. The whole square board always fits
    u = wide ? Math.min((H - 66) / 1150, W * 0.56 / 960) : Math.min(W * 0.97 / 960, H * 0.56 / 760);
    fx = wide ? Math.min(W * 0.69, W / 2 + Math.max(600, W * 0.43) - 460 * u) : W / 2; fy = H - (wide ? Math.max(6, (H - 66 - 1150 * u) * 0.42) : 6);
    dirty = true;
  }
  function go(b) { window.scrollTo({ top: T + b * beat, behavior: calm ? 'auto' : 'smooth' }); }
  document.querySelectorAll('[data-go]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); go(CH[+a.dataset.go][1]); }); });
  document.querySelectorAll('a[href^="#"]:not([data-go])').forEach(function (a) { a.addEventListener('click', function (e) { var t = $(a.getAttribute('href').slice(1)); if (!t) return; e.preventDefault(); window.scrollTo({ top: t.id === 'top' ? 0 : t.getBoundingClientRect().top + scrollY - (t.id === 'shelf' ? 0 : 60), behavior: calm ? 'auto' : 'smooth' }); }); });

  // ---------- one frame ----------
  var born = performance.now(), blinkUntil = 0, pressUntil = 0, idle = '', wasDown = false, who = 0, whoAt = -1e4, whoOld = 0, last = -1, busyUntil = 0, shift = 0;
  function put(k, dy, sx, sy, al) {
    var im = near(k), r = R[grp(k)]; if (!im || !r) return;
    g.globalAlpha = al == null ? 1 : al; if (sx) { var bx = r[0] + r[2] / 2, by = 985; g.save(); g.translate(bx, by + (dy || 0)); g.scale(sx, sy); g.translate(-bx, -by); g.drawImage(im, r[0], r[1], r[2], r[3]); g.restore(); } else g.drawImage(im, r[0], r[1] + (dy || 0), r[2], r[3]); g.globalAlpha = 1;
  }
  function cap(id, a, b, c, d) {
    var i = a < 0 ? 1 : ease(seg(cur, a, b)), o = ease(seg(cur, c, d)), v = i * (1 - o), e = $(id), y = (1 - i) * 54 - o * 60;
    e.style.visibility = v > 0.01 ? 'visible' : 'hidden'; e.style.opacity = v; e.style.transform = 'translate3d(' + (wide ? '0' : '-50%') + ',' + (id === 'c0' && !wide ? -y : y) + 'px,0)'; e.style.pointerEvents = v > 0.6 ? 'auto' : 'none';
  }
  var SX = function (x) { return fx + (x - 550) * u; }, SY = function (y) { return fy + shift + (y - 1150) * u; };
  function tag(id, v, x, y) { var t = $(id); t.style.visibility = v > 0.01 ? 'visible' : 'hidden'; if (v <= 0.01) return; t.style.opacity = v; var left = t.classList.contains('l'); t.style.transform = 'translate3d(' + SX(x) + 'px,' + SY(y) + 'px,0) translate(' + (left ? '-100%' : '0') + ',-50%)'; t.children[0].style.transform = 'scaleX(' + v + ')'; t.children[1].style.transform = 'scale(' + (0.7 + v * 0.3) + ')'; }
  function show1(now) {
    var c = cur, bg = 'board', key = 'up', dy = 0, sx = 0, sy = 0, al = 1, under = '', q, k, up = 0, a, live = false;
    idle = '';
    if (c < B.spin) { q = Math.round(seg(c, B.place, B.spin - 0.1) * 43); key = 'h' + two(q); if (q >= 43) { key = 'up'; idle = 'Q'; } else if (!calm) dy = Math.sin(now / 900) * 7 * (1 - seg(q, 0, 9)); live = q < 9; if (q === 22 && !wasDown) { wasDown = true; click(true); } if (q < 18) wasDown = false; }
    else if (c < B.lift) { q = Math.round(ease(seg(c, B.spin, B.lift - 0.1)) * 36) % 36; key = q ? 'r' + two(q) : 'up'; if (!q) idle = 'Q'; }
    else if (c < B.mood - 0.1) { up = ease(seg(c, B.lift, B.lift + 0.6)) * (1 - Math.pow(seg(c, B.mood - 0.62, B.mood - 0.34), 2)); q = Math.round(up * 21); if (q) { key = 'l' + two(q); bg = 'b' + two(q); } else if (c > B.mood - 0.34 && c < B.mood - 0.24) key = 'dn'; if (key === 'dn' && !wasDown) { wasDown = true; click(true); plus($('main'), 'Click!'); } if (q > 3) wasDown = false; }
    else if (c < B.yours) { k = chosen('mood', clamp(Math.floor((c - B.mood - 0.1) / MOOD), 0, 5)); key = k ? 'f' + FACE[k] : 'up'; if (!k) idle = 'Q'; mark($('faces'), k); var mw = $('mood'); if (mw._m !== k) { mw._m = k; mw.textContent = MOODS[k]; mw.classList.remove('go'); void mw.offsetWidth; if (!calm) mw.classList.add('go'); } }
    else if (c < B.cast - 0.18) { q = Math.floor(seg(c, B.yours + 0.15, B.yours + 0.72) * 5.99); if (q < 1 && !pick.look) key = 'up'; else if (q < 5 && !pick.look) key = 'n' + (q - 1); else { a = chosen('look', autoLook()); key = 'm' + a[0] + a[1]; mark($('sw'), a[0]); mark($('tx'), a[1]); } }
    else if (c < B.disp - 0.12) {   // character select: the old one hops off, the new one drops in
      k = chosen('cast', clamp(Math.floor((c - B.cast - 0.12) / PER), 0, CAST.length - 1)); if (k !== who) { whoOld = who; who = k; whoAt = now; busyUntil = now + 700; }
      mark($('tiles'), k); q = calm ? 1 : (now - whoAt) / 1000; key = who ? 'c' + CAST[who] : 'up'; idle = CAST[who];
      if (q < 0.13) { key = whoOld ? 'c' + CAST[whoOld] : 'up'; a = q / 0.13; dy = -60 * a; al = 1 - a; } else if (q < 0.62) { a = q - 0.13; if (a < 0.2) { dy = -330 * (1 - Math.pow(a / 0.2, 2)); al = Math.min(1, a / 0.06); sx = 0.97; sy = 1.05; } else { a = (a - 0.2) / 0.29; var w = Math.exp(-4 * a) * Math.cos(a * 11); sx = 1 + 0.085 * w; sy = 1 - 0.13 * w; } }
      var nm = $('who'); if (nm._k !== k) { nm._k = k; nm.children[0].textContent = CAST[k]; nm.children[1].textContent = KIND[CAST[k]].replace(/(^| )[a-z]/g, function (m) { return m.toUpperCase(); }); }
    }
    else if (c < B.tray - 0.1) { q = Math.round(seg(c, B.disp, B.disp + 1.3) * 33); k = chosen('duo', c < B.disp + 1.72 ? 0 : clamp(1 + Math.floor((c - B.disp - 1.72) / 0.22), 1, 3)); key = q < 33 && pick.duo == null ? 'd' + two(q) : DUO[k][3]; mark($('duo'), k); if (key === 'd33' && !wasDown) { wasDown = true; click(true); } if (q < 25) wasDown = false; }
    else { q = seg(c, B.tray + 0.05, B.tray + 1.15) * 24; k = chosen('tray', c < B.tray + 1.45 ? 0 : clamp(1 + Math.floor((c - B.tray - 1.45) / 0.19), 1, 5)); mark($('trays'), k); if (pick.tray != null || q >= 24) key = TRAY[k][1]; else { q = Math.floor(q); key = q || c > B.tray + 0.1 ? 't' + Math.floor(q / 6) + q % 6 : 'te'; } }
    if (idle && now < pressUntil) key = idle === 'Q' || idle === 'Quack' ? 'dn' : 'p' + idle; else if (idle && now < blinkUntil && !sx && !dy) key = idle === 'Q' || idle === 'Quack' ? 'fAsleep' : 'z' + idle;
    // scene slides: on phones the first picture sits higher, above the words
    shift = wide ? 0 : -(H * 0.36) * (1 - ease(seg(c, 0.3, 1.0)));
    var enter = calm ? 1 : out(seg(now - born, 100, 900));
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, cv.width, cv.height);
    var jx = px * -9 * (wide ? 1 : 0), jy = py * -5 * (wide ? 1 : 0);
    g.setTransform(u * dpr, 0, 0, u * dpr, (fx - 550 * u + jx) * dpr, (fy + shift - 1150 * u + jy + (1 - enter) * 120) * dpr); g.globalAlpha = 1; g.imageSmoothingQuality = 'high';
    put(bg); if (key.charAt(0) === 'h') dy -= (1 - enter) * 420; put(key, dy, sx, sy, al);
    // the pressable area follows the character
    var m = $('main'), r = R.q; m.style.width = r[2] * u + 'px'; m.style.height = r[3] * u + 'px'; m.style.transform = 'translate3d(' + SX(r[0]) + 'px,' + SY(r[1]) + 'px,0)'; m.style.pointerEvents = idle ? 'auto' : 'none'; m.setAttribute('aria-label', 'Press ' + (idle && idle !== 'Q' ? idle : 'Quack'));
    tag('t1', ease(seg(c, B.lift + 0.45, B.lift + 0.7)) * (1 - ease(seg(c, B.mood - 0.75, B.mood - 0.62))), R.sw[0], R.sw[1]);
    var gone = 1 - ease(seg(c, B.tray - 0.4, B.tray - 0.25)); tag('t2', ease(seg(c, B.disp + 0.8, B.disp + 0.95)) * gone, R.tags[0][0], R.tags[0][1]); tag('t3', ease(seg(c, B.disp + 1.28, B.disp + 1.42)) * gone, R.tags[1][0], R.tags[1][1]); tag('t4', ease(seg(c, B.disp + 0.45, B.disp + 0.6)) * gone, R.tags[2][0], R.tags[2][1]);
    var wv = ease(seg(c, B.cast - 0.1, B.cast + 0.1)) * (1 - ease(seg(c, B.disp - 0.3, B.disp - 0.14))), wn = $('who'); wn.style.visibility = wv > 0.01 ? 'visible' : 'hidden'; wn.style.opacity = wv; wn.style.transform = 'translate3d(' + SX(550) + 'px,' + SY(wide ? 505 : 560) + 'px,0) translate(-50%,-100%)';
    cap('c0', -1, 0, 0.45, 0.95); cap('c1', 1.75, 2.0, 2.8, 3.02); cap('c2', 3.1, 3.35, 4.2, 4.45); cap('c3', 4.6, 4.85, 6.75, 6.95); cap('c4', 6.98, 7.22, 9.05, 9.28); cap('c5', 9.3, 9.55, B.disp - 0.32, B.disp - 0.12); cap('c6', B.disp - 0.1, B.disp + 0.15, B.tray - 0.38, B.tray - 0.18); cap('c7', B.tray - 0.14, B.tray + 0.1, 99, 100);
    q = 1 - ease(seg(c, 0.15, 0.5)); $('hint').style.opacity = q; $('hint').style.visibility = q > 0.01 ? 'visible' : 'hidden'; $('hint').style.transform = 'translate3d(-50%,' + (1 - q) * 30 + 'px,0)';
    for (k = 0; k < CH.length - 1 && c > (CH[k][1] + CH[k + 1][1]) / 2; k++); if ($('dots')._k !== k) { $('dots')._k = k; [].forEach.call($('dots').children, function (b, i) { b.setAttribute('aria-current', String(i === k)); }); }
    return live && !calm;
  }
  $('main').addEventListener('click', function () { if (!idle) return; click(); plus($('main')); pressUntil = performance.now() + 150; dirty = true; });

  // ---------- the rest of the page ----------
  var words = $('words'); words.innerHTML = words.textContent.split(' ').map(function (w) { return '<span>' + w + '</span>'; }).join(' ');
  var par = [].slice.call(document.querySelectorAll('[data-par]')), steps = $('steps'), lis = [].slice.call(steps.querySelectorAll('li')), vh = innerHeight;
  var mid = function (e) { var r = e.getBoundingClientRect(); return r.top + r.height / 2; };
  function flow() {
    vh = innerHeight; var r = words.getBoundingClientRect(), p, i;
    if (r.top < vh && r.bottom > -vh) { p = seg(vh * 0.86 - r.top, 0, r.height + vh * 0.28) * words.children.length; for (i = 0; i < words.children.length; i++) words.children[i].classList.toggle('lit', i < p); }
    par.forEach(function (e) { var h = e.parentElement.getBoundingClientRect(); if (h.bottom < -200 || h.top > vh + 200) return; var t = clamp((h.top + h.height / 2 - vh / 2) / vh, -1, 1); if (calm) t = 0; e.style.transform = 'translate3d(0,' + (-t * e.dataset.par) + 'px,0)' + (e.hasAttribute('data-zoom') ? ' scale(' + mix(1, 0.8, clamp(t, 0, 1)) + ')' : ''); });
    r = steps.getBoundingClientRect(); p = seg(vh * 0.78 - r.top, 0, Math.max(r.height, vh * 0.42)); steps.firstElementChild.style.transform = innerWidth > 640 ? 'scaleX(' + p + ')' : 'scaleY(' + p + ')'; lis.forEach(function (l, i) { l.classList.toggle('on', p > i / 3.1); });
wood();
    r = $('vid').getBoundingClientRect(); if (r.top < vh * 1.3 && r.bottom > -100) $('vid').style.transform = calm ? '' : 'scale(' + mix(0.62, 1, ease(seg(vh - r.top, 0, vh * 0.75))) + ')';
    r = $('last').getBoundingClientRect(); if (r.top < vh && !calm) $('last').firstElementChild.style.transform = 'translate3d(0,' + mix(-6, 5, seg(vh - r.top, 0, r.height + 100)) + '%,0)';
    $('bar').style.transform = 'scaleX(' + clamp(scrollY / (document.documentElement.scrollHeight - vh), 0, 1) + ')';
  }

  // things that start when they come into view
  function seen(e, fn, th) { var o = new IntersectionObserver(function (x) { x.forEach(function (n) { if (n.isIntersecting) { o.disconnect(); fn(); } }); }, { threshold: th || 0.25 }); o.observe(e); }
  document.querySelectorAll('.rv').forEach(function (e) { e.style.setProperty('--d', [].indexOf.call(e.parentElement.children, e) % 5); seen(e, function () { e.classList.add('in'); }, 0.12); });

  // tabs with a sliding highlight
  function tabs(host, names, fn) { chips(host, names, fn); var col = host.classList.contains('two') ? 2 : 4; return function (k) { mark(host, k); host.style.setProperty('--k', k); host.style.setProperty('--kx', k % 2); host.style.setProperty('--ky', Math.floor(k / 2)); }; }

  // print plan: real numbers from the customizer's plan, and Quack printing layer by layer
  var PL = [['Bambu Studio', 'Bambu Lab A1', 472, 111, 325, 72, 147, 38], ['OrcaSlicer', 'Bambu Lab A1', 472, 111, 325, 72, 147, 38], ['Creality Print', 'Creality K2 / K1 with CFS', 403, 60, 276, 33, 127, 26], ['Snapmaker Orca', 'Snapmaker U1', 160, 60, 92, 33, 68, 26]];
  var hm = function (m) { m = Math.round(m); return Math.floor(m / 60) + ' h ' + m % 60 + ' min'; }, num = [0, 0], numT = 0, bed = $('bed'), layer = -1, layerOn = false;
  function plan(k) {
    setS(k); var p = PL[k], a = num.slice(), t0 = performance.now(); $('pnm').textContent = p[0] + ' on a ' + p[1]; cancelAnimationFrame(numT);
    (function step(n) { var t = calm ? 1 : clamp((performance.now() - t0) / 800, 0, 1), e = out(t); num = [mix(a[0], p[2], e), mix(a[1], p[3], e)]; $('nt').textContent = hm(num[0]); $('ng').textContent = Math.round(num[1]) + ' g'; if (t < 1) numT = requestAnimationFrame(step); })();
    [['pc1', p[4], p[5]], ['pc2', p[6], p[7]]].forEach(function (x) { var e = $(x[0]); e.children[0].children[1].textContent = hm(x[1]) + ', ' + x[2] + ' g'; e.children[1].firstElementChild.style.setProperty('--w', x[1] / 472 * 100 + '%'); });
    layer = performance.now(); layerOn = true; bed.classList.remove('done');
  }
  var setS = tabs($('slicers'), PL.map(function (p) { return p[0]; }), plan), printed = false;
  function printing(now) { if (!layerOn) return; var t = calm ? 1 : clamp((now - layer) / 4200, 0, 1); bed.style.setProperty('--p', 3 + t * 84); if (t >= 1) { layerOn = false; bed.style.setProperty('--p', 100); bed.classList.add('done'); } }
  setS(0); seen(bed, function () { plan(0); }, 0.35);

  // the shelf: a wide picture that travels past
  var sh = $('shelf'), W0 = $('wd0'), W1 = $('wd1'), setW = tabs($('shelves'), ['My shelf', 'Community'], function (k) { setW(k); W0.classList.toggle('off', k === 1); W1.classList.toggle('off', k === 0); $('wdt').innerHTML = k ? 'The <span class="y">community shelf</span>' : 'Your own <span class="y">3D shelf</span>'; $('wdp').textContent = k ? 'Walk past designs by other members, like your favorites, and share yours.' : 'Save up to 300 designs and see them all standing together.'; });
  function wood() { var r = sh.getBoundingClientRect(); if (r.top > vh || r.bottom < 0) return; var t = seg(-r.top, -vh * 0.6, r.height - vh * 0.7), w = W0.offsetWidth - innerWidth; W0.style.transform = W1.style.transform = 'translate3d(' + -Math.max(0, w) * (calm ? 0.3 : t) + 'px,' + (-t * 9) + '%,0)'; }

  // chat
  var CT = [['Rocco', 'Who took my banana?'], ['Finn', 'Not me. I only eat fish. And compliments.'], ['Quack', 'I\u2019m not grumpy. This is just my face.', 1], ['Mochi', '*click* *click* *click*'], ['Taro', 'Pink box or purple box? Wrong answers only.'], ['Quack', 'Blue. With waves.', 1], ['Nugget', 'Look at us! <img src="img/real3.webp" alt="">'], ['Rocco', 'My good side. Finally.']], cn = 0, talkOn = false;
  function msg(m, body) { return '<div class="msg' + (m[2] ? ' me' : '') + '"><i style="background-image:url(img/' + m[0] + '0.webp)"></i><p><b>' + m[0] + '</b>' + body + '</p></div>'; }
  function say() { var box = $('chat1'), m = CT[cn++ % CT.length]; box.insertAdjacentHTML('beforeend', msg(m, '<span class="dotsy"><u></u><u></u><u></u></span>')); var e = box.lastChild; setTimeout(function () { e.outerHTML = msg(m, m[1]).replace('class="msg', 'style="animation:none" class="msg'); while (box.children.length > 7) box.removeChild(box.firstChild); }, 850); }
  if (calm) $('chat1').innerHTML = CT.slice(0, 5).map(function (m) { return msg(m, m[1]); }).join('');
  else { new IntersectionObserver(function (x) { talkOn = x[0].isIntersecting; }, { threshold: 0.3 }).observe($('chat1')); setInterval(function () { if (talkOn && !document.hidden) say(); }, 2100); }

  // license
  var NUM = 'BXC-1234-5678', typing = 0, lc = $('lcard'), li = lc.firstElementChild;
  function check() { clearInterval(typing); $('license').classList.remove('done'); $('licn').textContent = ''; var k = 0; if (calm) { $('licn').textContent = NUM; $('license').classList.add('done'); return; } typing = setInterval(function () { $('licn').textContent = NUM.slice(0, ++k); if (k >= NUM.length) { clearInterval(typing); setTimeout(function () { $('license').classList.add('done'); }, 350); } }, 75); }
  $('licb').addEventListener('click', check); seen(lc, check, 0.5);
  if (!calm) lc.addEventListener('pointermove', function (e) { var r = lc.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height; li.style.setProperty('--rx', (x - 0.5) * 22); li.style.setProperty('--ry', (0.5 - y) * 16); li.style.setProperty('--sh', 130 - x * 190); });
  lc.addEventListener('pointerleave', function () { li.style.setProperty('--rx', 0); li.style.setProperty('--ry', 0); });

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
      if (idle && scrollY < T + show.offsetHeight) { blinkUntil = performance.now() + 140; setTimeout(function () { dirty = true; }, 150); dirty = true; }
      else { var on = toys.filter(function (b) { if (b.style.visibility === 'hidden') return false; var r = b.getBoundingClientRect(); return r.right > 0 && r.left < innerWidth && r.bottom > 0 && r.top < innerHeight; }), b = on[Math.floor(Math.random() * on.length)]; if (b) { b.classList.add('blink'); setTimeout(function () { b.classList.remove('blink'); }, 140); } }
      blink();
    }, 1100 + Math.random() * 1700);
  })();

  // ---------- run ----------
  if (matchMedia('(hover: hover)').matches && !calm) addEventListener('pointermove', function (e) { mx = e.clientX / innerWidth * 2 - 1; my = e.clientY / innerHeight * 2 - 1; }, { passive: true });
  var lastY = -1, live = true;
  pin.addEventListener('scroll', function () { pin.scrollLeft = pin.scrollTop = 0; });   // older browsers without overflow: clip
  function tick(now) {
    requestAnimationFrame(tick);
    goal = clamp((scrollY - T) / beat, 0, B.end); cur = calm || Math.abs(goal - cur) < 0.0006 ? goal : cur + clamp((goal - cur) * 0.13, -0.6, 0.6); px += (mx - px) * 0.06; py += (my - py) * 0.06;
    var inShow = scrollY < T + show.offsetHeight, moving = live || dirty || Math.abs(cur - last) > 1e-5 || Math.abs(mx - px) + Math.abs(my - py) > 0.004 || now - born < 1200 || now < busyUntil || now < pressUntil + 80 || now < blinkUntil + 80;
    if (inShow && moving) { dirty = false; live = show1(now); last = cur; }
    if (scrollY !== lastY) { flow(); lastY = scrollY; }
    if (!inShow) printing(now);
  }
  addEventListener('resize', function () { size(); lastY = -1; }); size(); cur = goal = clamp((scrollY - T) / beat, 0, B.end); requestAnimationFrame(tick);
  window.__show = { go: function (b) { window.scrollTo(0, T + b * beat); cur = b; dirty = true; }, B: B };
})();
