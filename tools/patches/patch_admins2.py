"""Admin > Admins: always a fresh member list, and say why adding failed (Dec 22, 2026)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
rep("Promise.all([admsLoad(), memLoad().catch(function () { return []; })])", "Promise.all([admsLoad(), memLoad(true).catch(function () { return []; })])")
rep("'No member found. Ask them to open the site and sign in once, then reload this page.'", "'No member found with that email or name. Getting past the Cloudflare page is only the first door: they also need to sign in on the Boxedables page itself. After that, open this page again.'")
rep("function () { g.disabled = false; toast('Couldn’t add them. Check the new database rules are published.'); }", "function (e) { g.disabled = false; g.dataset.sure = ''; g.textContent = 'Make admin'; var c = (e && e.code) || 'unknown', n = out.querySelector('.admwhy') || el('p', 'note admwhy'); n.textContent = (c === 'permission-denied' ? 'Firebase refused this. The new database rules aren’t published yet, or your own admin entry doesn’t have owner = true (boolean).' : 'Couldn’t add them right now.') + ' (Code: ' + c + ')'; out.appendChild(n); }")
open(p, 'w', encoding='utf-8').write(s)
