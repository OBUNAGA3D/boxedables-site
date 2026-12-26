"""Near-twin colors print from one filament: strong colors may differ about 10% more (owner, Dec 26, 2026)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep("          return Math.abs(u.lab[0] - lab[0]) <= 20 && Math.hypot(u.lab[1] - lab[1], u.lab[2] - lab[2]) <= 7;",
    "          var strong = Math.min(Math.hypot(u.lab[1], u.lab[2]), Math.hypot(lab[1], lab[2]));   // how strong the paler of the two colors is (0 = grey)\n"
    "          return Math.abs(u.lab[0] - lab[0]) <= 20 && Math.hypot(u.lab[1] - lab[1], u.lab[2] - lab[2]) <= 7 + strong * 0.1;")
rep("    // a pale blue fur next to white eye shine (tint 8 to 20 apart) stays two filaments, warm white and white merge.",
    "    // a pale blue fur next to white eye shine (tint 8 to 20 apart) stays two filaments, warm white and white merge.\n"
    "    // Strong colors get 10% extra room, because the eye sees less difference there: the Duck's two oranges and the Shark's two blues merge.")
rep("Parts with the same or a very similar color (just a bit lighter or darker) print with one filament (one AMS slot).", "Parts with the same or a very similar color (about 10% different, or just a bit lighter or darker) print with one filament (one AMS slot).")
open(p, 'w', encoding='utf-8').write(s)
