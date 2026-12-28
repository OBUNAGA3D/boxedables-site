"""Copy the landing page (welcome/) to the front of the site: boxedables.com.

    python3 tools/build_welcome.py

- buttons open the customizer at /customize instead of the claude.ai page
- old links to the front page (shared designs #..., #admin, license QR codes ?l=...) go on to /customize
- show.js gets a version so browsers never mix an old script with a new page
"""
import hashlib, pathlib, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
src, dst = ROOT / "welcome", ROOT / "public"
for d in ("img", "font", "welcome"):
    if (dst / d).exists(): shutil.rmtree(dst / d)
for d in ("img", "font"): shutil.copytree(src / d, dst / d)
for f in ("show.js", "teaser.mp4"): shutil.copy2(src / f, dst / f)
s = (src / "index.html").read_text(encoding="utf-8")
def sub(a, b, n):
    global s
    if s.count(a) != n: sys.exit(f"build_welcome: expected {n} of {a!r}, found {s.count(a)}")
    s = s.replace(a, b)
sub("https://claude.ai/artifact/LVrW9SrragqrisMYsUHqer", "/customize", 3)
sub('src="show.js"', f'src="/show.js?v={hashlib.sha256((src / "show.js").read_bytes()).hexdigest()[:8]}"', 1)
sub("<title>Boxedables: welcome page (draft)</title>", "<title>Boxedables</title>\n<script>(function (l) { var own = /^#(top|yours|characters|how|features|shelf|chat|license|teaser|story|faq|last)?$/; if (/[?&]l=/.test(l.search) || (l.hash && !own.test(l.hash))) l.replace('/customize' + l.search + l.hash); })(location);</script>", 1)
(dst / "index.html").write_text(s, encoding="utf-8"); print("build_welcome: wrote public/index.html")
