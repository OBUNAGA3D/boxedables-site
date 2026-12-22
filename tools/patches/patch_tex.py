"""8 more wall textures (Dec 22, 2026). Heights are 0..1; undersides ramp gently because z is up on the printer."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
i = s.index("    ['skulls', 'Skulls', '<circle"); j = s.index('\n', i)
S = 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
s = s[:j] + ''',
    ['bricks', 'Bricks', '<path d="M2.5 3.5h19v15h-19zM2.5 8.5h19M2.5 13.5h19M9 3.5v5M16 3.5v5M5.5 8.5v5M12.5 8.5v5M19 8.5v5M9 13.5v5M16 13.5v5" %S/>'],
    ['planks', 'Planks', '<path d="M3 2.5h18v17H3zM9 2.5v17M15 2.5v17" %S/><path d="M6 6c1 2-1 4 0 7M12 9c1 2-1 4 0 7M18 5c1 2-1 4 0 7" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/>'],
    ['honeycomb', 'Honeycomb', '<path d="M7.5 2.5l4 2.3v4.6l-4 2.3-4-2.3V4.8zM16.5 2.5l4 2.3v4.6l-4 2.3-4-2.3V4.8zM12 10.4l4 2.3v4.6l-4 2.3-4-2.3v-4.6z" fill="currentColor"/>'],
    ['scales', 'Scales', '<path d="M2 8.500a5 5 0 0 1 10 0M12 8.500a5 5 0 0 1 10 0M7 13.500a5 5 0 0 1 10 0M2 18.500a5 5 0 0 1 10 0M12 18.500a5 5 0 0 1 10 0" %S/>'],
    ['quilted', 'Quilted', '<path d="M2 11L12 2l10 9-10 9zM7 6.500l10 9M17 6.500l-10 9" %S/>'],
    ['knitted', 'Knitted', '<path d="M4 3l4 4 4-4 4 4 4-4M4 9l4 4 4-4 4 4 4-4M4 15l4 4 4-4 4 4 4-4" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'],
    ['studs', 'Studs', '<path d="M3 2.500h8v8H3zM13 2.500h8v8h-8zM3 12h8v8H3zM13 12h8v8h-8z" fill="currentColor" opacity=".35"/><path d="M3 2.500l8 8M11 2.500l-8 8M13 2.500l8 8M21 2.500l-8 8M3 12l8 8M11 12l-8 8M13 12l8 8M21 12l-8 8" fill="none" stroke="currentColor" stroke-width="1.5"/>'],
    ['bamboo', 'Bamboo', '<path d="M6 2v18M12 2v18M18 2v18" stroke="currentColor" stroke-width="4.200"/><path d="M3 7h6M9 14h6M15 6h6M3 17h6" stroke="#FFFFFF" stroke-width="1.6"/>']'''.replace('%S', S) + s[j:]
rep("    L = per(2.4); return function (s) { return Math.pow(0.5 + 0.5 * Math.cos(TAU * s / L), 1.4); };   // ribbed", """    var fr = function (v) { return v - Math.floor(v); };
    if (kind === 'bricks') { L = per(6.2); return function (s, z) { var H = 3, row = Math.floor(z / H), u = fr(s / L + ((row & 1) ? 0.5 : 0)) * L, v = z - row * H;
      return txStep(0.15, 0.6, Math.min(u, L - u)) * txStep(0.1, 0.95, v) * txStep(0.1, 0.55, H - v); }; }
    if (kind === 'planks') { L = per(5.6); n1 = Math.round(P / L); return function (s, z) { var i = Math.floor(s / L), u = s - i * L, id = txHash(((i % n1) + n1) % n1, 5);
      var g = 0.5 + 0.5 * Math.sin(TAU * (u / 1.5 + 0.38 * Math.sin(z / 2.6 + id * 9) + id)); return txStep(0.3, 0.8, Math.min(u, L - u)) * (0.8 + 0.2 * g); }; }
    if (kind === 'honeycomb') { L = per(4.3); var hh = L * 0.866; return function (s, z) { var row = Math.round(z / hh), best = 9;
      for (var r = row - 1; r <= row + 1; r++) { var off = (r & 1) ? L / 2 : 0, u = Math.abs(s - off - Math.round((s - off) / L) * L), v = Math.abs(z - r * hh); best = Math.min(best, Math.max(u, u * 0.5 + v * 0.866)); }
      return 1 - txStep(L / 2 - 0.85, L / 2 - 0.15, best); }; }
    if (kind === 'scales') { L = per(4.4); var R2 = L * 0.56, sr = L * 0.46; return function (s, z) {   // they overlap upward, so every edge that sticks out faces up
      var k0 = Math.floor(z / sr);
      for (var r = k0 - 2; r <= k0 + 1; r++) { var off = (r & 1) ? L / 2 : 0, u = s - off - Math.round((s - off) / L) * L, v = z - r * sr, d = Math.hypot(u, v);
        if (v > -sr && d < R2) return 0.12 + 0.88 * txStep(0, 1, Math.max(0, v) / R2 * 0.55 + 0.45 * d / R2) * txStep(0, 0.4, R2 - d); }
      return 0.12; }; }
    if (kind === 'quilted') { L = per(6.4); return function (s, z) { return Math.pow(Math.abs(Math.sin(Math.PI * (s + z) / L) * Math.sin(Math.PI * (s - z) / L)), 0.6); }; }
    if (kind === 'knitted') { L = per(3.8); return function (s, z) { var u = (fr(s / L) - 0.5) * L, a = Math.abs(u), v = 2 * fr((z - a * 0.95) / 2.7) - 1;
      return Math.pow(1 - v * v, 0.8) * txStep(0, 0.45, a) * txStep(0, 0.5, L / 2 - a); }; }
    if (kind === 'studs') { L = per(3.7); return function (s, z) { var u = Math.abs(fr(s / L) - 0.5), v = Math.abs(fr(z / L) - 0.5); return Math.min(1, Math.max(0, 1.04 - 2.12 * Math.max(u, v))); }; }
    if (kind === 'bamboo') { L = per(4.1); n1 = Math.round(P / L); return function (s, z) { var i = Math.floor(s / L), u = 2 * (s / L - i) - 1, n = fr((z + 7 * txHash(((i % n1) + n1) % n1, 11)) / 7) * 7 - 3.5;
      return Math.pow(Math.max(0, 1 - u * u), 0.55) * (0.76 + 0.24 * Math.exp(-Math.pow((Math.abs(n) - 0.5) / 0.32, 2)) - 0.3 * Math.exp(-Math.pow(n / 0.24, 2))); }; }
    L = per(2.4); return function (s) { return Math.pow(0.5 + 0.5 * Math.cos(TAU * s / L), 1.4); };   // ribbed""")
open(p, 'w', encoding='utf-8').write(s)
