import re,os
L='/home/claude/lib/node_modules/'; PAGE=['']
def route(r):
    u=r.request.url
    m=re.search(r'cdn\.jsdelivr\.net/npm/(three|fflate)@[\d.]+/(.+)$',u)
    if m: return r.fulfill(path=L+m.group(1)+'/'+m.group(2),content_type='application/javascript')
    if u.endswith('/_blob/kong'): return r.fulfill(path='/home/claude/work/kong.json',content_type='application/json')
    if re.match(r'http://local\.test/page',u): return r.fulfill(path=PAGE[0],content_type='text/html; charset=utf-8')
    return r.fulfill(status=404,body='')
SEED="(()=>{try{localStorage.setItem('bx-tips','done')}catch(e){};window.__FAKE.STORE.characters={_kingkong:{asset:'kong',nick:'Rocco',note:'x',rest:5,updated:1}}})()"
def open_page(p,f,w=1440,h=900,seed=SEED,hash=''):
    PAGE[0]=f; b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=b.new_context(viewport={'width':w,'height':h}); c.route('**/*',route); c.add_init_script(path='/home/claude/work/fakeclaude.js'); c.add_init_script(seed)
    g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x))); g.on('console',lambda m:e.append(m.text) if m.type=='error' else None)
    g.set_default_timeout(120000); g.goto('http://local.test/page'+hash); g.wait_for_function("()=>!document.getElementById('splash')||document.getElementById('splash').dataset.gone"); g.wait_for_timeout(1500); return b,g,e
