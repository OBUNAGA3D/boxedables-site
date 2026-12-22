"""Leaderboard look: the site's own icons, blue tabs, livelier podium (Dec 22, 2026)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
CSS = r"""
/* leaderboard, matched to the site: blue = the open tab, yellow = the picked option, green = play */
.lbpanel .mhead b .emi { width: 30px; height: 30px; margin: -6px 7px -6px 0; vertical-align: middle; }
.lb2games { gap: 6px; padding: 6px; border: 3px solid var(--ink-dark); border-radius: 18px; background: linear-gradient(180deg, #4A6460, #5D7975); box-shadow: inset 0 3px 0 rgba(11,59,56,.35), 0 3px 0 rgba(255,255,255,.45); }
.lb2game { justify-content: center; padding: 7px 12px; border-radius: 12px; background: linear-gradient(180deg, #8FA9A6 0%, #7A9692 47%, #5D7975 53%, #4A6460 100%); box-shadow: inset 0 2px 0 rgba(255,255,255,.3); color: #FFFFFF; }
.lb2game b, .lb2game[aria-pressed="true"] b { font-size: 20px; -webkit-text-stroke: 3.5px var(--ink-dark); paint-order: stroke fill; }
.lb2game[aria-pressed="true"] { background: var(--here); box-shadow: inset 0 2px 0 rgba(255,255,255,.45), 0 3px 0 var(--ink-dark); }
.lb2game:not([aria-pressed="true"]) .bxi { filter: saturate(.55); opacity: .85; }
.lb2game .bxi { width: 38px; height: 38px; margin: -3px 0; flex: none; }
.lb2when { gap: 4px; border: 3px solid var(--ink-dark); border-radius: 14px; background: linear-gradient(180deg, #FFFFFF, #E3E8EA); box-shadow: 0 3px 0 var(--ink-dark); }
.lb2when button { padding: 6px 14px; border-radius: 9px; color: var(--ink-dark); }
.lb2when button:hover:not([aria-pressed="true"]) { background: rgba(11,59,56,.08); }
.lb2when button[aria-pressed="true"] { background: var(--pick); box-shadow: 0 0 0 2px var(--ink-dark), inset 0 2px 0 rgba(255,255,255,.55); }
.lb2modes button { font: 400 16.5px "Lilita One", sans-serif !important; }
.lb2modes .bxi { width: 26px !important; height: 26px !important; margin: -3px 0 !important; }
.lb2reset { display: inline-flex; align-items: center; gap: 5px; padding: 0; border: 0; background: none; color: var(--ink-dark); }
.lb2reset .emi { width: 22px; height: 22px; }
.lb2pod { position: relative; isolation: isolate; padding-top: 16px; border-radius: 20px; background: radial-gradient(circle at 50% 38%, #5FE0D3 0%, #1BB5AA 38%, #01857D 100%); box-shadow: inset 0 0 0 3px rgba(255,255,255,.22), 0 4px 0 var(--ink-dark); }
.lb2pod::before { content: ""; position: absolute; z-index: -1; left: 50%; top: 42%; width: 900px; height: 900px; margin: -450px 0 0 -450px; background: repeating-conic-gradient(rgba(255,255,255,.17) 0 11.25deg, transparent 11.25deg 22.5deg); -webkit-mask: radial-gradient(circle, #000 10%, transparent 48%); mask: radial-gradient(circle, #000 10%, transparent 48%); animation: lb2rays 60s linear infinite; }
@keyframes lb2rays { to { transform: rotate(360deg); } }
.lb2pod.none::before { opacity: .4; animation: none; }
.lb2spot .bxi.lb2crown { position: relative; z-index: 1; width: 44px; height: 44px; margin-bottom: -17px; filter: none; }
.lb2spot.empty .lb2crown { opacity: .55; }
.lb2pname { font-size: 14.5px; }
.lb2pval { display: inline-flex; align-items: center; gap: 4px; padding: 2px 10px 2px 5px; border-radius: 999px; background: rgba(11,59,56,.78); font-size: 16px; color: #FFE45C; -webkit-text-stroke: 0; }
.lb2pval .bxi { width: 21px; height: 21px; margin: -2px 0; }
.lb2spot.empty .lb2pval { visibility: hidden; }
.lb2step { margin-top: 6px; border-radius: 14px 14px 0 0; }
.lb2spot.p1 .lb2step { height: 78px; } .lb2spot.p2 .lb2step { height: 56px; } .lb2spot.p3 .lb2step { height: 42px; }
.lb2spot.p1 .lb2step { background: linear-gradient(180deg, #FFF3B0 0 9px, #E99E00 9px 12px, #FFD84A 12px, #F2A900 100%); }
.lb2spot.p2 .lb2step { background: linear-gradient(180deg, #FFFFFF 0 9px, #93A1A6 9px 12px, #DCE2E5 12px, #A9B5BA 100%); }
.lb2spot.p3 .lb2step { background: linear-gradient(180deg, #FFDDBD 0 9px, #A85C25 9px 12px, #EBA268 12px, #BF7034 100%); }
.lb2step { padding-top: 13px; line-height: 1; } .lb2spot.p3 .lb2step { padding-top: 11px; font-size: 23px; }
.lb2spot.me .lb2pname::after { content: none; }
.lb2spot.me .lb2pname { padding: 1px 9px; border-radius: 999px; background: #FFE45C; color: var(--ink-dark); text-shadow: none; }
.lb2row { grid-template-columns: 40px 38px minmax(0, 1fr) auto; background: linear-gradient(180deg, #FFFFFF, #EEF2F3); }
.lb2row.me { background: var(--pick); }
.lb2rank { display: grid; place-items: center; height: 32px; border-radius: 10px; background: #0B3B38; color: #FFFFFF; font-size: 17px; }
.lb2name { font-size: 15px; }
.lb2track { height: 10px; background: #C9D2D4; }
.lb2fill { background: linear-gradient(180deg, #5FE0D3, #01948C); }
.lb2row.me .lb2fill { background: linear-gradient(180deg, #6BEA7F, #1E8E3E); }
.lb2val { display: inline-flex; align-items: center; gap: 5px; min-width: 52px; justify-content: flex-end; font-size: 19px; }
.lb2val .bxi { width: 24px; height: 24px; margin: -3px 0; }
.lb2me { border-radius: 18px; }
.lb2myval b { display: inline-flex; align-items: center; } 
.lb2play { display: inline-flex; align-items: center; justify-content: center; gap: 6px; font-size: 18px; transition: transform .08s; }
.lb2play .bxi { width: 26px; height: 26px; margin: -4px 0 -4px -4px; }
.lb2play:active { transform: translateY(3px); }
.lb2me { box-shadow: inset 0 2px 0 rgba(255,255,255,.45), 0 4px 0 var(--ink-dark); }
.lb2bar { flex-wrap: nowrap; } .lb2modes { flex: 1; } .lb2modes[hidden] + .lb2when { flex: 1; } .lb2modes[hidden] + .lb2when button { flex: 1; }
.lb2when { align-items: stretch; } .lb2bar > .lb2when:last-child button { min-height: 34px; white-space: nowrap; }
.lb2reset { position: absolute; top: 10px; left: 10px; z-index: 1; padding: 3px 10px 3px 5px; border-radius: 999px; background: rgba(11,59,56,.78); color: #FFFFFF; }
.lb2list:empty { display: none; }
@media (max-width: 560px) {
  .lb2bar { flex-wrap: wrap !important; } .lb2bar > .lb2when { flex: 1 1 100%; } .lb2bar > .lb2when button { flex: 1; }
  .lb2reset { top: 8px; left: 8px; padding: 2px 8px 2px 4px; } .lb2reset .emi { width: 18px; height: 18px; } .lb2pod { padding-top: 24px; }
  .lb2me { flex-wrap: nowrap; padding: 8px 10px; } .lb2myval { display: none; } .lb2me.click .lb2myval { display: grid; } .lb2play { width: auto; padding: 8px 12px; font-size: 16px; } .lb2av.big { width: 40px; height: 40px; }
  .lb2game { padding: 6px; } .lb2game b, .lb2game[aria-pressed="true"] b { font-size: 17px; } .lb2game .bxi { width: 30px; height: 30px; }
  .lb2when button { padding: 6px 10px; } .lb2reset { font-size: 11.5px; white-space: nowrap; }
  .lb2modes button { font-size: 15px !important; padding: 6px 4px !important; }
  .lb2pname { font-size: 12.5px; } .lb2pval { font-size: 14px; padding-right: 8px; } .lb2pval .bxi { width: 18px; height: 18px; }
  .lb2spot .bxi.lb2crown { width: 36px; height: 36px; margin-bottom: -14px; }
  .lb2row { grid-template-columns: 34px 34px minmax(0, 1fr) auto; gap: 8px; } .lb2list { max-height: none; }
  .lb2mt b { font-size: 17px; }
}
@media (prefers-reduced-motion: reduce) { .lb2pod::before { animation: none; } }
"""
a = "@media (prefers-reduced-motion: reduce) { .lb2crown { animation: none; } }"
rep(a, a + CSS)
rep("var GAMES = { claw: { ic: '\\u{1F579}️',", "var GAMES = { claw: { ic: 'clawToy',")
rep("rush: { ic: '\\u23F1\\uFE0F',", "rush: { ic: 'stopwatch',")
rep("clicks: { ic: '\\u{1F446}',", "clicks: { ic: 'tapKey',")
rep("bt.appendChild(el('i', '', g.ic)); var tx = el('span'); tx.appendChild(el('b', '', g.t)); tx.appendChild(el('small', '', g.s)); bt.appendChild(tx);", "bt.innerHTML = icoHTML(g.ic) + '<b>' + g.t + '</b>';")
rep("panel.classList.add('gpanel', 'lbpanel');", "panel.classList.add('gpanel', 'lbpanel'); var hb = panel.querySelector('.mhead b'); if (hb) hb.innerHTML = icoHTML('trophy', 'emi') + 'Leaderboard';")
rep("if (i === 0) spot.appendChild(el('span', 'lb2crown', '\\u{1F451}'));", "if (i === 0) spot.insertAdjacentHTML('beforeend', icoHTML('crown', 'lb2crown'));")
rep("spot.appendChild(el('em', 'lb2pval', r ? r.v.toLocaleString('en-US') + ' ' + unit(r.v) : '—'));", "var pv = el('em', 'lb2pval'); pv.innerHTML = icoHTML(state.game === 'clicks' ? 'tapKey' : 'clawToy') + (r ? r.v.toLocaleString('en-US') : '0'); if (r) pv.title = r.v.toLocaleString('en-US') + ' ' + unit(r.v); spot.appendChild(pv);")
rep("nm(r.id) + (r.id === UID ? ' (you)' : '') : 'Open spot'", "nm(r.id) : 'Open spot'")
rep("// the podium: 2nd, 1st, 3rd", "pod.classList.toggle('none', !scored.length); me.classList.toggle('click', state.game === 'clicks');   // the podium: 2nd, 1st, 3rd")
rep("d.appendChild(el('em', 'lb2val', r.v.toLocaleString('en-US')));", "var vl = el('em', 'lb2val'); vl.innerHTML = icoHTML(state.game === 'clicks' ? 'tapKey' : 'clawToy') + r.v.toLocaleString('en-US'); vl.title = r.v.toLocaleString('en-US') + ' ' + unit(r.v); d.appendChild(vl);")
rep("el('b', 'lb2rank', '#' + (i + 1))", "el('b', 'lb2rank', String(i + 1))")
rep("'You’re not on the board yet'", "'Not ranked yet'")
rep("state.game === 'claw' ? 'No catches yet. Be the first on the podium!' : 'No", "state.game === 'claw' ? 'No catches yet. Be the first on the podium!' : state.game === 'rush' ? 'No scores yet. Be the first to play 60 seconds!' : 'No")
rep("CLAW && CLAW.on ? 'Keep playing' : '\\u{1F579}️ Play'); play.type = 'button';", "''); play.type = 'button'; play.innerHTML = icoHTML('clawToy') + (CLAW && CLAW.on ? 'Keep playing' : 'Play');")
rep("bar.appendChild(whens); bar.appendChild(reset);", "bar.appendChild(whens);")
rep("wrap.insertBefore(modes, bar);", "bar.insertBefore(modes, whens);")
rep("pod.textContent = ''; list.textContent = ''; me.textContent = '';", "pod.textContent = ''; pod.appendChild(reset); list.textContent = ''; me.textContent = '';")
open(p, 'w', encoding='utf-8').write(s)
