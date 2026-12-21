import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep(".admback { flex: none; }\n", """.admback { flex: none; }
/* Back to the customizer: blue game button like the preview, box badge + arrow (Dec 22) */
.shbtn.admback { position: relative; gap: 10px; padding: 5px 18px 5px 6px; border: 3px solid var(--ink-dark); border-radius: 18px; background: linear-gradient(180deg, #9BE3FF 0%, #4FC6FF 46%, #1092EF 54%, #0560B5 100%); color: #FFFFFF; font: 400 19px "Lilita One", "Fredoka", sans-serif; letter-spacing: .3px; box-shadow: inset 0 2px 0 rgba(255,255,255,.55), inset 0 -3px 0 rgba(0,0,0,.18), 0 4px 0 var(--ink-dark); transition: transform .1s, box-shadow .1s, filter .1s; }
.shbtn.admback::after { content: ""; position: absolute; left: 10px; right: 10px; top: 4px; height: 7px; border-radius: 6px; background: rgba(255,255,255,.35); pointer-events: none; }
.admbackt { -webkit-text-stroke: 4px var(--ink-dark); paint-order: stroke fill; position: relative; z-index: 1; }
.admbacki { position: relative; z-index: 1; width: 38px; height: 38px; flex: none; display: grid; place-items: center; border: 3px solid var(--ink-dark); border-radius: 12px; background: linear-gradient(180deg, #FFFFFF 0%, #E4F6FF 100%); box-shadow: inset 0 -3px 0 rgba(5,96,181,.18); }
.admbacki img { width: 30px; height: 30px; object-fit: contain; transition: transform .15s; }
.admbacka { position: absolute; left: -8px; bottom: -7px; width: 22px; height: 22px; display: grid; place-items: center; border: 2.5px solid var(--ink-dark); border-radius: 50%; background: linear-gradient(180deg, #FFF09A 0%, #F7B500 100%); color: var(--ink-dark); font: 900 13px/1 "Figtree", sans-serif; transition: transform .15s; }
.shbtn.admback:hover { filter: brightness(1.06); transform: translateY(-1px); box-shadow: inset 0 2px 0 rgba(255,255,255,.55), inset 0 -3px 0 rgba(0,0,0,.18), 0 5px 0 var(--ink-dark); }
.shbtn.admback:hover .admbacki img { transform: rotate(-6deg) scale(1.08); }
.shbtn.admback:hover .admbacka { transform: translateX(-3px); }
.shbtn.admback:active { transform: translateY(3px); box-shadow: inset 0 2px 0 rgba(255,255,255,.55), 0 1px 0 var(--ink-dark); }
.shbtn.admback:focus-visible { outline: 3px solid #FFFFFF; outline-offset: 2px; }
""")
rep("  .admbackt, .admwho { display: none; }\n", "  .admbackt, .admwho { display: none; }\n  .shbtn.admback { padding: 4px 6px; }\n  .admbacki { width: 32px; height: 32px; }\n  .admbacki img { width: 25px; height: 25px; }\n")
rep("back.appendChild(el('span', '', '←')); back.appendChild(el('span', 'admbackt', 'Customizer'));",
    """var bi = el('span', 'admbacki'); bi.innerHTML = icoHTML('cube'); var ba = el('span', 'admbacka'); ba.innerHTML = '<svg viewBox="0 0 16 16" width="13" height="13" aria-hidden="true"><path d="M9.5 3 4.5 8l5 5M5 8h8" fill="none" stroke="#0B2E2C" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'; bi.appendChild(ba); back.appendChild(bi); back.appendChild(el('span', 'admbackt', 'Customizer'));""")
open(p, 'w', encoding='utf-8').write(s)
