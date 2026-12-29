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
  // everything was taken by the same camera, in a frame of 1100 x 1150. Moving parts are two small videos; things that stand still are pictures on top of the board. R = where each group sits in the frame
  var R = {"board": [115, 675, 911, 472], "c": [180, 525, 568, 446], "d": [115, 396, 688, 607], "q": [254, 545, 494, 426], "t": [115, 486, 868, 620], "hand": [-150, -452, 1224, 1608], "show": [113, 0, 920, 1152], "at": {"r": [0, 72], "l": [72, 36], "d": [108, 56], "t": [164, 44], "h": [0, 80]}, "ix": {"hand": {"c": "avc1.640028", "d": "AWQAKP/hABxnZAAorLQDcBI01AQEBQAAAwABAAADADwPGDKgAQAFaM4yyLD9+PgA", "w": 1760, "h": 1152, "s": [[1276, 42682], [43958, 1808], [45766, 2209], [47975, 2311], [50286, 52124], [102410, 2316], [104726, 2515], [107241, 2238], [109479, 53116], [162595, 2666], [165261, 2522], [167783, 2495], [170278, 52594], [222872, 2479], [225351, 2511], [227862, 2714], [230576, 52541], [283117, 2518], [285635, 2447], [288082, 2478], [290560, 52389], [342949, 2283], [345232, 2326], [347558, 2264], [349822, 51439], [401261, 2451], [403712, 2508], [406220, 2528], [408748, 51046], [459794, 2255], [462049, 2111], [464160, 2356], [466516, 50526], [517042, 2087], [519129, 2302], [521431, 2279], [523710, 50618], [574328, 1640], [575968, 1921], [577889, 1850], [579739, 55674], [635413, 126], [635539, 60], [635599, 1605], [637204, 50128], [687332, 2732], [690064, 3648], [693712, 4008], [697720, 50728], [748448, 4269], [752717, 4719], [757436, 4925], [762361, 53433], [815794, 4123], [819917, 3792], [823709, 3394], [827103, 55225], [882328, 3313], [885641, 3346], [888987, 3217], [892204, 54473], [946677, 2904], [949581, 2958], [952539, 2800], [955339, 51873], [1007212, 2595], [1009807, 2724], [1012531, 2600], [1015131, 48109], [1063240, 2247], [1065487, 2623], [1068110, 1813], [1069923, 38881], [1108804, 1345], [1110149, 1075], [1111224, 979], [1112203, 31533], [1143736, 611], [1144347, 474], [1144821, 299]]}, "scenes": {"c": "avc1.64002a", "d": "AWQAKv/hABxnZAAqrLQDmBI01AQEBQAAAwABAAADADwPGDKgAQAFaM4yyLD9+PgA", "w": 1840, "h": 1152, "s": [[1932, 32371], [34303, 3221], [37524, 3870], [41394, 3865], [45259, 37036], [82295, 2779], [85074, 3461], [88535, 3603], [92138, 36387], [128525, 2456], [130981, 3146], [134127, 3227], [137354, 34883], [172237, 2609], [174846, 3270], [178116, 3423], [181539, 35644], [217183, 2348], [219531, 3346], [222877, 3432], [226309, 35265], [261574, 2842], [264416, 3448], [267864, 3431], [271295, 34566], [305861, 2228], [308089, 2812], [310901, 2938], [313839, 33652], [347491, 2659], [350150, 3402], [353552, 3533], [357085, 33819], [390904, 2764], [393668, 3451], [397119, 3443], [400562, 35633], [436195, 2366], [438561, 3289], [441850, 3374], [445224, 35789], [481013, 2618], [483631, 3258], [486889, 3440], [490329, 35699], [526028, 2388], [528416, 3105], [531521, 3606], [535127, 35098], [570225, 3128], [573353, 3778], [577131, 3963], [581094, 37085], [618179, 2979], [621158, 3905], [625063, 4363], [629426, 38008], [667434, 3016], [670450, 3972], [674422, 4270], [678692, 38146], [716838, 3328], [720166, 3784], [723950, 4065], [728015, 37975], [765990, 3527], [769517, 4037], [773554, 4306], [777860, 38080], [815940, 3334], [819274, 4344], [823618, 4410], [828028, 38369], [866397, 1402], [867799, 2000], [869799, 2168], [871967, 37892], [909859, 2307], [912166, 2611], [914777, 2695], [917472, 37381], [954853, 2487], [957340, 2859], [960199, 2977], [963176, 37199], [1000375, 3040], [1003415, 3148], [1006563, 3162], [1009725, 37391], [1047116, 2937], [1050053, 2953], [1053006, 3070], [1056076, 37136], [1093212, 2774], [1095986, 2983], [1098969, 3013], [1101982, 37186], [1139168, 2665], [1141833, 2871], [1144704, 2773], [1147477, 37241], [1184718, 2362], [1187080, 2299], [1189379, 2537], [1191916, 36850], [1228766, 1861], [1230627, 1457], [1232084, 955], [1233039, 51583], [1284622, 1401], [1286023, 1355], [1287378, 1731], [1289109, 50453], [1339562, 1787], [1341349, 2585], [1343934, 2301], [1346235, 49361], [1395596, 1871], [1397467, 2220], [1399687, 2869], [1402556, 49000], [1451556, 2657], [1454213, 2520], [1456733, 2478], [1459211, 48559], [1507770, 1559], [1509329, 1535], [1510864, 1611], [1512475, 47730], [1560205, 2085], [1562290, 2328], [1564618, 1969], [1566587, 48192], [1614779, 1052], [1615831, 1283], [1617114, 1408], [1618522, 46165], [1664687, 1425], [1666112, 1325], [1667437, 1994], [1669431, 44528], [1713959, 1804], [1715763, 1571], [1717334, 479], [1717813, 45086], [1762899, 316], [1763215, 119], [1763334, 12], [1763346, 45519], [1808865, 1286], [1810151, 2290], [1812441, 2183], [1814624, 51325], [1865949, 2382], [1868331, 1869], [1870200, 1871], [1872071, 48488], [1920559, 2569], [1923128, 2487], [1925615, 2339], [1927954, 43317], [1971271, 1971], [1973242, 1241], [1974483, 43], [1974526, 39832], [2014358, 1064], [2015422, 1332], [2016754, 1541], [2018295, 38951], [2057246, 1944], [2059190, 1541], [2060731, 2072], [2062803, 35788], [2098591, 1520], [2100111, 1470], [2101581, 7524], [2109105, 45613], [2154718, 1147], [2155865, 1373], [2157238, 1823], [2159061, 44772], [2203833, 1498], [2205331, 1810], [2207141, 1882], [2209023, 41981], [2251004, 1267], [2252271, 8095], [2260366, 1401], [2261767, 49999], [2311766, 2515], [2314281, 2455], [2316736, 2735], [2319471, 41455], [2360926, 3813], [2364739, 3578], [2368317, 3155], [2371472, 45689], [2417161, 8524], [2425685, 1339], [2427024, 1726], [2428750, 54782], [2483532, 1923], [2485455, 2168], [2487623, 2216], [2489839, 45752], [2535591, 2811], [2538402, 2310], [2540712, 1250]]}}, "shop": [["a_Peanut", 22.23, 46.783, 12.027], ["a_Rocco", 36.351, 45.565, 11.014], ["a_Pebble", 49.73, 46.261, 11.486], ["a_Churro", 63.176, 46.522, 11.892], ["a_Finn", 14.054, 59.391, 12.297], ["a_Bluebell", 28.514, 58.957, 11.824], ["a_Nugget", 42.838, 57.565, 11.757], ["a_Taro", 56.622, 59.13, 12.432], ["a_Mochi", 68.986, 58.0, 14.73], ["b_Rocco", 26.824, 41.217, 16.689], ["b_Taro", 49.527, 41.217, 17.23], ["b_Bluebell", 13.919, 52.783, 17.635], ["b_Finn", 37.635, 52.783, 17.5], ["b_Mochi", 60.878, 52.783, 19.054], ["c_3", 37.635, 45.913, 21.216], ["c_1", 19.257, 56.783, 21.351], ["c_2", 56.892, 55.391, 22.365]], "sw": [598, 752], "tags": [[782, 745], [338, 476], [776, 955]]}, IM = {}, two = function (n) { return (n < 10 ? '0' : '') + n; };
  function grp(k) { return k === 'board' ? 'board' : /^[bhrld]\d\d$/.test(k) ? k.charAt(0) : /^dv/.test(k) ? 'd' : /^t[ev\d]/.test(k) ? 't' : /^[cpz][A-Z]/.test(k) ? 'c' : 'q'; }
  var FACE = ['Grumpy', 'Sleepy', 'Angry', 'Surprised', 'Side-eye', 'Asleep'], MOODS = ['grumpy', 'sleepy', 'angry', 'surprised', 'side-eye', 'asleep'], TEX = ['Waves', 'Bricks', 'Honeycomb', 'Knitted', 'Smooth'];
  var COL = [['Blue', '#2F62DB'], ['Pink', '#FF7E9E'], ['Lime', '#A6D93B'], ['Purple', '#7A4CC9'], ['Red', '#E5484D']], LOOKS = [[0, 0], [1, 0], [1, 2], [2, 4], [2, 1], [3, 3], [4, 1]];
  var CAST = ['Quack', 'Rocco', 'Bluebell', 'Finn', 'Mochi', 'Nugget', 'Taro', 'Peanut', 'Mallow', 'Churro', 'Pebble'];
  var DUO = [['Orange and cream', '#FF8A3D', '#F7E3BF', 'd33'], ['Teal and yellow', '#12908A', '#F9C22B', 'dv0'], ['Purple and pink', '#7A4CC9', '#FF7E9E', 'dv1'], ['White and blue', '#F4F4F2', '#2F62DB', 'dv2']];
  var TRAY = [['Rounded', 't35'], ['Keycap', 'tv0'], ['Fence', 'tv1'], ['Egg', 'tv2'], ['Crate', 'tv3'], ['Classic', 'tv4']];
  var LIST = ['up', 'dn', 'fAsleep'], i, j, dirty = true;
  FACE.slice(1).forEach(function (f) { LIST.push('f' + f); }); for (i = 0; i < 5; i++) LIST.push('n' + i); for (i = 0; i < 5; i++) for (j = 0; j < 5; j++) LIST.push('m' + i + j);
  CAST.slice(1).forEach(function (n) { LIST.push('c' + n); }); LIST.push('d33', 'dv0', 'dv1', 'dv2', 't35', 'tv0', 'tv1', 'tv2', 'tv3', 'tv4'); CAST.slice(1).forEach(function (n) { LIST.push('p' + n, 'z' + n); });
  LIST = LIST.filter(function (k, i) { return LIST.indexOf(k) === i; });
  function pictures() { var at = 0; function next() { if (at >= LIST.length) return; var k = LIST[at++], m = IM[k] = new Image(), done = function () { m.ok = m.naturalWidth > 0; dirty = true; next(); }; m.src = 'img/' + k + '.webp'; if (m.decode) m.decode().then(done, done); else m.onload = m.onerror = done; } for (var q = 0; q < 4; q++) next(); }
  // a video that follows the scroll: every frame is complete on its own, so jumping to any of them is quick. Left half = picture, right half = how solid it is
  var gv = $('gv'), G = null, AT = R.at || {};
  try { G = gv.getContext('webgl', { alpha: true, antialias: false, depth: false, powerPreference: 'high-performance', failIfMajorPerformanceCaveat: !/[?&]gl=1/.test(location.search) }); } catch (e) {}
  if (G && !/[?&]gl=1/.test(location.search)) { var di = G.getExtension('WEBGL_debug_renderer_info'); if (/swiftshader|llvmpipe|software|basic render/i.test(String(G.getParameter(di ? di.UNMASKED_RENDERER_WEBGL : G.RENDERER)))) G = null; }   // no graphics chip: pictures only
  if (G) (function () {
    function sh(t, src) { var o = G.createShader(t); G.shaderSource(o, src); G.compileShader(o); G.attachShader(P, o); }
    var P = G.createProgram(); sh(G.VERTEX_SHADER, 'attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}');
    sh(G.FRAGMENT_SHADER, 'precision mediump float;varying vec2 u;uniform sampler2D t;uniform float e;void main(){float x=clamp(u.x*.5,e,.5-e);float a=texture2D(t,vec2(x+.5,u.y)).r;a=a<.02?0.:a>.985?1.:a;gl_FragColor=vec4(min(texture2D(t,vec2(x,u.y)).rgb,vec3(a)),a);}');
    G.linkProgram(P); if (!G.getProgramParameter(P, G.LINK_STATUS)) { G = null; return; } G.useProgram(P);
    G.bindBuffer(G.ARRAY_BUFFER, G.createBuffer()); G.bufferData(G.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), G.STATIC_DRAW); G.enableVertexAttribArray(0); G.bindAttribLocation(P, 0, 'p'); G.vertexAttribPointer(G.getAttribLocation(P, 'p'), 2, G.FLOAT, false, 0, 0);
    G.bindTexture(G.TEXTURE_2D, G.createTexture()); [[G.TEXTURE_WRAP_S, G.CLAMP_TO_EDGE], [G.TEXTURE_WRAP_T, G.CLAMP_TO_EDGE], [G.TEXTURE_MIN_FILTER, G.LINEAR], [G.TEXTURE_MAG_FILTER, G.LINEAR]].forEach(function (x) { G.texParameteri(G.TEXTURE_2D, x[0], x[1]); }); G.eps = G.getUniformLocation(P, 'e');
  })();
  gv.addEventListener('webglcontextlost', function () { G = null; dirty = true; });
  // Frames are decoded ahead of time and kept as textures on the graphics chip, so showing one is instant. (Jumping inside a normal video takes 20 to 50 ms a time.)
  var KEEP = 16, GOP = 4, now0 = null, STAT = { frames: 0, late: 0, mode: '' };
  function clip(file, rect) {
    var o = { want: 0, have: -1, box: R[rect], ok: false }, IX = R.ix && R.ix[file], total = IX ? IX.s.length : 0, tex = {}, free = [], data = null, dec = null, busy = false, made = 0, dir = 1, slow = null, tried = '';
    function paint(t, w) {
      if (gv._o !== o) { gv._o = o; gv.width = o.box[2]; gv.height = o.box[3]; G.viewport(0, 0, gv.width, gv.height); css(gv, 'left', o.box[0] + 'px'); css(gv, 'top', o.box[1] + 'px'); css(gv, 'width', o.box[2] + 'px'); css(gv, 'height', o.box[3] + 'px'); }
      G.bindTexture(G.TEXTURE_2D, t); G.uniform1f(G.eps, 0.75 / w); G.drawArrays(G.TRIANGLE_STRIP, 0, 4);
    }
    function newTex() { var t = G.createTexture(); G.bindTexture(G.TEXTURE_2D, t); [[G.TEXTURE_WRAP_S, G.CLAMP_TO_EDGE], [G.TEXTURE_WRAP_T, G.CLAMP_TO_EDGE], [G.TEXTURE_MIN_FILTER, G.LINEAR], [G.TEXTURE_MAG_FILTER, G.LINEAR]].forEach(function (x) { G.texParameteri(G.TEXTURE_2D, x[0], x[1]); }); return t; }
    function store(n, src, w) {   // the picture farthest from where we are makes room
      if (!G || tex[n]) return; var t = free.pop();
      if (!t && made < KEEP) { made++; t = newTex(); }
      if (!t) { var far = -1, k; for (k in tex) if (far < 0 || Math.abs(k - o.want) > Math.abs(far - o.want)) far = +k; if (Math.abs(far - o.want) <= Math.abs(n - o.want)) return; t = tex[far].t; delete tex[far]; }
      G.bindTexture(G.TEXTURE_2D, t); G.texImage2D(G.TEXTURE_2D, 0, G.RGB, G.RGB, G.UNSIGNED_BYTE, src); tex[n] = { t: t, w: w }; STAT.frames++;
    }
    function best() { if (tex[o.want]) return o.want; for (var d = 1; d < 9; d++) { if (tex[o.want - d]) return o.want - d; if (tex[o.want + d]) return o.want + d; } return -1; }
    function show() { var b = best(); if (b !== o.want) STAT.late++; if (b < 0) return; if (o.have !== b || gv._o !== o || gv._f !== b) { o.have = b; gv._f = b; paint(tex[b].t, tex[b].w); } }
    function feed() {   // decode the group of pictures we need next, one group at a time
      if (busy || !dec || dec.state !== 'configured') return;
      var g0 = Math.floor(o.want / GOP), list = [g0, g0 + dir, g0 - dir], g = -1, k, n;
      for (k = 0; k < list.length && g < 0; k++) { if (list[k] < 0 || list[k] * GOP >= total) continue; for (n = list[k] * GOP; n < Math.min(total, list[k] * GOP + GOP); n++) if (!tex[n]) { g = list[k]; break; } }
      if (g < 0 || tried === g + '/' + o.want) return; tried = g + '/' + o.want; busy = true;
      for (n = g * GOP; n < Math.min(total, g * GOP + GOP); n++) dec.decode(new EncodedVideoChunk({ type: n % GOP ? 'delta' : 'key', timestamp: n * 1000, data: new Uint8Array(data, IX.s[n][0], IX.s[n][1]) }));
      dec.flush().then(function () { busy = false; o.ok = true; if (now0 === o) dirty = true; feed(); }, function () { busy = false; plain(); });
    }
    o.go = function (f) { if (f === o.want) { if (!slow) feed(); return; } dir = f < o.want ? -1 : 1; o.want = f; if (slow) slow.step(); else feed(); };
    o.use = function () { now0 = o; if (!o.ok || !G) return; if (slow) slow.draw(); else show(); };
    o.rest = function () { if (slow || !made || busy || now0 === o) return; for (var k in tex) G.deleteTexture(tex[k].t); free.forEach(function (t) { G.deleteTexture(t); }); tex = {}; free = []; made = 0; o.have = -1; tried = ''; };   // give the memory back
    // older browsers: jump inside a normal video instead
    function plain() {
      if (slow || !data) return; try { if (dec) dec.close(); } catch (e) {} dec = null; o.ok = false; STAT.mode = 'video';
      var v = document.createElement('video'), wait = false, going = 0, t = null; v.muted = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto';
      slow = { step: function () { if (wait || !o.ok || o.want === o.have) return; wait = true; going = o.want; v.currentTime = (going + 0.5) / 30; },
        draw: function () { if (o.have < 0 || wait && gv._o === o) return; if (gv._o === o && gv._f === o.have) return; t = t || newTex(); G.bindTexture(G.TEXTURE_2D, t); try { G.texImage2D(G.TEXTURE_2D, 0, G.RGB, G.RGB, G.UNSIGNED_BYTE, v); } catch (e) { return; } gv._f = o.have; paint(t, v.videoWidth); } };
      v.addEventListener('seeked', function () { if (!wait) return; wait = false; o.have = going; if (now0 === o) { slow.draw(); dirty = true; } slow.step(); });
      v.addEventListener('loadeddata', function () { if (o.ok) return; o.ok = true; var p = v.play(); if (p) p.then(function () { v.pause(); slow.step(); }, slow.step); else slow.step(); });
      v.addEventListener('error', function () { if (o.ok || v._w) return; v._w = true; fetch(file + '.webm' + '?v=edbeb7e0').then(function (x) { return x.blob(); }).then(function (b) { v.src = URL.createObjectURL(b); v.load(); }).catch(function () {}); });
      v.src = URL.createObjectURL(new Blob([data], { type: 'video/mp4' })); v.load();
    }
    o.load = function (then) {
      fetch(file + '.mp4' + '?v=edbeb7e0').then(function (x) { if (!x.ok) throw 0; return x.arrayBuffer(); }).then(function (b) {
        data = b; if (typeof VideoDecoder !== 'function' || !IX || /[?&]video=1/.test(location.search)) return plain();
        var cfg = { codec: IX.c, description: Uint8Array.from(atob(IX.d), function (c) { return c.charCodeAt(0); }), codedWidth: IX.w, codedHeight: IX.h, optimizeForLatency: true };
        return VideoDecoder.isConfigSupported(cfg).then(function (r) {
          if (!r.supported) return plain();
          dec = new VideoDecoder({ output: function (f) { store(Math.round(f.timestamp / 1000), f, IX.w); f.close(); }, error: function () { plain(); } }); dec.configure(cfg); STAT.mode = 'frames'; feed();
        });
      }).catch(function () { plain(); }).then(function () { if (then) then(); });
    };
    return o;
  }
  ['hand:hd', 'board:bd'].forEach(function (x) { x = x.split(':'); var b = R[x[0]], e = $(x[1]).style; e.left = b[0] + 'px'; e.top = b[1] + 'px'; e.width = b[2] + 'px'; e.height = b[3] + 'px'; });
  var HAND = clip('hand', 'hand'), SHOW = clip('scenes', 'show');
  if (G) HAND.load(function () { setTimeout(function () { pictures(); setTimeout(SHOW.load, 700); }, 500); }); else pictures();

  // ---------- chapters: the show runs on beats tied to the scroll ----------
  var B = { place: 0.35, spin: 1.95, lift: 3.05, mood: 4.75, yours: 7.0, cast: 9.5, disp: 11.0, tray: 13.65, end: 16.25 }, MOOD = 0.35, PER = 0.27, TOUR = [0, 1, 3, 6];   // the scroll shows only a few characters; the rest are one tap away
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
  var show = $('show'), pin = $('pin'), cv = $('cv'), g = cv.getContext('2d'), stage = $('stage'), W, H, T, wide, beat, u, fx, fy, ox, oy, right0, cur = 0, goal = 0, mx = 0, my = 0, px = 0, py = 0;
  function size() {
    W = pin.clientWidth; H = pin.clientHeight; wide = W > 1000; T = show.offsetTop; beat = (show.offsetHeight - H) / B.end; 
    right0 = wide ? $('c1').offsetLeft + $('c1').offsetWidth + 10 : 0;
    dirty = true;
  }
  // the camera: what to look at (center x, y and height, in frame units) for each part. The whole square board always fits
  var VIEW = { hero: [570, 612, 1070], stand: [570, 812, 668], lift: [578, 772, 780], cast: [570, 812, 690], disp: [612, 774, 800], tray: [570, 806, 700] };
  function view(n) {
    var v = VIEW[n], s = wide ? Math.min((H - 76) * 0.95 / v[2], (W - 44 - right0) / 930) : Math.min(W * 0.985 / 911, H * 0.36 / 606);
    var x = wide ? (right0 + W - 44) / 2 : W / 2, y = wide ? 76 + (H - 76) / 2 : n === 'hero' ? H * 0.6 - (1147 - v[1]) * s : H * 0.75 + (v[1] - 844) * s;
    return [s, x, y, v[0], v[1]];
  }
  function camera(c) {
    var a = view('hero'), go1 = function (n, x, y) { var t = ease(seg(c, x, y)), b; if (t <= 0) return; b = view(n); a = a.map(function (q, i) { return mix(q, b[i], t); }); };
    go1('stand', 0.35, 1.7); go1('lift', B.lift, B.lift + 0.55); go1('stand', B.mood - 0.62, B.mood - 0.2); go1('cast', B.cast - 0.18, B.cast + 0.1); go1('disp', B.disp - 0.14, B.disp + 0.25); go1('tray', B.tray - 0.15, B.tray + 0.2);
    u = a[0]; ox = a[1] - a[3] * u; oy = a[2] - a[4] * u;
  }
  function go(b) { window.scrollTo({ top: T + b * beat, behavior: calm ? 'auto' : 'smooth' }); }
  document.querySelectorAll('[data-go]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); go(CH[+a.dataset.go][1]); }); });
  document.querySelectorAll('a[href^="#"]:not([data-go])').forEach(function (a) { a.addEventListener('click', function (e) { var t = $(a.getAttribute('href').slice(1)); if (!t) return; e.preventDefault(); window.scrollTo({ top: t.id === 'top' ? 0 : t.getBoundingClientRect().top + scrollY - (t.id === 'shelf' ? 0 : 60), behavior: calm ? 'auto' : 'smooth' }); }); });

  // ---------- one frame ----------
  var born = performance.now(), blinkUntil = 0, pressUntil = 0, idle = '', wasDown = false, who = 0, whoAt = -1e4, whoOld = 0, last = -1, busyUntil = 0;
  var drawn = '';
  function still(k) {   // the picture layer: only touched when the picture changes
    var im = IM[k], r = R[grp(k)]; if (!im || !im.ok || !r) return drawn !== ''; if (drawn === k) return true;
    g.clearRect(0, 0, 1100, 1150); g.drawImage(im, r[0], r[1], r[2], r[3]); drawn = k; return true;
  }
  function css(e, k, v) { var c = e._c || (e._c = {}); if (c[k] !== v) { c[k] = v; e.style[k] = v; } }
  function vis(e, on) { css(e, 'visibility', on ? 'visible' : 'hidden'); }
  function cap(id, a, b, c, d) {
    var i = a < 0 ? 1 : ease(seg(cur, a, b)), o = ease(seg(cur, c, d)), v = i * (1 - o), e = $(id), y = (1 - i) * 54 - o * 60;
    vis(e, v > 0.01); if (v <= 0.01) return; css(e, 'opacity', v); css(e, 'transform', 'translate3d(' + (wide ? '0' : '-50%') + ',' + (id === 'c0' && !wide ? -y : y) + 'px,0)'); css(e, 'pointerEvents', v > 0.6 ? 'auto' : 'none');
  }
  var SX = function (x) { return ox + x * u; }, SY = function (y) { return oy + y * u; };
  function tag(id, v, x, y) { var t = $(id); vis(t, v > 0.01); if (v <= 0.01) return; css(t, 'opacity', v); var left = t.classList.contains('l'); t.style.transform = 'translate3d(' + SX(x) + 'px,' + SY(y) + 'px,0) translate(' + (left ? '-100%' : '0') + ',-50%)'; t.children[0].style.transform = 'scaleX(' + v + ')'; t.children[1].style.transform = 'scale(' + (0.7 + v * 0.3) + ')'; }
  function show1(now) {
    var c = cur, film = null, fr = 0, key = 'up', dy = 0, sx = 0, sy = 0, al = 1, q, k, up = 0, a;
    idle = '';
    if (c < B.spin) { q = Math.round(seg(c, B.place, B.spin - 0.1) * (AT.h[1] - 1)); if (q < AT.h[1] - 1 || c < B.spin - 0.1) { film = HAND; fr = q; } else idle = 'Q'; k = AT.h[1] * 0.5; if (q >= k && !wasDown) { wasDown = true; click(true); } if (q < k - 6) wasDown = false; }
    else if (c < B.lift) { q = Math.round(ease(seg(c, B.spin, B.lift - 0.1)) * AT.r[1]) % AT.r[1]; if (q) { film = SHOW; fr = AT.r[0] + q; } else idle = 'Q'; }
    else if (c < B.mood - 0.1) { up = ease(seg(c, B.lift, B.lift + 0.6)) * (1 - Math.pow(seg(c, B.mood - 0.62, B.mood - 0.34), 2)); q = Math.round(up * (AT.l[1] - 1)); if (q) { film = SHOW; fr = AT.l[0] + q; } else if (c > B.mood - 0.34 && c < B.mood - 0.24) key = 'dn'; if (key === 'dn' && !wasDown) { wasDown = true; click(true); plus($('main'), 'Click!'); } if (q > 3) wasDown = false; }
    else if (c < B.yours) { k = chosen('mood', clamp(Math.floor((c - B.mood - 0.1) / MOOD), 0, 5)); key = k ? 'f' + FACE[k] : 'up'; if (!k) idle = 'Q'; mark($('faces'), k); var mw = $('mood'); if (mw._m !== k) { mw._m = k; mw.textContent = MOODS[k]; mw.classList.remove('go'); void mw.offsetWidth; if (!calm) mw.classList.add('go'); } }
    else if (c < B.cast - 0.18) { q = Math.floor(seg(c, B.yours + 0.15, B.yours + 0.72) * 5.99); var nf = pick.look || q >= 5 ? 'Luna' : ['Quack', 'Quac', 'Qu', '', 'Lu'][q]; if ($('nmf').textContent !== nf) $('nmf').textContent = nf; if (q < 1 && !pick.look) key = 'up'; else if (q < 5 && !pick.look) key = 'n' + (q - 1); else { a = chosen('look', autoLook()); key = 'm' + a[0] + a[1]; mark($('sw'), a[0]); mark($('tx'), a[1]); } }
    else if (c < B.disp - 0.12) {   // character select: the old one hops off, the new one drops in
      k = chosen('cast', TOUR[clamp(Math.floor((c - B.cast - 0.12) / PER), 0, TOUR.length - 1)]); if (k !== who) { whoOld = who; who = k; whoAt = now; busyUntil = now + 700; }
      mark($('tiles'), k); q = calm ? 1 : (now - whoAt) / 1000; key = who ? 'c' + CAST[who] : 'up'; idle = CAST[who];
      if (q < 0.13) { key = whoOld ? 'c' + CAST[whoOld] : 'up'; a = q / 0.13; dy = -60 * a; al = 1 - a; } else if (q < 0.62) { a = q - 0.13; if (a < 0.2) { dy = -330 * (1 - Math.pow(a / 0.2, 2)); al = Math.min(1, a / 0.06); sx = 0.97; sy = 1.05; } else { a = (a - 0.2) / 0.29; var w = Math.exp(-4 * a) * Math.cos(a * 11); sx = 1 + 0.085 * w; sy = 1 - 0.13 * w; } }
      var nm = $('who'); if (nm._k !== k) { nm._k = k; nm.children[0].textContent = CAST[k]; nm.children[1].textContent = KIND[CAST[k]].replace(/(^| )[a-z]/g, function (m) { return m.toUpperCase(); }); }
    }
    else if (c < B.tray - 0.1) { q = Math.round(seg(c, B.disp, B.disp + 1.3) * (AT.d[1] - 1)); k = chosen('duo', c < B.disp + 1.72 ? 0 : clamp(1 + Math.floor((c - B.disp - 1.72) / 0.22), 1, 3)); if (q < AT.d[1] - 1 && pick.duo == null) { film = SHOW; fr = AT.d[0] + q; key = ''; } else key = DUO[k][3]; mark($('duo'), k); var sn = q < AT.d[1] * 0.42 ? 0 : q < AT.d[1] * 0.68 ? 1 : 2; if ($('stp')._n !== sn) { $('stp')._n = sn; [].forEach.call($('stp').children, function (li, i) { li.classList.toggle('on', i <= sn); }); } if (key === 'd33' && !wasDown) { wasDown = true; click(true); } if (q < AT.d[1] * 0.75) wasDown = false; }
    else { q = Math.floor(seg(c, B.tray + 0.05, B.tray + 1.15) * AT.t[1]); k = chosen('tray', c < B.tray + 1.45 ? 0 : clamp(1 + Math.floor((c - B.tray - 1.45) / 0.19), 1, 5)); mark($('trays'), k); if (pick.tray != null || q >= AT.t[1]) key = TRAY[k][1]; else { film = SHOW; fr = AT.t[0] + q; key = ''; } }
    if (idle && now < pressUntil) key = idle === 'Q' || idle === 'Quack' ? 'dn' : 'p' + idle; else if (idle && now < blinkUntil && !sx && !dy) key = idle === 'Q' || idle === 'Quack' ? 'fAsleep' : 'z' + idle;
    camera(c);
    // which layer shows: a video frame once the right part of the video has arrived, or a picture on the board
    var part = function (o, f) { return o === HAND ? 'h' : f < AT.l[0] ? 'r' : f < AT.d[0] ? 'l' : f < AT.t[0] ? 'd' : 't'; }, vid = false, hd = $('hd');
    if (G && c > B.lift) HAND.rest(); if (film) { film.go(fr); film.use(); vid = !!G && film.ok && film.have >= 0 && gv._o === film && part(film, film.have) === part(film, fr); }
    else { if (c < B.lift) HAND.go(AT.h[1] - 1); SHOW.go(c < B.spin + 0.5 ? AT.r[0] + 1 : c < B.lift + 0.1 ? AT.l[0] + 1 : c < B.disp + 0.6 ? AT.l[0] + 1 : AT.t[0]); if (c > B.yours && c < B.disp) SHOW.go(AT.d[0]); }
    var poster = film === HAND && !vid && (G || c < 0.9); vis(hd, poster); vis(gv, vid); if (!vid && !poster) still(key && key !== '' ? key : c < B.tray - 0.1 ? 'd33' : 't35'); vis(cv, !vid && !poster && drawn !== ''); vis($('bd'), !vid && !poster);
    css(cv, 'transform', sx || dy ? 'translate3d(0,' + dy + 'px,0) scale(' + (sx || 1) + ',' + (sy || 1) + ')' : 'none'); css(cv, 'opacity', al);
    var enter = calm ? 1 : out(seg(now - born, 60, 800)), jx = wide ? px * -9 : 0, jy = wide ? py * -5 : 0;
    stage.style.transform = 'translate3d(' + (ox + jx) + 'px,' + (oy + jy - (1 - enter) * 90) + 'px,0) scale(' + u + ')';
    // the pressable area follows the character
    var m = $('main'), r = R.q; css(m, 'pointerEvents', idle ? 'auto' : 'none'); if (idle || c > B.mood - 0.5 && c < B.mood) { css(m, 'width', r[2] * u + 'px'); css(m, 'height', r[3] * u + 'px'); css(m, 'transform', 'translate3d(' + SX(r[0]) + 'px,' + SY(r[1]) + 'px,0)'); k = 'Press ' + (idle && idle !== 'Q' ? idle : 'Quack'); if (m._l !== k) { m._l = k; m.setAttribute('aria-label', k); } }
    tag('t1', ease(seg(c, B.lift + 0.45, B.lift + 0.7)) * (1 - ease(seg(c, B.mood - 0.75, B.mood - 0.62))), R.sw[0], R.sw[1]);
    var gone = 1 - ease(seg(c, B.tray - 0.4, B.tray - 0.25)); tag('t2', ease(seg(c, B.disp + 0.8, B.disp + 0.95)) * gone, R.tags[0][0], R.tags[0][1]); tag('t3', ease(seg(c, B.disp + 1.28, B.disp + 1.42)) * gone, R.tags[1][0], R.tags[1][1]); tag('t4', ease(seg(c, B.disp + 0.45, B.disp + 0.6)) * gone, R.tags[2][0], R.tags[2][1]);
    var wv = ease(seg(c, B.cast - 0.1, B.cast + 0.1)) * (1 - ease(seg(c, B.disp - 0.3, B.disp - 0.14))), wn = $('who'); vis(wn, wv > 0.01); if (wv > 0.01) { css(wn, 'opacity', wv); css(wn, 'transform', 'translate3d(' + SX(wide ? 868 : 505) + 'px,' + SY(wide ? 606 : 530) + 'px,0) translate(-50%,-100%)'); }
    cap('c0', -1, 0, 0.45, 0.95); cap('c1', 1.75, 2.0, 2.8, 3.02); cap('c2', 3.1, 3.35, 4.2, 4.45); cap('c3', 4.6, 4.85, 6.75, 6.95); cap('c4', 6.98, 7.22, 9.05, 9.28); cap('c5', 9.3, 9.55, B.disp - 0.32, B.disp - 0.12); cap('c6', B.disp - 0.1, B.disp + 0.15, B.tray - 0.38, B.tray - 0.18); cap('c7', B.tray - 0.14, B.tray + 0.1, 99, 100);
    q = 1 - ease(seg(c, 0.15, 0.5)); css($('hint'), 'opacity', q); vis($('hint'), q > 0.01); css($('hint'), 'transform', 'translate3d(-50%,' + (1 - q) * 30 + 'px,0)');
    for (k = 0; k < CH.length - 1 && c > (CH[k][1] + CH[k + 1][1]) / 2; k++); if ($('dots')._k !== k) { $('dots')._k = k; [].forEach.call($('dots').children, function (b, i) { b.setAttribute('aria-current', String(i === k)); }); }
    return false;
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
  var sh = $('shelf'), W0 = $('wd0'), W1 = $('wd1'), setW = tabs($('shelves'), ['My shelf', 'Community'], function (k) { setW(k); W0.classList.toggle('off', k === 1); W1.classList.toggle('off', k === 0); $('wdt').innerHTML = k ? 'The <span class="y">community shelf</span>' : 'Show off your <span class="y">collection</span>'; $('wdp').textContent = k ? 'Walk past designs by other members, like your favorites, and share yours.' : 'Every design you save stands on your own 3D shelf. There\u2019s room for 300.'; });
  function wood() { var r = sh.getBoundingClientRect(); if (r.top > vh || r.bottom < 0) return; var t = seg(-r.top, -vh * 0.6, r.height - vh * 0.7), w = W0.offsetWidth - innerWidth; W0.style.transform = W1.style.transform = 'translate3d(' + -Math.max(0, w) * (calm ? 0.3 : t) + 'px,' + (-t * 9) + '%,0)'; }

  // chat
  var CT = [['Rocco', 'Who took my banana?'], ['Finn', 'Not me. I only eat fish. And compliments.'], ['Quack', 'I\u2019m not grumpy. This is just my face.', 1], ['Mochi', '*click* *click* *click*'], ['Taro', 'Pink box or purple box? Wrong answers only.'], ['Quack', 'Blue. With waves.', 1], ['Nugget', 'Look at us! <img src="img/real3.webp" alt="">'], ['Rocco', 'My good side. Finally.']], cn = 0, talkOn = false;
  function msg(m, body) { return '<div class="msg' + (m[2] ? ' me' : '') + '"><i style="background-image:url(img/' + m[0] + '0.webp)"></i><p><b>' + m[0] + '</b>' + body + '</p></div>'; }
  function say() { var box = $('chat1'), m = CT[cn++ % CT.length]; box.insertAdjacentHTML('beforeend', msg(m, '<span class="dotsy"><u></u><u></u><u></u></span>')); var e = box.lastChild; setTimeout(function () { e.outerHTML = msg(m, m[1]).replace('class="msg', 'style="animation:none" class="msg'); while (box.children.length > 7) box.removeChild(box.firstChild); }, 850); }
  if (calm) $('chat1').innerHTML = CT.slice(0, 5).map(function (m) { return msg(m, m[1]); }).join('');
  else { new IntersectionObserver(function (x) { talkOn = x[0].isIntersecting; }, { threshold: 0.3 }).observe($('chat1')); setInterval(function () { if (talkOn && !document.hidden) say(); }, 2100); }

  // the shop: pick what to sell and it lands on the counter; the name goes on the sign
  var GOODS = [['Characters', 'a', ['Put your customer\u2019s name on the box', 'See print time and filament before you print', 'Your license card shows you\u2019re an official seller']],
    ['Gift boxes', 'b', ['Add a display box in matching colors', 'The clear front shows who\u2019s inside', 'Your license card shows you\u2019re an official seller']],
    ['Sets', 'c', ['Fill a tray with a whole gang', 'Let your customer choose who goes in', 'Your license card shows you\u2019re an official seller']]];
  chips($('goodsb'), GOODS.map(function (x) { return x[0]; }), stock);
  function stock(k) {
    mark($('goodsb'), k); $('goodsp').innerHTML = GOODS[k][2].map(function (x) { return '<li>' + x + '</li>'; }).join('');
    $('goods').innerHTML = R.shop.filter(function (x) { return x[0].charAt(0) === GOODS[k][1]; }).map(function (x, i) { return '<img alt="" src="img/' + x[0] + '.webp" style="left:' + x[1] + '%;top:' + x[2] + '%;width:' + x[3] + '%;animation-delay:' + (calm ? 0 : i * 60) + 'ms">'; }).join('');
  }
  seen($('stall'), function () { stock(0); }, 0.3); mark($('goodsb'), 0); $('goodsp').innerHTML = GOODS[0][2].map(function (x) { return '<li>' + x + '</li>'; }).join('');
  function sign() { var t = $('shopn').value.trim() || 'Your shop'; $('sign').textContent = t; $('sign').style.setProperty('--n', Math.max(8, t.length)); }
  $('shopn').addEventListener('input', sign); sign();

  // plans in dollars: [a month, a year, early bird year]. When the early bird is over, set EARLY to false: the normal prices come back everywhere
  var EARLY = true, SEATS = 50, COST = { m: [15, 120, 65], c: [22, 180, 100] }, setB = tabs($('bill'), ['Monthly', 'Yearly'], bill);
  function bill(k) {
    setB(k); $('early').hidden = !EARLY; $('ebt').textContent = k ? 'Early bird price!' : 'Psst, early bird!'; $('ebs').textContent = k ? 'Almost half off your first year.' : 'Yearly plans are almost half off right now.'; $('ebn').innerHTML = 'First <b>' + SEATS + '</b> people'; $('plans').classList.toggle('eb', EARLY && k === 1);
    [['m', 'pm'], ['c', 'pc']].forEach(function (x) {
      var c = COST[x[0]], e = EARLY && k === 1, p = e ? c[2] : c[k]; $(x[1]).textContent = '$' + p; $(x[1] + 'o').textContent = e ? '$' + c[1] : ''; $(x[1] + 'u').textContent = e ? 'first year' : k ? 'a year' : 'a month';
      $(x[1] + 'n').innerHTML = e ? '<b class="sv">Save $' + (c[1] - c[2]) + '</b>Later it\u2019s $' + c[1] + ' a year.' : k ? 'That\u2019s $' + +(c[1] / 12).toFixed(2) + ' a month. You save $' + (c[0] * 12 - c[1]) + '.' : 'Billed every month.';
    });
  }
  bill(1);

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
   ['Can I sell what I print?', 'Yes, with a Commercial plan. You can sell the toys you print at markets, in your shop or online. The files can\u2019t be shared or sold.'],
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
  if (/[?&]speed=1/.test(location.search)) (function () {   // a small meter to check how smooth it runs: add ?speed=1 to the address
    var d = document.createElement('pre'), n = 0, worst = 0, t0 = performance.now(), l = t0, di = G && G.getExtension('WEBGL_debug_renderer_info'), chip = G ? String(G.getParameter(di ? di.UNMASKED_RENDERER_WEBGL : G.RENDERER)) : 'no graphics chip';
    d.style.cssText = 'position:fixed;left:10px;bottom:10px;z-index:99;margin:0;padding:10px 14px;border-radius:12px;background:rgba(0,0,0,.82);color:#fff;font:14px/1.5 monospace;white-space:pre-wrap;max-width:90vw;pointer-events:none'; document.body.appendChild(d);
    (function f() { var t = performance.now(); n++; worst = Math.max(worst, t - l); l = t; if (t - t0 > 1000) { d.textContent = Math.round(n * 1000 / (t - t0)) + ' pictures a second, longest wait ' + Math.round(worst) + ' ms\nplayer: ' + (STAT.mode || 'still pictures') + ', decoded ' + STAT.frames + ', late ' + STAT.late + '\n' + innerWidth + ' x ' + innerHeight + ' @' + devicePixelRatio + '\n' + chip; n = 0; worst = 0; STAT.frames = STAT.late = 0; t0 = t; } requestAnimationFrame(f); })();
  })();
  addEventListener('resize', function () { size(); lastY = -1; }); size(); cur = goal = clamp((scrollY - T) / beat, 0, B.end); requestAnimationFrame(tick);
  window.__show = { go: function (b) { window.scrollTo(0, T + b * beat); cur = b; dirty = true; }, B: B };
})();
