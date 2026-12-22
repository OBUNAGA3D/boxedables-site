"""Loading screen: the campaign picture full screen, long bar at the bottom (Dec 22, 2026).
python3 patch_splash.py page.html <dir with wide/phone/tablet/logo.webp>"""
import sys, base64
p, d = sys.argv[1:3]
s = open(p, encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)


def u(n):
    return 'data:image/webp;base64,' + base64.b64encode(open(d + '/' + n + '.webp', 'rb').read()).decode()


a = s.index('<div id="splash"'); b = s.index('\n', a)
s = s[:a] + ('<div id="splash" role="status" aria-live="polite"><picture>'
             f'<source media="(max-aspect-ratio: 3/5)" srcset="{u("phone")}"><source media="(max-aspect-ratio: 1/1)" srcset="{u("tablet")}">'
             f'<img class="splpic" alt="Boxedables: ten characters flying in their boxes, with a claw reaching for them" src="{u("wide")}"></picture>'
             f'<img class="spl3d" alt="" src="{u("logo")}">'
             '<div class="splfoot"><small>Getting your box ready…</small><div class="splbar"><i></i></div></div></div>') + s[b:]
rep('<script>(function(){ var a=document.querySelector(".spllogo"), b=document.querySelector("header.brand .brandlogo"); if (a && b) a.src = b.src; })();</script>', '')
a = s.index('#splash { position: fixed;'); b = s.index('.confetti { position: fixed;', a)
s = s[:a] + '''#splash { position: fixed; inset: 0; z-index: 100; overflow: hidden; background: linear-gradient(180deg, #2270C8, #4FB4F5 45%, #F3E6BE 72%, #1F6A55 84%); transition: opacity .4s .25s; }
#splash.out { opacity: 0; pointer-events: none; }
.splpic { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 0 0; }
.spl3d { display: none; }
.splfoot { position: absolute; left: 0; right: 0; bottom: 0; padding: 60px max(24px, 3vw) calc(24px + env(safe-area-inset-bottom, 0px)); background: linear-gradient(180deg, rgba(4,40,37,0), rgba(4,40,37,.78)); text-align: center; }
.splfoot small { display: block; margin-bottom: 9px; color: #FFFFFF; font: 400 19px "Lilita One", "Fredoka", sans-serif; letter-spacing: .4px; -webkit-text-stroke: 4px #0B3B38; paint-order: stroke fill; }
.splbar { position: relative; height: 26px; box-sizing: border-box; border: 4px solid #0B3B38; border-radius: 999px; background: #1C5F59; overflow: hidden; box-shadow: 0 4px 0 #0B3B38; }
.splbar i { display: block; height: 100%; border-radius: 999px; background: linear-gradient(180deg, #FFF6BE 0 26%, #FFD84A 34%, #F7B500 60%, #EE8F00); transform: translateX(-100%); animation: splLoad 14s cubic-bezier(.08,.72,.25,1) forwards; }
#splash.out .splbar i { animation: none; transform: none; }
@keyframes splLoad { 0% { transform: translateX(-100%); } 100% { transform: translateX(-6%); } }
@media (max-aspect-ratio: 1/1) {
  .splpic { object-position: 50% 100%; }
  .spl3d { display: block; position: absolute; left: 50%; top: calc(4.5vh + env(safe-area-inset-top, 0px)); transform: translateX(-50%); width: min(88vw, 640px); height: auto; }
  .splfoot { padding-left: 18px; padding-right: 18px; } .splbar { height: 24px; }
}
@media (max-height: 480px) { .splfoot { padding: 30px 20px calc(12px + env(safe-area-inset-bottom, 0px)); } .splfoot small { font-size: 15px; margin-bottom: 5px; } .splbar { height: 18px; border-width: 3px; } }
''' + s[b:]
rep('.splbox, .splbar i, .libtile[aria-selected="true"] { animation: none; }', '.libtile[aria-selected="true"] { animation: none; }')
rep('.spllogo { height: 52px; filter: url(#bxOutlineL); }\n', '')
rep("setTimeout(function () { sp.remove(); maybeTips(); }, REDUCE_MOTION ? 0 : 450);", "setTimeout(function () { sp.remove(); maybeTips(); }, REDUCE_MOTION ? 0 : 680);   // the bar fills up, then the picture fades")
open(p, 'w', encoding='utf-8').write(s)
