# v493 見本:取組の動画で手が伸びすぎる(ダルマさん 12-09「動画 てが伸びすぎる サンプル」)。使い方: python3 tools/mkte496samples.py 本体.html out.mp4 bout.json [ms]
# mkhk333samples.py と同じ録り方。5 つ目の引数=腕の上限 DHARM(99=今のまま)、6 つ目=探す決まり手の正規表現。
from playwright.sync_api import sync_playwright
import sys, os, subprocess, glob, shutil, json
f=os.path.abspath(sys.argv[1]); out=sys.argv[2]; bj=sys.argv[3]
FIND=r"""(KRE)=>{const R=Object.values(G.R).filter(r=>!r.ret&&r.d<=1);for(let i=0;i<40000;i++){const a=R[Math.floor(Math.random()*R.length)],o=R[Math.floor(Math.random()*R.length)];if(a===o)continue;
 const f=fight(a,o,{day:5,big:false,tA:null,tB:null,nar:true});if(new RegExp(KRE).test(f.k)&&!f.ev.some(x=>x.e==='henka')&&f.nar.length>=4)return {w:f.w.id,l:f.l.id,k:f.k,day:5,nar:f.nar,ev:f.ev,a:a.id,big:false};}return null;}"""
with sync_playwright() as p:
    br=p.chromium.launch();tmp='/tmp/tet/v_'+os.path.basename(out);shutil.rmtree(tmp,ignore_errors=True)
    ctx=br.new_context(viewport={'width':1180,'height':820},record_video_dir=tmp,record_video_size={'width':1180,'height':820})
    pg=ctx.new_page();pg.goto('file://'+f);pg.wait_for_timeout(1000)
    pg.evaluate("()=>{Math.random=(()=>{let s=7;return ()=>{s=(s*16807)%2147483647;return (s-1)/2147483646;};})();localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);while(G.phase==='train')doWeek();[...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});}")
    if os.path.exists(bj): b=json.load(open(bj))
    else: b=pg.evaluate(FIND,sys.argv[6] if len(sys.argv)>6 else '突き出し|押し出し'); json.dump(b,open(bj,'w'),ensure_ascii=False)
    print(b['k'],' / '.join(b['nar']))
    pg.evaluate("([b,m])=>{window.DHARM=m;UI.dhO=[b];fsOpen('o',0);}",[b,float(sys.argv[5]) if len(sys.argv)>5 else 99]);pg.wait_for_timeout(int(sys.argv[4]) if len(sys.argv)>4 else 22000)
    ctx.close();v=glob.glob(tmp+'/*.webm')[0]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','5.8','-i',v,'-vf','scale=1180:-2','-c:v','libx264','-preset','veryfast','-crf','26','-pix_fmt','yuv420p',out])
