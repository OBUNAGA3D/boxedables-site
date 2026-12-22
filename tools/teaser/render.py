import sys,base64,subprocess,os; from shot import serve; from playwright.sync_api import sync_playwright
a,z,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','16','-g','30','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','tmp_'+out],stdin=subprocess.PIPE)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(f'http://127.0.0.1:{serve()}/film.html'); g.evaluate('()=>window.ready.then(()=>1)')
    for n in range(a,z):
        ff.stdin.write(base64.b64decode(g.evaluate('t=>window.grab(t,8)',n/30)))
        if (n-a)%100==0: print(n,flush=True)
ff.stdin.close(); assert ff.wait()==0 and not er,er; os.rename('tmp_'+out,out); print('done',out,flush=True)
