# 取組の動きの見本(v285):回り込み・入れ替わり・差し手争いと投げの打ち合い・物言い。動画(mp4)で撮る。
# usage: python3 tools/mkbout285samples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os, subprocess, glob, shutil
f=os.path.abspath(sys.argv[1]); out=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else 'samples')
FIND=r"""(want)=>{const R=Object.values(G.R).filter(r=>!r.ret&&r.d<=1);for(let i=0;i<20000;i++){const a=R[Math.floor(Math.random()*R.length)],o=R[Math.floor(Math.random()*R.length)];if(a===o)continue;
 const f=fight(a,o,{day:5,big:false,tA:null,tB:null,nar:true});const z=f.ev.filter(x=>x.e==='zan');
 const ok=want==='mawari'?z.some(x=>x.m==='mawari')&&z.length>=1&&!f.ev.some(x=>x.e==='uchi'):want==='swap'?z.some(x=>x.m==='swap'):want==='uchi'?f.ev.some(x=>x.e==='sashi')&&f.ev.some(x=>x.e==='uchi'):want==='nage'?/^(上手|下手)投げ$/.test(f.k)&&!f.ev.some(x=>x.e==='uchi'):false;
 if(ok){const b={w:f.w.id,l:f.l.id,k:f.k,day:5,nar:f.nar,ev:f.ev,a:a.id,big:false};if(want==='uchi')b.mono='t';UI.dhO=[b];return f.nar.join(' / ');}}return null;}"""
with sync_playwright() as p:
    br=p.chromium.launch()
    for want in (sys.argv[3].split(',') if len(sys.argv)>3 else ('mawari','swap','uchi','nage')):
        tmp='/tmp/vid_'+want;shutil.rmtree(tmp,ignore_errors=True)
        ctx=br.new_context(viewport={'width':1180,'height':820},record_video_dir=tmp,record_video_size={'width':1180,'height':820})
        pg=ctx.new_page();pg.goto('file://'+f);pg.wait_for_timeout(1000)
        pg.evaluate("()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);while(G.phase==='train')doWeek();[...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});}")
        print(want,pg.evaluate(FIND,want))
        pg.evaluate("()=>fsOpen('o',0)");pg.wait_for_timeout(32000 if want=='uchi' else 20000 if want=='nage' else 26000)
        ctx.close();v=glob.glob(tmp+'/*.webm')[0]
        subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','5.8','-i',v,'-vf','scale=1180:-2','-c:v','libx264','-preset','veryfast','-crf','26','-pix_fmt','yuv420p',os.path.join(out,'bout285_'+want+'.mp4')])
    print('ok')
