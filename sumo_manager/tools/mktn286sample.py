# 取り直しの見本(v286):1 番目(同体)→ 物言い・協議・取り直し → 取り直しの一番。動画(mp4)。
from playwright.sync_api import sync_playwright
import sys, os, subprocess, glob, shutil
f=os.path.abspath(sys.argv[1]); out=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else 'samples')
with sync_playwright() as p:
    br=p.chromium.launch();tmp='/tmp/vtn';shutil.rmtree(tmp,ignore_errors=True)
    ctx=br.new_context(viewport={'width':1180,'height':820},record_video_dir=tmp,record_video_size={'width':1180,'height':820})
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto('file://'+f);pg.wait_for_timeout(1000)
    r=pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);while(G.phase==='train')doWeek();
     [...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});
     const R=Object.values(G.R).filter(r=>!r.ret&&r.d<=1);for(let i=0;i<30000;i++){const a=R[Math.floor(Math.random()*R.length)],o=R[Math.floor(Math.random()*R.length)];if(a===o)continue;const res=doBout(a.id,o.id,G.B.day+1);
      if(res.mono==='t'&&res.tn&&res.nar){UI.dhO=[res];fsOpen('o',0);return [i,res.tn.k,res.k,res.nar.join('/')];}}return null;}""")
    print(r);pg.wait_for_timeout(52000);ctx.close();print(errs[:3])
    v=glob.glob(tmp+'/*.webm')[0]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','5.8','-i',v,'-vf','scale=1180:-2','-c:v','libx264','-preset','veryfast','-crf','26','-pix_fmt','yuv420p',os.path.join(out,'torinaoshi286.mp4')])
