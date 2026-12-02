# usage: rec.py html out.mp4 bout.json(なければ探して保存) [crop]
from playwright.sync_api import sync_playwright
import sys, os, subprocess, glob, shutil, json
f=os.path.abspath(sys.argv[1]); out=sys.argv[2]; bj=sys.argv[3]
FIND=r"""()=>{const R=Object.values(G.R).filter(r=>!r.ret&&r.d<=1);for(let i=0;i<20000;i++){const a=R[Math.floor(Math.random()*R.length)],o=R[Math.floor(Math.random()*R.length)];if(a===o)continue;
 const f=fight(a,o,{day:5,big:false,tA:null,tB:null,nar:true});if(f.k==='上手投げ'&&!f.ev.some(x=>x.e==='zan'||x.e==='henka'||x.e==='uchi')&&f.nar.length>=3)return {w:f.w.id,l:f.l.id,k:f.k,day:5,nar:f.nar,ev:f.ev,a:a.id,big:false};}return null;}"""
with sync_playwright() as p:
    br=p.chromium.launch();tmp='/tmp/hkt/v_'+os.path.basename(out);shutil.rmtree(tmp,ignore_errors=True)
    ctx=br.new_context(viewport={'width':1180,'height':820},record_video_dir=tmp,record_video_size={'width':1180,'height':820})
    pg=ctx.new_page();pg.goto('file://'+f);pg.wait_for_timeout(1000)
    pg.evaluate("()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);while(G.phase==='train')doWeek();[...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});}")
    if os.path.exists(bj): b=json.load(open(bj))
    else: b=pg.evaluate(FIND); json.dump(b,open(bj,'w'),ensure_ascii=False)
    print(' / '.join(b['nar']))
    t0=pg.evaluate("(b)=>{UI.dhO=[b];fsOpen('o',0);return performance.now()}",b);pg.wait_for_timeout(int(sys.argv[4]) if len(sys.argv)>4 else 22000)
    ctx.close();v=glob.glob(tmp+'/*.webm')[0]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','5.8','-i',v,'-vf','scale=1180:-2','-c:v','libx264','-preset','veryfast','-crf','26','-pix_fmt','yuv420p',out])
