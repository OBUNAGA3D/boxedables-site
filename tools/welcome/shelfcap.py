s=open('/home/claude/land/caps.py').read()
assert "start(p,1500,900,1)" in s
s=s.replace("start(p,1500,900,1)","start(p,2300,1150,1)")
A="""    for n in range(10):
        g.wait_for_timeout(30000); g.screenshot(path=O+'%s.png')"""
B="""    for n in range(3):
        g.wait_for_timeout(80000); g.screenshot(path=O+'%sW.png',timeout=120000); print('%s',n,flush=True)"""
css="    g.add_style_tag(content='.shtop,.shfade{display:none!important}.shrail,.shtip,.shlist,.shmsg,.chat,.toast{visibility:hidden!important}.shview{background:#4A2816!important}')\n"
for k in ('shelf','comm'):
    assert A%k in s; s=s.replace(A%k,(css if k=='shelf' else '')+B%(k,k))
exec(s)
