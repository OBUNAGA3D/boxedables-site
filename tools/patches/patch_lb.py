"""Leaderboard: 60 seconds lives inside the Claw game tab (Dec 22, 2026)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep("      Object.keys(GAMES).forEach(function (k) {\n        var g = GAMES[k], bt = el('button', 'lb2game lb2g-' + k);", "      var modes = el('div', 'lb2when lb2modes'); wrap.insertBefore(modes, bar);\n      ['claw', 'clicks'].forEach(function (k) {   // the 60-second challenge is a part of the claw game\n        var g = GAMES[k], bt = el('button', 'lb2game lb2g-' + k);")
rep("x.setAttribute('aria-pressed', String(x.dataset.g === state.game)); });\n        whens.textContent = '';", """x.setAttribute('aria-pressed', String(x.dataset.g === (state.game === 'rush' ? 'claw' : state.game))); });
        modes.hidden = state.game === 'clicks'; modes.textContent = '';
        [['claw', 'trophy', 'Most catches'], ['rush', 'stopwatch', '60 seconds']].forEach(function (m) {
          var x = el('button'); x.type = 'button'; x.innerHTML = icoHTML(m[1], 'emi') + '<span>' + m[2] + '</span>'; x.setAttribute('aria-pressed', String(state.game === m[0]));
          x.addEventListener('click', function () { state.game = m[0]; draw(); }); modes.appendChild(x);
        });
        whens.textContent = '';""")
rep("t: 'Claw game', s: 'Catches',", "t: 'Claw game', s: 'Catches and 60 seconds',")
rep(".lb2games { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }", ".lb2games { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }\n.lb2modes[hidden] { display: none; } .lb2modes button { flex: 1; display: flex; align-items: center; justify-content: center; gap: 7px; padding: 7px 10px !important; font-size: 15px !important; } .lb2modes img { width: 22px; height: 22px; margin: 0; }")
rep(" .lb2game { padding: 6px !important; gap: 6px !important; } .lb2game i { width: 30px !important; height: 30px !important; } .lb2game b { font-size: 15px !important; }", "")
open(p, 'w', encoding='utf-8').write(s)
